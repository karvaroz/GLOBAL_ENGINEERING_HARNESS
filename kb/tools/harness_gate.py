"""The steps of the workflow harness-gate.yml that need a program (K062, "Harness gate"; DESIGN-ENF-003, section 5).

  python3 -I kb/tools/harness_gate.py checks REPOSITORY --output FOLDER [--base REF] [--rules FOLDER]
  python3 -I kb/tools/harness_gate.py hash FOLDER
  python3 -I kb/tools/harness_gate.py verdict REPOSITORY --parts FOLDER --run-name NAME [--base REF]
  python3 -I kb/tools/harness_gate.py --self-test

`checks` is for the job that runs no code of the project. It writes the outcomes of these checks to a new folder, in the
form that rule_verdict.py --run reads as checks/ (K120):
  CHK-SECRETS-TREE  Gitleaks on every file of the commit
  CHK-DEPS-VULN     npm audit and composer audit on the lockfiles alone; nothing is installed
  CHK-LOCKFILE      each package manifest has a lockfile, and npm's lockfile names the same packages
  CHK-SAST-NEW      Semgrep, security rules, results of severity ERROR: those that the change adds, or all without --base
  and what check_project.py and check_supabase.py can say without running anything.
The settings of the project for these tools, and comments that silence them, are not used: a finding is settled by an
answer in a result record, not by a setting that the change could bring along. A check that does not apply is left out.
A finding, also one that a tool calls a warning, is written as FAILED: it needs an answer.
A check whose tool is missing is NOT_RUN, and one whose tool did not finish is INCONCLUSIVE. Neither is ever a pass.

`verdict` is for the last job. It takes the folders of the other jobs only when those jobs ended with success and the
folder has the hash that the job gave as its output: a folder can be replaced by code that runs in another job, an output
cannot. It gives rule_verdict.py the tasks that the pull request names, writes the summary, and passes the exit code on.
It reads from the environment: NEEDS (the results and outputs of the other jobs, as JSON) and
GITHUB_EVENT_PATH (the file in which GitHub describes the event, with the title and text of the pull request).

Limits: lockfiles of npm and Composer only are looked up for known vulnerabilities, others are INCONCLUSIVE. The names and
versions of packages go to registry.npmjs.org and packagist.org. Gitleaks leaves out some files by its own rules (K062,
"Harness gate", Limits), and only the commit is read, not its history, its submodules or files kept with Git LFS. Semgrep reads the languages in LANGUAGES. The title and
the text of a pull request are written by its author, so a wrong task there is found by the reviewer, not here.

Exit code of `checks`: 0 the outcomes are complete, whatever they say; 2 there are none. Of `verdict`: 0 the change may be
merged, or the status of the main branch was worked out; 1 it is stopped, or a job is missing; 2 no verdict.
Linux only; standard library only. Docker, npm and Composer are used when they are there.
"""
import argparse, collections, json, os, re, secrets, shutil, subprocess, sys, tempfile, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # sibling helpers; -I does not add it
import check_project as cp
import check_supabase as cs
import rule_report as rr
import rule_verdict as rv
import run_checks as rc
from rule_report import CannotFinish

# Pinned by digest. A new version is a change to this file, so older answers that rest on a check have to be given again.
GITLEAKS = 'ghcr.io/gitleaks/gitleaks@sha256:c00b6bd0aeb3071cbcb79009cb16a60dd9e0a7c60e2be9ab65d25e6bc8abbb7f'  # v8.30.1
SEMGREP = 'semgrep/semgrep@sha256:4372a1de903521f9f10f877b6caf15d150d17e1ca592582682c8d02b77cbd4f6'  # 1.140.0; the workflow pins its rules
LIMIT = 600  # seconds for one tool
# Only languages for which the pinned rules have a security rule of severity ERROR; a file that no rule is for would never count as read.
LANGUAGES = {'python': ('.py',), 'javascript': ('.js', '.jsx', '.mjs', '.cjs', '.vue', '.ts', '.tsx', '.mts', '.cts'), 'typescript': ('.ts', '.tsx', '.mts', '.cts', '.vue'), 'php': ('.php', '.phtml'), 'java': ('.java',),
             'csharp': ('.cs',), 'go': ('.go',), 'ruby': ('.rb',), 'kotlin': ('.kt', '.kts'), 'scala': ('.scala',), 'c': ('.c', '.h'),
             'dockerfile': ('dockerfile', '.dockerfile'), 'yaml': ('.yml', '.yaml'), 'terraform': ('.tf',)}
