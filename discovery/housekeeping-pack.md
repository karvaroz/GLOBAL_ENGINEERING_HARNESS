# Housekeeping — Decision Pack

**Prepared:** 2026-11-18 · **Applies to:** `main` at `dbdf148` · **Decision IDs if approved:** D-52 (item 1), D-53 (item 2) · **Approver:** Karina Vargas Rios · **Outcome:** decided on 2026-11-18 (decision-log D-52, D-53); item 1 applied, item 2 step 1 started

Two small items that do not change any rule. Item 1 settles a secret-scan finding that only history mode reports. Item 2 plans the move of the KB's documents from `status: draft` to `approved` for a "version 1.0" milestone. Nothing in this pack has been applied: `.gitleaksignore`, WVR-001, `kb/` and the build scripts are unchanged.

**How this was checked (read-only, 2026-11-18):** `gitleaks git --redact` and `gitleaks dir --redact` (gitleaks 8.28.0, reports written to a scratch folder); `git show cbde57a:kb/tools/build/gen_w3_playbooks.py`; a front-matter parse of every `kb/**/*.md` file and of the 11 schemas listed in `kb/00-meta/catalog.json`; the `FROZEN` lists in `kb/tools/build/*.py`; `discovery/decision-log.md` D-32 to D-51. No build script was run.

## Item 1 — The historical secret-scan finding

### What the scans report

| Scan | Findings | Fingerprint |
|---|---|---|
| `gitleaks dir` (current tree) | 0 | `kb/tools/build/gen_w3_playbooks.py:generic-api-key:634` suppressed by `.gitleaksignore` (WVR-001) |
| `gitleaks git` (history, 35 commits) | **1** | `cbde57a22874dd57c0c5585a00260ce3e6b87491:kb/tools/build/gen_w3_playbooks.py:generic-api-key:628` |

**It is the same false positive.** Line 628 of `gen_w3_playbooks.py` in the initial commit `cbde57a` and line 634 today are byte-for-byte identical (328 characters each, compared without printing them). It is the K079 UX-audit governing-rules line: `GOV_CORE` plus a list of (rule ID, short topic) pairs for GOV-PRIN and GOV-AUTH/GOV-VOC rules. Gitleaks' generic-api-key rule matches one of those rule-ID / topic-string pairs; there is no credential on the line. The line has not changed since it was added. Two later commits inserted lines above it (D-37: +5, D-39: +1), so it moved from 628 to 634; it has been at 634 since D-39.

**Why only history mode reports it.** Git mode scans each commit's added lines, and this line was added once, in `cbde57a`, at line 628. Its fingerprint carries that commit. `.gitleaksignore` holds only the tree fingerprint (line 634), which does not match. The later commits that shifted the line did not re-add it, so they produce no finding. CHK-SECRETS-HISTORY (K100) is report-only, so nothing fails today, but D-44's and D-49's "gitleaks: no leaks" notes describe the tree scan only.

**Rules that apply.** GOV-EXC-002: every scanner suppression references a valid, unexpired waiver. GOV-EXC-005 with the D-40 Note: a finding verified to contain no secret is not an exposure and may be suppressed under such a waiver. GOV-EXC-006: the waiver states its scope. GOV-AUTH-007: history rewrites need explicit approval. CHK-SUPPRESSION-WAIVER (`check_project.py`) accepts an ignore-file entry when a waiver ID is on that line or one of the two lines above it.

### Constraint: line 634 must not move

WVR-001 and `.gitleaksignore` name line 634. Any edit that adds or removes lines above line 634 in `kb/tools/build/gen_w3_playbooks.py` produces a new tree fingerprint. The tree scan then reports the line again and the waiver no longer covers it (fixing that means a new waiver scope and ignore line). This applies to item 2: the front matter of 9 generated playbooks is set on lines 35–36 (shared `FM(...)` call) and 49–50 (K081), above line 634. Item 2 changes only the values on those lines, never the line count. After any edit to that file, confirm with `sed -n 634p` that the same line is still there and run `gitleaks dir` (expect 0 findings).

