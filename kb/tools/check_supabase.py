"""Supabase project checks (K060, K100 group C; D-50): static, read-only checks of a Supabase repository.

  CHK-RLS-ENABLED        SEC-SUPA-001  tables in exposed schemas without row-level security, from the migrations
  CHK-SECDEF-INVENTORY   SEC-SUPA-005  SECURITY DEFINER functions: search_path, schema, who can execute them
  CHK-SERVICE-KEY-CLIENT SEC-SUPA-007  secret / service_role keys in tracked files, public env-var names,
                                       client files, and optional built client output
  CHK-SUPA-ADVISORS      SEC-SUPA-011  triage of saved security-advisor output (ERROR = FAIL, WARN = WARN)

Usage:
  python -I kb/tools/check_supabase.py --root REPO [--build-dir DIR ...] [--advisors-json FILE]
         [--json OUT] [--strict]
  python -I kb/tools/check_supabase.py --self-test

All checks are report-only (K100); --strict exits 1 on any FAIL. Standard library only (Python 3.11+ for
tomllib). Nothing is written to the repository, no service is started and no network is used.

The SQL analysis replays migration files in file-name order. It does not execute SQL, so statements inside
DO blocks, functions or dynamic SQL are not seen (they are counted and reported), overloaded functions are
merged by name, and function privileges assume Supabase's legacy defaults in `public` (EXECUTE for anon,
authenticated and service_role) unless the migrations change them. The advisors (lints 0013, 0028, 0029)
read the real database and are the ground truth.

To produce the advisors file (it needs the local stack or a non-production branch, so under GOV-AUTH-001
it is a dynamic test and runs only where approved):
  supabase db advisors --type security --output-format json > advisors.json
or save the output of the Supabase MCP server's get_advisors or of the Management API's advisor endpoint.
Secret values are never printed: findings name the file, line and kind only.
"""
import argparse, base64, binascii, glob, json, os, re, subprocess, sys, tempfile

try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None

DEFAULT_EXPOSED = ['public', 'graphql_public']  # Supabase CLI config template, verified 2026-11-18
LEGACY_PUBLIC_FUNC_GRANTS = {'anon', 'authenticated', 'service_role'}
MAX_BYTES = 2_000_000


# ---------- SQL reading ----------

def split_sql(text):
    """Yield (line, masked, raw) per statement. Masked: comments removed, string and dollar-quoted
    contents emptied, so keywords inside bodies and literals are never matched."""
    i, n, start, line, start_line = 0, len(text), 0, 1, 1
    out = []
    while i < n:
        c = text[i]
        if c == '\n':
            line += 1
        if text.startswith('--', i):
            j = text.find('\n', i)
            i = n if j < 0 else j
            continue
        if text.startswith('/*', i):
            depth, j = 1, i + 2
            while j < n and depth:
                if text.startswith('/*', j):
                    depth, j = depth + 1, j + 2
                elif text.startswith('*/', j):
                    depth, j = depth - 1, j + 2
                else:
                    if text[j] == '\n':
                        line += 1
                    j += 1
            if out:
                out.append(' ')
            i = j
            continue
        if c == "'":
            esc = i > 0 and text[i - 1] in 'eE' and (i < 2 or not (text[i - 2].isalnum() or text[i - 2] == '_'))
            j = i + 1
            while j < n:
                if esc and text[j] == '\\':
                    j += 2
                    continue
                if text[j] == "'":
                    if j + 1 < n and text[j + 1] == "'":
                        j += 2
                        continue
                    break
                if text[j] == '\n':
                    line += 1
                j += 1
            out.append("''")
            i = j + 1
            continue
        if c == '"':
            j = text.find('"', i + 1)
            while j >= 0 and j + 1 < n and text[j + 1] == '"':
                j = text.find('"', j + 2)
            j = n - 1 if j < 0 else j
            out.append(text[i:j + 1])
            line += text.count('\n', i, j + 1)
            i = j + 1
            continue
        if c == '$':
            m = re.match(r'\$([A-Za-z_][A-Za-z0-9_]*)?\$', text[i:])
            if m and not (i > 0 and (text[i - 1].isalnum() or text[i - 1] == '_')):
                tag = m.group(0)
                j = text.find(tag, i + len(tag))
                j = n if j < 0 else j
                line += text.count('\n', i, j)
                out.append('$$ $$')
                i = j + len(tag)
                continue
        if c == ';':
            masked = ''.join(out).strip()
            if masked:
                yield start_line, masked, text[start:i]
            out, start, start_line = [], i + 1, line
            i += 1
            continue
        if not out and c.isspace():
            start_line = line
            i += 1
            continue
        if not out:
            start_line = line
        out.append(c)
        i += 1
    masked = ''.join(out).strip()
    if masked:
        yield start_line, masked, text[start:]


