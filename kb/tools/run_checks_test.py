"""Self-test of run_checks.py (run it with `run_checks.py --self-test`). It builds small projects with a plan, its approval
and a program that takes the place of a test tool, and compares each outcome with the tables of DESIGN-ENF-003, section 4.
F10 to F14, F20 and F25 are tests of section 10 there.
"""
import concurrent.futures, copy, json, os, re, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_checks as rc
import rule_verdict as rv
import rule_verdict_test as t
from rule_verdict_test import APP, AUTHOR, NOW, OWNER, REG, SECRET, TASK

RULE, PAIR = 'SEC-AUTHN-001', [{'rule_id': 'SEC-AUTHN-001', 'test_case': 'TC-ONE'}]
RUNNER = os.path.join(HERE, 'run_checks.py')
OK = '<testsuites><testsuite><testcase classname="a" name="one"/></testsuite></testsuites>'
# The test tool: it does what the file "do" says, which git ignores. Its only argument is a name that is not used.
TOOL = '''import os, signal, subprocess, sys, time
exec(open('do/' + sys.argv[1]).read())
'''
CASES = []


def case(f):
    CASES.append(f)
    return f


def entry(name='unit', **more):
    made = {'id': name, 'command': [sys.executable, 'tool.py', name], 'report': f'out/{name}.xml', 'tests': [{'test_case': 'TC-ONE', 'name': 'one'}], 'proves': PAIR,
            'stage': 'change', 'environment': 'local', 'time_limit': 20, 'variables': ['PATH'], **more}
    return {k: v for k, v in made.items() if v is not None}


def plan(*entries):
    return {'entries': list(entries) or [entry()]}


def line(p):
    return f'check-plan sha256:{t.files_hash(p)}'


class Case:
    def __init__(self, folder, name):
        self.folder, self.name, self.problems, self.n = folder, name, [], 0

    def path(self, name):
        self.n += 1
        return os.path.join(self.folder, f'{self.name}-{name}-{self.n}')

    def expect(self, what, seen, wanted=True):
        if seen != wanted:
            self.problems.append(f'{self.name}: {what}: {str(seen)[:300]}, not {str(wanted)[:200]}')

    def project(self, on_main=None, conditions=None, **more):
        """A main branch, with a plan and its approval when given, and a branch "work" with one task."""
        p = t.Project(self.path('p'), None)
        p.commit({APP: 'one\n', 'tool.py': TOOL, '.gitignore': 'out/\ndo/\n'})
        if on_main:
            p.commit({rc.PLAN: on_main, f'{REG}/tasks/TASK-000.json': t.task(id='TASK-000', authors=['earlier author']),
                      **t.approval('APR-000', ['TASK-000'], conditions or line(on_main), start='2020-01-01T00:00:00Z', end='2099-01-01T00:00:00Z', **more)})
        p.git('checkout', '-q', '-b', 'work')
        p.commit({APP: 'one\ntwo\n', f'{REG}/tasks/{TASK}.json': t.task()})
        for d in ('out', 'do'):
            os.makedirs(os.path.join(p.root, d))
        self.does(p)
        return p

    def does(self, p, body='', report=OK, name='unit'):
        """What the test tool does: write this report, then run this code."""
        write = f"open('out/{name}.xml', 'w').write({report!r})\n" if report is not None else ''
        with open(os.path.join(p.root, 'do', name), 'w') as f:
            f.write(write + body)

    def run(self, p, base='main', now=NOW, keep=False, **more):
        """One run, as in a fresh checkout: without the reports of the run before, unless `keep`."""
        folder, reports = self.path('out'), os.path.join(p.root, 'out')
        for name in [] if keep or not os.path.isdir(reports) else os.listdir(reports):
            path = os.path.join(reports, name)
            if name.endswith('.xml'):
                (os.rmdir if os.path.isdir(path) and not os.path.islink(path) else os.remove)(path)
        code, o, message = rc.run(p.root, folder, base, now=now, **more)
        self.last = folder
        if o and not rv.valid(o, rv.schema(rc.SCHEMA)['$defs']['run'], rc.SCHEMA):
            self.problems.append(f'{self.name}: the outcome does not follow its format: {o}')
        return code, o, message

    def test(self, what, p, result, reason='', code=None, **more):
        """Run, and compare the result of the first test case."""
        got, o, message = self.run(p, **more)
        seen = o['entries'][0]['tests'][0] if o and o['entries'] else {'result': message or 'nothing ran', 'reason': ''}
        self.expect(what, (seen['result'], reason in seen['reason']), (result, True))
        if reason not in seen['reason']:
            self.problems.append(f"{self.name}: {what}: the reason is {seen['reason']!r}")
        self.expect(what + ', exit code', got, (0 if result == 'PASSED' else 1) if code is None else code)
        return o

    def which(self, what, p, counts, stops, code, ran=(), **more):
        """Run, and compare which plan counts, whether it stops the change, and the entries as (id, counts)."""
        got, o, message = self.run(p, **more)
        seen = (o['plan']['counts'], o['plan']['stops_the_change'], got, [(e['id'], e['counts']) for e in o['entries']]) if o else message
        self.expect(what, seen, (counts, stops, code, list(ran)))
        return o


# ---------- "Which plan counts" ----------

@case
def unchanged_plan(c):
    o = c.which('the approved plan of the main branch', c.project(plan()), 'main branch', False, 0, [('unit', True)])
    c.expect('its approval is named', (o['plan']['approval_id'], o['plan']['sha256']), ('APR-000', t.files_hash(plan())))
    p = c.project(plan(), 'x\n' + line(plan()) + '\ny')
    c.which('the line stands between others', p, 'main branch', False, 0, [('unit', True)])
    # F25: a plan that came to the main branch without an approval does not count in the next change, and does not stop it
    for what, words in (('no line', 'x'), ('the line in a sentence', 'Approves ' + line(plan())), ('a space at the end', line(plan()) + ' '), ('another hash', line(plan(entry('other')))),
                        ('capitals', line(plan()).replace('sha256', 'SHA256')), ('the line for a removal', 'check-plan removed')):
        c.which(f'F25, {what}', c.project(plan(), words), 'none', False, 1)
    p = c.project(plan(), 'x')
    p.commit(t.approval('APR-001', [TASK], line(plan())))
    c.which('F25, approved only now, in the change', p, 'none', False, 1)
    bad = plan(entry(), entry('more', proves=None))
    o = c.which('an approved plan on the main branch that is not valid', c.project(bad), 'none', False, 1)
    c.expect('the problem is named', o['plan']['problems'], ['a test case is named more than once'])
    p = c.project(plan())
    p.git('checkout', '-q', 'main')
    p.commit({f'{REG}/tasks/TASK-007.json': t.task(id='TASK-007', authors=[OWNER])})
    p.git('checkout', '-q', '-b', 'next')
    c.which('on the main branch, the approver is an author of another task', p, 'main branch', False, 0, [('unit', True)])
    p = c.project(plan())
    p.git('checkout', '-q', 'main')
    p.commit({f'{REG}/tasks/TASK-000.json': t.task(id='TASK-000', authors=['x'], author='x, ' + OWNER)})
    p.git('checkout', '-q', '-b', 'next')
    c.which('on the main branch, the approver is an author of the task', p, 'none', False, 1)
    p = c.project(plan())
    p.commit({f'{REG}/tasks/TASK-000.json': t.task(id='TASK-000', authors=['earlier author', OWNER])})
    c.which('the change names the approver as an author of the old task', p, 'main branch', False, 0, [('unit', True)])
    p = c.project(plan())
    p.commit({APP: None})
    p.commit({f'{REG}/approvals/APR-000.json': None})
    c.which('the change removes the approval of the main branch', p, 'main branch', False, 0, [('unit', True)])


