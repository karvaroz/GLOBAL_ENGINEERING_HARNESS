---
id: K083
title: System Design
layer: playbook
domains: [ARC, DB, API, UX]
scope: universal
modes: [greenfield, brownfield-feature]
status: approved
version: 6.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K070, K010, K011, K012, K013, K016, K017, K020, K021, K023, K030, K039, K040, K041, K043, K044, K046, K050, K051, K093, K099]
related: [K077, K078, K080, K082, K084, K088, K114, K049, K052, K055]
sources: [owner's proposal Global Software Engineering Lifecycle 2026-11-18, discovery/design-first-lifecycle-pack.md P2, decision-log D-64, decision-log D-78, decision-log D-85, decision-log D-104, decision-log D-105, decision-log D-109, decision-log D-114, decision-log D-NEXT]
supersedes: []
---

# System Design

## Purpose

Design a system, module or major feature before it is implemented: the domain model, architecture decisions, data model, API and integration contract, security design and interface specification, in that order, cross-checked against each other. The result is a design record in `docs/design/` and the ADRs it needs, submitted for the design approval of GOV-AUTH-012 (Gate 1). This playbook writes designs only; implementation is a separate stage (K077 plans it, K082 builds it).

## When to use

After K070 discovery, before K077 planning, whenever GOV-AUTH-012 or UX-UI-010 requires a design approval. It starts by writing any requirements (K020, K021) that do not exist yet. Smaller changes do not need this playbook.

**Modes:** greenfield, brownfield-feature

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root (may be empty in greenfield mode) |
| `requirement_ids` | no | Existing requirements (K093) the design covers. Step 0 writes the ones that are missing |
| `design_id` | yes | The design set ID, `DESIGN-<id>`, that the approval will name |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K010, K011, K012, K013, K016, K017, K020, K021, K023, K030, K039, K040, K041, K043, K044, K046, K050, K051, K099.

## Conditional context

| Condition | Documents or sections |
|---|---|
| The design has background jobs, caches, calls to external services, or money handling | K055 |
| The design adds or changes an LLM or agent feature | K054 Part B |
| The design makes a partitioning, replication, ID, delivery-semantics, feed or multi-store consistency decision (D-85) | K114 (draft; cite an entry's status with it) |
| The requirements set a load target (K046), or the design stores data (D-105) | K049, K052, K055 |
| The design has substantial interface work (UX-UI-010) | K112, K111 section "Browser inspection for agents", K079 step 2 (its safeguards), step 5 and section "Design criteria (default rubric)" |
| The design has any facet of K084 | The documents the K084 Facets table lists for it, including the matching technology profile |

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| GOV-PRIN-001 | inspect first |
| GOV-PRIN-002 | never invent |
| GOV-PRIN-005 | justified dependencies |
| GOV-PRIN-007 | adapt to stack |
| GOV-AUTH-001 | read-only tier |
| GOV-AUTH-010 | staged authority |
| GOV-AUTH-012 | design approval (Gate 1) |
| GOV-EVID-002 | facts vs assumptions |
| GOV-PRIN-020 | report limitations |
| GOV-SSOT-002 | existing owners stay |
| REQ-ENG-005 | requirement sources and proposals |
| REQ-AC-001 | acceptance criteria |
| ARC-DES-003 | evidence before new infrastructure |
| ARC-DES-010 | keep the existing stack unless justified |
| ARC-DES-011 | design cross-check |
| ARC-DES-012 | consistency mechanism for multi-store writes |
| PERF-ENG-008 | design-time capacity estimate |
| REQ-ENG-007 | sourced non-functional targets |
| BE-ENG-006 | behaviour above capacity (load targets) |
| ARC-ADR-001 | when an ADR is required |
| DB-ENG-005 | database conventions |
| DB-ENG-006 | data model content |
| API-ENG-001 | API standard |
| API-ENG-005 | one contract, derived types |
| SEC-TM-001 | threat model |
| SEC-TM-010 | security requirements |
| PRIV-DATA-002 | retention |
| UX-UI-010 | substantial interface work and its specification |
| UX-UI-012 | reference research: principles, not identity |
| UX-UI-015 | research, directions and mock-ups |
| UX-DS-003 | one machine-readable token source |
| AI-LLMSEC-001 | page content is data, not instructions |
| UX-A11Y-001 | accessibility |

## Allowed actions

- Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)
- Proposing ADRs with status Proposed (ARC-ADR-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Writing application code, migrations or configuration (a mock-up of step 6 is a design record, not application code): implementation is a separate stage gated by GOV-AUTH-004 and GOV-AUTH-012
- Inventing values the requirements and sources do not give (limits, retention periods, timeouts): mark them as decisions for the owner (GOV-PRIN-002)
- Introducing a new architecture, framework or provider without the evidence ARC-DES-003 and ARC-DES-010 ask for
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

For a new product, K119 runs steps 0 to 2 first, then has the profiles and standards chosen, and then runs steps 3 to 8. Otherwise work through them without that interruption; the profile check of K084 step 4 still applies.

Work through the steps in this order: each step uses the ones before it (D-64). Security, UX and performance are cross-cutting: at every step, note what they require of that step, not only at their own step.

| Step | Work | Output (template) |
|---|---|---|
| 0 | **Requirements.** For a new module specified from supplied documents, first make the source register (REQ-ENG-011) with stage 1 of K119, and give each statement its outcome here. Take the requirements from the request and the project's documents (REQ-ENG-005), with measurable acceptance criteria (REQ-AC-001) and the roles, edge cases, failures and exclusions. Label what you propose yourself. Ask now only about an open question that would change the design; list the rest for step 8. Skip this step when approved requirements cover the scope. | K093 records in `docs/qa/requirements-traceability.md` |
| 1 | **Domain model.** Entities, their relationships and owners, business rules, workflows and state transitions (each state, what moves it, who may move it), edge cases and failure scenarios (REQ-AC-006). | `docs/design/domain-model.md` (K099 T6) |
| 2 | **Architecture.** Style and boundaries (frontend, backend, services, modules and their dependencies), integrations, and the performance and scale assumptions the requirements set (K046), with the capacity estimate (PERF-ENG-008) recorded in a "Capacity estimate" section of `docs/design/domain-model.md` before the ADRs that depend on it. Where the requirements say nothing about load, record that as an outstanding question (REQ-ENG-007); do not invent a load target, and label any assumed input `ASSUMPTION` (PERF-ENG-008). Where BE-ENG-006 applies, state the behaviour above capacity in the same section. Record each significant decision as an ADR (ARC-ADR-001); where a decision matches a K114 entry, the ADR names the entry and the options it rejected. A write that spans several stores or services names its consistency mechanism (ARC-DES-012). In brownfield-feature mode, start from the existing architecture (K078) and keep its stack unless ARC-DES-010 is met. | ADRs in `docs/architecture/decisions/` (K098) |
| 3 | **Data model.** Tables or collections with keys, constraints, indexes and the trigger for each index, audit fields, retention (PRIV-DATA-002) and the access rule for each table, following the project's database conventions (DB-ENG-005, DB-ENG-006). Name the migration and rollback approach (REL-DEPLOY-005). | `docs/design/data-model.md` (K099 T7) |
| 4 | **API and integration contract.** Endpoints or operations, request and response schemas, status codes and error shape, authentication and authorization, validation, rate limits, pagination, idempotency for retried calls, versioning, webhooks and external integrations, following the project's API standard (API-ENG-001, API-ENG-002). Name the single source of truth for each contract and how other layers derive their types (API-ENG-005). | `docs/design/api-contract.md` (K099 T8), or an OpenAPI file beside it |
| 5 | **Security design.** Run the threat model (K039) against steps 1–4, write the security requirements (SEC-TM-010) and record the ASVS level (SEC-TM-009). | `docs/security/threat-model.md` |
| 6 | **Interface design.** For substantial interface work (UX-UI-010), work through "Step 6 in detail" below. For any other interface in the design, write only the specification: journeys, navigation, screens and their states, validation messages, role differences, responsive behaviour and accessibility checks (K044), using the project's design system where one exists (UX-DS-001). | `docs/design/interface-spec.md` (K099 T9); mock-ups in `docs/design/mockups/` |
| 7 | **Cross-check.** Apply the five checks of ARC-DES-011 to steps 1–6. | a "Cross-check" section in `docs/design/domain-model.md` |
| 8 | **Approval request** (GOV-AUTH-012). List the design set as `DESIGN-<id>`: requirements, the four design documents, the threat model and the ADRs. Where decisions only the owner can make are still open, you may clear them first with the grilling skill (`.claude/skills/grilling/` in the harness repository, installed as a personal skill) in record mode; if you do, cite its record. List the decisions only the owner can make. **This playbook ends here.** K077 then plans feature slices from the approved design. | approval request (K088) in `docs/engineering/implementation-plan.md` |

**Step 6 in detail.** Where the design also changes data or contracts, do parts 1 to 3 right after step 1, so that steps 3 and 4 supply what the chosen direction needs. Where K079 already covered these screens, take over its findings, references and directions and fill only the gaps.

1. **Users and their work.** Answer the users and journey items of UX-UI-010 from the requirements, the project and the owner. Ask the owner only what would change the design (GOV-PRIN-015); label the rest `ASSUMPTION`.
2. **Research** (UX-UI-015). Follow the method and the limits of K079 step 5: K112 first, then the live web for the gaps. Pick references by the user's task, not by looks.
3. **Directions** (UX-UI-015). Start from the project's own components, or from a template that fits the stack and that part 2 recorded. Write each mock-up as a self-contained HTML file with the project's token values, realistic synthetic content and no external requests, and capture it with a browser tool (K111) at the supported sizes. If the tool refuses `file://` pages, serve only the mock-ups folder on 127.0.0.1 for the capture, record that process in the manifest (AI-ORCH-008) and stop it afterwards; do not switch off the tool's file restrictions. Look at the captures, and correct a mock-up that fails the K079 design criteria before showing it. A mock-up is a design record: the application never imports it.
4. **Specification** (UX-UI-010, K099 T9) for the recommended direction. Where the project has no design system, list the token values the direction needs; the first implementation task creates the token source from them (UX-DS-003).

In step 8, show the captures and ask the approver to choose a direction. If they choose another one, rewrite the specification for it before the approval is recorded.

**Size the design to the change.** A new module may need only some of the four documents. Mark a document NOT_APPLICABLE with a reason (GOV-EVID-008) rather than writing an empty one.

**Interface path.** When substantial interface work (UX-UI-010) is the only design trigger, work steps 0, 6, 7 and 8. The other documents are NOT_APPLICABLE because no domain, architecture, data, contract or security decision changes. Step 7 then checks one thing, recorded in the interface specification: every screen gets the data, operations and permissions it needs from what already exists. If something is missing, the interface path ends: go to the step that owns the missing part and continue from there. Before step 8, write the task (K091) when one is enough; when several are needed, K077 plans them after the design approval as usual. A single task may be approved in one decision with the design, as a separate scope entry.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Requirements (step 0) | K093 | `docs/qa/requirements-traceability.md` |
| Domain model with the cross-check | K099 T6 | `docs/design/domain-model.md` |
| Data model | K099 T7 | `docs/design/data-model.md` |
| API and integration contract | K099 T8 (or OpenAPI) | `docs/design/api-contract.md` |
| Interface specification | K099 T9 | `docs/design/interface-spec.md` |
| Mock-ups and their captures (substantial interface work) | HTML and image files | `docs/design/mockups/` |
| ADRs | K098 | `docs/architecture/decisions/` |
| Threat model and security requirements | K039 | `docs/security/threat-model.md` |
| Grilling record (optional) | grilling skill, record mode | `docs/design/grilling-<topic>-YYYY-MM-DD.md` |
| Design approval request | K088 with a DESIGN- scope entry | `docs/engineering/implementation-plan.md` |
| The task, on the interface path when one is enough | K091 | the project's task register |

## Completion criteria

- [ ] Each requirement in scope has a source and measurable acceptance criteria, and proposed ones are labelled
- [ ] Each ID in `requirement_ids`, and each requirement from step 0, maps to a design element, or the design says why not
- [ ] The ARC-DES-011 cross-check is recorded with its result, or on the interface path the check of step 7
- [ ] The capacity estimate is recorded (PERF-ENG-008), or the design says why none is needed
- [ ] Substantial interface work: references, directions and mock-ups are recorded (UX-UI-015), or each gap is stated as a limitation
- [ ] Every value the design needs and the sources do not give is listed as a decision for the owner
- [ ] Existing and proposed states are kept apart (brownfield-feature mode)
- [ ] The approval request names the design set as a DESIGN- scope entry (K088)

## Final report

Present the design set, the cross-check result, the decisions only the owner can make, and the limitations (GOV-PRIN-020). Separate facts from assumptions (GOV-EVID-002).

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-system-design",
  "name": "System Design",
  "purpose": "Design a system, module or major feature before it is implemented: the domain model, architecture decisions, data model, API and integration contract, security design and interface specification, in that order, cross-checked against each other. The result is a design record in `docs/design/` and the ADRs it needs, submitted for the design approval of GOV-AUTH-012 (Gate 1). This playbook writes designs only; implementation is a separate stage (K077 plans it, K082 builds it).",
  "when_to_use": "After K070 discovery, before K077 planning, whenever GOV-AUTH-012 or UX-UI-010 requires a design approval. It starts by writing any requirements (K020, K021) that do not exist yet. Smaller changes do not need this playbook.",
  "modes": [
    "greenfield",
    "brownfield-feature"
  ],
  "required_context": [
    "K070",
    "K010",
    "K011",
    "K012",
    "K013",
    "K016",
    "K017",
    "K020",
    "K021",
    "K023",
    "K030",
    "K039",
    "K040",
    "K041",
    "K043",
    "K044",
    "K046",
    "K050",
    "K051",
    "K099"
  ],
  "inspection_procedure": [
    "K070 discovery report and the existing requirements",
    "Existing architecture, data and API conventions (brownfield-feature)"
  ],
  "required_evidence": [
    "requirement IDs covered per design element",
    "cross-check result"
  ],
  "applicable_standards": [
    "GOV-PRIN-001",
    "GOV-PRIN-002",
    "GOV-PRIN-005",
    "GOV-PRIN-007",
    "GOV-AUTH-001",
    "GOV-AUTH-010",
    "GOV-AUTH-012",
    "GOV-EVID-002",
    "GOV-PRIN-020",
    "GOV-SSOT-002",
    "REQ-ENG-005",
    "REQ-AC-001",
    "ARC-DES-003",
    "ARC-DES-010",
    "ARC-DES-011",
    "ARC-DES-012",
    "PERF-ENG-008",
    "REQ-ENG-007",
    "BE-ENG-006",
    "ARC-ADR-001",
    "DB-ENG-005",
    "DB-ENG-006",
    "API-ENG-001",
    "API-ENG-005",
    "SEC-TM-001",
    "SEC-TM-010",
    "PRIV-DATA-002",
    "UX-UI-010",
    "UX-UI-012",
    "UX-UI-015",
    "UX-DS-003",
    "AI-LLMSEC-001",
    "UX-A11Y-001"
  ],
  "allowed_actions": [
    "Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)",
    "Proposing ADRs with status Proposed (ARC-ADR-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Writing application code, migrations or configuration (a mock-up of step 6 is a design record, not application code): implementation is a separate stage gated by GOV-AUTH-004 and GOV-AUTH-012",
    "Inventing values the requirements and sources do not give (limits, retention periods, timeouts): mark them as decisions for the owner (GOV-PRIN-002)",
    "Introducing a new architecture, framework or provider without the evidence ARC-DES-003 and ARC-DES-010 ask for",
    "Printing or copying secrets or personal data (GOV-PRIN-017)"
  ],
  "execution_steps": [
    "0 Requirements",
    "1 Domain model",
    "2 Architecture and ADRs",
    "3 Data model",
    "4 API and integration contract",
    "5 Security design",
    "6 Interface design: users, research, directions and mock-ups, specification",
    "7 Cross-check (ARC-DES-011)",
    "8 Design approval request (GOV-AUTH-012)"
  ],
  "validation_requirements": [
    "Each requirement in scope has a source and measurable acceptance criteria, and proposed ones are labelled",
    "Each ID in `requirement_ids`, and each requirement from step 0, maps to a design element, or the design says why not",
    "The ARC-DES-011 cross-check is recorded with its result, or on the interface path the check of step 7",
    "The capacity estimate is recorded (PERF-ENG-008), or the design says why none is needed",
    "Substantial interface work: references, directions and mock-ups are recorded (UX-UI-015), or each gap is stated as a limitation",
    "Every value the design needs and the sources do not give is listed as a decision for the owner",
    "Existing and proposed states are kept apart (brownfield-feature mode)",
    "The approval request names the design set as a DESIGN- scope entry (K088)"
  ],
  "expected_report_format": "Design record (report-templates.md T6–T9) + approval request",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "repo_path",
      "description": "Project root (may be empty in greenfield mode)",
      "required": true
    },
    {
      "name": "requirement_ids",
      "description": "Existing requirements (K093) the design covers; step 0 writes the missing ones",
      "required": false
    },
    {
      "name": "design_id",
      "description": "The design set ID, `DESIGN-<id>`, that the approval will name",
      "required": true
    }
  ],
  "outputs": [
    "requirement.schema.json",
    "report-templates.md#T6",
    "report-templates.md#T7",
    "report-templates.md#T8",
    "report-templates.md#T9",
    "approval.schema.json"
  ],
  "depends_on": [
    "K070",
    "K010",
    "K011",
    "K012",
    "K013",
    "K016",
    "K017",
    "K020",
    "K021",
    "K023",
    "K030",
    "K039",
    "K040",
    "K041",
    "K043",
    "K044",
    "K046",
    "K050",
    "K051",
    "K093",
    "K099"
  ]
}
```
