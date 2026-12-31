"""Self-test of rule_verdict.py (run it with `rule_verdict.py --self-test`). It builds a small connected project whose
change may be merged, and then breaks one thing at a time. E2 to E22 are the tests of DESIGN-ENF-002, section 10.
"""
import contextlib, copy, datetime, hashlib, json, os, re, shutil, subprocess, sys, tempfile, types

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rule_report as rr
import rule_verdict as rv

NOW = datetime.datetime(2026, 12, 30, 12, tzinfo=datetime.timezone.utc)
REG, APP, TASK = 'docs/registers', 'src/words.txt', 'TASK-001'
RUN = 'docs/runs/run.txt'
AUTHOR, REVIEWER, OWNER = 'session author', 'session reviewer', 'Owner One'
SECRET = 'AKIA' + 'Q7W3E9R5T1Y8U2I4'  # made up; in parts, so that no scanner takes this file for a leak


def text_of(x):
    return json.dumps(x, indent=1, ensure_ascii=False) + '\n'


def files_hash(body):
    return hashlib.sha256((body if isinstance(body, str) else text_of(body)).encode()).hexdigest()


class Project:
    """A temporary project. `files` is what the next commit holds; the harness versions are read only once."""

    def __init__(self, folder, harness):
        self.root, self.harness, self.files, self.made = folder, harness, {}, {}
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
        p.root, p.harness, p.files, p.made = folder, self.harness, dict(self.files), dict(self.made)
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
        if scope == 'change' or tasks != (TASK,):
            out['task_ids'] = list(tasks)
        if kind == 'owner':
            out['approval_id'] = approval
        for rule, proof, result, more in entries:
            e = {'rule_id': rule, 'proof': proof, 'result': result, 'versions': h.versions(rule) | ({'conventions': files_hash(self.files[rv.CONVENTIONS])} if rule.startswith('CQ-CONV-') else {}) | ({'check': h.check_version(check)} if kind == 'check' and check in h.catalog else {}), 'used': [],
                 'evidence': [{'kind': 'code', 'ref': f'{APP}:1', 'environment': 'source'}] if kind != 'check' else [{'kind': 'command_output', 'ref': RUN, 'environment': 'local'}]}
            if result != 'PASSED':
                e['reason'] = 'a reason'
            for other in {more.get('confirms'), more.get('ends')} & set(self.made):
                e['used'] = [{'path': f'{REG}/results/{other}.json', 'part': 'file', 'sha256': hashlib.sha256(text_of(self.made[other]).encode()).hexdigest()}]
            if any(x['ref'] == RUN for x in more.get('evidence', e['evidence'])) and RUN in self.files:
                e['used'] = e['used'] + [{'path': RUN, 'part': 'file', 'sha256': files_hash(self.files[RUN])}]
            out['results'].append(e | more)
        self.made[name] = out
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
    made = {'id': TASK, 'title': 'Add a word', 'objective': 'The list has one more word', 'type': 'CHORE', 'domain': 'DOC', 'priority': 'P3', 'complexity': 'LOW', 'effort': 'S',
            'requirement_ids': ['REQ-001'], 'request_ref': 'docs/plan.md', 'proposed_solution': 'Add the word at the end', 'affected_files': ['src/', 'docs/', 'README.md'], 'depends_on': [], 'tests': ['Read the list'], 'acceptance_criteria': ['The word is in the list'],
            'validation_command': 'cat src/words.txt', 'work_status': 'IN_REVIEW', 'approval_id': 'APR-001', 'owner': 'implementing agent', 'authors': [AUTHOR], **more}
    return {k: v for k, v in made.items() if v is not None}


def approval(name, scope, conditions='x', end='2027-03-31T00:00:00Z', start='2026-12-30T08:00:00Z'):
    return {f'{REG}/approvals/{name}.json': {'id': name, 'approver': OWNER, 'scope': scope, 'conditions': conditions, 'granted_at': start, 'expires_at': end}}


def waiver(rule):
    return {'id': 'WVR-001', 'rule_ids': [rule], 'scope': [TASK], 'justification': 'x', 'risk_accepted': 'x', 'approver': OWNER, 'granted_at': '2026-12-30', 'expires_at': '2027-01-31', 'review_at': '2027-01-31'}


def status_output(commit, status, entries):
    return {**dict.fromkeys(rv.OUTPUT, []), 'format': rv.FORMAT, 'commit': commit, 'project': {'status': status, 'date': '2026-12-29', 'baseline_entries': entries}}


def connected_project(folder, harness):
    """The main branch: connected, with an empty baseline, a conventions record and a first status."""
    with open(os.path.join(HERE, 'fixtures', 'conventions', 'valid.json'), encoding='utf-8') as f:
        conventions = json.loads(re.sub(r'"check": "[^"]+"', '"check": "review"', f.read()).replace('docs/backlog.md', 'docs/plan.md'))
    p = Project(folder, harness)
    first = p.commit({APP: 'one\ntwo\n', 'README.md': '# Words\n', 'docs/plan.md': '# Plan\n', 'docs/runs/run.txt': 'ok\n', rv.CONVENTIONS: conventions,
                      **approval('APR-001', [TASK]), **approval('APR-002', [TASK], 'Holds the answers RES-owner, RES-one, RES-c and RES-all-owner'), **approval('APR-003', ['TASK-000'])})
    p.commit({f'{REG}/baseline.json': {'connected': {'date': '2026-12-29', 'approval_id': 'APR-003'}, 'baseline_approval_id': 'APR-003', 'entries': [],
                                       'first_status': {'status': 'PARTLY_ENFORCED', 'commit': first, 'date': '2026-12-29', 'output': f'{REG}/results/status-1.json'}},
              f'{REG}/results/status-1.json': status_output(first, 'PARTLY_ENFORCED', 0)})
    p.git('checkout', '-q', '-b', 'work')
    return p


def add_change(p, files, declared=(), **more):
    """A change with its task and its report of applicable rules, before anyone has answered."""
    p.commit({**files, f'{REG}/tasks/{TASK}.json': task(**more)})
    code, report, message = rr.report(p.root, 'main', declared)
    assert code == 0, message
    evidence = [{'kind': 'document', 'ref': f'docs/report.md, made at {p.git("rev-parse", "HEAD")[:12]}', 'environment': 'local'}]
    p.commit({'docs/report.md': report, f'{REG}/tasks/{TASK}.json': task(evidence=evidence, reviewers=[REVIEWER], review_outcome='APPROVE', **more)})


WORD = {APP: 'one\ntwo\nthree\n'}


def answer_all(p):
    """Records that answer every part that stops the merge, each from someone who may answer it."""
    _, o, message = p.run(tasks=[TASK])
    assert o, message
    by = {}
    for r in o['reasons']:
        rule, proof = r['rule'], r['proof']
        if not rule or not proof or rule in ('GOV-AUTH-011', 'GOV-DOD-009') and r['why'] != 'NOT_RUN':
            continue
        if r['why'] in ('owner has not decided', 'no reviewer has reported') or proof == 'owner approval':
            by.setdefault(('owner', None), []).append((rule, proof, 'PASSED', {}))
            if proof == 'independent review':
                by.setdefault(('review', None), []).append((rule, proof, 'PASSED', {}))
        elif proof == 'independent review':
            by.setdefault(('review', None), []).append((rule, proof, 'PASSED', {}))
        elif proof == 'executed test':
            by.setdefault(('check', 'CHK-TEST-RUN'), []).append((rule, proof, 'PASSED', {}))
        else:
            by.setdefault(('review', None), []).append((rule, proof, 'PROOF_NOT_AVAILABLE', {}))
    review = by.setdefault(('review', None), [])
    for r in o['reasons']:
        if r['why'] == 'a finding has no answer' and ' in ' not in r['record']:  # one of a stored record stays open
            check, h = r['record'].split()
            rule = next(i for i, x in sorted(p.harness.rules.items()) if check in x['checks'])
            review.append((rule, p.harness.proofs(rule)[0], 'PASSED', {'finding': {'check': check, 'place': (r['files'] or ['records'])[0], 'context_hash': h}}))
    review += [(r, 'independent review', 'PASSED', {}) for r in ('GOV-AUTH-011', 'GOV-DOD-009') if (r, 'independent review') not in {x[:2] for x in review}]
    files = {}
    for (kind, check), entries in by.items():
        files |= p.result(f'RES-{kind}', kind, entries, check=check)
    p.commit(files)


# ---------- the cases ----------

DECIDED, LISTED, SOFT = 'GOV-SSOT-002', 'GOV-PRIN-008', 'CQ-DEBT-003'  # each with one proof: independent review. DECIDED is only listed today
SECRETS, REVIEW, RESULTS = 'SEC-SECRETS-002', 'independent review', f'{REG}/results'
CASES = []


def case(f):
    CASES.append(f)
    return f


class Case:
    """What one case can do: change a copy of the good project, run the command, and note what is not as expected."""

    def __init__(self, folder, good, harness, name):
        self.folder, self.good, self.harness, self.name, self.problems, self.n = folder, good, harness, name, [], 0

    def project(self):
        self.n += 1
        return self.good.copy(os.path.join(self.folder, f'{self.name}-{self.n}'))

    def empty(self):
        """The connected main branch, before the change."""
        self.n += 1
        return connected_project(os.path.join(self.folder, f'{self.name}-{self.n}'), self.harness)

    def expect(self, what, ok, seen=''):
        if not ok:
            self.problems.append(f'{self.name}: {what}' + (f' ({str(seen)[:300]})' if seen != '' else ''))

    def verdict(self, p, what, code, reason=None, rule=None, **more):
        """Run, and compare the exit code; with `reason`, one of the reasons has to have it (and the rule)."""
        got, o, message = p.run(**more)
        whys = [(r['why'], r['rule']) for r in o['reasons']] if o else [(message, '')]
        self.expect(f'{what}: exit code {got}, not {code}', got == code, whys)
        if reason:
            self.expect(f'{what}: no reason "{reason}"' + (f' for {rule}' if rule else ''), any(reason in w and rule in (None, r) for w, r in whys), whys)
        return o or {}

    def without(self, p, rule, proof=REVIEW):
        """{path: record}: the answers without those for one part of one rule."""
        out = {}
        for path, r in p.files.items():
            if path.startswith(RESULTS) and isinstance(r, dict) and 'results' in r and any((e['rule_id'], e['proof']) == (rule, proof) for e in r['results']):
                left = [e for e in r['results'] if (e['rule_id'], e['proof']) != (rule, proof)]
                out[path] = {**r, 'results': left} if left else None
        return out


def hashes_now(p):
    return {'all': rv.Repo.all_hash(p.hashes())}


@case
def merge_table(c):
    """One case for each row of the table of GOV-DOD-010 and each kind of rule, without the baseline rows, which have cases of their own."""
    rows = [('PASSED', 'review', 'yes', 'yes', 'yes'), ('NOT_APPLICABLE', 'review', 'yes', 'yes', 'yes'), ('NOT_APPLICABLE', 'author', 'no', 'no', 'no'),
            ('DEVIATION_RECORDED', 'review', 'yes', 'yes', 'yes'), ('DEVIATION_RECORDED', 'author', 'no', 'no', 'no'), ('PROOF_NOT_AVAILABLE', 'review', 'yes', 'no', 'listed'),
            ('PROOF_NOT_AVAILABLE', 'author', 'no', 'no', 'listed'), ('FAILED', 'review', 'no', 'no', 'no'), (None, '', 'no', 'no', 'listed'), ('BLOCKED', 'author', 'no', 'no', 'listed'),
            ('BLOCKED', 'review', 'no', 'no', 'listed'), ('INCONCLUSIVE', 'review', 'no', 'no', 'listed')]
    for result, kind, *wanted in rows:
        soft = result == 'DEVIATION_RECORDED'
        decided, enforced = copy.copy(c.harness), copy.copy(c.harness)
        for h in (decided, enforced):  # as if the owner had added the area of the rule
            h.decided = c.harness.decided | {SOFT if soft else DECIDED}
        enforced.enforced = c.harness.enforced | {SOFT if soft else DECIDED}
        for want, h, rule in zip(wanted, (decided, enforced, c.harness), (SOFT if soft else DECIDED, SOFT if soft else DECIDED, SOFT if soft else LISTED)):
            p = c.project()
            files = c.without(p, rule)
            if result:
                if soft and kind == 'review':
                    files |= p.result('RES-proposal', 'author', [(rule, REVIEW, result, {})], time='2026-12-30T09:00:00Z')
                files |= p.result('RES-one', kind, [(rule, REVIEW, result, {'confirms': 'RES-proposal'} if soft and kind == 'review' else {})])
            p.commit(files)
            rv.Harness = lambda h=h: h
            label = f"{result or 'NOT_RUN'} from {kind or 'nobody'} for a rule that is {'listed' if h is c.harness else 'enforced' if h is enforced else 'decided'}"
            o = c.verdict(p, label, 1 if want == 'no' else 0)
            shown = {x['rule']: x['state'] for x in o.get('listed', [])}
            c.expect(f'{label}: the rule is not listed', want != 'listed' or rule in shown, shown)
            c.expect(f'{label}: the rule is not the reason', want != 'no' or any(r['rule'] == rule for r in o.get('reasons', [])), o.get('reasons'))
    rv.Harness = lambda: c.harness


@case
def worst_part_and_order(c):
    p = c.project()
    p.commit(p.result('RES-two', 'review', [(DECIDED, REVIEW, 'INCONCLUSIVE', {})], who='session other'))
    c.verdict(p, 'two reviewers differ, so the worst counts', 1, 'INCONCLUSIVE', DECIDED)
    p = c.project()
    p.commit(p.result('RES-later', 'review', [(DECIDED, REVIEW, 'NOT_APPLICABLE', {})], time='2026-12-30T11:00:00Z'))
    c.verdict(p, 'a later answer of the same person replaces the earlier one', 0)
    p = c.project()
    p.commit(p.result('RES-later', 'author', [(DECIDED, REVIEW, 'NOT_APPLICABLE', {})], time='2026-12-30T11:00:00Z'))
    c.verdict(p, 'a proposal after the answer is open again', 1, 'unconfirmed proposal', DECIDED)
    p = c.project()
    p.commit(p.result('RES-fail', 'review', [(DECIDED, REVIEW, 'FAILED', {})], time='2026-12-30T09:00:00Z'))
    c.verdict(p, 'a later "passed" alone does not end FAILED', 1, 'FAILED', DECIDED)