READ_AS = {'.mts': '.ts', '.cts': '.ts', '.vue': '.ts', '.phtml': '.php'}  # Semgrep takes the first three and finds nothing in them, and does not know the last
LOCKFILES = {'package.json': ('package-lock.json', 'npm-shrinkwrap.json', 'yarn.lock', 'pnpm-lock.yaml', 'bun.lock', 'bun.lockb'), 'composer.json': ('composer.lock',),
             'pyproject.toml': ('uv.lock', 'poetry.lock', 'pdm.lock'), 'Pipfile': ('Pipfile.lock',), 'Gemfile': ('Gemfile.lock',), 'Cargo.toml': ('Cargo.lock',), 'go.mod': ('go.sum',)}
NPM = ('package-lock.json', 'npm-shrinkwrap.json')
OTHERS = re.compile(r'(.*/)?([^/]*requirements[^/]*\.(txt|in)|requirements/[^/]*\.(txt|in)|setup\.(py|cfg)|environment\.ya?ml|pom\.xml|build\.(gradle(\.kts)?|sbt)|[\w.-]+\.(cs|fs|vb)proj|packages\.config|pubspec\.yaml|mix\.exs|Package\.swift|Podfile|deno\.jsonc?)')  # name packages that nothing here can look up
NPM_KEYS = ('dependencies', 'devDependencies', 'optionalDependencies', 'peerDependencies')
OF_THE_VERDICT = {'CHK-NEW-DEP-JUSTIFIED', 'CHK-SUPPRESSION-WAIVER'}  # rule_verdict.py runs these itself
OF_PROJECT = ('CHK-CI-LOCAL-PARITY', 'CHK-LOG-SENSITIVE', 'CHK-DIFF-HYGIENE', 'CHK-SRC-INVISIBLE', 'CHK-LICENSE')
OF_SUPABASE = ('CHK-RLS-ENABLED', 'CHK-SECDEF-INVENTORY', 'CHK-SERVICE-KEY-CLIENT', 'CHK-SUPA-ADVISORS')
JOBS = {'checks': 'records', 'project': 'project-checks'}  # the folder that each job of the workflow hands over
TASK = r'TASK-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*'
NOT_COMPLETE = '# This run is not complete'
MAX_SUMMARY = 900_000  # GitHub takes 1 MiB for one step


# ---------- tools ----------

def call(command, folder, env=()):
    """(exit code, printed bytes, '') of a tool, or (None, b'', why). What it says about itself is not read: only its output is."""
    env = {**{k: os.environ[k] for k in ('PATH', 'DOCKER_HOST', 'DOCKER_CONFIG') if k in os.environ}, 'HOME': folder, **dict(env)}
    try:
        p = subprocess.run(command, cwd=folder, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=LIMIT)
    except FileNotFoundError:
        return None, b'', 'the program was not found'
    except subprocess.TimeoutExpired:
        return None, b'', f'stopped after {LIMIT} seconds'
    except OSError:
        return None, b'', 'the program could not be started'
    return p.returncode, p.stdout, ''


def container(image, mounts, *args):
    """A container without network, without rights and without a place to write, apart from its own /tmp."""
    return ['docker', 'run', '--rm', '--network', 'none', '--read-only', '--tmpfs', '/tmp:mode=1777', '--cap-drop', 'ALL', '--security-opt', 'no-new-privileges', '--user', f'{os.getuid()}:{os.getgid()}',
            '--env', 'HOME=/tmp', *(x for source, target in mounts for x in ('--volume', f'{source}:{target}:ro')), image, *args]


def read_json(data):
    try:
        return json.loads(data)
    except (ValueError, RecursionError):
        return None


SCRIPT_TAG = re.compile(rb'(?i)<(/?)script(?![\w-])')
OPENS = re.compile(rb"""(?i)<script(?:[\t\n\f\r ]+[^\s=<>"'/]+(?:[\t\n\f\r ]*=[\t\n\f\r ]*(?:"[^"]*"|'[^']*'|[^\s"'=<>`]+))?)*[\t\n\f\r ]*>""")
CLOSES = re.compile(rb'(?i)</script[\t\n\f\r ]*>')
MAX_SCRIPTS = 20  # Vue takes two


