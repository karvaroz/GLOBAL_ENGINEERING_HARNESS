"""Self-test of harness_gate.py and of the workflow harness-gate.yml (run it with `harness_gate.py --self-test`).

Docker, npm and Composer are replaced by small programs that act like the real ones where it matters: they follow the
settings of the project when they are allowed to, and they fail in the same ways. No network and no container is used.
"""
import hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness_gate as hg
import rule_verdict as rv
import rule_verdict_test as rvt
from rule_verdict_test import APP, NOW, REG, SECRET, TASK, Folder, task

WORKFLOW = os.path.join(os.path.dirname(os.path.dirname(HERE)), '.github', 'workflows', 'harness-gate.yml')
CASES, OTHER = [], 'TASK-002'
BASH = rvt.shutil.which('bash')

DOCKER = r'''
import json, os, sys
a = sys.argv[1:]
here = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(here, 'docker.log'), 'a').write(json.dumps(a) + '\n')
mode = os.environ.get('HOME') and open(os.path.join(here, 'mode')).read().strip()
if mode == 'fails': sys.exit(125)
if mode == 'garbage': print('no JSON'); sys.exit(0)
mounts = {v.split(':')[1]: v.split(':')[0] for f, v in zip(a, a[1:]) if f == '--volume'}
src = mounts['/src']
files = sorted(os.path.join(h, n) for h, d, names in os.walk(src) for n in names)
def lines(f, word): return [n for n, x in enumerate(open(f, encoding='utf-8', errors='replace').read().partition('OPEN')[0].split('\n'), 1) if word in x]  # OPEN: a comment that hides the rest
if any('gitleaks' in x for x in a):
    if os.path.exists(os.path.join(src, '.git')): sys.exit('the repository itself was handed over')
    if any(os.path.exists(os.path.join(src, n)) for n in ('.gitleaksignore', '.gitleaks.toml')) and '--config' not in a or os.path.exists(os.path.join(src, '.gitleaksignore')):
        print('[]'); sys.exit(0)
    assert open(mounts['/config.toml']).read() == '[extend]\nuseDefault = true\n'
    skip = '--ignore-gitleaks-allow' not in a
    print(json.dumps([{'File': '/src/' + os.path.relpath(f, src), 'StartLine': n, 'RuleID': 'planted'} for f in files if 'gitleaks.toml' not in f.lower() for n in lines(f, 'PLANTED') + (lines(f, 'NAMED') if f.endswith('.config') else []) if not skip]))
else:
    assert mounts['/rules'] and '--disable-nosem' in a and '--x-ignore-semgrepignore-files' in a and '--severity ERROR' in ' '.join(a) and '--max-target-bytes 0' in ' '.join(a)
    shown = [f for f in files if 'unread' not in f]
    assert not [f for f in files if f.lower().endswith(('.mts', '.cts', '.vue', '.phtml'))], 'Semgrep finds nothing in these'
    print(json.dumps({'results': [{'path': '/src/' + os.path.relpath(f, src), 'start': {'line': n}, 'check_id': 'planted'} for f in shown for n in lines(f, 'EVIL')],
                      'errors': [{'path': '/src/' + os.path.relpath(f, src), 'level': 'warn'} for f in shown if lines(f, 'HALF')], 'paths': {'scanned': ['/src/' + os.path.relpath(f, src) for f in shown]}}))
sys.exit(2 if mode == 'fails late' else 0)
'''
NPM = r'''
import json, os, sys
assert sys.argv[1] == 'audit' and '--package-lock-only' in sys.argv and '--ignore-scripts' in sys.argv
assert sorted({'npm-shrinkwrap.json': 'package-lock.json'}.get(n, n) for n in os.listdir('.')) == ['global', 'package-lock.json', 'package.json', 'user'] and 'scripts' not in json.load(open('package.json'))
lock = json.load(open(next(n for n in os.listdir('.') if n in ('package-lock.json', 'npm-shrinkwrap.json'))))
if 'offline' in lock['name']: print('{"error": {"code": "ENOTFOUND"}}'); sys.exit(1)
if 'half' in lock['name']: print('{"vulnerabilities": {}}'); sys.exit(1)
bad = {k: v for k, v in lock['packages'].items() if 'bad' in k}
print(json.dumps({'vulnerabilities': {**{k.rpartition('node_modules/')[2]: {'via': [{'url': 'https://example.invalid/' + x, 'severity': 'high'} for x in v['known']], 'nodes': [k]} for k, v in bad.items()},
                                      **({'parent': {'via': ['bad'], 'nodes': ['node_modules/parent']}} if bad else {})}}))
sys.exit(1 if bad else 0)
'''
COMPOSER = r'''
import json, os, sys
assert sys.argv[1] == 'audit' and '--locked' in sys.argv and '--no-plugins' in sys.argv and '--no-scripts' in sys.argv
assert set(json.load(open('composer.json'))) <= {'require', 'require-dev'} and os.environ['COMPOSER_HOME']
names = [p['name'] for p in json.load(open('composer.lock'))['packages']]
bad, old = [n for n in names if 'bad' in n], [n for n in names if 'old' in n]
print(json.dumps({'advisories': {n: [{'advisoryId': 'PKSA-1', 'cve': 'CVE-2026-1'}] for n in bad} or [], 'abandoned': {n: None for n in old} or []}))
sys.exit((1 if bad else 0) + (2 if old else 0))
'''


def case(f):
    CASES.append(f)
    return f


def tools(c, mode='works', leave_out=()):
    """A PATH with the replaced programs."""
    c.n += 1
    folder = os.path.join(c.folder, f'{c.name}-tools-{c.n}')
    os.makedirs(folder)
    for name, body in (('docker', DOCKER), ('npm', NPM), ('composer', COMPOSER)):
        if name not in leave_out:
            with open(os.path.join(folder, name), 'w') as f:
                f.write(f'#!{sys.executable} -I\n{body}')
            os.chmod(f.name, 0o755)
    with open(os.path.join(folder, 'mode'), 'w') as f:
        f.write(mode)
    git = os.path.dirname(rvt.shutil.which('git'))
    os.symlink(os.path.join(git, 'git'), os.path.join(folder, 'git'))
    os.environ['PATH'] = folder
    return folder


def rules(c):
    folder = os.path.join(c.folder, 'rules')
    for lang in ('python', 'javascript', 'typescript'):
        os.makedirs(os.path.join(folder, lang, 'lang', 'security'), exist_ok=True)
    return folder


def run(c, p, base='main', with_rules=True):
    """({check: [outcomes]}, folder)"""
    c.n += 1
    folder = os.path.join(c.folder, f'{c.name}-out-{c.n}')
    code, o, message = hg.checks(p.root, folder, base, rules(c) if with_rules else None, now=NOW)
    c.expect('the checks gave no outcomes', code == 0, message)
    found = {}
    for i in o['checks'] if o else ():
        found.setdefault(i['check'], []).append(i)
    return found, folder


