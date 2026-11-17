---
id: K077
title: Project Planning and Execution Strategy
layer: playbook
domains: [PLAN, AI-ORCH]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: draft
version: 0.1.0
owner: unassigned
last_reviewed: 2026-11-12
depends_on: [K070, K020, K022, K053, K013, K016, K091, K093]
related: [K076, K080]
sources: [D02]
supersedes: []
---

# Project Planning and Execution Strategy

## Purpose

Understand what the project must accomplish, identify everything required, and produce a realistic, prioritized and executable plan. The plan states what to do, why, how, who does it, what is needed, and how completion is verified.

## When to use

At project start, at a major scope change, or before delegating work to several agents.

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `project_paths` | yes | Documentation, requirements and repository |
| `team_capacity` | no | Needed before any dates are given |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K020, K022, K053, K013, K016.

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
| GOV-PRIN-003 | preserve functionality |
| GOV-PRIN-005 | justified dependencies |
| GOV-PRIN-006 | prefer free tools |
| GOV-PRIN-008 | reuse existing |
| GOV-PRIN-015 | ask only what's needed |
| GOV-VOC-003 | priority by judgment |
| GOV-VOC-004 | effort without time |
| GOV-TRC-003 | task traceability |
| GOV-TRC-004 | preserve IDs |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

1. **Understand the project.** Run K070 with the `planning` extension, then answer these questions:
   1. What is the project trying to accomplish?
   2. What problem does it solve?
   3. Who are its users?
   4. What functionality is required?
   5. What already exists?
   6. What is missing?
   7. What needs improvement?
   8. What decisions or information are still needed?
2. **Analyse the requirements** (K093). Flag requirements that are missing, ambiguous, duplicated, conflicting, under-detailed, dependent on external decisions, or infeasible. Existing code is not a completed requirement (GOV-EVID-003). Keep business requirements separate from technical implementation decisions.
3. **Workstreams and epics.** Examples include core logic, frontend/UX, backend/APIs, data, authentication and authorization, security and privacy, integrations, automation/AI, performance, testing, observability and documentation (**INFO**: adapt them to the project). For each, record objective, scope, deliverables, related requirements, dependencies, risks and completion criteria.
4. **Priorities.** Weigh business impact, user value, risk, dependencies, complexity, cost, urgency and cross-stream impact. Assign P0–P3 (K013) with a rationale. Identify the critical path and the tasks that unblock the most work.
5. **Task breakdown** (K091). Avoid vague tasks such as "Improve backend".
6. **Delegation.** Classify each task as parallel, sequential, shared or blocked. For each delegation, record: role or agent, task IDs, responsibilities, scope boundaries, required context, deliverables, dependencies, files or modules touched, acceptance criteria, and reporting. Never let two delegations modify the same shared files, schemas, APIs or components at the same time. If subagents are available, prepare bounded assignments; otherwise, produce instructions suitable for separate development sessions.
7. **Dependency and readiness register.** For each need (information, decision, credential or access, integration, infrastructure, environment, test data, approval, stakeholder, cost), record why it is needed, what it blocks, who provides it, any alternative, and whether work can continue without it.
8. **Risk register.** Evaluate technical, security and privacy, data-integrity, integration, performance, scalability, maintenance, cost and delivery risks. For each, record description, likelihood, impact, affected streams, mitigation and contingency.
9. **Milestones.** Record objective, streams, task IDs, dependencies, deliverables, acceptance criteria, verification, effort and Definition of Done. Give no dates without capacity data. Identify the minimum viable sequence. Order by critical path, with the D-18 tie-break: security P0 → test baseline → CI gates → everything else.
10. **Tracking.** Use existing project-management tools and documentation where possible. Use the work_status lifecycle (K013). Record progress, blockers, decisions and scope changes.

The outputs below are **suggested**, not mandatory. Reuse existing documentation and avoid duplication (GOV-SSOT-002).

## Outputs

| Output | Format / schema | Default location (D-08) |
|---|---|---|
| Project overview | Markdown | `docs/engineering/project-overview.md` |
| Requirements inventory | K093 | `docs/qa/requirements-traceability.md` |
| Implementation plan | Markdown | `docs/engineering/implementation-plan.md` |
| Task board | K091 | `docs/registers/tasks` |
| Dependencies and blockers | Register | `docs/registers/dependencies.md` |
| Risk register | Register | `docs/registers/risks.md` |
| Milestones | Markdown | `docs/engineering/milestones.md` |
| Decisions | Index + ADRs | `docs/registers/decisions-log.md` |

## Completion criteria

- [ ] Every task is specific, verifiable and traceable
- [ ] Critical path identified
- [ ] Delegations have no conflicting file scopes
- [ ] Every blocker has an owner and an alternative or wait condition

## Final report

Report sections A–K (D02 §12):

| Section | Content |
|---|---|
| A | Project understanding |
| B | Current state |
| C | Requirements analysis |
| D | Workstreams and priorities |
| E | Task breakdown |
| F | Delegation strategy |
| G | Dependencies and blockers |
| H | Risks |
| I | Execution roadmap |
| J | The first 5–10 tasks, in order |
| K | Questions and decisions required |

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-project-planning",
  "name": "Project Planning and Execution Strategy",
  "purpose": "Understand what the project must accomplish, identify everything required, and produce a realistic, prioritized and executable plan. The plan states what to do, why, how, who does it, what is needed, and how completion is verified.",
  "when_to_use": "At project start, at a major scope change, or before delegating work to several agents.",
  "modes": [
    "greenfield",
    "brownfield-feature",
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K020",
    "K022",
    "K053",
    "K013",
    "K016"
  ],
  "inspection_procedure": [
    "Docs",
    "Requirements",
    "Code",
    "Open issues"
  ],
  "required_evidence": [
    "source reference per requirement and fact"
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
    "GOV-PRIN-003",
    "GOV-PRIN-005",
    "GOV-PRIN-006",
    "GOV-PRIN-008",
    "GOV-PRIN-015",
    "GOV-VOC-003",
    "GOV-VOC-004",
    "GOV-TRC-003",
    "GOV-TRC-004"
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
    "Understand",
    "Requirements",
    "Workstreams",
    "Priorities",
    "Tasks",
    "Delegation",
    "Readiness",
    "Risks",
    "Milestones",
    "Tracking"
  ],
  "validation_requirements": [
    "Every task is specific, verifiable and traceable",
    "Critical path identified",
    "Delegations have no conflicting file scopes",
    "Every blocker has an owner and an alternative or wait condition"
  ],
  "expected_report_format": "D02 §12 A-K",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "project_paths",
      "description": "Documentation, requirements and repository",
      "required": true
    },
    {
      "name": "team_capacity",
      "description": "Needed before any dates are given",
      "required": false
    }
  ],
  "outputs": [
    "task.schema.json",
    "requirement.schema.json"
  ],
  "depends_on": [
    "K070",
    "K020",
    "K022",
    "K053",
    "K013",
    "K016",
    "K091",
    "K093"
  ]
}
```
