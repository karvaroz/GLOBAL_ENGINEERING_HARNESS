"""Runner of a project's own checks and tests (GOV-DOD-011, "Check plan" and "Run folder"; DESIGN-ENF-003, section 4).

  python3 -I kb/tools/run_checks.py REPOSITORY --output FOLDER [--base REF] [--stage change|release]
  python3 -I kb/tools/run_checks.py --self-test

It works out which check plan counts (K120, docs/registers/check-plan.json), runs its entries for one stage at the
commit at HEAD, and writes the outcome of each named test case and the output of each command to a new folder outside
the repository. --base is the main branch; without it, the commit is judged as one that is on the main branch already.

A plan counts only with the owner's approval of its SHA-256. A plan that the change alters without that approval stops
the change; its new entries run and are shown, but do not count. Which rule a test shows is in the plan and not in the
outcome, so that whoever reads the folder takes it from there.

It is NOT A VERDICT, and no rule is met because of it. rule_verdict.py does not read the folder yet (TASK-ENF-028).
Three things it cannot see. The project's code runs beside this program, so hostile code there can fake any outcome.
A passed test does not say that it shows the rule: the owner approves the plan and a reviewer confirms the pair. And
until the harness gateway works, whoever can write to the project can make up the approval.

The commands get no shell, no input, and only the environment variables that the plan names. A command that runs too
long is killed with what it started, unless that left its process group. This program writes nothing into the project;
the commands do, for example the test report. A command that changes a file of the commit makes its own passed tests and
all later ones INCONCLUSIVE. Known kinds of secrets are hidden in the stored output; other secrets are not recognized,
so give the job none.

Exit code 0: a plan counts, and every entry and named test passed. 1: the run is complete, and something did not pass
or the plan stops the change; the outcomes are in the folder. 2: no run. Linux only; standard library only.
"""
import argparse, datetime, hashlib, json, os, re, signal, subprocess, sys, threading, time
from xml.parsers import expat

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # sibling helpers; -I does not add it
import rule_report as rr
import rule_verdict as rv
from rule_report import CannotFinish

FORMAT = 'check-run-1'
PLAN = f'{rv.REGISTERS}/check-plan.json'
SCHEMA = 'check-plan.schema.json'
MAX_OUTPUT, MARGIN = 1_000_000, 8192  # bytes kept of what a command prints; the margin hides a secret at the cut
MAX_REPORT, MAX_DEPTH = 20_000_000, 100
HIDDEN = '[hidden: looks like a secret]'
KEY_BLOCK = re.compile('-----BEGIN [A-Z ]{0,30}PRIV' + 'ATE KEY.*?(?:-----END [A-Z ]{0,40}-----|\\Z)', re.S)
LOGIN_IN_URL = re.compile(r'://[^/\s:@]{0,200}:[^/\s@]{1,500}@')
CREDENTIAL = re.compile(r'TOKEN|SECRET|PASSW|PASSPHRASE|CREDENTIAL|KEY|COOKIE|DSN|(?:^|_)(?:PASS|PAT|PW|AUTH)(?:_|$)', re.I)
CREDENTIAL_ARGUMENT = re.compile(r'(?:token|secret|passw(?:or)?d|passphrase|credentials?|api[-_]?key)\s*[=:]\s*\S', re.I)
CREDENTIAL_OPTION = re.compile(r'--?[\w-]*(?:token|secret|passw(?:or)?d|passphrase|credentials?|api[-_]?key)', re.I)
SHELLS = {'sh', 'bash', 'dash', 'zsh', 'ksh', 'fish', 'ash'}
SHELL_LINE = re.compile(r'-[a-z]*c[a-z]*', re.I)  # bash -c, sh -ec
NPM_LINE = re.compile(r'(?:\S*/)?(?:npx|npm (?:exec|x)|pnpm (?:exec|dlx)|yarn dlx)(?: --?\S+)*? (?:-c|--call|--shell-mode)[ =]')  # npx -c "line", but not npx vitest -c file


def shell_line(command):
    """Whether a command hands a line of text to a shell. It knows the usual ways, not all: the owner reads the plan."""
    return bool(NPM_LINE.match(' '.join(command) + ' ')) or any(
        os.path.basename(c) in SHELLS and any(SHELL_LINE.fullmatch(x) for x in command[n + 1:]) for n, c in enumerate(command))