IDENT = r'(?:"(?:[^"]|"")+"|[A-Za-z_][A-Za-z0-9_$]*)'
QN = rf'({IDENT}(?:\s*\.\s*{IDENT})?)'


def unquote(p):
    return p[1:-1].replace('""', '"') if p.startswith('"') else p.lower()


def qname(q, default):
    parts = [unquote(p) for p in re.findall(IDENT, q)]
    return (default, parts[0]) if len(parts) == 1 else (parts[0], parts[1])


def split_top(s):
    """Split on commas outside parentheses."""
    parts, depth, cur = [], 0, ''
    for ch in s:
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return [p.strip() for p in parts]


def strip_args(obj):
    i = obj.find('(')
    return obj if i < 0 else obj[:i]


def roles(s):
    return {unquote(r.strip()) for r in s.split(',') if r.strip()}


def exposed_schemas(root):
    p = os.path.join(root, 'supabase', 'config.toml')
    if not os.path.exists(p) or tomllib is None:
        return list(DEFAULT_EXPOSED), 'default (no supabase/config.toml)' if not os.path.exists(p) else 'default (tomllib missing)'
    with open(p, 'rb') as f:
        try:
            cfg = tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            return list(DEFAULT_EXPOSED), f'default (config.toml unreadable: {e})'
    api = cfg.get('api', {})
    if api.get('enabled') is False:
        return [], 'Data API disabled in config.toml'
    return [s.lower() for s in api.get('schemas', DEFAULT_EXPOSED)], 'supabase/config.toml [api].schemas'


def migration_files(root):
    mig = sorted(glob.glob(os.path.join(root, 'supabase', 'migrations', '*.sql')))
    if mig:
        return mig, 'supabase/migrations'
    sch = sorted(glob.glob(os.path.join(root, 'supabase', 'schemas', '**', '*.sql'), recursive=True))
    return sch, 'supabase/schemas' if sch else None


