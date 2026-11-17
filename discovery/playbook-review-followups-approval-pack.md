# Playbook Review Follow-ups — Approval Pack

**Prepared:** 2026-11-17 · **Source:** `playbook-review-pack.md` (signed off by Karina Vargas Rios on 2026-11-17, D-43) · **Decision ID if approved:** D-44 · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-17 (decision-log D-44)

The review found 0 Lost and 19 Changed rows across 205, plus defects that turned up during the review. This pack turns them into 18 decisions in three groups:

- **A. Defects:** formatting and stale references. They change no meaning.
- **B. Gaps you may want closed:** each one restores or records something from your prompts. Several offer options.
- **C. Deliberate changes to confirm as they are:** no KB change.

**Nothing is drafted in `kb/` yet.** After you decide, the approved items are made in the generators. A full rebuild must reproduce `kb/`, `kb_check.py` must pass, and `dist/adapters` is regenerated where rules change.

## Summary

| # | Item | From review rows | Where | Proposed |
|---|---|---|---|---|
| A1 | Misplaced governing-rule rows, plus a check that stops it recurring | K071, K077, K078, K079 notes | 4 playbooks, `kb_check.py`, K081 | Fix |
| A2 | Stale "planned" and "until … exists" references | K080 D05 §11, §15; K072 §4, §8 | K051, K111, K072, K080 | Fix |
| A3 | Skeleton mapping table incomplete | K081 | K081, decision log | Fix |
| B1 | Doppler checklist removed in D-37 | K078 D11 §5 | K078 | Restore as INFO example |
| B2 | Your roadmap priority order | K078 D11 §12 | K078 | Restore as INFO example |
| B3 | Two D01 implementation rules not stated | K074 D01 §6 | K010, K041 | Amend 1 rule, add 1 rule |
| B4 | "Existing ≠ used" not stated in discovery | K080 D05 §3; K070 D05 | K070 | One sentence |
| B5 | Finding has no status or prerequisites field | K080 D10 §5; K071 D12 §5 | K016 or K090 | Option a or b |
| B6 | "Partially implemented" has no status | K080 D05 §9 (also K071 D12 §2 note) | K013 synonyms | Add mapping |
| B7 | Tooling catalog has no candidates for 8 categories | K080 D05 §6; K080 D10 §3 | K111 | Research task |
| B8 | Supabase items with no home; D-14 backlog does not exist | K080 D06 §6 | gap register | Create profile backlog |
| B9 | "Secure SDLC" maps to nothing (OUT-10) | K080 D06 §2 | K110, outdated-content | Option a or b |
| B10 | "Automation first" and "test before refactoring" | K080 D05 §2 | K010 | Option a or b |
| C1 | Docs layout: 12 folders became 6 (D-08) | K080 D10 §12; K078 D11 §11 | — | Accept as is |
| C2 | Audit deliverables: 8 documents became 1 report and registers | K071 D03 §10 | — | Accept as is |
| C3 | Verdict split into `verdict` and `evidence_level` | K071 D12 §4 | — | Accept as is |
| C4 | Coverage expectations stay undefined (D-26) | K080 D10 §9 | — | Accept as open |
| C5 | Developer Guide replaces Secure Coding Practices; versions pinned | K080 D06 §2 (that part) | — | Accept as is |

Every one of the 19 Changed rows is covered above. K070's D05 row and K080 D05 §3 are the same finding (B4 and C1).

---

## A. Defects

### A1 — Misplaced governing-rule rows

**Problem:** D-37 (and D-39 for K071) added rule rows below the *last* table in the playbook instead of the Governing rules table. Those rules are missing from the Governing rules table, and one table no longer renders.

| Playbook | Rows | Landed in |
|---|---|---|
| K071 Engineering Audit | 1 (SEC-BASE-006) | Outputs table, between header and separator, which breaks it |
| K077 Project Planning | 18 (PLAN, REQ-ENG, AI-ORCH, GOV-VOC-005) | Final report A–K table, between D and E |
| K078 Architecture Blueprint | 18 (ARC-DES, CICD-PIPE, REL-DEPLOY, INF-ENV, INF-COST, SEC-TM-001) | Outputs table |
| K079 UX Audit | 11 (UX-UI, UX-DS, UX-A11Y) | Outputs table |