def credential(entry):
    command = entry['command']
    return (any(CREDENTIAL.search(v) for v in entry.get('variables', ())) or any(CREDENTIAL_ARGUMENT.search(c) for c in command)
            or any(CREDENTIAL_OPTION.fullmatch(a) and not b.startswith('-') for a, b in zip(command, command[1:])) or any(looks_secret(c) for c in command))


def looks_secret(text):
    return bool(LOGIN_IN_URL.search(text)) or any(rx.search(text) for rx in rv.co.SECRET_PATTERNS)


# ---------- the plan ----------

def tested_rules():
    """The rules for which the rule map names the proof "executed test"."""
    rows = rr.load_policy()[2] + rr.load_policy('SHOULD')[2]
    return {r['rule_id'] for r in rows if 'executed test' in [r['proof'], *r['also_needs'].split(' + ')]}


def read_plan(data, rules):
    """(entries, problems) of a check plan. With a problem there are no entries: a plan is not used in part."""
    if data is None:
        return [], ['it is not a regular file']
    try:
        plan = rv.load(data)
    except (ValueError, RecursionError):
        return [], ['it cannot be read as JSON']
    if not rv.valid(plan, rv.schema(SCHEMA), SCHEMA):
        return [], ['it does not follow its format (K120)']
    entries, bad = plan['entries'], []
    ids, cases = [e['id'] for e in entries], [t['test_case'] for e in entries for t in e.get('tests', ())]
    if len(ids) != len(set(ids)):
        bad.append('two entries have the same id')
    if len(cases) != len(set(cases)):
        bad.append('a test case is named more than once')
    for e in entries:
        own = {t['test_case'] for t in e.get('tests', ())}
        if own and 'report' not in e:
            bad.append(f"{e['id']}: test cases need a report")
        for pair in e.get('proves', ()):
            if pair['test_case'] not in own:
                bad.append(f"{e['id']}: {pair['test_case']} is not one of its test cases")
            if pair['rule_id'] not in rules:
                bad.append(f"{e['id']}: an executed test is not a proof of {pair['rule_id']}")
        if shell_line(e['command']):
            bad.append(f"{e['id']}: the command is a line for a shell")
        if credential(e):
            bad.append(f"{e['id']}: it names or holds a credential")
    return ([] if bad else entries), bad


class Change(rv.Verdict):
    """The records of a change, read and judged by the code of rule_verdict.py, without its verdict."""

    def __init__(self, root, base=None, now=None):
        self.now = now or datetime.datetime.now(datetime.timezone.utc)
        self.project = project = rr.Project(root, base or 'HEAD')
        self.repo = repo = rv.Repo(project, rv.REGISTERS, rv.CONVENTIONS)
        self.head, self.base = repo.commit('HEAD'), project.base
        if (project.git('rev-parse', '--is-shallow-repository') or '').strip() != 'false':
            raise CannotFinish('the history of the repository is not complete; fetch all of it')
        self.read_records()
        self.changed_tasks(())
        if self.not_committed(project):
            raise CannotFinish('there are files that are not committed, so a run would not be about the commit')
        if project.problems:
            raise CannotFinish(project.problems[0])

    def came(self, path):
        """When the present version of a file came to the main branch: the time of that commit in the line of first parents."""
        line = self.project.git('rev-list', '-1', '--first-parent', '--timestamp', self.base, '--', f':(literal){path}')
        if not line:
            raise CannotFinish('the history of a record cannot be read')
        return datetime.datetime.fromtimestamp(int(line.split()[0]), datetime.timezone.utc)

    def approved_before(self, line):
        """The approval on the main branch that was valid when the plan or the approval came there, whichever was later."""
        for name, a in sorted(self.old['approvals'].items()):
            if line not in a['conditions'].split('\n') or not rv.name_of(a['approver']) or rv.name_of(a['approver']) in self.authors(set(a['scope'])):
                continue
            start, end = rv.moment(a['granted_at']), rv.moment(a['expires_at'], end=True)
            if start and end and start <= max(self.came(PLAN), self.came(self.repo.paths[self.base, 'approvals', name])) <= end:
                return name

    def approved_now(self, line):
        """An approval in the change that is valid now, names one of its tasks and does not come from one of its authors."""
        for name, a in sorted(self.approvals.items()):
            if line in a['conditions'].split('\n') and self.approval(name, self.near):
                return name

    def plan(self, rules):
        """(what is said about the plan, entries that count, entries that are only shown): the table "Which plan counts"."""
        was, now = (self.repo.tree(c).get(PLAN) for c in (self.base, self.head))
        old, new = self.repo.read(self.base, PLAN), self.repo.read(self.head, PLAN)
        line = lambda data: f'check-plan sha256:{rv.digest(data)}'
        say = lambda counts, reason, stops=False, problems=(), data=None, by=None: {
            'counts': counts, 'reason': reason, 'stops_the_change': stops, 'problems': list(problems), **({'sha256': rv.digest(data), 'approval_id': by} if by else {})}

        def of_base(why='', stops=False, problems=()):
            """The plan of the main branch, when it was approved there."""
            why = why and why + '; '
            if not was:
                return say('none', why + 'the main branch has no check plan', stops, problems), []
            entries, bad = read_plan(old, rules)
            by = None if bad else self.approved_before(line(old))
            if by:
                return say('main branch', why + 'the plan of the main branch counts', stops, problems, old, by), entries
            return say('none', why + ('the plan of the main branch is not valid' if bad else 'the plan of the main branch has no approval that was valid when it came there'), stops, [*problems, *bad]), []

        if was == now or old is not None and old == new:
            return *of_base(), []
        if not now:
            if self.approved_now('check-plan removed'):
                return say('none', 'the change removes the check plan, with an approval'), [], []
            return *of_base('the change removes the check plan without an approval', True), []
        entries, bad = read_plan(new, rules)
        by = None if bad else self.approved_now(line(new))
        if by:
            return say('this change', 'the plan of this change is approved', data=new, by=by), entries, []
        said, counted = of_base('the check plan of this change is not valid' if bad else 'the change adds or alters the check plan without an approval of its hash', True, bad)
        return said, counted, [e for e in entries if e not in counted]

    def altered(self):
        """Files of the commit that are different on disk now."""
        if (self.project.git('rev-parse', '--verify', '--quiet', 'HEAD^{commit}') or '').strip() != self.head:
            return ['HEAD']
        return [p for p, entry in sorted(self.repo.tree(self.head).items()) if p not in self.project.sparse and not self.project.same(p, entry)]