class Model:
    """Replays DDL: tables with their RLS state, functions with SECURITY DEFINER state and EXECUTE grants."""

    def __init__(self):
        self.tables = {}   # (schema, name) -> {'rls': bool, 'where': 'file:line'}
        self.funcs = {}    # (schema, name) -> {'secdef', 'search_path', 'grants': set, 'where'}
        self.default_schema = 'public'
        self.glob_defaults = {'public'}                       # built-in: EXECUTE to PUBLIC on new functions
        self.schema_defaults = {'public': set(LEGACY_PUBLIC_FUNC_GRANTS)}
        self.unseen = 0                                       # DO blocks with DDL the replay cannot see

    def new_func_grants(self, schema):
        return set(self.glob_defaults) | self.schema_defaults.get(schema, set())

    def apply(self, masked, raw, where):
        s = re.sub(r'\s+', ' ', masked).strip()
        I = re.I
        if re.match(r'^DO\b', s, I) and re.search(r'create\s+table|row\s+level\s+security|security\s+definer', raw, I):
            self.unseen += 1
            return
        m = re.match(r'^SET\s+(?:LOCAL\s+|SESSION\s+)?search_path\s*(?:=|TO)\s*' + QN, s, I)
        if m:
            self.default_schema = qname(m.group(1), 'public')[1]
            return
        m = re.match(r'^CREATE\s+(?:(?:GLOBAL|LOCAL)\s+)?(?:(TEMP|TEMPORARY|UNLOGGED)\s+)?TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?' + QN, s, I)
        if m:
            if (m.group(1) or '').upper() not in ('TEMP', 'TEMPORARY'):
                self.tables.setdefault(qname(m.group(2), self.default_schema), {'rls': False, 'where': where})
            return
        m = re.match(r'^ALTER\s+TABLE\s+(?:IF\s+EXISTS\s+)?(?:ONLY\s+)?' + QN + r'\s*(.*)$', s, I)
        if m:
            key, rest = qname(m.group(1), self.default_schema), m.group(2)
            t = self.tables.get(key)
            if t is None:
                return
            if re.search(r'\bENABLE\s+ROW\s+LEVEL\s+SECURITY\b', rest, I):
                t['rls'] = True
            if re.search(r'\bDISABLE\s+ROW\s+LEVEL\s+SECURITY\b', rest, I):
                t['rls'] = False
            r = re.match(r'^RENAME\s+TO\s+' + QN, rest, I)
            if r:
                self.tables[(key[0], qname(r.group(1), key[0])[1])] = self.tables.pop(key)
            r = re.match(r'^SET\s+SCHEMA\s+' + QN, rest, I)
            if r:
                self.tables[(qname(r.group(1), key[0])[1], key[1])] = self.tables.pop(key)
            return
        m = re.match(r'^DROP\s+TABLE\s+(?:IF\s+EXISTS\s+)?(.+?)(?:\s+(?:CASCADE|RESTRICT))?$', s, I)
        if m:
            for obj in split_top(m.group(1)):
                self.tables.pop(qname(obj, self.default_schema), None)
            return
        m = re.match(r'^CREATE\s+(?:OR\s+REPLACE\s+)?FUNCTION\s+' + QN, s, I)
        if m:
            key = qname(m.group(1), self.default_schema)
            f = self.funcs.get(key)
            if f is None:
                f = self.funcs[key] = {'grants': self.new_func_grants(key[0])}
            f.update(secdef=bool(re.search(r'\bSECURITY\s+DEFINER\b', s, I)),
                     search_path=bool(re.search(r'\bSET\s+search_path\b', s, I)), where=where)
            return
        m = re.match(r'^ALTER\s+FUNCTION\s+' + QN + r'\s*(\((?:[^()]|\([^()]*\))*\))?\s*(.*)$', s, I)
        if m:
            key, rest = qname(m.group(1), self.default_schema), m.group(3)
            f = self.funcs.get(key)
            if f is None:
                return
            if re.search(r'\bSECURITY\s+DEFINER\b', rest, I):
                f['secdef'] = True
            if re.search(r'\bSECURITY\s+INVOKER\b', rest, I):
                f['secdef'] = False
            if re.search(r'\bSET\s+search_path\b', rest, I):
                f['search_path'] = True
            if re.search(r'\bRESET\s+(?:search_path|ALL)\b', rest, I):
                f['search_path'] = False
            r = re.match(r'^RENAME\s+TO\s+' + QN, rest, I)
            if r:
                self.funcs[(key[0], qname(r.group(1), key[0])[1])] = self.funcs.pop(key)
            r = re.match(r'^SET\s+SCHEMA\s+' + QN, rest, I)
            if r:
                self.funcs[(qname(r.group(1), key[0])[1], key[1])] = self.funcs.pop(key)
            return
        m = re.match(r'^DROP\s+FUNCTION\s+(?:IF\s+EXISTS\s+)?(.+?)(?:\s+(?:CASCADE|RESTRICT))?$', s, I)
        if m:
            for obj in split_top(m.group(1)):
                self.funcs.pop(qname(strip_args(obj), self.default_schema), None)
            return
        m = re.match(r'^ALTER\s+DEFAULT\s+PRIVILEGES\s+(?:FOR\s+(?:ROLE|USER)\s+(.+?)\s+)?(?:IN\s+SCHEMA\s+(.+?)\s+)?'
                     r'(GRANT|REVOKE)\s+(?:GRANT\s+OPTION\s+FOR\s+)?(.+?)\s+ON\s+(?:FUNCTIONS|ROUTINES)\s+(?:TO|FROM)\s+(.+?)'
                     r'(?:\s+(?:CASCADE|RESTRICT|WITH\s+GRANT\s+OPTION))?$', s, I)
        if m:
            if m.group(1) and 'postgres' not in roles(m.group(1)):
                return  # defaults for another creator role do not apply to migrations run as postgres
            if not re.search(r'\b(EXECUTE|ALL)\b', m.group(4), I):
                return
            rs, grant = roles(m.group(5)), m.group(3).upper() == 'GRANT'
            targets = [self.glob_defaults] if not m.group(2) else \
                [self.schema_defaults.setdefault(unquote(x.strip()), set()) for x in m.group(2).split(',')]
            for t in targets:
                # Per-schema defaults only add to the global ones: revoking PUBLIC IN SCHEMA has no effect.
                (t.update if grant else t.difference_update)(rs)
            return
        m = re.match(r'^(GRANT|REVOKE)\s+(?:GRANT\s+OPTION\s+FOR\s+)?(.+?)\s+ON\s+(.+?)\s+(?:TO|FROM)\s+(.+?)'
                     r'(?:\s+(?:CASCADE|RESTRICT|WITH\s+GRANT\s+OPTION|GRANTED\s+BY\s+\S+))*$', s, I)
        if m and re.search(r'\b(EXECUTE|ALL)\b', m.group(2), I):
            obj, rs, grant = m.group(3), roles(m.group(4)), m.group(1).upper() == 'GRANT'
            a = re.match(r'^ALL\s+(?:FUNCTIONS|ROUTINES)\s+IN\s+SCHEMA\s+(.+)$', obj, I)
            if a:
                schemas = {unquote(x.strip()) for x in a.group(1).split(',')}
                hit = [f for k, f in self.funcs.items() if k[0] in schemas]
            else:
                o = re.match(r'^(?:FUNCTION|ROUTINE)\s+(.+)$', obj, I)
                if not o:
                    return
                hit = [self.funcs[k] for k in (qname(strip_args(x), self.default_schema) for x in split_top(o.group(1)))
                       if k in self.funcs]
            for f in hit:
                (f['grants'].update if grant else f['grants'].difference_update)(rs)


