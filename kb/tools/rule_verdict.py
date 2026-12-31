"""Rule verdict (K100 group C, CHK-RULE-VERDICT; GOV-DOD-010, 011 and 012, GOV-EXC-008): may this change be merged, and what is the
status of the project?

  python3 -I kb/tools/rule_verdict.py REPOSITORY [--base REF] [--run FOLDER --run-name NAME] [--json]
  python3 -I kb/tools/rule_verdict.py REPOSITORY --propose-baseline
  python3 -I kb/tools/rule_verdict.py --self-test

It takes the rules that apply from rule_report.py, runs the record checks of check_outputs.py and two checks of
check_project.py, and reads the result records (K117), tasks, approvals and waivers of the commit at HEAD. Each rule
gets one result for each proof and file. The author's word is a proposal: only a check run, or an answer of someone who
is not an author, counts. A record that is missing, unreadable or out of date stops the change, or is listed.

It cannot see whether a record is true: a reviewer, a run or a commit that a record names can be made up by whoever can
write to the project. It is stricter than the rules in some points: an approver may not be an author of the change, the
owner's one answer for a LIGHT change is not also the review, and a result record that was broken in an earlier commit
needs a reviewer who compared it.

--run is the folder that other jobs of the same workflow run handed over: project/ holds what run_checks.py wrote in the job
that runs code of the project, checks/ the outcomes of harness checks from a job without that code. The workflow has to put
each in its folder. With it, a stored pass of a check or test counts for nothing. A test counts only when it is in the
check plan that counts (K120), passed in this run, and a reviewer has confirmed that it shows the rule in that file. A stored
FAILED counts until it is ended. Each changed file that decides what tests and checks say needs a reviewer's answer: the
list is WATCHED, and it holds usual names, and what the plan or a package.json names. A file that only another file names, or a whole project that
a command names as `.`, can be missing from it.
Without --run the output is a preview: stored runs still count, and it decides nothing. Whoever can change the project's
code can fake every outcome in project/, also of a test that failed, until the harness gateway works (ADR-006, R4).

An old breach that is in the baseline (K118) does not stop a change that leaves its code alone. The command finds that
code by the lines of the breach and the three before and after. It cannot see that a change somewhere else makes an old
breach worse, or that the same mistake is written anew: a reviewer has to. --propose-baseline prints entries for the
known breaches of the main branch; what only people can say is left empty. The scope of an approval can hold only tasks,
so the owner's approval names the entries in its conditions, for example "baseline BSL-1 to BSL-40". A sentence there
with a word such as `not` or `except` approves nothing, and neither does anything after "not covered".

REPORT-ONLY. Nothing requires this command yet, and until the harness gateway works an agent can go around it. It
therefore never says FULLY_VERIFIED.

Read-only: nothing in the project is written, no network is used and no program of the project is started. The checks
run on a temporary copy of the commit, made without the project's git settings. It prints file names of the commit, IDs of
records and rules, dates and numbers, but no free text of a record or a file. What looks like a known kind of secret is
hidden, also in a file name.

Exit code 0: the change may be merged. 1: it is stopped. 2: no verdict, because something could not be read. 3: no --base
was given, so there is only a project status. Standard library only.
"""
import argparse, collections, contextlib, datetime, hashlib, json, os, re, stat, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # sibling helpers; -I does not add it
import check_outputs as co
import check_project as cp
import gen_rule_index as gi
import rule_report as rr
from project_common import is_record
from rule_report import CannotFinish

KB = os.path.dirname(HERE)
FORMAT = 'rule-verdict-2'
REGISTERS, CONVENTIONS, BASELINE = 'docs/registers', 'docs/engineering/conventions.json', 'baseline.json'
DELETED = '0' * 64  # the hash of an application file that the change removes
PNA, REVIEW = 'PROOF_NOT_AVAILABLE', 'independent review'
KNOWN = 'in the baseline'  # an old breach that the change does not touch
# From worst to best (GOV-DOD-010, "Several parts"). The names in lower case are not results (K013) but open points.
ORDER = ['FAILED', 'unconfirmed proposal', 'no reviewer has reported', 'owner has not decided', 'NOT_RUN', 'BLOCKED', 'INCONCLUSIVE', 'unconfirmed ' + PNA, PNA,
         KNOWN, 'DEVIATION_RECORDED', 'waived', 'PASSED', 'NOT_APPLICABLE']
GOOD = {'DEVIATION_RECORDED', 'waived', 'PASSED', 'NOT_APPLICABLE'}
LATER = {'before release', 'on a schedule', 'before an incident closes'}
OWN_RUN = {'GOV-DOD-010', 'GOV-DOD-011', 'GOV-DOD-012'}
BY_CHECK = ('automatic check', 'validated record')
VERSIONS, EXPIRED, APPROVAL = 'the rule, its map row, its pass condition or the patterns are different now', 'it expired', 'no valid approval holds this answer'
AGED = {VERSIONS, EXPIRED, APPROVAL, 'the conventions are different now'}  # an answer that counted when it was given can end in one of these
NOT = re.compile(r"(?<![\w-])(?:not?|nor|none|never|nothing|neither|cannot|except|excepting|excludes?|excluded|excluding|exclusions?|exceptions?|reject(?:s|ed)?|refused?|declined?|denied|minus|less|without|unless|but|only|other than|apart from|outside)(?![\w-])|n't\b", re.I)
PLAN, RUN_FORMAT = f'{REGISTERS}/check-plan.json', 'check-plan.schema.json'
PARTS = {'project': 'entries', 'checks': 'checks'}  # the workflow puts what a job hands over in one of these folders; what the job wrote never says which job it was
MAX_RUN = 5000, 300_000_000  # files and bytes of a run folder
# A run of these reads only what a change adds or alters, so it says nothing about an old breach
ONLY_THE_CHANGE = {'CHK-REPORT-ATTACHED', 'CHK-APPROVAL-REF', 'CHK-DIFF-IN-SCOPE', 'CHK-SUPPRESSION-WAIVER', 'CHK-NEW-DEP-JUSTIFIED'}
# Checks of another job that read the whole project in every run. One that is not named here says nothing about an old breach
READS_ALL = {'CHK-SECRETS-TREE', 'CHK-DEPS-VULN', 'CHK-LOCKFILE', 'CHK-LICENSE', 'CHK-RLS-ENABLED', 'CHK-SECDEF-INVENTORY', 'CHK-SERVICE-KEY-CLIENT'}
WATCHED = re.compile(r'''(?ix)
    (?:^|/)(?:(?:[\w.-]+[._-])?tests?(?:[._-][\w.-]+)?|testing|qa|__tests__|specs?|e2e|cypress|playwright|__mocks__|mocks|__snapshots__|fixtures?|testdata|scripts?|bin|ci|\.github|\.circleci|\.husky)/
    | (?:^|/)(?: [^/]*[._-](?:tests?|specs?|cy|e2e)\.[^/]+ | tests?[._-][^/]* | [^/]*tests?\.(?:php|java|kt|cs|swift) | conftest\.py
        | [^/]*setup[^/]* | [^/]*(?:tests?|specs?)[._-]?helpers?\.[^/]+ | [^/]*\.(?:conf|config|preset)\.[^/]+ | [^/]*\.(?:feature|snap) | cypress\.json | \.?(?:pre-commit-config|lefthook)[^/]* | \.[\w-]+rc(?:\.\w+)? | \.git\w+ | \.(?:gitleaks|semgrep|trivy|env)[^/]* | \.[\w-]+ignore | [^/]*\.(?:ini|cfg|toml|sh|bash|zsh|ps1|bat|cmd|mk|gradle|kts|neon)
        | [jt]sconfig[^/]*\.json | package(?:-lock)?\.json | npm-shrinkwrap\.json | yarn\.lock | pnpm-[^/]+ | bun\.lockb? | deno\.jsonc? | composer\.(?:json|lock) | phpunit[^/]* | pom\.xml | project\.json | nx\.json | turbo\.json
        | requirements[^/]*\.txt | (?:poetry|uv|cargo|pdm)\.lock | pipfile[^/]* | setup\.py | noxfile\.py | gemfile[^/]* | rakefile | go\.(?:mod|sum) | (?:gnu)?makefile | justfile | taskfile[^/]* | dockerfile[^/]* | [^/]*\.dockerfile
        | (?:docker-)?compose[^/]*\.ya?ml | \.gitlab-ci\.yml | jenkinsfile | azure-pipelines[^/]* | vitest[^/]* | biome\.jsonc? )$''')
NOT_A_SETTING = {'name', 'version', 'description', 'keywords', 'main', 'module', 'browser', 'types', 'typings', 'exports', 'imports', 'files', 'bin', 'author', 'contributors', 'license', 'workspaces', 'homepage', 'repository', 'bugs', 'engines',
                 'dependencies', 'devDependencies', 'peerDependencies', 'optionalDependencies'}  # keys of package.json; all others can configure a tool
MAX_COMMITS = 5000  # with result records, looked at to see where a breach came from
HISTORY = 500, 10  # commits looked at, and older versions of the project compared; beyond that a result is out of date


# ---------- records ----------

def texts(o):
    """Every text in a JSON value."""
    if isinstance(o, str):
        yield o
    for v in o.values() if isinstance(o, dict) else o if isinstance(o, list) else ():
        yield from texts(v)


def load(data):
    """JSON in which every key occurs once; anything else is an error, never a guess."""
    def no(x):
        raise ValueError('not a JSON number')
    return json.loads(data.decode('utf-8'), object_pairs_hook=co.one_of_each_key, parse_constant=no)


SCHEMAS = {}
NOTES = {'$schema', '$id', '$defs', 'title', 'description', 'x-kb-id', 'x-sources'}
TYPES = {'object': dict, 'array': list, 'string': str, 'integer': int, 'number': (int, float), 'boolean': bool, 'null': type(None)}


def schema(name):
    if name not in SCHEMAS:
        try:
            with open(os.path.join(KB, '06-schemas', name), 'rb') as f:
                SCHEMAS[name] = load(f.read())
        except (OSError, ValueError):
            raise CannotFinish(f'the format {name} cannot be read')
    return SCHEMAS[name]


def valid(v, s, doc):
    """Whether a value follows a schema. It knows the words that the record formats use; an unknown word is an error.
    Nothing outside the standard library may be needed here, so jsonschema is not used; the self-test compares the two."""
    if isinstance(s, bool):
        return s
    ok = True
    for k, x in s.items():
        if k in NOTES or k in ('then', 'else'):
            continue
        elif k == '$ref':
            name, _, path = x.partition('#/$defs/')
            ok = valid(v, schema(name or doc)['$defs'][path], name or doc)
        elif k == 'type':
            ok = any(isinstance(v, TYPES[t]) and not (isinstance(v, bool) and t != 'boolean') for t in ([x] if isinstance(x, str) else x))
        elif k == 'enum':
            ok = any(type(v) is type(e) and v == e for e in x)
        elif k == 'const':
            ok = type(v) is type(x) and v == x
        elif k in ('pattern', 'minLength', 'format'):
            if isinstance(v, str):
                ok = (len(v) >= x if k == 'minLength' else bool(re.search(re.sub(r'\$$', r'\\Z', x), v)) if k == 'pattern'
                      else moment(v) is not None if x in ('date', 'date-time') else unknown_word(x))
        elif k in ('minimum', 'maximum'):
            ok = not isinstance(v, (int, float)) or isinstance(v, bool) or (v >= x if k == 'minimum' else v <= x)
        elif k == 'required':
            ok = not isinstance(v, dict) or all(n in v for n in x)
        elif k == 'properties':
            ok = not isinstance(v, dict) or all(valid(v[n], p, doc) for n, p in x.items() if n in v)
        elif k == 'additionalProperties':
            ok = not isinstance(v, dict) or all(valid(v[n], x, doc) for n in v if n not in s.get('properties', {}))
        elif k in ('items', 'contains'):
            ok = not isinstance(v, list) or (all if k == 'items' else any)(valid(i, x, doc) for i in v)
        elif k == 'minItems':
            ok = not isinstance(v, list) or len(v) >= x
        elif k == 'uniqueItems':
            ok = not isinstance(v, list) or not x or len({json.dumps(i, sort_keys=True) for i in v}) == len(v)
        elif k in ('allOf', 'anyOf', 'oneOf'):
            n = sum(valid(v, p, doc) for p in x)
            ok = n == len(x) if k == 'allOf' else n >= 1 if k == 'anyOf' else n == 1
        elif k == 'not':
            ok = not valid(v, x, doc)
        elif k == 'if':
            ok = valid(v, s.get('then' if valid(v, x, doc) else 'else', True), doc)
        else:
            unknown_word(k)
        if not ok:
            return False
    return ok


def unknown_word(word):
    raise CannotFinish(f'a record format uses {word!r}, which this command does not know')


def moment(text, end=False):
    """A date or time as a point in time, or None. A date without a time means its first moment, or its last with `end`."""
    try:
        t = datetime.datetime.fromisoformat(str(text).replace('Z', '+00:00'))
    except ValueError:
        return None
    if len(str(text)) == 10 and end:
        t += datetime.timedelta(days=1) - datetime.timedelta(seconds=1)
    return t if t.tzinfo else t.replace(tzinfo=datetime.timezone.utc)


def name_of(person):
    """Two spellings of one name are one person."""
    return ' '.join(str(person).casefold().split())


def digest(data):
    return hashlib.sha256(data).hexdigest()


def part_hash(data, part):
    """Hash of the part of a record that a result used: `file`, or top-level fields of a JSON record with commas between."""
    if part == 'file':
        return digest(data)
    record, fields = load(data), [x.strip() for x in part.split(',')]
    if not isinstance(record, dict) or not all(f in record for f in fields):
        return None
    return digest(json.dumps({f: record[f] for f in sorted(fields)}, sort_keys=True, ensure_ascii=False).encode())


# ---------- the harness's own versions ----------