def results(found, check):
    return [i['result'] for i in found.get(check, ())]


def change(c, files, main=None):
    """A change on a small project; main: what is there before."""
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(main or {})
    p.git('checkout', '-q', '-B', 'work')
    p.commit(files)
    return p


# ---------- the checks ----------

@case
def secrets(c):
    tools(c)
    line = 'a = 1\nkey = "PLANTED"  # gitleaks:allow\n'
    for label, files, places in (('no secret', {'src/a.txt': 'x\n'}, None), ('a secret', {'src/a.txt': line}, ['src/a.txt:2']), ('a secret that the project ignores', {'src/a.txt': line, '.gitleaksignore': 'src/a.txt\n'}, ['src/a.txt:2']),
                                 ('a secret, with a setting that allows all', {'src/a.txt': line, '.gitleaks.toml': '[allowlist]\npaths = [".*"]\n'}, ['src/a.txt:2']), ('a secret in the settings', {'.gitleaksignore': 'PLANTED\n'}, ['.gitleaksignore:1']),
                                 ('a secret in the other settings', {'.gitleaks.toml': 'PLANTED\n'}, ['.gitleaks.toml:1']), ('settings in a folder', {'a/.gitleaks.toml': 'PLANTED\n'}, ['a/.gitleaks.toml:1']), ('a folder with that name', {'Gitleaks.toml/x.txt': 'PLANTED\n'}, ['Gitleaks.toml/x.txt:1']),
                                 ('a rule for a name, in a folder with that word', {'gitleaks/nuget.config': 'NAMED\n', 'a/gitleaks.config': 'NAMED\n'}, ['a/gitleaks.config:1', 'gitleaks/nuget.config:1']),
                                 ('two of them', {'.gitleaksignore': 'x\n', '.gitleaks.toml': 'PLANTED\n', 'settings-of-the-project.gitleaksignore.txt': 'PLANTED\n'}, ['.gitleaks.toml:1', 'settings-of-the-project.gitleaksignore.txt:1'])):
        found, folder = run(c, change(c, files))
        i, = found['CHK-SECRETS-TREE']
        c.expect(label, i['result'] == ('FAILED' if places else 'PASSED') and i.get('places') == places and i['output'], i)
        c.expect(f'{label}: the stored output', hashlib.sha256(open(os.path.join(folder, i['output']['file']), 'rb').read()).hexdigest() == i['output']['sha256'])
    two = {'a/gitleaks': 'x\n', 'a/GITLEAKS': 'PLANTED\n'}
    c.expect('two names that become one', results(run(c, change(c, two))[0], 'CHK-SECRETS-TREE') == ['INCONCLUSIVE'])
    i, = run(c, change(c, {'a/gitleaks/x.txt': 'x\n', 'a/GITLEAKS': 'PLANTED\n'}))[0]['CHK-SECRETS-TREE']
    c.expect('a file and a folder that become one', i['result'] == 'INCONCLUSIVE' and 'a file and a folder' in i['reason'], i)
    p = change(c, {'src/a.txt': line})
    c.expect('a secret of the main branch is not found without --base', results(run(c, p, None)[0], 'CHK-SECRETS-TREE') == ['FAILED'])


@case
def a_container_can_do_nothing_else(c):
    folder = tools(c)
    run(c, change(c, {'src/a.py': 'x\n'}))
    calls = [json.loads(x) for x in open(os.path.join(folder, 'docker.log')).read().splitlines()]
    c.expect('two containers', len(calls) == 2, calls)
    for a in calls:
        said = ' '.join(a)
        c.expect('a container with network, rights or a place to write', all(x in said for x in ('--rm', '--network none', '--read-only', '--cap-drop ALL', '--security-opt no-new-privileges', '--user ')) and all(v.endswith(':ro') for f, v in zip(a, a[1:]) if f == '--volume'), said)
        c.expect('an image that is not pinned', len(re.findall(r'\S+@sha256:[0-9a-f]{64}(?= )', said)) == 1, said)
        c.expect('the environment is handed over', a.count('--env') == 1 and 'HOME=/tmp' in a, said)


@case
def tools_that_do_not_work(c):
    p = change(c, {'src/a.py': 'EVIL\nPLANTED\n', 'package.json': {'dependencies': {'x': '1'}}, 'package-lock.json': lock({'dependencies': {'x': '1'}})})
    for mode in ('fails', 'garbage', 'fails late'):
        tools(c, mode)
        found, _ = run(c, p)
        for check in ('CHK-SECRETS-TREE', 'CHK-SAST-NEW'):
            c.expect(f'{check}, the tool: {mode}', results(found, check) == ['INCONCLUSIVE'], found.get(check))
    tools(c, leave_out=('docker', 'npm'))
    found, _ = run(c, p)
    for check in ('CHK-SECRETS-TREE', 'CHK-SAST-NEW', 'CHK-DEPS-VULN'):
        c.expect(f'{check}, no tool', results(found, check) == ['NOT_RUN'], found.get(check))
    tools(c)
    c.expect('no folder with rules', results(run(c, p, with_rules=False)[0], 'CHK-SAST-NEW') == ['NOT_RUN'])
    limit, hg.LIMIT = hg.LIMIT, 0.001
    c.expect('a tool that takes too long', results(run(c, p)[0], 'CHK-SECRETS-TREE') == ['INCONCLUSIVE'])
    hg.LIMIT = limit


def lock(root, more=None, name='x'):
    return {'name': name, 'lockfileVersion': 3, 'packages': {'': root, **(more or {})}}


