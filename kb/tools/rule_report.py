"""Rule report (K100 group C; TASK-ENF-003): which mandatory and recommended rules apply to a
project, and which have a check.

  python3 -I kb/tools/rule_report.py REPOSITORY [--base REF] [--trigger NAME ...]
  python3 -I kb/tools/rule_report.py --self-test

Without --base it looks at every file of the project. With --base it looks at what changed since the commit
where REF and HEAD parted: committed, staged, unstaged and new files. It reads each changed file before and after.
Triggers come from kb/policy/rule-triggers.csv, the patterns that raise them from trigger-patterns.json, and
the rules from rule-proof-map.csv.

It reads no results, so it never says that a rule is satisfied: every rule is "not proven here" and the status
is always "partly enforced". A pattern can miss something. Triggers that were not raised and paths that no
pattern explains are therefore listed for a person to confirm.

Read-only: nothing in the project is written, no network is used, no program of the project is started and file
contents are never printed. Files that usually hold secrets are compared, not searched. Symbolic links are not
followed. Not seen: files that git ignores, work inside a submodule, and a file mode or line endings changed but not
staged. Seen as changed although it may not be: a file that git stores in another form, for example with Git LFS.
Git may update time stamps inside .git when the index is split or sparse.

Exit code 0 for a finished report. Exit code 2 when something could not be read or the time limit was reached; a
report printed then is marked INCOMPLETE. Standard library only.
"""
import argparse, bisect, collections, csv, difflib, functools, hashlib, json, os, re, shutil, signal, stat, subprocess, sys, tempfile, threading, time, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # sibling helpers; -I does not add it
from check_project import is_manifest, manifest_deps
from project_common import MAX_BYTES, SKIP_DIRS, is_record, lineno

POLICY = os.path.join(os.path.dirname(HERE), 'policy')
STATES = {'no check': 'no check', 'listed, not built': 'no check', 'reports only': 'reports only',
          'reports only, permanently': 'reports only', 'follows project CI': 'reports only', 'can block': 'can block'}
KINDS = {'paths', 'content', 'packages'}
CHANGES = {'files or lines removed', 'file in a new module folder'}
PAGE_TYPES = {'html', 'htm', 'mdx'}  # not a technology of their own, but they can hold forms
MODULE_PARENTS = {'apps', 'packages', 'services', 'modules', 'plugins', 'libs', 'src'}
SECRET_FILE = re.compile(r'(^|/)(\.env[^/]*|\.netrc|\.pgpass|\.npmrc|\.pypirc|\.htpasswd|\.git-credentials|\.aws/credentials|\.docker/config\.json|'
                         r'id_(rsa|dsa|ecdsa|ed25519)|(credentials|service[-_]?account)[^/]*\.json|secrets?\.(ya?ml|json|toml)|'
                         r'[^/]*\.(pem|key|p12|pfx|jks|keystore|tfvars))$', re.I)
SCRIPTS = {'python': 'py', 'ruby': 'rb', 'node': 'js', 'deno': 'ts', 'php': 'php', 'perl': 'pl', 'bash': 'sh', 'zsh': 'sh', 'sh': 'sh'}
SUBMODULE, LINK = '160000', '120000'  # git's file modes
SEPARATE = 'separate repository: run the report there too'
TIME_LIMIT = 600  # seconds
OWNER_FACETS = ('auth', 'legal')  # GOV-DOD-007
NEAR = 3  # a match this many lines from a changed line counts as touched
COMPARE_LIMIT = 4_000_000, 200_000  # old lines times new lines, and pairs of equal lines; above one of them, everything between the first and last change counts as changed
SPARSE = 'not on disk because of a git flag'
FULL_NAME = 'give the full name, such as refs/heads/main, refs/remotes/origin/main or refs/tags/v1'
PROJECT_LIST = 40


class CannotFinish(Exception):
    pass


@functools.lru_cache(maxsize=None)  # the self-test uses each pattern many times
def pattern(text):
    return re.compile(text, re.I | re.M)


# ---------- policy files ----------

def load_policy(level='MUST'):
    """(patterns, triggers, rules of this level); all rows are checked, whatever the level."""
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
    return patterns, triggers, [r for r in rules if r['level'] == level]


def rule_triggers(rule):
    return {t for t in rule['applies_when'].split() if t != 'or'}


def policy_problems(patterns, triggers, rules):
    """Every trigger has patterns or a reason why files cannot show it, and every rule can be placed."""
    probs, pats = [], patterns['triggers']
    probs += [f'{t}: no patterns and not marked declared only' for t in sorted(set(triggers) - set(pats))]
    probs += [f'{t}: patterns for an unknown trigger' for t in sorted(set(pats) - set(triggers))]
    entries = list(pats.items()) + [(x['name'], x) for x in patterns['technologies']]
    for name, e in entries:
        for k, names in (('trigger', [e['trigger']] if e.get('trigger') else []), ('covered_by', e.get('covered_by', []))):
            if set(names) - set(triggers):
                probs.append(f'{name}: {k} names an unknown trigger')
        if not (KINDS | {'always', 'change', 'declared_only', 'trigger'}) & {k for k in e if e[k]}:
            probs.append(f'{name}: no patterns and not marked declared only')
        if 'change' in e and e['change'] not in CHANGES:
            probs.append(f'{name}: unknown kind of change')
        for k in KINDS & set(e):
            for p in e[k]:
                try:
                    pattern(p)
                except re.error as err:
                    probs.append(f'{name}: {k} pattern does not compile ({err})')
    for r in rules:
        if rule_triggers(r) - set(triggers) or r['state_today'] not in STATES:
            probs.append(f"{r['rule_id']}: unknown trigger or check state")
        if r['level'] not in ('MUST', 'SHOULD'):
            probs.append(f"{r['rule_id']}: unknown level")
    return probs


class Matcher:
    """One entry of trigger-patterns.json."""

    def __init__(self, entry):
        self.rx = {k: pattern('|'.join(f'(?:{p})' for p in entry[k])) for k in KINDS if entry.get(k)}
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
                    return f':{lineno(text, m.start())}' if i == 0 and f['current'] else ' (stored version)'
        return None

    def touched(self, f, at):
        """Where the entry matches in or near changed text; None when only text that the change leaves as it was matches.
        What cannot be compared counts as changed: a new, deleted or unreadable version, or only a new file mode."""
        changes = f.setdefault('changes', compare(f))
        if at == '' or not changes:
            return at
        for text, starts, ends in changes:
            for m in self.rx['content'].finditer(text):
                i = bisect.bisect_right(starts, m.end()) - 1  # the last part that starts before the match ends
                if i >= 0 and ends[i] >= m.start():
                    return f':{lineno(text, m.start())}' if f['current'] and text is f['texts'][0] else ' (stored version)'
        return None


def compare(f):
    """[(text, starts, ends)] of a changed file: where the changed parts, with the lines near them, start and end in the
    text, in order. [] when nothing can be compared."""
    was, out = f['was'], []
    if was is None or not f['current'] or any('\ufffd' in t for t in f['texts']):  # different unreadable letters look alike
        return []
    for text in f['texts']:
        if text == was:
            continue
        old, new = ([x.rstrip('\r') for x in t.split('\n')] for t in (was, text))
        top = next((i for i, (a, b) in enumerate(zip(old, new)) if a != b), min(len(old), len(new)))
        end = next((i for i, (a, b) in enumerate(zip(old[top:][::-1], new[top:][::-1])) if a != b), min(len(old), len(new)) - top)
        a, b = old[top:len(old) - end], new[top:len(new) - end]
        often = collections.Counter(b)
        if len(a) * len(b) > COMPARE_LIMIT[0] or sum(often[x] for x in a) > COMPARE_LIMIT[1]:
            parts = [(0, len(a), 0, len(b))]
        else:
            parts = [p[1:] for p in difflib.SequenceMatcher(None, a, b).get_opcodes() if p[0] != 'equal']
        for t, spans in ((text, [p[2:] for p in parts]), (was, [p[:2] for p in parts])):
            line = [0, *(m.end() for m in re.finditer('\n', t)), len(t) + 1]  # where each line starts; then the end
            if spans:
                out.append((t, [line[max(top + i - NEAR, 0)] for i, _ in spans], [line[min(top + j + NEAR, len(line) - 1)] - 1 for _, j in spans]))
    return out


# ---------- reading the project ----------

def split_words(path):
    """UserProfile.tsx -> User-Profile.tsx, so that word patterns see both words."""
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', '-', path)


def file_type(rel):
    return os.path.splitext(os.path.basename(rel))[1].lstrip('.').lower()


def blob_id(like, size, parts):
    """The name git gives to this content, with the same kind of hash as `like`."""
    h = (hashlib.sha256 if len(like) == 64 else hashlib.sha1)(b'blob %d\0' % size)
    for x in parts:
        h.update(x)
    return h.hexdigest()


