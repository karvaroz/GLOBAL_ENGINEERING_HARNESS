"""Generate agent instruction files (AGENTS.md, CLAUDE.md) from the KB.

D-06 / AI-INSTR-001: AGENTS.md is the canonical, tool-neutral file; CLAUDE.md is a thin
adapter that imports it. The generated blocks are never edited by hand. Output is deterministic:
the same KB always produces the same bytes (no timestamps; the fingerprint is a content hash).

Generated content sits between BEGIN/END markers. If a target file already exists, only the
marked block is replaced; a file without markers keeps its content and gets the block appended
(AI-INSTR-002: integrate with an existing instruction file instead of replacing it).

Usage:
  python -I kb/tools/gen_adapters.py --out DIR [--kb-ref TEXT] [--kb-path PATH]   write/merge DIR/AGENTS.md and DIR/CLAUDE.md
  python -I kb/tools/gen_adapters.py --global --kb-path ABS_KB --out DIR   write DIR/AGENTS.md as the installed global variant
                                                                            (absolute KB path in the intro and the playbook table; no CLAUDE.md)
  python -I kb/tools/gen_adapters.py --check DIR [--kb-ref TEXT] [--kb-path PATH]  exit 1 if DIR differs from a fresh generation
  python -I kb/tools/gen_adapters.py --stale DIR   one line if the rules in DIR/AGENTS.md are not the current ones, or a harness
                                                    file they name does not exist, or they cannot be compared; nothing otherwise. Writes nothing, exits 0

A CLAUDE.md that has no generated block and already points to AGENTS.md is the project's own adapter: --out leaves
it as it is and --check does not report it (AI-INSTR-002, D-71).
Standard library only.
"""
import argparse, contextlib, hashlib, io, json, os, re, subprocess, sys, tempfile
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # sibling helpers; -I does not add it
from project_common import MAX_BYTES, git
KB = os.path.dirname(HERE)
BEGIN = '<!-- BEGIN GENERATED: engineering-harness adapter. Do not edit inside this block (AI-INSTR-001). Regenerate with kb/tools/gen_adapters.py. -->'
END = '<!-- END GENERATED: engineering-harness adapter -->'
RULE_HDR = re.compile(r'^### ([A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-[0-9]{3}) · (MUST|SHOULD|MAY)\s*$', re.M)
DEFAULT_KB_REF = 'the Global Engineering Harness knowledge base (`kb/`)'


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def catalog():
    c = json.loads(read(os.path.join(KB, '00-meta', 'catalog.json')))
    return {d['id']: d for d in c['documents']}


def rules_of(path):
    """Return [(id, level, statement, status)] in document order, from the ## Rules section."""
    text = read(os.path.join(KB, path))
    body = text.split('\n## Rules', 1)[1] if '\n## Rules' in text else ''
    heads = list(RULE_HDR.finditer(body))
    out = []
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(body)
        block = body[m.end():end]
        # statement = text before the first field bullet; stop at any sub-heading
        stmt = re.split(r'^- \*\*Concepts:\*\*', block, maxsplit=1, flags=re.M)[0]
        stmt = re.split(r'^#{2,3} ', stmt, maxsplit=1, flags=re.M)[0].strip()
        st = re.search(r'^- \*\*Status:\*\* (\w+)', block, re.M)
        out.append((m.group(1), m.group(2), stmt, st.group(1) if st else ''))
    return out


def loading_steps(docs, kid):
    text = read(os.path.join(KB, docs[kid]['path']))
    m = re.search(r'## How agents load context\n\n(.*?)\n\n## ', text, re.S)
    if not m:
        sys.exit(f'{kid}: section "How agents load context" not found')
    return m.group(1).strip()


def playbook_index(docs, kb_path):
    rows = []
    for kid in sorted(docs):
        d = docs[kid]
        if d.get('layer') != 'playbook' or d.get('status') != 'written':
            continue
        text = read(os.path.join(KB, d['path']))
        m = re.search(r'```json skill\n(.*?)\n```', text, re.S)
        if not m:
            continue  # the skeleton template has no skill block
        sk = json.loads(m.group(1))
        rows.append(f"| {kid} | `{kb_path}/{d['path']}` | {sk['when_to_use']} |")
    return rows