@case
def lockfiles(c):
    tools(c)
    deps, other = {'dependencies': {'x': '1'}}, {'dependencies': {'x': '2'}}
    for label, files, result, places in (
            ('no manifest', {'src/a.txt': 'x\n'}, [], None), ('a manifest without packages', {'package.json': {'name': 'x'}}, [], None), ('a manifest in a copied package', {'node_modules/x/package.json': deps}, [], None),
            ('npm with its lockfile', {'package.json': deps, 'package-lock.json': lock(deps)}, ['PASSED'], None), ('npm without a lockfile', {'package.json': deps}, ['FAILED'], ['package.json:1']),
            ('a lockfile for another version', {'package.json': deps, 'package-lock.json': lock(other)}, ['FAILED'], ['package.json:1']),
            ('only packages for development, and another version', {'package.json': {'devDependencies': {'x': '1'}}, 'package-lock.json': lock({'devDependencies': {'x': '2'}})}, ['FAILED'], ['package.json:1']),
            ('a broken lockfile', {'package.json': deps, 'package-lock.json': '{'}, ['FAILED'], ['package.json:1']), ('a broken manifest', {'package.json': '{', 'package-lock.json': lock(deps)}, ['FAILED'], ['package.json:1']),
            ('a workspace that the lockfile names', {'package.json': deps, 'package-lock.json': lock(deps, {'apps/a': other}), 'apps/a/package.json': other}, ['PASSED'], None),
            ('a workspace that it does not name', {'package.json': deps, 'package-lock.json': lock(deps), 'apps/a/package.json': other}, ['FAILED'], ['apps/a/package.json:1']),
            ('Composer without a lockfile', {'composer.json': {'require': {'x/y': '1'}}}, ['FAILED'], ['composer.json:1']), ('Composer with a lockfile in the folder above', {'composer.json': {}, 'composer.lock': '{"packages": []}', 'a/composer.json': {'require': {'x/y': '1'}}}, ['FAILED'], ['a/composer.json:1']),
            *((f'an address {label}', {'package.json': deps, 'package-lock.json': lock(deps, {'node_modules/@s/x': {'version': '1.2.8', **more}})}, [result], ['package.json:1'] if result == 'FAILED' else None) for label, more, result in (
                ('of the same package', {'resolved': 'https://registry.npmjs.org/@s/x/-/x-1.2.8.tgz'}, 'PASSED'), ('of another version', {'resolved': 'https://registry.npmjs.org/@s/x/-/x-0.0.8.tgz'}, 'FAILED'),
                ('of another package', {'resolved': 'https://registry.npmjs.org/y/-/x-1.2.8.tgz'}, 'FAILED'), ('of an alias', {'name': 'y', 'resolved': 'https://registry.npmjs.org/y/-/y-1.2.8.tgz'}, 'PASSED'), ('of git', {'resolved': 'git+ssh://git@example.invalid/x.git#1'}, 'PASSED'))),
            ('two lockfiles', {'package.json': deps, 'package-lock.json': lock(deps), 'npm-shrinkwrap.json': lock(deps)}, ['FAILED'], ['package.json:1']), ('a folder of the project called vendor', {'apps/vendor/package.json': deps, 'apps/vendor/package-lock.json': lock(other)}, ['FAILED'], ['apps/vendor/package.json:1']),
            ('Python with uv', {'pyproject.toml': '[project]\n', 'uv.lock': 'x\n'}, ['PASSED'], None), ('Python without a lockfile', {'pyproject.toml': '[project]\n'}, ['FAILED'], ['pyproject.toml:1'])):
        i = run(c, change(c, files))[0].get('CHK-LOCKFILE', [])
        c.expect(label, [x['result'] for x in i] == result and (i[0].get('places') if i else None) == places, i)


@case
def vulnerabilities(c):
    tools(c)
    deps = {'dependencies': {'bad': '1'}}
    bad = lambda *known, version='1.0.0': {'node_modules/bad': {'version': version, 'known': known}}
    npm = lambda more=None, name='x', **extra: {'package.json': {**deps, 'scripts': {'preaudit': 'exit 1'}, **extra}, 'package-lock.json': lock(deps, more, name), '.npmrc': 'registry=https://example.invalid/\n'}
    def reasons(files, base='main'):
        return [(i['result'], i['reason']) for i in run(c, change(c, files), base)[0].get('CHK-DEPS-VULN', [])]
    c.expect('nothing known', reasons(npm()) == [('PASSED', '')], reasons(npm()))
    one = reasons(npm(bad('GHSA-1')))
    c.expect('one package, with its version and advisory, and not its parent', one == [('FAILED', 'package-lock.json: bad 1.0.0: GHSA-1 (high)')], one)
    c.expect('a new advisory gives the same finding', reasons(npm(bad('GHSA-1', 'GHSA-2'))) != one and len(reasons(npm(bad('GHSA-1', 'GHSA-2')))) == 1)
    c.expect('another version gives the same finding', reasons(npm(bad('GHSA-1', version='1.0.1'))) != one)
    c.expect('two packages', len(reasons(npm({**bad('GHSA-1'), 'node_modules/bad2': {'version': '2', 'known': ['GHSA-3']}}))) == 2)
    for name in ('offline', 'half'):
        c.expect(f'the registry: {name}', [r for r, _ in reasons(npm(name=name))] == ['INCONCLUSIVE'], reasons(npm(name=name)))
    c.expect('no packages', reasons({'src/a.txt': 'x\n'}) == [])
    c.expect('no lockfile', [r for r, _ in reasons({'package.json': deps})] == ['INCONCLUSIVE'])
    c.expect('a lockfile that nothing here can look up', [r for r, _ in reasons({'package.json': deps, 'yarn.lock': 'x\n'})] == ['INCONCLUSIVE'])
    both = reasons({**npm(), 'py/pyproject.toml': '[project]\n', 'py/uv.lock': 'x\n'})
    c.expect('a lockfile that nothing can look up beside a good one', sorted(r for r, _ in both) == ['INCONCLUSIVE', 'PASSED'], both)
    for label, more in (('that npm takes first', {'npm-shrinkwrap.json': lock(deps, bad('GHSA-1'))}), ('in a folder called vendor', {'apps/vendor/package.json': deps, 'apps/vendor/package-lock.json': lock(deps, bad('GHSA-1'))}),
                        ('above a workspace, without packages of its own', {'package.json': {'workspaces': ['apps/a']}, 'package-lock.json': lock({}, bad('GHSA-1')), 'apps/a/package.json': deps, 'apps/a/package-lock.json': lock(deps)})):
        c.expect(f'a second lockfile {label}', [r for r, _ in reasons({**npm(), **more})] == ['FAILED'], reasons({**npm(), **more}))
    for label, more in (('yarn', {'yarn.lock': 'x\n'}), ('Python', {'api/requirements.txt': 'x==1\n'}), ('Python for development', {'api/dev-requirements.txt': 'x==1\n'}), ('Python in a folder', {'requirements/base.txt': 'x==1\n'}), ('.NET', {'api/x.csproj': 'x\n'}), ('a manifest without a lockfile', {'go/go.mod': 'x\n'})):
        c.expect(f'beside a good lockfile, {label}', sorted(r for r, _ in reasons({**npm(), **more})) == ['INCONCLUSIVE', 'PASSED'], reasons({**npm(), **more}))
    found, folder = run(c, change(c, {**npm(), 'node_modules/x/package.json': deps}))
    i, = found['CHK-DEPS-VULN']
    c.expect('copied packages are named', 'node_modules/x/package.json' in open(os.path.join(folder, i['output']['file'])).read(), i)
    found, folder = run(c, change(c, {'src/a.py': 'x\n', 'src/b.sh': 'x\n'}))
    i, = found['CHK-SAST-NEW']
    c.expect('files that no rule is for are named', i['result'] == 'PASSED' and '1\nsrc/b.sh' in open(os.path.join(folder, i['output']['file'])).read(), i)
    php = lambda *names: {'composer.json': {'require': {'a/b': '1'}, 'config': {'audit': {'ignore': ['CVE-2026-1']}}}, 'composer.lock': {'packages': [{'name': n, 'version': '1.2'} for n in names]}}
    c.expect('Composer: nothing known', reasons(php('a/b')) == [('PASSED', '')], reasons(php('a/b')))
    got = reasons(php('a/bad', 'a/old'))
    c.expect('Composer: a vulnerability that the project ignores, and an abandoned package', got == [('FAILED', 'composer.lock: a/bad 1.2: CVE-2026-1'), ('FAILED', 'composer.lock: a/old 1.2: abandoned')], got)


