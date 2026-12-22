"""Generic project checks (K100 group C): static, read-only checks of a target repository.

  CHK-NEW-DEP-JUSTIFIED   GOV-PRIN-005, SEC-SUPPLY-006  each dependency added since --diff-base has a
                                                        justification record (need, alternatives, licence,
                                                        maintenance, vulnerabilities)
  CHK-SUPPRESSION-WAIVER  GOV-EXC-002, GOV-PRIN-010     each suppression added since --diff-base cites a
                                                        waiver ID that exists and has not expired; without
                                                        --diff-base, an inventory of all suppressions
  CHK-CI-LOCAL-PARITY     CICD-PIPE-002, CICD-GHA-007   the checks CI runs and the checks the local check
                                                        script runs are the same set
  CHK-LOG-SENSITIVE       SEC-LOG-001                   stored test-run logs hold no secrets or personal data
  CHK-DIFF-HYGIENE        GOV-PRIN-014, GOV-PRIN-003    no file in the changes since --diff-base changed its
                                                        mode or gained CRLF line endings it did not have (D-71)
  CHK-SRC-INVISIBLE       GOV-PRIN-011                  tracked text files hold no raw bidirectional-control,
                                                        zero-width or NUL characters (D-77; WARN only)

Usage:
  python -I kb/tools/check_project.py --root REPO [--diff-base REF] [--waivers DIR ...] [--dep-records DIR ...]
         [--logs PATH ...] [--today YYYY-MM-DD] [--json OUT] [--strict]
  python -I kb/tools/check_project.py --self-test

Report-only (K100); --strict exits 1 on any FAIL. Standard library only (Python 3.11+ for tomllib). The
repository is only read: committed changes are compared with `git diff BASE..HEAD`, so uncommitted work
is never judged. Matched secret values are never printed.

Defaults follow DOC-ENG-001: waivers in docs/registers/waivers, dependency records in
docs/registers/dependencies, test runs in docs/test-runs (K016). A project with its own locations passes
them (GOV-SSOT-002).

Limits, by design: dependency manifests read are package.json, composer.json, pyproject.toml and
requirements*.txt; a justification is a K087 dependency record (JSON, required fields checked) or, in a
project-owned text register, an entry found by the package name with its five fields checked by keyword; CI parity reads GitHub Actions `run:` steps and compares
script names and known tool names, not what each command does (E-STRUCT); log patterns are high-signal
only, and personal-data matches are WARN for a human to triage (E-TOOL).
"""
import argparse, datetime, fnmatch, json, os, re, shutil, subprocess, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # sibling helper; -I does not add it
from project_common import MAX_BYTES, SECRET_PATTERNS, fmt, git, lineno, print_rows, read_text, tracked_files

try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None

WAIVER_ID = re.compile(r'\bWVR-[A-Za-z0-9-]*[A-Za-z0-9]')


# ---------- CHK-NEW-DEP-JUSTIFIED ----------

def manifest_deps(rel, text):
    """Third-party dependency names declared in one manifest file."""
    base = os.path.basename(rel)
    names = set()
    try:
        if base == 'package.json':
            d = json.loads(text)
            for k in ('dependencies', 'devDependencies', 'optionalDependencies', 'peerDependencies'):
                for n, v in (d.get(k) or {}).items():
                    if not str(v).startswith(('workspace:', 'file:', 'link:')):  # local packages are not third-party
                        names.add(n)
        elif base == 'composer.json':
            d = json.loads(text)
            for k in ('require', 'require-dev'):
                names |= {n for n in (d.get(k) or {}) if n != 'php' and not n.startswith(('ext-', 'lib-'))}
        elif base == 'pyproject.toml' and tomllib:
            d = tomllib.loads(text)
            pep = lambda s: re.match(r'^\s*([A-Za-z0-9][A-Za-z0-9._-]*)', s)
            reqs = list(d.get('project', {}).get('dependencies', []))
            for v in d.get('project', {}).get('optional-dependencies', {}).values():
                reqs += v
            for v in d.get('dependency-groups', {}).values():
                reqs += [x for x in v if isinstance(x, str)]
            names |= {pep(r).group(1).lower() for r in reqs if pep(r)}
            poetry = d.get('tool', {}).get('poetry', {})
            for k in ('dependencies', 'dev-dependencies'):
                names |= {n.lower() for n in poetry.get(k, {}) if n.lower() != 'python'}
            for g in poetry.get('group', {}).values():
                names |= {n.lower() for n in g.get('dependencies', {})}
        elif re.match(r'^requirements[\w.-]*\.txt$', base):
            for ln in text.splitlines():
                ln = ln.strip()
                m = re.match(r'^([A-Za-z0-9][A-Za-z0-9._-]*)', ln)
                if m and not ln.startswith(('#', '-')):
                    names.add(m.group(1).lower())
    except (ValueError, AttributeError) as e:  # unparsable manifest: reported by the caller as no names
        return None, str(e)
    return names, None


def is_manifest(rel):
    b = os.path.basename(rel)
    return b in ('package.json', 'composer.json', 'pyproject.toml') or bool(re.match(r'^requirements[\w.-]*\.txt$', b))


DEP_FIELDS = {'need': r'\b(why|need|needed|purpose|reason)', 'alternatives': r'alternative',
              'licence': r'licen[cs]e', 'maintenance': r'maint(ained|enance|ainer)', 'vulnerabilities': r'vulnerab|advisor|audit'}
DEP_SCHEMA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '06-schemas', 'dependency-record.schema.json')


def dep_required():
    """Required fields of the dependency-record schema (K087), nested ones as parent.child."""
    s = json.load(open(DEP_SCHEMA, encoding='utf-8'))
    req = list(s['required'])
    for k, v in s['properties'].items():
        if k in s['required']:  # nested fields count only inside a required object (licence_review is optional)
            req += [f'{k}.{c}' for c in v.get('required', [])]
    return req


def missing_fields(rec, required):
    out = []
    for f in required:
        v = rec
        for part in f.split('.'):
            v = v.get(part) if isinstance(v, dict) else None
        if v is None or v == '' or (v == [] and f != 'vulnerabilities.known'):
            out.append(f)
    return out


def dep_records(root, dirs):
    """(path, text, record-or-None) for every file in the record folders; record is a K087 JSON object."""
    recs = []
    for d in dirs:
        p = os.path.join(root, d)
        for dp, _, fs in os.walk(p):
            for fn in fs:
                t = read_text(os.path.join(dp, fn))
                if t is None:
                    continue
                rec = None
                if fn.endswith('.json'):
                    try:
                        rec = json.loads(t)
                    except ValueError:
                        rec = None
                recs.append((os.path.relpath(os.path.join(dp, fn), root), t, rec if isinstance(rec, dict) and 'package' in rec else None))
    return recs


