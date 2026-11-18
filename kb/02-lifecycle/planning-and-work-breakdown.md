---
id: K022
title: Planning and Work Breakdown
layer: lifecycle
domains: [PLAN, AI-ORCH]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K013, K014, K016]
related: [K053, K077, K091, K020, K017]
sources: [C054, C264, C265, C270, C273, C274, C275, C276, C278, C279, D02, D04 §6, D04 §7, D05 §14, D10 §15, decision-log D-18]
supersedes: []
---

# Planning and Work Breakdown

## Purpose

This lifecycle standard defines how work is planned: understanding the project, workstreams, priorities and the critical path, task breakdown, dependency and risk registers, milestones and tracking. Its main source is D02 (Project Planning), with task-detail rules from D04 §7 and roadmap rules from D05 §14 and D10 §15. The playbook that applies it is K077.

**Split of C264 (delegation) with K053.** This document owns the *planning* half: classifying each task as parallel, sequential, shared or blocked, and recording which shared files, schemas, APIs and components it touches (PLAN-005). K053 owns the *execution* half: the assignment record handed to an agent, file ownership while work runs, escalation and handoff (AI-ORCH-*).

Rules that already govern planning and are not repeated here:

| Rule | Topic |
|---|---|
| GOV-PRIN-001, GOV-PRIN-002 | Inspect first; never invent requirements or details |
| GOV-EVID-002 | Label facts, assumptions, recommendations and unknowns |
| GOV-EVID-003 | Existing code is not a completed requirement |
| GOV-PRIN-015 | Ask only what inspection cannot answer; keep working around gaps |
| GOV-VOC-002, GOV-VOC-003 | Priority P0–P3 on tasks; assigned by judgement |
| GOV-VOC-004 | Complexity and effort separate; effort never in time units |
| GOV-VOC-005 | Work-status lifecycle |
| GOV-TRC-003, GOV-TRC-004 | Task traceability; preserve original IDs |
| GOV-DOD-006 | When a milestone is done |
| GOV-SSOT-002 | Reuse the project's existing owner documents |

## Default sequencing (D-18)

Roadmaps follow the critical path. When several items are equally ready, the tie-break order is: **security P0 → test baseline → CI gates → everything else** (D05 principle 9, "test before refactoring").

**INFO — example phase list (D10 §15), not a mandated order:** discovery and baseline; critical security and operational risks; repository and engineering standards; code-quality automation; automated testing; CI/CD and release engineering; architecture improvements; database and performance optimization; UX/UI and design system; AI engineering skills; monitoring and operational excellence; continuous improvement.

## Rules

### PLAN-001 · MUST

Start planning by recording answers, with evidence or an "unknown" label, to these project-understanding questions: the project's purpose; the problem it solves; who its users are; which functionality it requires; what already exists; what is missing; what needs improvement; and which decisions or information are still outstanding.

- **Concepts:** C270
- **Sources:** D02§1
- **Origin:** source
- **Status:** approved
- **Verification:** Planning report section A–B review.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PLAN-002 · MUST

Organize the work into workstreams or epics adapted to the actual project. Give each workstream an objective, its scope, its expected deliverables, the requirements it relates to, its dependencies, its risks and its completion criteria.

- **Concepts:** C273
- **Sources:** D02§3
- **Origin:** source
- **Status:** approved
- **Verification:** Implementation plan review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** D02's example workstream list is INFO and lives in K077.

### PLAN-003 · MUST

When prioritizing, weigh business impact, user value, security and operational risk, technical dependencies, implementation complexity, cost, urgency and the effect on other workstreams. Record why each major item received its priority. Identify the critical path and the tasks that unlock the most later work, and order the roadmap by it, using the D-18 tie-break.

- **Concepts:** C274
- **Sources:** D02§4; D04§6; D04§7; decision-log D-18
- **Origin:** decision
- **Status:** approved
- **Verification:** Every major task has `priority_rationale` (K091); roadmap shows the critical path.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PLAN-004 · MUST

