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
What it cannot see:
- The project's code runs beside this program, so hostile code there can fake any outcome.
- A passed test does not say that it shows the rule: the owner approves the plan and a reviewer confirms the pair.
- Until the harness gateway works, whoever can write to the project can make up the approval.
- A report must not be there before its command starts, but a command that copies an old one from a cache is believed.
- A test that failed and passed when it was repeated is FAILED only when the report says so. Many tools report only the
  last try, for example Playwright and Vitest.
- A changed file mode, or changed line endings, are not noticed as a change to a file of the commit.
- Credentials in a plan are found by usual names and known patterns only. The owner reads the plan.

The commands get no shell, no input, and only the environment variables that the plan names. A command that runs too
long is killed with what it started, unless that left its process group. This program writes nothing into the project;
the commands do, for example the test report. A command that changes a file of the commit makes its own passed tests and
all later ones INCONCLUSIVE. Known kinds of secrets are hidden in the stored output; other secrets are not recognized,
so give the job none.

Exit code 0: a plan counts, and every entry and named test passed. 1: the run is complete, and something did not pass
or the plan stops the change; the outcomes are in the folder. 2: no outcomes that can be used, though commands may have
run. Linux only; standard library only.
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
KILL_TIME = 10  # seconds
HARMLESS = {'system-out', 'system-err', 'properties', 'property'}  # what a passed test may hold in a report
HIDDEN = '[hidden: looks like a secret]'
KEY_BLOCK = re.compile('-----BEGIN [A-Z ]{0,30}PRIV' + 'ATE KEY.*?(?:-----END [A-Z ]{0,40}-----|\\Z)', re.S)
LOGIN_IN_URL = re.compile(r'://[^/\s:@]{0,200}:[^/\s@]{1,500}@')
CREDENTIAL = re.compile(r'TOKEN|SECRET|PASSW|PASSPHRASE|CREDENTIAL|KEY(?!BOARD|WORD|STROKE|FRAME)|COOKIE|DSN|SSHPASS|PGPASS|JWT|BEARER|_PWD(?:_|$)|(?:^|_)(?:PASS|PAT|PW|AUTH)(?:_|$)', re.I)
NAMED_VALUE = re.compile(r'(?<![\w.-])([\w.-]+)\s*=(?=\s*\S)')
COLON_VALUE = re.compile(r'(?:token|secret|passw(?:or)?d|passphrase|credentials?|api[-_]?key)\s*:\s*[^\s:]', re.I)  # fewer names: test names hold colons too
LOGIN_HEADER = re.compile(r'authorization\s*:\s*(?:bearer|basic|token)\s+\S', re.I)
SHELLS = {'sh', 'bash', 'dash', 'zsh', 'ksh', 'fish', 'ash'}
SHELL_LINE = re.compile(r'-[a-z]*c[a-z]*', re.I)  # bash -c, sh -ec
RUNNERS = {'npx': (), 'npm': ('exec', 'x'), 'pnpm': ('exec', 'dlx'), 'yarn': ('dlx',)}  # and the words after which they run a program
RUNNER_VALUE = re.compile(r'-p|--package|--prefix|-w|--workspace|-C|--dir')  # options that take the next word
SHELL_VALUE = re.compile(r'[-+][a-z]*o|--rcfile|--init-file', re.I)
ENV_VALUE = re.compile(r'-u|--unset|-C|--chdir')


def leading(words, takes_value):
    """(the options before the first other word, the words from there on)."""
    n = 0
    while n < len(words) and words[n][:1] in ('-', '+') and words[n] != '--':
        n += 2 if takes_value.fullmatch(words[n]) else 1
    return words[:n], words[n:]


