"""Rule report (K100 group C; TASK-ENF-003): which mandatory rules apply to a project, and which have a check.

  python3 -I kb/tools/rule_report.py REPOSITORY [--base REF] [--trigger NAME ...]
  python3 -I kb/tools/rule_report.py --self-test

Without --base it looks at every file of the project. With --base it looks at what changed since the commit
where REF and HEAD parted, uncommitted and new files included, and reads each changed file before and after.
Triggers come from kb/policy/rule-triggers.csv, the patterns that raise them from trigger-patterns.json, and
the rules from rule-proof-map.csv.

It reads no results, so it never says that a rule is satisfied: every rule is "not proven here" and the status
is always "partly enforced". A pattern can miss something. Triggers that were not raised and paths that no
pattern explains are therefore listed for a person to confirm.

Read-only: nothing is written, no network is used and file contents are never printed. Files that usually hold
secrets are not opened, and symbolic links are not followed. Exit code 0 for a finished report. Exit code 2 when
something could not be read; a report printed then is marked INCOMPLETE. Standard library only.
"""
import argparse, collections, csv, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # sibling helpers; -I does not add it
from check_project import is_manifest, manifest_deps
from project_common import MAX_BYTES, lineno, tracked_files

POLICY = os.path.join(os.path.dirname(HERE), 'policy')
STATES = {'no check': 'no check', 'listed, not built': 'no check', 'reports only': 'reports only',
          'reports only, permanently': 'reports only', 'follows project CI': 'reports only', 'can block': 'can block'}
KINDS = {'paths', 'content', 'packages'}
CHANGES = {'files or lines removed', 'file in a new module folder'}
PAGE_TYPES = {'html', 'htm', 'mdx'}  # not a technology of their own, but they can hold forms
MODULE_PARENTS = {'apps', 'packages', 'services', 'modules', 'plugins', 'libs', 'src'}
SECRET_FILE = re.compile(r'(^|/)(\.env[^/]*|\.netrc|\.pgpass|id_(rsa|dsa|ecdsa|ed25519)|credentials[^/]*\.json|[^/]*\.(pem|key|p12|pfx|jks|keystore))$', re.I)
PROJECT_LIST = 40


class CannotFinish(Exception):
    pass


# ---------- policy files ----------

def load_policy():
    def rows(name):
        with open(os.path.join(POLICY, name), encoding='utf-8', newline='') as f:
            return list(csv.DictReader(f))
    with open(os.path.join(POLICY, 'trigger-patterns.json'), encoding='utf-8') as f:
        patterns = json.load(f)
    triggers = {r['trigger']: r['applies_when'] for r in rows('rule-triggers.csv')}
    rules = rows('rule-proof-map.csv')
    probs = policy_problems(patterns, triggers, rules)
    if probs:
        raise CannotFinish('policy files: ' + '; '.join(probs))
    return patterns, triggers, rules


def rule_triggers(rule):
    return {t for t in rule['applies_when'].split() if t != 'or'}


def policy_problems(patterns, triggers, rules):
    """Every trigger has patterns or a reason why files cannot show it, and every rule can be placed."""
    probs, pats = [], patterns['triggers']
    probs += [f'{t}: no patterns and not marked declared only' for t in sorted(set(triggers) - set(pats))]
    probs += [f'{t}: patterns for an unknown trigger' for t in sorted(set(pats) - set(triggers))]
    entries = list(pats.items()) + [(x['name'], x) for x in patterns['technologies']]
    for name, e in entries:
        for k in ('trigger', 'covered_by'):
            if e.get(k) and e[k] not in triggers:
                probs.append(f'{name}: {k} names an unknown trigger')
        if not (KINDS | {'always', 'change', 'declared_only', 'trigger'}) & {k for k in e if e[k]}:
            probs.append(f'{name}: no patterns and not marked declared only')
        if 'change' in e and e['change'] not in CHANGES:
            probs.append(f'{name}: unknown kind of change')
        for k in KINDS & set(e):
            for p in e[k]:
                try:
                    re.compile(p, re.I | re.M)
                except re.error as err:
                    probs.append(f'{name}: {k} pattern does not compile ({err})')
    for r in rules:
        if rule_triggers(r) - set(triggers) or r['state_today'] not in STATES:
            probs.append(f"{r['rule_id']}: unknown trigger or check state")
    return probs


