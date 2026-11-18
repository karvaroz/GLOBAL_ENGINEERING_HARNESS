---
id: K081
title: Playbook Skeleton
layer: playbook
domains: [GOV, AI-SKILL]
scope: template
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K001, K010, K011, K012, K013]
related: [K096]
sources: [document-catalog.md Q5 (shared structure of all 13 sources), decision-log D-07]
supersedes: []
---

# Playbook Skeleton

Every playbook in `05-playbooks/` uses this structure. It replaces the ROLE → discovery → checklists → schema → deliverables → rules pattern that all 13 source prompts repeat (`discovery/document-catalog.md` Q5). The front matter supplies the skill's `id`, `name` (from `title`) and `depends_on` (KB document IDs).

| Section | Content | Maps to K096 field |
|---|---|---|
| Purpose | What the playbook achieves | purpose |
| When to use + Modes | Trigger conditions and supported modes (D-12) | when_to_use, modes |
| Parameters | Inputs the harness must supply | inputs |
| Required context | KB IDs to load (plus their `depends_on` closure) | required_context |
| Governing rules | Table of rule IDs, each with a topic label of five words or fewer. **Never** the rule text. | applicable_standards |
| Allowed / Prohibited actions | Usually by reference to the GOV-AUTH tiers | allowed_actions, prohibited_actions |
| Procedure | The playbook's own procedure: only content that is not already a rule elsewhere, including the evidence each step requires | inspection_procedure, execution_steps, required_evidence |
| Outputs | Artifacts, their schemas and default locations | outputs, expected_report_format |
| Completion criteria | Checkable conditions | validation_requirements, acceptance_criteria |
| Final report | Report template (K099) and the playbook-specific summary items | expected_report_format |
| Skill definition | A fenced JSON block tagged `json skill` that validates against `skill.schema.json` | (all) |

## Rules for playbook authors

- Cite rules by ID. `CHK-KB-NO-RESTATE` fails a playbook that copies rule text. Rule rows go only in the Governing rules table, which lists exactly the skill's `applicable_standards`; `CHK-KB-PLAYBOOK-TABLES` enforces both (D-44).
- A playbook never authorizes implementation (GOV-AUTH-004). Its job ends with tasks and a request for approval.
- Source content marked as an example stays labelled **INFO** (consolidation rule 5).