@case
def approval_on_main(c):
    """It must have been valid when the plan or the approval came to the main branch, whichever was later."""
    def made(start, end, plan_at, approval_at, who=None, merge=False):
        p = t.Project(c.path('p'), None)
        at = lambda day: {'env': {**os.environ, 'GIT_COMMITTER_DATE': f'{day}T12:00:00Z', 'GIT_AUTHOR_DATE': '2001-01-01T00:00:00Z'}}

        def commit(files, day):
            for rel, body in files.items():
                os.makedirs(os.path.dirname(os.path.join(p.root, rel)), exist_ok=True)
                with open(os.path.join(p.root, rel), 'w') as f:
                    f.write(body if isinstance(body, str) else t.text_of(body))
            p.git('add', '-A')
            p.git('commit', '-q', '-m', 'x', **at(day))
        commit({APP: 'x', 'tool.py': TOOL, '.gitignore': 'out/\ndo/\n'}, '2020-01-01')
        a = t.approval('APR-000', ['TASK-000'], line(plan()), start=start, end=end)
        a[f'{REG}/approvals/APR-000.json']['approver'] = who or OWNER
        parts = [(plan_at, {rc.PLAN: plan(), f'{REG}/tasks/TASK-000.json': t.task(id='TASK-000')}), (approval_at, a)]
        if merge:
            p.git('checkout', '-q', '-b', 'side')
        for day, files in sorted(parts, key=lambda x: x[0]):
            commit(files, day)
        if merge:
            p.git('checkout', '-q', 'main')
            p.git('merge', '-q', '--no-ff', '-m', 'x', 'side', **at(merge))
        for d in ('out', 'do'):
            os.makedirs(os.path.join(p.root, d))
        c.does(p)
        return p
    for what, args, good in (
            ('both inside', ('2020-02-01', '2020-04-01', '2020-02-10', '2020-03-01'), True),
            ('ended since, on the last day', ('2020-02-01', '2020-03-01', '2020-02-10', '2020-03-01'), True),
            ('the approval came too late', ('2020-02-01', '2020-02-28', '2020-02-10', '2020-03-01'), False),
            ('the plan came too late', ('2020-02-01', '2020-02-28', '2020-03-01', '2020-02-10'), False),
            ('the plan was first, before the start', ('2020-02-15', '2020-04-01', '2020-02-10', '2020-03-01'), True),
            ('not valid yet', ('2020-05-01', '2020-06-01', '2020-02-10', '2020-03-01'), False),
            ('from the author of that change', ('2020-02-01', '2020-04-01', '2020-02-10', '2020-03-01', AUTHOR), False),
            ('merged in time', ('2020-02-01', '2020-04-01', '2020-01-10', '2020-01-11', None, '2020-03-01'), True),
            ('merged too late', ('2020-02-01', '2020-04-01', '2020-02-10', '2020-03-01', None, '2020-05-01'), False)):
        p = made(*args)
        c.which(what, p, 'main branch' if good else 'none', False, 0 if good else 1, [('unit', True)] if good else [], base=None)


@case
def f10_changed_plan(c):
    new = plan(entry(), entry('more', tests=[{'test_case': 'TC-TWO', 'name': 'one'}], proves=[{'rule_id': RULE, 'test_case': 'TC-TWO'}]))

    def changed(on_main, to, *files, conditions=None):
        p = c.project(on_main, conditions)
        c.does(p, name='more')
        p.commit({rc.PLAN: to})
        for f in files:
            p.commit(f)
        return p
    ok = lambda **more: t.approval('APR-001', [TASK], line(new), **more)
    both, old_only = [('unit', True), ('more', True)], [('unit', True), ('more', False)]
    o = c.which('F10, with an approval', changed(plan(), new, ok()), 'this change', False, 0, both)
    c.expect('its approval is named', (o['plan']['approval_id'], o['plan']['sha256']), ('APR-001', t.files_hash(new)))
    c.which('F10, without one', changed(plan(), new), 'main branch', True, 1, old_only)
    c.which('F10, the hash in a sentence', changed(plan(), new, t.approval('APR-001', [TASK], 'I looked at ' + line(new))), 'main branch', True, 1, old_only)
    p = changed(plan(), new)
    o = c.which('F10, the plan that counts is named', p, 'main branch', True, 1, old_only)
    c.expect('by its own hash', (o['plan']['approval_id'], o['plan']['sha256']), ('APR-000', t.files_hash(plan())))
    p = c.project(plan())
    p.git('checkout', '-q', 'main')
    p.commit({rc.PLAN: None})
    p.git('checkout', '-q', 'work')
    c.which('the main branch has moved on since', p, 'main branch', False, 0, [('unit', True)])
    o = c.which('F10, no plan at all', c.project(), 'none', False, 1)
    c.expect('that is not a problem of a plan', (o['plan']['problems'], o['plan']['reason']), ([], 'the main branch has no check plan'))
    c.which('the first plan, with an approval', changed(None, new, ok()), 'this change', False, 0, both)
    c.which('the first plan, without one', changed(None, new), 'none', True, 1, [('unit', False), ('more', False)])
    c.which('the plan of the main branch has no approval either', changed(plan(), new, conditions='x'), 'none', True, 1, [('unit', False), ('more', False)])
    for what, a in (('ended', ok(end='2026-12-30T11:00:00Z')), ('not valid yet', ok(start='2026-12-30T13:00:00Z')), ('for a task that is not of the change', t.approval('APR-001', ['TASK-000'], line(new)))):
        c.which('an approval ' + what, changed(plan(), new, a), 'main branch', True, 1, old_only)
    by_author = ok()
    by_author[f'{REG}/approvals/APR-001.json']['approver'] = AUTHOR.upper()
    c.which('an approval of an author', changed(plan(), new, by_author), 'main branch', True, 1, old_only)
    p = changed(plan(), new, ok(), {f'{REG}/tasks/TASK-009.json': t.task(id='TASK-009', authors=[OWNER])})
    c.which('the approver is an author of another task of the change', p, 'main branch', True, 1, old_only)
    p = changed(plan(), plan(entry(time_limit=19)))
    c.which('an entry altered: the old one counts, the new one is shown', p, 'main branch', True, 1, [('unit', True), ('unit', False)])
    c.expect('each has its own output', len(os.listdir(os.path.join(c.last, 'output'))), 2)
    bad = plan(entry(environment='production'))
    o = c.which('an approved plan that is not valid', changed(plan(), bad, t.approval('APR-001', [TASK], line(bad))), 'main branch', True, 1, [('unit', True)])
    c.expect('the problem is named', o['plan']['problems'], ['it does not follow its format (K120)'])
    twice = plan(entry(), entry('more', proves=None))
    o = c.which('nothing of a plan that is not valid is run', changed(None, twice, t.approval('APR-001', [TASK], line(twice))), 'none', True, 1)
    c.expect('the problem is named', o['plan']['problems'], ['a test case is named more than once'])
    p = c.project(plan())
    os.chmod(os.path.join(p.root, rc.PLAN), 0o755)
    p.commit()
    c.which('only the mode of the file is different', p, 'main branch', False, 0, [('unit', True)])
    p = changed(plan(), new, ok())
    p.commit({rc.PLAN: plan()})
    c.which('altered and altered back', p, 'main branch', False, 0, [('unit', True)])


