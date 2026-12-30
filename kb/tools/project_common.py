"""Helpers shared by the project checks (K100 group C): check_supabase.py and check_project.py.
SECRET_PATTERNS is also the one pattern list for harness_note.py and check_outputs.py's fallback (D-69).

Read-only: list a repository's files, read text safely, run git read commands, print report rows.
Standard library only.
"""
import os, re, subprocess

MAX_BYTES = 2_000_000
SKIP_DIRS = {'.git', 'node_modules', 'vendor'}
# What people keep as proof. Under docs/ it is a document. Programs, .html, .yml and .json there are not:
# a documentation website may use them. In a register folder, data files are records too.
EVIDENCE_TYPES = ('.txt', '.log', '.csv', '.tsv', '.pdf', '.har', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.svg', '.mp4', '.webm')
BUILD_FILES = re.compile(r'(?:^|/)(?:requirements|constraints|cmakelists)[^/]*\.txt$')  # .txt files that a program is built from
RECORD_TYPES = (*EVIDENCE_TYPES, '.json', '.jsonl', '.xml', '.yml', '.yaml', '.html', '.zip', '.gz', '.diff', '.patch')


def is_record(path, registers='docs/registers'):
    """Evidence under the top-level docs/ folder, or a data file in the register folder."""
    path = path.lower()
    return (path.startswith('docs/') and path.endswith(EVIDENCE_TYPES) and not BUILD_FILES.search(path)) or (
        path.startswith(registers.lower().rstrip('/') + '/') and path.endswith(RECORD_TYPES))

# High-signal secret patterns (no generic entropy rules). The private-key header is split so this file
# never contains the literal string.
SECRET_PATTERNS = [
    ('private key', re.compile('-----BEGIN (?:RSA |EC |OPENSSH |DSA )?' + 'PRIV' + 'ATE KEY-----')),
    ('AWS access key', re.compile(r'\bAKIA[0-9A-Z]{16}\b')),
    ('GitHub token', re.compile(r'\bgh[pousr]_[A-Za-z0-9]{36,}\b')),
    ('Slack token', re.compile(r'\bxox[abposr]-[A-Za-z0-9-]{10,}\b')),
    ('Supabase secret key', re.compile(r'\bsb_secret_[A-Za-z0-9_-]{20,}')),
    ('Anthropic API key', re.compile(r'\bsk-ant-[A-Za-z0-9_-]{20,}')),  # D-69; format not verified against vendor docs
    ('OpenAI API key', re.compile(r'\bsk-(?!ant-)(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}')),  # D-69; same; sk-ant- is Anthropic's
    ('JWT', re.compile(r'\beyJ[A-Za-z0-9_-]{8,}\.(eyJ[A-Za-z0-9_-]{8,})\.[A-Za-z0-9_-]{8,}')),
    ('bearer token', re.compile(r'\bBearer\s+[A-Za-z0-9._~+/-]{20,}=*')),
    ('password assignment', re.compile(r'(?i)\b(?:password|passwd|pwd)\s*[:=]\s*["\']?(?!\*{3}|<|\$\{|\[REDACTED)[^\s"\']{6,}')),
]


CATALOG_COLS = ['ID', 'Entry', 'Type', 'Edition', 'Status', 'Verified on', 'Use', 'Applies when', 'Assessed by', 'Official page']


def compliance_catalog(k110_text):
    """Rows of the K110 compliance catalog as dicts keyed by CATALOG_COLS; [] when the section or its header is missing."""
    sect = k110_text.split('\n## Compliance catalog', 1)[-1].split('\n## ', 1)[0] if '\n## Compliance catalog' in k110_text else ''
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in sect.splitlines() if l.startswith('|')]
    if not rows or rows[0] != CATALOG_COLS:
        return []
    return [dict(zip(CATALOG_COLS, r + [''] * len(CATALOG_COLS))) for r in rows[2:]]


def git(root, *args):
    """Output of a read-only git command, or None if git or the revision is not available."""
    try:
        return subprocess.run(['git', '-C', root, *args], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
    except (OSError, subprocess.CalledProcessError):
        return None


def tracked_files(root):
    out = git(root, 'ls-files', '-z')
    if out is not None:
        return [os.path.join(root, p) for p in out.split('\0') if p], 'git ls-files'
    files = []
    for d, dirs, fs in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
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


def fmt(items, k=10):
    return '; '.join(items[:k]) + (f'; … {len(items) - k} more' if len(items) > k else '')


def print_rows(rows):
    for r in rows:
        print(f"[{r['status']:<4}] {r['check']} (report-only): {r['message']}")
    c = {s: sum(1 for r in rows if r['status'] == s) for s in ('PASS', 'FAIL', 'WARN', 'N/A')}
    print(f"\nSummary: {c['PASS']} pass, {c['FAIL']} fail, {c['WARN']} warn, {c['N/A']} n/a")