class Project:
    """The project's files. git only lists files and reads stored versions; this class compares them with the disk.

    git's own comparison (`git diff`, `git status`) runs filters and hooks that the project configures, rewrites the
    index, and skips files with the assume-unchanged or skip-worktree flag.
    """

    def __init__(self, root, base=None):
        self.root = os.path.realpath(root)
        self.problems, self.not_read = [], {}
        # GIT_ variables of a hook would point git at another repository
        self.env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        self.env.update(LC_ALL='C', GIT_OPTIONAL_LOCKS='0', GIT_NO_REPLACE_OBJECTS='1',
                        GIT_NO_LAZY_FETCH='1', GIT_ALLOW_PROTOCOL='',  # never fetch missing objects
                        GIT_GRAFT_FILE=os.devnull)  # like a stored commit graph, it can give a commit false parents
        if not os.path.isdir(self.root):
            raise CannotFinish('the repository folder does not exist')
        self.base = self.changed = None
        self.base_name = ''
        self.before, self.head, self.index, self.sparse, self.removed, self.new_modules = {}, {}, {}, set(), [], []
        top = self.git('rev-parse', '--show-toplevel')
        if top is None:
            inside = [os.path.lexists(os.path.join(self.root, n)) for n in ('.git', 'HEAD', 'objects')]
            if base is not None or inside[0] or all(inside[1:]) or self.git('rev-parse', '--git-dir') is not None:
                raise CannotFinish('git cannot read this repository, or it has no working files')
            self.source, new = 'the folder, because it is not a git repository', self.walk()
        else:
            if os.path.realpath(top.rstrip('\n')) != self.root:
                raise CannotFinish('give the top folder of the repository')
            self.source = 'git, with new files; files that git ignores are not looked at'
            for line in self.records('ls-files', '-s', '-t', '-z'):
                meta, path = line.split('\t', 1)
                tag, mode, sha, _ = meta.split(' ')
                self.check_inside(path)
                self.index.setdefault(path, []).append((mode, sha))
                if tag == 'S' and self.disk(path) == 'absent':
                    self.sparse.add(path)
                    self.not_read[path] = SPARSE
            new = self.records('ls-files', '-o', '--exclude-standard', '-z')
        self.files = set(new) | {f for f in self.index if self.present(f)}
        if base is not None:
            self.read_change(base, set(new))
        else:
            for f in set(self.index) - self.files:
                self.not_read[f] = 'deleted on disk, but not in git'
        self.files = sorted(self.files)

    # git, for listing and for stored versions only

    def git_run(self, *args, limit=None):
        """(output, error text) of a read-only git command; output is None when it failed. limit: most bytes to read."""
        with tempfile.TemporaryFile() as err:
            try:
                with subprocess.Popen(['git', '-C', self.root, '-c', 'core.fsmonitor=false', '-c', 'core.hooksPath=/dev/null',
                                       '-c', 'core.commitGraph=false', '-c', 'advice.graftFileDeprecated=false',
                                       '-c', 'core.ignoreCase=false', *args],
                                      stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=err, env=self.env) as proc:
                    try:
                        out = proc.stdout.read(-1 if limit is None else limit)
                        if limit is not None and len(out) == limit:
                            proc.kill()
                            return out, ''
                        proc.wait()
                    except BaseException:  # the time limit: leaving `with` would wait for git
                        proc.kill()
                        raise
            except OSError:
                raise CannotFinish('git could not be started')
            err.seek(0)
            return (out if proc.returncode == 0 else None), err.read().decode('utf-8', 'replace')

    def git(self, *args):
        out, _ = self.git_run(*args)
        return None if out is None else out.decode('utf-8', 'surrogateescape')

    def records(self, *args):
        out, err = self.git_run(*args)
        if out is None:
            raise CannotFinish(f'git {args[0]} failed')
        if err.strip():  # for example a folder that git could not open
            self.problems.append(f'git {args[0]} reported a problem, so files may be missing')
        return [x for x in out.decode('utf-8', 'surrogateescape').split('\0') if x]

    def check_inside(self, path):
        """git never stores such a path itself, but reads one from an index or tree made by hand."""
        if os.path.isabs(path) or '..' in re.split(r'[/\\]' if os.sep != '/' else '/', path):
            raise CannotFinish('git lists a path outside the project')

    def tree(self, commit):
        out = {}
        for line in self.records('ls-tree', '-r', '-z', commit):
            meta, path = line.split('\t', 1)
            mode, _, sha = meta.split(' ')
            self.check_inside(path)
            out[path] = [(mode, sha)]
        return out

    # the disk

    def walk(self):
        found = []

        def failed(_):
            self.problems.append('could not open a folder')
        for d, dirs, names in os.walk(self.root, onerror=failed):
            rel = os.path.relpath(d, self.root).replace(os.sep, '/')
            prefix = '' if rel == '.' else rel + '/'
            for x in list(dirs):
                if x in SKIP_DIRS or os.path.islink(os.path.join(d, x)):
                    dirs.remove(x)
                    self.not_read[prefix + x] = 'symbolic link' if x not in SKIP_DIRS else 'folder of installed packages, not looked at'
            found += [prefix + n for n in names]
        return found

    def disk(self, rel):
        """What is at this path now: file, folder, link, behind a link, special, absent or unreadable."""
        full = os.path.join(self.root, rel.rstrip('/'))
        if os.path.realpath(os.path.dirname(full)) != os.path.dirname(full):
            return 'behind a link'
        try:
            mode = os.lstat(full).st_mode
        except (FileNotFoundError, NotADirectoryError):
            return 'absent'
        except OSError:
            self.problems.append(f'could not read {show(rel)}')
            return 'unreadable'
        return 'file' if stat.S_ISREG(mode) else 'folder' if stat.S_ISDIR(mode) else 'link' if stat.S_ISLNK(mode) else 'special'

    def present(self, rel):
        """Whether a tracked path is still there; a file replaced by a folder is not."""
        module = any(m == SUBMODULE for m, _ in self.index[rel])
        return rel in self.sparse or self.disk(rel) not in (('absent',) if module else ('absent', 'folder'))

    def open(self, rel):
        """A regular file, opened so that a link or a pipe put in its place is not followed or waited for."""
        fd = os.open(os.path.join(self.root, rel), os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0)
                     | getattr(os, 'O_BINARY', 0))
        if not stat.S_ISREG(os.fstat(fd).st_mode):
            os.close(fd)
            raise OSError('not a regular file')
        return os.fdopen(fd, 'rb')

    def same(self, rel, entry):
        """Whether the disk holds this stored version. A file that differs only in line endings is the same."""
        mode, sha = entry
        kind = self.disk(rel)
        if mode == SUBMODULE:
            if kind != 'folder':
                return False
            if not os.path.lexists(os.path.join(self.root, rel, '.git')):
                return True  # not checked out
            head = self.git('-C', rel, 'rev-parse', 'HEAD')
            return head is not None and head.strip() == sha
        if (kind, mode == LINK) not in (('file', False), ('link', True)):
            return False
        if kind == 'link':
            target = os.fsencode(os.readlink(os.path.join(self.root, rel)))
            return blob_id(sha, len(target), [target]) == sha
        try:
            with self.open(rel) as f:
                if blob_id(sha, os.fstat(f.fileno()).st_size, iter(lambda: f.read(1 << 20), b'')) == sha:
                    return True
                f.seek(0)
                data = f.read(MAX_BYTES + 1)
        except OSError:
            self.problems.append(f'could not read {show(rel)}')
            return False
        data = data.replace(b'\r\n', b'\n')
        return blob_id(sha, len(data), [data]) == sha

    # what changed

    def find(self, base):
        """(full name, commit) of --base. git's own lookup also takes a tag, or a file in .git, that has the name of a
        branch. Here a short name is only a branch, HEAD or a commit ID, and anything else needs its full name."""
        name, steps = re.fullmatch(r'(.*?)((?:[~^]\d*)*)', base, re.S).groups()
        found = {}
        if name in ('HEAD', '@'):
            found['HEAD'] = self.git('rev-parse', '--verify', 'HEAD')
        else:
            for full in [name] if name.startswith('refs/') else ['refs/heads/' + name, 'refs/remotes/' + name]:
                sha = self.git('show-ref', '--verify', '--hash', full)
                if sha:
                    found[full] = sha
            if re.fullmatch('[0-9a-fA-F]{4,64}', name):
                for sha in (self.git('rev-parse', '--disambiguate=' + name) or '').split():
                    if self.git('cat-file', '-t', sha) == 'commit\n':
                        found[sha] = sha
        if len(found) > 1:
            raise CannotFinish('the --base name has more than one meaning; ' + FULL_NAME)
        full, sha = found.popitem() if found else ('', None)
        commit = sha and self.git('rev-parse', '--verify', '--quiet', sha.strip() + steps + '^{commit}')
        if not commit:
            raise CannotFinish('the --base commit is unknown; ' + FULL_NAME)
        return full + steps, commit.strip()

    def read_change(self, base, new):
        self.base_name, commit = self.find(base)
        start = self.git('merge-base', commit, 'HEAD')
        if not start:
            raise CannotFinish('--base and HEAD have no commit in common')
        self.base = start.strip()
        self.before, self.head = self.tree(self.base), self.tree('HEAD')
        changed = set(new)
        for p in set(self.before) | set(self.head) | set(self.index):
            was = self.before.get(p)
            here = p in self.files
            if self.head.get(p) != was or self.index.get(p) != was or not here or (p not in self.sparse and not self.same(p, was[0])):
                changed.add(p)
                if was and (not here or p not in self.head or p not in self.index):
                    self.removed.append(p)
        self.changed = sorted(changed)
        old = {m for p in self.before for m in modules(p)}
        self.new_modules = [p for p in self.changed if p not in self.before and modules(p) - old]

    def note(self, rel, why):
        self.not_read[rel] = f'{SPARSE}; {why}' if rel in self.sparse else why

    def text(self, rel, data):
        if len(data) > MAX_BYTES:
            self.note(rel, 'larger than 2 MB')
        elif b'\0' in data[:1024] and not data.startswith((b'\xff\xfe', b'\xfe\xff')):
            self.note(rel, 'not text')
        else:
            enc = 'utf-16' if data.startswith((b'\xff\xfe', b'\xfe\xff')) else 'utf-8'
            return data.decode(enc, 'replace')
        return None

    def read(self, rel):
        """A file with its paths, texts and package names. A changed file also has its stored versions:
        at the base, in HEAD and in the index."""
        subject = self.changed is not None and rel in self.changed
        kind = self.disk(rel) if rel in self.files and rel not in self.sparse else 'absent'
        stored = [e for v in (self.before, self.head, self.index) for e in v.get(rel, [])]
        texts, current, was = [], False, None
        if SECRET_FILE.search(rel):
            self.note(rel, 'may hold secrets')
        elif kind == 'folder' or any(m == SUBMODULE for m, _ in stored):
            self.note(rel, SEPARATE)
        else:
            if kind in ('link', 'behind a link', 'special'):
                self.not_read[rel] = 'symbolic link' if kind != 'special' else 'not a regular file'
            elif kind == 'file':
                try:
                    with self.open(rel) as f:
                        text = self.text(rel, f.read(MAX_BYTES + 1))
                except OSError:
                    text = None
                    self.problems.append(f'could not read {show(rel)}')
                if text is not None:
                    texts, current = [text], True
            wanted = stored if subject else self.index.get(rel, []) if rel in self.sparse else []
            for mode, sha in dict.fromkeys(wanted):
                if mode == LINK:
                    continue
                data, _ = self.git_run('cat-file', 'blob', sha, limit=MAX_BYTES + 1)
                if data is None or (len(data) <= MAX_BYTES and blob_id(sha, len(data), [data]) != sha):
                    self.problems.append(f'could not read a stored version of {show(rel)}')
                    continue
                text = self.text(rel, data)
                if text is not None and text not in texts:
                    texts.append(text)
                if (mode, sha) in self.before.get(rel, []):
                    was = text
        if subject and rel in self.before and rel not in self.removed and any(m != SUBMODULE for m, _ in stored):
            lines = collections.Counter(was.splitlines()) if was is not None else None
            # without two texts to compare, something may have been removed
            if lines is None or not (current or rel in self.sparse) or any(lines - collections.Counter(t.splitlines()) for t in texts):
                self.removed.append(rel)
        packages = set()
        if is_manifest(rel):
            for t in texts:
                names, _ = manifest_deps(rel, t)
                if names is None:
                    self.problems.append(f'could not read the package names in {show(rel)}')
                packages |= names or set()
        kind, paths = file_type(rel), {rel, split_words(rel)}
        script = re.match(r'#![^\n]*?\b(' + '|'.join(SCRIPTS) + r')[\d.]*\b', texts[0]) if texts and not kind else None
        if script:  # a program without a file extension
            kind = SCRIPTS[script.group(1)]
            paths.add(f'{rel}.{kind}')
        return {'rel': rel, 'paths': paths, 'type': kind, 'packages': packages, 'texts': texts, 'current': current,
                'was': was if len({m for m, _ in stored}) == 1 else None}  # with a new file mode, the whole file counts as changed