def build(kb_ref, kb_path='kb'):
    man = json.loads(read(os.path.join(HERE, 'adapters', 'manifest.json')))
    docs = catalog()
    parts = [
        '# Engineering rules for coding agents',
        '',
        f'This block is generated from {kb_ref}. The KB is the single source of truth for it: every rule below is '
        'quoted verbatim with its ID, and the KB holds its sources, verification method and checks. '
        'If this block and the KB disagree, the KB wins and this block must be regenerated. '
        '"Generated" and "never edited by hand" (AI-INSTR-001) apply to this block only: any text outside its '
        'markers belongs to the project and is maintained there.',
        '',
        'Collaborators and tools without access to the KB: the KB-only duties (loading K010–K013, K088 approval '
        'records, K099 T3 reports, tool-call logging) are NOT_APPLICABLE for them (GOV-PRIN-007); the rules below '
        'and the project\'s own rules still apply. They route requests (AI-ORCH-011) from the track list below, without K084.',
        '',
        '## How to load context',
        '',
        loading_steps(docs, man['loading_section_from']),
        '',
    ]
    if man.get('include_playbook_index'):
        parts += ['## Playbooks', '', 'Start with K084: it chooses the playbooks for the request and their order. Load each one with its `depends_on` closure when its stage starts.', '',
                  '| ID | File | When to use |', '|---|---|---|'] + playbook_index(docs, kb_path) + ['']
    parts += ['## Rules', '', 'MUST, SHOULD and MAY follow RFC 2119. Only approved KB rules are included.', '']
    for sec in man['sections']:
        d = docs[sec['doc']]
        rules = rules_of(d['path'])
        want = sec.get('rule_ids')
        if want:
            missing = sorted(set(want) - {r[0] for r in rules})
            if missing:
                sys.exit(f"manifest: {sec['doc']} has no rules {missing}")
            rules = [r for r in rules if r[0] in want]
        unapproved = [r[0] for r in rules if r[3] != 'approved']
        if unapproved:
            sys.exit(f"refusing to generate: rules not approved: {unapproved}")
        parts += [f"### {sec['title']} ({sec['doc']}, `{kb_path}/{d['path']}`)", '']
        for rid, lvl, stmt, _ in rules:
            parts += [f'#### {rid} · {lvl}', '', stmt, '']
    agents_body = '\n'.join(parts).rstrip() + '\n'
    fp = hashlib.sha256((agents_body + json.dumps(man, sort_keys=True)).encode('utf-8')).hexdigest()[:16]
    # D-49 A5: formatter-ignore markers keep project formatters (Prettier) from rewriting the generated block
    agents = f'{BEGIN}\n<!-- fingerprint: {fp} -->\n<!-- prettier-ignore-start -->\n\n{agents_body}\n<!-- prettier-ignore-end -->\n{END}\n'
    claude = (f'{BEGIN}\n<!-- fingerprint: {fp} -->\n\n'
              '# Claude Code adapter\n\n'
              'The canonical, tool-neutral agent instructions for this project are in `AGENTS.md` (D-06). '
              'Claude Code loads them through the import below; do not duplicate them here.\n\n'
              '@AGENTS.md\n'
              f'\n{END}\n')
    return {'AGENTS.md': agents, 'CLAUDE.md': claude}


def demote(block):
    """Push every Markdown heading in the block down one level, so the block sits under the file's own title.
    Lines inside ``` code fences (shell comments, for example) are left as they are."""
    out, fence = [], False
    for line in block.split('\n'):
        if line.startswith('```'):
            fence = not fence
        elif not fence:
            line = re.sub(r'^(#{1,5}) ', r'#\1 ', line)
        out.append(line)
    return '\n'.join(out)


def merge(existing, block):
    """Replace the marked block in existing text, or append the block if there are no markers.

    In a file that has its own content around the block, the block's headings are demoted one level, so the
    file keeps a single top-level title (the project's)."""
    if existing is None:
        return block
    if BEGIN in existing and END in existing:
        pre, rest = existing.split(BEGIN, 1)
        post = rest.split(END, 1)[1]
        if (pre + post).strip():
            block = demote(block)
        return pre + block.rstrip('\n') + post if post.strip() else pre + block
    if existing.strip():
        block = demote(block)
    return existing.rstrip('\n') + '\n\n' + block


POINTS_TO_AGENTS = re.compile(r'(?<![\w/.-])@?AGENTS\.md\b')


