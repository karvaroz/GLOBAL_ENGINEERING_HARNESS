"""Generate kb/08-references/asvs-5.0.0-requirements.json from the official OWASP ASVS 5.0.0 release CSV (D-60).

  python -I kb/tools/build/gen_asvs_data.py PATH/OWASP_Application_Security_Verification_Standard_5.0.0_en.csv kb

The CSV comes from github.com/OWASP/ASVS release tag v5.0.0_release. Its SHA-256 must match EXPECTED_SHA256,
so the data file always comes from the verified release. Only IDs, levels, chapter and section names are written:
ASVS text is CC BY-SA 4.0 and stays out of the KB (D-60 D4). Standard library only.
"""
import csv, hashlib, json, os, sys

EXPECTED_SHA256 = '6124dba176dc563f66363a11ae0c47f9b86b8a4a84c66a793670bd196ed86cd5'
EXPECTED_COUNT = 345


def main(csv_path, kb):
    raw = open(csv_path, 'rb').read()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        sys.exit(f'CSV SHA-256 {digest} does not match the verified release ({EXPECTED_SHA256})')
    rows = list(csv.DictReader(raw.decode('utf-8-sig').splitlines()))
    if len(rows) != EXPECTED_COUNT:
        sys.exit(f'{len(rows)} requirements, expected {EXPECTED_COUNT}')
    reqs, chapters = [], {}
    for r in rows:
        rid = r['req_id'].strip()             # V8.2.2
        num = rid[1:]
        sec = num.rsplit('.', 1)[0]
        reqs.append({'id': f'v5.0.0-{num}', 'chapter': r['chapter_id'].strip(), 'section': sec, 'level': int(r['L'])})
        ch = chapters.setdefault(r['chapter_id'].strip(), {'name': r['chapter_name'].strip(), 'sections': {}})
        ch['sections'].setdefault(sec, r['section_name'].strip())
    out = {
        'standard': 'OWASP Application Security Verification Standard', 'version': '5.0.0',
        'source': 'github.com/OWASP/ASVS release v5.0.0_release, OWASP_Application_Security_Verification_Standard_5.0.0_en.csv',
        'source_sha256': digest, 'licence_of_source': 'CC BY-SA 4.0 (OWASP Foundation); requirement text is not reproduced here',
        'id_format': 'v5.0.0-<chapter>.<section>.<requirement>; level is the lowest level at which the requirement applies (levels are cumulative)',
        'count': len(reqs), 'chapters': chapters, 'requirements': reqs,
    }
    p = os.path.join(kb, '08-references', 'asvs-5.0.0-requirements.json')
    json.dump(out, open(p, 'w', encoding='utf-8', newline='\n'), indent=1, ensure_ascii=False)
    print(f'wrote {p}: {len(reqs)} requirements in {len(chapters)} chapters')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
