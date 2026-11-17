# W4 Batch 2 (17 remaining W4 documents) Approval Pack

**Prepared:** 2026-11-17 · **Applies to:** working tree on top of commit `44570f8` · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-17 (decision-log D-36)

Rule text is copied verbatim from `kb/` by script. Same format as the earlier packs: new content first, then rules from your decisions, then rules from your source prompts.

## Summary

| Part | What | Count | Effort |
|---|---|---|---|
| A | **New content** — not in your source prompts | 29 | Read each |
| B | **Decision rules** | 3 | Check each matches your decision |
| C | **Source rules** | 62 | Skim; bulk approve |
| | **Total** | **94** | 78 MUST, 16 SHOULD, 0 MAY |

| K-ID | Document | Rules |
|---|---|---|
| K020 | [Requirements Engineering](../kb/02-lifecycle/requirements-engineering.md) | 8 |
| K021 | [Acceptance Criteria and Edge Cases](../kb/02-lifecycle/acceptance-criteria-and-edge-cases.md) | 6 |
| K023 | [Architecture Decision Records](../kb/02-lifecycle/architecture-decision-records.md) | 5 |
| K030 | [Architecture and System Design](../kb/03-standards/architecture-and-system-design.md) | 10 |
| K049 | [Environments and Infrastructure](../kb/03-standards/environments-and-infrastructure.md) | 3 |
| K052 | [Cost and Provider Management](../kb/03-standards/cost-and-provider-management.md) | 4 |
| K040 | [API Engineering](../kb/03-standards/api-engineering.md) | 4 |
| K055 | [Backend Engineering](../kb/03-standards/backend-engineering.md) | 5 |
| K041 | [Database Engineering](../kb/03-standards/database-engineering.md) | 3 |
| K043 | [UX/UI and Design System](../kb/03-standards/ux-ui-and-design-system.md) | 11 |
| K044 | [Accessibility](../kb/03-standards/accessibility.md) | 3 |
| K042 | [Frontend Engineering](../kb/03-standards/frontend-engineering.md) | 1 |
| K046 | [Performance and Scalability](../kb/03-standards/performance-and-scalability.md) | 7 |
| K047 | [Observability and Monitoring](../kb/03-standards/observability-and-monitoring.md) | 8 |
| K050 | [Privacy and Data Protection](../kb/03-standards/privacy-and-data-protection.md) | 6 |
| K051 | [Documentation](../kb/03-standards/documentation.md) | 6 |
| K061 | [Profile Template](../kb/04-profiles/_profile-template.md) | 4 |

## Choices worth your attention

| # | Choice | Where |
|---|---|---|
| 1 | **Profiles never relax a MUST rule**; every profile rule names the universal rule it implements | GOV-PROF-003 (new) |
| 2 | Vendor names only as **non-binding examples** in universal standards (D-14). I reworded this rule during review so that existing examples such as "Doppler" in the approved SEC-SECRETS-003 don't conflict with it. | GOV-PROF-004 (decision) |
| 3 | **Agent-proposed requirements and acceptance criteria stay "proposed"** until a human confirms them; criteria are approved before a task becomes READY | REQ-ENG-005, REQ-AC-005 (new) |
| 4 | **Non-functional requirements need a sourced target**; otherwise they're an open question, never an invented number | REQ-ENG-007 (new) |
| 5 | **ADRs:** seven triggers, required fields, Proposed until a human accepts, accepted ADRs bind agents (a change means a superseding ADR and escalation) | ARC-ADR-001…004 (new) |
| 6 | **APIs:** record the conventions the project already uses (no convention imposed); no breaking change without a new version or a deprecation period | API-ENG-002, -003 (new) |
| 7 | **Backend:** explicit timeouts, retry only idempotent operations; jobs safe to run twice, with a visible failure state | BE-ENG-003, -004 (new, MUST) |
| 8 | **Privacy:** 5 of 6 rules are new (inventory, retention, classification, minimization, regulations). No regulation is named or assumed | PRIV-DATA-002…006 (new) |
| 9 | **Alerts:** every alert has an owner, a threshold and a response procedure | OBS-MON-006 (new) |
| 10 | Graded **MUST** under D-30 (plain imperatives in the source) although the concept register says "recommended" | ARC-DES-006, INF-COST-003/004, UX-UI-003, UX-DS-001, OBS-MON-004, DOC-ENG-003/005/006 |
| 11 | The D-08 default output layout gets its single home in DOC-ENG-001 | DOC-ENG-001 (decision) |
| 12 | Gaps **marked, not filled**: user stories (K020), WCAG success-criteria checklist and testing method (K044), frontend architecture (K042), IaC and capacity (K049), consent and impact assessments (K050) | Gap sections in each document |

## Concept coverage — W4 exit criterion

All 207 source concepts are now accounted for: **197 mapped to rules**, and **10 dispositioned** to non-rule homes in the new file [`concept-dispositions.csv`](concept-dispositions.csv). Of those 10:
- 3 are vocabularies in K013 (C046, C047, C061).
- 2 are schemas (C053 → K090, C055 → K095).
- 1 is a playbook checklist (C070 → K070).
- 1 is a report template (C075 → K099 T1).
- 1 is a tooling entry (C092 → K111).
- 2 are deferred: C135 → K060 (Supabase, deferred by D-14) and C224 → K027 (incident response, planned for W7).

