---
id: K077
title: Project Planning and Execution Strategy
layer: playbook
domains: [PLAN, AI-ORCH]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K070, K020, K022, K053, K013, K016, K091, K093]
related: [K076, K080, K083, K084]
sources: [D02, decision-log D-109, decision-log D-NEXT]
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
| PLAN-001 | project-understanding questions |
| PLAN-002 | workstreams |
| PLAN-003 | prioritization and critical path |
| PLAN-004 | task breakdown |
| PLAN-005 | task classification |
| PLAN-006 | dependency register |
| PLAN-007 | risk register |
| PLAN-008 | milestones, no invented dates |
| PLAN-009 | tracking |
| PLAN-010 | planning outputs |
| PLAN-011 | phased programmes |
| REQ-ENG-001 | read all requirement sources |
| REQ-ENG-002 | requirement record |
| REQ-ENG-003 | requirement defects |
| REQ-ENG-004 | business vs technical |
| AI-ORCH-001 | assignment record |
| AI-ORCH-002 | no concurrent edits |
| AI-ORCH-007 | subagents or briefs |
| GOV-VOC-005 | work status lifecycle |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

1. **Understand the project.** Run K070 with the `planning` extension, then answer the project-understanding questions (PLAN-001).
2. **Analyse the requirements** (K093). Read, record and check them per REQ-ENG-001…004. Existing code is not a completed requirement (GOV-EVID-003). Where K083 ran, use the requirements approved with its design set instead of writing them again.
3. **Workstreams and epics** (PLAN-002). Typical streams include core logic, frontend/UX, backend/APIs, data, authentication and authorization, security and privacy, integrations, automation/AI, performance, testing, observability and documentation (**INFO**: adapt them to the project).
4. **Priorities** (PLAN-003, GOV-VOC-003). Assign P0–P3 (K013) with a rationale; identify the critical path and apply the D-18 tie-break.
5. **Task breakdown** (PLAN-004, K091). Group tasks into **feature slices** (D-64): one feature through its data, API, interface, security and tests. Plan a slice to be verified (K082) before the next one starts (GOV-PRIN-004, GOV-TRC-006). Where Gate 1 applies (GOV-AUTH-012), plan from the approved design record (K083) and cite its approval in each task's `design_approval_id`. A task that changes an interface sets `interface_change` and, when it is SUBSTANTIAL, cites the design approval that UX-UI-010 asks for.
6. **Delegation.** Classify each task (PLAN-005). Hand each delegation over as an assignment record (AI-ORCH-001), with no overlapping file scopes (AI-ORCH-002), as subagent assignments or self-contained briefs (AI-ORCH-007).
7. **Dependency and readiness register** (PLAN-006).
8. **Risk register** (PLAN-007).
9. **Milestones** (PLAN-008), each with a Definition of Done (K014). Large programmes are phased (PLAN-011).
10. **Tracking** (PLAN-009), using the work_status lifecycle (GOV-VOC-005).

The outputs below are the suggested set from PLAN-010. Reuse existing documentation and avoid duplication (GOV-SSOT-002).

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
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
    "GOV-TRC-004",
    "PLAN-001",
    "PLAN-002",
    "PLAN-003",
    "PLAN-004",
    "PLAN-005",
    "PLAN-006",
    "PLAN-007",
    "PLAN-008",
    "PLAN-009",
    "PLAN-010",
    "PLAN-011",
    "REQ-ENG-001",
    "REQ-ENG-002",
    "REQ-ENG-003",
    "REQ-ENG-004",
    "AI-ORCH-001",
    "AI-ORCH-002",
    "AI-ORCH-007",
    "GOV-VOC-005"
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