### Options

**(a) Add the historical fingerprint and widen WVR-001's scope** (recommended)

Draft `.gitleaksignore` (lines 4–5 are new; not applied):

```
# Each suppression references a waiver (GOV-EXC-002). Waivers: discovery/registers/waivers/
# WVR-001
kb/tools/build/gen_w3_playbooks.py:generic-api-key:634
# WVR-001: the same line as first committed (initial commit cbde57a, line 628), reported by history scans
cbde57a22874dd57c0c5585a00260ce3e6b87491:kb/tools/build/gen_w3_playbooks.py:generic-api-key:628
```

Draft `discovery/registers/waivers/WVR-001.json` (changed: `scope` gets a second entry; one sentence each added to `justification` and `risk_accepted`; not applied):

```json
{
  "id": "WVR-001",
  "rule_ids": [
    "SEC-SECRETS-001"
  ],
  "scope": [
    "kb/tools/build/gen_w3_playbooks.py:generic-api-key:634",
    "cbde57a22874dd57c0c5585a00260ce3e6b87491:kb/tools/build/gen_w3_playbooks.py:generic-api-key:628"
  ],
  "justification": "Gitleaks generic-api-key false positive: the matched text is a rule ID and topic string, not a credential. Verified by reading the line on 2026-11-17. The second scope entry is the same line as first committed (commit cbde57a, line 628), which history scans report; verified identical to the current line 634 on 2026-11-18 (D-52).",
  "risk_accepted": "A real secret added at this exact fingerprint would not be reported. Mitigated by the fingerprint being line-specific: any change to the line produces a new fingerprint that is scanned. The history entry names a fixed commit, so it cannot cover any new content.",
  "approver": "Karina Vargas Rios",
  "granted_at": "2026-11-17",
  "expires_at": "2027-05-17",
  "review_at": "2027-02-17"
}
```

- `granted_at`, `expires_at` and `review_at` stay as they are. The schema (K089) has no amendment field (`additionalProperties: false`), so the widening is recorded in the justification and in decision-log D-52.
- **To verify after applying:** `gitleaks git --redact` and `gitleaks dir --redact` both report 0; `python -I kb/tools/check_project.py --root . --diff-base HEAD~1 --waivers discovery/registers/waivers` shows the new ignore entry with WVR-001 and no problem; `check_outputs.py` / CHK-SCHEMA-VALID still accepts the waiver.
- **Cost:** the history entry is permanent, so WVR-001 must be renewed at each expiry, or the history scan reports the finding again (GOV-EXC-003). This is the same review WVR-001 already needs for line 634.

**(b) Leave it and record that history mode reports it**

Add a Note to CHK-SECRETS-HISTORY in K100 (and a line in WVR-001's justification) saying the history scan reports one known false positive, the WVR-001 line at `cbde57a`, line 628. No suppression is added, so GOV-EXC-002 is not involved.

- Downside: every history scan shows 1 finding that someone has to recognise. When CHK-SECRETS-HISTORY moves from report-only to blocking (consolidation-plan §6.1: "Report → blocking"), the KB's own repository fails it. A baseline that is "1, but it is fine" is harder to check by machine than 0.

**(c) Rewrite history** (not recommended)

Removing or changing the line in `cbde57a` (for example with `git filter-repo`) would change the SHA of all 35 commits.

- No security benefit: there is no secret to remove.
- It breaks existing references to commits: `kb/tools/build/README.md` ("reproduce them byte-for-byte as of commit `cbde57a`"), `w1-approval-pack.md` ("Applies to: commit `cbde57a`"), and the commit hashes in pilot and approval records.
- It is a history rewrite, which GOV-AUTH-007 lists as an irreversible operation needing explicit approval, and every clone has to be replaced.
- It would also have to change today's line 634 (or the finding would reappear in the rewritten commit), which breaks the constraint above.

**Choice made for you:** option (a). It turns the history scan into a clean 0 at no added risk, because the new entry can only ever match that one old commit.

**Decision:** ☑ Approve (a) ☐ Approve (b) instead ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-52); applied the same day, both gitleaks scans report 0.

