---
id: K030
title: Architecture and System Design
layer: standard
domains: [ARC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 4.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K010, K012, K023]
related: [K039, K046, K049, K052, K078, K031, K114]
sources: [C080, C081, C082, C083, C084, C085, C086, C087, C088, D10 §2, D10 §16, D10 §17, D11 §2, D11 §3, D11 §9, D11 §10, D03 §4, D05 §8, decision-log D-85, decision-log D-112, decision-log D-127]
supersedes: []
---

# Architecture and System Design

## Purpose

This standard covers how an architecture is evaluated, described and changed. It consolidates D10 §2, D11 §2–3 and §9–10, D03 §4 and D05 §8.

The step-by-step procedure for producing an architecture and provider blueprint (diagram set, output files, pricing steps) lives in playbook K078. This standard holds only the rules that procedure applies.

Rules that apply here and are not repeated:

| Rule | Topic |
|---|---|
| GOV-PRIN-003 | Preserve existing functionality |
| GOV-PRIN-005 | No dependencies, services or infrastructure without demonstrated need |
| GOV-PRIN-009 | Record significant decisions as ADRs (K023) |
| GOV-PRIN-011 | Secure by default; fail securely |
| GOV-PRIN-016 | SOLID, DRY, KISS, YAGNI where they fit; no rewrites for stylistic reasons |
| SEC-BASE-011 | Trust boundaries and attack paths of security-sensitive operations |
| SEC-TM-001 … 008 | Threat modeling of the architecture (K039) |
| CQ-QUAL-001 | Code-level quality dimensions (coupling, separation of responsibilities) |

## Rules

### ARC-DES-001 · MUST

Assess the architecture on these dimensions, for the parts the project actually has:

- separation of concerns, modularity and coupling;
- reusability and maintainability;
- dependency management and design patterns;
- API, database and frontend architecture, and state management;
- error handling and configuration management;
- integration architecture;
- scalability, fault tolerance and data consistency.

- **Concepts:** C080
- **Sources:** D10§2; D03§4; D12§3A
- **Origin:** source
- **Status:** approved
- **Verification:** Architecture assessment covers each applicable dimension or marks it NOT_APPLICABLE (GOV-EVID-008).
- **Enforceability:** E-JUDG
- **Checks:** —

### ARC-DES-002 · MUST

Decide explicitly whether the current architecture should remain as it is, be modularized, or be progressively refactored, and record the reasoning. For an existing application, change the architecture through progressive refactoring. For a new application, establish its engineering standards before implementation starts.

- **Concepts:** C082
- **Sources:** D10§2; D10§16; D05§14
- **Origin:** source
- **Status:** approved
- **Verification:** Assessment records the keep / modularize / refactor decision with reasons; architecture changes appear as phased tasks (PLAN-011).
- **Enforceability:** E-JUDG
- **Checks:** —

### ARC-DES-003 · MUST

Before adding microservices, queues, caching layers (for example Redis), a CDN or other additional infrastructure, record the evidence of the actual problem it solves: a measurement, an incident or a requirement, together with the alternatives considered. This defines what counts as demonstrated need (GOV-PRIN-005) for architecture changes.

- **Concepts:** C081
- **Sources:** D05§8; D10§2; D10§7; D06§9
- **Origin:** source
- **Status:** approved
- **Verification:** The ADR or task for the change cites the evidence.
- **Enforceability:** E-STRUCT
- **Checks:** —

### ARC-DES-004 · MUST

An architecture description identifies, for every component: its name; the technology it uses; its provider; its purpose; the environment it runs in; its incoming and outgoing connections; the data it exchanges; what it depends on; and its security considerations. Every communication path is shown with its direction.

- **Concepts:** C084
- **Sources:** D11§2
- **Origin:** source
- **Status:** approved
- **Verification:** Component records in the architecture owner artifact (K017) carry every attribute.
- **Enforceability:** E-STRUCT
- **Checks:** —

### ARC-DES-005 · MUST

Document how data moves through the system: where each piece of information originates, how it travels, where it is processed, stored and retrieved. Mark each flow as synchronous or asynchronous. Give complex business processes their own diagrams.

- **Concepts:** C085
- **Sources:** D11§3
- **Origin:** source
- **Status:** approved
- **Verification:** Data-flow documentation review.
- **Enforceability:** E-STRUCT
- **Checks:** —

### ARC-DES-006 · MUST

Keep existing and proposed architecture visibly apart. Diagrams use consistent conventions, a legend, labelled directional arrows and environment boundaries, and use distinct styles for existing versus proposed components, external providers versus internal services, databases, security boundaries, and each environment. Split a diagram that becomes overcrowded.