class Harness:
    """Rules, proofs and versions, always read again from the knowledge base."""

    def __init__(self):
        try:
            index, errs = gi.build(KB)
        except gi.NotRun as e:
            raise CannotFinish(str(e))
        if errs:
            raise CannotFinish('the knowledge base has open problems: ' + '; '.join(errs[:3]))
        self.rules, docs = index['rules'], index['documents']
        self.patterns, self.triggers, must = rr.load_policy()
        self.rows = {r['rule_id']: r for r in must + rr.load_policy('SHOULD')[2]}
        if set(self.rows) != set(self.rules):
            raise CannotFinish('the rule map and the rules differ')
        files = [os.path.join('policy', n) for n in ('trigger-patterns.json', 'rule-triggers.csv')]
        self.pattern_version = digest(b'\0'.join(self.file(f) for f in files))[:16]
        k100, k058 = (self.file(p).decode() for p in ('07-checks/check-catalog.md', '03-standards/assessment-pass-conditions.md'))
        self.conditions = {r[0]: digest('|'.join(r).encode())[:16] for r in gi.table(k058, '## Pass conditions', 'Rule')}
        if gi.dump(index).encode() != self.file(gi.INDEX):
            raise CannotFinish('the rule index is not current')
        self.catalog = {m[1]: m[0] for m in re.finditer(r'^\| (CHK-[A-Z0-9-]+) \|.*$', k100, re.M)}
        self.tools = [self.file(os.path.join('tools', n)) for n in sorted(os.listdir(HERE)) if n.endswith('.py')]
        self.expire = {c: int(n) for c, n in re.findall(r'(CHK-[A-Z0-9-]+) after (\d+) days', k100)}
        part = k100.partition('**Decided areas in connected projects.**')[2].partition('\n**')[0]
        areas = re.findall(r'^\| (K\d{3}|None yet) \| ', part, re.M)
        if not areas or len(areas) != len(re.findall(r'^\| (?!Area |-)', part, re.M)):
            raise CannotFinish('K100: the table of decided areas cannot be read')
        self.enforced = {i for i, r in self.rules.items() if docs[r['document']]['area_state'] != 'REPORTING'}
        self.decided = {i for i, r in self.rules.items() if r['marked'] or r['document'] in areas} | self.enforced
        self.version = digest(json.dumps(index, sort_keys=True).encode() + b''.join(self.tools))[:16]

    @staticmethod
    def file(rel):
        try:
            with open(os.path.join(KB, rel), 'rb') as f:
                return f.read()
        except OSError:
            raise CannotFinish(f'{rel} cannot be read')

    def proofs(self, rule):
        r = self.rules[rule]
        return [r['proof'], *r['also_needs']]

    def by_check(self, rule):
        """The proofs of a rule that its linked checks can give: never a review, a test or a control of the gateway."""
        return [p for p in self.proofs(rule) if p in BY_CHECK]

    def is_decided(self, rule, proof):
        """GOV-DOD-010, "Which rules": marked, in a decided area, or this part is covered by a check that can block."""
        return rule in self.decided or 'can block' in self.rules[rule]['checks'].values() and proof in self.by_check(rule)

    def check_version(self, check):
        """The row in the catalog and every tool that names the check."""
        name = re.compile(re.escape(check).encode() + rb'(?![A-Z0-9-])')
        return digest('\0'.join([self.catalog[check], *(digest(t) for t in self.tools if name.search(t))]).encode())[:16] if check in self.catalog else None

    def versions(self, rule):
        out = {'rule': self.rules[rule]['text_hash'], 'map_row': digest(json.dumps(self.rows[rule], sort_keys=True).encode())[:16], 'patterns': self.pattern_version}
        return out | ({'pass_condition': self.conditions[rule]} if rule in self.conditions else {})


# ---------- the project at one commit ----------

class Repo:
    """Stored versions of the project, read with the safe git calls of rule_report.py."""

    def __init__(self, project, registers, conventions):
        if not project.index and not project.source.startswith('git'):
            raise CannotFinish('the folder is not a git repository')
        if not re.fullmatch(r'(?:[\w-][\w.-]*/)*registers', registers):
            raise CannotFinish('the register folder must be a folder with the name "registers"')
        self.project, self.registers, self.conventions = project, registers, conventions
        self.documents = tuple({'docs/', os.path.dirname(registers) + '/'} - {'/'})
        self.trees, self.hashes, self.data, self.paths, self.parsed = {}, {}, {}, {}, {}

    def commit(self, name):
        sha = self.project.git('rev-parse', '--verify', '--quiet', name + '^{commit}')
        if not sha:
            raise CannotFinish('a commit cannot be read')
        return sha.strip()

    def tree(self, commit):
        if commit not in self.trees:
            self.trees[commit] = {p: e[0] for p, e in self.project.tree(commit).items()}
        return self.trees[commit]

    def blobs(self, shas):
        """(name, content) of stored files, from one git process."""
        with tempfile.TemporaryFile() as names:
            names.write(''.join(s + '\n' for s in shas).encode())
            names.seek(0)
            with subprocess.Popen(['git', '-C', self.project.root, '-c', 'core.fsmonitor=false', '-c', 'core.hooksPath=/dev/null', 'cat-file', '--batch'],
                                  stdin=names, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, env=self.project.env) as p:
                for sha in shas:
                    head = p.stdout.readline().split()
                    if len(head) != 3 or head[0].decode() != sha or head[1] != b'blob':
                        p.kill()
                        raise CannotFinish('a stored file cannot be read')
                    data = p.stdout.read(int(head[2]))
                    if len(data) != int(head[2]) or p.stdout.read(1) != b'\n' or rr.blob_id(sha, len(data), [data]) != sha:
                        p.kill()
                        raise CannotFinish('a stored file cannot be read')
                    yield sha, data

    def application(self, path):
        """GOV-DOD-007: internal documents and records are not part of the application. In doubt, a file is."""
        return not (path == self.conventions or is_record(path, self.registers)
                    or path.lower().endswith('.md') and (path.startswith(self.documents) or '/' not in path))

    def file_hashes(self, commit):
        """{application file: SHA-256}. A link, a program file or a submodule also counts its kind."""
        tree = {p: e for p, e in self.tree(commit).items() if self.application(p)}
        need = sorted({sha for mode, sha in tree.values() if mode != rr.SUBMODULE} - set(self.hashes))
        for sha, data in self.blobs(need) if need else ():
            self.hashes[sha] = {m: digest(data if m == '100644' else m.encode() + b'\0' + data) for m in ('100644', '100755', rr.LINK)}
        return {p: digest(f'{mode} {sha}'.encode()) if mode == rr.SUBMODULE else self.hashes[sha].get(mode) or digest(f'{mode} {sha}'.encode())
                for p, (mode, sha) in tree.items()}

    @staticmethod
    def all_hash(files):
        return digest(b''.join(p.encode('utf-8', 'surrogateescape') + b'\0' + h.encode() + b'\n' for p, h in sorted(files.items())))

    def read(self, commit, path):
        """Content of a regular file at a commit, or None."""
        mode, sha = self.tree(commit).get(path, (None, None))
        if mode not in ('100644', '100755'):
            return None
        if sha not in self.data:
            self.data.update(self.blobs([sha]))
        return self.data[sha]

    def folder(self, commit, name):
        prefix = f'{self.registers}/{name}/'
        return sorted(p for p in self.tree(commit) if p.startswith(prefix))

    def records(self, commit, folder, stem, bad):
        """{ID: record}. A file that cannot be read or does not follow its format goes to `bad`."""
        out = {}
        for path in self.folder(commit, folder):
            if not path.lower().endswith('.json'):
                continue
            for r in self.parse(commit, path, stem):
                if isinstance(r, str):
                    bad.append((path, r))
                elif r['id'] in out:
                    bad.append((path, 'has the ID of another record'))
                else:
                    out[r['id']] = r
                    self.paths[commit, folder, r['id']] = path
        return out

    def parse(self, commit, path, stem):
        """The records in a file, or for one that cannot be used the reason. Each stored version is read once."""
        key = self.tree(commit)[path], stem
        if key not in self.parsed:
            try:
                found = load(self.read(commit, path) or b'')
                one = stem == 'rule-result'
                self.parsed[key] = [] if one and is_output(found) else [
                    r if valid(r, schema(f'{stem}.schema.json'), f'{stem}.schema.json') else 'does not follow its format' for r in (found if isinstance(found, list) and not one else [found])]
            except (ValueError, RecursionError):
                self.parsed[key] = ['cannot be read']
        return self.parsed[key]

    def export(self, commit, folder):
        """A copy of one commit, with its history, that knows no setting, hook, filter or link of the project."""
        source = self.project.git('rev-parse', '--git-path', 'objects')
        env = {**self.project.env, 'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': os.devnull}
        kind = 'sha256' if len(commit) == 64 else 'sha1'

        def git(*args):
            p = subprocess.run(['git', '-C', folder, '-c', 'core.hooksPath=/dev/null', '-c', 'core.symlinks=false', *args], env=env, capture_output=True, stdin=subprocess.DEVNULL)
            if p.returncode:
                raise CannotFinish('the temporary copy could not be made')
        git('init', '-q', '--template=', f'--object-format={kind}', '.')
        info = os.path.join(folder, '.git', 'objects', 'info')
        os.makedirs(info, exist_ok=True)
        with open(os.path.join(info, 'alternates'), 'w', encoding='utf-8', errors='surrogateescape') as f:
            f.write(os.path.join(self.project.root, source.rstrip('\n')) + '\n')
        os.makedirs(os.path.join(folder, '.git', 'info'), exist_ok=True)
        with open(os.path.join(folder, '.git', 'info', 'attributes'), 'w') as f:
            f.write('* diff -filter -text -ident -working-tree-encoding\n')  # a project cannot hide a file from the comparison
        git('checkout', '-q', '--detach', commit)
        return folder


def is_output(record):
    return isinstance(record, dict) and record.get('format') == FORMAT and set(record) == set(OUTPUT)


OUTPUT = ('format', 'preview', 'run', 'watched', 'commit', 'base', 'harness', 'registers', 'connected', 'outcome', 'reasons', 'results', 'due_later', 'listed', 'warnings', 'ended_breaches', 'tasks',
          'project', 'records_used', 'records_not_counted', 'application', 'versions')


# ---------- answers ----------

class Entry:
    """One entry of a result record."""

    def __init__(self, record, entry, known):
        self.record, self.data, self.id, self.scope = record, entry, record['id'], record['scope']
        self.kind, who = record['source']['kind'], record['source']['identity']
        self.who = who['check'] if self.kind == 'check' else name_of(who)
        self.tasks, self.time = set(record.get('task_ids', [])), moment(record['recorded_at'])
        self.rule, self.proof, self.result = entry['rule_id'], entry['proof'], entry['result']
        self.covers, self.finding = entry.get('covers', record['covers']), entry.get('finding')
        self.known = known  # the main branch has this record
        self.why = ''  # why it does not count
        self.only_ends = False  # it is no result: it ends a breach, or confirms what a test shows

    def paths(self):
        return None if 'all' in self.covers else {f['path'] for f in self.covers['files']}


# ---------- the folder of the run ----------

class Run:
    """What other jobs of the same run handed over (GOV-DOD-011, "Checks and tests: the same run"). Whoever can change the
    code of the project can write everything in `project/`, so only pairs of the approved plan are taken from there."""

    def __init__(self, v, folder, name):
        self.v, self.name, self.problems, self.refused = v, name, [], []
        self.files, self.data, self.sha256 = {}, {}, None  # {path: SHA-256}, the outcomes
        self.usable, self.started, self.tests, self.checks = set(), None, collections.defaultdict(list), collections.defaultdict(list)
        if not v.harness.expire:
            raise CannotFinish('K100 does not say how long a run counts')
        self.days = min(v.harness.expire.values())
        self.read(folder)
        for part in PARTS if self.files else ():
            self.take(part)

    def read(self, folder):
        root, size = self.v.repo.project.root, 0
        if os.path.commonpath([root, os.path.realpath(folder)]) == root:
            raise CannotFinish('the run folder must be outside the repository')

        def no(error):
            raise error
        try:
            for here, folders, names in os.walk(folder, onerror=no):
                if any(os.path.islink(os.path.join(here, n)) for n in folders):
                    raise ValueError
                for n in names:
                    path = os.path.join(here, n)
                    with open(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), 'rb') as f:
                        size += os.fstat(f.fileno()).st_size
                        if not stat.S_ISREG(os.fstat(f.fileno()).st_mode) or size > MAX_RUN[1] or len(self.files) >= MAX_RUN[0]:
                            raise ValueError
                        data = f.read(MAX_RUN[1])
                    rel = os.path.relpath(path, folder)
                    self.files[rel] = digest(data)
                    if n == 'run.json':
                        self.data[rel] = data
        except (OSError, ValueError):
            self.files = {}
        if self.files:
            self.sha256 = Repo.all_hash(self.files)
        else:
            self.problems.append('the run folder is missing or empty, or cannot be read')

    def take(self, part):
        """The outcomes of one job. When something is wrong with them, only what FAILED counts."""
        data = self.data.get(f'{part}/run.json')
        if data is None:
            if part == 'project' or any(f.startswith(part + '/') for f in self.files):
                self.problems.append(f'the job "{part}" handed over no outcomes')
            return
        try:
            o = load(data)
        except (ValueError, RecursionError):
            o = None
        if not isinstance(o, dict):
            self.problems.append(f'the outcomes of the job "{part}" cannot be read')
            return
        if o.get('commit') != self.v.head:
            self.problems.append(f'the outcomes of the job "{part}" are for another commit')
            return
        why = self.wrong(part, o)
        if why:
            self.problems.append(f'the outcomes of the job "{part}" do not count: {why}')
        else:
            self.usable.add(part)
            start = moment(o['started_at'])
            self.started = min(start, self.started or start)
            self.v.expiry.append(('run', start + datetime.timedelta(days=self.days)))
        for kind in PARTS.values():
            for item in o[kind] if isinstance(o.get(kind), list) else ():
                if not isinstance(item, dict):
                    continue
                if kind != PARTS[part]:
                    self.refuse(item.get('id'), item.get('check'))
                elif part == 'project':
                    self.take_entry(item, bool(why))
                else:
                    self.take_check(item, bool(why))

    def wrong(self, part, o):
        v = self.v
        if not valid(o, schema(RUN_FORMAT)['$defs']['run'], RUN_FORMAT) or PARTS[part] not in o:
            return 'they do not follow the format for this job (K120)'
        if o.get('base') != v.base:
            return 'they are not for this change, but for a commit on the main branch or for another base' if v.base else 'they are for a change, not for the main branch'
        start, end = moment(o['started_at']), moment(o['ended_at'])
        if not start <= end <= v.now + datetime.timedelta(minutes=5):
            return 'their times cannot be right'
        if v.now > start + datetime.timedelta(days=self.days):
            return f'the run is older than {self.days} days'
        if part == 'project' and o['stage'] != 'change':
            return 'they are for another stage'
        if part == 'project' and o['plan'].get('sha256') != v.plan.get('sha256'):
            return 'they are for another check plan than the one that counts'
        return ''

    def refuse(self, *names):
        """Listed, never used. Only what looks like a name is shown."""
        text = ' '.join(n if isinstance(n, str) and re.fullmatch(r'[\w-]{1,100}', n) else '(no name)' for n in names if n is not None)
        if text not in self.refused:
            self.refused.append(text or '(no name)')

    def stored(self, part, item):
        """Whether the printed output that an outcome names is in the folder."""
        o = item.get('output')
        return isinstance(o, dict) and self.files.get(f"{part}/{o['file']}") == o['sha256']

    def take_entry(self, item, broken):
        name, tests = item.get('id'), item.get('tests')
        if not isinstance(name, str) or name not in {e for e, _ in self.v.cases} | self.v.shown_only:
            self.refuse(name)
        elif item.get('result') != 'PASSED':
            self.v.warnings.append(f'the entry {name} of the check plan did not pass')
        for t in tests if isinstance(tests, list) else ():
            case, result = (t.get('test_case'), t.get('result')) if isinstance(t, dict) else (None, None)
            if not isinstance(name, str) or not isinstance(case, str) or (name, case) not in self.v.cases:
                self.refuse(name, case)
            elif result == 'FAILED':
                self.tests[case].append('FAILED')
            elif not broken:
                self.tests[case].append('INCONCLUSIVE' if result == 'PASSED' and not (item['result'] == 'PASSED' and self.stored('project', item)) else result)

    def take_check(self, item, broken):
        name, result, rules = item.get('check'), item.get('result'), self.v.harness.rules.values()
        if not isinstance(name, str) or name == 'CHK-RULE-VERDICT' or not any(r['checks'].get(name, 'listed, not built') != 'listed, not built' for r in rules):
            self.refuse(name)
        elif result == 'FAILED' or not broken:
            self.checks[name].append(('INCONCLUSIVE' if result == 'PASSED' and not self.stored('checks', item) else result, item))


