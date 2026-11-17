# KB build scripts

These scripts generated `kb/`. They are kept so the KB can be regenerated reproducibly.

**Rule:** once a human edits or approves a file in `kb/`, that file becomes the source of truth. Do **not** regenerate over approved content.

## Rebuild order

Run from the repository root:

```bash
python -I kb/tools/build/gen_w1_data.py kb
python -I kb/tools/build/gen_w1_docs.py .
python -I kb/tools/build/gen_w1_schemas.py kb
python -I kb/tools/build/gen_w2_docs.py . kb/tools/build/data/wstg-v4.2-checklist.json
python -I kb/tools/build/gen_w3_playbooks.py .
python -I kb/tools/build/gen_fixtures.py kb
.venv/Scripts/python -I kb/tools/kb_check.py
```

## Inputs

| File | Origin |
|---|---|
| `data/wstg-v4.2-checklist.json` | OWASP WSTG, tag v4.2, `checklist/checklist.json` (CC BY-SA 4.0) |
| `discovery/concept-register.csv` | Rule provenance (`Sources:` lines) |