## Item 2 — Document status for "version 1.0"

### What the inventory shows

| Measure | Count |
|---|---|
| Catalogued artifacts (`catalog.json`, all `written`) | **77** |
| Markdown documents with front matter | 66 |
| JSON schemas (`x-kb-id` only, no front matter, so no status, owner or version) | 11 (K087–K097) |
| Front matter `status: draft` / `approved` / `gap` / `deprecated` | **66** / 0 / 0 / 0 |
| `owner: unassigned` | 66 of 66 |
| `version: 0.1.0` | 66 of 66 |
| `last_reviewed` 2026-11-12 / 2026-11-17 / 2026-11-18 | 31 / 32 / 3 |
| Documents with rules · rules · rules approved | 46 · 384 · **384** |
| Documents without rules (index, conventions, playbooks, templates, catalogs) | 20 |
| Status is edited in `kb/` (not generated) | 32 |
| Status is edited in `kb/`: generated, but FROZEN in the generator (D-32: 8, D-33: 11, D-37: 4) | 23 |
| Status is edited **in the generator** (generated, not frozen): K001, K099 (`gen_w1_docs.py`); K070, K072–K076, K080, K081, K082 (`gen_w3_playbooks.py`) | 11 |
| Schemas generated by `gen_w1_schemas.py` (not frozen) | 11 |
| Ready on their own content (see criteria) | **62 of 66** |
| Not ready on their own content | 4: K000, K001, K099, K110 |

**What is already decided.** Allowed document statuses are `draft`, `approved`, `gap` and `deprecated` (`vocabularies.json` → `doc_status`; K097 `common.defs`). K001 §2: `owner` is a "role, or `unassigned`"; `version` is semver; no other rule covers how a document's status changes. `knowledge-architecture.md` §3.1: the owner is a "human owner role, not a person (to be assigned)"; `gap` is for a document that holds only a scope statement. D-32, D-33, D-34, D-35 and D-36 each say "document front-matter status stays `draft`" because those packs approved rules, not documents. D-42 accepted GAP-STORY, GAP-FE, GAP-I18N and GAP-CODE as open. No decision sets owners or version numbering. No tool reads document status: `kb_check.py` only checks the value is in the vocabulary, and `gen_adapters.py` reads rule status only, so flipping status changes no check result or adapter.

**Stale values found.** The 9 unfrozen playbooks share one hard-coded `last_reviewed: 2026-11-12`, including K082, which was added on 2026-11-17. K000 says the catalog "lists all 74 canonical artifacts" (it has 77) and still lists W3 as "Written, draft".

### Proposed criteria: draft → approved

A document moves to `approved` when all of these hold:

1. **Rules:** every rule in it is `Status: approved` (or it has no rules).
2. **Text:** a recorded decision approved its text. For a document with rules, the approval pack for its rules counts, together with the 1.0 confirmation in D-53. For a document without rules, it needs a decision that names it (for example D-40 for K100, D-43 for the playbooks).
3. **No unresolved flag:** no item in the text is marked for re-check or "to be verified". Gaps accepted in D-42 and the partly-open parts in the gap register are allowed: they are marked, and `approved` does not mean "complete". **Choice made for you:** K020, K042 and K061 become `approved` with their gaps still marked, not `gap` (they have approved rules, so `gap` as defined in §3.1 does not fit).
4. **Dependencies:** everything in its `depends_on` is approved. A schema counts as approved once a schema review decision covers it, because schemas have no status field.
5. **Front matter set in the same change:** `status: approved`, `version: 1.0.0`, `owner` (below), `last_reviewed` = the approval date.

Rule 4 matters: K001 (conventions) is in the `depends_on` closure of 62 of the other 65 documents (all except K000, K110 and K111). So K001 gates nearly everything.

### Owner — your call

**Question for you:** what should `owner` hold? K001 and the architecture both say a role, not a person.