`kb_check.py` now reads this file. It fails if a disposition names an unknown concept or an uncatalogued home, or duplicates a rule mapping.

**Dispositions decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## Follow-ups not in this pack

Proposed edits to documents you already approved (not made):
- K032: the index row for K050 still says "planned".
- SEC-BASE-014: "K040 will reference this rule" → present tense.
- K062: add the K061 "Implements" table and section stubs; its Purpose still says "K048, not written yet".
- Playbooks K077, K078, K079: cite the new PLAN, ARC-DES, INF-COST, UX-UI, UX-DS and UX-A11Y rules instead of paraphrasing.
- `requirement.schema.json` (K093): change-history and criterion-approver fields for REQ-ENG-008 and REQ-AC-005.
- K013: an `adr_status` vocabulary when K098 (ADR template) is written in W7.


## How approvals are applied

Approved rules get `Status: approved` in `kb/`; origin-new rules also name the approver in their Note. The approval is logged as D-36. Or reply in chat, e.g. "approve everything".

---
## Part A — New content

### K020 — [Requirements Engineering](../kb/02-lifecycle/requirements-engineering.md)

#### REQ-ENG-005 · MUST

> For greenfield and new-feature work, take requirements from identified sources: named stakeholders, documents or recorded decisions. Record each requirement's source in `source_ref`. An agent may propose a candidate requirement, but it is labelled as proposed (GOV-EVID-002) and is not planned or implemented until a human confirms it.

- **Based on:** missing-coverage.md GAP-REQ
- **Note:** Elicitation process (GAP-REQ).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REQ-ENG-006 · SHOULD

> Write each requirement statement so that it is necessary, singular (one requirement per statement), unambiguous (one possible interpretation), feasible, verifiable and traceable to a business objective.

- **Based on:** missing-coverage.md GAP-REQ
- **Note:** Statement-quality criteria (GAP-REQ).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REQ-ENG-007 · MUST

> A non-functional requirement states a measurable target and where the target comes from: a stakeholder, a contract, a regulation, a service-level objective or a measured baseline. A non-functional requirement without a sourced target is recorded as an outstanding question. Its target is never filled with an invented number.

- **Based on:** missing-coverage.md GAP-REQ; D07§9
- **Note:** NFR target sourcing (GAP-REQ); complements QA-NFR-001 on the requirement side.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REQ-ENG-008 · MUST

> Once a requirement has been accepted, record every later change to it: what changed, why, who approved the change, and when. Keep its ID. Re-check the tasks and test cases linked to it, and update or re-open them as needed.

- **Based on:** missing-coverage.md GAP-REQ
- **Note:** Change control (GAP-REQ).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K021 — [Acceptance Criteria and Edge Cases](../kb/02-lifecycle/acceptance-criteria-and-edge-cases.md)

#### REQ-AC-003 · MUST

> Link each acceptance criterion to at least one test case that checks it, or to a named blocker. This extends GOV-TRC-001 from whole requirements to individual criteria.

- **Based on:** missing-coverage.md GAP-AC
- **Note:** Criterion-to-test link (GAP-AC).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REQ-AC-004 · SHOULD

> Write one behaviour per criterion. For interactive behaviour, use the form Given (precondition), When (action), Then (observable result). For other behaviour, write a single verifiable statement.

- **Based on:** missing-coverage.md GAP-AC
- **Note:** Criteria format (GAP-AC).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REQ-AC-005 · MUST

> The human who owns the requirement, or the approver of the task, approves its acceptance criteria before the task becomes READY. An agent may propose criteria; they stay labelled as proposed until approved.

- **Based on:** missing-coverage.md GAP-AC
- **Note:** Who approves acceptance criteria (GAP-AC).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REQ-AC-006 · SHOULD

> Find edge cases systematically, and record which techniques were applied:
>
> - boundary values and equivalence classes of each input;
> - state transitions, including invalid ones;
> - concurrent and duplicate operations;
> - abuse and misuse cases (SEC-BIZ-001);
> - failure of each dependency the behaviour relies on.

- **Based on:** missing-coverage.md GAP-EDGE; D07§3; D09§3(4.10); D12§3D
- **Note:** Edge-case discovery method (GAP-EDGE); the areas come from the sources, the technique list is new.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K023 — [Architecture Decision Records](../kb/02-lifecycle/architecture-decision-records.md)

#### ARC-ADR-001 · MUST

> Write an ADR when a decision does any of the following:
>
> - adopts or replaces a language, framework, database, hosting provider or major library;
> - changes the architecture style or the boundaries between modules or services;
> - introduces new infrastructure, such as a queue, cache or separate service;
> - changes an API contract, the data model or the permission model;
> - sets a pattern the rest of the codebase must follow;
> - accepts a significant trade-off, or departs from a standard;
> - would be costly to reverse.

