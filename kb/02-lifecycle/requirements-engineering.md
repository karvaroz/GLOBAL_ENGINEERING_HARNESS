---
id: K020
title: Requirements Engineering
layer: lifecycle
domains: [REQ]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K012, K013, K016]
related: [K021, K022, K023, K039, K045, K076, K077, K093]
sources: [C271, C272, D02 §2, D02 OPERATING PRINCIPLES, D07 §1, D07 §2, D07 §4, D08 §3 A06, D13 §3, discovery/missing-coverage.md GAP-REQ, discovery/missing-coverage.md GAP-STORY, decision-log D-NEXT]
supersedes: []
---

# Requirements Engineering

## Purpose

This document covers how requirements are gathered, recorded and checked before they are planned (K022) and tested (K045). The sources only analyse requirements documents that already exist (D02 §2, D07 §1–2). Producing requirements for greenfield or new-feature work, statement quality, non-functional targets and change control were missing (GAP-REQ); the rules for them are `origin: new`.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| PLAN-001 | Project-understanding questions that precede requirements work |
| GOV-PRIN-002 | Never invent requirements, business rules or user roles |
| GOV-TRC-004 | Preserve original requirement IDs and source references |
| GOV-TRC-001 | Every requirement links to a test case or a named blocker |
| GOV-EVID-003, GOV-EVID-004 | Code or documentation existing does not mean a requirement is met |
| GOV-EVID-014 | Track implementation progress separately from verification |
| GOV-VOC-002, GOV-VOC-003 | Requirements use the P0–P3 priority scale, assigned by judgement |
| QA-DEF-001 | Defect and gap register, including requirement defects |
| QA-NFR-001 | Non-functional tests are measurable and use documented targets only |
| QA-JRN-001 | End-to-end journeys per user type; use cases link to them in `journey_refs` |

Acceptance criteria and edge cases are covered in K021. The requirement record format is `06-schemas/requirement.schema.json` (K093).

**Use cases (GAP-STORY).** A requirement can carry a use case in its K093 record: the roles involved (`roles`), `preconditions`, `goal`, `main_flow`, `alternate_flows`, `abuse_cases` and `journey_refs`. REQ-ENG-009 says when to fill them. The KB has no separate user-story format. A story sentence ("as a role, I want a goal, so that a business objective") can be read from `roles`, `goal` and `business_objective`. Splitting follows REQ-ENG-006 (one requirement per statement).

## Rules

### REQ-ENG-001 · MUST

Start requirements analysis by locating all documents that state requirements, in any format, and reading them in full. Decide which one is authoritative when they disagree. From each, extract all of the following it contains: requirements, business rules, constraints, dependencies, assumptions and acceptance criteria.

- **Concepts:** —
- **Sources:** D07§1
- **Origin:** source
- **Status:** approved
- **Verification:** Requirements inventory lists its source documents and the primary source of truth.
- **Enforceability:** E-STRUCT
- **Checks:** —

### REQ-ENG-002 · MUST

Record each requirement with the requirement schema (K093). Capture, where the information exists: name and description, business objective, expected behaviour, user roles involved, preconditions, current status, dependencies, technical considerations, acceptance criteria, testing requirements, security implications, evidence required, priority, estimated effort and outstanding questions. Record a missing item as an outstanding question rather than leaving it out silently.

- **Concepts:** C271
- **Sources:** D02§2; D07§2; D07§1
- **Origin:** source
- **Status:** approved
- **Verification:** Schema validation of the requirements inventory (K093).
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### REQ-ENG-003 · MUST

Identify requirement defects: missing, ambiguous, duplicate, conflicting, insufficiently detailed, undocumented, dependent on an external decision, and technically infeasible or risky. Record each defect on the requirement (`quality_issues`) and in the defect and gap register (QA-DEF-001).

- **Concepts:** C272
- **Sources:** D02§2; D07§1
- **Origin:** source
- **Status:** approved
- **Verification:** Requirements review; every defect appears in both places.
- **Enforceability:** E-JUDG
- **Checks:** —

### REQ-ENG-004 · MUST

Keep business requirements separate from technical implementation decisions. A requirement states what is needed and why. How it will be built goes in the requirement's technical considerations or in a decision record (K023).

- **Concepts:** —
- **Sources:** D02 OPERATING PRINCIPLES 5
- **Origin:** source
- **Status:** approved
- **Verification:** Requirements review.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** The source states the separation; where technical decisions are recorded is added here.

### REQ-ENG-005 · MUST

For greenfield and new-feature work, take requirements from identified sources: named stakeholders, documents or recorded decisions. Record each requirement's source in `source_ref`. An agent may propose a candidate requirement, but it is labelled as proposed (GOV-EVID-002) and is not planned or implemented until a human confirms it.