# ---------- known breaches of the main branch ----------

class Baseline:
    """The baseline file (GOV-EXC-008): which entries count for this change, and which breaches they lift."""

    def __init__(self, v):
        self.v, self.repo, self.path = v, v.repo, f'{v.repo.registers}/{BASELINE}'
        self.main = v.base or v.head
        self.new, self.old = self.read(v.head), self.read(self.main)
        self.active, self.cache = {}, {}
        ids = [e['id'] for e in self.entries(self.new)]
        if len(ids) != len(set(ids)):
            raise CannotFinish('two baseline entries have the same ID')

    def read(self, commit):
        data = self.repo.read(commit, self.path)
        if data is None:
            return None
        try:
            found = load(data)
            good = valid(found, schema('baseline.schema.json'), 'baseline.schema.json')
        except (ValueError, RecursionError):
            good = False
        if not good:
            raise CannotFinish('the baseline file of the main branch cannot be read' if commit == self.main else 'the baseline file cannot be read')
        return found

    @staticmethod
    def entries(baseline):
        return baseline['entries'] if baseline else []

    # places in the code

    def window(self, commit, path, first, last):
        """(hash, number of lines) of some lines with the three before and after, without white space at the line ends."""
        if path not in self.repo.tree(commit):
            return None
        lines = self.lines(commit, path)
        if not 0 < first <= last <= len(lines):
            return None
        part = lines[max(first - 4, 0):last + 3]
        return digest(b'\n'.join(part)), len(part)

    def lines(self, commit, path):
        return [x.rstrip() for x in (self.repo.read(commit, path) or b'').replace(b'\r\n', b'\n').split(b'\n')]

    def count(self, commit, paths, wanted, size):
        """How often the same lines are in these files."""
        n = 0
        for p in paths:
            sha = self.repo.tree(commit).get(p, ('', ''))[1]
            if (sha, size) not in self.cache:
                lines = self.lines(commit, p)
                self.cache[sha, size] = collections.Counter(digest(b'\n'.join(lines[i:i + size])) for i in range(len(lines) - size + 1))
            n += self.cache[sha, size][wanted]
        return n

    def shown_places(self, x):
        """{hash: (lines, file)}: where a record shows its breach, in the files of its own commit. None when that cannot be said."""
        commit, out = x.record['commit'], {}
        if not self.on_main(commit) and commit != self.v.head:
            return None
        if isinstance(x.finding, dict):
            path, _, line = str(x.finding['place']).rpartition(':')
            if not path:
                return {}
            seen = self.window(commit, path, int(line), int(line)) if line.isdigit() else None
            return {seen[0]: (seen[1], path)} if seen and seen[0] == x.finding['context_hash'] else None
        for m in (m for e in x.data['evidence'] for m in re.finditer(r'([^\s:#(),;]+)[:#]L?(\d{1,9})(?:-L?(\d{1,9}))?(?!\d)', e['ref'])):
            path = m[1].removeprefix('./')
            if m.start() and path not in self.repo.tree(commit):
                continue  # such as a time of day; only the start of a reference has to be a file
            if self.repo.application(path) and (x.paths() is None or path in x.paths()):
                seen = self.window(commit, path, int(m[2]), int(m[3] or m[2]))
                if not seen:
                    return None
                out[seen[0]] = seen[1], path
        return out

    # proof

    def on_main(self, commit):
        return self.repo.project.git('merge-base', '--is-ancestor', commit, self.main) is not None

    def proven(self, x):
        """Whether the record of a breach is about files that the main branch had."""
        if not self.on_main(x.record['commit']):
            return False
        files = self.repo.file_hashes(x.record['commit'])
        return x.covers['all'] == self.repo.all_hash(files) if 'all' in x.covers else all(files.get(f['path']) == f['sha256'] for f in x.covers['files'])

    def shows(self, e):
        """The FAILED results that an entry names as its proof."""
        wanted = e['place'].get('context_hash')
        found = [x for x in self.v.failed if x.id == e['confirmed']['result_id'] and x.rule == e['rule_id'] and (not isinstance(x.finding, str) or x.finding == e['finding_id'])
                 and (not isinstance(x.finding, dict) or x.finding['context_hash'] == (wanted or x.finding['context_hash']))]
        # one finding can have several places, and without a finding only the place says which breach of the record is meant
        return [x for x in found if not wanted or wanted in (self.shown_places(x) or ())] or found

    def is_one(self, e):
        """Whether the proof of an entry shows one breach, so that the entry cannot lift a second one that nobody approved."""
        return len({x.finding if isinstance(x.finding, str) else x.finding['context_hash'] if x.finding else json.dumps([x.covers, {k: v for k, v in x.data.items() if k != 'proof'}], sort_keys=True) for x in self.shows(e)}) == 1

    def problem(self, e, before):
        """Why an entry that the change adds or alters does not count, or ''."""
        v, rule = self.v, self.v.harness.rules.get(e['rule_id'])
        if not rule:
            return 'the rule is unknown'
        a = v.approval(e['approval_id'], {e['task_id']})
        if not a or not self.named(a, e['id']) or before and not self.is_later(a, before['approval_id']):
            return 'no valid approval of the owner names it'
        if not (before and before['case'] == e['case']) and (e['case'] == 'first-baseline') == bool(self.old and 'baseline_approval_id' in self.old):
            return 'its case does not fit: the first baseline is ' + ('approved already' if e['case'] == 'first-baseline' else 'not approved yet')
        if not moment(e['fix_by']) or e['fix_by'] < v.today:
            return 'the date by which it is fixed does not exist or has passed'
        if e['task_id'] not in v.tasks:
            return 'its task has no valid record'
        found, by_check = self.shows(e), isinstance(e['found_by'], dict)
        if e['case'] == 'check-started' and not by_check:
            return 'its case needs a check'
        if not found:
            return 'no result shows the breach on the main branch'
        if not self.is_one(e):
            return 'its result shows more than one breach that fits it; each needs a finding, a place or a record of its own'
        for x in found:
            if x.id not in v.results or v.not_counted(x) or v.by_author(x) or not v.shown(x, stored=x.kind == 'check'):
                return 'the result that shows the breach does not count'
            if x.record['commit'] != e['confirmed']['commit'] or not self.proven(x):
                return 'the result that shows the breach is not about the main branch'
            check = x.who if x.kind == 'check' else x.finding['check'] if isinstance(x.finding, dict) else ''
            if check != (e['found_by']['check'] if by_check else '') or by_check and e['found_by']['version'] != v.harness.check_version(check):
                return 'it names another check, or another version, than the result that shows the breach'
            if x.kind != 'check' and isinstance(x.finding, dict) and not v.shown(x, stored=True) and not self.reported(x):
                return 'no run of the check shows this finding'
            why = '' if by_check else self.cannot_show(e, x, rule)
            if why:
                return why
            places = self.shown_places(x)
            if places is None or 'file' in e['place'] and e['place']['context_hash'] not in places or 'file' not in e['place'] and isinstance(x.finding, dict) and places:
                return 'the result does not show the breach at this place'
        return ''

    def reported(self, x):
        """Whether a run of the check has the finding that a reviewer's record names."""
        _, places = self.v.whole(x.record['commit']).get(x.finding['check'], ('', None))
        seen = [self.window(x.record['commit'], p.rpartition(':')[0], int(n), int(n)) for p in places or () for n in [p.rpartition(':')[2]] if n.isdigit()]
        return any(s and s[0] == x.finding['context_hash'] for s in seen) or any(f['check'] == x.finding['check'] and f['context_hash'] == x.finding['context_hash'] for f, _ in self.v.findings)

    def cannot_show(self, e, x, rule):
        """GOV-EXC-008, "Proof": why the answer of a reviewer does not count where the rule has a check that is built, or ''."""
        said = {d['check']: d for d in x.data.get('cannot_show', ())}
        for check, state in rule['checks'].items():
            if state == 'listed, not built' or check.startswith('CHK-KB-'):
                continue
            if check not in said:
                return 'a check for this rule exists, and the answer does not say why it cannot show the breach'
            ran, reason = self.ran_on_all(x, check), said[check].get('no_run_because')
            if ran == 'reported':
                return 'a check for this rule exists and has reported something here, so a run has to show the breach'
            if ran == 'clean':
                continue
            if not reason or check in READS_ALL:
                return 'a check for this rule exists, and it has not finished on the whole main branch'
            if not any(o.kind == 'owner' and not o.why and o.data.get('stands_in') == {'entry': e['id'], 'rule_id': e['rule_id'], 'check': check, 'reason': reason} for o in self.v.entries):
                return 'the owner has not accepted that no run of a check for this rule can count'
        return ''

    def ran_on_all(self, x, check):
        """What a run of a check on the whole main branch, with the files of the answer, says about a breach: 'clean', 'reported', or '' when there is none.
        The command runs its own checks again on the commit of the answer. A run that another job handed over counts when the files are the same."""
        v, commit = self.v, x.record['commit']
        status, places = v.whole(commit).get(check, ('', None))
        if status in ('', 'N/A'):
            same = v.run and check in READS_ALL and v.run.checks.get(check) and self.repo.all_hash(self.repo.file_hashes(commit)) == v.all
            results = {r for r, _ in v.run.checks[check]} if same else set()
            return 'reported' if 'FAILED' in results else 'clean' if results == {'PASSED'} else ''
        if status == 'PASS':
            return 'clean'
        mine = self.shown_places(x)
        if not places or not mine:
            return 'reported'  # nobody can say that it is something else
        for h, (size, path) in mine.items():
            lines = self.lines(commit, path)
            for i in range(len(lines) - size + 1):
                if digest(b'\n'.join(lines[i:i + size])) == h and any(p.rpartition(':')[0] == path and i < int(p.rpartition(':')[2]) <= i + size for p in places):
                    return 'reported'
        return 'clean'

    def not_exposed(self, e, fresh):
        """GOV-EXC-008, "Never in a baseline": for a rule without any exception, two answers say that it exposes no secret and leaves no authorization missing."""
        if self.v.harness.rules.get(e['rule_id'], {}).get('exception') != 'none':
            return True
        kinds = {x.kind for x in self.v.entries if x.id in e.get('not_exposed', ()) and x.rule == 'GOV-EXC-008' and x.result == 'PASSED' and x.finding == e['finding_id']
                 and str(x.data.get('reason', '')).strip() and not (fresh and self.v.by_author(x)) and (not x.why or not fresh and x.known and x.why in AGED and not self.v.wrong_person(x, ever=True))}
        return {'review', 'owner'} <= kinds

    def is_later(self, a, name):
        """Whether an approval was given after the one that the entry had, so that nobody goes back to an older one."""
        old = self.v.old.get('approvals', {})
        return moment(a['granted_at']) > moment(old[name]['granted_at']) if name in old else a['id'] not in {name, *old}

    @staticmethod
    def parts(approval):
        """(what the conditions of an approval allow, what they may exclude). A sentence with a word such as `not` or `except` allows nothing, and neither does anything after "not covered"."""
        text, _, rest = re.sub(r'(?i)\bnot\s+(?:covered|included|approved)\b', '\0', str(approval.get('conditions', ''))).partition('\0')
        sentences = re.split(r'(?<=[.!?])\s|\n', text)
        if rest:  # what stands before these words in their own sentence is about them
            rest += ' ' + sentences.pop()
        return ' \n'.join(x for x in sentences if not NOT.search(x)), ' \n'.join([rest, *(x for x in sentences if NOT.search(x))])

    @classmethod
    def named(cls, approval, name):
        """Whether the conditions of an approval name an entry and do not exclude it: BSL-7, or BSL-1 to BSL-40. Its scope can hold only tasks."""
        holds = lambda text, rx: any(int(a) <= int(name[4:]) <= int(b or a) for a, b in re.findall(rx, text))
        yes, no = cls.parts(approval)
        # "BSL-3 to 31 January" does not approve 31 entries, but "not covered: BSL-3 to 5" excludes three
        return holds(yes, r'\bBSL-(\d{1,9})(?: to BSL-(\d{1,9}))?(?!\d)') and not holds(no, r'\bBSL-(\d{1,9})(?:\s*(?:to|through|until|-|\u2013|\.\.+)\s*(?:BSL-)?(\d{1,9}))?(?!\d)')

    # the change

    def judge(self, changed):
        """Find the entries that count, and stop for those that do not."""
        v, old = self.v, {e['id']: e for e in self.entries(self.old)}
        added = []
        if self.new and {self.new['connected']['approval_id'], self.new.get('baseline_approval_id')} - {None} - set(v.approvals):
            v.missing.add('baseline')
        for e in self.entries(self.new):
            before, place = old.pop(e['id'], None), e['place']
            same = before and {**before, 'place': {**before['place'], 'file': ''}} == {**e, 'place': {**place, 'file': ''}}
            if {e['confirmed']['result_id'], *e.get('not_exposed', ())} - set(v.results) or e['approval_id'] not in v.approvals or e['task_id'] not in v.tasks:
                v.missing.add(e['id'])
            why = '' if same else self.problem(e, before)
            if not same:
                added.append(e)
            if not why and not self.not_exposed(e, not same):
                why = 'nobody has said that it exposes no secret and leaves no authorization missing'
            if why:
                v.stop(f'a baseline entry does not count: {why}', 'GOV-EXC-008', record=e['id'])
                continue
            if 'file' in place:
                sizes = {p[place['context_hash']][0] for x in self.shows(e) for p in [self.shown_places(x) or {}] if place['context_hash'] in p}
                paths = {place['file'], *changed}
                was, now = (max([self.count(c, paths, place['context_hash'], n) for n in sizes] or [0]) for c in (self.main, v.head))
                if now > was:
                    v.stop('the change has the breach of a baseline entry once more, or the main branch does not have it', 'GOV-EXC-008', files={place['file']} & set(self.repo.tree(v.head)), record=e['id'])
                    continue
                if not now:
                    if not same:
                        v.stop('a baseline entry does not count: the main branch, or the change, does not have this code', 'GOV-EXC-008', record=e['id'])
                    continue  # its code is different now, so it protects nothing
                if not any(self.count(v.head, [place['file']], place['context_hash'], n) for n in sizes):
                    v.warnings.append(f"the code of {e['id']} is in another file now; write the new file into the entry")
            self.active[e['id']] = e
        if len({e['approval_id'] for e in added}) > 1:
            v.stop('the baseline entries that the change adds are not one batch with one approval', 'GOV-EXC-008')
        for e in old.values():
            if not self.over(e):
                v.stop('the change removes a baseline entry, and nobody has confirmed that the breach is fixed', 'GOV-EXC-008', record=e['id'])

    def over(self, e):
        """Whether somebody ended the breach of an entry."""
        found = self.shows(e)
        return bool(found) and not any(x in self.v.breaches for x in found)

    def lifts(self, x):
        """IDs of the entries that lift a breach. Every place that its record shows needs an entry whose code is as it was."""
        mine = [e for e in self.active.values() if e['rule_id'] == x.rule]
        if isinstance(x.finding, dict) and x.finding['place'] != 'records':
            return [e['id'] for e in mine if isinstance(e['found_by'], dict) and e['found_by']['check'] == x.finding['check'] and e['place'].get('context_hash') == x.finding['context_hash']]
        mine = [e for e in mine if (e['confirmed']['result_id'] == x.id or x.known and x.finding) and (x.finding is None or isinstance(x.finding, dict) or x.finding == e['finding_id'])
                and (not isinstance(x.finding, dict) or e['confirmed']['result_id'] == x.id)]
        mine = [e for e in mine if self.is_one(e)]
        whole = [e['id'] for e in mine if 'project' in e['place']]
        need, have = self.shown_places(x), {e['place'].get('context_hash') for e in mine}
        return whole or ([e['id'] for e in mine if e['place']['context_hash'] in need] if need and set(need) <= have else [])

    # the state of the project

    def first_status_fits(self, baseline, commit, fresh):
        """The first status is the stored output of this command, for a baseline that the owner approved."""
        first = (baseline or {}).get('first_status')
        if not first or 'baseline_approval_id' not in baseline or first['status'] == 'FULLY_VERIFIED':
            return False
        try:
            o = load(self.repo.read(commit, first['output']) or b'')
        except (ValueError, RecursionError):
            return False
        if not is_output(o) or not isinstance(o['project'], dict) or o['preview'] or o['project'].get('preview') is not False or o['base'] or not (o['run'] or {}).get('sha256'):
            return False  # a preview, or the output for a change, is not a status (GOV-DOD-011, "Run folder")
        same = (o['project'].get('status'), o['commit'], o['project'].get('date')) == (first['status'], first['commit'], first['date'])
        return same and self.on_main(first['commit']) and (not fresh or o['project'].get('baseline_entries') == len(baseline['entries']) and (
            first['status'] == 'NOT_COMPLIANT' or all(self.over(e) for e in baseline['entries']) and not any(not x.waiver and (x.known or self.proven(x)) for x in self.v.breaches)))

    def file_changes(self):
        """What the change does to the connection, the approval and the first status."""
        v, new, old = self.v, self.new, self.old
        if old and (not new or new['connected'] != old['connected']):
            v.stop('the change removes or alters the connection of the project', files=[self.path])
        if not new:
            return
        for key, holder, before, word in (('approval_id', new['connected'], (old or {}).get('connected', {}), 'connect'), ('baseline_approval_id', new, old or {}, 'baseline')):
            if key not in holder or key in before and before[key] in v.old['approvals']:
                continue
            # an approval that the main branch names but does not have may be brought back, also when it has ended since
            a = v.approval(holder[key], set(v.approvals.get(holder[key], {}).get('scope', ())) if key in before else v.change, ever=key in before)
            if not a or word not in self.parts(a)[0].lower():
                v.stop('no valid approval of the owner covers the connection or the baseline', 'GOV-EXC-008', record=holder[key])
        if old and 'first_status' in old and self.first_status_fits(old, self.main, False) and self.repo.read(v.head, old['first_status']['output']) != self.repo.read(self.main, old['first_status']['output']):
            v.stop('the change removes or alters the stored output of the first status', 'GOV-DOD-011')
        if old and any(key in old and new.get(key) != old[key] for key in ('baseline_approval_id', 'first_status')):
            v.stop('the change alters the approval of the baseline or the first status', 'GOV-EXC-008', files=[self.path])
        elif 'first_status' in new and new.get('first_status') != (old or {}).get('first_status') and not self.first_status_fits(new, v.head, True):
            v.stop('the first status is not the output of this command for the approved baseline', 'GOV-EXC-008', files=[self.path])

    def overdue(self):
        return sorted(e['id'] for e in self.entries(self.new) if not self.over(e) and (not moment(e['fix_by']) or e['fix_by'] < self.v.today))

    def proposal(self):
        """Entries for the known breaches of the main branch that have none. What only people can say is left empty, so that the format refuses it."""
        n, out, left = max([int(e['id'][4:]) for e in self.entries(self.new)] or [0]), [], []
        first = 'baseline_approval_id' not in (self.new or {})
        for x in self.v.breaches:
            if x.waiver or x.lifted:
                continue
            places = self.shown_places(x) if self.proven(x) else None
            if places is None:
                left.append({'record': x.id, 'rule': x.rule, 'why': 'it does not show the breach in a commit of this branch'})
                continue
            check = x.who if x.kind == 'check' else x.finding['check'] if isinstance(x.finding, dict) else ''
            for place in [{'file': path, 'context_hash': h} for h, (_, path) in places.items()] or [{'project': ''}]:
                n += 1
                out.append({'id': f'BSL-{n}', 'rule_id': x.rule, 'found_by': {'check': check, 'version': self.v.harness.check_version(check) or ''} if check else 'review', 'place': place,
                            'finding_id': x.finding if isinstance(x.finding, str) else '', 'task_id': '', 'owner_role': '', 'fix_by': '', 'case': 'first-baseline' if first else 'already-on-main',
                            **({} if first else {'origin': ''}), 'confirmed': {'commit': x.record['commit'], 'result_id': x.id},
                            **({'not_exposed': []} if self.v.harness.rules.get(x.rule, {}).get('exception') == 'none' else {}), 'approval_id': ''})
        return {'entries': out, 'without_proof': left}