def check_new_deps(root, diff_base, rec_dirs):
    if not diff_base:
        return 'N/A', 'needs --diff-base: the check judges dependencies added by a change', {}
    changed = git(root, 'diff', '--name-only', f'{diff_base}..HEAD')
    if changed is None:
        return 'N/A', f'git diff {diff_base}..HEAD failed (not a git repository or unknown revision)', {}
    new, errs = [], []
    for rel in [x for x in changed.splitlines() if x and is_manifest(x) and not any(s in x.split('/') for s in ('node_modules', 'vendor'))]:
        head = git(root, 'show', f'HEAD:{rel}')
        if head is None:
            continue  # manifest deleted
        before = git(root, 'show', f'{diff_base}:{rel}') or ''
        h, e1 = manifest_deps(rel, head)
        b, e2 = manifest_deps(rel, before) if before else (set(), None)
        if h is None:
            errs.append(f'{rel}: unparsable ({e1})')
            continue
        new += [(rel, n) for n in sorted(h - (b or set()))]
    if not new:
        return ('WARN' if errs else 'PASS'), (f'no new dependencies since {diff_base}' + (f'; {fmt(errs)}' if errs else '')), {'new': []}
    recs, required = dep_records(root, rec_dirs), dep_required()
    missing, partial, ok, detail = [], [], 0, []
    for rel, n in new:
        js = [(rp, r) for rp, _, r in recs if r and str(r.get('package', '')).lower() == n.lower()]
        if js:  # K087 record: check the schema's required fields
            rp, r = js[0]
            lack, how = missing_fields(r, required), 'K087 record'
            paths = [rp]
        else:   # a project-owned Markdown register (GOV-SSOT-002): find the name, then the five fields by keyword
            pat = re.compile(r'(?<![\w@/.-])' + re.escape(n) + r'(?![\w/-])', re.I)
            hits = [(rp, t) for rp, t, r in recs if r is None and pat.search(t)]
            if not hits:
                missing.append(f'{n} ({rel})')
                detail.append({'dependency': n, 'manifest': rel, 'record': None})
                continue
            text = '\n'.join(t for _, t in hits)
            lack, how = [f for f, rx in DEP_FIELDS.items() if not re.search(rx, text, re.I)], 'text record, keyword check'
            paths = [rp for rp, _ in hits]
        detail.append({'dependency': n, 'manifest': rel, 'record': paths, 'record_kind': how, 'missing_fields': lack})
        if lack:
            partial.append(f'{n}: {how} lacks {", ".join(lack)}')
        else:
            ok += 1
    where = ', '.join(rec_dirs)
    msg = f'{len(new)} new dependencies since {diff_base}; {ok} justified'
    if missing:
        msg += f'; {len(missing)} without a record in {where}: {fmt(missing)}'
    if partial:
        msg += f'; {len(partial)} incomplete: {fmt(partial, 5)}'
    if errs:
        msg += f'; {fmt(errs, 3)}'
    return ('FAIL' if missing else 'WARN' if partial or errs else 'PASS'), msg, {'new': detail}


# ---------- CHK-SUPPRESSION-WAIVER ----------

SUPPRESSIONS = [
    ('eslint-disable', r'eslint-disable(?:-next-line|-line)?\b'), ('ts-ignore', r'@ts-(?:ignore|expect-error|nocheck)\b'),
    ('biome-ignore', r'biome-ignore\b'), ('deno-lint-ignore', r'deno-lint-ignore\b'), ('noqa', r'#\s*noqa\b'),
    ('type: ignore', r'#\s*type:\s*ignore\b'), ('nosec', r'#\s*nosec\b'), ('pylint disable', r'pylint:\s*disable\b'),
    ('nosemgrep', r'\bnosemgrep\b'), ('gitleaks:allow', r'gitleaks:allow\b'), ('NOSONAR', r'\bNOSONAR\b'),
    ('phpstan-ignore', r'@phpstan-ignore'), ('psalm-suppress', r'@psalm-suppress\b'), ('phpcs ignore', r'phpcs:(?:ignore|disable)\b'),
    ('coverage ignore', r'(?:istanbul|c8|v8)\s+ignore\b|pragma:\s*no cover|@codeCoverageIgnore'),
    ('skipped test', r'\b(?:it|test|describe)\.(?:skip|todo)\s*\(|\bx(?:it|describe|test)\s*\(|@pytest\.mark\.(?:skip|xfail)\b|markTestSkipped\s*\('),
    ('focused test', r'\b(?:it|test|describe)\.only\s*\('),
    ('trivy ignored licences', r'--ignored-licenses\b'),  # D-54 O5
]
SUPP_RX = [(k, re.compile(rx)) for k, rx in SUPPRESSIONS]
# .prettierignore is not listed: it sets formatter scope (often generated files) and hides no finding.
IGNORE_FILES = {'.gitleaksignore', '.semgrepignore', '.trivyignore', '.trivyignore.yaml', '.snyk', '.eslintignore',
                '.nsprc', 'phpstan-baseline.neon', 'psalm-baseline.xml', '.secrets.baseline', '.bandit'}
CODE_EXT = ('.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs', '.mts', '.cts', '.vue', '.svelte', '.py', '.php', '.go', '.rb',
            '.java', '.kt', '.cs', '.rs', '.sql', '.sh', '.yml', '.yaml')


def suppression_kind(rel, line):
    if os.path.basename(rel) in IGNORE_FILES:
        s = line.strip()
        return 'ignore-file entry' if s and not s.startswith(('#', '//', '<!--', '<?xml')) else None
    if not rel.endswith(CODE_EXT):
        return None
    for k, rx in SUPP_RX:
        m = rx.search(line)
        if m and not in_string(line, m.start()):
            return k
    return None


def in_string(line, pos):
    """True if pos sits inside a '...', "..." or `...` literal on this line (a pattern table or a test string)."""
    quote, i = None, 0
    while i < pos:
        c = line[i]
        if quote:
            if c == '\\':
                i += 2
                continue
            if c == quote:
                quote = None
        elif c in '\'"`':
            quote = c
        elif c == '#' or line.startswith('//', i):
            return False  # a comment starts before the match: what follows is not code
        i += 1
    return quote is not None


def load_waivers(root, dirs):
    found, seen_dir = {}, False
    for d in dirs:
        p = os.path.join(root, d)
        if not os.path.isdir(p):
            continue
        seen_dir = True
        for fn in os.listdir(p):
            if fn.endswith('.json'):
                try:
                    w = json.loads(open(os.path.join(p, fn), encoding='utf-8').read())
                except (OSError, ValueError):
                    continue
                if isinstance(w, dict) and w.get('id'):
                    found[w['id']] = w
    return found, seen_dir


def waiver_near(lines, i):
    """Waiver ID on the suppression line or one of the two lines above it."""
    for j in (i, i - 1, i - 2):
        if 0 <= j < len(lines):
            m = WAIVER_ID.search(lines[j])
            if m:
                return m.group(0)
    return None


def added_lines(root, diff_base):
    """{path: [line numbers added]} for committed changes since diff_base."""
    out = git(root, 'diff', '-U0', '--no-color', '--no-ext-diff', f'{diff_base}..HEAD')
    if out is None:
        return None
    res, cur = {}, None
    for ln in out.splitlines():
        if ln.startswith('+++ '):
            cur = ln[6:] if ln.startswith('+++ b/') else None
        elif ln.startswith('@@') and cur:
            m = re.match(r'^@@ -\S+ \+(\d+)(?:,(\d+))? @@', ln)
            start, n = int(m.group(1)), int(m.group(2) or 1)
            res.setdefault(cur, []).extend(range(start, start + n))
    return res