# ---------- the report of a test tool: untrusted input ----------

def read_report(data):
    """[(name, 'passed', 'failed' or 'skipped')] of a report in JUnit XML. ValueError when it cannot be used."""
    found, elements, tests = [], [], []

    def refuse(*_):
        raise ValueError('it has a document type declaration')

    def start(name, attributes):
        name = name.rpartition(':')[2].lower()
        if not elements and name not in ('testsuites', 'testsuite'):
            raise ValueError('it is not a JUnit report')
        if len(elements) >= MAX_DEPTH:
            raise ValueError('its elements are nested too deep')
        elements.append(name)
        if name == 'testcase':
            state = {attributes[k].strip().lower() for k in ('status', 'result') if attributes.get(k)}
            fine = state <= {'passed', 'pass', 'success', 'successful', 'ok', 'run', 'completed'}
            tests.append([attributes.get('name'), 'passed' if fine else 'failed' if state & {'failed', 'failure', 'fail', 'error', 'errored', 'timedout', 'broken'} else 'skipped'])
        elif tests and name.endswith(('failure', 'error')):  # also flakyFailure and rerunError: it failed at least once
            for t in tests:
                t[1] = 'failed'
        elif tests and name == 'skipped' and tests[-1][1] == 'passed':
            tests[-1][1] = 'skipped'

    def end(_):
        if elements.pop() == 'testcase':
            found.append(tuple(tests.pop()))

    p = expat.ParserCreate()
    p.StartDoctypeDeclHandler = p.EntityDeclHandler = refuse
    p.StartElementHandler, p.EndElementHandler = start, end
    try:
        p.Parse(data, True)
    except (expat.ExpatError, LookupError, UnicodeError):
        raise ValueError('it is not well-formed XML')
    return found


def mark(project, path):
    """What changes when a file is written, or None when there is none."""
    try:
        s = os.lstat(os.path.join(project.root, path))
    except OSError:
        return None
    return s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns


def new_report(project, path, before):
    """The tests in a report that the command has just written. ValueError when there is none that can be used."""
    after = mark(project, path)
    if after is None:
        raise ValueError('the command wrote no report')
    if after == before:
        raise ValueError('the report is from before this run')
    if not os.path.realpath(os.path.join(project.root, path)).startswith(project.root + os.sep):
        raise ValueError('the report is outside the project')
    try:
        with project.open(path) as f:
            data = f.read(MAX_REPORT + 1)
    except OSError:
        raise ValueError('the report cannot be read')
    if len(data) > MAX_REPORT:
        raise ValueError('the report is too large')
    try:
        return read_report(data)
    except ValueError as e:
        raise ValueError(f'the report cannot be used: {e}')