def scripts_of(data):
    """The scripts of a .vue file, each on its own, so that none can hide another, with each line where it was.

    None unless its script tags are all of the plain kind, one that opens and one that closes in turn: Vue and this program could
    otherwise see the end of a script in different places."""
    out, start, at = [], None, 0
    for tag in SCRIPT_TAG.finditer(data):
        m = (CLOSES if tag[1] else OPENS).match(data, tag.start())
        if not m or tag.start() < at or bool(tag[1]) == (start is None) or len(out) == MAX_SCRIPTS:
            return None
        at = m.end()
        if tag[1]:
            out.append(b'\n' * data[:start].count(b'\n') + data[start:tag.start()])
        start = None if tag[1] else at
    return out if start is None else None


class Checks:
    """The checks for one commit, and what they found."""

    def __init__(self, change, folder, on_a_branch, rules=None):
        self.change, self.repo, self.folder, self.rules, self.items = change, change.repo, folder, rules, []
        self.head, self.base = change.head, change.base if on_a_branch else None
        self.files = {p: mode for p, (mode, _) in self.repo.tree(self.head).items()}

    def add(self, check, result, reason='', code=None, lines=(), places=()):
        """One outcome. With `lines`, what was looked at and found is stored: the verdict believes a pass only with it."""
        item = {'check': check, 'result': result, 'reason': reason, 'exit_code': code}
        if places:
            item['places'] = list(dict.fromkeys(places))
        if lines:
            name, text = f'output/{len(self.items) + 1:02d}-{check}.txt', rc.clean('\n'.join([*lines, '']).encode('utf-8', 'replace'), False).encode()
            with open(os.path.join(self.folder, name), 'xb') as f:
                f.write(text)
            item['output'] = {'file': name, 'sha256': rv.digest(text), 'cut': False}
        self.items.append(item)

    def not_finished(self, check, why, code):
        self.add(check, 'NOT_RUN' if why == 'the program was not found' else 'INCONCLUSIVE', why or 'the tool did not finish, or its output cannot be read', code)

    def text(self, path, commit=None):
        data = self.repo.read(commit or self.head, path)
        return None if data is None else data.decode('utf-8', 'replace')

    # secrets

    def secrets(self):
        with tempfile.TemporaryDirectory() as t:
            tree = os.path.join(t, 'tree')
            os.mkdir(tree)
            self.repo.export(self.head, tree)
            shutil.rmtree(os.path.join(tree, '.git'))
            real, word = {}, secrets.token_hex(4)  # as long as the word it stands for, and not known to the project
            for p in self.files:
                other = re.sub('gitleaks', word, p, flags=re.I)
                if other != p and os.path.isfile(os.path.join(tree, p)):  # Gitleaks would follow it, or leave it out because of its name; some rules need the rest of the name
                    if other in real or os.path.lexists(os.path.join(tree, other)):
                        return self.not_finished('CHK-SECRETS-TREE', 'two files have the same name but for the word "gitleaks" in other letters', None)
                    try:
                        os.makedirs(os.path.dirname(os.path.join(tree, other)), exist_ok=True)
                        os.rename(os.path.join(tree, p), os.path.join(tree, other))
                    except OSError:
                        return self.not_finished('CHK-SECRETS-TREE', 'a file and a folder have the same name but for the word "gitleaks" in other letters', None)
                    real[other] = p
            with open(os.path.join(t, 'config.toml'), 'w') as f:
                f.write('[extend]\nuseDefault = true\n')
            code, data, why = call(container(GITLEAKS, [(tree, '/src'), (os.path.join(t, 'config.toml'), '/config.toml')], 'dir', '/src', '--config', '/config.toml', '--ignore-gitleaks-allow', '--redact', '--no-banner',
                                             '--log-level', 'error', '--exit-code', '0', '--report-format', 'json', '--report-path', '-'), t)
        found = read_json(data)
        try:
            hits = sorted({(real.get(x['File'].removeprefix('/src/'), x['File'].removeprefix('/src/')), int(x['StartLine']), str(x['RuleID'])) for x in found})
        except (TypeError, KeyError, ValueError, AttributeError):
            hits = None
        if code != 0 or hits is None:
            return self.not_finished('CHK-SECRETS-TREE', why, code)
        lines = [f'Gitleaks, {GITLEAKS}', f'{len(self.files)} files of the commit {self.head} were given to it; it leaves some out by itself (K062, "Harness gate", Limits)', f'{len(hits)} results', *(f'{p}:{n} {rule}' for p, n, rule in hits)]
        self.add('CHK-SECRETS-TREE', 'FAILED' if hits else 'PASSED', f'{len(hits)} possible secrets' if hits else '', code, lines, [f'{p}:{n}' for p, n, _ in hits])

    # packages

    def manifests(self):
        """{path of a manifest that names packages: (its content or None, paths of its lockfiles)}, and the manifests of copied packages."""
        out, copied = {}, []
        for path in sorted(self.files):
            folder, name = os.path.split(path)
            if name not in LOCKFILES:
                continue
            own = [p for n in LOCKFILES[name] for p in [os.path.join(folder, n)] if p in self.files]
            if 'node_modules' in folder.split('/') or 'vendor' in folder.split('/') and not own:
                copied.append(path)
                continue
            body = read_json(self.text(path) or '') if name.endswith('.json') else None
            keys = NPM_KEYS if name == 'package.json' else ('require', 'require-dev')
            if isinstance(body, dict) and not any(body.get(k) for k in keys):
                continue
            while not own and folder and name == 'package.json':  # a workspace of npm, yarn or pnpm has its lockfile in a folder above
                folder = os.path.dirname(folder)
                own = [p for n in LOCKFILES[name] for p in [os.path.join(folder, n)] if p in self.files]
            out[path] = body, own
        return out, copied

    def lockfiles(self, manifests, copied):
        bad, lines = [], []
        for path, (body, locks) in manifests.items():
            lock = locks[0] if locks else None
            why = '' if lock else 'no lockfile'
            if path.endswith('.json') and not isinstance(body, dict):
                why = 'it cannot be read'
            elif len(locks) > 1:  # which one counts depends on the tool
                why = f'more than one lockfile: {", ".join(locks)}'
            elif lock and os.path.basename(lock) in NPM:
                locked = read_json(self.text(lock) or '')
                mine = os.path.relpath(os.path.dirname(path) or '.', os.path.dirname(lock) or '.')
                there = locked['packages'].get('' if mine == '.' else mine) if isinstance(locked, dict) and isinstance(locked.get('packages'), dict) else None
                if not isinstance(there, dict):
                    why = 'the lockfile does not name it'
                elif any((body.get(k) or {}) != (there.get(k) or {}) for k in NPM_KEYS):
                    why = 'the lockfile was made for other packages or versions'
                elif odd := self.other_address(locked['packages']):
                    why = f'the lockfile gives {odd} an address of another package or version'
            lines.append(f'{path}: {why or "as in " + lock}')
            if why:
                bad.append(path)
        lines += self.left_out(copied)
        if manifests:
            self.add('CHK-LOCKFILE', 'FAILED' if bad else 'PASSED', f'{len(bad)} manifests without a lockfile that fits' if bad else '', None, lines, [f'{p}:1' for p in bad])

    @staticmethod
    def other_address(packages):
        """A package that npm would fetch as another one than npm audit looks up. Addresses that do not have the form of the registry are not judged."""
        for place, x in packages.items():
            x = x if isinstance(x, dict) else {}
            name, url = str(x.get('name') or place.rpartition('node_modules/')[2]), urllib.parse.unquote(str(x.get('resolved') or '')).partition('#')[0].partition('?')[0]
            if '/-/' in url and not url.endswith(f"/{name}/-/{name.rpartition('/')[2]}-{str(x.get('version')).partition('+')[0]}.tgz"):
                return name
        return None

    @staticmethod
    def left_out(copied):
        return [f'not looked at, because they are manifests of copied packages in node_modules/ or vendor/: {len(copied)}', *copied[:50]] if copied else []

    def vulnerabilities(self, manifests, copied):
        """One outcome for each package with a known vulnerability, with its version and all its advisories: a new advisory for the same package is a new finding."""
        check = 'CHK-DEPS-VULN'
        known_names = {n for names in LOCKFILES.values() for n in names}
        # every lockfile, not only the one next to a manifest: a second one could hide what is installed
        locks = sorted(p for p in self.files if os.path.basename(p) in known_names and 'node_modules' not in p.split('/'))
        read, found = [], 0
        for why, paths in (('there is no lockfile for', [p for p, (_, own) in manifests.items() if not own]), ('nothing here can look up the packages of', [p for p in sorted(self.files) if OTHERS.fullmatch(p) and 'node_modules' not in p.split('/')])):
            if paths:
                self.add(check, 'INCONCLUSIVE', f'{why} {len(paths)} files, such as {paths[0]}', None, paths)
        for lock in locks:
            folder, name = os.path.split(lock)
            source = os.path.join(folder, 'composer.json' if name == 'composer.lock' else 'package.json')
            body, data = read_json(self.text(source) or ''), self.text(lock)
            if name not in (*NPM, 'composer.lock'):
                self.add(check, 'INCONCLUSIVE', f'nothing here can look up {lock}')
                continue
            keep = ('name', 'version', 'workspaces', 'overrides', *NPM_KEYS) if name in NPM else ('require', 'require-dev')  # no setting that could leave something out
            with tempfile.TemporaryDirectory() as t:
                for n, text in ((os.path.basename(source), json.dumps({k: body[k] for k in keep if k in body} if isinstance(body, dict) else {})), (name, data or '')):
                    with open(os.path.join(t, n), 'w', encoding='utf-8') as f:
                        f.write(text)
                if name in NPM:
                    for n in ('user', 'global'):
                        open(os.path.join(t, n), 'w').close()
                    code, out, why = call(['npm', 'audit', '--package-lock-only', '--ignore-scripts', '--json', '--registry=https://registry.npmjs.org/', f'--userconfig={t}/user', f'--globalconfig={t}/global'], t)
                else:
                    code, out, why = call(['composer', 'audit', '--locked', '--format=json', '--no-interaction', '--no-plugins', '--no-scripts'], t, {'COMPOSER_HOME': t}.items())
            rows = (self.of_npm if name in NPM else self.of_composer)(read_json(out), read_json(data or ''))
            if rows is None or code is None or (code == 0) != (not rows):
                self.not_finished(check, why, code)
                continue
            read.append(f'{lock}: {len(rows)} packages with something known')
            found += len(rows)
            for package, versions, known in rows:
                self.add(check, 'FAILED', f'{lock}: {package} {" ".join(versions) or "(version not known)"}: {", ".join(known)}', code)
        if read and not found:
            self.add(check, 'PASSED', '', 0, read + self.left_out(copied))

    @staticmethod
    def of_npm(o, lock):
        try:
            out = []
            for name, v in sorted(o['vulnerabilities'].items()):
                known = sorted({f"{a['url'].rpartition('/')[2]} ({a['severity']})" for a in v['via'] if isinstance(a, dict)})  # a plain name points to another package of the list
                if known:
                    out.append((name, sorted({str(lock['packages'].get(n, {}).get('version', '')) for n in v['nodes']} - {''}), known))
            return out
        except (TypeError, KeyError, AttributeError):
            return None

    @staticmethod
    def of_composer(o, lock):
        try:
            versions = {p['name']: str(p['version']) for p in [*lock['packages'], *lock.get('packages-dev', [])]}
            known = collections.defaultdict(set)
            for name, rows in dict(o['advisories'] or {}).items():
                known[name] |= {str(a.get('cve') or a['advisoryId']) for a in (rows.values() if isinstance(rows, dict) else rows)}
            for name in dict(o.get('abandoned') or {}):
                known[name].add('abandoned')
            return [(n, [versions[n]] if n in versions else [], sorted(k)) for n, k in sorted(known.items())]
        except (TypeError, KeyError, AttributeError, ValueError):
            return None

    # code

    def static_analysis(self):
        check, code_of = 'CHK-SAST-NEW', lambda p: {lang for lang, ends in LANGUAGES.items() if os.path.basename(p).lower().endswith(ends)}
        mine = sorted(p for p in (self.change.project.changed if self.base else self.files) if code_of(p))
        now = [p for p in mine if self.files.get(p) in ('100644', '100755')]
        if not now:
            return
        if not self.rules:
            return self.add(check, 'NOT_RUN', 'no folder with the rules was given')
        configs = [os.path.join(here, 'security') for lang in sorted(set().union(*map(code_of, now))) for here, folders, _ in os.walk(os.path.join(self.rules, lang)) if 'security' in folders]
        if not configs:
            return self.add(check, 'INCONCLUSIVE', 'there are no rules for these languages')
        with tempfile.TemporaryDirectory() as t:
            unread, texts, made = [], {}, {}
            for side, commit in [('head', self.head)] + [('base', self.base)] * bool(self.base):
                os.makedirs(os.path.join(t, 'src', side))
                for p in mine:
                    data = self.repo.read(commit, p)
                    if data is None:
                        unread += [p] * (side == 'head' and p in now)
                        continue
                    texts[side, p] = data.decode('utf-8', 'replace').split('\n')
                    parts = scripts_of(data) if p.lower().endswith('.vue') else [data]
                    if parts is None:  # read as a whole, for what it may show, but this does not count as read
                        parts = [data]
                        unread += [p] * (side == 'head' and p in now)
                    extra = READ_AS.get(os.path.splitext(p)[1].lower(), '')
                    for part in parts:
                        to = f'{side}/{len(made) if extra else "same"}/{p}{extra}'  # a file with a new name gets a folder of its own, so that no other one is in its way
                        made[to] = p
                        os.makedirs(os.path.dirname(os.path.join(t, 'src', to)), exist_ok=True)
                        with open(os.path.join(t, 'src', to), 'wb') as f:
                            f.write(part)
            code, data, why = call(container(SEMGREP, [(os.path.join(t, 'src'), '/src'), (os.path.realpath(self.rules), '/rules')], 'semgrep', 'scan', '--metrics', 'off', '--disable-version-check', '--disable-nosem',
                                             '--x-ignore-semgrepignore-files', '--no-git-ignore', '--max-target-bytes', '0', '--severity', 'ERROR', '--json', '--quiet',
                                             *(x for c in configs for x in ('--config', '/rules/' + os.path.relpath(c, self.rules))), '/src'), t)
        o = read_json(data)
        try:
            hits, scanned = collections.defaultdict(list), {p.removeprefix('/src/') for p in o['paths']['scanned']}
            for x in o['results']:
                to, n = x['path'].removeprefix('/src/'), int(x['start']['line'])
                side, path = to.split('/')[0], made[to]
                hits[side].append((path, n, str(x['check_id']), texts[side, path][n - 1].strip()))
            errors = sorted({str(e.get('path', '')).removeprefix('/src/') + ' ' + str(e.get('level')) for e in o['errors']})
        except (TypeError, KeyError, ValueError, AttributeError, IndexError):
            code, hits, errors, scanned = None, None, [], set()
        if code != 0 or hits is None:
            return self.not_finished(check, why, code)
        old = collections.Counter((rule, text) for _, _, rule, text in hits['base'])  # by its text, so that moved code is not new
        new = []
        for path, n, rule, text in sorted(hits['head']):
            if old[rule, text]:
                old[rule, text] -= 1
            else:
                new.append((path, n, rule))
        other = sorted(p for p in (self.change.project.changed if self.base else self.files) if p in self.files and p not in now)
        unread = sorted({*unread, *(p for to, p in made.items() if to.startswith('head/') and p in now and to not in scanned)})
        lines = [f'Semgrep, {SEMGREP}', f'{len(configs)} folders of rules, severity ERROR', f'{len(now)} files' + (' that the change adds or alters' if self.base else ''), f'{len(new)} results',
                 *(f'{p}:{n} {rule}' for p, n, rule in new), *(f'not read: {p}' for p in unread), *(f'problem: {e}' for e in errors),
                 *([f'other files, for which there is no rule: {len(other)}', *other[:200]] if other else [])]
        if new:
            self.add(check, 'FAILED', f'{len(new)} results', code, lines, [f'{p}:{n}' for p, n, _ in new])
        if unread or errors or not new:
            self.add(check, 'INCONCLUSIVE' if unread or errors else 'PASSED', 'some files could not be read completely' if unread or errors else '', code, lines)

    # the tools of the harness

    def of_the_harness(self):
        rows = []
        with self.change.clean_copy(self.head) as root:
            for work, names in ((lambda: cp.run(root, self.base, today=self.change.now.date().isoformat()), OF_PROJECT), (lambda: cs.run(root), OF_SUPABASE)):
                try:
                    rows += work()[0]
                except Exception:  # for example a file of the project that is not what its name says
                    rows += [{'check': n, 'status': '', 'message': 'the tool stopped at something in the project that it cannot read'} for n in names]
        for r in rows:
            if r['check'] in OF_THE_VERDICT or r['status'] == 'N/A':
                continue
            self.add(r['check'], {'PASS': 'PASSED', 'FAIL': 'FAILED', 'WARN': 'FAILED'}.get(r['status'], 'INCONCLUSIVE'), r['message'], None, [r['status'], r['message']])

    def run(self):
        self.secrets()
        found, copied = self.manifests()
        self.lockfiles(found, copied)
        self.vulnerabilities(found, copied)
        self.static_analysis()
        self.of_the_harness()