| Option | Example | Note |
|---|---|---|
| **One role for all documents** (suggested default) | `owner: kb-maintainer` | Fits a single-maintainer KB. D-53 records that Karina Vargas Rios holds the role, so names stay out of 66 files and a handover is one decision-log line |
| A role per layer or domain | `governance-owner`, `security-owner`, `playbook-owner` … | Useful only once more than one person maintains the KB |
| A person's name | `Karina Vargas Rios` | Conflicts with K001 §2 and §3.1 ("role, not a person"); would need K001 changed |

**Choice made for you (pending your answer):** `kb-maintainer` for all 66.

### Version numbering

- **Each document:** `0.1.0` → `1.0.0` when it becomes `approved`. After that, semver: **MAJOR** when an obligation changes (a new MUST, a grade change, a rule removed or deprecated); **MINOR** for a new SHOULD or MAY rule or a new section; **PATCH** for wording, Notes, references and corrections with no change in obligation. `last_reviewed` is updated on every reviewed change.
- **The KB as a whole:** release `1.0.0` when all 66 documents are approved and the schema review is done, recorded in K000 and decision-log D-53. A Git tag `v1.0.0` is optional and is yours to create.
- **Schemas:** **choice made for you:** no per-file status or version; they are covered by the KB release version and the schema review decision. Alternative: add `x-kb-status` and `x-kb-version` keywords in `gen_w1_schemas.py`. Say if you prefer that.
- **Where the scheme is written:** a new short section in K001 §2 (prose, no new rule), so it is approved with K001 in step 1.

### Where each status change is made

| Documents | Edit in | How |
|---|---|---|
| 32 documents not generated (K014, K020–K024, K026, K027, K030, K031, K039–K044, K046–K055, K060, K061, K063, K098, K100, K111) | `kb/` | Edit the front matter |
| 23 frozen documents (D-32: K000, K010–K013, K015–K017; D-33: K025, K032–K038, K045, K062, K110; D-37: K071, K077–K079) | `kb/` | Edit the front matter; the generators skip them |
| K001, K099 (`gen_w1_docs.py`, not frozen) | **Recommended:** add both to `FROZEN` in `gen_w1_docs.py`, then edit `kb/` | Their status comes from the shared `COMMON` dict (line 62). Freezing them matches the build README rule ("once a human edits or approves a file in `kb/`, that file becomes the source of truth"), and K001 needs a text edit anyway |
| K070, K072–K076, K080, K082 (`gen_w3_playbooks.py`, not frozen) | `gen_w3_playbooks.py` lines 35–36 | Change the values in the shared `FM(...)` call (`status`, `version`, `owner`, `last_reviewed`). **Do not add or remove lines** (item 1 constraint). D-39 says edits to unfrozen playbooks live in this generator |
| K081 (`gen_w3_playbooks.py`) | lines 49–50 | Same, in the skeleton's `FM(...)` call |
| 11 schemas | — | No front matter (see version numbering) |

After the generator edits, the build is rerun (README rebuild order) and `kb_check.py` should still pass with the same count; `gitleaks dir` should still report 0.

### Order

| Step | What | Documents approved | Blocked by |
|---|---|---|---|
| 0 | This pack: criteria, owner, version scheme (D-53) | — | Your answers |
| 1 | K001: add the status, owner and version section; approve its text; freeze it. K000: correct the artifact count (77), the wave table and the KB version line | K000, K001 (2) | Step 0 |
| 2 | Flip layers 0–4 and the rest whose dependencies are met: K010–K017, K020–K027, K030–K055 except K042, K044, K054; K060–K063; K081, K098, K100, K111 | 47 | Step 1 |
| 3 | K110: re-check the OWASP Top 10 for Agentic Applications 2026 entry titles against the official PDF (needs network; flagged in D-34 X1 and in K110 itself), or accept the flag explicitly. Then K110 and its dependents | K110, K042, K044, K054 (4) | Step 2 |
| 4 | Review pack for K099 (report templates) and the schemas K088–K097 (never reviewed as a whole; D-32 excluded them), confirming K087 (D-51). Then the playbooks | K099, K070–K080, K082 (13) | Step 3 (K071–K073, K079, K080 also depend on K110) |
| 5 | KB release 1.0.0: K000 and decision log; optional tag | — | Steps 1–4 |