- **Based on:** D10§2; missing-coverage.md GAP-ADR
- **Note:** Threshold for "significant" (GAP-ADR).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### ARC-ADR-002 · MUST

> An ADR records: a unique ID that is never reused; a title; its status; the date; the deciders; the context, meaning the problem and constraints, with evidence; the options considered; the decision; the consequences, including risks and costs; and links to related requirements, findings, tasks and ADRs.

- **Based on:** D05§11; missing-coverage.md GAP-ADR
- **Note:** ADR content (GAP-ADR); D05 §11 asks for the template but gives no fields.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### ARC-ADR-003 · MUST

> An ADR is Proposed until a named human approver accepts or rejects it. An Accepted ADR is not changed in substance: a changed decision is a new ADR that supersedes it, and the old one is marked Superseded with a link to the new one. An ADR whose decision no longer applies, with no replacement, is marked Deprecated.

- **Based on:** missing-coverage.md GAP-ADR
- **Note:** Lifecycle and approver (GAP-ADR).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### ARC-ADR-004 · MUST

> Accepted ADRs bind later work. An agent loads the accepted ADRs that apply to its scope and does not contradict or re-open them. When its work would need a different decision, it proposes a superseding ADR and escalates (AI-ORCH-004) instead of departing from the accepted one.

- **Based on:** missing-coverage.md GAP-ADR
- **Note:** Binding effect on agents (GAP-ADR).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K040 — [API Engineering](../kb/03-standards/api-engineering.md)

#### API-ENG-002 · MUST

> The project's API design standard records the conventions the project actually uses, found by inspecting the existing APIs, for: resource naming and URL structure; versioning and deprecation; the error response format; pagination, filtering and sorting of collections; idempotency of retried writes; and authentication. Where the existing APIs are inconsistent, record the inconsistency as a finding instead of choosing a convention silently.

- **Based on:** missing-coverage.md GAP-API; D05§4
- **Note:** The topics come from the API design gap (versioning, errors, pagination, contract-first). The rule asks the project to record its own conventions; it does not prescribe any.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### API-ENG-003 · MUST

> Do not make a breaking change to an API that has consumers outside the change (removing or renaming a field or endpoint, changing a type or meaning, tightening validation) without either a new version or a recorded deprecation period. The approval itself follows GOV-AUTH-008.

- **Based on:** missing-coverage.md GAP-API

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### API-ENG-004 · SHOULD

> Where the stack supports it, keep a machine-readable contract for each API (for example an OpenAPI document or a GraphQL schema) and check in CI that the implementation matches it.

- **Based on:** missing-coverage.md GAP-API
- **Note:** Contract-first is listed in the API design gap.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K055 — [Backend Engineering](../kb/03-standards/backend-engineering.md)

#### BE-ENG-002 · SHOULD

> Define one error-handling strategy for the backend and follow it everywhere: how errors are classified (for example invalid input, failed dependency, internal fault), what each class returns to the caller, and what is logged.

- **Based on:** D05§4; missing-coverage.md GAP-BE
- **Note:** D05 §4 names "Error handling and reliability" as a standard without content.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### BE-ENG-003 · MUST

> Give every call to an external dependency (another service, a third-party API, a remote database) an explicit timeout. Retry only operations that are safe to repeat, because they are idempotent or carry an idempotency key, and retry with backoff and a maximum number of attempts.

- **Based on:** D03§5; D05§4; missing-coverage.md GAP-BE
- **Note:** D03 §5 inspects "timeout handling" and "retry strategies"; the positive rule is new (GAP-BE).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### BE-ENG-004 · MUST

> Make background jobs and message consumers safe to run more than once: idempotent, or deduplicated, so that a retried or redelivered job does not repeat its effects. A job that keeps failing ends in a visible failure state (for example a dead-letter queue) instead of being dropped silently.

- **Based on:** D05§4; D05§8; missing-coverage.md GAP-BE
- **Note:** Job idempotency is named in GAP-BE.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### BE-ENG-005 · SHOULD

> For each cache, record what it holds, what invalidates it (an event or an expiry time), and how stale its data may be.

- **Based on:** D05§4; D05§8; missing-coverage.md GAP-BE
- **Note:** D05 §8 evaluates "Cache invalidation"; the record is new (GAP-BE).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K044 — [Accessibility](../kb/03-standards/accessibility.md)

#### UX-A11Y-003 · SHOULD

> Each accessibility finding names the WCAG 2.2 success criterion it fails, where one applies.

- **Based on:** D13§4; D13§7
- **Note:** The sources require WCAG 2.2 AA but not a per-criterion reference. Makes findings comparable and checkable.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K047 — [Observability and Monitoring](../kb/03-standards/observability-and-monitoring.md)

#### OBS-MON-006 · MUST

> Every alert has an owner, a stated condition and threshold, and a linked response procedure. An alert that needs no action is removed or turned into a dashboard signal.

- **Based on:** missing-coverage.md GAP-OBS; D10§13
- **Note:** Makes D10 §13's "actionable alerts" concrete (GAP-OBS alert design).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### OBS-MON-007 · SHOULD