def checks(root, folder, base=None, rules=None, now=None):
    """(exit code, outcomes, message). run.json is written last, so a folder without it is not complete."""
    clock = lambda: (now or rc.datetime.datetime.now(rc.datetime.timezone.utc)).isoformat(timespec='seconds')
    try:
        started = clock()
        change = rr.with_time_limit(rr.TIME_LIMIT, lambda: rc.Change(root, base, now))
        folder = rc.new_folder(change.project, folder)
        mine = Checks(change, folder, bool(base), rules)
        mine.run()
        out = rv.hide({'format': rc.FORMAT, 'commit': change.head, **({'base': change.base} if base else {}), 'started_at': started, 'ended_at': clock(), 'checks': mine.items})
        with open(os.path.join(folder, 'run.json'), 'x', encoding='utf-8') as f:
            f.write(json.dumps(out, indent=1) + '\n')
    except CannotFinish as e:
        return 2, None, rv.hide(str(e))
    except Exception as e:  # the type only, never the content of a file
        return 2, None, f'unexpected {type(e).__name__}'
    return 0, out, ''


def render_checks(o):
    """The table of the outcomes. A finding without a place is named in a result record by its hash."""
    rows = []
    for i in o['checks']:
        name = rv.digest(json.dumps([i.get('reason'), i.get('output')], sort_keys=True).encode())
        where = rr.places([(p, '') for p in i['places']]) if 'places' in i else f'`records`, `{name}`' if i['result'] == 'FAILED' else '-'
        rows.append((i['check'], i['result'], rr.show(i['reason'][:300]) if i['reason'] else '-', where))
    return '\n'.join(['# Harness checks', '', '**Not a verdict.** FAILED means that something was found, and it needs an answer.', '', f"Commit `{o['commit'][:12]}`.", '', *rr.table(('Check', 'Result', 'Reason', 'Place'), rows)])