def check_suppressions(root, diff_base, waiver_dirs, today):
    waivers, have_reg = load_waivers(root, waiver_dirs)
    if diff_base:
        added = added_lines(root, diff_base)
        if added is None:
            return 'N/A', f'git diff {diff_base}..HEAD failed (not a git repository or unknown revision)', {}
        targets = [(rel, set(nums)) for rel, nums in added.items()]
        scope = f'added since {diff_base}'
    else:
        files, _ = tracked_files(root)
        targets = [(os.path.relpath(p, root), None) for p in files]
        scope = 'whole tree (no --diff-base: inventory only)'
    items = []
    for rel, nums in targets:
        if any(s in rel.split('/') for s in ('node_modules', 'vendor')):
            continue
        text = read_text(os.path.join(root, rel))
        if text is None or (rel.endswith(('.yml', '.yaml')) and re.search(r'(?m)^rules:\s*$', text)):
            continue  # unreadable, or a Semgrep rule file (its messages explain suppressions)
        lines = text.split('\n')
        for i, line in enumerate(lines):
            if nums is not None and i + 1 not in nums:
                continue
            k = suppression_kind(rel, line)
            if not k:
                continue
            wid = waiver_near(lines, i)
            problem = None
            if not wid:
                problem = 'no waiver ID'
            elif have_reg and wid not in waivers:
                problem = f'{wid} not in the waiver register'
            elif have_reg and str(waivers[wid].get('expires_at', '9999')) < today:
                problem = f'{wid} expired {waivers[wid]["expires_at"]}'
            items.append({'location': f'{rel}:{i + 1}', 'kind': k, 'waiver': wid, 'problem': problem})
    bad = [f"{x['location']} {x['kind']}: {x['problem']}" for x in items if x['problem']]
    kinds = {}
    for x in items:
        kinds[x['kind']] = kinds.get(x['kind'], 0) + 1
    summary = ', '.join(f'{k} ×{v}' for k, v in sorted(kinds.items(), key=lambda kv: -kv[1]))
    msg = f'{len(items)} suppressions {scope}' + (f' ({summary})' if summary else '')
    note = '' if have_reg or not any(x['waiver'] for x in items) else f'; waiver IDs not resolvable: no register in {", ".join(waiver_dirs)}'
    if bad:
        msg += f'; {len(bad)} without a valid waiver: {fmt(bad)}'
    status = 'PASS' if not bad and not note else ('FAIL' if diff_base and bad else 'WARN')
    return status, msg + note, {'suppressions': items}


# ---------- CHK-CI-LOCAL-PARITY ----------

LOCAL_NAMES = ['check', 'checks', 'verify', 'validate', 'ci', 'quality', 'check:all', 'verify:all', 'precommit', 'pre-commit']
CHECK_LIKE = re.compile(r'lint|format|fmt|prettier|type|tsc|test|spec|e2e|audit|build|check|verify|analy|stan|psalm|phpcs|cs-|ruff|mypy|semgrep|gitleaks|secret|sast|trivy|vuln', re.I)
TOOLS = ['eslint', 'prettier', 'tsc', 'vitest', 'jest', 'playwright', 'phpstan', 'psalm', 'phpcs', 'php-cs-fixer', 'phpunit',
         'pest', 'ruff', 'mypy', 'pytest', 'semgrep', 'gitleaks', 'trivy', 'biome', 'deno', 'actionlint', 'shellcheck']
PM_RUN = re.compile(r'\b(npm|pnpm|yarn|bun)\b((?:\s+-{1,2}[\w-]+(?:[=\s][^\s-][^\s]*)?)*)\s+(?:run(?:-script)?\s+)?([A-Za-z0-9:._-]+)')
PM_SKIP = {'install', 'i', 'ci', 'add', 'exec', 'dlx', 'x', 'create', 'init', 'publish', 'config', 'set', 'cache', 'version', 'workspace', 'run', 'why', 'outdated'}


def tokens(cmd, scripts):
    """Check tokens a shell command runs: package-manager scripts (expanded through `scripts`) and known tools."""
    out = set()
    for m in PM_RUN.finditer(cmd):
        name = m.group(3)
        if name in PM_SKIP or name.startswith('-'):
            continue
        if name == 'audit':
            out.add('audit')
            continue
        out.add(f'script:{name}')
    for m in re.finditer(r'\b(?:run-s|run-p|npm-run-all(?:\s+-[sp])?)\s+([^&|;]+)', cmd):
        for pat in m.group(1).split():
            if not pat.startswith('-'):
                out |= {f'script:{n}' for n in scripts if fnmatch.fnmatch(n, pat)} or {f'script:{pat}'}
    for m in re.finditer(r'\bcomposer\s+(?:run-script\s+|run\s+)?([A-Za-z0-9:._-]+)', cmd):
        n = m.group(1)
        if n not in ('install', 'update', 'require', 'dump-autoload', 'config', 'global'):
            out.add('audit' if n == 'audit' else f'script:{n}')
    for m in re.finditer(r'(?:^|&&\s*|\s)@([A-Za-z0-9:._-]+)', cmd):  # composer script reference (@name)
        if m.group(1) not in ('php', 'composer', 'putenv') and m.group(1) in scripts:
            out.add(f'script:{m.group(1)}')
    for m in re.finditer(r'\bmake\s+([A-Za-z0-9_.-]+)', cmd):
        out.add(f'make:{m.group(1)}')
    for t in TOOLS:
        if re.search(rf'(?<![\w-]){re.escape(t)}(?![\w-])', cmd):
            out.add(f'tool:{t}')
    return out


def expand(toks, scripts, seen=None):
    seen = set() if seen is None else seen
    res = set()
    for t in toks:
        if t in seen:
            continue
        seen.add(t)
        res.add(t)
        if t.startswith('script:') and t[7:] in scripts:
            res |= expand(tokens(scripts[t[7:]], scripts), scripts, seen)
    return res


def workflow_commands(text):
    """Commands from GitHub Actions `run:` steps (single-line and block scalars), without a YAML parser."""
    cmds, lines, i = [], text.split('\n'), 0
    while i < len(lines):
        m = re.match(r'^\s*(?:-\s+)?run:\s*(.*)$', lines[i])
        if not m:
            i += 1
            continue
        key_col, val = lines[i].index('run:'), m.group(1).strip()
        i += 1
        if val[:1] in ('|', '>'):
            block = []
            while i < len(lines) and (not lines[i].strip() or len(lines[i]) - len(lines[i].lstrip()) > key_col):
                block.append(lines[i].strip())
                i += 1
            cmds.append('\n'.join(block))
        else:
            cmds.append(val.strip('\'"'))
    return cmds


def local_scripts(root):
    scripts, sources = {}, []
    p = os.path.join(root, 'package.json')
    if os.path.exists(p):
        try:
            scripts.update(json.load(open(p, encoding='utf-8')).get('scripts') or {})
            sources.append('package.json')
        except ValueError:
            pass
    p = os.path.join(root, 'composer.json')
    if os.path.exists(p):
        try:
            for k, v in (json.load(open(p, encoding='utf-8')).get('scripts') or {}).items():
                scripts.setdefault(k, ' && '.join(v) if isinstance(v, list) else str(v))
            sources.append('composer.json')
        except ValueError:
            pass
    p = os.path.join(root, 'Makefile')
    make = {}
    if os.path.exists(p):
        cur = None
        for ln in open(p, encoding='utf-8', errors='replace'):
            m = re.match(r'^([A-Za-z0-9_.-]+)\s*:(?!=)', ln)
            if m:
                cur = m.group(1)
                make[cur] = ''
            elif cur and ln.startswith('\t'):
                make[cur] += ln.strip() + ' && '
        sources.append('Makefile')
    return scripts, make, sources


SHELL_ENTRY = re.compile(r'^(?:check|checks|verify|validate|ci|quality)(?:[-_.][\w.-]*)?(?:\.sh)?$')