> For each user-critical service, define service-level indicators and objectives together with the service owner. Objectives come from documented targets only (QA-NFR-001); a missing target is recorded as open, never invented.

- **Based on:** missing-coverage.md GAP-OBS; outdated-content.md OUT-19
- **Note:** GAP-OBS (SLIs and SLOs). No default targets are set.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### OBS-MON-008 · SHOULD

> Use one structured log format across the project's services. Each entry carries at least a timestamp, a level, the service name, an event name and a correlation or request ID. Fields that could carry secrets or personal data are excluded (SEC-LOG-001).

- **Based on:** missing-coverage.md GAP-OBS; D10§13
- **Note:** GAP-OBS (log schema). Minimal field set only.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K050 — [Privacy and Data Protection](../kb/03-standards/privacy-and-data-protection.md)

#### PRIV-DATA-002 · MUST

> Keep a personal-data inventory. For each category of personal data, record where it is stored, why it is processed, who can access it, which third parties receive it, and how long it is retained.

- **Based on:** missing-coverage.md GAP-PRIV
- **Note:** GAP-PRIV (personal-data inventory).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### PRIV-DATA-003 · MUST

> Give every category of personal data a retention period and a mechanism to delete or anonymize it when the period ends, covering backups and logs where technically feasible. Retention periods come from the project's owners; never invent one (GOV-PRIN-002). Record a missing period as an open decision.

- **Based on:** D10§6; D12§3C; missing-coverage.md GAP-PRIV
- **Note:** The sources name data retention as something to evaluate; requiring a period and a mechanism is new (GAP-PRIV).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### PRIV-DATA-004 · SHOULD

> Classify stored data by sensitivity, using a scheme the project defines, and record the class in the inventory. Handling requirements (access, encryption, logging, retention) follow the class.

- **Based on:** missing-coverage.md GAP-PRIV
- **Note:** GAP-PRIV (data classification). No scheme is prescribed.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### PRIV-DATA-005 · SHOULD

> Collect and keep only the personal data needed for a recorded purpose. A change that adds a new personal-data field or category states its purpose in the task and updates the inventory (PRIV-DATA-002).

- **Based on:** missing-coverage.md GAP-PRIV
- **Note:** GAP-PRIV (privacy-by-design checkpoints: data minimization).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### PRIV-DATA-006 · MUST

> Record which privacy regulations apply to the project only as determined by the project's owners, together with the obligations they have identified, such as handling requests to access, correct or delete personal data. Never assume that a regulation applies or does not apply.

- **Based on:** missing-coverage.md GAP-PRIV
- **Note:** GAP-PRIV (regulatory mapping, data-subject rights). No regulation is named or interpreted here.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K061 — [Profile Template](../kb/04-profiles/_profile-template.md)

#### GOV-PROF-003 · MUST

> A profile implements or tightens universal rules; it never relaxes them. A profile rule may not lower a MUST to SHOULD or MAY, narrow a MUST rule's scope, or remove a required item. Every profile rule names the universal rule(s) it implements or tightens, in the profile's "Implements" table or in the rule's Sources. A real conflict between a universal MUST rule and a technology's constraints is handled by a waiver (K015), never by the profile.

- **Based on:** knowledge-architecture.md K061; missing-coverage.md GAP-CODE
- **Note:** The "never relax" principle is stated in K062's Purpose and in the planned architecture, but in no source prompt or decision.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---
## Part B — Rules derived from your decisions

### K043 — [UX/UI and Design System](../kb/03-standards/ux-ui-and-design-system.md)

#### UX-UI-007 · MUST

> Record every UX problem as a finding with the `ux` extension of K090: module or screen, component, current behaviour, user impact, expected benefit and acceptance criteria. Give the finding a severity (K013). D13's P0–P3 levels apply to the task created from the finding, using the UX examples in K013, never to the finding itself.

- **Implements:** D-01 — Priority and severity scales

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K051 — [Documentation](../kb/03-standards/documentation.md)

#### DOC-ENG-001 · MUST

> Unless the project already has its own conventions (GOV-SSOT-002), harness outputs are written under `docs/` in this default layout, with lower-kebab file names and exactly one home per artifact type:
>
> ```
> docs/
>   engineering/   discovery report, inventory, standards adoption record, implementation plan
>   architecture/  blueprint, diagrams/, decisions/ (ADRs)
>   security/      audit, owasp-mapping, controls, remediation-plan, wstg/ (matrix + numbered reports)
>   qa/            strategy, traceability, test cases, permission matrix, journeys, release-readiness
>   reviews/       review-validation, dead-code investigation, ux-audit
>   registers/     findings, tasks, risks, dependencies, tech-debt, decisions-log
> ```
>
> Artifacts that the sources placed in more than one location have a single home: the security test plan in `docs/security/security-test-plan.md`, the implementation plan in `docs/engineering/implementation-plan.md`, the remediation plan in `docs/security/remediation-plan.md`, individual ADRs in `docs/architecture/decisions/`, and the decisions index in `docs/registers/decisions-log.md`. Other locations link to these homes instead of holding copies.

- **Implements:** D-08 — Playbooks write under `docs/`, using lower-kebab file names and one home per artifact type

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K061 — [Profile Template](../kb/04-profiles/_profile-template.md)

