---
id: K076
title: Requirements to QA and Test Plan
layer: playbook
domains: [QA, REQ]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K070, K020, K045, K016, K032, K034, K092, K093, K094]
related: [K077, K072, K046, K055, K049]
sources: [D07, decision-log D-NEXT]
supersedes: []
---

# Requirements to QA and Test Plan

## Purpose

Turn the requirements documentation into a complete, traceable, risk-based QA and test plan. Every requirement becomes verifiable through test cases, user journeys, security checks, permission tests and measurable acceptance criteria.

## When to use

When requirements exist and the team needs a test plan or release gates. In greenfield mode, run it once the requirements have been approved.

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `requirements_paths` | yes | Requirements documents (.md, .txt, .pdf, .docx, …) |
| `repo_path` | no | Project root, for brownfield modes |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K020, K045, K016, K032, K034.

## Conditional context

| Condition | Documents or sections |
|---|---|
| A requirement sets a load target (K046) (D-NEXT) | K046, K049, K055 |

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
| GOV-TRC-001 | requirement has test or blocker |
| GOV-TRC-004 | preserve original IDs |
| GOV-EVID-003 | code is not proof |
| GOV-EVID-006 | no pass without execution |
| GOV-EVID-004 | docs are not implementation |
| QA-CASE-001 | test-case fields |
| QA-CASE-002 | functional coverage |
| QA-PERM-001 | role-permission matrix |
| QA-JRN-001 | user journeys |
| QA-SEC-001 | security tests |
| QA-DATA-001 | data integrity |
| QA-API-001 | API and integration |
| QA-NFR-001 | no invented targets |
| QA-AUTO-001 | automation strategy |
| QA-DEF-001 | defect register |
| QA-REL-001 | release gates |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Changing the database schema or running migrations
- Claiming a test passed without execution evidence (GOV-EVID-006)

## Procedure

1. **Discover and analyse the source.** Read every relevant requirements document. Identify the primary source of truth. Inspect the project (K070) for its architecture, schema, APIs, integrations, authentication and authorization, and existing tests. Extract every requirement, business rule, constraint, dependency, assumption and acceptance criterion. Flag requirements that are duplicated, conflicting, incomplete, ambiguous or undocumented.
2. **Traceability matrix.** Create a requirement record (K093) for each requirement and link it to test cases (K094), following GOV-TRC-001.
3. **Design** functional test cases, user journeys, the permission matrix, security tests, data-integrity tests, API and integration tests, and non-functional tests, following the QA rules listed above.
4. **Automation strategy.** Apply QA-AUTO-001.
5. **Defect and gap register.** Apply QA-DEF-001.
6. **Release readiness.** Define measurable gates (QA-REL-001).
7. **Prioritize risks** by business impact and exploitability. Adapt the deliverables to existing conventions, but do not omit any relevant testing area.

**Final quality review (D07 §15):**
- every source requirement is accounted for;
- every requirement maps to a test or a blocker;
- all roles have been evaluated;
- every permission has positive and negative tests;
- security scenarios match the actual architecture;
- critical journeys have end-to-end coverage;
- acceptance criteria are measurable;
- no assumptions are presented as facts;
- the deliverables are consistent with one another;
- developers and QA can act on the result.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| QA strategy and navigation | Markdown | `docs/qa/README.md` |
| Requirements traceability | K093 + K094 | `docs/qa/requirements-traceability.md` |
| Functional test cases | K092 | `docs/qa/functional-test-cases.md` |
| User journeys | K092 | `docs/qa/user-journeys.md` |
| Role-permission matrix | K092 with role | `docs/qa/role-permission-matrix.md` |
| Security test plan | K092 security | `docs/security/security-test-plan.md` (single home, D-08) |
| Database / data-integrity tests | K092 | `docs/qa/database-data-integrity-tests.md` |
| API and integration tests | K092 | `docs/qa/api-integration-tests.md` |
| Non-functional test plan | K092 | `docs/qa/non-functional-test-plan.md` |
| Automation strategy | Markdown | `docs/qa/automation-strategy.md` |
| Defect and gap register | Register | `docs/registers/defects-and-gaps.md` |
| Release readiness checklist | Markdown | `docs/qa/release-readiness-checklist.md` |

## Completion criteria

- [ ] Final quality review passes all 10 items
- [ ] Unique, traceable IDs for every test case
- [ ] Links kept between requirements, tests, defects and release gates

## Final report

Include:
- requirements analysed and the total identified;
- total test cases;
- coverage by functional area and by role;
- security coverage;
- automation opportunities;
- critical risks and gaps;
- missing information;
- recommended priorities;
- files created;
- items that could not be verified.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-requirements-to-qa-plan",
  "name": "Requirements to QA and Test Plan",
  "purpose": "Turn the requirements documentation into a complete, traceable, risk-based QA and test plan. Every requirement becomes verifiable through test cases, user journeys, security checks, permission tests and measurable acceptance criteria.",
  "when_to_use": "When requirements exist and the team needs a test plan or release gates. In greenfield mode, run it once the requirements have been approved.",
  "modes": [
    "greenfield",
    "brownfield-feature",
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K020",
    "K045",
    "K016",
    "K032",
    "K034"
  ],
  "inspection_procedure": [
    "Requirements documents",
    "Project structure (K070)"
  ],
  "required_evidence": [
    "source_ref per requirement"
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
    "GOV-TRC-001",
    "GOV-TRC-004",
    "GOV-EVID-003",
    "GOV-EVID-006",
    "GOV-EVID-004",
    "QA-CASE-001",
    "QA-CASE-002",
    "QA-PERM-001",
    "QA-JRN-001",
    "QA-SEC-001",
    "QA-DATA-001",
    "QA-API-001",
    "QA-NFR-001",
    "QA-AUTO-001",
    "QA-DEF-001",
    "QA-REL-001"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Changing the database schema or running migrations",
    "Claiming a test passed without execution evidence (GOV-EVID-006)"
  ],
  "execution_steps": [
    "Source analysis",
    "RTM",
    "Test design",
    "Automation",
    "Gap register",
    "Release gates"
  ],
  "validation_requirements": [
    "Final quality review passes all 10 items",
    "Unique, traceable IDs for every test case",
    "Links kept between requirements, tests, defects and release gates"
  ],
  "expected_report_format": "D07 FINAL REPORT",
  "acceptance_criteria": [
    "Final quality review passes"
  ],
  "inputs": [
    {
      "name": "requirements_paths",
      "description": "Requirements documents (.md, .txt, .pdf, .docx, …)",
      "required": true
    },
    {
      "name": "repo_path",
      "description": "Project root, for brownfield modes",
      "required": false
    }
  ],
  "outputs": [
    "requirement.schema.json",
    "test-case.schema.json",
    "trace-link.schema.json"
  ],
  "depends_on": [
    "K070",
    "K020",
    "K045",
    "K016",
    "K032",
    "K034",
    "K092",
    "K093",
    "K094"
  ]
}
```
