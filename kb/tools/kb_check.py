#!/usr/bin/env python3
"""KB integrity checks (consolidation-plan.md §6.3). Python standard library only.

Usage:  python -I kb/tools/kb_check.py [--kb PATH] [--register PATH] [--assign-decision-id D-NN]
Checks only read, except --assign-decision-id: at merge it rewrites the decision placeholder in kb/, discovery/,
dist/ and skills to the given ID, then runs the checks.
Exit code: 0 = no blocking failures, 1 = at least one blocking failure, 2 = checker error.
Report-only checks print WARN/INFO but never fail the run (C233: report-only before blocking).
"""
import argparse, csv, datetime, glob, json, os, re, subprocess, sys

RULE_HDR = re.compile(r'^### ([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-[0-9]{3}) · (MUST|SHOULD|MAY)\s*$')
BULLET = re.compile(r'^- \*\*([A-Za-z ]+):\*\* (.*)$')
RULE_FIELDS = ['Concepts', 'Sources', 'Origin', 'Status', 'Verification', 'Enforceability', 'Checks']
FM_REQUIRED = ['id', 'title', 'layer', 'domains', 'scope', 'modes', 'status', 'version', 'owner',
               'last_reviewed', 'depends_on', 'related', 'sources', 'supersedes']
FM_LISTS = {'domains', 'modes', 'depends_on', 'related', 'sources', 'supersedes'}
DOMAIN_RE = re.compile(r'^(GOV|REQ|ARC|SEC|BE|FE|API|DB|UX|QA|CICD|INF|REL|PERF|OBS|DOC|AI|PRIV|LEGAL|PLAN|CQ)(-[A-Z0-9]+)*$')
RULE_REF = re.compile(r'\b((?:GOV|REQ|ARC|SEC|BE|FE|API|DB|UX|QA|CICD|INF|REL|PERF|OBS|DOC|AI|PRIV|LEGAL|PLAN|CQ)(?:-[A-Z0-9]+)*-[0-9]{3})\b')


class Report:
    def __init__(self):
        self.results = []

    def add(self, check, status, msg, blocking=True):
        self.results.append((check, status, msg, blocking))

    def failed(self):
        return any(s == 'FAIL' and b for _, s, _, b in self.results)

    def print(self):
        for check, status, msg, blocking in self.results:
            mode = '' if blocking else ' (report-only)'
            print(f"[{status:4}] {check}{mode}: {msg}")
        n = {s: sum(1 for r in self.results if r[1] == s) for s in ('PASS', 'FAIL', 'WARN', 'INFO', 'N/A')}
        print(f"\nSummary: {n['PASS']} pass, {n['FAIL']} fail, {n['WARN']} warn, {n['INFO']} info, {n['N/A']} n/a")


def parse_front_matter(text):
    if not text.startswith('---\n'):
        return None, text
    end = text.find('\n---\n', 4)
    if end < 0:
        return None, text
    fm = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if ':' not in line:
            raise ValueError(f"bad front-matter line: {line!r}")
        k, v = line.split(':', 1)
        k, v = k.strip(), v.strip()
        if k in FM_LISTS:
            if not (v.startswith('[') and v.endswith(']')):
                raise ValueError(f"'{k}' must be a flow list")
            inner = v[1:-1].strip()
            fm[k] = [x.strip().strip('"').strip("'") for x in inner.split(',')] if inner else []
        else:
            fm[k] = v
    return fm, text[end + 5:]


def parse_rules(body):
    rules, lines, i = [], body.splitlines(), 0
    while i < len(lines):
        m = RULE_HDR.match(lines[i])
        if not m:
            i += 1
            continue
        rule = {'id': m.group(1), 'level': m.group(2), 'statement_lines': [], 'fields': {}}
        i += 1
        while i < len(lines) and not lines[i].startswith('### ') and not lines[i].startswith('## '):
            b = BULLET.match(lines[i])
            if b and b.group(1) in RULE_FIELDS + ['Note']:
                rule['fields'][b.group(1)] = b.group(2).strip()
            elif not rule['fields']:
                rule['statement_lines'].append(lines[i])
            i += 1
        rule['statement'] = "\n".join(rule['statement_lines']).strip()
        rules.append(rule)
    return rules


# Schemas have no front matter: one counts as approved only when a schema review decision names it (D-53).
# D-55 R1 reviewed K087-K097. A new schema joins this set only through a later review decision.
SCHEMAS_REVIEWED = {f'K{n:03d}' for n in range(86, 98)}  # K086: D-117


def doc_status_errors(doc_fm, rules, reviewed_schemas=frozenset()):
    """D-53 / D-55 R4: an approved document keeps meeting the 1.0 criteria."""
    approved = {i for i, fm in doc_fm.items() if fm.get('status') == 'approved'} | set(reviewed_schemas)
    errs = []
    by_id = {}
    for r in rules:
        by_id.setdefault(r.get('doc_id'), []).append(r)
    for did in sorted(i for i, fm in doc_fm.items() if fm.get('status') == 'approved'):
        fm = doc_fm[did]
        bad_rules = [r['id'] for r in by_id.get(did, []) if r['fields'].get('Status') != 'approved']
        if bad_rules:
            errs.append(f"{did}: approved document has rules not approved: {', '.join(bad_rules)}")
        dep = [d for d in fm.get('depends_on', []) if d not in approved]
        if dep:
            errs.append(f"{did}: approved document depends on documents not approved: {', '.join(dep)}")
        try:
            if tuple(int(x) for x in fm.get('version', '0.0.0').split('.')) < (1, 0, 0):
                errs.append(f"{did}: approved document has version {fm.get('version')} (needs 1.0.0 or later)")
        except ValueError:
            errs.append(f"{did}: version not semver")
        if fm.get('owner', 'unassigned') in ('', 'unassigned'):
            errs.append(f"{did}: approved document has no owner")
    return errs


def asvs_id_errors(k110_text, data, data_sha, rule_ids):
    """D-60: K110's ASVS data file and requirement mapping agree with the verified 5.0.0 release."""
    errs = []
    reqs = {r['id']: r['level'] for r in data.get('requirements', [])}
    if data.get('count') != 345 or len(reqs) != 345:
        errs.append(f"data file has {len(reqs)} requirements, expected 345")
    m = re.search(r'CSV SHA-256 `([0-9a-f]{64})`', k110_text)
    if not m or m.group(1) != data.get('source_sha256'):
        errs.append("data file source_sha256 differs from the CSV SHA-256 recorded in K110")
    m = re.search(r'asvs-5\.0\.0-requirements\.json` \(SHA-256 `([0-9a-f]{64})`', k110_text)
    if not m or m.group(1) != data_sha:
        errs.append("data file SHA-256 differs from the value recorded in K110")
    seen = set()
    for line in k110_text.splitlines():
        r = re.match(r'^\| (v5\.0\.0-[0-9.]+) \| (\d) \| (.*?) \| (full|partial|none) \|', line)
        if not r:
            continue
        i, lv, rl = r.group(1), int(r.group(2)), r.group(3)
        if i in seen:
            errs.append(f"{i} mapped twice")
        seen.add(i)
        if i not in reqs:
            errs.append(f"{i} is not an ASVS 5.0.0 requirement")
        elif reqs[i] != lv:
            errs.append(f"{i}: level {lv}, data file says {reqs[i]}")
        for x in re.split(r';\s*', rl):
            if x not in ('—', '') and x not in rule_ids:
                errs.append(f"{i}: unknown rule {x}")
    return errs, len(seen)


UXREF_FIELDS = ['Pattern', 'Source products', 'Evidence type', 'Status', 'Last reviewed', 'Sources', 'What it is',
                'Why it works', 'When to use', 'When not to use', 'Responsive behaviour', 'Accessibility',
                'Implementation notes', 'Evidence and caveats']

DPREF_FIELDS = ['Pattern', 'Decision it answers', 'Options', 'Trade-offs', 'When to use', 'When not to use',
                'Failure modes', 'Related KB rules', 'Evidence type', 'Status', 'Last reviewed', 'Sources',
                'Evidence and caveats']


def uxref_problems(body, today, field_list=None):
    """CHK-KB-UXREF (D-75), and CHK-KB-DPREF (D-85) with field_list=DPREF_FIELDS: K112 / K114 entries carry every field with a value, known values, a source URL when
    verified, a review date that is neither in the future nor over 12 months old, unique IDs listed in the Index."""
    probs = []
    if '\n## Entries' not in body:
        return ['no "## Entries" section']
    head, sect = body.split('\n## Entries', 1)
    index = head.split('\n## Index', 1)[-1]
    chunks = sect.split('\n### ')[1:]
    if not chunks:
        probs.append('no entries')
    seen = set()
    for chunk in chunks:
        eid = chunk.split('\n', 1)[0].strip()
        if eid in seen:
            probs.append(f"{eid}: duplicate id")
        seen.add(eid)
        if f'`{eid}`' not in index:
            probs.append(f"{eid}: not listed in the Index")
        fields = dict(re.findall(r'^- \*\*([^*]+):\*\*[ ]?(.*)$', chunk, re.M))
        missing = [f for f in (field_list or UXREF_FIELDS) if f not in fields]
        if missing:
            probs.append(f"{eid}: missing {', '.join(missing)}")
        empty = [f for f in (field_list or UXREF_FIELDS) if f in fields and f != 'Sources' and not fields[f].strip()]
        if empty:
            probs.append(f"{eid}: empty {', '.join(empty)}")
        if not re.match(r'^[a-z-]+/[a-z0-9-]+$', eid):
            probs.append(f"{eid}: id is not category/pattern-name")
        et = fields.get('Evidence type', '').strip('` ')
        if et and et not in ('published-primary', 'published-secondary', 'inspected'):
            probs.append(f"{eid}: unknown evidence type {et}")
        st = fields.get('Status', '').strip('` ')
        if st == 'needs-review':
            probs.append(f"{eid}: status needs-review")
        elif st and st != 'verified':
            probs.append(f"{eid}: unknown status {st}")
        src = re.split(r'^- \*\*(?!Sources:)[^*]+:\*\*', chunk.split('**Sources:**', 1)[-1], maxsplit=1, flags=re.M)[0] if '**Sources:**' in chunk else ''
        if st == 'verified' and not re.search(r'https?://[^\s/]+\.[^\s]+', src):
            probs.append(f"{eid}: verified without a source URL")
        lr = fields.get('Last reviewed', '').strip()
        try:
            age = (today - datetime.date.fromisoformat(lr)).days
            if age < 0:
                probs.append(f"{eid}: last reviewed {lr} is in the future")
            elif age > 365:
                probs.append(f"{eid}: last reviewed {lr}, over 12 months ago")
        except ValueError:
            if 'Last reviewed' in fields:
                probs.append(f"{eid}: last reviewed is not YYYY-MM-DD")
    for iid in sorted(set(re.findall(r'`([a-z-]+/[a-z0-9-]+)`', index)) - seen):
        probs.append(f"{iid}: in the Index but has no entry")
    return probs


def conditional_context_problems(did, body, known):
    """G12b (K001): rows of an optional '## Conditional context' table (Condition | Documents or sections)
    may name only K-IDs that exist in the catalog."""
    m = re.search(r'^## Conditional context[ \t]*\n(.*?)(?=^## |\Z)', body, re.S | re.M)
    if not m:
        return []
    errs = []
    for row in m.group(1).splitlines():
        cells = [c.strip() for c in row.strip().strip('|').split('|')]
        if not row.lstrip().startswith('|') or len(cells) < 2 or set(row) <= set('|-: ') or cells[0].lower() == 'condition':
            continue
        for k in sorted(set(re.findall(r'\bK[0-9]{3}\b', ' '.join(cells[1:])))):
            if k not in known:
                errs.append(f"{did}: Conditional context names {k}, which is not in the catalog")
    return errs