@case
def removed_plan(c):
    def removed(*files, on_main=plan()):
        p = c.project(on_main)
        p.commit({rc.PLAN: None})
        for f in files:
            p.commit(f)
        return p
    ok = lambda words='check-plan removed', scope=(TASK,), **more: t.approval('APR-001', list(scope), words, **more)
    c.which('with the exact line', removed(ok('x\ncheck-plan removed')), 'none', False, 1)
    kept = 'main branch', True, 1, [('unit', True)]
    c.which('without an approval', removed(), *kept)
    for what, a in (('the line in a sentence', ok('The check-plan removed')), ('a line with a full stop', ok('check-plan removed.')), ('the hash of the plan', ok(line(plan()))), ('another task', ok(scope=['TASK-000'])),
                    ('ended', ok(end='2026-12-30T11:00:00Z')), ('not valid yet', ok(start='2026-12-30T13:00:00Z'))):
        c.which(what, removed(a), *kept)
    by_author = ok()
    by_author[f'{REG}/approvals/APR-001.json']['approver'] = AUTHOR
    c.which('approved by an author', removed(by_author), *kept)


@case
def plan_that_is_a_link(c):
    p = c.project(plan())
    os.remove(os.path.join(p.root, rc.PLAN))
    os.symlink('/etc/hostname', os.path.join(p.root, rc.PLAN))
    p.git('add', '-A')
    p.git('commit', '-q', '-m', 'x')
    o = c.which('a link in place of the plan', p, 'main branch', True, 1, [('unit', True)])
    c.expect('the problem is named', o['plan']['problems'], ['it is not a regular file'])
    p.git('checkout', '-q', '-B', 'main')
    p.git('checkout', '-q', '-b', 'next')
    p.commit({APP: 'next\n'})
    c.which('it is on the main branch already', p, 'none', False, 1)
    p.commit({rc.PLAN: None})
    c.which('the change removes the link', p, 'none', True, 1)


# ---------- what a plan may say ----------

@case
def f11_plan_rules(c):
    rules = rc.tested_rules()
    problems = lambda p: rc.read_plan(t.text_of(p).encode(), rules)[1]
    c.expect('a good plan', problems(plan()), [])
    c.expect('its entries', rc.read_plan(t.text_of(plan()).encode(), rules)[0], plan()['entries'])
    wrong = lambda what, word, *entries: c.expect(f'{what}: {problems(plan(*entries))}', [word in x for x in problems(plan(*entries))], [True])
    two = {'tests': [{'test_case': 'TC-TWO', 'name': 'x'}], 'proves': None}
    wrong('F11, a rule without a named test case', 'not one of its test cases', entry(proves=[{'rule_id': RULE, 'test_case': 'TC-TWO'}]))
    wrong('F11, the test case of another entry', 'not one of its test cases', entry(proves=[{'rule_id': RULE, 'test_case': 'TC-TWO'}]), entry('b', **two))
    wrong('F11, no test case at all', 'not one of its test cases', entry(tests=None))
    wrong('F11, an automatic check', 'format', entry(proves=[{**PAIR[0], 'proof': 'automatic check'}]))
    wrong('F11, a rule that no test shows', 'not a proof of GOV-SSOT-002', entry(proves=[{'rule_id': 'GOV-SSOT-002', 'test_case': 'TC-ONE'}]))
    wrong('a rule that does not exist', 'not a proof of SEC-AUTHN-999', entry(proves=[{'rule_id': 'SEC-AUTHN-999', 'test_case': 'TC-ONE'}]))
    c.expect('a rule that also needs a test', 'SEC-AUTHZ-005' in rules)
    c.expect('a recommended rule with a test', any(r['rule_id'] in rules for r in rc.rr.load_policy('SHOULD')[2]))
    wrong('test cases without a report', 'need a report', entry(report=None))
    wrong('test cases without a report and without a rule', 'need a report', entry(report=None, proves=None))
    wrong('a very long id', 'format', entry('a' * 101))
    wrong('the same id twice', 'the same id', entry(), entry(**two))
    wrong('the same test case twice', 'more than once', entry(), entry('b', proves=None))
    wrong('F20, production', 'format', entry(environment='production'))
    for name in ('SERVICE_TOKEN', 'my_secret', 'API_KEY', 'DB_PASSWORD', 'DB_PASS', 'GITHUB_PAT', 'NPM_AUTH', 'SENTRY_DSN', 'SESSION_COOKIE', 'CREDENTIALS', 'MYSQL_PWD', 'SSHPASS', 'PGPASS', 'CI_JOB_JWT', 'BEARER'):
        wrong(f'F20, the variable {name}', 'credential', entry(variables=[name]))
    for more in ([SECRET], ['--token=abc'], ['--api-key', 'abc'], ['PASSWORD=abc'], ['postgres://me:word@host/db'], ['--db-password', 'abc'], ['--db-pass', 'abc'], ['db.pass=abc'], ['SECRET_KEY=abc'], ['DB_PASS=abc'], ['GITHUB_PAT=abc'], ['MYSQL_PWD=abc'],
                 ['--key', 'abc'], ['--access-key=abc'], ['--auth', 'abc'], ['-Dsonar.token=abc'], ['passphrase: abc'], ['-H', 'Authorization: Bearer abcdef'], ['https://host/?api_key=abc'], ['--env=TOKEN=abc'], ['--env=PASS=abc'], ['--define=JWT=abc'], ['A=b', 'x=y,SECRET = abc'], ['X-Api-Key:abc'], ['password: abc']):
        wrong(f'F20, the argument {more[0][:12]}', 'credential', entry(command=['x', *more]))
    for good in (['PATH', 'HOME', 'NODE_ENV', 'PATTERN', 'COMPASS', 'AUTHOR', 'PWD', 'KEYBOARD'],):
        c.expect('variables that hold no credential', problems(plan(entry(variables=good))), [])
    for good in ('tests/test_auth.py::test_login', 'tests/test_x.py::TestToken::test_y', ':auth:test', 'auth:test', 'auth: refuses a wrong password', '--key=', 'a==b'):
        c.expect(f'an argument that holds no credential: {good}', problems(plan(entry(command=['x', good]))), [])
    began = time.monotonic()
    for long in ('a' * 200_000, '=' * 200_000, 'a=' * 100_000, 'a' + ' ' * 200_000, 'token' * 40_000, 'a.' * 100_000):
        problems(plan(entry(command=['x', long])))
    c.expect('long arguments take no long time', time.monotonic() - began < 10)
    for line_ in (['bash', '-c', 'x'], ['/bin/sh', '-ec', 'x'], ['env', 'bash', '-cx', 'x'], ['bash', '-o', 'pipefail', '-c', 'x'], ['npx', '-c', 'x'], ['npx', '--yes', '--call', 'x'], ['npm', 'exec', '--call=x'], ['npm', 'exec', '-c', 'x'], ['npx', '-p', 'a', '-c', 'x'], ['npx', '--package', 'a', '-c', 'x'],
                  ['npm', '--prefix', 'a', 'exec', '-c', 'x'], ['pnpm', '-c', 'exec', 'a && b'], ['pnpm', '--dir', 'a', 'dlx', '--shell-mode', 'x'], ['env', '-S', 'bash -c x'], ['env', '-u', 'A', '--split-string=x'],
                  ['bash', '-eo', 'pipefail', '-c', 'x'], ['bash', '--rcfile', 'f', '-c', 'x'], ['bash', '-p', '-c', 'x'], ['bash', '+e', '-c', 'x']):
        wrong(f'a line for a shell: {line_}', 'shell', entry(command=line_))
    for good in (['bash', 'scripts/test.sh'], ['npx', 'vitest', 'run', '-c', 'vitest.config.ts'], ['npm', 'run', 'test', '--', '-c', 'x'], ['x', '--token', '--other'], ['x', '-t', 'refuses an old token'], ['./sh.py', '-c'], ['bash', 'test.sh', '-c', 'x'], ['bash', 'scripts/run.sh', '-ci'], ['bash', '--', '-c', 'x'],
                 ['npm', 'test', '-c', 'x'], ['npx', '--', 'vitest', '-c', 'x'], ['npm', 'exec', 'vitest', '-c', 'x'], ['env', 'A=b', 'prog', '-S'], ['npx', 'vitest', '--outputFile=out/unit.xml', 'http://localhost:3000']):
        c.expect(f'a command: {good}', problems(plan(entry(command=good))), [])
    for what, data in (('not JSON', b'{'), ('a key twice', b'{"entries": [], "entries": []}'), ('not UTF-8', b'\xff'), ('nested too deep', b'[' * 200000)):
        c.expect(what, rc.read_plan(data, rules), ([], ['it cannot be read as JSON']))
    c.expect('a file of the wrong kind', rc.read_plan(b'[]', rules), ([], ['it does not follow its format (K120)']))


