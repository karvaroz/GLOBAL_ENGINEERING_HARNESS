---
id: K021
title: Acceptance Criteria and Edge Cases
layer: lifecycle
domains: [REQ, REQ-AC, REQ-EDGE, QA]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K013, K016, K020]
related: [K045, K092, K093, K014, K039, K022]
sources: [C196, C198, C129, D07 §2, D07 §3, D07 §15, D09 §3 4.10, D12 §3D, discovery/missing-coverage.md GAP-AC, discovery/missing-coverage.md GAP-EDGE]
supersedes: []
---

# Acceptance Criteria and Edge Cases

## Purpose

Acceptance criteria are a required field in the requirement, task and finding records, and READY requires them to be defined (GOV-VOC-005). The sources require them to be measurable (D07 §15) but give no format, no link from individual criteria to tests, and no approver (GAP-AC). They list edge cases to check (D07 §3, D09 §3 4.10, D12 §3D) but give no method for finding them (GAP-EDGE). This document fills both gaps; those rules are `origin: new`.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| QA-STRAT-008 | Every new feature has documented acceptance criteria and automated tests |
| QA-CASE-001 | Test-case fields, including type positive / negative / edge case |
| QA-CASE-002 | Functional test areas, including edge cases, invalid data, concurrency, state transitions |
| SEC-BIZ-001 | Business-logic abuse: race conditions, TOCTOU, duplicate operations, approval bypass, financial manipulation |
| GOV-TRC-001 | Every requirement links to a test case or a named blocker |
| GOV-VOC-005 | READY requires acceptance criteria to be defined |
| GOV-DOD-001 | Acceptance criteria met with evidence before VERIFIED |

## Rules

### REQ-AC-001 · MUST

Verify that every acceptance criterion is measurable: it states an observable result that a test or an inspection can confirm. Rewrite or query a criterion that uses an undefined judgement such as "fast", "secure" or "user-friendly".

- **Concepts:** C196
- **Sources:** D07§15
- **Origin:** source
- **Status:** approved
- **Verification:** Review of acceptance criteria before READY.
- **Enforceability:** E-JUDG
- **Checks:** —

### REQ-AC-002 · MUST

For each requirement, identify its positive and negative test cases, and its edge cases wherever the behaviour has limits, states, concurrency or unusual data.

- **Concepts:** C198
- **Sources:** D07§2; D07§3
- **Origin:** source
- **Status:** approved
- **Verification:** Traceability matrix shows positive and negative cases per requirement.
- **Enforceability:** E-STRUCT
- **Checks:** —

### REQ-AC-003 · MUST

Link each acceptance criterion to at least one test case that checks it, or to a named blocker. This extends GOV-TRC-001 from whole requirements to individual criteria.

- **Concepts:** C196
- **Sources:** missing-coverage.md GAP-AC
- **Origin:** new
- **Status:** approved
- **Verification:** Trace links from criteria to test cases (K092).
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Criterion-to-test link (GAP-AC). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### REQ-AC-004 · SHOULD

Write one behaviour per criterion. For interactive behaviour, use the form Given (precondition), When (action), Then (observable result). For other behaviour, write a single verifiable statement.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-AC
- **Origin:** new
- **Status:** approved
- **Verification:** Review of acceptance criteria.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Criteria format (GAP-AC). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### REQ-AC-005 · MUST

The human who owns the requirement, or the approver of the task, approves its acceptance criteria before the task becomes READY. An agent may propose criteria; they stay labelled as proposed until approved.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-AC
- **Origin:** new
- **Status:** approved
- **Verification:** Criteria carry an approver before the READY transition.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Who approves acceptance criteria (GAP-AC). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### REQ-AC-006 · SHOULD

Find edge cases systematically, and record which techniques were applied:

- boundary values and equivalence classes of each input;
- state transitions, including invalid ones;
- concurrent and duplicate operations;
- abuse and misuse cases (SEC-BIZ-001);
- failure of each dependency the behaviour relies on.

- **Concepts:** C129
- **Sources:** missing-coverage.md GAP-EDGE; D07§3; D09§3(4.10); D12§3D
- **Origin:** new
- **Status:** approved
- **Verification:** Test design records the techniques used per requirement.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Edge-case discovery method (GAP-EDGE); the areas come from the sources, the technique list is new. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).