#### GOV-PROF-004 · MUST

> Require specific tools, products and vendors only in technology profiles and in the tooling catalog (K111). Universal standards name capabilities; a product may appear in them only as an explicit, non-binding example ("for example …") that does not make the product a requirement.

- **Implements:** D-14 — The first profile to build is GitHub Actions

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---
## Part C — Rules restated from the source prompts

**Bulk decision:** ☑ Approve all Part C rules except: *none*

### K020 — [Requirements Engineering](../kb/02-lifecycle/requirements-engineering.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| REQ-ENG-001 | MUST | Start requirements analysis by locating all documents that state requirements, in any format, and reading them in full. Decide which one is authoritative when they disagree. From each, extract all of the following it contains: requirements, business rules, constraints, dependencies, assumptions and acceptance criteria. | D07§1 | ☐ |
| REQ-ENG-002 | MUST | Record each requirement with the requirement schema (K093). Capture, where the information exists: name and description, business objective, expected behaviour, user roles involved, preconditions, current status, dependencies, technical considerations, acceptance criteria, testing requirements, security implications, evidence required, priority, estimated effort and outstanding questions. Record a missing item as an outstanding question rather than leaving it out silently. | D02§2; D07§2; D07§1 | ☐ |
| REQ-ENG-003 | MUST | Identify requirement defects: missing, ambiguous, duplicate, conflicting, insufficiently detailed, undocumented, dependent on an external decision, and technically infeasible or risky. Record each defect on the requirement (`quality_issues`) and in the defect and gap register (QA-DEF-001). | D02§2; D07§1 | ☐ |
| REQ-ENG-004 | MUST | Keep business requirements separate from technical implementation decisions. A requirement states what is needed and why. How it will be built goes in the requirement's technical considerations or in a decision record (K023). | D02 OPERATING PRINCIPLES 5 | ☐ |

### K021 — [Acceptance Criteria and Edge Cases](../kb/02-lifecycle/acceptance-criteria-and-edge-cases.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| REQ-AC-001 | MUST | Verify that every acceptance criterion is measurable: it states an observable result that a test or an inspection can confirm. Rewrite or query a criterion that uses an undefined judgement such as "fast", "secure" or "user-friendly". | D07§15 | ☐ |
| REQ-AC-002 | MUST | For each requirement, identify its positive and negative test cases, and its edge cases wherever the behaviour has limits, states, concurrency or unusual data. | D07§2; D07§3 | ☐ |

### K023 — [Architecture Decision Records](../kb/02-lifecycle/architecture-decision-records.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| ARC-ADR-005 | SHOULD | Record decisions still waiting for an answer in the decisions index, with who must decide and what each one blocks. | D02§11 | ☐ |

### K030 — [Architecture and System Design](../kb/03-standards/architecture-and-system-design.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| ARC-DES-001 | MUST | Assess the architecture on these dimensions, for the parts the project actually has:<br><br>- separation of concerns, modularity and coupling; - reusability and maintainability; - dependency management and design patterns; - API, database and frontend architecture, and state management; - error handling and configuration management; - integration architecture; - scalability, fault tolerance and data consistency. | D10§2; D03§4; D12§3A | ☐ |
| ARC-DES-002 | MUST | Decide explicitly whether the current architecture should remain as it is, be modularized, or be progressively refactored, and record the reasoning. For an existing application, change the architecture through progressive refactoring. For a new application, establish its engineering standards before implementation starts. | D10§2; D10§16; D05§14 | ☐ |
| ARC-DES-003 | MUST | Before adding microservices, queues, caching layers (for example Redis), a CDN or other additional infrastructure, record the evidence of the actual problem it solves: a measurement, an incident or a requirement, together with the alternatives considered. This defines what counts as demonstrated need (GOV-PRIN-005) for architecture changes. | D05§8; D10§2; D10§7; D06§9 | ☐ |
| ARC-DES-004 | MUST | An architecture description identifies, for every component: its name; the technology it uses; its provider; its purpose; the environment it runs in; its incoming and outgoing connections; the data it exchanges; what it depends on; and its security considerations. Every communication path is shown with its direction. | D11§2 | ☐ |
| ARC-DES-005 | MUST | Document how data moves through the system: where each piece of information originates, how it travels, where it is processed, stored and retrieved. Mark each flow as synchronous or asynchronous. Give complex business processes their own diagrams. | D11§3 | ☐ |
| ARC-DES-006 | MUST | Keep existing and proposed architecture visibly apart. Diagrams use consistent conventions, a legend, labelled directional arrows and environment boundaries, and use distinct styles for existing versus proposed components, external providers versus internal services, databases, security boundaries, and each environment. Split a diagram that becomes overcrowded. | D11§10; D10§17 | ☐ |
| ARC-DES-007 | SHOULD | Keep diagrams in editable, text-based formats where possible (for example Mermaid or draw.io), with SVG or PNG exports only as derived copies. | D11§10 | ☐ |
| ARC-DES-008 | MUST | Assess the existing architecture for optimization opportunities: technologies or providers that duplicate each other, subscriptions that are not needed, integrations that are missing, single points of failure, security weaknesses, performance bottlenecks, scalability limits, operational complexity, vendor lock-in, and chances to automate or reduce cost. | D11§9 | ☐ |
| ARC-DES-009 | MUST | Record every architecture recommendation with: the current situation; the identified problem; the proposed improvement; its technical justification; its cost implications; its risks; and its implementation priority. | D11§9 | ☐ |
| ARC-DES-010 | MUST | Keep an existing technology unless replacing it has a documented technical or financial justification. | D11§9 | ☐ |