- **Concepts:** C271
- **Sources:** missing-coverage.md GAP-REQ
- **Origin:** new
- **Status:** approved
- **Verification:** Every requirement has a `source_ref`; proposed requirements are not linked to tasks.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Elicitation process (GAP-REQ). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### REQ-ENG-006 · SHOULD

Write each requirement statement so that it is necessary, singular (one requirement per statement), unambiguous (one possible interpretation), feasible, verifiable and traceable to a business objective.

- **Concepts:** C272
- **Sources:** missing-coverage.md GAP-REQ
- **Origin:** new
- **Status:** approved
- **Verification:** Requirements review against the listed qualities.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Statement-quality criteria (GAP-REQ). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### REQ-ENG-007 · MUST

A non-functional requirement states a measurable target and where the target comes from: a stakeholder, a contract, a regulation, a service-level objective or a measured baseline. A non-functional requirement without a sourced target is recorded as an outstanding question. Its target is never filled with an invented number.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-REQ; D07§9
- **Origin:** new
- **Status:** approved
- **Verification:** Every NFR has a target with a source, or an outstanding question.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** NFR target sourcing (GAP-REQ); complements QA-NFR-001 on the requirement side. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### REQ-ENG-008 · MUST

Once a requirement has been accepted, record every later change to it: what changed, why, who approved the change, and when. Keep its ID. Re-check the tasks and test cases linked to it, and update or re-open them as needed.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-REQ
- **Origin:** new
- **Status:** approved
- **Verification:** Requirement change history; linked tasks and tests show a re-check after each change.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Change control (GAP-REQ). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### REQ-ENG-009 · SHOULD

When a requirement describes how a user role interacts with the system, record it as a use case in its K093 record: the goal, the main flow from start to end with the expected outcome at each important step, the alternate flows (including error and recovery), the abuse cases, and the journeys that cover it. Take the content from the requirement's sources. Do not invent roles, steps or business rules (GOV-PRIN-002). Record a missing part as an outstanding question.

- **Concepts:** C271, C200, C129
- **Sources:** D07§4; D07§2; D08§3 A06; D13§3; missing-coverage.md GAP-STORY; decision-log D-56
- **Origin:** new
- **Status:** approved
- **Verification:** Requirements review: each requirement that describes a user interaction has the use-case fields, or an outstanding question for each missing part. Schema validation of the fields (K093).
- **Enforceability:** E-JUDG
- **Checks:** CHK-SCHEMA-VALID
- **Note:** Use-case shape (GAP-STORY). The fields are optional in K093, so existing records stay valid. Abuse cases feed threat modeling (SEC-TM-003) and edge-case design (REQ-AC-006); journeys are tested under QA-JRN-001. Approved by Karina Vargas Rios on 2026-11-18 (D-59, GAP-STORY and GAP-FE pack).

### REQ-ENG-010 · SHOULD

Write a security requirement as a property of the system, in the form "The system MUST …", in the project's own words, and cite the ASVS requirement it implements by ID (K110). Do not copy ASVS text into the requirement: ASVS states each item as a verification ("Verify that …"), which is an assessment, not a requirement (D-25). Write an ASVS documentation requirement (the first section of a chapter) as a requirement on the project's security documentation, linked to the implementation requirement it supports.

- **Concepts:** C272, C112
- **Sources:** missing-coverage.md GAP-SECREQ; decision-log D-25; ASVS 5.0.0 "Documented security decisions" (K110)
- **Origin:** new
- **Status:** approved
- **Verification:** Requirements review: security requirements are positive statements with ASVS IDs and no copied ASVS text.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Complements REQ-ENG-006 (statement quality). Also keeps CC BY-SA 4.0 text out of project records (D4). Approved by Karina Vargas Rios on 2026-11-18 (D-60, GAP-SECREQ approval pack).

### REQ-ENG-011 · MUST

When a new product or module is specified from supplied material (ideas, notes, documents, sketches, spreadsheets), keep a source register. It lists each document once, with an ID `SRC-<nnn>`, its location, the date received and a hash of the original, or the reason it could not be read. It lists each statement in the material that says what the product must do, be or avoid, or that limits it, with an ID `SRC-<nnn>-S<nn>` and its place in the document. Each statement has exactly one outcome (K013 `statement_outcome`) before the design is approved. Only the owner decides that a statement is DEFERRED or REJECTED. A requirement names the statements it comes from in `source_ref`.

- **Concepts:** C271
- **Sources:** discovery/greenfield-playbook-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** The source register has an outcome for every statement; a reviewer who did not write it picks passages from the originals and finds each one in the register, and follows REQUIREMENT outcomes to the requirement.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by the KB maintainer (D-NEXT).
