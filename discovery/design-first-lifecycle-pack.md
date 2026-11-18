# Design-First Lifecycle — Approval Pack

**Prepared:** 2026-11-18 · **Input:** the owner's proposal "Global Software Engineering Lifecycle" (12 phases, design order, design documents, 7 principles, 3 gates, an agent rule, a per-feature flow); a read-only coverage map of the KB · **Decision ID if approved:** D-64 · **Approver:** Karina Vargas Rios · **Outcome:** approved as proposed on 2026-11-18 (decision-log D-64, "approve all") and applied

Nothing is changed in `kb/` yet.

## 1. What the KB already covers

| Proposal item | Coverage | Where |
|---|---|---|
| 1 Discovery and requirements | Strong | K070; K020 REQ-ENG-001…010; K021 REQ-AC-001…006; K093; QA-PERM-001 |
| 7 Security and threat modeling | Full | K039 SEC-TM-001…011 (threat model required for greenfield; ASVS level; security requirements before feature planning); K032–K038; K110 |
| 8 Implementation planning | Full | K022 PLAN-001…011; K077; K053 AI-ORCH-*; K088/K091 |
| 9 Environment and infrastructure | Strong | K048, K049, K031 CQ-QUAL-002, K047, K036; profiles K060, K062, K064; K080 |
| 11 Testing and QA | Full | K045, K076, K025, K012 |
| 12 Deploy, monitor, improve | Full | K026, K047, K027, K031 CQ-DEBT-* |
| Single source of truth; documentation sync | Full | K017 GOV-SSOT-001…004; GOV-PRIN-008; K014 DoD U9 |
| Gate 2 (implementation approval) | Full | GOV-AUTH-004 (blocking CHK-APPROVAL-REF); K077 approval request |
| Gate 3 (release approval) | Full | K014 GOV-DOD-*; K026 REL-DEPLOY-001; QA-REL-001; GOV-AUTH-006 |
| Agent rule (inspect before changing, no new architecture without reason) | Full | GOV-PRIN-001, -002, -005, -008; ARC-DES-003, -010; ARC-ADR-001, -004 |

## 2. What is missing

| # | Gap | Evidence |
|---|---|---|
| G1 | **No Gate 1:** no rule says a new system or major feature needs an approved design before implementation tasks are approved, and an approval (K088) can only list task IDs | `approval.schema.json` scope pattern `^TASK-…$`; GOV-AUTH-010 names "design and plan" as a stage but no design approval |
| G2 | **No design playbook for a new system:** nothing produces a domain model, data model, API contract or interface spec before code | K078 runs on existing projects only; K079 is an audit; K070/K077/K080 produce discovery and plans, not design |
| G3 | **No home for design artifacts:** domain model, data model, API contract, interface spec | DOC-ENG-001 layout has no `docs/design/`; DB-ENG-005 and API-ENG-001 name an owner artifact without a path |
| G4 | **No design order and no cross-check** between requirements, data model, API, security and interface | No rule or check; CHK-RTM-COMPLETE checks requirements ↔ tests only |
| G5 | **Contract and type drift:** nothing requires database types, API types and frontend types to come from one definition | API-ENG-004 (machine-readable contract) is SHOULD |
| G6 | **Standards are audit-oriented:** K040, K041, K043 tell an agent how to assess what exists; few say what to design | e.g. no data-model content rule (entities, keys, audit fields, retention, access per table) |
| G7 | **Per-feature flow:** the unit is the task or batch; "a feature through every layer, verified before the next" is not stated | GOV-PRIN-004, GOV-TRC-006 (SHOULD), QA-STRAT-008 (SHOULD) |

## 3. Proposed changes

The proposal's intent is adopted. Its form is adapted to the KB's rules: one home per artifact (DOC-ENG-001, GOV-SSOT), no invented values, and rules sized by risk, so a small fix does not need twelve documents.

### P1 — Gate 1: design approval (GOV-AUTH-012 · MUST, K011)

> Before implementation tasks for a **new system, a new module, or a change that needs an ADR (ARC-ADR-001) or a named approval under GOV-AUTH-008** are approved, the project has a design set approved by a named human: requirements (K020), the design record (P3), the threat model with security requirements (SEC-TM-001, SEC-TM-010) and the ADRs it needs. Smaller changes record their design in the task (`proposed_solution`, K091).

- **Approval record (K088):** `scope` also accepts `DESIGN-<id>` entries, so one approval can approve a design set. A task approval may cite the design approval it builds on.
- **Check:** CHK-APPROVAL-REF reports a task that needs Gate 1 but cites no approved design. It starts report-only and keeps the same blocking condition as before.
- **Version effect:** K011 1.0.0 → 2.0.0 (new MUST); K088 schema MINOR (an additive pattern).

**Decision:** ☑ Approve ☐ Approve as SHOULD (K011 1.1.0) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### P2 — New playbook K083 "System Design" (greenfield and major features)