def replay(root):
    files, src = migration_files(root)
    model = Model()
    for p in files:
        rel = os.path.relpath(p, root)
        with open(p, encoding='utf-8', errors='replace') as fh:
            text = fh.read()
        for line, masked, raw in split_sql(text):
            model.apply(masked, raw, f'{rel}:{line}')
    return model, files, src


# ---------- key exposure ----------

SECRET_KEY = re.compile(r'\bsb_secret_[A-Za-z0-9_-]{20,}')
JWT = re.compile(r'\beyJ[A-Za-z0-9_-]{8,}\.(eyJ[A-Za-z0-9_-]{8,})\.[A-Za-z0-9_-]{8,}')
PUBLIC_ENV = re.compile(r'\b(?:NEXT_PUBLIC|VITE|EXPO_PUBLIC|REACT_APP|NUXT_PUBLIC|PUBLIC|GATSBY)_[A-Z0-9_]*(?:SERVICE_ROLE|SECRET)[A-Z0-9_]*\b')
SERVER_KEY_REF = re.compile(r'\b(?:SUPABASE_SERVICE_ROLE_KEY|SERVICE_ROLE_KEY|SUPABASE_SECRET_KEYS?|SB_SECRET_KEY)\b|[\'"]service_role[\'"]')
USE_CLIENT = re.compile(r'^\s*[\'"]use client[\'"]')


def jwt_role(payload):
    try:
        data = json.loads(base64.urlsafe_b64decode(payload + '=' * (-len(payload) % 4)))
    except (binascii.Error, ValueError, UnicodeDecodeError):
        return None, None
    return (data.get('role'), data.get('iss')) if isinstance(data, dict) else (None, None)


