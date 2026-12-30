#!/usr/bin/env python3
"""Rule index (K100 CHK-KB-RULE-INDEX; DESIGN-ENF-002 section 4): one entry for every approved rule and every playbook
completion criterion, generated from the knowledge base. Nobody edits it by hand and it holds no rule text (GOV-SSOT-001).

  python3 -I kb/tools/gen_rule_index.py              writes kb/policy/rule-index.json
  python3 -I kb/tools/gen_rule_index.py --check      compares it with a fresh generation and looks for new mandatory rules
                                                     without a mechanism; writes nothing
  python3 -I kb/tools/gen_rule_index.py --self-test

--base REF: the version that says which mandatory rules are new. Default: where HEAD left origin/main, or the commit
before HEAD when HEAD is on it.

Sources: the rule headings and fields, rule-proof-map.csv, rule-triggers.csv, the K100 tables and area states, the K084
tracks, playbook-criteria.csv and rule-mechanisms.csv. An entry says how a rule is meant to be proved and whether a check
is linked. It never says that a rule is met.

Exit code 0: current and complete. 1: a problem was found. 2: NOT_RUN, because something could not be read, for example the
git history. Standard library only.
"""
import argparse, datetime, functools, glob, hashlib, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # sibling helpers; -I does not add it
import kb_check as kc

INDEX, CRITERIA, MECHANISMS = 'policy/rule-index.json', 'policy/playbook-criteria.csv', 'policy/rule-mechanisms.csv'
CRITERIA_COLUMNS = ('playbook', 'number', 'text_hash', 'starts_with', 'proven_by', 'not_covered')
MECHANISM_COLUMNS = ('rule_id', 'review_question', 'gap_approval', 'gap_task', 'gap_date')
CLASSES = {'automatic check': 'A', 'executed test': 'A', 'gateway control': 'A', 'validated record': 'B', 'independent review': 'C',
           'owner approval': 'D'}
WORKING = {'can block', 'reports only', 'follows project CI'}  # a linked check that is built and may become blocking
# Where K084 makes a result due: track -> the stage, in the words of the Tracks table. "after X" means when X has ended.
STEPS = {
    'before design approval': {'DESIGN_FIRST': 'K083'},
    'before work starts': {'DESIGN_FIRST': 'K077', 'STANDARD': 'K070', 'LIGHT': 'LIGHT procedure'},
    'during the run': {'INCIDENT': 'K027', 'ASSESS': 'K070, then the playbook from the ASSESS table', 'DESIGN_FIRST': 'K082', 'LIGHT': 'LIGHT procedure', 'STANDARD': 'K082'},
    'before done': {'DESIGN_FIRST': 'K082', 'LIGHT': 'LIGHT procedure', 'STANDARD': 'K082'},
    'before release': {'DESIGN_FIRST': 'after K082', 'STANDARD': 'after K082'},
    'before a report is accepted': {'ASSESS': 'the playbook from the ASSESS table'},
    'before an incident closes': {'INCIDENT': 'K027'},
    'on a schedule': {},
}


class NotRun(Exception):
    pass


def digest(text):
    """Hash of a text with its white space made equal, so that a new line break is not a new version."""
    return hashlib.sha256(' '.join(text.split()).encode()).hexdigest()[:16]


def read(kb, rel):
    try:
        with open(os.path.join(kb, rel), encoding='utf-8', newline='') as f:
            return f.read()
    except (OSError, UnicodeDecodeError):
        raise NotRun(f'{rel} cannot be read')


def rows(kb, rel, columns, errs):
    out = []
    for cells in kc.csv_rows(rel, read(kb, rel), columns, errs):
        if len(cells) != len(columns):
            errs.append(f'{rel}: {len(cells)} cells instead of {len(columns)}: {cells[:1]}')
        else:
            out.append(dict(zip(columns, cells)))
    return out


def documents(kb):
    """{ID: (path, front matter, body)} of every document with front matter."""
    out = {}
    for path in sorted(glob.glob(os.path.join(kb, '**', '*.md'), recursive=True)):
        rel = os.path.relpath(path, kb).replace(os.sep, '/')
        if rel.startswith('tools/'):
            continue
        fm, body = kc.parse_front_matter(read(kb, rel).replace('\r\n', '\n'))
        if fm and fm.get('id'):
            out[fm['id']] = (rel, fm, body)
    return out