def shell_line(command):
    """Whether a command hands a line of text to a shell. It knows the usual ways, not all: the owner reads the plan."""
    for n, word in enumerate(command):
        name, after = os.path.basename(word), command[n + 1:]
        if name in SHELLS and any(SHELL_LINE.fullmatch(x) for x in leading(after, SHELL_VALUE)[0]):
            return True
        if name == 'env' and any(re.match(r'-[a-zA-Z]*S|--split-string', x) for x in leading(after, ENV_VALUE)[0]):
            return True
        if name in RUNNERS:
            options, rest = leading(after, RUNNER_VALUE)
            if rest and rest[0] in RUNNERS[name]:
                options = options + leading(rest[1:], RUNNER_VALUE)[0]
            if any(x.partition('=')[0] in ('-c', '--call', '--shell-mode') for x in options):
                return True
    return False


def credential(entry):
    """Whether an entry names or holds a credential, as far as usual names and known patterns tell."""
    command = entry['command']
    names = [*entry.get('variables', ()), *(m for c in command for m in NAMED_VALUE.findall(c)),
             *(a for a, b in zip(command, command[1:]) if re.fullmatch(r'--?[\w-]+', a) and not b.startswith('-'))]
    return any(CREDENTIAL.search(re.sub(r'[-.]', '_', x.lstrip('-'))) for x in names) or any(COLON_VALUE.search(c) or LOGIN_HEADER.search(c) or looks_secret(c) for c in command)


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
        if self.not_committed(project) or self.altered_submodules(True):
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
        """The approval on the main branch that was valid when the plan or the approval came there, whichever was later.
        Only what the main branch says decides, so that a later change cannot take it away."""
        tasks = self.old['tasks'].values()
        for name, a in sorted(self.old['approvals'].items()):
            authors = {rv.name_of(x) for t in tasks if t['id'] in a['scope'] for x in [*(t.get('authors') or []), *str(t.get('author') or '').split(',')]}
            if line not in a['conditions'].split('\n') or rv.name_of(a['approver']) in authors | {''}:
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

    def altered_submodules(self, new_files=False):
        """Submodules that are checked out and hold something else than their commit. `new_files`: or a file that is not in it."""
        def altered(folder):
            try:
                module = rr.Project(folder)
                files = module.tree('HEAD')
                return new_files and set(module.files) - set(files) or any(
                    p not in module.sparse and not module.same(p, stored) or stored[0] == rr.SUBMODULE and checked_out(module.root, p) and altered(os.path.join(module.root, p))
                    for p, [stored] in files.items())
            except CannotFinish:
                return True

        checked_out = lambda root, p: os.path.lexists(os.path.join(root, p, '.git'))
        root = self.project.root
        return [p for p, (mode, _) in sorted(self.repo.tree(self.head).items()) if mode == rr.SUBMODULE and checked_out(root, p) and altered(os.path.join(root, p))]

    def altered(self):
        """Files of the commit that are different on disk now."""
        if (self.project.git('rev-parse', '--verify', '--quiet', 'HEAD^{commit}') or '').strip() != self.head:
            return ['HEAD']
        return [p for p, entry in sorted(self.repo.tree(self.head).items()) if p not in self.project.sparse and not self.project.same(p, entry)] or self.altered_submodules()


# ---------- the report of a test tool: untrusted input ----------

def read_report(data):
    """[(name, classname, 'passed', 'failed', 'skipped' or 'unclear')] of a report in JUnit XML. ValueError when it cannot be used."""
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
            tests.append([attributes.get('name'), attributes.get('classname'), 'passed' if fine else 'failed' if state & {'failed', 'failure', 'fail', 'error', 'errored', 'timedout', 'broken'} else 'skipped'])
        elif tests and name.endswith(('failure', 'error')):  # also flakyFailure and rerunError: it failed at least once
            for t in tests:
                t[2] = 'failed'
        elif tests and name not in HARMLESS and tests[-1][2] == 'passed':
            tests[-1][2] = 'skipped' if name == 'skipped' else 'unclear'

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