- **Runs:** after K070 discovery and the approved requirements, before K077 planning.
- **Steps, in this order** (the proposal's dependency order):
  1. Domain model: entities, relationships, workflows, state transitions, edge cases.
  2. Architecture: style, boundaries, modules, integrations, recorded as ADRs.
  3. Data model: tables, keys, constraints, indexes, audit fields, retention, and access rule per table (RLS where the stack has it).
  4. API and integration contract: endpoints, request and response schemas, status codes, authn/authz, validation, rate limits, pagination, versioning, webhooks.
  5. Security design: the K039 threat model and the security requirements, run against steps 1–4.
  6. Interface specification: journeys, screens, states (loading, empty, error, success), role differences, accessibility (K043, K044).
  7. Cross-check (P4).
  8. Approval request (P1).
- **Cross-cutting concerns** (security, UX, performance) are named at every step, not only at their own step.
- **Modes:** greenfield, brownfield-feature.
- **Outputs:** the design record (P3) and the ADRs.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### P3 — Homes and templates for design artifacts (DOC-ENG-001 PATCH, K099 MINOR)

**Default layout:** `docs/design/` holds `domain-model.md`, `data-model.md`, `api-contract.md` (or an OpenAPI file next to it) and `interface-spec.md`.

The other documents in the proposal already have homes, so they are not duplicated:

| Proposal document | KB home |
|---|---|
| `requirements.md`, `use-cases.md` | K093 requirement records |
| `architecture.md`, `deployment-architecture.md` | `docs/architecture/` blueprint and diagrams |
| `security-design.md` | `docs/security/threat-model.md` |
| `implementation-plan.md` | `docs/engineering/implementation-plan.md` |
| `testing-strategy.md` | `docs/qa/` |
| `decisions/` | `docs/architecture/decisions/` |

**Templates:** K099 adds one template per design artifact. DB-ENG-005 and API-ENG-001 point to `docs/design/` as their default owner artifact.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### P4 — Design cross-check (ARC-DES-011 · MUST, K030; check report-only)

> Before the design is approved, check it against itself:
> - every requirement in scope is covered by the design;
> - every entity in the data model has an access rule;
> - every endpoint uses only entities in the data model and names who may call it;
> - every screen uses only endpoints in the contract;
> - every threat-model mitigation maps to a design element.
>
> Record the result in the design record.

- **Check:** CHK-DESIGN-CONSISTENT, report-only. It needs a structured form of the design record, so it is implemented after one pilot. Until then the checklist is applied by hand in K083 step 7.
- **Version effect:** K030 2.0.0.

**Decision:** ☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### P5 — One contract, derived types (API-ENG-005 · MUST, K040)

> Each data and API contract has one source of truth (the database schema, a schema-validation definition or an OpenAPI file). Types used by other layers are generated from it or checked against it in CI. They are never written twice by hand.

- **Profiles add the how:** K060 adds generated database types (`supabase gen types`) and a CI drift check.
- **Version effect:** K040 2.0.0. API-ENG-004 (machine-readable contract) stays SHOULD for existing APIs.

**Decision:** ☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### P6 — Design-time rules in the data and interface standards

- **DB-ENG-006 · SHOULD (K041 1.1.0):** the data model records, per table:
  - its purpose, keys, constraints and indexes, with the trigger for each index;
  - audit fields (created, updated and who changed it);
  - its retention period (PRIV-DATA-002);
  - its access rule.

  Normalization departures are stated with their reason.
- **UX-UI-010 · SHOULD (K043 1.1.0):** before UI tasks for a new screen or flow, the interface spec states:
  - the journey, the screens and their states;
  - validation messages;
  - role differences and the accessibility checks.

  For small changes, a text mock-up in the task is enough.

**Decision:** ☑ Approve ☐ Approve one ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### P7 — Feature slices (K077 and K082 text, PATCH)

Planning (K077) groups tasks into **feature slices**: one feature through data, API, interface, security and tests. A slice is verified (K082) before the next one starts. This is guidance text that applies GOV-PRIN-004 and GOV-TRC-006; it adds no new rule.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### P8 — Small additions to existing gates

- **QA-REL-001 (Gate 3):** add "performance targets met, where the requirements set them (QA-NFR-001)" to its list. The new item adds to the rule's existing condition and invents no target.
- **The seven principles:** recorded in K010 as a summary table that points to the rules above. No new rule duplicates GOV-PRIN-*.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

## 4. Not adopted, and why

| Proposal item | Why not |
|---|---|
| Twelve mandatory files in every repository | Six of them already have homes. Requiring files that duplicate those homes breaks GOV-SSOT-001, and requiring them for small changes adds process without benefit. P1 scales by change size |
| Twelve phases as a new rule set | The KB already models stages (GOV-AUTH-010) and playbooks. P2 adds the missing design stage, and the other phases map to existing playbooks |
| A separate "never assume the project is empty" rule | GOV-PRIN-001, GOV-PRIN-002 and ARC-DES-010 already say it |
| TDD for every task | Neither the sources nor a pilot support it as a MUST. Test-first stays a K082 practice for fixes (the "fails before" step) |

## 5. Pilot

The first project that runs K083 is the pilot. **Exit criteria:**
- the design record passes the P4 checklist;
- every K082 task cites its design approval;
- the owner judges whether the design phase saved rework.

The help desk (mesa-de-ayuda) already follows this order informally: a design doc, then a plan, then tasks. It can serve as the first worked example.

## 6. Related, not in this pack

The **engineering starter kit** (a vetted Next.js + Supabase repository template, and the missing Next.js profile) is a separate pack. It needs the downloaded starter vetted first.