def table(body, heading, first):
    """Rows, as lists of cells, of the table under a heading whose first header cell is `first`."""
    part = re.split(r'^#{2,3} ', body.partition(heading + '\n')[2], maxsplit=1, flags=re.M)[0]
    found, on = [], False
    for line in part.splitlines():
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line)[1:-1]] if line.startswith('|') else None
        if cells is None:
            on = False
        elif cells[0] == first:
            on = True
        elif on and not set(''.join(cells)) <= set('-: '):
            found.append(cells)
    return found


def closure(ids, docs):
    seen, todo = set(), list(ids)
    while todo:
        d = todo.pop()
        if d not in seen:
            seen.add(d)
            todo += docs[d][1].get('depends_on', []) if d in docs else []
    return sorted(seen)


def area_states(k100, errs):
    found = {r[0].strip('` '): r[1] for r in table(k100, '## Area states (GOV-DOD-008)', 'Area')}
    if 'Every area' not in found or set(found.values()) - {'REPORTING', 'ENFORCED'}:
        errs.append('K100: the table of area states cannot be read')
    return found


def failure(row, state):
    """What the rules ask when a result is bad or missing (GOV-DOD-007, GOV-DOD-008, GOV-EXC-007). It does not say that a
    program stops anything: that is `check_state`."""
    if row['level'] == 'SHOULD':
        return 'not followed: needs a recorded reason; no result: listed'
    if state == 'ENFORCED' or row['assess_rule_when_building']:
        return 'failed or no result: the step may not happen'
    return 'failed: the step may not happen; no result: listed'


def build(kb):
    """(index, problems)"""
    errs, docs = [], documents(kb)
    for need in ('K084', 'K100'):
        if need not in docs:
            raise NotRun(f'{need} is missing')
    k100 = docs['K100'][2]
    checks, links, bad = kc.catalog_rule_checks(k100)
    errs += bad
    states = area_states(k100, errs)
    tracks = {r[0]: ' '.join(r[2:3]) for r in table(docs['K084'][2], '### Tracks', 'Track')}
    for when, steps in STEPS.items():
        for track, step in steps.items():
            if step.removeprefix('after ') not in tracks.get(track, ''):
                errs.append(f'K084: track {track} no longer has {step!r}; correct STEPS in gen_rule_index.py')
    mapped = {r['rule_id']: r for r in rows(kb, 'policy/rule-proof-map.csv', kc.MAP_COLUMNS, errs)}
    index = {'about': 'Generated by kb/tools/gen_rule_index.py from the knowledge base. Do not edit. It shows how each rule is meant to be proved, not that it is met.',
             'steps': STEPS, 'documents': {}, 'rules': {}, 'criteria': {}}
    known = {r['id'] for _, _, b in docs.values() for r in kc.parse_rules(b)}
    for did, (rel, fm, body) in sorted(docs.items()):
        if fm.get('status') != 'approved':
            continue
        found = [r for r in kc.parse_rules(body) if r['fields'].get('Status') == 'approved']
        if found:
            index['documents'][did] = {'path': rel, 'version': fm['version'], 'area_state': states.get(did, states.get('Every area')),
                                       'depends_on_all': closure(fm.get('depends_on', []), docs)}
        for m in re.finditer(r'^### (\S+) · .*\n((?:(?!#{2,3} ).*\n?)*)', body, re.M):
            if re.split(r'^- \*\*[A-Z][a-z]+:\*\*.*$', m.group(2), flags=re.M)[-1].strip() and m.group(1) in known:
                errs.append(f'{m.group(1)}: text after the fields of the rule, which no hash covers; move it into the statement')
        for r in found:
            row = mapped.get(r['id'])
            if not row or row['blocks'] not in STEPS:
                errs.append(f"{r['id']}: no usable row in rule-proof-map.csv")
                continue
            names = row['existing_checks'].split()
            index['rules'][r['id']] = {
                'level': r['level'], 'document': did, 'text_hash': digest(r['level'] + ' ' + r['statement']),
                'applies_when': row['applies_when'].split(' or '),
                'cites': sorted(set(kc.RULE_REF.findall(r['statement'])) & known - {r['id']}),
                'due': row['blocks'],
                'class': CLASSES.get(row['proof'], '?'), 'proof': row['proof'], 'also_needs': row['also_needs'].split(' + ') if row['also_needs'] else [],
                'evidence': row['evidence'].split(' + '),
                'verification_hash': digest(r['fields'].get('Verification', '')),
                'checks': {n: kc.map_state({n}, checks) for n in names}, 'check_state': row['state_today'],
                'catalog_state': kc.map_state(links.get(r['id'], set()), checks),
                'marked': row['assess_rule_when_building'], 'failure': failure(row, index['documents'][did]['area_state']), 'exception': row['exception']}
    proven = {}
    for c in rows(kb, CRITERIA, CRITERIA_COLUMNS, errs):
        key = f"{c['playbook']}-{c['number']}"
        if key in proven:
            errs.append(f'{key}: more than one row in playbook-criteria.csv')
        proven[key] = c
    for key, (did, text) in criteria(docs, errs).items():
        c = proven.pop(key, None)
        if not c:
            errs.append(f'{key}: criterion without a row in playbook-criteria.csv')
            continue
        if c['text_hash'] != digest(text) or not words(text).startswith(words(c['starts_with'])) or not c['starts_with']:
            errs.append(f'{key}: the criterion changed; check its proof, then set text_hash to {digest(text)} and starts_with to its first words')
        by = c['proven_by'].split()
        unknown = [x for x in by if x not in known and x not in checks]
        if not by or (unknown and by != ['gap']):
            errs.append(f"{key}: proven_by {c['proven_by']!r} is neither \"gap\" nor known rules or checks")
        index['criteria'][key] = {'playbook': did, 'text_hash': digest(text), 'proven_by': [] if by == ['gap'] else by, 'gap': by == ['gap'], 'not_covered': c['not_covered']}
    errs += [f'{k}: row in playbook-criteria.csv without a criterion' for k in sorted(proven)]
    return index, errs