### K049 — [Environments and Infrastructure](../kb/03-standards/environments-and-infrastructure.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| INF-ENV-001 | MUST | Record the environments the project actually uses (for example local development, development, testing, staging, production, CI/CD and preview environments). For each one, record the applications, databases and external providers it connects to, and how its secrets and configuration are supplied. | D11§5 | ☐ |
| INF-ENV-002 | MUST | Before a design relies on a provider integration (for example a secrets manager syncing into a hosting platform), confirm from the provider's documentation or a test that the integration exists and works as needed. Never assume that a provider supports another tool natively. | D11§5 | ☐ |
| INF-ENV-003 | MUST | Maintain a security and infrastructure architecture view that covers, where they apply: identity and authentication; authorization and access control; API security; database security; encryption; secrets management; network boundaries; rate limiting; data protection; backup and recovery; logging and auditing; vulnerability scanning; CI/CD security; and monitoring and incident response. The view shows where the trust boundaries lie, which flows carry sensitive data, and which surfaces are exposed to attack. Improvements recommended from it are based on the project's actual requirements. | D11§8 | ☐ |

### K052 — [Cost and Provider Management](../kb/03-standards/cost-and-provider-management.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| INF-COST-001 | MUST | Keep an inventory of every provider and technology the project uses, recording for each: provider, service, purpose, current plan, recommended plan and dependencies. Classify each entry as an existing subscription, a free service, a paid service or a usage-based service, and flag services whose functionality overlaps and services that could be eliminated. Do not assume that a provider requires a paid subscription. | D11§6 | ☐ |
| INF-COST-002 | MUST | Take every price from the provider's official website. For each provider record: the official product name; the pricing page URL; the available and recommended plans; the free tier; monthly and annual prices; usage-based pricing, included quotas, limits and overage fees; additional costs; upgrade requirements; and the date the pricing was checked. Mark each figure as verified, estimated or assumed. Never invent a price, plan name or provider capability. | D11§7 | ☐ |
| INF-COST-003 | MUST | When a cost analysis is produced, calculate in USD: the minimum viable infrastructure cost; the recommended production infrastructure cost; the expected monthly and annual operating cost; and the potential cost at increased usage or scale. | D11§7 | ☐ |
| INF-COST-004 | MUST | In a cost analysis, separate fixed recurring costs, variable usage costs, one-time costs, optional services, development-only costs and production costs. | D11§7; D10§17 | ☐ |

### K040 — [API Engineering](../kb/03-standards/api-engineering.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| API-ENG-001 | MUST | When a project exposes or consumes APIs, it has a project-specific API design standard, kept in its owner artifact (K017). A project without APIs marks this standard NOT_APPLICABLE. | D05§4; D10§10 | ☐ |

### K055 — [Backend Engineering](../kb/03-standards/backend-engineering.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| BE-ENG-001 | MUST | Assess backend reliability and asynchronous processing, for the parts that exist:<br><br>- caching and cache invalidation; - queues, background processing and scheduled tasks; - large data processing; - concurrency, locking, race conditions and duplicate submissions; - invalid state transitions; - timeout handling and retry strategies; - failure recovery and resilience. | D05§8; D03§5; D12§3D; D12§3E | ☐ |

### K041 — [Database Engineering](../kb/03-standards/database-engineering.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| DB-ENG-001 | MUST | Assess the database and the data-access architecture that exist:<br><br>- schema design and relationships; - constraints and indexes; - query performance; - transactions, concurrency, locking and deadlocks; - data consistency and data validation; - connection management; - pagination, filtering and sorting; - migration safety and rollback strategy; - backup and restoration; - data retention; - access controls and permissions. | D10§6; D05§8; D12§3C | ☐ |
| DB-ENG-002 | MUST | Identify data-access problems: slow queries, missing indexes, unnecessary queries, N+1 query patterns, inefficient joins, unbounded result sets, redundant data and potential race conditions. | D10§6; D05§8; D03§5; D12§3E | ☐ |
| DB-ENG-003 | MUST | Confirm query-performance findings with execution plans and real measurements when they are available. When they are not, label the finding as unmeasured and state how the measurement can be obtained. | D10§6; D05§8; D03§5 | ☐ |

