---
id: K050
title: Privacy and Data Protection
layer: standard
domains: [PRIV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K012, K036, K038]
related: [K034, K039, K041, K045, K047, K054, K017]
sources: [C150, C014, C151, D05 §4, D08 §4, D10 §5, D10 §6, D12 §3B, D12 §3C, discovery/missing-coverage.md GAP-PRIV]
supersedes: []
---

# Privacy and Data Protection

## Purpose

The sources name privacy repeatedly but give it little content: "Privacy and data protection" as a standard to create (D05 §4 #16), "Privacy and sensitive data protection" as a check (D08 §4), "Privacy and data retention" (D10 §5), "Data retention" (D10 §6) and "Data retention and sensitive information handling" (D12 §3C). This standard turns those into one assessment rule and adds a small, generic baseline for the gaps (GAP-PRIV).

It does not determine which laws apply to a project. That is a decision for the project's owners.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-PRIN-017 | Never expose personal data in reports, logs, fixtures, docs or prompts |
| SEC-LOG-001 | Logs never contain personal data |
| GOV-AUTH-003 | Dynamic tests use test accounts and synthetic data |
| QA-STRAT-006 | Tests never modify production data |
| GOV-PRIN-012 | Never weaken privacy or data protection for convenience |
| SEC-BASE-005 | Sensitive data in caches |
| SEC-CRYPTO-001 | Encryption of sensitive data |
| SEC-TM-001 | A new category of sensitive data triggers a threat-model update |
| AI-LLMSEC-013 | Retrieved content respects the user's access rights |

## Gaps

| Gap | State |
|---|---|
| Personal-data inventory, retention and deletion | Minimal rules PRIV-DATA-002, -003 (origin new) |
| Data classification, data minimization | Minimal rules PRIV-DATA-004, -005 (origin new) |
| Regulatory mapping and data-subject rights | Minimal rule PRIV-DATA-006 (origin new): recorded from the owners' determination only |
| Consent management, privacy impact assessments, cross-border transfers | **Open.** Not covered; no rules invented. |

## Rules

### PRIV-DATA-001 · MUST

Assess privacy and sensitive-data handling for the data the project actually holds:

- where personal and other sensitive data is collected, stored, processed, cached and transmitted;
- who and what can access it;
- whether it is exposed through APIs, responses, exports or error messages;
- how it is protected at rest and in transit (K036);
- data retention: what is kept, for how long, and whether deletion happens as documented, including in backups.

- **Concepts:** C150
- **Sources:** D05§4; D08§4; D10§5; D10§6; D12§3B; D12§3C
- **Origin:** source
- **Status:** approved
- **Verification:** Privacy section of the security or engineering audit covers each item.
- **Enforceability:** E-JUDG
- **Checks:** —

### PRIV-DATA-002 · MUST

Keep a personal-data inventory. For each category of personal data, record where it is stored, why it is processed, who can access it, which third parties receive it, and how long it is retained.

- **Concepts:** C150
- **Sources:** missing-coverage.md GAP-PRIV
- **Origin:** new
- **Status:** approved
- **Verification:** Inventory review against the data model.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-PRIV (personal-data inventory). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### PRIV-DATA-003 · MUST

Give every category of personal data a retention period and a mechanism to delete or anonymize it when the period ends, covering backups and logs where technically feasible. Retention periods come from the project's owners; never invent one (GOV-PRIN-002). Record a missing period as an open decision.

- **Concepts:** C150
- **Sources:** D10§6; D12§3C; missing-coverage.md GAP-PRIV
- **Origin:** new
- **Status:** approved
- **Verification:** Inventory has a retention period and deletion mechanism per category, or an open decision.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The sources name data retention as something to evaluate; requiring a period and a mechanism is new (GAP-PRIV). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### PRIV-DATA-004 · SHOULD

Classify stored data by sensitivity, using a scheme the project defines, and record the class in the inventory. Handling requirements (access, encryption, logging, retention) follow the class.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-PRIV
- **Origin:** new
- **Status:** approved
- **Verification:** Inventory entries carry a class from the project's scheme.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-PRIV (data classification). No scheme is prescribed. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### PRIV-DATA-005 · SHOULD

Collect and keep only the personal data needed for a recorded purpose. A change that adds a new personal-data field or category states its purpose in the task and updates the inventory (PRIV-DATA-002).

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-PRIV
- **Origin:** new
- **Status:** approved
- **Verification:** Code review (K024) of schema and form changes.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** GAP-PRIV (privacy-by-design checkpoints: data minimization). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### PRIV-DATA-006 · MUST

Record which privacy regulations apply to the project only as determined by the project's owners, together with the obligations they have identified, such as handling requests to access, correct or delete personal data. Never assume that a regulation applies or does not apply.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-PRIV
- **Origin:** new
- **Status:** approved
- **Verification:** Regulatory record names who made the determination and when.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-PRIV (regulatory mapping, data-subject rights). No regulation is named or interpreted here. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).
