---
id: K070
title: Project Discovery
layer: playbook
domains: [GOV, ARC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 4.0.0
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K010, K011, K012, K013, K099]
related: [K056, K071, K072, K073, K074, K075, K076, K077, K078, K079, K080, K084]
sources: [D01 §2, D02 §1, D03 §2, D04 §1, D05 §3, D06 §3, D07 §1, D08 §5 PHASE 1, D09 §2, D10 §1, D11 §1, D12 §2, D13 §3, duplicate-analysis CL-01, decision-log D-109, decision-log D-116, decision-log D-NEXT]
supersedes: []
---

# Project Discovery

## Purpose

Establish an evidence-based inventory of the actual project before any assessment, plan or change. This is a shared module: every other playbook runs it first, together with its own extension block.

## When to use

When the K084 route names it, or when another playbook runs it as its first step. In greenfield mode, it inventories the requirements, constraints and any existing assets instead of code.

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Repository or project root |
| `depth` | no | `full` (default): the whole core inventory. `targeted`: only the items the route's facets touch (K084) |
| `extension` | no | Extension block(s) to add: security, ux, review, architecture, framework, audit, planning |
| `supplied_documents` | no | Requirements, previous reports, or the review document (D04) |

## Required context

Load these KB documents, plus their `depends_on` closure: K010, K011, K012, K013, K099.

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| GOV-PRIN-001 | inspect first |
| GOV-PRIN-002 | never invent |
| GOV-AUTH-001 | read-only tier |
| GOV-AUTH-002 | forbidden in read-only |
| GOV-EVID-001 | evidence for every claim |
| GOV-EVID-002 | facts vs assumptions |
| GOV-PRIN-017 | no secrets in outputs |
| GOV-PRIN-020 | report limitations |
| GOV-EVID-004 | docs are not implementation |
| GOV-EVID-005 | config is not active config |
| GOV-SSOT-002 | existing owners stay owners |
| GOV-PRIN-008 | reuse existing |
| GOV-EVID-015 | re-verify persisted facts |
| LEGAL-OBL-001 | obligations register |
| LEGAL-OBL-003 | when a legal gap blocks |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

### Core inventory (all playbooks)

Record each item with an evidence reference, or mark it **UNKNOWN**:

1. Programming languages and versions.
2. Frameworks and libraries; package managers; dependencies.
3. Frontend and backend architecture; modules, services and applications.
4. Database engines and versions, schemas, relationships, indexes and migrations.
5. Authentication, authorization and permissions mechanisms, and the main data flows.
6. API endpoints and integrations; external services and third-party providers.
7. File storage and upload functionality.
8. Background jobs, queues, scheduled tasks and serverless functions.
9. Caching systems.
10. Configuration and environment variables. Record names only, never values.
11. Hosting, infrastructure and deployment process.
12. CI/CD pipelines.
13. Existing tests and test coverage.
14. Existing documentation and engineering conventions.
15. Logging, monitoring and error handling.
16. Data protection and privacy: what personal or sensitive data is processed and where it is stored; the countries where the product is offered and the third parties that receive personal data, as far as the repository shows them.

Also record where the documentation and the implementation disagree.

### Extension blocks

| Extension | Additional items | Source |
|---|---|---|
| `security` | Application entry points; trust boundaries; initial attack surface; authentication and authorization flows; existing security controls. **Files to inspect:** `package.json` and lockfiles; Composer files and PHP configuration; Dockerfiles and deployment manifests; environment-variable references; authentication and authorization middleware; API routes and server actions; database migrations; RLS policies and database functions; storage policies; CI/CD workflows; existing security documentation and tests. | D09 §2, D08 §5 PHASE 1, D06 §3 |
| `ux` | Modules, screens, user roles and workflows; relevant business rules and functional requirements; UI components and design patterns; design system and styling conventions; reusable and duplicated components; validation, loading, success and error states; desktop, tablet and mobile behaviour; how the frontend calls the backend; existing accessibility practices | D13 §3 |
| `review` | Locate the supplied review document and understand its full contents | D04 §1 |
| `architecture` | Third-party providers and services; development tools and workflows; environments (local, development, test, staging, production, CI, preview); security and monitoring tools; AI models and services | D11 §1–2 |
| `framework` | Git repository configuration; secrets and sensitive configuration files (identify only); dependency licences; development environment; business requirements and functional capabilities | D05 §3, D10 §1 |
| `audit` | For each feature: implemented, partially implemented, unused, duplicated or incomplete | D12 §2 |
| `planning` | Existing issues, bugs and unfinished work; previous decisions and constraints; current implementation status; business, functional and non-functional requirements; external services and infrastructure dependencies | D02 §1 |

### Steps