class Matcher:
    """One entry of trigger-patterns.json."""

    def __init__(self, entry):
        self.rx = {k: re.compile('|'.join(f'(?:{p})' for p in entry[k]), re.I | re.M) for k in KINDS if entry.get(k)}
        self.reads_text = entry.get('reads_text', False)

    def where(self, f):
        """Where the entry matches a file: '' for its path, ':12' for a line, None for no match."""
        rx = self.rx.get('paths')
        if rx and any(rx.search(p) for p in f['paths']):
            return ''
        rx = self.rx.get('packages')
        if rx and any(rx.search(n) for n in f['packages']):
            return ''
        rx = self.rx.get('content')
        if rx and (self.reads_text or not f['document']):
            for i, text in enumerate(f['texts']):
                m = rx.search(text)
                if m:
                    return f':{lineno(text, m.start())}' if i == 0 and f['current'] else ' (earlier version)'
        return None


# ---------- reading the project ----------

def split_words(path):
    """UserProfile.tsx -> User-Profile.tsx, so that word patterns see both words."""
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', '-', path)


def file_type(rel):
    return os.path.splitext(os.path.basename(rel))[1].lstrip('.').lower()


class Project:
    def __init__(self, root, base=None):
        self.root = os.path.realpath(root)
        self.problems, self.not_read = [], {}
        # GIT_ variables of a hook would point git at another repository
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        if not os.path.isdir(self.root):
            raise CannotFinish('the repository folder does not exist')
        top = self.git('rev-parse', '--show-toplevel')
        if top is None:
            if base or os.path.lexists(os.path.join(self.root, '.git')):
                raise CannotFinish('git cannot read this repository')
            listed, self.source = tracked_files(self.root)
            self.files = sorted(os.path.relpath(p, self.root).replace(os.sep, '/') for p in listed)
        else:
            if os.path.realpath(top.rstrip('\n')) != self.root:
                raise CannotFinish('give the top folder of the repository')
            self.source = 'git, with new files that are not ignored'
            self.files = self.names('ls-files', '-co', '--exclude-standard')
        self.files = [f for f in self.files if os.path.lexists(os.path.join(self.root, f))]
        self.base = self.changed = None
        self.removed, self.new_modules = [], []
        if base:
            self.copy_index()
            self.read_change(base)

    def git_bytes(self, *args):
        """Output of a read-only git command, or None. It starts no file monitor."""
        try:
            r = subprocess.run(['git', '-C', self.root, '-c', 'core.fsmonitor=false', *args], capture_output=True, env=self.env)
        except OSError:
            return None
        return r.stdout if r.returncode == 0 else None

    def git(self, *args):
        out = self.git_bytes(*args)
        return None if out is None else out.decode('utf-8', 'surrogateescape')

    def copy_index(self):
        """Let git use a copy of its index: `git diff` refreshes the index, which would change the project."""
        index = os.path.join(self.root, (self.git('rev-parse', '--git-path', 'index') or '').rstrip('\n'))
        if os.path.isfile(index):
            self.temporary = tempfile.TemporaryDirectory()  # removed when the project object goes away
            self.env['GIT_INDEX_FILE'] = os.path.join(self.temporary.name, 'index')
            shutil.copyfile(index, self.env['GIT_INDEX_FILE'])

    def names(self, *args):
        out = self.git(*args, '-z')
        if out is None:
            raise CannotFinish(f'git {args[0]} failed')
        return sorted({p for p in out.split('\0') if p})

    def read_change(self, base):
        commit = self.git('rev-parse', '--verify', '--quiet', '--end-of-options', base + '^{commit}')
        if not commit:
            raise CannotFinish('the --base commit is unknown')
        start = self.git('merge-base', commit.strip(), 'HEAD')
        if not start:
            raise CannotFinish('--base and HEAD have no commit in common')
        self.base = start.strip()
        diff = ('diff', '--no-renames', '--no-ext-diff', '--no-textconv')
        before = set(self.names('ls-tree', '-r', '--name-only', self.base))
        new = set(self.names('ls-files', '-o', '--exclude-standard'))
        # the working tree and HEAD: work that is committed but undone on disk still counts
        self.changed = sorted(set(self.names(*diff, '--name-only', self.base)) | new
                              | set(self.names(*diff, '--name-only', self.base, 'HEAD')))
        self.before = before
        for line in (self.git(*diff, '--numstat', '-z', self.base) or '').split('\0'):
            parts = line.split('\t', 2)
            if len(parts) == 3 and parts[1] != '0':
                self.removed.append(parts[2])
        old = {m for p in before for m in modules(p)}
        self.new_modules = [p for p in self.changed if p not in before and modules(p) - old]

    def lines(self, rel, data):
        if len(data) > MAX_BYTES:
            self.not_read[rel] = 'larger than 2 MB'
        elif b'\0' in data[:1024] and not data.startswith((b'\xff\xfe', b'\xfe\xff')):
            self.not_read[rel] = 'not text'
        else:
            enc = 'utf-16' if data.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8'
            return data.decode(enc, 'replace')
        return None

    def read(self, rel, earlier=False):
        """A file with its paths, texts and package names; with earlier=True also the version at the base."""
        full, texts, current = os.path.join(self.root, rel), [], False
        if SECRET_FILE.search(rel):
            self.not_read[rel] = 'may hold secrets'
        else:
            if os.path.islink(full):
                self.not_read[rel] = 'symbolic link'
            elif os.path.isdir(full):
                self.not_read[rel] = 'separate repository (submodule)'
            elif os.path.lexists(full):
                try:
                    with open(full, 'rb') as f:
                        text = self.lines(rel, f.read(MAX_BYTES + 1))
                except OSError:
                    text = None
                    self.problems.append(f'could not read {show(rel)}')
                if text is not None:
                    texts, current = [text], True
            if earlier and rel in self.before:
                data = self.git_bytes('cat-file', 'blob', f'{self.base}:{rel}')
                if data is None and self.not_read.get(rel) != 'separate repository (submodule)':
                    self.problems.append(f'could not read the earlier version of {show(rel)}')
                text = None if data is None else self.lines(rel, data)
                if text is not None:
                    texts.append(text)
        packages = set()
        if is_manifest(rel):
            for t in texts:
                names, _ = manifest_deps(rel, t)
                if names is None:
                    self.problems.append(f'could not read the package names in {show(rel)}')
                packages |= names or set()
        return {'rel': rel, 'paths': {rel, split_words(rel)}, 'type': file_type(rel), 'packages': packages,
                'texts': texts, 'current': current}