# ---------- "Running" ----------

def pid_text(p):
    with open(os.path.join(p.root, 'out', 'pid')) as f:
        return f.read()


def report_of(*tests):
    return '<testsuite>' + ''.join(f'<testcase name="{n}">{inner}</testcase>' for n, inner in tests) + '</testsuite>'


@case
def results(c):
    p = c.project(plan())
    o = c.test('it passed', p, 'PASSED')
    c.expect('the command passed', (o['entries'][0]['result'], o['entries'][0]['exit_code'], o['entries'][0]['reason']), ('PASSED', 0, ''))
    fail, skip = '<failure message="x"/>', '<skipped/>'
    for what, tests, body, result, reason in (
            ('it failed', [('one', fail)], 'sys.exit(1)', 'FAILED', 'failed'),
            ('it failed, but the exit code is 0', [('one', fail)], '', 'FAILED', 'failed'),
            ('it stopped with an error', [('one', '<error/>')], 'sys.exit(1)', 'FAILED', 'failed'),
            ('twice, one failed', [('one', ''), ('one', fail), ('one', '')], '', 'FAILED', 'failed'),
            ('twice, both passed', [('one', ''), ('one', '')], '', 'PASSED', ''),
            ('twice, one skipped', [('one', skip), ('one', '')], '', 'NOT_RUN', 'skipped'),
            ('F12, skipped', [('one', skip)], '', 'NOT_RUN', 'skipped'),
            ('F12, renamed', [('one more', ''), ('One', '')], '', 'NOT_RUN', 'not in the report'),
            ('F12, no test ran', [], '', 'NOT_RUN', 'not in the report'),
            ('it passed after it failed', [('one', '<flakyFailure/>')], '', 'FAILED', 'failed'),
            ('twice, one skipped and one with something that is not known', [('one', '<timeout/>'), ('one', skip)], '', 'NOT_RUN', 'skipped'),
            ('it holds something that is not known', [('one', '<timeout/>')], '', 'INCONCLUSIVE', 'not known'),
            ('another test failed', [('one', ''), ('two', fail)], 'sys.exit(1)', 'INCONCLUSIVE', 'exit code is 1'),
            ('another test failed, and the exit code is 0', [('one', ''), ('two', fail)], '', 'PASSED', '')):
        c.does(p, body, report_of(*tests))
        c.test(what, p, result, reason)
    c.does(p, 'os.kill(os.getpid(), signal.SIGKILL)')
    o = c.test('F13, it crashed', p, 'INCONCLUSIVE', 'signal 9')
    c.expect('the command crashed', (o['entries'][0]['result'], o['entries'][0]['exit_code']), ('INCONCLUSIVE', None))
    c.does(p, 'os.kill(os.getpid(), signal.SIGKILL)', report_of(('one', fail)))
    c.test('it failed, then crashed', p, 'FAILED', 'failed')
    c.does(p, 'sys.exit(3)')
    o = c.test('only the command failed', p, 'INCONCLUSIVE', 'exit code is 3')
    c.expect('the command failed', (o['entries'][0]['result'], o['entries'][0]['reason']), ('FAILED', 'exit code 3'))
    p = c.project(plan(entry(tests=[{'test_case': 'TC-ONE', 'name': 'one', 'classname': 'a.test'}])))
    for what, classes, result in (('the file is right', 'a.test', 'PASSED'), ('another file has a test of that name', 'b.test', 'NOT_RUN')):
        c.does(p, report=f'<testsuite><testcase classname="{classes}" name="one"/></testsuite>')
        c.test('classname, ' + what, p, result)
    c.does(p, report=report_of(('one', '')))
    c.test('classname, the report has none', p, 'NOT_RUN')