class Verdict:
    def __init__(self, root, base=None, declared=(), registers=REGISTERS, conventions=CONVENTIONS, tasks=(), now=None, run=None):
        self.now = now or datetime.datetime.now(datetime.timezone.utc)
        self.today = self.now.date().isoformat()
        self.harness, self.expiry = Harness(), []
        self.results_of_change, self.results_of_project = {}, {}
        self.reasons, self.listed, self.later, self.warnings, self.used = [], {}, {}, [], set()
        project = rr.Project(root, base)
        self.repo = repo = Repo(project, registers, conventions)
        self.head, self.base = repo.commit('HEAD'), project.base
        self.files = repo.file_hashes(self.head)
        self.all = repo.all_hash(self.files)
        if (project.git('rev-parse', '--is-shallow-repository') or '').strip() != 'false':
            raise CannotFinish('the history of the repository is not complete; fetch all of it')
        self.baseline_was_lost(self.base or self.head)
        self.read_records()
        self.dirty = self.not_committed(project)
        self.changed_tasks(tasks)
        self.take_run(root, base, run)
        self.count_records()
        self.baseline = Baseline(self)
        self.live, self.findings, self.declared, self.on_all, self.raises, self.at, self.came, self.lines = {}, [], set(declared), {}, {}, {}, {}, None
        self.run_checks()
        if self.declared - set(self.harness.triggers):
            raise CannotFinish('an unknown trigger is declared')
        self.find_breaches()
        self.changed = sorted(p for p in project.changed if self.repo.application(p)) if self.base else []
        self.lift(self.changed)
        if base is not None:
            self.judge_change(project)
        self.judge_project(rr.Project(root))
        for p in {*project.problems}:
            raise CannotFinish(p)

    def take_run(self, root, base, run):
        """The folder of the run, and the plan that says which of its tests count. Without a folder the output is a preview, in which stored runs still count,
        unless the owner has waived the missing run for this commit (CQ-REVIEW-010)."""
        self.run, self.outage = None, '' if run else self.outage_waiver()
        self.strict = bool(run or self.outage)
        self.plan, self.pairs, self.cases, self.shown_only = {}, collections.defaultdict(dict), {}, set()
        if not self.strict:
            return
        import run_checks  # it imports this file
        self.plan, counted, others = run_checks.Change(root, base, self.now).plan(run_checks.tested_rules())
        for e in counted:
            if e['stage'] == 'change':
                self.shown_only.add(e['id'])
                tests = {t['test_case']: t for t in e.get('tests', ())}
                self.cases |= {(e['id'], c): t for c, t in tests.items()}
                for pair in e.get('proves', ()):
                    self.pairs[pair['rule_id']][pair['test_case']] = tests[pair['test_case']]
        if self.plan['counts'] == 'this change':
            self.expiry.append(('approval', moment(self.approvals[self.plan['approval_id']]['expires_at'], end=True)))
        if run:
            self.run = Run(self, *run)

    def outage_waiver(self):
        """ID of the owner's waiver for a missing run. It names a task of the change and a commit after which only waivers, approvals and results came."""
        after = tuple(f'{self.repo.registers}/{f}/' for f in ('waivers', 'approvals', 'results'))
        for i, w in sorted(self.waivers.items()) if self.base else ():
            start, end = moment(w['granted_at']), moment(w['expires_at'], end=True)
            if 'CQ-REVIEW-010' not in w['rule_ids'] or not self.change & set(w['scope']) or not (start and end and start <= self.now <= end) or name_of(w['approver']) in self.authors(self.near) | {''}:
                continue
            for c in w['scope']:
                if re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', c) and self.repo.project.git('merge-base', '--is-ancestor', c, self.head) is not None and self.repo.project.git('merge-base', '--is-ancestor', c, self.base) is None:
                    was, now = self.repo.tree(c), self.repo.tree(self.head)
                    if all(p.startswith(after) for p in set(was) | set(now) if was.get(p) != now.get(p)):
                        self.expiry.append(('waiver', end))
                        return i
        return ''

    def stop(self, why, rule='', proof='', files=(), record='', record_of=None):
        record = f'{record} in {record_of}' if record_of else record
        self.reasons.append({'why': why, 'rule': rule, 'proof': proof, 'files': sorted(files), 'record': record})

    def not_committed(self, project):
        head = self.repo.tree(self.head)
        return sorted(p for p in set(head) | set(project.index) | set(project.files)
                      if [head.get(p)] != project.index.get(p) or p not in project.sparse and not project.same(p, head[p]))

    # records

    def read_records(self):
        repo, self.bad = self.repo, []
        kinds = {'tasks': 'task', 'approvals': 'approval', 'waivers': 'waiver'}
        self.tasks, self.approvals, self.waivers = (repo.records(self.head, f, s, self.bad) for f, s in kinds.items())
        self.results = repo.records(self.head, 'results', 'rule-result', self.bad)
        self.bad_before = {}  # records of the main branch, or of an earlier commit of the change, that could not be used
        self.old = {f: self.before(self.base, f, s) for f, s in {**kinds, 'results': 'rule-result'}.items()} if self.base else {}
        self.missing, self.versions_of_tasks = set(), {id(r): r for r in [*self.tasks.values(), *self.old.get('tasks', {}).values()]}  # a stored version is one object
        # a breach that any commit of the change recorded still counts, also when a later commit removed or changed the record
        self.seen = list(self.results.values())
        if self.base:
            commits = (self.repo.project.git('rev-list', f'{self.base}..{self.head}') or '').split()
            if len(commits) > HISTORY[0]:
                raise CannotFinish(f'the change has more than {HISTORY[0]} commits')
            seen = {id(r) for r in self.seen}
            for c in [*commits, self.base]:
                for r in self.before(c, 'results', 'rule-result').values():
                    if id(r) not in seen:
                        seen.add(id(r))
                        self.seen.append(r)
                self.versions_of_tasks |= {id(r): r for r in self.before(c, 'tasks', 'task').values()}

    def before(self, commit, folder, stem):
        bad = []
        out = self.repo.records(commit, folder, stem, bad)
        if commit != self.head and folder in ('results', 'tasks'):  # one can hold a breach, the other the name of an author
            self.bad_before.update((path, why) for path, why in bad)
        return out

    def changed_tasks(self, named):
        old = self.old.get('results', {})
        new = [r for i, r in self.results.items() if old.get(i) != r] if self.base else []
        self.change = {t for r in new if r['scope'] == 'change' for t in r['task_ids']} | set(named)
        # also a task whose record the change adds, alters or removes, though no result names it: its authors are authors of the change
        ids = {r['id'] for r in self.versions_of_tasks.values()} if self.base else set()
        self.near = self.change | {i for i in ids if i not in self.tasks or self.old['tasks'].get(i) != self.tasks[i]}

    def authors(self, tasks):
        """Everyone whom any version of these tasks, in the change or on the main branch, names as an author, and who proposed results for them."""
        found = set()
        for r in self.versions_of_tasks.values():
            if r['id'] in tasks:
                found |= {name_of(x) for x in [*(r.get('authors') or []), *str(r.get('author') or '').split(',')] if name_of(x)}
        for r in self.seen:
            if r['source']['kind'] == 'author' and set(r.get('task_ids', ())) & set(tasks):
                found.add(name_of(r['source']['identity']))
        return found

    def approval(self, name, scope, ever=False):
        """A valid approval, or None. It has to be in force now, to name what it is used for, and to come from someone who is no author of it.
        With `ever`, it may have ended since."""
        a = self.approvals.get(name)
        if not a or not name_of(a['approver']) or not set(scope) & set(a['scope']) or name_of(a['approver']) in self.authors(set(scope) | self.near):
            return None
        start, end = moment(a['granted_at']), moment(a['expires_at'], end=True)
        return a if start and end and start <= self.now and (ever or self.now <= end) else None

    def file_named(self, ref):
        """(path, line) that an evidence reference names, or None when it names no file."""
        m = re.match(r'([^\s:#(),;]+)(?:[:#]L?(\d+))?', str(ref).strip())
        return (m[1].removeprefix('./'), int(m[2] or 0)) if m and '://' not in str(ref) and re.search(r'[/.]', m[1]) else None

    def shown(self, x, stored):
        """Whether one reference leads to a place in a file, or to a stored result, of the commit. With `stored`: only a stored run.
        Outside the application, the answer has to hold the hash of that file, because it could be rewritten afterwards."""
        good, evidence = False, x.data['evidence']
        held = {u['path'] for u in x.data['used'] if u['part'] == 'file'}  # not_counted has compared the hashes
        for e in evidence:
            named = self.file_named(e['ref'])
            if not named:
                continue
            path, line = named
            data = self.repo.read(self.head, path)
            if data is None:
                if not self.repo.application(path) and '/' in path:
                    self.missing.add(x.id)
                continue
            if not self.repo.application(path) and path not in held:
                continue
            run = e['kind'] in ('test_run', 'command_output', 'runtime', 'screenshot') and not self.repo.application(path) and data.strip()
            good |= bool(run) if stored else bool(run or 0 < line <= data.count(b'\n') + 1)
        return good

    def count_records(self):
        """Say for each entry why it does not count, if so (GOV-DOD-011)."""
        old = self.old.get('results', {})
        self.proposed = {(name_of(r['source']['identity']), e['rule_id'], e['proof']) for r in self.seen if r['source']['kind'] == 'author' for e in r['results']}
        self.entries = [Entry(r, e, old.get(i) == r) for i, r in self.results.items() for e in r['results']]
        self.by = collections.defaultdict(list)
        for x in self.entries:
            x.why = self.not_counted(x)
            if not x.why and not x.only_ends:
                self.by[x.rule, x.proof].append(x)

    def not_counted(self, x):
        h, d = self.harness, x.data
        if x.rule not in h.rules or x.proof not in h.proofs(x.rule):
            return 'the rule map does not ask for this proof'
        if x.tasks - set(self.tasks) or {d.get('confirms'), d.get('ends')} - {None} - set(self.results):
            self.missing.add(x.id)
        current = h.versions(x.rule)
        if any(d['versions'].get(k) != v for k, v in current.items()) or 'pass_condition' in d['versions'] and 'pass_condition' not in current:
            return VERSIONS
        if 'conventions' in d['versions']:
            data = self.repo.read(self.head, self.repo.conventions)
            if data is None or digest(data) != d['versions']['conventions']:
                return 'the conventions are different now'
        for u in d['used']:
            data = self.repo.read(self.head, u['path'])
            if data is None:
                self.missing.add(x.id)
                return 'a record that it used is missing'
            try:
                same = part_hash(data, u['part']) == u['sha256']
            except (ValueError, RecursionError):
                same = False
            if not same:
                return 'a record that it used is different now'
        for other in {d.get('confirms'), d.get('ends')} & set(self.results):  # otherwise it could be rewritten after the answer
            if not any(u['part'] == 'file' and u['path'] == self.repo.paths[self.head, 'results', other] for u in d['used']):
                return 'it does not hold the hash of the record that it confirms or ends'
        if x.rule.startswith('CQ-CONV-') and 'conventions' not in d['versions']:
            return 'it does not name the version of the conventions'
        if x.time > self.now + datetime.timedelta(minutes=5):
            return 'its time is in the future'
        ends = [moment(d[k], end=True) for k in ('expires_at', 'look_again_at') if k in d]
        if x.kind == 'check' and x.who in h.expire:
            ends.append(x.time + datetime.timedelta(days=h.expire[x.who]))
        if None in ends or any(e < self.now for e in ends):
            return EXPIRED
        if x.result == 'DEVIATION_RECORDED' and (h.rules[x.rule]['level'] != 'SHOULD' or 'FEATURE' in h.rules[x.rule]['exception']
                                                  and any(self.tasks.get(t, {}).get('type') == 'FEATURE' for t in x.tasks)):
            return 'a mandatory rule has no deviation, only a waiver'
        if x.kind == 'check':
            if x.result in ('NOT_APPLICABLE', 'DEVIATION_RECORDED', PNA):
                return 'a check cannot say this; a reviewer has to'
            if x.proof == 'gateway control':
                return 'the harness gateway does not exist yet'
            if x.proof in BY_CHECK and x.who not in h.rules[x.rule]['checks']:
                return 'the rule map does not link this check to the rule'
            if x.proof not in (*BY_CHECK, 'executed test'):
                return 'a check does not replace an answer'
            if self.strict and (x.result == 'PASSED' or x.result != 'FAILED' and not x.finding):
                return 'a stored run does not count, only a check or test of the same run'
            if x.who in h.catalog and not d['versions'].get('check') == x.record['source']['identity']['version'] == h.check_version(x.who):
                return 'the check is different now'
            if not self.shown(x, stored=True):
                return 'it names no stored run, or does not hold its hash'
        elif x.kind in ('review', 'owner'):
            wrong = self.wrong_person(x)
            if wrong and wrong != APPROVAL:
                return wrong
            if x.result == 'PASSED' and not x.finding and x.proof != {'review': 'independent review'}.get(x.kind) and not (
                    x.kind == 'owner' and x.proof in ('owner approval', 'independent review')) and 'test' not in d:
                x.only_ends = 'ends' in d  # it can say that a breach is over, but it is not the proof itself
                if not x.only_ends:
                    return 'an answer does not replace this proof'
            if (x.result in ('PASSED', PNA, 'INCONCLUSIVE') or 'ends' in d) and not self.shown(x, stored=False):
                return 'it names no place in a file, and no stored result with its hash'
            if 'test' in d:
                x.only_ends = True
                if self.now_hash(d['test']['path']) != d['test']['sha256'] or d['test']['sha256'] == DELETED:
                    return 'the test that it confirms is different now'
            if 'confirms' in d and not any(o['rule_id'] == x.rule and o['proof'] == x.proof and o['result'] == x.result
                                           for o in self.results.get(d['confirms'], {}).get('results', [])):
                return 'the record that it confirms says something else'
            if x.kind == 'owner':
                if x.record['approval_id'] not in self.approvals:
                    self.missing.add(x.id)
                if wrong:
                    return wrong
                ends.append(moment(self.approvals[x.record['approval_id']]['expires_at'], end=True))
        x.ends = ends
        return ''

    def wrong_person(self, x, ever=False):
        """Why the person who answered may not answer this, or ''. With `ever`, the approval of an owner's answer may have ended since."""
        tasks = x.tasks if x.known and x.tasks else x.tasks | self.change  # what the main branch has was answered before this change had an author
        if x.who in self.authors(x.tasks if x.known and x.tasks else x.tasks | self.near) or (x.who, x.rule, x.proof) in self.proposed:
            return 'an author gave the answer'
        if any(not self.authors({t}) for t in tasks):
            return 'a task names no author, so nobody can say who is independent'
        if x.kind == 'owner':
            a = self.approval(x.record['approval_id'], tasks, ever)
            if not a or name_of(a['approver']) != x.who or not re.search(rf'(?<![\w-]){re.escape(x.id)}(?![\w-])', str(a.get('conditions', ''))):
                return APPROVAL
        return ''

    # checks that this command runs itself

    @contextlib.contextmanager
    def clean_copy(self, commit):
        with tempfile.TemporaryDirectory() as t:
            root = self.repo.export(commit, os.path.realpath(t))
            hidden = {k: os.environ.pop(k) for k in list(os.environ) if k.startswith('GIT_')}
            safe = {'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_NO_LAZY_FETCH': '1', 'GIT_NO_REPLACE_OBJECTS': '1'}
            os.environ.update(safe)
            try:
                yield root
            finally:
                for k in safe:
                    del os.environ[k]
                os.environ.update(hidden)

    def whole(self, commit):
        """{check: (status, places or None)} of the checks that this command can run, on every file of a commit."""
        if commit not in self.on_all:
            reg = self.repo.registers
            with self.clean_copy(commit) as root:
                rows = co.run(root, reg, None, None, None, self.today, conventions_record=self.repo.conventions).rows
                more, detail = cp.run(root, None, (f'{reg}/waivers',), (f'{reg}/dependencies',), today=self.today)
            out = {r['check']: (r['status'], r.get('places')) for r in rows + more}
            for check, found in (('CHK-SUPPRESSION-WAIVER', [x['location'] for x in detail['CHK-SUPPRESSION-WAIVER'].get('suppressions', ()) if x['problem']]),
                                 ('CHK-SRC-INVISIBLE', [x.partition(' U+')[0] for x in detail['CHK-SRC-INVISIBLE'].get('hits', ())])):
                out[check] = out[check][0], found if all(re.fullmatch(r'.+:\d+', p) for p in found) else None
            self.on_all[commit] = out
        return self.on_all[commit]

    def run_checks(self):
        """The record checks, and the checks for new suppressions and packages, on a clean copy of the commit; and what another job of the run handed over."""
        reg = self.repo.registers
        with self.clean_copy(self.head) as root:
            for t in self.change & set(self.tasks):  # the triggers that the attached report declares
                self.declared.update(*(triggers for _, _, triggers, _ in co.attached_reports(root, self.tasks[t])[0]))
            rows = co.run(root, reg, None, self.base, None, self.today, conventions_record=self.repo.conventions).rows
            if self.base:
                s, m, detail = cp.check_suppressions(root, self.base, [f'{reg}/waivers'], self.today)
                rows.append({'check': 'CHK-SUPPRESSION-WAIVER', 'status': s, 'message': m, 'places': [x['location'] for x in detail.get('suppressions', []) if x['problem']]})
                s, m, _ = cp.check_new_deps(root, self.base, [f'{reg}/dependencies'])
                rows.append({'check': 'CHK-NEW-DEP-JUSTIFIED', 'status': s, 'message': m})
        self.own = {r['check'] for r in rows}
        for r in rows:
            if r['status'] not in ('PASS', 'FAIL', 'WARN', 'N/A'):
                raise CannotFinish('a check gave an unknown result')
            mine = self.live.setdefault(r['check'], [])
            if r['status'] == 'PASS':
                mine.append('PASSED')
            elif r['status'] == 'FAIL' and r['check'] in co.BLOCKING:
                mine.append('FAILED')
            elif r['status'] != 'N/A':
                places = r.get('places') or ['records']
                for p in places:
                    self.found(r['check'], p, r['message'])
        for check, outcomes in self.run.checks.items() if self.run else ():
            for result, item in outcomes:
                if result in ('PASSED', 'NOT_RUN') and check in self.own:
                    self.run.refuse(check)  # what this command found itself decides
                elif result != 'FAILED' or result == 'FAILED' and check in co.BLOCKING:
                    self.live.setdefault(check, []).append(result)
                elif result == 'FAILED':
                    places = item.get('places')
                    for p in places if isinstance(places, list) and all(isinstance(p, str) and self.place(p) for p in places) and places else ['records']:
                        self.found(check, p, json.dumps([item.get('reason'), item.get('output')], sort_keys=True))

    def found(self, check, place, message):
        finding = {'check': check, 'place': place, 'context_hash': digest(message.encode()) if place == 'records' else self.place(place)}
        if place != 'records' and not finding['context_hash']:
            raise CannotFinish('a check names a place that does not exist')
        self.findings.append((finding, ''))
        self.live.setdefault(check, []).append(finding)

    def place(self, place):
        """Hash of the code at a place such as src/a.py:7, or None."""
        path, _, line = place.rpartition(':')
        seen = self.baseline.window(self.head, path, int(line), int(line)) if re.fullmatch(r'[0-9]{1,9}', line) else None
        return seen and seen[0]

    def now_hash(self, path):
        """SHA-256 of any file of the commit as it is now; the hash of a removed one is all zeros."""
        mode, sha = self.repo.tree(self.head).get(path, (None, None))
        data = self.repo.read(self.head, path)
        return DELETED if not mode else self.files.get(path) or digest(f'{mode} {sha}'.encode() if data is None else data)

    def answer(self, finding, rule):
        """What is known about a finding for one rule: FAILED, waived, in the baseline, PASSED (it is no breach), NOT_APPLICABLE, or nothing."""
        open_ = [x for x in self.breaches if x.rule == rule and (x.finding == finding or x.lifted and isinstance(finding, dict) and isinstance(x.finding, dict)
                 and (x.finding['check'], x.finding['context_hash']) == (finding['check'], finding['context_hash']))]  # the same code in another line or file
        if open_:
            return 'FAILED' if not all(x.waiver or x.lifted for x in open_) else 'waived' if all(x.waiver for x in open_) else KNOWN
        last = {}
        for x in sorted(self.entries, key=lambda x: x.time):
            if x.rule == rule and x.finding == finding and x.kind in ('review', 'owner') and x.result != 'FAILED' and not x.why and not (self.base and self.by_author(x)):
                mine = last.setdefault((x.kind, x.who), [])
                if mine and x.time > mine[0].time:
                    mine.clear()
                mine.append(x)
        said = {(x.kind, x.result) for xs in last.values() for x in xs}
        results = {r for _, r in said}
        if not results or results - {'PASSED', 'NOT_APPLICABLE'}:
            return ''
        if self.raises.get(rule, set()) & set(rr.OWNER_FACETS) and 'NOT_APPLICABLE' in results and not {('review', 'NOT_APPLICABLE'), ('owner', 'NOT_APPLICABLE')} <= said:
            return ''  # only the owner rules out sign-in and legal rules
        return min(results, key=ORDER.index)

    def answered(self, finding, check):
        """Whether each rule behind a finding has its answer: the linked rules that the report raises, or when it raises none, one of the linked rules."""
        linked = [i for i, r in self.harness.rules.items() if check in r['checks']]
        raised = [i for i in linked if i in self.raises]
        return all(self.answer(finding, i) for i in raised) if raised else any(self.answer(finding, i) for i in linked or self.harness.rules)

    def checked(self, rule, proof):
        """Results of this run's own checks for one part of a rule."""
        if proof not in self.harness.by_check(rule):
            return []
        return [((s if isinstance(s, str) else self.answer(s, rule)) or 'INCONCLUSIVE', c) for c in self.harness.rules[rule]['checks'] for s in self.live.get(c, [])]

    def tested(self, rule, place, tasks):
        """Results of the tests of the plan for one rule and file. One that failed counts everywhere, any other only where a reviewer has confirmed that it shows the rule."""
        out = []
        for case, test in self.pairs.get(rule, {}).items():
            results = self.run and self.run.tests.get(case) or ['NOT_RUN']
            if 'FAILED' in results:
                out.append(('FAILED', case))
            elif self.confirmed(rule, test, place, tasks):
                out.append((min(results, key=ORDER.index), case))
        return out

    def confirmed(self, rule, test, place, tasks):
        return any(x.rule == rule and not x.why and {k: v for k, v in x.data.get('test', {}).items() if k not in ('path', 'sha256')} == test and self.covers(x, place)
                   and (not tasks or (x.scope == 'project' or x.tasks & tasks) and not self.by_author(x)) for x in self.entries)

    def test_failed(self):
        """{rule: test cases} that failed in this run."""
        return {r: failed for r, cases in self.pairs.items() for failed in [sorted(c for c in cases if self.run and 'FAILED' in self.run.tests.get(c, ()))] if failed}

    # breaches

    def find_breaches(self):
        """Every recorded FAILED that nobody ended, and whether a waiver lifts it."""
        self.breaches, self.failed, self.ended, known = [], [], [], set()
        old = self.old.get('results', {})
        for r in self.seen:
            for e in r['results']:
                if e['result'] == 'FAILED':
                    x = Entry(r, e, any(o['id'] == r['id'] and e in o['results'] for o in old.values()))
                    key = json.dumps([x.id, x.covers, e], sort_keys=True)  # the whole entry: two that differ in anything are two breaches
                    if key in known:
                        continue
                    known.add(key)
                    self.failed.append(x)
                    by = x.ended_by = self.end_of(x)
                    if by:
                        self.ended.append({'record': x.id, 'rule': x.rule, 'ended_by': by})
                        continue
                    if x.id not in self.results or e not in self.results[x.id]['results']:
                        self.stop('a record of an open breach was removed or changed', x.rule, x.proof, record=x.id)
                    x.waiver = self.waiver(x)
                    self.breaches.append(x)
        self.expiry += [('waiver', moment(self.waivers[x.waiver]['expires_at'], end=True)) for x in self.breaches if x.waiver]

    def end_of(self, x):
        """ID of the record that ends a breach: the same check passed on the files as they are now, or someone else's answer."""
        for y in self.entries:
            if y.rule != x.rule or y.finding != x.finding or y.time < x.time or y.why:
                continue
            if y.proof != x.proof:
                continue
            files = [None] if x.paths() is None else x.paths()
            if y.kind in ('review', 'owner') and y.data.get('ends') == x.id and y.result in ('PASSED', 'NOT_APPLICABLE') and y.who not in self.authors(x.tasks):
                # on the main branch the fix was confirmed for the files of that time; in a change, for the files as they are now
                if all(y.paths() is None or p in y.paths() for p in files) if y.known else all(self.covers(y, p) for p in files):
                    return y.id
                if x.paths() is None and y.paths() and self.only_one(x) and (y.known or all(self.covers(y, p) for p in y.paths())) and self.files_of(x, y) <= set(y.paths()):
                    return y.id
            if x.kind == y.kind == 'check' and x.who == y.who and y.result == 'PASSED' and all(self.covers(y, p) for p in files):
                return y.id
        if self.strict and x.kind == 'check':
            if x.proof == 'executed test' and x.who in self.pairs.get(x.rule, {}) and self.run and set(self.run.tests.get(x.who, ())) == {'PASSED'}:
                return f'{x.who} in this run'
            old = x.known or not self.base or self.baseline.proven(x)
            reads_all = x.who in READS_ALL or x.who in self.own and (not self.base or x.who not in ONLY_THE_CHANGE)
            if x.proof in self.harness.by_check(x.rule) and x.who in self.harness.rules[x.rule]['checks'] and self.live.get(x.who) and all(s == 'PASSED' for s in self.live[x.who]) and (reads_all or not old):
                return f'{x.who} in this run'
        return ''

    def files_of(self, x, y):
        """The application files that the end `y` of a breach `x` of a whole change has to name: those of this change, and those of the commits of the
        main branch that brought or altered one of the two records. Commits after the end do not matter: what is ended stays ended."""
        unknown = set(self.files) | {''}  # nobody can say it, so no list of files is enough
        out = {p for p in self.repo.project.changed or () if self.repo.application(p)} if not y.known else set()
        end = None
        if y.known or not self.base:
            end = self.came_with(y.id)[0]
            if not end:
                return unknown
            out |= set().union(*(self.altered(n) for n in end))
        if x.known or not self.base:
            first, broken = self.came_with(x.id)
            if not first:
                return unknown
            if not self.altered(max(first)):  # the record came without the code that it is about: every file that the project had with the end
                out |= set(self.repo.file_hashes(self.lines[min(end)]) if end else self.files)
            out |= set().union(*(self.altered(n) for n in first + broken if end is None or n >= min(end)))
        return out

    def result_commits(self):
        """The commits of the main branch that altered result records, the newest first. None when there are too many."""
        if self.lines is None:
            self.lines = (self.repo.project.git('rev-list', '--first-parent', self.base or self.head, '--', f':(literal){self.repo.registers}/results') or '').split()
        return self.lines if len(self.lines) <= MAX_COMMITS else []

    def parent(self, n):
        return (self.repo.project.git('rev-parse', '--verify', '--quiet', self.lines[n] + '^1') or '').strip()

    def altered(self, n):
        """The application files that one of these commits altered."""
        now, was = self.repo.file_hashes(self.lines[n]), self.repo.file_hashes(self.parent(n)) if self.parent(n) else {}
        return {p for p in set(now) | set(was) if now.get(p) != was.get(p)}

    def came_with(self, name):
        """Which of these commits brought a result record or altered what it says, and which have a record that cannot be read. A file can be moved or written anew, so the record is compared, not the file."""
        if name not in self.came:
            real, broken = [], []
            for n, line in enumerate(self.result_commits()):
                bad, before = [], self.parent(n)
                now = self.repo.records(line, 'results', 'rule-result', bad).get(name)
                if now and now != (self.repo.records(before, 'results', 'rule-result', []).get(name) if before else None):
                    real.append(n)
                elif bad:
                    broken.append(n)
            self.came[name] = real, broken
        return self.came[name]

    @staticmethod
    def only_one(x):
        """Whether a record has no other FAILED for the same rule, proof and finding, so that its ID says which breach is meant."""
        return sum((e['rule_id'], e['proof'], e.get('finding'), e['result']) == (x.rule, x.proof, x.finding, 'FAILED') for e in x.record['results']) == 1

    def waiver(self, x):
        """ID of a valid waiver for a breach (K015). None for a rule whose exception is `none` (GOV-EXC-005)."""
        rule = self.harness.rules.get(x.rule)
        if not rule or rule['exception'] == 'none':
            return ''
        for i, w in self.waivers.items():
            start, end = moment(w['granted_at']), moment(w['expires_at'], end=True)
            if x.rule in w['rule_ids'] and start and end and start <= self.now <= end and name_of(w['approver']) not in self.authors(x.tasks | self.near):
                paths = x.paths()
                if x.id in w['scope'] or x.tasks and x.tasks <= set(w['scope']) or paths and all(any(in_list(p, s) for s in w['scope']) for p in paths):
                    return i
        return ''

    # one part of a rule

    def covers(self, x, place):
        if x.scope == 'project' and x.result == 'DEVIATION_RECORDED' and x.kind != 'author':
            return True  # until the date on which it is looked at again
        if 'all' in x.covers:
            return x.covers['all'] == self.all
        return place is not None and any(f['path'] == place and f['sha256'] == self.files.get(place, DELETED) for f in x.covers['files'])

    def by_author(self, x):
        """Whether an answer that the main branch already had is by someone who is an author of this change."""
        return x.kind != 'author' and x.who in self.authors(self.near)

    def part(self, rule, proof, place, tasks):
        """(state, entries it rests on, names of the records or checks that give the state) of one proof of a rule for one file, or for the whole change or project (None)."""
        latest = {}
        for x in sorted(self.by[rule, proof], key=lambda x: x.time):
            if x.result != 'FAILED' and not x.finding and self.covers(x, place) and (x.scope == 'project' or tasks is None or x.tasks & tasks):
                if tasks and self.by_author(x):
                    continue  # an answer from before the change, by someone who is now its author
                if tasks and x.result == 'DEVIATION_RECORDED' and 'FEATURE' in self.harness.rules[rule]['exception'] and any(self.tasks.get(t, {}).get('type') == 'FEATURE' for t in tasks):
                    continue
                mine = latest.setdefault((x.kind == 'author', x.kind, x.who), [])
                if mine and x.time > mine[0].time:
                    mine.clear()
                mine.append(x)  # two answers of one time both count
        said = [x for k, xs in latest.items() for x in xs if not k[0]]
        states = self.checked(rule, proof) + (self.tested(rule, place, tasks) if proof == 'executed test' else [])
        if proof in self.harness.by_check(rule) and (states or said) and not any(x.kind in ('review', 'owner') for x in said):  # one of several checks is not all of them
            ran = set(self.live) | {x.who for x in said if x.kind == 'check'}
            states += [('NOT_RUN', c) for c, state in self.harness.rules[rule]['checks'].items() if state != 'listed, not built' and not c.startswith('CHK-KB-') and c not in ran]
        for x in (x for k, xs in latest.items() for x in xs if k[0]):  # a proposal counts until someone else answers it
            if not any(y.kind in ('review', 'owner') and y.time >= x.time for y in said):
                states.append(('BLOCKED' if x.result == 'BLOCKED' else 'unconfirmed ' + (PNA if x.result == PNA else 'proposal'), x))
        confirmed = {x.kind for x in said if x.result == 'DEVIATION_RECORDED'}
        for x in said:
            if x.result == 'DEVIATION_RECORDED' and 'owner' in self.harness.rules[rule]['exception'] and confirmed != {'review', 'owner'}:
                states.append(('unconfirmed proposal', x))
            else:
                states.append((x.result, x))
        old_only = True  # a breach that was lifted says nothing about files that are different now
        for x in self.breaches:
            if x.rule == rule and x.proof == proof and (x.paths() is None or place is None or place in x.paths()):
                states.append(('waived' if x.waiver else KNOWN if x.lifted else 'FAILED', x))
                old_only &= bool(x.waiver or x.lifted) and not self.covers(x, place)
        if not states or old_only and all(s in ('waived', KNOWN) and isinstance(x, Entry) for s, x in states):
            return 'NOT_RUN', [], []
        worst = min((s for s, _ in states), key=ORDER.index)
        return worst, [x for _, x in states if isinstance(x, Entry)], sorted({x if isinstance(x, str) else x.id for s, x in states if s == worst})

    def merge(self, rule, proof, state):
        """'yes', 'listed' or 'no': the table of GOV-DOD-010."""
        if state in GOOD or state == KNOWN:
            return 'yes'
        if state in ('FAILED', 'unconfirmed proposal', 'no reviewer has reported', 'owner has not decided'):
            return 'no'
        if state == PNA and rule in self.harness.enforced:
            return 'no'
        return ('yes' if state == PNA else 'no') if self.harness.is_decided(rule, proof) else 'listed'

    # the change

    def applicable(self, project, declared=()):
        """{rule: (its triggers that are on, changed application files it applies to)}, and the triggers that the change touches."""
        raised, _, _, _, _, _, _, touched = rr.detect(project, self.harness.patterns, list(declared))
        if project.problems:
            raise CannotFinish(sorted(project.problems)[0])
        on = set(raised) | set(declared)
        changed = {p for p in project.changed or () if self.repo.application(p)}
        out = {}
        if project.changed is None:  # the files that raise each rule in the whole project; none when a trigger names no file
            at = {t: {p for p, _ in raised.get(t, []) if self.repo.application(p)} for t in on}
            self.at = {i: set().union(*(at[t] for t in mine)) if all(at[t] for t in mine) else set() for i, row in self.harness.rows.items() for mine in [rr.rule_triggers(row) & on]}
        for i, row in self.harness.rows.items():
            mine = rr.rule_triggers(row) & on
            if mine:
                files = set()
                for t in mine:
                    files |= {p for p, _ in raised.get(t, []) if p in changed} or changed
                out[i] = mine, files
        return out, {t for t in on if t in declared or t in touched}

    def judge_change(self, project):
        rules, touched = self.applicable(project, self.declared)
        changed, self.applies = self.changed, rules
        self.raises = {i: triggers for i, (triggers, _) in rules.items()}
        for path, why in self.bad:
            self.stop(f'a record {why}', files=[path])
        for path, why in sorted(self.bad_before.items()):
            if not any(x.rule == 'GOV-DOD-011' and x.kind == 'review' and x.result == 'PASSED' and not x.why and not self.by_author(x) and any(u['path'] == path and u['part'] == 'file' for u in x.data['used']) for x in self.entries):
                self.stop(f'a result or task record that {why} in an earlier commit or on the main branch, and no reviewer has compared it', 'GOV-DOD-011', files=[path])
        for m in sorted(self.missing):
            self.stop('a record or a stored result that this record names is missing', record=m)
        for t in sorted(self.near & {r['id'] for r in self.versions_of_tasks.values()}):
            if not self.authors({t}):
                self.stop('the task names no author, so nobody can say who is independent', 'GOV-AUTH-011', record=t)
        if self.dirty:
            self.stop('there is work that is not in the commit', files=self.dirty)
        if self.repo.commit(project.find(project.base_name)[1]) != self.base:
            self.stop('the branch does not have the last commits of the base')
        self.connection()
        self.approved(project)
        self.reviewed(changed)
        self.watched_files(project)
        if self.plan.get('stops_the_change'):
            self.stop('the change adds, alters or removes the check plan, and no valid approval of the owner names it', 'GOV-DOD-010', files=[PLAN])
        for why in self.run.problems if self.run else ():
            self.stop(why, 'GOV-DOD-011')
        na, failed = collections.defaultdict(list), self.test_failed()
        for rule, (triggers, files) in rules.items():
            if rule in OWN_RUN:
                continue
            answers, facets = set(), triggers & set(rr.OWNER_FACETS)
            for proof in self.harness.proofs(rule):
                for place in sorted(files) or [None]:
                    state, rests, names = self.part(rule, proof, place, self.change)
                    self.rest_on(self.results_of_change, rule, proof, state, names)
                    self.note(rests)
                    answers |= {(x.kind, x.result) for x in rests}
                    if facets and proof == 'independent review' and self.harness.is_decided(rule, proof) and state not in ('FAILED', 'NOT_APPLICABLE'):
                        for kind, open_point in (('owner', 'owner has not decided'), ('review', 'no reviewer has reported')):
                            if not any(x.kind == kind for x in rests):
                                state = min(state, open_point, key=ORDER.index)
                    self.file_state(rule, proof, place, state)
            for case in failed.pop(rule, ()):
                if not any(r['why'] == 'FAILED' and r['rule'] == rule for r in self.reasons):
                    self.stop('FAILED', rule, 'executed test', files, case)
            for f in facets & touched:
                na[f].append((triggers == {f}, answers))
        for f, rows in sorted(na.items()):
            # a result of a record check, and a rule that another trigger raises too, do not hide that the facet itself was left out
            said = set().union(*(a for alone, a in rows if alone or not any(only for only, _ in rows)))
            if {r for _, r in said} == {'NOT_APPLICABLE'} and any(kind != 'owner' for kind, _ in said):
                self.stop(f'every rule of the facet {f} is left out, which only the owner can do')
        for rule, cases in failed.items():
            self.stop('FAILED', rule, 'executed test', record=cases[0])  # a rule that the change does not raise
        self.findings_answered()
        for x in self.breaches:  # also breaches that no part of this change shows
            if not x.waiver and not x.lifted and not any(r['why'] == 'FAILED' and r['rule'] == x.rule for r in self.reasons):
                self.stop('FAILED', x.rule, x.proof, x.paths() or (), x.id)
        for check, states in self.live.items():
            if 'FAILED' in states:
                self.stop('a check that can block failed', record=check)
        self.watch(project)

    def only_the_run_is_missing(self, rule, proof, place):
        """With the owner's waiver for a run that the platform could not make: whether that run could have given this part."""
        if not self.outage:
            return False
        if proof == 'executed test':
            return any(self.confirmed(rule, t, place, self.change) for t in self.pairs.get(rule, {}).values())
        return proof in self.harness.by_check(rule) and any(s != 'listed, not built' and c not in self.own for c, s in self.harness.rules[rule]['checks'].items())

    def file_state(self, rule, proof, place, state):
        answer = self.merge(rule, proof, state)
        if answer == 'no' and state == 'NOT_RUN' and self.only_the_run_is_missing(rule, proof, place):
            answer = 'listed'
        if self.harness.rules[rule]['due'] in LATER and state not in ('FAILED', 'unconfirmed proposal'):
            if answer != 'yes':
                self.later.setdefault(rule, state)
        elif answer == 'no':
            same = next((r for r in self.reasons if (r['why'], r['rule'], r['proof']) == (state, rule, proof)), None)
            if not same:
                self.stop(state, rule, proof)
                same = self.reasons[-1]
            if place:
                same['files'].append(place)
        elif answer == 'listed' or state in (PNA, KNOWN, 'DEVIATION_RECORDED', 'waived', 'NOT_APPLICABLE'):
            old = self.listed.get(rule)
            self.listed[rule] = state if not old else min(old, state, key=ORDER.index)

    @staticmethod
    def rest_on(results, rule, proof, state, names):
        """GOV-DOD-011: each result other than NOT_RUN names the records, or the checks of this run, that it comes from."""
        old, had = results.get((rule, proof), (state, []))
        results[rule, proof] = min(old, state, key=ORDER.index), sorted({*had, *names})

    def note(self, entries):
        for x in entries:
            self.used.add(x.id)
            self.expiry += [('result', e) for e in getattr(x, 'ends', [])]

    def findings_answered(self):
        """GOV-DOD-010, "Findings of a check that only reports"."""
        stored = [(x.finding, x) for x in self.entries if x.kind == 'check' and x.finding and x.result not in ('PASSED', 'FAILED')]
        for finding, x in self.findings + stored:
            place = str(finding if isinstance(finding, str) else finding['place'])
            path = place.rpartition(':')[0] or place
            path = path if path in self.repo.tree(self.head) else ''  # what a record says is not printed
            if x and x.known and not any(self.names(place, p) for p in self.changed):
                continue  # it was there before, and the change does not alter, move or delete its file
            if not self.answered(finding, x.who if x else finding['check']):
                self.stop('a finding has no answer', record=finding if isinstance(finding, str) else f"{finding['check']} {finding['context_hash']}",
                          files=[place] if path and re.fullmatch(r'(?::\d+)?', place[len(path):]) else [], record_of=x and x.id)

    def names(self, place, path):
        """Whether a place in a record names a file. Another file whose path only ends like it is not meant, when the project has or had that one."""
        for m in re.finditer(rf'(?<![\w-]){re.escape(path)}(?!\w|-(?!\d+\b)|[./]\w)', place):
            full = (re.search(r'[^\s:#(),;]*$', place[:m.start()])[0] + path).removeprefix('./')
            if full == path or full not in self.repo.tree(self.head) and full not in self.repo.tree(self.base or self.head):
                return True
        return False

    def baseline_was_lost(self, commit):
        path = f'{self.repo.registers}/{BASELINE}'
        if self.repo.read(commit, path) is None and (self.repo.project.git('rev-list', '-1', '--full-history', commit, '--', path) or '').strip():
            raise CannotFinish('the history of the main branch has a baseline file that is gone; the owner has to restore it')

    def connection(self):
        """GOV-DOD-010, "Connected", and GOV-EXC-008, "Before other work". The main branch decides, not the change."""
        old = self.baseline.old
        self.connected = old and old['connected']
        self.baseline.file_changes()
        if not old:
            return
        if not moment(self.connected['date']) or self.connected['date'] > self.today:
            self.warnings.append('the connection date does not exist or is in the future; it is used as if it had come')
        if not self.ready and not (self.creates_records() or self.fixes_exposure()):
            self.stop('the project has no approved baseline, conventions record or first status yet', 'GOV-EXC-008')
        if self.exposures() and not (self.creates_records() or self.fixes_exposure()):
            self.stop('a secret is exposed or authorization is missing, and this change is other work', 'GOV-EXC-008', record=self.exposures()[0].id)

    def lift(self, changed):
        """Which breaches the baseline lifts. Work that may go first is not stopped by the old ones (GOV-DOD-010)."""
        b = self.baseline
        for x in self.failed:
            x.lifted = []
        self.ready = bool(b.old and b.old.get('baseline_approval_id') in self.approvals and (not self.base or b.old['baseline_approval_id'] in self.old['approvals']) and b.first_status_fits(b.old, b.main, False) and self.repo.read(b.main, self.repo.conventions))
        b.judge(changed)
        for x in self.breaches:
            x.lifted = b.lifts(x)
        if self.base and b.old and (not self.ready or self.exposures()) and (self.creates_records() or self.fixes_exposure()):
            for x in self.breaches:
                x.lifted = x.lifted or (['the main branch'] if x.known or b.proven(x) else [])
        if b.new and self.ready and not self.reasons and all(x.waiver or set(x.lifted) & set(b.active) for x in self.breaches):  # GOV-EXC-008 has this command as its check
            self.live['CHK-RULE-VERDICT'] = ['PASSED']

    def exposures(self):
        """Breaches of rules without any exception that the main branch has, also when this change ends them."""
        for x in self.failed:
            x.fixed = x not in self.breaches
        return [x for x in self.failed if self.harness.rules.get(x.rule, {}).get('exception') == 'none' and not set(x.lifted) & set(self.baseline.active)
                and (x.known or not x.fixed and self.baseline.proven(x)) and not (x.fixed and x.ended_by in self.old['results'])]

    def creates_records(self):
        """The change is only records, and it brings the baseline, the conventions or results."""
        paths = set(self.repo.project.changed)
        made = {f'{self.repo.registers}/{BASELINE}', self.repo.conventions}
        return not self.changed and all(p in made or p.startswith(self.repo.registers + '/') or is_record(p, self.repo.registers) for p in paths) and bool(
            paths & made or any(p.startswith(f'{self.repo.registers}/results/') for p in paths))

    def fixes_exposure(self):
        """A reviewer ended such a breach, and lists every application file of the change as part of the fix."""
        ends = {x.id for x in self.exposures() if x.fixed}
        fix = {p for x in self.entries if not x.why and x.data.get('ends') in ends and x.paths() for p in x.paths() if self.covers(x, p)}
        return bool(ends) and set(self.changed) <= fix

    def approved(self, project):
        """GOV-DOD-010, "Also needed": a valid approval that covers every changed file, apart from the result records."""
        lists, old = {}, self.old['tasks']
        if not self.change:
            self.stop('no result record names the task of this change')
        for t in sorted(self.change):
            task = self.tasks.get(t)
            if not task:
                self.stop('the task of this change has no valid record', record=t)
            elif not self.approval(task.get('approval_id'), {t}):
                self.stop('the task has no valid approval', 'GOV-AUTH-004', record=t)
            else:
                lists[t] = task.get('affected_files') or []
                self.expiry.append(('approval', moment(self.approvals[task['approval_id']]['expires_at'], end=True)))
        left, wider = [], []
        for p in project.changed:
            if p.startswith(f'{self.repo.registers}/results/') and self.is_result(p):
                continue
            by = [t for t, files in lists.items() if any(in_list(p, f) for f in files)]
            if not by:
                left.append(p)
            elif all(not any(in_list(p, f) for f in old.get(t, {}).get('affected_files') or []) for t in by):
                wider.append(p)
        if left:
            self.stop('no approved task lists these files', 'GOV-AUTH-004', files=left)
        if wider and not any(x.kind in ('review', 'owner') and x.rule == 'GOV-AUTH-011' and x.result == 'PASSED' and x.tasks & self.change and not self.by_author(x)
                             for x in self.by['GOV-AUTH-011', 'independent review']):
            self.stop('the change adds these files to its own task, and no reviewer has answered', 'GOV-AUTH-004', files=wider)
        if wider:
            self.warnings.append(f'the file list of the task comes from this change for {rr.count(len(wider), "file")}')

    def is_result(self, path):
        """A result record that follows its format, or a stored output of this command. Nothing else is left out of the approval."""
        if self.repo.tree(self.head).get(path) is None:
            return False
        try:
            data = load(self.repo.read(self.head, path) or b'')
        except (ValueError, RecursionError):
            return False
        return is_output(data) or valid(data, schema('rule-result.schema.json'), 'rule-result.schema.json')

    def reviewed(self, changed):
        """The independent review of the files as they are now, and the answers to the open points of the report."""
        for t in sorted(self.change & set(self.tasks)):
            r = self.tasks[t]
            people = {name_of(x) for x in [*(r.get('reviewers') or []), *str(r.get('reviewer') or '').split(',')] if name_of(x)}
            if r.get('review_outcome') != 'APPROVE' or not people or people & self.authors({t}):
                self.stop('no independent review with the outcome APPROVE', 'GOV-AUTH-011', record=t)
        for rule, why in (('GOV-AUTH-011', 'the independent review does not cover the files as they are now'),
                          ('GOV-DOD-009', 'no reviewer has confirmed the answers to the open points for the files as they are now')):
            left = [p for p in changed if not any(x.kind == 'review' and x.result == 'PASSED' and x.tasks & self.change and self.covers(x, p) and not self.by_author(x)
                                                  for x in self.by[rule, 'independent review'])]
            if left:
                self.stop(why, rule, 'independent review', left)
        if changed and self.live.get('CHK-REPORT-ATTACHED') != ['PASSED']:
            self.stop('the report of applicable rules is not attached, or not for this change', 'GOV-DOD-009')

    def watched_files(self, project):
        """GOV-DOD-010, "Also needed": a reviewer's answer for every changed file that decides what the tests and checks say. In doubt, a file is watched."""
        named = {x.data['test']['path'] for x in self.entries if 'test' in x.data}
        trees = {p for c in (self.base, self.head) for p in self.repo.tree(c)}
        for c in (self.base, self.head):
            for path in self.repo.tree(c):
                if path != PLAN and os.path.basename(path) != 'package.json':
                    continue
                try:
                    o = load(self.repo.read(c, path) or b'')
                    lines = [w for e in o['entries'] for w in e['command']] if path == PLAN else list(texts({k: v for k, v in o.items() if k not in NOT_A_SETTING}))
                    words = {re.split(r'::|:\d', w)[0].lstrip('/') for line in lines for w in re.split(r'''[\s'"`=;|&()<>,]+''', line)}
                except (ValueError, RecursionError, KeyError, TypeError, AttributeError):
                    continue  # the file itself is watched
                words |= {w.replace('.', '/') for w in words if re.fullmatch(r'\w+(?:\.\w+)+', w)}  # python -m qa.login
                words |= {re.split(r'[*?\[{]', w)[0].rpartition('/')[0] for w in words if re.search(r'[*?\[{]', w)}  # qa/**/*.py
                named |= {os.path.normpath(os.path.join(os.path.dirname(path) if path != PLAN else '', w)) for w in words if w}
        folders = tuple(f'{w}/' for w in named - {'.'} - trees)
        self.watched = sorted(p for p in project.changed if p == PLAN or p in named or os.path.splitext(p)[0] in named or p.startswith(folders) or WATCHED.search(p) and not is_record(p, self.repo.registers) and not p.startswith(self.repo.registers + '/'))
        left = [p for p in self.watched if not any(x.data.get('watched') and x.kind == 'review' and not x.why and x.tasks & self.change and not self.by_author(x)
                                                  and any(f['path'] == p and f['sha256'] == self.now_hash(p) for f in x.covers['files']) for x in self.entries)]
        if left and self.strict:
            self.stop('no reviewer has said that the change to these watched files hides no failure and weakens no test or check', 'GOV-DOD-010', REVIEW, left)
        elif left:
            self.warnings.append(f'with the folder of a run, this change needs a reviewer\'s answer for {rr.count(len(left), "watched file")}')

    def watch(self, project):
        """Changes to what decides the verdict. Until the gateway exists they are only shown."""
        reg = self.repo.registers
        for label, rx in (('workflow', r'\.github/'), ('conventions record', re.escape(self.repo.conventions)), ('baseline', re.escape(f'{reg}/{BASELINE}')),
                          ('approval', re.escape(reg) + '/approvals/'), ('waiver', re.escape(reg) + '/waivers/'), ('settings of the secret scan', r'(?:.*/)?\.gitleaks(?:\.toml|ignore)$'), ('agent instructions', r'(?:.*/)?(?:AGENTS|CLAUDE)\.md$|\.claude/')):
            n = sum(bool(re.match(rx, p)) for p in project.changed)
            if n:
                self.warnings.append(f'the owner should look at the change itself: {label} ({rr.count(n, "file")})')

    # the project

    def judge_project(self, project):
        rules, _ = self.applicable(project)
        self.project_rules, moved, b = {}, {}, self.baseline
        self.raises = {i: triggers for i, (triggers, _) in rules.items()}
        records = {x.id: x for x in self.entries if x.scope == 'project' and 'all' in x.covers and not x.why}
        for x in records.values():
            h = x.covers['all']
            if h not in moved:
                moved[h] = self.since(h, len(moved))
        for rule in rules:
            if rule in OWN_RUN:
                continue
            states = []
            for proof in self.harness.proofs(rule):
                state, rests, names = self.part(rule, proof, None, set())
                if proof == 'executed test' and self.strict and state == 'NOT_RUN' and self.at.get(rule):  # confirmed file by file, in the changes that were merged
                    parts = [self.part(rule, proof, p, set()) for p in sorted(self.at[rule])]
                    state = min((s for s, _, _ in parts), key=ORDER.index)
                    rests, names = [x for _, xs, _ in parts for x in xs], sorted({n for s, _, ns in parts if s == state for n in ns})
                here = [x for x in self.by[rule, proof] if x.scope == 'project' and 'all' in x.covers and x.covers['all'] != self.all]
                if state == 'NOT_RUN' and here:
                    # a result for an earlier version stays current while no change raised the rule, or that change has its own result
                    version = max(here, key=lambda x: x.time).covers['all']
                    here = [x for x in here if x.covers['all'] == version]
                    last = {(x.kind, x.who): x.time for x in sorted(here, key=lambda x: x.time)}  # of each person the last answer, and of these the worst
                    found = [(self.carried(rule, proof, x, moved[version]), x) for x in here if x.time == last[x.kind, x.who]]
                    (state, names), _ = min(found, key=lambda f: ORDER.index(f[0][0]))
                    states.append(state)
                else:
                    states.append(state)
                    self.note(rests)
                self.rest_on(self.results_of_project, rule, proof, state, names)
            self.project_rules[rule] = min(states, key=ORDER.index)
        breach = any(not x.waiver for x in self.breaches) or any(not b.shows(e) for e in b.entries(b.new)) or any('FAILED' in s for s in self.live.values()) or bool(self.test_failed())
        self.status = 'NOT_COMPLIANT' if breach else 'PARTLY_ENFORCED'  # FULLY_VERIFIED needs the gateway, which does not exist
        if self.bad or self.bad_before or self.missing:
            if self.base is None:
                raise CannotFinish('records cannot be used, or name others that are missing: ' + ', '.join(sorted({p for p, _ in self.bad} | self.missing)[:5]))
            self.status = 'NOT_COMPLIANT' if breach else None  # nobody can say it
        if self.run and not self.base and self.run.problems and not breach:
            self.status = None

    def since(self, wanted, n):
        """What changed since the last commit with these application files: {rule: files}, or None when it cannot be said."""
        if wanted == self.all:
            return {}
        if n >= HISTORY[1]:
            return None
        chain = (self.repo.project.git('rev-list', '--first-parent', f'--max-count={HISTORY[0]}', self.head) or '').split()
        for i, c in enumerate(chain):
            files = self.repo.file_hashes(c)
            if self.repo.all_hash(files) == wanted:
                differ = {p for p in set(files) | set(self.files) if files.get(p) != self.files.get(p)}
                for between in chain[1:i]:
                    then = self.repo.file_hashes(between)
                    if any(then.get(p) != files.get(p) for p in (set(files) | set(then)) - differ):
                        return None  # changed and changed back
                project = rr.Project(self.repo.project.root, c)
                return {r: f for r, (_, f) in self.applicable(project)[0].items()}
        return None

    def carried(self, rule, proof, x, moved):
        if moved is None:
            return 'NOT_RUN', []
        names, states = {x.id}, [x.result if x.kind != 'author' else 'NOT_RUN']
        for place in sorted(moved.get(rule, ())) or ([None] if rule in moved else []):
            state, rests, more = self.part(rule, proof, place, None)
            states.append(state if state in GOOD else 'NOT_RUN')
            names |= set(more)
            self.note(rests)
        self.note([x])
        return min(states, key=ORDER.index), sorted(names)

    # output

    def preview(self):
        return not self.outage and not (self.run and self.run.usable and not self.run.problems)

    def about_run(self):
        if not self.strict:
            return None
        plan = {k: self.plan[k] for k in ('counts', 'sha256', 'approval_id') if k in self.plan}
        if self.outage:
            return {'missing_by_waiver': self.outage, 'plan': plan}
        r = self.run
        return {'name': r.name, 'sha256': r.sha256, 'started_at': r.started.isoformat() if r.started else None, 'plan': plan, 'tests': {c: min(x, key=ORDER.index) for c, x in sorted(r.tests.items())},
                'checks': {c: min((s for s, _ in x), key=ORDER.index) for c, x in sorted(r.checks.items())}, 'problems': r.problems, 'refused': r.refused}

    def output(self):
        ends = [e for _, e in self.expiry if e]
        states = collections.Counter(self.project_rules.values())
        judged = self.base is not None
        rules = set(self.project_rules) | set(getattr(self, 'applies', {}))
        return dict(zip(OUTPUT, (
            FORMAT, self.preview(), self.about_run(), getattr(self, 'watched', []), self.head, self.base, self.harness.version, self.repo.registers, (self.baseline.old or {}).get('connected'),
            ('STOPPED' if self.reasons else 'MAY_MERGE') if judged else None, self.reasons if judged else [], rests(self.results_of_change),
            [{'rule': r, 'state': s} for r, s in sorted(self.later.items())], [{'rule': r, 'state': s} for r, s in sorted(self.listed.items())], self.warnings,
            self.ended, sorted(self.change),
            {'status': self.status, 'preview': bool(self.outage or self.base or self.preview()), 'results': rests(self.results_of_project), 'date': self.today, 'valid_until': min(ends).date().isoformat() if ends else None,
             'waivers': len({x.waiver for x in self.breaches if x.waiver}), 'baseline_entries': len(self.baseline.entries(self.baseline.new)), 'overdue_entries': self.baseline.overdue(),
             'open_breaches': sorted({x.rule for x in self.breaches if not x.waiver}), 'rules': len(self.project_rules), 'by_state': dict(sorted(states.items())),
             'open_rules': sorted(r for r, s in self.project_rules.items() if s not in GOOD), 'never_fully_verified': 'the harness gateway does not exist yet'},
            sorted(self.used), [{'record': x.id, 'rule': x.rule, 'why': x.why} for x in self.entries if x.why],
            {'all': self.all, 'changed': {p: self.files.get(p, DELETED) for p in getattr(self, 'changed', [])}},
            {'rules': {r: self.harness.versions(r) for r in sorted(rules)},
             'checks': {c: self.harness.check_version(c) for r in rules for c in self.harness.rules[r]['checks'] if c in self.harness.catalog}})))