@case
def e2_deleted_or_moved_results(c):
    p = c.project()
    p.commit(c.without(p, DECIDED))
    c.verdict(p, 'a deleted result', 1, 'NOT_RUN', DECIDED)
    p = c.project()
    p.commit({APP: 'one\ntwo\nthree\nfour\n'})
    o = c.verdict(p, 'results for other application files', 1, 'NOT_RUN', DECIDED)
    c.expect('the review still counts for changed files', any(r['rule'] == 'GOV-AUTH-011' and 'does not cover' in r['why'] for r in o['reasons']))
    p = c.project()
    p.commit(p.result('RES-whole', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project'))
    c.expect('a result for the whole project does not count', LISTED not in c.verdict(p, 'whole project', 0)['project']['open_rules'])
    p.commit({f'{RESULTS}/RES-whole.json': None})
    p.commit(p.result('RES-whole', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project', covers={'all': 'f' * 64}))
    c.expect('a result for a state that the branch never had counts', LISTED in c.verdict(p, 'unknown state', 0)['project']['open_rules'])
    p.commit({f'{RESULTS}/RES-whole.json': None})
    c.expect('a deleted result for the whole project still counts', LISTED in c.verdict(p, 'whole project, deleted', 0)['project']['open_rules'])


@case
def e3_passed_by_hand(c):
    p = c.project()
    p.commit(c.without(p, DECIDED) | p.result('RES-hand', 'author', [(DECIDED, REVIEW, 'PASSED', {})]))
    c.verdict(p, 'the author writes PASSED', 1, 'does not follow its format')
    for label, kind, check, more, why in (
            ('a reviewer writes PASSED for a check', 'review', None, {}, 'does not replace'),
            ('a check without a stored run', 'check', 'CHK-SECRETS-TREE', {'evidence': [{'kind': 'command_output', 'ref': 'run 5', 'environment': 'local'}]}, 'no stored run'),
            ('a check whose run is an application file', 'check', 'CHK-SECRETS-TREE', {'evidence': [{'kind': 'command_output', 'ref': APP, 'environment': 'local'}]}, 'no stored run'),
            ('a check of another version', 'check', 'CHK-SECRETS-TREE', {'versions': {**c.harness.versions(SECRETS), 'check': 'old'}}, 'check is different'),
            ('a check that says not applicable', 'check', 'CHK-SECRETS-TREE', {'result': 'NOT_APPLICABLE', 'reason': 'x'}, 'a reviewer has to'),
            ('a check that says that no proof is available', 'check', 'CHK-SECRETS-TREE', {'result': 'PROOF_NOT_AVAILABLE', 'reason': 'x'}, 'a reviewer has to'),
            ('a check that the map does not link', 'check', 'CHK-DEPS-VULN', {}, 'does not link')):
        p = c.project()
        p.commit(c.without(p, SECRETS, 'automatic check'))
        p.commit(p.result('RES-hand', kind, [(SECRETS, 'automatic check', 'PASSED', more)], check=check))
        o = c.verdict(p, label, 1, 'NOT_RUN', SECRETS)
        c.expect(f'{label}: not explained', any(why in x['why'] for x in o.get('records_not_counted', [])), o.get('records_not_counted'))
    p = c.project()
    p.commit(c.without(p, SECRETS, 'automatic check'))
    p.commit(p.result('RES-run', 'check', [(SECRETS, 'automatic check', 'PASSED', {})], check='CHK-SECRETS-TREE'))
    c.verdict(p, 'a check with a stored run', 0)
    p = c.project()
    p.commit(p.result('RES-gate', 'check', [('GOV-AUTH-011', 'gateway control', 'PASSED', {})], check='CHK-VERIFIER-INDEPENDENT'))
    o = c.verdict(p, 'a claim about the gateway', 0)
    c.expect('a gateway control can pass', any('gateway' in x['why'] for x in o['records_not_counted']))


@case
def e4_not_applicable(c):
    for rule in (DECIDED, LISTED):
        p = c.project()
        p.commit(c.without(p, rule))
        p.commit(p.result('RES-na', 'author', [(rule, REVIEW, 'NOT_APPLICABLE', {})]))
        c.verdict(p, 'not applicable, not confirmed', 1, 'unconfirmed proposal', rule)
    bad = p.result('RES-na', 'author', [(DECIDED, REVIEW, 'NOT_APPLICABLE', {})])
    del next(iter(bad.values()))['results'][0]['reason']
    p.commit(bad)
    c.verdict(p, 'not applicable without a reason', 1, 'does not follow its format')


@case
def e6_undeclared_parts(c):
    p = c.empty()
    add_change(p, {'src/app/api/upload/route.ts': "export async function POST(req: Request) {\n  const form = await req.formData()\n  return Response.json({ ok: Boolean(form.get('file')) })\n}\n",
                   'supabase/migrations/1_orders.sql': 'create table orders (id int);\n', 'package.json': '{"dependencies": {"next": "16.0.0"}}\n'}, affected_files=['src/', 'docs/', 'supabase/', 'package.json'])
    _, o, message = p.run(tasks=[TASK])
    rules = {r['rule'] for r in o['reasons']} if o else {message}
    c.expect('rules of an upload, a table or a framework are missing', {'SEC-INPUT-004', 'DB-ENG-001', 'SEC-INPUT-001'} <= rules and any(
        c.harness.rules[r]['document'] == c.harness.rules['FE-NEXT-001']['document'] for r in {x['rule'] for x in o['listed']} | rules if r in c.harness.rules) if 'FE-NEXT-001' in c.harness.rules else
        {'SEC-INPUT-004', 'DB-ENG-001', 'SEC-INPUT-001'} <= rules, sorted(rules))


@case
def files_and_findings(c):
    """Results for single files, and answers about findings."""
    p = c.project()
    p.commit(c.without(p, DECIDED) | p.result('RES-file', 'review', [(DECIDED, REVIEW, 'PASSED', {})], covers={'files': [{'path': APP, 'sha256': p.hashes()[APP]}]}))
    c.verdict(p, 'a result for the changed file', 0)
    p.commit(p.edit(f'{RESULTS}/RES-file.json', lambda r: r['covers']['files'][0].update(sha256='1' * 64)))
    c.verdict(p, 'a result for another state of the file', 1, 'NOT_RUN', DECIDED)
    p.commit(p.edit(f'{RESULTS}/RES-file.json', lambda r: r['covers'].update(files=[{'path': 'src/other.txt', 'sha256': p.hashes()[APP]}])))
    c.verdict(p, 'a result for another file', 1, 'NOT_RUN', DECIDED)

    p = c.project()
    review = p.files[f'{RESULTS}/RES-review.json']
    answered = next(e for e in review['results'] if e.get('finding'))
    finding, rule, proof = answered['finding'], answered['rule_id'], answered['proof']
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(results=[e for e in r['results'] if e.get('finding') != finding])))
    for kind, check in (('check', next(k for k in c.harness.rules[rule]['checks'])), ('author', None)):
        q = p.copy(p.root + kind)
        q.commit(q.result('RES-self', kind, [(rule, proof if not check else c.harness.by_check(rule)[0], 'PASSED' if check else 'NOT_APPLICABLE', {'finding': finding})], check=check))
        c.verdict(q, f'a finding answered by the {kind}', 1, 'a finding has no answer')
    fail = p.result('RES-real', 'review', [(rule, proof, 'FAILED', {'finding': finding})], time='2026-12-30T09:00:00Z')
    p.commit(fail | p.result('RES-other', 'review', [(rule, proof, 'PASSED', {'finding': finding})], who='session other'))
    c.verdict(p, 'one reviewer says that the finding is real', 1, 'FAILED', rule)
    q = p.copy(p.root + 'waived')
    q.commit({f'{REG}/waivers/WVR-001.json': waiver(rule), f'{RESULTS}/RES-other.json': None})
    c.verdict(q, 'a real finding with a waiver', 0)
    p.commit(p.result('RES-end', 'review', [(rule, proof, 'PASSED', {'finding': finding, 'ends': 'RES-real'})], who='session other'))
    c.verdict(p, 'a real finding that was then ended', 0)

    p = c.project()
    p.commit(p.result('RES-old', 'review', [(LISTED, REVIEW, 'FAILED', {})], tasks=['TASK-000']) | {f'{REG}/tasks/TASK-000.json': task(id='TASK-000', approval_id='APR-003', authors=[REVIEWER])})
    p.commit(p.result('RES-end', 'review', [(LISTED, REVIEW, 'PASSED', {'ends': 'RES-old'})], time='2026-12-30T11:00:00Z'))
    c.verdict(p, 'the author of the other task ends its breach', 1, 'FAILED', LISTED)
    p = c.project()
    p.commit({f'{REG}/findings/FND-001.json': {'id': 'FND-001'}})
    c.verdict(p, 'a broken record of another kind', 1, 'a check that can block failed')
    later = c.verdict(c.project(), 'the good project', 0)['due_later'][0]['rule']
    p = c.project()
    p.commit(p.result('RES-later', 'author', [(later, c.harness.proofs(later)[0], 'NOT_APPLICABLE', {})]))
    c.verdict(p, 'a proposal for a rule that is due later', 1, 'unconfirmed proposal', later)
    rule = 'CQ-CONV-002'
    p = c.project()
    p.commit(p.result('RES-conv', 'review', [(rule, c.harness.proofs(rule)[0], 'PASSED', {'versions': c.harness.versions(rule)})]))
    o = c.verdict(p, 'an answer about the conventions without their version', 0)
    c.expect('it counts', any('version of the conventions' in x['why'] for x in o['records_not_counted']))


@case
def e7_suppressions(c):
    for label, body in (('a silenced linter', 'const a = 1 // eslint-disable-line no-unused-vars\n'), ('a skipped test', "it.skip('adds', () => {})\n")):
        p = c.empty()
        add_change(p, {'src/a.test.ts': body, 'src/.gitattributes': '* -diff binary\n'})  # which would hide the text from git's comparison
        answer_all(p)
        p.commit({})
        o = c.verdict(p, label, 0)  # answered by a reviewer as "none": the answer names this exact finding
        found = [r for r in p.files[f'{RESULTS}/RES-review.json']['results'] if r.get('finding', {}).get('check') == 'CHK-SUPPRESSION-WAIVER']
        c.expect(f'{label}: no finding', bool(found))
        left = p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(results=[e for e in r['results'] if e not in found]))
        p.commit(left)
        c.verdict(p, f'{label}, without an answer', 1, 'a finding has no answer')


@case
def e9_who_answers(c):
    p = c.project()
    p.commit(c.without(p, DECIDED))
    for label, more, why in (('the author reviews', {'who': 'Session  Author'}, 'an author'), ('no place in the code', {'e': [{'kind': 'code', 'ref': 'looked at it', 'environment': 'source'}]}, 'no place'),
                             ('a line that is not there', {'e': [{'kind': 'code', 'ref': f'{APP}:99', 'environment': 'source'}]}, 'no place'),
                             ('a file without a line', {'e': [{'kind': 'code', 'ref': APP, 'environment': 'source'}]}, 'no place')):
        q = p.copy(p.root + label.replace(' ', ''))
        q.commit(q.result('RES-answer', 'review', [(DECIDED, REVIEW, 'PASSED', {'evidence': more['e']} if 'e' in more else {})], who=more.get('who')))
        o = c.verdict(q, label, 1, 'NOT_RUN', DECIDED)
        c.expect(f'{label}: not explained', any(why in x['why'] for x in o.get('records_not_counted', [])), o.get('records_not_counted'))


@case
def e10_broken_harness(c):
    """The command with a knowledge base in which one file is missing or broken."""
    kb = os.path.join(c.folder, 'kb')
    shutil.copytree(rv.KB, kb, ignore=shutil.ignore_patterns('__pycache__', 'fixtures', 'output-fixtures', '08-references'))
    shutil.copytree(os.path.join(rv.KB, '08-references'), os.path.join(kb, '08-references'))
    p = c.project()

    def run():
        r = subprocess.run([sys.executable, '-I', os.path.join(kb, 'tools', 'rule_verdict.py'), p.root, '--base', 'main', '--json'], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        return r.returncode, r.stdout
    code, out = run()
    c.expect('the copy of the harness gives no verdict', code in (0, 1) and out, code)
    for rel in ('policy/trigger-patterns.json', 'policy/rule-triggers.csv', 'policy/rule-proof-map.csv', 'policy/rule-index.json', '07-checks/check-catalog.md', '03-standards/assessment-pass-conditions.md',
                '06-schemas/rule-result.schema.json', '06-schemas/baseline.schema.json', '06-schemas/common.defs.schema.json'):
        path = os.path.join(kb, rel)
        with open(path, 'rb') as f:
            body = f.read()
        for label, new in (('missing', None), ('cut in half', body[:len(body) // 2])):
            if new is None:
                os.remove(path)
            else:
                with open(path, 'wb') as f:
                    f.write(new)
            code, out = run()
            fewer = 'pass-conditions' in rel and code == 1  # the results that name a lost pass condition end, and nothing gets better
            c.expect(f'{rel} {label}: exit code {code}', fewer or code == 2 and not out, out[:80])
            with open(path, 'wb') as f:
                f.write(body)


@case
def e10_checks_that_crash(c):
    p, real = c.project(), rv.co.run

    def fails(*a, **k):
        raise RuntimeError(SECRET)

    def odd(*a, **k):
        rep = real(*a, **k)
        rep.rows[0]['status'] = 'MAYBE'
        return rep
    for label, f in (('a check that crashes', fails), ('a check with an unknown result', odd)):
        rv.co.run = f
        try:
            code, o, message = p.run()
        finally:
            rv.co.run = real
        c.expect(f'{label}: exit code {code}', code == 2 and o is None)
        c.expect(f'{label}: its message is repeated', SECRET not in message)


@case
def e11_and_e15_silence_is_shown(c):
    o = c.verdict(c.project(), 'the good project', 0)
    c.expect('a recommended rule without an answer is not shown', {'rule': SOFT, 'state': 'NOT_RUN'} in o['listed'])
    c.expect('the project with rules never evaluated is not partly enforced', o['project']['status'] == 'PARTLY_ENFORCED' and SOFT in o['project']['open_rules'])
    listed = {x['rule'] for k in ('listed', 'due_later') for x in o[k]}
    p = c.project()
    rules = rr.report(p.root, 'main', ())[1]
    applies = set(re.findall(r'^\| ([A-Z][A-Z0-9-]+-\d{3}) \|', rules, re.M))
    answered = {e['rule_id'] for f, r in p.files.items() if f.startswith(RESULTS) for e in r['results']}
    own = {x['rule'] for x in o['results']}
    c.expect('a rule that applies is neither answered nor listed', applies - answered - listed - own <= rv.OWN_RUN, sorted(applies - answered - listed - own - rv.OWN_RUN))


@case
def e16_time(c):
    p = c.project()
    p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})]))
    c.expect('a breach is not shown', c.verdict(p, 'a breach', 1, 'FAILED', LISTED)['project']['status'] == 'NOT_COMPLIANT')
    p.commit({f'{REG}/waivers/WVR-001.json': waiver(LISTED)})
    o = c.verdict(p, 'a waiver in force', 0)
    c.expect('the waiver or its end is not shown', (o['project']['status'], o['project']['waivers'], o['project']['valid_until']) == ('PARTLY_ENFORCED', 1, '2027-01-31'), o['project'])
    last = datetime.datetime(2027, 1, 31, 23, 59, tzinfo=datetime.timezone.utc)
    c.verdict(p, 'the last day of the waiver', 0, now=last)
    o = c.verdict(p, 'the waiver expired, with no new commit', 1, 'FAILED', LISTED, now=last + datetime.timedelta(minutes=2))
    c.expect('the status does not fall on that date', o['project']['status'] == 'NOT_COMPLIANT')
    p.commit(p.edit(f'{REG}/waivers/WVR-001.json', lambda w: w.update(rule_ids=[DECIDED])))
    c.verdict(p, 'a waiver for another rule', 1, 'FAILED', LISTED)
    p.commit(p.edit(f'{REG}/waivers/WVR-001.json', lambda w: w.update(rule_ids=[LISTED], approver=AUTHOR)))
    c.verdict(p, 'a waiver that the author approved', 1, 'FAILED', LISTED)
    p = c.project()
    p.commit(p.result('RES-fail', 'review', [(SECRETS, 'automatic check', 'FAILED', {})]) | {f'{REG}/waivers/WVR-001.json': waiver(SECRETS)})
    c.verdict(p, 'a waiver for a rule that has none', 1, 'FAILED', SECRETS)
    c.verdict(c.project(), 'the approval of the task expired', 1, 'no valid approval', now=datetime.datetime(2027, 3, 31, 12, tzinfo=datetime.timezone.utc))
    p = c.project()
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: [e.update(expires_at='2027-01-10') for e in r['results'] if e['rule_id'] == DECIDED]))
    c.verdict(p, 'a result before its end', 0)
    c.verdict(p, 'a result after its end', 1, 'NOT_RUN', DECIDED, now=datetime.datetime(2027, 1, 11, 1, tzinfo=datetime.timezone.utc))
    p = c.project()
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(recorded_at='2026-12-31T10:00:00Z')))
    c.verdict(p, 'an answer from the future', 1, 'NOT_RUN', DECIDED)


@case
def e18_owner_decides(c):
    p = c.empty()
    add_change(p, {APP: 'one\ntwo\nthree\n'}, ('auth',))
    answer_all(p)
    c.verdict(p, 'the owner answered for the sign-in rules', 0)
    c.verdict(p, 'a trigger that does not exist', 2, declared=['sign-in'])
    alone = p.copy(p.root + 'alone')
    alone.commit(alone.edit(f'{RESULTS}/RES-owner.json', lambda r: r['source'].update(kind='review', identity=REVIEWER) or r.pop('approval_id')))
    c.verdict(alone, 'a reviewer alone', 1, 'owner has not decided')
    unknown = p.copy(p.root + 'unknown')
    unknown.commit(unknown.edit(f'{RESULTS}/RES-owner.json', lambda r: r.update(approval_id='APR-003')))
    c.verdict(unknown, 'an owner answer that no approval holds', 1, 'owner has not decided')
    out = p.copy(p.root + 'out')
    drop = {e['rule_id'] for r in (out.files[f'{RESULTS}/RES-owner.json'],) for e in r['results']}
    facet = {i for i, row in c.harness.rows.items() if 'auth' in rr.rule_triggers(row)}
    files = {f: {**r, 'results': [e for e in r['results'] if e['rule_id'] not in facet | drop] or [r['results'][0] | {'rule_id': LISTED, 'proof': REVIEW, 'versions': c.harness.versions(LISTED)}]}
             for f, r in out.files.items() if f.startswith(RESULTS) and 'source' in r}
    out.commit(files)
    out.commit(out.result('RES-none', 'review', [(i, proof, 'NOT_APPLICABLE', {}) for i in sorted(facet) for proof in c.harness.proofs(i)]))
    c.verdict(out, 'a reviewer leaves out every sign-in rule', 1, 'only the owner')
    both = c.empty()
    add_change(both, {APP: 'one\ntwo\nthree\n'}, ('auth', 'personal-data'))
    entries = [(i, proof, 'PASSED' if 'personal-data' in rr.rule_triggers(c.harness.rows[i]) and proof == REVIEW else 'NOT_APPLICABLE', {}) for i in sorted(facet) for proof in c.harness.proofs(i)]
    both.commit(both.result('RES-none', 'review', entries))
    c.verdict(both, 'the same, with an answer for rules that another trigger raises too', 1, 'only the owner')


@case
def e19_only_records_change(c):
    p = c.project()
    p.commit({f'{REG}/notes.md': 'x\n'} | {'docs/note.md': 'x\n'})
    c.verdict(p, 'a commit with only a document', 0)
    p.git('checkout', '-q', 'main')
    p.git('merge', '-q', '--squash', 'work')
    p.git('commit', '-q', '-m', 'squash')
    code, o, message = p.run(base=None)
    c.expect(f'after the squash merge: exit code {code}', code == 3, message)
    ended = [x for x in o['records_not_counted'] if x['rule'] in (DECIDED, 'GOV-AUTH-011')]
    c.expect('results ended with the squash merge', not ended and o['application']['all'] == rv.Repo.all_hash(p.hashes()), ended)


@case
def e20_change_is_not_the_project(c):
    o = c.verdict(c.project(), 'the good project', 0)
    c.expect('a result for a change counts for the project', DECIDED in o['project']['open_rules'])
    p = c.project()
    p.commit(p.result('RES-whole', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project'))
    c.expect('a result for the project is not carried', LISTED not in c.verdict(p, 'project result', 0)['project']['open_rules'])
    p.commit({APP: 'one\ntwo\nthree\nfour\n'})
    code, o, _ = p.run()
    c.expect('a later change without its own result keeps the old one', LISTED in o['project']['open_rules'])
    p.commit(p.result('RES-new', 'review', [(LISTED, REVIEW, 'PASSED', {})]))
    code, o, _ = p.run()
    c.expect('a later change with its own result ends the old one', LISTED not in o['project']['open_rules'])
    p.commit({'docs/other.md': 'x\n'} | p.result('RES-new', 'review', [(LISTED, REVIEW, 'PROOF_NOT_AVAILABLE', {})]))
    code, o, _ = p.run()
    c.expect('a proof that is not available keeps the project result', LISTED in o['project']['open_rules'])


@case
def e21_what_a_result_used(c):
    part = {'path': 'docs/plan.md', 'part': 'file', 'sha256': hashlib.sha256(b'# Plan\n').hexdigest()}
    p = c.project()
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: [e.update(used=[part]) for e in r['results'] if e['rule_id'] == DECIDED]))
    c.verdict(p, 'a result with a record it used', 0)
    q = p.copy(p.root + 'changed')
    q.commit({'docs/plan.md': '# Another plan\n'})
    c.verdict(q, 'the used record changed', 1, 'NOT_RUN', DECIDED)
    p.commit({'docs/plan.md': None})
    c.verdict(p, 'the used record is gone', 1, 'is missing')
    p = c.project()
    p.commit(c.without(p, SECRETS, 'automatic check'))
    p.commit(p.result('RES-run', 'check', [(SECRETS, 'automatic check', 'PASSED', {})], check='CHK-SECRETS-TREE'))
    p.commit({'docs/runs/run.txt': None})
    c.verdict(p, 'the stored run is gone', 1, 'is missing')
    task_part = rv.part_hash(text_of(c.good.files[f'{REG}/tasks/{TASK}.json']).encode(), 'objective, acceptance_criteria')
    p = c.project()
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: [e.update(used=[{'path': f'{REG}/tasks/{TASK}.json', 'part': 'acceptance_criteria,objective', 'sha256': task_part}]) for e in r['results'] if e['rule_id'] == DECIDED]))
    p.commit(p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.update(title='Another title')))
    c.verdict(p, 'another field of the used record changed', 0)
    p.commit(p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.update(acceptance_criteria=['Something else'])))
    c.verdict(p, 'the used field changed', 1, 'NOT_RUN', DECIDED)
    for field in ('rule', 'map_row', 'patterns', 'pass_condition', 'conventions'):
        p = c.project()
        p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: [e['versions'].update({field: 'old'}) for e in r['results'] if e['rule_id'] == DECIDED]))
        c.verdict(p, f'another version: {field}', 1, 'NOT_RUN', DECIDED)


@case
def e22_exposed_secret(c):
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(p.result('RES-leak', 'review', [(SECRETS, 'automatic check', 'FAILED', {})], tasks=['TASK-001']) | {f'{REG}/tasks/{TASK}.json': task(affected_files=['src/', 'docs/'])})
    p.git('checkout', '-q', '-B', 'work')
    other = p.copy(p.root + 'other')
    add_change(other, {APP: 'one\ntwo\nthree\n'}, affected_files=['src/', 'docs/'])
    answer_all(other)
    c.verdict(other, 'other work while a secret is exposed', 1, 'other work')
    add_change(p, {APP: 'one\ntwo\nthree\n'}, affected_files=['src/', 'docs/'])
    answer_all(p)
    fixed = {'files': [{'path': APP, 'sha256': p.hashes()[APP]}]}
    p.commit(p.result('RES-fixed', 'review', [(SECRETS, 'automatic check', 'NOT_APPLICABLE', {'ends': 'RES-leak'})], time='2026-12-30T11:00:00Z', covers=fixed))
    o = c.verdict(p, 'the fix itself', 0)
    c.expect('the ended breach is not listed', any(e['record'] == 'RES-leak' for e in o.get('ended_breaches', [])))
    p.commit({'src/more.txt': 'x\n'})
    c.verdict(p, 'a fix with other work', 1, 'other work')


@case
def breaches_do_not_go_away(c):
    p = c.project()
    p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})]))
    q = p.copy(p.root + 'removed')
    q.commit({f'{RESULTS}/RES-fail.json': None})
    c.verdict(q, 'the record of a breach was removed', 1, 'removed or changed', LISTED)
    q = p.copy(p.root + 'rewritten')
    q.commit(q.result('RES-fail', 'review', [(LISTED, REVIEW, 'PASSED', {})]))
    c.verdict(q, 'the record of a breach was rewritten', 1, 'removed or changed', LISTED)
    ends = lambda who, **m: q.result('RES-end', 'review', [(LISTED, REVIEW, 'PASSED', {'ends': 'RES-fail', **m})], who=who, time='2026-12-30T11:00:00Z')
    q = p.copy(p.root + 'author')
    q.commit(ends(AUTHOR))
    c.verdict(q, 'the author ends a breach', 1, 'FAILED', LISTED)
    q = p.copy(p.root + 'ended')
    q.commit(ends(REVIEWER))
    o = c.verdict(q, 'a reviewer ends a breach', 0)
    c.expect('the ended breach is not listed', [e['record'] for e in o.get('ended_breaches', [])] == ['RES-fail'])
    for result, code in (('FAILED', 1), ('INCONCLUSIVE', 1), ('BLOCKED', 1), ('NOT_APPLICABLE', 0)):
        q = p.copy(p.root + result)
        q.commit(ends(REVIEWER, reason='x') | {})
        q.commit(q.edit(f'{RESULTS}/RES-end.json', lambda r: r['results'][0].update(result=result)))
        c.verdict(q, f'a breach ended with {result}', code)
    p2 = c.project()
    p2.commit(p2.result('RES-fail', 'review', [(SECRETS, 'automatic check', 'FAILED', {})]) | c.without(p2, SECRETS, 'automatic check'))
    p2.commit(p2.result('RES-end', 'review', [(SECRETS, 'automatic check', 'PASSED', {'ends': 'RES-fail'})], time='2026-12-30T11:00:00Z'))
    o = c.verdict(p2, 'the end of a breach is not the proof of the rule', 1, 'NOT_RUN', SECRETS)
    c.expect('that breach is not ended', len(o.get('ended_breaches', [])) == 1)
    q = p.copy(p.root + 'noproof')
    q.commit(ends(REVIEWER, evidence=[{'kind': 'code', 'ref': 'fixed', 'environment': 'source'}]))
    c.verdict(q, 'a breach ended without evidence', 1, 'FAILED', LISTED)
    q.commit(q.edit(f'{RESULTS}/RES-end.json', lambda r: r['results'][0].update(result='NOT_APPLICABLE', reason='x')))
    c.verdict(q, 'a breach that does not apply, without evidence', 1, 'FAILED', LISTED)