### K043 — [UX/UI and Design System](../kb/03-standards/ux-ui-and-design-system.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| UX-UI-001 | MUST | Judge an interface by how effectively its users understand it and complete their tasks with it, not by its appearance alone. An interface that technically works is not assumed to be good; identify interfaces that are confusing, unintuitive, unnecessarily complicated, outdated or inconsistent. | D13§1; D13§2 | ☐ |
| UX-UI-002 | MUST | Assess every relevant screen, component and workflow from the user's perspective across usability, forms and inputs, navigation, visual design, interactions and workflow efficiency. The question set for each area is in K079. | D13§4; D10§8 | ☐ |
| UX-UI-003 | MUST | Verify that the experience works naturally on every supported screen size. Do not treat responsive design as shrinking a desktop layout. | D13§4; D10§8 | ☐ |
| UX-UI-004 | MUST | Assess the feedback an interface gives in every state: loading, empty, error and success. Assess whether validation is clear and immediate, whether errors appear where they occur, and whether users can correct mistakes easily. | D13§3; D13§4; D13§6; D10§8 | ☐ |
| UX-UI-005 | MUST | Address the interaction model when it is the cause of the problem, not only styling. Choose the approach that fits the actual use case. The replacement patterns listed in K079 are examples, not required solutions. | D13§5 | ☐ |
| UX-UI-006 | MUST | Prefer targeted improvements to redesign. Do not recommend redesigning a whole application when targeted changes solve the problem, and do not change an established workflow without documenting the expected benefit. | D13§9; D10§8 | ☐ |
| UX-UI-008 | MUST | Make every recommendation specific: say exactly what is wrong, where it happens, why it matters to users and what should replace it. Generic advice such as "improve the design" or "make it more user friendly" is not a recommendation. | D13§12 | ☐ |
| UX-UI-009 | MUST | Verify an implemented UX change by validating the affected user interactions, checking responsive behaviour (UX-UI-003) and accessibility (UX-A11Y-002), confirming that existing workflows still work, and adding or updating automated tests. | D13§10; D13§11 | ☐ |
| UX-DS-001 | MUST | Where the project has a user interface, establish or improve a reusable design system that defines:<br><br>- design tokens; - colour palette; - typography; - spacing; - layout rules; - components, including buttons, forms, tables, modals, notifications and navigation; - responsive breakpoints; - interaction states; - the accessibility standard it meets (K044). | D10§8; D13§6 | ☐ |
| UX-DS-002 | SHOULD | Prefer improving shared components to building one-off solutions. Consolidate duplicated components that behave inconsistently into the design system. Avoid replacing an existing UI library without a recorded justification. | D13§6 | ☐ |

### K044 — [Accessibility](../kb/03-standards/accessibility.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| UX-A11Y-001 | MUST | Assess every user interface against the applicable WCAG 2.2 level AA requirements, pinned in K110. Cover at least:<br><br>- keyboard navigation; - visible focus states; - semantic markup; - colour contrast; - screen-reader support; - form labels; - accessible feedback for status, validation and errors. | D13§4; D10§8; decision-log D-17 | ☐ |
| UX-A11Y-002 | MUST | Check accessibility for every change to a user interface before the change is verified, and include accessibility in the verification of the affected workflows. | D13§10; D13§11 | ☐ |

### K042 — [Frontend Engineering](../kb/03-standards/frontend-engineering.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| FE-ENG-001 | MUST | Assess the frontend code for:<br><br>- component structure, reusability and duplicated implementations; - consistency between components and the design system (K043); - how components call backend services, including the handling of failed and slow calls; - client-side validation and the feedback it gives. | D13§3; D10§8 | ☐ |

### K046 — [Performance and Scalability](../kb/03-standards/performance-and-scalability.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| PERF-ENG-001 | MUST | Measure before optimizing. Establish a performance baseline for the application as a whole, not only for individual functions, before proposing or making any optimization. | D06§9; D10§7; D10§16; D05§8 | ☐ |
| PERF-ENG-002 | MUST | Assess performance on these dimensions, for the components that exist:<br><br>- API response times and payload sizes; - unnecessary or excessive network requests; - database latency and query efficiency (detailed in K041); - frontend loading time, rendering performance, bundle and asset sizes, and image optimization; - CPU and memory consumption; - caching opportunities; - background processing and queue requirements; - latency of external and third-party services; - concurrent request handling, concurrency and race conditions; - scalability bottlenecks, including infrastructure bottlenecks. | D03§5; D05§8; D06§9; D10§7 | ☐ |
| PERF-ENG-003 | MUST | Identify the actual bottleneck and prioritize improvements by their measurable impact. | D10§7; D05§8; D03§5 | ☐ |
| PERF-ENG-004 | MUST | For each proposed optimization, keep an optimization record with:<br><br>- the baseline measurement; - the actual bottleneck and its root cause; - the proposed change; - the expected benefit; - the implementation complexity; - the security and data-consistency implications; - whether implementation is justified; - how the improvement will be measured; - the actual measured result, after the change; - the regression risk. | D05§8; D06§9 | ☐ |
| PERF-ENG-005 | MUST | When a measurement is not available, state that it is missing and recommend how to obtain it: the tool, the environment and the data needed. Do not substitute an estimate for a measurement. | D03§5 | ☐ |
| PERF-ENG-006 | MUST | Evaluate caching, queues, asynchronous processing and CDN options only where a measured bottleneck justifies them. Introducing any of them is governed by GOV-PRIN-005. | D10§7; D05§8 | ☐ |
| PERF-ENG-007 | SHOULD | Avoid premature optimization: do not optimize code that measurements have not shown to be a bottleneck. | D06§9 | ☐ |

