# KB build scripts

These scripts generated `kb/`. They are kept so the KB can be regenerated reproducibly.

**Rule:** once a human edits or approves a file in `kb/`, that file becomes the source of truth. Do **not** regenerate over approved content.

**Frozen files (D-32, 2026-11-17):** the seven `kb/01-governance/*.md` documents and `kb/00-meta/README.md`. `gen_w1_docs.py` skips them (`FROZEN`), so any change to them is made in `kb/` directly.

**Frozen files (D-33, 2026-11-17):** every file `gen_w2_docs.py` writes (K025, K032–K038, K045, K062, K110). It skips them when they exist (`FROZEN_ALL`).

**Frozen files (D-37, 2026-11-17):** playbooks K071, K077, K078 and K079 (`FROZEN` in `gen_w3_playbooks.py`). Schemas and fixtures still regenerate from `gen_w1_schemas.py` and `gen_fixtures.py`, which now include the D-37 requirement fields. The other W1 outputs (`vocabularies.json`, the schemas) still regenerate, and the generators reproduce them byte-for-byte as of commit `cbde57a`.

## Rebuild order

Run from the repository root:

```bash
python -I kb/tools/build/gen_w1_data.py kb
python -I kb/tools/build/gen_w1_docs.py .
python -I kb/tools/build/gen_w1_schemas.py kb
python -I kb/tools/build/gen_w2_docs.py . kb/tools/build/data/wstg-v4.2-checklist.json
python -I kb/tools/build/gen_w3_playbooks.py .
python -I kb/tools/build/gen_fixtures.py kb
# Only when the ASVS data file must be rebuilt (D-60): needs the verified release CSV, which the script hash-checks
# python -I kb/tools/build/gen_asvs_data.py PATH/OWASP_Application_Security_Verification_Standard_5.0.0_en.csv kb
.venv/Scripts/python -I kb/tools/kb_check.py
```

## Inputs

| File | Origin |
|---|---|
| `data/wstg-v4.2-checklist.json` | OWASP WSTG, tag v4.2, `checklist/checklist.json` (CC BY-SA 4.0) |
| `discovery/concept-register.csv` | Rule provenance (`Sources:` lines) |