def unreachable_standards(entries, bodies):
    """Approved lifecycle documents and standards (layers 2 and 3) that no playbook loads, through its
    depends_on closure, a Conditional context row or a facet of K084. entries: {id: (path, status, scope, depends_on)}.
    Technology profiles are selected from the detected stack (GOV-PROF-001), so they are not checked. K080 is no
    route: it loads almost every standard in order to adopt it."""
    seen = set()
    for did, (path, _, scope, deps) in entries.items():
        if not path.startswith('05-playbooks/') or scope == 'template' or did == 'K080':
            continue
        todo = list(deps)
        while todo:
            k = todo.pop()
            if k not in seen:
                seen.add(k)
                todo += entries.get(k, ('', '', '', []))[3]
        heading = '### Facets' if did == 'K084' else '## Conditional context'  # K082 sends the reader to the facets of K084
        m = re.search('^' + heading + r'[ \t]*\n(.*?)(?=^##|\Z)', bodies.get(path, ''), re.S | re.M)
        for row in (m.group(1).splitlines() if m else []):
            cells = row.strip().strip('|').split('|')
            if row.lstrip().startswith('|') and len(cells) > 1:
                seen |= set(re.findall(r'\bK[0-9]{3}\b', ' '.join(cells[1:])))
    return sorted(k for k, (path, status, _, _) in entries.items()
                  if path.startswith(('02-lifecycle/', '03-standards/')) and status == 'approved' and k not in seen)


def readme_count_errors(text, counts):
    """Counts in the root README that differ from the KB. counts: {label: (regex with one group per number, expected)}.
    A count that is missing from the README is an error too, so a rewording cannot switch the check off."""
    errs = []
    for label, (rx, want) in counts.items():
        m = re.search(rx, text, re.M)
        got = tuple(int(x) for x in m.groups()) if m else None
        if got != want:
            errs.append(f"{label}: README says {', '.join(map(str, got)) if got else 'nothing'}, the KB has {', '.join(map(str, want))}")
    return errs


def catalog_errors(rows, rule_ids, pinned=''):
    """D-117: problems in the K110 compliance catalog. rows: project_common.compliance_catalog();
    pinned: the "Pinned versions" section, which must agree with the rows that point to it."""
    if not rows:
        return ['compliance catalog missing, or its table header changed']
    errs, seen = [], set()
    for r in rows:
        i = r['ID']
        if not re.fullmatch(r'[a-z0-9-]+', i) or i in seen:
            errs.append(f'catalog: bad or repeated ID {i!r}')
        seen.add(i)
        errs += [f'catalog {i}: empty {k}' for k, v in r.items() if not v]
        for k, ok in (('Type', ('standard', 'framework')), ('Status', ('confirmed', 'unconfirmed')), ('Use', ('CHECK', 'SELECT', 'REFERENCE'))):
            if r[k] not in ok:
                errs.append(f'catalog {i}: {k} {r[k]!r}')
        try:
            dated = bool(re.fullmatch(r'\d{4}-\d\d-\d\d', r['Verified on']) and datetime.date.fromisoformat(r['Verified on']))
        except ValueError:
            dated = False
        if r['Official page'] == 'As pinned':
            pin = next((l for l in pinned.splitlines() if l.startswith(f"| {r['Entry'].split(',')[0]} |")), '')
            if not re.search(r'\*\*v?' + re.escape(r['Edition']) + r'\*\*', pin) \
                    or r['Verified on'] not in (re.findall(r'verified(?:_on)? (\d{4}-\d\d-\d\d)', pin) or re.findall(r'\d{4}-\d\d-\d\d', pinned.split('\n', 1)[0])):
                errs.append(f'catalog {i}: edition or date differs from the pinned table')
        if r['Status'] == 'confirmed' and (not dated or r['Edition'].lower().startswith('to confirm')):
            errs.append(f'catalog {i}: confirmed without a date or an edition')
        errs += [f'catalog {i}: unknown rule {x}' for x in re.findall(r'\b[A-Z]+(?:-[A-Z]+)+-\d{3}\b', r['Assessed by']) if x not in rule_ids]
    return errs


def split_list(v):
    return [] if v in ('—', '-', '') else [x.strip() for x in re.split(r'[;,]', v) if x.strip()]


def schema_validator(jsonschema, schemas, name, base_dir):
    """Validator for schemas[name] that resolves the KB's local $refs. Uses `referencing` when installed
    (jsonschema >= 4.18), otherwise jsonschema's RefResolver, so the check runs with either (D-47 A4)."""
    try:
        from referencing import Registry, Resource
        reg = Registry().with_resources([(n, Resource.from_contents(o)) for n, o in schemas.items()])
        return jsonschema.Draft202012Validator(schemas[name], registry=reg)
    except ImportError:
        store = {}
        for n, o in schemas.items():
            store[n] = o
            store['file://' + os.path.join(base_dir, n)] = o
        res = jsonschema.RefResolver(base_uri='file://' + os.path.join(base_dir, name), referrer=schemas[name], store=store)
        return jsonschema.Draft202012Validator(schemas[name], resolver=res)


# Decision ID placeholder (GOV-TRC-007 procedure, inbox 2026-12-22 sixth pack, G4). A bare placeholder is a reference still waiting for its
# ID; one in backticks names the placeholder itself and is never replaced.
PLACEHOLDER = re.compile(r'(?<![`\w-])D-NEXT(?![`\w])')
# kb/ includes the harness tools' Python code (inbox 2026-12-22 tenth pack, G1).
PLACEHOLDER_DIRS = (('kb', ('.md', '.json', '.py')), ('discovery', ('.md',)), ('dist', ('.md',)), ('.claude/skills', ('.md',)))
# This file holds the placeholder on purpose (its pattern and self-test), so the scan never reports or rewrites it.
SELF = os.path.realpath(__file__)


def placeholder_files(root):
    """[(relative path, count)] of files with an unassigned placeholder."""
    hits = []
    for d, exts in PLACEHOLDER_DIRS:
        for dp, _, fn in os.walk(os.path.join(root, d)):
            for f in sorted(fn):
                if f.endswith(exts):
                    fp = os.path.join(dp, f)
                    if os.path.realpath(fp) == SELF:
                        continue
                    n = len(PLACEHOLDER.findall(open(fp, encoding='utf-8', errors='replace').read()))
                    if n:
                        hits.append((os.path.relpath(fp, root), n))
    return hits


def _placeholder_tree_selftest():
    """A placeholder in tool code is found and assigned (in a temporary tree), and the scan of this repository never
    reports this file, which holds the placeholder on purpose. Returns an error message, or '' when the scan behaves."""
    import tempfile
    with tempfile.TemporaryDirectory() as root:
        os.makedirs(os.path.join(root, 'kb', 'tools'))
        os.makedirs(os.path.join(root, 'discovery'))
        open(os.path.join(root, 'discovery', 'decision-log.md'), 'w', encoding='utf-8').write('## D-1 x\n')
        open(os.path.join(root, 'kb', 'tools', 'x.py'), 'w', encoding='utf-8').write('# cites D-NEXT\n')
        hits = placeholder_files(root)
        if hits != [(os.path.join('kb', 'tools', 'x.py'), 1)]:
            return f'tool code scan gave {hits}'
        # An ID that a copy of main already uses, or that skips past or falls short of the highest one there, is refused.
        for new, logs, want in (('D-2', {'origin/main': '## D-2 y\n'}, 'already taken on origin/main'),
                                ('D-2', {'main': '## D-1 x\n', 'origin/main': '## D-3 y\n'}, 'not the next free ID')):
            try:
                assign_decision_id(root, new, logs)
                return f'{new} was assigned although main holds {logs}'
            except ValueError as x:
                if want not in str(x):
                    return f'wrong refusal for {new}: {x}'
        # Without logs given, both copies of main are read from git: D-2 is taken on origin/main only.
        git = ['git', '-C', root, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false']
        env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        log = os.path.join(root, 'discovery', 'decision-log.md')

        def run_git(*args):
            subprocess.run(git + list(args), check=True, capture_output=True, env=env)
        run_git('init', '-q', '-b', 'main')
        open(log, 'a', encoding='utf-8').write('## D-2 y\n')
        run_git('add', 'discovery')
        run_git('commit', '-q', '-m', 'taken')
        run_git('update-ref', 'refs/remotes/origin/main', 'HEAD')
        open(log, 'w', encoding='utf-8').write('## D-1 x\n')
        run_git('commit', '-q', '-a', '-m', 'behind')
        try:
            assign_decision_id(root, 'D-2')
            return 'an ID taken on origin/main in git was assigned'
        except ValueError as x:
            if 'already taken on refs/remotes/origin/main' not in str(x):
                return f'wrong refusal for an ID taken in git: {x}'
        if assign_decision_id(root, 'D-2', {}) != [os.path.join('kb', 'tools', 'x.py')]:
            return 'assignment did not rewrite the tool file'
        if open(os.path.join(root, 'kb', 'tools', 'x.py'), encoding='utf-8').read() != '# cites D-2\n':
            return 'tool file not rewritten to D-2'
        # A file that is not valid UTF-8 blocks the whole assignment; the readable file, scanned before it (y before z),
        # keeps its placeholder, so a version that writes as it goes and stops at the bad file fails this test.
        open(os.path.join(root, 'kb', 'tools', 'y.py'), 'w', encoding='utf-8').write('# cites D-NEXT\n')
        open(os.path.join(root, 'kb', 'tools', 'z.py'), 'wb').write(b'# caf\xe9 D-NEXT\n')
        try:
            assign_decision_id(root, 'D-2', {})
            return 'assignment went ahead despite a file that is not valid UTF-8'
        except ValueError as x:
            if os.path.join('kb', 'tools', 'z.py') not in str(x):
                return f'error does not name the unreadable file: {x}'
        if open(os.path.join(root, 'kb', 'tools', 'y.py'), encoding='utf-8').read() != '# cites D-NEXT\n':
            return 'a readable file was rewritten although the assignment failed'
    repo = os.path.dirname(os.path.dirname(os.path.dirname(SELF)))
    if any(os.path.realpath(os.path.join(repo, r)) == SELF for r, _ in placeholder_files(repo)):
        return 'the checker reported its own file'
    return ''


def main_decision_logs(root):
    """({ref: decision log text}, [refs that could not be read]) for local main and main on GitHub, as last fetched."""
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    logs, missing = {}, []
    for ref in ('refs/heads/main', 'refs/remotes/origin/main'):
        try:
            p = subprocess.run(['git', '-C', root, 'show', f'{ref}:discovery/decision-log.md'], capture_output=True,
                               encoding='utf-8', env=env)
            ok = p.returncode == 0
        except OSError:
            ok = False
        if ok:
            logs[ref] = p.stdout
        else:
            missing.append(ref)
    return logs, missing


def assign_decision_id(root, new_id, main_logs=None):
    """Replace every unassigned placeholder with new_id (for example D-83); return the files changed.
    main_logs: {ref: decision log text} of the copies of main, whose IDs are taken too (GOV-TRC-007); read from git
    when not given, with a notice for each copy that cannot be read."""
    if main_logs is None:
        main_logs, missing = main_decision_logs(root)
        for ref in missing:
            print(f'kb_check.py: no decision log readable at {ref}; IDs taken there are not checked', file=sys.stderr)
    if not re.fullmatch(r'D-\d+', new_id):
        raise ValueError(f'{new_id!r} is not a decision ID like D-83')
    log = open(os.path.join(root, 'discovery', 'decision-log.md'), encoding='utf-8').read()
    if re.search(r'^## ' + re.escape(new_id) + r' ', log, re.M):
        raise ValueError(f'{new_id} is already in the decision log')
    for ref, text in main_logs.items():
        if re.search(r'^## ' + re.escape(new_id) + r' ', text, re.M):
            raise ValueError(f'{new_id} is already taken on {ref}')
    hits = placeholder_files(root)
    if not hits:
        raise ValueError('no unassigned decision placeholder to replace')
    nums = [int(n) for text in (log, *main_logs.values()) for n in re.findall(r'^## D-(\d+) ', text, re.M)]
    if nums and int(new_id[2:]) != max(nums) + 1:
        raise ValueError(f'{new_id} is not the next free ID: the highest in this tree and on main is D-{max(nums)}')
    # Read every file before writing any, so the assignment rewrites all of them or none (inbox 2026-12-22 eleventh pack, G1).
    texts, unreadable = {}, []
    for rel, _ in hits:
        try:
            texts[rel] = open(os.path.join(root, rel), encoding='utf-8').read()
        except UnicodeDecodeError:
            unreadable.append(rel)
    if unreadable:
        raise ValueError('not valid UTF-8, nothing assigned: ' + ', '.join(unreadable))
    for rel, text in texts.items():
        open(os.path.join(root, rel), 'w', encoding='utf-8').write(PLACEHOLDER.sub(new_id, text))
    return list(texts)


# Rule map (DESIGN-ENF-001, TASK-ENF-001 and 009): kb/policy/rule-proof-map.csv holds one row per MUST and SHOULD rule and rule-triggers.csv
# defines when rules apply. Map cells hold only known values, IDs and check names. Trigger definitions are short prose, checked for
# copied rule text, which stays in its own document (GOV-SSOT-001).
MAP_COLUMNS = ('rule_id', 'level', 'kb_doc', 'standard', 'applies_when', 'proof', 'also_needs', 'evidence', 'blocks', 'exception', 'state_today',
               'existing_checks', 'work_needed', 'assess_rule_when_building')
# Each proof and the evidence it leaves behind.
MAP_PROOFS = {'gateway control': 'tool run', 'automatic check': 'tool run', 'executed test': 'test run', 'validated record': 'record',
              'independent review': 'review answer', 'owner approval': 'approval'}
# Who may allow an exception. A MUST rule needs a waiver, or has no exception (GOV-EXC-005); a SHOULD rule has a recorded deviation.
MAP_EXCEPTIONS = {'MUST': {'waiver', 'owner only', 'none'},
                  'SHOULD': {'deviation: reviewer', 'deviation: reviewer and owner', 'deviation: reviewer; waiver for a FEATURE task'}}
MAP_VALUES = {
    'proof': set(MAP_PROOFS),
    'blocks': {'before work starts', 'before design approval', 'during the run', 'before done', 'before release',
               'before a report is accepted', 'on a schedule', 'before an incident closes'},
    'work_needed': {'run it at the gate', 'triage results, then make it block', 'gateway runs it itself', 'build the check',
                    'build into the gateway', 'define the test; verifier runs it', 'define required fields and validate',
                    'add to the reviewer checklist', 'add an owner gate'},
    'assess_rule_when_building': {'', 'result must pass', 'analysis complete, findings settled'},
}
# Check names that rules may use before K100 has them. Empty: every unknown name is an error. Adding one needs the owner's decision.
MAP_CHECKS_TO_SETTLE = set()


def csv_rows(name, text, columns, errs):
    """Rows under the expected header; [] with an entry in errs when the text cannot be used."""
    try:
        table = list(csv.reader(text.splitlines()))
    except csv.Error as x:
        errs.append(f'{name}: not readable as CSV: {x}')
        return []
    if not table or tuple(table[0]) != columns:
        errs.append(f"{name}: columns differ from {', '.join(columns)}")
        return []
    return table[1:]


def catalog_rule_checks(k100_text):
    """K100: ({check: (mode, built)}, {rule: checks}, problems). Only groups B and C have the Rule and State columns.
    A short "-003" takes the prefix of the ID before it."""
    checks, links, errs, hdr = {}, {}, [], None
    for line in k100_text.splitlines():
        if not line.startswith('|'):
            hdr = None
            continue
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line)[1:-1]]
        if not cells:
            errs.append(f'K100: table line without cells: {line[:40]!r}')
            continue
        if cells[0] == 'Check':
            hdr = cells
            if 'Mode' not in hdr:
                errs.append('K100: a check table has no Mode column')
                hdr = None
                continue
            if 'Rule' in hdr and hdr[-1] != 'State':
                errs.append('K100: a rule check table has no State column at its end')
                hdr = None
            continue
        if not hdr or not cells[0].startswith('CHK-'):
            continue
        name = cells[0]
        if name in checks:
            errs.append(f'K100 {name}: listed more than once')
        if len(cells) != len(hdr):
            errs.append(f'K100 {name}: {len(cells)} cells instead of {len(hdr)}')
            continue
        if 'Rule' not in hdr:
            checks[name] = (cells[hdr.index('Mode')].replace('*', '').lower(), True)
            continue
        if cells[-1] not in ('—', 'Not built'):
            errs.append(f"K100 {name}: State must be '—' or 'Not built'")
            continue
        checks[name] = (cells[hdr.index('Mode')].replace('*', '').lower(), cells[-1] != 'Not built')
        prefix, last, to = '', 0, False
        for m in re.finditer(r'\b([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-)(\d{3})\b|(?<![A-Z0-9])-(\d{3})\b|…', cells[hdr.index('Rule')]):
            if m.group() == '…':
                to = True
                continue
            prefix, n = m.group(1) or prefix, int(m.group(2) or m.group(3))
            for k in range(last + 1 if to else n, n + 1):
                links.setdefault(f'{prefix}{k:03d}', set()).add(name)
            last, to = n, False
    return checks, links, errs