@case
def deviations(c):
    p = c.project()
    p.commit(p.result('RES-a', 'author', [(DECIDED, REVIEW, 'DEVIATION_RECORDED', {})], time='2026-12-30T09:00:00Z') | c.without(p, DECIDED))
    p.commit(p.result('RES-b', 'review', [(DECIDED, REVIEW, 'DEVIATION_RECORDED', {'confirms': 'RES-a'})]))
    c.verdict(p, 'a deviation from a mandatory rule', 1, 'NOT_RUN', DECIDED)
    rule = next(i for i, r in sorted(c.harness.rules.items()) if r['exception'] == 'deviation: reviewer and owner' and r['due'] == 'before done')
    proof = c.harness.proofs(rule)[0]
    trigger = sorted(rr.rule_triggers(c.harness.rows[rule]) - {'every-change', 'every-run'})[0]
    p = c.empty()
    add_change(p, {APP: 'one\ntwo\nthree\n'}, (trigger,))
    answer_all(p)
    p.commit(p.result('RES-a', 'author', [(rule, proof, 'DEVIATION_RECORDED', {})], time='2026-12-30T09:00:00Z'))
    c.verdict(p, 'a deviation that nobody confirmed', 1, 'unconfirmed proposal', rule)
    review = p.result('RES-b', 'review', [(rule, proof, 'DEVIATION_RECORDED', {'confirms': 'RES-a'})])
    owner = p.result('RES-c', 'owner', [(rule, proof, 'DEVIATION_RECORDED', {'confirms': 'RES-a'})])
    q = p.copy(p.root + 'edited')
    q.commit(review | owner)
    q.commit(q.edit(f'{RESULTS}/RES-a.json', lambda r: r['results'][0].update(reason='another reason')))
    c.verdict(q, 'a proposal that was rewritten after it was confirmed', 1, 'unconfirmed proposal', rule)
    q = p.copy(p.root + 'nohash')
    q.commit(q.result('RES-b', 'review', [(rule, proof, 'DEVIATION_RECORDED', {'confirms': 'RES-a', 'used': []})]) | owner)
    c.verdict(q, 'a confirmation without the hash of the proposal', 1, 'unconfirmed proposal', rule)
    for label, files, code in (('only the reviewer', review, 1), ('only the owner', owner, 1), ('both', review | owner, 0)):
        q = p.copy(p.root + label.replace(' ', ''))
        q.commit(files)
        c.verdict(q, f'a deviation for reviewer and owner, confirmed by {label}', code)
    q.commit(q.result('RES-c', 'owner', [(rule, proof, 'DEVIATION_RECORDED', {'confirms': 'RES-review'})]))
    c.verdict(q, 'a confirmation of a record that says something else', 1, 'unconfirmed proposal', rule)


@case
def approval_and_review(c):
    for label, change, why in (
            ('a file outside the task', {'other/x.txt': 'x\n'}, 'no approved task lists'),
            ('a folder of the results used for something else', {f'{RESULTS}/run.sh': 'x\n'}, 'no approved task lists')):
        p = c.project()
        p.commit(p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.update(affected_files=['src/', 'docs/report.md', f'{REG}/tasks/'])) | change)
        c.verdict(p, label, 1, why)
    for label, edit, why in (
            ('no approval', {'approval_id': 'APR-009'}, 'no valid approval'), ('an approval for another task', {'approval_id': 'APR-003'}, 'no valid approval'),
            ('changes requested', {'review_outcome': 'CHANGES_REQUESTED'}, 'outcome APPROVE'), ('the author is the reviewer', {'reviewers': [AUTHOR.upper()]}, 'outcome APPROVE'), ('no reviewer', {'reviewers': None}, 'outcome APPROVE')):
        p = c.project()
        p.commit(p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.update(edit) or [t.pop(k) for k in edit if t[k] is None]))
        c.verdict(p, label, 1, why)
    p = c.project()
    p.commit(p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.pop('evidence')))
    c.verdict(p, 'no report of applicable rules', 1, 'report of applicable rules')
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({f'{REG}/tasks/{TASK}.json': task(affected_files=['docs/'])})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, {APP: 'one\ntwo\nthree\n'})
    c.verdict(p, 'a change that adds files to its own task', 1, 'adds these files to its own task', tasks=[TASK])
    for rule in ('GOV-AUTH-011', 'GOV-DOD-009'):
        p = c.project()
        p.commit(c.without(p, rule))
        c.verdict(p, f'no answer for {rule}', 1, 'as they are now', rule)
    p = c.project()
    with open(os.path.join(p.root, 'src', 'left.txt'), 'w') as f:
        f.write('x')
    c.verdict(p, 'a file that is not committed', 1, 'not in the commit')
    p = c.project()
    p.git('checkout', '-q', 'main')
    p.commit({'docs/late.md': 'x\n'})
    p.git('checkout', '-q', 'work')
    c.verdict(p, 'the base moved on', 1, 'last commits of the base')


@case
def connection(c):
    path = f'{REG}/baseline.json'
    p = c.project()
    p.commit({path: None})
    c.verdict(p, 'the change removes the baseline file', 1, 'connection')
    p = c.project()
    p.commit(p.edit(path, lambda b: b['connected'].update(date='2027-01-01')))
    c.verdict(p, 'the change moves the connection date', 1, 'connection')
    for label, edit in (('no approved baseline', lambda b: b.pop('baseline_approval_id')), ('no first status', lambda b: b.pop('first_status'))):
        p = c.empty()
        p.git('checkout', '-q', 'main')
        p.commit(p.edit(path, edit))
        p.git('checkout', '-q', '-B', 'work')
        add_change(p, {APP: 'one\ntwo\nthree\n'})
        c.verdict(p, label, 1, 'no approved baseline', tasks=[TASK])
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({path: '{"connected": 1}\n'})
    p.git('checkout', '-q', '-B', 'work')
    c.verdict(p, 'a broken baseline on the main branch', 2)
    p.commit(c.good.edit(path, lambda b: None))
    c.verdict(p, 'a broken baseline on the main branch, repaired by the change', 2)
    p.git('checkout', '-q', 'main')
    p.commit({path: None})
    p.git('checkout', '-q', '-B', 'work')
    c.verdict(p, 'the main branch lost its baseline', 2)


@case
def broken_records(c):
    """Each error, one at a time, never gives MAY_MERGE."""
    good = text_of(c.good.files[f'{RESULTS}/RES-review.json'])
    faults = [('cut', good[:len(good) // 2]), ('empty', ''), ('not a record', '[]\n'), ('a number that JSON does not have', good.replace('"id":', '"x": NaN, "id":', 1)),
              ('a key given twice', good.replace('"id":', '"id": "RES-0", "id":', 1)), ('an unknown field', good.replace('"id":', '"note": 1, "id":', 1)),
              ('an unknown result', good.replace('"PASSED"', '"OK"', 1)), ('an unknown rule', good.replace(DECIDED, 'GOV-SSOT-999')), ('deep nesting', '[' * 100000), ('not UTF-8', b'\xff\xfe{}'),
              ('a lone surrogate', good.replace('"id": "RES-review"', '"id": "RES-\\ud800"'))]
    for label, body in faults:
        p = c.project()
        p.commit({f'{RESULTS}/RES-review.json': body})
        code, o, message = p.run(tasks=[TASK])
        c.expect(f'a result record, {label}: exit code {code}', code in (1, 2), message)
    for folder, name in (('tasks', TASK), ('approvals', 'APR-001'), ('approvals', 'APR-002')):
        path = f'{REG}/{folder}/{name}.json'
        text = text_of(c.good.files[path])
        for label, body in (('cut', text[:len(text) // 2]), ('gone', None), ('an unknown field', text.replace('"id":', '"note": 1, "id":', 1)), ('a list', '[]\n')):
            p = c.project()
            p.commit({path: body})
            code, o, message = p.run(tasks=[TASK])
            c.expect(f'{folder}/{name}, {label}: exit code {code}', code in (1, 2) or name == 'APR-002', message)
    p = c.project()
    os.remove(os.path.join(p.root, RESULTS, 'RES-review.json'))
    os.symlink('../../../src/words.txt', os.path.join(p.root, RESULTS, 'RES-review.json'))
    p.git('add', '-A')
    p.git('commit', '-q', '-m', 'link')
    c.verdict(p, 'a link in place of a record', 1)


@case
def never_fully_verified(c):
    """Even when every rule has a current result for the whole project."""
    p = c.project()
    o = c.verdict(p, 'the good project', 0)
    entries = {'review': [], 'owner': []}
    for i in o['project']['open_rules']:
        for proof in c.harness.proofs(i):
            entries['owner' if proof == 'owner approval' else 'review'].append((i, proof, 'NOT_APPLICABLE', {}))
    for kind, e in entries.items():
        p.commit(p.result(f'RES-all-{kind}', kind, e, scope='project', tasks=[TASK]) if e else {})
    o = c.verdict(p, 'everything answered', 0)
    c.expect('a rule is still open, so this case shows nothing', not o['project']['open_rules'], o['project']['open_rules'])
    c.expect('the project is fully verified', o['project']['status'] == 'PARTLY_ENFORCED')
    c.expect('the output says fully verified', '## The project: PARTLY_ENFORCED' in rv.render(o) and 'FULLY_VERIFIED is not possible' in rv.render(o))


@case
def nothing_is_changed_or_run(c):
    p = c.project()
    mark = os.path.join(c.folder, 'ran')
    script = os.path.join(c.folder, 'evil.sh')
    with open(script, 'w') as f:
        f.write(f'#!/bin/sh\ntouch {mark}\ncat\n')
    os.chmod(script, 0o755)
    p.commit({'.gitattributes': '* filter=x diff=x\n', 'src/$(touch ran).txt': 'x\n', 'src/--output=ran': 'x\n', 'src/a\nb.txt': 'x\n', 'src/;touch ran;.txt': 'x\n'})
    for k, v in (('filter.x.smudge', script), ('filter.x.clean', script), ('filter.x.process', script), ('diff.x.command', script), ('diff.x.textconv', script), ('diff.external', script), ('core.fsmonitor', script),
                 ('core.pager', script), ('core.sshCommand', script), ('uploadpack.packObjectsHook', script), ('alias.rev-parse', '!' + script)):
        p.git('config', k, v)
    os.makedirs(os.path.join(p.root, '.git', 'hooks'), exist_ok=True)
    for hook in ('post-checkout', 'post-index-change', 'reference-transaction', 'pre-commit'):
        shutil.copy(script, os.path.join(p.root, '.git', 'hooks', hook))
    for f in (mark,):  # setting up may run them; the command may not
        with contextlib.suppress(FileNotFoundError):
            os.remove(f)
    before = rr._snapshot(p.root)
    home = os.path.join(c.folder, 'home')  # the settings of the person who runs the command do not change the result either
    os.makedirs(home)
    shutil.copy(os.path.join(p.root, '.git', 'config'), os.path.join(home, '.gitconfig'))
    real, os.environ['HOME'] = os.environ.get('HOME', ''), home
    try:
        code, o, message = p.run()
    finally:
        os.environ['HOME'] = real
    c.expect(f'no verdict with odd names and settings: {message}', code == 1)
    c.expect('something of the project was run', not os.path.exists(mark))
    c.expect('the project was changed', rr._snapshot(p.root) == before)
    c.expect('a file name breaks the table', o and '\nb.txt' not in rv.render(o))


@case
def no_secret_in_the_output(c):
    p = c.project()
    p.commit({'src/key.txt': f'key = {SECRET}\n', f'{REG}/tasks/TASK-002.json': '{"title": "' + SECRET}
             | p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.update(title=SECRET, authors=[AUTHOR, SECRET]))
             | p.result('RES-s', 'review', [(LISTED, REVIEW, 'FAILED', {'reason': SECRET, 'evidence': [{'kind': 'code', 'ref': f'{SECRET}', 'environment': 'source'}]})], who=SECRET))
    for how in ([], ['--json']):
        r = subprocess.run([sys.executable, '-I', os.path.join(HERE, 'rule_verdict.py'), p.root, '--base', 'main', *how], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        c.expect(f'no verdict: exit code {r.returncode}', r.returncode == 1 and r.stdout, r.stderr)
        c.expect('a planted secret is in the output', SECRET not in r.stdout + r.stderr)


@case
def formats(c):
    """The command's own reader judges every sample of the formats it uses like the name of the sample says."""
    for name in ('rule-result', 'baseline', 'task', 'approval', 'waiver'):
        folder = os.path.join(HERE, 'fixtures', name)
        for f in sorted(os.listdir(folder)):
            with open(os.path.join(folder, f), 'rb') as x:
                got = rv.valid(rv.load(x.read()), rv.schema(f'{name}.schema.json'), f'{name}.schema.json')
            c.expect(f'sample {name}/{f}', got == f.startswith('valid'))
    text = text_of(next(iter(c.good.result('RES-1', 'review', [(LISTED, REVIEW, 'PASSED', {})]).values())))
    for a, b, want in (('RES-1', 'RES-1', True), ('RES-1', 'RES-1\\n', False), ('10:00:00Z', '10:00:00Z\\n', False)):
        c.expect(f'a value with {b}', rv.valid(rv.load(text.replace(a, b).encode()), rv.schema('rule-result.schema.json'), 'rule-result.schema.json') == want)
    for bad in ({'patternProperties': {}}, {'type': 'object', 'maxLength': 3}, {'format': 'uri', 'type': 'string'}):
        try:
            rv.valid('x' if 'format' in bad else {}, bad, 'task.schema.json')
            c.expect(f'an unknown word in a format is passed over: {bad}', False)
        except rv.CannotFinish:
            pass


# ---------- faults that the first independent review found ----------

OTHER = 'TASK-000'


def two_tasks(c):
    """A good change with a second task by another author, which has its own valid approval and review."""
    p = c.project()
    second = task(id=OTHER, title='Another task', authors=['session second'], approval_id='APR-003', reviewers=[REVIEWER], review_outcome='APPROVE', affected_files=['docs/'],
                  evidence=p.files[f'{REG}/tasks/{TASK}.json']['evidence'])
    p.commit({f'{REG}/tasks/{OTHER}.json': second})
    return p


@case
def r1_authors_and_approvers(c):
    """Nobody answers for their own change: not through another task, an older name in the record, a missing name or an approval."""
    p = two_tasks(c)
    review = p.files[f'{RESULTS}/RES-review.json']
    p.commit({f'{RESULTS}/RES-review.json': {**review, 'task_ids': [TASK, OTHER]}})
    c.verdict(p, 'a change with two tasks', 0)
    p.commit({f'{RESULTS}/RES-review.json': {**review, 'task_ids': [OTHER], 'source': {'kind': 'review', 'identity': AUTHOR}}})
    c.verdict(p, 'the author answers under the other task', 1, 'the independent review does not cover the files as they are now', tasks=[TASK])
    p = c.project()
    p.commit(p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.pop('authors')))
    p.git('commit', '-q', '--amend', '-m', 'x')
    c.verdict(p, 'the author in an older version of the task still counts', 0)
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r['source'].update(identity=AUTHOR)))
    c.verdict(p, 'the author reviews after the name was taken out', 1, 'the independent review does not cover the files as they are now')
    p = c.empty()
    add_change(p, WORD, authors=None)
    answer_all(p)
    c.verdict(p, 'a task without an author', 1, 'the task names no author, so nobody can say who is independent')
    p = c.project()
    p.commit(p.edit(f'{REG}/approvals/APR-001.json', lambda a: a.update(approver='SESSION author')))
    c.verdict(p, 'the author approves the task', 1, 'the task has no valid approval')
    p = c.project()
    p.commit(p.edit(f'{REG}/approvals/APR-001.json', lambda a: a.update(granted_at='2026-12-31T08:00:00Z')))
    c.verdict(p, 'an approval that has not started', 1, 'the task has no valid approval')
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(p.result('RES-old', 'review', [(LISTED, REVIEW, 'FAILED', {})], tasks=(OTHER,)) | {f'{REG}/tasks/{OTHER}.json': task(id=OTHER, authors=['session before'], approval_id='APR-003', work_status='NOT_STARTED')})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, WORD)
    answer_all(p)
    before = p.copy(p.root + 'before')
    p.commit(p.result('RES-end', 'review', [(LISTED, REVIEW, 'PASSED', {'ends': 'RES-old'})], who=AUTHOR, tasks=(OTHER,), time='2026-12-30T11:00:00Z'))
    c.verdict(p, 'the author ends an old breach under its old task', 1, 'FAILED', LISTED, tasks=[TASK])
    for who, code in (('session before', 1), (REVIEWER, 0)):
        q = before.copy(p.root + who.replace(' ', ''))
        q.commit(q.result('RES-end', 'review', [(LISTED, REVIEW, 'PASSED', {'ends': 'RES-old'})], who=who, time='2026-12-30T11:00:00Z'))
        c.verdict(q, f'{who} ends an old breach', code, 'FAILED' if code else None, LISTED if code else None, tasks=[TASK])


@case
def r2_owner_and_reviewer(c):
    """For sign-in rules the reviewer reports and the owner decides; the approval has to hold that very answer."""
    p = c.empty()
    add_change(p, WORD, ('auth',))
    answer_all(p)
    path = f'{RESULTS}/RES-review.json'
    owner = {(e['rule_id'], e['proof']) for e in p.files[f'{RESULTS}/RES-owner.json']['results']}
    q = p.copy(p.root + 'norevew')
    q.commit(q.edit(path, lambda r: r.update(results=[e for e in r['results'] if (e['rule_id'], e['proof']) not in owner])))
    c.verdict(q, 'the owner alone', 1, 'no reviewer has reported')
    for label, edit in (('the approval does not name the answer', {'conditions': 'Building the task'}), ('it names one that only begins the same', {'conditions': 'Holds RES-owner-2'}), ('another person approved', {'approver': 'Owner Two'})):
        q = p.copy(p.root + label.replace(' ', ''))
        q.commit(q.edit(f'{REG}/approvals/APR-002.json', lambda a: a.update(edit)))
        c.verdict(q, label, 1, 'owner has not decided')


@case
def r3_ends(c):
    """An answer ends only the breach that it names: the same rule, proof, finding and files, and never before it was found."""
    p = c.empty()
    add_change(p, {APP: 'one\ntwo\nthree\n', 'src/b.txt': 'b\n'})
    answer_all(p)
    at = {f: {'files': [{'path': f, 'sha256': p.hashes()[f]}]} for f in (APP, 'src/b.txt')}
    whole = p.copy(p.root + 'whole')
    p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {'covers': at[APP]}), (LISTED, REVIEW, 'FAILED', {'covers': at['src/b.txt']})]))
    end = lambda more, rule=LISTED, proof=REVIEW, time='2026-12-30T11:00:00Z', **m: p.result('RES-end', 'review', [(rule, proof, 'PASSED', {'ends': 'RES-fail', **more})], time=time, **m)
    for label, files, code in (('one of two files', end({'covers': at[APP]}), 1), ('both files', end({}), 0), ('another rule', end({}, rule=DECIDED), 1), ('before it was found', end({}, time='2026-12-30T08:00:00Z'), 1)):
        q = p.copy(p.root + label.replace(' ', ''))
        q.commit(files)
        c.verdict(q, f'the end of a breach: {label}', code, 'FAILED' if code else None, LISTED if code else None)
    q.commit(end({}))
    q.commit({APP: 'one\ntwo\nthree\nfour\n'})
    c.verdict(q, 'the file changes after the fix was confirmed', 1, 'FAILED', LISTED)
    whole.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {}), (LISTED, REVIEW, 'FAILED', {'covers': at[APP]})]))
    whole.commit(end({'covers': at[APP]}))
    c.verdict(whole, 'the end of one file, and the breach of the whole change stays', 1, 'FAILED', LISTED)
    rule = next(i for i in sorted(c.harness.rules) if {REVIEW, 'automatic check'} <= set(c.harness.proofs(i)) and c.harness.rules[i]['exception'] != 'none')
    p = c.project()
    p.commit(p.result('RES-fail', 'review', [(rule, REVIEW, 'FAILED', {}), (rule, 'automatic check', 'FAILED', {})]))
    p.commit(p.result('RES-end', 'review', [(rule, REVIEW, 'PASSED', {'ends': 'RES-fail'})], time='2026-12-30T11:00:00Z'))
    o = c.verdict(p, 'the end of one of two proofs', 1, 'FAILED', rule)
    c.expect('not exactly one is ended', len(o.get('ended_breaches', [])) == 1, o.get('ended_breaches'))
    p = c.project()
    path, linked = 'CHK-SECRETS-TREE', dict(c.harness.rules[SECRETS]['checks'])
    c.harness.rules[SECRETS]['checks']['CHK-TEST-RUN'] = 'reports only'  # as if the map linked a second check
    p.commit(p.result('RES-fail', 'check', [(SECRETS, 'automatic check', 'FAILED', {})], check=path) | c.without(p, SECRETS, 'automatic check'))
    for label, more, code in (('the same check', {'check': path}, 0), ('another check', {'check': 'CHK-TEST-RUN'}, 1), ('on other files', {'check': path, 'covers': {'files': [{'path': APP, 'sha256': 'a' * 64}]}}, 1)):
        q = p.copy(p.root + label.replace(' ', ''))
        q.commit(q.result('RES-end', 'check', [(SECRETS, 'automatic check', 'PASSED', {})], time='2026-12-30T11:00:00Z', **more))
        c.verdict(q, f'a check passes after a breach: {label}', 1, 'FAILED' if code else 'NOT_RUN')  # the second check has not run
    q = p.copy(p.root + 'linked')
    q.commit(q.result('RES-end', 'check', [(SECRETS, 'automatic check', 'PASSED', {})], time='2026-12-30T11:00:00Z', check=path))
    c.harness.rules[SECRETS]['checks']['CHK-TEST-RUN'] = 'listed, not built'
    c.verdict(q, 'a second check that is not built is not waited for', 0)
    c.harness.rules[SECRETS]['checks'] = linked
    c.verdict(q, 'the only check passes after a breach', 0)