def modules(path):
    p = path.split('/')
    out = {p[0]} if len(p) > 1 else set()
    if len(p) > 2 and p[0].lower() in MODULE_PARENTS:
        out.add('/'.join(p[:2]))
    return out


# ---------- which triggers and technologies ----------

def detect(project, patterns, declared):
    """Triggers raised by files (name -> places), technologies, unexplained paths and unknown file types; and for each
    trigger the first place that the change touches."""
    documents, locks, plain = (set(patterns[k]) for k in ('text_types', 'lock_files', 'plain_types'))
    pats = patterns['triggers']
    matchers = {n: Matcher(e) for n, e in pats.items() if KINDS & set(e)}
    wide = {n for n in matchers if pats[n].get('scope') == 'project'}
    weak = {n for n in matchers if pats[n].get('weak')}
    techs = [(t, Matcher(t)) for t in patterns['technologies'] if KINDS & set(t)]
    subject = set(project.changed if project.changed is not None else project.files)
    raised, used, unknown, unexplained = (collections.defaultdict(list) for _ in range(4))
    touched = {}
    for rel in sorted(set(project.files) | subject):
        f = project.read(rel)
        f['document'] = f['type'] in documents or os.path.basename(rel) in locks or is_record(rel)
        explained = set()
        for name, m in matchers.items():
            if rel not in subject and name not in wide:
                continue
            at = m.where(f)
            if at is not None:
                raised[name].append((rel, at))
                if project.changed is not None and rel in subject and name not in touched:
                    near = m.touched(f, at)
                    if near is not None:
                        touched[name] = (rel, near)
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
            touched[n] = (found[0], '')
    raised = {n: v for n, v in raised.items() if v or 'always' in pats[n]}
    by_file = {rel: [] for rel in sorted(subject)}
    for n, v in raised.items():
        for rel in {p for p, _ in v} & subject:
            by_file[rel].append(n)
    on = set(raised) | set(declared)
    missing = {t['name']: used[t['name']] for t, _ in techs if used.get(t['name'])}
    covered = {t['name']: [c for c in t['covered_by'] if c in on] for t, _ in techs if on & set(t.get('covered_by', []))}
    known = {t['name']: raised.get(t['trigger'], []) for t in patterns['technologies'] if t.get('trigger') in on}
    return raised, known, missing, covered, unexplained, by_file, dict(unknown), touched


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