1. **Reuse first.** If a discovery report for the same revision exists, use it and re-verify the facts you rely on. Then run what is missing: the core inventory at the requested `depth`, and each requested extension block. In `targeted` depth, list the items you left out as not inspected. When a report already exists, update the sections you inspected in place, note the revision each was checked at, and keep the rest (GOV-PRIN-019).
2. For every item, classify its provenance: CONFIRMED, INFERRED, PROPOSED or UNKNOWN (K013).
3. List anything outdated, unused, duplicated, disconnected or potentially dangerous as a **candidate** for the relevant playbook. Do not classify it at this stage (GOV-EVID-009). Existence is not use: do not treat a dependency, feature or endpoint as used just because it exists (GOV-EVID-003, CQ-DEAD-001).
4. List the missing information and the access needed to obtain it.
5. **Legal obligations register.** At any depth, look for the project's obligations register (LEGAL-OBL-001). Report it when there is none, or when an entry's next review date has passed, and propose one task for the owners to create or review it. When an open task or a recorded owner decision already covers this, cite it instead of proposing another. This does not stop the current request unless LEGAL-OBL-003 blocks what the request changes. Read K056 when a register exists or a legal gap is found.
6. **Reuse findings.** When the request will add something (a component, helper, table, endpoint, dependency or service), record for each one what already exists that could serve, with its location, or the search that found nothing. Include earlier decisions (ADRs) on the same subject.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Discovery report | K099 T1 | `docs/engineering/discovery-report.md` |
| Inventory facts | Report tables with provenance | same file |

## Completion criteria

- [ ] Every core item in the requested depth has evidence or is marked UNKNOWN; items left out are listed
- [ ] The state of the obligations register is reported
- [ ] Each planned addition has a reuse finding
- [ ] Every requested extension block is completed
- [ ] No secret values appear in the output
- [ ] Limitations section lists missing access

## Final report

Use report template **T1**. Start the report with a provenance summary: the count of CONFIRMED, INFERRED and UNKNOWN items. A row that carries more than one label (for example code CONFIRMED, production UNKNOWN) counts once for each label.

The project inventory (D05 §3 `project-inventory.md`, D-08 "inventory") is the set of inventory tables inside this report. It is not a separate file.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-project-discovery",
  "name": "Project Discovery",
  "purpose": "Establish an evidence-based inventory of the actual project before any assessment, plan or change. This is a shared module: every other playbook runs it first, together with its own extension block.",
  "when_to_use": "When the K084 route names it, or when another playbook runs it as its first step. In greenfield mode, it inventories the requirements, constraints and any existing assets instead of code.",
  "modes": [
    "greenfield",
    "brownfield-feature",
    "brownfield-audit"
  ],
  "required_context": [
    "K010",
    "K011",
    "K012",
    "K013",
    "K099"
  ],
  "inspection_procedure": [
    "Repository tree",
    "Manifests and lockfiles",
    "Configuration (names only)",
    "Schemas and migrations",
    "Routes and middleware",
    "CI workflows",
    "Tests",
    "Documentation"
  ],
  "required_evidence": [
    "file:line or config path per inventory item"
  ],
  "applicable_standards": [
    "GOV-PRIN-001",
    "GOV-PRIN-002",
    "GOV-AUTH-001",
    "GOV-AUTH-002",
    "GOV-EVID-001",
    "GOV-EVID-002",
    "GOV-PRIN-017",
    "GOV-PRIN-020",
    "GOV-EVID-004",
    "GOV-EVID-005",
    "GOV-SSOT-002",
    "GOV-PRIN-008",
    "GOV-EVID-015",
    "LEGAL-OBL-001",
    "LEGAL-OBL-003"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)"
  ],
  "execution_steps": [
    "Reuse an existing report",
    "Core inventory",
    "Extension blocks",
    "Provenance classification",
    "Candidate list",
    "Limitations",
    "Legal obligations register",
    "Reuse findings"
  ],
  "validation_requirements": [
    "Every core item in the requested depth has evidence or is marked UNKNOWN; items left out are listed",
    "The state of the obligations register is reported",
    "Each planned addition has a reuse finding",
    "Every requested extension block is completed",
    "No secret values appear in the output",
    "Limitations section lists missing access"
  ],
  "expected_report_format": "report-templates.md T1",
  "acceptance_criteria": [
    "Discovery report complete per completion criteria"
  ],
  "inputs": [
    {
      "name": "repo_path",
      "description": "Repository or project root",
      "required": true
    },
    {
      "name": "depth",
      "description": "full (default) or targeted: only the items the route's facets touch (K084)",
      "required": false
    },
    {
      "name": "extension",
      "description": "Extension block(s) to add: security, ux, review, architecture, framework, audit, planning",
      "required": false
    },
    {
      "name": "supplied_documents",
      "description": "Requirements, previous reports, or the review document (D04)",
      "required": false
    }
  ],
  "outputs": [
    "report-templates.md#T1"
  ],
  "depends_on": [
    "K010",
    "K011",
    "K012",
    "K013",
    "K099"
  ]
}
```