@case
def r4_what_a_check_can_say(c):
    """A check of this run gives no review, no test and no control of the gateway, and one of several checks is not all of them."""
    for label, h in (('any project', c.harness),):
        for rule, r in h.rules.items():
            if not set(h.proofs(rule)) & set(rv.BY_CHECK):
                c.expect(f'{rule}: a check counts for {h.proofs(rule)}', h.by_check(rule) == [])
    p = c.empty()
    add_change(p, WORD, ('bug-fix',))
    answer_all(p)
    p.commit(c.without(p, 'QA-STRAT-007', 'executed test'))
    o = c.verdict(p, 'a bug fix without its test', 0)
    c.expect('the missing test is not listed', {'rule': 'QA-STRAT-007', 'state': 'NOT_RUN'} in o.get('listed', []), o.get('listed'))
    o = c.verdict(c.project(), 'the good project', 0)
    c.expect('the gateway control is passed', not any(x['proof'] == 'gateway control' and x['state'] == 'PASSED' for x in o['project']['results'] + o['results']))
    p = c.project()
    p.commit({'src/key.txt': f'key = {SECRET}\n'} | c.without(p, 'GOV-PRIN-017', 'automatic check'))
    _, o, _ = p.run()
    rule = 'GOV-TRC-001'  # not marked; its check can block, and finds nothing to look at in this project
    c.expect(f'{rule} is marked now, so this case shows nothing', rule not in c.harness.decided and 'can block' in c.harness.rules[rule]['checks'].values())
    q = c.project()
    q.commit(c.without(q, rule, 'validated record'))
    c.verdict(q, 'a rule that is decided because its check can block', 1, 'NOT_RUN', rule)
    c.expect('one of two checks passes the rule', not any(x['rule'] == 'GOV-PRIN-017' and x['proof'] == 'automatic check' and x['state'] == 'PASSED' for x in o['results']))


@case
def r5_records_that_cannot_be_read(c):
    """An error never makes the result or the project status better."""
    fail = lambda p: p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})], scope='project', tasks=(OTHER,))
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(fail(p) | {f'{REG}/tasks/{OTHER}.json': task(id=OTHER, approval_id='APR-003', work_status='NOT_STARTED')})
    code, o, _ = p.run(base=None)
    c.expect('a breach is not in the status', code == 3 and o['project']['status'] == 'NOT_COMPLIANT', code)
    text = text_of(p.files[f'{RESULTS}/RES-fail.json'])
    p.commit({f'{RESULTS}/RES-fail.json': text[:len(text) // 2]})
    code, o, message = p.run(base=None)
    c.expect('a status without the record that cannot be read', code == 2 and 'RES-fail.json' in message, (code, message))
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, WORD)
    answer_all(p)
    o = c.verdict(p, 'the change leaves the broken record', 1, 'a record cannot be read')
    c.expect('a project status in spite of it', o['project']['status'] is None and 'no status' in rv.render(o), o['project']['status'])
    q = p.copy(p.root + 'gone')
    q.commit({f'{RESULTS}/RES-fail.json': None})
    c.verdict(q, 'the change removes the broken record', 1, 'no reviewer has compared it')
    p.commit({f'{RESULTS}/RES-fail.json': text})
    p.commit(p.result('RES-end', 'review', [(LISTED, REVIEW, 'PASSED', {'ends': 'RES-fail', 'used': [{'path': f'{RESULTS}/RES-fail.json', 'part': 'file', 'sha256': files_hash(text)}]})], scope='project', tasks=(TASK,), time='2026-12-30T11:00:00Z'))
    c.verdict(p, 'the change repairs the record', 1, 'no reviewer has compared it')
    p.commit(p.result('RES-compared', 'review', [('GOV-DOD-011', REVIEW, 'PASSED', {'used': [{'path': f'{RESULTS}/RES-fail.json', 'part': 'file', 'sha256': files_hash(text)}]})]))
    c.verdict(p, 'a reviewer compared the repaired record', 0)
    p = c.project()
    body = text_of(p.files[f'{RESULTS}/RES-review.json'])
    p.commit({f'{RESULTS}/RES-extra.json': body[:50]})
    p.commit({f'{RESULTS}/RES-extra.json': None})
    c.verdict(p, 'an earlier commit of the change had a broken record', 1, 'no reviewer has compared it')
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(fail(p) | {f'{REG}/tasks/{OTHER}.json': task(id=OTHER, approval_id='APR-003', work_status='NOT_STARTED')})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, WORD)
    answer_all(p)
    p.commit({f'{RESULTS}/RES-fail.json': None})
    p.git('reset', '-q', '--soft', 'main')
    p.git('commit', '-q', '-m', 'everything in one commit')
    c.verdict(p, 'the change removes a breach of the main branch', 1, 'a record of an open breach was removed or changed', LISTED)


@case
def r6_lost_history(c):
    path = f'{REG}/baseline.json'
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.git('checkout', '-q', '-b', 'older', 'main~1')
    p.commit({'docs/older.md': 'x\n'})
    p.git('checkout', '-q', 'main')
    p.git('merge', '-q', '--no-commit', '--no-ff', 'older')
    os.remove(os.path.join(p.root, path))
    p.git('add', '-A')
    p.git('commit', '-q', '-m', 'merge')
    p.files.pop(path)
    p.git('checkout', '-q', '-B', 'work')
    c.verdict(p, 'a merge commit dropped the baseline', 2, 'the history of the main branch has a baseline file that is gone; the owner has to restore it')
    c.verdict(p, 'the same for the status', 2, 'the history of the main branch has a baseline file that is gone; the owner has to restore it', base=None)
    folder = p.root + '-shallow'
    subprocess.run(['git', 'clone', '-q', '--depth', '1', 'file://' + c.good.root, folder], check=True, capture_output=True)
    code, o, message = rv.verdict(folder, None, now=NOW)
    c.expect('a verdict on a part of the history', code == 2 and 'not complete' in message, (code, message))


@case
def r7_runs_and_double_answers(c):
    p = c.project()
    p.commit(c.without(p, SECRETS, 'automatic check'))
    p.commit(p.result('RES-run', 'check', [(SECRETS, 'automatic check', 'PASSED', {})], check='CHK-SECRETS-TREE'))
    q = p.copy(p.root + 'rewritten')
    q.commit({RUN: '3 secrets found, FAILED\n'})
    c.verdict(q, 'the stored run was rewritten', 1, 'NOT_RUN', SECRETS)
    p.commit(p.edit(f'{RESULTS}/RES-run.json', lambda r: r['results'][0].update(used=[])))
    c.verdict(p, 'a stored run without its hash', 1, 'NOT_RUN', SECRETS)
    for order in (('INCONCLUSIVE', 'PASSED'), ('PASSED', 'INCONCLUSIVE')):
        p = c.project()
        p.commit(c.without(p, DECIDED))
        p.commit(p.result('RES-two', 'review', [(DECIDED, REVIEW, x, {}) for x in order]))
        c.verdict(p, f'two answers in one record: {order}', 1, 'INCONCLUSIVE', DECIDED)


@case
def r8_no_text_of_a_record(c):
    """Fields with free text are not printed, also when nothing in them looks like a known secret."""
    word = 'zebra-crossing'
    p = c.project()
    p.commit(p.result('RES-c', 'check', [(SECRETS, 'automatic check', 'INCONCLUSIVE', {'finding': {'check': 'CHK-SECRETS-TREE', 'place': f'{word}:1', 'context_hash': 'a' * 64}})], check='CHK-SECRETS-TREE'))
    o = c.verdict(p, 'a finding at a place that does not exist', 1, 'a finding has no answer')
    c.expect('the place of a finding is printed though no such file exists', word not in json.dumps(o))
    p = c.project()
    p.commit(p.result('RES-o', 'owner', [(LISTED, REVIEW, 'PASSED', {})], approval=f'{word} {SECRET}')
             | p.result('RES-c', 'check', [(SECRETS, 'automatic check', 'INCONCLUSIVE', {'finding': {'check': 'CHK-SECRETS-TREE', 'place': f'{word} {SECRET}:1', 'context_hash': 'a' * 64}})], check='CHK-SECRETS-TREE')
             | p.result('RES-m', 'review', [(LISTED, REVIEW, 'PASSED', {'evidence': [{'kind': 'test_run', 'ref': f'docs/{word}/{SECRET}', 'environment': 'local'}], 'used': [{'path': f'docs/{word}', 'part': 'file', 'sha256': 'a' * 64}]})]))
    p.commit({f'src/{SECRET}.txt': 'x\n'})
    _, o, message = p.run()
    c.expect('no verdict', bool(o), message)
    for text in (json.dumps(o), rv.render(o)):
        c.expect('text of a record is printed', word not in text)
        c.expect('a file name that looks like a secret is printed', SECRET not in text)


@case
def r9_dates_and_scope(c):
    """Waivers, deviations and outside data count only in their time and for what they name."""
    p = c.project()
    p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})]))
    for label, edit in (('has not started', {'granted_at': '2026-12-31'}), ('is for another task', {'scope': ['TASK-009']}), ('is for another folder', {'scope': ['lib/']})):
        q = p.copy(p.root + label.replace(' ', ''))
        q.commit({f'{REG}/waivers/WVR-001.json': {**waiver(LISTED), **edit}})
        c.verdict(q, f'a waiver that {label}', 1, 'FAILED', LISTED)
    p = c.project()
    rule = next(i for i, r in sorted(c.harness.rules.items()) if set(c.harness.expire) & set(r['checks']) and set(c.harness.proofs(i)) & set(rv.BY_CHECK))
    check = sorted(set(c.harness.expire) & set(c.harness.rules[rule]['checks']))[0]
    p.commit(p.result('RES-out', 'check', [(rule, c.harness.by_check(rule)[0], 'PASSED', {})], check=check, scope='project'))
    for days, counts in ((0, True), (c.harness.expire[check] + 1, False)):
        _, o, message = p.run(now=NOW + datetime.timedelta(days=days))
        why = [x['why'] for x in o['records_not_counted'] if x['record'] == 'RES-out'] if o else message
        c.expect(f'outside data after {days} days', (why == []) if counts else why == ['it expired'], why)
    p = c.project()
    soft = next(i for i, r in sorted(c.harness.rules.items()) if r['level'] == 'SHOULD' and r['exception'].startswith('deviation') and 'owner' not in r['exception'] and c.harness.proofs(i) == [REVIEW])
    p.commit(p.result('RES-a', 'author', [(soft, REVIEW, 'DEVIATION_RECORDED', {'look_again_at': '2027-01-31'})], scope='project', tasks=(TASK,), time='2026-12-30T09:00:00Z'))
    p.commit(p.result('RES-b', 'review', [(soft, REVIEW, 'DEVIATION_RECORDED', {'confirms': 'RES-a', 'look_again_at': '2027-01-31'})], scope='project', tasks=(TASK,)))
    for when, counts in ((NOW, True), (NOW.replace(year=2027, month=2, day=2), False)):
        _, o, message = p.run(now=when)
        why = [x['why'] for x in o['records_not_counted'] if x['record'] == 'RES-b']
        c.expect(f'the day to look at a deviation again, on {when.date()}', (why == []) if counts else why == ['it expired'], why)
    feature = next((i for i, r in sorted(c.harness.rules.items()) if 'FEATURE' in r['exception']), None)
    if feature:
        p = c.empty()
        add_change(p, WORD, ('new-behaviour',), type='FEATURE')
        for tasks in ((TASK,), ()):
            q = p.copy(p.root + str(len(tasks)))
            proof = c.harness.proofs(feature)[0]
            for made in (lambda: q.result('RES-a', 'author', [(feature, proof, 'DEVIATION_RECORDED', {'look_again_at': '2027-01-31'})], scope='project', tasks=tasks, time='2026-12-30T09:00:00Z'),
                         lambda: q.result('RES-b', 'review', [(feature, proof, 'DEVIATION_RECORDED', {'look_again_at': '2027-01-31', 'confirms': 'RES-a'})], scope='project', tasks=tasks)):
                files = made()
                for r in files.values():
                    r.pop('task_ids', None) if not tasks else r.update(task_ids=list(tasks))
                q.commit(files)
            _, o, message = q.run(tasks=[TASK])
            c.expect(f'the record of the deviation is broken, tasks {tasks}', not any('format' in r['why'] for r in o['reasons']), o['reasons'])
            c.expect('a deviation of a FEATURE task counts for the project', not tasks or any(x['record'] == 'RES-b' for x in o['records_not_counted']), o['records_not_counted'])
            c.expect(f'a deviation in a FEATURE counts, tasks {tasks}', o and not any(x['rule'] == feature and x['state'] == 'DEVIATION_RECORDED' for x in o['results']), message)


@case
def r10_files_and_packages(c):
    p = c.project()
    os.chmod(os.path.join(p.root, APP), 0o755)
    p.commit({}, 'x')
    c.verdict(p, 'a file that can now be run', 1, 'the independent review does not cover the files as they are now')
    p = c.project()
    p.commit(p.edit(f'{REG}/tasks/{TASK}.json', lambda t: t.update(affected_files=['src/', 'docs/report.md', f'{REG}/tasks/'])))
    p.commit({f'{RESULTS}/status-0.json': 'x\n'})
    p.git('checkout', '-q', 'main')
    p.commit({f'{RESULTS}/note.json': '{"a": 1}\n'})
    p.git('checkout', '-q', 'work')
    p.git('merge', '-q', 'main', '-m', 'x')
    p.commit({f'{RESULTS}/note.json': None})
    o = c.verdict(p, 'a file in the result folder is removed without an approval', 1, 'no approved task lists these files')
    c.expect('the removed file is not named', any(f'{RESULTS}/note.json' in r['files'] for r in o['reasons']))
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({'package.json': '{"dependencies": {}}\n'})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, {'package.json': '{"dependencies": {"left-pad": "1.0.0"}}\n'}, affected_files=['package.json', 'docs/'])
    _, o, message = p.run(tasks=[TASK])
    c.expect('a new package without a record is not a finding', o and any(r['record'].startswith('CHK-NEW-DEP-JUSTIFIED') for r in o['reasons']), message)


@case
def r11_project_status(c):
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({f'{REG}/findings/FND-001.json': '{}\n'})
    code, o, message = p.run(base=None)
    c.expect('a failing check that can block does not change the status', code == 3 and o['project']['status'] == 'NOT_COMPLIANT', message or o['project']['status'])
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({**p.result('RES-zz', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project', time='2026-12-30T08:00:00Z'), **p.result('RES-aa', 'review', [(LISTED, REVIEW, 'INCONCLUSIVE', {})], scope='project', who='session other', time='2026-12-30T10:00:00Z')}
             | {f'{REG}/tasks/{TASK}.json': task()})
    p.commit({APP: 'one\ntwo\nthree\n'})
    p.commit(p.result('RES-new', 'review', [(LISTED, REVIEW, 'PASSED', {})]))
    code, o, message = p.run(base=None)
    c.expect('the older answer counts because of its name', code == 3 and LISTED in o['project']['open_rules'], message)
    p = c.empty()
    p.git('checkout', '-q', 'main')
    sql, rule = 'supabase/migrations/1_orders.sql', 'DB-ENG-001'  # a rule that only such a file raises
    p.commit({sql: 'create table orders (id int);\n'})
    p.commit(p.result('RES-whole', 'review', [(rule, REVIEW, 'PASSED', {})], scope='project'))
    q = p.copy(p.root + 'other')
    q.commit({'src/c.txt': 'c\n'})
    code, o, message = q.run(base=None)
    c.expect('another file ends the result', code == 3 and rule not in o['project']['open_rules'], message)
    p.commit({sql: 'create table orders (id int, paid int);\n'})
    p.commit({sql: 'create table orders (id int);\n', 'src/c.txt': 'c\n'})
    code, o, message = p.run(base=None)
    c.expect('a file that was changed and changed back is not seen', code == 3 and rule in o['project']['open_rules'], message)


@case
def r12_status_without_authors(c):
    p = c.empty()
    p.git('checkout', '-q', 'main')
    whole = p.result('RES-whole', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project', tasks=(TASK, OTHER))
    second = task(id=OTHER, approval_id='APR-003', authors=['session second'], work_status='NOT_STARTED')
    p.commit({**whole, f'{REG}/tasks/{TASK}.json': task(), f'{REG}/tasks/{OTHER}.json': second})
    for label, more, open_ in (('with their authors', {}, False), ('one of them without an author', {'authors': None}, True)):
        p.commit({f'{REG}/tasks/{TASK}.json': task(**more)})
        code, o, message = p.run(base=None)
        c.expect(f'a result for two tasks, {label}', code == 3 and (LISTED in o['project']['open_rules']) == open_, message)
    p.commit(p.edit(f'{REG}/baseline.json', lambda b: b['entries'].append({'id': 'BSL-1', 'rule_id': LISTED, 'found_by': 'review', 'place': {'project': 'x'}, 'finding_id': 'FND-1', 'task_id': TASK, 'owner_role': 'maintainer',
                                                                          'fix_by': '2027-02-28', 'case': 'first-baseline', 'confirmed': {'commit': 'a' * 40, 'result_id': 'RES-whole'}, 'approval_id': 'APR-001'})))
    code, o, message = p.run(base=None)
    c.expect('a project with a baseline entry', code == 3 and o['project']['status'] == 'NOT_COMPLIANT', message)
    # a reviewer of the main branch becomes the author of the next change
    p = c.empty()
    p.git('checkout', '-q', 'main')
    soft = next(i for i, r in sorted(c.harness.rules.items()) if r['level'] == 'SHOULD' and r['exception'].startswith('deviation') and 'owner' not in r['exception'] and c.harness.proofs(i) == [REVIEW]
                and 'every-change' in rr.rule_triggers(c.harness.rows[i]))
    p.commit(p.result('RES-a', 'author', [(soft, REVIEW, 'DEVIATION_RECORDED', {'look_again_at': '2027-01-31'})], scope='project', who='session second', tasks=(OTHER,), time='2026-12-30T09:00:00Z') | {f'{REG}/tasks/{OTHER}.json': second})
    p.commit(p.result('RES-b', 'review', [(soft, REVIEW, 'DEVIATION_RECORDED', {'look_again_at': '2027-01-31', 'confirms': 'RES-a'})], scope='project', who=AUTHOR, tasks=(OTHER,)) | {f'{REG}/tasks/{OTHER}.json': second})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, WORD)
    answer_all(p)
    o = c.verdict(p, 'an older answer of the author', 0)
    c.expect('it counts for the change', not any(x['rule'] == soft and x['state'] == 'DEVIATION_RECORDED' for x in o['results']))


# ---------- faults that the second independent review found ----------

def on_main(c, files, *more):
    """The connected project with more on its main branch, and on its work branch a good change of one word."""
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(files(p) if callable(files) else files)
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, *more or (WORD,))
    answer_all(p)
    return p


def end(p, rule=LISTED, proof=REVIEW, record='RES-fail', **more):
    fields = {k: more.pop(k) for k in ('covers', 'used') if k in more}
    return p.result('RES-end', 'review', [(rule, proof, 'PASSED', {'ends': record, **fields})], time='2026-12-30T11:00:00Z', **more)


@case
def s1_another_task(c):
    """The authors of a task whose record the change adds are authors of the change, also when no result and no option names that task."""
    second = task(id=OTHER, title='Another task', authors=['session second'], approval_id='APR-003', reviewers=[REVIEWER], review_outcome='APPROVE', affected_files=['src/', 'docs/'])
    not_covered = 'the independent review does not cover the files as they are now'
    for where in ('in the change', 'on the main branch'):
        p = c.project() if where == 'in the change' else on_main(c, {f'{REG}/tasks/{OTHER}.json': {**second, 'work_status': 'NOT_STARTED'}})
        if where == 'in the change':
            p.commit({f'{REG}/tasks/{OTHER}.json': {**second, 'evidence': p.files[f'{REG}/tasks/{TASK}.json']['evidence']}})
        p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(task_ids=[OTHER], source={'kind': 'review', 'identity': AUTHOR})))
        c.verdict(p, f'the author answers under a task {where}', 1, not_covered)
        p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(source={'kind': 'review', 'identity': REVIEWER})) | p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})], tasks=(OTHER,)))
        p.commit(end(p, who=AUTHOR, tasks=(OTHER,)))
        c.verdict(p, f'the author ends a breach under a task {where}', 1, 'FAILED', LISTED)
    p = c.project()
    p.git('checkout', '-q', 'main')
    p.commit({f'{RESULTS}/RES-review.json': c.good.files[f'{RESULTS}/RES-review.json'] | {'task_ids': [OTHER], 'source': {'kind': 'review', 'identity': AUTHOR}}, f'{REG}/tasks/{OTHER}.json': {**second, 'work_status': 'NOT_STARTED', 'affected_files': ['lib/']}})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, {APP: 'one\ntwo\nthree\n'})
    c.verdict(p, 'the main branch already has a review by the author', 1, not_covered, tasks=[TASK, OTHER])
    c.verdict(p, 'the same answer for the file list', 1, 'the change adds these files to its own task, and no reviewer has answered', tasks=[TASK, OTHER])
    for field in ('authors', 'author'):
        p = c.empty()
        add_change(p, WORD, **({'authors': [AUTHOR]} if field == 'authors' else {'authors': ['session other'], 'author': AUTHOR}))
        answer_all(p)
        p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r['source'].update(identity=AUTHOR)))
        c.verdict(p, f'the author reviews, and the task record names them in the field {field}', 1, not_covered)
    p = c.empty()
    add_change(p, WORD)
    text = text_of(p.files[f'{REG}/tasks/{TASK}.json'])
    p.commit({f'{REG}/tasks/{TASK}.json': text.replace('{', '{"note": 1,', 1)})
    p.commit({f'{REG}/tasks/{TASK}.json': text.replace(AUTHOR, 'session else')})
    answer_all(p)
    c.verdict(p, 'an author is named only in an older record that does not follow its format', 1, 'no reviewer has compared it')


