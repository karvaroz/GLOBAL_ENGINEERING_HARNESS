---
id: K014
title: Definition of Done
layer: governance
domains: [GOV, GOV-DOD]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K011, K012, K013, K016]
related: [K024, K025, K045, K015, K017]
sources: [C063, D05 §4, D05 §11, discovery/missing-coverage.md GAP-DOD]
supersedes: []
---

# Definition of Done

## Purpose

D05 names a Definition of Done twice (§4 #22, §11 "Establish a clear Definition of Done") but never defines it (GAP-DOD). This document defines it.

The work-status lifecycle (GOV-VOC-005) already says **when** a task may move to VERIFIED and DONE. This document says **what must be true** first: a universal checklist for every task, plus extra items per `task_type` (K013).

Everything here is `origin: new`. All rules were approved by Karina Vargas Rios on 2026-11-17 (D-34).

## How the checklist relates to other rules

Most checklist items are not new obligations. They point to the rule that already requires them, so this document is the single place where those obligations are gathered for a completion check. The rule text stays in its home document.

### Universal checklist (every task that changes tracked files)

| # | Item | Home rule |
|---|---|---|
| U1 | Acceptance criteria are met, each with evidence | GOV-EVID-013, GOV-EVID-016 |
| U2 | Linked to its requirement or finding, and to its milestone | GOV-TRC-003 |
| U3 | Reviewed by someone other than the author | GOV-AUTH-011, K024 |
| U4 | Verified by someone other than the author | AI-VERIFY-001 |
| U5 | Relevant tests, lint, type checks and build were run and pass | GOV-PRIN-004 |
| U6 | No existing functionality lost without named approval | GOV-PRIN-003, GOV-AUTH-005 |
| U7 | No suppressed finding without a waiver; no weakened test or threshold | GOV-PRIN-010, GOV-EXC-002 |
| U8 | No secrets or personal data introduced in code, logs, fixtures or docs | GOV-PRIN-017, SEC-SECRETS-001, SEC-LOG-001 |
| U9 | Documentation updated in the same change | GOV-SSOT-003 |
| U10 | Registers updated in place (findings, decisions, waivers, debt) | GOV-PRIN-019 |
| U11 | Limitations and unverified items are reported | GOV-PRIN-020 |

### Extra items per task type

| task_type | Extra items | Home rule |
|---|---|---|
| FEATURE | Documented acceptance criteria and automated tests for them | QA-STRAT-008 |
| BUGFIX | A regression test that fails before the fix and passes after; root cause recorded | QA-STRAT-007, GOV-DOD-004 |
| SECURITY_FIX | Vulnerability retested; finding updated with the retest evidence; security review pass | GOV-EVID-006, CQ-REVIEW-004 |
| REFACTOR | Behaviour unchanged: existing tests pass without being weakened; no public contract changed | GOV-PRIN-003, GOV-DOD-004 |
| REMOVAL | Named approval for each removed item; no remaining references; docs updated | GOV-AUTH-005 |
| DOCS | Content matches the implementation; links and references resolve | GOV-SSOT-003 |
| AUDIT | Report validates against its schema; every finding has evidence and a task or disposition; no tracked files changed beyond declared outputs | GOV-TRC-002, GOV-AUTH-002 |
| CHORE | Build and tests pass; any new or changed dependency has a dependency record | GOV-PRIN-005 |

U3–U5 do not apply to AUDIT tasks, which change no code. U3–U4 do not apply to DOCS tasks unless the project's own conventions require review of documentation.

## Rules

### GOV-DOD-001 · MUST

A task moves to VERIFIED only when every item of the universal checklist and every extra item for its `task_type` is satisfied with an evidence reference, or is marked NOT_APPLICABLE with a justification.

- **Concepts:** C063
- **Sources:** D05§4; D05§11; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Task record review: every checklist item has a status and an evidence reference or justification.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-002 · MUST

Record the Definition of Done in the task itself, as a checklist that lists each item, its status (met, not met, NOT_APPLICABLE) and its evidence reference or justification. A claim that a task is done without this checklist is not accepted.

- **Concepts:** C063
- **Sources:** D05§11; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Task record review: the `dod` field of task.schema.json (K091), one entry per item with status MET, NOT_MET, WAIVED (with `waiver_id`) or NOT_APPLICABLE (with a justification) (D-47, D-49).
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-003 · MUST

When any checklist item is not met, the task does not advance. It stays IN_PROGRESS, or becomes BLOCKED with the blocker named, and the report lists the unmet items. Partial completion is reported as partial, never as done.

- **Concepts:** C063
- **Sources:** D05§11; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Status transition review against the checklist.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-004 · MUST

A BUGFIX task records the root cause of the defect. A REFACTOR task demonstrates unchanged behaviour: the existing tests pass without being modified to weaken them, and no public contract (API, schema, URL, permission) changes.

- **Concepts:** C063
- **Sources:** missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Review of the task record and the diff of test files.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-005 · SHOULD

A project may add items to the Definition of Done in its own owner artifact (K017). It removes a universal item only through a waiver (K015) when the item derives from a MUST rule.

- **Concepts:** C063
- **Sources:** missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Review of the project's Definition of Done against this document.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-006 · MUST

A milestone is done only when each of its tasks is DONE, or has been removed from the milestone with recorded human approval.

- **Concepts:** C063
- **Sources:** D02§9; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Milestone register review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).