def modules(path):
    p = path.split('/')
    out = {p[0]} if len(p) > 1 else set()
    if len(p) > 2 and p[0].lower() in MODULE_PARENTS:
        out.add('/'.join(p[:2]))
    return out


# ---------- which triggers and technologies ----------

def detect(project, patterns, declared):
    """Triggers raised by files (name -> places), technologies, unexplained paths and unknown file types."""
    documents, locks, plain = (set(patterns[k]) for k in ('text_types', 'lock_files', 'plain_types'))
    pats = patterns['triggers']
    matchers = {n: Matcher(e) for n, e in pats.items() if KINDS & set(e)}
    wide = {n for n in matchers if pats[n].get('scope') == 'project'}
    weak = {n for n in matchers if pats[n].get('weak')}
    techs = [(t, Matcher(t)) for t in patterns['technologies'] if KINDS & set(t)]
    subject = set(project.changed if project.changed is not None else project.files)
    raised, used, unknown, unexplained = (collections.defaultdict(list) for _ in range(4))
    for rel in sorted(set(project.files) | subject):
        f = project.read(rel, earlier=project.changed is not None and rel in subject)
        f['document'] = f['type'] in documents or os.path.basename(rel) in locks
        explained = set()
        for name, m in matchers.items():
            if rel not in subject and name not in wide:
                continue
            at = m.where(f)
            if at is not None:
                raised[name].append((rel, at))
                explained |= {name} - wide
        if rel in subject and not explained:
            unexplained['nothing'].append(rel)
        elif rel in subject and explained <= weak and (f['type'] not in plain or f['type'] in PAGE_TYPES):
            unexplained['file type'].append(rel)
        known = False
        for t, m in techs:
            if m.where(f) is not None:
                used[t['name']].append(rel)
                known = True
        if not known and f['type'] and f['type'] not in plain and not any((rel, '') in raised[n][-1:] for n in wide):
            unknown[f['type']].append(rel)
    if project.changed is None or project.changed:
        for n, e in pats.items():
            if e.get('always') == 'any changed file':
                raised[n] = []
    for n, e in pats.items():
        if e.get('always') == 'every run':
            raised[n] = []
        found = {'files or lines removed': project.removed, 'file in a new module folder': project.new_modules}.get(e.get('change'))
        if found:
            raised[n] = [(p, '') for p in found] + raised[n]
    raised = {n: v for n, v in raised.items() if v or 'always' in pats[n]}
    on = set(raised) | set(declared)
    missing = {t['name']: used[t['name']] for t, _ in techs if used.get(t['name'])}
    covered = {t['name']: t['covered_by'] for t, _ in techs if t.get('covered_by') in on}
    known = {t['name']: raised.get(t['trigger'], []) for t in patterns['technologies'] if t.get('trigger') in on}
    return raised, known, missing, covered, unexplained, dict(unknown)


# ---------- the report ----------