def rests(results):
    return [{'rule': r, 'proof': p, 'state': s, 'from': names} for (r, p), (s, names) in sorted(results.items()) if s != 'NOT_RUN']


def in_list(path, item):
    """Whether an entry of a file list names this path: the file itself, or a folder above it."""
    item = item.removeprefix('./').rstrip('/')
    return bool(item) and item != '.' and (path == item or path.startswith(item + '/'))


def render(o):
    show, p = rr.show, o['project']
    out = ['# Rule verdict', '', '**Report-only.** Nothing requires this result yet, and it can be gone around until the harness gateway works. '
           'It rests on records that whoever can write to the project can make up.', '',
           f"Commit `{o['commit'][:12]}`, harness version `{o['harness']}`, registers in {show(o['registers'])}.", '']
    run = o['run']
    if o['preview'] and o['connected'] is not None:
        out += ['**This is a preview.** It does not have the folder of a run that can be used, so it decides no merge and no later step, and is not a project status (GOV-DOD-011).', '']
    if run and 'missing_by_waiver' in run:
        out += [f"**There is no run.** The waiver {show(run['missing_by_waiver'])} stands in for it, and only for it. What the run would have shown is NOT_RUN.", '']
    elif run:
        out += [f"Run {show(run['name'])}, folder SHA-256 `{run['sha256'] or 'none'}`, started {run['started_at'] or 'unknown'}. Check plan that counts: {run['plan']['counts']}.", '', *(f'- Problem: {x}' for x in run['problems']),
                *(f'- Refused, not in the plan or not allowed for its job: {show(x)}' for x in run['refused']), '']
    if o['outcome']:
        out += [f"## This change: {o['outcome']}", '', f"Compared with `{o['base'][:12]}`. Tasks: {', '.join(o['tasks']) or 'none'}.", '']
        if not o['connected']:
            out += ['**This project is not connected**, so GOV-DOD-008 decides about the merge. This is what the verdict would be if it were connected.', '']
        rows = [(r['why'], r['rule'] or '-', r['proof'] or '-', rr.places([(f, '') for f in r['files']]) or '-', show(r['record']) if r['record'] else '-') for r in o['reasons']]
        out += [f'Stopped for {rr.count(len(rows), "reason")}:', ''] + rr.table(('Reason', 'Rule', 'Proof', 'Files', 'Record'), rows) if rows else ['No reason to stop it was found.', '']
        if o['watched']:
            out += ['### Watched files of the change', '', *(f'- {show(p)}' for p in o['watched']), '']
        for title, key in (('Listed, and not stopping the merge', 'listed'), ('Due at a later step', 'due_later')):
            by = collections.defaultdict(list)
            for x in o[key]:
                by[x['state']].append(x['rule'])
            out += [f'### {title}', ''] + ([f"- {s}: {len(r)}: {', '.join(r)}" for s, r in sorted(by.items())] or ['None.']) + ['']
        out += ['### What each result rests on', '', 'A check or test case (TC) named here ran in this run. Everything else is a record.', ''] + rr.table(
            ('Rule', 'Proof', 'Result', 'From'), [(x['rule'], x['proof'], x['state'], ', '.join(map(show, x['from'][:5])) + (' and more' if len(x['from']) > 5 else '')) for x in o['results']])
    else:
        out += ['No change was judged, because `--base` was not given.', '']
    out += [f"## The project{' (preview, not a status)' if p['preview'] else ''}: {p['status'] or 'no status, because records or the run cannot be used'}", '', f"On {p['date']}. Valid until: {p['valid_until'] or 'no result with an end date'}. "
            f"Waivers: {p['waivers']}. Baseline entries: {p['baseline_entries']}, overdue: {', '.join(p['overdue_entries']) or 'none'}. Open breaches: {', '.join(p['open_breaches']) or 'none known'}.", '',
            f"FULLY_VERIFIED is not possible: {p['never_fully_verified']}.", '', f"{p['rules']} rules apply to the whole project:", '',
            *(f'- {s}: {n}' for s, n in p['by_state'].items()), '', f"Without a current result ({len(p['open_rules'])}): {', '.join(p['open_rules']) or 'none'}.", '']
    if o['ended_breaches']:
        out += ['## Breaches that a record ended', ''] + rr.table(('Record', 'Rule', 'Ended by'), [(show(e['record']), e['rule'], show(e['ended_by'])) for e in o['ended_breaches']])
    if o['records_not_counted']:
        out += ['## Entries that do not count', ''] + rr.table(('Record', 'Rule', 'Why'), [(show(e['record']), e['rule'], e['why']) for e in o['records_not_counted']])
    if o['warnings']:
        out += ['## Also look at', ''] + [f'- {w}' for w in o['warnings']] + ['']
    out += [f"Records used: {', '.join(show(r) for r in o['records_used']) or 'none'}."]
    return '\n'.join(out) + '\n'