def words(text):
    return ' '.join(re.findall(r'[a-z0-9]+', text.lower()))


def criteria(docs, errs=None):
    """{K082-3: (K082, text)} for each check box under "Completion criteria" of an approved playbook."""
    out = {}
    for did, (rel, fm, body) in sorted(docs.items()):
        if fm.get('layer') == 'playbook' and fm.get('status') == 'approved':
            part = re.split(r'^## ', body.partition('\n## Completion criteria\n')[2], maxsplit=1, flags=re.M)[0]
            other = [l for l in part.splitlines() if l.strip() and not l.startswith(('- [ ] ', '  '))]
            if other and errs is not None:
                errs.append(f'{did}: "Completion criteria" holds only "- [ ] " items; found {other[0][:40]!r}')
            for n, m in enumerate(re.finditer(r'^- \[ \] (.+(?:\n(?!- |\n|#).+)*)', part, re.M), 1):
                out[f'{did}-{n}'] = (did, m.group(1))
    return out


def dump(index):
    """JSON with one line for each entry, so that a change to one rule is a change to one line."""
    line = lambda v: json.dumps(v, ensure_ascii=False, sort_keys=True)
    parts = [f'{line(k)}: ' + ('{\n' + ',\n'.join(f'{line(i)}: {line(e)}' for i, e in sorted(v.items())) + '\n}' if isinstance(v, dict) else line(v))
             for k, v in index.items()]
    return '{\n' + ',\n'.join(parts) + '\n}\n'


# ---------- new mandatory rules ----------