def render(project, patterns, triggers, rules, recommended, declared):
    raised, known, found, covered, unexplained, by_file, unknown, touched = detect(project, patterns, declared)
    missing = [n for n in found if n not in covered]
    on = set(raised) | set(declared)
    pats, diff = patterns['triggers'], project.changed is not None
    out = [f'# Rule report: {show(os.path.basename(project.root))}', '']
    if project.problems:
        out += ['**INCOMPLETE. Do not rely on this report.** Rules may be missing, because:', '']
        out += [f'- {p}' for p in sorted(set(project.problems))] + ['']
    out += ['**Status: partly enforced.** This report shows which mandatory and recommended rules apply. It reads no results, so every '
            'rule below is not proven here.', '']
    if missing or unknown:
        out += ['**Technologies without a profile: ' + (', '.join(missing) or 'none known, but see the file types below') + '.** '
                'Before design or building, each one needs the owner\'s recorded answer (K084, step 4).', '']
    else:
        out += ['No technology without a profile was found.', '']
    if diff:
        since = f' (where the work parted from {show(project.base_name)})' if project.base_name else ''
        out += [f'Compared with commit `{project.base[:12]}`{since}, uncommitted work included: {count(len(project.changed), "changed file")}.', '']
    else:
        out += [f'Whole project: {count(len(project.files), "file")} (list from {project.source}).', '']

    out += ['## Technologies', '']
    rows = [(n, 'yes', places(v) or 'declared') for n, v in known.items()] + [(n, f"covered by {', '.join(f'`{c}`' for c in covered[n])}; confirm" if n in covered else '**no**', places([(p, '') for p in v])) for n, v in found.items()]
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
    if diff and by_file:
        out += ['## Changed files and what each one raised', '', 'Check that nothing is missing in a row. A pattern list is never complete. '
                'Triggers that any change raises are not repeated here.', '']
        out += table(('File', 'Triggers'), [(show(p), ', '.join(v) or '**none**') for p, v in by_file.items()])
    out += ['## Files not fully read', '']
    by = collections.defaultdict(list)
    for p, why in sorted(project.not_read.items()):
        if not diff or p in project.changed or why == SEPARATE or why.startswith(SPARSE):
            by[why].append((p, ''))
    out += [f'- {why}: {count(len(v), "file")}, {places(v, len(v) if diff and not why.startswith(SPARSE) else 3)}' for why, v in sorted(by.items())] or ['None.']

    marked = {r['rule_id']: rule_triggers(r) for r in rules if r['assess_rule_when_building']}
    left = [i for i, t in marked.items() if not t & on]
    unread = [p for p in project.not_read if diff and p in project.changed]
    out += ['', '## Marked rules', '', f'{len(marked) - len(left)} of {len(marked)} marked rules apply. When this work builds or changes an application, '
            'each one needs a result (GOV-DOD-007). Answer row by row: "does not apply, because ...", or a result for each rule in it. '
            'A rule that is in several rows is left out only when none of them applies.', '']
    out += [f'"No" means that the words are only in text more than {NEAR} lines away from any change. The change can still affect its behaviour '
            'or protection; then the row counts as touched.', ''] if diff else []
    out += [f"{count(len(unread), 'changed file')} {'was' if len(unread) == 1 else 'were'} not fully read (see above), so a \"no\" does not cover "
            f"{'it' if len(unread) == 1 else 'them'}.", ''] if unread else []
    rows = []
    for t in triggers:
        ids = [i for i, x in marked.items() if t in x]
        if t in on and ids:
            how = 'declared' if t in declared else 'whole project' if not diff else 'yes' if t in touched or not raised[t] else 'no'
            owner = '; only the owner can rule it out' if t in OWNER_FACETS and how != 'no' else ''
            at = [touched[t]] if t in touched else raised.get(t, [])
            rows.append((f'`{t}`', how + owner, places(at, 1) or pats[t].get('always') or 'declared', ', '.join(ids)))
    out += table(('Trigger', 'In or near changed text', 'Found in', 'Marked rules'), rows)
    out += [f"**Trigger not raised.** These {len(left)} do not apply, for that reason: {', '.join(left)}."] if left else ['**Trigger not raised.** None.']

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
    also = [r for r in recommended if rule_triggers(r) & on]
    out += ['## Recommended rules that apply', '', f'{len(also)} of {len(recommended)} recommended rules apply. They are not in the numbers above. '
            'Result of every rule: not proven here. When one is not followed, record why (GOV-EXC-007).', '']
    out += table(('Area', 'Rule', 'Raised by', 'Proof needed', 'Due', 'Linked check', 'Who confirms a deviation'), [
        (r['standard'].strip('_').replace('-', ' '), r['rule_id'], ', '.join(t for t in triggers if t in rule_triggers(r) & on),
         ' + '.join(x for x in (r['proof'], r['also_needs']) if x), r['blocks'], STATES[r['state_today']],
         r['exception'].removeprefix('deviation: ')) for r in also]) if also else []
    return '\n'.join(out).rstrip() + '\n'


def with_time_limit(seconds, work):
    """Run work(); stop it after some seconds, where the system can. A project cannot keep the command busy for ever."""
    if not hasattr(signal, 'setitimer'):
        return work()

    def stop(*_):
        raise CannotFinish('the time limit was reached')
    before = signal.signal(signal.SIGALRM, stop)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        return work()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, before)


