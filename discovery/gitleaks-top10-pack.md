# Gitleaks False Positives in the Top 10:2025 CWE Data — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the Gitleaks findings"); harness note 20261222-161718-4c3ab8c6, recorded during D-100 · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1 and G2

Nothing was changed in the repository before the decision.

**Evidence basis (AI-INSTR-004):** `observed`. On 2026-12-22, Gitleaks ran on `main` at 938a0eb, both in working-tree mode (`--no-git`) and in history mode. No trial ran.

## 1. The problem

Gitleaks rule `generic-api-key` reports two findings that no waiver covers (GOV-EXC-002 requires one for every suppression; none exists):

| Fingerprint (working tree) | Fingerprint (history) |
|---|---|
| `kb/tools/build/gen_top10_cwe.py:generic-api-key:15` | `9aed1edeb266cf090dfe62f0dca027c67c3c14f1:kb/tools/build/gen_top10_cwe.py:generic-api-key:15` |
| `kb/08-references/top10-2025-cwe.json:generic-api-key:6` | `9aed1edeb266cf090dfe62f0dca027c67c3c14f1:kb/08-references/top10-2025-cwe.json:generic-api-key:6` |

Both files were added in commit 9aed1ed (D-84). On both lines, the match is the same:

- **The key** is the file name `A01_2025-Broken_Access_Control.md`. Its word "Access" is one of the rule's keywords.
- **The value** is a 64-character hexadecimal string. It is the SHA-256 that D-84 recorded for that public OWASP page at commit 3a31f35. The generator checks each input file against this hash.

This is a public file checksum, not a credential. The other nine categories' hashes are not reported, because their file names contain no keyword.

## 2. Proposed edits

### G1 — Waiver WVR-002

Create `discovery/registers/waivers/WVR-002.json`, following the waiver schema (K089) and WVR-001:

- **rule_ids:** `SEC-SECRETS-001`.
- **scope:** the four fingerprints in §1.
- **justification:** the matched value is the SHA-256 of a public OWASP Top 10:2025 page, recorded by D-84 so that the generator can check its input. The key matched only because the category name contains "Access". Verified by reading both lines on 2026-12-22.
- **risk_accepted:** a real secret at exactly these fingerprints would not be reported. Each fingerprint names one file and one line, so any change to the line gives a new fingerprint, and Gitleaks scans that. The history entries name a fixed commit, so they cannot cover new content.
- **approver:** the owner.
- **granted_at:** 2026-12-22.
- **expires_at / review_at:** **set by the approver**. WVR-001 used six months and three months, which would give 2027-06-22 and 2027-03-22 here.

### G2 — `.gitleaksignore`

Append the four fingerprints under a `# WVR-002` comment, as WVR-001 does.

### Proof

After G1 and G2:

- Gitleaks in working-tree mode and in history mode reports 0 findings outside `.claude/`.
- `WVR-002.json` validates against `waiver.schema.json`.
- kb_check shows 0 FAIL.

## 3. Alternatives not proposed

| Option | Why not |
|---|---|
| Rename the data key, for example to `A01`, so the rule does not match | This changes the data file's format and the generator. The generator can only be rerun with the external pages, so the result could not be verified here (GOV-PRIN-020). The history findings would also remain. |
| A global Gitleaks allowlist for 64-character hexadecimal values | It would hide every SHA-256-shaped string in the repository, including a real secret in that shape. That is wider than needed (GOV-PRIN-012). |

## 4. Version effect

No KB document changes. The waiver and the suppression are recorded in the decision log and in the waiver register.

## Decision

### G1 + G2 — Waiver WVR-002 and its `.gitleaksignore` entries

☑ Approve ☐ Reject

*Notes (state the waiver's expires_at and review_at):* "Approve, 6 and 3 months": waiver expires_at 2027-06-22, review_at 2027-03-22. Approval expiry: "End of today" (2026-12-22 23:59 local), set by the approver.