Break every workstream into small, specific tasks that can each be verified on their own, recorded with the task schema (K091). A task is never vague (for example "Improve backend" or "Fix security"). It carries enough detail, including affected files, proposed solution, tests and acceptance criteria, that a developer or agent who did not do the planning can carry it out without rediscovering the project.

- **Concepts:** C054, C265
- **Sources:** D02§5; D04§7; D05§14
- **Origin:** source
- **Status:** approved
- **Verification:** task.schema.json validation; reviewer spot-check that a task is executable from its record alone.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-SCHEMA-VALID

### PLAN-005 · MUST

Classify every task as one of:

- **parallel:** independent of other open work;
- **sequential:** needs other tasks finished first;
- **shared:** needs coordination and integration with other tasks;
- **blocked:** waits on a decision, access or an external dependency, which is named.

Record for each task the shared files, database schemas, APIs and common components it is expected to change, so that the orchestrator can keep concurrent work apart (AI-ORCH-002).

- **Concepts:** C264
- **Sources:** D02§6; D10§15; D04§7
- **Origin:** source
- **Status:** approved
- **Verification:** Task board review: every task classified; shared tasks list their shared artifacts.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PLAN-006 · MUST

Keep a dependency and readiness register covering, where they apply: missing business information, technical decisions, credentials and access, external integrations and third-party services, infrastructure and development environments, test data, documentation, required approvals, external stakeholders and potential recurring costs. For each entry record why it is needed, which tasks it blocks, who must provide it, whether an alternative exists, and whether work can continue without it.

- **Concepts:** C275
- **Sources:** D02§7
- **Origin:** source
- **Status:** approved
- **Verification:** Register review against the field list.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PLAN-007 · MUST

Assess the project's risks of these kinds: technical, security, privacy, data integrity, third-party integrations, performance, scalability, long-term maintainability, cost, and project delivery. Record each significant risk in a risk register with its description, likelihood, impact, the workstreams it affects, a mitigation strategy and a contingency plan.

- **Concepts:** C276
- **Sources:** D02§8
- **Origin:** source
- **Status:** approved
- **Verification:** Register review against the field list.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PLAN-008 · MUST

Group the work into milestones derived from dependencies and priorities. Each milestone lists its objective, included workstreams, task IDs, dependencies, deliverables, acceptance criteria, verification requirements, estimated effort and Definition of Done (K014). Identify the minimum viable sequence that delivers useful functionality. Put no calendar dates on a roadmap unless team capacity and task complexity are known.

- **Concepts:** C277
- **Sources:** D02§9
- **Origin:** source
- **Status:** approved
- **Verification:** Milestone document review; dates appear only with a recorded capacity basis.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PLAN-009 · MUST

Define how progress, blockers, decisions and scope changes are documented, and document them that way throughout the work. Use the project's existing project-management tools and documentation where possible.

- **Concepts:** —
- **Sources:** D02§10
- **Origin:** source
- **Status:** approved
- **Verification:** Tracking location named in the plan; scope changes appear in it.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PLAN-010 · SHOULD

Cover these planning outputs, reusing existing project documents where they exist: project overview, requirements inventory, implementation plan, task board, dependencies and blockers, risk register, milestones, and decisions. They are a suggested set, not mandatory files.

- **Concepts:** C278
- **Sources:** D02§11
- **Origin:** source
- **Status:** approved
- **Verification:** Output list in the planning report.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Default locations are in K077's outputs table (D-08).

### PLAN-011 · MUST

Introduce a large improvement programme in phases, never by transforming the whole project at once and never by rewriting it. Plan infrastructure setup separately from application refactoring. For each phase define its objectives, tasks, dependencies, priority, complexity, risk, expected outcome, acceptance criteria, verification procedure and required deliverables. Look for work that phases can run in parallel without conflicting.

- **Concepts:** C279
- **Sources:** D10§15; D05§14; D06§13; D11§12; decision-log D-18
- **Origin:** source
- **Status:** approved
- **Verification:** Roadmap review against the field list.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The phase list in "Default sequencing" is INFO (D-18).