def map_state(names, checks):
    """state_today of a rule, from the modes K100 gives its checks."""
    if not names:
        return 'no check'
    known = [checks[n] for n in names if n in checks]
    if not known:
        return 'check not in catalog'
    modes = [mode for mode, built in known if built]
    if not modes:
        return 'listed, not built'
    if any(m.startswith(('blocking', 'same')) for m in modes):
        return 'can block'
    if any('own ci mode' in m for m in modes):
        return 'follows project CI'
    if all('permanently' in m or m.startswith('never blocking') for m in modes):
        return 'reports only, permanently'
    return 'reports only'


def rule_proof_problems(map_text, trigger_text, rules, approved, k100_text, settle=MAP_CHECKS_TO_SETTLE):
    """(errors, notes) for the rule map. rules: parse_rules() rows with doc and doc_id; approved: IDs of approved documents."""
    checks, links, errs = catalog_rule_checks(k100_text)
    notes, differ, triggers, seen, used = [], [], set(), set(), set()
    def words(t):
        return re.findall(r"[a-z0-9']+", t.lower())
    grams = {' '.join(w[i:i + 10]) for r in rules for w in [words(r['statement'])] for i in range(len(w) - 9)}
    short = [f" {' '.join(w)} " for r in rules for w in [words(r['statement'])] if 0 < len(w) < 10]
    for row in csv_rows('rule-triggers.csv', trigger_text, ('trigger', 'applies_when', 'detected_from'), errs):
        name = row[0] if row else ''
        if len(row) != 3 or not all(c.strip() for c in row) or not re.fullmatch(r'[a-z0-9:-]+', name) or name in triggers:
            errs.append(f'trigger {name!r}: repeated, badly named, or not three filled cells')
        w = words(' '.join(row[1:]))
        if any(' '.join(w[i:i + 10]) in grams for i in range(len(w) - 9)) or any(t in f" {' '.join(w)} " for t in short):
            errs.append(f'trigger {name!r}: contains rule text')
        triggers.add(name)
    known = {r['id']: r for r in rules if r['level'] in MAP_EXCEPTIONS and r['doc_id'] in approved and r['fields'].get('Status') == 'approved'}
    for cells in csv_rows('rule-proof-map.csv', map_text, MAP_COLUMNS, errs):
        rid = cells[0] if cells else ''
        if len(cells) != len(MAP_COLUMNS):
            errs.append(f'{rid or "empty line"}: {len(cells)} cells instead of {len(MAP_COLUMNS)}')
            seen.add(rid)
            continue
        row = dict(zip(MAP_COLUMNS, cells))
        if rid in seen:
            errs.append(f'{rid}: more than one row')
            continue
        seen.add(rid)
        rule = known.get(rid)
        if not rule:
            errs.append(f'{rid}: not an approved MUST or SHOULD rule')
            continue
        own = set(split_list(rule['fields'].get('Checks', '')))
        both = own | links.get(rid, set())
        want = {'level': rule['level'], 'kb_doc': rule['doc_id'], 'standard': rule['doc'].split('/')[-1][:-3], 'existing_checks': ' '.join(sorted(both)),
                'state_today': map_state(both, checks)}
        errs += [f'{rid}: {k} is {row[k]!r}, expected {v!r}' for k, v in want.items() if row[k] != v]
        errs += [f'{rid}: unknown {k} {row[k]!r}' for k, ok in MAP_VALUES.items() if row[k] not in ok]
        more = row['also_needs'].split(' + ') if row['also_needs'] else []
        if set(more) - set(MAP_PROOFS) or len({row['proof'], *more}) != len(more) + 1:
            errs.append(f"{rid}: also_needs {row['also_needs']!r} has an unknown or repeated proof")
        leaves = ' + '.join(dict.fromkeys(MAP_PROOFS[x] for x in [row['proof'], *more] if x in MAP_PROOFS))
        if row['evidence'] != leaves:
            errs.append(f"{rid}: evidence is {row['evidence']!r}, expected {leaves!r}, what its proofs leave behind")
        if row['exception'] not in MAP_EXCEPTIONS[rule['level']]:
            errs.append(f"{rid}: exception {row['exception']!r} is not one for a {rule['level']} rule")
        if row['exception'] == 'waiver' and 'owner approval' in (row['proof'], *more):
            errs.append(f"{rid}: exception 'waiver', but the owner's approval is part of the proof; use 'owner only' or 'none'")
        if rule['level'] == 'SHOULD' and row['assess_rule_when_building']:
            errs.append(f'{rid}: assess_rule_when_building is for mandatory rules only (GOV-DOD-007)')
        when = row['applies_when'].split(' or ')
        if set(when) - triggers or len(set(when)) != len(when):
            errs.append(f"{rid}: applies_when {row['applies_when']!r} has an undefined, empty or repeated trigger")
        used |= set(when)
        gone = sorted(both - set(checks))
        errs += [f'{rid}: check {n} is not in K100' for n in gone if n not in settle]
        if gone:
            notes.append(f"{rid} names {', '.join(gone)}, not in K100")
        elif own != links.get(rid, set()):
            differ.append(rid)
    errs += [f'{i}: no row; add its proof, trigger, evidence and blocking point' for i in sorted(set(known) - seen)]
    errs += [f'trigger {t}: defined but not used' for t in sorted(triggers - used)]
    if differ:
        notes.append(f"{len(differ)} rules whose Checks field and K100 differ: {', '.join(differ)}")
    return errs, notes