def shell_entries(root):
    """Local check scripts written as shell scripts: {relative path: commands without comments}."""
    out = {}
    for d in ('', 'scripts', 'tools', 'bin'):
        p = os.path.join(root, d)
        if not os.path.isdir(p):
            continue
        for fn in sorted(os.listdir(p)):
            fp = os.path.join(p, fn)
            if os.path.isfile(fp) and SHELL_ENTRY.match(fn) and (fn.endswith('.sh') or d):
                t = read_text(fp)
                if t is not None and (fn.endswith('.sh') or t.startswith('#!')):
                    out[os.path.join(d, fn) if d else fn] = ' && '.join(
                        ln.strip() for ln in t.splitlines() if ln.strip() and not ln.strip().startswith('#'))
    return out


def check_ci_parity(root):
    wf = sorted(x for x in os.listdir(os.path.join(root, '.github', 'workflows'))) if os.path.isdir(os.path.join(root, '.github', 'workflows')) else []
    wf = [x for x in wf if x.endswith(('.yml', '.yaml'))]
    if not wf:
        return 'N/A', 'no GitHub Actions workflows (.github/workflows); other CI platforms are not read yet', {}
    scripts, make, sources = local_scripts(root)
    ci = set()
    for f in wf:
        for c in workflow_commands(open(os.path.join(root, '.github', 'workflows', f), encoding='utf-8', errors='replace').read()):
            ci |= tokens(c, scripts)
    ci = {t for t in expand(ci, scripts) if CHECK_LIKE.search(t)}
    for t in [t for t in ci if t.startswith('make:') and t[5:] in make]:
        ci |= {x for x in tokens(make[t[5:]], scripts) if CHECK_LIKE.search(x)}
    shells = shell_entries(root)
    for c in [c for f in wf for c in workflow_commands(open(os.path.join(root, '.github', 'workflows', f), encoding='utf-8', errors='replace').read())]:
        for rel, body in shells.items():
            if rel in c:  # CI runs the shell check script: it covers what the script runs
                ci |= {t for t in expand(tokens(body, scripts), scripts) if CHECK_LIKE.search(t)}
    entries = [e for e in (next((f'script:{n}' for n in LOCAL_NAMES if n in scripts), None),
                           next((f'make:{n}' for n in LOCAL_NAMES if n in make), None)) if e] + [f'shell:{r}' for r in sorted(shells)]
    entry = ', '.join(entries) or None
    detail = {'workflows': wf, 'ci_checks': sorted(ci), 'local_entry': entries}
    if not entries:
        return 'WARN', (f'{len(ci)} checks in {len(wf)} workflows but no local check script (looked for {", ".join(LOCAL_NAMES)} '
                        f'in {", ".join(sources) or "package.json, composer.json, Makefile"}, and check / verify / ci shell scripts '
                        f'in the root, scripts/, tools/ and bin/)'), detail
    local = set()
    for e in entries:
        kind, name = e.split(':', 1)
        body = scripts.get(name, '') if kind == 'script' else make.get(name, '') if kind == 'make' else shells[name]
        local |= {t for t in expand(tokens(body, scripts) | ({e} if kind == 'script' else set()), scripts) if CHECK_LIKE.search(t)}
    detail['local_checks'] = sorted(local)
    # Calling a local entry point from CI covers everything it runs.
    ci_only = sorted(ci - local)
    local_only = sorted(local - ci - set(entries))
    detail.update(ci_only=ci_only, local_only=local_only)
    if not ci_only and not local_only:
        return 'PASS', f'CI and the local entry point ({entry}) run the same {len(local)} checks [{len(wf)} workflows]', detail
    msg = f'local entry point {entry}; {len(wf)} workflows'
    if ci_only:
        msg += f'; in CI only ({len(ci_only)}): {fmt(ci_only)}'
    if local_only:
        msg += f'; local only ({len(local_only)}): {fmt(local_only)}'
    return 'WARN', msg, detail


# ---------- CHK-LOG-SENSITIVE ----------

EMAIL = re.compile(r'\b[A-Za-z0-9._%+-]+@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})\b')  # letters-only TLD: not pkg@1.2.3
SAFE_DOMAIN = re.compile(r'(?:^|\.)(?:example\.(?:com|org|net)|example|test|invalid|localhost|local|users\.noreply\.github\.com)$', re.I)
HOME_PATH = re.compile(r'(?:/home/|/Users/|[A-Za-z]:\\Users\\)([A-Za-z0-9._-]+)')
CARD = re.compile(r'\b(?:\d{4}[ -]){3}\d{1,7}\b|\b[3-6]\d{14,15}\b')


def luhn(num):
    d = [int(c) for c in num if c.isdigit()]
    if len(set(d)) < 2:
        return False
    s = sum(x if i % 2 == 0 else (x * 2 - 9 if x * 2 > 9 else x * 2) for i, x in enumerate(reversed(d)))
    return s % 10 == 0


def check_logs(root, paths):
    files = []
    for p in paths:
        ap = os.path.join(root, p)
        if os.path.isfile(ap):
            files.append(ap)
        elif os.path.isdir(ap):
            files += [os.path.join(dp, f) for dp, _, fs in os.walk(ap) for f in fs]
    if not files:
        return 'N/A', f'no test-run logs at {", ".join(paths)}', {}
    fails, warns, n = [], [], 0
    for p in sorted(files):
        t = read_text(p)
        if t is None:
            continue
        n += 1
        rel = os.path.relpath(p, root)
        for kind, rx in SECRET_PATTERNS:
            for m in rx.finditer(t):
                fails.append(f'{rel}:{lineno(t, m.start())} {kind}')
        for m in EMAIL.finditer(t):
            if not SAFE_DOMAIN.search(m.group(1)) and not m.group(0).lower().startswith(('noreply', 'no-reply')):
                warns.append(f'{rel}:{lineno(t, m.start())} email address')
        for m in CARD.finditer(t):
            if luhn(m.group(0)):
                warns.append(f'{rel}:{lineno(t, m.start())} possible card number')
        for m in HOME_PATH.finditer(t):
            if m.group(1) not in ('runner', 'runneradmin', 'ubuntu', 'node', 'root'):
                warns.append(f'{rel}:{lineno(t, m.start())} home-directory path (OS username)')
    msg = f'{n} log files'
    if fails:
        msg += f'; {len(fails)} secret matches: {fmt(fails)}'
    if warns:
        msg += f'; {len(warns)} personal-data matches to triage: {fmt(warns, 5)}'
    return ('FAIL' if fails else 'WARN' if warns else 'PASS'), msg + ('' if fails or warns else '; no secret or personal-data pattern'), \
        {'secrets': fails, 'personal_data': warns}


# ---------- CHK-LICENSE (SEC-SUPPLY-010, D-54) ----------

LICENCE_POLICY = {  # default policy, K037 "Licence policy" section (option 2, D-54)
    'allow': ['0BSD', 'MIT', 'MIT-0', 'ISC', 'BSD-2-Clause', 'BSD-3-Clause', 'Apache-2.0', 'Apache-2.0 WITH LLVM-exception', 'Zlib',
              'BSL-1.0', 'Unlicense', 'CC0-1.0', 'BlueOak-1.0.0', 'Python-2.0', 'PSF-2.0', 'PostgreSQL', 'Unicode-3.0',
              'GPL-2.0-only WITH Classpath-exception-2.0', 'GPL-3.0-only WITH GCC-exception-3.1', 'CC-BY-4.0'],
    'review': ['MPL-2.0', 'EPL-2.0', 'CDDL-1.0', 'LGPL-2.1-only', 'LGPL-2.1-or-later', 'LGPL-3.0-only', 'LGPL-3.0-or-later', 'WTFPL'],
    'deny': ['GPL-2.0-only', 'GPL-2.0-or-later', 'GPL-3.0-only', 'GPL-3.0-or-later', 'AGPL-3.0-only', 'AGPL-3.0-or-later',
             'OSL-3.0', 'EUPL-1.2', 'CC-BY-SA-4.0'],
    'not_open_source': ['SSPL-1.0', 'BUSL-1.1', 'Elastic-2.0', 'CC-BY-NC-4.0'],
    'distribution_model': None, 'gpl_to_review': False,
}
# npm's legacy short names, read as their SPDX ID
LICENCE_ALIASES = {'GPL-2.0': 'GPL-2.0-only', 'GPL-3.0': 'GPL-3.0-only', 'LGPL-2.1': 'LGPL-2.1-only', 'LGPL-3.0': 'LGPL-3.0-only',
                   'AGPL-3.0': 'AGPL-3.0-only', 'APACHE 2.0': 'Apache-2.0', 'APACHE-2': 'Apache-2.0', 'BSD': None}