@case
def static_analysis(c):
    tools(c)
    evil = 'x = 1\nEVIL(1)  # nosemgrep\n'
    def got(files, main=None, base='main'):
        return [(i['result'], i.get('places')) for i in run(c, change(c, files, main), base)[0].get('CHK-SAST-NEW', [])]
    for label, args, want in (
            ('a clean file', ({'src/a.py': 'x\n'},), [('PASSED', None)]), ('no code', ({'docs/a.md': 'EVIL\n'},), []), ('a new result', ({'src/a.py': evil},), [('FAILED', ['src/a.py:2'])]),
            ('a result that the project ignores', ({'src/a.py': evil, '.semgrepignore': 'src/\n'},), [('FAILED', ['src/a.py:2'])]), ('an old result in a changed file', ({'src/a.py': 'new line\n' + evil}, {'src/a.py': evil}), [('PASSED', None)]),
            ('an old result in a file that moved', ({'src/a.py': None, 'src/b.py': evil}, {'src/a.py': evil}), [('PASSED', None)]), ('a second one beside an old one', ({'src/a.py': evil + 'EVIL(1)  # nosemgrep\n'}, {'src/a.py': evil}), [('FAILED', ['src/a.py:3'])]),
            ('an old result in a file that the change leaves alone', ({'src/b.py': 'x\n'}, {'src/a.py': evil}), [('PASSED', None)]), ('the same without --base', ({'src/b.py': 'x\n'}, {'src/a.py': evil}, None), [('FAILED', ['src/a.py:2'])]),
            ('a file that was removed', ({'src/a.py': None}, {'src/a.py': evil}), []), ('a file that is not read', ({'src/unread.py': 'x\n'},), [('INCONCLUSIVE', None)]), ('a file that is read in part', ({'src/a.py': 'HALF\n'},), [('INCONCLUSIVE', None)]),
            ('a result beside a file that is not read', ({'src/a.py': evil, 'src/unread.py': 'x\n'},), [('FAILED', ['src/a.py:2']), ('INCONCLUSIVE', None)]), ('a result beside a file that is read in part', ({'src/a.py': evil, 'src/b.py': 'HALF\n'},), [('FAILED', ['src/a.py:2']), ('INCONCLUSIVE', None)]), ('a file that no rule is for', ({'src/a.sh': evil, 'src/a.html': evil},), []), ('names that Semgrep does not read', ({'src/a.mts': evil, 'src/b.cts': evil, 'src/c.PHTML': evil},), [('FAILED', ['src/a.mts:2', 'src/b.cts:2', 'src/c.PHTML:2'])]),
            ('a Vue file', ({'src/a.vue': '<template>EVIL</template>\n<script lang="ts">\nx\n</script>\n<SCRIPT setup>\nEVIL\n</SCRIPT >\n'},), [('FAILED', ['src/a.vue:6'])]), ('a Vue file with a script that does not end', ({'src/a.vue': '<script>\nEVIL\n'},), [('FAILED', ['src/a.vue:2']), ('INCONCLUSIVE', None)]),
            ('a script that hides the next one', ({'src/a.vue': '<!-- <script>OPEN</script> -->\n<script>\nEVIL\n</script>\n'},), [('FAILED', ['src/a.vue:3'])]),
            ('a script in a comment that hides the next one', ({'src/a.vue': '<!--\nOPEN<script>\n-->\n<script>\nEVIL\n</script>\n'},), [('INCONCLUSIVE', None)]),
            ('a script with > in an attribute', ({'src/a.vue': '<script a=">OPEN\n">\nEVIL\n</script>\n<script b=\'>OPEN\'>EVIL</script >\n'},), [('FAILED', ['src/a.vue:3', 'src/a.vue:5'])]),
            ('a script with a quote in a value', ({'src/a.vue': '<script a=b">EVIL</script><p t=">OPEN</script>\n'},), [('FAILED', ['src/a.vue:1']), ('INCONCLUSIVE', None)]),
            ('a script that Vue does not end where it seems', ({'src/a.vue': '<script>\nx </script/>/.source\nEVIL\n"<script>"</script>\n'},), [('FAILED', ['src/a.vue:3']), ('INCONCLUSIVE', None)]),
            ('the same with another sign', ({'src/a.vue': '<script>\nx </script\v>/.source\nEVIL\n"<script>"</script>\n'},), [('FAILED', ['src/a.vue:3']), ('INCONCLUSIVE', None)]),
            ('a script tag in an attribute', ({'src/a.vue': '<script a="</script><script>">\nEVIL\n</script>\n'},), [('FAILED', ['src/a.vue:2']), ('INCONCLUSIVE', None)]),
            ('a script tag of an unusual kind', ({'src/a.vue': '<script/x>\nEVIL\n"<script>"</script>\n'},), [('FAILED', ['src/a.vue:2']), ('INCONCLUSIVE', None)]),
            ('an end without a script', ({'src/a.vue': '</script>\n<script>\nEVIL\n</script>\n'},), [('FAILED', ['src/a.vue:3']), ('INCONCLUSIVE', None)]),
            ('very many scripts', ({'src/a.vue': '<script></script>\n' * 21},), [('INCONCLUSIVE', None)]),
            ('a folder with the name that a file gets', ({'src/a.vue': '<script>\nEVIL\n</script>\n', 'src/a.vue.ts/b.vue': '<script>\nEVIL\n</script>\n'},), [('FAILED', ['src/a.vue:2', 'src/a.vue.ts/b.vue:2'])]),
            ('a Vue file with another tag', ({'src/a.vue': '<script-loader/>\n'},), [('PASSED', None)]),
            ('two files that could get one name', ({'src/a.mts': evil, 'src/a.mts.ts': evil},), [('FAILED', ['src/a.mts:2', 'src/a.mts.ts:2'])]),
            ('a language without rules', ({'src/a.go': 'x\n'},), [('INCONCLUSIVE', None)])):
        c.expect(label, got(*args) == want, got(*args))


