---
id: K079
title: UX/UI Audit and Improvement
layer: playbook
domains: [UX, FE]
scope: universal
modes: [brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K070, K043, K044, K042, K013, K090, K091, K110]
related: [K071]
sources: [D13, D10 §8]
supersedes: []
---

# UX/UI Audit and Improvement

## Purpose

Critically evaluate an existing application from its users' point of view, and propose specific improvements to usability, workflows, forms, navigation, consistency, accessibility, responsiveness and perceived performance. Core principle (D13): *technology should adapt to users; users should not have to adapt to technical complexity.*

## When to use

When interfaces work but are confusing, inconsistent or inefficient, or before a design-system effort.

**Modes:** brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `screens` | no | Subset of screens or workflows |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K043, K044, K042, K013, K110.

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
| GOV-PRIN-018 | preference is not defect |
| GOV-AUTH-008 | contract/permission changes need approval |
| GOV-PRIN-003 | preserve workflows |
| GOV-PRIN-004 | incremental batches |
| GOV-PRIN-005 | justified dependencies |
| GOV-PRIN-008 | reuse components |
| GOV-VOC-002 | severity vs priority |
| UX-UI-001 | judge effectiveness, not appearance |
| UX-UI-002 | assessment areas |
| UX-UI-003 | responsive design |
| UX-UI-004 | loading, empty, error and success states |
| UX-UI-005 | challenge the interaction model |
| UX-UI-006 | targeted improvements |
| UX-UI-007 | UX findings and priorities |
| UX-UI-008 | specific recommendations |
| UX-UI-009 | verifying UX changes |
| UX-DS-001 | design-system contents |
| UX-DS-002 | shared components |
| UX-A11Y-001 | WCAG 2.2 AA assessment |
| UX-A11Y-002 | accessibility check per UI change |
| UX-A11Y-003 | name the success criterion |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Redesigning the whole application when targeted changes would solve the problem

## Procedure

1. **Discovery** (K070 with the `ux` extension).
2. **Review every relevant screen, component and workflow** with these questions:
   - **Usability:** Is the purpose clear? Is the next step obvious? Are labels intuitive? Does it require memorization? Are there unnecessary steps? Is it usable without training?
   - **Forms:** Are the input types right? Would a dropdown, autocomplete, searchable selector or visual editor work better? Can multiple records be edited easily? Is validation clear and immediate? Are the defaults sensible? Do errors appear where they occur? Is correction easy?
   - **Navigation:** Is the structure logical? Are key actions findable? Are labels clear? Does the user know where they are? Can the flow be simplified?
   - **Visual:** Is the hierarchy clear? Are spacing, typography, colour and components consistent? Is it scannable? Are actions distinct? Is anything overcrowded? Are empty states useful?
   - **Interactions:** buttons, dropdowns, tables, search, filters, tabs, dialogs, notifications, uploads, inline editing, multi-step flows, confirmations. Is each interaction appropriate for its purpose? Is feedback immediate, and is perceived performance acceptable?
   - **Accessibility:** assess per UX-A11Y-001 (WCAG 2.2 AA, K110).
   - **Responsive:** assess per UX-UI-003.
   - **Efficiency:** duplicated information, unnecessary steps, excessive clicks, confusing transitions; opportunities for automation, defaults and guidance.
3. **Think beyond the current implementation** (UX-UI-005). Example patterns (**INFO**, not mandatory solutions, D13 §5):
   - structured editors instead of comma-separated input;
   - readable labels instead of technical IDs;
   - search or autocomplete instead of manual entry;
   - guided steps instead of long forms;
   - contextual validation;
   - better data presentation than confusing tables;
   - descriptive buttons;
   - onboarding on empty screens;
   - better patterns than unnecessary confirmations;
   - reusable components instead of duplicated ones.
4. **Component review:** buttons, inputs, selectors, search and filters, tables and grids, cards and dashboards, modals, navigation, notifications, uploads, date/time pickers, multi-record editors, and empty and loading states. Identify duplicated components and inconsistent behaviours. Shared components and existing libraries: UX-DS-002.
5. **Findings** per UX-UI-007, each with a K091 task that carries the priority and complexity. Base `priority_rationale` on user impact, frequency, severity and implementation effort (D13 §8).
6. **Proposals** for important findings: current experience, problem, proposed experience, why it is better, interaction behaviour, a wireframe or text mock-up, technical implications, acceptance criteria and regression risks.
7. **Backlog** (K091), then request approval. Every task's acceptance criteria include: existing functionality and workflows preserved; backward compatibility where applicable; automated tests added or updated; responsive and accessibility behaviour checked; no unnecessary architectural changes. Implementation and verification happen in later stages.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| UX audit report | K099 T2 | `docs/reviews/ux-audit.md` |
| UX findings | K090 `ux` extension | `docs/registers/findings` |
| UX backlog | K091 | `docs/registers/tasks` |

## Completion criteria

- [ ] Every finding states what is wrong, where, why it matters, and what replaces it
- [ ] No generic recommendations such as 'improve the design'
- [ ] Verified problems are separated from opportunities

## Final report

Present the findings and recommendations before any code change. Cover each workflow reviewed, the findings by priority, and the proposals.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-ux-audit",
  "name": "UX/UI Audit and Improvement",
  "purpose": "Critically evaluate an existing application from its users' point of view, and propose specific improvements to usability, workflows, forms, navigation, consistency, accessibility, responsiveness and perceived performance. Core principle (D13): *technology should adapt to users; users should not have to adapt to technical complexity.*",
  "when_to_use": "When interfaces work but are confusing, inconsistent or inefficient, or before a design-system effort.",
  "modes": [
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K043",
    "K044",
    "K042",
    "K013",
    "K110"
  ],
  "inspection_procedure": [
    "Screens",
    "Components",
    "Workflows",
    "Responsive sizes",
    "Accessibility"
  ],
  "required_evidence": [
    "code reference, screenshot or reproducible observation"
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
    "GOV-PRIN-018",
    "GOV-AUTH-008",
    "GOV-PRIN-003",
    "GOV-PRIN-004",
    "GOV-PRIN-005",
    "GOV-PRIN-008",
    "GOV-VOC-002",
    "UX-UI-001",
    "UX-UI-002",
    "UX-UI-003",
    "UX-UI-004",
    "UX-UI-005",
    "UX-UI-006",
    "UX-UI-007",
    "UX-UI-008",
    "UX-UI-009",
    "UX-DS-001",
    "UX-DS-002",
    "UX-A11Y-001",
    "UX-A11Y-002",
    "UX-A11Y-003"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Redesigning the whole application when targeted changes would solve the problem"
  ],
  "execution_steps": [
    "Discovery",
    "Per-screen review",
    "Think beyond",
    "Components",
    "Findings",
    "Proposals",
    "Backlog"
  ],
  "validation_requirements": [
    "Every finding states what is wrong, where, why it matters, and what replaces it",
    "No generic recommendations such as 'improve the design'",
    "Verified problems are separated from opportunities"
  ],
  "expected_report_format": "report-templates.md T2",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "repo_path",
      "description": "Project root",
      "required": true
    },
    {
      "name": "screens",
      "description": "Subset of screens or workflows",
      "required": false
    }
  ],
  "outputs": [
    "finding.schema.json",
    "task.schema.json"
  ],
  "depends_on": [
    "K070",
    "K043",
    "K044",
    "K042",
    "K013",
    "K090",
    "K091",
    "K110"
  ]
}
```