def tracked_files(root):
    try:
        out = subprocess.run(['git', '-C', root, 'ls-files', '-z'], capture_output=True, check=True).stdout
        return [os.path.join(root, p) for p in out.decode('utf-8', 'replace').split('\0') if p], 'git ls-files'
    except (OSError, subprocess.CalledProcessError):
        files = []
        for d, dirs, fs in os.walk(root):
            dirs[:] = [x for x in dirs if x not in ('.git', 'node_modules')]
            files += [os.path.join(d, f) for f in fs]
        return files, 'directory walk (not a git repository)'


def read_text(p):
    try:
        if os.path.getsize(p) > MAX_BYTES:
            return None
        with open(p, 'rb') as f:
            b = f.read()
    except OSError:
        return None
    return None if b'\0' in b[:1024] else b.decode('utf-8', 'replace')


def lineno(text, pos):
    return text.count('\n', 0, pos) + 1


def key_literals(text, rel):
    """Secret-key literals and service_role JWTs. Returns (fails, warns)."""
    fails, warns = [], []
    for m in SECRET_KEY.finditer(text):
        fails.append(f'{rel}:{lineno(text, m.start())} secret key literal (sb_secret_)')
    for m in JWT.finditer(text):
        role, iss = jwt_role(m.group(1))
        if role == 'service_role':
            loc = f'{rel}:{lineno(text, m.start())}'
            if iss == 'supabase-demo':
                warns.append(f'{loc} local-development service_role JWT (supabase-demo issuer; public, not a production key)')
            else:
                fails.append(f'{loc} service_role JWT')
    return fails, warns


def key_exposure(root, build_dirs):
    files, how = tracked_files(root)
    fails, warns, scanned = [], [], 0
    for p in files:
        text = read_text(p)
        if text is None:
            continue
        scanned += 1
        rel = os.path.relpath(p, root)
        f, w = key_literals(text, rel)
        fails += f
        warns += w
        for m in PUBLIC_ENV.finditer(text):
            fails.append(f'{rel}:{lineno(text, m.start())} public env var named as a secret ({m.group(0)})')
        head = text.split('\n', 5)[:5]
        client = any(USE_CLIENT.match(h) for h in head) or \
            (re.search(r'(^|/)public/', rel.replace(os.sep, '/')) and rel.endswith(('.js', '.mjs', '.html')))
        if client:
            for m in SERVER_KEY_REF.finditer(text):
                fails.append(f'{rel}:{lineno(text, m.start())} client file references a server key ({m.group(0).strip(chr(39) + chr(34))})')
    built = 0
    for d in build_dirs:
        for dp, _, fs in os.walk(d):
            for fn in fs:
                p = os.path.join(dp, fn)
                text = read_text(p)
                if text is None:
                    continue
                built += 1
                f, w = key_literals(text, os.path.relpath(p, root) if p.startswith(root) else p)
                fails += f
                warns += w
    return fails, warns, f'{scanned} files ({how})' + (f', {built} built files' if build_dirs else '')


# ---------- advisors ----------

def advisors(path):
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    if isinstance(data, dict):
        data = data.get('lints') or data.get('result') or data.get('data') or []
    lints = [x for x in data if isinstance(x, dict) and 'level' in x]
    sec = [x for x in lints if not x.get('categories') or 'SECURITY' in [str(c).upper() for c in x['categories']]]
    return sec


# ---------- run ----------

def fmt(items, k=10):
    return '; '.join(items[:k]) + (f'; … {len(items) - k} more' if len(items) > k else '')