# ---------- the last job ----------

def folder_hash(folder):
    """SHA-256 over the names and contents of all files; '' when the folder cannot be read or holds something else than files."""
    def no(error):
        raise error
    files = {}
    try:
        for here, folders, names in os.walk(folder, onerror=no):
            for n in folders + names:
                path = os.path.join(here, n)
                if os.path.islink(path) or n in names and not os.path.isfile(path):
                    return ''
                if n in names:
                    with open(path, 'rb') as f:
                        files[os.path.relpath(path, folder)] = rv.digest(f.read())
    except OSError:
        return ''
    return rv.Repo.all_hash(files) if files else ''


def pull_request(path):
    """(title, text) of the pull request, from the file of the event: a long text does not fit in a variable."""
    try:
        with open(path, encoding='utf-8') as f:
            of = json.load(f)['pull_request']
        return str(of.get('title') or ''), str(of.get('body') or '')
    except (OSError, ValueError, RecursionError, KeyError, TypeError, AttributeError):
        return '', ''


def named_tasks(title, body):
    """The tasks that a pull request names: in its title, and in lines of its text that start with "Task:" or "Tasks:"."""
    lines = re.findall(r'(?im)^[ \t>*-]*tasks?\**[ \t]*:(.*)$', body or '')
    return sorted({t for text in [title or '', *lines] for t in re.findall(rf'(?<![\w-]){TASK}', text)})