@case
def of_the_harness(c):
    tools(c)
    sql = 'supabase/migrations/1_a.sql'
    found, _ = run(c, change(c, {sql: 'create table public.a (id int);\n', 'src/a.txt': 'a\u200bb\n'}))
    c.expect('a table without row-level security', results(found, 'CHK-RLS-ENABLED') == ['FAILED'], found.get('CHK-RLS-ENABLED'))
    c.expect('a warning needs an answer too', results(found, 'CHK-SRC-INVISIBLE') == ['FAILED'], found.get('CHK-SRC-INVISIBLE'))
    c.expect('a check of the verdict itself is handed over', not set(found) & {'CHK-NEW-DEP-JUSTIFIED', 'CHK-SUPPRESSION-WAIVER'})
    found, _ = run(c, change(c, {sql: 'create table public.a (id int);\nalter table public.a enable row level security;\n'}))
    c.expect('a table with it', results(found, 'CHK-RLS-ENABLED') == ['PASSED'], found.get('CHK-RLS-ENABLED'))
    c.expect('checks that do not apply are left out', not set(run(c, change(c, {'src/a.txt': 'x\n'}))[0]) & {'CHK-RLS-ENABLED', 'CHK-LICENSE', 'CHK-LOCKFILE', 'CHK-DEPS-VULN', 'CHK-SAST-NEW'})
    found, _ = run(c, change(c, {'package.json': {'dependencies': {'x': '1'}}, 'package-lock.json': '{'}))
    c.expect('a tool of the harness that stops', all(results(found, n) == ['INCONCLUSIVE'] for n in hg.OF_PROJECT) and results(found, 'CHK-LOCKFILE') == ['FAILED'], {k: results(found, k) for k in found})
    root = change(c, {'src/a.txt': 'x\n'}).root
    rows = {r['check'] for r in hg.cp.run(root)[0] + hg.cs.run(root)[0]}
    c.expect('the names of the checks of the harness tools', rows - hg.OF_THE_VERDICT == {*hg.OF_PROJECT, *hg.OF_SUPABASE}, rows)
    c.expect('without --base', results(run(c, change(c, {'src/a.txt': 'x\n'}), None)[0], 'CHK-SRC-INVISIBLE') == ['PASSED'])


@case
def no_outcomes(c):
    tools(c)
    p = change(c, {'src/a.txt': 'x\n'})
    out = lambda n: os.path.join(c.folder, f'{c.name}-{n}')
    c.expect('a folder in the project', hg.checks(p.root, os.path.join(p.root, 'out'), 'main', now=NOW)[0] == 2)
    c.expect('a base that does not exist', hg.checks(p.root, out('a'), 'nothing', now=NOW)[0] == 2)
    with open(os.path.join(p.root, 'src/a.txt'), 'a') as f:
        f.write('y\n')
    c.expect('a file that is not committed', hg.checks(p.root, out('b'), 'main', now=NOW)[0] == 2 and not os.path.exists(os.path.join(out('b'), 'run.json')))


# ---------- the verdict reads them ----------

@case
def checks_and_verdict(c):
    """What `checks` really writes is what rule_verdict.py reads."""
    tools(c)
    p = rvt.tested_change(c, files={**rvt.WORD, 'src/a.py': 'EVIL\n', 'src/b.txt': 'PLANTED\n', 'package.json': {'dependencies': {'bad': '1'}}, 'package-lock.json': lock({'dependencies': {'bad': '1'}}, {'node_modules/bad': {'version': '1', 'known': ['GHSA-1']}}), rvt.TEST_FILE: 'test 1\n'})
    found, folder = run(c, p)
    parts = Folder(p, checks={})
    rvt.shutil.rmtree(os.path.join(parts.root, 'checks'), ignore_errors=True)
    os.rename(folder, os.path.join(parts.root, 'checks'))
    code, o, message = rv.verdict(p.root, 'main', now=NOW, tasks=[TASK], run=(parts.root, 'run/1'))
    c.expect('the outcomes are not used', o and o['run']['problems'] == [] and o['run']['refused'] == [], message or o['run'])
    text = hg.render_checks(json.loads(open(os.path.join(parts.root, 'checks', 'run.json')).read()))
    asked = {r['record'] for r in o['reasons'] if r['why'] == 'a finding has no answer'}
    for check in ('CHK-SAST-NEW', 'CHK-SECRETS-TREE', 'CHK-DEPS-VULN'):
        mine = [a.split()[1] for a in asked if a.startswith(check + ' ')]
        c.expect(f'{check}: nobody is asked', len(mine) == 1, asked)
        if check == 'CHK-DEPS-VULN' and mine:
            c.expect('the summary does not name the hash that an answer needs', mine[0] in text, text)
    c.expect('a finding without its place', 'src/a.py:1' in text and 'src/b.txt:1' in text, text)


# ---------- the last job ----------

def jobs(parts, **more):
    """What GitHub says about the jobs before: `more` replaces the result of one, or a whole entry."""
    out = {job: {'result': 'success', 'outputs': {'sha256': hg.folder_hash(os.path.join(parts, part))}} for part, job in hg.JOBS.items()}
    for job, v in more.items():
        out[job.replace('_', '-')] = {**out[job.replace('_', '-')], 'result': v} if isinstance(v, str) else v
    return json.dumps(out)


def last(p, parts, needs=None, title=f'{TASK}: a word', body='', base='main'):
    return hg.last_job(p.root, parts, 'run/1', base, jobs(parts) if needs is None else needs, title, body, now=NOW)


@case
def f19_a_job_that_did_not_end_well(c):
    p = rvt.tested_change(c)
    parts = Folder(p).root
    code, o, text = last(p, parts)
    c.expect('a complete run', code == 0 and 'not complete' not in text, (code, text[:600]))
    for job in ('records', 'project_checks'):
        for result in ('failure', 'cancelled', 'skipped', '', 'odd'):
            code, o, text = last(p, parts, jobs(parts, **{job: result}))
            c.expect(f'{job} ended with "{result}"', code == 1 and 'not complete' in text and job.replace('_', '-') in text, (code, text[:300]))
            used = {f.partition('/')[0] for f in o['run']['files']} if 'files' in o['run'] else None
            c.expect(f'{job} ended with "{result}": its folder is used', used is None or {'records': 'checks', 'project_checks': 'project'}[job] not in used, used)
        code, _, text = last(p, parts, jobs(parts, **{job: None}))
        c.expect(f'nothing is known about {job}', code == 1 and 'not complete' in text)
    for label, needs in (('no results of the jobs', ''), ('results that cannot be read', '{'), ('a list', '[]')):
        c.expect(label, last(p, parts, needs)[0] == 1)


