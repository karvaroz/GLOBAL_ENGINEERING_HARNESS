---
id: K074
title: Dead Code and Wiring Audit
layer: playbook
domains: [CQ-DEAD]
scope: universal
modes: [brownfield-audit]
status: approved
version: 4.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K070, K031, K012, K013, K011, K090, K091, K099]
related: [K071, K075]
sources: [D01, D04 §3, decision-log D-11 D-13, decision-log D-91 D-98 D-99, decision-log D-NEXT]
supersedes: []
---

# Dead Code and Wiring Audit

## Purpose

Find dead code, unused functionality, disconnected components, incomplete implementations, missing interfaces and broken integrations, and understand **why** something is unused before deciding what to do with it. The aim is that everything retained has a justified purpose and every intended workflow is connected.

## When to use

When the user suspects dead or unwired code, or when another audit reports candidates with no callers.

**Modes:** brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `candidates` | no | Candidate list from tools or other audits (candidates only, D-13) |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K031, K012, K013, K011, K099.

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
| GOV-EVID-003 | compiling is not operational |
| GOV-EVID-009 | trace, don't keyword-match |
| GOV-AUTH-005 | named approval for deletion |
| GOV-TRC-002 | finding disposition |
| GOV-PRIN-003 | preserve functionality |
| GOV-PRIN-008 | connect before rebuilding |
| CQ-QUAL-007 | when copies count as duplicates |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Deleting anything (GOV-AUTH-005)
- Creating interfaces without an identified user or business need

## Procedure

### Scope

Inspect the whole repository:
- frontend pages, screens, components, hooks and routes;
- backend APIs, endpoints, services, controllers and functions;
- database tables, views, functions, procedures, triggers and permissions;
- RPCs and server-side operations;
- workers, queues, scheduled jobs and cron;
- external APIs, webhooks and integrations;
- authentication, authorization and security mechanisms;
- feature flags and configuration;
- utilities, helpers, libraries and shared modules;
- scripts, CLI tools and automation;
- tests, CI/CD and performance monitoring;
- documentation, runbooks and operational procedures.

Include dynamically invoked, generated and externally invoked code.

### A. Identify candidates

Look for components that:
- have no identifiable callers;
- have no readers or consumers;
- are defined but never executed;
- are implemented but have no UI;
- have a UI but no working backend;
- have a backend but no integration with the intended workflow;
- are partially implemented;
- are duplicated or superseded;
- are referenced only by obsolete code;
- have a feature flag but no functionality, or functionality without the intended flag;
- are documented but not implemented;
- are implemented but not documented.

### B. Trace in both directions

- **Forward, from each candidate:** direct and indirect callers, consumers, dynamic references, event-driven execution, database dependencies, scheduled execution, external integrations, expected outputs and side effects.
- **Reverse, from each major business workflow:** entry point, frontend, backend, database, integrations, expected results, and any missing or disconnected steps.

### C. Investigate the intended purpose

For each finding, answer the 10 questions from D01 §3C:
1. What was it designed to do?
2. Which requirement does it support?
3. Is that requirement still relevant?
4. Is the functionality available elsewhere?
5. Should an existing interface use it?
6. Is a new interface justified?
7. Is a background process or integration missing?
8. Is it intentionally manual or internal?
9. Was it started but never finished?
10. Is it obsolete or genuinely unnecessary?

Use repository evidence, commit history, documentation, migrations and tests.

### D. Classify

Assign a `disposition` and a `disposition_confidence` (K013, D01 §4). **Do not aim for 100% code utilization.** Components may legitimately exist for internal, administrative, security, external-integration or operational purposes.

**Candidate log (GOV-EVID-018, D-91).** The master table is this playbook's candidate log (K099 T11). T2 item 13 points to it, and no separate T11 table is written. Each `disposition` maps to one `candidate_outcome` (K013):

| `disposition` | `candidate_outcome` | Outcome reference in the row |
|---|---|---|
| CONNECTED | RULED_OUT | The verified connection: the caller, consumer or workflow step found in step B, with its location |
| MANUAL | RULED_OUT | The step C evidence that the use is intentionally manual or external: an existing runbook, operations configuration or scheduler entry, commit history, or a named owner's statement. The documentation written in step E is not evidence for this |
| MISSING_UI, MISSING_CALLER, MISSING_WORKER, INCOMPLETE, DUPLICATE, OBSOLETE, DEAD | FINDING | The finding ID (K090, `dead_code` extension) |
| UNCLEAR | FINDING | The finding ID; its K090 confidence is INCONCLUSIVE or UNVERIFIED, and it names the evidence that would settle it (GOV-EVID-018) |

