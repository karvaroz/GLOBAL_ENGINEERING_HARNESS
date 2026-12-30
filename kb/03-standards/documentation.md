---
id: K051
title: Documentation
layer: standard
domains: [DOC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.5.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K013, K015, K017]
related: [K001, K014, K023, K024, K026, K045, K098, K099]
sources: [C057, C059, C280, C290, C291, D05 §4, D05 §11, D05 §12, D06 §4, D10 §11, D10 §12, decision-log D-08 D-09 D-64, decision-log D-112, decision-log D-114, decision-log D-116, decision-log D-117, decision-log D-127, decision-log D-NEXT]
supersedes: []
---

# Documentation

## Purpose

This standard covers how a project's engineering documentation is organized: the default output layout, the registers a project keeps, the fields of a tracked item, the templates it provides, and the structure of a project's own standards documents. It consolidates D05 §4, §11 and §12, D06 §4, D10 §11 and §12, and decision D-08.

It is the single home of the D-08 default layout. Playbooks that list a "Default location (D-08)" for their outputs apply DOC-ENG-001.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-SSOT-001 | One owner artifact per information type (the registry is K017) |
| GOV-SSOT-002 | An existing project owner and location override the defaults |
| GOV-SSOT-003 | Documentation describes the actual implementation and is updated in the same change |
| GOV-SSOT-004 | Check for an existing location before creating a folder or document type |
| GOV-PRIN-019 | Preserve documentation and history; update registers in place |
| GOV-PRIN-007 | Adapt to the actual stack; do not impose what does not apply |
| GOV-VOC-001, GOV-VOC-005 | Enumerated values and work statuses (D10 §11's status list is replaced by K013) |
| GOV-TRC-006 | Feature traceability (D10 §11) |
| PLAN-009, PLAN-010 | How progress is documented; planning outputs |

**Standards stay in the KB.** D06 §4 asked for nine `docs/engineering/*-STANDARDS.md` files in each project. Under K017 the KB owns reusable standards. A project records which standards it adopts and how (the "standards adoption record" in DOC-ENG-001) and links to the KB instead of copying it.

## Rules

### DOC-ENG-001 · MUST

Unless the project already has its own conventions (GOV-SSOT-002), harness outputs are written under `docs/` in this default layout, with lower-kebab file names and exactly one home per artifact type:

```
docs/
  input/         documents supplied for a new product, unchanged (K119)
  engineering/   source register, project overview, discovery report, inventory, standards adoption record, implementation plan, conventions
  architecture/  blueprint, diagrams/, decisions/ (ADRs)
  design/        domain-model, data-model, api-contract (or an OpenAPI file), interface-spec, mockups/ (K083)
  security/      audit, owasp-mapping, controls, remediation-plan, wstg/ (matrix + numbered reports)
  compliance/    standards and compliance report (K085)
  qa/            strategy, traceability, test cases, permission matrix, journeys, release-readiness
  reviews/       review-validation, dead-code investigation, ux-audit
  registers/     findings, tasks, compliance, risks, dependencies, tech-debt, decisions-log, legal-obligations
```

Artifacts that the sources placed in more than one location have a single home: the security test plan in `docs/security/security-test-plan.md`, the implementation plan in `docs/engineering/implementation-plan.md`, the remediation plan in `docs/security/remediation-plan.md`, individual ADRs in `docs/architecture/decisions/`, and the decisions index in `docs/registers/decisions-log.md`. Other locations link to these homes instead of holding copies.

- **Concepts:** C280
- **Sources:** D05§12; D06§4; D10§12; D11§11; decision-log D-08
- **Origin:** decision
- **Status:** approved
- **Verification:** Output paths of each playbook run compared with this layout or the project's recorded owners (K017).
- **Enforceability:** E-DET
- **Checks:** —

### DOC-ENG-002 · SHOULD

Keep engineering standards, templates, reports, policies and automation tooling separate from application runtime code where practical.

- **Concepts:** C280
- **Sources:** D05§12
- **Origin:** source
- **Status:** approved
- **Verification:** Repository structure review.
- **Enforceability:** E-JUDG
- **Checks:** —

### DOC-ENG-003 · MUST

Keep the engineering registers that apply to the project, each in its owner artifact (K017):

- requirements and the requirements traceability matrix;
- feature inventory;
- defects (bug tracker);
- security findings;
- performance findings;
- technical debt;
- architecture decisions;
- dependencies (dependency inventory);
- implementation tasks;
- tests and test coverage reports;
- releases (release history) and deployment records;
- exceptions (waivers, K015).

- **Concepts:** C290
- **Sources:** D05§11; D10§11
- **Origin:** source
- **Status:** approved
- **Verification:** Register inventory against this list; registers marked NOT_APPLICABLE carry a justification.
- **Enforceability:** E-STRUCT
- **Checks:** —

### DOC-ENG-004 · MUST

Every tracked item in a register has: a unique identifier, description, category, evidence, priority, severity where applicable, estimated complexity, dependencies, owner or responsible agent, status, acceptance criteria and verification evidence. Item types that have a schema use it: findings K090, tasks K091, test cases K092, requirements K093, waivers K089.

- **Concepts:** C057
- **Sources:** D05§11
- **Origin:** source
- **Status:** approved
- **Verification:** Schema validation where a schema exists; register review otherwise.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-SCHEMA-VALID

### DOC-ENG-005 · MUST

Provide standard templates for issues, pull requests, architecture decisions, security reports, performance reports, code reviews, test plans and release notes. Reuse templates the project already has. Each template carries the content that its home rule requires:

| Template | Required content defined by |
|---|---|
| Issue | Task schema (K091) |
| Pull request | CQ-REVIEW-001 |
| Architecture decision | K023, K098 |
| Security report | SEC-BASE-006; report templates K099 |
| Performance report | K046 |
| Code review | CQ-REVIEW-003, CQ-REVIEW-006 |
| Test plan | K045; playbook K076 |
| Release notes | REL-DEPLOY-002 |

- **Concepts:** C291
- **Sources:** D05§11
- **Origin:** source
- **Status:** approved
- **Verification:** Template inventory against this list.
- **Enforceability:** E-STRUCT
- **Checks:** —

### DOC-ENG-006 · MUST

Every engineering standard a project adopts or writes for itself defines: its objective, scope, mandatory requirements, recommended practices, prohibited practices, verification method, automation opportunities, and its exceptions and approval process (K015).

- **Concepts:** C059
- **Sources:** D05§4
- **Origin:** source
- **Status:** approved
- **Verification:** Review of the project's standards adoption record and any project-specific standards.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** KB documents themselves follow K001, which expresses the same content as graded rules (MUST, SHOULD, MAY) with verification fields.

### DOC-ENG-007 · MUST

When the harness creates a register under the default layout (DOC-ENG-001), it stores one JSON file per record, named after the record's ID (for example `docs/registers/findings/FND-001.json`), and each file validates against the record's schema (K087, K089–K095). A register that a project already owns keeps its own format (GOV-SSOT-002). In that case the harness also writes each record it creates or changes as a JSON sidecar in the same default layout, with `owner_ref` naming the owner-register entry it mirrors (`path#entry-id`). The owner entry stays authoritative; the sidecar is derived from it and exists so the harness-output checks can read the work.

- **Concepts:** —
- **Sources:** w6-pilot-report.md F1
- **Origin:** new
- **Status:** approved
- **Verification:** Schema validation of every file in the register folders.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID
- **Note:** Codifies the format both pilot sessions chose independently. Approved by Karina Vargas Rios on 2026-11-17 (D-39, W6 follow-ups pack). Amended by Karina Vargas Rios on 2026-11-17 (D-47, pilot 2 follow-up A2): JSON sidecars with `owner_ref` when the project owns the register. Amended by Karina Vargas Rios on 2026-11-18 (D-51): dependency records (K087) added to the schema list.

### DOC-ENG-008 · MUST

Keep setup documentation, reachable from the repository's README, from which a developer new to the project can get it running. It covers, where they exist:

- the required tools and their versions, and how to install the dependencies;
- each configuration variable: its name, its purpose, and an example value that is not a real secret;
- how to create the local database, apply its migrations and load test data;
- the commands that run, test, check and debug the project;
- where the architecture, the conventions and the way to contribute are described.

A change that alters a setup step updates this documentation in the same change (GOV-SSOT-003).

- **Concepts:** —
- **Sources:** GOV-SSOT-003; CICD-PIPE-001; CICD-PIPE-009; decision-log D-112
- **Origin:** new
- **Status:** approved
- **Verification:** Follow the steps in a clean environment and record the result. Where that is not possible, compare each command, version and variable with the repository and mark the setup NOT_VERIFIED.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by the KB maintainer on 2026-12-24 (D-112).
