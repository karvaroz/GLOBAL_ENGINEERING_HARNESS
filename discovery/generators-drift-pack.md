# KB Generators: Frozen, `kb/` Is the Source of Truth — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the generators drift"). The item was left open in D-99 · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1 and G2

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `observed`. In this session I ran each generator, in the README's rebuild order, against a scratch copy of the `generators-drift` branch (taken from `main` at 515c492), outside the repository, and listed the files each one changed. No trial ran.

## 1. The problem

`kb/tools/build/README.md` says the generators "reproduce [the W1 outputs] byte-for-byte as of commit `cbde57a`". It also gives a "Rebuild order" to run. Since then, many approved changes were made in `kb/` by hand, so following the README today would overwrite approved content. The scratch run changed 10 files (97 lines added, 373 removed):

| Generator | Files it would overwrite | What would be lost |
|---|---|---|
| `gen_w1_data.py` | `catalog.json`, `vocabularies.json`, `common.defs.schema.json` | catalog entries K112, K113 and K114; vocabularies `edit_effect` (D-79) and `candidate_outcome` (D-89) |
| `gen_w1_docs.py` | `00-meta/.w1-concepts-used.txt` | rewritten (144 lines changed) |
| `gen_w1_schemas.py` | `finding.schema.json` | `unproven_step` and `severity_if_proven` (D-89), and the D-97, D-98 and D-99 rules |
| `gen_w2_docs.py` | `catalog.json` | catalog entries again |
| `gen_w3_playbooks.py` | K072, K073, K074, K075, `catalog.json` | D-91, D-98 and D-99 in K074; the hand edits to K072, K073 and K075 |
| `gen_fixtures.py` | `valid-dead-code-no-task.json` | the D-99 correction |

The README rule ("do not regenerate over approved content") is already the intended policy. But only some outputs are frozen in code (D-32, D-33, D-37, D-61, D-65), so the scripts still overwrite everything else without warning.

## 2. Proposed edit

### G1 — Freeze the six KB generators

In each of `gen_w1_data.py`, `gen_w1_docs.py`, `gen_w1_schemas.py`, `gen_w2_docs.py`, `gen_w3_playbooks.py` and `gen_fixtures.py`, extend the existing `import … sys` line so that the script stops before writing anything:

```python
import json, os, sys; sys.exit("Frozen (D-NEXT): kb/ is the source of truth. See kb/tools/build/README.md.")
```

The guard is on an existing line on purpose. Gitleaks suppression WVR-001 is pinned to `gen_w3_playbooks.py` line 634, so adding a line would break the suppression. The rest of each script stays unchanged as a historical record (GOV-PRIN-019).

### G2 — README

In `kb/tools/build/README.md`:

- Replace the "Rebuild order" section with "Frozen (D-NEXT)". The six KB generators exit without writing. Every file in `kb/`, including the schemas, `vocabularies.json`, `catalog.json` and the fixtures, is edited in `kb/` directly, and `kb_check.py` checks consistency.
- Remove the sentence "the generators reproduce them byte-for-byte as of commit `cbde57a`", which is no longer true.
- Keep `gen_asvs_data.py` (D-60) and `gen_top10_cwe.py` (D-84) as runnable. They rebuild one data file each from a hash-verified external source and are not part of the drift.

## 3. Alternatives not proposed

| Option | Why not |
|---|---|
| B — bring the generators back in line with `kb/` | Every approved change since `cbde57a` (D-37 to D-99) would have to be re-encoded in the generators, and every future change would need two edits. That keeps two owners of the same content (GOV-SSOT-002) for no use: nothing regenerates the KB. |
| C — delete the generators | Deletion needs item-level approval (GOV-AUTH-005), and it loses the record of how `kb/` was first built (GOV-PRIN-019). Freezing gives the same protection. |

## 4. Not checked

I did not run `gen_asvs_data.py` or `gen_top10_cwe.py`, because they need the external release files. G2 keeps them runnable, and their own hash checks still guard their inputs (GOV-PRIN-020).

## 5. Version effect

- No KB document changes. `kb/tools/build/` is tooling, and the README is not a catalog document. The change is recorded in the decision log only.
- After G1, a scratch rerun of each of the six generators must exit non-zero and change nothing. This is the regression proof.

## Decision

### G1 + G2 — Freeze the six KB generators; README states `kb/` is the source of truth

☑ Approve ☐ Reject

*Notes:* "Approve, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