For a dead-code candidate, the control that rules it out is the verified connection or the evidenced operational use. CONNECTED and MANUAL candidates are not raised as findings. The master table's `Confidence` column holds `disposition_confidence`; a finding's K090 confidence is recorded on the finding its row cites. A finding is CONFIRMED only when its `disposition_confidence` is HIGH. With MEDIUM or LOW, the finding's confidence is LIKELY, INCONCLUSIVE or UNVERIFIED, and the finding names what would raise the classification to HIGH (GOV-EVID-018, D-98). Every candidate in scope is investigated (completion criteria). A candidate that the user's `candidates` input or scope excludes gets a row whose `Classification` holds its `candidate_outcome` (OUT_OF_SCOPE or HANDED_OFF) instead of a `disposition`, and whose `Outcome reference` names the exclusion or the receiving playbook.

**Duplicates (CQ-QUAL-007).** Use DUPLICATE only for copies that should be merged under that rule. The finding names the places that have to change together, which is the cost of keeping them. Copies that should stay apart are classified by their own callers and use, and the row says why they stay apart.

### E. Backlog and hand-off

- Write tasks P0–P3 (K091). Every task created here fills `depends_on`, `acceptance_criteria`, `tests` and `risks` (D01 §5E). Removals use `type: REMOVAL` with a named `deletions` list; approval comes later, before implementation (GOV-AUTH-005).
- Prefer connecting existing functionality over rebuilding it.
- Document functionality that is intentionally kept for manual or external use.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Investigation report | K099 T2, with the master table as its candidate log (T11) | `docs/reviews/dead-code-investigation.md` |
| Findings | K090 with `dead_code` extension | `docs/registers/findings` |
| Backlog | K091 | `docs/registers/tasks` |

## Completion criteria

- [ ] Every candidate has an outcome; every candidate in scope has a disposition
- [ ] Every retained component has a justified purpose
- [ ] Every required workflow has a verified connection or a tracked task
- [ ] Missing interfaces and integrations are identified
- [ ] Manual operations are documented
- [ ] Unresolved items have an explanation and an owner

## Final report

**Executive summary:** components investigated, confirmed working, missing interfaces, missing integrations and callers, incomplete workflows, manual operations, duplicates and obsolete items, confirmed dead code, unresolved findings.

**Master table:**

| # | Component | Intended purpose | Current usage | Missing connection / root cause | Classification | Confidence | Outcome reference | Recommended action |
|---|---|---|---|---|---|---|---|---|

Then list:

- **missing functionality**: missing screens or interfaces, backend connections, integrations, background processes, incomplete workflows, missing automation, and missing monitoring or operational procedures, each with why it matters;
- **redundancy and removal opportunities**: duplicate implementations, unnecessary abstractions, obsolete functions, unused dependencies, dead files, and unnecessary database objects, each with its dependencies, compatibility risks and removal requirements.

**Closing summary** (D01 §8): what was found, why components were unused or disconnected, what functionality was missing, what was retained intentionally, what remains unresolved, and the verification evidence.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-dead-code-and-wiring-audit",
  "name": "Dead Code and Wiring Audit",
  "purpose": "Find dead code, unused functionality, disconnected components, incomplete implementations, missing interfaces and broken integrations, and understand **why** something is unused before deciding what to do with it. The aim is that everything retained has a justified purpose and every intended workflow is connected.",
  "when_to_use": "When the user suspects dead or unwired code, or when another audit reports candidates with no callers.",
  "modes": [
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K031",
    "K012",
    "K013",
    "K011",
    "K099"
  ],
  "inspection_procedure": [
    "Scope inventory",
    "Candidate identification",
    "Forward and reverse tracing",
    "Purpose questions"
  ],
  "required_evidence": [
    "caller/consumer trace per candidate"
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
    "GOV-EVID-003",
    "GOV-EVID-009",
    "GOV-AUTH-005",
    "GOV-TRC-002",
    "GOV-PRIN-003",
    "GOV-PRIN-008",
    "CQ-QUAL-007"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Deleting anything (GOV-AUTH-005)",
    "Creating interfaces without an identified user or business need"
  ],
  "execution_steps": [
    "Identify",
    "Trace",
    "Purpose",
    "Classify",
    "Backlog"
  ],
  "validation_requirements": [
    "Every candidate has an outcome; every candidate in scope has a disposition",
    "Every retained component has a justified purpose",
    "Every required workflow has a verified connection or a tracked task",
    "Missing interfaces and integrations are identified",
    "Manual operations are documented",
    "Unresolved items have an explanation and an owner"
  ],
  "expected_report_format": "report-templates.md T2, with the D01 master table as its candidate log (T11)",
  "acceptance_criteria": [
    "Every candidate has an outcome; every candidate in scope has a disposition"
  ],
  "inputs": [
    {
      "name": "repo_path",
      "description": "Project root",
      "required": true
    },
    {
      "name": "candidates",
      "description": "Candidate list from tools or other audits (candidates only, D-13)",
      "required": false
    }
  ],
  "outputs": [
    "finding.schema.json",
    "task.schema.json"
  ],
  "depends_on": [
    "K070",
    "K031",
    "K012",
    "K013",
    "K011",
    "K090",
    "K091",
    "K099"
  ]
}
```