def show(path):
    """A file name as inline code; control characters and backticks cannot change the report."""
    return '`' + ''.join(c if c.isprintable() and c != '`' else '?' for c in path).replace('|', '\\|') + '`'


def places(items, k=3):
    return ', '.join(show(p) + at for p, at in items[:k]) + (f' and {len(items) - k} more' if len(items) > k else '')


def count(n, noun):
    return f'{n} {noun}' + ('' if n == 1 else 's')


def table(head, rows):
    return ['| ' + ' | '.join(head) + ' |', '|' + '---|' * len(head)] + ['| ' + ' | '.join(map(str, r)) + ' |' for r in rows] + ['']


def render(project, patterns, triggers, rules, declared):
    raised, known, found, covered, unexplained, unknown = detect(project, patterns, declared)
    missing = [n for n in found if n not in covered]
    on = set(raised) | set(declared)
    pats, diff = patterns['triggers'], project.changed is not None
    out = [f'# Rule report: {show(os.path.basename(project.root))}', '']
    if project.problems:
        out += ['**INCOMPLETE. Do not rely on this report.** Rules may be missing, because:', '']
        out += [f'- {p}' for p in sorted(set(project.problems))] + ['']
    out += ['**Status: partly enforced.** This report shows which mandatory rules apply. It reads no results, so every '
            'rule below is not proven here.', '']
    if missing or unknown:
        out += ['**Technologies without a profile: ' + (', '.join(missing) or 'none known, but see the file types below') + '.** '
                'Before design or building, each one needs the owner\'s recorded answer (K084, step 4).', '']
    else:
        out += ['No technology without a profile was found.', '']
    if diff:
        out += [f'Compared with commit `{project.base[:12]}`, uncommitted work included: {count(len(project.changed), "changed file")}.', '']
    else:
        out += [f'Whole project: {count(len(project.files), "file")} (list from {project.source}).', '']

    out += ['## Technologies', '']
    rows = [(n, 'yes', places(v) or 'declared') for n, v in known.items()] + [(n, f'covered by `{covered[n]}`; confirm' if n in covered else '**no**', places([(p, '') for p in v])) for n, v in found.items()]
    rows += [(f'Unknown file type {show("." + t)}', '**not known**', places([(p, '') for p in v])) for t, v in sorted(unknown.items())]
    out += table(('Technology', 'Profile', 'Found in'), rows) if rows else ['None found.', '']

    out += ['## Triggers', '', 'A trigger decides which rules apply.', '', '**Declared:** ' + (', '.join(f'`{t}`' for t in declared) or 'none') + '.', '']
    out += table(('Detected', 'Because of'), [(f'`{t}`', places(raised[t]) or pats[t]['always']) for t in triggers if t in raised])
    out += ['**Not raised.** Confirm that each one really does not apply. If one does, run the report again with `--trigger`.', '']
    rows = []
    for t, when in triggers.items():
        if t not in on:
            e = pats[t]
            why = e.get('declared_only') or ('Nothing changed' if 'always' in e else 'Needs `--base`' if 'change' in e and not diff
                                          else 'Not seen in the change' if 'change' in e else 'No file matched')
            rows.append((f'`{t}`', when, why))
    out += table(('Trigger', 'Applies when', 'Why not raised'), rows)

    out += ['## Paths that no pattern explains', '']
    for k, note in (('nothing', 'No pattern matches'), ('file type', 'Only the file type is known, so sign-in, data or other work inside may be missed, in')):
        found = unexplained[k]
        limit = len(found) if diff else PROJECT_LIST
        if found:
            out += [f'{note} {count(len(found), "file")}. A person must say which triggers they need, if any.', '']
            out += [f'- {show(p)}' for p in found[:limit]]
            out += [f'- and {len(found) - limit} more, not listed'] if len(found) > limit else []
            out += ['']
    if not any(unexplained.values()):
        out += ['None.', '']
    out += ['## Files judged by their path only', '']
    by = collections.defaultdict(list)
    for p, why in sorted(project.not_read.items()):
        if not diff or p in project.changed:
            by[why].append((p, ''))
    out += [f'- {why}: {count(len(v), "file")}, {places(v, len(v) if diff else 3)}' for why, v in sorted(by.items())] or ['None.']

    match = [r for r in rules if rule_triggers(r) & on]
    areas = collections.OrderedDict()
    for r in match:
        areas.setdefault(r['standard'].strip('_').replace('-', ' '), []).append(r)
    names = ('no check', 'reports only', 'can block')
    out += ['', '## Rules that apply, by area', '', f'{len(match)} of {len(rules)} mandatory rules apply.', '']
    totals = [(a, len(rs), *(sum(STATES[r['state_today']] == s for r in rs) for s in names)) for a, rs in areas.items()]
    totals.append(('**All**', *(sum(t[i] for t in totals) for i in range(1, 5))))
    out += table(('Area', 'Rules', 'No check', 'Reports only', 'Can block'), totals)
    out += ['"Can block" means that a linked check exists and can stop work. It may cover only part of its rule, and it was not run here.', '',
            '## Every rule that applies', '', 'Result of every rule: not proven here.', '']
    for a, rs in areas.items():
        out += [f'### {a}', '']
        out += table(('Rule', 'Raised by', 'Proof needed', 'Due', 'Linked check'), [
            (r['rule_id'], ', '.join(t for t in triggers if t in rule_triggers(r) & on),
             ' + '.join(x for x in (r['proof'], r['also_needs']) if x)
             + (f" ({r['assess_rule_when_building']})" if r['assess_rule_when_building'] else ''),
             r['blocks'], STATES[r['state_today']] + (": the project's own CI" if r['state_today'] == 'follows project CI' else '')) for r in rs])
    return '\n'.join(out).rstrip() + '\n'


