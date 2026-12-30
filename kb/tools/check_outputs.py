"""Harness-output checks (consolidation-plan §6.2): run against a project's harness outputs.

Reads the JSON registers the harness writes (DOC-ENG-007: one JSON file per record) and checks them
against the KB rules. Report-only by default (CICD-PIPE-005). --strict exits 1 when a blocking check
(K100, D-40) fails; --strict-all exits 1 on any FAIL. --annotate CHECK prints only that check, as a
GitHub annotation; with --strict it exits 1 when that check fails, also when K100 calls it report-only.

  python -I kb/tools/check_outputs.py --root PROJECT [--registers docs/registers] [--outputs docs]
         [--diff-base REF --task TASK-ID] [--legal-register PATH]
         [--conventions-record PATH] [--today YYYY-MM-DD] [--strict | --strict-all] [--json FILE]
         [--annotate CHECK]
  python -I kb/tools/check_outputs.py --self-test

Standard library only. CHK-SCHEMA-VALID uses jsonschema when installed (kb/tools/requirements-dev.txt),
otherwise reports N/A; the other checks need no dependency.
"""
import argparse, datetime, fnmatch, glob, json, os, re, shutil, subprocess, sys, tempfile, functools, zoneinfo

HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(HERE)
SCHEMAS = os.path.join(KB, '06-schemas')
FOLDERS = {  # register folder name(s) -> schema stem
    'finding': ['findings'], 'task': ['tasks'], 'requirement': ['requirements'],
    'test-case': ['test-cases', 'test_cases', 'testcases'], 'approval': ['approvals'],
    'waiver': ['waivers'], 'trace-link': ['trace-links', 'trace_links'],
    'control-assessment': ['controls', 'control-assessments'],
    'dependency-record': ['dependencies'],  # K087 (D-51)
    'compliance-entry': ['compliance'],  # K086 (D-117)
}
VERIFICATION_KINDS = {'test_run', 'command_output', 'runtime', 'telemetry', 'human_attestation'}
# Checks whose FAIL blocks under --strict (K100, decision-log D-40, D-63). The others stay report-only.
BLOCKING = {'CHK-SCHEMA-VALID', 'CHK-VOCAB-VALID', 'CHK-EVIDENCE-REQUIRED', 'CHK-NA-JUSTIFIED',
            'CHK-TASK-COMPLETE', 'CHK-FINDING-DISPOSITION', 'CHK-NO-SECRETS-IN-OUTPUTS',
            'CHK-TEST-CLAIM-BACKED', 'CHK-RTM-COMPLETE', 'CHK-APPROVAL-REF', 'CHK-OWNER-REF',
            'CHK-VERIFIER-INDEPENDENT'}
ACTIVE = {'IN_PROGRESS', 'IN_REVIEW', 'IMPLEMENTED_UNVERIFIED', 'VERIFIED', 'DONE'}
REVIEWED = {'IMPLEMENTED_UNVERIFIED', 'VERIFIED', 'DONE'}
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling helper; -I does not add it
from project_common import SECRET_PATTERNS as _SHARED_PATTERNS, compliance_catalog, is_record, read_text, tracked_files
SECRET_PATTERNS = [rx for _, rx in _SHARED_PATTERNS]  # fallback when gitleaks is not installed; one shared list (D-69)


class Report:
    def __init__(self):
        self.rows = []

    def add(self, cid, status, msg):
        self.rows.append({'check': cid, 'status': status, 'message': msg})

    def failed(self, only=None):
        return any(r['status'] == 'FAIL' and (only is None or r['check'] in only) for r in self.rows)

    def print(self):
        for r in self.rows:
            tag = '' if r['check'] in BLOCKING else ' (report-only)'
            print(f"[{r['status']:<4}] {r['check']}{tag}: {r['message']}")
        c = {s: sum(1 for r in self.rows if r['status'] == s) for s in ('PASS', 'FAIL', 'WARN', 'N/A')}
        print(f"\nSummary: {c['PASS']} pass, {c['FAIL']} fail, {c['WARN']} warn, {c['N/A']} n/a")


def load_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def load_registers(reg_dir):
    """Return {schema_stem: [(path, record)]} and a list of unreadable files."""
    recs, bad = {k: [] for k in FOLDERS}, []
    for stem, names in FOLDERS.items():
        for n in names:
            d = os.path.join(reg_dir, n)
            if not os.path.isdir(d):
                continue
            for fn in sorted(os.listdir(d)):
                if not fn.endswith('.json'):
                    continue
                p = os.path.join(d, fn)
                try:
                    data = load_json(p)
                except (OSError, json.JSONDecodeError) as e:
                    bad.append(f'{p}: {e}')
                    continue
                for r in (data if isinstance(data, list) else [data]):
                    recs[stem].append((p, r))
    return recs, bad


def vocab():
    """Enum values per common.defs name, and the ordered evidence_level ladder."""
    defs = load_json(os.path.join(SCHEMAS, 'common.defs.schema.json'))['$defs']
    enums = {k: v['enum'] for k, v in defs.items() if isinstance(v, dict) and 'enum' in v}
    return enums


def enum_fields(schema_stem):
    """Top-level property -> common.defs enum name, from the record schema."""
    s = load_json(os.path.join(SCHEMAS, f'{schema_stem}.schema.json'))
    out = {}
    for k, v in s.get('properties', {}).items():
        ref = v.get('$ref', '') if isinstance(v, dict) else ''
        if ref.startswith('common.defs.schema.json#/$defs/'):
            out[k] = ref.rsplit('/', 1)[1]
    return out


def rid(rec):
    return rec.get('id') or rec.get('assessment_id') or '?'


def short(p, root):
    return os.path.relpath(p, root)


def run(root, reg_rel, outputs, diff_base, task_id, today, legal_register=None,
        conventions_record='docs/engineering/conventions.json'):
    rep = Report()
    reg = os.path.join(root, reg_rel)
    if not os.path.isdir(reg):
        rep.add('CHK-REGISTERS', 'N/A', f'no register folder at {reg_rel}')
        recs, bad = {k: [] for k in FOLDERS}, []
    else:
        recs, bad = load_registers(reg)
    enums = vocab()
    order = enums.get('evidence_level', [])
    tasks = {rid(r): r for _, r in recs['task']}
    tests = {rid(r) for _, r in recs['test-case']}
    approvals = {rid(r): r for _, r in recs['approval']}
    total = sum(len(v) for v in recs.values())
    if outputs is None:  # D-49 A4: default to harness paths, not all of docs/
        outputs = [d for d in (reg_rel, 'docs/test-runs') if os.path.isdir(os.path.join(root, d))]
        refs = set()
        for items in recs.values():
            for _, r in items:
                for e in r.get('evidence') or []:
                    refs.add(str(e.get('ref', '')).split(':')[0])
                refs.add(str(r.get('owner_ref', '')).split('#')[0])
        outputs += sorted(x for x in refs if x.startswith('docs/') and os.path.isfile(os.path.join(root, x))
                          and not any(x.startswith(o.rstrip('/') + '/') for o in outputs))

    # CHK-SCHEMA-VALID
    try:
        import jsonschema
    except ImportError:
        rep.add('CHK-SCHEMA-VALID', 'N/A', 'jsonschema not installed (see kb/tools/requirements-dev.txt); other checks still run')
    else:
        # D-47 A4: use `referencing` when present (jsonschema >= 4.18); otherwise resolve the KB's local $refs
        # with jsonschema's own RefResolver, so the check never silently skips when jsonschema is installed.
        schemas = {fn: load_json(os.path.join(SCHEMAS, fn)) for fn in os.listdir(SCHEMAS) if fn.endswith('.json')}
        try:
            from referencing import Registry, Resource
            registry = Registry().with_resources([(fn, Resource.from_contents(s)) for fn, s in schemas.items()])

            def validator(stem):
                return jsonschema.Draft202012Validator(schemas[f'{stem}.schema.json'], registry=registry)
        except ImportError:
            store = {}
            for fn, s in schemas.items():
                store[fn] = s
                store['file://' + os.path.join(SCHEMAS, fn)] = s

            def validator(stem):
                s = schemas[f'{stem}.schema.json']
                res = jsonschema.RefResolver(base_uri='file://' + os.path.join(SCHEMAS, f'{stem}.schema.json'),
                                             referrer=s, store=store)
                return jsonschema.Draft202012Validator(s, resolver=res)
        errs = list(bad)
        try:
            for stem, items in recs.items():
                v = validator(stem)
                for p, r in items:
                    for e in v.iter_errors(r):
                        errs.append(f'{short(p, root)}: {e.message[:120]}')
        except Exception as e:  # a schema step that cannot run is a failure, not N/A (D-47 A4)
            errs.append(f'schema validation could not run: {type(e).__name__}: {str(e)[:120]}')
        rep.add('CHK-SCHEMA-VALID', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or f'{total} records validate')

    # CHK-VOCAB-VALID
    errs = []
    for stem, items in recs.items():
        fields = enum_fields(stem)
        for p, r in items:
            for k, name in fields.items():
                if k in r and name in enums and r[k] not in enums[name]:
                    errs.append(f'{rid(r)}.{k}={r[k]!r}')
            for row in r.get('rows', []) if stem == 'control-assessment' else []:
                for k, name in (('verdict', 'verdict'), ('evidence_level', 'evidence_level'), ('applicability', 'applicability'),
                                ('method', 'assessment_method'), ('review_needed', 'review_needed')):
                    if k in row and row[k] not in enums.get(name, [row[k]]):
                        errs.append(f'{rid(r)} row {row.get("n")}.{k}={row[k]!r}')
    rep.add('CHK-VOCAB-VALID', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or f'all enumerated fields use K013 values ({total} records)')

    # CHK-EVIDENCE-REQUIRED (GOV-EVID-013, GOV-EVID-016) + evidence reference resolution
    errs, unresolved = [], []
    def check_refs(owner, evs):
        for e in evs or []:
            if e.get('kind') in ('code', 'config') and isinstance(e.get('ref'), str):
                # the path is the ref up to the first ':', '#', whitespace or '(' (refs often carry a note: "file.php:42 (why)")
                path = re.split(r'[:#\s(]', e['ref'].strip(), maxsplit=1)[0].rstrip(',;')
                if not path:
                    continue
                full = os.path.join(root, path)
                found = bool(glob.glob(full)) if any(ch in path for ch in '*?[') else os.path.exists(full)
                if not found:
                    unresolved.append(f'{owner}: {path}')
    for stem, items in recs.items():
        for p, r in items:
            ev = r.get('evidence')
            if stem == 'finding' and r.get('confidence') == 'CONFIRMED' and not ev:
                errs.append(f'{rid(r)}: CONFIRMED without evidence')
            lvl = r.get('evidence_level')
            if isinstance(lvl, str) and lvl.startswith('VERIFIED') and not ev:
                errs.append(f'{rid(r)}: {lvl} without evidence')
            check_refs(rid(r), ev)
            for row in r.get('rows', []) if stem == 'control-assessment' else []:
                rev = row.get('evidence') or []
                if row.get('verdict') == 'PASS':
                    lv = row.get('evidence_level')
                    low = lv not in order or ('IMPLEMENTED_IN_CODE' in order and order.index(lv) < order.index('IMPLEMENTED_IN_CODE'))
                    if not rev or low or not any(x.get('kind') in VERIFICATION_KINDS for x in rev):
                        errs.append(f'{rid(r)} row {row.get("n")}: PASS needs evidence_level >= IMPLEMENTED_IN_CODE and verification evidence (GOV-EVID-016)')
                check_refs(f'{rid(r)} row {row.get("n")}', rev)
    if errs:
        rep.add('CHK-EVIDENCE-REQUIRED', 'FAIL', '; '.join(errs[:20]))
    else:
        rep.add('CHK-EVIDENCE-REQUIRED', 'PASS', f'evidence present wherever required ({total} records)')
    if unresolved:
        rep.add('CHK-EVIDENCE-REQUIRED', 'WARN', f'{len(unresolved)} code/config evidence paths do not resolve under the project root: ' + '; '.join(unresolved[:10]))

    # CHK-NA-JUSTIFIED (GOV-EVID-008)
    errs = []
    for stem, items in recs.items():
        for p, r in items:
            if r.get('work_status') == 'NOT_APPLICABLE' and not str(r.get('justification', '')).strip():
                errs.append(f'{rid(r)}: NOT_APPLICABLE without justification')
            for row in r.get('rows', []) if stem == 'control-assessment' else []:
                if 'NOT_APPLICABLE' in (row.get('verdict'), row.get('applicability')) and not str(row.get('description', '')).strip():
                    errs.append(f'{rid(r)} row {row.get("n")}: NOT_APPLICABLE without justification')
    rep.add('CHK-NA-JUSTIFIED', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or 'every NOT_APPLICABLE has a justification')

    # CHK-TEST-CLAIM-BACKED (GOV-EVID-006, GOV-TRC-005)
    items = recs['test-case']
    if not items:
        rep.add('CHK-TEST-CLAIM-BACKED', 'N/A', 'no test-case records')
    else:
        errs = []
        for p, r in items:
            if r.get('result') in ('PASSED', 'FAILED', 'INCONCLUSIVE'):
                evs = [e for e in r.get('evidence') or [] if e.get('kind') in ('test_run', 'command_output')]
                if not evs and not r.get('run_id'):
                    errs.append(f'{rid(r)}: {r["result"]} without a test-run or command-output reference')
                for e in evs:
                    ref = str(e.get('ref', ''))
                    if '/' in ref and '://' not in ref and not os.path.exists(os.path.join(root, ref.split(':')[0])):
                        errs.append(f'{rid(r)}: test artifact {ref} not found')
            if r.get('result') == 'BLOCKED' and not str(r.get('blocker', '')).strip():
                errs.append(f'{rid(r)}: BLOCKED without a named blocker')
        rep.add('CHK-TEST-CLAIM-BACKED', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or f'{len(items)} test results backed by artifacts')

    # CHK-RTM-COMPLETE (GOV-TRC-001), extended to finding-driven fixes (D-47 A11)
    items = recs['requirement']
    fix_types = ('BUGFIX', 'SECURITY_FIX')
    done = ('VERIFIED', 'DONE')
    fixes = [(p, r) for p, r in recs['task'] if r.get('type') in fix_types and r.get('finding_ids') and
             (r.get('work_status') in done or (r.get('work_status') == 'BLOCKED' and r.get('tests')))]  # D-49 A4
    if not items and not fixes:
        rep.add('CHK-RTM-COMPLETE', 'N/A', 'no requirement records and no verified finding-driven fixes')
    else:
        errs = []
        for p, r in items:
            ids = r.get('test_case_ids') or []
            if not ids and not str(r.get('blocker', '')).strip():
                errs.append(f'{rid(r)}: no test case and no blocker')
            missing = [t for t in ids if tests and t not in tests]
            if missing:
                errs.append(f'{rid(r)}: unknown test cases {missing}')
        tc_by_finding = {}
        for _, t in recs['test-case']:
            for f in t.get('finding_ids') or []:
                tc_by_finding.setdefault(f, set()).add(rid(t))
        for p, r in fixes:
            linked = set(r.get('tests') or []) & tests
            for f in r['finding_ids']:
                if not (linked or tc_by_finding.get(f)):
                    errs.append(f'{rid(r)}: fix for {f} has no test-case record linked to the task or the finding')
        rep.add('CHK-RTM-COMPLETE', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or
                f'{len(items)} requirements and {len(fixes)} finding-driven fixes traced to tests or blockers')

    # CHK-TASK-COMPLETE (PLAN-004)
    items = recs['task']
    if not items:
        rep.add('CHK-TASK-COMPLETE', 'N/A', 'no task records')
    else:
        errs = []
        for p, r in items:
            ttype = r.get('type')
            miss = []
            if not r.get('acceptance_criteria'):
                miss.append('acceptance_criteria')
            if ttype not in ('AUDIT',) and not r.get('affected_files'):
                miss.append('affected_files')
            if ttype not in ('AUDIT', 'DOCS') and not r.get('tests'):
                miss.append('tests')
            if 'depends_on' not in r:
                miss.append('depends_on')
            if miss:
                errs.append(f'{rid(r)}: missing {", ".join(miss)}')
        rep.add('CHK-TASK-COMPLETE', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or f'{len(items)} tasks complete')

    # CHK-FINDING-DISPOSITION (GOV-TRC-002)
    items = recs['finding']
    if not items:
        rep.add('CHK-FINDING-DISPOSITION', 'N/A', 'no finding records')
    else:
        errs = []
        for p, r in items:
            if r.get('confidence') in ('CONFIRMED', 'LIKELY'):
                tids = r.get('task_ids') or []
                if not tids and not str(r.get('disposition_note', '')).strip():
                    errs.append(f'{rid(r)}: no task and no disposition')
                missing = [t for t in tids if tasks and t not in tasks]
                if missing:
                    errs.append(f'{rid(r)}: unknown tasks {missing}')
        rep.add('CHK-FINDING-DISPOSITION', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or f'{len(items)} findings have a task or disposition')

    guarded(rep, 'CHK-APPROVAL-REF', approval_check, root, recs['task'], approvals, diff_base, today)  # GOV-AUTH-004
    guarded(rep, 'CHK-UI-DESIGN-RECORD', ui_design_check, root, recs['task'], approvals)  # D-114
    guarded(rep, 'CHK-UI-ROUND', ui_round_check, root, recs['task'])
    guarded(rep, 'CHK-REPORT-ATTACHED', rule_report_check, root, recs['task'], approvals,
            {rid(r): r for _, r in recs['waiver']}, reg_rel, diff_base, today)  # GOV-DOD-009

    # CHK-DIFF-IN-SCOPE (AI-ORCH-003; warn only)
    if not (diff_base and task_id):
        rep.add('CHK-DIFF-IN-SCOPE', 'N/A', 'pass --diff-base and --task to compare changed files with a task')
    elif task_id not in tasks:
        rep.add('CHK-DIFF-IN-SCOPE', 'FAIL', f'task {task_id} not found')
    else:
        try:
            # D-49 A4: committed changes only, so other sessions' uncommitted edits are not attributed to this task
            out = subprocess.run(['git', '-C', root, 'diff', '--name-only', f'{diff_base}..HEAD'], capture_output=True, text=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError) as e:
            rep.add('CHK-DIFF-IN-SCOPE', 'N/A', f'git diff failed: {e}')
        else:
            allowed = tasks[task_id].get('affected_files') or []
            outs = [o.rstrip('/') + '/' for o in outputs] + [reg_rel.rstrip('/') + '/']
            changed = sorted({l.strip() for l in out.splitlines() if l.strip()})
            extra = [f for f in changed if not any(fnmatch.fnmatch(f, a) or f == a or f.startswith(a.rstrip('/') + '/') for a in allowed)
                     and not any(f.startswith(o) for o in outs)]
            rep.add('CHK-DIFF-IN-SCOPE', 'WARN' if extra else 'PASS',
                    f'{len(extra)} changed files outside {task_id} affected_files: ' + ', '.join(extra[:15]) if extra else f'{len(changed)} changed files within {task_id} scope')

    # CHK-NO-SECRETS-IN-OUTPUTS (GOV-PRIN-017)
    paths = [os.path.join(root, o) for o in outputs if os.path.exists(os.path.join(root, o))]
    if not paths:
        rep.add('CHK-NO-SECRETS-IN-OUTPUTS', 'N/A', 'no output paths found')
    elif shutil.which('gitleaks'):
        hits = 0
        with tempfile.TemporaryDirectory() as td:
            for i, pth in enumerate(paths):
                rpt = os.path.join(td, f'r{i}.json')
                cmd = ['gitleaks', 'dir', pth, '--redact', '--no-banner', '--exit-code', '0', '--report-format', 'json', '--report-path', rpt]
                cfg = os.path.join(root, '.gitleaks.toml')
                if os.path.isfile(cfg):  # D-49 A4: the project's own scanner config applies
                    cmd[2:2] = ['--config', cfg]
                subprocess.run(cmd, capture_output=True)
                if os.path.exists(rpt):
                    hits += len(load_json(rpt) or [])
        rep.add('CHK-NO-SECRETS-IN-OUTPUTS', 'FAIL' if hits else 'PASS',
                f'gitleaks found {hits} possible secrets in outputs (values redacted)' if hits else f'gitleaks: no secrets in {len(paths)} output paths')
    else:
        hits = []
        for pth in paths:
            for dp, _, fs in os.walk(pth):
                for fn in fs:
                    fp = os.path.join(dp, fn)
                    try:
                        txt = open(fp, encoding='utf-8', errors='ignore').read()
                    except OSError:
                        continue
                    if any(rx.search(txt) for rx in SECRET_PATTERNS):
                        hits.append(short(fp, root))
        rep.add('CHK-NO-SECRETS-IN-OUTPUTS', 'FAIL' if hits else 'PASS',
                (f'possible secrets in: {", ".join(hits[:10])}' if hits else f'no secret patterns in {len(paths)} output paths') + ' (pattern fallback: gitleaks not installed)')

    # CHK-OWNER-REF (DOC-ENG-007, GOV-SSOT-002; D-47): a sidecar's owner_ref names an entry that exists
    refs = [(p, r) for items in recs.values() for p, r in items if r.get('owner_ref')]
    if not refs:
        rep.add('CHK-OWNER-REF', 'N/A', 'no sidecar records with owner_ref')
    else:
        errs = []
        for p, r in refs:
            path, _, entry = str(r['owner_ref']).partition('#')
            fp = os.path.join(root, path)
            if not os.path.isfile(fp):
                errs.append(f'{rid(r)}: owner register {path} not found')
                continue
            if entry:
                with open(fp, encoding='utf-8', errors='replace') as f:
                    if entry not in f.read():
                        errs.append(f'{rid(r)}: entry {entry} not found in {path}')
        rep.add('CHK-OWNER-REF', 'FAIL' if errs else 'PASS', '; '.join(errs[:20]) or f'{len(refs)} sidecar records point to existing owner entries')

    # CHK-VERIFIER-INDEPENDENT (GOV-AUTH-011, AI-VERIFY-001)
    items = [(p, r) for p, r in recs['task'] if r.get('type') != 'AUDIT' and
             (r.get('work_status') in REVIEWED or (r.get('work_status') == 'BLOCKED' and (r.get('reviewer') or r.get('reviewers'))))]
    if not items:
        rep.add('CHK-VERIFIER-INDEPENDENT', 'N/A', 'no reviewed or verified tasks')
    else:
        errs, mism = [], []
        for p, r in items:
            # D-49 A4: compare identity lists; a comma-separated legacy field counts as a list
            def idents(lst, single):
                vals = list(r.get(lst) or []) + [x.strip() for x in str(r.get(single) or '').split(',') if x.strip()]
                return {v for v in vals if v}
            authors, reviewers = idents('authors', 'author'), idents('reviewers', 'reviewer')
            author = next(iter(authors), None)
            for lst, single in (('authors', 'author'), ('reviewers', 'reviewer')):  # D-61 B3
                sv = {x.strip() for x in str(r.get(single) or '').split(',') if x.strip()}
                if r.get(lst) and sv and not sv <= set(r.get(lst)):
                    mism.append(f'{rid(r)}: {single} {", ".join(sorted(sv - set(r.get(lst))))} is not in {lst}')
            if not authors or not reviewers:
                errs.append(f'{rid(r)}: author and reviewer must both be recorded')
            elif authors & reviewers:
                errs.append(f'{rid(r)}: reviewer is an author ({", ".join(sorted(authors & reviewers))})')
            for e in r.get('evidence') or []:
                if e.get('kind') == 'human_attestation' and e.get('attested_by') in authors:
                    errs.append(f'{rid(r)}: attested by its author')
        rep.add('CHK-VERIFIER-INDEPENDENT', 'FAIL' if errs else 'WARN' if mism else 'PASS',
                ('; '.join(errs[:20]) if errs else f'{len(items)} tasks reviewed by someone other than the author')
                + (f'; singular and list fields disagree: {"; ".join(mism[:10])}' if mism else '')
                + ' (identity comparison only; session identity is not recorded in the schema)')

    asvs_checks(rep, root, recs)
    id_unique_check(rep, root, recs)
    top10_cwe_check(rep, recs)
    waiver_due_check(rep, recs, today)
    compliance_checks(rep, recs, today)
    legal_register_check(rep, root, legal_register or os.path.join(reg_rel, 'legal-obligations.md'), today)
    try:
        conventions_check(rep, root, conventions_record, approvals)
    except Exception as e:  # a report-only check never takes the other results away; the type only, not the content
        rep.add('CHK-CONVENTIONS-RECORD', 'FAIL', f'the check stopped with an unexpected {type(e).__name__}')
    return rep