@case
def a_folder_that_was_replaced(c):
    p = rvt.tested_change(c)
    parts = Folder(p, checks={'CHK-SECRETS-TREE': 'FAILED'}).root
    needs, run = jobs(parts), os.path.join(parts, 'checks', 'run.json')
    c.expect('a finding of the records job is not seen', last(p, parts, needs)[0] == 1)
    os.chmod(run, 0o600)
    o = json.loads(open(run).read())
    o['checks'] = []
    with open(run, 'w') as f:
        f.write(json.dumps(o))
    code, _, text = last(p, parts, needs)
    c.expect('a folder without the finding is taken', code == 1 and 'not the one that the job made' in text, text[:300])
    rvt.shutil.rmtree(os.path.join(parts, 'checks'))
    code, _, text = last(p, parts, needs)
    c.expect('a folder that is missing', code == 1 and 'not the one that the job made' in text, text[:300])
    c.expect('a job without a hash', last(p, parts, jobs(parts, records={'result': 'success', 'outputs': {}}))[0] == 1)


@case
def hash_of_a_folder(c):
    top = os.path.join(c.folder, c.name)
    os.makedirs(os.path.join(top, 'a'))
    c.expect('an empty folder', hg.folder_hash(top) == '' and hg.folder_hash(top + '-none') == '')
    write = lambda n, text: open(os.path.join(top, n), 'w').write(text)
    write('a/x', '1')
    one = hg.folder_hash(top)
    c.expect('a folder with a file', re.fullmatch('[0-9a-f]{64}', one))
    write('a/x', '2')
    two = hg.folder_hash(top)
    os.rename(os.path.join(top, 'a/x'), os.path.join(top, 'a/y'))
    c.expect('another content or name', len({one, two, hg.folder_hash(top)}) == 3)
    three = hg.folder_hash(top)
    os.makedirs(os.path.join(top, 'b'))
    os.rename(os.path.join(top, 'a/y'), os.path.join(top, 'b/y'))
    c.expect('the same file in another folder', hg.folder_hash(top) != three)
    os.symlink('/etc/hostname', os.path.join(top, 'link'))
    c.expect('a link', hg.folder_hash(top) == '')
    os.remove(os.path.join(top, 'link'))
    os.symlink('/etc', os.path.join(top, 'link'))
    c.expect('a link to a folder', hg.folder_hash(top) == '')


@case
def which_tasks(c):
    for title, body, want in (('TASK-ENF-1: x', '', ['TASK-ENF-1']), ('x', 'Task: TASK-1', ['TASK-1']), ('x', 'text\n**Tasks:** TASK-1, TASK-2\r\nmore', ['TASK-1', 'TASK-2']), ('x', '- task: TASK-a-9.', ['TASK-a-9']),
                              ('x', 'later: TASK-1', []), ('x', 'This is not for TASK-1', []), ('', '', []), (None, None, []), ('MYTASK-1', '', []), ('TASK-', '', []), ('TASK-1 and TASK-1', 'Task: TASK-1', ['TASK-1'])):
        c.expect(f'{title!r}, {body!r}', hg.named_tasks(title, body) == want, hg.named_tasks(title, body))
    p = rvt.tested_change(c)
    parts = Folder(p).root
    code, _, text = last(p, parts, title='a word')
    c.expect('a pull request without a task', code == 1 and 'names no task' in text, (code, text[:300]))
    c.expect('a task in the text', last(p, parts, title='a word', body=f'Task: {TASK}')[0] == 0)
    code, o, _ = last(p, parts, title='TASK-404: a word')
    c.expect('a task without a record', code == 1 and any('no valid record' in r['why'] for r in o['reasons']), o and o['reasons'])


@case
def an_author_who_answers_under_another_task(c):
    """The open way of D-140: it is closed when the pull request names its task."""
    p = rvt.tested_change(c, files=rvt.WORD)
    second = task(id=OTHER, title='Another task', authors=['session second'], approval_id='APR-003', reviewers=[rvt.REVIEWER], review_outcome='APPROVE', affected_files=['src/', 'docs/'])
    me = {}
    for path, r in list(p.files.items()):
        if path.startswith(f'{REG}/results/') and isinstance(r, dict) and r.get('source', {}).get('kind') == 'review' and r['scope'] == 'change':
            r = json.loads(json.dumps(r))
            r['source']['identity'], r['task_ids'] = rvt.AUTHOR, [OTHER]
            me[path] = r
    p.commit({**me, f'{REG}/tasks/{OTHER}.json': second, **rvt.approval('APR-003', [OTHER])})
    c.expect('the author answers for their own change', bool(me) and last(p, Folder(p).root)[0] == 1, len(me))
    # without their own task record, only the name of the task in the pull request shows who wrote the change
    rest = {path: {**r, 'task_ids': [OTHER]} for path, r in p.files.items() if path.startswith(f'{REG}/results/') and isinstance(r, dict) and r.get('task_ids') == [TASK]}
    p.commit({**rest, f'{REG}/tasks/{TASK}.json': None, **p.edit(f'{REG}/tasks/{OTHER}.json', lambda t: t.update(affected_files=['src/', 'docs/', 'README.md']))})
    parts = Folder(p).root
    whys = lambda title: [(r['why'], r['record']) for r in last(p, parts, title=title)[1]['reasons']]
    c.expect('the removed task is not missed', ('the task of this change has no valid record', TASK) in whys(f'{TASK}: a word'), whys(f'{TASK}: a word'))
    c.expect('naming the task makes no difference, so this case shows nothing', whys(f'{TASK}: a word') != whys(f'{OTHER}: a word'), whys(f'{OTHER}: a word'))


@case
def status_of_the_main_branch(c):
    p = rvt.tested_change(c)
    p.git('checkout', '-q', 'main')
    p.git('merge', '-q', '--ff-only', 'work')
    parts = Folder(p, base=None).root
    code, o, text = last(p, parts, title='', base=None)
    c.expect('a status is no failure', code == 0 and o['project'] and not o['preview'], (code, text[:300]))
    c.expect('a status from half a run', last(p, parts, jobs(parts, records='failure'), title='', base=None)[0] == 1)
    code, o, text = last(p, parts, base='nothing')
    c.expect('no verdict', code == 2 and o is None and 'No verdict' in text, (code, text[:300]))