**Fix:**
1. Move each row to its playbook's Governing rules table, in `gen_w3_playbooks.py`.
2. Add a new blocking check **CHK-KB-PLAYBOOK-TABLES**: in every playbook, rule-ID rows appear only in the Governing rules table, and every table's header is followed by a separator row. It fails on today's files and passes after step 1.
3. Add an author rule to K081: "Rule rows go only in the Governing rules table."

No skill block changes: the rule IDs are already in each skill's `applicable_standards`.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### A2 — Stale references

| Where | Now says | Change to |
|---|---|---|
| K051 DOC-ENG-005 template table | "K023, K098 (planned)" | "K023, K098" |
| K051 DOC-ENG-005 template table | "K046 (planned)" | "K046" |
| K111 tooling catalog, Observability | "The standard for this area is K047 (planned)." | "… is K047." |
| K072 step 2 | "Record privacy and sensitive-data protection as a gap until K050 exists." | "Assess privacy and sensitive-data protection against K050." |
| K072 step 6 | "Follow K062 until K111 exists" | "Take candidates from K111 and the CI rules from K062" |
| K080 stage D | "Generate `AGENTS.md` from K010, K011 and K053" | "Generate `AGENTS.md` and `CLAUDE.md` with `kb/tools/gen_adapters.py` (rules from K010, K011, K053 and K054)" |

The DOC-ENG-005 edits touch the table inside an approved rule, not its statement. `AGENTS.md` does not include that table. A KB-wide scan found no other "(planned)" or "until K… exists" references to documents that now exist.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### A3 — Skeleton mapping table (K081)

1. Add the three unmapped D-07 fields to K081's table:
   - `required_evidence` from Procedure (the evidence each step requires);
   - `acceptance_criteria` from Completion criteria;
   - `depends_on` from Governing rules (rule IDs, as D-07 defines it).
2. Record in the decision log, as a clarification of D-07: `skill.schema.json` has 18 required fields, D-07's 15 plus the identifiers `id`, `name` and `modes`.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

---

## B. Gaps you may want closed

### B1 — Doppler checklist (K078 §5)

**Problem:** D11 §5 listed 10 Doppler-specific points. D-37 removed them from K078. SEC-SECRETS-003 keeps five generic capabilities, and the Doppler profile (CF-14) is not scheduled.

**Options:**
- **a (recommended):** restore the 10 points in K078 step 5 as an **INFO** example: "If the project uses Doppler, cover: project and environment structure; secret references and configuration; local developer access; CI/CD authentication; staging and production integration; rotation; access control; auditability; prevention of credential exposure." GOV-PROF-004 allows a product to be named as a non-binding example.
- **b:** write a minimal Doppler profile (K06x) with these points as profile rules. This is more work, and Doppler would need re-verification.

**Decision:** ☑ a ☐ b ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B2 — Your roadmap priority order (K078 §12)

**Problem:** D11 §12's eight-step order (security, reliability, environment isolation, CI/CD, testing, monitoring, cost, scalability) was replaced by D-18 and is not kept even as an example.

**Proposed:** add it to K078 step 10 as an **INFO** example, as D-18 already does for D10 §15's phase list. D-18 dependency ordering stays the rule.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B3 — Two D01 implementation rules (K074 §6)

**Proposed:**
1. **Amend GOV-PRIN-004** (K010), applied after approval. Add before the "After each batch" list: "Before each batch, state what it will change and why."
2. **New rule DB-ENG-00N · SHOULD** (K041), `origin: new`: "Add a migration only when a schema or data change requires one, using the project's existing migration tool and conventions." Sources: D01 §6.

The first changes an approved rule that `AGENTS.md` includes, so `dist/adapters` is regenerated.

**Decision:** ☑ Approve both ☐ Approve 1 only ☐ Approve 2 only ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B4 — "Existing ≠ used" in discovery (K070)

**Proposed:** add to K070 step 3: "Existence is not use: do not treat a dependency, feature or endpoint as used just because it exists (GOV-EVID-003, CQ-DEAD-001)." This is playbook text only, with no new rule. The other half of the row (the separate inventory file) is C1.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B5 — Finding status and prerequisites