SKIP_DIRS = {'.git', 'node_modules', 'vendor', '.venv', 'venv', 'dist', 'build', '__pycache__'}
MIGRATION_PREFIX = re.compile(r'^(\d{3,})[_-]')
ADR_NUMBER = re.compile(r'^ADR-?(\d+)\b.*\.md$', re.I)
UP_DOWN = re.compile(r'\.(up|down)(\.[^.]+)$', re.I)  # 000001_init.up.sql and .down.sql are one migration


def id_unique_check(rep, root, recs):
    """CHK-ID-UNIQUE (GOV-TRC-007, D-71), report-only: duplicate record IDs within a register, duplicate
    version prefixes among migration files in one folder, duplicate ADR numbers in one folder. One tree only:
    comparing with other open pull requests stays a merge-procedure step."""
    dups, n = [], 0
    for stem, items in recs.items():
        seen = {}
        for path, r in items:
            if rid(r) == '?':
                continue
            n += 1
            seen.setdefault(rid(r), []).append(short(path, root))
        dups += [f'{stem} {i} in {", ".join(ps)}' for i, ps in sorted(seen.items()) if len(ps) > 1]
    for d, subdirs, files in os.walk(root):
        subdirs[:] = [x for x in subdirs if x not in SKIP_DIRS]
        rx = MIGRATION_PREFIX if os.path.basename(d).lower() == 'migrations' else ADR_NUMBER
        seen = {}
        for f in files:
            m = rx.match(f)
            if m:
                n += 1
                key = m.group(1) if rx is MIGRATION_PREFIX else int(m.group(1))
                entry = UP_DOWN.sub(r'\2', f) if rx is MIGRATION_PREFIX else f
                if entry not in seen.get(key, []):
                    seen.setdefault(key, []).append(entry)
        dups += [f'{short(d, root)}: {k} in {", ".join(sorted(fs))}' for k, fs in sorted(seen.items()) if len(fs) > 1]
    if not n:
        rep.add('CHK-ID-UNIQUE', 'N/A', 'no register records, migration files or ADR files found')
    else:
        rep.add('CHK-ID-UNIQUE', 'FAIL' if dups else 'PASS',
                (f'{len(dups)} duplicate IDs: ' + '; '.join(dups[:10])) if dups
                else f'{n} IDs unique within their register or folder (this tree only, GOV-TRC-007)')


def waiver_due_check(rep, recs, today):
    """CHK-WAIVER-DUE (GOV-EXC-003, GOV-EXC-004), report-only: waivers past their expiry or review date. WARN, not
    FAIL: check_project.py already fails an expired waiver that a suppression or licence still relies on."""
    due = []
    for _, r in recs['waiver']:
        for field, label in (('expires_at', 'expired'), ('review_at', 'review was due')):
            when = str(r.get(field, '9999'))[:10]
            if when < today:
                due.append(f'{rid(r)} {label} {when}')
                break  # an expired waiver needs no separate review line
    n = len(recs['waiver'])
    if not n:
        rep.add('CHK-WAIVER-DUE', 'N/A', 'no waiver records')
    else:
        rep.add('CHK-WAIVER-DUE', 'WARN' if due else 'PASS',
                f'{len(due)} of {n} waivers need action: ' + '; '.join(due) if due else f'{n} waivers within their review and expiry dates')


def compliance_checks(rep, recs, today, catalog=None):
    """CHK-COMP-COVERAGE (GOV-COMP-001) and CHK-COMP-EDITION (GOV-COMP-005), report-only: K086 records against K110."""
    records = [r for _, r in recs['compliance-entry']]
    entry_of = lambda r: str(r.get('entry'))  # a malformed value is reported as unknown, never a crash
    if not records:
        for cid in ('CHK-COMP-COVERAGE', 'CHK-COMP-EDITION'):
            rep.add(cid, 'N/A', 'no compliance records (K086)')
        return
    if catalog is None:
        with open(os.path.join(KB, '08-references', 'external-standards-map.md'), encoding='utf-8') as f:
            catalog = compliance_catalog(f.read())
    want = {c['ID']: c for c in catalog if c['Use'] in ('CHECK', 'SELECT')}
    if not want:  # an unreadable catalog must not look like full coverage
        for cid in ('CHK-COMP-COVERAGE', 'CHK-COMP-EDITION'):
            rep.add(cid, 'FAIL', 'the K110 compliance catalog could not be read')
        return
    seen = [entry_of(r) for r in records]
    gaps = [f'{i} has no record' for i in want if i not in seen] + [f'{i} has {seen.count(i)} records' for i in want if seen.count(i) > 1]
    wrong = []
    for r in records:
        c = want.get(entry_of(r))
        if c and c['Use'] == 'CHECK' and r.get('decision') == 'NOT_REQUESTED':
            wrong.append(f'{rid(r)}: NOT_REQUESTED is only for SELECT entries')
        if r.get('id') != 'CMP-' + entry_of(r):
            wrong.append(f'{rid(r)}: the ID does not match entry {entry_of(r)}')
    gaps = wrong + gaps
    rep.add('CHK-COMP-COVERAGE', 'FAIL' if wrong else 'WARN' if gaps else 'PASS',
            f'{sum(seen.count(i) == 1 for i in want)} of {len(want)} catalog entries have one decision' + ('; ' + '; '.join(gaps[:10]) if gaps else ''))
    errs, stale = [], []
    now = datetime.date.fromisoformat(today)
    for r in records:
        c = want.get(entry_of(r))
        if not c:
            errs.append(f"{rid(r)}: {entry_of(r)} is not a CHECK or SELECT entry of K110")
            continue
        if r.get('edition') != c['Edition']:
            errs.append(f"{rid(r)}: edition {r.get('edition')!r}, K110 has {c['Edition']!r}")
        if r.get('edition_status') != c['Status']:
            errs.append(f"{rid(r)}: status {r.get('edition_status')}, K110 has {c['Status']}")
        if c['Status'] == 'confirmed' and r.get('verified_on') != c['Verified on']:
            # an older date is a record written before K110 was re-checked; anything else is wrong
            older = str(r.get('verified_on', '9999')) < c['Verified on']
            (stale if older else errs).append(f"{rid(r)}: verified_on {r.get('verified_on')}, K110 has {c['Verified on']}")
        if r.get('decision') == 'APPLIES' and re.fullmatch(r'\d{4}-\d\d-\d\d', c['Verified on']):
            age = (now - datetime.date.fromisoformat(c['Verified on'])).days
            if age > 366:
                stale.append(f"{entry_of(r)} last checked {c['Verified on']}")
    rep.add('CHK-COMP-EDITION', 'FAIL' if errs else 'WARN' if stale else 'PASS',
            '; '.join((errs + ['stale: ' + x for x in stale])[:10]) or f'{len(records)} records match the K110 catalog')


LEGAL_COLUMNS = {'id', 'source', 'status', 'decided by', 'decided on', 'next review'}  # the ones the check reads
LEGAL_LAYOUT = LEGAL_COLUMNS | {'obligation', 'requirement', 'control', 'evidence'}
LEGAL_STATUSES = {'PROPOSED', 'APPLIES', 'DOES_NOT_APPLY'}
PLACEHOLDERS = {'n/a', 'na', 'tbd', 'tbc', 'todo', 'to be decided', 'not decided', 'pending', 'unknown', 'none', 'name', 'role', 'name or role', 'date', 'source', 'yyyy-mm-dd', '&nbsp;'}
FENCE = re.compile(r' {0,3}(`{3,}(?=[^`]*$)|~{3,})')  # as Markdown reads it: a deeper indent or inline code opens no fence


def filled(cell):
    """The cell's text, or '' when it is empty, only punctuation or a placeholder."""
    v = (cell or '').strip(' \t*`_')
    low = (v[1:-1] if v[:1] + v[-1:] in ('<>', '[]') else v).strip().rstrip('.').lower()  # '[name]', but not '[Law 1]' or '<https://...>'
    return '' if low in PLACEHOLDERS or not re.search(r'[^\W_]', v) else v


def is_date(v):
    try:
        return bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}', v)) and bool(datetime.date.fromisoformat(v))
    except ValueError:
        return False


def visible_lines(text):
    """([(line number, text outside code fences and HTML comments)], whether a fence or comment is never closed)."""
    out, fence, comment = [], '', False
    for n, line in enumerate(text.splitlines(), 1):
        m = None if comment else FENCE.match(line)
        if fence:
            if m and m[1].startswith(fence) and not line[m.end():].strip():
                fence = ''
            continue
        if m:
            fence = m[1]
            continue
        keep, pos = '', 0
        while pos < len(line):
            end = line.find('-->' if comment else '<!--', pos)
            if not comment:
                keep += line[pos:] if end < 0 else line[pos:end]
            if end < 0:
                break
            pos, comment = end + (3 if comment else 4), not comment
        out.append((n, keep.strip(' \t>')))
    return out, bool(fence or comment)


def confirmation(line):
    """{by, on, rev} of a "No obligation applies" line, or None. Found by its labels, in order."""
    line = line.lstrip('*_-+ ')
    if not re.match(r'no obligation applies(?:[*_]*\s*(?:[.:]|$)|.*confirmed by:)', line, re.I):
        return None
    found, rest = {}, line
    for key, label in (('rev', 'Next review:'), ('on', 'Date:'), ('by', 'Confirmed by:')):  # from the end of the line
        parts = re.split(re.escape(label), rest, maxsplit=1, flags=re.I)
        rest, value = parts[0], parts[1].strip() if len(parts) == 2 else ''
        found[key] = value.rstrip('. ') if key == 'by' else (value.split() or [''])[0].rstrip('.*_,;')
    return found


def legal_entries(text):
    """(entries as dicts, confirmation lines, numbers of the lines that look like entries but were not read).

    A table's header holds until the next header, so a blank line, a comment or a subheading inside the table does
    not drop the rows after it."""
    lines, unclosed = visible_lines(text)
    rows, confirmed, unread, header, legal = [], [], [], [], set()
    cells_of = lambda s: [c.strip() for c in re.split(r'(?<!\\)\|', s.removeprefix('|').removesuffix('|'))]
    rule = lambda s: '|' in s and all(re.fullmatch(r':?-+:?', c) for c in cells_of(s))
    for i, (n, line) in enumerate(lines):
        c = confirmation(line)
        if c:
            confirmed.append(c)
        elif re.search(r'<t[dr][\s>]', line, re.I):  # an HTML table
            unread.append(n)
        elif '|' in line and not rule(line):
            cells = cells_of(line)
            decided = any(x.strip('*` ').upper().replace(' ', '_') in LEGAL_STATUSES for x in cells)
            used = [x for x in cells if x.strip()]
            piped = line[0] == '|'  # without it, only a line with every cell is a row, not prose that holds a pipe
            if i + 1 < len(lines) and rule(lines[i + 1][1]):
                header = [h.strip('*`_ ').lower() for h in cells]
                legal = LEGAL_LAYOUT & set(header)
                if any(header.count(h) > 1 for h in legal):  # a column given twice: its cells cannot be told apart
                    header, legal = [], set()
                if decided and len(used) > 3:  # an entry used as a header
                    unread.append(n)
            elif not used or (len(used) == 1 and used[0].startswith('**')):  # an empty row or a group title
                continue
            elif LEGAL_COLUMNS <= set(header) and (len(cells) == len(header) or (piped and len(cells) < len(header))):
                rows.append(dict(zip(header, cells)))
            elif decided or (piped and (len(legal) > 2 or {'obligation', 'status'} <= legal
                                        or (len(cells) != len(header) and len(cells) >= len(LEGAL_COLUMNS)))):
                unread.append(n)
    if unclosed:
        unread.append(len(text.splitlines()))
    return rows, confirmed, unread


def has_facts(text):
    """Whether a "Facts" section exists and has content, in itself or under its subheadings."""
    level = 0  # heading level of the Facts section while inside it
    for _, line in visible_lines(text)[0]:
        if line.startswith('#'):
            depth = len(line) - len(line.lstrip('#'))
            if re.match(r'#+\s*[\d.]*\s*\**facts\b', line, re.I):
                level = depth
            elif depth <= level:
                level = 0
        elif level and filled(line.partition(': ')[2] or line):
            return True
    return False


def legal_register_check(rep, root, rel, today):
    """CHK-LEGAL-REGISTER (LEGAL-OBL-001, D-118), report-only: the obligations register exists, says who decided
    each entry and when, and has no overdue review. It reports the parts it recognises as entries but cannot read.
    It cannot see a missing obligation or a wrong decision."""
    cid, path = 'CHK-LEGAL-REGISTER', os.path.join(root, rel)
    if not os.path.isfile(path):
        return rep.add(cid, 'WARN', f'no obligations register at {rel}; LEGAL-OBL-001 asks for one (--legal-register names another path)')
    text = read_text(path)
    if text is None:
        return rep.add(cid, 'WARN', f'{rel}: could not be read (no permission, not text, or too large); review it by hand')
    rows, confirmed, unread = legal_entries(text)
    if not rows and not confirmed:
        return rep.add(cid, 'WARN', f'{rel}: no obligations table with entries and no "No obligation applies" line (K056 layout); review it by hand')
    errs, warns, proposed = [], [], 0

    def decided(name, by, on, review):
        if not filled(by) or re.match(r'(?:pending|not yet)\b', filled(by), re.I):
            errs.append(f'{name}: nobody named as deciding it')
        if not is_date(filled(on)):
            errs.append(f'{name}: no valid decision date')
        elif filled(on) > today:
            errs.append(f'{name}: decision date {filled(on)} is in the future')
        if not is_date(filled(review)):
            warns.append(f'{name}: no valid next review date')
        elif filled(review) < today:
            warns.append(f'{name}: review was due {filled(review)}')

    for n, r in enumerate(rows, 1):
        name = re.sub(r'[^\w./ -]', '?', filled(r.get('id')))[:40] or f'entry {n}'
        status = r.get('status', '').strip('*` ')
        if status not in LEGAL_STATUSES:
            errs.append(f'{name}: status is not one of {", ".join(sorted(LEGAL_STATUSES))}')
        elif status == 'PROPOSED':
            proposed += 1
        else:
            decided(name, r.get('decided by'), r.get('decided on'), r.get('next review'))
            if status == 'APPLIES' and not filled(r.get('source')):
                errs.append(f'{name}: no legal source')
            if status == 'APPLIES':
                warns += [f'{name}: no {part} recorded' for part in ('control', 'evidence') if not filled(r.get(part))]
    for c in confirmed:
        decided('confirmation that no obligation applies', c['by'], c['on'], c['rev'])
    if confirmed and any(r.get('status', '').strip('*` ') != 'DOES_NOT_APPLY' for r in rows):
        warns.append('the "No obligation applies" line stands beside entries that apply or are undecided; review by hand')
    if not has_facts(text):
        warns.append('no "Facts" section with content')
    if unread:
        warns.insert(0, f'{len(unread)} part(s) not in the K056 layout could not be read, from line {unread[0]}; review by hand')
    found = errs + warns
    more = f'; and {len(found) - 20} more' if len(found) > 20 else ''
    note = f'; {proposed} still PROPOSED' if proposed else ''
    rep.add(cid, 'FAIL' if errs else 'WARN' if warns else 'PASS', f'{rel}: ' + (
        '; '.join(found[:20]) + more if found
        else 'every decided entry says who and when, and no review is overdue; this says nothing about legal compliance') + note)


TOP10_CWE_DATA = os.path.join(KB, '08-references', 'top10-2025-cwe.json')


def top10_cwe_check(rep, recs):
    """CHK-FINDING-TOP10-CWE (SEC-BASE-006, D-84), report-only: a finding that lists a CWE mapped in the
    Top 10:2025 data (K110) also lists that CWE's category. CWEs not in the data map to no category."""
    cmap = load_json(TOP10_CWE_DATA)['cwe_to_category']
    errs, n = [], 0
    for path, r in recs['finding']:
        sec = r.get('security') or {}
        cats = set(sec.get('owasp_top10_2025') or [])
        for c in sec.get('cwe') or []:
            if c in cmap:
                n += 1
                if cmap[c] not in cats:
                    errs.append(f'{rid(r)}: {c} maps to {cmap[c]}, which is not in owasp_top10_2025')
    if not n:
        rep.add('CHK-FINDING-TOP10-CWE', 'N/A', 'no finding lists a CWE mapped in the Top 10:2025 data')
    else:
        rep.add('CHK-FINDING-TOP10-CWE', 'FAIL' if errs else 'PASS',
                '; '.join(errs[:20]) or f'{n} mapped CWEs on findings agree with their Top 10:2025 category')


ASVS_DATA = os.path.join(KB, '08-references', 'asvs-5.0.0-requirements.json')
ASVS_ID = re.compile(r'^v5\.0\.0-([1-9]|1[0-7])\.[0-9]+\.[0-9]+$')


DEFAULT_TM = 'docs/security/threat-model.md'


def threat_model_paths(root):
    """The default threat model first, then any docs/**/threat-model*.md at a project-declared location (D-71)."""
    found = sorted(os.path.relpath(p, root).replace(os.sep, '/')
                   for p in glob.glob(os.path.join(root, 'docs', '**', 'threat-model*.md'), recursive=True)
                   if not re.search(r'template|example|sample', os.path.basename(p), re.I))
    return ([DEFAULT_TM] if DEFAULT_TM in found else []) + [f for f in found if f != DEFAULT_TM]


