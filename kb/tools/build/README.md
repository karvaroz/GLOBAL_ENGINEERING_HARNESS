# KB build scripts

These scripts generated `kb/`. They are kept so the KB can be regenerated reproducibly.

**Rule:** once a human edits or approves a file in `kb/`, that file becomes the source of truth. Do **not** regenerate over approved content.

**Frozen files (D-32, 2026-11-17):** the seven `kb/01-governance/*.md` documents and `kb/00-meta/README.md`. `gen_w1_docs.py` skips them (`FROZEN`), so any change to them is made in `kb/` directly.

**Frozen files (D-33, 2026-11-17):** every file `gen_w2_docs.py` writes (K025, K032–K038, K045, K062, K110). It skips them when they exist (`FROZEN_ALL`).

**Frozen files (D-37, 2026-11-17):** playbooks K071, K077, K078 and K079 (`FROZEN` in `gen_w3_playbooks.py`). Schemas and fixtures still regenerate from `gen_w1_schemas.py` and `gen_fixtures.py`, which now include the D-37 requirement fields.

## Frozen (D-NEXT)

The six KB generators (`gen_w1_data.py`, `gen_w1_docs.py`, `gen_w1_schemas.py`, `gen_w2_docs.py`, `gen_w3_playbooks.py`, `gen_fixtures.py`) exit without writing. They no longer reproduce `kb/`: approved changes since `cbde57a` were made in `kb/` directly. Every file in `kb/`, including the schemas, `vocabularies.json`, `catalog.json` and the fixtures, is edited there, and `kb_check.py` checks consistency. The scripts stay as the record of how `kb/` was first built.

Two data generators stay runnable. Each rebuilds one data file from a hash-verified external source:

```bash
# Only when the ASVS data file must be rebuilt (D-60): needs the verified release CSV, which the script hash-checks
python -I kb/tools/build/gen_asvs_data.py PATH/OWASP_Application_Security_Verification_Standard_5.0.0_en.csv kb
# Only when the Top 10:2025 CWE data file must be rebuilt (D-84): needs the ten verified category pages
python -I kb/tools/build/gen_top10_cwe.py DIR kb
```

## Inputs

| File | Origin |
|---|---|
| `data/wstg-v4.2-checklist.json` | OWASP WSTG, tag v4.2, `checklist/checklist.json` (CC BY-SA 4.0) |
| `discovery/concept-register.csv` | Rule provenance (`Sources:` lines) |