def report(root, base=None, declared=()):
    """(exit code, report, message)."""
    try:
        patterns, triggers, rules = load_policy()
        wrong = [t for t in declared if t not in triggers]
        if wrong:
            raise CannotFinish(f"unknown trigger: {', '.join(wrong)}; known: {', '.join(triggers)}")
        project = Project(root, base)
        text = render(project, patterns, triggers, rules, list(dict.fromkeys(declared)))
        return (2, text, 'incomplete report') if project.problems else (0, text, '')
    except CannotFinish as e:
        return 2, '', str(e)
    except Exception as e:  # never a clean report after an unexpected error; the type only, not file contents
        return 2, '', f'unexpected {type(e).__name__}'


# ---------- self-test ----------

STYLES = [  # file type, trigger it must raise, content
    ('.tsx', 'personal-data', '<input name="customerEmail" />'), ('.tsx', 'money', 'return totalPrice'), ('.cs', 'money', 'int TotalCents;'),
    ('.tsx', 'personal-data', 'const phoneNumber = x'), ('.html', 'auth', '<input type="password">'), ('.php', 'auth', 'if (Auth::check()) {}'),
    ('.py', 'auth', 'if request.user.is_staff: pass'), ('.ts', 'auth', 'if (user.role !== "admin") return'), ('.ts', 'auth', 'process.env.OPENAI_API_KEY'),
    ('.ts', 'data', 'await db.insert(users)'), ('.js', 'data', 'await User.findOne({})'), ('.py', 'data', 'Item.objects.filter(a=1)'),
    ('.go', 'data', 'rows, err := db.QueryContext(ctx, q)'), ('.php', 'data', '$c = new mysqli($h);'), ('.py', 'data', 'q = """SELECT *\n  FROM a"""'),
    ('.php', 'data', 'UPDATE clientes c SET a = 1'), ('.js', 'api', 'usersRouter.post("/x", save)'), ('.py', 'api', '@bp.route("/x")'),
    ('.go', 'api', 'func x(w http.ResponseWriter) {}'), ('.cs', 'api', 'app.MapPost("/x", y);'), ('.java', 'api', '@RestController class A {}'),
    ('.ts', 'integration', 'import { Resend } from "resend"'), ('.py', 'integration', 'import boto3'), ('.swift', 'integration', 'URLSession.shared'),
    ('.php', 'file-upload', '$request->file("avatar")'), ('.go', 'file-upload', 'f, h, err := r.FormFile("a")'), ('.py', 'file-upload', 's3.put_object(a)'),
    ('.py', 'ai', 'from langchain_openai import ChatOpenAI'), ('.ts', 'ai', 'const m = "claude-opus-5"'), ('.ts', 'ai', 'useChat({})'),
    ('.sql', 'removal', 'drop table public.orders;'), ('.json', 'new-infrastructure', '{"crons": []}'), ('.xml', 'personal-data', 'android.permission.READ_CONTACTS')]


def _snapshot(root):
    snap = {}
    for d, dirs, fs in os.walk(root):
        for n in fs + dirs:
            p = os.path.join(d, n)
            s = os.lstat(p)
            digest = None
            if os.path.isfile(p) and not os.path.islink(p) and os.access(p, os.R_OK):
                with open(p, 'rb') as f:
                    digest = hashlib.sha256(f.read()).hexdigest()
            snap[os.path.relpath(p, root)] = (digest, s.st_mode, s.st_mtime_ns)
    return snap