def run(root, build_dirs=(), advisors_json=None):
    rows, detail = [], {}
    add = lambda c, s, m: rows.append({'check': c, 'status': s, 'message': m})
    exposed, exp_src = exposed_schemas(root)
    model, files, src = replay(root)
    detail['exposed_schemas'] = {'schemas': exposed, 'source': exp_src}
    note = f' {model.unseen} DO block(s) with DDL not analysed.' if model.unseen else ''

    if not files:
        add('CHK-RLS-ENABLED', 'N/A', 'no supabase/migrations or supabase/schemas SQL files')
        add('CHK-SECDEF-INVENTORY', 'N/A', 'no supabase/migrations or supabase/schemas SQL files')
    else:
        exp_tables = {k: v for k, v in model.tables.items() if k[0] in exposed}
        missing = sorted(f'{k[0]}.{k[1]} ({v["where"]})' for k, v in exp_tables.items() if not v['rls'])
        detail['tables'] = [{'table': f'{k[0]}.{k[1]}', 'exposed': k[0] in exposed, 'rls': v['rls'], 'created': v['where']}
                            for k, v in sorted(model.tables.items())]
        add('CHK-RLS-ENABLED', 'FAIL' if missing else 'PASS',
            (f'{len(missing)} of {len(exp_tables)} tables in exposed schemas ({", ".join(exposed) or "none"}) without RLS: {fmt(missing)}'
             if missing else f'{len(exp_tables)} tables in exposed schemas ({", ".join(exposed) or "none"}), all with RLS')
            + f' [{len(files)} files from {src}].{note}')

        inv, bad, warn = [], [], []
        for k, f in sorted(model.funcs.items()):
            if not f.get('secdef'):
                continue
            g = f['grants']
            item = {'function': f'{k[0]}.{k[1]}', 'defined': f['where'], 'exposed_schema': k[0] in exposed,
                    'search_path_set': f['search_path'], 'anon_can_execute': bool(g & {'public', 'anon'}),
                    'authenticated_can_execute': bool(g & {'public', 'authenticated'}), 'execute_grants': sorted(g)}
            inv.append(item)
            name = f"{item['function']} ({f['where']})"
            if not f['search_path']:
                bad.append(f'{name}: search_path not set')
            if item['anon_can_execute']:
                bad.append(f'{name}: executable by ' + ('PUBLIC' if 'public' in g else 'anon'))
            elif item['exposed_schema'] and item['authenticated_can_execute']:
                warn.append(f'{name}: callable as RPC by signed-in users; confirm it is meant to be and checks the caller')
        detail['security_definer_functions'] = inv
        st = 'FAIL' if bad else 'WARN' if warn else 'PASS'
        add('CHK-SECDEF-INVENTORY', st,
            f'{len(inv)} SECURITY DEFINER functions' + (f'; {len(bad)} problems: {fmt(bad)}' if bad else '')
            + (f'; {len(warn)} to confirm: {fmt(warn, 5)}' if warn else '')
            + '. Privileges assume Supabase legacy defaults in public unless migrations change them.' + note)

    fails, warns, scope = key_exposure(root, build_dirs)
    detail['key_exposure'] = {'fail': fails, 'warn': warns}
    add('CHK-SERVICE-KEY-CLIENT', 'FAIL' if fails else 'WARN' if warns else 'PASS',
        (f'{len(fails)} exposures: {fmt(fails)}' if fails else 'no secret or service_role key in client-reachable places')
        + (f'; {len(warns)} to confirm: {fmt(warns, 5)}' if warns else '') + f' [{scope}]')

    if not advisors_json:
        add('CHK-SUPA-ADVISORS', 'N/A', 'no advisors output given (--advisors-json); producing it needs the local stack '
            'or a non-production branch, a dynamic test under GOV-AUTH-001')
    else:
        lints = advisors(advisors_json)
        by = {}
        for x in lints:
            by.setdefault(x['level'].upper(), []).append(x.get('name', '?'))
        count = lambda lv: ', '.join(f'{n} ×{by[lv].count(n)}' for n in sorted(set(by.get(lv, []))))
        detail['advisors'] = [{k: x.get(k) for k in ('name', 'level', 'title', 'detail', 'cache_key')} for x in lints]
        st = 'FAIL' if by.get('ERROR') else 'WARN' if by.get('WARN') else 'PASS'
        add('CHK-SUPA-ADVISORS', st, f'{len(lints)} security lints: ERROR {len(by.get("ERROR", []))} ({count("ERROR") or "-"}); '
            f'WARN {len(by.get("WARN", []))} ({count("WARN") or "-"}); INFO {len(by.get("INFO", []))}')
    return rows, detail