def _rule_proof_selftest():
    """Plants one problem at a time in a small map; each must be the reason for a failure, and the clean map must pass."""
    k100 = ('| Check | Checks | Before D-40 | Mode | Condition |\n|---|---|---|---|---|\n| CHK-KB-A | x | — | Blocking | — |\n\n'
            '| Check | Rule | Before D-40 | Mode | Condition | State |\n|---|---|---|---|---|---|\n'
            '| CHK-ONE | GOV-X-001, -003 | — | **Blocking** | — | — |\n| CHK-TWO | GOV-X-002 | — | Report-only | — | Not built |\n')
    def rule(i, checks='—', level='MUST'):
        return {'id': i, 'level': level, 'doc_id': 'K900', 'doc': '01-governance/x-doc.md', 'fields': {'Status': 'approved', 'Checks': checks},
                'statement': 'One two three four five six seven eight nine ten eleven.'}
    rules = [rule('GOV-X-001', 'CHK-ONE'), rule('GOV-X-002', 'CHK-TWO'), rule('GOV-X-003', 'CHK-ONE'), rule('GOV-X-004'), rule('GOV-X-005', 'CHK-READONLY-NO-WRITES'), rule('GOV-X-007', 'CHK-KB-A'),
             rule('GOV-X-006', level='SHOULD')]
    short = dict(rule('GOV-X-006', level='SHOULD'), statement='Check every endpoint.')
    hdr = ','.join(MAP_COLUMNS) + '\n'
    rows = ['GOV-X-001,MUST,K900,x-doc,every-run,automatic check,,tool run,before done,waiver,can block,CHK-ONE,run it at the gate,',
            'GOV-X-002,MUST,K900,x-doc,every-run or api,automatic check,independent review,tool run + review answer,before done,waiver,"listed, not built",CHK-TWO,build the check,result must pass',
            'GOV-X-003,MUST,K900,x-doc,api,validated record,,record,before release,waiver,can block,CHK-ONE,run it at the gate,',
            'GOV-X-004,MUST,K900,x-doc,api,independent review,,review answer,before done,none,no check,,add to the reviewer checklist,',
            'GOV-X-005,MUST,K900,x-doc,api,owner approval,,approval,before done,owner only,check not in catalog,CHK-READONLY-NO-WRITES,add an owner gate,',
            'GOV-X-007,MUST,K900,x-doc,api,automatic check,,tool run,before done,waiver,can block,CHK-KB-A,run it at the gate,',
            'GOV-X-006,SHOULD,K900,x-doc,api,independent review,,review answer,before done,deviation: reviewer,no check,,add to the reviewer checklist,']
    trig = 'trigger,applies_when,detected_from\nevery-run,Any run,Run record\napi,K084 facet,Path rules\n'
    def run(rs=rows, t=trig, k=k100, ru=rules, h=hdr, ok=('K900',)):
        try:
            return rule_proof_problems(h + '\n'.join(rs) + '\n', t, ru, set(ok), k, {'CHK-READONLY-NO-WRITES'})
        except Exception as x:  # bad input must be reported, not end the whole run
            return [f'crash: {x}'], []
    def edit(n, a, b):
        assert a in rows[n]
        return rows[:n] + [rows[n].replace(a, b, 1)] + rows[n + 1:]
    errs = []
    clean, notes = run()
    if clean:
        errs.append(f'the clean map is rejected: {clean[0]}')
    if not any('GOV-X-005' in n for n in notes):
        errs.append('a check missing from K100 is not listed')
    if not any('GOV-X-001' in n for n in run(ru=[rule('GOV-X-001')] + rules[1:])[1]):
        errs.append("a rule whose Checks field differs from K100 is not listed")
    if any('GOV-X-003' in n for n in notes):
        errs.append('a short "-003" in K100 does not take the prefix before it')
    if run(ru=[rule('GOV-X-001')] + rules[1:])[0]:
        errs.append('a check that only K100 links to a rule is not accepted')
    for want, *modes in (('can block', 'same as before'), ('follows project CI', "the project's own ci mode"), ('reports only, permanently', 'report-only, permanently'),
                         ('reports only, permanently', 'never blocking'), ('reports only', 'report-only', 'never blocking')):
        got = map_state({str(n) for n in range(len(modes))}, {str(n): (m, True) for n, m in enumerate(modes)})
        if got != want:
            errs.append(f'modes {modes} give {got!r}, expected {want!r}')
    planted = {
        'missing row': (run(rows[1:]), 'GOV-X-001'),
        'repeated row': (run(rows + rows[:1]), 'GOV-X-001'),
        'unknown rule': (run(rows + [rows[3].replace('GOV-X-004', 'GOV-X-999')]), 'GOV-X-999'),
        'missing row of a SHOULD rule': (run(rows[:6]), 'GOV-X-006: no row'),
        'row for a MAY rule': (run(rows + [rows[6].replace('GOV-X-006', 'GOV-X-009').replace('SHOULD', 'MAY')], ru=rules + [rule('GOV-X-009', level='MAY')]), 'GOV-X-009'),
        'MUST rule marked SHOULD': (run(edit(0, 'MUST', 'SHOULD')), 'GOV-X-001: level'),
        'SHOULD rule marked MUST': (run(edit(6, 'SHOULD', 'MUST')), 'GOV-X-006: level'),
        'unknown level': (run(edit(0, 'MUST', 'OUGHT')), 'GOV-X-001: level'),
        'rule text now SHOULD': (run(ru=[rule('GOV-X-001', 'CHK-ONE', 'SHOULD')] + rules[1:]), 'GOV-X-001: level'),
        'unknown evidence': (run(edit(0, ',tool run,', ',a promise,')), 'GOV-X-001: evidence'),
        'empty evidence': (run(edit(3, ',review answer,', ',,')), 'GOV-X-004: evidence'),
        'repeated evidence': (run(edit(0, 'tool run', 'tool run + tool run')), 'GOV-X-001: evidence'),
        'evidence that its proof does not leave': (run(edit(0, 'tool run', 'record')), 'GOV-X-001: evidence'),
        'evidence of the second proof missing': (run(edit(1, 'tool run + review answer', 'tool run')), 'GOV-X-002: evidence'),
        'more evidence than its proofs leave': (run(edit(0, 'tool run', 'tool run + approval')), 'GOV-X-001: evidence'),
        'waiver without the owner whose approval is the proof': (run(edit(4, 'owner only', 'waiver')), "GOV-X-005: exception 'waiver'"),
        'unknown exception': (run(edit(0, 'waiver', 'ask a friend')), 'GOV-X-001: exception'),
        'empty exception': (run(edit(0, 'waiver', '')), 'GOV-X-001: exception'),
        'deviation for a MUST rule': (run(edit(0, 'waiver', 'deviation: reviewer')), 'GOV-X-001: exception'),
        'no exception possible for a SHOULD rule': (run(edit(6, 'deviation: reviewer', 'none')), 'GOV-X-006: exception'),
        'marked SHOULD rule': (run(edit(6, 'add to the reviewer checklist,', 'add to the reviewer checklist,result must pass')), 'GOV-X-006: assess_rule'),
        'wrong document': (run(edit(0, 'K900', 'K901')), 'kb_doc'),
        'wrong standard': (run(edit(0, 'x-doc', 'y-doc')), 'standard'),
        'unknown trigger': (run(edit(0, 'every-run', 'whenever')), 'whenever'),
        'no trigger': (run(edit(3, ',api,', ',,')), 'applies_when'),
        'repeated trigger in a row': (run(edit(1, 'every-run or api', 'api or every-run or api')), 'applies_when'),
        'unknown proof': (run(edit(0, 'automatic check', 'trust me')), 'proof'),
        'unknown second proof': (run(edit(1, 'independent review', 'a promise')), 'also_needs'),
        'same proof twice': (run(edit(1, 'independent review', 'automatic check')), 'also_needs'),
        'unknown blocking point': (run(edit(0, 'before done', 'some day')), 'blocks'),
        'unknown work': (run(edit(0, 'run it at the gate', 'later')), 'work_needed'),
        'unknown assessment value': (run(edit(1, 'result must pass', 'maybe')), 'assess_rule_when_building'),
        'unknown check': (run(edit(3, 'no check,,', 'no check,CHK-NOPE,')), 'existing_checks'),
        'check left out': (run(edit(0, 'CHK-ONE', '')), 'existing_checks'),
        'state better than K100': (run(edit(1, '"listed, not built"', 'can block')), 'state_today'),
        'mode changed in K100': (run(k=k100.replace('**Blocking**', 'Report-only')), 'state_today'),
        'check now in K100': (run(k=k100 + '| CHK-READONLY-NO-WRITES | GOV-X-005 | — | Report-only | — | — |\n'), 'state_today'),
        'K100 without its State column': (run(k=k100.replace(' State |', '')), 'no State column'),
        'unknown State in K100': (run(k=k100.replace('Not built', 'Soon')), 'State must be'),
        'unused trigger': (run(t=trig + 'ghost,Never,Nowhere\n'), 'ghost'),
        'repeated trigger': (run(t=trig + 'api,K084 facet,Path rules\n'), 'api'),
        'empty trigger definition': (run(t=trig.replace('Any run,', ',')), 'every-run'),
        'rule text in a trigger': (run(t=trig.replace('Any run', 'One two three four five six seven eight nine ten eleven')), 'rule text'),
        'short rule text in a trigger': (run(t=trig.replace('Any run', 'Now check every endpoint, always'), ru=rules[:-1] + [short]), 'rule text'),
        'changed trigger header': (run(t=trig.replace('detected_from', 'found_in')), 'columns'),
        'extra trigger cell': (run(t=trig.replace('Run record', 'Run record,more')), 'three filled cells'),
        'badly named trigger': (run([x.replace('every-run', 'Every run') for x in rows], t=trig.replace('every-run', 'Every run')), 'three filled cells'),
        'oversized cell': (run(t=trig.replace('Any run', 'x' * 140000)), 'rule-triggers.csv'),
        'oversized map cell': (run(edit(0, 'every-run', 'x' * 140000)), 'rule-proof-map.csv'),
        'row of an unapproved document': (run(ok=()), 'GOV-X-001: not an approved'),
        'row of an unapproved rule': (run(ru=[dict(rules[0], fields={'Status': 'draft', 'Checks': 'CHK-ONE'})] + rules[1:]), 'GOV-X-001: not an approved'),
        'misspelled check in a rule and its row': (run(edit(3, 'no check,,', 'check not in catalog,CHK-TYPO,'), ru=rules[:3] + [rule('GOV-X-004', 'CHK-TYPO')] + rules[4:]), 'CHK-TYPO'),
        'range in K100': (run(k=k100.replace('GOV-X-001, -003', 'GOV-X-001…-003')), 'GOV-X-002: existing_checks'),
        'K100 table without its Mode column': (run(k=k100.replace('| Mode |', '| Kind |')), 'no Mode column'),
        'lone bar in K100': (run(k=k100 + '|\n'), 'K100'),
        'short row in a KB check table': (run(k=k100.replace('| CHK-KB-A | x | — | Blocking | — |', '| CHK-KB-A | x |')), 'K100 CHK-KB-A'),
        'check listed twice in K100': (run(k=k100 + '| CHK-ONE | GOV-X-001 | — | **Blocking** | — | — |\n'), 'K100 CHK-ONE'),
        'changed map header': (run(h=hdr.replace('blocks', 'gate')), 'columns'),
        'extra cell': (run([rows[0] + ',Some rule text'] + rows[1:]), 'cells'),
        'empty map': (run([]), 'GOV-X-001'),
        'new mandatory rule': (run(ru=rules + [rule('GOV-X-008')]), 'GOV-X-008'),
    }
    errs += [f'{name} not caught' for name, ((e, _), word) in planted.items() if not any(word in x for x in e)]
    return errs


