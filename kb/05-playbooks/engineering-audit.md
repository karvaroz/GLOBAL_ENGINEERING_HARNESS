---
id: K071
title: Engineering Audit
layer: playbook
domains: [GOV, SEC, CQ, QA, PERF]
scope: universal
modes: [brownfield-audit]
status: approved
version: 2.0.1
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K070, K012, K013, K030, K031, K032, K033, K034, K035, K036, K037, K038, K041, K045, K046, K048, K049, K062, K090, K091, K095, K099, K022, K110]
related: [K072, K073, K074]
sources: [D03, D12, duplicate-analysis DUP-02, decision-log D-104, decision-log D-NEXT]
supersedes: []
---

# Engineering Audit

## Purpose

Run an independent, read-only engineering assessment of an existing project. It covers architecture and code quality, security, data integrity, functionality, performance, testing and DevOps, and ends in a prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).

## When to use

When the user asks for a general audit or health check of an existing project. For deep security work, follow up with K072 or K073. For dead code, follow up with K074.

**Modes:** brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `focus_areas` | no | Subset of areas A–G |
| `exclusions` | no | Areas not to investigate (GOV-PRIN-014) |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K012, K013, K030, K031, K032, K033, K034, K035, K036, K037, K038, K041, K045, K046, K048, K049, K062, K099, K090, K091, K095, K022, K110.

## Conditional context

| Condition | Documents or sections |
|---|---|
| The project has a backend service, background jobs or calls to external services | K055 |
| The project exposes or consumes APIs | K040 |
| The project holds personal or other sensitive data | K050 |
| The project runs in production, or a release is planned | K026, K027, K047 |
| The project has an LLM or agent feature | K054 Part B |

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
| GOV-EVID-008 | N/A is not FAIL |
| GOV-EVID-010 | no-findings is not secure |
| GOV-PRIN-018 | no exaggerated severity |
| GOV-PRIN-003 | preserve functionality |
| GOV-PRIN-005 | justified dependencies |
| GOV-PRIN-016 | no stylistic rewrites |
| GOV-PRIN-019 | preserve historical findings |
| GOV-PRIN-021 | disclose costs |
| GOV-EVID-007 | no invented metrics |
| SEC-BASE-002 | configuration |
| SEC-BASE-014 | API security |
| SEC-AUTHZ-006 | database access |
| SEC-SECRETS-001 | no committed secrets |
| SEC-ENV-002 | configuration risks |
| QA-STRAT-003 | critical workflows covered |
| GOV-TRC-002 | finding disposition |
| SEC-BASE-006 | security finding references |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Installing or configuring tools during the audit (GOV-AUTH-002)

## Procedure

1. Run **K070** with the `audit` extension. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001).
2. Assess each area, recording controls with K095 and problems with K090. For security findings, take the WSTG v4.2 IDs from the rule-to-standard mapping in K110 for the rule the finding violates (SEC-BASE-006), and the ASVS 5.0.0 requirements from K110's requirement-level mapping, cited in `security.asvs_5_0` in the official `v5.0.0-<chapter>.<section>.<requirement>` form, never a bare chapter such as `V12` (D-60, D-61).

| Area | What to assess | Standards |
|---|---|---|
| A. Architecture and code quality | Consistency; separation of responsibilities; modularity; reusability; duplication; dead or unreachable code; functions with no identifiable callers (**candidates only**: K074); unused dependencies; missing error handling; tight coupling; excessive complexity; naming and conventions; type safety; dependency management and outdated packages; configuration management; technical debt; missing documentation. Do not recommend rewrites for stylistic reasons. | K030, K031 |
| B. Security | Application, API, database, secrets and configuration, infrastructure and deployment; privacy; LLM and agent features | K032–K038, K040, K050, K054 Part B |
| C. Database and data integrity | Schema, constraints, indexes, validation, consistency, access, migration safety and rollback, transactions and concurrency, backup and recovery, retention | K041, K034 |
| D. Functionality and business logic (D12 only) | Actual workflows; incomplete or broken functionality; authorization at every operation; invalid state transitions; duplicate submissions and race conditions; calculations and critical rules; frontend/backend inconsistencies; disconnected features | K038 SEC-BIZ-001, K045 |
| E. Performance and reliability | Query efficiency, N+1, missing indexes, pagination, caching, API response times, unnecessary network requests, large frontend bundles, images, memory and CPU, background processing and queue requirements, concurrency and race conditions, timeouts, retries, failure recovery, scalability bottlenecks. Identify measurable improvements; if measurements are unavailable, recommend how to obtain them. | K046, K055 |
| F. Testing and QA | Existing coverage; missing scenarios; code that exists but was never tested or executed; critical workflows without automated verification; CI validation. Recommend tests based on the actual architecture. | K045 |
| G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency; release and rollback; incident response procedure | K048, K049, K037, K026, K027, K047 |

   A standard that the Conditional context table lists is loaded only when its condition holds.

3. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
4. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.

   Candidate tools for each capability, with their licence and cost status, are listed in the tooling catalog (K111).
5. **Remediation plan.** Create a task (K091) for every actionable finding. Each task created here must also fill `depends_on`, `regression_risk` and `tests` (D03 §9). Group the tasks into the D03 §9 categories:
   1. critical security;
   2. high security and reliability;
   3. functional and data integrity;
   4. code quality and architecture;
   5. performance;
   6. testing and automation;
   7. long-term improvements.

   Order the tasks by dependency, following D-18. Keep immediate fixes separate from optional improvements.
6. If a check cannot be performed, state the exact command, access or evidence needed.
7. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019).

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Audit report | K099 T2 | `docs/reviews/engineering-audit.md` |
| Findings | K090 | `docs/registers/findings` |
| Control assessment | K095 | inside the audit report |
| Remediation tasks | K091 | `docs/registers/tasks` |
| Files reviewed | list | audit report appendix |

## Completion criteria

- [ ] All in-scope areas A–G are assessed or justified as N/A
- [ ] Every finding has evidence, severity and confidence
- [ ] No duplicate findings
- [ ] Severity levels are reasonable
- [ ] All recommendations are actionable
- [ ] Unverified items are explicitly identified
- [ ] Every actionable finding has a task or a disposition
- [ ] Testing claims are backed by run artifacts
- [ ] Production and staging results are distinguished
- [ ] No secrets appear in the report

## Final report

Use **T2** with a **T4** executive summary. Add:
- totals by severity;
- confirmed vs likely vs unverified;
- the most important security, functional and performance risks;
- testing gaps;
- immediate actions;
- items needing access;
- estimated remediation complexity.

Closing principle (D12, verbatim): *Understand before changing. Evidence over assumptions.*

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-engineering-audit",
  "name": "Engineering Audit",
  "purpose": "Run an independent, read-only engineering assessment of an existing project. It covers architecture and code quality, security, data integrity, functionality, performance, testing and DevOps, and ends in a prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).",
  "when_to_use": "When the user asks for a general audit or health check of an existing project. For deep security work, follow up with K072 or K073. For dead code, follow up with K074.",
  "modes": [
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K012",
    "K013",
    "K030",
    "K031",
    "K032",
    "K033",
    "K034",
    "K035",
    "K036",
    "K037",
    "K038",
    "K041",
    "K045",
    "K046",
    "K048",
    "K049",
    "K062",
    "K099",
    "K090",
    "K091",
    "K095",
    "K022",
    "K110"
  ],
  "inspection_procedure": [
    "K070 audit extension",
    "Areas A–G"
  ],
  "required_evidence": [
    "file:line per finding",
    "command output or test-run IDs for verification claims"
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
    "GOV-EVID-008",
    "GOV-EVID-010",
    "GOV-PRIN-018",
    "GOV-PRIN-003",
    "GOV-PRIN-005",
    "GOV-PRIN-016",
    "GOV-PRIN-019",
    "GOV-PRIN-021",
    "GOV-EVID-007",
    "SEC-BASE-002",
    "SEC-BASE-014",
    "SEC-AUTHZ-006",
    "SEC-SECRETS-001",
    "SEC-ENV-002",
    "QA-STRAT-003",
    "GOV-TRC-002",
    "SEC-BASE-006"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Installing or configuring tools during the audit (GOV-AUTH-002)"
  ],
  "execution_steps": [
    "Discovery",
    "Assess A–G",
    "Automation recommendations",
    "Remediation tasks",
    "Report"
  ],
  "validation_requirements": [
    "All in-scope areas A–G are assessed or justified as N/A",
    "Every finding has evidence, severity and confidence",
    "No duplicate findings",
    "Severity levels are reasonable",
    "All recommendations are actionable",
    "Unverified items are explicitly identified",
    "Every actionable finding has a task or a disposition",
    "Testing claims are backed by run artifacts",
    "Production and staging results are distinguished",
    "No secrets appear in the report"
  ],
  "expected_report_format": "report-templates.md T2 + T4",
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
      "name": "focus_areas",
      "description": "Subset of areas A–G",
      "required": false
    },
    {
      "name": "exclusions",
      "description": "Areas not to investigate (GOV-PRIN-014)",
      "required": false
    }
  ],
  "outputs": [
    "finding.schema.json",
    "task.schema.json",
    "control-assessment.schema.json",
    "report-templates.md#T2",
    "report-templates.md#T4"
  ],
  "depends_on": [
    "K070",
    "K012",
    "K013",
    "K030",
    "K031",
    "K032",
    "K033",
    "K034",
    "K035",
    "K036",
    "K037",
    "K038",
    "K041",
    "K045",
    "K046",
    "K048",
    "K049",
    "K062",
    "K090",
    "K091",
    "K095",
    "K099",
    "K022",
    "K110"
  ]
}
```