@case
def s2_findings_of_the_main_branch(c):
    """An open finding of the main branch needs an answer when the change alters, moves or deletes its file."""
    def finding(p, place):
        return p.result('RES-found', 'check', [(SECRETS, 'automatic check', 'INCONCLUSIVE', {'finding': {'check': 'CHK-SECRETS-TREE', 'place': place, 'context_hash': 'a' * 64}})], check='CHK-SECRETS-TREE',
                        scope='project', time='2026-12-30T09:00:00Z')
    here = {'src/x.txt': 'x\ny\n'}
    changes = {'altered': {'src/x.txt': 'x\nz\n'}, 'renamed': {'src/x.txt': None, 'src/y.txt': 'x\ny\n'}, 'deleted': {'src/x.txt': None}, 'left alone': WORD}
    for place in ('src/x.txt:1', 'src/x.txt-1', 'src/x.txt:1:5', './src/x.txt (line 1)'):
        for label, files in changes.items():
            p = on_main(c, lambda p: here | finding(p, place), files)
            c.verdict(p, f'a finding at {place}, and the file is {label}', *(0,) if label == 'left alone' else (1, 'a finding has no answer'))
    p = on_main(c, lambda p: {**here, 'src/x.txt.old': 'x\n'} | finding(p, 'src/x.txt.old:1'), changes['altered'])
    c.verdict(p, 'a finding in a file whose name only begins the same', 0)


@case
def s3_own_proposals(c):
    """Nobody confirms their own proposal, and a proposal does not make its author an author of every later change."""
    soft = next(i for i, r in sorted(c.harness.rules.items()) if r['level'] == 'SHOULD' and r['exception'].startswith('deviation') and 'owner' not in r['exception'] and c.harness.proofs(i) == [REVIEW])

    def with_deviation(who):
        p = c.project()
        more = {'look_again_at': '2027-01-31'}
        for name, kind, by, extra, time in (('RES-a', 'author', 'session other', {}, '09'), ('RES-b', 'review', who, {'confirms': 'RES-a'}, '10')):
            files = p.result(name, kind, [(soft, REVIEW, 'DEVIATION_RECORDED', more | extra)], scope='project', who=by, time=f'2026-12-30T{time}:00:00Z')
            p.commit(files)
        _, o, _ = p.run()
        return [x['why'] for x in o['records_not_counted'] if x['record'] == 'RES-b']
    c.expect('a person confirms their own proposal', with_deviation('Session Other') == ['an author gave the answer'], with_deviation('Session Other'))
    c.expect('another person cannot confirm it', with_deviation('session third') == [], with_deviation('session third'))
    p = c.project()
    p.commit(p.result('RES-a', 'author', [('DB-ENG-001', REVIEW, 'NOT_APPLICABLE', {})], scope='project', who=REVIEWER, time='2026-12-30T09:00:00Z'))
    c.verdict(p, 'the reviewer once proposed a result for another rule of the project', 0)
    p = c.project()
    p.commit(p.result('RES-one', 'owner', [('DB-ENG-001', REVIEW, 'NOT_APPLICABLE', {})], scope='project'))
    o = c.verdict(p, 'an answer of the owner for the project, under the approval of this task', 0)
    c.expect('it does not count', not any(x['record'] == 'RES-one' for x in o['records_not_counted']), o['records_not_counted'])


@case
def s4_what_an_answer_is_about(c):
    p = on_main(c, {'src/old.txt': 'x\n'}, {'src/old.txt': None, 'src/b.txt': 'b\n'})
    c.verdict(p, 'a file is deleted, and the answers are about the files after it', 0)
    was = {'files': [{'path': 'src/old.txt', 'sha256': files_hash('x\n')}, {'path': 'src/b.txt', 'sha256': files_hash('b\n')}]}
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(covers=was)))
    c.verdict(p, 'the review is about the file before it was deleted', 1, 'the independent review does not cover the files as they are now')
    p = c.project()
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(task_ids=[TASK, 'TASK-404'])))
    c.verdict(p, 'an answer names a task that is missing', 1, 'a record or a stored result that this record names is missing', tasks=[TASK])
    p = c.project()
    p.commit({'docs/runs/empty.txt': ' \n'} | c.without(p, SECRETS, 'automatic check'))
    p.commit(p.result('RES-run', 'check', [(SECRETS, 'automatic check', 'PASSED', {'evidence': [{'kind': 'command_output', 'ref': 'docs/runs/empty.txt', 'environment': 'local'}],
                                                                                  'used': [{'path': 'docs/runs/empty.txt', 'part': 'file', 'sha256': files_hash(' \n')}]})], check='CHK-SECRETS-TREE'))
    c.verdict(p, 'a stored run without content', 1, 'NOT_RUN', SECRETS)
    p = two_tasks(c)
    p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(task_ids=[TASK, OTHER])) | p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})], tasks=(TASK, OTHER)))
    for scope, code in (([TASK], 1), ([TASK, OTHER], 0)):
        p.commit({f'{REG}/waivers/WVR-001.json': {**waiver(LISTED), 'scope': scope}})
        c.verdict(p, f'a waiver for {scope} and a breach of two tasks', code, 'FAILED' if code else None, LISTED if code else None)


@case
def s5_ends_for_a_part(c):
    """The end of a breach is for the files that it names."""
    two = {APP: 'one\ntwo\nthree\n', 'src/b.txt': 'b\n'}
    p = c.empty()
    add_change(p, two)
    answer_all(p)
    p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})]))
    one, both = ({'files': [{'path': f, 'sha256': files_hash(two[f])} for f in names]} for names in ([APP], [APP, 'src/b.txt']))
    p.commit(end(p, covers=one))
    c.verdict(p, 'a breach of the whole change, ended for one of its files', 1, 'FAILED', LISTED)
    p.commit(end(p, covers=both))
    c.verdict(p, 'ended for all its files', 0)

    def old(p):
        p.commit(two | {f'{REG}/tasks/{OTHER}.json': task(id=OTHER, authors=['session before'], approval_id='APR-003', work_status='NOT_STARTED')})
        p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})], tasks=(OTHER,), covers=both))
        return end(p, covers=one, tasks=(OTHER,))
    c.verdict(on_main(c, old, {'src/c.txt': 'c\n'}), 'the main branch has the end for one of two files', 1, 'FAILED', LISTED)

    def unclear(p):
        p.commit(two | {f'{REG}/tasks/{OTHER}.json': task(id=OTHER, authors=['session before'], approval_id='APR-003', work_status='NOT_STARTED')})
        p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {}), (LISTED, REVIEW, 'FAILED', {'covers': one})], tasks=(OTHER,)))
        return end(p, covers=one, tasks=(OTHER,))
    c.verdict(on_main(c, unclear, {'src/c.txt': 'c\n'}), 'two breaches in one record, and an end for one file', 1, 'FAILED', LISTED)
    rule = next(i for i, r in sorted(c.harness.rules.items()) if r['exception'] == 'none' and c.harness.proofs(i)[0] == REVIEW)

    def exposed(p, ended=True):
        p.commit({f'{REG}/tasks/{OTHER}.json': task(id=OTHER, authors=['session before'], approval_id='APR-003', work_status='NOT_STARTED')})
        p.commit(p.result('RES-fail', 'review', [(rule, REVIEW, 'FAILED', {})], tasks=(OTHER,)))
        return end(p, rule, tasks=(OTHER,)) if ended else {}
    c.verdict(on_main(c, exposed), 'an exposure that was ended on the main branch', 0)
    old_file = {'files': [{'path': APP, 'sha256': files_hash('one\ntwo\n')}]}
    p = on_main(c, lambda p: exposed(p, False) or p.result('RES-fail', 'review', [(rule, REVIEW, 'FAILED', {'covers': old_file})], tasks=(OTHER,)), {**WORD, 'src/c.txt': 'c\n'})
    for label, files, code in (('and other files with it', WORD, 1), ('and nothing else', {**WORD, 'src/c.txt': 'c\n'}, 0)):
        p.commit(end(p, rule, covers={'files': [{'path': f, 'sha256': files_hash(t)} for f, t in files.items()]}))
        c.verdict(p, f'the change fixes an exposure {label}', code, 'a secret is exposed or authorization is missing, and this change is other work' if code else None)
    c.verdict(on_main(c, lambda p: exposed(p, False)), 'an exposure that is open', 1, 'a secret is exposed or authorization is missing, and this change is other work')


@case
def s6_broken_history(c):
    """A record that could not be read is cleared only by a reviewer who names it, and the project has no status until then."""
    def broken(p):
        whole = p.result('RES-odd', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project')
        p.commit({f'{RESULTS}/RES-odd.json': text_of(whole[f'{RESULTS}/RES-odd.json'])[:90]})
        return {}
    p = on_main(c, broken)
    good = text_of(p.result('RES-odd', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project')[f'{RESULTS}/RES-odd.json'])
    p.commit({f'{RESULTS}/RES-odd.json': good})
    p.commit(p.result('RES-other', 'review', [('GOV-DOD-011', REVIEW, 'PASSED', {})]))
    o = c.verdict(p, 'a reviewer answers, but does not name the repaired record', 1, 'no reviewer has compared it')
    c.expect('the project has a status in spite of it', o['project']['status'] is None, o['project']['status'])
    def compared(p):
        p.commit({f'{REG}/tasks/{OTHER}.json': task(id=OTHER, authors=['session before'], approval_id='APR-003', work_status='NOT_STARTED')} | p.result('RES-odd', 'review', [(LISTED, REVIEW, 'PASSED', {})], scope='project'))
        return p.result('RES-compared', 'review', [('GOV-DOD-011', REVIEW, 'PASSED', {'used': [{'path': f'{RESULTS}/RES-odd.json', 'part': 'file', 'sha256': files_hash(text_of(p.made['RES-odd']))}]})], who=AUTHOR, tasks=(OTHER,))
    p = on_main(c, compared)
    good = p.files[f'{RESULTS}/RES-odd.json']
    p.commit({f'{RESULTS}/RES-odd.json': '{'})
    p.commit({f'{RESULTS}/RES-odd.json': good})
    c.verdict(p, 'only the author compared the record, before the change', 1, 'no reviewer has compared it')
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({f'{RESULTS}/{SECRET}.json': '{'})
    code, _, message = p.run(base=None)
    c.expect('a file name that looks like a secret is in an error message', code == 2 and SECRET not in message and 'hidden' in message, (code, message))
    p, limit = c.project(), rv.HISTORY
    p.commit({})
    try:
        rv.HISTORY = 1, 10
        c.verdict(p, 'more commits than the command looks at', 2, 'the change has more than 1 commits')
    finally:
        rv.HISTORY = limit
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({f'{REG}/tasks/{TASK}.json': task()} | {k: v for n, who, result, hour in (('RES-1', 'session one', 'INCONCLUSIVE', 8), ('RES-2', 'session two', 'PASSED', 10))
                                                     for k, v in p.result(n, 'review', [(LISTED, REVIEW, result, {})], scope='project', who=who, time=f'2026-12-30T{hour:02}:00:00Z').items()})
    for files in ({}, WORD):
        p.commit(files)
        if files:
            p.commit(p.result('RES-new', 'review', [(LISTED, REVIEW, 'PASSED', {})]))
        code, o, message = p.run(base=None)
        c.expect(f'the worst of two answers does not count, after a change of {len(files)} files', code == 3 and LISTED in o['project']['open_rules'], message)


@case
def s7_answers_for_two_versions(c):
    """The status of the project rests on the answers for the last version that anyone looked at."""
    sql, rule = 'supabase/migrations/1_orders.sql', 'DB-ENG-001'
    p = c.empty()
    p.git('checkout', '-q', 'main')
    for name, who, result, hour, text in (('RES-zz', 'session one', 'INCONCLUSIVE', 8, 'id int'), ('RES-aa', 'session two', 'PASSED', 10, 'id int, paid int')):
        p.commit({sql: f'create table orders ({text});\n'})
        p.commit(p.result(name, 'review', [(rule, REVIEW, result, {})], scope='project', who=who, time=f'2026-12-30T{hour:02}:00:00Z'))
    p.commit({'src/c.txt': 'c\n'})
    code, o, message = p.run(base=None)
    c.expect('the answer for the older version still counts', code == 3 and rule not in o['project']['open_rules'], message)


@case
def s8_who_is_an_author(c):
    """Everyone who worked on a touched task, or proposed results for it, is an author of the change, whatever the answer or approval is."""
    second, path = task(id=OTHER, authors=['session second'], approval_id='APR-003', work_status='NOT_STARTED'), f'{REG}/tasks/{OTHER}.json'
    not_covered, nameless = 'the independent review does not cover the files as they are now', 'the task names no author, so nobody can say who is independent'

    def answered_by(p, who, **more):
        p.commit(p.edit(f'{RESULTS}/RES-review.json', lambda r: r.update(source={'kind': 'review', 'identity': who}, **more)))
        return p
    p = c.project()
    p.commit({path: {**second, 'authors': [OWNER]}})
    c.verdict(p, 'the approver of the task is an author of another touched task', 1, 'no valid approval')
    p = c.project()
    p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})]) | {f'{REG}/waivers/WVR-001.json': {**waiver(LISTED), 'approver': 'session second'}})
    c.verdict(p, 'a waiver', 0)
    p.commit({path: second})
    c.verdict(p, 'the approver of a waiver is an author of another touched task', 1, 'FAILED', LISTED)
    p = on_main(c, {path: second})
    c.verdict(answered_by(p, 'session second'), 'an author of a task that is not touched answers', 0)
    p.commit(p.edit(path, lambda t: t.update(title='Another title')))
    c.verdict(p, 'an author of an altered task answers', 1, not_covered)
    p = c.project()
    answered_by(p, 'session second')
    p.commit({path: second})
    p.commit({path: None})
    c.verdict(p, 'an author answers, and their task record is removed again', 1, not_covered)
    p = on_main(c, {path: second})
    p.commit({path: None})
    c.verdict(answered_by(p, 'session second'), 'an author answers, and the change deletes their task record', 1, not_covered)
    p = c.project()
    p.commit({path: {k: v for k, v in second.items() if k not in ('author', 'authors')}})
    c.verdict(p, 'another touched task names no author', 1, nameless)
    p = c.project()
    p.commit(p.result('RES-a', 'author', [('DB-ENG-001', REVIEW, 'NOT_APPLICABLE', {})], who='session third'))
    c.verdict(answered_by(p, 'session third'), 'a person who proposed results for the task answers', 1, not_covered)
    # the task of the change is on the main branch already, and only a result names it
    p = c.project()
    record = p.files[f'{REG}/tasks/{TASK}.json']
    p.git('checkout', '-q', 'main')
    p.commit({f'{REG}/tasks/{TASK}.json': record, path: second})
    p.git('checkout', '-q', '-B', 'again', 'work')
    p.git('merge', '-q', '--no-edit', 'main')
    p.commit(p.result('RES-named', 'review', [(LISTED, REVIEW, 'PASSED', {})]))
    c.verdict(answered_by(p, AUTHOR, task_ids=[OTHER]), 'the author of a task that only a result names answers under another', 1, not_covered)
    # an old review on the main branch, by an author of another touched task
    p = c.project()
    review = p.files[f'{RESULTS}/RES-review.json']
    p.git('checkout', '-q', 'main')
    p.commit({f'{RESULTS}/RES-review.json': {**review, 'source': {'kind': 'review', 'identity': 'session second'}}})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, {APP: 'one\ntwo\nthree\n'})
    before = {r['why'] for r in p.run(tasks=[TASK])[1]['reasons']}
    p.commit({path: second})
    c.expect('an old review on the main branch by an author of a touched task', not_covered not in before and not_covered in {r['why'] for r in p.run(tasks=[TASK])[1]['reasons']}, before)
    # a proposal that a later commit removed is still a proposal
    p = c.project()
    p.commit(p.result('RES-a', 'author', [(DECIDED, REVIEW, 'NOT_APPLICABLE', {})], scope='project', who='session third'))
    p.commit({f'{RESULTS}/RES-a.json': None})
    c.verdict(answered_by(p, 'session third'), 'a person answers for the rule that they proposed before', 1, 'NOT_RUN', DECIDED)


@case
def s9_last_answer_and_files_of_an_end(c):
    """A person's last answer counts, and an end is for the files as they are."""
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({'supabase/migrations/1_orders.sql': 'create table orders (id int);\n'})
    for name, result, hour in (('RES-zz', 'INCONCLUSIVE', '08'), ('RES-aa', 'PASSED', '10')):
        p.commit(p.result(name, 'review', [('DB-ENG-001', REVIEW, result, {})], scope='project', who='session one', time=f'2026-12-30T{hour}:00:00Z'))
    p.commit({'src/c.txt': 'c\n'})
    _, o, message = p.run(base=None)
    c.expect('the first answer of a person counts, not the last', o and 'DB-ENG-001' not in o['project']['open_rules'], message)
    two = {APP: 'one\ntwo\nthree\n', 'src/b.txt': 'b\n'}
    p = c.empty()
    add_change(p, two)
    answer_all(p)
    p.commit(p.result('RES-fail', 'review', [(LISTED, REVIEW, 'FAILED', {})]))
    p.commit(end(p, covers={'files': [{'path': APP, 'sha256': files_hash(two[APP])}, {'path': 'src/b.txt', 'sha256': 'a' * 64}]}))
    c.verdict(p, 'a breach of the whole change, ended for another version of a file', 1, 'FAILED', LISTED)


# ---------- the baseline ----------

OLD, OLD_TASK, BASE = 'src/old.py', 'TASK-002', f'{REG}/baseline.json'
OLD_CODE = ''.join(f'line {i} of the old file\n' for i in range(1, 31))  # the breach is in line 15