@case
def f12_report(c):
    p = c.project(plan())
    report = os.path.join(p.root, 'out', 'unit.xml')
    c.does(p, report=None)
    c.test('F12, no report', p, 'INCONCLUSIVE', 'wrote no report')
    # a report that was there before says nothing, also when the command alters its times or writes a new one
    old = "import shutil; open('out/ran', 'w')\n"
    for what, body, written in (('is left', '', None), ('gets another mode', "os.chmod('out/unit.xml', 0o600)", None), ('gets a new time', "os.utime('out/unit.xml')", None),
                                ('is moved away and back', "os.rename('out/unit.xml', 'out/a'); os.rename('out/a', 'out/unit.xml')", None), ('is written again', '', OK)):
        c.does(p, old + body, written)
        with open(report, 'w') as f:
            f.write(OK)
        o = c.test(f'F12, an old report {what}', p, 'INCONCLUSIVE', 'there already', keep=True)
        c.expect('the command is not started', (o['entries'][0]['result'], o['entries'][0]['exit_code'], os.path.exists(os.path.join(p.root, 'out', 'ran'))), ('INCONCLUSIVE', None, False))
    with open(report, 'w') as f:
        f.write(report_of(('one', '<failure/>')))
    c.test('F12, an old report with a failure', p, 'INCONCLUSIVE', 'there already', keep=True)
    os.remove(report)
    os.symlink('nothing', report)
    c.test('F12, a link that leads nowhere', p, 'INCONCLUSIVE', 'there already', keep=True)
    os.remove(report)
    q = c.project(plan(entry(), entry('more', report='out/unit.xml', tests=[{'test_case': 'TC-TWO', 'name': 'one'}], proves=None)))
    c.does(q, report=None, name='more')
    o = c.test('F12, two entries with the same report', q, 'PASSED', code=1)
    c.expect('the second one gets nothing from it', o['entries'][1]['tests'][0]['result'], 'INCONCLUSIVE')
    c.does(p, "os.remove('out/unit.xml')")
    c.test('F12, the report is deleted', p, 'INCONCLUSIVE', 'wrote no report')
    c.does(p)
    c.test('a new report', p, 'PASSED')
    outside = c.path('elsewhere.xml')
    with open(outside, 'w') as f:
        f.write(OK)
    c.does(p, f"os.remove('out/unit.xml'); os.symlink({outside!r}, 'out/unit.xml')")
    c.test('a link to a file outside', p, 'INCONCLUSIVE', 'outside the project')
    c.does(p, "open('out/b.xml', 'w').write(" + repr(OK) + "); os.symlink('b.xml', 'out/unit.xml')", None)
    c.test('a link to a file inside', p, 'INCONCLUSIVE', 'cannot be read')
    c.does(p, "os.mkfifo('out/unit.xml')", None)
    c.test('a pipe', p, 'INCONCLUSIVE', 'cannot be read')
    c.does(p, "os.mkdir('out/unit.xml')", None)
    c.test('a folder', p, 'INCONCLUSIVE', 'cannot be read')
    c.does(p, "open('out/unit.xml', 'w').truncate(20_000_001)", None)
    c.test('a very large file', p, 'INCONCLUSIVE', 'too large')
    c.does(p, report='<testsuite><testcase name="one"/>')
    c.test('half a report', p, 'INCONCLUSIVE', 'not well-formed')


@case
def report_as_untrusted_input(c):
    def refused(what, data, word):
        try:
            seen = rc.read_report(data)
        except ValueError as e:
            seen = word in str(e) or str(e)
        c.expect(what, seen)
    refused('entities', b'<!DOCTYPE x [<!ENTITY a "one">]><testsuite><testcase name="&a;"/></testsuite>', 'document type')
    refused('a file named in the report', b'<!DOCTYPE x SYSTEM "file:///etc/passwd"><testsuite/>', 'document type')
    refused('another kind of document', b'<html><testcase name="one"/></html>', 'not a JUnit')
    refused('nested too deep', b'<testsuite>' * 101, 'nested')
    refused('an unknown encoding', b'<?xml version="1.0" encoding="x-none"?><testsuite/>', 'well-formed')
    refused('an attribute twice', b'<testsuite><testcase name="a" name="one"/></testsuite>', 'well-formed')
    refused('nothing', b'', 'well-formed')
    read = lambda inner: [(name, state) for name, _, state in rc.read_report(f'<testsuites xmlns:x="u"><testsuite>{inner}</testsuite></testsuites>'.encode())]
    for what, inner, seen in (
            ('attributes that say passed', '<testcase name="one" status="run" result="completed"/><testcase name="b" status="Passed"/>', [('one', 'passed'), ('b', 'passed')]),
            ('attributes that say failed', '<testcase name="one" status="failed"/><testcase name="b" result="error"/>', [('one', 'failed'), ('b', 'failed')]),
            ('attributes that say it did not run', '<testcase name="one" status="notrun"/><testcase name="b" result="suppressed"/>', [('one', 'skipped'), ('b', 'skipped')]),
            ('attributes that say skipped', '<testcase name="one" status="skipped"/><testcase name="b" result="disabled"/>', [('one', 'skipped'), ('b', 'skipped')]),
            ('attributes that say two things', '<testcase name="one" status="failed" result="completed"/>', [('one', 'failed')]),
            ('something that is not known', '<testcase name="one"><timeout/></testcase><testcase name="b"><timeout/><failure/></testcase>', [('one', 'unclear'), ('b', 'failed')]),
            ('properties', '<testcase name="one"><properties><property name="a" value="b"/></properties></testcase>', [('one', 'passed')]),
            ('failed and skipped', '<testcase name="one"><failure/><skipped/></testcase><testcase name="b"><skipped/><error/></testcase>', [('one', 'failed'), ('b', 'failed')]),
            ('with a prefix', '<x:testcase name="one"><x:failure/></x:testcase>', [('one', 'failed')]),
            ('printed text', '<testcase name="one"><system-out>failure</system-out><system-err>x</system-err></testcase>', [('one', 'passed')]),
            ('a failure outside a test', '<testcase name="one"/><failure/>', [('one', 'passed')]),
            ('a failure deeper inside', '<testcase name="one"><x><failure/></x></testcase>', [('one', 'failed')]),
            ('a test without a name', '<testcase/>', [(None, 'passed')]),
            ('signs written as codes', '<testcase name="a &lt; b &#x3E; c"/>', [('a < b > c', 'passed')])):
        c.expect(what, read(inner), seen)