UNKNOWN_LICENCE = {'', 'NOASSERTION', 'UNKNOWN', 'UNLICENSED', 'NONE'}
RANK = {'allow': 0, 'review': 1, 'unknown': 2, 'deny': 3}
SPDX_ID = re.compile(r'^[A-Za-z0-9.+-]+(?: WITH [A-Za-z0-9.+-]+)?$')


def classify_id(lic, pol, dev):
    up = {x.upper(): x for k in ('allow', 'review', 'deny', 'not_open_source') for x in pol.get(k, [])}
    t = lic.strip()
    if t.upper() in UNKNOWN_LICENCE or t.upper().startswith('SEE LICEN') or not SPDX_ID.match(t):
        return 'unknown'
    t = LICENCE_ALIASES.get(t.upper(), LICENCE_ALIASES.get(t, t))
    if t is None:
        return 'unknown'  # an ambiguous short name such as "BSD"
    t = up.get(t.upper(), t)
    if t in pol['allow']:
        return 'allow'
    if t in pol['review']:
        return 'review'
    nonoss = t in pol.get('not_open_source', []) or re.search(r'-NC(-|$)', t, re.I)
    if nonoss:
        return 'review' if dev else 'deny'
    if t in pol['deny']:
        if dev:
            return 'allow' if re.match(r'A?GPL-', t) else 'review'
        if pol.get('distribution_model') == 'not-distributed' and pol.get('gpl_to_review') and re.match(r'GPL-', t):
            return 'review'
        return 'deny'
    return 'review'  # a valid SPDX ID not listed: any other OSI licence is reviewed (an exception form judged on its own)


def classify(expr, pol, dev):
    """allow / review / unknown / deny for an SPDX expression: OR takes the best branch, AND the worst part."""
    e = (expr or '').strip()
    if e.startswith('(') and e.endswith(')'):
        e = e[1:-1].strip()
    if re.search(r' OR ', e, re.I):
        return min((classify(x, pol, dev) for x in re.split(r' OR ', e, flags=re.I)), key=RANK.get)
    if re.search(r' AND ', e, re.I):
        return max((classify(x, pol, dev) for x in re.split(r' AND ', e, flags=re.I)), key=RANK.get)
    return classify_id(e.strip('() '), pol, dev)


def licence_inventory(root, trivy_json):
    """[(name, version, licence expression, dev, source)] from saved Trivy output or, as a fallback, the lockfiles."""
    pkgs, notes = [], []
    if trivy_json:
        data = json.load(open(trivy_json, encoding='utf-8'))
        by = {}
        for res in data.get('Results', []) or []:
            for it in res.get('Licenses', []) or []:
                if it.get('PkgName'):
                    by.setdefault(it['PkgName'], []).append(it.get('Name') or '')
        for n, lics in sorted(by.items()):
            pkgs.append((n, '', ' OR '.join(sorted(set(lics))) if len(set(lics)) > 1 else lics[0], False, 'trivy'))
        if any(len(set(v)) > 1 for v in by.values()):
            notes.append('Trivy listed several licences for some packages; read as OR, confirm in their records')
        return pkgs, notes, 'saved Trivy report (shipped set)'
    used = []
    for lock in ('package-lock.json', 'composer.lock'):
        p = os.path.join(root, lock)
        if not os.path.exists(p):
            continue
        d = json.load(open(p, encoding='utf-8'))
        used.append(lock)
        if lock == 'package-lock.json':
            for k, v in (d.get('packages') or {}).items():
                if not k or v.get('link') or 'node_modules/' not in k:
                    continue
                n = k.rsplit('node_modules/', 1)[1]
                lic = v.get('license') or ''
                if isinstance(lic, dict):
                    lic = lic.get('type', '')
                pkgs.append((n, v.get('version', ''), str(lic), bool(v.get('dev') or v.get('devOptional')), lock))
        else:
            for sect, dev in (('packages', False), ('packages-dev', True)):
                for v in d.get(sect) or []:
                    lic = v.get('license') or []
                    pkgs.append((v.get('name', '?'), v.get('version', ''), ' OR '.join(lic) if isinstance(lic, list) else str(lic), dev, lock))
    for lock in ('yarn.lock', 'pnpm-lock.yaml', 'bun.lock', 'bun.lockb', 'deno.lock'):
        if os.path.exists(os.path.join(root, lock)):
            notes.append(f'{lock}: no licence data without installed packages or a verified tool (UNVERIFIABLE, never PASS)')
    return pkgs, notes, ', '.join(used) or None


def check_licences(root, trivy_json, waiver_dirs, dep_dirs, today):
    pkgs, notes, source = licence_inventory(root, trivy_json)
    if not pkgs and not notes:
        return 'N/A', 'no package-lock.json, composer.lock or saved Trivy report (--trivy-json)', {}
    pol = dict(LICENCE_POLICY)
    pp = os.path.join(root, 'docs', 'registers', 'licence-policy.json')
    pol_src = 'KB default (option 2, D-54)'
    if os.path.exists(pp):
        pol.update({k: v for k, v in json.load(open(pp, encoding='utf-8')).items() if k in pol})
        pol_src = 'docs/registers/licence-policy.json'
    waivers, _ = load_waivers(root, waiver_dirs)
    lic_waivers = {w['id']: w for w in waivers.values() if 'SEC-SUPPLY-010' in (w.get('rule_ids') or [])}
    reviewed = {str(r.get('package', '')).lower() for _, _, r in dep_records(root, dep_dirs)
                if r and isinstance(r.get('licence_review'), dict)}
    fails, warns, inv = [], [], []
    for n, ver, lic, dev, src in pkgs:
        cls = classify(lic, pol, dev)
        item = {'package': n, 'version': ver, 'licence': lic or None, 'dev': dev, 'class': cls, 'source': src}
        inv.append(item)
        where = f"{n}{'@' + ver if ver else ''} ({lic or 'no licence'}{', dev' if dev else ''})"
        if cls == 'deny' or (cls == 'unknown' and not dev):
            cover = [w for w in lic_waivers.values() if any(sc in (n, f'{n}@{ver}') for sc in w.get('scope') or [])]
            live = [w for w in cover if str(w.get('expires_at', '9999')) >= today]
            if live:
                item['waiver'] = live[0]['id']
            elif cover:
                fails.append(f'{where}: waiver {cover[0]["id"]} expired {cover[0].get("expires_at")}')
            elif cls == 'deny':
                fails.append(f'{where}: denied licence without a waiver')
            else:
                warns.append(f'{where}: unknown licence, identify it in its K087 record')
        elif cls == 'unknown':
            warns.append(f'{where}: unknown licence')
        elif cls == 'review' and n.lower() not in reviewed:
            warns.append(f'{where}: review list, no K087 licence_review recorded')
    counts = {c: sum(1 for x in inv if x['class'] == c) for c in RANK}
    msg = (f"{len(inv)} packages from {source or 'no lockfile'} under the {pol_src}: allow {counts['allow']}, review {counts['review']}, "
           f"unknown {counts['unknown']}, deny {counts['deny']}")
    if fails:
        msg += f'; {len(fails)} failing: {fmt(fails)}'
    if warns:
        msg += f'; {len(warns)} to resolve: {fmt(warns, 5)}'
    if notes:
        msg += '; ' + '; '.join(notes)
    return ('FAIL' if fails else 'WARN' if warns or notes else 'PASS'), msg, {'inventory': inv, 'policy': pol_src}