def report(root, base=None, declared=()):
    """(exit code, report, message)."""
    try:
        patterns, triggers, rules = load_policy()
        recommended = load_policy('SHOULD')[2]
        wrong = [t for t in declared if t not in triggers]
        if wrong:
            raise CannotFinish(f"unknown trigger: {', '.join(wrong)}; known: {', '.join(triggers)}")

        def work():
            project = Project(root, base)
            return project, render(project, patterns, triggers, rules, recommended, list(dict.fromkeys(declared)))
        project, text = with_time_limit(TIME_LIMIT, work)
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
    ('.sql', 'removal', 'drop table public.orders;'), ('.json', 'new-infrastructure', '{"crons": []}'), ('.xml', 'personal-data', 'android.permission.READ_CONTACTS'),
    ('.php', 'data', '$wpdb->insert($t, $row);'), ('.php', 'data', '$em->persist($o); $em->flush();'), ('.php', 'data', '$q = "SELECT id " . "FROM ventas";'),
    ('.ts', 'data', 'await setDoc(ref, x)'), ('.ts', 'data', 'k.insertInto("person")'), ('.php', 'api', "add_action('wp_ajax_nopriv_save', 'f');"),
    ('.go', 'api', 'g.GET(":id", one)'), ('.py', 'auth', 'permission_classes = [AllowAny]'), ('.php', 'auth', '#[IsGranted("ROLE_ADMIN")]'),
    ('.ts', 'auth', 'if (!locals.user) throw redirect(303, "/")'), ('.ts', 'auth', 'await q.jwtVerify()'), ('.php', 'auth', '$_POST["clave"]'),
    ('.tsx', 'auth', '{isOwner && <Button/>}'), ('.py', 'auth', 'raise HTTPException(status_code=403)'), ('.js', 'auth', 'usuario.rol === "admin"'),
    ('.ts', 'data', 'ctx.db.insert("items", a)'), ('.py', 'data', 'table.put_item(Item=a)'), ('.php', 'file-upload', 'use WithFileUploads;'),
    ('.kt', 'integration', '@POST("items") suspend fun a()'), ('.kt', 'integration', '@POST("items")\n@Headers("A: b")\nsuspend fun a()'),
    ('.go', 'auth', 'w.WriteHeader(http.StatusForbidden)'), ('.php', 'auth', 'Response::HTTP_FORBIDDEN'), ('.js', 'auth', '{"statusCode": 403}')]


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
    probs, limit = [], TIME_LIMIT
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
        check('Next.js needs no profile', 'No technology without a profile' in text and 'TypeScript or JSX outside Next.js | covered by `stack:nextjs`; confirm' in text)
        check('a rule without a matching trigger was listed', '| INC-' not in text and 'SEC-PHP' not in text)
        # recommended rules have their own section and are not counted as mandatory
        also, tail = {x['rule_id']: rule_triggers(x) for x in load_policy('SHOULD')[2]}, text.split('\n## Recommended rules that apply\n')
        on = raised(text)
        check('the mandatory and recommended rules overlap or are empty', also and not set(also) & {x['rule_id'] for x in rules})
        check('recommended rules: wrong list', len(tail) == 2 and set(re.findall(r'^\| [a-z][^|]* \| ([A-Z0-9-]+) \|', tail[-1], re.M)) == {i for i, t in also.items() if t & on})
        check('recommended rules: wrong number', f"{sum(bool(t & on) for t in also.values())} of {len(also)} recommended rules apply." in tail[-1])
        check('a recommended rule is among the mandatory ones', not any(f'| {i} |' in tail[0] for i in also))
        check('mandatory rules: wrong number', f"{sum(bool(rule_triggers(x) & on) for x in rules)} of {len(rules)} mandatory rules apply." in tail[0])
        # pages that load plain scripts have a profile; a framework's own pages and server code do not raise it
        tag = '<' + 'script'  # split, so that this file does not raise the trigger in its own repository
        page = f'<!doctype html>\n{tag} src="assets/js/core.js?v=1" defer></script>\n'
        text = go(repo('plain-js', {'index.html': page, 'assets/js/core.js': "'use strict';\n"}, {'assets/js/core.js': "'use strict';\nvar A = 1;\n"}), name='plain JavaScript')
        check('plain JavaScript: profile not applied', 'stack:browser-js' in raised(text) and '| SEC-JS-001 |' in text and 'No technology without a profile' in text
              and 'JavaScript outside Next.js | covered by `stack:browser-js`; confirm' in text)
        for i, (body, want) in enumerate(((tag + '>\ndocument.title = "a"\n</script>', True), (tag + ' type="module" src="app.mjs"></script>', True),
                                          (tag + ' type="module">\nimport "./app.js"\n</script>', True), (tag + ' src="<?= $this->url("js/app.js") ?>"></script>', True),
                                          (tag + '>\nfor (var i = 0; i < 3; i++) document.title += i\n</script>', True), (tag.upper() + ' src="app.js"></SCRIPT>', True),
                                          (tag + '>fetch("/a")</script>', True), (tag + '>\nimport a from "./a.vue"\n</script>', False),
                                          (tag + ' type="module" src="/src/main.js"></script>', False), ('<Script src="https://a.example/b.js" />', False),
                                          (tag + ' src="/_next/static/chunks/a.js" async></script>', False), (tag + ' type="application/ld+json">{}</script>', False))):
            text = go(repo(f'script-tag-{i}', {'a.html': '<p>\n'}, {'a.html': body + '\n'}), name=body)
            check(f'{body[:40]!r}: browser JavaScript {"not " if want else ""}raised', ('stack:browser-js' in raised(text)) == want)
        text = go(repo('node', {'server.js': 'one()\n'}, {'server.js': 'two()\n'}), name='server JavaScript')
        check('server JavaScript counted as covered', re.search(r'without a profile: [^\n]*JavaScript outside Next.js', text))
        text = go(repo('plain-ts', {'index.html': page, 'a.ts': 'one()\n'}, {'a.ts': 'two()\n'}), name='TypeScript beside plain JavaScript')
        check('TypeScript counted as covered by the browser JavaScript profile', 'stack:browser-js' in raised(text) and re.search(r'without a profile: [^\n]*TypeScript or JSX', text))
        text = go(repo('both', {**app, 'public/index.html': page, 'public/a.js': 'one()\n'}, {'public/a.js': 'two()\n'}), name='Next.js beside plain JavaScript')
        check('only one covering profile shown', 'covered by `stack:nextjs`, `stack:browser-js`; confirm' in text)
        # an undeclared upload handler
        r = repo('upload', app, {'src/app/api/avatar/route.ts': 'export async function POST(r: Request) {\n  const d = await r.formData()\n}\n'})
        check('upload: file-upload not raised', 'file-upload' in raised(go(r, name='upload')))
        # evidence and records: their words raise nothing, unless a trigger reads text documents
        word = 'the password was changed\n'
        proof = {f'docs/runs/1.{x}': word for x in ('txt', 'har', 'svg')} | {'docs/registers/tasks/T.json': word, 'docs/registers/a/b.yml': word}
        check('evidence raised auth', 'auth' not in raised(go(repo('evidence', app, proof), name='evidence')))
        for i, p in enumerate(('docs/site.yml', 'docs/a.json', 'docs/registers/run.py', 'web/docs/a.har', 'docs/a.html', 'x/docs/registers/T.json')):
            check(f'{p} did not raise auth', 'auth' in raised(go(repo(f'no-evidence-{i}', app, {p: word}), name=p)))
        check('a record no longer raises legal', 'legal' in raised(go(repo('legal-record', app, {'docs/registers/a.json': 'our privacy policy\n'}), name='legal-record')))
        # the marked rules: one row for each trigger, and whether the change touches the text that raised it
        def sheet(text):
            part = text.split('\n## Marked rules\n')[-1].split('\n## ')[0]
            return {n: (touched, place, set(ids.split(', '))) for n, touched, place, ids in
                    re.findall(r'^\| `([a-z:-]+)` \| (.*?) \| (.*?) \| ([A-Z0-9, -]+) \|$', part, re.M)}, part
        marked = {x['rule_id']: rule_triggers(x) for x in rules if x['assess_rule_when_building']}
        guard, rest = 'await requireUser(a)', [f'export const v{i} = {i}' for i in range(2, 21)]
        body = '\n'.join([guard, *rest]) + '\n'

        def edited(line, new='export const changed = 1', text=body):
            lines = text.split('\n')
            lines[line - 1] = new
            return '\n'.join(lines)
        near = {**app, 'src/lib/x.ts': body}
        for name, then, want, place in (
                ('far', edited(20), 'no', '`src/lib/x.ts`:1'), ('four lines away', edited(5), 'no', '`src/lib/x.ts`:1'), ('three lines away', edited(4), 'yes', '`src/lib/x.ts`:1'),
                ('the line itself', edited(1, guard + ' // x'), 'yes', '`src/lib/x.ts`:1'), ('the check removed', edited(1), 'yes', '`src/lib/x.ts` (stored version)'),
                ('line inserted next to it', body.replace(guard, guard + '\nlet a = 1'), 'yes', '`src/lib/x.ts`:1'),
                ('line deleted next to it', body.replace(rest[0] + '\n', ''), 'yes', '`src/lib/x.ts`:1'),
                ('a second one', edited(20, guard), 'yes', '`src/lib/x.ts`:20'),
                ('everything new', '\n'.join(f'let n{i} = {i}' for i in range(3000)) + '\n' + guard + '\n', 'yes', '`src/lib/x.ts`:3001')):
            got = sheet(go(repo('near-' + name.replace(' ', '-'), near, {'src/lib/x.ts': then}), name=name))[0].get('auth', ('no row', '', set()))
            check(f'{name}: expected {want}, {place}, got {got[:2]}', got[0].split(';')[0] == want and got[1] == place)
        last = '\n'.join([*rest, guard]) + '\n'  # the same, with the change above it
        for line, want in ((1, 'no'), (16, 'no'), (17, 'yes')):
            got = sheet(go(repo(f'above-{line}', {**app, 'src/lib/x.ts': last}, {'src/lib/x.ts': edited(line, text=last)}), name=f'change in line {line}'))[0]['auth'][0]
            check(f'change in line {line}, sign-in in line 20: expected {want}, got {got}', got.split(';')[0] == want)
        # many changed lines: too many to compare one by one, so everything between them counts as changed
        long = [f'export const a{i} = {i}' for i in range(2500)]
        r = repo('near-long', {**app, 'src/lib/x.ts': '\n'.join(long[:1200] + [guard] + long[1200:])},
                 {'src/lib/x.ts': '\n'.join([f'{x} + 1' if i < 1100 or i > 1300 else x for i, x in enumerate(long[:1200] + [guard] + long[1200:])])})
        check('a large change must count as touching', sheet(go(r, name='large change'))[0]['auth'][0].startswith('yes'))
        r = repo('near-long-new', {**app, 'src/lib/x.ts': '\n'.join(long)}, {'src/lib/x.ts': '\n'.join([f'{x} + 1' for x in long[:1200]] + [guard] + [f'{x} + 1' for x in long[1200:]])})
        check('a large change must count in the new text', sheet(go(r, name='large new text'))[0]['auth'][0].startswith('yes'))
        # what cannot be compared counts as changed: a new mode, a new file, a deleted file, a file that was no text before
        r = repo('near-mode', near)
        os.chmod(os.path.join(r, 'src/lib/x.ts'), 0o700)
        run_git(r, 'commit', '-qam', 'two')
        check('a new file mode must count as touching', sheet(go(r, name='mode'))[0]['auth'][0].startswith('yes'))
        check('a new file must count as touching', sheet(go(repo('near-new', app, {'src/lib/x.ts': body}), name='new file'))[0]['auth'][0].startswith('yes'))
        check('a deleted file must count as touching', sheet(go(repo('near-gone', near, {}, ['src/lib/x.ts']), name='deleted'))[0]['auth'][0].startswith('yes'))
        check('a file that was not text must count as touching', sheet(go(repo('near-binary', {**app, 'src/lib/x.ts': b'\0\0'}, {'src/lib/x.ts': body}), name='binary before'))[0]['auth'][0].startswith('yes'))
        # letters that cannot be read look alike, so a changed line may look unchanged
        latin = lambda word: '\n'.join([f'if (user.role === "due{word}o") requirePassword()', *rest]).encode('latin-1')
        r = repo('near-latin', {**app, 'src/lib/x.ts': latin('ñ')}, {'src/lib/x.ts': latin('ø').replace(b'v20 = 20', b'v20 = 21')})
        check('text that cannot be read exactly must count as touching', sheet(go(r, name='latin-1'))[0]['auth'][0].startswith('yes'))
        r = repo('near-mode-edit', near, {'src/lib/x.ts': edited(20)})
        os.chmod(os.path.join(r, 'src/lib/x.ts'), 0o700)
        run_git(r, 'commit', '-qam', 'three')
        check('a new file mode with an edit must count as touching', sheet(go(r, 'HEAD~2', name='mode and edit'))[0]['auth'][0].startswith('yes'))
        r = repo('near-mode-index', near, {'src/lib/x.ts': edited(20)})
        run_git(r, 'update-index', '--chmod=+x', 'src/lib/x.ts')
        check('a new file mode in the index only must count as touching', sheet(go(r, name='mode in the index'))[0]['auth'][0].startswith('yes'))
        for name, was, versions in (('the old version', 'a\ufffd', ['ab', 'a\ufffd']), ('the version on disk', 'ab', ['a\ufffd', 'ab'])):
            check(f'unreadable letters in {name} only must count as changed', compare({'was': was, 'texts': versions, 'current': True}) == [])
        # a match over several lines that ends next to the change
        spread = '\n'.join([*rest[:8], '@POST("items")', *['@Headers("A: b")'] * 5, 'suspend fun a()', *rest[8:]]) + '\n'
        r = repo('near-spread', {**app, 'app/x.kt': spread}, {'app/x.kt': edited(18, text=spread)})
        check('the end of a long match must count', sheet(go(r, name='long match'))[0]['integration'][0] == 'yes')
        r = repo('near-legal', app, {'src/lib/x.ts': '// our privacy policy\n'})
        check('legal: the owner is not named', sheet(go(r, name='legal'))[0]['legal'][0] == 'yes; only the owner can rule it out')
        # equal lines are the slow case of a comparison; the limit keeps them fast
        begun = time.monotonic()
        compare({'was': 'a\n' + 'x\n' * 20000 + 'b', 'texts': ['c\n' + 'x\ny\n' * 98 + 'd'], 'current': True})
        check('comparing many equal lines is slow', time.monotonic() - begun < 5)
        r = repo('near-undone', near, {'src/lib/x.ts': edited(20)})
        os.remove(os.path.join(r, 'src/lib/x.ts'))
        check('a file deleted on disk only must count as touching', sheet(go(r, name='deleted on disk'))[0]['auth'][0].startswith('yes'))
        # a stored version that differs from the disk, in HEAD and in the index
        for name, add in (('head', ('commit', '-qam', 'two')), ('index', ('add', '-A'))):
            r = repo('near-' + name, near)
            write(r, {'src/lib/x.ts': edited(20, guard)})
            run_git(r, *add)
            write(r, {'src/lib/x.ts': edited(20)})
            check(f'a stored version in {name} must count', sheet(go(r, 'HEAD~1' if name == 'head' else 'HEAD', name=name))[0]['auth'][0].startswith('yes'))
        r = repo('near-crlf', {**app, '.gitattributes': '* -text\n', 'src/lib/x.ts': body.replace('\n', '\r\n')}, {'src/lib/x.ts': edited(20)})
        check('line endings alone must not count', sheet(go(r, name='line endings'))[0]['auth'][0] == 'no')
        check('a path must count', sheet(go(repo('near-path', {**app, 'src/auth/a.ts': '\n'.join(rest)}, {'src/auth/a.ts': '\n'.join(rest) + '\nlet a'}), name='path'))[0]['auth'][:2] == ('yes; only the owner can rule it out', '`src/auth/a.ts`'))
        # a touched file after an untouched one
        got = sheet(go(repo('near-two', {**near, 'src/lib/y.ts': body}, {'src/lib/x.ts': edited(20), 'src/lib/y.ts': edited(2)}), name='two files'))[0]['auth']
        check('the touched place is not shown', got[:2] == ('yes; only the owner can rule it out', '`src/lib/y.ts`:1'))
        r = repo('near-declared', near, {'src/lib/x.ts': edited(20), 'supabase/migrations/1.sql': 'select 1;\n', 'src/lib/big.ts': 'x' * (MAX_BYTES + 1)})
        rows, part = sheet(go(r, declared=['auth', 'bug-fix', 'ai'], name='declared sheet'))
        check('a declared trigger must not look untouched', rows['auth'][0] == 'declared; only the owner can rule it out' and rows['ai'][0] == 'declared')
        check('a trigger of any change', rows['every-change'][0] == 'yes')
        found = detect(Project(r, 'HEAD~1'), patterns, [])
        check('a file outside the change counts as touched', 'stack:nextjs' in found[0] and 'stack:nextjs' not in found[-1])
        check('a removed line does not count as touched', found[-1].get('removal') == ('src/lib/x.ts', ''))
        check('data: owner named where no owner is needed', rows['data'][0] == 'yes')
        check('a file that was not read is not named', '1 changed file was not fully read' in part)
        on = set(rows) | {'bug-fix'}
        check('a row does not show its marked rules', all(ids == {i for i, t in marked.items() if n in t} for n, (_, _, ids) in rows.items()))
        out_ids = set(re.findall(r'[A-Z][A-Z0-9-]*-\d{3}', part.split('**Trigger not raised.**')[-1]))
        check('a marked rule is missing or twice', out_ids == {i for i, t in marked.items() if not t & on} and out_ids and not out_ids & set().union(*(v[2] for v in rows.values())))
        check('the numbers of marked rules', f'{len(marked) - len(out_ids)} of {len(marked)} marked rules' in part)
        text = go(r, None, name='whole project sheet')
        check('a whole project has no changed text', {v[0].split(';')[0] for v in sheet(text)[0].values()} <= {'whole project'} and sheet(text)[0])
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
        one = {'rel': 'x', 'paths': {'x.py'}, 'type': 'py', 'packages': set(), 'texts': ['sys.path.insert(0, HERE)'], 'current': True, 'document': False}
        check('a list insert raises data', Matcher(patterns['triggers']['data']).where(one) is None)
        text = go(repo('texts', app, {'zz/page.md': 'Our privacy policy.\nselect a from b\n'}), name='texts')
        check('text document: legal text not seen, or read as code', 'legal' in raised(text) and 'data' not in raised(text))
        text = unexplained(go(repo('weak', app, {'x/plain.go': 'package x\n', 'x/noqa.ts': 'foo() // eslint-disable-line\n'}), name='weak'))
        check('code known only by its type or a lint comment not listed', '`x/plain.go`' in text and '`x/noqa.ts`' in text)
        for name in ('.travis.yml', 'app.yaml', 'Pulumi.yaml', 'template.yaml', 'a/deploy.yaml'):
            text = go(repo('platform-' + re.sub('[^a-z]', '', name), app, {name: 'apiVersion: v1\nkind: Pod\n'}), name=name)
            check(f'platform not named: {name}', 'No technology without a profile' not in text)
        # speed on one very long line
        for unit in ('<script ', 'select a ', 'db', 'upload', 'customerEmail', 'a.b(', 'update x ', '"@', ' ', '\n', '\n ', 'NSx'):
            one = {'rel': 'x', 'paths': {'x'}, 'type': 'js', 'packages': set(), 'texts': [unit * (50_000 // len(unit))], 'current': True, 'document': False}
            for n, e in list(patterns['triggers'].items()) + [(x['name'], x) for x in patterns['technologies']]:
                if e.get('content'):
                    start = time.process_time()
                    Matcher(e).where(one)
                    check(f'{n}: slow on a long line of {unit!r}', time.process_time() - start < 3)
        # cannot finish
        check('unknown commit gives a report', go(r, 'nope', code=2, name='unknown commit') == '')
        go(r, '--output=x', code=2, name='option as commit')
        go(os.path.join(t, 'none'), None, code=2, name='no folder')
        go(os.path.join(r, 'src'), None, code=2, name='subfolder')
        r = repo('broken', app, {'package.json': '{ "dependencies": '})
        check('broken manifest: not marked incomplete', '**INCOMPLETE' in go(r, code=2, name='broken manifest'))
        r = repo('locked', app, {'src/lib/math.ts': 'x\n'})
        keep_open = Project.open

        def deny(self, rel):  # a file mode does not stop the root user
            if rel.endswith('math.ts'):
                raise PermissionError(rel)
            return keep_open(self, rel)
        Project.open = deny
        try:
            check('unreadable file: not marked incomplete', '**INCOMPLETE' in go(r, code=2, name='unreadable file'))
        finally:
            Project.open = keep_open
        for name, git_folder, base in (('new', True, None), ('compared', True, 'HEAD'), ('without git', False, None),
                                       ('tracked but ignored', True, None)):
            r = repo('closed-' + name, app) if git_folder else os.path.join(t, 'closed-folder')
            write(r, {'lib/x.sql': 'select 1;\n'})
            if name == 'tracked but ignored':
                run_git(r, 'add', 'lib')
                write(r, {'.gitignore': 'lib/\n'})
            os.chmod(os.path.join(r, 'lib'), 0)
            if not os.access(os.path.join(r, 'lib'), os.R_OK):
                go(r, base, code=2, name='closed folder, ' + name)
            os.chmod(os.path.join(r, 'lib'), 0o700)
        r = repo('missing-object', app, {'notes.txt': 'other\n'})
        sha = subprocess.run(['git', '-C', r, 'rev-parse', 'HEAD~1:notes.txt'], capture_output=True, text=True, check=True).stdout.strip()
        os.remove(os.path.join(r, '.git', 'objects', sha[:2], sha[2:]))
        marker = os.path.join(t, 'marker')
        run = f'touch {marker}; cat'
        for k, v in (('remote.origin.promisor', 'true'), ('remote.origin.url', t), ('remote.origin.uploadpack', run), ('extensions.partialClone', 'origin')):
            run_git(r, 'config', k, v)
        go(r, code=2, name='missing object')
        check('missing object: git tried to fetch it', not os.path.exists(marker))

        # a project whose settings start programs, or tell git to look away
        guard = {'src/lib/entry.ts': 'export const g = 1\n'}
        auth = 'await requireUser(getUser())\n'
        r = repo('hostile', {**app, **guard, '.gitattributes': '* filter=x diff=x\n'})
        for k, v in (('filter.x.clean', run), ('filter.x.smudge', run), ('filter.x.process', run), ('core.fsmonitor', run), ('diff.x.command', run),
                     ('diff.x.textconv', run), ('diff.external', run), ('core.hooksPath', os.path.join(r, 'hooks'))):
            run_git(r, 'config', k, v)
        write(r, {'hooks/post-index-change': f'#!/bin/sh\ntouch {marker}\n', **{k: auth for k in guard}})
        os.chmod(os.path.join(r, 'hooks/post-index-change'), 0o700)
        os.utime(os.path.join(r, 'notes.txt'), (1, 1))
        before = _snapshot(r)
        check('hostile settings: change not seen', 'auth' in raised(go(r, 'HEAD', name='hostile')))
        check('a program of the project was started', not os.path.exists(marker))
        check('hostile project was changed', _snapshot(r) == before)
        for flag in ('--assume-unchanged', '--skip-worktree'):
            r = repo('flag' + flag, {**app, **guard})
            run_git(r, 'update-index', flag, *guard)
            write(r, {k: auth for k in guard})
            check(f'{flag} hides an edit', 'auth' in raised(go(r, 'HEAD', name=flag)))
        # each place work can be: staged and undone, staged and deleted, committed and undone
        r = repo('staged', {**app, **guard})
        write(r, {'src/lib/entry.ts': auth, 'supabase/migrations/1.sql': 'select 1;\n'})
        run_git(r, 'add', '-A')
        write(r, guard)
        os.remove(os.path.join(r, 'supabase/migrations/1.sql'))
        check('staged work not seen', {'auth', 'data'} <= raised(go(r, 'HEAD', name='staged')))
        run_git(r, 'commit', '-qm', 'two')
        run_git(r, 'rm', '-q', '--cached', 'supabase/migrations/1.sql')
        run_git(r, 'add', '-A')
        check('committed and undone work not seen', {'auth', 'data'} <= raised(go(r, name='committed and undone')))
        # an edit of the same size and time as the version git stored
        r = repo('same-size', app)
        at = os.stat(os.path.join(r, 'notes.txt'))
        write(r, {'notes.txt': 'plaiN\n'})
        os.utime(os.path.join(r, 'notes.txt'), ns=(at.st_atime_ns, at.st_mtime_ns))
        check('edit of the same size and time not seen', '1 changed file' in go(r, 'HEAD', name='same size'))
        write(r, {'notes.txt': 'plain\r\n'})
        check('line endings counted as a change', '0 changed files' in go(r, 'HEAD', name='line endings'))
        # submodules: a new commit, whatever .gitmodules says
        r = repo('module', app)
        write(r, {'.gitmodules': '[submodule "m"]\n\tpath = m\n\turl = ./m\n\tignore = all\n'})
        run_git(r, 'update-index', '--add', '--cacheinfo', f'{SUBMODULE},{"1" * 40},m')
        os.makedirs(os.path.join(r, 'm'))
        run_git(r, 'add', '.gitmodules')
        run_git(r, 'commit', '-qm', 'module')
        check('submodule not named', SEPARATE in go(r, 'HEAD', name='submodule unchanged'))
        run_git(r, 'update-index', '--cacheinfo', f'{SUBMODULE},{"2" * 40},m')
        text = go(r, 'HEAD', name='submodule')
        check('submodule change not seen', '1 changed file,' in text.replace('.', ',') and '`m`' in text)
        # a folder replaced by a link, and a pipe
        r = repo('linked', {**app, 'lib/x.ts': 'x\n'})
        write(t, {'outside/x.ts': auth})
        shutil.rmtree(os.path.join(r, 'lib'))
        os.symlink(os.path.join(t, 'outside'), os.path.join(r, 'lib'))
        text = go(r, 'HEAD', name='linked folder')
        check('a file outside the project was read', 'auth' not in raised(text) and '`lib/x.ts`' in text)
        if hasattr(os, 'mkfifo'):
            os.remove(os.path.join(r, 'notes.txt'))
            os.mkfifo(os.path.join(r, 'notes.txt'))
            check('pipe not named', 'not a regular file: 1 file' in go(r, None, name='pipe'))
        try:
            with_time_limit(0.05, lambda: re.search(r'(a+)+$', 'a' * 40 + 'b'))
            check('no time limit', not hasattr(signal, 'setitimer'))
        except CannotFinish:
            pass
        # stored data of git that was made by hand: false history, and paths that lead outside the project
        def output(root, *a, **k):
            return subprocess.run(['git', '-C', root, *a], check=True, capture_output=True, **k).stdout.strip()
        r = repo('grafts', app, {'supabase/migrations/1.sql': 'select 1;\n'})
        first, last = output(r, 'rev-parse', 'HEAD~1'), output(r, 'rev-parse', 'HEAD')
        write(r, {'.git/info/grafts': first + b' ' + last + b'\n' + last + b'\n'})
        run_git(r, 'config', 'advice.graftFileDeprecated', 'false')
        check('a grafts file hides committed work', 'data' in raised(go(r, first.decode(), name='grafts')))
        r = repo('graph', app, {'supabase/migrations/1.sql': 'select 1;\n'})
        first, last = output(r, 'rev-parse', 'HEAD~1'), output(r, 'rev-parse', 'HEAD')
        run_git(r, 'commit-graph', 'write', '--reachable')
        main = output(r, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', 'commit-tree', '-m', 'x', '-p', first.decode(), 'HEAD~1^{tree}')
        graph = os.path.join(r, '.git/objects/info/commit-graph')
        with open(graph, 'rb') as f:
            data = bytearray(f.read())
        chunks = {bytes(data[i:i + 4]): int.from_bytes(data[i + 4:i + 12], 'big') for i in range(8, 8 + 12 * data[6], 12)}
        order, none = sorted((first, last)), (0x70000000).to_bytes(4, 'big')
        for c, parent, level in ((last, none, 1), (first, order.index(last).to_bytes(4, 'big'), 2)):  # the first commit becomes the child
            at = chunks[b'CDAT'] + 36 * order.index(c)
            data[at + 20:at + 32] = parent + none + (level << 2).to_bytes(4, 'big')
        os.remove(graph)
        write(r, {'.git/objects/info/commit-graph': bytes(data)})
        check('a commit graph hides committed work', 'data' in raised(go(r, main.decode(), name='commit graph')))
        # names of the base: a tag, or a file in .git, never stands in for a branch
        source = repo('names', app, {'supabase/migrations/1.sql': 'select 1;\n'})
        tip, old = (output(source, 'rev-parse', x).decode() for x in ('HEAD', 'HEAD~1'))
        run_git(source, 'branch', 'start', old)
        run_git(source, 'branch', 'a@b', old)
        for tag in ('start', 'refs/heads/start', 'refs/remotes/origin/start', 'heads/start', 'origin/start', 'pkg@1.0', old[:8]):
            run_git(source, 'tag', tag, tip)
        run_git(source, 'checkout', '-qb', 'work')
        local = [source]
        for name, options in (('clone', ()), ('single', ('--single-branch',))):  # these have no local branch `start`
            local.append(os.path.join(t, name))
            run_git(source, 'clone', '-q', '-b', 'work', *options, 'file://' + source, local[-1])
        for r in local:
            where = os.path.basename(r)
            write(r, {'.git/filed': tip + '\n'})
            for base in ('start', 'start~0', 'a@b', 'refs/heads/start', 'refs/remotes/origin/start', 'origin/start', old, old[:12], old + '~0', tip + '~1', 'HEAD~1', '@~1'):
                here, there = base in ('start', 'start~0', 'a@b', 'refs/heads/start'), 'origin' in base
                known = {'names': not there, 'clone': not here, 'single': not here and not there}[where]
                text = go(r, base, code=0 if known else 2, name=f'{where}, {base}')
                check(f'{where}, {base}: another commit was used', not known or 'data' in raised(text))
            for base in ('tags/start', 'heads/start', 'pkg@1.0', 'filed', '.git/filed', 'refs/heads/../tags/start', 'start:', ':/two', '^start', 'start..work', ' ', '~1', '@{0}'):
                go(r, base, code=2, name=f'{where}, {base}')
            check(f'{where}: a full tag name is not shown', '`refs/tags/start`' in go(r, 'refs/tags/start', name=where + ', tag'))
        r = local[1]
        run_git(r, 'branch', tip[:9], tip)
        go(r, tip[:9], code=2, name='branch named like a commit ID')
        # a stored version whose content was replaced by hand
        r = repo('forged', app, {'notes.txt': 'other\n'})
        sha = output(r, 'rev-parse', 'HEAD~1:notes.txt').decode()
        blob = os.path.join(r, '.git/objects', sha[:2], sha[2:])
        os.remove(blob)
        write(r, {os.path.relpath(blob, r): zlib.compress(b'blob 6\0forged')})
        check('forged stored version: not marked incomplete', '**INCOMPLETE' in go(r, code=2, name='forged stored version'))
        # two names that differ only in case, where the disk allows it
        r = repo('case', app)
        run_git(r, 'config', 'core.ignoreCase', 'true')
        if not os.path.exists(os.path.join(r, 'NOTES.txt')):
            write(r, {'Notes.txt': 'x\n'})
            check('new file hidden by core.ignoreCase', '`Notes.txt`' in go(r, 'HEAD', name='ignoreCase'))
        # every changed file has a row with everything it raised
        r = repo('rows', {**app, 'lib/old.ts': 'a\n', 'lib/x.py': 'a = 1\nb = 2\n'},
                 {'lib/x.py': 'a = 1\n', 'zz/new.go': 'package x\n', 'services.yml': 'a: 1\n', 'notes.txt': 'plain\nmore\n'}, ['lib/old.ts'])
        rows = dict(re.findall(r'^\| `([^`]+)` \| ([^|]*) \|$', go(r, name='rows').split('## Changed files and what each one raised')[-1].split('\n## ')[0], re.M))
        check('table of changed files is not complete', set(rows) == {'lib/old.ts', 'lib/x.py', 'zz/new.go', 'services.yml', 'notes.txt'})
        for f, want in (('lib/old.ts', 'removal'), ('lib/x.py', 'removal'), ('lib/x.py', 'backend'), ('zz/new.go', 'new-system-or-module'), ('services.yml', 'backend'), ('notes.txt', '**none**')):
            check(f'table of changed files: {want} missing at {f}', want in rows.get(f, ''))
        r = repo('index', app)
        outside = os.path.join(t, 'outside/x.ts')
        for name in (outside, '../outside/x.ts'):
            raw = name.encode()
            entry = b'\0' * 24 + (0o100644).to_bytes(4, 'big') + b'\0' * 12 + b'\1' * 20 + len(raw).to_bytes(2, 'big') + raw
            data = b'DIRC' + (2).to_bytes(4, 'big') + (1).to_bytes(4, 'big') + entry + b'\0' * (8 - len(entry) % 8)
            write(r, {'.git/index': data + hashlib.sha1(data).digest()})
            check('index: a path outside the project was read', go(r, None, code=2, name='index path') == '')
        r = repo('tree', app)
        inner = output(r, 'mktree', input=b'100644 blob ' + output(r, 'rev-parse', 'HEAD:notes.txt') + b'\tx.ts\n')
        outer = output(r, 'mktree', input=b'040000 tree ' + inner + b'\t..\n')
        run_git(r, 'update-ref', 'HEAD', output(r, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', 'commit-tree', '-m', 'x', outer.decode()).decode())
        check('tree: a path outside the project was used', go(r, 'HEAD', code=2, name='tree path') == '')
        # git itself: kept waiting by a pipe, and not there at all
        if hasattr(os, 'mkfifo') and hasattr(signal, 'setitimer'):
            r = repo('waiting', app)
            os.mkfifo(os.path.join(r, '.gitignore'))
            watchdog = threading.Timer(8, lambda: write(r, {'.gitignore': ''}))  # ends a wait that the limit did not end
            watchdog.start()
            start = time.monotonic()
            globals()['TIME_LIMIT'] = 1
            try:
                go(r, None, code=2, name='git waits for a pipe')
            finally:
                globals()['TIME_LIMIT'] = limit
                watchdog.cancel()
            check('git was not stopped at the time limit', time.monotonic() - start < 5)
        path = os.environ['PATH']
        os.environ['PATH'] = os.path.join(t, 'outside')
        try:
            go(os.path.join(t, 'graph'), None, code=2, name='no git program')
        finally:
            os.environ['PATH'] = path
        # a submodule moved to another commit, with the project's index left as it was
        r = repo('moved', app)
        os.rename(repo('inner', {'a.txt': 'a\n'}, {'a.txt': 'b\n'}), os.path.join(r, 'm'))
        run_git(r, 'add', 'm')
        run_git(r, 'commit', '-qm', 'module')
        check('submodule in place counted as a change', '0 changed files' in go(r, 'HEAD', name='submodule in place'))
        run_git(os.path.join(r, 'm'), 'checkout', '-q', 'HEAD~1')
        check('moved submodule not seen', '1 changed file' in go(r, 'HEAD', name='moved submodule'))
        # a file that is not on disk because of a git flag: named, not counted as removed
        r = repo('sparse', {**app, 'supabase/migrations/1.sql': 'select 1;\n', '.env.local': 'A=1\n'})
        for f in ('supabase/migrations/1.sql', '.env.local'):
            run_git(r, 'update-index', '--skip-worktree', f)
            os.remove(os.path.join(r, f))
        text = go(r, 'HEAD', name='sparse')
        check('secret file that is not checked out: not named', f'{SPARSE}; may hold secrets: 1 file, `.env.local`' in text)
        check('file that is not checked out: not named, or counted as changed', '0 changed files' in text and f'{SPARSE}: 1 file, `supabase' in text)
        check('file that is not checked out: stored version not read', 'data' in raised(go(r, None, name='sparse, whole')))
        # a repository with SHA-256 names
        r = os.path.join(t, 'sha256')
        os.makedirs(r)
        if not subprocess.run(['git', 'init', '-q', '--object-format=sha256', r], capture_output=True).returncode:
            write(r, app)
            run_git(r, 'add', '-A')
            run_git(r, 'commit', '-qm', 'one')
            check('SHA-256 repository: unchanged files counted as changed', '0 changed files' in go(r, 'HEAD', name='sha256'))
        # earlier versions that cannot be compared count as something removed
        r = repo('no-compare', {**app, '.env.local': 'A=1\nB=2\n'}, {'.env.local': 'A=1\n'})
        check('changed secret file: removal not raised', 'removal' in raised(go(r, name='secret file changed')))
        r = repo('was-binary', {**app, 'notes.txt': b'a\0b'}, {'notes.txt': 'plain\n'})
        check('file that was not text: removal not raised', 'removal' in raised(go(r, name='was not text')))
        r = repo('untracked', app)
        run_git(r, 'rm', '-q', '--cached', 'notes.txt')
        check('file taken out of git: removal not raised', 'removal' in raised(go(r, 'HEAD', name='taken out of git')))
        r = repo('replaced', app)
        os.remove(os.path.join(r, 'notes.txt'))
        os.symlink('src', os.path.join(r, 'notes.txt'))
        check('file replaced by a link: removal not raised', 'removal' in raised(go(r, 'HEAD', name='replaced by a link')))
        r = repo('script', {**app, 'bin/tool': '#!/usr/bin/env ruby\nputs 1\n', 'secrets.yml': f'a: {canary}\n'})
        os.remove(os.path.join(r, 'notes.txt'))
        text = go(r, None, name='script')
        check('script without extension not named', re.search(r'without a profile: [^\n]*Ruby', text))
        check('deleted file or secret file not named', 'deleted on disk, but not in git: 1 file' in text and 'may hold secrets: 1 file' in text)
        go(r, '', code=2, name='empty base')
        bare = os.path.join(t, 'bare')
        subprocess.run(['git', 'init', '-q', '--bare', bare], check=True, capture_output=True)
        go(bare, None, code=2, name='bare repository')
        # a folder without git
        plain = os.path.join(t, 'plain')
        write(plain, {'index.php': '<?php echo 1;\n'})
        check('folder without git: PHP not seen', 'stack:php' in raised(go(plain, None, name='no git')))
        go(plain, 'HEAD', code=2, name='no git with base')
        write(plain, {'vendor/a/b.php': 'x\n'})
        os.environ['GIT_DIR'] = os.path.join(t, 'migration', '.git')
        try:
            text = go(plain, None, name='GIT_DIR of a hook')
        finally:
            del os.environ['GIT_DIR']
        check('GIT_DIR led to another repository, or vendor not named', 'stack:php' in raised(text) and '`vendor`' in text)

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
            'unknown covering profile beside a known one': lambda p, t: p['technologies'].append({'name': 'x', 'paths': ['x'], 'covered_by': ['stack:nextjs', 'nope']}),
            'new trigger': lambda p, t: t.update(brandnew='x')}.items():
        p, tr = json.loads(json.dumps(patterns)), dict(triggers)
        change(p, tr)
        check(f'policy check misses: {name}', policy_problems(p, tr, rules))
    check('policy check misses: unknown level', any('level' in x for x in policy_problems(patterns, triggers, [dict(rules[0], level='MAY'), *rules[1:]])))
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