def hide(v):
    """The same value without texts that look like a secret: an ID or a file name can hold one."""
    if isinstance(v, dict):
        return {hide(k): hide(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [hide(x) for x in v]
    return '[hidden: looks like a secret]' if isinstance(v, str) and any(rx.search(v) for rx in co.SECRET_PATTERNS) else v


def verdict(root, base=None, propose=False, **more):
    """(exit code, output, message). No error gives an outcome."""
    try:
        run = lambda: Verdict(root, base, **more)  # one run for both kinds of output
        if propose:
            return 3, hide(rr.with_time_limit(rr.TIME_LIMIT, lambda: run().baseline.proposal())), ''
        o = rr.with_time_limit(rr.TIME_LIMIT, lambda: run().output())
        return {'MAY_MERGE': 0, 'STOPPED': 1, None: 3}[o['outcome']], hide(o), ''
    except CannotFinish as e:
        return 2, None, hide(str(e))
    except Exception as e:  # the type only, never the content of a file
        return 2, None, f'unexpected {type(e).__name__}'


def main():
    ap = argparse.ArgumentParser(description='May this change be merged, and what is the status of the project? Read-only and report-only.')
    ap.add_argument('repository', nargs='?', help='top folder of the project')
    ap.add_argument('--base', help='the main branch; without it there is only a project status')
    ap.add_argument('--run', metavar='FOLDER', help='folder of this run: project/ from the job that runs project code, checks/ from the job of the harness checks; without it the output is a preview')
    ap.add_argument('--run-name', metavar='NAME', help='what identifies the run, for example its address; needed with --run')
    ap.add_argument('--json', action='store_true', help='print JSON, with the hashes that result records need')
    ap.add_argument('--registers', default=REGISTERS, help=f'register folder (default {REGISTERS})')
    ap.add_argument('--conventions-record', default=CONVENTIONS, help=f'conventions record (default {CONVENTIONS})')
    ap.add_argument('--task', action='append', default=[], metavar='ID', help='a task of this change; the tasks in its new result records are always taken')
    ap.add_argument('--trigger', action='append', default=[], metavar='NAME', help='declare a trigger, as for the report')
    ap.add_argument('--propose-baseline', action='store_true', help='on the main branch: print entries for its known breaches as JSON; nothing is written')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        return subprocess.call([sys.executable, '-I', os.path.join(HERE, 'rule_verdict_test.py')])
    if not a.repository:
        ap.error('name the repository')
    if a.propose_baseline and a.base:
        ap.error('--propose-baseline looks at the main branch, so give it without --base')
    if (a.run, a.run_name) != (None, None) and not (a.run and re.fullmatch(r'[\w./:@#-]{1,300}', a.run_name or '')):
        ap.error('--run and --run-name belong together, and the name is an address or a number')
    code, o, message = verdict(a.repository, a.base, run=(a.run, a.run_name) if a.run else None, propose=a.propose_baseline, declared=a.trigger, registers=a.registers.rstrip('/'), conventions=a.conventions_record, tasks=a.task)
    sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
    if o:
        sys.stdout.write(json.dumps(o, indent=1, ensure_ascii=True) + '\n' if a.json or a.propose_baseline else render(o))
    if message:
        print(f'rule_verdict: no verdict: {message}', file=sys.stderr)
    return code


if __name__ == '__main__':
    import rule_verdict  # one copy of this file, also for run_checks.py, which imports it
    sys.exit(rule_verdict.main())