### K047 — [Observability and Monitoring](../kb/03-standards/observability-and-monitoring.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| OBS-MON-001 | MUST | Assess, and implement where appropriate for the components that exist:<br><br>- structured application logging; - error reporting and error tracking; - application health checks; - API monitoring, including latency; - performance monitoring; - background job monitoring; - cron and scheduled-task monitoring; - database monitoring and metrics; - backup monitoring; - uptime monitoring; - infrastructure metrics; - alerting. | D10§13; D06§10 | ☐ |
| OBS-MON-002 | MUST | Evaluate whether candidate monitoring tools (K111) suit the project before recommending them. Base the evaluation on the actual hosting environment, cost class and existing tooling. | D06§10 | ☐ |
| OBS-MON-003 | MUST | Adapt monitoring to the actual hosting environment. Do not assume that root access, Docker, monitoring agents or server-level monitoring are available: confirm what the host permits before recommending a mechanism that needs them. | D06§10 | ☐ |
| OBS-MON-004 | MUST | Design dashboards, for the areas the project has, covering:<br><br>1. application health; 2. API performance; 3. error rates; 4. database performance; 5. security events; 6. infrastructure availability. | D06§10 | ☐ |
| OBS-MON-005 | MUST | Define operational metrics and actionable alerts for the running application. | D10§13 | ☐ |

### K050 — [Privacy and Data Protection](../kb/03-standards/privacy-and-data-protection.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| PRIV-DATA-001 | MUST | Assess privacy and sensitive-data handling for the data the project actually holds:<br><br>- where personal and other sensitive data is collected, stored, processed, cached and transmitted; - who and what can access it; - whether it is exposed through APIs, responses, exports or error messages; - how it is protected at rest and in transit (K036); - data retention: what is kept, for how long, and whether deletion happens as documented, including in backups. | D05§4; D08§4; D10§5; D10§6; D12§3B; D12§3C | ☐ |

### K051 — [Documentation](../kb/03-standards/documentation.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| DOC-ENG-002 | SHOULD | Keep engineering standards, templates, reports, policies and automation tooling separate from application runtime code where practical. | D05§12 | ☐ |
| DOC-ENG-003 | MUST | Keep the engineering registers that apply to the project, each in its owner artifact (K017):<br><br>- requirements and the requirements traceability matrix; - feature inventory; - defects (bug tracker); - security findings; - performance findings; - technical debt; - architecture decisions; - dependencies (dependency inventory); - implementation tasks; - tests and test coverage reports; - releases (release history) and deployment records; - exceptions (waivers, K015). | D05§11; D10§11 | ☐ |
| DOC-ENG-004 | MUST | Every tracked item in a register has: a unique identifier, description, category, evidence, priority, severity where applicable, estimated complexity, dependencies, owner or responsible agent, status, acceptance criteria and verification evidence. Item types that have a schema use it: findings K090, tasks K091, test cases K092, requirements K093, waivers K089. | D05§11 | ☐ |
| DOC-ENG-005 | MUST | Provide standard templates for issues, pull requests, architecture decisions, security reports, performance reports, code reviews, test plans and release notes. Reuse templates the project already has. Each template carries the content that its home rule requires:<br><br>\| Template \| Required content defined by \| \|---\|---\| \| Issue \| Task schema (K091) \| \| Pull request \| CQ-REVIEW-001 \| \| Architecture decision \| K023, K098 (planned) \| \| Security report \| SEC-BASE-006; report templates K099 \| \| Performance report \| K046 (planned) \| \| Code review \| CQ-REVIEW-003, CQ-REVIEW-006 \| \| Test plan \| K045; playbook K076 \| \| Release notes \| REL-DEPLOY-002 \| | D05§11 | ☐ |
| DOC-ENG-006 | MUST | Every engineering standard a project adopts or writes for itself defines: its objective, scope, mandatory requirements, recommended practices, prohibited practices, verification method, automation opportunities, and its exceptions and approval process (K015). | D05§4 | ☐ |

### K061 — [Profile Template](../kb/04-profiles/_profile-template.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| GOV-PROF-001 | MUST | Create a technology profile only for a technology the project actually uses and that needs technology-specific guidance. Candidates include the programming language, frontend and backend frameworks, database, API technology, cloud provider, hosting environment, infrastructure, authentication provider, storage, messaging and queues, and build and deployment tools. Never introduce a technology because it appears in this list. | D05§5 | ☐ |
| GOV-PROF-002 | MUST | Each profile defines its recommended architecture, coding standards, security requirements, testing strategy, performance considerations, recommended tooling, automated checks and compatibility requirements, or marks a section NOT_APPLICABLE with a justification. | D05§5 | ☐ |

---
## Sign-off

| | |
|---|---|
| Approver (name) | Karina Vargas Rios |
| Date | 2026-11-17 |
| Parts A–C decided | ☑ |