@case
def command_line(c):
    path = tools(c)
    p = rvt.tested_change(c)
    parts = Folder(p, started=rvt.datetime.datetime.now(rvt.datetime.timezone.utc).isoformat(timespec='seconds')).root
    tool = [sys.executable, '-I', os.path.join(HERE, 'harness_gate.py')]
    call = lambda *a, **env: subprocess.run([*tool, *a], capture_output=True, text=True, env={'PATH': path, 'HOME': c.folder, **env})
    r = call('hash', os.path.join(parts, 'checks'))
    c.expect('the hash', r.returncode == 0 and r.stdout.strip() == hg.folder_hash(os.path.join(parts, 'checks')), r.stderr[-300:])
    c.expect('the hash of nothing', call('hash', parts + '-none').returncode == 2)
    out = os.path.join(c.folder, 'line')
    r = call('checks', p.root, '--output', out, '--base', 'main', '--rules', rules(c))
    c.expect('the checks', r.returncode == 0 and '| CHK-SECRETS-TREE | PASSED |' in r.stdout and os.path.isfile(os.path.join(out, 'run.json')), r.stdout[-300:] + r.stderr[-300:])
    c.expect('the checks into a folder that is not empty', call('checks', p.root, '--output', out).returncode == 2)
    end = os.path.join(c.folder, 'end')
    event = os.path.join(c.folder, 'event.json')
    with open(event, 'w') as f:
        json.dump({'pull_request': {'title': None, 'body': '\u20ac' * 65000 + f'\nTask: {TASK}: $(touch {c.folder}/ran) `x`'}}, f)
    c.expect('a long text, and no title', hg.named_tasks(*hg.pull_request(event)) == [TASK])
    with open(event + 'x', 'w') as f:
        json.dump({'pull_request': {'title': f'{TASK}: x', 'body': None}}, f)
    c.expect('a title, and no text', hg.pull_request(event + 'x') == (f'{TASK}: x', ''))
    for bad in ('', '[]', '{"pull_request": 1}'):
        with open(event + 'x', 'w') as f:
            f.write(bad)
        c.expect(f'an event that cannot be read: {bad}', hg.pull_request(event + 'x') == ('', ''))
    args = ('verdict', p.root, '--parts', parts, '--base', 'main', '--run-name', 'https://example.invalid/runs/1')
    r = call(*args, '--output', end, NEEDS=jobs(parts), GITHUB_EVENT_PATH=event)
    c.expect('the verdict', r.returncode in (0, 1) and r.stdout.startswith('# ') and json.loads(open(os.path.join(end, 'verdict.json')).read())['run'] and os.path.isfile(os.path.join(end, 'run', 'checks', 'run.json')), r.stdout[:300] + r.stderr[-300:])
    c.expect('the task of the event is not used', 'names no task' not in r.stdout and 'names no task' in call(*args, NEEDS=jobs(parts)).stdout)
    c.expect('the verdict without the results of the jobs', call(*args, '--output', end + '-none').returncode == 1 and 'not-a-verdict.json' in os.listdir(end + '-none') and 'verdict.json' not in os.listdir(end + '-none'))
    c.expect('a name of a run with other characters', call(*args[:-1], 'a b').returncode == 2)
    c.expect('no step', call().returncode == 2)


# ---------- the workflow ----------

@case
def workflow_file(c):
    with open(WORKFLOW, encoding='utf-8') as f:
        text = f.read()
    body = '\n'.join(x.split(' #')[0] for x in text.splitlines() if not x.lstrip().startswith('#'))
    uses = re.findall(r'uses:\s*(\S+)', body)
    c.expect('an action without a full commit hash', uses and all(re.fullmatch(r'actions/[\w-]+@[0-9a-f]{40}', u) for u in uses), uses)
    c.expect('secrets are named', 'secrets' not in body and 'token' not in body)
    c.expect('a right to write', re.findall(r'permissions:[ ]?(.*)\n((?: {6}\S.*\n)*)', body) == [('{}', '')] + [('', '      contents: read\n')] * 3, body.count('permissions:'))
    c.expect('a checkout that leaves its token', body.count('actions/checkout@') == body.count('persist-credentials: false'))
    c.expect('another event', re.search(r'^on:\n  workflow_call:\n\n', body, re.M))
    # what the author of a pull request writes never becomes part of a script
    scripts = re.findall(r'^( +)run: \|\n((?:\1  .*\n|\n)+)', body + '\n', re.M)
    c.expect('a value of GitHub inside a script', len(scripts) == 6 and not any('${{' in s for _, s in scripts), len(scripts))
    parts = {name: b for name, b in re.findall(r'^  ([\w-]+):\n((?:    .*\n|\n)+)', body.partition('\njobs:\n')[2] + '\n', re.M)}
    c.expect('the three jobs', list(parts) == [*hg.JOBS.values(), 'verdict'], list(parts))
    c.expect('the last job does not always run', re.search(r'^    needs: \[records, project-checks\]\n    if: \$\{\{ always\(\) \}\}\n', parts['verdict'], re.M))
    c.expect('the last job goes on after a failure of the verdict', parts['verdict'].count('continue-on-error') == 2 and 'continue-on-error' not in parts['records'] + parts['project-checks'])
    c.expect('the job without project code runs some', 'run_checks.py' not in parts['records'] + parts['verdict'] and 'run_checks.py' in parts['project-checks'])
    for job, b in parts.items():
        c.expect(f'{job}: the pin and the tools are not checked first', re.search(r'steps:\n      - (?:&|\*)pin\b[\s\S]*?- (?:&|\*)tools\b[\s\S]*?- (?:&|\*)same\b[\s\S]*?- (?:&|\*)project\b[\s\S]*?- (?:&|\*)base\b[\s\S]*?(?:harness_gate|run_checks)', b) and re.search(r'- (?:&|\*)base\b[\s\S]*?name: (?:Run|Give)', b))
        c.expect(f'{job}: no time limit', 'timeout-minutes:' in b)
    c.expect('the branch of the pull request is not looked at', 'TARGET: refs/heads/${{ github.event.pull_request.base.ref }}\n' in body and 'MAIN: refs/heads/${{ github.event.repository.default_branch }}\n' in body)
    c.expect('another commit of the project, or without its history', 'ref: ${{ github.event.pull_request.head.sha || github.sha }}\n          path: project\n          fetch-depth: 0\n' in body)
    c.expect('the verdict does not get what the jobs said', '          NEEDS: ${{ toJSON(needs) }}\n' in parts['verdict'])
    c.expect('the base comes from the event, which can be old', 'base.sha' not in body and body.count('${BASE:+--base "$BASE"}') == 3)
    c.expect('the folders of the jobs', all(f'name: ${{{{ needs.{job}.outputs.name }}}}\n          path: ${{{{ runner.temp }}}}/parts/{part}\n' in parts['verdict'] for part, job in hg.JOBS.items()) and '--parts "$RUNNER_TEMP/parts"' in parts['verdict'])
    c.expect('the tools are from another commit', 'repository: ${{ job.workflow_repository }}\n          ref: ${{ job.workflow_sha }}' in body)


