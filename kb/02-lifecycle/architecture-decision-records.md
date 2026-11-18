---
id: K023
title: Architecture Decision Records
layer: lifecycle
domains: [ARC, ARC-ADR]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K010, K011, K012, K017]
related: [K030, K098, K053, K022, K020]
sources: [C023, D10 §2, D05 §11, D11 §11, D02 §11, discovery/missing-coverage.md GAP-ADR]
supersedes: []
---

# Architecture Decision Records

## Purpose

GOV-PRIN-009 requires significant architecture and engineering decisions to be recorded and says the format is defined here and in K098. The sources ask for ADRs (D10 §2: "Create … Architecture Decision Records (ADRs) for important decisions") and a decisions template (D05 §11), but define no threshold, fields, lifecycle, approver or effect on later work (GAP-ADR). Those rules are `origin: new`.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-PRIN-009 | Record significant decisions as decision records |
| GOV-SSOT-001, GOV-SSOT-002 | ADR location: `docs/architecture/decisions/`, with an index in `docs/registers/`, unless the project already has a location (K017) |
| GOV-PRIN-021 | Cost class and alternatives before adopting a paid service |
| AI-ORCH-004 | Escalation when work would need a different decision |

K098 (ADR template) is planned. Until it exists, ADRs use the fields in ARC-ADR-002. The ADR statuses below are plain text; they are not yet a K013 vocabulary.

## Rules

### ARC-ADR-001 · MUST

Write an ADR when a decision does any of the following:

- adopts or replaces a language, framework, database, hosting provider or major library;
- changes the architecture style or the boundaries between modules or services;
- introduces new infrastructure, such as a queue, cache or separate service;
- changes an API contract, the data model or the permission model;
- sets a pattern the rest of the codebase must follow;
- accepts a significant trade-off, or departs from a standard;
- would be costly to reverse.

- **Concepts:** C023
- **Sources:** D10§2; missing-coverage.md GAP-ADR
- **Origin:** new
- **Status:** approved
- **Verification:** Review of changes in these categories for a linked ADR.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Threshold for "significant" (GAP-ADR). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### ARC-ADR-002 · MUST

An ADR records: a unique ID that is never reused; a title; its status; the date; the deciders; the context, meaning the problem and constraints, with evidence; the options considered; the decision; the consequences, including risks and costs; and links to related requirements, findings, tasks and ADRs.

- **Concepts:** C023
- **Sources:** D05§11; missing-coverage.md GAP-ADR
- **Origin:** new
- **Status:** approved
- **Verification:** ADR review against the field list; schema once K098 exists.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** ADR content (GAP-ADR); D05 §11 asks for the template but gives no fields. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### ARC-ADR-003 · MUST

An ADR is Proposed until a named human approver accepts or rejects it. An Accepted ADR is not changed in substance: a changed decision is a new ADR that supersedes it, and the old one is marked Superseded with a link to the new one. An ADR whose decision no longer applies, with no replacement, is marked Deprecated.

- **Concepts:** C023
- **Sources:** missing-coverage.md GAP-ADR
- **Origin:** new
- **Status:** approved
- **Verification:** ADR status history; Accepted ADRs name an approver.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Lifecycle and approver (GAP-ADR). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### ARC-ADR-004 · MUST

Accepted ADRs bind later work. An agent loads the accepted ADRs that apply to its scope and does not contradict or re-open them. When its work would need a different decision, it proposes a superseding ADR and escalates (AI-ORCH-004) instead of departing from the accepted one.

- **Concepts:** C023
- **Sources:** missing-coverage.md GAP-ADR
- **Origin:** new
- **Status:** approved
- **Verification:** Code review checks changes against accepted ADRs (CQ-REVIEW-003).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Binding effect on agents (GAP-ADR). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### ARC-ADR-005 · SHOULD

Record decisions still waiting for an answer in the decisions index, with who must decide and what each one blocks.

- **Concepts:** —
- **Sources:** D02§11
- **Origin:** source
- **Status:** approved
- **Verification:** Decisions index lists open questions with an owner.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** D02 §11 suggests `decisions.md` for "confirmed decisions and unresolved questions"; the source calls its deliverables suggested, hence SHOULD.
