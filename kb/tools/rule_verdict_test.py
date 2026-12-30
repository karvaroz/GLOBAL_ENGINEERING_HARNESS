"""Self-test of rule_verdict.py (run it with `rule_verdict.py --self-test`). It builds a small connected project whose
change may be merged, and then breaks one thing at a time. E2 to E22 are the tests of DESIGN-ENF-002, section 10.
"""
import contextlib, copy, datetime, hashlib, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rule_report as rr
import rule_verdict as rv

NOW = datetime.datetime(2026, 12, 30, 12, tzinfo=datetime.timezone.utc)
REG, APP, TASK = 'docs/registers', 'src/words.txt', 'TASK-001'
AUTHOR, REVIEWER, OWNER = 'session author', 'session reviewer', 'Owner One'
SECRET = 'AKIA' + 'Q7W3E9R5T1Y8U2I4'  # made up; in parts, so that no scanner takes this file for a leak


def text_of(x):
    return json.dumps(x, indent=1, ensure_ascii=False) + '\n'


class Project:
    """A temporary project. `files` is what the next commit holds; the harness versions are read only once."""

    def __init__(self, folder, harness):
        self.root, self.harness, self.files = folder, harness, {}
        os.makedirs(folder)
        self.git('init', '-q', '-b', 'main')

    def git(self, *args, **more):
        return subprocess.run(['git', '-C', self.root, '-c', 'user.name=t', '-c', 'user.email=t@example.invalid', '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null',
                               *args], check=True, capture_output=True, text=True, **more).stdout.strip()

    def commit(self, files=(), message='x'):
        """Write files, or remove those with the content None, and commit."""
        for rel, body in dict(files).items():
            p = os.path.join(self.root, rel)
            if body is None:
                os.remove(p)
                self.files.pop(rel, None)
                continue
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'wb') as f:
                f.write(body if isinstance(body, bytes) else (body if isinstance(body, str) else text_of(body)).encode())
            self.files[rel] = body
        self.git('add', '-A')
        self.git('commit', '-q', '--allow-empty', '-m', message)
        return self.git('rev-parse', 'HEAD')

    def copy(self, folder):
        """An independent copy, for a test that breaks something."""
        shutil.copytree(self.root, folder, symlinks=True)
        p = object.__new__(Project)
        p.root, p.harness, p.files = folder, self.harness, dict(self.files)
        return p

    def run(self, base='main', now=NOW, **more):
        """(exit code, output, message)"""
        return rv.verdict(self.root, base, now=now, **more)

    # records

    def result(self, name, kind, entries, *, scope='change', tasks=(TASK,), who=None, time='2026-12-30T10:00:00Z', covers=None, approval='APR-002', check=None):
        """A result record. Each entry is (rule, proof, result, more fields)."""
        h, files = self.harness, self.hashes()
        source = {'kind': kind, 'identity': who or {'review': REVIEWER, 'owner': OWNER, 'author': AUTHOR}.get(kind)}
        if kind == 'check':
            source['identity'] = {'check': check, 'version': h.check_version(check) or '1', 'command': 'the check'}
        out = {'id': name, 'scope': scope, 'commit': self.git('rev-parse', 'HEAD'), 'covers': covers or {'all': rv.Repo.all_hash(files)}, 'source': source, 'recorded_at': time, 'results': []}
        if scope == 'change':
            out['task_ids'] = list(tasks)
        if kind == 'owner':
            out['approval_id'] = approval
        for rule, proof, result, more in entries:
            e = {'rule_id': rule, 'proof': proof, 'result': result, 'versions': h.versions(rule) | ({'check': h.check_version(check)} if kind == 'check' and check in h.catalog else {}), 'used': [],
                 'evidence': [{'kind': 'code', 'ref': f'{APP}:1', 'environment': 'source'}] if kind != 'check' else [{'kind': 'command_output', 'ref': 'docs/runs/run.txt', 'environment': 'local'}]}
            if result != 'PASSED':
                e['reason'] = 'a reason'
            out['results'].append(e | more)
        return {f'{REG}/results/{name}.json': out}

    def hashes(self):
        return {p: hashlib.sha256((b if isinstance(b, bytes) else (b if isinstance(b, str) else text_of(b)).encode())).hexdigest()
                for p, b in self.files.items() if not (p.startswith('docs/') and (p.endswith('.md') or p.startswith(REG)) or p in ('README.md', rv.CONVENTIONS) or rv.is_record(p, REG))}

    def edit(self, rel, change):
        """A changed copy of a JSON file: {path: content}."""
        body = copy.deepcopy(self.files[rel])
        change(body)
        return {rel: body}