def threat_model_level(root, rel=DEFAULT_TM):
    """(path, level, missing parts, excluded chapters) from the threat model's scope (SEC-TM-009), or None."""
    p = os.path.join(root, rel)
    if not os.path.exists(p):
        return None
    t = open(p, encoding='utf-8', errors='replace').read()
    m = re.search(r'ASVS\s*5\.0\.0\s+level(?:\s*\([^)\n]{0,40}\))?\W{0,10}(L[123])\b', t, re.I)  # D-71: '(SEC-TM-009)' allowed
    level = m.group(1).upper() if m else None
    missing = [name for name, rx in (('reason', r'\breason\b'), ('approver', r'\b(approved by|chosen by|approver)\b'),
                                      ('date', r'\b\d{4}-\d{2}-\d{2}\b')) if not re.search(rx, t, re.I)]
    excluded = set()
    for line in t.splitlines():
        if re.search(r'not appl|exclud|out of scope', line, re.I):
            excluded |= {f'V{n}' for n in re.findall(r'\bV(\d{1,2})\b', line)}
    return rel, level, missing, excluded


def asvs_checks(rep, root, recs):
    """CHK-ASVS-LEVEL-RECORDED, CHK-SECREQ-ASVS-REF, CHK-SECREQ-COVERAGE (D-60), report-only."""
    data = {r['id']: r for r in load_json(ASVS_DATA)['requirements']}
    tms = [t for t in (threat_model_level(root, rel) for rel in threat_model_paths(root)) if t]
    level, excluded = None, set()
    if not tms:
        rep.add('CHK-ASVS-LEVEL-RECORDED', 'N/A', f'no threat model at {DEFAULT_TM} or docs/**/threat-model*.md')
    else:
        rank, results = {'PASS': 0, 'WARN': 1, 'FAIL': 2}, []
        for rel, lvl, missing, excl in tms:
            if not lvl:
                results.append(('FAIL', f'{rel}: no "ASVS 5.0.0 level: L1/L2/L3" in the threat model (SEC-TM-009)'))
            elif missing:
                results.append(('WARN', f'{rel}: level {lvl}, but no {", ".join(missing)} recorded'))
            else:
                results.append(('PASS', f'{rel}: ASVS 5.0.0 level {lvl} with reason, approver and date'
                                 + (f'; excluded {", ".join(sorted(excl, key=lambda c: int(c[1:])))}' if excl else '')))
            if lvl and not level:  # the default threat model's level, else the first one recorded, scopes coverage
                level, excluded = lvl, excl
        rep.add('CHK-ASVS-LEVEL-RECORDED', max((st for st, _ in results), key=rank.get), '; '.join(m for _, m in results))
    lv = int(level[1]) if level else None
    errs, warns, above, n = [], [], [], 0
    for path, r in recs['requirement']:
        for i in r.get('asvs_5_0') or []:
            n += 1
            if i not in data:
                errs.append(f'{rid(r)}: {i} is not an ASVS 5.0.0 requirement')
            elif lv and data[i]['level'] > lv:
                above.append(f'{rid(r)}: {i} (L{data[i]["level"]})')
    for path, r in recs['finding']:
        for i in (r.get('security') or {}).get('asvs_5_0') or []:
            n += 1
            if not ASVS_ID.match(str(i)):
                warns.append(f'{rid(r)}: {i} is not in the v5.0.0-<c>.<s>.<r> form')
            elif i not in data:
                errs.append(f'{rid(r)}: {i} is not an ASVS 5.0.0 requirement')
    if not n:
        rep.add('CHK-SECREQ-ASVS-REF', 'N/A', 'no ASVS IDs in requirement or finding records')
    else:
        msg = f'{n} ASVS IDs checked against the ASVS 5.0.0 data file (K110)'
        if errs:
            msg += f'; {len(errs)} unknown: ' + '; '.join(errs[:10])
        if warns:
            msg += f'; {len(warns)} not in the official form: ' + '; '.join(warns[:10])
        if above:
            msg += f'; INFO: {len(above)} above the recorded level: ' + '; '.join(above[:5])
        rep.add('CHK-SECREQ-ASVS-REF', 'FAIL' if errs else 'WARN' if warns else 'PASS', msg)
    rows = [row for _, r in recs['control-assessment'] for row in r.get('rows') or [] if row.get('rule_id') == 'SEC-TM-011']
    if not lv:
        rep.add('CHK-SECREQ-COVERAGE', 'N/A', 'no ASVS level recorded, so no coverage scope')
    elif not rows:
        rep.add('CHK-SECREQ-COVERAGE', 'WARN', f'level {level} recorded but no coverage list (K095 rows with rule_id SEC-TM-011, SEC-TM-011)')
    else:
        want = {i for i, d in data.items() if d['level'] <= lv and d['chapter'] not in excluded}
        have = {str(row.get('control', '')).split()[0] for row in rows if row.get('control')}
        gap = sorted(want - have, key=lambda i: [int(x) for x in i[7:].split('.')])
        rep.add('CHK-SECREQ-COVERAGE', 'WARN' if gap else 'PASS',
                f'{len(want) - len(gap)} of {len(want)} ASVS 5.0.0 requirements at or below {level} in scope have a disposition'
                + (f'; missing: {", ".join(gap[:10])}' + (f' … {len(gap) - 10} more' if len(gap) > 10 else '') if gap else ''))


UI_FILE = re.compile(r'\.(tsx|jsx|vue|svelte|css|scss|less|html|blade\.php|twig)$', re.I)
CAPTURE = re.compile(r'(?<![\w./-])[\w./-]{1,300}\.(?:html|png|jpe?g|webp|svg)\b', re.I)
EVIDENCE = re.compile(r'\.(?:html|png|jpe?g|webp|svg|md|txt|ya?ml|json)$', re.I)  # captures and accessibility snapshots
K079_CRITERIA = ('Task clarity', 'Visual hierarchy', 'Layout and grouping', 'Typography and readability', 'Spacing', 'Colour and token use',
                 'Information density', 'Component consistency', 'Navigation and orientation', 'Interaction and feedback', 'States', 'Responsive', 'Accessibility')
DATE = re.compile(r'\b20\d\d-\d\d-\d\d\b')


def library_ids():
    """Entry IDs of the UI pattern library (K112)."""
    try:
        with open(os.path.join(KB, '08-references', 'ui-pattern-library.md'), encoding='utf-8') as f:
            return set(re.findall(r'^### ([a-z-]+/[a-z0-9-]+)$', f.read(), re.M))
    except OSError:
        return set()


def interface_specs(root):
    """{relative path: text} of every docs/**/interface-spec*.md, wherever docs/ sits in the project."""
    out = {}
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith('.') and x not in ('node_modules', 'vendor', 'dist', 'build')]
        rel = os.path.relpath(d, root).replace(os.sep, '/')
        if 'docs' not in rel.split('/'):
            continue
        for fn in files:
            if fn.startswith('interface-spec') and fn.endswith('.md'):
                try:
                    with open(os.path.join(d, fn), encoding='utf-8', errors='replace') as f:
                        out[f'{rel}/{fn}'] = f.read()
                except OSError:
                    continue  # reported as a specification that is not there
    return out


MAX_PATH = 4096


def inside(root, *parts):
    """True for an existing file that stays in the project after links and `..` are resolved. A name that no file can have is
    no file; resolving a very long one would take minutes."""
    if sum(len(x) for x in parts) > MAX_PATH:
        return False
    try:
        p = os.path.realpath(os.path.join(root, *parts))
        return p.startswith(os.path.realpath(root) + os.sep) and os.path.isfile(p)
    except ValueError:  # a null byte, or a character that no file name can hold
        return False


def spec_problems(root, path, text, known):
    """Language-neutral signs that a specification rests on research and was drawn (UX-UI-015). Presence only."""
    refs = {i for i in known if re.search(r'(?<![\w/-])' + re.escape(i) + r'(?![\w-])', text)}
    for line in text.splitlines():
        if DATE.search(line):  # UX-UI-012: a reference carries the date it was accessed
            refs |= {u.rstrip('.,;') for u in re.findall(r'https?://[^\s)|>`"]+', line) if not re.search(r'//(localhost|127\.)', u)}
    out = []
    if len(refs) < 2:
        out.append(f'{path}: {len(refs)} references (a K112 entry ID, or a URL with its access date on the same line)')
    if not any(inside(root, b, c) for c in set(CAPTURE.findall(text)) for b in (os.path.dirname(path), '')):
        out.append(f'{path}: links no mock-up or capture that exists')
    return out