def last_job(root, parts, name, base=None, needs='', title='', body='', out=None, **more):
    """(exit code, output of the verdict or None, text of the summary)."""
    said, problems, tasks = read_json(needs), [], named_tasks(title, body)
    said = said if isinstance(said, dict) else {}
    with tempfile.TemporaryDirectory() as t:
        folder = out or os.path.join(t, 'run')
        os.makedirs(folder)
        for part, job in JOBS.items():
            state = said.get(job) if isinstance(said.get(job), dict) else {}
            expected = (state.get('outputs') or {}).get('sha256') or ''
            if state.get('result') != 'success':
                result = str(state.get('result'))
                problems.append(f'the job "{job}" did not end with success, but with "{result if result in ("failure", "cancelled", "skipped") else "nothing"}"; its results do not count')
            elif not expected or folder_hash(os.path.join(parts, part)) != expected:
                problems.append(f'the folder of the job "{job}" is missing, or is not the one that the job made; its results do not count')
            else:
                shutil.copytree(os.path.join(parts, part), os.path.join(folder, part))
        if base and not tasks:
            problems.append('the pull request names no task: put its ID in the title, or in a line that starts with "Task:"')
        code, o, message = rv.verdict(root, base, run=(folder, name), tasks=tasks, **more)
    text = rv.render(o) if o else f'# Rule verdict\n\n**No verdict:** {message}\n'
    if problems:
        text = '\n'.join([NOT_COMPLETE, '', '**The change may not be merged on this run.**' if base else '**This run gives no status that counts.**', '', *(f'- {p}' for p in problems), '', text])
    return (2 if code == 2 else 1 if problems else {3: 0}.get(code, code)), o, text


