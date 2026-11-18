---
id: K039
title: Threat Modeling
layer: standard
domains: [SEC, SEC-TM, ARC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K012, K013, K016, K032]
related: [K030, K020, K045, K054, K078, K110]
sources: [C029, C073, C144, D08 A06, D09 §2, D11 §8, discovery/missing-coverage.md GAP-TM]
supersedes: []
---

# Threat Modeling

## Purpose

The sources assess trust boundaries, attack surface and attack paths after the fact (D08 A06, D09 §2, D11 §8; C073, C144), but give no design-time method (GAP-TM). Without one, "secure by design" (GOV-PRIN-011) has no process behind it.

This standard defines when a threat model is made, what it contains, how threats are found, and how each threat links to requirements and tests. It is the structured method that SEC-BASE-016 refers to.

Everything here is `origin: new`. All rules were approved by Karina Vargas Rios on 2026-11-17 (D-34).

## Method

The method follows the four questions of the Threat Modeling Manifesto, using STRIDE per element:

| Question | Output |
|---|---|
| 1. What are we working on? | System model: data-flow diagram with trust boundaries |
| 2. What can go wrong? | Threat list (STRIDE per element and per boundary-crossing flow; abuse cases) |
| 3. What are we going to do about it? | Disposition per threat, linked to requirements and tests |
| 4. Did we do a good enough job? | Review record and residual-risk acceptance |

**STRIDE categories:** Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.

Default location: `docs/security/threat-model.md`, following the D-08 layout. An existing project location overrides it (GOV-SSOT-002).

## Rules

### SEC-TM-001 · MUST

Create or update a threat model when any of these happens:

- a new system or service is designed (greenfield);
- a trust boundary is added or changed, including a new external integration;
- the authentication or authorization model changes;
- a new category of sensitive data is stored, processed or transmitted;
- an LLM or agent capability is added (K054);
- a significant architecture change is planned.

For any other change that touches security-sensitive code, record in the task that the threat model needs no update, and why.

- **Concepts:** C029
- **Sources:** D11§8; missing-coverage.md GAP-TM
- **Origin:** new
- **Status:** approved
- **Verification:** Task review against the trigger list.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### SEC-TM-002 · MUST

A threat model contains:

- scope, version, date, authors and reviewers;
- a system model: components, data stores, external entities, data flows and trust boundaries;
- assets and their sensitivity;
- entry points;
- assumptions;
- the threat list (SEC-TM-004);
- residual risks, each with a named owner.

- **Concepts:** C073, C144
- **Sources:** D08§5P1; D09§2; D11§8; missing-coverage.md GAP-TM
- **Origin:** new
- **Status:** approved
- **Verification:** Artifact review against this list.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### SEC-TM-003 · MUST

Identify threats systematically: apply each STRIDE category to every element of the system model and to every data flow that crosses a trust boundary. Add abuse cases for sensitive business workflows.

- **Concepts:** C144
- **Sources:** D08 A06; D08§9; missing-coverage.md GAP-TM
- **Origin:** new
- **Status:** approved
- **Verification:** Threat list shows STRIDE coverage per element and boundary flow.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### SEC-TM-004 · MUST

Record each threat with: an ID, the affected element or flow, its STRIDE category, a description, the reasoning about likelihood and impact, a severity (K013), and one disposition:

- **mitigate:** linked to the security requirement or control that addresses it;
- **avoid:** the design is changed to remove the threat;
- **transfer:** responsibility moves to a named third party;
- **accept:** a named human approves the residual risk. Accepting a risk that a MUST rule covers requires a waiver (K015), and GOV-EXC-005 still applies.

- **Concepts:** C144
- **Sources:** missing-coverage.md GAP-TM
- **Origin:** new
- **Status:** approved
- **Verification:** Every threat row has a disposition; accepted risks name an approver.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### SEC-TM-005 · MUST

Each mitigation becomes a security requirement that is traced to at least one test case or a named blocker (GOV-TRC-001). A threat is not marked mitigated until that test has passed.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-TM; missing-coverage.md GAP-SECREQ
- **Origin:** new
- **Status:** approved
- **Verification:** Trace links: threat → requirement → test case → result.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### SEC-TM-006 · MUST

For an existing system, build the system model from the actual code, configuration and infrastructure (GOV-PRIN-001). Trace each element to a file or configuration. Label any element that could not be traced as an assumption.

- **Concepts:** C073
- **Sources:** D09§2; D11§8; missing-coverage.md GAP-TM
- **Origin:** new
- **Status:** approved
- **Verification:** Elements carry evidence references or an assumption label.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### SEC-TM-007 · SHOULD

Someone other than its author reviews the threat model before the design it covers is approved. Record the review date and what changed.

- **Concepts:** C266
- **Sources:** missing-coverage.md GAP-TM
- **Origin:** new
- **Status:** approved
- **Verification:** Review record in the artifact.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### SEC-TM-008 · SHOULD

Where they apply, map threats to OWASP Top 10:2025 categories and CWE IDs as pinned in K110, so that threat-model output and security findings use the same references.

- **Concepts:** —
- **Sources:** decision-log D-17; missing-coverage.md GAP-TM
- **Origin:** new
- **Status:** approved
- **Verification:** Threat rows carry K110 references.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).
