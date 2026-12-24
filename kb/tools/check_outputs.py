"""Harness-output checks (consolidation-plan §6.2): run against a project's harness outputs.

Reads the JSON registers the harness writes (DOC-ENG-007: one JSON file per record) and checks them
against the KB rules. Report-only by default (CICD-PIPE-005). --strict exits 1 when a blocking check
(K100, D-40) fails; --strict-all exits 1 on any FAIL.

  python -I kb/tools/check_outputs.py --root PROJECT [--registers docs/registers] [--outputs docs]
         [--diff-base REF --task TASK-ID] [--today YYYY-MM-DD] [--strict | --strict-all] [--json FILE]
  python -I kb/tools/check_outputs.py --self-test

Standard library only. CHK-SCHEMA-VALID uses jsonschema when installed (kb/tools/requirements-dev.txt),
otherwise reports N/A; the other checks need no dependency.
"""
import argparse, datetime, fnmatch, glob, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(HERE)
SCHEMAS = os.path.join(KB, '06-schemas')
FOLDERS = {  # register folder name(s) -> schema stem
    'finding': ['findings'], 'task': ['tasks'], 'requirement': ['requirements'],
    'test-case': ['test-cases', 'test_cases', 'testcases'], 'approval': ['approvals'],
    'waiver': ['waivers'], 'trace-link': ['trace-links', 'trace_links'],
    'control-assessment': ['controls', 'control-assessments'],
    'dependency-record': ['dependencies'],  # K087 (D-51)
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
from project_common import SECRET_PATTERNS as _SHARED_PATTERNS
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


def run(root, reg_rel, outputs, diff_base, task_id, today):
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
                for k, name in (('verdict', 'verdict'), ('evidence_level', 'evidence_level'), ('applicability', 'applicability')):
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

    # CHK-APPROVAL-REF (GOV-AUTH-004)
    active = [(p, r) for p, r in recs['task'] if r.get('type') != 'AUDIT' and
              (r.get('work_status') in ACTIVE or (r.get('work_status') == 'BLOCKED' and r.get('approval_id')))]  # D-49 A4
    if not active:
        warns = design_approval_warnings(recs['task'], approvals, today)
        if warns:
            rep.add('CHK-APPROVAL-REF', 'WARN', '; '.join(warns[:20]))
        else:
            rep.add('CHK-APPROVAL-REF', 'N/A', 'no task past READY that needs approval')
    else:
        errs = []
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
                    errs.append(f'{rid(r)}: approval {r["approval_id"]} expired {a.get("expires_at")}')
        warns = design_approval_warnings(recs['task'], approvals, today)
        msg = '; '.join((errs or warns)[:20]) or f'{len(active)} active tasks reference valid approvals'
        rep.add('CHK-APPROVAL-REF', 'FAIL' if errs else ('WARN' if warns else 'PASS'), msg)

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


def self_test():
    """Good fixture must have no FAIL; the bad fixture must FAIL every check it targets."""
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    base = os.path.join(HERE, 'output-fixtures')
    today = '2026-11-17'
    good = run(os.path.join(base, 'good'), 'docs/registers', ['docs'], None, None, today)
    problems = [f"good: {r['check']} {r['status']}: {r['message'][:120]}" for r in good.rows if r['status'] == 'FAIL']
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
    ap.add_argument('--today', default=datetime.date.today().isoformat())
    ap.add_argument('--strict', action='store_true', help='exit 1 if a blocking check (K100, D-40) fails')
    ap.add_argument('--strict-all', action='store_true', help='exit 1 if any check fails, including report-only ones')
    ap.add_argument('--json')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        problems = self_test()
        for p in problems:
            print(p)
        print('self-test: ' + ('FAIL' if problems else 'PASS'))
        return 1 if problems else 0
    rep = run(os.path.abspath(a.root), a.registers, a.outputs, a.diff_base, a.task, a.today)
    rep.print()
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump(rep.rows, f, indent=2)
    if a.strict_all:
        return 1 if rep.failed() else 0
    return 1 if (a.strict and rep.failed(BLOCKING)) else 0


if __name__ == '__main__':
    sys.exit(main())