def task(**more):
    return {'id': TASK, 'title': 'Add a word', 'objective': 'The list has one more word', 'type': 'CHORE', 'domain': 'DOC', 'priority': 'P3', 'complexity': 'LOW', 'effort': 'S',
            'requirement_ids': ['REQ-001'], 'request_ref': 'docs/plan.md', 'proposed_solution': 'Add the word at the end', 'affected_files': ['src/', 'docs/', 'README.md'], 'depends_on': [], 'tests': ['Read the list'], 'acceptance_criteria': ['The word is in the list'],
            'validation_command': 'cat src/words.txt', 'work_status': 'IN_REVIEW', 'approval_id': 'APR-001', 'owner': 'implementing agent', 'authors': [AUTHOR], **more}


def approval(name, scope, end='2027-03-31T00:00:00Z'):
    return {f'{REG}/approvals/{name}.json': {'id': name, 'approver': OWNER, 'scope': scope, 'granted_at': '2026-12-30T08:00:00Z', 'expires_at': end}}


def connected_project(folder, harness):
    """The main branch: connected, with an empty baseline, a conventions record and a first status."""
    with open(os.path.join(HERE, 'fixtures', 'conventions', 'valid.json'), encoding='utf-8') as f:
        conventions = json.loads(re.sub(r'"check": "[^"]+"', '"check": "review"', f.read()).replace('docs/backlog.md', 'docs/plan.md'))
    p = Project(folder, harness)
    first = p.commit({APP: 'one\ntwo\n', 'README.md': '# Words\n', 'docs/plan.md': '# Plan\n', 'docs/runs/run.txt': 'ok\n', rv.CONVENTIONS: conventions,
                      **approval('APR-001', [TASK]), **approval('APR-002', [TASK]), **approval('APR-003', ['TASK-000'])})
    p.commit({f'{REG}/baseline.json': {'connected': {'date': '2026-12-29', 'approval_id': 'APR-003'}, 'baseline_approval_id': 'APR-003', 'entries': [],
                                       'first_status': {'status': 'PARTLY_ENFORCED', 'commit': first, 'date': '2026-12-29', 'output': f'{REG}/results/status-1.json'}}})
    p.git('checkout', '-q', '-b', 'work')
    return p


def add_change(p, files, declared=(), **more):
    """A change with its task and its report of applicable rules, before anyone has answered."""
    p.commit({**files, f'{REG}/tasks/{TASK}.json': task(**more)})
    code, report, message = rr.report(p.root, 'main', declared)
    assert code == 0, message
    evidence = [{'kind': 'document', 'ref': f'docs/report.md, made at {p.git("rev-parse", "HEAD")[:12]}', 'environment': 'local'}]
    p.commit({'docs/report.md': report, f'{REG}/tasks/{TASK}.json': task(evidence=evidence, reviewers=[REVIEWER], review_outcome='APPROVE', **more)})


def answer_all(p):
    """Records that answer every part that stops the merge, each from someone who may answer it."""
    _, o, message = p.run(tasks=[TASK])
    assert o, message
    by = {}
    for r in o['reasons']:
        rule, proof = r['rule'], r['proof']
        if not rule or not proof or rule in ('GOV-AUTH-011', 'GOV-DOD-009') and r['why'] != 'NOT_RUN':
            continue
        if r['why'] == 'owner has not decided' or proof == 'owner approval':
            by.setdefault(('owner', None), []).append((rule, proof, 'PASSED', {}))
        elif proof == 'independent review':
            by.setdefault(('review', None), []).append((rule, proof, 'PASSED', {}))
        elif proof == 'executed test':
            by.setdefault(('check', 'CHK-TEST-RUN'), []).append((rule, proof, 'PASSED', {}))
        else:
            by.setdefault(('review', None), []).append((rule, proof, 'PROOF_NOT_AVAILABLE', {}))
    review = by.setdefault(('review', None), [])
    for r in o['reasons']:
        if r['why'] == 'a finding has no answer':
            check, h = r['record'].split()
            rule = next(i for i, x in sorted(p.harness.rules.items()) if check in x['checks'])
            review.append((rule, p.harness.proofs(rule)[0], 'PASSED', {'finding': {'check': check, 'place': (r['files'] or ['records'])[0], 'context_hash': h}}))
    review += [(r, 'independent review', 'PASSED', {}) for r in ('GOV-AUTH-011', 'GOV-DOD-009') if (r, 'independent review') not in {x[:2] for x in review}]
    files = {}
    for (kind, check), entries in by.items():
        files |= p.result(f'RES-{kind}', kind, entries, check=check)
    p.commit(files)