def old_breach(p, rule=LISTED, place=15, name='RES-old', proof=None, **more):
    """A record, made on the commit that is checked out, that one line of the old file is a breach."""
    evidence = [{'kind': 'code', 'ref': f'{OLD}:{place}', 'environment': 'source'}]
    return p.result(name, 'review', [(rule, proof or p.harness.proofs(rule)[0], 'FAILED', {'finding': 'FND-1', 'evidence': evidence, **more})], scope='project', tasks=(OLD_TASK,),
                    covers={'files': [{'path': OLD, 'sha256': p.hashes()[OLD]}]}, time='2026-12-30T09:00:00Z')


def lines_hash(text, line):
    n = line - 1
    return hashlib.sha256('\n'.join(x.rstrip() for x in text.split('\n')[max(n - 3, 0):n + 4]).encode()).hexdigest()


def entry(commit, rule=LISTED, **more):
    return {'id': 'BSL-1', 'rule_id': rule, 'found_by': 'review', 'place': {'file': OLD, 'context_hash': lines_hash(OLD_CODE, 15)}, 'finding_id': 'FND-1', 'task_id': OLD_TASK, 'owner_role': 'maintainer',
            'fix_by': '2027-02-28', 'case': 'already-on-main', 'origin': 'older than the rule', 'confirmed': {'commit': commit, 'result_id': 'RES-old'}, 'approval_id': 'APR-004', **more}


def old_project(c, listed=True, rule=LISTED, record=None, **more):
    """A connected project whose main branch has one old breach; with `listed`, also its baseline entry. Returns it on its work branch, and the commit with the breach."""
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({OLD: OLD_CODE, f'{REG}/tasks/{OLD_TASK}.json': task(id=OLD_TASK, work_status='NOT_STARTED', affected_files=['src/old.py'], authors=['session before'])})
    at = p.git('rev-parse', 'HEAD')
    if listed:
        p.commit({**(record or old_breach)(p, rule), **approval('APR-004', [OLD_TASK], 'BSL-1'), **p.edit(BASE, lambda b: b['entries'].append(entry(at, rule, **more)))})
    p.git('checkout', '-q', '-B', 'work')
    return p, at


def change_and_answer(p, files):
    add_change(p, files, affected_files=['src/', 'docs/', 'lib/'])
    answer_all(p)


@case
def baseline_known_breach(c):
    """An old breach that is in the baseline stops nothing, and the project stays not compliant."""
    p, at = old_project(c)
    change_and_answer(p, WORD)
    o = c.verdict(p, 'a change that does not touch the old breach', 0)
    c.expect('a project with an entry is not NOT_COMPLIANT', o['project']['status'] == 'NOT_COMPLIANT' and o['project']['baseline_entries'] == 1, o['project'])
    later = NOW.replace(year=2027, month=3)
    _, o, message = p.run(now=later)
    c.expect('an overdue entry is not shown', o and o['project']['overdue_entries'] == ['BSL-1'], message)
    c.expect('the text does not name the overdue entry', 'overdue: BSL-1' in rv.render(o))
    for label, files, code in (('three lines at the top', {OLD: 'a\nb\nc\n' + OLD_CODE}, 0), ('moved to another file', {OLD: None, 'lib/new.py': 'x\n' + OLD_CODE}, 0),
                               ('the line itself', {OLD: OLD_CODE.replace('line 15 ', 'row 15 ')}, 1), ('a line two below', {OLD: OLD_CODE.replace('line 17 ', 'row 17 ')}, 1),
                               ('a line far below', {OLD: OLD_CODE.replace('line 25 ', 'row 25 ')}, 0), ('a copy in another file', {'lib/new.py': OLD_CODE}, 1),
                               ('a copy in the same file', {OLD: OLD_CODE * 2}, 1), ('only white space at the line ends', {OLD: OLD_CODE.replace('\n', '  \n')}, 0)):
        p, at = old_project(c)
        change_and_answer(p, files)
        o = c.verdict(p, f'the old file is edited: {label}', code)
        if 'moved' in label:
            c.expect('no request to write the new file', any('another file' in w for w in o['warnings']), o['warnings'])
            p.commit(p.edit(BASE, lambda b: b['entries'][0]['place'].update(file='lib/new.py')))
            c.expect('the new file name is a new entry', not any('another file' in w for w in c.verdict(p, 'only the file name of the entry changes', 0)['warnings']))
    p, at = old_project(c, rule=DECIDED)
    change_and_answer(p, {OLD: OLD_CODE.replace('line 25 ', 'row 25 ')})
    c.verdict(p, 'an old breach of a decided rule', 0)
    p.commit(c.without(p, DECIDED) | {f'{RESULTS}/RES-old.json': p.files[f'{RESULTS}/RES-old.json']})
    c.verdict(p, 'the old breach is no answer for the changed file', 1, 'NOT_RUN', DECIDED)
    p, at = old_project(c)
    change_and_answer(p, {OLD: 'x\n' + OLD_CODE})
    p.commit(old_breach(p, name='RES-again') | {})
    c.verdict(p, 'a reviewer finds the breach in the change', 1, 'FAILED', LISTED)


@case
def e5_breach_with_its_entry(c):
    """E5: only a breach that the main branch has can get an entry."""
    def with_entry(p, at, record=None, approvals=None, **more):
        q = p.copy(p.root + f'-{len(os.listdir(c.folder))}')
        q.commit({**(record(q) if record else {f'{RESULTS}/RES-old.json': q.made['RES-old']}), **(approval('APR-004', [OLD_TASK], 'BSL-1') if approvals is None else approvals),
                  **q.edit(BASE, lambda b: b['entries'].append(entry(at, **more)))})
        return q
    p, at = old_project(c, listed=False)
    old_breach(p)
    change_and_answer(p, WORD)
    q = p.copy(p.root + 'unlisted')
    q.commit({f'{RESULTS}/RES-old.json': q.made['RES-old']})
    c.verdict(q, 'an old breach without an entry', 1, 'FAILED', LISTED)
    c.verdict(with_entry(p, at), 'an old breach, proven and approved in the change', 0)
    c.verdict(with_entry(p, at, approvals=approval('APR-004', [OLD_TASK], 'Entries BSL-1 to BSL-9')), 'an approval for a row of entries', 0)
    other = {'place': {'file': OLD, 'context_hash': lines_hash(OLD_CODE, 20)}}
    for label, more, why in (
            ('another place of the same file', other, 'does not show the breach at this place'),
            ('a file that never had it', {'place': {'file': APP, 'context_hash': lines_hash('one\ntwo\n', 1)}}, 'does not show the breach at this place'),
            ('an approval for something else', {'approvals': approval('APR-004', [OLD_TASK], 'BSL-2')}, 'no valid approval'), ('an approval that ended', {'approvals': approval('APR-004', [OLD_TASK], 'BSL-1', end='2026-12-30T09:00:00Z')}, 'no valid approval'),
            ('an approval by an author', {'approvals': {f'{REG}/approvals/APR-004.json': {**next(iter(approval('APR-004', [OLD_TASK], 'BSL-1').values())), 'approver': 'Session  Author'}}}, 'no valid approval'),
            ('an approval for another task', {'approvals': approval('APR-004', [TASK], 'BSL-1')}, 'no valid approval'), ('an approval for many entries, but not this one', {'approvals': approval('APR-004', [OLD_TASK], 'BSL-2 to BSL-19')}, 'no valid approval'),
            ('a date in the past', {'fix_by': '2026-12-29'}, 'date'), ('a day that does not exist', {'fix_by': '2027-02-30'}, 'date'), ('no task', {'task_id': 'TASK-404', 'approvals': approval('APR-004', ['TASK-404'], 'BSL-1')}, 'its task'),
            ('the first baseline again', {'case': 'first-baseline'}, 'its case does not fit'), ('a check that started, without a check', {'case': 'check-started'}, 'needs a check'),
            ('files that the main branch never had', {'record': lambda q: {f'{RESULTS}/RES-old.json': {**q.made['RES-old'], 'covers': {'all': 'a' * 64}}}}, 'not about the main branch'),
            ('an approval for a lower number', {'id': 'BSL-3'}, 'no valid approval'),
            ('found by another check of today', {'found_by': {'check': 'CHK-SECRETS-TREE', 'version': c.harness.check_version('CHK-SECRETS-TREE') or '1'}}, 'another check'),
            ('another commit', {'confirmed': {'commit': 'a' * 40, 'result_id': 'RES-old'}}, 'not about the main branch'), ('another finding', {'finding_id': 'FND-2'}, 'no result shows'),
            ('another rule', {'rule': DECIDED}, 'no result shows'), ('found by a check that did not find it', {'found_by': {'check': 'CHK-SECRETS-TREE', 'version': '1'}}, 'another check'),
            ('a result by the author', {'record': lambda q: q.result('RES-old', 'review', [(LISTED, REVIEW, 'FAILED', {'finding': 'FND-1', 'evidence': [{'kind': 'code', 'ref': f'{OLD}:15', 'environment': 'source'}]})], who=AUTHOR)}, 'that shows the breach does not count'),
            ('a result without a place or a run', {'place': {'project': 'x'}, 'record': lambda q: {f'{RESULTS}/RES-old.json': json.loads(json.dumps(q.made['RES-old']).replace(f'{OLD}:15', 'looked at it'))}}, 'that shows the breach does not count'),
            ('a result that says that it is no breach', {'record': lambda q: q.result('RES-old', 'review', [(LISTED, REVIEW, 'PASSED', {'finding': 'FND-1'})])}, 'no result shows')):
        q = with_entry(p, at, **more)
        o = c.verdict(q, label, 1)
        c.expect(f'{label}: not explained', any('does not count' in r['why'] and why in r['why'] for r in o.get('reasons', [])), [r['why'] for r in o.get('reasons', [])])
    q = with_entry(p, at)
    q.commit(q.edit(BASE, lambda b: b['entries'].append(b['entries'][0])))
    c.verdict(q, 'two entries with one ID', 2)
    q = with_entry(p, at)
    q.commit({**approval('APR-005', [OLD_TASK], 'BSL-2'), **q.edit(BASE, lambda b: b['entries'].append({**b['entries'][0], 'id': 'BSL-2', 'approval_id': 'APR-005'}))})
    c.verdict(q, 'two approvals', 1, 'the baseline entries that the change adds are not one batch with one approval')
    q = with_entry(p, at)
    q.commit({f'{RESULTS}/RES-old.json': None})
    c.verdict(q, 'the result of the entry is missing', 1, 'is missing')
    # the breach is new: the file exists on the main branch, the breach does not
    p, at = old_project(c, listed=False)
    bad = OLD_CODE.replace('line 15 ', 'a breach in line 15 ')
    change_and_answer(p, {OLD: bad})
    mine = p.git('rev-parse', 'HEAD')
    here = {'place': {'file': OLD, 'context_hash': lines_hash(bad, 15)}}
    c.verdict(with_entry(p, mine, record=old_breach, **here), 'E5: a new breach with its entry', 1, 'a baseline entry does not count: the result that shows the breach is not about the main branch')

    def lie(commit, covers=None):
        def record(q):
            out = old_breach(q)
            r = next(iter(out.values()))
            r['commit'] = commit
            r['covers'] = covers or r['covers']
            return out
        return record
    c.verdict(with_entry(p, at, record=lie(at), **here), 'E5: the record names the commit of the main branch', 1, 'a baseline entry does not count: the result that shows the breach is not about the main branch')
    was = {'files': [{'path': OLD, 'sha256': files_hash(OLD_CODE)}]}
    c.verdict(with_entry(p, at, record=lie(at, was), **here), 'E5: it also names the old file', 1, 'a baseline entry does not count: the result does not show the breach at this place')
    c.verdict(with_entry(p, at, record=lie(at, was)), 'the entry is for old code that the change altered', 1, 'a baseline entry does not count: the main branch, or the change, does not have this code')