def script(name):
    """A script of the workflow, as GitHub gives it to bash."""
    with open(WORKFLOW, encoding='utf-8') as f:
        block = f.read().partition(f'name: {name}\n')[2]
    lines = block.partition('run: |\n')[2].split('\n')
    return '\n'.join(x[10:] for x in lines[:next((i for i, x in enumerate(lines) if x.strip() and not x.startswith(' ' * 10)), len(lines))])


@case
def f20_how_it_is_called(c):
    sha, good = 'a' * 40, {'EVENT': 'pull_request', 'REF': 'refs/pull/1/merge', 'MAIN': 'refs/heads/main', 'TARGET': 'refs/heads/main', 'CALLER': 'o/project', 'TOOLS': 'o/harness'}
    good |= {'SHA': sha, 'WORKFLOW': f'o/harness/.github/workflows/harness-gate.yml@{sha}'}
    run = lambda text, folder=c.folder, **env: subprocess.run([BASH, '-e', '-c', text], env={'PATH': os.environ['PATH'], **env}, cwd=folder, capture_output=True, text=True)
    pin = script('Check how this workflow was called')
    for label, more, code in (('a pull request', {}, 0), ('a push to the main branch', {'EVENT': 'push', 'REF': 'refs/heads/main', 'TARGET': 'refs/heads/'}, 0), ('a pull request to another branch', {'TARGET': 'refs/heads/other'}, 1), ('a pull request to no branch', {'TARGET': 'refs/heads/'}, 1), ('a push to another branch', {'EVENT': 'push', 'REF': 'refs/heads/x'}, 1), ('a tag', {'EVENT': 'push', 'REF': 'refs/tags/main'}, 1),
                              ('an event with rights', {'EVENT': 'pull_request_target'}, 1), ('started by hand', {'EVENT': 'workflow_dispatch'}, 1), ('a pin to a branch', {'WORKFLOW': 'o/harness/.github/workflows/harness-gate.yml@refs/heads/main'}, 1),
                              ('no commit', {'SHA': ''}, 1), ('a short commit', {'SHA': 'aaaaaaa'}, 1), ('a short commit in the repository of the harness', {'SHA': 'aaaaaaa', 'CALLER': 'o/harness'}, 1), ('no repository', {'TOOLS': ''}, 1), ('no repository anywhere', {'TOOLS': '', 'CALLER': ''}, 1), ('in the repository of the harness', {'CALLER': 'o/harness', 'WORKFLOW': 'o/harness/.github/workflows/harness-gate.yml@refs/pull/1/merge'}, 0)):
        r = run(pin, **{**good, **more})
        c.expect(f'{label}: exit code {r.returncode}', r.returncode == code, r.stdout + r.stderr)
    p = c.empty()
    os.rename(p.root, os.path.join(c.folder, 'harness'))
    head = subprocess.run(['git', '-C', os.path.join(c.folder, 'harness'), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    same = script('Stop when the harness is from another commit')
    # the commit that a change is compared with
    p = change(c, {'src/a.txt': 'x\n'})
    os.rename(p.root, os.path.join(c.folder, 'project'))
    git = lambda *a: subprocess.run(['git', '-C', os.path.join(c.folder, 'project'), *a], check=True, capture_output=True, text=True).stdout.strip()
    old, new = git('rev-parse', 'main'), git('rev-parse', 'work')
    git('update-ref', 'refs/remotes/origin/main', new)
    base, told = script('Find the commit that a pull request is compared with'), os.path.join(c.folder, 'told')
    c.expect('the base of a pull request', run(base, EVENT='pull_request', BRANCH='main', GITHUB_ENV=told).returncode == 0 and open(told).read() == f'BASE={new}\n' and old != new)
    c.expect('a push has no base', run(base, EVENT='push', BRANCH='main', GITHUB_ENV=told + '2').returncode == 0 and not os.path.exists(told + '2'))
    c.expect('no such branch', run(base, EVENT='pull_request', BRANCH='none', GITHUB_ENV=told + '2').returncode != 0 and not os.path.exists(told + '2'))
    c.expect('the tools of the same commit', run(same, SHA=head).returncode == 0)
    c.expect('the tools of another commit', run(same, SHA=sha).returncode == 1 and run(same, os.path.join(c.folder, 'harness'), SHA=head).returncode == 1)


@case
def end_of_the_job_with_project_code(c):
    """Exit code 1 of run_checks.py is a finished job; anything above is not."""
    text = script('Run the checks and tests of the check plan')
    for code, ends, named in ((0, 0, True), (1, 0, True), (2, 2, False), (137, 137, False)):
        c.n += 1
        folder = os.path.join(c.folder, f'{c.name}-{c.n}')
        os.makedirs(folder)
        with open(os.path.join(folder, 'python3'), 'w') as f:
            f.write(f'#!/bin/sh\ncase "$*" in *run_checks.py*) echo "$*" > {folder}/args; exit {code};; *) echo {"b" * 64};; esac\n')
        os.chmod(f.name, 0o755)
        out = os.path.join(folder, 'out')
        r = subprocess.run(['bash', '-e', '-c', text], env={'PATH': f'{folder}:/usr/bin:/bin', 'RUNNER_TEMP': folder, 'GITHUB_STEP_SUMMARY': os.path.join(folder, 'summary'), 'GITHUB_OUTPUT': out, 'GITHUB_RUN_ATTEMPT': '2', 'BASE': 'x' if code else ''}, capture_output=True, text=True)
        said = open(out).read() if os.path.exists(out) else ''
        c.expect(f'exit code {code} ends the job with {r.returncode}', r.returncode == ends and (said == f'sha256={"b" * 64}\nname=harness-project-2\n') == named, (said, r.stderr[-200:]))
        c.expect('--base', ('--base x' in open(os.path.join(folder, 'args')).read()) == bool(code))


def self_test(only=()):
    """In a process of its own, because it borrows the way of running from rule_verdict_test.py."""
    r = subprocess.run([sys.executable, '-I', os.path.abspath(__file__), *only], stdin=subprocess.DEVNULL, capture_output=True, text=True)
    return [] if r.returncode == 0 else (r.stdout.strip() or r.stderr.strip()[-300:]).splitlines()


if __name__ == '__main__':
    rvt.CASES[:], rvt.__file__ = CASES, os.path.abspath(__file__)
    if len(sys.argv) > 1 and sys.argv[1].isdigit():
        print(json.dumps(rvt.run_case((int(sys.argv[1]), int(sys.argv[2])), sys.argv[3], sys.argv[4:])))
    else:
        found = rvt.self_test(sys.argv[1:])
        print('\n'.join(found) or 'self-test: every case behaved as expected')
        sys.exit(1 if found else 0)