def print_rows(rows):
    for r in rows:
        print(f"[{r['status']:<4}] {r['check']} (report-only): {r['message']}")
    c = {s: sum(1 for r in rows if r['status'] == s) for s in ('PASS', 'FAIL', 'WARN', 'N/A')}
    print(f"\nSummary: {c['PASS']} pass, {c['FAIL']} fail, {c['WARN']} warn, {c['N/A']} n/a")


# ---------- self-test ----------

def _jwt(payload):
    enc = lambda d: base64.urlsafe_b64encode(json.dumps(d).encode()).decode().rstrip('=')
    return '.'.join([enc({'alg': 'HS256', 'typ': 'JWT'}), enc(payload), 'c2lnbmF0dXJlLXBsYWNlaG9sZGVy'])


def _repo(d, files):
    for rel, text in files.items():
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(text)


GOOD_SQL = """
-- a comment mentioning create table ignored_in_comment (x int);
create table public.profiles (id uuid primary key, note text default 'security definer; create table x');
alter table public.profiles enable row level security;
create table "Public_Data"."Mixed" (id int);
create table private.audit (id int);
create table public.tmp_t (id int);
drop table public.tmp_t;
alter default privileges revoke execute on functions from public;
alter default privileges in schema public revoke execute on functions from anon, authenticated;
create function private.do_admin() returns void language plpgsql security definer set search_path = '' as $$
begin
  execute 'create table should_not_count (x int)';
end $$;
create or replace function public.rpc_ok(p_id uuid) returns int
language sql security definer set search_path = '' as $body$ select 1; $body$;
grant execute on function public.rpc_ok(uuid) to authenticated;
create function public.invoker_fn() returns int language sql as $$ select 1 $$;
"""
BAD_SQL = """
create table public.orders (id int);
create table public.items (id int);
alter table public.items enable row level security;
alter table public.items disable row level security;
create table public.old_name (id int);
alter table public.old_name rename to new_name;
create function public.leaky() returns void language plpgsql as $$ begin null; end $$ security definer;
create function private.hidden() returns void language sql security definer set search_path = '' as $$ select 1 $$;
alter default privileges in schema private revoke execute on functions from public;
"""