2 + 47 + 4 + 13 = 66. Steps 1 and 2 can be one pack and one commit.

### Not ready, and why

| Document | Reason | Fix |
|---|---|---|
| K001 KB authoring conventions | Text never approved (unchanged since `cbde57a`); has no status, owner or version scheme; gates 62 documents through `depends_on` | Step 1 |
| K000 KB index | Frozen in D-32, but its text was never approved on its own, and it is stale (74 vs 77 artifacts; W3 "draft") | Step 1 |
| K099 Report templates | Text never approved as a whole; only the T1 changes (D-47 A8). Playbooks K070, K071 and K074 depend on it | Step 4 |
| K110 External standards map | Agentic Applications 2026 entry titles are from a secondary source, flagged for re-check (D-34 X1) | Step 3 |
| K088–K097 schemas | Not reviewed as a whole (excluded from D-32); only individual fields were decided later (D-37, D-47, D-49). 10 playbooks depend on K088 or K090–K095 | Step 4 |
| 12 playbooks, K042, K044, K054 | Ready on their own content; wait only for the dependencies above | Steps 3–4 |

**Decision:** ☑ Approve criteria, version scheme and order as proposed ☐ Approve with changes (list) ☐ Reject — *Owner value:* ☑ `kb-maintainer` ☐ other: ______ — *Schemas:* ☑ covered by the KB release ☐ add `x-kb-status` / `x-kb-version` — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-53). — *Notes:*

## Not in this pack

- **Any status change itself.** Step 1 onwards each needs its own approval and commit.
- **GAP-I18N:** has no document, so it has no status to set. It stays an accepted open gap (D-42).
- **`catalog.json` status** (`written`, `planned`, …) is a different vocabulary and does not change.
- **Rule status:** all 384 rules are already approved.

## Appendix — Full inventory

Path is under `kb/`. "Rules approved" counts `- **Status:** approved` lines under `## Rules`. "Edit status in" shows where a front-matter change must be made; **bold** means the generator is the source of truth. "Ready" means ready on its own content; step 2 onwards also needs its dependencies (see Order).