def git(root, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(LC_ALL='C', GIT_NO_LAZY_FETCH='1', GIT_NO_REPLACE_OBJECTS='1')
    try:
        p = subprocess.run(['git', '-C', root, '-c', 'core.hooksPath=/dev/null', '-c', 'core.fsmonitor=false', *args],
                           capture_output=True, env=env, stdin=subprocess.DEVNULL)
    except OSError:
        raise NotRun('git could not be started')
    return p.stdout.decode('utf-8', 'replace') if p.returncode == 0 else None


def base_commit(root, base=None):
    if base:
        if base.startswith('-'):
            raise NotRun('the base may not start with "-"')
        found = git(root, 'merge-base', base, 'HEAD')
    else:
        found = git(root, 'merge-base', 'refs/remotes/origin/main', 'HEAD')
        if found and found == git(root, 'rev-parse', 'HEAD'):
            found = git(root, 'rev-parse', '--verify', '--quiet', 'HEAD^1^{commit}')
    if not found:
        raise NotRun('the base version is not in the git history, so new mandatory rules were not looked for')
    return found.strip()


@functools.lru_cache(maxsize=None)  # a commit does not change
def mandatory_at(root, commit, folder='kb'):
    """IDs of the approved mandatory rules at a commit."""
    names = git(root, 'ls-tree', '-r', '-z', '--name-only', commit, '--', folder + '/')
    if not names:
        raise NotRun(f'{folder}/ is not in the base version, so new mandatory rules were not looked for')
    out = set()
    for name in names.split('\0'):
        if name.endswith('.md') and not name.startswith(folder + '/tools/'):
            text = git(root, 'show', f'{commit}:{name}')
            if text is None:
                raise NotRun(f'{name} cannot be read at the base version')
            fm, body = kc.parse_front_matter(text)
            if fm and fm.get('status') == 'approved':
                out |= {r['id'] for r in kc.parse_rules(body) if r['level'] == 'MUST' and r['fields'].get('Status') == 'approved'}
    return out


def approvals_and_tasks(root, errs):
    """{approval ID: (its scope, its expiry)} and the task IDs of the harness's own registers."""
    approvals, tasks = {}, set()
    for kind in ('approvals', 'tasks'):
        for p in glob.glob(os.path.join(root, 'discovery', 'registers', kind, '*.json')):
            try:
                with open(p, encoding='utf-8') as f:
                    r = json.load(f)
                if kind == 'tasks':
                    tasks.add(r['id'])
                elif r.get('approver'):
                    approvals[r['id']] = (set(r['scope']), datetime.date.fromisoformat(r['expires_at'][:10]))
            except (OSError, ValueError, KeyError, TypeError):
                errs.append(f'{kind}/{os.path.basename(p)} cannot be read')
    return approvals, tasks


def mechanism_problems(index, old, given, approvals, tasks, today):
    """A mandatory rule that the base did not have needs a check that works, a review question, or an accepted gap. Only a
    check that K100 links to the rule counts: a rule that names a check itself has not shown that the check covers it."""
    errs, seen = [], {}
    for m in given:
        rid = m['rule_id']
        if rid in seen:
            errs.append(f'{rid}: more than one row in rule-mechanisms.csv')
        seen[rid] = m
        rule, gap = index['rules'].get(rid), [m['gap_approval'], m['gap_task'], m['gap_date']]
        if not rule:
            errs.append(f'{rid}: row in rule-mechanisms.csv for an unknown rule')
            continue
        if bool(m['review_question'].strip()) == any(gap):
            errs.append(f'{rid}: give either a review question or an accepted gap')
        elif any(gap):
            scope, until = approvals.get(gap[0], (set(), None))
            if rid not in scope or gap[1] not in tasks:
                errs.append(f'{rid}: an accepted gap needs an approval that names the rule in its scope, and a recorded task')
            try:
                late = datetime.date.fromisoformat(gap[2])
                if until and late > until:
                    errs.append(f'{rid}: the accepted gap lasts longer than its approval')
                late = late < today
            except ValueError:
                late = None
            if late is not False:
                errs.append(f"{rid}: the date of the accepted gap is {'over' if late else 'not a date'}")
        elif not m['review_question'].strip().endswith('?') or len(m['review_question'].split()) < 4 or 'independent review' not in [rule['proof'], *rule['also_needs']]:
            errs.append(f'{rid}: a review question has at least four words, ends with "?" and belongs to a rule whose proof includes an independent review')
    for rid in sorted(i for i, r in index['rules'].items() if r['level'] == 'MUST' and i not in old):
        if index['rules'][rid]['catalog_state'] not in WORKING and rid not in seen:
            errs.append(f'{rid}: new mandatory rule without a working check that K100 links to it, a review question or an accepted gap; add a row to rule-mechanisms.csv')
    return errs


def copied_text(texts, kb):
    """Rules of which ten words in a row appear in one of the texts."""
    grams, found = set(), []
    for have in (words(t).split() for t in texts):
        grams |= {' '.join(have[i:i + 10]) for i in range(len(have) - 9)}
    for _, _, body in documents(kb).values():
        for r in kc.parse_rules(body):
            w = words(r['statement']).split()
            if any(' '.join(w[i:i + 10]) in grams for i in range(len(w) - 9)):
                found.append(r['id'])
    return found


def check(kb, base=None, today=None):
    """(exit code, message)"""
    root, errs, new = os.path.dirname(kb), [], 0
    try:
        index, errs = build(kb)
        stored = read(kb, INDEX)
        if not errs and stored != dump(index):
            errs.append('rule-index.json is out of date; run: python3 -I kb/tools/gen_rule_index.py')
        given = rows(kb, MECHANISMS, MECHANISM_COLUMNS, errs)
        errs += [f'{i}: ten words of its text are in the index or in one of its data files' for i in copied_text([stored, read(kb, CRITERIA), read(kb, MECHANISMS)], kb)]
        old = mandatory_at(root, base_commit(root, base), os.path.basename(kb))
        new = len([i for i, r in index['rules'].items() if r['level'] == 'MUST' and i not in old])
        approvals, tasks = approvals_and_tasks(root, errs)
        errs += mechanism_problems(index, old, given, approvals, tasks, today or datetime.date.today())
    except NotRun as x:
        if not errs:
            return 2, f'NOT_RUN: {x}'
        errs.append(f'NOT_RUN: {x}')
    if errs:
        return 1, '; '.join(errs[:10]) + (f' and {len(errs) - 10} more' if len(errs) > 10 else '')
    gaps = sum(c['gap'] for c in index['criteria'].values())
    return 0, (f"{len(index['rules'])} rules and {len(index['criteria'])} criteria have a current entry ({gaps} criteria are gaps); "
               f'{new} new mandatory rules, each with a mechanism or an accepted gap')


# ---------- self-test ----------

NEW_RULE = """
### GOV-PRIN-999 · MUST

Paint every planted fence green.

- **Concepts:** C001
- **Sources:** self-test
- **Origin:** decision
- **Status:** approved
- **Verification:** Look at the fence.
- **Enforceability:** E-JUDG
- **Checks:** —
"""


def self_test(kb=os.path.dirname(HERE)):
    """Plants faults in a copy of the knowledge base that has its own git history. Returns the problems."""
    if not shutil.which('git'):
        return ['git not installed: the self-test needs it']
    problems, today = [], datetime.date(2026, 6, 15)
    with tempfile.TemporaryDirectory(prefix='gen-rule-index-') as tmp:
        root = os.path.join(tmp, 'r')
        copy = os.path.join(root, 'kb')
        shutil.copytree(kb, copy, ignore=shutil.ignore_patterns('tools', '__pycache__'))
        for kind, rec in (('approvals', {'id': 'APR-T-2', 'approver': 'owner', 'scope': ['TASK-T-1'], 'expires_at': '2026-12-31'}),
                          ('approvals', {'id': 'APR-T-3', 'approver': '', 'scope': ['GOV-PRIN-999'], 'expires_at': '2026-12-31'}), ('approvals', {'id': 'APR-T-1', 'approver': 'owner', 'scope': ['GOV-PRIN-999'], 'expires_at': '2026-12-31T23:59:59-05:00'}), ('tasks', {'id': 'TASK-T-1'})):
            os.makedirs(os.path.join(root, 'discovery', 'registers', kind), exist_ok=True)
            with open(os.path.join(root, 'discovery', 'registers', kind, rec['id'] + '.json'), 'w', encoding='utf-8') as f:
                json.dump(rec, f)

        def text(rel):
            return read(copy, rel)

        def put(rel, new):
            with open(os.path.join(copy, rel), 'w', encoding='utf-8', newline='') as f:
                f.write(new)

        def generate():
            index, errs = build(copy)
            put(INDEX, dump(index))
            return index, errs

        def expect(name, code, part='', base='HEAD'):
            got, said = check(copy, base, today)
            if got != code or part not in said:
                problems.append(f'{name}: got {got}, {said[:200]!r}')

        def plant(name, rel, old, new, code, part=''):
            """One fault: change a file, check, put the file and the index back."""
            before, index = text(rel), text(INDEX)
            if old not in before:
                problems.append(f'{name}: its text is no longer in {rel}; correct the self-test')
                return
            put(rel, before.replace(old, new, 1))
            expect(name, code, part)
            put(rel, before)
            put(INDEX, index)

        put(MECHANISMS, ','.join(MECHANISM_COLUMNS) + '\n')
        index, errs = generate()
        if errs:
            return ['the knowledge base itself: ' + '; '.join(errs[:5])]
        expect('without git history', 2, 'NOT_RUN')
        put(INDEX, dump(index) + ' ')
        expect('without git history and out of date', 1, 'out of date')
        put(INDEX, dump(index))
        for args in (('init', '-q'), ('add', '-A'), ('-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', 'commit', '-q', '-m', 'base')):
            if git(root, *args) is None:
                return [f'git {args[0]} failed in the self-test']
        expect('unchanged', 0, '0 new mandatory rules')
        expect('unknown base', 2, 'NOT_RUN', base='no-such-ref')
        expect('base that looks like an option', 2, 'NOT_RUN', base='--all')
        if json.loads(dump(index)) != index:
            problems.append('the written index does not read back as the same data')

        prin, pmap = '01-governance/operating-principles.md', 'policy/rule-proof-map.csv'
        plant('one word of a rule', prin, 'Never invent files', 'Never create files', 1, 'out of date')
        plant('only a line break in a rule', prin, 'Never invent files, functions', 'Never invent files,\nfunctions', 0)
        plant('level of a rule', prin, '### GOV-PRIN-002 · MUST', '### GOV-PRIN-002 · SHOULD', 1, 'out of date')
        plant('word of a Verification field', prin, '- **Verification:** ', '- **Verification:** Now ', 1, 'out of date')
        plant('version of a document', prin, '\nversion: ', '\nversion: 9', 1, 'out of date')
        plant('index edited by hand', INDEX, '"level": "MUST"', '"level": "SHOULD"', 1, 'out of date')
        plant('entry removed by hand', INDEX, '"GOV-PRIN-001": {', '"GOV-PRIN-000": {', 1, 'out of date')
        plant('rule without a row in the map', pmap, '\nGOV-PRIN-002,', '\nGOV-PRIN-998,', 1, 'GOV-PRIN-002: no usable row')
        play = '05-playbooks/implementation-and-verification.md'
        plant('new criterion', play, '\n- [ ] Approver: ', '\n- [ ] A planted criterion\n- [ ] Approver: ', 1, 'K082-14: criterion without a row')
        plant('changed criterion', play, '- [ ] Implementer: every changed file', '- [ ] Implementer: each changed file', 1, 'K082-1: the criterion changed')
        plant('criterion row removed', CRITERIA, '\nK082,1,', '\nK082,99,', 1, 'K082-1: criterion without a row')
        plant('criterion proven by an unknown rule', CRITERIA, 'GOV-PRIN-008', 'GOV-PRIN-998', 1, 'neither "gap" nor known')
        plant('gap and rule together', CRITERIA, ',gap,', ',gap GOV-PRIN-008,', 1, 'neither "gap" nor known')
        plant('area state unreadable', '07-checks/check-catalog.md', '| REPORTING |', '| MAYBE |', 1, 'area states')
        plant('ticked criterion', play, '- [ ] Approver: ', '- [x] Approver: ', 1, 'holds only')
        plant('wrong first words of a criterion', CRITERIA, 'implementer every changed file is in', 'implementer every other file', 1, 'K082-1: the criterion changed')
        plant('two rows for a criterion', CRITERIA, '\nK082,2,', '\nK082,1,', 1, 'K082-1: more than one row')
        plant('text after the fields of a rule', prin, '\n### GOV-PRIN-002 ', '\nAlso paint the gate.\n\n### GOV-PRIN-002 ', 1, 'GOV-PRIN-001: text after')
        plant('stage of a track changed in K084', '05-playbooks/work-routing.md', 'then the playbook from the ASSESS table', 'then any playbook', 1, "no longer has 'the playbook")
        plant('track renamed in K084', '05-playbooks/work-routing.md', '\n| INCIDENT |', '\n| EMERGENCY |', 1, 'no longer has')

        # A new mandatory rule: the text, its row in the map, and the mechanism that each case gives it.
        head = text(pmap).splitlines()[0].split(',')
        row = dict.fromkeys(head, '')
        row.update(rule_id='GOV-PRIN-999', level='MUST', kb_doc='K010', applies_when='every-change', blocks='before done',
                   proof='independent review', evidence='review answer', exception='waiver', state_today='no check')

        k100 = '07-checks/check-catalog.md'

        def new_rule(name, code, part='', mechanism='', level='MUST', named='—', linked=None, **cells):
            before = {rel: text(rel) for rel in (prin, pmap, MECHANISMS, INDEX, k100)}
            put(prin, before[prin].rstrip('\n') + '\n' + NEW_RULE.replace('MUST', level).replace('**Checks:** —', '**Checks:** ' + named))
            if linked:
                there = re.search(rf'^\| {linked} \| ', before[k100], re.M)
                if not there:
                    problems.append(f'{name}: {linked} is no longer in K100; correct the self-test')
                    return
                put(k100, before[k100][:there.end()] + 'GOV-PRIN-999, ' + before[k100][there.end():])
            put(pmap, before[pmap] + ','.join('"' + {**row, 'level': level, **cells}[c] + '"' for c in head) + '\n')
            put(MECHANISMS, before[MECHANISMS] + (f'GOV-PRIN-999,{mechanism}\n' if mechanism else ''))
            generate()
            expect(name, code, part)
            for rel, old in before.items():
                put(rel, old)

        missing = 'new mandatory rule without'
        new_rule('new rule without a mechanism', 1, missing)
        new_rule('new recommended rule', 0, '0 new', level='SHOULD', exception='deviation: reviewer')
        new_rule('new rule that names a check itself', 1, missing, named='CHK-ID-UNIQUE', state_today='can block', existing_checks='CHK-ID-UNIQUE')
        new_rule('new rule with a check that is not built', 1, missing, linked='CHK-DEP-BOUNDARIES')
        new_rule('new rule with a check that only ever reports', 1, missing, linked='CHK-SECREQ-COVERAGE')
        new_rule('new rule with a working check', 0, '1 new', linked='CHK-ID-UNIQUE')
        new_rule('new rule with a review question', 0, '1 new', 'Is every fence green?,,,')
        new_rule('question that asks nothing', 1, 'at least four words', '?,,,')
        new_rule('question without a question mark', 1, 'ends with "?"', 'Look at the fence,,,')
        new_rule('question for a rule that nobody reviews', 1, 'includes an independent review', 'Is every fence green?,,,', proof='validated record', evidence='record')
        new_rule('accepted gap', 0, '1 new', ',APR-T-1,TASK-T-1,2026-06-15')
        new_rule('gap whose date is over', 1, 'is over', ',APR-T-1,TASK-T-1,2026-06-14')
        new_rule('gap without a date', 1, 'not a date', ',APR-T-1,TASK-T-1,')
        new_rule('gap that lasts longer than its approval', 1, 'lasts longer', ',APR-T-1,TASK-T-1,2027-01-01')
        new_rule('gap with an approval that does not name the rule', 1, 'needs an approval', ',APR-T-2,TASK-T-1,2026-12-01')
        new_rule('gap with an approval that nobody gave', 1, 'needs an approval', ',APR-T-3,TASK-T-1,2026-12-01')
        new_rule('gap with an unknown approval', 1, 'needs an approval', ',APR-T-9,TASK-T-1,2026-12-01')
        new_rule('gap with an unknown task', 1, 'needs an approval', ',APR-T-1,TASK-T-9,2026-12-01')
        new_rule('gap and question together', 1, 'either a review question', 'Is every fence green?,APR-T-1,TASK-T-1,2026-12-01')
        new_rule('empty row', 1, 'either a review question', ',,,')
        new_rule('two rows', 1, 'more than one row', 'Is every fence green?,,,\nGOV-PRIN-999,Is every fence green?,,,')
        before = {rel: text(rel) for rel in (prin, pmap, INDEX)}
        put(prin, before[prin].replace('### GOV-PRIN-006 · SHOULD', '### GOV-PRIN-006 · MUST'))
        put(pmap, before[pmap].replace('\nGOV-PRIN-006,SHOULD,', '\nGOV-PRIN-006,MUST,'))
        generate()
        expect('recommended rule made mandatory', 1, 'GOV-PRIN-006: ' + missing)
        for rel, old in before.items():
            put(rel, old)
        # The default base, which CI uses: where HEAD left origin/main, or the commit before HEAD on main itself.
        before = {rel: text(rel) for rel in (prin, pmap, INDEX)}
        expect('no origin/main', 2, 'NOT_RUN', base=None)
        git(root, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        expect('only one commit on main', 2, 'NOT_RUN', base=None)
        put(prin, before[prin].rstrip('\n') + '\n' + NEW_RULE)
        put(pmap, before[pmap] + ','.join('"' + row[c] + '"' for c in head) + '\n')
        generate()
        git(root, 'add', '-A')
        git(root, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', 'commit', '-q', '-m', 'new rule')
        expect('new rule in a commit on a branch', 1, missing, base=None)
        first = git(root, 'rev-parse', 'HEAD').strip()
        git(root, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', 'commit', '-q', '--allow-empty', '-m', 'later')
        expect('new rule in an earlier commit of the branch', 1, missing, base=None)
        git(root, 'reset', '-q', '--soft', first)
        git(root, 'update-ref', 'refs/remotes/origin/main', 'HEAD')
        expect('new rule in the last commit on main', 1, missing, base=None)
        git(root, 'reset', '-q', '--soft', 'HEAD^1')
        for rel, old in before.items():
            put(rel, old)
        plant('mechanism for an unknown rule', MECHANISMS, '\n', '\nGOV-PRIN-998,Is it painted now?,,,\n', 1, 'unknown rule')
        ten = ' '.join(next(r['statement'] for r in kc.parse_rules(kc.parse_front_matter(text(prin))[1]) if r['id'] == 'GOV-PRIN-002').split()[:12]).replace(',', '')
        plant('rule text copied into a data file', MECHANISMS, '\n', f'\nGOV-PRIN-002,{ten}?,,,\n', 1, 'ten words of its text')
        os.remove(os.path.join(copy, INDEX))
        expect('index missing', 2, 'NOT_RUN')
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--kb', default=os.path.dirname(HERE))
    ap.add_argument('--check', action='store_true', help='write nothing; exit 1 when something is wrong')
    ap.add_argument('--base', help='with --check: the version that says which mandatory rules are new')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    kb = os.path.abspath(a.kb)
    if a.self_test:
        problems = self_test(kb)
        print('\n'.join(problems) or 'self-test: every case behaved as expected')
        return 1 if problems else 0
    if a.check:
        code, said = check(kb, a.base)
        print(said)
        return code
    try:
        index, errs = build(kb)
    except NotRun as x:
        print(f'NOT_RUN: {x}', file=sys.stderr)
        return 2
    if errs:
        print('nothing written:', *errs, sep='\n', file=sys.stderr)
        return 1
    with open(os.path.join(kb, INDEX), 'w', encoding='utf-8', newline='') as f:
        f.write(dump(index))
    print(f"{INDEX}: {len(index['rules'])} rules, {len(index['criteria'])} criteria")
    return 0


if __name__ == '__main__':
    sys.exit(main())