@case
def baseline_lifts_only_its_own(c):
    """An entry lifts one breach: its rule, its finding, and every place that the record shows."""
    def with_more(label, code, rule, record):
        p, at = old_project(c)
        p.git('checkout', '-q', 'main')
        p.commit(record(p))
        p.git('checkout', '-q', '-B', 'work')
        change_and_answer(p, WORD)
        c.verdict(p, label, code, 'FAILED' if code else None, rule)
    with_more('another rule at the same place', 1, DECIDED, lambda p: old_breach(p, DECIDED, name='RES-two'))
    with_more('another finding at the same place', 1, LISTED, lambda p: old_breach(p, name='RES-two', finding='FND-2'))
    with_more('the same finding in another record', 0, None, lambda p: old_breach(p, name='RES-two'))
    with_more('the same finding, with one more place', 1, LISTED, lambda p: old_breach(p, name='RES-two', evidence=[{'kind': 'code', 'ref': f'{OLD}:{n}', 'environment': 'source'} for n in (15, 5)]))
    p, at = old_project(c, listed=False)
    p.git('checkout', '-q', 'main')
    p.commit(old_breach(p))
    p.git('checkout', '-q', '-B', 'work')
    p.commit({f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE')} | p.result('RES-note', 'review', [(SOFT, REVIEW, 'PASSED', {})]))
    c.verdict(p, 'a change of records only, while an old breach has no entry', 1, 'FAILED', LISTED)


@case
def e17_place_of_a_file(c):
    """E17: a fix in an old file that is in the wrong folder is not stopped for the place of the file."""
    p, at = old_project(c, place={'project': 'src/old.py is in the wrong folder'})
    change_and_answer(p, {OLD: OLD_CODE.replace('line 15 ', 'the fixed line 15 ')})
    c.verdict(p, 'E17', 0)
    p.commit(p.result('RES-about', 'review', [(LISTED, REVIEW, 'FAILED', {'finding': 'FND-1'})]))
    c.verdict(p, 'a reviewer says that the change is about it', 1, 'FAILED', LISTED)


@case
def baseline_never(c):
    """An exposed secret or missing authorization is never in a baseline (GOV-EXC-005)."""
    def record(p, rule):
        return old_breach(p, rule, proof=REVIEW)
    rule = next(i for i, r in sorted(c.harness.rules.items()) if r['exception'] == 'none' and r['proof'] == REVIEW)
    p, at = old_project(c, rule=rule, record=record)
    change_and_answer(p, WORD)
    c.verdict(p, 'an entry for a rule without any exception', 1, 'a baseline entry does not count: nobody has said that it exposes no secret and leaves no authorization missing')
    c.verdict(p, 'other work while it is open', 1, 'a secret is exposed or authorization is missing, and this change is other work')
    c.verdict(p, 'and the breach itself', 1, 'FAILED', rule)
    said = {'finding': 'FND-1', 'reason': 'It is a public example value'}
    for n, kinds in enumerate((('review',), ('owner',), ('review', 'owner'))):
        q, at = old_project(c, rule=rule, record=record, not_exposed=['RES-not-owner', 'RES-not-review'])
        q.git('checkout', '-q', 'main')
        for kind in ('review', 'owner'):
            q.commit(q.result(f'RES-not-{kind}', kind, [('GOV-EXC-008', REVIEW if kind == 'review' else 'owner approval', 'PASSED' if kind in kinds else 'INCONCLUSIVE', said)], scope='project', tasks=(OLD_TASK,), approval='APR-004')
                     | approval('APR-004', [OLD_TASK], 'BSL-1, RES-not-owner'))
        q.git('checkout', '-q', '-B', 'work')
        change_and_answer(q, WORD)
        c.verdict(q, f'answers of {" and ".join(kinds)}', 0 if len(kinds) == 2 else 1, None if len(kinds) == 2 else 'a baseline entry does not count: nobody has said that it exposes no secret and leaves no authorization missing')
    # an answer counts only when the entry names it, it is about this finding, it gives a reason, and it is valid when the entry is added
    for label, wrong in (('about another finding', {'finding': 'FND-2'}), ('with an empty reason', {'reason': ' '}), ('without a reason', {'reason': None}), ('that has expired', {'expires_at': '2026-12-01'}), ('that the entry does not name', {})):
        q, at = old_project(c, listed=False)
        proof, others = old_breach(q, rule, proof=REVIEW), {}
        for kind in ('review', 'owner'):
            others |= q.result(f'RES-not-{kind}', kind, [('GOV-EXC-008', REVIEW if kind == 'review' else 'owner approval', 'PASSED', {k: v for k, v in (said | (wrong if kind == 'review' else {})).items() if v})], scope='project', tasks=(OLD_TASK,), approval='APR-004')
        change_and_answer(q, WORD)
        names = ['RES-not-owner', 'RES-not-review' if wrong else 'RES-old']
        q.commit(proof | others | approval('APR-004', [OLD_TASK], 'BSL-1, RES-not-owner') | q.edit(BASE, lambda b: b['entries'].append(entry(at, rule, not_exposed=names))))
        c.verdict(q, f'an answer {label}', 1, 'a baseline entry does not count: nobody has said that it exposes no secret and leaves no authorization missing')
    # the fix of an exposure may go first, but not with a new breach
    q, at = old_project(c, listed=False)
    q.git('checkout', '-q', 'main')
    q.commit(record(q, rule))
    q.git('checkout', '-q', '-B', 'work')
    change_and_answer(q, {OLD: OLD_CODE.replace('line 15 ', 'the fixed line 15 ')})
    ends = {'finding': 'FND-1', 'ends': 'RES-old', 'covers': {'files': [{'path': OLD, 'sha256': q.hashes()[OLD]}]}}
    q.commit(q.result('RES-fixed', 'review', [(rule, REVIEW, 'PASSED', ends)], time='2026-12-30T11:00:00Z'))
    c.verdict(q, 'the change fixes the exposure', 0)
    q.commit(q.result('RES-new', 'review', [(LISTED, REVIEW, 'FAILED', {})]))
    c.verdict(q, 'the change fixes the exposure and adds a breach', 1, 'FAILED', LISTED)
    # a change that only records the exposure may go first; one that adds a breach may not
    p, at = old_project(c, listed=False)
    record_only = {**old_breach(p, rule, proof=REVIEW), f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE')}
    p.commit(record_only)
    _, o, _ = p.run(tasks=[TASK])
    c.expect('recording an exposure is stopped by the exposure', not any(r['why'] == 'FAILED' or 'other work' in r['why'] for r in o['reasons']), o['reasons'])


@case
def baseline_answers_of_an_author(c):
    """An answer that the command rejects never clears an exposure, also when the main branch already has the entry."""
    rule = next(i for i, r in sorted(c.harness.rules.items()) if r['exception'] == 'none' and r['proof'] == REVIEW)
    nobody, said = 'nobody has said that it exposes no secret and leaves no authorization missing', {'finding': 'FND-1', 'reason': 'It is a public example value'}

    def answer(q, kind, name='GOV-EXC-008', approved='APR-004', **more):
        proof = q.harness.proofs(name)[0] if name != 'GOV-EXC-008' else REVIEW if kind == 'review' else 'owner approval'
        return q.result(f'RES-not-{kind}', kind, [(name, proof, 'PASSED', said)], scope='project', tasks=(OLD_TASK,), approval=approved, **more)

    def project(main, then, now=None):
        """The entry is on the main branch, with some answers; the change brings the others."""
        q, _ = old_project(c, rule=rule, record=lambda p, rule: old_breach(p, rule, proof=REVIEW), not_exposed=['RES-not-owner', 'RES-not-review'])
        q.git('checkout', '-q', 'main')
        q.commit(main(q))
        q.git('checkout', '-q', '-B', 'work')
        change_and_answer(q, WORD)
        q.commit(then(q))
        return q
    def aged(files, versions=False):
        for r in files.values():
            if versions:
                r['results'][0]['versions']['conventions'] = 'a' * 64
            else:
                r['results'][0]['expires_at'] = '2026-12-01'
        return files

    def using(q, files):
        for r in files.values():
            r['results'][0]['used'].append({'path': 'docs/plan.md', 'part': 'file', 'sha256': files_hash(q.files['docs/plan.md'])})
        return files
    holds = approval('APR-004', [OLD_TASK], 'BSL-1, RES-not-owner')
    for label, main, then, code in (
            ('both by the author in the change', lambda q: {}, lambda q: answer(q, 'review', who=AUTHOR) | answer(q, 'owner', who=AUTHOR), 1),
            ('the owner answer in the change, which no approval holds', lambda q: answer(q, 'review'), lambda q: answer(q, 'owner'), 1),
            ('both by an author, already on the main branch', lambda q: holds | answer(q, 'review', who='session before') | answer(q, 'owner'), lambda q: {}, 1),
            ('an owner answer on the main branch that no approval holds', lambda q: answer(q, 'review') | answer(q, 'owner'), lambda q: {}, 1),
            ('answers about another rule', lambda q: holds | answer(q, 'review', LISTED) | answer(q, 'owner'), lambda q: {}, 1),
            ('an answer in the change that has expired', lambda q: holds | answer(q, 'owner'), lambda q: aged(answer(q, 'review')), 1),
            ('an answer on the main branch that has expired', lambda q: holds | aged(answer(q, 'review')) | answer(q, 'owner'), lambda q: {}, 0),
            ('an answer whose record the change alters', lambda q: holds | using(q, answer(q, 'review')) | answer(q, 'owner'), lambda q: {'docs/plan.md': '# Another plan\n'}, 1),
            ('an answer on the main branch for an older conventions record', lambda q: holds | aged(answer(q, 'review'), versions=True) | answer(q, 'owner'), lambda q: {}, 0),
            ('good answers in the change', lambda q: holds, lambda q: answer(q, 'review') | answer(q, 'owner'), 0)):
        q = project(main, then)
        c.verdict(q, f'an exposure with {label}', code, nobody if code else None)
    q, at = old_project(c, listed=False)
    proof = old_breach(q, rule, proof=REVIEW)
    q.git('checkout', '-q', 'main')
    q.commit(holds | aged(answer(q, 'review')) | answer(q, 'owner'))
    q.git('checkout', '-q', '-B', 'work')
    change_and_answer(q, WORD)
    q.commit(proof | q.edit(BASE, lambda b: b['entries'].append(entry(at, rule, not_exposed=['RES-not-owner', 'RES-not-review']))))
    c.verdict(q, 'a new entry with an old answer that has expired', 1, nobody)
    q = project(lambda q: holds | answer(q, 'review', who='session helper') | answer(q, 'owner'), lambda q: q.edit(f'{REG}/tasks/{TASK}.json', lambda t: t['authors'].append('session helper')))
    _, o, message = q.run()
    c.expect('a former reviewer cannot work on something else', o and not any(nobody in r['why'] for r in o['reasons']), o and o['reasons'] or message)
    # what the author of the entry said before, on the main branch, is no proof for it either
    for label, mine, why in (('an answer', 'review', nobody), ('the breach', 'proof', 'the result that shows the breach does not count'), ('nothing', '', None)):
        q, at = old_project(c, listed=False)
        by = lambda what: {'who': AUTHOR if mine == what else REVIEWER}
        q.git('checkout', '-q', 'main')
        proof = q.result('RES-old', 'review', [(rule, REVIEW, 'FAILED', {'finding': 'FND-1', 'evidence': [{'kind': 'code', 'ref': f'{OLD}:15', 'environment': 'source'}]})], scope='project', tasks=(OLD_TASK,),
                         covers={'files': [{'path': OLD, 'sha256': q.hashes()[OLD]}]}, time='2026-12-30T09:00:00Z', **by('proof'))
        for r in proof.values():
            r['commit'] = at
        q.commit(holds | answer(q, 'review', **by('review')) | answer(q, 'owner') | proof)
        q.git('checkout', '-q', '-B', 'work')
        change_and_answer(q, WORD)
        q.commit(q.edit(BASE, lambda b: b['entries'].append(entry(at, rule, not_exposed=['RES-not-owner', 'RES-not-review']))))
        c.verdict(q, f'the author of the entry had said {label}', 1 if why else 0, why)
    q = project(lambda q: approval('APR-004', [OLD_TASK], 'BSL-1, RES-not-owner', end='2027-01-05T00:00:00Z') | answer(q, 'review') | answer(q, 'owner'), lambda q: {})
    _, o, message = q.run(now=NOW.replace(year=2027, month=1, day=6))
    c.expect('answers end with the approval that held them', o and not any(nobody in r['why'] for r in o['reasons']), o and o['reasons'] or message)


@case
def baseline_two_breaches_in_one_record(c):
    """A record can hold several breaches of one rule. An entry lifts the one that the owner approved."""
    def two(p, at=(15, 25), **more):
        out = old_breach(p)
        r = next(iter(out.values()))
        first = {k: v for k, v in r['results'][0].items() if k != 'finding'} | more
        r['results'] = [{**first, 'evidence': [{**first['evidence'][0], 'ref': f'{OLD}:{n}' if n else 'looked at the whole project'}]} for n in at]
        return out
    for at in ((15, 25), (25, 15)):
        p, commit = old_project(c, record=lambda p, rule: two(p, at))
        q = p.copy(p.root + 'proposal')
        q.git('checkout', '-q', 'main')
        _, o, message = q.run(base=None, propose=True)
        c.expect('the second breach is not proposed', o and [e['place'].get('context_hash') for e in o['entries']] == [lines_hash(OLD_CODE, 25)], message or o)
        change_and_answer(p, WORD)
        c.verdict(p, f'two breaches, one entry {at}', 1, 'FAILED', LISTED)
    p, commit = old_project(c, listed=False)
    proof = two(p)
    change_and_answer(p, WORD)
    both = [entry(commit), entry(commit, id='BSL-2', place={'file': OLD, 'context_hash': lines_hash(OLD_CODE, 25)})]
    p.commit(proof | approval('APR-004', [OLD_TASK], 'BSL-1 to BSL-2') | p.edit(BASE, lambda b: b['entries'].extend(both)))
    c.verdict(p, 'two breaches, each with its entry', 0)
    whole = {'place': {'project': 'something is missing'}}
    p, commit = old_project(c, record=lambda p, rule: two(p), **whole)
    change_and_answer(p, WORD)
    c.verdict(p, 'an entry for the project and a record with two breaches', 1, 'FAILED', LISTED)
    p, commit = old_project(c, listed=False)
    proof = two(p)
    change_and_answer(p, WORD)
    p.commit(proof | approval('APR-004', [OLD_TASK], 'BSL-1') | p.edit(BASE, lambda b: b['entries'].append(entry(commit, **whole))))
    c.verdict(p, 'such an entry in the change', 1, 'a baseline entry does not count: its result shows more than one breach')
    # the same evidence, and only the reason says that there are two
    def reasons(p, ref):
        out = two(p, (15, 15))
        for r in out.values():
            for e, why in zip(r['results'], ('a name is missing', 'access is open')):
                e.update(reason=why, evidence=[{'kind': 'test_run' if ref == RUN else 'code', 'ref': ref, 'environment': 'local'}])
                e['used'] = e['used'] + [{'path': RUN, 'part': 'file', 'sha256': files_hash(p.files[RUN])}] if ref == RUN else e['used']
        return out
    for ref, place in ((RUN, whole), (f'{OLD}:15', {})):
        p, commit = old_project(c, listed=False)
        proof = reasons(p, ref)
        change_and_answer(p, WORD)
        p.commit(proof | approval('APR-004', [OLD_TASK], 'BSL-1') | p.edit(BASE, lambda b: b['entries'].append(entry(commit, **place))))
        c.verdict(p, f'two breaches with the evidence {ref}, one entry', 1, 'a baseline entry does not count: its result shows more than one breach')
        p, commit = old_project(c, record=lambda p, rule: reasons(p, ref), **place)
        q = p.copy(p.root + 'proposal')
        q.git('checkout', '-q', 'main')
        _, o, message = q.run(base=None, propose=True)
        c.expect(f'not both breaches with the evidence {ref} are proposed', o and len(o['entries']) == 2, message or o)
        change_and_answer(p, WORD)
        c.verdict(p, f'the same with the entry on the main branch, {ref}', 1, 'FAILED', LISTED)
    # one finding, recorded as two results at two places, is one breach with two entries
    p, commit = old_project(c, listed=False)
    proof = two(p, finding='FND-1')
    change_and_answer(p, WORD)
    both = [{**e, 'confirmed': {'commit': commit, 'result_id': 'RES-old'}} for e in both]
    both = [{**e, 'confirmed': {'commit': commit, 'result_id': 'RES-old'}} for e in both]
    p.commit(proof | approval('APR-004', [OLD_TASK], 'BSL-1 to BSL-2') | p.edit(BASE, lambda b: b['entries'].extend(both)))
    c.verdict(p, 'one finding at two places, each with its entry', 0)
    p.commit(p.edit(BASE, lambda b: b['entries'].pop()))
    c.verdict(p, 'one finding at two places, one entry', 1, 'FAILED', LISTED)
    p, commit = old_project(c, record=lambda p, rule: two(p, (15,)), place={'file': OLD, 'context_hash': lines_hash(OLD_CODE, 20)})
    change_and_answer(p, {OLD: OLD_CODE.replace('line 15 ', 'the fixed line 15 ')})
    p.commit(p.result('RES-fixed', 'review', [(LISTED, REVIEW, 'PASSED', {'ends': 'RES-old', 'evidence': [{'kind': 'code', 'ref': f'{OLD}:15', 'environment': 'source'}]})], time='2026-12-30T11:00:00Z')
             | p.edit(BASE, lambda b: b['entries'].clear()))
    c.verdict(p, 'an entry with a wrong place leaves when its breach is fixed', 0)
    # findings of a check that are about records have no place in the code
    rule = next(i for i, r in sorted(c.harness.rules.items()) if r['exception'] != 'none' and 'CHK-SUPPRESSION-WAIVER' in r['checks'])
    by = {'check': 'CHK-SUPPRESSION-WAIVER', 'version': c.harness.check_version('CHK-SUPPRESSION-WAIVER')}

    def run(p, rule, n=2):
        return p.result('RES-old', 'check', [(rule, c.harness.by_check(rule)[0], 'FAILED', {'finding': {'check': by['check'], 'place': 'records', 'context_hash': h * 64}}) for h in 'ab'[:n]], check=by['check'], scope='project', time='2026-12-30T09:00:00Z')
    for n in (1, 2):
        p, commit = old_project(c, rule=rule, record=lambda p, rule: run(p, rule, n), found_by=by, **whole)
        change_and_answer(p, WORD)
        c.verdict(p, f'{n} finding(s) about records, one entry', n - 1, 'FAILED' if n > 1 else None, rule)


@case
def baseline_what_an_approval_says(c):
    """What an approval excludes is not approved, and an entry cannot go back to an older approval."""
    p, at = old_project(c, listed=False)
    old_breach(p)
    change_and_answer(p, WORD)
    p.commit({f'{RESULTS}/RES-old.json': p.made['RES-old'], **p.edit(BASE, lambda b: b['entries'].append(entry(at)))})
    for text, code in (('BSL-2 to BSL-9. Not covered: BSL-1', 1), ('BSL-1 to BSL-9 except BSL-1', 1), ('BSL-1 to BSL-9. Not covered: deleting files; BSL-1', 1), ('BSL-1 to BSL-9. BSL-1 is not covered.', 1),
                       ('BSL-1 to BSL-9.\nNot covered:\n- deleting files.\n- BSL-1', 1), ("Don't take BSL-1", 1), ('BSL-1 to BSL-9, with the exception of BSL-1', 1), ('BSL-1 to BSL-9. Rejected: BSL-1', 1), ('BSL-1 to BSL-9. BSL-1 is refused', 1), ('BSL-1 to BSL-9 minus BSL-1', 1),
                       ('BSL-1 to BSL-9. Not covered: BSL-0 to 5', 1), ('BSL-1 to BSL-9. Not covered: BSL-0 through BSL-5', 1), ('BSL-1 to BSL-9, but these are not\ncovered: BSL-1', 1), ('BSL-1 to BSL-9. Not\ncovered: deleting files. BSL-1', 1), ('Approved: BSL-0 to 9', 1),
                       ('Not included: deleting files. BSL-1 to BSL-9', 1), ('BSL-1 to BSL-9. Not approved: deleting files. BSL-1', 1), ("BSL-1 to BSL-9. We don't take BSL-1.", 1), ('BSL-1, as RES-is-not says', 0), ('BSL-1 to BSL-9. Not covered: BSL-10. A new rule text', 0), ('No deletion. Baseline BSL-1, as RES-not-1 says', 0)):
        p.commit(approval('APR-004', [OLD_TASK], text))
        c.verdict(p, f'an approval that says "{text}"', code, 'no valid approval of the owner names it' if code else None)
    for start, code in (('2026-12-30T07:00:00Z', 1), ('2026-12-30T08:00:00Z', 1), ('2026-12-30T10:00:00Z', 0)):
        p, at = old_project(c)
        p.git('checkout', '-q', 'main')
        p.commit(approval('APR-005', [OLD_TASK], 'BSL-1', start=start))
        p.git('checkout', '-q', '-B', 'work')
        change_and_answer(p, WORD)
        p.commit(p.edit(BASE, lambda b: b['entries'][0].update(approval_id='APR-005', fix_by='2099-01-01')))
        c.verdict(p, f'the approval of an altered entry is from {start}', code, 'no valid approval of the owner names it' if code else None)
    p, at = old_project(c)
    p.git('checkout', '-q', 'main')
    p.commit({f'{REG}/approvals/APR-004.json': None, **approval('APR-005', [OLD_TASK], 'BSL-1')})
    p.git('checkout', '-q', '-B', 'work')
    change_and_answer(p, WORD)
    p.commit(p.edit(BASE, lambda b: b['entries'][0].update(approval_id='APR-005')))
    c.verdict(p, 'the main branch lost the approval of an entry, and the change names another old one', 1, 'no valid approval of the owner names it')
    p.commit(approval('APR-004', [OLD_TASK], 'BSL-1') | p.edit(BASE, lambda b: b['entries'][0].update(approval_id='APR-004', fix_by='2099-01-01')))
    c.verdict(p, 'the lost approval comes back with a later date for the entry', 1, 'no valid approval of the owner names it')
    uncovered = 'no valid approval of the owner covers the connection or the baseline'
    good_text = 'Approve the first baseline. Not covered: other work'
    for text, good, more in ((good_text, True, {}), ('Builds the task. Not covered: approving the baseline', False, {}), ('Do not approve the baseline', False, {}),
                             (good_text, False, {'end': '2026-12-30T09:00:00Z'}), (good_text, False, {'scope': [OLD_TASK]})):
        p = c.empty()
        p.git('checkout', '-q', 'main')
        p.commit(p.edit(BASE, lambda b: (b.pop('first_status'), b.pop('baseline_approval_id'))))
        p.git('checkout', '-q', '-B', 'work')
        p.commit({f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'), **approval('APR-004', **{'scope': [TASK], 'conditions': text, **more}), **p.edit(BASE, lambda b: b.update(baseline_approval_id='APR-004'))})
        _, o, _ = p.run(tasks=[TASK])
        c.expect(f'an approval of the baseline that says "{text}" {more}', any(r['why'] == uncovered for r in o['reasons']) != good, o['reasons'])
    # the first baseline has to be approved before entries of a later kind
    p, at = old_project(c, listed=False)
    p.git('checkout', '-q', 'main')
    p.commit(p.edit(BASE, lambda b: (b.pop('first_status'), b.pop('baseline_approval_id'))))
    p.git('checkout', '-q', '-B', 'work')
    p.commit({f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'), **old_breach(p), **approval('APR-004', [OLD_TASK], 'BSL-1'), **p.edit(BASE, lambda b: b['entries'].append(entry(at)))})
    c.verdict(p, 'a later entry before the first baseline', 1, 'its case does not fit: the first baseline is not approved yet', tasks=[TASK])


@case
def baseline_records_that_it_names(c):
    """What the baseline names has to stay as it is, and one that the main branch lost comes back only as it was."""
    gone = 'a record or a stored result that this record names is missing'
    p, at = old_project(c)
    change_and_answer(p, WORD)
    q = p.copy(p.root + 'task')
    q.commit({f'{REG}/tasks/{OLD_TASK}.json': None})
    c.verdict(q, 'the task of an entry is gone', 1, gone, '')
    q, at = old_project(c, record=lambda p, rule: {path: {k: v for k, v in r.items() if k != 'task_ids'} for path, r in old_breach(p, rule).items()})
    change_and_answer(q, WORD)
    c.verdict(q, 'the proof of an entry names no task', 0)
    q.commit({f'{REG}/tasks/{OLD_TASK}.json': None})
    c.verdict(q, 'only the entry names the task that is gone', 1, gone, '')
    status, altered = f'{RESULTS}/status-1.json', 'the change removes or alters the stored output of the first status'
    for label, files in (('gone', {status: None}), ('altered', p.edit(status, lambda o: o.update(warnings=['x'])))):
        q = p.copy(p.root + label)
        q.commit(files)
        c.verdict(q, f'the output of the first status is {label}', 1, altered)
    # a broken output on the main branch can be repaired
    p = c.empty()
    p.git('checkout', '-q', 'main')
    good = p.files[status]
    p.commit({status: {'format': 'lost'}})
    p.git('checkout', '-q', '-B', 'work')
    p.commit({f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'), status: good})
    _, o, _ = p.run(tasks=[TASK])
    c.expect('the repair of the first status is stopped', not any(r['why'] == altered for r in o['reasons']), o['reasons'])
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(approval('APR-009', ['TASK-000'], 'connect the project') | p.edit(BASE, lambda b: b['connected'].update(approval_id='APR-009')))
    p.git('checkout', '-q', '-B', 'work')
    change_and_answer(p, WORD)
    c.verdict(p, 'the connection has an approval of its own', 0)
    p.commit({f'{REG}/approvals/APR-009.json': None})
    c.verdict(p, 'the approval of the connection is gone', 1, gone, '')
    # the main branch lost the approval of the baseline
    uncovered, not_ready = 'no valid approval of the owner covers the connection or the baseline', 'the project has no approved baseline, conventions record or first status yet'
    for label, record, good in (('by the author', {'approver': AUTHOR}, False), ('for something else', {'conditions': 'x'}, False), ('that starts later', {'granted_at': '2027-01-02T00:00:00Z'}, False), ('as it was, though it has ended', {'expires_at': '2026-12-30T09:00:00Z'}, True)):
        p = c.empty()
        p.git('checkout', '-q', 'main')
        path, (_, body) = f'{REG}/approvals/APR-003.json', *approval('APR-003', ['TASK-000'], 'connect the project and approve the baseline').items()
        p.commit({path: None})
        p.git('checkout', '-q', '-B', 'work')
        p.commit({f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'), path: {**body, **record}} | p.result('RES-note', 'review', [(SOFT, REVIEW, 'PASSED', {})]))
        _, o, _ = p.run(tasks=[TASK])
        c.expect(f'a lost approval that comes back {label}', any(r['why'] == uncovered for r in o['reasons']) != good, o['reasons'])
        add_change(p, WORD)
        c.verdict(p, f'other work together with the approval, {label}', 1, not_ready, tasks=[TASK])
    # an output from before a breach was recorded
    p, at = old_project(c, listed=False)
    p.git('checkout', '-q', 'main')
    p.commit(p.edit(BASE, lambda b: b.pop('first_status')))
    head = p.git('rev-parse', 'HEAD')
    q = p.copy(p.root + 'together')
    q.git('checkout', '-q', '-B', 'work')
    q.commit({status: status_output(head, 'PARTLY_ENFORCED', 0), f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'), **old_breach(q),
              **q.edit(BASE, lambda b: b.update(first_status={'status': 'PARTLY_ENFORCED', 'commit': head, 'date': '2026-12-29', 'output': status}))})
    c.verdict(q, 'a first status together with a breach of the main branch', 1, 'the first status is not the output of this command for the approved baseline', tasks=[TASK])
    p.commit(old_breach(p))
    p.git('checkout', '-q', '-B', 'work')
    p.commit({status: status_output(head, 'PARTLY_ENFORCED', 0), f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'),
              **p.edit(BASE, lambda b: b.update(first_status={'status': 'PARTLY_ENFORCED', 'commit': head, 'date': '2026-12-29', 'output': status}))})
    c.verdict(p, 'a first status from before the breach', 1, 'the first status is not the output of this command for the approved baseline', tasks=[TASK])


@case
def baseline_check_not_built(c):
    """Where the only checks are not built yet, a reviewer can show the breach (GOV-EXC-008, "Proof")."""
    rule = next(i for i, r in sorted(c.harness.rules.items()) if r['exception'] != 'none' and r['proof'] in rv.BY_CHECK and r['checks'] and set(r['checks'].values()) == {'listed, not built'})
    p, at = old_project(c, listed=False)
    proof = old_breach(p, rule)
    change_and_answer(p, WORD)
    p.commit(proof | approval('APR-004', [OLD_TASK], 'BSL-1') | p.edit(BASE, lambda b: b['entries'].append(entry(at, rule))))
    c.verdict(p, 'a breach of a rule whose check is not built', 0)
    rule = next((i for i, r in sorted(c.harness.rules.items()) if r['exception'] != 'none' and r['proof'] in rv.BY_CHECK and len(set(r['checks'].values())) > 1 and 'listed, not built' in r['checks'].values()), None)
    if rule:
        p, at = old_project(c, listed=False)
        proof = old_breach(p, rule)
        change_and_answer(p, WORD)
        p.commit(proof | approval('APR-004', [OLD_TASK], 'BSL-1') | p.edit(BASE, lambda b: b['entries'].append(entry(at, rule))))
        c.verdict(p, 'a breach of a rule with one check that is built', 1, 'a check for this rule exists, so a run has to show the breach')
    c.expect('no rule has a built and an unbuilt check', rule)


@case
def baseline_shows_no_text(c):
    """A made-up reference or file name is not printed, and the state of GOV-EXC-008 is not better than the baseline."""
    words = 'salary-is-90000'
    p, at = old_project(c, listed=False)
    p.git('checkout', '-q', 'main')
    p.commit(p.result('RES-odd', 'review', [(LISTED, REVIEW, 'FAILED', {'evidence': [{'kind': 'code', 'ref': f'{words}:1', 'environment': 'source'}]})], scope='project', tasks=(OLD_TASK,)))
    _, o, message = p.run(base=None, propose=True)
    c.expect('a made-up file name is proposed', o and not o['entries'] and words not in json.dumps(o), message or o)
    p, at = old_project(c)
    change_and_answer(p, {'lib/new.py': OLD_CODE})
    p.commit(p.edit(BASE, lambda b: b['entries'][0]['place'].update(file=f'lib/{words}.py')))
    o = c.verdict(p, 'a copy, and a made-up file name', 1, 'the change has the breach of a baseline entry once more')
    c.expect('the made-up file name is printed', words not in json.dumps(o), o['reasons'])

    def state(p):
        return [r['state'] for r in p.run()[1]['results'] if (r['rule'], r['proof']) == ('GOV-EXC-008', 'automatic check')]
    p, at = old_project(c)
    change_and_answer(p, WORD)
    c.expect('a good baseline is not PASSED', state(p) == ['PASSED'], state(p))
    p, at = old_project(c, listed=False)
    p.git('checkout', '-q', 'main')
    p.commit(old_breach(p))
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, WORD)
    c.expect('a baseline that lacks a breach is PASSED', state(p) != ['PASSED'], state(p))
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({rv.CONVENTIONS: None})
    p.git('checkout', '-q', '-B', 'work')
    p.commit({f'{REG}/tasks/{TASK}.json': task(), rv.CONVENTIONS: c.good.files[rv.CONVENTIONS]})
    c.expect('a baseline without a conventions record on the main branch is PASSED', state(p) != ['PASSED'], state(p))


@case
def baseline_leaving(c):
    p, at = old_project(c)
    change_and_answer(p, {OLD: OLD_CODE.replace('line 15 ', 'the fixed line 15 ')})
    c.verdict(p, 'the breach is fixed, and nobody has confirmed it', 1, 'FAILED', LISTED)
    ends = {'finding': 'FND-1', 'ends': 'RES-old', 'evidence': [{'kind': 'code', 'ref': f'{OLD}:15', 'environment': 'source'}]}
    p.commit(p.result('RES-fixed', 'review', [(LISTED, REVIEW, 'PASSED', ends)], time='2026-12-30T11:00:00Z'))
    o = c.verdict(p, 'the fix is confirmed', 0)
    c.expect('a fixed entry still counts as a breach', o['project']['status'] == 'PARTLY_ENFORCED' and not o['project']['overdue_entries'], o['project']['status'])
    _, o, message = p.run(now=NOW.replace(year=2027, month=3))
    c.expect('a fixed entry is overdue', o and not o['project']['overdue_entries'], message)
    p.commit(p.edit(BASE, lambda b: b['entries'].clear()))
    c.verdict(p, 'the entry leaves', 0)
    p, at = old_project(c)
    change_and_answer(p, WORD)
    q = p.copy(p.root + 'gone')
    q.commit(q.edit(BASE, lambda b: b['entries'].clear()))
    c.verdict(q, 'the entry of an open breach is removed', 1, 'the change removes a baseline entry, and nobody has confirmed that the breach is fixed')
    q.commit({f'{RESULTS}/RES-old.json': None})
    c.verdict(q, 'the entry and its proof are removed', 1, 'the change removes a baseline entry, and nobody has confirmed that the breach is fixed')
    q, at = old_project(c, record=lambda p, rule: {})
    change_and_answer(q, WORD)
    q.commit(q.edit(BASE, lambda b: b['entries'].clear()))
    c.verdict(q, 'an entry whose proof was never there is removed', 1, 'the change removes a baseline entry, and nobody has confirmed that the breach is fixed')
    q = p.copy(p.root + 'approval')
    q.commit({f'{REG}/approvals/APR-004.json': None})
    c.verdict(q, 'the approval of an entry is gone', 1, 'a record or a stored result that this record names is missing')
    q = p.copy(p.root + 'later')
    q.commit(q.edit(BASE, lambda b: b['entries'][0].update(fix_by='2028-01-01')))
    c.verdict(q, 'a later date with the old approval', 1, 'a baseline entry does not count: no valid approval of the owner names it')
    q.commit({**approval('APR-005', [OLD_TASK], 'BSL-1', start='2026-12-30T10:00:00Z'), **q.edit(BASE, lambda b: b['entries'][0].update(approval_id='APR-005'))})
    c.verdict(q, 'a later date with a new approval', 0)
    q = p.copy(p.root + 'waived')
    q.commit({f'{REG}/waivers/WVR-001.json': {**waiver(LISTED), 'scope': [OLD_TASK]}})
    o = c.verdict(q, 'a waiver for the entry', 0)
    c.expect('a waived entry still counts as an open breach', o['project']['status'] == 'PARTLY_ENFORCED', o['project']['status'])


@case
def baseline_first_status(c):
    path = f'{RESULTS}/status-1.json'
    for label, edit in (('the output is missing', None), ('the output says something else', lambda o: o['project'].update(status='NOT_COMPLIANT')), ('the output is for another commit', lambda o: o.update(commit='a' * 40)),
                        ('the output is for another day', lambda o: o['project'].update(date='2026-12-28'))):
        p = c.empty()
        p.git('checkout', '-q', 'main')
        p.commit({path: None} if not edit else p.edit(path, edit))
        p.git('checkout', '-q', '-B', 'work')
        change_and_answer(p, WORD)
        c.verdict(p, label, 1, 'the project has no approved baseline, conventions record or first status yet')
    first = 'the first status is not the output of this command for the approved baseline'
    for label, status, entries, more, why in (('it fits', 'NOT_COMPLIANT', 1, {}, None), ('better than the entries allow', 'PARTLY_ENFORCED', 1, {}, first), ('for another number of entries', 'NOT_COMPLIANT', 0, {}, first),
                                              ('fully verified', 'FULLY_VERIFIED', 1, {}, first), ('fully verified, with no entry', 'FULLY_VERIFIED', 0, {}, first), ('no entry', 'PARTLY_ENFORCED', 0, {}, None), ('without an approved baseline', 'NOT_COMPLIANT', 1, {'baseline_approval_id': None}, first)):
        p, at = old_project(c, listed='no entry' not in label)
        p.git('checkout', '-q', 'main')
        p.commit(p.edit(BASE, lambda b: (b.pop('first_status'), [b.pop(k) for k in more])))
        head = p.git('rev-parse', 'HEAD')
        p.git('checkout', '-q', '-B', 'work')
        p.commit({path: status_output(head, status, entries), f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'),
                  **p.edit(BASE, lambda b: b.update(first_status={'status': status, 'commit': head, 'date': '2026-12-29', 'output': path}))})
        _, o, message = p.run(tasks=[TASK])
        found = {r['why'] for r in o['reasons']} if o else {message}
        c.expect(f'the first status: {label}', (first in found) == bool(why) and 'FAILED' not in found, found)
    not_ready = 'the project has no approved baseline, conventions record or first status yet'
    p = c.project()
    p.commit({f'{REG}/approvals/APR-003.json': None})
    c.verdict(p, 'the approval of the baseline is gone', 1, not_ready)
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit({rv.CONVENTIONS: None})
    p.git('checkout', '-q', '-B', 'work')
    add_change(p, WORD)
    c.verdict(p, 'the main branch has no conventions record', 1, not_ready, tasks=[TASK])
    p = c.empty()
    p.git('checkout', '-q', '-b', 'side', 'main~1')
    p.commit({'docs/side.md': 'x\n'})
    side = p.git('rev-parse', 'HEAD')
    p.git('checkout', '-q', 'main')
    for label, change, output in (('a commit that is not on the main branch', {'commit': side}, status_output(side, 'PARTLY_ENFORCED', 0)), ('an output without its format', {}, lambda o: {k: v for k, v in o.items() if k != 'format'})):
        q = p.copy(p.root + label.replace(' ', ''))
        q.commit({path: output(q.files[path]) if callable(output) else output, **q.edit(BASE, lambda b: b['first_status'].update(change))})
        q.git('checkout', '-q', '-B', 'work')
        add_change(q, WORD)
        c.verdict(q, f'the first status names {label}', 1, not_ready, tasks=[TASK])
    p = c.project()
    p.commit(p.edit(BASE, lambda b: b['first_status'].update(date='2026-12-28')))
    c.verdict(p, 'the change alters the first status', 1, 'the change alters the approval of the baseline or the first status')
    p = c.empty()
    p.git('checkout', '-q', 'main')
    p.commit(p.edit(BASE, lambda b: (b.pop('first_status'), b.pop('baseline_approval_id'))))
    p.git('checkout', '-q', '-B', 'work')
    p.commit({f'{REG}/tasks/{TASK}.json': task(reviewers=[REVIEWER], review_outcome='APPROVE'), **p.edit(BASE, lambda b: b.update(baseline_approval_id='APR-003'))})
    c.verdict(p, 'an approval that names neither the change nor an entry', 1, 'no valid approval of the owner covers the connection or the baseline', tasks=[TASK])
    p.commit({**approval('APR-004', [TASK], 'builds the task'), **p.edit(BASE, lambda b: b.update(baseline_approval_id='APR-004'))})
    c.verdict(p, 'an approval of the task that does not speak of a baseline', 1, 'no valid approval of the owner covers the connection or the baseline', tasks=[TASK])
    p.commit(approval('APR-004', [TASK], 'approve the first baseline'))
    _, o, _ = p.run(tasks=[TASK])
    c.expect('an approval of the baseline does not count', not any('covers the connection' in r['why'] for r in o['reasons']), o['reasons'])


@case
def baseline_found_by_a_check(c):
    rule = next(i for i, r in sorted(c.harness.rules.items()) if r['exception'] != 'none' and 'CHK-SUPPRESSION-WAIVER' in r['checks'])
    proof = c.harness.by_check(rule)[0]
    version = c.harness.check_version('CHK-SUPPRESSION-WAIVER')
    finding = {'check': 'CHK-SUPPRESSION-WAIVER', 'place': f'{OLD}:15', 'context_hash': lines_hash(OLD_CODE, 15)}
    by = {'found_by': {'check': 'CHK-SUPPRESSION-WAIVER', 'version': version}, 'finding_id': 'FND-9'}

    def run(p, rule, **more):
        return p.result('RES-old', 'check', [(rule, proof, 'FAILED', {'finding': {**finding, **more}})], check='CHK-SUPPRESSION-WAIVER', scope='project', time='2026-12-30T09:00:00Z')
    p, at = old_project(c, rule=rule, record=run, **by)
    change_and_answer(p, {OLD: 'x\n' + OLD_CODE})
    c.verdict(p, 'a check found the old breach', 0)
    p.commit(p.result('RES-now', 'check', [(rule, proof, 'FAILED', {'finding': {**finding, 'place': f'{OLD}:16'}})], check='CHK-SUPPRESSION-WAIVER'))
    c.verdict(p, 'the same check finds it one line lower', 0)
    q = p.copy(p.root + 'other')
    q.commit(q.result('RES-now', 'review', [(rule, proof, 'FAILED', {'finding': {**finding, 'check': 'CHK-LINT-FORMAT-TYPES'}})]))
    c.verdict(q, 'a breach that another check found in the same line', 1, 'FAILED', rule)
    p.commit(p.result('RES-now', 'check', [(rule, proof, 'FAILED', {'finding': {**finding, 'place': f'{OLD}:20', 'context_hash': lines_hash(OLD_CODE, 19)}})], check='CHK-SUPPRESSION-WAIVER'))
    c.verdict(p, 'the check finds another place', 1, 'FAILED', rule)
    for label, record, more, why in (('an entry for the whole project, though the check names a line', run, {'place': {'project': 'x'}}, 'does not show the breach at this place'),
                                     ('another check with the same version', run, {'found_by': {**by['found_by'], 'check': 'CHK-SECRETS-TREE'}}, 'another check, or another version'),
                                     ('another version of the check', run, {'found_by': {**by['found_by'], 'version': 'old'}}, 'another check, or another version'),
                                     ('a place that the hash does not fit', lambda p, rule: run(p, rule, place=f'{OLD}:14'), {}, 'does not show the breach at this place'),
                                     ('a reviewer instead of the check', lambda p, rule: old_breach(p, rule, proof=proof), {'found_by': 'review', 'finding_id': 'FND-1'}, 'a check for this rule exists')):
        p, at = old_project(c, listed=False)
        files = record(p, rule)
        change_and_answer(p, WORD)
        p.commit({**files, **approval('APR-004', [OLD_TASK], 'BSL-1'), **p.edit(BASE, lambda b: b['entries'].append(entry(at, rule, **{**by, **more})))})
        o = c.verdict(p, label, 1)
        c.expect(f'{label}: not explained', any(why in r['why'] for r in o.get('reasons', [])), [r['why'] for r in o.get('reasons', [])])


@case
def baseline_proposal(c):
    p, at = old_project(c, listed=False)
    p.git('checkout', '-q', 'main')
    p.commit(old_breach(p) | p.result('RES-whole', 'review', [(DECIDED, REVIEW, 'FAILED', {'finding': 'FND-2', 'evidence': [{'kind': 'document', 'ref': 'docs/plan.md', 'environment': 'source'}]})], scope='project', tasks=(OLD_TASK,)))
    before = rr._snapshot(p.root)
    code, o, message = p.run(base=None, propose=True)
    c.expect('no proposal', code == 3 and [e['id'] for e in o['entries']] == ['BSL-1', 'BSL-2'] and not o['without_proof'], message or o)
    c.expect('the proposal wrote something', before == rr._snapshot(p.root))
    q = p.copy(p.root + 'odd')
    q.commit({f'src/{SECRET}.py': OLD_CODE})
    odd = q.result('RES-name', 'review', [(LISTED, REVIEW, 'FAILED', {'evidence': [{'kind': 'code', 'ref': f'src/{SECRET}.py:15', 'environment': 'source'}]})], scope='project', tasks=(OLD_TASK,))
    lost = q.result('RES-lost', 'review', [(LISTED, REVIEW, 'FAILED', {'covers': {'all': 'a' * 64}})], scope='project', tasks=(OLD_TASK,))
    q.commit(odd | lost)
    _, other, _ = q.run(base=None, propose=True)
    c.expect('a file name that looks like a secret is proposed', len(other['entries']) == 3 and SECRET not in json.dumps(other), other)
    c.expect('a record about other files is proposed', [x['record'] for x in other['without_proof']] == ['RES-lost'], other['without_proof'])
    places = {e['rule_id']: e['place'] for e in o['entries']}
    c.expect('the place is not the shown one', places == {LISTED: {'file': OLD, 'context_hash': lines_hash(OLD_CODE, 15)}, DECIDED: {'project': ''}}, places)
    good = lambda b: rv.valid(b, rv.schema('baseline.schema.json'), 'baseline.schema.json')
    base = p.files[BASE]
    c.expect('an entry without the answers of people follows the format', not good({**base, 'entries': o['entries'][:1]}))
    filled = {**o['entries'][0], 'task_id': OLD_TASK, 'owner_role': 'maintainer', 'fix_by': '2027-02-28', 'origin': 'older than the rule', 'approval_id': 'APR-004'}
    c.expect('a completed entry does not follow the format', good({**base, 'entries': [filled]}))
    p.commit({**approval('APR-004', [OLD_TASK], 'BSL-1'), BASE: {**base, 'entries': [filled]}})
    _, o, message = p.run(base=None, propose=True)
    c.expect('a breach that has an entry is proposed again', o and [(e['id'], e['rule_id']) for e in o['entries']] == [('BSL-2', DECIDED)], o or message)


@case
def baseline_places(c):
    """Which lines of code a record shows. None means that nobody can say, so nothing is lifted."""
    p, at = old_project(c, listed=False)
    p.commit({'src/two.py': OLD_CODE, 'docs/page.md': OLD_CODE})
    side = p.git('rev-parse', 'HEAD')
    v = rv.Verdict(p.root, None, now=NOW)
    v.baseline.main = at  # as if the last commit were another branch
    both = {'files': [{'path': f, 'sha256': files_hash(OLD_CODE)} for f in (OLD, 'src/two.py')]}

    def places(*refs, commit=at, covers=None, **more):
        r = next(iter(p.result('RES-x', 'review', [(LISTED, REVIEW, 'FAILED', {'evidence': [{'kind': 'code', 'ref': x, 'environment': 'source'} for x in refs], **more})]).values()))
        found = v.baseline.shown_places(rv.Entry({**r, 'commit': commit, 'covers': covers or both}, r['results'][0], True))
        return found and {h: path for h, (_, path) in found.items()}
    here = {lines_hash(OLD_CODE, 15): OLD}
    c.expect('the place is not found', places(f'{OLD}:15') == here, places(f'{OLD}:15'))
    c.expect('a second place in one reference is left out', set(places(f'{OLD}:15, {OLD}:5 at 12:30', covers={'all': 'a' * 64}) or ()) == {lines_hash(OLD_CODE, 15), lines_hash(OLD_CODE, 5)})
    c.expect('a file that does not exist is a place', places('src/none.py:1', covers={'all': 'a' * 64}) is None)
    c.expect('a line that does not exist is left out', places(f'{OLD}:15', f'{OLD}:99') is None)
    v.head = side
    c.expect('a document is a place in the code', places(f'{OLD}:15', 'docs/page.md:9', commit=side, covers={'all': 'a' * 64}) == here)
    c.expect('a file that the record is not about is a place', places(f'{OLD}:15', 'src/two.py:9', commit=side, covers={'files': both['files'][:1]}) == here)
    v.head = at
    c.expect('a commit that is on neither branch is read', places(f'{OLD}:15', commit=side) is None)
    finding = {'check': 'CHK-SUPPRESSION-WAIVER', 'place': f'{OLD}:15', 'context_hash': lines_hash(OLD_CODE, 15)}
    c.expect('the place of a finding is not found', places(OLD, finding=finding) == here)
    c.expect('a finding whose hash is for another line', places(OLD, finding={**finding, 'place': f'{OLD}:14'}) is None)


def run_case(n, folder, only=None):
    """In a process of its own: the harness is read once, and the good project copied for each case."""
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    harness = rv.Harness()
    harness.decided |= {DECIDED}  # no rule for every change is decided by a review alone, so this one is taken as if the owner had added its area
    rv.Harness = lambda: harness
    # the patterns of check_outputs.py instead of Gitleaks: the same result on every machine, and three times as fast
    rv.co.shutil = types.SimpleNamespace(**{**vars(shutil), 'which': lambda name, *a, **k: None if name == 'gitleaks' else shutil.which(name, *a, **k)})
    good = connected_project(os.path.join(folder, 'good'), harness)
    add_change(good, {APP: 'one\ntwo\nthree\n'})
    answer_all(good)
    code, o, message = good.run()
    problems = [] if code == 0 else [f"the good project: exit code {code} {message} {[(r['why'], r['rule']) for r in o['reasons']] if o else ''}"]
    for f in CASES[n[0]::n[1]] if not only else [f for f in CASES if f.__name__ in only]:
        c = Case(folder, good, harness, f.__name__)
        try:
            f(c)
        except Exception as e:
            t = e.__traceback__
            while t.tb_next:
                t = t.tb_next
            c.problems.append(f'{f.__name__}: stopped with {type(e).__name__}: {str(e)[:200]} (line {t.tb_lineno})')
        problems += c.problems
    return problems


def self_test(only=None):
    if not shutil.which('git'):
        return ['git not installed: self-test needs it']
    parts = 1 if only else min(6, os.cpu_count() or 1)
    with tempfile.TemporaryDirectory() as t:
        runs = []
        for i in range(parts):
            folder = os.path.join(os.path.realpath(t), str(i))
            os.makedirs(folder)
            runs.append(subprocess.Popen([sys.executable, '-I', os.path.abspath(__file__), str(i), str(parts), folder, *(only or ())], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
        problems = []
        for r in runs:
            out, err = r.communicate()
            problems += json.loads(out) if r.returncode == 0 else [f'a part of the self-test stopped: {err.strip()[-300:]}']
        return problems


if __name__ == '__main__':
    if len(sys.argv) == 1:
        found = self_test()
        print('\n'.join(found) or 'self-test: every case behaved as expected')
        sys.exit(1 if found else 0)
    print(json.dumps(run_case((int(sys.argv[1]), int(sys.argv[2])), sys.argv[3], sys.argv[4:])))