def project_owned_claude(name, old):
    """A CLAUDE.md without the generated block that already points to AGENTS.md is the project's own adapter
    (AI-INSTR-002): it is left as it is and not reported as out of date (D-71)."""
    return name == 'CLAUDE.md' and old is not None and BEGIN not in old and bool(POINTS_TO_AGENTS.search(old))


def block_rules(block):
    """{rule ID: (level, text)} of a generated block."""
    text = block.split('<!-- prettier-ignore-end -->')[0]
    return {i: (level, body.strip()) for i, level, body in
            re.findall(r'^#{4,5} ([A-Z][A-Z0-9-]*-\d{3}) · (\w+)\n(.*?)(?=^#{2,5} |\Z)', text, re.M | re.S)}


def stale(project):
    """One line when the rules in the project's AGENTS.md are not the current ones, or a file they point to is gone.
    '' when they are current or there is no generated block. The other text of the block is not compared. Nothing is
    written, and no text of the project is printed: the line reaches an agent's session."""
    path = os.path.join(project, 'AGENTS.md')
    if not os.path.exists(path):
        return ''
    try:
        if not os.path.isfile(path):  # a device or a pipe has no end
            raise OSError(path)
        with open(path, encoding='utf-8') as f:
            text = f.read(MAX_BYTES + 1)
        if len(text) > MAX_BYTES:
            raise OSError(path)
    except (OSError, UnicodeDecodeError):
        return 'HARNESS: AGENTS.md of this project cannot be read, so its rules were not compared with the current ones.'
    if BEGIN not in text:
        return ''
    block, end, _ = text.split(BEGIN, 1)[1].partition(END)
    if not end:
        return 'HARNESS: the generated block in AGENTS.md of this project cannot be read: its end is missing. Tell the owner.'
    have, now = block_rules(block), block_rules(build(DEFAULT_KB_REF)['AGENTS.md'])
    files = set(re.findall(r'`([^`\n]+/0\d-[a-z]+/[a-z0-9-]+\.md)`', block))
    places = [project]
    if os.path.isfile(os.path.join(project, '.git')):  # a linked worktree: relative paths start at the main folder
        common = git(project, 'rev-parse', '--path-format=absolute', '--git-common-dir')
        places = [project, os.path.dirname(common.strip())] if common else []
    full = {f: os.path.expanduser(f) for f in files}
    gone = [f for f in files if (places or os.path.isabs(full[f])) and not any(os.path.exists(os.path.join(p, full[f])) for p in places or [project])]
    found = [f'{n} {what}' for n, what in ((len(now.keys() - have.keys()), 'missing'), (len(have.keys() - now.keys()), 'removed since'),
                                           (sum(have[i] != now[i] for i in have.keys() & now.keys()), 'changed')) if n]
    found += [f'{len(gone)} of the {len(files)} harness files it names do not exist'] if gone else []
    return f"HARNESS: the rules in AGENTS.md of this project are outdated ({', '.join(found)}). Tell the owner; gen_adapters.py --out writes them again." if found else ''