| ID | Path (under kb/) | status | owner | version | last_reviewed | Rules approved | Approval basis | Edit status in | Readiness |
|---|---|---|---|---|---|---|---|---|---|
| K000 | `00-meta/README.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | frozen in D-32; text not itself approved | kb/ (gen_w1_docs.py FROZEN (D-32)) | Not ready: index stale (says 74 artifacts, catalog has 77; wave table out of date) |
| K001 | `00-meta/kb-conventions.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | none | **gen_w1_docs.py** | Not ready: text never approved; needs the status, owner and version sections |
| K010 | `01-governance/operating-principles.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 21/21 | D-32 | kb/ (gen_w1_docs.py FROZEN (D-32)) | Ready |
| K011 | `01-governance/authority-and-approval-gates.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 11/11 | D-32 | kb/ (gen_w1_docs.py FROZEN (D-32)) | Ready |
| K012 | `01-governance/evidence-and-verification-model.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 16/16 | D-32 | kb/ (gen_w1_docs.py FROZEN (D-32)) | Ready |
| K013 | `01-governance/classification-vocabularies.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 5/5 | D-32 | kb/ (gen_w1_docs.py FROZEN (D-32)) | Ready |
| K014 | `01-governance/definition-of-done.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 6/6 | D-34 | kb/ | Ready |
| K015 | `01-governance/exceptions-and-waivers.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 7/7 | D-32 | kb/ (gen_w1_docs.py FROZEN (D-32)) | Ready |
| K016 | `01-governance/traceability-model.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 6/6 | D-32 | kb/ (gen_w1_docs.py FROZEN (D-32)) | Ready |
| K017 | `01-governance/ssot-registry.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 4/4 | D-32 | kb/ (gen_w1_docs.py FROZEN (D-32)) | Ready |
| K020 | `02-lifecycle/requirements-engineering.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 8/8 | D-36 | kb/ | Ready; GAP-STORY open (accepted D-42) |
| K021 | `02-lifecycle/acceptance-criteria-and-edge-cases.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 6/6 | D-36 | kb/ | Ready |
| K022 | `02-lifecycle/planning-and-work-breakdown.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 11/11 | D-35 | kb/ | Ready |
| K023 | `02-lifecycle/architecture-decision-records.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 5/5 | D-36 | kb/ | Ready |
| K024 | `02-lifecycle/code-review.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 8/8 | D-34 | kb/ | Ready |
| K025 | `02-lifecycle/independent-verification.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 6/6 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K026 | `02-lifecycle/release-deployment-and-rollback.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 7/7 | D-35 | kb/ | Ready |
| K027 | `02-lifecycle/incident-response.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 6/6 | D-40 | kb/ | Ready |
| K030 | `03-standards/architecture-and-system-design.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 10/10 | D-36 | kb/ | Ready |
| K031 | `03-standards/code-quality-and-maintainability.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 15/15 | D-35, D-41 | kb/ | Ready |
| K032 | `03-standards/security/security-baseline.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 16/16 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K033 | `03-standards/security/authentication-and-sessions.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 6/6 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K034 | `03-standards/security/authorization-and-access-control.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 6/6 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K035 | `03-standards/security/input-handling-and-injection.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 5/5 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K036 | `03-standards/security/secrets-cryptography-and-environments.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 6/6 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K037 | `03-standards/security/supply-chain-security.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 9/9 | D-33, D-41 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K038 | `03-standards/security/logging-errors-and-abuse-resistance.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 7/7 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K039 | `03-standards/security/threat-modeling.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 8/8 | D-34 | kb/ | Ready |
| K040 | `03-standards/api-engineering.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 4/4 | D-36 | kb/ | Ready |
| K041 | `03-standards/database-engineering.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 4/4 | D-36 | kb/ | Ready |
| K042 | `03-standards/frontend-engineering.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 1/1 | D-36 | kb/ | Ready; GAP-FE open (accepted D-42) |
| K043 | `03-standards/ux-ui-and-design-system.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 11/11 | D-36 | kb/ | Ready |
| K044 | `03-standards/accessibility.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 3/3 | D-36 | kb/ | Ready |
| K045 | `03-standards/testing-and-quality-assurance.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 20/20 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K046 | `03-standards/performance-and-scalability.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 7/7 | D-36 | kb/ | Ready |
| K047 | `03-standards/observability-and-monitoring.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 8/8 | D-36 | kb/ | Ready |
| K048 | `03-standards/ci-cd-and-automation.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 9/9 | D-35 | kb/ | Ready |
| K049 | `03-standards/environments-and-infrastructure.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 3/3 | D-36 | kb/ | Ready |
| K050 | `03-standards/privacy-and-data-protection.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 6/6 | D-36 | kb/ | Ready |
| K051 | `03-standards/documentation.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 7/7 | D-36 | kb/ | Ready |
| K052 | `03-standards/cost-and-provider-management.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 4/4 | D-36 | kb/ | Ready |
| K053 | `03-standards/ai-agent-conduct-and-orchestration.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 15/15 | D-35 | kb/ | Ready |
| K054 | `03-standards/ai-llm-and-agent-security.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 13/13 | D-34 | kb/ | Ready |
| K055 | `03-standards/backend-engineering.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 5/5 | D-36 | kb/ | Ready |
| K060 | `04-profiles/supabase-postgresql.md` | draft | unassigned | 0.1.0 | 2026-11-18 | 17/17 | D-50 | kb/ | Ready |
| K061 | `04-profiles/_profile-template.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 4/4 | D-36 | kb/ | Ready; GAP-CODE open (accepted D-42) |
| K062 | `04-profiles/github-actions.md` | draft | unassigned | 0.1.0 | 2026-11-12 | 8/8 | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Ready |
| K063 | `04-profiles/php-composer.md` | draft | unassigned | 0.1.0 | 2026-11-17 | 14/14 | D-46 | kb/ | Ready |
| K070 | `05-playbooks/project-discovery.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K071 | `05-playbooks/engineering-audit.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | kb/ (gen_w3_playbooks.py FROZEN (D-37)) | Ready |
| K072 | `05-playbooks/security-audit-owasp-standards.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K073 | `05-playbooks/security-testing-wstg.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K074 | `05-playbooks/dead-code-and-wiring-audit.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K075 | `05-playbooks/review-validation.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K076 | `05-playbooks/requirements-to-qa-plan.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K077 | `05-playbooks/project-planning.md` | draft | unassigned | 0.1.0 | 2026-11-17 | no rules | D-43, D-44 (review vs sources) | kb/ (gen_w3_playbooks.py FROZEN (D-37)) | Ready |
| K078 | `05-playbooks/architecture-blueprint.md` | draft | unassigned | 0.1.0 | 2026-11-17 | no rules | D-43, D-44 (review vs sources) | kb/ (gen_w3_playbooks.py FROZEN (D-37)) | Ready |
| K079 | `05-playbooks/ux-audit.md` | draft | unassigned | 0.1.0 | 2026-11-17 | no rules | D-43, D-44 (review vs sources) | kb/ (gen_w3_playbooks.py FROZEN (D-37)) | Ready |
| K080 | `05-playbooks/framework-bootstrap.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K081 | `05-playbooks/_playbook-skeleton.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-43, D-44 (review vs sources) | **gen_w3_playbooks.py** | Ready |
| K082 | `05-playbooks/implementation-and-verification.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-48 | **gen_w3_playbooks.py** | Ready |
| K087 | `06-schemas/dependency-record.schema.json` | — (x-kb-id K087) | — | — | — | — | D-51 | **gen_w1_schemas.py** | No status field; decided D-51 |
| K088 | `06-schemas/approval.schema.json` | — (x-kb-id K088) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K089 | `06-schemas/waiver.schema.json` | — (x-kb-id K089) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K090 | `06-schemas/finding.schema.json` | — (x-kb-id K090) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K091 | `06-schemas/task.schema.json` | — (x-kb-id K091) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K092 | `06-schemas/test-case.schema.json` | — (x-kb-id K092) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K093 | `06-schemas/requirement.schema.json` | — (x-kb-id K093) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K094 | `06-schemas/trace-link.schema.json` | — (x-kb-id K094) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K095 | `06-schemas/control-assessment.schema.json` | — (x-kb-id K095) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K096 | `06-schemas/skill.schema.json` | — (x-kb-id K096) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K097 | `06-schemas/kb-document-and-rule.schema.json` | — (x-kb-id K097) | — | — | — | — | none as a whole (excluded from D-32) | **gen_w1_schemas.py** | No status field; needs schema review |
| K098 | `06-schemas/adr.template.md` | draft | unassigned | 0.1.0 | 2026-11-17 | no rules | D-40 | kb/ | Ready |
| K099 | `06-schemas/report-templates.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | none as a whole (T1 edits D-47) | **gen_w1_docs.py** | Not ready: text never approved as a whole |
| K100 | `07-checks/check-catalog.md` | draft | unassigned | 0.1.0 | 2026-11-18 | no rules | D-40 | kb/ | Ready |
| K110 | `08-references/external-standards-map.md` | draft | unassigned | 0.1.0 | 2026-11-12 | no rules | D-33 | kb/ (gen_w2_docs.py FROZEN_ALL (D-33)) | Conditional: OWASP Agentic 2026 entry titles from a secondary source (D-34 X1) |
| K111 | `08-references/tooling-catalog.md` | draft | unassigned | 0.1.0 | 2026-11-18 | no rules | D-35 | kb/ | Ready |
