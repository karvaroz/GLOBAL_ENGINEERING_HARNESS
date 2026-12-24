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

A CLAUDE.md that has no generated block and already points to AGENTS.md is the project's own adapter: --out leaves
it as it is and --check does not report it (AI-INSTR-002, D-71).
Standard library only.
"""
import argparse, hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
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


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--out')
    g.add_argument('--check')
    ap.add_argument('--kb-ref', default=DEFAULT_KB_REF)
    ap.add_argument('--kb-path', default='kb', help='where the KB lives relative to the target project')
    ap.add_argument('--global', dest='glob', action='store_true',
                    help='installed global variant: needs --out and an absolute --kb-path; writes AGENTS.md only')
    a = ap.parse_args()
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
