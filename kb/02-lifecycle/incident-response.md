---
id: K027
title: Incident Response
layer: lifecycle
domains: [OBS, OBS-IR, SEC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K011, K012, K013, K026]
related: [K056, K047, K050, K036, K038, K091]
sources: [C224, D10 §13, D11 §8, discovery/missing-coverage.md GAP-IR, decision-log D-NEXT]
supersedes: []
---

# Incident Response

## Purpose

The sources mention incident procedures twice (D10 §13, D11 §8; concept C224) but never describe them (GAP-IR). This document covers what happens when something goes wrong in production: how an incident is declared, handled, communicated and learned from.

It complements:

| Document | Covers |
|---|---|
| K047 Observability | Detecting problems (OBS-MON-001…008); every alert links to a response procedure (OBS-MON-006) |
| K026 Release, deployment and rollback | Rolling back a release (REL-DEPLOY-004) |
| K011 Authority | Production changes need human authorization, during an incident too (GOV-AUTH-006, GOV-AUTH-007) |

Incident severity uses the K013 severity values (Critical, High, Medium, Low, Informational) with their existing definitions, so incidents and findings are ranked on one scale.

Everything here is `origin: new`. All rules were approved by Karina Vargas Rios on 2026-11-17 (D-40).

## Rules

### OBS-IR-001 · MUST

Keep an incident response procedure in the project's owner artifact (GOV-SSOT-002), or in `docs/engineering/incident-response.md` if none exists. It states: how an incident is declared and by whom; the incident lead role; how severity is assigned (K013 severity); communication channels and who must be informed at each severity; escalation contacts; and where the incident record is kept.

- **Concepts:** C224
- **Sources:** D10§13; D11§8; missing-coverage.md GAP-IR
- **Origin:** new
- **Status:** approved
- **Verification:** The procedure exists and names a lead role, channels and escalation contacts.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-40, W7 batch 1 approval pack).

### OBS-IR-002 · MUST

Record each incident as it happens: when it was detected and how, its severity, a timeline of decisions and actions with who took them and when, and the evidence collected. Do not delete or alter logs, data or other evidence while the incident is open.

- **Concepts:** C224
- **Sources:** missing-coverage.md GAP-IR
- **Origin:** new
- **Status:** approved
- **Verification:** Incident record with timeline and evidence references.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-40, W7 batch 1 approval pack).

### OBS-IR-003 · MUST

An incident does not suspend the approval gates. An agent proposes containment and recovery actions, but takes an action on a production system only with the explicit human authorization that K011 requires (GOV-AUTH-006, GOV-AUTH-007). Rollback follows the release's rollback plan (REL-DEPLOY-004).

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-IR; decision-log D-19
- **Origin:** new
- **Status:** approved
- **Verification:** Every production action in the incident timeline names the person who authorized it.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-40, W7 batch 1 approval pack).

### OBS-IR-004 · MUST

When an incident exposes a secret, rotate it and record the rotation. When it may affect personal data, record which categories and records may be affected (PRIV-DATA-002) and inform the project's owners, who decide on any notification obligations (PRIV-DATA-006). Record when the incident was detected and when the responsible person or area learned of it. Take each reporting deadline from the obligations register, or, where it has none, ask the owners at once, and put the deadline in the incident record.

- **Concepts:** C014
- **Sources:** missing-coverage.md GAP-IR; missing-coverage.md GAP-PRIV
- **Origin:** new
- **Status:** approved
- **Verification:** Incident record shows rotation and the owners' notification decision.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-40, W7 batch 1 approval pack). Detection time and deadline added on 2026-12-29 (D-NEXT).

### OBS-IR-005 · MUST

After every Critical or High incident, hold a blameless post-incident review. Record the impact, the timeline, the root cause, what worked, what did not, and follow-up actions. Each follow-up action becomes a task (K091) with an owner, and each defect found becomes a finding (K090).

- **Concepts:** C224
- **Sources:** missing-coverage.md GAP-IR
- **Origin:** new
- **Status:** approved
- **Verification:** Review record linked to tasks and findings.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-40, W7 batch 1 approval pack).

### OBS-IR-006 · SHOULD

Exercise the procedure periodically, for example with a walk-through of a realistic scenario, and update it with what the exercise shows. Record the date of the last exercise in the procedure.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-IR
- **Origin:** new
- **Status:** approved
- **Verification:** Procedure shows the date of its last exercise.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-40, W7 batch 1 approval pack).