- **Concepts:** C083, C088
- **Sources:** D11§10; D10§17
- **Origin:** source
- **Status:** approved
- **Verification:** Diagram review against this list.
- **Enforceability:** E-JUDG
- **Checks:** —

### ARC-DES-007 · SHOULD

Keep diagrams in editable, text-based formats where possible (for example Mermaid or draw.io), with SVG or PNG exports only as derived copies.

- **Concepts:** C088
- **Sources:** D11§10
- **Origin:** source
- **Status:** approved
- **Verification:** Diagram files in the repository have an editable source.
- **Enforceability:** E-DET
- **Checks:** —

### ARC-DES-008 · MUST

Assess the existing architecture for optimization opportunities: technologies or providers that duplicate each other, subscriptions that are not needed, integrations that are missing, single points of failure, security weaknesses, performance bottlenecks, scalability limits, operational complexity, vendor lock-in, and chances to automate or reduce cost.

- **Concepts:** C086
- **Sources:** D11§9
- **Origin:** source
- **Status:** approved
- **Verification:** Optimization section of the architecture assessment.
- **Enforceability:** E-JUDG
- **Checks:** —

### ARC-DES-009 · MUST

Record every architecture recommendation with: the current situation; the identified problem; the proposed improvement; its technical justification; its cost implications; its risks; and its implementation priority.

- **Concepts:** C087
- **Sources:** D11§9
- **Origin:** source
- **Status:** approved
- **Verification:** Recommendation records carry all seven fields; actionable ones become K091 tasks.
- **Enforceability:** E-STRUCT
- **Checks:** —

### ARC-DES-010 · MUST

Keep an existing technology unless replacing it has a documented technical or financial justification.

- **Concepts:** C086
- **Sources:** D11§9
- **Origin:** source
- **Status:** approved
- **Verification:** Replacement proposals cite their justification (ARC-DES-009).
- **Enforceability:** E-JUDG
- **Checks:** —

### ARC-DES-011 · MUST

Before a design set is approved (GOV-AUTH-012), check it against itself and record the result in the design record: every requirement in scope is covered by the design; every entity in the data model has an access rule; every endpoint uses only entities in the data model and names who may call it; every screen uses only operations in the API contract; every mitigation in the threat model maps to a design element.

- **Concepts:** —
- **Sources:** owner's proposal "Global Software Engineering Lifecycle" (2026-11-18); discovery/design-first-lifecycle-pack.md P4; decision-log D-64
- **Origin:** decision
- **Status:** approved
- **Verification:** The design record has a cross-check section listing each of the five checks with its result and any gaps.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-DESIGN-CONSISTENT
- **Note:** CHK-DESIGN-CONSISTENT is planned, report-only, after one pilot (K100); until then the checklist is applied by hand in K083 step 7. Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### ARC-DES-012 · MUST

A write that must change more than one data store or service consistently states its consistency mechanism in an ADR (ARC-ADR-001): a single local transaction (preferred where the data can live together), two-phase commit, try-confirm/cancel, or a saga with compensating actions. For each step, the ADR names its compensation or why none is needed, what happens when the coordinator fails part-way, and the state a user sees in the meantime. "Eventually consistent" without a named mechanism does not meet this rule.

- **Concepts:** —
- **Sources:** decision-log D-85; discovery/system-design-patterns-pack.md P2
- **Origin:** new
- **Status:** approved
- **Verification:** ADR review; the ARC-DES-011 cross-check finds each cross-store write in the data model and in an ADR.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** K114 entry `consistency/distributed-transactions` lists the options. Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve as recommended").

### ARC-DES-013 · MUST

Record the application's intended modules. For each one, state its responsibility, where its code lives, the role that owns it, and which other modules it may depend on. The allowed dependencies contain no cycles. The conventions record links to this record, which exists from the same moment (CQ-CONV-001).

An existing project starts from the boundaries its code already follows. Each departure that existed when the record was made is fixed, accepted in the record with its reason, or entered as technical debt (CQ-DEBT-001). A change adds no new departure: it is fixed, or the record is changed first with the owner's approval. Where the stack has a tool for it, check the code against the record automatically, starting report-only (CICD-PIPE-005). An application with a single module marks this NOT_APPLICABLE.

- **Concepts:** C080
- **Sources:** D10§2; ARC-DES-001; ARC-DES-002; decision-log D-112; decision-log D-127
- **Origin:** new
- **Status:** approved
- **Verification:** The record exists; the actual imports between modules are compared with it, and every departure has one of the three outcomes.
- **Enforceability:** E-TOOL
- **Checks:** CHK-DEP-BOUNDARIES
- **Note:** Approved by the KB maintainer on 2026-12-24 (D-112). Mandatory since 2026-12-30 (D-127, conventions pack).