def new_report(project, path):
    """The tests in the report that the command has written. ValueError when there is none that can be used."""
    if not os.path.lexists(os.path.join(project.root, path)):
        raise ValueError('the command wrote no report')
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
        try:
            p.wait(KILL_TIME)
        except subprocess.TimeoutExpired:  # for example a program of another user
            ended += ' and could not be killed'
    reader.join(5)  # a process that left the group can keep the pipe open
    if not ended and p.returncode < 0:
        ended = f'ended by signal {-p.returncode}'
    return ended, None if ended else p.returncode, b''.join(list(kept)), size[0] > MAX_OUTPUT + MARGIN


def judge(test, tests, why, code):
    """(result, reason) of one named test case: the table "Running". `why`: the run or its report cannot be used."""
    states = [state for name, classname, state in tests if name == test['name'] and test.get('classname', classname) == classname]
    if 'failed' in states:
        return 'FAILED', 'it failed'
    if why:
        return 'INCONCLUSIVE', why
    if not states:
        return 'NOT_RUN', 'it is not in the report'
    if 'skipped' in states:
        return 'NOT_RUN', 'it was skipped'
    if 'unclear' in states:
        return 'INCONCLUSIVE', 'the report says something about it that is not known here'
    return ('PASSED', '') if code == 0 else ('INCONCLUSIVE', f'it passed, but the exit code is {code}')


def run_entry(change, entry, counts, number, folder, spoiled):
    """The outcome of one entry. `spoiled`: files of the commit that an earlier command changed."""
    project, limit = change.project, entry['time_limit']
    env = {v: os.environ[v] for v in entry.get('variables', ()) if v in os.environ}
    unset = [v for v in entry.get('variables', ()) if v not in os.environ]
    report = entry.get('report')
    began, tests, unusable = time.monotonic(), [], ''
    if report and os.path.lexists(os.path.join(project.root, report)):  # its times do not show who wrote it: chmod alters them too
        ended, code, data, cut, report = 'not started: the report is there already; delete it before the run', None, b'', False, None
    elif any(looks_secret(x) for x in env.values()):
        ended, code, data, cut = 'not started: the value of a variable looks like a credential', None, b'', False
    else:
        ended, code, data, cut = execute(entry['command'], project.root, env, limit)
    seconds = round(time.monotonic() - began, 1)
    if report:
        try:
            tests = new_report(project, report)
        except ValueError as e:
            unusable = str(e)
    if not spoiled:
        spoiled += change.altered()
    changed = f'{rr.show(spoiled[0])} is not as in the commit any more' if spoiled else ''
    result = ('INCONCLUSIVE', ended) if ended else ('FAILED', f'exit code {code}') if code else ('INCONCLUSIVE', changed) if changed else ('PASSED', '')
    out = {'id': entry['id'], 'counts': counts, 'environment': entry['environment'], 'result': result[0],
           'reason': '; '.join(filter(None, [result[1], unset and 'not set: ' + ', '.join(unset)])), 'exit_code': code, 'seconds': seconds, 'tests': []}
    for t in entry.get('tests', ()):
        r, reason = judge(t, tests, ended or unusable or changed, code)
        out['tests'].append({'test_case': t['test_case'], 'result': r, 'reason': reason})
    name = f"output/{number:02d}-{entry['id']}.txt"
    text = clean(data, cut).encode()
    with open(os.path.join(folder, name), 'xb') as f:
        f.write(text)
    out['output'] = {'file': name, 'sha256': hashlib.sha256(text).hexdigest(), 'cut': cut}
    return out


def new_folder(project, path):
    """An empty folder for the results, outside the repository and all its checkouts."""
    path = os.path.realpath(path)
    shared = os.path.realpath(os.path.join(project.root, (project.git('rev-parse', '--git-common-dir') or '.git').rstrip('\n')))
    trees = [x[9:] for x in (project.git('worktree', 'list', '--porcelain') or '').splitlines() if x.startswith('worktree ')]
    for top in (project.root, shared, *map(os.path.realpath, trees)):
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
        said, counted, shown = rr.with_time_limit(rr.TIME_LIMIT, lambda: change.plan(tested_rules()))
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
