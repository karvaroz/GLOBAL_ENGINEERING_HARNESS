---
id: K039
title: Threat Modeling
layer: standard
domains: [SEC, SEC-TM, ARC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.1.0
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K012, K013, K016, K032]
related: [K030, K020, K045, K054, K078, K110]
sources: [C029, C073, C144, D08 A06, D09 §2, D11 §8, discovery/missing-coverage.md GAP-TM, decision-log D-81]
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

The threat model's scope records the project's ASVS 5.0.0 level (SEC-TM-009).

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

### SEC-TM-009 · MUST

Record the project's target OWASP ASVS 5.0.0 level (L1, L2 or L3, as pinned in K110) in the scope of the threat model (SEC-TM-002), with:

- the reason, based on the sensitivity of the data and functions the system handles and what its users expect;
- the ASVS chapters or sections that do not apply, each with a reason (for example V17 when the system uses no WebRTC);
- the human who chose the level, and the date.

A human chooses the level. An agent may propose one, labelled as proposed (GOV-EVID-002). Until a level is chosen, record it as an outstanding question and do not assume one. A later change of level is recorded like a change to an accepted requirement (REQ-ENG-008).

- **Concepts:** C112, C029
- **Sources:** missing-coverage.md GAP-SECREQ; licence-policy-and-gaps-pack.md §B.1; ASVS 5.0.0 "Which level to achieve" (asvs.owasp.org, K110)
- **Origin:** new
- **Status:** approved
- **Verification:** The threat model's scope names a level, a reason, the excluded chapters with reasons, an approver and a date.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-ASVS-LEVEL-RECORDED
- **Note:** No default level is set (D1). ASVS itself says most applications should strive for L2; that is input to the human's choice, not a KB default. Approved by Karina Vargas Rios on 2026-11-18 (D-60, GAP-SECREQ approval pack).

### SEC-TM-010 · MUST

Before a feature is planned (K022), write its security requirements when it adds or changes any of: authentication, sessions or tokens; authorization; input or file handling; an API; sensitive data; secrets or cryptography. Record each as a requirement (K093) with `kind: security` that:

- states a property the system has (REQ-ENG-010);
- lists in `asvs_5_0` the ASVS 5.0.0 requirements it implements, from the chapters in scope at or below the project's level (SEC-TM-009), using the mapping in K110;
- is linked DERIVED_FROM each threat it mitigates (SEC-TM-005), where a threat model covers the feature;
- is linked to a test case or a named blocker (GOV-TRC-001).

A requirement may cite no ASVS ID when it comes only from a threat; it then says so in `security_implications`.

- **Concepts:** C029, C112
- **Sources:** missing-coverage.md GAP-SECREQ; licence-policy-and-gaps-pack.md §B.1
- **Origin:** new
- **Status:** approved
- **Verification:** Requirement review; schema validation of `asvs_5_0`; trace links from threat to requirement to test.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-SCHEMA-VALID; CHK-SECREQ-ASVS-REF; CHK-RTM-COMPLETE
- **Note:** The trigger list follows option a in the gaps pack (authentication, authorization, input, data, secrets), widened to sessions, files and APIs because they have their own ASVS chapters (V7, V5, V4). Approved by Karina Vargas Rios on 2026-11-18 (D-60, GAP-SECREQ approval pack).

### SEC-TM-011 · SHOULD

Keep an ASVS coverage list for the project: every ASVS 5.0.0 requirement at or below the project's level in the chapters in scope, each with one disposition:

- covered: the requirement IDs (K093) that implement it;
- not applicable: the reason;
- waived: the waiver (K015).

Update it when a feature's security requirements are written (SEC-TM-010) and check it before a release that contains such a feature and at the start of a security audit.

- **Concepts:** C112
- **Sources:** missing-coverage.md GAP-SECREQ; ASVS 5.0.0 "Assessment and Certification" (verification scope, K110)
- **Origin:** new
- **Status:** approved
- **Verification:** Coverage list against the K110 data file for the recorded level.
- **Enforceability:** E-DET
- **Checks:** CHK-SECREQ-COVERAGE
- **Note:** The list may be a K095 control assessment (rule_id SEC-TM-011, one row per ASVS ID) so no new schema is needed. Approved by Karina Vargas Rios on 2026-11-18 (D-60, GAP-SECREQ approval pack).

### SEC-TM-012 · SHOULD

A threat model states, for reviewers and review tools:

- which kinds of defect the owners want reported;
- which they accept and will not act on, each tied to a residual risk with its owner (SEC-TM-002);
- what a finding must show to count, for example the attacker, the path and the impact.

Reviewers treat this as guidance, not a filter: a finding against it is still reported, with the reason, when the code contradicts it or the impact is serious. A finding in a kind the owners accept is recorded against that residual risk, not dropped (GOV-PRIN-010).

- **Concepts:** C073, C144
- **Sources:** decision-log D-81; cloudflare/security-audit-skill `THREAT-MODEL.md` at commit ff8913c (read 2026-12-22)
- **Origin:** new
- **Status:** approved
- **Verification:** Artifact review: the threat model has the three items, and each accepted kind names a residual risk and its owner.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The harness keeps its own threat model location and format (SEC-TM-002); the upstream file format is not adopted. Approved by Karina Vargas Rios on 2026-12-22 (D-81, security audit skill approval pack).