def self_test():
    probs = []
    with tempfile.TemporaryDirectory() as t:
        good, bad = os.path.join(t, 'good'), os.path.join(t, 'bad')
        _repo(good, {
            'supabase/config.toml': '[api]\nschemas = ["public", "graphql_public"]\n',
            'supabase/migrations/20260101000000_init.sql': GOOD_SQL,
            'app/page.tsx': "'use client'\nconst url = process.env.NEXT_PUBLIC_SUPABASE_URL\n",
            'app/server.ts': 'const k = process.env.SUPABASE_SERVICE_ROLE_KEY\n',
            'supabase/seed.env': 'SERVICE_ROLE_KEY=' + _jwt({'iss': 'supabase-demo', 'role': 'service_role'}) + '\n',
        })
        bad_files = {
            'supabase/config.toml': '[api]\nschemas = ["public"]\n',
            'supabase/migrations/20260101000000_init.sql': BAD_SQL,
            'app/client.tsx': '"use client"\nconst k = process.env.SUPABASE_SERVICE_ROLE_KEY\n',
            '.env.example': 'NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY=\n',
            'lib/keys.ts': 'const k = "sb_secret_' + 'A' * 24 + '"\nconst j = "' + _jwt({'iss': 'supabase', 'role': 'service_role'}) + '"\n',
        }
        _repo(bad, bad_files)
        adv = os.path.join(t, 'advisors.json')
        with open(adv, 'w') as f:
            json.dump({'lints': [{'name': 'rls_disabled_in_public', 'level': 'ERROR', 'categories': ['SECURITY']},
                                 {'name': 'function_search_path_mutable', 'level': 'WARN', 'categories': ['SECURITY']},
                                 {'name': 'unindexed_foreign_keys', 'level': 'INFO', 'categories': ['PERFORMANCE']}]}, f)
        clean = os.path.join(t, 'adv-clean.json')
        with open(clean, 'w') as f:
            json.dump([], f)

        rows, det = run(good, advisors_json=clean)
        st = {r['check']: r for r in rows}
        for c in ('CHK-RLS-ENABLED', 'CHK-SUPA-ADVISORS'):
            if st[c]['status'] != 'PASS':
                probs.append(f'good repo: {c} {st[c]["status"]}: {st[c]["message"]}')
        if st['CHK-SECDEF-INVENTORY']['status'] != 'WARN' or 'rpc_ok' not in st['CHK-SECDEF-INVENTORY']['message']:
            probs.append(f'good repo: CHK-SECDEF-INVENTORY should WARN on public.rpc_ok only: {st["CHK-SECDEF-INVENTORY"]["message"]}')
        if st['CHK-SERVICE-KEY-CLIENT']['status'] != 'WARN' or 'supabase-demo' not in st['CHK-SERVICE-KEY-CLIENT']['message']:
            probs.append(f'good repo: CHK-SERVICE-KEY-CLIENT should only WARN on the demo key: {st["CHK-SERVICE-KEY-CLIENT"]["message"]}')
        names = {x['table'] for x in det['tables']}
        if names != {'public.profiles', 'Public_Data.Mixed', 'private.audit'}:
            probs.append(f'good repo: table replay wrong: {sorted(names)}')
        fn = {x['function']: x for x in det['security_definer_functions']}
        if set(fn) != {'private.do_admin', 'public.rpc_ok'} or fn['private.do_admin']['anon_can_execute']:
            probs.append(f'good repo: function replay wrong: {fn}')

        rows, det = run(bad, advisors_json=adv)
        st = {r['check']: r for r in rows}
        for c in ('CHK-RLS-ENABLED', 'CHK-SECDEF-INVENTORY', 'CHK-SERVICE-KEY-CLIENT', 'CHK-SUPA-ADVISORS'):
            if st[c]['status'] != 'FAIL':
                probs.append(f'bad repo: {c} not FAIL: {st[c]["message"]}')
        m = st['CHK-RLS-ENABLED']['message']
        for t_ in ('public.orders', 'public.items', 'public.new_name'):
            if t_ not in m:
                probs.append(f'bad repo: RLS miss {t_}')
        m = st['CHK-SECDEF-INVENTORY']['message']
        if 'public.leaky' not in m or 'search_path not set' not in m or 'private.hidden' not in m:
            probs.append(f'bad repo: SECDEF misses (leaky without search_path; hidden still PUBLIC after per-schema revoke): {m}')
        m = st['CHK-SERVICE-KEY-CLIENT']['message']
        for kind in ('secret key literal', 'service_role JWT', 'public env var', 'client file references'):
            if kind not in m:
                probs.append(f'bad repo: key exposure miss: {kind}')
        if 'A' * 24 in json.dumps(det) or _jwt({'iss': 'supabase', 'role': 'service_role'}) in json.dumps(det):
            probs.append('bad repo: a secret value was printed')
        if 'unindexed_foreign_keys' in st['CHK-SUPA-ADVISORS']['message']:
            probs.append('advisors: non-security lint counted')
    return probs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--root', default='.')
    ap.add_argument('--build-dir', action='append', default=[], help='built client output to scan, e.g. .next/static')
    ap.add_argument('--advisors-json')
    ap.add_argument('--json', help='write rows and the inventories to this file (keep it outside the repository)')
    ap.add_argument('--strict', action='store_true', help='exit 1 on any FAIL')
    ap.add_argument('--self-test', action='store_true')
    a = ap.parse_args()
    if a.self_test:
        probs = self_test()
        print('\n'.join(probs) if probs else 'self-test: good repository clean, every planted problem caught')
        return 1 if probs else 0
    root = os.path.abspath(a.root)
    rows, detail = run(root, [os.path.abspath(d) for d in a.build_dir], a.advisors_json)
    print_rows(rows)
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump({'root': root, 'rows': rows, 'detail': detail}, f, indent=2)
    return 1 if a.strict and any(r['status'] == 'FAIL' for r in rows) else 0


if __name__ == '__main__':
    sys.exit(main())