def self_test():
    probs = []
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    if not shutil.which('git'):
        return ['git not installed: self-test needs it']

    def check(name, ok):
        if not ok:
            probs.append(name)

    with tempfile.TemporaryDirectory() as t:
        def write(root, files):
            for rel, body in files.items():
                p = os.path.join(root, rel)
                os.makedirs(os.path.dirname(p), exist_ok=True)
                with open(p, 'wb') as f:
                    f.write(body if isinstance(body, bytes) else body.encode())

        def run_git(root, *a):
            subprocess.run(['git', '-C', root, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', '-c', 'commit.gpgsign=false',
                            '-c', 'core.hooksPath=/dev/null', *a], check=True, capture_output=True)

        def repo(name, first, then=None, delete=()):
            r = os.path.join(t, name)
            os.makedirs(r)
            run_git(r, 'init', '-q')
            write(r, first)
            run_git(r, 'add', '-A')
            run_git(r, 'commit', '-qm', 'one')
            if then is not None:
                write(r, then)
                for d in delete:
                    os.remove(os.path.join(r, d))
                run_git(r, 'add', '-A')
                run_git(r, 'commit', '-qm', 'two')
            return r

        def raised(text):
            part = text.split('| Detected |')[-1].split('**Not raised.**')[0]
            return set(re.findall(r'^\| `([a-z:-]+)` \|', part, re.M))

        def unexplained(text):
            return text.split('## Paths that no pattern explains')[-1].split('\n## ')[0]

        app = {'package.json': '{"dependencies": {"next": "16", "react": "19"}}', 'next.config.ts': 'export default {}\n',
               'src/lib/math.ts': 'export const one = 1\nexport const two = 2\n', 'notes.txt': 'plain\n'}
        texts = []

        def go(root, base='HEAD~1', declared=(), code=0, name=''):
            c, text, msg = report(root, base, declared)
            check(f'{name}: exit code {c}, expected {code} ({msg})', c == code)
            texts.append((name, text))
            return text

        # an undeclared migration adds the data rules
        r = repo('migration', app, {'supabase/migrations/1_a.sql': 'create table a (id int);\n'})
        os.utime(os.path.join(r, 'notes.txt'), (1, 1))  # makes git want to refresh its index
        before = _snapshot(r)
        text = go(r, name='migration')
        check('the project was changed by the report', _snapshot(r) == before)
        check('migration: data not raised', 'data' in raised(text))
        patterns, _, rules = load_policy()
        for x in rules:
            if 'data' in rule_triggers(x) and f"| {x['rule_id']} |" not in text:
                probs.append(f"migration: data rule {x['rule_id']} missing")
        check('Next.js needs no profile', 'No technology without a profile' in text and 'JavaScript or TypeScript outside Next.js | covered by `stack:nextjs`; confirm' in text)
        check('a rule without a matching trigger was listed', '| INC-' not in text and 'SEC-PHP' not in text)
        # an undeclared upload handler
        r = repo('upload', app, {'src/app/api/avatar/route.ts': 'export async function POST(r: Request) {\n  const d = await r.formData()\n}\n'})
        check('upload: file-upload not raised', 'file-upload' in raised(go(r, name='upload')))
        # work that is not committed, and a path nothing explains
        r = repo('open', app, {'notes.txt': 'other\n'})
        write(r, {'zzz/strange.qqq': 'x\n', 'supabase/migrations/2.sql': 'select 1;\n'})
        text = go(r, name='uncommitted')
        check('uncommitted migration not seen', 'data' in raised(text))
        check('unexplained path not listed', '`zzz/strange.qqq`' in unexplained(text) and '`notes.txt`' in unexplained(text))
        check('unknown file type not named', 'Unknown file type `.qqq`' in text)
        check('new top-level folder not seen', 'new-system-or-module' in raised(text))
        # technology without a profile, at the top
        r = repo('python', {**app, 'tool/run.py': 'print(1)\n'})
        text = go(r, None, name='python')
        check('Python not named at the top', re.search(r'without a profile: [^\n]*Python', text.split('\n## ')[0]))
        # something removed: whole file, single line, and an access check that only the earlier version shows
        r = repo('removal', {**app, 'src/lib/x.ts': 'await requireUser(getUser())\nexport const a = 1\n'}, {'src/lib/x.ts': 'export const a = 1\n'})
        text = go(r, name='removed line')
        check('removed line: removal not raised', 'removal' in raised(text))
        check('removed access check: auth not raised', 'auth' in raised(text))
        r = repo('deleted', app, {}, ['src/lib/math.ts'])
        check('deleted file: removal not raised', 'removal' in raised(go(r, name='deleted file')))
        r = repo('committed', app, {'supabase/migrations/1_a.sql': 'select 1;\n'})
        os.remove(os.path.join(r, 'supabase/migrations/1_a.sql'))
        check('committed but undone migration not seen', 'data' in raised(go(r, name='undone')))
        # declared triggers
        text = go(repo('declared', app), None, ['bug-fix', 'bug-fix'], name='declared')
        check('declared trigger not listed once', '**Declared:** `bug-fix`.' in text)
        check('declared trigger adds no rules', re.search(r'^\| [A-Z0-9-]+ \| [^|]*bug-fix', text, re.M))
        check('declared only trigger not listed as not raised', re.search(r'^\| `refactor` \| .* \| Task type REFACTOR \|$', text, re.M))
        go(r, None, ['no-such'], 2, 'unknown trigger')
        # contents and secret files are never shown; odd names cannot break the report
        canary = 'canary-7f3a'
        r = repo('quiet', app, {'src/lib/total.ts': f'export const price = "{canary}"\n', '.env.local': f'API_KEY={canary}\n', 'src/auth/`a|\nb.ts': f'const password = "{canary}"\n'})
        os.symlink('/etc/hostname', os.path.join(r, 'linked.ts'))
        text = go(r, name='quiet')
        check('file contents printed', canary not in text)
        check('secret file or link not listed as unread', 'may hold secrets: 1 file' in text and 'symbolic link: 1 file' in text)
        check('odd file name breaks a line', 'src/auth/?a\\|?b.ts' in text)
        # ways a file can be overlooked: joined words, UTF-16, size, package names, commits made on the base branch
        big = 'x' * MAX_BYTES + 'y'
        r = repo('shapes', app, {'src/lib/myRefundTotal.ts': 'x\n', 'src/lib/a.ts': 'const f = "multipart/form-data"\n'.encode('utf-16'),
                                 'src/lib/big.ts': big})
        text = go(r, name='shapes')
        check('joined words not split', '`src/lib/myRefundTotal.ts`' not in unexplained(text) and 'money' in raised(text))
        check('UTF-16 file not read', 'file-upload' in raised(text))
        check('large file not listed as unread', 'larger than 2 MB: 1 file' in text)
        r = repo('package', {'package.json': '{}'}, {'package.json': '{"dependencies": {"@acme/x-sdk": "1", "express": "5"}, "main": "a.js"}', 'a.js': 'x\n'})
        text = go(r, name='package')
        check('package name not seen', 'integration' in raised(text))
        check('technologies without a profile not named', re.search(r'without a profile: [^\n]*JavaScript[^\n]*Express', text))
        r = repo('branch', app)
        run_git(r, 'branch', 'feature')
        write(r, {'supabase/migrations/9.sql': 'select 1;\n'})
        run_git(r, 'add', '-A')
        run_git(r, 'commit', '-qm', 'on the base branch')
        run_git(r, 'branch', 'other')
        run_git(r, 'checkout', '-q', 'feature')
        check('a commit on the base branch counted as a change', 'every-change' not in raised(go(r, 'other', name='branch')))
        # the state of the linked checks
        states = {x['state_today'] for x in rules}
        text = go(r, None, list(load_policy()[1]), name='every trigger')
        total = re.search(r'^\| \*\*All\*\* \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|$', text, re.M)
        want = [sum(x['state_today'] in k for x in rules) for k in
                (states, ('no check', 'listed, not built'), ('reports only', 'reports only, permanently', 'follows project CI'), ('can block',))]
        check('totals do not match the map', total and [int(n) for n in total.groups()] == want)
        # styles of code that an earlier version of the patterns missed
        text = go(repo('styles', app, {f'x/{i}{ext}': body for i, (ext, _, body) in enumerate(STYLES)}), name='styles')
        for i, (ext, want, body) in enumerate(STYLES):
            one = {'rel': 'x', 'paths': {'x/y' + ext}, 'type': ext.rsplit('.')[-1], 'packages': set(), 'texts': [body], 'current': True, 'document': False}
            check(f'{want} not raised by: {body[:50]!r}', Matcher(patterns['triggers'][want]).where(one) is not None)
        text = go(repo('texts', app, {'zz/page.md': 'Our privacy policy.\nselect a from b\n'}), name='texts')
        check('text document: legal text not seen, or read as code', 'legal' in raised(text) and 'data' not in raised(text))
        check('code known only by its type not listed', '`x/plain.go`' in unexplained(
            go(repo('weak', app, {'x/plain.go': 'package x\n'}), name='weak')))
        for name in ('.travis.yml', 'app.yaml', 'Pulumi.yaml', 'template.yaml', 'a/deploy.yaml'):
            text = go(repo('platform-' + re.sub('[^a-z]', '', name), app, {name: 'apiVersion: v1\nkind: Pod\n'}), name=name)
            check(f'platform not named: {name}', 'No technology without a profile' not in text)
        # speed on one very long line
        for unit in ('<script ', 'select a ', 'db', 'upload', 'customerEmail', 'a.b(', 'update x ', '"@', ' ', 'NSx'):
            one = {'rel': 'x', 'paths': {'x'}, 'type': 'js', 'packages': set(), 'texts': [unit * (100_000 // len(unit))], 'current': True, 'document': False}
            for n, e in patterns['triggers'].items():
                if e.get('content'):
                    start = time.monotonic()
                    Matcher(e).where(one)
                    check(f'{n}: slow on a long line of {unit!r}', time.monotonic() - start < 3)
        # cannot finish
        check('unknown commit gives a report', go(r, 'nope', code=2, name='unknown commit') == '')
        go(r, '--output=x', code=2, name='option as commit')
        go(os.path.join(t, 'none'), None, code=2, name='no folder')
        go(os.path.join(r, 'src'), None, code=2, name='subfolder')
        r = repo('broken', app, {'package.json': '{ "dependencies": '})
        check('broken manifest: not marked incomplete', '**INCOMPLETE' in go(r, code=2, name='broken manifest'))
        r = repo('locked', app, {'src/lib/math.ts': 'x\n'})
        real_open = open
        def deny(p, *a, **k):  # a file mode does not stop the root user
            if str(p).endswith('math.ts'):
                raise PermissionError(p)
            return real_open(p, *a, **k)
        globals()['open'] = deny
        try:
            check('unreadable file: not marked incomplete', '**INCOMPLETE' in go(r, code=2, name='unreadable file'))
        finally:
            del globals()['open']
        # a folder without git
        plain = os.path.join(t, 'plain')
        write(plain, {'index.php': '<?php echo 1;\n'})
        check('folder without git: PHP not seen', 'stack:php' in raised(go(plain, None, name='no git')))
        go(plain, 'HEAD', code=2, name='no git with base')

        for name, text in texts:
            check(f'{name}: claims a result', not re.search(r'\b(fully enforced|passed|met|satisfied|compliant)\b', text, re.I))
            check(f'{name}: status missing', not text or '**Status: partly enforced.**' in text)

    # the policy check itself
    patterns, triggers, rules = load_policy()
    for name, change in {
            'trigger without patterns': lambda p, t: p['triggers'].pop('money'),
            'empty entry': lambda p, t: p['triggers'].update(money={}),
            'patterns for an unknown trigger': lambda p, t: p['triggers'].update(nope={'paths': ['x']}),
            'broken pattern': lambda p, t: p['triggers'].update(money={'paths': ['(']}),
            'unknown kind of change': lambda p, t: p['triggers'].update(money={'change': 'x'}),
            'new trigger': lambda p, t: t.update(brandnew='x')}.items():
        p, tr = json.loads(json.dumps(patterns)), dict(triggers)
        change(p, tr)
        check(f'policy check misses: {name}', policy_problems(p, tr, rules))
    def fail(*_):
        raise MemoryError('secret detail')
    keep = globals()['load_policy']
    globals()['load_policy'] = fail
    try:
        check('an unexpected error gives a report or shows its detail', report('.') == (2, '', 'unexpected MemoryError'))
    finally:
        globals()['load_policy'] = keep
    keep = globals()['policy_problems']
    globals()['policy_problems'] = lambda *a: ['planted']
    try:
        check('a wrong policy file gives a report', report('.')[:2] == (2, ''))
    finally:
        globals()['policy_problems'] = keep
    return probs


def main():
    ap = argparse.ArgumentParser(description='Which mandatory rules apply to a project, and which have a check. Read-only.')
    ap.add_argument('repository', nargs='?', help='top folder of the project')
    ap.add_argument('--base', help='compare with this commit or branch; without it, the whole project is read')
    ap.add_argument('--trigger', action='append', default=[], metavar='NAME', help='declare a trigger; can be repeated')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        probs = self_test()
        print('\n'.join(probs) or 'self-test: every case behaved as expected')
        return 1 if probs else 0
    if not a.repository:
        ap.error('name the repository')
    code, text, message = report(a.repository, a.base, a.trigger)
    sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
    sys.stdout.write(text)
    if message:
        print(f'rule_report: {message}', file=sys.stderr)
    return code


if __name__ == '__main__':
    sys.exit(main())