def is_score(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v in (1, 2, 3, 4, 5)


CONVENTION_TOPICS = ('folders', 'naming', 'modules', 'components', 'layers', 'imports', 'errors', 'logging', 'configuration', 'types',
                     'tests', 'documentation', 'dependencies')
TIME_ZONE = re.compile(r'[A-Za-z][A-Za-z0-9_+-]*(?:/[A-Za-z0-9_+-]+)*')
LANGUAGE = re.compile(r'[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*')


def one_of_each_key(pairs):
    """json keeps the last of two equal keys; here a repeated topic is an error."""
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError('a key is given twice')
    return out


def is_text(v):
    return isinstance(v, str) and bool(v.strip())


def text_list(v, empty_ok=False):
    return isinstance(v, list) and (empty_ok or bool(v)) and all(is_text(x) for x in v)


def convention_problems(rec):
    """What breaks conventions.schema.json (K116), named by place and never by content. The self-test runs the schema's samples
    through this too, so the two agree on those. Beyond them this is stricter: it refuses `1.0` as a version and a code that ends
    with a line break, which some schema programs accept."""
    if not isinstance(rec, dict):
        return ['the record is not an object']
    out = []

    def fields(where, item, required, optional=()):
        out.extend(f'{where}: no {k}' for k in required if k not in item)
        if set(item) - set(required) - set(optional):
            out.append(f'{where}: a field that the format does not have')

    def reason(where, item):
        if not is_text(item['not_applicable']):
            out.append(f'{where}: NOT_APPLICABLE without a reason')

    def paths(where, item):
        if 'paths' in item and not text_list(item['paths']):
            out.append(f'{where}: paths is not a list of patterns')

    fields('record', rec, ('version', 'approval_id', 'topics', 'locale'))
    if 'version' in rec and (type(rec['version']) is not int or rec['version'] < 1):
        out.append('version is not a whole number from 1')
    if 'approval_id' in rec and not is_text(rec['approval_id']):
        out.append('approval_id is empty')
    topics = rec.get('topics', {})
    if not isinstance(topics, dict):
        out.append('topics is not an object')
        topics = dict.fromkeys(CONVENTION_TOPICS, {'not_applicable': 'reported above'})
    if set(topics) - set(CONVENTION_TOPICS):
        out.append('topics: a topic that K031 does not have')
    for t in CONVENTION_TOPICS:
        if t not in topics:
            out.append(f'topic {t} is missing')
            continue
        entry = topics[t]
        if isinstance(entry, dict):
            fields(t, entry, ('not_applicable',))
            if 'not_applicable' in entry:
                reason(t, entry)
            continue
        if not isinstance(entry, list) or not entry:
            out.append(f'{t}: neither a list of conventions nor NOT_APPLICABLE with a reason')
            continue
        for n, item in enumerate(entry, 1):
            where = f'{t}, item {n}'
            if not isinstance(item, dict):
                out.append(f'{where}: not an object')
                continue
            paths(where, item)
            if 'not_applicable' in item:
                fields(where, item, ('paths', 'not_applicable'))
                reason(where, item)
                continue
            fields(where, item, ('paths', 'source', 'check'), ('convention', 'link', 'evidence'))
            if ('convention' in item) == ('link' in item):
                out.append(f'{where}: needs exactly one of convention and link')
            out.extend(f'{where}: {k} is empty' for k in ('convention', 'link', 'evidence', 'check') if k in item and not is_text(item[k]))
            if 'source' in item and item['source'] not in ('code', 'profile', 'owner'):
                out.append(f'{where}: source is not code, profile or owner')
            if item.get('source') == 'code' and 'evidence' not in item:
                out.append(f'{where}: source is the code, without evidence')
    locale = rec.get('locale', [{'paths': ['x'], 'not_applicable': 'reported above'}])
    if not isinstance(locale, list) or not locale:
        out.append('locale is not a list with an entry')
        locale = []
    for n, item in enumerate(locale, 1):
        where = f'locale, item {n}'
        if not isinstance(item, dict):
            out.append(f'{where}: not an object')
            continue
        paths(where, item)
        if 'not_applicable' in item:
            fields(where, item, ('paths', 'not_applicable'))
            reason(where, item)
            continue
        fields(where, item, ('paths', 'default_language', 'languages', 'display_time_zone', 'currencies'))
        for k, rx, empty_ok in (('languages', LANGUAGE, False), ('currencies', re.compile('[A-Z]{3}'), True)):
            if k in item and not (text_list(item[k], empty_ok) and all(rx.fullmatch(x) for x in item[k])):
                out.append(f'{where}: {k} is not a list of codes')
        for k, rx in (('default_language', LANGUAGE), ('display_time_zone', TIME_ZONE)):
            if k in item and not (isinstance(item[k], str) and rx.fullmatch(item[k])):
                out.append(f'{where}: {k} is not a valid name')
    return out


def command_names(line, just):
    """The targets that one line of a Makefile defines, or the recipe or alias of a justfile. A line that sets a variable defines none."""
    if just:
        alias = re.match(r'alias\s+([\w-]+)\s*:=', line)
        if alias:
            return {alias[1]}
        recipe = re.match(r'@?([A-Za-z_][\w-]*)(?=[\s:])', line)
        return {recipe[1]} if recipe and ':' in line and not re.match(r'(?:set|export)?\s*[\w-]+\s*:=', line) else set()
    left, colon, right = line.partition(':')
    if not colon or line[:1] in ('\t', ' ', '#', '.') or '=' in left or re.match(r':{0,2}=', right):
        return set()
    return {x for x in left.split() if re.fullmatch(r'[\w./-]+', x)}


def project_commands(root):
    """Names of the commands that the project's manifests define, and how many manifests were read. Nothing is run."""
    names, read = set(), 0
    for p in tracked_files(root)[0]:
        base = os.path.basename(p)
        if base not in ('package.json', 'composer.json', 'Makefile', 'makefile', 'GNUmakefile', 'justfile'):
            continue
        text = read_text(p) if inside(root, os.path.relpath(p, root)) else None
        if text is None:
            continue
        if base.endswith('.json'):
            try:
                scripts = json.loads(text).get('scripts')
            except (ValueError, AttributeError, RecursionError):
                continue
            names |= set(scripts) if isinstance(scripts, dict) else set()
        else:
            for line in text.splitlines():
                names |= command_names(line, base == 'justfile')
        read += 1
    return names, read


def conventions_check(rep, root, rel, approvals):
    """CHK-CONVENTIONS-RECORD (CQ-CONV-001, UX-I18N-001; D-127), report-only: the record has every topic in the format, its links
    lead to files of the project, and its commands are defined. It runs no command and cannot tell whether the code follows the record."""
    cid = 'CHK-CONVENTIONS-RECORD'
    if not os.path.lexists(os.path.join(root, rel)):
        return rep.add(cid, 'WARN', f'no conventions record at {rel}; CQ-CONV-001 asks for one in a repository that holds an application '
                                    '(--conventions-record names another path)')
    text = read_text(os.path.join(root, rel)) if inside(root, rel) else None
    try:
        rec = json.loads(text, object_pairs_hook=one_of_each_key) if text is not None else None
    except (json.JSONDecodeError, RecursionError):
        text = None
    except ValueError:
        return rep.add(cid, 'FAIL', f'{rel}: a key is given twice, or a number is too long')
    if text is None:
        return rep.add(cid, 'WARN', f'{rel}: could not be read (not a file of the project, not valid JSON, or too large); '
                                    'CQ-CONV-001 asks for a record')
    errs, warns = convention_problems(rec), []
    rec = rec if isinstance(rec, dict) else {}
    topics = rec.get('topics') if isinstance(rec.get('topics'), dict) else {}
    items = [(f'{t}, item {n}', i) for t in CONVENTION_TOPICS if isinstance(topics.get(t), list)
             for n, i in enumerate(topics[t], 1) if isinstance(i, dict) and 'not_applicable' not in i]
    for where, i in items:
        if is_text(i.get('link')) and not inside(root, i['link'].split('#')[0]):
            errs.append(f'{where}: the linked document is not a file of the project')
    zones = zoneinfo.available_timezones()
    for n, i in enumerate(rec['locale'] if isinstance(rec.get('locale'), list) else [], 1):
        zone = i.get('display_time_zone') if isinstance(i, dict) else None
        if zones and is_text(zone) and TIME_ZONE.fullmatch(zone) and zone != 'user' and zone not in zones:
            errs.append(f'locale, item {n}: the time zone is not in the IANA list')
    if not zones:
        warns.append('time zone names not looked up: this machine has no list of them')
    wanted = [(where, i['check']) for where, i in items if is_text(i.get('check')) and i['check'] != 'review']
    if wanted:
        names, read = project_commands(root)
        if read:
            errs += [f'{where}: check names a command that no manifest of the project defines' for where, c in wanted if c not in names]
        else:
            warns.append(f'{len(wanted)} command(s) not looked up: no package.json, composer.json, Makefile or justfile could be read')
    if is_text(rec.get('approval_id')) and rec['approval_id'] not in approvals:
        warns.append('its approval is not among the approval records read here; look it up by hand')
    found = errs + warns
    more = f'; and {len(found) - 20} more' if len(found) > 20 else ''
    rep.add(cid, 'FAIL' if errs else 'WARN' if warns else 'PASS', f'{rel}: ' + (
        '; '.join(found[:20]) + more if found else 'the record is complete; this does not show that the code follows it'))


def guarded(rep, cid, check, root, tasks, *rest):
    """A malformed record is this check's finding: name it, and still check the other tasks (CHK-SCHEMA-VALID names the field)."""
    def readable(item):
        try:
            check(Report(), root, [item], *rest)
            return True
        except (TypeError, AttributeError, ValueError, KeyError):
            return False

    try:
        return check(rep, root, tasks, *rest)  # each check adds its one row last, so a failure leaves none
    except (TypeError, AttributeError, ValueError, KeyError):
        bad = [item[1] for item in tasks if not readable(item)]
    check(rep, root, [item for item in tasks if not any(item[1] is r for r in bad)], *rest)
    row = rep.rows[-1]
    rest_message = '' if row['status'] in ('PASS', 'N/A') else '; ' + row['message']
    row.update(status='FAIL', message=f'malformed record, not checked: {", ".join(str(rid(r)) for r in bad)}{rest_message}')


def ui_design_check(rep, root, tasks, approvals):
    """CHK-UI-DESIGN-RECORD (UX-UI-010, UX-UI-015; D-114), report-only."""
    live = [r for _, r in tasks if r.get('work_status') in ACTIVE and r.get('type') != 'AUDIT']
    sub = [r for r in live if r.get('interface_change') == 'SUBSTANTIAL']
    unset = [r for r in live if 'interface_change' not in r and r['work_status'] != 'DONE'  # finished work is not reopened
             and any(UI_FILE.search(str(f)) for f in r.get('affected_files') or [])]
    if not sub and not unset:
        rep.add('CHK-UI-DESIGN-RECORD', 'N/A', 'no active task changes interface files or is marked SUBSTANTIAL')
        return
    errs, warns = [], [f'{rid(r)}: changes interface files but has no interface_change' for r in unset]
    specs, known = (interface_specs(root), library_ids()) if sub else ({}, set())
    for r in sub:
        a = approvals.get(r.get('design_approval_id', ''))
        ids = [str(x) for x in (a or {}).get('scope') or [] if str(x).startswith('DESIGN-')]
        if not ids:
            errs.append(f'{rid(r)}: SUBSTANTIAL without a design approval that lists a DESIGN- entry')
            continue
        mine = {p: t for p, t in specs.items() if any(re.search(re.escape(i) + r'(?![\w-])', t) for i in ids)}
        if not mine:
            errs.append(f'{rid(r)}: no docs/**/interface-spec*.md names {", ".join(ids)}')
        for p, t in sorted(mine.items()):
            warns += [f'{rid(r)}: {m}' for m in spec_problems(root, p, t, known)]
    rep.add('CHK-UI-DESIGN-RECORD', 'FAIL' if errs else 'WARN' if warns else 'PASS',
            '; '.join((errs + warns)[:20]) or f'{len(sub)} tasks of substantial interface work have an approved specification with references and mock-ups')


def ui_round_check(rep, root, tasks):
    """CHK-UI-ROUND (UX-UI-013; D-114), report-only: a verified interface task has a passed round whose scores meet
    their thresholds and cite captures that exist. It cannot judge whether a score is right."""
    done = [r for _, r in tasks if r.get('work_status') in ('VERIFIED', 'DONE') and r.get('interface_change') in ('SMALL', 'SUBSTANTIAL')]
    if not done:
        rep.add('CHK-UI-ROUND', 'N/A', 'no verified task with an interface change')
        return
    errs, warns = [], []
    for r in done:
        u, t = r.get('ui_round'), rid(r)
        if not isinstance(u, dict):
            errs.append(f'{t}: verified without a ui_round')
            continue
        if u.get('outcome') != 'PASSED':
            errs.append(f'{t}: round outcome is {u.get("outcome")}')
        if not u.get('sizes'):
            errs.append(f'{t}: no rendered size')
        crit = u.get('criteria') or []
        rubric = u.get('rubric', 'K079')
        if rubric == 'K079':
            named = [c.get('criterion') for c in crit]
            errs += [f'{t}: {n} is missing from the round' for n in K079_CRITERIA if n not in named]
        elif not inside(root, str(rubric)):
            errs.append(f'{t}: the project criteria {rubric} do not exist in the project')
        if not any(is_score(c.get('result')) for c in crit):
            errs.append(f'{t}: no criterion was scored')
        for c in crit:
            n, v, need = c.get('criterion'), c.get('result'), c.get('threshold')
            floor = (4 if n in K079_CRITERIA[:3] and r['interface_change'] == 'SUBSTANTIAL' else 3) if rubric == 'K079' else 1
            if v == 'NOT_RUN':
                errs.append(f'{t}: {n} is NOT_RUN')
            elif v == 'NOT_APPLICABLE':
                if not str(c.get('justification') or '').strip():
                    errs.append(f'{t}: {n} is NOT_APPLICABLE without a justification')
            elif not is_score(v):
                errs.append(f'{t}: {n} has no valid result')
            else:
                if not is_score(need) or need < floor:
                    errs.append(f'{t}: {n} has threshold {need}, the rubric asks for {floor}')
                elif v < need:
                    errs.append(f'{t}: {n} scored {v}, threshold {need}')
                ev = c.get('evidence') or []
                if not ev or not all(os.path.isfile(os.path.join(root, str(e))) and EVIDENCE.search(str(e))
                                     and not os.path.basename(str(e)).startswith('interface-spec')
                                     and 'registers' not in str(e).split('/') for e in ev):
                    errs.append(f'{t}: {n} cites no capture, or one that does not exist')
                elif not all(inside(root, str(e)) for e in ev):
                    warns.append(f'{t}: {n} cites a capture outside the project')
    rep.add('CHK-UI-ROUND', 'FAIL' if errs else 'WARN' if warns else 'PASS', '; '.join((errs + warns)[:20]) or f'{len(done)} verified interface tasks have a passed round with captures')


RULE_REPORT_SINCE = datetime.datetime(2026, 12, 29, 23, 8, 7, tzinfo=datetime.timezone.utc)  # GOV-DOD-009 merged (D-124)
SUBMITTED = {'IN_REVIEW', 'IMPLEMENTED_UNVERIFIED', 'VERIFIED', 'DONE'}
REPORT_COMMIT = re.compile(r'\bmade\s+at(?:\s+commit)?:?\s+`?([0-9a-f]{7,40})\b', re.I)
RULE_ROW = re.compile(r'^\| ([A-Z][A-Z0-9-]*-\d{3}) \|', re.M)


def rule_report_command():
    if HERE not in sys.path:
        sys.path.insert(0, HERE)  # -I does not add it
    import rule_report
    return rule_report


def git_output(root, *args):
    """What git prints about the repository that holds root, or None when it fails. Under a hook, GIT_DIR and the like name another place."""
    env = {k: v for k, v in os.environ.items() if k not in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_PREFIX')}
    try:
        out = subprocess.run(['git', '--no-optional-locks', '-C', root, *args], capture_output=True, env=env)
    except OSError:
        return None
    return None if out.returncode else out.stdout.decode('utf-8', 'surrogateescape')


def changed_files(root, *commits):
    """Paths that differ, from the top of the repository, or None when git cannot compare. Without renames, the old path of a moved file counts too."""
    out = git_output(root, 'diff', '--name-only', '--no-renames', '--no-relative', '-z', '--end-of-options', *commits)
    return None if out is None else {p for p in out.split('\0') if p}


def started(task):
    """Work has begun: past READY, or blocked with an approval (D-49 A4)."""
    return task.get('work_status') in ACTIVE or (task.get('work_status') == 'BLOCKED' and bool(task.get('approval_id')))


def under_rule_report(task, approvals):
    """GOV-DOD-009 covers tasks approved after it was merged. A date that is missing or unclear counts as later."""
    try:
        text = str(approvals[task.get('approval_id')]['granted_at']).replace('Z', '+00:00')
        granted = datetime.datetime.fromisoformat(text)
    except (KeyError, ValueError):
        return True
    if len(text) == 10:
        granted += datetime.timedelta(days=1)
    if granted.tzinfo is None:
        granted = granted.replace(tzinfo=datetime.timezone.utc)
    return granted > RULE_REPORT_SINCE


def attached_reports(root, task):
    """([(text, rules listed, triggers declared, commits it was made at)] of the reports that count, what is wrong when there is none)."""
    found, wrong = [], 'no report of applicable rules in its evidence'
    for e in task.get('evidence') or []:
        for word in re.split(r'[\s,;`"\'()\[\]<>]+', str(e.get('ref', ''))):
            ref = re.split('[#:]', word)[0].rstrip('.')
            if not ref.endswith('.md') or not inside(root, ref):
                continue
            try:
                with open(os.path.join(root, ref), encoding='utf-8', errors='replace') as f:
                    text = f.read()
            except OSError:
                wrong = 'an attached document cannot be read'
                continue
            if not text.startswith('# Rule report: '):
                continue
            total = re.search(r'^(\d+) of \d+ mandatory rules apply\.$', text, re.M)
            listed = set(RULE_ROW.findall(text.partition('\n## Every rule that applies\n')[2]))
            names = re.search(r'^\*\*Declared:\*\* (.*)\.$', text, re.M)
            if '**INCOMPLETE' in text:
                wrong = 'the attached report is marked INCOMPLETE'
            elif not re.search(r'^Compared with commit `', text, re.M):
                wrong = 'the attached report covers the whole project, not the change (--base)'
            elif not total or not names or int(total[1]) != len(listed):
                wrong = 'the attached report was cut or changed'
            else:
                found.append((text, listed, re.findall(r'`([^`]+)`', names[1]),
                              REPORT_COMMIT.findall(f"{e.get('ref', '')} {e.get('description', '')}")))
    return found, wrong


def report_gaps(root, report, files):
    """{file: why the report is not current for it}. GOV-DOD-009: it is made on the last commit that changes the application."""
    text, _, _, commits = report
    since = [changed_files(root, c, 'HEAD') for c in commits]
    if not since:
        return dict.fromkeys(files, 'its evidence does not say on which commit the report was made ("made at <commit>"), needed for')
    if None in since:
        return dict.fromkeys(files, 'its evidence names a commit of the report that this repository does not have, needed for')
    table = text.partition('\n## Changed files and what each one raised\n')[2].partition('\n## ')[0]
    gaps = {f: 'the attached report does not show' for f in files if f'\n| {rule_report_command().show(f)} |' not in table}
    gaps.update(dict.fromkeys(set.union(*since) & set(files), 'the attached report was made before the last change of'))
    return gaps


def rules_of_change(root, base, declared, document):
    """(rules that apply to the change, why they could not be read). Documents and records raise no rule here, because
    GOV-DOD-009 asks for the report on the last commit that changes the application, and they often come later."""
    rr = rule_report_command()
    try:
        patterns, triggers, rules = rr.load_policy()
        unknown = sorted(set(declared) - set(triggers))
        if unknown:
            return None, 'unknown trigger in the attached report: ' + ', '.join(unknown)
        project = rr.with_time_limit(rr.TIME_LIMIT, lambda: rr.Project(root, base))
        raised = rr.with_time_limit(rr.TIME_LIMIT, lambda: rr.detect(project, patterns, declared))[0]
    except rr.CannotFinish as e:
        return None, str(e)
    except Exception as e:  # never a clean result after an unexpected error; the type only, not file contents
        return None, f'unexpected {type(e).__name__}'
    if project.problems:
        return None, '; '.join(sorted(set(project.problems))[:3])
    on = {t for t, places in raised.items() if not places or any(not document(p) for p, _ in places)} | set(declared)
    return {r['rule_id'] for r in rules if rr.rule_triggers(r) & on}, ''


def plain(items, k=15):
    """Names for a message, without control characters."""
    items = [''.join(c if c.isprintable() else '?' for c in str(x)) for x in sorted(items)]
    return ', '.join(items[:k]) + (f' and {len(items) - k} more' if len(items) > k else '')


def rule_report_check(rep, root, tasks, approvals, waivers, reg_rel, base, today):
    """CHK-REPORT-ATTACHED (GOV-DOD-009): an application change has a report that was made for it and lists every rule that
    applies. Whether the answers to the open points are right stays with the reviewer. With a base, a finished task whose
    record is not in the change gives a warning, because its record must not stop other work. Report-only, unless the caller
    asks for this check by name with --strict."""
    cid = 'CHK-REPORT-ATTACHED'

    def document(path):
        return path.lower().endswith('.md') or is_record(path, reg_rel)

    def covers(task, path):
        return any(path == a or fnmatch.fnmatch(path, a) or path.startswith(a.rstrip('/') + '/')
                   for a in (x.removeprefix('./') for x in task.get('affected_files') or []))

    errs, warns, changed, here = [], [], [], []
    unchanged = unchanged_files(root, base) if base else None  # None: nothing to compare, so every task is judged
    if base:
        paths = changed_files(root, f'{base}...HEAD')  # three dots: only what this branch changed since it parted from the base
        if paths is None:
            rep.add(cid, 'FAIL', f'not checked: git cannot compare with {plain([base])}')
            return
        changed = sorted(p for p in paths if not document(p))
        here = [r for p, r in tasks if r.get('type') != 'AUDIT' and started(r) and os.path.relpath(p, root) in paths and any(covers(r, c) for c in changed)]
        orphans = [c for c in changed if not any(covers(r, c) for r in here)]
        if orphans:
            errs.append(f'no started task in this change covers {plain(orphans)}')
        # every other changed file needs a task under the rule, or the message says that nothing was checked for it
        older = [r for r in here if not under_rule_report(r, approvals)]
        unchecked = [c for c in changed if c not in orphans and not any(covers(r, c) for r in here if not any(r is x for x in older))]
        if unchecked:
            by = {rid(r) for r in older if any(covers(r, c) for c in unchecked)}
            warns.append(f'no report was checked for {plain(unchecked)}: covered only by {plain(by)}, approved before the rule')

    made, other, exempt, listed, declared, settled, gaps = [], [], [], set(), [], set(), []
    for p, r in tasks:
        files = r.get('affected_files') or []
        in_change = any(r is x for x in here)
        found = warns if is_unchanged(p, unchanged) else errs
        documents = files and all(document(f) for f in files)
        if r.get('type') == 'AUDIT' or not (in_change or (r.get('work_status') in SUBMITTED and not documents)) or not under_rule_report(r, approvals):
            continue
        name = plain([rid(r)])
        mine = [c for c in changed if covers(r, c)] if in_change else []
        u13 = next((d for d in r.get('dod') or [] if re.match(r'U13\b', str(d.get('item', '')))), {})
        if u13.get('status') == 'NOT_APPLICABLE':
            if str(u13.get('justification') or '').strip():
                exempt.append(name)
                settled.update(mine)
            else:
                found.append(f'{name}: U13 is NOT_APPLICABLE without a reason')
            continue
        if u13.get('status') == 'WAIVED':
            w = waivers.get(u13.get('waiver_id')) or {}
            if 'GOV-DOD-009' in (w.get('rule_ids') or []) and str(w.get('expires_at', ''))[:10] >= today:
                exempt.append(name)
                settled.update(mine)
            else:
                found.append(f'{name}: U13 is WAIVED without a valid waiver for GOV-DOD-009')
            continue
        reports, wrong = attached_reports(root, r)
        current = []
        for report in reports:
            missing = report_gaps(root, report, mine)
            gaps += [(c, name, why) for c, why in missing.items()]
            if set(mine) - set(missing):
                current.append(report)
                settled |= set(mine) - set(missing)
        for _, rules, triggers, _ in current:
            listed |= rules
            declared += triggers
        if not reports:
            found.append(f'{name}: {wrong}')
        else:
            (made if current else other).append(name)
        if r.get('work_status') in ('VERIFIED', 'DONE') and u13.get('status') != 'MET':
            found.append(f'{name}: verified, but U13 (open points answered) is not MET')

    # one current report is enough for a file; the reasons are given only for a file that has none
    reasons = {}
    for c, name, why in gaps:
        if c not in settled:
            reasons.setdefault((name, why), set()).add(c)
    errs += [f'{name}: {why} {plain(files)}' for (name, why), files in reasons.items()]
    if made:
        now, why = rules_of_change(root, base, declared, document)
        if now is None:
            errs.append(f'not checked against the final change: {plain([why])}')
        elif now - listed:
            errs.append(f'{plain(made)}: the attached report does not list {plain(now - listed)}, which apply to the final change')
    if errs or warns:
        lines = errs + warns
        rep.add(cid, 'FAIL' if errs else 'WARN', '; '.join(lines[:20]) + (f'; and {len(lines) - 20} more' if len(lines) > 20 else ''))
    elif not (made or other or exempt):
        rep.add(cid, 'N/A', 'no committed application change or submitted task that needs a report')
    else:
        rep.add(cid, 'PASS', (f'report made for this change: {plain(made)}. It lists every rule that applies. ' if made else '')
                + (f'Report attached, but not current, or not compared with a change: {plain(other)}. ' if other else '')
                + (f'No report needed, by its own record: {plain(exempt)}; the reviewer confirms the reason. ' if exempt else '')
                + 'This does not judge the answers to the open points.')


def stops(rep, asked=None):
    """What --strict refuses: a failure of the one check that was asked for by name, or else of any blocking check."""
    return rep.failed({asked} if asked else BLOCKING)


def annotation(row, strict=False):
    """A GitHub annotation, an error when the result stops the job. Record text cannot start a workflow command, because line breaks are escaped."""
    text = f"{row['status']}: {row['message']}".replace('%', '%25').replace('\r', '%0D').replace('\n', '%0A')
    level = 'notice' if row['status'] in ('PASS', 'N/A') else 'error' if strict and row['status'] == 'FAIL' else 'warning'
    return f"::{level} title={row['check']}::{text}"


def ui_self_test(base, today):
    """Plant each violation on its own and require its own message, so that no branch passes unseen."""
    problems = []
    with tempfile.TemporaryDirectory() as td:
        proj = os.path.join(td, 'ui')
        shutil.copytree(os.path.join(base, 'good'), proj)
        design, regs = os.path.join(proj, 'docs', 'design'), os.path.join(proj, 'docs', 'registers')
        os.makedirs(os.path.join(design, 'mockups'))
        open(os.path.join(td, 'out.png'), 'w').close()
        for f in ('mockups/a.html', 'cap.png'):
            open(os.path.join(design, f), 'w').close()
        with open(os.path.join(regs, 'approvals', 'APR-UI-1.json'), 'w') as f:
            json.dump({'id': 'APR-UI-1', 'approver': 'owner', 'scope': ['DESIGN-UI-1'], 'granted_at': '2026-11-10', 'expires_at': '2026-12-31'}, f)
        tf = os.path.join(regs, 'tasks', 'TASK-001.json')
        task = load_json(tf)
        full = [{'criterion': n, 'result': 4, 'threshold': 4 if i < 3 else 3, 'evidence': ['docs/design/cap.png']} for i, n in enumerate(K079_CRITERIA)]
        good_spec = 'DESIGN-UI-1\n`data-tables/filter-chips`\nhttps://example.com/x seen 2026-11-01\n[a](mockups/a.html)\n'

        def case(name, want, text, cid, spec=good_spec, round_=None, **over):
            with open(os.path.join(design, 'interface-spec.md'), 'w') as f:
                f.write(spec)
            rec = {**task, 'interface_change': 'SUBSTANTIAL', 'design_approval_id': 'APR-UI-1',
                   'ui_round': {'outcome': 'PASSED', 'sizes': ['1440x900'], 'criteria': full, **(round_ or {})}, **over}
            with open(tf, 'w') as f:
                json.dump({k: v for k, v in rec.items() if v is not None}, f)
            row = [r for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows if r['check'] == cid]
            if len(row) != 1 or row[0]['status'] != want or text not in row[0]['message']:
                problems.append(f'ui {name}: expected {cid} {want} with "{text}", got {row}')

        rec_, rnd = 'CHK-UI-DESIGN-RECORD', 'CHK-UI-ROUND'
        case('good record', 'PASS', '1 tasks', rec_)
        case('good round', 'PASS', '1 verified', rnd)
        case('no design approval', 'FAIL', 'without a design approval', rec_, design_approval_id=None)
        case('approval without DESIGN-', 'FAIL', 'without a design approval', rec_, design_approval_id='APR-001')
        case('spec names another set', 'FAIL', 'names DESIGN-UI-1', rec_, spec=good_spec.replace('DESIGN-UI-1', 'DESIGN-UI-10'))
        case('one reference', 'WARN', '1 references', rec_, spec=good_spec.replace('`data-tables/filter-chips`', ''))
        case('undated URL', 'WARN', '1 references', rec_, spec=good_spec.replace(' seen 2026-11-01', ''))
        case('missing mock-up', 'WARN', 'links no mock-up', rec_, spec=good_spec.replace('a.html', 'b.html'))
        case('unmarked interface file', 'WARN', 'no interface_change', rec_, interface_change=None, affected_files=['src/a.tsx'], work_status='IN_REVIEW')
        case('finished before the field', 'N/A', 'no active task', rec_, interface_change=None, affected_files=['src/a.tsx'], work_status='DONE')
        case('verified without the field', 'WARN', 'no interface_change', rec_, interface_change=None, affected_files=['src/a.tsx'], work_status='VERIFIED')
        case('mock-up outside', 'WARN', 'links no mock-up', rec_, spec=good_spec.replace('mockups/a.html', '../../../out.png'))
        case('no interface work', 'N/A', 'no active task', rec_, interface_change=None)
        case('small change', 'PASS', '1 verified', rnd, interface_change='SMALL')
        case('text only', 'N/A', 'no verified task', rnd, interface_change='NONE', ui_round=None)
        case('no round', 'FAIL', 'without a ui_round', rnd, ui_round=None)
        case('blocked round', 'FAIL', 'outcome is BLOCKED', rnd, round_={'outcome': 'BLOCKED'})
        case('no size', 'FAIL', 'no rendered size', rnd, round_={'sizes': []})
        case('nothing scored', 'FAIL', 'no criterion was scored', rnd, round_={'criteria': []})
        for label, change, text in (('below threshold', {'result': 2}, 'scored 2, threshold 3'), ('not run', {'result': 'NOT_RUN'}, 'is NOT_RUN'),
                                    ('unjustified', {'result': 'NOT_APPLICABLE'}, 'without a justification'), ('no evidence', {'evidence': []}, 'cites no capture'),
                                    ('missing capture', {'evidence': ['docs/design/none.png']}, 'cites no capture'),
                                    ('record as capture', {'evidence': ['docs/registers/tasks/TASK-001.json']}, 'cites no capture'),
                                    ('specification as capture', {'evidence': ['docs/design/interface-spec.md']}, 'cites no capture'),
                                    ('float below threshold', {'result': 2.0}, 'scored 2.0, threshold 3'), ('unknown result', {'result': 'fine'}, 'no valid result'),
                                    ('lowered threshold', {'result': 2, 'threshold': 2}, 'the rubric asks for 3'), ('text threshold', {'threshold': '3'}, 'the rubric asks for 3')):
            case(label, 'FAIL', text, rnd, round_={'criteria': full[:-1] + [{**full[-1], **change}]})
        case('criterion left out', 'FAIL', 'States is missing', rnd, round_={'criteria': [c for c in full if c['criterion'] != 'States']})
        low = [{**full[1], 'result': 3, 'threshold': 3} if c is full[1] else c for c in full]
        case('three on a new screen', 'FAIL', 'the rubric asks for 4', rnd, round_={'criteria': low})
        case('three on a small change', 'PASS', '1 verified', rnd, interface_change='SMALL', round_={'criteria': low})
        case('own criteria', 'PASS', '1 verified', rnd, round_={'rubric': 'docs/design/interface-spec.md', 'criteria': full[:1]})
        case('own criteria missing', 'FAIL', 'do not exist', rnd, round_={'rubric': 'docs/none.md', 'criteria': full[:1]})
        case('malformed criteria', 'FAIL', 'malformed record, not checked: TASK-001', rnd, round_={'criteria': ['Spacing']})
        case('malformed files', 'FAIL', 'malformed record, not checked: TASK-001', rec_, interface_change=None, affected_files=3, work_status='IN_REVIEW')
        case('capture outside', 'WARN', 'outside the project', rnd, round_={'criteria': full[:-1] + [{**full[-1], 'evidence': ['../out.png']}]})
        case('own criteria outside', 'FAIL', 'do not exist', rnd, round_={'rubric': '../out.png', 'criteria': full[:1]})
        os.symlink('nowhere', os.path.join(design, 'interface-spec-old.md'))
        case('unreadable specification beside a good one', 'PASS', '1 tasks', rec_)
    return problems


def legal_self_test(base, today):
    """D-118: the good fixture passes, and each situation in the CHK-LEGAL-REGISTER table gives its result."""
    head = ('| ID | Obligation | Source | Requirement | Status | Decided by | Decided on | Control | Evidence | Next review |\n'
            '|---|---|---|---|---|---|---|---|---|---|\n')
    row = '| OBL-001 | Consent | {src} | Ask first | {st} | {by} | {on} | {ctl} | {ev} | {rev} |\n'
    ok = {'src': 'Law 1, art. 2', 'st': 'APPLIES', 'by': 'owner', 'on': '2026-11-01', 'rev': '2027-05-01', 'ctl': 'form', 'ev': 't.txt'}
    bad = '| OBL-002 | Tax |  | File it | APPLIES |  |  | c | e |  |\n'
    entry = lambda **kw: head + row.format(**{**ok, **kw})
    line = 'No obligation applies. Confirmed by: {}. Date: {}. Next review: {}.\n'
    cases = [
        ('applies', entry(), 'PASS', 'nothing about legal compliance'),
        ('review due today', entry(rev=today), 'PASS', ''),
        ('does not apply, no source', entry(st='DOES_NOT_APPLY', src='—'), 'PASS', ''),
        ('proposed only', entry(st='PROPOSED', by='', on='', rev='', src=''), 'PASS', '1 still PROPOSED'),
        ('escaped pipe in a cell', entry(src='Law 1 \\| art. 2'), 'PASS', ''),
        ('facts only', line.format('J. Doe, owner', '2026-11-01', '2027-05-01'), 'PASS', ''),
        ('no deciding person', entry(by=''), 'FAIL', 'OBL-001'),
        ('dash as deciding person', entry(st='DOES_NOT_APPLY', by='—'), 'FAIL', 'OBL-001'),
        ('no decision date', entry(on=''), 'FAIL', 'OBL-001'),
        ('impossible decision date', entry(on='2026-02-30'), 'FAIL', 'OBL-001'),
        ('unknown status', entry(st='MAYBE'), 'FAIL', 'OBL-001'),
        ('empty status', entry(st=''), 'FAIL', 'OBL-001'),
        ('applies without source', entry(src=''), 'FAIL', 'OBL-001'),
        ('row cut short', head + '| OBL-001 | Consent | Law 1 | Ask first | APPLIES |\n', 'FAIL', 'OBL-001'),
        ('confirmation without name', line.format('', '2026-11-01', '2027-05-01'), 'FAIL', 'confirmation'),
        ('confirmation left as template', line.format('*name or role*', 'YYYY-MM-DD', 'YYYY-MM-DD'), 'FAIL', 'confirmation'),
        ('confirmation without date', line.format('owner', '', '2027-05-01'), 'FAIL', 'confirmation'),
        ('review overdue', entry(rev='2026-11-16'), 'WARN', '2026-11-16'),
        ('review missing', entry(rev=''), 'WARN', 'no valid next review'),
        ('review not a date', entry(rev='soon'), 'WARN', 'no valid next review'),
        ('not-applicable review overdue', entry(st='DOES_NOT_APPLY', rev='2026-11-16'), 'WARN', '2026-11-16'),
        ('confirmation review overdue', line.format('owner', '2026-11-01', '2026-11-16'), 'WARN', '2026-11-16'),
        ('confirmation review missing', 'No obligation applies. Confirmed by: owner. Date: 2026-11-01.\n', 'WARN', 'confirmation'),
        ('unreadable', '# Legal\n\nWe follow the law.\n', 'WARN', 'by hand'),
        ('table without entries', head, 'WARN', 'by hand'),
        ('table only inside a comment', '<!--\n' + entry() + '-->\n', 'WARN', 'by hand'),
        ('blank line inside the table', entry() + '\n' + bad, 'FAIL', 'OBL-002'),
        ('comment inside the table', entry() + '<!-- consumer law -->\n' + bad, 'FAIL', 'OBL-002'),
        ('text inside the table', entry() + 'Consumer law:\n' + bad, 'FAIL', 'OBL-002'),
        ('row without its first pipe', entry() + bad[2:], 'FAIL', 'OBL-002'),
        ('second table', entry() + '\n### Tax\n\n' + head + bad, 'FAIL', 'OBL-002'),
        ('quoted table', entry() + '\n> ' + (head + bad).replace('\n', '\n> '), 'FAIL', 'OBL-002'),
        ('bold headers and status', entry(st='**APPLIES**', by='').replace('Status', '**Status**'), 'FAIL', 'OBL-001'),
        ('second table, column renamed', entry() + '\n' + head.replace('Source', 'Legal source') + bad, 'WARN', 'from line 15'),
        ('second table, few columns', entry() + '\n| ID | Obligation | Status |\n|---|---|---|\n| OBL-002 | Tax | open |\n', 'WARN', 'by hand'),
        ('table in another language', entry() + '\n| Nr | Estado |\n|---|---|\n| 2 | APPLIES |\n', 'WARN', 'by hand'),
        ('unescaped pipe adds a cell', entry(src='Law 1 | art. 2'), 'WARN', 'by hand'),
        ('HTML table', entry() + '<table><tr><td>OBL-002</td></tr></table>\n', 'WARN', 'by hand'),
        ('comment never closed', entry() + '<!-- draft\n' + bad, 'WARN', 'by hand'),
        ('fence never closed', entry() + '```\n' + bad, 'WARN', 'by hand'),
        ('line beside an entry that applies', entry() + '\n' + line.format('owner', '2026-11-01', '2027-05-01'), 'WARN', 'stands beside'),
        ('line beside entries that do not apply', entry(st='DOES_NOT_APPLY') + '\n' + line.format('owner', '2026-11-01', '2027-05-01'), 'PASS', ''),
        ('bad line beside entries', entry(st='DOES_NOT_APPLY') + '\n' + line.format('', '2026-11-01', '2027-05-01'), 'FAIL', 'confirmation'),
        ('example in a fence', entry() + '```\n' + head + bad + '```\n~~~\n' + bad + '~~~\n', 'PASS', ''),
        ('another table and prose with a pipe', entry() + '\n| Question | Asked |\n|---|---|\n| Which law? | counsel |\n\na | b\n', 'PASS', ''),
        ('prose with a pipe after the table', entry() + '\nSee a | b\n', 'PASS', ''),
        ('sentence after the line', line.format('owner', '2026-11-01', '2027-05-01').strip() + ' See the memo.\n', 'PASS', ''),
        ('bold line', '**No obligation applies.** Confirmed by: owner. Date: 2026-11-01. Next review: 2027-05-01\n', 'PASS', ''),
        ('decision in the future', entry(on='2026-11-18'), 'FAIL', 'in the future'),
        ('compact date', entry(on='20261101'), 'FAIL', 'no valid decision date'),
        ('placeholder TODO', entry(by='TODO'), 'FAIL', 'OBL-001'),
        ('placeholder N/A as source', entry(src='N/A'), 'FAIL', 'OBL-001'),
        ('placeholder in angle brackets', entry(by='<name>'), 'FAIL', 'OBL-001'),
        ('more problems than shown', head + bad * 9, 'FAIL', 'and 16 more'),
        ('control character in an ID', entry(by='').replace('OBL-001', 'OBL\x1b[31m'), 'FAIL', 'OBL??31m'),
        ('binary file', '\0', 'WARN', 'could not be read'),
        ('slow input', 'No obligation applies. Confirmed by: ' + 'Date:' * 40000 + '\n' + '<!--' * 40000, 'FAIL', 'confirmation'),
        ('underscores as deciding person', entry(by='____'), 'FAIL', 'nobody named'),
        ('dashes and underscores as deciding person', entry(by='-_-'), 'FAIL', 'nobody named'),
        ('underscores as source', entry(src='_'), 'FAIL', 'no legal source'),
        ('layout placeholder in underscores', entry(by='_name or role_'), 'FAIL', 'nobody named'),
        ('square brackets', entry(by='[name]'), 'FAIL', 'nobody named'),
        ('to be confirmed', entry(by='TBC'), 'FAIL', 'nobody named'),
        ('link as source', entry(src='[Law 1](https://example.org)'), 'PASS', ''),
        ('underscores in the confirmation', line.format('______', '2026-11-01', '2027-05-01'), 'FAIL', 'nobody named'),
        ('second confirmation line bad', line.format('owner', '2026-11-01', '2027-05-01') + line.format('', '2026-11-01', '2027-05-01'), 'FAIL', 'nobody named'),
        ('sentence that is no confirmation', entry() + '\nNo obligation applies to minors, because the product is for adults.\n', 'PASS', ''),
        ('later table headed Applies', entry() + '\n| Law | Applies |\n|---|---|\n| Law 9 | yes |\n', 'PASS', ''),
        ('navigation line', entry() + '\nHome | Docs | Legal\n', 'PASS', ''),
        ('group row and empty row', head + '| **Privacy** | | | | | | | | | |\n' + entry()[len(head):] + '| | | | | | | | | | |\n', 'PASS', ''),
        ('row with only an ID', entry() + '| OBL-002 | | | | | | | | | |\n', 'FAIL', 'OBL-002'),
        ('row stranded after another table', entry() + '\n| Question | Asked |\n|---|---|\n| Which? | counsel |\n\n' + bad.replace('APPLIES', 'MAYBE'), 'WARN', 'by hand'),
        ('table of obligation and status', entry() + '\n| Obligation | Status |\n|---|---|\n| Tax | open |\n', 'WARN', 'by hand'),
        ('entry used as a header', entry() + '\n' + bad + '|---|---|---|---|---|---|---|---|---|---|\n', 'WARN', 'by hand'),
        ('inline code is no fence', entry() + '```x``` note\n' + bad + '```y``` note\n', 'FAIL', 'OBL-002'),
        ('deep indent is no fence', entry() + '    ```\n' + bad + '    ```\n', 'FAIL', 'OBL-002'),
        ('column given twice', entry().replace('Control', 'Status'), 'WARN', 'by hand'),
        ('long ID', entry(by='').replace('OBL-001', 'X' * 90), 'FAIL', ' ' + 'X' * 40 + ':'),
        ('applies without control', entry(ctl=''), 'WARN', 'no control'),
        ('applies without evidence', entry(ev='TBD'), 'WARN', 'no evidence'),
        ('does not apply, no control or evidence', entry(st='DOES_NOT_APPLY', ctl='', ev=''), 'PASS', ''),
        ('no Facts section', '#' + entry(), 'WARN', 'Facts'),
        ('Facts section without content', '##' + entry(), 'WARN', 'Facts'),
        ('Facts with subheadings', '##\n### Company\n\nCountry X\n\n' + entry(), 'PASS', ''),
        ('Facts left as a form', '##\n- Country: ____\n- Sector: TBD\n\n' + entry(), 'WARN', 'Facts'),
        ('reference link as source', entry(src='[Law 1, art. 9][law]'), 'PASS', ''),
        ('bracketed law as source', entry(src='[Law 1]'), 'PASS', ''),
        ('autolink as evidence', entry(ev='<https://example.org/t>'), 'PASS', ''),
        ('decision still pending', entry(by='pending counsel'), 'FAIL', 'nobody named'),
        ('decision not yet made', entry(by='Not yet decided'), 'FAIL', 'nobody named'),
        ('fence text that does not close it', entry() + '```\n' + bad + '``` text\n' + bad + '```\n', 'PASS', ''),
        ('missing file', None, 'WARN', 'LEGAL-OBL-001'),
    ]
    problems = []
    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, 'own.md')
        for name, text, want, part in cases:
            if text is None:
                os.remove(p)
            else:
                with open(p, 'w', encoding='utf-8') as f:
                    f.write('\0' if text == '\0' else '# Register\n\n' + text[1:] if text.startswith('#|')
                            else '# Register\n\n## Facts\n\n## Obligations\n\n' + text[2:] if text.startswith('##|')
                            else '# Register\n\n## Facts\n\n' + text[3:].replace('| ID |', '## Obligations\n\n| ID |', 1) if text.startswith('##\n')
                            else '# Register\n\n## Facts\n\n| Fact | Value |\n|---|---|\n| Country | X |\n\n' + text)
            rep = Report()
            legal_register_check(rep, td, 'own.md', today)
            r = rep.rows[0]
            if len(rep.rows) != 1 or r['status'] != want or part not in r['message']:
                problems.append(f'legal: {name} should be {want} with "{part}", got {r}')
    good = os.path.join(base, 'good')
    for legal, want in ((None, 'PASS'), ('docs/none.md', 'WARN')):  # through run(), at the default and a given path
        got = [r['status'] for r in run(good, 'docs/registers', ['docs'], None, None, today, legal).rows if r['check'] == 'CHK-LEGAL-REGISTER']
        if got != [want]:
            problems.append(f'legal: run with register {legal} should give {want}, got {got}')
    cli = subprocess.run([sys.executable, '-I', os.path.abspath(__file__), '--root', good, '--outputs', '--legal-register', 'docs/none.md'],
                         capture_output=True, text=True).stdout  # the option reaches the check
    if 'no obligations register at docs/none.md' not in cli:
        problems.append('legal: --legal-register is not passed on')
    if 'CHK-LEGAL-REGISTER' in BLOCKING:
        problems.append('legal: CHK-LEGAL-REGISTER must stay report-only until a pilot')
    return problems


def conventions_self_test(base, today):
    """D-127: the good record passes, each planted problem is reported, and the check agrees with the schema's own samples."""
    cid, good, problems = 'CHK-CONVENTIONS-RECORD', os.path.join(base, 'good'), []
    rel = 'docs/engineering/conventions.json'
    samples = os.path.join(HERE, 'fixtures', 'conventions')
    for fn in sorted(os.listdir(samples)):
        found = convention_problems(load_json(os.path.join(samples, fn)))
        if bool(found) != fn.startswith('invalid'):
            problems.append(f'conventions: sample {fn}: the check and the schema disagree ({"; ".join(found)[:120]})')
    text = read_text(os.path.join(good, rel))

    def change(*path, value=None, drop=False):
        """The good record with one place changed, as text."""
        rec = json.loads(text)
        at = rec
        for k in path[:-1]:
            at = at[k]
        if drop:
            del at[path[-1]]
        else:
            at[path[-1]] = value
        return json.dumps(rec)

    tests = ('topics', 'tests', 0)
    cases = [('good record', text, 'PASS', 'does not show that the code follows it'),
             ('not JSON', '{', 'WARN', 'could not be read'),
             ('a topic given twice', text.replace('"topics": {', '"topics": {"tests": [], ', 1), 'FAIL', 'given twice'),
             ('nested too deep', '[' * 200000, 'WARN', 'could not be read'),
             ('not an object', '[]', 'FAIL', 'not an object'),
             ('no source', change(*tests, 'source', drop=True), 'FAIL', 'tests, item 1: no source'),
             ('neither check nor review', change(*tests, 'check', drop=True), 'FAIL', 'tests, item 1: no check'),
             ('code without evidence', change(*tests, 'evidence', drop=True), 'FAIL', 'without evidence'),
             ('text and link', change(*tests, 'link', value='docs/backlog.md'), 'FAIL', 'exactly one'),
             ('undefined command', change(*tests, 'check', value='no-such-command'), 'FAIL', 'no manifest of the project defines'),
             ('defined command', change(*tests, 'check', value='lint'), 'PASS', ''),
             ('a target of the Makefile', change(*tests, 'check', value='check-tests'), 'PASS', ''),
             ('a variable of the Makefile', change(*tests, 'check', value='FLAGS'), 'FAIL', 'no manifest'),
             ('missing link', change('topics', 'errors', 0, 'link', value='docs/none.md'), 'FAIL', 'errors, item 1: the linked document'),
             ('link outside the project', change('topics', 'errors', 0, 'link', value='../bad/docs/backlog.md'), 'FAIL', 'linked document'),
             ('absolute link', change('topics', 'errors', 0, 'link', value=os.path.abspath(__file__)), 'FAIL', 'linked document'),
             ('link through a symbolic link', change('topics', 'errors', 0, 'link', value='docs/outside.md'), 'FAIL', 'linked document'),
             ('link with a null byte', change('topics', 'errors', 0, 'link', value='docs/\0'), 'FAIL', 'linked document'),
             ('link with a character that no file name can hold', change('topics', 'errors', 0, 'link', value='docs/\ud800'), 'FAIL', 'linked document'),
             ('a very long link', change('topics', 'errors', 0, 'link', value='./' * 3000 + 'docs/backlog.md'), 'FAIL', 'linked document'),
             ('version 0', change('version', value=0), 'FAIL', 'version is not a whole number'),
             ('paths of the locale is text', change('locale', 0, 'paths', value='src'), 'FAIL', 'locale, item 1: paths'),
             ('languages in other valid forms', change('locale', 0, 'languages', value=['en-us', 'ca-valencia', 'zh-Hant-TW']), 'PASS', ''),
             ('a time zone without a slash', change('locale', 0, 'display_time_zone', value='EST5EDT'), 'PASS', ''),
             ('more than 20 problems', change('topics', value=dict.fromkeys('abcdefghijklmnopqrstuvwxyz')).replace('"locale": [', '"locale": [' + '1, ' * 9), 'FAIL', '; and '),
             ('link to a heading', change('topics', 'errors', 0, 'link', value='docs/backlog.md#x'), 'PASS', ''),
             ('unknown time zone', change('locale', 0, 'display_time_zone', value='Europe/Nowhere'), 'FAIL', 'IANA'),
             ('unknown approval', change('approval_id', value='APR-NONE-001'), 'WARN', 'not among the approval records'),
             ('topics is a list', change('topics', value=[]), 'FAIL', 'topics is not an object'),
             ('locale is text', change('locale', value='en'), 'FAIL', 'locale is not a list')]
    cases += [(f'no topic {t}', change('topics', t, drop=True), 'FAIL', f'topic {t} is missing') for t in CONVENTION_TOPICS]

    def result(root, *path):
        rep = Report()
        approvals = {rid(r): r for _, r in load_registers(os.path.join(root, 'docs/registers'))[0]['approval']}
        conventions_check(rep, root, *(path or (rel,)), approvals)
        return rep.rows[-1]

    with tempfile.TemporaryDirectory() as tmp:
        root = os.path.join(tmp, 'p')
        shutil.copytree(good, root)
        os.symlink(os.path.abspath(__file__), os.path.join(root, 'docs/outside.md'))
        for name, content, status, part in cases:
            with open(os.path.join(root, rel), 'w', encoding='utf-8') as f:
                f.write(content)
            row = result(root)
            if row['status'] != status or part not in row['message'] or row['message'].count('; ') > 20:
                problems.append(f"conventions, {name}: {row['status']} {row['message'][:160]}")
        with open(os.path.join(root, rel), 'w', encoding='utf-8') as f:
            f.write(text)
        os.rename(os.path.join(root, rel), os.path.join(root, 'docs/rules.json'))
        shutil.copy(os.path.join(root, 'docs/rules.json'), tmp)
        for name, path, status in (('no record', rel, 'WARN'), ('record kept elsewhere', 'docs/rules.json', 'PASS'),
                                   ('record outside the project', '../rules.json', 'WARN'), ('a folder', 'docs', 'WARN')):
            if (row := result(root, path))['status'] != status:
                problems.append(f"conventions, {name}: {row['status']} {row['message'][:160]}")
        with open(os.path.join(root, rel), 'w', encoding='utf-8') as f:
            f.write(re.sub(r'"check": "[^"]+"', '"check": "verify"', text))
        kept = {fn: read_text(os.path.join(root, fn)) for fn in ('package.json', 'Makefile')}
        # each kind of manifest alone: what defines the command `verify`, and what only looks like it
        for fn, content, status in (
                ('composer.json', '{"scripts": {"verify": "x"}}', 'PASS'), ('composer.json', '{"scripts": ["verify"]}', 'FAIL'), ('package.json', '{', 'WARN'),
                ('package.json', '["verify"]', 'WARN'), ('Makefile', 'lint verify: a\n', 'PASS'), ('Makefile', 'verify:: a\n', 'PASS'), ('Makefile', 'verify: A = 1\n', 'PASS'),
                ('Makefile', 'verify ::= x\n', 'FAIL'), ('Makefile', 'verify := x\n', 'FAIL'), ('Makefile', 'A = verify:\n', 'FAIL'), ('Makefile', '\techo verify:\n', 'FAIL'),
                ('Makefile', '# verify: a\n', 'FAIL'), ('Makefile', 'a' * 1_500_000 + '\nverify:\n', 'PASS'), ('Makefile', 'verify ' * 200_000 + '\n', 'FAIL'),
                ('GNUmakefile', 'verify:\n', 'PASS'), ('makefile', 'verify:\n', 'PASS'), ('justfile', '@verify:\n', 'PASS'), ('justfile', "verify target='all':\n", 'PASS'),
                ('justfile', 'alias verify := lint\n', 'PASS'), ('justfile', 'verify := "a:b"\n', 'FAIL'), ('justfile', 'export verify := "a:b"\n', 'FAIL'), ('justfile', '_a:\n  verify:\n', 'FAIL')):
            for old in ('package.json', 'composer.json', 'Makefile', 'makefile', 'GNUmakefile', 'justfile'):
                if os.path.lexists(os.path.join(root, old)):
                    os.remove(os.path.join(root, old))
            with open(os.path.join(root, fn), 'w', encoding='utf-8') as f:
                f.write(content)
            if (row := result(root))['status'] != status:
                problems.append(f"conventions, {fn} {content[:30]!r}: {row['status']} {row['message'][:160]}")
        os.remove(os.path.join(root, fn))
        os.remove(os.path.join(root, rel))
        for fn, content in kept.items():
            with open(os.path.join(root, fn), 'w', encoding='utf-8') as f:
                f.write(content)
        for fn in ('package.json', 'Makefile'):
            os.rename(os.path.join(root, fn), os.path.join(tmp, fn))
            os.symlink(os.path.join(tmp, fn), os.path.join(root, fn))  # a manifest outside the project is not read
        row = result(root, 'docs/rules.json')
        if row['status'] != 'WARN' or 'not looked up' not in row['message']:
            problems.append(f"conventions, no manifest: {row['status']} {row['message'][:160]}")
    if [r['status'] for r in run(good, 'docs/registers', ['docs'], None, None, today).rows if r['check'] == cid] != ['PASS']:
        problems.append('conventions: the whole run does not report the good record')
    real = globals()['convention_problems']
    try:
        globals()['convention_problems'] = lambda rec: {}['x']
        rows = run(good, 'docs/registers', ['docs'], None, None, today).rows
    finally:
        globals()['convention_problems'] = real
    if len(rows) < 10 or [r['status'] for r in rows if r['check'] == cid] != ['FAIL']:
        problems.append('conventions: an unexpected error takes the other results away')
    if cid in BLOCKING:
        problems.append(f'conventions: {cid} must stay report-only until a pilot')
    return problems


def rule_report_self_test():
    """GOV-DOD-009: each situation in the K100 row of CHK-REPORT-ATTACHED gives its result."""
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    cid, problems = 'CHK-REPORT-ATTACHED', []
    if cid in BLOCKING:
        problems.append('rule report: must stay report-only for projects; this repository asks for it by name in its workflow')
    rr = rule_report_command()
    with tempfile.TemporaryDirectory() as tmp:
        td = os.path.join(os.path.realpath(tmp), 'project')
        reg = os.path.join(td, 'docs', 'registers')
        for d in ('tasks', 'approvals', 'waivers', 'evidence'):
            os.makedirs(os.path.join(reg, d))

        def git(*args):
            return subprocess.run(['git', '-C', td, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', *args],
                                  check=True, capture_output=True, text=True).stdout.strip()

        def write(rel, content):
            os.makedirs(os.path.dirname(os.path.join(td, rel)), exist_ok=True)
            with open(os.path.join(td, rel), 'w', encoding='utf-8') as f:
                f.write(content if isinstance(content, str) else json.dumps(content))

        def commit(files, remove=()):
            for p, c in files.items():
                write(p, c)
            for p in remove:
                os.remove(os.path.join(td, p))
            git('add', '-A')
            git('commit', '-q', '--allow-empty', '-m', 'x')
            return git('rev-parse', 'HEAD')
        git('init', '-q', '-b', 'main')
        if os.path.realpath(git('rev-parse', '--show-toplevel')) != td:
            return problems + ['rule report: git points at another repository; nothing was written']
        approvals = {'APR-NEW': '2027-01-05T10:00:00Z', 'APR-OLD': '2026-12-29T18:08:00-05:00', 'APR-SAME-DAY': '2026-12-29'}
        commit({'app/old.py': 'x = 1\n', **{f'docs/registers/approvals/{i}.json': {'id': i, 'granted_at': t} for i, t in approvals.items()},
                **{f'docs/registers/waivers/{i}.json': {'id': i, 'rule_ids': [r], 'expires_at': t} for i, r, t in (
                    ('WVR-1', 'GOV-DOD-009', '2027-01-06'), ('WVR-LATE', 'GOV-DOD-009', '2027-01-05'), ('WVR-OTHER', 'GOV-DOD-002', '2027-02-01'))}})
        git('switch', '-q', '-c', 'work')
        rep_path, pay = 'docs/registers/evidence/report.md', {'app/pay.py': 'def total_price(a):\n    return a\n'}
        write('app/pay.py', pay['app/pay.py'])
        code, good, _ = rr.report(td, 'main', ['new-behaviour'])
        whole = rr.report(td)[1]
        if code or not good:
            return problems + ['rule report: the command gave no report for the test project']
        with open(os.path.join(tmp, 'outside.md'), 'w', encoding='utf-8') as f:
            f.write(good)
        listed = re.findall(r'^\| ([A-Z][A-Z0-9-]*-\d{3}) \|', good, re.M)
        one, behaviour = listed[-1], re.findall(r'^\| ([A-Z][A-Z0-9-]*-\d{3}) \| new-behaviour \|', good, re.M)[0]

        def without(rule):
            return re.sub(rf'^\| {rule} \|.*\n', '', good, flags=re.M).replace(f'\n{len(listed)} of ', f'\n{len(listed) - 1} of ')

        def case(name, status, *texts, task=None, text=good, change=None, remove=(), base='main', start='main', records=None, after=None, full=False):
            """The change, then its report and records, then later commits. '{sha}' in the evidence is the commit of the change."""
            git('reset', '-q', '--hard', start)
            git('clean', '-q', '-f', '-d')
            sha = commit(pay if change is None else change, remove)
            t = {'id': 'TASK-1', 'type': 'FEATURE', 'work_status': 'VERIFIED', 'approval_id': 'APR-NEW', 'affected_files': ['app/pay.py'],
                 'evidence': [{'kind': 'command_output', 'ref': rep_path + ', made at {sha}'}], 'dod': [{'item': 'U13 Report attached', 'status': 'MET'}], **(task or {})}
            fresh = rr.report(td, base or 'main', ['new-behaviour'])[1] if text == 'fresh' else text
            files = {**({rep_path: fresh} if fresh else {}), **({} if task is False else {'docs/registers/tasks/TASK-1.json': t}), **(records or {})}
            commit({p: json.loads(json.dumps(c).replace('{sha}', sha[:9])) for p, c in files.items()})
            for more in after or []:  # LAST~n in a record is the commit n before the last one
                text = json.dumps(more)
                for n in (1, 2):
                    text = text.replace(f'LAST~{n}', git('rev-parse', '--short=7', f'HEAD~{n - 1}'))
                commit(json.loads(text))
            if full:  # through the command, which also scans for secrets; the other cases call the check, to be quick
                rows = [r for r in run(td, 'docs/registers', ['docs'], base, None, '2027-01-06').rows if r['check'] == cid]
            else:
                recs, rep = load_registers(reg)[0], Report()
                guarded(rep, cid, rule_report_check, td, recs['task'], {rid(r): r for _, r in recs['approval']},
                        {rid(r): r for _, r in recs['waiver']}, 'docs/registers', base, '2027-01-06')
                rows = rep.rows
            got = rows[0] if len(rows) == 1 else {'status': f'{len(rows)} rows', 'message': ''}
            if got['status'] != status or any(x not in got['message'] for x in texts):
                problems.append(f"rule report: {name}: expected {status} {texts}, got {got['status']}: {got['message'][:300]}")
            return got['message']

        def u13(status, **more):
            return {'evidence': [], 'dod': [{'item': 'U13', 'status': status, **more}]}

        def second(**more):
            return {'docs/registers/tasks/TASK-2.json': {'id': 'TASK-2', 'type': 'FEATURE', 'work_status': 'IN_REVIEW', 'approval_id': 'APR-NEW',
                                                        'affected_files': ['app/two.py'], 'evidence': [{'ref': rep_path + ', made at {sha}'}], **more}}

        # nothing to warn about
        case('a correct task', 'PASS', 'TASK-1', 'does not judge', 'made for this change: TASK-1.')
        case('a finished task beside the task of the change', 'PASS', 'made for this change: TASK-1.', 'not current, or not compared with a change: TASK-2',
                    records=second(affected_files=['app/other.py']))
        case('through the command', 'PASS', 'TASK-1', full=True)
        case('through the command, no report', 'FAIL', 'no report', full=True, task={'evidence': []})
        case('a correct task, no base', 'PASS', 'not current, or not compared', base=None)
        case('only documents changed', 'N/A', change={'docs/guide.md': 'x\n', 'docs/OTHER.MD': 'x\n'}, task=False, text=None)
        case('a task that changes only documents', 'N/A', base=None, task={'affected_files': ['docs/a.md', 'docs/registers/x.json'], 'evidence': []})
        case('a task from before the rule, no base', 'N/A', base=None, task={'approval_id': 'APR-OLD', 'evidence': [], 'dod': []})
        case('a task from before the rule beside the task of the change', 'PASS', 'TASK-1', records=second(approval_id='APR-OLD', affected_files=['app/pay.py'], evidence=[]))
        case('screenshots and data after the report', 'PASS', after=[{f'docs/registers/evidence/a.{t}': 'x\n' for t in ('png', 'jsonl', 'yml', 'pdf', 'html', 'har', 'mp4')}])
        proof = ['docs/system-requirements.txt'] + [f'docs/reviews/1/A.{t}' for t in ('png', 'JPG', 'svg', 'mp4', 'webm', 'pdf', 'txt', 'log', 'csv', 'tsv', 'har')]
        case('evidence under docs after the report', 'PASS', after=[{p: 'x\n' for p in proof}])
        case('only evidence under docs', 'N/A', change={p: 'x\n' for p in proof}, task=False, text=None)
        for p in ('docs/app.js', 'docs/index.html', 'docs/site.yml', 'docs/package.json', 'web/docs/a.png', 'docs2/a.txt', 'public/a.png', 'docs/registers2/a.json',
                  'docs/a.css', 'docs/a.xml', 'docs/requirements.txt', 'docs/x/Requirements-dev.txt', 'docs/constraints.txt', 'docs/CMakeLists.txt'):
            case(f'{p} is not evidence', 'FAIL', 'no started task', p, change={p: 'x\n'}, task=False, text=None)
        if not (is_record('own/reg/a.json', 'own/reg/') and is_record('docs/registers/requirements.txt')) or is_record('own/reg/a.json') or is_record('own/reg/a.py', 'own/reg'):
            problems.append('rule report: the register folder that was given is not used')
        case('an audit', 'N/A', base=None, task={'type': 'AUDIT', 'evidence': []})
        case('not started, no base', 'N/A', base=None, task={'work_status': 'READY', 'evidence': [], 'dod': []})
        case('not an application, with a reason', 'PASS', 'by its own record', 'TASK-1', text=None, task=u13('NOT_APPLICABLE', justification='data of a design document'))
        case('a waiver', 'PASS', 'by its own record', text=None, task=u13('WAIVED', waiver_id='WVR-1'))
        case('in review, U13 not filled in yet', 'PASS', task={'work_status': 'IN_REVIEW', 'dod': []})
        for a in ('app/*.py', 'app', 'app/', './app/pay.py'):
            case(f'affected_files {a}', 'PASS', task={'affected_files': [a]})
        case('a path with square brackets', 'PASS', change={'app/[id]/page.tsx': 'return 1\n'}, text='fresh', task={'affected_files': ['app/[id]/page.tsx']})
        for form in ('`%s`, made at `{sha}`', '[report](%s) made at {sha}', 'see (./%s). Made at commit {sha}', '"%s#rules" made at {sha}', 'Made at {sha}: report %s.', '%s made  at commit: {sha}', '%s:1 made at {sha}'):
            case(f'reference {form}', 'PASS', task={'evidence': [{'ref': form % rep_path}]})
        case('the commit in the description', 'PASS', task={'evidence': [{'ref': rep_path, 'description': 'made at {sha}'}]})
        case('documents and records after the report', 'PASS', after=[{'docs/decision-log.md': '# Decision log\n', 'docs/registers/evidence/run.txt': 'x\n'}])
        case('two tasks', 'PASS', 'TASK-1', 'TASK-2', change={**pay, 'app/two.py': 'x = 1\n'}, text='fresh', records=second())
        case('two tasks, one report shorter', 'PASS', change={**pay, 'app/two.py': 'x = 1\n'}, text='fresh',  # stated in K100: the reports are joined
             records={**second(evidence=[{'ref': 'docs/registers/evidence/short.md, made at {sha}'}]),
                      'docs/registers/evidence/short.md': without(one).replace('| `app/pay.py` |', '| `app/two.py` |')})
        case('two tasks that declare different triggers', 'FAIL', 'not checked', 'no-such-trigger', change={**pay, 'app/two.py': 'x = 1\n'}, text=good.replace('`new-behaviour`.', '`no-such-trigger`.', 1),
             records={**second(evidence=[{'ref': 'docs/registers/evidence/other.md, made at {sha}'}]),
                      'docs/registers/evidence/other.md': good.replace('| `app/pay.py` |', '| `app/two.py` |')})
        # a change that no task explains
        case('no task record', 'FAIL', 'no started task', 'app/pay.py', task=False)
        case('an unrelated task record', 'FAIL', 'no started task', 'app/pay.py', task={'affected_files': ['app/other.py', 'app/pa', 'ap']})
        case('a file outside the task', 'FAIL', 'no started task', 'app/new.py', change={**pay, 'app/new.py': 'x = 1\n'})
        case('an audit explains no change', 'FAIL', 'no started task', 'app/pay.py', task={'type': 'AUDIT'})
        case('a program in the register folder', 'FAIL', 'no started task', 'docs/registers/run.py', change={'docs/registers/run.py': 'x = 1\n'}, task=False, text=None)
        case('a removed file', 'FAIL', 'no started task', 'app/old.py', change={}, remove=['app/old.py'])
        case('a moved file', 'FAIL', 'no started task', 'app/old.py', change={'app/pay.py': 'x = 1\n'}, remove=['app/old.py'])
        case('many warnings', 'FAIL', 'and 5 more', base=None, task=False, text=None, records={
            f'docs/registers/tasks/T{i:02}.json': {'id': f'TASK-{i}', 'type': 'FEATURE', 'work_status': 'DONE', 'approval_id': 'APR-NEW', 'dod': [{'item': 'U13', 'status': 'MET'}],
                                                  'affected_files': ['app/z.py']} for i in range(25)})
        case('many files', 'FAIL', 'and 5 more', change={f'app/f{i:02}.py': 'x = 1\n' for i in range(20)}, task=False, text=None)
        git('switch', '-q', '-c', 'other', 'main')  # the base moved on: its own commits are not part of this change
        commit({'app/other.py': 'x = 1\n'})
        git('switch', '-q', 'work')
        case('a base that moved on', 'PASS', 'TASK-1', base='other')
        git('switch', '-q', '-c', 'recorded', 'main')
        commit({'docs/registers/tasks/TASK-0.json': {'id': 'TASK-0', 'type': 'FEATURE', 'work_status': 'READY', 'affected_files': ['app/pay.py']}})
        git('switch', '-q', 'work')
        case('a task record that the change does not touch', 'FAIL', 'no started task', 'app/pay.py', base='recorded', start='recorded', task=False)
        case('an old task beside a change it does not cover', 'FAIL', 'no started task', 'app/pay.py', task={'approval_id': 'APR-OLD', 'affected_files': ['app/z.py']})
        # a task that has not started needs no report and explains no change
        for more in ({'work_status': 'NOT_STARTED'}, {'work_status': 'READY'}, {'work_status': 'NOT_APPLICABLE'}, {'work_status': 'BLOCKED', 'approval_id': None}):
            planned = {'evidence': [], 'dod': [], **more}
            name = more['work_status']
            case(f'a changed file with only a task that is {name}', 'FAIL', 'no started task', 'app/pay.py', task=planned)
            case(f'only the record of a task that is {name}', 'N/A', change={}, text=None, task=planned)
            case(f'a task that is {name} beside the task of the change', 'PASS', 'made for this change: TASK-1.', records=second(**{**planned, 'affected_files': ['app/']}))
        case('a blocked task that had started', 'PASS', 'made for this change: TASK-1.', task={'work_status': 'BLOCKED', 'dod': []})
        case('a blocked task that had started, no report', 'FAIL', 'no report', task={'work_status': 'BLOCKED', 'evidence': []})
        # a finished task stops only the change that holds its record
        git('switch', '-q', '-c', 'finished', 'main')
        bare = {'id': 'TASK-0', 'type': 'FEATURE', 'work_status': 'DONE', 'approval_id': 'APR-NEW', 'affected_files': ['app/z.py'], 'evidence': [], 'dod': []}
        commit({'docs/registers/tasks/TASK-0.json': bare})
        git('switch', '-q', 'work')
        beside = {'base': 'finished', 'start': 'finished'}
        for why, record in (('no report', bare), ('U13', {**bare, **u13('NOT_APPLICABLE')}), ('U13', {**bare, **u13('WAIVED', waiver_id='WVR-9')})):
            case(f'the record of a finished task in the change, {why}', 'FAIL', 'TASK-0', why, change={}, text=None, task=False,
                 records={'docs/registers/tasks/TASK-0.json': {**record, 'title': 'corrected'}}, **beside)
        case('a finished task without a report, not in the change', 'WARN', 'TASK-0: no report', **beside)
        case('the same, and a fault in the change', 'FAIL', 'TASK-1: no report', 'TASK-0: no report', task={'evidence': []}, **beside)
        case('a finished task without a report, only documents changed', 'WARN', 'TASK-0: no report', change={'docs/guide.md': 'x\n'}, text=None, task=False, **beside)
        git('switch', '-q', '-c', 'many-finished', 'main')
        commit({f'docs/registers/tasks/OLD-{i:02}.json': {**bare, 'id': f'OLD-{i:02}'} for i in range(25)})
        git('switch', '-q', 'work')
        case('a fault in the change comes before many old ones', 'FAIL', 'TASK-1: no report', 'and 31 more', task={'evidence': []}, base='many-finished', start='many-finished')
        # the command stops the job only when it is asked for this check by name
        for name, flags, want, level in (('by name', ['--strict', '--annotate', cid], 1, '::error '), ('without --strict', ['--annotate', cid], 0, '::warning ')):
            for status, task in (('FAIL', {'evidence': []}), ('PASS', None)):
                case(f'the state for the command, {status}', status, task=task)
                out = subprocess.run([sys.executable, '-I', os.path.abspath(__file__), '--root', td, '--diff-base', 'main', '--today', '2027-01-06', *flags],
                                     capture_output=True, text=True)
                if out.returncode != (want if status == 'FAIL' else 0) or (status == 'FAIL') != (level in out.stdout) or cid not in out.stdout:
                    problems.append(f'rule report: the command {name}, {status}: exit {out.returncode}: {out.stdout[-300:]}{out.stderr[-300:]}')
        # a report that is missing or does not count
        for s in ('IN_REVIEW', 'IMPLEMENTED_UNVERIFIED', 'VERIFIED', 'DONE'):
            case(f'no report, {s}, no base', 'FAIL', 'TASK-1', 'no report', base=None, task={'work_status': s, 'evidence': []})
        case('no report', 'FAIL', 'TASK-1', 'no report', task={'evidence': []})
        case('no report, still in progress', 'FAIL', 'TASK-1', 'no report', task={'work_status': 'IN_PROGRESS', 'evidence': []})
        case('no report, documents and an application file', 'FAIL', 'no report', base=None, task={'affected_files': ['docs/a.md', 'app/pay.py'], 'evidence': []})
        case('the file does not exist', 'FAIL', 'no report', text=None)
        case('another document', 'FAIL', 'no report', text='# Something else\n')
        case('a report outside the project', 'FAIL', 'no report', task={'evidence': [{'ref': '../outside.md, made at {sha}'}]})
        case('approval on the day of the rule, without a time', 'FAIL', 'no report of applicable', task={'approval_id': 'APR-SAME-DAY', 'evidence': []})
        case('no approval', 'FAIL', 'no report of applicable', task={'approval_id': 'APR-NONE', 'evidence': []})
        case('incomplete', 'FAIL', 'INCOMPLETE', text=good.replace('**Status:', '**INCOMPLETE. Do not rely on this report.**\n\n**Status:', 1))
        case('whole project', 'FAIL', 'whole project', text=whole)
        case('cut', 'FAIL', 'cut', text=good[:len(good) * 3 // 4])
        case('a rule removed by hand', 'FAIL', 'cut', text=re.sub(rf'^\| {one} \|.*\n', '', good, flags=re.M))
        case('one of two tasks has no report', 'FAIL', 'TASK-2: no report', change={**pay, 'app/two.py': 'x = 1\n'}, text='fresh', records=second(evidence=[]))
        # a report of another change, or from before the last edit
        git('switch', '-q', '-c', 'merged', 'main')
        old = commit({**pay, rep_path: good, 'docs/registers/tasks/TASK-0.json': {
            'id': 'TASK-0', 'type': 'FEATURE', 'work_status': 'VERIFIED', 'approval_id': 'APR-NEW', 'affected_files': ['app/pay.py'],
            'evidence': [{'ref': rep_path + ', made at ' + git('rev-parse', 'main')}], 'dod': [{'item': 'U13', 'status': 'MET'}]}})
        git('switch', '-q', 'work')
        later = [{'app/pay.py': 'def total_price(b):\n    return b\n'}]

        def report_of_later(base):
            """The report of the change in `later`, made on top of `base`."""
            git('reset', '-q', '--hard', base)
            commit(later[0])
            return rr.report(td, base, ['new-behaviour'])[1]
        again = {'change': later[0], 'base': 'merged', 'start': 'merged', 'text': None}
        case('the report of an earlier task', 'FAIL', 'TASK-1', 'made before', 'app/pay.py', task={'evidence': [{'ref': f'{rep_path}, made at {old}'}]}, **again)
        done = {'id': 'TASK-0', 'type': 'FEATURE', 'work_status': 'VERIFIED', 'approval_id': 'APR-NEW', 'affected_files': ['app/pay.py'], 'title': 'corrected',
                'evidence': [{'ref': f'{rep_path}, made at {old}'}], 'dod': [{'item': 'U13', 'status': 'MET'}]}
        case('a corrected record of a finished task', 'FAIL', 'TASK-0', 'made before', task=False, records={'docs/registers/tasks/TASK-0.json': done}, **again)
        case('a corrected record of a finished task beside the task of the change', 'PASS', 'made for this change: TASK-1.', 'not current, or not compared with a change: TASK-0',
             records={'docs/registers/tasks/TASK-0.json': done, 'docs/registers/evidence/new.md': report_of_later('merged')},
             task={'evidence': [{'ref': 'docs/registers/evidence/new.md, made at {sha}'}]}, **again)
        for exemption in (u13('NOT_APPLICABLE', justification='data of a design document'), u13('WAIVED', waiver_id='WVR-1')):
            case('a corrected record of a finished task beside an exempt task', 'PASS', 'by its own record: TASK-1', 'not current, or not compared with a change: TASK-0',
                 records={'docs/registers/tasks/TASK-0.json': done}, task=exemption, **again)
        first = {'id': 'TASK-1', 'type': 'FEATURE', 'work_status': 'IN_REVIEW', 'approval_id': 'APR-NEW', 'affected_files': ['app/pay.py'], 'evidence': [{'ref': rep_path + ', made at LAST~2'}]}
        case('two tasks share a file, the second report is current', 'PASS', 'made for this change: TASK-2.', 'not current, or not compared with a change: TASK-1', after=later + [{
            'docs/registers/tasks/TASK-1.json': first, 'docs/registers/evidence/new.md': report_of_later('main'),
            'docs/registers/tasks/TASK-2.json': {**first, 'id': 'TASK-2', 'evidence': [{'ref': 'docs/registers/evidence/new.md, made at LAST~1'}]}}])
        # a task speaks only for the files it covers, and only when it is part of the change
        both, edit = {**pay, 'app/two.py': 'x = 1\n'}, {'app/two.py': 'x = 2\n'}
        if 'TASK-1' in case('an old report is the fault of its own task', 'FAIL', 'TASK-2: the attached report was made before', change=both, text='fresh', records=second(), after=[edit]):
            problems.append('rule report: a task is blamed for a file it does not cover')
        for exemption in (u13('NOT_APPLICABLE', justification='data of a design document'), u13('WAIVED', waiver_id='WVR-1')):
            case('an exempt task beside an old report for another file', 'FAIL', 'TASK-2: the attached report was made before the last change of app/two.py',
                 change=both, text='fresh', task=exemption, records=second(), after=[edit])
            case('a finished task, a task with a report and an exempt task', 'PASS', change={**later[0], 'app/two.py': 'x = 1\n'}, text='fresh', base='merged', start='merged',
                 records={'docs/registers/tasks/TASK-0.json': done, **second(**exemption)})
        case('a finished task and two tasks with a report', 'PASS', change={**later[0], 'app/two.py': 'x = 1\n'}, text='fresh', base='merged', start='merged',
             records={'docs/registers/tasks/TASK-0.json': done, **second()})
        case('a current report of a task that does not cover the file', 'FAIL', 'TASK-2: the attached report was made before the last change of app/two.py', change=both, text='fresh',
             after=[edit, {'docs/registers/tasks/TASK-1.json': {**first, 'evidence': [{'ref': rep_path + ', made at LAST~1'}]},
                           **second(evidence=[{'ref': rep_path + ', made at LAST~2'}])}])
        git('switch', '-q', '-c', 'exempt', 'main')
        commit({'docs/registers/tasks/TASK-0.json': {**done, **u13('NOT_APPLICABLE', justification='data of a design document')}})
        git('switch', '-q', 'work')
        case('an exempt task that the change does not touch', 'FAIL', 'TASK-1: the attached report was made before', base='exempt', start='exempt', after=later)
        case('an old report that lists more than the current one', 'FAIL', 'does not list ' + one, text=without(one), records={'docs/registers/evidence/old.md': good},
             task={'evidence': [{'ref': 'docs/registers/evidence/old.md, made at main'}, {'ref': rep_path + ', made at {sha}'}]}, start='main')
        case('two tasks share a file, both reports are old', 'FAIL', 'TASK-1: the attached report was made before', 'TASK-2: the attached report was made before', after=later + [{
            'docs/registers/tasks/TASK-1.json': first, 'docs/registers/tasks/TASK-2.json': {**first, 'id': 'TASK-2'}}])
        case('a report without rules', 'FAIL', 'does not list', text=re.sub(r'^\| [A-Z][A-Z0-9-]*-\d{3} \|.*\n', '', good, flags=re.M).replace(f'\n{len(listed)} of ', '\n0 of '))
        case('an edit after the report', 'FAIL', 'made before', 'app/pay.py', after=[{'app/pay.py': 'def total_price(b):\n    return b\n'}])
        case('a file added after the report', 'FAIL', 'app/odd.zzz', task={'affected_files': ['app/']}, after=[{'app/odd.zzz': 'x\n'}])
        case('a file that the report does not show', 'FAIL', 'does not show', 'app/new.py', change={**pay, 'app/new.py': 'x = 1\n'}, task={'affected_files': ['app/']})
        case('no commit', 'FAIL', 'made at', task={'evidence': [{'ref': rep_path}]})
        for form in (' {sha}', ', reviewed at {sha}', ', looked at {sha}'):
            case(f'a commit without its meaning:{form}', 'FAIL', 'made at', task={'evidence': [{'ref': rep_path + form}]})
        case('an old report, reviewed later', 'FAIL', 'made before', after=later + [{'docs/registers/tasks/TASK-1.json': {
            'id': 'TASK-1', 'type': 'FEATURE', 'work_status': 'IN_REVIEW', 'approval_id': 'APR-NEW', 'affected_files': ['app/pay.py'],
            'evidence': [{'ref': rep_path + ', made at main', 'description': 'made at LAST~2. Reviewed at LAST~1'}]}}])
        case('two commits of the report, one old', 'FAIL', 'made before', after=later + [{'docs/registers/tasks/TASK-1.json': {
            'id': 'TASK-1', 'type': 'FEATURE', 'work_status': 'IN_REVIEW', 'approval_id': 'APR-NEW', 'affected_files': ['app/pay.py'],
            'evidence': [{'ref': rep_path + ', made at LAST~2, then made at LAST~1'}]}}])
        case('an unknown commit beside a known one', 'FAIL', 'does not have', task={'evidence': [{'ref': rep_path + ', made at 0123456789, made at {sha}'}]})
        case('a file named only after the table', 'FAIL', 'does not show', 'app/new.py', change={**pay, 'app/new.py': 'x = 1\n'}, task={'affected_files': ['app/']},
             text=good + '\n## Notes\n\n| `app/new.py` | none |\n')
        case('a task from before the rule', 'WARN', 'no report was checked for app/pay.py', 'TASK-1', task={'approval_id': 'APR-OLD', 'evidence': [], 'dod': []})
        case('a corrected older record beside the task of the change', 'WARN', 'no report was checked for app/two.py', 'TASK-2', change={**pay, 'app/two.py': 'x = 1\n'},
                    text='fresh', records=second(approval_id='APR-OLD', evidence=[]))
        case('an unknown commit', 'FAIL', 'does not have', task={'evidence': [{'ref': rep_path + ', made at 0123456789'}]})
        case('a rule that is not in the report', 'FAIL', 'TASK-1', one, text=without(one))
        case('a missing rule beside an older task', 'FAIL', 'TASK-1: the attached report does not list ' + one, 'TASK-2, approved before the rule', change={**pay, 'app/two.py': 'x = 1\n'},
             text=without(one), records=second(approval_id='APR-OLD', evidence=[]))
        case('a rule of a declared trigger that is not in the report', 'FAIL', behaviour, text=without(behaviour))
        said = case('a trigger that came later', 'FAIL', 'does not list', after=[{'supabase/migrations/001_a.sql': 'drop table a;\n'}], task={'affected_files': ['app/pay.py', 'supabase/']})
        if 'no started task' in said:
            problems.append('rule report: a folder in affected_files does not cover its files')
        case('an unknown trigger in the report', 'FAIL', 'not checked', text=good.replace('`new-behaviour`.', '`no-such-trigger`.', 1))
        case('a file that cannot be read', 'FAIL', 'not checked', change={**pay, 'package.json': '{'}, task={'affected_files': ['app/pay.py', 'package.json']})
        case('an unknown base', 'FAIL', 'not checked', base='no-such-branch')
        case('a base that looks like an option', 'FAIL', 'not checked', base='--output=planted')
        if any(n.startswith('planted') for n in os.listdir(td)):
            problems.append('rule report: a base name was read as a git option')
        # the check itself cannot finish
        real_open, real_run, real_detect = open, subprocess.run, rr.detect

        def no_report(path, *a, **k):
            if str(path).endswith('report.md') and 'w' not in a:
                raise PermissionError(path)
            return real_open(path, *a, **k)

        def no_git(args, *a, **k):
            if args[0] == 'git' and '--no-renames' in args:
                raise FileNotFoundError('git')
            return real_run(args, *a, **k)
        try:
            globals()['open'] = no_report
            case('a report that cannot be opened', 'FAIL', 'TASK-1', 'cannot be read')
            del globals()['open']
            subprocess.run = no_git
            case('git is not installed', 'FAIL', 'not checked')
            subprocess.run = real_run
            rr.detect = lambda *_: 1 / 0
            case('an unexpected error', 'FAIL', 'not checked', 'ZeroDivisionError')
        finally:
            globals().pop('open', None)
            subprocess.run, rr.detect = real_run, real_detect
        # the reviewer's confirmation
        for s in ('VERIFIED', 'DONE'):
            case(f'{s} without U13', 'FAIL', 'U13', task={'work_status': s, 'dod': []})
        case('verified, U13 not met', 'FAIL', 'U13', task={'dod': [{'item': 'U13', 'status': 'NOT_MET'}]})
        case('not applicable without a reason', 'FAIL', 'U13', 'reason', task=u13('NOT_APPLICABLE', justification=' '))
        for w in ('WVR-9', 'WVR-LATE', 'WVR-OTHER'):
            case(f'waiver {w}', 'FAIL', 'U13', 'waiver', task=u13('WAIVED', waiver_id=w))
        case('a malformed record', 'FAIL', 'malformed', 'TASK-1', task={'dod': 5})
        said = case('control characters', 'FAIL', 'TASK-1', task={'id': 'TASK-1\n::error::x', 'evidence': []})
        if '\n' in said:
            problems.append('rule report: a record can start a new line in the output')
    if annotation({'check': 'A', 'status': 'WARN', 'message': '1%\r\n::error::x'}) != '::warning title=A::WARN: 1%25%0D%0A::error::x':
        problems.append('annotation: line breaks are not escaped')
    if [annotation({'check': 'A', 'status': s, 'message': ''}).split(' ')[0] for s in ('PASS', 'N/A', 'FAIL')] != ['::notice', '::notice', '::warning']:
        problems.append('annotation: a report-only result must be a notice or a warning')
    alone, blocking = Report(), Report()
    alone.add(cid, 'FAIL', '')
    blocking.add('CHK-APPROVAL-REF', 'FAIL', '')
    if [stops(alone), stops(alone, cid), stops(blocking), stops(blocking, cid)] != [False, True, True, False]:
        problems.append('rule report: --strict must refuse it only when it is asked for by name')
    if [annotation({'check': 'A', 'status': s, 'message': ''}, True).split(' ')[0] for s in ('PASS', 'N/A', 'WARN', 'FAIL')] != ['::notice', '::notice', '::warning', '::error']:
        problems.append('annotation: only a failure that stops the job is an error')
    return problems


def approval_check(rep, root, tasks, approvals, base, today):
    """CHK-APPROVAL-REF (GOV-AUTH-004): work past READY has an approval that names it and is unexpired.
    With a base, an expired approval fails only for a task whose record is in the change: other work may have been
    finished long before the approval ran out, and must not stop this change."""
    cid = 'CHK-APPROVAL-REF'
    active = [(p, r) for p, r in tasks if r.get('type') != 'AUDIT' and started(r)]
    unchanged = unchanged_files(root, base) if base else None  # None: nothing to compare, so every task is judged
    errs, past = [], []
    for p, r in active:
        a = approvals.get(r.get('approval_id', ''))
        if not r.get('approval_id'):
            errs.append(f'{rid(r)}: {r["work_status"]} without approval_id')
        elif not a:
            errs.append(f'{rid(r)}: approval {r["approval_id"]} not found')
        else:
            if rid(r) not in (a.get('scope') or []):
                errs.append(f'{rid(r)}: not in the scope of {r["approval_id"]}')
            if str(a.get('expires_at', '9999'))[:10] < today:
                old = is_unchanged(p, unchanged)
                (past if old else errs).append(f'{rid(r)}: approval {r["approval_id"]} expired {a.get("expires_at")}'
                                               + (' (its record is not in this change)' if old else ''))
    warns = design_approval_warnings(tasks, approvals, today) + past
    if not active and not warns:
        rep.add(cid, 'N/A', 'no task past READY that needs approval')
        return
    rep.add(cid, 'FAIL' if errs else ('WARN' if warns else 'PASS'),
            '; '.join((errs or warns)[:20]) + (f'; and {len(errs or warns) - 20} more' if len(errs or warns) > 20 else '')
            or f'{len(active)} active tasks reference valid approvals')


def unchanged_files(root, base):
    """Full paths of the committed files that are the same since this branch parted from the base, or None when git cannot tell.
    So a file that is new, edited, ignored by git or outside the repository is never among them."""
    changed = changed_files(root, f'{base}...HEAD')
    committed = git_output(root, 'ls-tree', '-r', '-z', '--name-only', '--full-tree', 'HEAD')
    edited = git_output(root, 'status', '--porcelain', '-z', '-uno')
    top = git_output(root, 'rev-parse', '--show-toplevel')  # git names files from there
    if None in (changed, committed, edited, top):
        return None
    top = os.path.realpath(top.removesuffix('\n'))
    return {os.path.join(top, c) for c in set(committed.split('\0')) - changed - {line[3:] for line in edited.split('\0')} if c}


def is_unchanged(path, unchanged):
    """Both the file and, when it is a link, what it points to."""
    here = os.path.join(os.path.realpath(os.path.dirname(path)), os.path.basename(path))
    return unchanged is not None and {here, os.path.realpath(path)} <= unchanged


def design_approval_warnings(tasks, approvals, today):
    """GOV-AUTH-012 (D-64), report-only: a cited design approval must exist, be unexpired and approve a DESIGN- set.
    It cannot tell which tasks need Gate 1; it checks only the design approvals tasks cite."""
    warns = []
    for _, r in tasks:
        did = r.get('design_approval_id')
        if not did:
            continue
        a = approvals.get(did)
        if not a:
            warns.append(f'{rid(r)}: design approval {did} not found')
            continue
        if str(a.get('expires_at', '9999'))[:10] < today:
            warns.append(f'{rid(r)}: design approval {did} expired {a.get("expires_at")}')
        if not any(str(x).startswith('DESIGN-') for x in (a.get('scope') or [])):
            warns.append(f'{rid(r)}: {did} approves no DESIGN- set')
    return warns


def approval_self_test():
    """GOV-AUTH-004: an expired approval fails for a task in the change and warns for any other; the rest fails for both."""
    problems = []
    with tempfile.TemporaryDirectory() as tmp:
        proj = os.path.join(tmp, 'sub')  # git names files from the top of the repository, not from the project
        reg = os.path.join(proj, 'docs', 'registers')
        os.makedirs(os.path.join(reg, 'tasks'))
        approvals = {i: {'id': i, 'scope': ['TASK-OLD', 'TASK-NEW'], 'expires_at': end}
                     for i, end in (('APR-PAST', '2026-11-16T23:59:59-05:00'), ('APR-NOW', '2026-11-17'))}
        approvals['APR-OTHER'] = {'id': 'APR-OTHER', 'scope': ['TASK-X'], 'expires_at': '2026-12-31'}

        def git(*args):
            subprocess.run(['git', '-C', tmp, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', *args], check=True, capture_output=True)

        def commit(i, approval, status='VERIFIED'):
            with open(os.path.join(reg, 'tasks', f'{i}.json'), 'w', encoding='utf-8') as f:
                json.dump({'id': i, 'work_status': status, **({'approval_id': approval} if approval else {})}, f)
            git('add', '-A')
            git('commit', '-q', '--allow-empty', '-m', i)

        def case(name, want, *texts, base='HEAD~1', tasks=None, reg=reg):
            rep = Report()
            guarded(rep, 'CHK-APPROVAL-REF', approval_check, proj, load_registers(reg)[0]['task'] if tasks is None else tasks, approvals, base, '2026-11-17')
            got = rep.rows[0]
            if got['status'] != want or any(x not in got['message'] for x in texts):
                problems.append(f"approval: {name}: expected {want} {texts}, got {got['status']}: {got['message']}")

        git('init', '-q')
        for name, old, new, base, want, texts in (
                ('valid', 'APR-NOW', 'APR-NOW', 'HEAD~1', 'PASS', []),
                ('expired outside the change', 'APR-PAST', 'APR-NOW', 'HEAD~1', 'WARN', ['TASK-OLD: approval APR-PAST expired', 'not in this change']),
                ('expired in the change', 'APR-NOW', 'APR-PAST', 'HEAD~1', 'FAIL', ['TASK-NEW: approval APR-PAST expired']),
                ('expired in and outside the change', 'APR-PAST', 'APR-PAST', 'HEAD~1', 'FAIL', ['TASK-NEW: approval APR-PAST expired']),
                ('missing outside the change', None, 'APR-NOW', 'HEAD~1', 'FAIL', ['TASK-OLD: VERIFIED without approval_id']),
                ('unknown outside the change', 'APR-X', 'APR-NOW', 'HEAD~1', 'FAIL', ['TASK-OLD: approval APR-X not found']),
                ('not named, outside the change', 'APR-OTHER', 'APR-NOW', 'HEAD~1', 'FAIL', ['TASK-OLD: not in the scope of APR-OTHER']),
                ('missing in the change', 'APR-NOW', None, 'HEAD~1', 'FAIL', ['TASK-NEW: VERIFIED without approval_id']),
                ('no base', 'APR-PAST', 'APR-NOW', None, 'FAIL', ['TASK-OLD: approval APR-PAST expired']),
                ('a base git does not know', 'APR-PAST', 'APR-NOW', 'no-such-branch', 'FAIL', ['TASK-OLD: approval APR-PAST expired'])):
            commit('TASK-NEW', 'APR-NOW')
            commit('TASK-OLD', old)
            commit('TASK-NEW', new, 'VERIFIED')
            if new == 'APR-NOW':  # the record must differ from the one before, or it is not in the change
                commit('TASK-NEW', new, 'DONE')
            case(name, want, *texts, base=base)

        # TASK-NEW has an expired approval and is in the change; whatever git is told, that must fail
        failing = 'TASK-NEW: approval APR-PAST expired'
        commit('TASK-OLD', 'APR-NOW')
        commit('TASK-NEW', 'APR-PAST', 'BLOCKED')
        case('a blocked task in the change', 'FAIL', failing)
        link = os.path.join(tmp, 'link')
        os.symlink(reg, link)
        case('registers behind a link', 'FAIL', failing, reg=link)
        case('registers behind a link, nothing in the change', 'WARN', 'not in this change', reg=link, base='HEAD')
        git('config', 'diff.relative', 'true')
        case('git set to relative paths', 'FAIL', failing)
        hook = {'GIT_DIR': os.path.join(tmp, 'no-such.git'), 'GIT_WORK_TREE': reg, 'GIT_INDEX_FILE': os.path.join(tmp, 'no-such-index')}
        for names in (list(hook), ['GIT_WORK_TREE'], ['GIT_INDEX_FILE']):
            os.environ.update({k: hook[k] for k in names})
            try:
                case(f'under a hook, {names}', 'FAIL', failing)
                case(f'under a hook, {names}, nothing in the change', 'WARN', 'not in this change', base='HEAD')
            finally:
                for k in names:
                    del os.environ[k]
        real = globals()['git_output']
        for part in ('diff', 'ls-tree', 'status', 'rev-parse'):
            globals()['git_output'] = lambda root, *a: None if a[0] == part else real(root, *a)
            try:
                case(f'git {part} fails', 'FAIL', failing, base='HEAD')
            finally:
                globals()['git_output'] = real
        case('nothing in the change', 'WARN', 'TASK-NEW', 'not in this change', base='HEAD')
        with open(os.path.join(reg, 'tasks', 'TASK-OLD.json'), 'w', encoding='utf-8') as f:
            json.dump({'id': 'TASK-OLD', 'work_status': 'DONE', 'approval_id': 'APR-PAST'}, f)
        case('an edit that is not committed', 'FAIL', 'TASK-OLD: approval APR-PAST expired', base='HEAD')
        shutil.copy(os.path.join(reg, 'tasks', 'TASK-OLD.json'), os.path.join(reg, 'tasks', 'TASK-ADDED.json'))
        git('checkout', '-q', '--', '.')
        added = os.path.join(reg, 'tasks', 'TASK-ADDED.json')
        case('a new record that is not committed', 'FAIL', 'TASK-OLD: approval APR-PAST expired', base='HEAD')
        git('add', added)
        case('a new record that is staged', 'FAIL', 'TASK-OLD: approval APR-PAST expired', base='HEAD')
        git('reset', '-q')
        with open(os.path.join(tmp, '.git', 'info', 'exclude'), 'w', encoding='utf-8') as f:
            f.write('TASK-ADDED.json\n')
        case('a new record that git ignores', 'FAIL', 'TASK-OLD: approval APR-PAST expired', base='HEAD')
        os.remove(added)
        os.symlink('TASK-NEW.json', added)  # TASK-NEW itself is not in the change, but the link is
        case('a new record that is a link', 'FAIL', failing, base='HEAD')
        os.remove(added)
        # a link that the change does not touch, to a record that it edits
        store = os.path.join(proj, 'store')
        os.makedirs(store)
        shutil.move(os.path.join(reg, 'tasks', 'TASK-NEW.json'), store)
        os.symlink('../../../store/TASK-NEW.json', os.path.join(reg, 'tasks', 'TASK-NEW.json'))
        git('add', '-A')
        git('commit', '-q', '-m', 'link')
        case('a record behind a link, not in the change', 'WARN', 'not in this change', base='HEAD')
        with open(os.path.join(store, 'TASK-NEW.json'), 'a', encoding='utf-8') as f:
            f.write('\n')
        case('a record behind a link, edited', 'FAIL', failing, base='HEAD')
        git('reset', '-q', '--hard', 'HEAD~1')
        git('mv', os.path.join(reg, 'tasks', 'TASK-NEW.json'), os.path.join(reg, 'tasks', 'A-MOVED.json'))
        case('a record that was moved and staged', 'FAIL', failing, base='HEAD')
        git('reset', '-q', '--hard')
        # another branch changed the record of TASK-NEW after this one parted from it
        git('switch', '-q', '-c', 'other')
        commit('TASK-NEW', 'APR-PAST', 'DONE')
        git('switch', '-q', '-c', 'work', 'HEAD~1')
        commit('TASK-OLD', 'APR-NOW', 'DONE')
        case('the base moved on', 'WARN', 'TASK-NEW', 'not in this change', base='other')

        # the message
        many = [(os.path.join(reg, 'tasks', 'TASK-OLD.json'), {'id': f'TASK-{n}', 'work_status': 'DONE', 'approval_id': 'APR-ALL'}) for n in range(25)]
        approvals['APR-ALL'] = {'id': 'APR-ALL', 'scope': [r['id'] for _, r in many], 'expires_at': '2026-11-01'}
        many[24][1]['design_approval_id'] = 'APR-GONE'
        case('a long list', 'WARN', 'design approval APR-GONE not found', 'and 6 more', tasks=many, base='HEAD')
        case('a design approval of a task that has not started', 'WARN', 'APR-GONE', tasks=[('x.json', {'id': 'TASK-1', 'work_status': 'READY', 'design_approval_id': 'APR-GONE'})])
        case('nothing started', 'N/A', tasks=[('x.json', {'id': 'TASK-1', 'work_status': 'READY'})])
    return problems


def self_test():
    """Good fixture must have no FAIL; the bad fixture must FAIL every check it targets."""
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    base = os.path.join(HERE, 'output-fixtures')
    today = '2026-11-17'
    good = run(os.path.join(base, 'good'), 'docs/registers', ['docs'], None, None, today)
    problems = [f"good: {r['check']} {r['status']}: {r['message'][:120]}" for r in good.rows if r['status'] == 'FAIL']
    problems += ui_self_test(base, today)  # D-114
    problems += legal_self_test(base, today)  # D-118
    problems += conventions_self_test(base, today)  # D-127
    problems += rule_report_self_test()  # GOV-DOD-009
    problems += approval_self_test()  # GOV-AUTH-004
    for cid in ('CHK-ASVS-LEVEL-RECORDED', 'CHK-SECREQ-ASVS-REF', 'CHK-SECREQ-COVERAGE'):  # D-60
        if not any(r['check'] == cid and r['status'] == 'PASS' for r in good.rows):
            problems.append(f'good: {cid} did not PASS')
    with tempfile.TemporaryDirectory() as td:
        proj = os.path.join(td, 'bad')
        shutil.copytree(os.path.join(base, 'bad'), proj)
        # the fake secret is written at test time so the KB repository never contains one
        with open(os.path.join(proj, 'docs', 'leaked.md'), 'w', encoding='utf-8') as f:
            hdr = 'RSA ' + 'PRIV' + 'ATE KEY'  # assembled at run time so the KB repository never contains a key-like string
            f.write(f'-----BEGIN {hdr}-----\n' + 'MIIEow' + 'IBAAKCAQEA' + 'x' * 64 + f'\n-----END {hdr}-----\n')
        subprocess.run(['git', 'init', '-q', proj], check=True)
        subprocess.run(['git', '-C', proj, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '--allow-empty', '-m', 'base'], check=True)
        with open(os.path.join(proj, 'outside-scope.txt'), 'w') as f:
            f.write('x\n')
        # D-49: CHK-DIFF-IN-SCOPE compares committed changes, so the out-of-scope file is committed
        subprocess.run(['git', '-C', proj, 'add', 'outside-scope.txt'], check=True)
        subprocess.run(['git', '-C', proj, '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-q', '-m', 'out of scope'], check=True)
        bad = run(proj, 'docs/registers', ['docs'], 'HEAD~1', 'TASK-002', today)
    expect = {'CHK-VOCAB-VALID': 'FAIL', 'CHK-EVIDENCE-REQUIRED': 'FAIL', 'CHK-NA-JUSTIFIED': 'FAIL',
              'CHK-TEST-CLAIM-BACKED': 'FAIL', 'CHK-RTM-COMPLETE': 'FAIL', 'CHK-TASK-COMPLETE': 'FAIL',
              'CHK-FINDING-DISPOSITION': 'FAIL', 'CHK-APPROVAL-REF': 'FAIL', 'CHK-DIFF-IN-SCOPE': 'WARN',
              'CHK-NO-SECRETS-IN-OUTPUTS': 'FAIL', 'CHK-VERIFIER-INDEPENDENT': 'FAIL',
              'CHK-OWNER-REF': 'FAIL', 'CHK-ASVS-LEVEL-RECORDED': 'FAIL', 'CHK-SECREQ-ASVS-REF': 'FAIL'}
    with tempfile.TemporaryDirectory() as td:  # D-60: a coverage gap and a non-official finding ID are reported
        proj = os.path.join(td, 'gap')
        shutil.copytree(os.path.join(base, 'good'), proj)
        ca = os.path.join(proj, 'docs', 'registers', 'controls', 'CA-002.json')
        d = load_json(ca)
        d['rows'] = d['rows'][:-1]
        json.dump(d, open(ca, 'w'))
        fp = os.path.join(proj, 'docs', 'registers', 'findings', 'FND-001.json')
        f = load_json(fp)
        f.setdefault('security', {})['asvs_5_0'] = ['V8.2.2']
        json.dump(f, open(fp, 'w'))
        for tf in sorted(glob.glob(os.path.join(proj, 'docs', 'registers', 'tasks', '*.json'))):
            t = load_json(tf)
            if t.get('reviewers') or t.get('reviewer'):  # D-61 B3: a singular reviewer missing from the list
                t['reviewers'] = list(t.get('reviewers') or [t.get('reviewer')])
                t['reviewer'] = 'someone-else'
                json.dump(t, open(tf, 'w'))
                break
        g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
        if g.get('CHK-VERIFIER-INDEPENDENT') != 'WARN':
            problems.append(f"gap: CHK-VERIFIER-INDEPENDENT should WARN when singular and list fields disagree, got {g.get('CHK-VERIFIER-INDEPENDENT')}")
        if g.get('CHK-SECREQ-COVERAGE') != 'WARN':
            problems.append(f"gap: CHK-SECREQ-COVERAGE should WARN on a missing disposition, got {g.get('CHK-SECREQ-COVERAGE')}")
        if g.get('CHK-SECREQ-ASVS-REF') != 'WARN':
            problems.append(f"gap: CHK-SECREQ-ASVS-REF should WARN on a non-official finding ID, got {g.get('CHK-SECREQ-ASVS-REF')}")
    with tempfile.TemporaryDirectory() as td:  # D-64: cited design approvals (report-only WARN, never FAIL)
        proj = os.path.join(td, 'design')
        shutil.copytree(os.path.join(base, 'good'), proj)
        adir = os.path.join(proj, 'docs', 'registers', 'approvals')
        json.dump({'id': 'APR-DES-1', 'approver': 'owner', 'scope': ['DESIGN-001'], 'granted_at': '2026-11-10',
                   'expires_at': '2026-12-31'}, open(os.path.join(adir, 'APR-DES-1.json'), 'w'))
        tfs = sorted(glob.glob(os.path.join(proj, 'docs', 'registers', 'tasks', '*.json')))
        t = load_json(tfs[0])
        t['design_approval_id'] = 'APR-DES-1'
        json.dump(t, open(tfs[0], 'w'))
        g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
        if g.get('CHK-APPROVAL-REF') != 'PASS':
            problems.append(f"design: a valid cited design approval should PASS, got {g.get('CHK-APPROVAL-REF')}")
        t['design_approval_id'] = 'APR-001'  # exists, but approves no DESIGN- set
        json.dump(t, open(tfs[0], 'w'))
        g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
        if g.get('CHK-APPROVAL-REF') != 'WARN':
            problems.append(f"design: a design approval without a DESIGN- entry should WARN, got {g.get('CHK-APPROVAL-REF')}")
        t['design_approval_id'] = 'APR-MISSING'
        json.dump(t, open(tfs[0], 'w'))
        g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
        if g.get('CHK-APPROVAL-REF') != 'WARN':
            problems.append(f"design: a missing design approval should WARN, got {g.get('CHK-APPROVAL-REF')}")
    with tempfile.TemporaryDirectory() as td:  # D-84: Top 10:2025 category agrees with the finding's CWEs
        proj = os.path.join(td, 'top10')
        shutil.copytree(os.path.join(base, 'good'), proj)
        fp = os.path.join(proj, 'docs', 'registers', 'findings', 'FND-001.json')
        f = load_json(fp)
        for cwe, cats, want in ((['CWE-89', 'CWE-99999'], ['A05:2025'], 'PASS'), (['CWE-89'], ['A01:2025'], 'FAIL'),
                                (['CWE-99999'], [], 'N/A')):
            f['security'] = {'cwe': cwe, 'owasp_top10_2025': cats}
            with open(fp, 'w') as fh:
                json.dump(f, fh)
            got = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}.get('CHK-FINDING-TOP10-CWE')
            if got != want:
                problems.append(f'top10: cwe {cwe} with {cats} should be {want}, got {got}')
    for exp, rev, want, text in (('2026-11-17', '2026-11-17', 'PASS', 'within'), ('2026-11-16', '2026-11-01', 'WARN', 'expired 2026-11-16'),
                                 ('2027-01-01', '2026-11-16', 'WARN', 'review was due 2026-11-16')):  # today is 2026-11-17
        r2 = Report()
        waiver_due_check(r2, {'waiver': [('w.json', {'id': 'WVR-T', 'expires_at': exp, 'review_at': rev})]}, today)
        if r2.rows[0]['status'] != want or text not in r2.rows[0]['message']:
            problems.append(f'waiver: expiry {exp}, review {rev} should be {want}, got {r2.rows[0]}')
    chk = {'ID': 'x-chk', 'Type': 'framework', 'Edition': '1', 'Status': 'confirmed', 'Verified on': '2026-05-01', 'Use': 'CHECK'}
    std = {**chk, 'ID': 'x-std', 'Type': 'standard', 'Use': 'SELECT'}
    ref = {**chk, 'ID': 'x-ref', 'Use': 'REFERENCE'}

    def entry(i, **k):
        return ('c.json', {'id': 'CMP-' + str(i), 'entry': i, 'edition': '1', 'edition_status': 'confirmed', 'verified_on': '2026-05-01',
                           'decision': 'APPLIES', 'obligation': 'good_practice', **k})
    now_chk = {**chk, 'Verified on': '2026-11-01'}
    fresh = [now_chk, std, ref]  # today is 2026-11-17
    xc = functools.partial(entry, 'x-chk', verified_on='2026-11-01')
    for name, cat, items, cov, edn in (
            ('complete', fresh, [xc(), entry('x-std')], 'PASS', 'PASS'),
            ('missing entry', fresh, [xc()], 'WARN', 'PASS'),
            ('duplicate entry', fresh, [xc(), xc(), entry('x-std')], 'WARN', 'PASS'),
            ('CHECK entry not requested', [now_chk], [xc(decision='NOT_REQUESTED')], 'FAIL', 'PASS'),
            ('ID of another entry', [now_chk], [xc(id='CMP-x-std')], 'FAIL', 'PASS'),
            ('malformed entry', [now_chk], [xc(), entry(['x'])], 'PASS', 'FAIL'),
            ('stale standard', [{**std, 'Verified on': '2025-11-01'}], [entry('x-std', verified_on='2025-11-01')], 'PASS', 'WARN'),
            ('stale entry that does not apply', [{**std, 'Verified on': '2025-11-01'}], [entry('x-std', verified_on='2025-11-01', decision='DOES_NOT_APPLY')], 'PASS', 'PASS'),
            ('wrong edition', fresh, [xc(edition='2'), entry('x-std')], 'PASS', 'FAIL'),
            ('wrong status', fresh, [xc(edition_status='unconfirmed'), entry('x-std')], 'PASS', 'FAIL'),
            ('date before the K110 re-check', [now_chk], [entry('x-chk')], 'PASS', 'WARN'),
            ('date after the K110 one', [now_chk], [xc(verified_on='2026-11-10')], 'PASS', 'FAIL'),
            ('reference entry', fresh, [xc(), entry('x-std'), entry('x-ref')], 'PASS', 'FAIL'),
            ('unreadable catalog', [], [xc()], 'FAIL', 'FAIL'),
            ('no records', fresh, [], 'N/A', 'N/A')):
        r3 = Report()
        compliance_checks(r3, {'compliance-entry': items}, today, cat)
        got3 = {r['check']: r['status'] for r in r3.rows}
        if got3 != {'CHK-COMP-COVERAGE': cov, 'CHK-COMP-EDITION': edn}:
            problems.append(f'compliance: {name} should give {cov} and {edn}, got {got3}')
    if {r['check']: r['status'] for r in good.rows if r['check'].startswith('CHK-COMP-')} != {'CHK-COMP-COVERAGE': 'WARN', 'CHK-COMP-EDITION': 'PASS'}:
        problems.append('good: the compliance checks did not run on the two fixture records')
    if not any(r['check'] == 'CHK-VOCAB-VALID' and '.method=' in r['message'] and '.review_needed=' in r['message'] for r in bad.rows):
        problems.append('bad: the planted method and review_needed values were not caught')
    if not any(r['check'] == 'CHK-WAIVER-DUE' for r in good.rows):
        problems.append('good: CHK-WAIVER-DUE did not run')
    if any(r['check'] == 'CHK-ID-UNIQUE' and r['status'] == 'FAIL' for r in good.rows):
        problems.append('good: CHK-ID-UNIQUE failed')
    with tempfile.TemporaryDirectory() as td:  # D-71: duplicate IDs, and a threat model at a declared location
        proj = os.path.join(td, 'ids')
        shutil.copytree(os.path.join(base, 'good'), proj)
        fd = os.path.join(proj, 'docs', 'registers', 'findings')
        shutil.copy(os.path.join(fd, 'FND-001.json'), os.path.join(fd, 'FND-001-copy.json'))
        g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
        if g.get('CHK-ID-UNIQUE') != 'FAIL':
            problems.append(f"ids: a duplicate record ID should FAIL CHK-ID-UNIQUE, got {g.get('CHK-ID-UNIQUE')}")
        os.remove(os.path.join(fd, 'FND-001-copy.json'))
        md = os.path.join(proj, 'db', 'migrations')
        os.makedirs(md)
        for name in ('20260101000001_a.sql', '20260101000001_b.sql'):
            open(os.path.join(md, name), 'w').close()
        g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
        if g.get('CHK-ID-UNIQUE') != 'FAIL':
            problems.append(f"ids: a duplicate migration version should FAIL CHK-ID-UNIQUE, got {g.get('CHK-ID-UNIQUE')}")
        shutil.rmtree(md)
        os.makedirs(md)  # golang-migrate pairs share a version and are one migration, not a duplicate
        for name in ('000001_init.up.sql', '000001_init.down.sql', '000002_more.up.sql', '000002_more.down.sql'):
            open(os.path.join(md, name), 'w').close()
        g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
        if g.get('CHK-ID-UNIQUE') != 'PASS':
            problems.append(f"ids: up/down migration pairs should PASS CHK-ID-UNIQUE, got {g.get('CHK-ID-UNIQUE')}")
        shutil.rmtree(md)
        open(os.path.join(proj, 'docs', 'threat-model-template.md'), 'w').write('# template\n')
        tm = os.path.join(proj, DEFAULT_TM)
        if os.path.exists(tm):
            feat = os.path.join(proj, 'docs', 'plans', 'feature-x')
            os.makedirs(feat)
            shutil.move(tm, os.path.join(feat, 'threat-model.md'))
            g = {r['check']: r['status'] for r in run(proj, 'docs/registers', ['docs'], None, None, today).rows}
            if g.get('CHK-ASVS-LEVEL-RECORDED') != 'PASS':
                problems.append(f"tm: a threat model at a declared location should PASS, got {g.get('CHK-ASVS-LEVEL-RECORDED')}")
        else:
            problems.append('tm: the good fixture has no default threat model to move')
        tbl = os.path.join(proj, 'docs', 'plans', 'feature-y', 'threat-model.md')
        os.makedirs(os.path.dirname(tbl))
        open(tbl, 'w').write('| ASVS 5.0.0 level (SEC-TM-009) | **L2**, chosen by the owner on 2026-11-19. Reason: personal data |\n')
        got = threat_model_level(proj, 'docs/plans/feature-y/threat-model.md')
        if not got or got[1] != 'L2':
            problems.append(f'tm: a table-form level should parse as L2, got {got and got[1]}')
    try:  # D-47 A4: when jsonschema is installed the schema step must really run, on good and bad alike
        import jsonschema
        del jsonschema  # only checks that it is installed
    except ImportError:
        pass
    else:
        if not any(r['check'] == 'CHK-SCHEMA-VALID' and r['status'] == 'PASS' for r in good.rows):
            problems.append('good: CHK-SCHEMA-VALID did not PASS although jsonschema is installed')
        expect['CHK-SCHEMA-VALID'] = 'FAIL'
    if good.failed(BLOCKING):
        problems.append('good: a blocking check fails, so --strict would exit 1')
    if not bad.failed(BLOCKING):
        problems.append('bad: no blocking check fails, so --strict would exit 0')
    got = {}
    for r in bad.rows:
        got.setdefault(r['check'], set()).add(r['status'])
    for cid, st in expect.items():
        if st not in got.get(cid, set()):
            problems.append(f'bad: {cid} expected {st}, got {sorted(got.get(cid, []))}')
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default='.')
    ap.add_argument('--registers', default='docs/registers')
    ap.add_argument('--outputs', nargs='*', default=None,
                    help='paths to scan for secrets; default: docs/registers, docs/test-runs and the docs files the records reference (D-49)')
    ap.add_argument('--diff-base')
    ap.add_argument('--task')
    ap.add_argument('--legal-register', help='obligations register kept elsewhere, relative to --root or absolute (default: legal-obligations.md in --registers)')
    ap.add_argument('--conventions-record', default='docs/engineering/conventions.json', help='conventions record kept elsewhere, relative to --root')
    ap.add_argument('--today', default=datetime.date.today().isoformat())
    ap.add_argument('--strict', action='store_true', help='exit 1 if a blocking check (K100, D-40) fails')
    ap.add_argument('--strict-all', action='store_true', help='exit 1 if any check fails, including report-only ones')
    ap.add_argument('--json')
    ap.add_argument('--annotate', metavar='CHECK', help='print only the result of this check, as a GitHub annotation; with --strict, exit 1 if it fails, also when it is report-only')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        problems = self_test()
        for p in problems:
            print(p)
        print('self-test: ' + ('FAIL' if problems else 'PASS'))
        return 1 if problems else 0
    rep = run(os.path.abspath(a.root), a.registers, a.outputs, a.diff_base, a.task, a.today, a.legal_register, a.conventions_record)
    if a.annotate:
        rows = [r for r in rep.rows if r['check'] == a.annotate]
        if not rows:
            ap.error(f'{a.annotate} gave no result')
        print('\n'.join(annotation(r, a.strict) for r in rows))
    else:
        rep.print()
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump(rep.rows, f, indent=2)
    if a.strict_all:
        return 1 if rep.failed() else 0
    return 1 if (a.strict and stops(rep, a.annotate)) else 0


if __name__ == '__main__':
    sys.exit(main())