# ---------- CHK-SRC-INVISIBLE (G9, D-77) ----------

INVISIBLE = {}
for _lo, _hi, _cls in ((0x202A, 0x202E, 'bidirectional control'), (0x2066, 0x2069, 'bidirectional control'),
                       (0x200E, 0x200F, 'bidirectional mark'), (0x061C, 0x061C, 'bidirectional mark'),
                       (0x200B, 0x200D, 'zero-width'), (0x2060, 0x2060, 'zero-width'), (0xFEFF, 0xFEFF, 'zero-width')):
    for _c in range(_lo, _hi + 1):
        INVISIBLE[chr(_c)] = _cls
INVISIBLE_RE = re.compile('[' + ''.join(INVISIBLE) + '\0]')


def invisible_in(data):
    """[(line, code point label, class)] for one file's bytes. Binary means not valid UTF-8: skipped. A BOM at byte 0 is allowed."""
    try:
        text = data.decode('utf-8')
    except UnicodeDecodeError:
        return []
    out = []
    for m in INVISIBLE_RE.finditer(text):
        if m.start() == 0 and m.group() == '\ufeff':
            continue
        ch = m.group()
        out.append((lineno(text, m.start()), 'NUL' if ch == '\0' else f'U+{ord(ch):04X}', 'NUL' if ch == '\0' else INVISIBLE[ch]))
    return out


def check_src_invisible(root):
    """CHK-SRC-INVISIBLE (D-77): tracked text files with raw bidirectional-control, zero-width or NUL characters. WARN only.
    Reports file:line and code point, never the line content. Write intended ones as escapes."""
    files, how = tracked_files(root)
    hits, n = [], 0
    for p in files:
        try:
            if not os.path.isfile(p) or os.path.islink(p) or os.path.getsize(p) > MAX_BYTES:
                continue
            with open(p, 'rb') as f:
                data = f.read()
        except OSError:
            continue
        n += 1
        rel = os.path.relpath(p, root)
        hits += [f'{rel}:{ln} {cp} ({cls})' for ln, cp, cls in invisible_in(data)]
    if hits:
        return 'WARN', f'{len(hits)} raw invisible characters: {fmt(hits)}; write intended ones as escapes (GOV-PRIN-011)', {'hits': hits}
    return 'PASS', f'{n} files from {how}: no raw bidirectional-control, zero-width or NUL characters', {'hits': []}


# ---------- run ----------

EOL_LIMIT = 2000  # changed files inspected for line endings