def main():
    ap = argparse.ArgumentParser(description='Steps of the workflow harness-gate.yml.')
    ap.add_argument('--self-test', action='store_true')
    sub = ap.add_subparsers(dest='step')
    a = sub.add_parser('checks', help='run the checks that need no code of the project')
    a.add_argument('repository')
    a.add_argument('--output', metavar='FOLDER', required=True, help='new or empty folder outside the repository')
    a.add_argument('--base', help='the main branch; leave it out when the commit is on it already')
    a.add_argument('--rules', metavar='FOLDER', help='a copy of the repository semgrep-rules')
    a = sub.add_parser('hash', help='print the hash of a folder')
    a.add_argument('folder')
    a = sub.add_parser('verdict', help='take what the other jobs handed over, and give the verdict')
    a.add_argument('repository')
    a.add_argument('--parts', metavar='FOLDER', required=True, help='folder with checks/ and project/')
    a.add_argument('--run-name', metavar='NAME', required=True)
    a.add_argument('--base')
    a.add_argument('--output', metavar='FOLDER', help='new folder for what counted in this run, and verdict.json, or not-a-verdict.json when the run is not complete')
    a = ap.parse_args()
    if a.self_test:
        return subprocess.call([sys.executable, '-I', os.path.join(HERE, 'harness_gate_test.py')])
    sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
    if a.step == 'hash':
        found = folder_hash(a.folder)
        print(found)
        return 0 if found else 2
    if a.step == 'checks':
        code, o, message = checks(a.repository, a.output, a.base or None, a.rules)
        print(render_checks(o) if o else f'harness_gate: no outcomes: {message}')
        return code
    if a.step == 'verdict':
        if not re.fullmatch(r'[\w./:@#-]{1,300}', a.run_name):
            ap.error('the name of the run is an address or a number')
        run = os.path.join(a.output, 'run') if a.output else None
        code, o, text = last_job(a.repository, a.parts, a.run_name, a.base or None, os.environ.get('NEEDS', ''), *pull_request(os.environ.get('GITHUB_EVENT_PATH', '')), run)
        if a.output and o:
            # the outcome in it can be MAY_MERGE while the run is not complete, so it does not get the name of a verdict
            with open(os.path.join(a.output, 'not-a-verdict.json' if text.startswith(NOT_COMPLETE) else 'verdict.json'), 'x', encoding='utf-8') as f:
                f.write(json.dumps(o, indent=1) + '\n')
        print(text if len(text.encode()) < MAX_SUMMARY else text.encode()[:MAX_SUMMARY].decode('utf-8', 'ignore') + '\n\n**The rest is left out here. All of it is in the stored file.**')
        return code
    ap.error('name a step')


if __name__ == '__main__':
    sys.exit(main())