# ---------- running ----------

def clean(data, cut):
    """Printed output as text, without known kinds of secrets."""
    text = re.sub(r'\x1b\[[0-?]*[ -/]*[@-~]', '', data.decode('utf-8', 'replace'))  # a colour code could split a secret
    for rx in (KEY_BLOCK, LOGIN_IN_URL, *rv.co.SECRET_PATTERNS):
        text = rx.sub(HIDDEN, text)
    return text[:-MARGIN] if cut else text


def execute(command, folder, env, limit):
    """(how it ended, exit code, printed bytes, whether they are cut). `ended` is '' when it ended by itself."""
    try:
        p = subprocess.Popen(command, cwd=folder, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, start_new_session=True)
    except FileNotFoundError:
        return 'the program was not found', None, b'', False
    except (OSError, ValueError):
        return 'the program could not be started', None, b'', False
    kept, size = [], [0]

    def drain():
        while data := p.stdout.read1(65536):
            if size[0] < MAX_OUTPUT + MARGIN:
                kept.append(data[:MAX_OUTPUT + MARGIN - size[0]])
            size[0] += len(data)
    reader = threading.Thread(target=drain, daemon=True)
    ended, stop = '', time.monotonic() + limit
    try:
        reader.start()
        # WNOWAIT keeps the number of the ended process taken, so that the group killed below is surely its own
        while not os.waitid(os.P_PID, p.pid, os.WEXITED | os.WNOHANG | os.WNOWAIT):
            if time.monotonic() > stop:
                ended = f'stopped after {limit} seconds'
                break
            time.sleep(0.02)
    finally:
        try:
            os.killpg(p.pid, signal.SIGKILL)  # also what it left running
        except (ProcessLookupError, PermissionError):
            pass
        p.wait()
    reader.join(5)  # a process that left the group can keep the pipe open
    if not ended and p.returncode < 0:
        ended = f'ended by signal {-p.returncode}'
    return ended, None if ended else p.returncode, b''.join(list(kept)), size[0] > MAX_OUTPUT + MARGIN


def judge(name, tests, why, code):
    """(result, reason) of one named test case: the table "Running". `why`: the run or its report cannot be used."""
    states = [state for n, state in tests if n == name]
    if 'failed' in states:
        return 'FAILED', 'it failed'
    if why:
        return 'INCONCLUSIVE', why
    if not states:
        return 'NOT_RUN', 'it is not in the report'
    if 'skipped' in states:
        return 'NOT_RUN', 'it was skipped'
    return ('PASSED', '') if code == 0 else ('INCONCLUSIVE', f'it passed, but the exit code is {code}')


def run_entry(change, entry, counts, number, folder, spoiled):
    """The outcome of one entry. `spoiled`: files of the commit that an earlier command changed."""
    project, limit = change.project, entry['time_limit']
    env = {v: os.environ[v] for v in entry.get('variables', ()) if v in os.environ}
    unset = [v for v in entry.get('variables', ()) if v not in os.environ]
    report, before = entry.get('report'), mark(project, entry['report']) if 'report' in entry else None
    began, tests, unusable = time.monotonic(), [], ''
    if any(looks_secret(x) for x in env.values()):
        ended, code, data, cut = 'not started: the value of a variable looks like a credential', None, b'', False
    else:
        ended, code, data, cut = execute(entry['command'], project.root, env, limit)
    seconds = round(time.monotonic() - began, 1)
    if report:
        try:
            tests = new_report(project, report, before)
        except ValueError as e:
            unusable = str(e)
    if not spoiled:
        spoiled += change.altered()
    changed = f'{rr.show(spoiled[0])} is not as in the commit any more' if spoiled else ''
    result = ('INCONCLUSIVE', ended) if ended else ('FAILED', f'exit code {code}') if code else ('INCONCLUSIVE', changed) if changed else ('PASSED', '')
    out = {'id': entry['id'], 'counts': counts, 'environment': entry['environment'], 'result': result[0],
           'reason': '; '.join(filter(None, [result[1], unset and 'not set: ' + ', '.join(unset)])), 'exit_code': code, 'seconds': seconds, 'tests': []}
    for t in entry.get('tests', ()):
        r, reason = judge(t['name'], tests, ended or unusable or changed, code)
        out['tests'].append({'test_case': t['test_case'], 'result': r, 'reason': reason})
    name = f"output/{number:02d}-{entry['id']}.txt"
    text = clean(data, cut).encode()
    with open(os.path.join(folder, name), 'xb') as f:
        f.write(text)
    out['output'] = {'file': name, 'sha256': hashlib.sha256(text).hexdigest(), 'cut': cut}
    return out


