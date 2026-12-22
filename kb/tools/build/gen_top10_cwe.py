"""Generate kb/08-references/top10-2025-cwe.json from the OWASP Top 10:2025 category pages (D-84).

  python -I kb/tools/build/gen_top10_cwe.py DIR kb

DIR holds the ten files 2025/docs/en/A01_2025-*.md ... A10_2025-*.md of github.com/OWASP/Top10 at commit
3a31f35346c3f4e90f350395124382fa53af2afe. Each file's SHA-256 must match EXPECTED, so the data always comes from
the verified commit. For each category the CWE IDs under "## List of Mapped CWEs" are read, their number must equal
the "CWEs Mapped" figure stated in the page's score table, and no CWE may appear under two categories (true on
2026-12-22). Only CWE IDs and category IDs are written, no Top 10 text. Standard library only.
"""
import hashlib, json, os, re, sys

COMMIT = '3a31f35346c3f4e90f350395124382fa53af2afe'
EXPECTED = {
    'A01_2025-Broken_Access_Control.md': 'd6ebc4e65422ff4fa32c310dec3c20ed6e804edfd2d06c7e5b8a802645f556ec',
    'A02_2025-Security_Misconfiguration.md': '0df66f6c3e23ee8234567b20de786bf579dac1561632dd532d64130bb2aa2d75',
    'A03_2025-Software_Supply_Chain_Failures.md': 'd4108c04991ef2f5ab1d8ef301b51cfeef0fea35c550665c3dcfba7aa346758e',
    'A04_2025-Cryptographic_Failures.md': '43d7da6637dc9d7ad7d9f7a017afc36123beb96c13d4e35d986f89bca341eaad',
    'A05_2025-Injection.md': 'd617676bd8d03ab656a481d97a3e8abd2a6241f22ea10326ad05120ba07494ec',
    'A06_2025-Insecure_Design.md': 'e2b2f572b43ed5a4a82d2b1207c067687c321ecc683893f6bd4c2d2d467e22e4',
    'A07_2025-Authentication_Failures.md': '9f98e0c8f055b0c87b67078ae9af4799a9f8caf0736a3fdcd66b1b092b1c60da',
    'A08_2025-Software_or_Data_Integrity_Failures.md': '3739748e2cb72c3935dbab9236ac5cb5061da39a1891362369af0c27102a26ca',
    'A09_2025-Security_Logging_and_Alerting_Failures.md': '87121126d307ea09dbf073b090609c861c9ded6dc654f73c5ea6436b9522e9c8',
    'A10_2025-Mishandling_of_Exceptional_Conditions.md': '1e05837530582feb3e96d84160cd2286d5ba93348fedca2d8f8fb35eecc27ac4',
}
EXPECTED_TOTAL = 249


def stated_count(text):
    # First <td> of the second <tr> in the score table holds the "CWEs Mapped" figure.
    rows = text.split('<tr>')
    m = re.search(r'<td>\s*(\d+)', rows[2]) if len(rows) > 2 else None
    if not m:
        sys.exit('score table not found')
    return int(m.group(1))


def main(src, kb):
    mapping, total = {}, 0
    for name, sha in sorted(EXPECTED.items()):
        raw = open(os.path.join(src, name), 'rb').read()
        digest = hashlib.sha256(raw).hexdigest()
        if digest != sha:
            sys.exit(f'{name}: SHA-256 {digest} does not match the verified commit ({sha})')
        text = raw.decode('utf-8')
        cat = name[:3] + ':2025'
        if '## List of Mapped CWEs' not in text:
            sys.exit(f'{name}: no "List of Mapped CWEs" section')
        cwes = sorted(set(re.findall(r'CWE-\d+', text.split('## List of Mapped CWEs', 1)[1])), key=lambda c: int(c[4:]))
        if len(cwes) != stated_count(text):
            sys.exit(f'{name}: {len(cwes)} CWEs listed, page states {stated_count(text)}')
        for c in cwes:
            if c in mapping:
                sys.exit(f'{c} listed under {mapping[c]} and {cat}')
            mapping[c] = cat
        total += len(cwes)
    if total != EXPECTED_TOTAL:
        sys.exit(f'{total} CWEs, expected {EXPECTED_TOTAL}')
    out = {
        'standard': 'OWASP Top 10', 'version': '2025',
        'source': f'github.com/OWASP/Top10 commit {COMMIT}, 2025/docs/en/A01..A10 "List of Mapped CWEs"',
        'source_sha256': EXPECTED, 'licence_of_source': 'not verified; only CWE and category IDs are reproduced here',
        'note': 'Each CWE is mapped to exactly one category (verified 2026-12-22).',
        'count': total, 'cwe_to_category': dict(sorted(mapping.items(), key=lambda kv: int(kv[0][4:]))),
    }
    p = os.path.join(kb, '08-references', 'top10-2025-cwe.json')
    json.dump(out, open(p, 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)
    print(f'wrote {p}: {total} CWEs in 10 categories')


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