**Problem:** D10 §5 and D12 §5 give each finding an implementation status, and D12 gives it dependencies. K090 has neither field. Both reach a finding only through its tasks or `disposition_note`.

**Options:**
- **a (recommended):** no schema change. Add a paragraph to K016 saying how to read them:
  - a finding's status is its disposition (GOV-TRC-002) plus the `work_status` of its linked tasks;
  - its prerequisites are those tasks' `depends_on`.
- **b:** add two optional fields to `finding.schema.json`, `status` (a new vocabulary) and `prerequisites` (task or finding IDs), with fixtures. This means two places to keep in sync with tasks.

**Decision:** ☑ a ☐ b ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B6 — "Partially implemented"

**Proposed:** add a synonym to `vocabularies.json`: "Partially implemented (D05, D12)": "IN_PROGRESS for tasks; the PARTIAL verdict for controls". This adds no new status value.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B7 — Tooling catalog gaps (K111)

**Problem:** K111 has no candidates for 8 categories:
- unit, integration and end-to-end test frameworks;
- performance testing;
- accessibility testing;
- code coverage;
- build validation;
- licence auditing;
- duplication and complexity metrics.

The rules still require evaluating them.

**Proposed:** a research task, not content now. For each category, add stack-neutral candidates to K111 with licence, cost and a `verified_on` date. Stack-specific test frameworks go to technology profiles (K061). Until then the gap stays visible in the K111 notes.

**Decision:** ☑ Approve the task ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B8 — Supabase items with no home (K080 D06 §6)

**Problem:** Edge Function authentication, storage bucket policies and database grants have no home while K060 is deferred. The "consolidation backlog" that D-14 refers to was never created.

**Proposed:** add a **Profile backlog** section to `gap-register.md` that lists, per deferred profile, the source content waiting for it:
- **K060 Supabase:** Edge Function auth, storage bucket policies, database grants (D06 §6).
- **Doppler:** only if B1 = b.

D-14 then points to a real list.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B9 — "Secure SDLC" (OUT-10)

**Problem:** D06 §2 names a Secure SDLC with no framework. OUT-10 was never decided.

**Options:**
- **a (recommended):** close OUT-10 as "no external framework adopted". The KB's lifecycle layer (K020–K027), with threat modelling (K039) and the security standards, is the secure development lifecycle. Record this in K110 and `outdated-content.md`.
- **b:** pin an external framework (for example NIST SSDF or OWASP SAMM) in K110. It would need version verification and a mapping, and is more work.

**Decision:** ☑ a ☐ b ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

### B10 — "Automation first" and "test before refactoring" (K080 D05 §2)

**Problem:**
- D05 principle 7 (automation first) is spread across CICD-PIPE-001/002/004.
- Principle 9 (test before refactoring) binds only during bootstrap (D-18).

**Options:**
- **a (recommended):** accept as is. The CI rules carry automation. For refactoring, the REFACTOR Definition of Done already requires existing tests to pass unweakened (GOV-DOD-004).
- **b:** add **GOV-PRIN-022 · SHOULD**, `origin: new`: "Before refactoring code that has no tests covering the behaviour being changed, add those tests first."

**Decision:** ☑ a ☐ b ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").

---

## C. Deliberate changes to confirm as they are

These were decided earlier and are recorded as Changed so the change is visible. Confirming them means no KB change.

| # | Change | Decided in | Confirm |
|---|---|---|---|
| C1 | `docs/` layout reduced from D10's 12 folders to 6; separate inventory, ADR-index, roadmap and risk files merged into reports, registers and link stubs | D-08 | ☑ |
| C2 | D03's 8 audit documents became one T2 report plus findings and tasks registers | CF-04, D-08 | ☑ |
| C3 | D12's 8 classifications split into `verdict` plus `evidence_level` (plus environment) | CF-02, D-23 | ☑ |
| C4 | Coverage expectations stay undefined; GAP-TEST stays partly open | D-26 | ☑ |
| C5 | OWASP Developer Guide replaces the archived Secure Coding Practices; Top 10 and ASVS pinned to 2025 and 5.0.0 | D-29, D-17 | ☑ |

**Decision:** ☑ Confirm all ☐ Confirm with exceptions — *Notes:* Approved by Karina Vargas Rios on 2026-11-17 ("approve all recommended").