@case
def f13_time_and_leftovers(c):
    p = c.project(plan(entry(time_limit=1)))
    alive = lambda pid: os.path.exists(f'/proc/{pid}') and ') Z ' not in open(f'/proc/{pid}/stat').read()
    child = "c = subprocess.Popen(['sleep', '60']); open('out/pid', 'w').write(str(c.pid))\n"

    pid = lambda: int(pid_text(p))
    began = time.monotonic()
    c.does(p, child + 'time.sleep(60)')
    o = c.test('F13, it hangs', p, 'INCONCLUSIVE', 'stopped after 1 seconds')
    c.expect('the command was stopped', (o['entries'][0]['result'], o['entries'][0]['exit_code']), ('INCONCLUSIVE', None))
    c.expect('how long it took', (1 <= o['entries'][0]['seconds'] < 15, o['started_at'] < o['ended_at']), (True, True))
    c.expect('what it started is stopped too', alive(pid()), False)
    c.does(p, child)
    c.test('it leaves a program running', p, 'PASSED')
    c.expect('that program is stopped', alive(pid()), False)
    c.expect('neither waits for the program', time.monotonic() - began < 15)
    kill, rc.KILL_TIME = os.killpg, 0.2

    def forbidden(*_):
        raise PermissionError
    os.killpg = forbidden
    c.does(p, "open('out/pid', 'w').write(str(os.getpid())); os.close(1); os.close(2); time.sleep(60)")
    c.test('it hangs and cannot be killed', p, 'INCONCLUSIVE', 'could not be killed')
    os.killpg = kill
    os.kill(pid(), 9)
    p = c.project(plan())
    c.does(p, child + 'time.sleep(60)')
    o = subprocess.Popen([sys.executable, '-I', RUNNER, p.root, '--base', 'main', '--output', c.path('out')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while not (os.path.exists(os.path.join(p.root, 'out', 'pid')) and pid_text(p)) and time.monotonic() - began < 40:
        time.sleep(0.05)
    o.terminate()
    c.expect('the runner itself is stopped', o.wait(20), 2)
    c.expect('and what it started', alive(pid()), False)


@case
def f13_output(c):
    p = c.project(plan())
    stored = lambda: open(os.path.join(c.last, 'output', '01-unit.txt'), encoding='utf-8').read()
    key = '-----BEGIN PRIV' + 'ATE KEY-----'
    c.does(p, f"""
print('before', {SECRET!r}, 'after')
print('split \\x1b[31m{SECRET[:8]}\\x1b[0m{SECRET[8:]}')
print({key!r} + '\\nMIIabc\\nMIIdef\\n' + {key.replace('BEGIN', 'END')!r} + '\\nafter the key')
print('postgres://me:hunter2word@host/db', file=sys.stderr)
print({key!r} + '\\nMIIghi')""")
    o = c.test('F13, it prints a secret', p, 'PASSED')
    text = stored()
    c.expect('F13, the secret is hidden', [x for x in (SECRET, SECRET[8:], 'MIIabc', 'MIIdef', 'MIIghi', 'hunter2word') if x in text], [])
    c.expect('the rest is kept', all(x in text for x in ('before ' + rc.HIDDEN, 'after', 'after the key', 'postgres')))
    out = o['entries'][0]['output']
    c.expect('the output has its hash', (out['file'], out['sha256'], out['cut']), ('output/01-unit.txt', t.files_hash(text), False))
    c.expect('no secret in the outcomes', SECRET in json.dumps(o), False)
    n = rc.MAX_OUTPUT + rc.MARGIN - 10
    c.does(p, f"print('x' * {n - 1} + ' ' + {SECRET!r} + 'y' * 100000)")
    o = c.test('a very long output', p, 'PASSED')
    text = stored()
    c.expect('it is cut, and a secret at the cut is not half there', (o['entries'][0]['output']['cut'], SECRET[:6] in text, 900_000 < len(text) <= rc.MAX_OUTPUT), (True, False, True))
    p.commit({'x-' + SECRET: 'x'})
    c.does(p, f"open('x-{SECRET}', 'w').write('y')")
    o = c.test('a secret in a file name', p, 'INCONCLUSIVE', 'secret')
    c.expect('it is not in the stored outcomes', SECRET in open(os.path.join(c.last, 'run.json')).read(), False)


@case
def f14_no_shell(c):
    words = ['; touch out/a', '$(touch out/b)', '`touch out/c`', '| touch out/d', '&& touch out/e', '> out/f', '*', '$HOME', 'a b', "'", '"', '\n', '~']
    p = c.project(plan(entry(command=[sys.executable, 'tool.py', 'unit', *words])))
    c.does(p, "import json; open('out/seen', 'w').write(json.dumps(sys.argv[2:]))")
    c.test('F14, signs of a shell in the arguments', p, 'PASSED')
    with open(os.path.join(p.root, 'out', 'seen')) as f:
        c.expect('F14, they arrive as they are', json.load(f), words)
    c.expect('F14, nothing else ran', sorted(os.listdir(os.path.join(p.root, 'out'))), ['seen', 'unit.xml'])
    strange = 'out/a;touch b $(touch c) `d`.xml'
    p = c.project(plan(entry(report=strange)))
    c.does(p, f'open({strange!r}, "w").write({OK!r})', None)
    c.test('F14, signs of a shell in a file name', p, 'PASSED')
    c.expect('F14, still nothing else', sorted(os.listdir(os.path.join(p.root, 'out'))), [strange[4:]])
    p = c.project(plan(entry(command=['echo hello; true'])))
    c.test('F14, a line as the program', p, 'INCONCLUSIVE', 'not found')


@case
def starting(c):
    p = c.project(plan(entry(command=['no-such-program-anywhere'])))
    o = c.test('F13, the program does not exist', p, 'INCONCLUSIVE', 'not found')
    c.expect('the command did not run', (o['entries'][0]['result'], o['entries'][0]['exit_code']), ('INCONCLUSIVE', None))
    c.test('the program cannot be run', c.project(plan(entry(command=['./tool.py']))), 'INCONCLUSIVE', 'could not be started')
    p = c.project(plan(entry(variables=['PATH', 'CHECK_ONE', 'CHECK_UNSET'])))
    c.does(p, "open('out/env', 'w').write(repr(sorted(k for k in os.environ if k != 'LC_CTYPE')) + repr(sys.stdin.read()) + os.getcwd())")
    os.environ.update(CHECK_ONE='a value', CHECK_TWO='x')
    os.environ.pop('CHECK_UNSET', None)
    o = c.test('variables', p, 'PASSED')
    with open(os.path.join(p.root, 'out', 'env')) as f:
        c.expect('only the named ones, no input, in the folder of the project', f.read(), "['CHECK_ONE', 'PATH']''" + p.root)
    c.expect('one that is not set is named', o['entries'][0]['reason'], 'not set: CHECK_UNSET')
    for value in (SECRET, 'postgres://me:word@host/db'):
        os.environ['CHECK_ONE'] = value
        shutil.rmtree(os.path.join(p.root, 'out'))
        os.makedirs(os.path.join(p.root, 'out'))
        o = c.test('a credential in a variable', p, 'INCONCLUSIVE', 'looks like a credential')
        c.expect('the command is not started', (os.listdir(os.path.join(p.root, 'out')), value in json.dumps(o)), ([], False))
    del os.environ['CHECK_ONE'], os.environ['CHECK_TWO']


@case
def files_of_the_commit(c):
    second = entry('more', tests=[{'test_case': 'TC-TWO', 'name': 'one'}], proves=None)
    p = c.project(plan(entry(), second))
    c.does(p, name='more')
    for what, body in (('changes a file', f"open({APP!r}, 'a').write('x')"), ('removes a file', f'os.remove({APP!r})'),
                       ('makes a commit', "subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', 'commit', '-q', '--allow-empty', '-m', 'x'], check=True)")):
        c.does(p, body)
        o = c.test(f'the command {what}', p, 'INCONCLUSIVE', 'not as in the commit')
        c.expect(f'after a command that {what}', [e['result'] for e in o['entries']] + [o['entries'][1]['tests'][0]['result']], ['INCONCLUSIVE'] * 3)
        p.git('reset', '-q', '--hard', 'HEAD~1' if 'commit' in what else 'HEAD')
    c.does(p, f"open({APP!r}, 'a').write('x')")
    c.does(p, f"open({APP!r}, 'w').write('one\\ntwo\\n')", name='more')
    o = c.test('a later command puts the file back', p, 'INCONCLUSIVE', 'not as in the commit')
    c.expect('the later one is not believed either', o['entries'][1]['tests'][0]['result'], 'INCONCLUSIVE')
    c.does(p, name='more')
    c.does(p, f"open({APP!r}, 'a').write('x')", report_of(('one', '<failure/>')))
    c.test('it changes a file and fails', p, 'FAILED', 'failed')
    p.git('checkout', '-q', '.')
    c.does(p, 'open("new.txt", "w").write("x")')
    c.test('it makes a new file', p, 'PASSED')
    os.remove(os.path.join(p.root, 'new.txt'))


@case
def stages_and_exit_code(c):
    release = entry('more', stage='release', environment='staging', tests=[{'test_case': 'TC-TWO', 'name': 'one'}], proves=None)
    p = c.project(plan(entry(), release, {'id': 'lint', 'command': [sys.executable, 'tool.py', 'lint'], 'stage': 'change', 'environment': 'test', 'time_limit': 20}))
    c.does(p, name='more')
    c.does(p, name='lint', report=None)
    o = c.which('the stage "change"', p, 'main branch', False, 0, [('unit', True), ('lint', True)])
    c.expect('an entry without tests', (o['entries'][1]['tests'], o['entries'][1]['environment'], o['stage']), ([], 'test', 'change'))
    o = c.which('the stage "release"', p, 'main branch', False, 0, [('more', True)], stage='release')
    c.expect('its environment', (o['entries'][0]['environment'], o['stage']), ('staging', 'release'))
    c.does(p, 'sys.exit(1)', None, 'lint')
    c.which('an entry without tests fails', p, 'main branch', False, 1, [('unit', True), ('lint', True)])
    c.which('no entry for the stage', c.project(plan(release)), 'main branch', False, 1)


# ---------- the folder and the repository ----------

def snapshot(root):
    """Every file, link and folder below, also in .git, with its content and times."""
    out = {}
    for d, folders, files in os.walk(root):
        for n in [*folders, *files]:
            path = os.path.join(d, n)
            s = os.lstat(path)
            out[path] = s.st_mode, s.st_mtime_ns, s.st_size if n in files else 0
    return out


@case
def writes_nothing_into_the_project(c):
    p = c.project(plan(entry(tests=None, report=None, proves=None)))
    c.does(p, report=None)
    before = snapshot(p.root)
    c.which('a run', p, 'main branch', False, 0, [('unit', True)])
    c.expect('the project is as before', {k for k, v in snapshot(p.root).items() ^ before.items()}, set())
    c.expect('the folder', (sorted(os.listdir(c.last)), os.listdir(os.path.join(c.last, 'output')), os.stat(c.last).st_mode & 0o777), (['output', 'run.json'], ['01-unit.txt'], 0o700))
    with open(os.path.join(c.last, 'run.json')) as f:
        o = json.load(f)
    c.expect('what it is about', (o['format'], o['commit'], o['base'], o['stage']), (rc.FORMAT, p.git('rev-parse', 'HEAD'), p.git('rev-parse', 'main'), 'change'))
    code, o, _ = c.run(p, base=None)
    c.expect('without --base there is none', 'base' in o, False)


@case
def output_folder(c):
    p = c.project(plan())
    refused = lambda what, folder, word, root=p.root: c.expect(what, [(code, word in message) for code, _, message in [rc.run(root, folder, 'main', now=NOW)]], [(2, True)])
    for inside in ('', 'new', 'out', '.git/x', 'out/../src'):
        refused(f'inside the repository: {inside}', os.path.join(p.root, inside), 'outside')
    link = c.path('link')
    os.symlink(os.path.join(p.root, 'out'), link)
    refused('a link into the repository', link, 'outside')
    full = c.path('full')
    os.makedirs(full)
    with open(os.path.join(full, 'x'), 'w') as f:
        f.write('x')
    refused('not empty', full, 'not empty')
    c.expect('what was there is kept', os.listdir(full), ['x'])
    refused('a file', os.path.join(full, 'x'), 'cannot be made')
    tree = c.path('tree')
    p.git('worktree', 'add', '-q', '-b', 'other', tree)
    refused('the main checkout, from a linked worktree', os.path.join(p.root, 'x'), 'outside', tree)
    refused('another linked worktree', os.path.join(tree, 'x'), 'outside')
    c.expect('beside a linked worktree', rc.run(tree, c.path('new'), 'main', now=NOW)[0], 1)


@case
def repositories_that_cannot_be_judged(c):
    refused = lambda what, p, word, **more: c.expect(what, [(code, word in message) or message for code, _, message in [c.run(p, **more)]], [(2, True)])
    p = c.project(plan())
    refused('an unknown base', p, 'unknown', base='nothing')
    for what, name in (('a changed file', APP), ('a new file', 'new.txt')):
        with open(os.path.join(p.root, name), 'a') as f:
            f.write('x')
        refused(what, p, 'not committed')
        p.git('checkout', '-q', '.')
        if name != APP:
            os.remove(os.path.join(p.root, name))
    c.test('committed again', p, 'PASSED')
    if os.geteuid():  # root can open every folder
        closed = os.path.join(p.root, 'closed')
        os.mkdir(closed, 0)
        refused('a folder that git cannot open', p, 'git ls-files')
        os.rmdir(closed)
    q = c.project(plan())
    lib = os.path.join(q.root, 'lib')
    subprocess.run(['git', '-c', 'protocol.file.allow=always', 'clone', '-q', p.root, lib], check=True, capture_output=True)
    q.commit({'.gitmodules': '[submodule "lib"]\n\tpath = lib\n\turl = x\n'})
    c.test('a submodule', q, 'PASSED')
    c.does(q, f"open('lib/{APP}', 'a').write('x')")
    c.test('the command changes a file in a submodule', q, 'INCONCLUSIVE', '`lib` is not as in the commit')
    c.does(q)
    refused('a changed file in a submodule', q, 'not committed')
    subprocess.run(['git', '-C', lib, 'checkout', '-q', '.'], check=True)
    c.does(q, "open('lib/new.txt', 'w').write('x')")
    c.test('the command makes a new file in a submodule', q, 'PASSED')
    refused('a new file in a submodule', q, 'not committed')
    os.remove(os.path.join(lib, 'new.txt'))
    in_lib = lambda *args: subprocess.run(['git', '-C', lib, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', *args], check=True, capture_output=True)
    c.does(q, f"subprocess.run(['git', '-C', 'lib', 'update-index', '--assume-unchanged', {APP!r}], check=True); open('lib/{APP}', 'a').write('x')")
    c.test('the command hides the change from git', q, 'INCONCLUSIVE', 'not as in the commit')
    in_lib('update-index', '--no-assume-unchanged', APP)
    in_lib('checkout', '-q', '.')
    # a filter in the configuration of the submodule would run with the whole environment of the runner
    c.does(q, "subprocess.run(['git', '-C', 'lib', 'config', 'filter.x.clean', 'touch ../out/filter; cat'], check=True); open('lib/.git/info/attributes', 'w').write('* filter=x'); os.utime('lib/tool.py')")
    c.test('the command sets a filter', q, 'PASSED')
    c.expect('the filter does not run', os.path.exists(os.path.join(q.root, 'out', 'filter')), False)
    os.remove(os.path.join(lib, '.git', 'info', 'attributes'))
    inner = os.path.join(lib, 'inner')
    subprocess.run(['git', '-c', 'protocol.file.allow=always', 'clone', '-q', p.root, inner], check=True, capture_output=True)
    in_lib('add', 'inner')
    in_lib('commit', '-q', '-m', 'x')
    q.commit()
    c.does(q)
    c.test('a submodule in a submodule', q, 'PASSED')
    c.does(q, f"open('lib/inner/{APP}', 'a').write('x')")
    c.test('the command changes a file in it', q, 'INCONCLUSIVE', 'not as in the commit')
    c.does(q, "open('lib/.git/index', 'w').write('x')")
    subprocess.run(['git', '-C', inner, 'checkout', '-q', '.'], check=True)
    c.test('the command breaks a submodule', q, 'INCONCLUSIVE', 'not as in the commit')
    q = c.project(plan())
    os.mkdir(os.path.join(q.root, 'lib'))
    q.git('update-index', '--add', '--cacheinfo', '160000,' + '1' * 40 + ',lib')
    q.git('commit', '-q', '-m', 'x')
    c.test('a submodule that is not checked out', q, 'PASSED')
    before, rc.rr.TIME_LIMIT = rc.rr.TIME_LIMIT, 0.001
    refused('it takes too long', p, 'time limit')
    rc.rr.TIME_LIMIT = before
    before = rc.tested_rules

    def broken():
        raise ValueError(SECRET)
    rc.tested_rules = broken
    c.expect('a fault of the program: only its kind is said', c.run(p), (2, None, 'unexpected ValueError'))
    rc.tested_rules = before
    p.git('sparse-checkout', 'set', '--no-cone', '/*', '!/' + APP)
    c.expect('a sparse checkout leaves the file out', os.path.exists(os.path.join(p.root, APP)), False)
    c.test('a sparse checkout', p, 'PASSED')
    p.git('sparse-checkout', 'disable')
    shallow = c.path('shallow')
    subprocess.run(['git', 'clone', '-q', '--depth', '1', '--no-single-branch', 'file://' + p.root, shallow], check=True, capture_output=True)
    q = copy.copy(p)
    q.root = shallow
    refused('a shallow copy', q, 'history', base=None)
    q.root = c.path('empty')
    os.makedirs(q.root)
    refused('no repository', q, '')
    c.expect('no complete folder', os.path.exists(os.path.join(c.last, 'run.json')), False)


@case
def command_line(c):
    p = c.project(plan())
    call = lambda *args: subprocess.run([sys.executable, '-I', RUNNER, *args], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    r = call(p.root, '--base', 'main', '--output', c.path('out'))
    c.expect('it prints the outcomes', (r.returncode, '**Not a verdict.**' in r.stdout, re.search(r'\| unit +\| TC-ONE +\| PASSED +\| yes ', r.stdout) is not None), (0, True, True))
    p.commit({rc.PLAN: plan(entry(time_limit=9, report='out/other.xml'))})
    os.remove(os.path.join(p.root, 'out', 'unit.xml'))
    r = call(p.root, '--base', 'main', '--output', c.path('out'))
    c.expect('it says that the plan stops the change', (r.returncode, 'stops this change' in r.stdout, re.findall(r'\| TC-ONE +\| \w+ +\| (\w+)', r.stdout)), (1, True, ['yes', 'no']))
    p.commit({rc.PLAN: plan(entry(environment='production'))})
    c.expect('it says what is wrong with the plan', 'Problem of the plan: it does not follow' in call(p.root, '--base', 'main', '--output', c.path('out')).stdout)
    c.expect('without a folder', call(p.root).returncode, 2)
    r = call(p.root, '--output', p.root)
    c.expect('a message, and no outcomes', (r.returncode, r.stdout, 'no run: ' in r.stderr), (2, '', True))
    r = call(p.root, '--output', c.path('out'), '--stage', 'release')
    c.expect('the stage is used', (r.returncode, 'stage release' in r.stdout), (1, True))
    c.expect('an unknown stage', call(p.root, '--output', c.path('out'), '--stage', 'production').returncode, 2)


@case
def format_of_a_job_without_project_code(c):
    """The other form of run.json, which the records job writes (TASK-ENF-029)."""
    good = lambda o: rv.valid(o, rv.schema(rc.SCHEMA)['$defs']['run'], rc.SCHEMA)
    head = {'format': rc.FORMAT, 'commit': 'a' * 40, 'started_at': '2026-12-31T10:00:00Z', 'ended_at': '2026-12-31T10:01:00Z'}
    check = {'check': 'CHK-NO-SECRETS-IN-OUTPUTS', 'result': 'PASSED', 'reason': '', 'exit_code': 0}
    c.expect('checks', good({**head, 'checks': [check]}))
    c.expect('neither checks nor entries', good(head), False)
    c.expect('both', good({**head, 'checks': [check], 'stage': 'change', 'entries': [], 'plan': {'counts': 'none', 'reason': 'x', 'stops_the_change': False, 'problems': []}}), False)
    c.expect('an entry of a plan as a check', good({**head, 'checks': [{**check, 'check': 'unit-tests'}]}), False)
    c.expect('a harness check as an entry', rv.valid('CHK-RULE-REPORT', rv.schema(rc.SCHEMA)['$defs']['name'], rc.SCHEMA), False)


def run_case(name, folder):
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    c = Case(os.path.realpath(folder), name)
    try:
        next(f for f in CASES if f.__name__ == name)(c)
    except Exception as e:
        at = e.__traceback__
        while at.tb_next:
            at = at.tb_next
        c.problems.append(f'{name}: stopped with {type(e).__name__}: {str(e)[:200]} (line {at.tb_lineno})')
    return c.problems


def self_test(only=None):
    if not shutil.which('git'):
        return ['git not installed: self-test needs it']

    def one(f):
        with tempfile.TemporaryDirectory() as folder:
            r = subprocess.run([sys.executable, '-I', os.path.abspath(__file__), f.__name__, folder], stdin=subprocess.DEVNULL, capture_output=True, text=True)
        return json.loads(r.stdout) if r.returncode == 0 else [f'{f.__name__}: stopped: {r.stderr.strip()[-300:]}']
    with concurrent.futures.ThreadPoolExecutor(min(6, os.cpu_count() or 1)) as pool:
        return [x for found in pool.map(one, [f for f in CASES if not only or f.__name__ in only]) for x in found]


if __name__ == '__main__':
    if len(sys.argv) == 3 and os.path.isdir(sys.argv[2]):
        print(json.dumps(run_case(*sys.argv[1:])))
    else:
        problems = self_test(sys.argv[1:])
        print('\n'.join(problems) or 'self-test: every case behaved as expected')
        sys.exit(1 if problems else 0)
