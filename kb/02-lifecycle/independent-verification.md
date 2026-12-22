---
id: K025
title: Independent Verification
layer: lifecycle
domains: [GOV, AI-VERIFY]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.1
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K011, K012, K013]
related: [K075, K073, K024]
sources: [D04, D09 §6, C044, C045, C141, C266, decision-log D-03c]
supersedes: []
---

# Independent Verification

## Purpose

This is the maker/checker stage of the harness: claims are re-verified independently before anyone relies on them. It covers both external review documents (D04) and claims made in documentation (D09 §6).

Governance rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-EVID-015 | Never accept prior reports as fact |
| GOV-EVID-006 | Retest before declaring something fixed |
| GOV-EVID-009 | Trace execution paths, not keywords |
| GOV-PRIN-014 | Scope and exclusions |
| GOV-EVID-018 | Close every candidate: finding or named ruled-out control |

## Rules

### AI-VERIFY-001 · MUST

A code change is verified by an agent session or person other than its author. This extends GOV-AUTH-011 (review) to verification.

- **Concepts:** C266
- **Sources:** D04§ROLE; D09§6; decision-log D-03c; consolidation-plan §6.2 CHK-VERIFIER-INDEPENDENT
- **Origin:** decision
- **Status:** approved
- **Verification:** Session/identity comparison.
- **Enforceability:** E-DET
- **Checks:** CHK-VERIFIER-INDEPENDENT

### AI-VERIFY-002 · MUST

For every in-scope finding from an external review or audit, answer all of these with evidence:

1. Does the issue exist?
2. Is the original description accurate?
3. What is the root cause?
4. What is the actual impact?
5. Can it be reproduced or demonstrated?
6. Is there already a partial or complete fix?
7. Are there related problems that were not identified?
8. What evidence supports the conclusion?

- **Concepts:** C044
- **Sources:** D04§3
- **Origin:** source
- **Status:** approved
- **Verification:** Review-validation extension of K090.
- **Enforceability:** E-STRUCT
- **Checks:** —

### AI-VERIFY-003 · MUST

Give every external finding a validation_status (K013) with supporting evidence. Never ignore a finding silently, including false positives and already-fixed items.

- **Concepts:** C044
- **Sources:** D04§3; D04 §10
- **Origin:** source
- **Status:** approved
- **Verification:** Traceability appendix (report template T5).
- **Enforceability:** E-STRUCT
- **Checks:** CHK-FINDING-DISPOSITION

### AI-VERIFY-004 · MUST

Do not limit verification to the supplied document. Review the relevant code independently, and record additional problems as new findings, each with concrete evidence.

- **Concepts:** C266
- **Sources:** D04§ROLE; D09§6; D04 §4
- **Origin:** source
- **Status:** approved
- **Verification:** New-findings section present.
- **Enforceability:** E-STRUCT
- **Checks:** —

### AI-VERIFY-005 · MUST

For every documented control:

- locate the implementation;
- verify that it is active;
- identify the applications and endpoints it covers;
- inspect how it is enforced;
- check for bypasses;
- inspect the related tests;
- record any gap between the documentation and the implementation.

Record the result as control_claim_status (K013).

- **Concepts:** C045, C006
- **Sources:** D09§6; D07§1; D08§2; D09§1.3; D10§1; D12§4
- **Origin:** source
- **Status:** approved
- **Verification:** Existing-controls validation report.
- **Enforceability:** E-STRUCT
- **Checks:** —

### AI-VERIFY-006 · MUST

A passing unit test does not by itself establish that a control is secure in production. Record the environment in which each verification happened (GOV-EVID-013).

- **Concepts:** C192
- **Sources:** D06§7; D09§6
- **Origin:** source
- **Status:** approved
- **Verification:** evidence_level per control.
- **Enforceability:** E-DET
- **Checks:** —