def new_folder(project, path):
    """An empty folder for the results, outside the repository and its main checkout."""
    path = os.path.realpath(path)
    shared = os.path.realpath(os.path.join(project.root, (project.git('rev-parse', '--git-common-dir') or '.git').rstrip('\n')))
    for top in (project.root, shared, os.path.dirname(shared) if os.path.basename(shared) == '.git' else shared):
        if os.path.commonpath([top, path]) == top:
            raise CannotFinish('the output folder must be outside the repository')
    try:
        os.makedirs(path, mode=0o700, exist_ok=True)
        if os.listdir(path):
            raise CannotFinish('the output folder is not empty')
        os.mkdir(os.path.join(path, 'output'), 0o700)
    except OSError:
        raise CannotFinish('the output folder cannot be made')
    return path


def run(root, folder, base=None, stage='change', now=None):
    """(exit code, outcomes, message). run.json is written last, so a folder without it is not complete."""
    clock = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    try:
        started = clock()
        change = rr.with_time_limit(rr.TIME_LIMIT, lambda: Change(root, base, now))
        said, counted, shown = change.plan(tested_rules())
        folder = new_folder(change.project, folder)
        entries, spoiled = [], []
        for counts, e in [(True, e) for e in counted] + [(False, e) for e in shown]:
            if e['stage'] == stage:
                entries.append(run_entry(change, e, counts, len(entries) + 1, folder, spoiled))
        out = rv.hide({'format': FORMAT, 'commit': change.head, **({'base': change.base} if base else {}), 'started_at': started, 'ended_at': clock(), 'stage': stage, 'plan': said, 'entries': entries})
        with open(os.path.join(folder, 'run.json'), 'x', encoding='utf-8') as f:
            f.write(json.dumps(out, indent=1) + '\n')
    except CannotFinish as e:
        return 2, None, rv.hide(str(e))
    except Exception as e:  # the type only, never the content of a file
        return 2, None, f'unexpected {type(e).__name__}'
    good = not said['stops_the_change'] and entries and all(x['result'] == 'PASSED' for e in entries for x in [e, *e['tests']])
    return 0 if good else 1, out, ''


def render(o):
    p = o['plan']
    lines = ['# Checks and tests of the project', '', '**Not a verdict.** A passed test does not say that a rule is met.', '',
             f"Commit `{o['commit'][:12]}`, stage {o['stage']}. Check plan that counts: {p['counts']}. {p['reason'][0].upper() + p['reason'][1:]}.", '']
    if p['stops_the_change']:
        lines += ['**The check plan stops this change.**', '']
    lines += [f'- Problem of the plan: {x}' for x in p['problems']] + [''] * bool(p['problems'])
    rows = [(e['id'], t.get('test_case', '(command)'), t['result'], 'yes' if e['counts'] else 'no', t['reason'] or '-') for e in o['entries'] for t in [e, *e['tests']]]
    return '\n'.join(lines + (rr.table(('Entry', 'Test case', 'Result', 'Counts', 'Reason'), rows) if rows else ['Nothing was run. Every executed test is NOT_RUN.', '']))


def main():
    ap = argparse.ArgumentParser(description="Run a project's own checks and tests from its approved check plan. Not a verdict.")
    ap.add_argument('repository', nargs='?', help='top folder of the project')
    ap.add_argument('--output', metavar='FOLDER', help='new or empty folder outside the repository, for the outcomes')
    ap.add_argument('--base', help='the main branch; leave it out when the commit is on it already')
    ap.add_argument('--stage', choices=('change', 'release'), default='change')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return subprocess.call([sys.executable, '-I', os.path.join(HERE, 'run_checks_test.py')])
    if not a.repository or not a.output:
        ap.error('name the repository and the output folder')
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(2))  # so that a running command is killed too
    code, o, message = run(a.repository, a.output, a.base, a.stage)
    sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
    if o:
        sys.stdout.write(render(o))
    if message:
        print(f'run_checks: no run: {message}', file=sys.stderr)
    return code


if __name__ == '__main__':
    sys.exit(main())