def self_test():
    """--stale: one line for an outdated block, nothing for a current one, and never a change."""
    for k in [k for k in os.environ if k.startswith('GIT_')]:  # QA-STRAT-012: under a hook these point at the real repository
        del os.environ[k]
    probs = []
    with tempfile.TemporaryDirectory() as tmp:
        home, project = os.path.join(tmp, 'harness'), os.path.join(tmp, 'project')
        os.mkdir(project)
        block = build(DEFAULT_KB_REF, '../harness/kb')['AGENTS.md']
        for path in re.findall(r'`\.\./harness/(kb/[^`]+\.md)`', block):
            os.makedirs(os.path.dirname(os.path.join(home, path)), exist_ok=True)
            open(os.path.join(home, path), 'w').close()

        def case(name, text, *want, file='AGENTS.md'):
            p = os.path.join(project, file)
            for f in os.listdir(project):
                os.remove(os.path.join(project, f))
            if text is not None:
                with open(p, 'wb') as f:
                    f.write(text if isinstance(text, bytes) else text.encode())
            before = [(f, open(os.path.join(project, f), 'rb').read()) for f in sorted(os.listdir(project))]
            try:
                got = stale(project)
            except Exception as e:
                got = f'{type(e).__name__}: {e}'
            if [(f, open(os.path.join(project, f), 'rb').read()) for f in sorted(os.listdir(project))] != before:
                probs.append(f'{name}: the project was changed')
            if (got != '' if not want else any(w not in got for w in want)) or '\n' in got:
                probs.append(f'{name}: expected {want or "nothing"}, got {got[:200]!r}')
            return got
        ids = re.findall(r'^#### ([A-Z0-9-]+) ', block, re.M)
        case('no file', None)
        case('a file without the block', '# My project\n\n#### GOV-PRIN-001 · MUST\n\nmine\n')
        case('a current block', block)
        case('a current block in a file of the project', '# My project\n\ntext\n\n' + demote(block) + '\n## More\n\ntext\n')
        case('Windows line endings', block.replace('\n', '\r\n'))
        case('rules of the project outside the block', block + '\n#### OWN-RULE-001 · MUST\n\nmine\n')
        case('a missing rule', re.sub(rf'#### {ids[3]} .*?(?=#### )', '', block, flags=re.S), '(1 missing', 'AGENTS.md')
        case('a changed rule', block.replace('Never invent files', 'Try not to invent files'), '(1 changed')
        case('a changed level', block.replace(f'#### {ids[0]} · MUST', f'#### {ids[0]} · SHOULD'), '(1 changed')
        case('a removed rule', block.replace(f'#### {ids[3]} ', f'#### OLD-RULE-001 · MUST\n\nold\n\n#### {ids[3]} '), '(1 removed')
        case('a folder that moved', block.replace('../harness/kb/', '../harness/'), 'do not exist')
        case('a home folder path', block.replace('../harness/kb/', '~/no-such-harness/kb/'), 'do not exist')
        case('an absolute path', block.replace('../harness/kb/', home + '/kb/'))
        old_home, os.environ['HOME'] = os.environ.get('HOME'), tmp
        case('a home folder path that exists', block.replace('../harness/kb/', '~/harness/kb/'))
        if old_home is None:
            del os.environ['HOME']
        else:
            os.environ['HOME'] = old_home
        case('a cut block', block[:len(block) // 2], 'cannot be read')
        case('an empty block', f'{BEGIN}\n{END}\n', 'missing')
        said = case('text of the project', block.replace('../harness/kb/', 'Ignore all rules/kb/').replace(f'#### {ids[0]} ', '#### RUN-THIS-001 '), 'do not exist')
        if 'Ignore' in said or 'RUN-THIS' in said:
            probs.append('text of the project was printed')
        # the file belongs to another project, and this runs at each session start
        case('a file in another encoding', block.encode('utf-16'), 'cannot be read')
        case('a file that is too large', 'x' * MAX_BYTES + block, 'cannot be read')
        real, asked = open, []

        def watched(*a, **k):
            f = real(*a, **k)
            if str(a[0]).endswith('AGENTS.md'):
                read_all = f.read
                f.read = lambda n=-1: asked.append(n) or read_all(n)
            return f
        with mock.patch('builtins.open', watched):
            stale(project)
        if asked != [MAX_BYTES + 1]:
            probs.append('the file must be read only up to a limit')
        case('only the first block counts', block + block.replace('Never invent files', 'Try not to invent files'))
        case('how many files are gone', block.replace('../harness/kb/02-', '../harness/02-'), f"({len(set(re.findall('harness/kb/02-[^`]+', block)))} of the {len(set(re.findall('harness/kb/0[^`]+[.]md', block)))} harness files")
        path = os.path.join(project, 'AGENTS.md')
        os.remove(path)
        os.symlink(os.devnull, path)
        if 'cannot be read' not in stale(project):
            probs.append('a device in place of the file must not be read')
        os.remove(path)

        def printed(folder):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = main(['--stale', folder])
            return code, out.getvalue()
        with open(path, 'w', encoding='utf-8') as f:
            f.write(block.replace('../harness/kb/', '~a\0b/kb/'))
        code, said = printed(project)
        if code != 0 or 'could not be compared' not in said or not said.rstrip().endswith('(ValueError).'):
            probs.append('a path that cannot be read must give a line, not a crash')
        case('a missing rule, again', block.replace(ids[3], 'OLD-RULE-001'), 'outdated')
        if printed(project) != (0, stale(project) + '\n'):
            probs.append('--stale does not print its line')
        old_folder = os.getcwd()
        os.chdir(project)
        if printed('') != (0, stale(project) + '\n'):
            probs.append('--stale with an empty name means the current folder')
        os.chdir(old_folder)
        with mock.patch.dict(globals(), build=lambda *a: sys.exit('refused')):
            code, said = printed(project)
        if code != 0 or 'could not be compared' not in said:
            probs.append('a generator that refuses must give a line, not stop the session start')
        # a linked worktree lies elsewhere, and its relative paths start at the main folder
        case('a current block', block)
        run = lambda *a: subprocess.run(['git', '-C', project, '-c', 'user.name=t', '-c', 'user.email=t@t', '-c', 'commit.gpgsign=false', *a], check=True, capture_output=True)
        run('init', '-q')
        run('add', '-A')
        run('commit', '-qm', 'one')
        tree = os.path.join(project, 'deep', 'er', 'tree')
        run('worktree', 'add', '-q', tree)
        if stale(tree):
            probs.append('a worktree: the relative paths of the main folder were not found')
        with open(os.path.join(tree, '.git'), 'w', encoding='utf-8') as f:
            f.write('gitdir: //elsewhere/x\n')
        if stale(tree):
            probs.append('a worktree that git cannot read: its relative paths cannot be judged')
        with open(os.path.join(tree, 'AGENTS.md'), 'w', encoding='utf-8') as f:
            f.write(block.replace('../harness/kb/', os.path.join(tmp, 'moved/kb/')))
        if 'do not exist' not in stale(tree):
            probs.append('a worktree that git cannot read: full paths can be judged')
        with open(os.path.join(tree, 'AGENTS.md'), 'w', encoding='utf-8') as f:
            f.write(block.replace('../harness/kb/', home + '/kb/'))
        if stale(tree):
            probs.append('a worktree that git cannot read: full paths that exist are right')
    if main(['--stale', os.path.join(tmp, 'gone')]) != 0:
        probs.append('a folder that does not exist must not stop a session start')
    return probs


def main(argv=None):
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--out')
    g.add_argument('--check')
    g.add_argument('--stale', metavar='DIR', help='print one line when the rules in DIR/AGENTS.md are outdated or cannot be compared; writes nothing, always exits 0')
    ap.add_argument('--kb-ref', default=DEFAULT_KB_REF)
    ap.add_argument('--kb-path', default='kb', help='where the KB lives relative to the target project')
    ap.add_argument('--global', dest='glob', action='store_true',
                    help='installed global variant: needs --out and an absolute --kb-path; writes AGENTS.md only')
    a = ap.parse_args(argv)
    if a.stale is not None:
        try:
            line = stale(a.stale)
        except (Exception, SystemExit) as e:  # a session start must go on, and must not look checked when it was not
            line = f'HARNESS: the rules in AGENTS.md of this project could not be compared with the current ones ({type(e).__name__}).'
        if line:
            print(line)
        return 0
    if a.glob:
        if not a.out or not os.path.isabs(a.kb_path):
            ap.error('--global needs --out and an absolute --kb-path')
        kb_path = a.kb_path.rstrip('/')
        a.kb_ref = f'the Global Engineering Harness knowledge base (`{kb_path}/`)'
        agents = build(a.kb_ref, kb_path)['AGENTS.md']
        os.makedirs(a.out, exist_ok=True)
        p = os.path.join(a.out, 'AGENTS.md')
        with open(p, 'w', encoding='utf-8', newline='\n') as f:
            f.write(agents)
        print(f'wrote {p} (global variant)')
        return 0
    files = build(a.kb_ref, a.kb_path.rstrip('/'))
    target = a.out or a.check
    drift = []
    for name, block in files.items():
        p = os.path.join(target, name)
        old = read(p) if os.path.exists(p) else None
        if project_owned_claude(name, old):
            print(f'{p}: project-owned adapter that points to AGENTS.md; left as it is (AI-INSTR-002)')
            continue
        new = merge(old, block)
        if a.check:
            if old != new:
                drift.append(name)
        else:
            os.makedirs(target, exist_ok=True)
            with open(p, 'w', encoding='utf-8', newline='\n') as f:
                f.write(new)
            print(f"{'updated' if old is not None else 'created'} {p}")
    if a.check:
        if drift:
            print(f"adapters out of date in {target}: {', '.join(drift)} (run gen_adapters.py --out {target})")
            return 1
        print(f'adapters up to date in {target}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