def check_diff_hygiene(root, diff_base):
    """CHK-DIFF-HYGIENE (D-71): mode changes and CRLF added in committed changes BASE..HEAD. WARN only.
    Committed blobs only: CRLF that core.autocrlf converts on commit never reaches a blob and is not reported."""
    if not diff_base:
        return 'N/A', 'no --diff-base: nothing to compare', {}
    summary = git(root, 'diff', '--summary', f'{diff_base}..HEAD')
    names = git(root, 'diff', '--name-only', '-z', '--diff-filter=M', f'{diff_base}..HEAD')
    if summary is None or names is None:
        return 'N/A', f'git diff {diff_base}..HEAD not available', {}
    modes = [m.group(2) + f' ({m.group(1)})' for m in re.finditer(r'^ mode change (\d+ => \d+) (.+)$', summary, re.M)]
    crlf, files = [], [f for f in names.split('\0') if f]

    def blob(rev, f):
        try:
            return subprocess.run(['git', '-C', root, 'show', f'{rev}:{f}'], capture_output=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            return None
    for f in files[:EOL_LIMIT]:
        old, new = blob(diff_base, f), blob('HEAD', f)
        if old is None or new is None or b'\0' in old[:8000] or b'\0' in new[:8000]:
            continue  # binary or unreadable
        if b'\r\n' in new and b'\r\n' not in old:
            crlf.append(f)
    msg = []
    if modes:
        msg.append(f'{len(modes)} mode changes: ' + '; '.join(modes[:10]))
    if crlf:
        msg.append(f'{len(crlf)} files gained CRLF line endings: ' + '; '.join(crlf[:10]))
    limit = f' (first {EOL_LIMIT} of {len(files)} changed files read for line endings)' if len(files) > EOL_LIMIT else ''
    if msg:
        return 'WARN', ' | '.join(msg) + ' — confirm each is intended (GOV-PRIN-014)' + limit, {'modes': modes, 'crlf': crlf}
    return 'PASS', f'{len(files)} modified files: no mode change, no CRLF added{limit}', {'modes': [], 'crlf': []}


def run(root, diff_base=None, waivers=('docs/registers/waivers',), dep_dirs=('docs/registers/dependencies',),
        logs=('docs/test-runs',), today=None, trivy_json=None):
    today = today or datetime.date.today().isoformat()
    rows, detail = [], {}
    for cid, fn in (('CHK-NEW-DEP-JUSTIFIED', lambda: check_new_deps(root, diff_base, list(dep_dirs))),
                    ('CHK-SUPPRESSION-WAIVER', lambda: check_suppressions(root, diff_base, list(waivers), today)),
                    ('CHK-CI-LOCAL-PARITY', lambda: check_ci_parity(root)),
                    ('CHK-LOG-SENSITIVE', lambda: check_logs(root, list(logs))),
                    ('CHK-DIFF-HYGIENE', lambda: check_diff_hygiene(root, diff_base)),
                    ('CHK-SRC-INVISIBLE', lambda: check_src_invisible(root)),
                    ('CHK-LICENSE', lambda: check_licences(root, trivy_json, list(waivers), list(dep_dirs), today))):
        st, msg, d = fn()
        rows.append({'check': cid, 'status': st, 'message': msg})
        detail[cid] = d
    return rows, detail


# ---------- self-test ----------

def _write(d, files):
    for rel, text in files.items():
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(text)


def _git(d, *a):
    subprocess.run(['git', '-C', d, *a], check=True, capture_output=True,
                   env={**os.environ, 'GIT_AUTHOR_NAME': 't', 'GIT_AUTHOR_EMAIL': 't@example.com',
                        'GIT_COMMITTER_NAME': 't', 'GIT_COMMITTER_EMAIL': 't@example.com'})


WF = """name: ci
on: [pull_request]
jobs:
  checks:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm ci
      - name: checks
        run: |
          npm run lint
          npm run typecheck
      - run: npm test
      - run: gitleaks detect --no-banner
"""


def _repo(d, good):
    pkg_base = {'name': 'x', 'scripts': {'lint': 'eslint .', 'typecheck': 'tsc --noEmit', 'test': 'vitest run',
                                         'check': 'npm run lint && npm run typecheck && npm test'},
                'dependencies': {'left-pad': '1.0.0'}}
    _write(d, {'package.json': json.dumps(pkg_base), '.github/workflows/ci.yml': WF,
               'tools/check-all.sh': '#!/bin/sh\nset -e\n# all local checks\nnpm run check\ngitleaks detect --no-banner\n',
               'src/a.ts': 'export const a = 1\n', 'docs/notes.md': 'one\ntwo\n',
               'docs/registers/waivers/WVR-OK-1.json': json.dumps({'id': 'WVR-OK-1', 'expires_at': '2099-01-01'}),
               'docs/registers/waivers/WVR-OLD-1.json': json.dumps({'id': 'WVR-OLD-1', 'expires_at': '2020-01-01'})})
    _git(d, 'init', '-q')
    _git(d, 'config', 'core.autocrlf', 'false')  # keep CRLF in the planted blob whatever the user's git config says
    _git(d, 'add', '-A')
    _git(d, 'commit', '-q', '-m', 'base')
    pkg = json.loads(json.dumps(pkg_base))
    pkg['dependencies']['zod'] = '3.0.0'
    pkg['devDependencies'] = {'@scope/tool': '1.0.0', 'local-lib': 'workspace:*'}
    files = {'package.json': json.dumps(pkg)}
    lock = lambda pk: json.dumps({'lockfileVersion': 3, 'packages': {'': {'name': 'x'}, **{
        f'node_modules/{n}': {'version': '1.0.0', 'license': l, **({'dev': True} if dev else {})} for n, l, dev in pk}}})
    if good:
        files['package-lock.json'] = lock([('left-pad', 'MIT', False), ('dual', '(MIT OR GPL-3.0-only)', False),
                                           ('mozilla-thing', 'MPL-2.0', False), ('gpl-tool', 'GPL-3.0-only', True)])
        files['docs/registers/dependencies/DEP-009.json'] = json.dumps({'package': 'mozilla-thing', 'licence_review': {
            'list': 'review', 'condition': 'used unmodified; notices shipped', 'reviewer': 'r', 'reviewed_at': '2026-01-01'}})
        files.update({
            'docs/registers/dependencies/zod.md': '# zod\nWhy needed: input validation. Alternatives: in-house. Licence: MIT. '
                                                  'Maintenance: active. Vulnerabilities: none (npm audit).\n',
            'docs/registers/dependencies/DEP-002.json': json.dumps({'id': 'DEP-002', 'package': '@scope/tool', 'ecosystem': 'npm', 'need': 'x',
                                                                    'alternatives': ['in-house'], 'licence': 'MIT', 'recorded_at': '2026-01-01',
                                                                    'maintenance': {'last_release': '2026-01-01', 'maintainers': 2},
                                                                    'vulnerabilities': {'checked_at': '2026-01-01', 'tool': 'npm audit', 'known': []}}),
            'src/a.ts': 'export const a = 1\n// WVR-OK-1: reviewed false positive\n// eslint-disable-next-line no-console\nconsole.log(a)\n',
            'docs/test-runs/RUN-2026-01-01-01.txt': 'ok 12 tests; user test@example.com; installed left-pad@0.0.3; ran in /home/runner/work\n',
        })
    else:
        files['package-lock.json'] = lock([('left-pad', 'MIT', False), ('copyleft-lib', 'GPL-3.0-only', False),
                                           ('waived-lib', 'AGPL-3.0-only', False), ('old-waived', 'GPL-2.0-only', False),
                                           ('mystery', 'SEE LICENSE IN LICENSE.txt', False), ('mozilla-thing', 'MPL-2.0', False),
                                           ('sspl-dev', 'SSPL-1.0', True)])
        files['docs/registers/waivers/WVR-LIC-1.json'] = json.dumps({'id': 'WVR-LIC-1', 'rule_ids': ['SEC-SUPPLY-010'],
                                                                     'scope': ['waived-lib@1.0.0'], 'expires_at': '2099-01-01'})
        files['docs/registers/waivers/WVR-LIC-2.json'] = json.dumps({'id': 'WVR-LIC-2', 'rule_ids': ['SEC-SUPPLY-010'],
                                                                     'scope': ['old-waived'], 'expires_at': '2020-01-01'})
        files.update({
            'docs/registers/dependencies/zod.md': '# zod\nWhy needed: validation.\n',
            'docs/registers/dependencies/DEP-003.json': json.dumps({'id': 'DEP-003', 'package': 'left-pad-2', 'ecosystem': 'npm'}),
            'src/a.ts': 'export const a = 1 // @ts-ignore\n/* eslint-disable */\nit.skip("x", () => {}) // WVR-OLD-1\n'
                        'test.only("y", () => {}) // WVR-NOPE-9\n',
            '.gitleaksignore': 'abc123:src/a.ts:generic-api-key:1\n',
            '.semgrep/rules.yml': 'rules:\n  - id: r\n    message: mark the line // nosemgrep: r -- <reason>\n',
            'docs/test-runs/RUN-2026-01-01-01.txt': 'login with pass' + 'word=hunter22secret for jane.doe@realmail.org\n'
                                                    'card 4111 1111 1111 1111 at /home/jdoe/app\n'
                                                    'keys ' + 'sk-' + 'ant-' + 'A' * 24 + ' and ' + 'sk-' + 'proj-' + 'B' * 24 + '\n',
        })
        pkg['scripts']['check'] = 'npm run lint'
        pkg['dependencies']['left-pad-2'] = '1.0.0'
        pkg['scripts']['format'] = 'prettier --check .'
        files['package.json'] = json.dumps(pkg)
    _write(d, files)
    if not good:  # D-77: one planted file per class
        for name, data in (('bidi.txt', 'ok\n' + 'x\u202ey\n'), ('zw.txt', 'a\nb\nc\u200bd\n'), ('nul.txt', 'text\n\0more\n'),
                           ('bom-late.txt', 'a\ufeffb\n')):
            with open(os.path.join(d, name), 'wb') as f:
                f.write(data.encode('utf-8'))
        with open(os.path.join(d, 'bin.dat'), 'wb') as f:
            f.write(b'\0\x01\xe2\x80\xae\xff')  # binary: skipped
    else:  # a BOM at byte 0 is allowed
        with open(os.path.join(d, 'bom.txt'), 'wb') as f:
            f.write(b'\xef\xbb\xbfhello\n')
    if not good:  # D-71: a mode change and CRLF added by the change
        os.chmod(os.path.join(d, 'tools/check-all.sh'), 0o755)
        with open(os.path.join(d, 'docs/notes.md'), 'wb') as f:
            f.write(b'one\r\ntwo\r\n')
    _git(d, 'add', '-A')
    _git(d, 'commit', '-q', '-m', 'change')


def self_test():
    probs = []
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    if not shutil.which('git'):
        return ['git not installed: self-test needs it']
    for rel, line, want in (('a.py', "PATTERNS = [('eslint-disable', r'eslint-disable(?:-next-line)?')]", None),
                            ('a.py', 'TEST = "it.skip(\\"x\\")"', None),
                            ('a.ts', 'run() // eslint-disable-line no-console', 'eslint-disable'),
                            ('a.ts', 'const s = "x" // @ts-ignore', 'ts-ignore'),
                            ('a.ts', 'it.skip("slow", () => {})', 'skipped test'),
                            ('.prettierignore', 'dist/', None)):
        if suppression_kind(rel, line) != want:
            probs.append(f'suppression_kind({rel!r}, {line!r}) should be {want}')
    if tokens('@lint && @stan', {'lint': 'sh tools/lint.sh', 'stan': 'phpstan analyse'}) != {'script:lint', 'script:stan'}:
        probs.append('composer @script references not read')
    with tempfile.TemporaryDirectory() as t:
        g, b = os.path.join(t, 'good'), os.path.join(t, 'bad')
        _repo(g, True)
        _repo(b, False)
        rows, det = run(g, 'HEAD~1', today='2026-11-18')
        st = {r['check']: r for r in rows}
        for c, r in st.items():
            if r['status'] != 'PASS':
                probs.append(f'good repo: {c} {r["status"]}: {r["message"]}')
        new = {x['dependency'] for x in det['CHK-NEW-DEP-JUSTIFIED'].get('new', [])}
        if new != {'zod', '@scope/tool'}:
            probs.append(f'good repo: new dependencies wrong (workspace package must be skipped): {sorted(new)}')

        rows, det = run(b, 'HEAD~1', today='2026-11-18')
        st = {r['check']: r for r in rows}
        m = st['CHK-NEW-DEP-JUSTIFIED']['message']
        if st['CHK-NEW-DEP-JUSTIFIED']['status'] != 'FAIL' or '@scope/tool' not in m or 'zod: text record, keyword check lacks' not in m \
                or 'left-pad-2: K087 record lacks id' in m or 'left-pad-2: K087 record lacks need' not in m:
            probs.append(f'bad repo: NEW-DEP: {st["CHK-NEW-DEP-JUSTIFIED"]["message"]}')
        m = st['CHK-SUPPRESSION-WAIVER']['message']
        if st['CHK-SUPPRESSION-WAIVER']['status'] != 'FAIL':
            probs.append('bad repo: SUPPRESSION not FAIL')
        for want in ('ts-ignore: no waiver ID', 'eslint-disable: no waiver ID', 'WVR-OLD-1 expired', 'WVR-NOPE-9 not in the waiver register',
                     'ignore-file entry: no waiver ID'):
            if want not in m:
                probs.append(f'bad repo: SUPPRESSION missed "{want}"')
        p = st['CHK-CI-LOCAL-PARITY']
        if p['status'] != 'WARN' or 'script:typecheck' not in p['message'] or 'script:test' not in p['message']:
            probs.append(f'bad repo: CI-PARITY should report typecheck and test as CI only: {p["message"]}')
        m = st['CHK-LOG-SENSITIVE']['message']
        if st['CHK-LOG-SENSITIVE']['status'] != 'FAIL':
            probs.append('bad repo: LOG not FAIL')
        for want in ('password assignment', 'email address', 'possible card number', 'home-directory path',
                     'Anthropic API key', 'OpenAI API key'):
            if want not in m:
                probs.append(f'bad repo: LOG missed {want}')
        if m.count('API key') != 2:
            probs.append('bad repo: LOG should report each planted API key exactly once')
        if 'A' * 24 in json.dumps(det) or 'B' * 24 in json.dumps(det):
            probs.append('bad repo: an API key value was printed')
        if any('.semgrep/' in x['location'] for x in det['CHK-SUPPRESSION-WAIVER']['suppressions']):
            probs.append('bad repo: a Semgrep rule file was counted as a suppression')
        h = st['CHK-DIFF-HYGIENE']
        if h['status'] != 'WARN' or 'tools/check-all.sh (100644 => 100755)' not in h['message'] or 'docs/notes.md' not in h['message']:
            probs.append(f'bad repo: DIFF-HYGIENE should report the mode change and the CRLF file: {h["message"]}')
        if 'hunter22' in json.dumps(det) or 'jane.doe' in json.dumps(det):
            probs.append('bad repo: a sensitive value was printed')

        m = st['CHK-LICENSE']['message']
        if st['CHK-LICENSE']['status'] != 'FAIL':
            probs.append(f'bad repo: LICENSE not FAIL: {m}')
        for want in ('copyleft-lib@1.0.0 (GPL-3.0-only): denied', 'waiver WVR-LIC-2 expired', 'mystery@1.0.0',
                     'mozilla-thing@1.0.0 (MPL-2.0): review list', 'sspl-dev@1.0.0 (SSPL-1.0, dev): review list'):
            if want not in m:
                probs.append(f'bad repo: LICENSE missed "{want}"')
        if 'waived-lib' in m:
            probs.append('bad repo: LICENSE reported a package its live waiver covers')
        for expr, dev, want in (('MIT OR GPL-3.0-only', False, 'allow'), ('MIT AND GPL-3.0-only', False, 'deny'),
                                ('GPL-2.0-only WITH Classpath-exception-2.0', False, 'allow'), ('GPL-3.0', False, 'deny'),
                                ('AGPL-3.0-only', True, 'allow'), ('CC-BY-NC-4.0', False, 'deny'), ('BSD', False, 'unknown'),
                                ('Artistic-2.0', False, 'review')):
            if classify(expr, LICENCE_POLICY, dev) != want:
                probs.append(f'classify({expr!r}, dev={dev}) should be {want}')
        m = st['CHK-SRC-INVISIBLE']['message']
        if st['CHK-SRC-INVISIBLE']['status'] != 'WARN':
            probs.append(f'bad repo: SRC-INVISIBLE not WARN: {m}')
        for want in ('bidi.txt:2 U+202E (bidirectional control)', 'zw.txt:3 U+200B (zero-width)', 'nul.txt:2 NUL (NUL)',
                     'bom-late.txt:1 U+FEFF (zero-width)'):
            if want not in m:
                probs.append(f'bad repo: SRC-INVISIBLE missed "{want}"')
        if 'bin.dat' in m or 'bom.txt' in m or 'x\u202ey' in m:
            probs.append('bad repo: SRC-INVISIBLE reported a binary file or printed line content')
        rows, _ = run(b, None, today='2026-11-18')
        st = {r['check']: r for r in rows}
        if st['CHK-DIFF-HYGIENE']['status'] != 'N/A':
            probs.append('no diff base: DIFF-HYGIENE must be N/A')
        if st['CHK-NEW-DEP-JUSTIFIED']['status'] != 'N/A' or st['CHK-SUPPRESSION-WAIVER']['status'] != 'WARN':
            probs.append('no diff base: NEW-DEP must be N/A and SUPPRESSION an inventory (WARN)')
    return probs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default='.')
    ap.add_argument('--diff-base', help='compare committed changes BASE..HEAD (NEW-DEP, SUPPRESSION)')
    ap.add_argument('--waivers', action='append', help='waiver register folder (default docs/registers/waivers)')
    ap.add_argument('--dep-records', action='append', help='dependency records folder (default docs/registers/dependencies)')
    ap.add_argument('--logs', action='append', help='test-run log file or folder (default docs/test-runs)')
    ap.add_argument('--trivy-json', help='saved `trivy fs --scanners license --format json` report of the shipped set (CHK-LICENSE)')
    ap.add_argument('--today', default=datetime.date.today().isoformat())
    ap.add_argument('--json', help='write rows and details to this file (keep it outside the repository)')
    ap.add_argument('--strict', action='store_true', help='exit 1 on any FAIL')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        probs = self_test()
        print('\n'.join(probs) if probs else 'self-test: good repository clean, every planted problem caught')
        return 1 if probs else 0
    root = os.path.abspath(a.root)
    rows, detail = run(root, a.diff_base, a.waivers or ['docs/registers/waivers'],
                       a.dep_records or ['docs/registers/dependencies'], a.logs or ['docs/test-runs'], a.today, a.trivy_json)
    print_rows(rows)
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump({'root': root, 'rows': rows, 'detail': detail}, f, indent=2)
    return 1 if a.strict and any(r['status'] == 'FAIL' for r in rows) else 0


if __name__ == '__main__':
    sys.exit(main())