def main():
    ap = argparse.ArgumentParser()
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument('--kb', default=os.path.dirname(here))
    ap.add_argument('--register', default=os.path.join(os.path.dirname(os.path.dirname(here)), 'discovery', 'concept-register.csv'))
    ap.add_argument('--assign-decision-id', metavar='D-NN', help='at merge: replace every unassigned decision placeholder '
                    'with this ID (the next free one on main), then run the checks (inbox 2026-12-22 sixth pack, G4)')
    a = ap.parse_args()
    if a.assign_decision_id:
        _root = os.path.dirname(os.path.dirname(here))
        try:
            _done = assign_decision_id(_root, a.assign_decision_id)
        except ValueError as x:
            print(f'kb_check.py: {x}', file=sys.stderr)
            return 2
        print(f"assigned {a.assign_decision_id} in {len(_done)} files: {', '.join(_done)}")
    kb, rep = a.kb, Report()

    # --- JSON well-formedness ---
    data, bad = {}, []
    for dp, _, fs in os.walk(kb):
        for f in fs:
            if f.endswith('.json'):
                p = os.path.join(dp, f)
                try:
                    data[os.path.relpath(p, kb).replace('\\', '/')] = json.load(open(p, encoding='utf-8'))
                except Exception as e:
                    bad.append(f"{p}: {e}")
    rep.add('CHK-KB-JSON-WELLFORMED', 'FAIL' if bad else 'PASS', '; '.join(bad) or f"{len(data)} JSON files parse")
    if bad:
        rep.print(); return 1

    catalog = data.get('00-meta/catalog.json')
    vocab = data.get('01-governance/vocabularies.json')
    defs = data.get('06-schemas/common.defs.schema.json')
    if not (catalog and vocab and defs):
        print('catalog.json, vocabularies.json or common.defs.schema.json missing'); return 2
    V = {k: set(v['values']) for k, v in vocab['vocabularies'].items()}
    docs = {d['id']: d for d in catalog['documents']}

    # --- Catalog consistency ---
    errs = []
    for d in catalog['documents']:
        exists = os.path.exists(os.path.join(kb, d['path']))
        if d['status'] == 'written' and not exists:
            errs.append(f"{d['id']} marked written but {d['path']} missing")
        if d['status'] != 'written' and exists:
            errs.append(f"{d['id']} exists but catalog status is {d['status']}")
    md_files = []
    for dp, _, fs in os.walk(kb):
        rel = os.path.relpath(dp, kb).replace('\\', '/')
        if rel == 'tools' or rel.startswith('tools/'):
            continue
        for f in fs:
            if f.endswith('.md'):
                md_files.append(os.path.relpath(os.path.join(dp, f), kb).replace('\\', '/'))
    paths = {d['path'] for d in catalog['documents']}
    for f in md_files:
        if f not in paths:
            errs.append(f"{f} not registered in catalog.json")
    rep.add('CHK-KB-CATALOG', 'FAIL' if errs else 'PASS', '; '.join(errs) or f"{len(docs)} artifacts catalogued, {sum(1 for d in docs.values() if d['status']=='written')} written")

    # --- Front-matter + rules ---
    fm_errs, rules, doc_fm, bodies, fm_by_path = [], [], {}, {}, {}
    for f in sorted(md_files):
        text = open(os.path.join(kb, f), encoding='utf-8').read().replace('\r\n', '\n')
        try:
            fm, body = parse_front_matter(text)
        except ValueError as e:
            fm_errs.append(f"{f}: {e}"); continue
        if fm is None:
            fm_errs.append(f"{f}: no front-matter"); continue
        bodies[f] = body
        for k in FM_REQUIRED:
            if k not in fm:
                fm_errs.append(f"{f}: missing '{k}'")
        did = fm.get('id', '')
        doc_fm[did] = fm
        fm_by_path[f] = fm
        cat = docs.get(did)
        if not cat:
            fm_errs.append(f"{f}: id {did} not in catalog")
        elif cat['path'] != f:
            fm_errs.append(f"{f}: id {did} catalogued at {cat['path']}")
        elif cat['layer'] != fm.get('layer'):
            fm_errs.append(f"{f}: layer {fm.get('layer')} != catalog {cat['layer']}")
        for k, voc in (('layer', 'layer'), ('scope', 'scope'), ('status', 'doc_status')):
            if fm.get(k) not in V[voc]:
                fm_errs.append(f"{f}: {k}={fm.get(k)!r} not in vocabulary")
        for m in fm.get('modes', []):
            if m not in V['mode']:
                fm_errs.append(f"{f}: mode {m!r} invalid")
        for dmn in fm.get('domains', []):
            if not DOMAIN_RE.match(dmn):
                fm_errs.append(f"{f}: domain {dmn!r} invalid")
        if not re.match(r'^\d+\.\d+\.\d+$', fm.get('version', '')):
            fm_errs.append(f"{f}: version not semver")
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', fm.get('last_reviewed', '')):
            fm_errs.append(f"{f}: last_reviewed not YYYY-MM-DD")
        if not fm.get('sources'):
            fm_errs.append(f"{f}: sources empty")
        for r in parse_rules(body):
            r['doc'], r['doc_id'] = f, did
            rules.append(r)
    rep.add('CHK-KB-FRONTMATTER', 'FAIL' if fm_errs else 'PASS', '; '.join(fm_errs) or f"{len(doc_fm)} documents valid")

    # --- Document status (D-53 criteria, D-55 R4) ---
    _probe = doc_status_errors({'KX1': {'status': 'approved', 'version': '0.1.0', 'owner': 'unassigned', 'depends_on': ['KX2']},
                                'KX2': {'status': 'draft'}},
                               [{'id': 'GOV-X-001', 'doc_id': 'KX1', 'doc': 'x', 'fields': {'Status': 'draft'}}])
    if len(_probe) != 4:
        rep.add('CHK-KB-DOC-STATUS', 'FAIL', f'self-test: expected 4 problems on the planted document, got {len(_probe)}')
    else:
        _ds = doc_status_errors(doc_fm, rules, SCHEMAS_REVIEWED)
        _n = sum(1 for fm in doc_fm.values() if fm.get('status') == 'approved')
        rep.add('CHK-KB-DOC-STATUS', 'FAIL' if _ds else 'PASS', '; '.join(_ds[:10]) or
                f"{_n} approved documents meet the D-53 criteria (rules and dependencies approved, version >= 1.0.0, owner set; "
                f"{len(SCHEMAS_REVIEWED)} schemas reviewed)")

    # --- Layer direction + cycles ---
    lerrs = []
    graph = {}
    for did, fm in doc_fm.items():
        me = docs.get(did)
        if not me:
            continue
        graph[did] = fm.get('depends_on', [])
        for dep in fm.get('depends_on', []):
            dd = docs.get(dep)
            if not dd:
                lerrs.append(f"{did} depends on unknown {dep}"); continue
            if me['layer'] == 'schema':
                if dd['layer_order'] > 1:
                    lerrs.append(f"{did} (schema) depends on {dep} (layer {dd['layer']}); schemas may depend on layers 0-1 only")
            elif me['layer'] == 'reference':
                lerrs.append(f"{did} (reference) must be a leaf but depends on {dep}")
            elif dd['layer'] == 'reference' and me['layer'] not in ('standard', 'profile', 'playbook'):
                lerrs.append(f"{did} (layer {me['layer']}) may not cite reference {dep}; references are cited by layers 3-5 only")
            elif dd['layer_order'] > me['layer_order'] and dd['layer'] not in ('schema', 'reference'):
                lerrs.append(f"{did} (layer {me['layer']}) depends on lower layer {dep} ({dd['layer']})")
    seen, stack = set(), set()
    def visit(n, path):
        if n in stack:
            lerrs.append('cycle: ' + ' -> '.join(path + [n])); return
        if n in seen:
            return
        seen.add(n); stack.add(n)
        for m in graph.get(n, []):
            visit(m, path + [n])
        stack.discard(n)
    for n in graph:
        visit(n, [])
    rep.add('CHK-KB-LAYER-DIRECTION', 'FAIL' if lerrs else 'PASS', '; '.join(lerrs) or 'depends_on respects layer order; no cycles')

    # --- Rule format, uniqueness, vocab ---
    register = {}
    if os.path.exists(a.register):
        register = {r['concept_id']: r for r in csv.DictReader(open(a.register, encoding='utf-8'))}
    rerrs, ids = [], {}
    for r in rules:
        rid = r['id']
        if rid in ids:
            rerrs.append(f"duplicate rule id {rid} ({ids[rid]}, {r['doc']})")
        ids[rid] = r['doc']
        if not r['statement']:
            rerrs.append(f"{rid}: empty statement")
        for fld in RULE_FIELDS:
            if fld not in r['fields']:
                rerrs.append(f"{rid}: missing field {fld}")
        fl = r['fields']
        if fl.get('Origin') not in V['rule_origin']:
            rerrs.append(f"{rid}: origin {fl.get('Origin')!r} invalid")
        if fl.get('Status') not in V['rule_status']:
            rerrs.append(f"{rid}: status {fl.get('Status')!r} invalid")
        if fl.get('Enforceability') not in V['enforceability']:
            rerrs.append(f"{rid}: enforceability {fl.get('Enforceability')!r} invalid")
        for c in split_list(fl.get('Concepts', '')):
            if register and c not in register:
                rerrs.append(f"{rid}: unknown concept {c}")
        for c in split_list(fl.get('Checks', '')):
            if not re.match(r'^CHK-[A-Z0-9-]+$', c):
                rerrs.append(f"{rid}: bad check id {c}")
    rep.add('CHK-KB-RULE-ID-UNIQUE', 'FAIL' if rerrs else 'PASS', '; '.join(rerrs) or f"{len(rules)} rules, all well-formed and unique")

    # --- Provenance ---
    perrs, pending_new = [], []
    for r in rules:
        fl = r['fields']
        if not split_list(fl.get('Sources', '')):
            perrs.append(f"{r['id']}: no sources")
        if fl.get('Origin') == 'new':
            if fl.get('Status') == 'approved' and 'approved by' not in fl.get('Note', '').lower():
                perrs.append(f"{r['id']}: origin new approved without named approver in Note")
            if fl.get('Status') != 'approved':
                pending_new.append(r['id'])
    rep.add('CHK-KB-PROVENANCE', 'FAIL' if perrs else 'PASS', '; '.join(perrs) or 'every rule has sources')
    if pending_new:
        rep.add('CHK-KB-PROVENANCE', 'WARN', f"origin=new rules awaiting human approver: {', '.join(pending_new)}", blocking=False)
    drafts = sum(1 for r in rules if r['fields'].get('Status') == 'draft')
    if drafts:
        rep.add('CHK-KB-PROVENANCE', 'INFO', f"{drafts}/{len(rules)} rules still status=draft (awaiting review)", blocking=False)

    # --- Links ---
    kerrs, fwd = [], set()
    for f, body in bodies.items():
        for k in set(re.findall(r'\bK[0-9]{3}\b', body)):
            if k not in docs:
                kerrs.append(f"{f}: unknown {k}")
        for ref in set(RULE_REF.findall(body)):
            if ref not in ids:
                if ref.startswith('GOV-'):
                    kerrs.append(f"{f}: reference to undefined rule {ref}")
                else:
                    fwd.add(ref)
    for did, fm in doc_fm.items():
        for k in fm.get('related', []) + fm.get('supersedes', []):
            if k not in docs:
                kerrs.append(f"{did}: related/supersedes unknown {k}")
    rep.add('CHK-KB-LINKS', 'FAIL' if kerrs else 'PASS', '; '.join(kerrs) or 'all K-IDs and governance rule references resolve')
    if fwd:
        rep.add('CHK-KB-LINKS', 'INFO', f"forward references to rules in unwritten layers: {', '.join(sorted(fwd))}", blocking=False)

    # --- Vocabulary <-> schema defs sync ---
    verrs = []
    D = defs.get('$defs', {})
    for k, v in vocab['vocabularies'].items():
        if k == 'domain':
            continue
        if k not in D or D[k].get('enum') != v['values']:
            verrs.append(f"$defs/{k} differs from vocabularies.json")
    for k in D:
        if 'enum' in D[k] and k not in vocab['vocabularies']:
            verrs.append(f"$defs/{k} has no vocabulary entry")
    rep.add('CHK-KB-VOCAB-SYNC', 'FAIL' if verrs else 'PASS', '; '.join(verrs) or 'common.defs enums match vocabularies.json')

    # --- Schema $ref resolution ---
    serrs = []
    def walk(o, f):
        if isinstance(o, dict):
            for kk, vv in o.items():
                if kk == '$ref' and isinstance(vv, str):
                    tgt, _, frag = vv.partition('#')
                    tdoc = data.get('06-schemas/' + tgt) if tgt else data.get(f)
                    node = tdoc
                    for part in [p for p in frag.split('/') if p]:
                        node = node.get(part) if isinstance(node, dict) else None
                    if node is None:
                        serrs.append(f"{f}: unresolved $ref {vv}")
                else:
                    walk(vv, f)
        elif isinstance(o, list):
            for x in o:
                walk(x, f)
    for f, o in data.items():
        if f.startswith('06-schemas/'):
            walk(o, f)
            kid = o.get('x-kb-id')
            if kid and (kid not in docs or docs[kid]['path'] != f):
                serrs.append(f"{f}: x-kb-id {kid} does not match catalog")
    rep.add('CHK-KB-SCHEMA-REFS', 'FAIL' if serrs else 'PASS', '; '.join(serrs) or 'all $ref resolve; x-kb-id matches catalog')

    # --- Concept coverage (blocking since D-50) ---
    if register:
        covered = set()
        for r in rules:
            covered.update(split_list(r['fields'].get('Concepts', '')))
        in_rules = covered & set(register)
        # Concepts whose home is not a rule (vocabulary, schema, playbook, template, reference, deferred)
        # are listed with their home in discovery/concept-dispositions.csv (consolidation-plan §8 item 1).
        disp, derrs = {}, []
        dpath = os.path.join(os.path.dirname(a.register), 'concept-dispositions.csv')
        if os.path.exists(dpath):
            for row in csv.DictReader(open(dpath, encoding='utf-8')):
                cid, kid = row.get('concept_id', ''), row.get('home_kid', '')
                if cid not in register:
                    derrs.append(f"disposition for unknown concept {cid}")
                elif cid in in_rules:
                    derrs.append(f"{cid} is mapped to a rule and also dispositioned")
                elif kid not in docs:
                    derrs.append(f"{cid}: home {kid} not in catalog")
                else:
                    disp[cid] = row.get('disposition', '')
        open_c = sorted(set(register) - in_rules - set(disp))
        deferred = sorted(c for c, d in disp.items() if d == 'deferred')
        msg = (f"{len(in_rules)}/{len(register)} concepts mapped to rules, {len(disp)} dispositioned to non-rule homes "
               f"({len(deferred)} deferred: {', '.join(deferred) or 'none'}), {len(open_c)} open")
        if open_c:
            msg += f": {', '.join(open_c)}"
        # Blocking since D-50: K060 is built and no concept is deferred (K100 condition met).
        bad = derrs + ([f"open concepts: {', '.join(open_c)}"] if open_c else []) + \
            ([f"deferred concepts: {', '.join(deferred)}"] if deferred else [])
        rep.add('CHK-KB-CONCEPT-COVERAGE', 'FAIL' if bad else 'PASS', '; '.join(bad) or msg)
    else:
        rep.add('CHK-KB-CONCEPT-COVERAGE', 'N/A', 'concept register not found', blocking=False)

    # --- Schema metaschema + sample fixtures (needs dev deps: kb/tools/requirements-dev.txt) ---
    fixtures_dir = os.path.join(here, 'fixtures')
    try:
        import jsonschema
    except ImportError:
        rep.add('CHK-KB-SCHEMA-SAMPLES', 'N/A', 'jsonschema not installed; run with .venv/Scripts/python (see requirements-dev.txt)', blocking=False)
    else:
        schemas = {f.split('/', 1)[1]: o for f, o in data.items() if f.startswith('06-schemas/') and f.endswith('.schema.json')}
        sdir = os.path.join(a.kb, '06-schemas')
        xerrs, n_ok = [], 0
        for name, o in schemas.items():
            try:
                jsonschema.Draft202012Validator.check_schema(o)
            except jsonschema.exceptions.SchemaError as e:
                xerrs.append(f"{name}: invalid schema: {e.message}")
        counts = {'valid': 0, 'invalid': 0}
        for stem in sorted(os.listdir(fixtures_dir)) if os.path.isdir(fixtures_dir) else []:
            sname = stem + '.schema.json'
            if sname not in schemas:
                xerrs.append(f"fixtures/{stem}: no schema {sname}"); continue
            validator = schema_validator(jsonschema, schemas, sname, sdir)
            for fx in sorted(os.listdir(os.path.join(fixtures_dir, stem))):
                inst = json.load(open(os.path.join(fixtures_dir, stem, fx), encoding='utf-8'))
                errors = list(validator.iter_errors(inst))
                kind = 'valid' if fx.startswith('valid') else 'invalid'
                counts[kind] += 1
                if kind == 'valid' and errors:
                    xerrs.append(f"{stem}/{fx} should pass: {errors[0].message[:120]}")
                elif kind == 'invalid' and not errors:
                    xerrs.append(f"{stem}/{fx} should fail but passed")
                else:
                    n_ok += 1
        for name in schemas:
            stem = name[:-len('.schema.json')]
            if stem != 'common.defs' and not os.path.isdir(os.path.join(fixtures_dir, stem)):
                xerrs.append(f"{name}: no fixtures")
        rep.add('CHK-KB-SCHEMA-SAMPLES', 'FAIL' if xerrs else 'PASS', '; '.join(xerrs) or
                f"{len(schemas)} schemas valid against draft 2020-12; {counts['valid']} valid fixtures pass, {counts['invalid']} invalid fixtures rejected")

        # D-55 R2: every document's parsed front matter and rules validate against K097 itself
        k097 = schema_validator(jsonschema, schemas, 'kb-document-and-rule.schema.json', sdir)
        by_doc = {}
        for r in rules:
            by_doc.setdefault(r['doc'], []).append(r)
        kerrs = []
        for path, fmv in sorted(fm_by_path.items()):
            inst = {'front_matter': fmv, 'rules': []}
            for r in by_doc.get(path, []):
                fl = r['fields']
                obj = {'id': r['id'], 'level': r['level'], 'statement': r['statement'],
                       'concepts': split_list(fl.get('Concepts', '')), 'sources': split_list(fl.get('Sources', '')),
                       'origin': fl.get('Origin', ''), 'status': fl.get('Status', ''), 'verification': fl.get('Verification', ''),
                       'enforceability': fl.get('Enforceability', ''), 'checks': split_list(fl.get('Checks', ''))}
                if 'Note' in fl:
                    obj['note'] = fl['Note']
                inst['rules'].append(obj)
            for e in list(k097.iter_errors(inst))[:2]:
                kerrs.append(f"{path}: {'/'.join(str(x) for x in e.absolute_path)}: {e.message[:100]}")
        rep.add('CHK-KB-FRONTMATTER', 'FAIL' if kerrs else 'PASS', '; '.join(kerrs[:10]) or
                f"{len(fm_by_path)} documents and {len(rules)} rules valid against K097")

    # --- ASVS 5.0.0 IDs in K110 (D-60) ---
    _k110 = os.path.join(a.kb, '08-references', 'external-standards-map.md')
    _ad = os.path.join(a.kb, '08-references', 'asvs-5.0.0-requirements.json')
    if not (os.path.exists(_k110) and os.path.exists(_ad)):
        rep.add('CHK-KB-ASVS-IDS', 'N/A', 'K110 or the ASVS data file is missing', blocking=False)
    else:
        import hashlib as _hl
        _probe, _ = asvs_id_errors("| v5.0.0-1.1.1 | 2 | NO-SUCH-001 | full |\n| v5.0.0-99.1.1 | 1 | — | none |",
                                   {'count': 1, 'requirements': [{'id': 'v5.0.0-1.1.1', 'level': 1}]}, 'x', set())
        if len(_probe) < 5:
            rep.add('CHK-KB-ASVS-IDS', 'FAIL', f'self-test: expected at least 5 problems on planted rows, got {len(_probe)}')
        else:
            _raw = open(_ad, 'rb').read()
            _errs, _n = asvs_id_errors(open(_k110, encoding='utf-8').read(), json.loads(_raw), _hl.sha256(_raw).hexdigest(),
                                       {r['id'] for r in rules})
            rep.add('CHK-KB-ASVS-IDS', 'FAIL' if _errs else 'PASS', '; '.join(_errs[:10]) or
                    f"{_n} mapped ASVS 5.0.0 requirements exist with the right level; data file and CSV hashes match K110")

    # --- Not yet applicable ---
    playbooks = [d for d in docs.values() if d['layer'] == 'playbook' and d['status'] == 'written']

    # --- Playbook skill blocks (K096) ---
    if not playbooks:
        rep.add('CHK-KB-SKILL-BLOCKS', 'N/A', 'no playbooks written yet', blocking=False)
    else:
        kerrs2, n_sk = [], 0
        skill_schema = data.get('06-schemas/skill.schema.json')
        try:
            import jsonschema
            s2 = {f.split('/', 1)[1]: o for f, o in data.items() if f.startswith('06-schemas/')}
            sv = schema_validator(jsonschema, s2, 'skill.schema.json', os.path.join(a.kb, '06-schemas'))
        except ImportError:
            sv = None
        for d in playbooks:
            fm = doc_fm.get(d['id'], {})
            if fm.get('scope') == 'template':
                continue
            blocks = re.findall(r'```json skill\n(.*?)\n```', bodies.get(d['path'], ''), re.S)
            if len(blocks) != 1:
                kerrs2.append(f"{d['id']}: expected 1 skill block, found {len(blocks)}"); continue
            try:
                sk = json.loads(blocks[0])
            except json.JSONDecodeError as e:
                kerrs2.append(f"{d['id']}: skill block not JSON: {e}"); continue
            n_sk += 1
            if sv:
                for e in sv.iter_errors(sk):
                    kerrs2.append(f"{d['id']}: skill schema: {e.message[:100]}")
            for rid in sk.get('applicable_standards', []):
                if rid not in ids:
                    kerrs2.append(f"{d['id']}: applicable_standards cites undefined rule {rid}")
            for k in sk.get('required_context', []) + sk.get('depends_on', []):
                if k not in docs:
                    kerrs2.append(f"{d['id']}: unknown KB id {k}")
            if sorted(sk.get('depends_on', [])) != sorted(fm.get('depends_on', [])):
                kerrs2.append(f"{d['id']}: skill depends_on differs from front-matter")
            if sorted(sk.get('modes', [])) != sorted(fm.get('modes', [])):
                kerrs2.append(f"{d['id']}: skill modes differ from front-matter")
            for o in sk.get('outputs', []):
                if o.startswith('report-templates.md#'):
                    tmpl = o.split('#', 1)[1]
                    if f"## {tmpl} " not in bodies.get('06-schemas/report-templates.md', ''):
                        kerrs2.append(f"{d['id']}: report template {o} not found")
                elif '06-schemas/' + o not in data:
                    kerrs2.append(f"{d['id']}: output schema {o} not found")
            body_rules = set(RULE_REF.findall(bodies.get(d['path'], '').split('```json skill')[0]))
            if body_rules - set(sk.get('applicable_standards', [])):
                pass  # rules mentioned in procedure text but not governing are allowed

        # Repository skills (D-69, AI-SKILL-001): .claude/skills/*/SKILL.md files that carry a skill block.
        # Playbook-only checks (front-matter agreement, report templates) do not apply to them.
        _required = (skill_schema or {}).get('required', [])

        def repo_skill_errors(label, sk):
            errs = []
            if sv:
                errs += [f'{label}: skill schema: {e.message[:100]}' for e in sv.iter_errors(sk)]
            else:
                errs += [f'{label}: missing required field {k}' for k in _required if k not in sk]
            errs += [f'{label}: applicable_standards cites undefined rule {r}' for r in sk.get('applicable_standards', []) if r not in ids]
            errs += [f'{label}: unknown KB id {k}' for k in sk.get('required_context', []) + sk.get('depends_on', []) if k not in docs]
            return errs

        _fx = os.path.join(here, 'fixtures', 'skill', 'invalid-missing-prohibited-actions.json')
        if not any('prohibited_actions' in e for e in repo_skill_errors('probe', json.load(open(_fx, encoding='utf-8')))):
            kerrs2.append('self-test: the planted skill without prohibited_actions was not caught')
        n_repo = 0
        for sp in sorted(glob.glob(os.path.join(os.path.dirname(a.kb), '.claude', 'skills', '*', 'SKILL.md'))):
            label = os.path.relpath(sp, os.path.dirname(a.kb))
            with open(sp, encoding='utf-8') as f:
                blocks = re.findall(r'```json skill\n(.*?)\n```', f.read(), re.S)
            if not blocks:
                continue  # not every Claude skill is a harness skill
            if len(blocks) != 1:
                kerrs2.append(f'{label}: expected 1 skill block, found {len(blocks)}'); continue
            try:
                sk = json.loads(blocks[0])
            except json.JSONDecodeError as e:
                kerrs2.append(f'{label}: skill block not JSON: {e}'); continue
            n_repo += 1
            kerrs2 += repo_skill_errors(label, sk)
        rep.add('CHK-KB-SKILL-BLOCKS', 'FAIL' if kerrs2 else 'PASS', '; '.join(kerrs2) or
                f"{n_sk} playbook and {n_repo} repository skill blocks valid"
                f"{' against skill.schema.json' if sv else ' (schema validation skipped: no jsonschema; required fields checked for repository skills)'}; cited rules and KB ids resolve")

    # --- No restatement of rule text in playbooks ---
    if not playbooks:
        rep.add('CHK-KB-NO-RESTATE', 'N/A', 'no playbooks written yet', blocking=False)
    else:
        def words(t):
            return re.findall(r"[a-z0-9']+", t.lower())
        N = 10
        shingles = {}
        for r in rules:
            w = words(r['statement'])
            for i in range(len(w) - N + 1):
                shingles.setdefault(' '.join(w[i:i + N]), r['id'])
        hits = []
        for d in playbooks:
            w = words(bodies.get(d['path'], '').split('```json skill')[0])
            found = set()
            for i in range(len(w) - N + 1):
                rid = shingles.get(' '.join(w[i:i + N]))
                if rid:
                    found.add(rid)
            if found:
                hits.append(f"{d['id']} restates text of {', '.join(sorted(found))}")
        rep.add('CHK-KB-NO-RESTATE', 'FAIL' if hits else 'PASS', '; '.join(hits) or f"no {N}-word run of any rule statement appears in {len(playbooks)} playbooks")
    k110 = docs.get('K110')
    if k110['status'] != 'written':
        rep.add('CHK-KB-VERSIONS-PINNED', 'N/A', 'K110 not written yet', blocking=False)
    else:
        body = bodies.get(k110['path'], '')
        sect = body.split('## Pinned versions', 1)[-1].split('\n## ', 1)[0]
        rows = [l for l in sect.splitlines() if l.startswith('| ') and not l.startswith('| Standard') and not l.startswith('|---')]
        unpinned, verrs = [], []
        if 'verified_on: ' not in sect:
            verrs.append('pinned-versions section lacks verified_on date')
        for l in rows:
            cells = [c.strip() for c in l.strip('|').split('|')]
            if len(cells) < 2 or not cells[1]:
                verrs.append(f"row without version: {cells[0] if cells else l}")
            elif '**' not in cells[1]:
                unpinned.append(cells[0])
        # Universal standards must not cite core security/accessibility standards without a version.
        unversioned = re.compile(r'OWASP (Top 10|ASVS|WSTG|API Security Top 10)(?!:?\s*(?:20\d\d|v?\d|for ))')
        unpinned_cs = re.compile(r'Cheat ?Sheets?(?: ?Series)?(?![^\n]{0,40}(?:pinned by commit|commit [0-9a-f]{7}|K110))', re.I)
        for f, b in bodies.items():
            if f == k110['path']:
                continue
            for m in unversioned.finditer(b):
                verrs.append(f"{f}: unversioned reference '{m.group(0)}'")
            for m in unpinned_cs.finditer(b):  # D-84: the Cheat Sheet Series is cited through its K110 commit pin
                verrs.append(f"{f}: Cheat Sheet Series cited without its commit pin '{m.group(0)}'")
        sys.path.insert(0, here)  # sibling helper; -I does not add it
        from project_common import compliance_catalog, CATALOG_COLS
        _ok = dict(zip(CATALOG_COLS, ['a', 'A', 'framework', '1', 'confirmed', '2026-12-29', 'CHECK', 'always', 'GOV-PRIN-001', 'x']))
        _bad = [{**_ok, 'ID': 'b', 'Verified on': '—'}, {**_ok, 'ID': 'c', 'Use': 'MAYBE'}, {**_ok, 'ID': 'd', 'Assessed by': 'GOV-NONE-999'}, {**_ok, 'ID': 'e', 'Edition': ''}, _ok,
                {**_ok, 'ID': 'f', 'Verified on': '2026-13-45'}, {**_ok, 'ID': 'g', 'Official page': 'As pinned', 'Edition': '9'},
                {**_ok, 'ID': 'i', 'Verified on': '20261229'}, {**_ok, 'ID': 'j', 'Official page': 'As pinned', 'Verified on': '2026-12-01'}]
        _pin = '2026-12-29\n| A | **1** | x |\n| B | **1** | verified 2026-12-01 |'
        if catalog_errors([_ok, {**_ok, 'ID': 'h', 'Official page': 'As pinned'}], ids, _pin) or len(catalog_errors([_ok] + _bad, ids, _pin)) != 9 or not catalog_errors([], ids):
            verrs.append('self-test: planted compliance catalog problems were not exactly the ones reported')
        _cat = compliance_catalog(body)
        verrs += catalog_errors(_cat, ids, sect)
        rep.add('CHK-KB-VERSIONS-PINNED', 'FAIL' if verrs else 'PASS', '; '.join(verrs) or f"{len(rows)} standards listed with verified_on; {len(_cat)} compliance catalog entries well-formed; no unversioned OWASP references in other documents")
        if unpinned:
            rep.add('CHK-KB-VERSIONS-PINNED', 'WARN', f"listed but not pinned to a specific version: {', '.join(unpinned)}", blocking=False)

    # --- UI pattern library (D-75): K112 entry fields, status and review age; report-only ---
    k112 = docs.get('K112')
    if k112 and k112['status'] == 'written':
        _today = datetime.date.today()
        _plant = ('## Index\n`forms/x` `forms/ghost`\n\n## Entries\n\n### Bad Id\n- **Pattern:**\n- **Evidence type:** `rumour`\n'
                  '- **Status:** `needs-review`\n- **Last reviewed:** 2020-01-01\n'
                  '\n### forms/x\n- **Status:** `draft`\n- **Last reviewed:** 2999-01-01\n'
                  '\n### forms/y\n- **Status:** `verified`\n- **Sources:** see http notes\n- **What it is:** y\n'
                  '- **Evidence and caveats:** https://example.org\n- **Last reviewed:** soon\n\n### forms/y\n')
        _probe = ' | '.join(uxref_problems(_plant, _today))
        _want = ['duplicate id', 'not listed in the Index', 'missing', 'empty Pattern', 'not category/pattern-name',
                 'unknown evidence type', 'status needs-review', 'unknown status', 'verified without a source URL',
                 'over 12 months', 'in the future', 'not YYYY-MM-DD', 'has no entry']
        _miss = [w for w in _want if w not in _probe]
        if uxref_problems('\n## Entries\n', _today) != ['no entries']:
            _miss.append('no entries')
        if uxref_problems('no sections', _today) != ['no "## Entries" section']:
            _miss.append('no Entries section')
        if _miss:
            rep.add('CHK-KB-UXREF', 'FAIL', f"self-test: planted problems not caught: {', '.join(_miss)}")
        else:
            _body = bodies.get(k112['path'], '')
            _n = _body.split('\n## Entries', 1)[-1].count('\n### ')
            _p = uxref_problems(_body, _today)
            if _p:
                rep.add('CHK-KB-UXREF', 'WARN', '; '.join(_p), blocking=False)
            else:
                rep.add('CHK-KB-UXREF', 'PASS', f"{_n} K112 entries complete, verified and reviewed within 12 months")

    # --- Distributed design pattern reference (D-85): K114 entries, same checks as K112 with K114's fields; report-only ---
    k114 = docs.get('K114')
    if k114 and k114['status'] == 'written':
        _today = datetime.date.today()
        _plant = '## Index\n`a/b`\n\n## Entries\n\n### a/b\n- **Pattern:** p\n- **Status:** `verified`\n- **Last reviewed:** 2026-01-01\n'
        _probe = ' | '.join(uxref_problems(_plant, _today, DPREF_FIELDS))
        _miss = [w for w in ('missing Decision it answers', 'verified without a source URL') if w not in _probe]
        if _miss:
            rep.add('CHK-KB-DPREF', 'FAIL', f"self-test: planted problems not caught: {', '.join(_miss)}")
        else:
            _body = bodies.get(k114['path'], '')
            _n = _body.split('\n## Entries', 1)[-1].count('\n### ')
            _p = uxref_problems(_body, _today, DPREF_FIELDS)
            if _p:
                rep.add('CHK-KB-DPREF', 'WARN', '; '.join(_p), blocking=False)
            else:
                rep.add('CHK-KB-DPREF', 'PASS', f"{_n} K114 entries complete, verified and reviewed within 12 months")

    # --- Playbook consistency (W6 pilot F5/F6, D-39): skill outputs vs Outputs table; depends_on vs context + outputs ---
    if playbooks:
        perr = []
        schema_kid = {d['path'].split('/', 1)[1]: k for k, d in docs.items() if d['path'].startswith('06-schemas/')}
        for d in playbooks:
            fm = doc_fm.get(d['id'], {})
            if fm.get('scope') == 'template':
                continue
            body = bodies.get(d['path'], '')
            blocks = re.findall(r'```json skill\n(.*?)\n```', body, re.S)
            if len(blocks) != 1:
                continue
            sk = json.loads(blocks[0])
            outsec = body.split('## Outputs', 1)[-1].split('\n## ', 1)[0]
            out_kids = set(re.findall(r'\bK[0-9]{3}\b', outsec))
            for o in sk.get('outputs', []):
                k = schema_kid.get(o)
                if k and k not in out_kids:
                    perr.append(f"{d['id']}: skill output {o} ({k}) missing from Outputs table")
            ctx = set(sk.get('required_context', []))
            for k in fm.get('depends_on', []):
                if k not in ctx and k not in out_kids:
                    perr.append(f"{d['id']}: depends_on {k} is neither in Required context nor an output schema")
            # D-49 A7: Required context, its skill block and depends_on agree
            m_ctx = re.search(r'closure: (.*?)\.\n', body)
            body_ctx = set(re.findall(r'K[0-9]{3}', m_ctx.group(1))) if m_ctx else set()
            if body_ctx != ctx:
                perr.append(f"{d['id']}: Required context differs from the skill block's required_context: {sorted(body_ctx ^ ctx)}")
            for k in sorted(ctx - set(fm.get('depends_on', []))):
                perr.append(f"{d['id']}: Required context {k} is missing from depends_on")
            if set(sk.get('depends_on', [])) != set(fm.get('depends_on', [])):
                perr.append(f"{d['id']}: skill depends_on differs from front matter depends_on")
            perr += conditional_context_problems(d['id'], body, set(docs))
        _cc = '## Conditional context\n\n| Condition | Documents or sections |\n|---|---|\n| a task | K010, K999 |\n\n## Next\n'
        if conditional_context_problems('KX', _cc, set(docs)) != ['KX: Conditional context names K999, which is not in the catalog'] \
                or conditional_context_problems('KX', _cc.replace('K999', 'K011'), set(docs)):
            perr.append('self-test: planted unknown K-ID in a Conditional context table not caught, or a valid one rejected')
        _e = {'K1': ('05-playbooks/a.md', 'approved', 'universal', ['K200']), 'K200': ('03-standards/b.md', 'approved', 'universal', ['K201']),
              'K201': ('02-lifecycle/c.md', 'approved', 'universal', []), 'K202': ('03-standards/d.md', 'approved', 'universal', []),
              'K203': ('03-standards/e.md', 'approved', 'universal', []), 'K204': ('03-standards/f.md', 'draft', 'universal', []),
              'K205': ('03-standards/g.md', 'approved', 'universal', []), 'K206': ('03-standards/h.md', 'approved', 'universal', []),
              'K080': ('05-playbooks/k080.md', 'approved', 'universal', ['K206']),
              'K084': ('05-playbooks/k084.md', 'approved', 'universal', []), 'K207': ('03-standards/i.md', 'approved', 'universal', []),
              'K208': ('03-standards/j.md', 'approved', 'universal', [])}
        _b = {'05-playbooks/a.md': '## Conditional context\n\n| Condition | Documents or sections |\n|---|---|\n| x, as in K205 | K202 |\n',
              '05-playbooks/k084.md': '### Facets\n\n| Facet | Load |\n|---|---|\n| `ui` | K207 |\n\n### Other\n\n| a | K208 |\n'}
        reach = unreachable_standards({k: (d['path'], doc_fm.get(k, {}).get('status'), doc_fm.get(k, {}).get('scope'), doc_fm.get(k, {}).get('depends_on', []))
                                       for k, d in docs.items()}, bodies)
        if unreachable_standards(_e, _b) != ['K203', 'K205', 'K206', 'K208']:
            rep.add('CHK-KB-REACHABLE', 'FAIL', 'self-test: the planted unreachable standards (none, Condition column only, K080 only, outside the facets of K084) were not exactly the ones reported')
        else:
            rep.add('CHK-KB-REACHABLE', 'FAIL' if reach else 'PASS', f"no playbook loads {', '.join(reach)}" if reach else 'every approved lifecycle document and standard is loaded by a playbook')
        rep.add('CHK-KB-PLAYBOOK-CONSISTENCY', 'FAIL' if perr else 'PASS', '; '.join(perr) or f"{len(playbooks)} playbooks: skill outputs and depends_on consistent")

    # --- Playbook tables (D-44): rule rows only in Governing rules; every table has a separator; table matches skill ---
    if playbooks:
        terr = []
        rule_row = re.compile(r'^\| ([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-[0-9]{3}) \|')
        sep_row = re.compile(r'^\|(\s*:?-+:?\s*\|)+\s*$')
        for d in playbooks:
            body = bodies.get(d['path'], '')
            lines = body.split('\n')
            section, prev_table = '', False
            gov = set()
            for i, l in enumerate(lines):
                if l.startswith('## '):
                    section = l[3:].strip()
                is_row = l.startswith('|')
                if is_row and not prev_table and i + 1 < len(lines) and not sep_row.match(lines[i + 1]):
                    terr.append(f"{d['id']}: table at line {i + 1} has no separator row under its header")
                m = rule_row.match(l)
                if m:
                    if section == 'Governing rules':
                        gov.add(m.group(1))
                    else:
                        terr.append(f"{d['id']}: rule row {m.group(1)} outside Governing rules (section '{section}')")
                prev_table = is_row
            blocks = re.findall(r'```json skill\n(.*?)\n```', body, re.S)
            if len(blocks) == 1:
                std = set(json.loads(blocks[0]).get('applicable_standards', []))
                for r in sorted(std - gov):
                    terr.append(f"{d['id']}: skill applicable_standards {r} missing from Governing rules table")
                for r in sorted(gov - std):
                    terr.append(f"{d['id']}: Governing rules row {r} missing from skill applicable_standards")
        rep.add('CHK-KB-PLAYBOOK-TABLES', 'FAIL' if terr else 'PASS', '; '.join(terr) or f"{len(playbooks)} playbooks: rule rows only in Governing rules, tables well-formed, tables match skill blocks")

    # --- Archived source integrity (W8): archived originals match the hashes in discovery/source-map.yaml ---
    import hashlib as _hl
    _repo = os.path.dirname(os.path.dirname(a.register))
    _smp = os.path.join(_repo, 'discovery', 'source-map.yaml')
    if not os.path.exists(_smp):
        rep.add('CHK-KB-ARCHIVE-HASHES', 'N/A', 'source-map.yaml not found', blocking=False)
    else:
        _sm = open(_smp, encoding='utf-8').read()
        _ents = re.findall(r'- id: (D\d\d)\n(?:.*\n)*?    archived_path: "\./([^"]+)"\n    sha256: ([0-9a-f]{64})', _sm)
        if not _ents:
            rep.add('CHK-KB-ARCHIVE-HASHES', 'N/A', 'sources not archived yet', blocking=False)
        else:
            _bad = []
            for _id, _rel, _h in _ents:
                _fp = os.path.join(_repo, _rel)
                if not os.path.exists(_fp):
                    _bad.append(f"{_id}: {_rel} missing")
                elif _hl.sha256(open(_fp, 'rb').read()).hexdigest() != _h:
                    _bad.append(f"{_id}: hash differs from source-map.yaml")
            rep.add('CHK-KB-ARCHIVE-HASHES', 'FAIL' if _bad else 'PASS',
                    '; '.join(_bad) or f"{len(_ents)} archived sources match their SHA-256 in source-map.yaml")

    # --- README counts match the KB (inbox 2026-12-24 pack, G7) ---
    _rm = os.path.join(os.path.dirname(os.path.abspath(kb)), 'README.md')
    if not os.path.exists(_rm):
        rep.add('CHK-KB-README-COUNTS', 'N/A', 'no README.md beside the KB folder', blocking=False)
    else:
        _lv = lambda s: sum(r['level'] == s for r in rules)
        _counts = {'artifacts': (r'^The KB has (\d+) catalogued artifacts', (len(docs),)),
                   'rules, MUST, SHOULD': (r'\*\*(\d+) approved rules: (\d+) MUST and (\d+) SHOULD\*\*', (len(rules), _lv('MUST'), _lv('SHOULD'))),
                   'rules in Limitations': (r'Of the (\d+), fewer than', (len(rules),))}
        for _f in sorted({d['path'].split('/')[0] for d in docs.values()}):
            _counts[_f] = (r'^\| [^|]* \| `' + re.escape(_f) + r'` \| (\d+) \| (\d+) \|',
                           (sum(d['path'].startswith(_f + '/') for d in docs.values()), sum(r['doc'].startswith(_f + '/') for r in rules)))
        for _e in sorted(V['enforceability']):
            _counts[_e] = (r'^\| `' + re.escape(_e) + r'` \|.*\| (\d+) \|$', (sum(r['fields'].get('Enforceability') == _e for r in rules),))
        _t = {'a': (r'(\d+) rules', (5,))}
        if [len(readme_count_errors(x, _t)) for x in ('5 rules', '4 rules', 'none')] != [0, 1, 1]:
            rep.add('CHK-KB-README-COUNTS', 'FAIL', 'self-test: a wrong or missing count was not caught, or a right one rejected')
        else:
            _errs = readme_count_errors(open(_rm, encoding='utf-8').read(), _counts)
            rep.add('CHK-KB-README-COUNTS', 'FAIL' if _errs else 'PASS', '; '.join(_errs) or f'{len(_counts)} README counts match the KB')

    # --- Rule map (DESIGN-ENF-001): every approved MUST and SHOULD rule has one row with its proof, trigger and blocking point ---
    _texts = []
    for _n in ('rule-proof-map.csv', 'rule-triggers.csv'):
        _p = os.path.join(kb, 'policy', _n)
        if os.path.exists(_p):
            with open(_p, encoding='utf-8', newline='') as _f:
                _texts.append(_f.read())
    _probs = _rule_proof_selftest()
    if _probs:
        rep.add('CHK-KB-RULE-PROOF', 'FAIL', 'self-test: ' + '; '.join(_probs[:10]))
    elif len(_texts) != 2:
        rep.add('CHK-KB-RULE-PROOF', 'FAIL', 'kb/policy/rule-proof-map.csv or rule-triggers.csv missing')
    else:
        _ok = {i for i, fm in doc_fm.items() if fm.get('status') == 'approved'}
        _errs, _notes = rule_proof_problems(*_texts, rules, _ok, bodies.get('07-checks/check-catalog.md', ''))
        if _errs:
            rep.add('CHK-KB-RULE-PROOF', 'FAIL', '; '.join(_errs[:10]) + (f' and {len(_errs) - 10} more' if len(_errs) > 10 else ''))
        else:
            rep.add('CHK-KB-RULE-PROOF', 'WARN' if _notes else 'PASS', f"{len(_texts[0].splitlines()) - 1} MUST and SHOULD rules have one valid row each"
                    + (f"; check names to settle: {'; '.join(_notes)}" if _notes else ''), blocking=False)

    # --- Rule index (DESIGN-ENF-002 section 4): current, complete, and no new mandatory rule without a mechanism ---
    _gen = os.path.join(here, 'gen_rule_index.py')
    if not os.path.exists(_gen):
        rep.add('CHK-KB-RULE-INDEX', 'FAIL', 'gen_rule_index.py missing')
    else:
        _p = subprocess.run([sys.executable, '-I', _gen, '--check', '--kb', kb], capture_output=True, text=True, stdin=subprocess.DEVNULL)
        _said = (_p.stdout.strip() or _p.stderr.strip()[-300:] or 'gen_rule_index.py gave no result')
        rep.add('CHK-KB-RULE-INDEX', 'PASS' if _p.returncode == 0 else 'FAIL', _said)  # NOT_RUN fails too: it is not a pass

    # --- Decision ID placeholder (GOV-TRC-007 procedure, inbox 2026-12-22 sixth pack, G4): assigned at merge ---
    _probe = [len(PLACEHOLDER.findall(t)) for t in ('decision-log D-NEXT]', 'use `D-NEXT` here', 'D-NEXTX', '(D-NEXT, G1)')]
    _tree_err = _placeholder_tree_selftest()
    if _probe != [1, 0, 0, 1]:
        rep.add('CHK-KB-DECISION-PLACEHOLDER', 'FAIL', f'self-test: placeholder scan gave {_probe}, expected [1, 0, 0, 1]')
    elif _tree_err:
        rep.add('CHK-KB-DECISION-PLACEHOLDER', 'FAIL', 'self-test: ' + _tree_err)
    else:
        _root = os.path.dirname(os.path.dirname(here))
        _hits = [f'{r} ({n})' for r, n in placeholder_files(_root)]
        _env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
        try:
            _br = subprocess.run(['git', '-C', _root, 'rev-parse', '--abbrev-ref', 'HEAD'], capture_output=True,
                                 text=True, env=_env).stdout.strip()
        except OSError:
            _br = ''
        if not _hits:
            rep.add('CHK-KB-DECISION-PLACEHOLDER', 'PASS', 'no unassigned decision placeholders')
        elif _br in ('main', 'master'):
            rep.add('CHK-KB-DECISION-PLACEHOLDER', 'FAIL', 'assign the decision ID before merge (--assign-decision-id): ' + ', '.join(_hits))
        else:
            rep.add('CHK-KB-DECISION-PLACEHOLDER', 'WARN', f"branch {_br or '?'}: placeholder awaits its ID at merge in " + ', '.join(_hits), blocking=False)

    # --- Unique-content retention (consolidation-plan §8 item 3; W8): sampled source phrases still present in kb/ ---
    import subprocess as _sp
    _rc = os.path.join(here, 'retention_check.py')
    if not os.path.exists(_rc):
        rep.add('CHK-KB-RETENTION', 'N/A', 'retention_check.py not present', blocking=False)
    else:
        _out = _sp.run([sys.executable, '-I', _rc], cwd=os.path.dirname(os.path.dirname(a.register)), capture_output=True, text=True).stdout
        _m = re.search(r'retained (\d+)/(\d+)', _out)
        _miss = [l.split('|')[2].strip() for l in _out.splitlines() if l.startswith('MISS')]
        if not _m:
            rep.add('CHK-KB-RETENTION', 'FAIL', 'retention_check.py produced no result')
        else:
            rep.add('CHK-KB-RETENTION', 'FAIL' if _miss else 'PASS',
                    (f"missing: {', '.join(_miss)}" if _miss else f"{_m.group(1)}/{_m.group(2)} sampled unique-content items present (a sample, not exhaustive proof)"))

    # --- Harness-output checks self-test (W5 part 2, §6.2): check_outputs.py must catch every planted violation ---
    import importlib.util as _ilu, contextlib as _cl, io as _io
    _spec = _ilu.spec_from_file_location('check_outputs', os.path.join(here, 'check_outputs.py'))
    if _spec is None or not os.path.exists(os.path.join(here, 'check_outputs.py')):
        rep.add('CHK-KB-OUTPUT-CHECKS', 'N/A', 'check_outputs.py not present', blocking=False)
    else:
        _co = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_co)
        with _cl.redirect_stdout(_io.StringIO()):
            _probs = _co.self_test()
        rep.add('CHK-KB-OUTPUT-CHECKS', 'FAIL' if _probs else 'PASS',
                '; '.join(_probs[:10]) or 'check_outputs.py self-test: good fixture clean, every planted violation caught')

    # --- Project checks self-tests (K100 group C, D-50): each project-check script must catch every planted problem ---
    _probs, _ran = [], []
    for _name in ('check_supabase', 'check_project', 'harness_note', 'run_cleanup', 'run_session', 'rule_report', 'gen_adapters', 'gen_rule_index', 'rule_verdict_test', 'run_checks_test', 'harness_gate_test'):
        _sp = os.path.join(here, f'{_name}.py')
        if os.path.exists(_sp):
            _spec = _ilu.spec_from_file_location(_name, _sp)
            _m = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_m)
            _probs += [f'{_name}: {p}' for p in _m.self_test()]
            _ran.append(f'{_name}.py')
    if not _ran:
        rep.add('CHK-KB-PROJECT-CHECKS', 'N/A', 'no project-check scripts present', blocking=False)
    else:
        rep.add('CHK-KB-PROJECT-CHECKS', 'FAIL' if _probs else 'PASS',
                '; '.join(_probs[:10]) or f"{', '.join(_ran)} self-tests: good repositories clean, every planted problem caught")

    # --- Generated agent adapters (W5, D-06, AI-INSTR-001): dist/adapters must match a fresh generation ---
    dist = os.path.join(os.path.dirname(os.path.dirname(here)), 'dist', 'adapters')
    if not os.path.isdir(dist):
        rep.add('CHK-KB-ADAPTERS', 'N/A', 'dist/adapters not generated yet', blocking=False)
    else:
        import importlib.util, contextlib, io
        spec = importlib.util.spec_from_file_location('gen_adapters', os.path.join(here, 'gen_adapters.py'))
        ga = importlib.util.module_from_spec(spec); spec.loader.exec_module(ga)
        aerrs = []
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                files = ga.build(ga.DEFAULT_KB_REF)
            for name, block in files.items():
                pth = os.path.join(dist, name)
                old = open(pth, encoding='utf-8').read() if os.path.exists(pth) else None
                if old != ga.merge(old, block):
                    aerrs.append(f"{name} out of date (run: python -I kb/tools/gen_adapters.py --out dist/adapters)")
        except SystemExit as e:
            aerrs.append(f"generator refused: {e}")
        rep.add('CHK-KB-ADAPTERS', 'FAIL' if aerrs else 'PASS', '; '.join(aerrs) or f"dist/adapters matches a fresh generation ({', '.join(sorted(files))})")

    rep.print()
    return 1 if rep.failed() else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as e:  # checker error, not a KB failure
        print(f"checker error: {e}")
        sys.exit(2)
