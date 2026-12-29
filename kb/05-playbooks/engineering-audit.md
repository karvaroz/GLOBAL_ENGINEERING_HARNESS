---
id: K071
title: Engineering Audit
layer: playbook
domains: [GOV, SEC, CQ, QA, PERF]
scope: universal
modes: [brownfield-audit]
status: approved
version: 9.0.0
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K070, K012, K013, K030, K031, K032, K033, K034, K035, K036, K037, K038, K041, K045, K046, K048, K049, K062, K090, K091, K095, K099, K022, K110]
related: [K056, K115, K072, K073, K074, K079, K075]
sources: [D03, D12, duplicate-analysis DUP-02, decision-log D-104, decision-log D-107, decision-log D-108, decision-log D-111, decision-log D-112, decision-log D-113, decision-log D-115, decision-log D-NEXT]
supersedes: []
---

# Engineering Audit

## Purpose

Run an independent, read-only engineering assessment of an existing project across every domain it has: architecture and code quality, security, data integrity, functionality, performance, testing, DevOps, frontend, UX and accessibility, documentation, and legal and compliance. It is the entry point for general audits: it runs the specialist audits as sub-assessments and ends in one report, one set of findings, a coverage table and one prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).

## When to use

For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject if there is one; otherwise use this one, limited with `focus_areas`.

**Modes:** brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `audit_depth` | no | `quick`, `comprehensive` (default) or `deep` (step 2) |
| `authorized_environments` | no | Environments where dynamic tests are permitted (GOV-AUTH-003) |
| `focus_areas` | no | Subset of areas A–K |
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
| The project has a user interface | K042, K043, K044 |
| Area J is in scope | K051 |
| Area K is in scope | K056, K050 |
| Area K is in scope, and Colombia is among the recorded or proposed jurisdictions | K115 |
| `audit_depth` is `comprehensive` or `deep` | K053; each sub-assessment playbook of step 2, with its closure, in the session that runs it |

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
| GOV-PRIN-014 | respect exclusions |
| GOV-EVID-011 | coverage with denominator |
| GOV-EVID-018 | candidate outcomes |
| CQ-QUAL-007 | structural findings need a cost |
| ARC-DES-013 | module boundaries |
| DOC-ENG-008 | setup documentation |
| AI-ORCH-001 | assignment record |
| AI-ORCH-002 | no concurrent shared writes |
| AI-ORCH-004 | escalate what is blocked |
| AI-ORCH-006 | changed approach on retry |
| AI-ORCH-007 | self-contained briefs |
| AI-SPEND-002 | explicit model tier |
| AI-SPEND-004 | concurrency limit |
| AI-LLMSEC-009 | run limits |
| GOV-DOD-003 | unfinished work is reported as such |
| LEGAL-OBL-002 | no claim of legal compliance |
| LEGAL-DOC-001 | legal texts against the system |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Installing or configuring tools during the audit (GOV-AUTH-002)
- Calling an audit comprehensive when a sub-assessment that applies did not run

## Procedure

1. **Discover once.** Run **K070** with the `audit` extension, plus `security` in every depth except `quick`, and `ux` where there is an interface. Every sub-assessment reuses this one report and re-verifies only the facts it relies on. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001).
2. **Plan the coverage.** Take `audit_depth` from the request; when it is not stated, use `comprehensive` and do not ask. Write the coverage table (K099 T2 item 14) with one row per area A–K, and one more for each technology-specific domain discovery found. Tell the user the plan in a few lines: the sub-assessments, the model tier of each, and what will not be verified. When area I is in scope, the project has an interface and `authorized_environments` names no running instance of it, ask for one in the same message: a local or staging address the user authorizes (GOV-AUTH-003). Say that without it area I is at most PARTIAL. Continue without waiting, unless the plan would exceed the owner's concurrency limit (AI-SPEND-004). If the user names an instance before step 5, the screens are captured then (K079 step 2). Where K079 does not run, as in `quick`, or has failed for good or reached a run limit (see the reasons below), this session captures them within its own run limits (AI-LLMSEC-009). In the second case, the coverage row of area I keeps the reason K079 stopped and is at most PARTIAL. Where it runs, the capture belongs to its assignment: give the address to the K079 session if it can still take messages; otherwise, start a new K079 session once the first has ended. The new session's assignment record names the instance and the existing report, and covers only the capture and what it changes. Without subagents, the session working through the briefs does the same under the K079 brief. K079 then checks its code-based findings against the screens and updates its own report, and step 5 waits for it. If the user names no instance, the coverage row of area I says that it was asked for and not provided, or that nobody could be asked (an unattended run).

| Depth | What runs | Use it for |
|---|---|---|
| `quick` | This playbook alone, on the highest-risk parts of each area; other parts are recorded as not covered | A first look, or when the user asks for something fast |
| `comprehensive` | This playbook in full, and as sub-assessments K072, K074 and, where there is an interface, K079 | The default |
| `deep` | `comprehensive` plus K073, and the dynamic tests, load tests and profiling the user authorized for a named environment (GOV-AUTH-003) | Release or security assurance |

   **Limits first.** Do not run a sub-assessment whose whole part is excluded or outside `focus_areas`. Such an area gets the status NOT_ASSESSED with that reason, never NOT_APPLICABLE.

   **Who assesses what.** An area is assessed once. A sub-assessment that runs replaces this playbook's own pass over its part. In `deep`, K072 owns the standards mapping and the controls, and K073 the WSTG matrix and the test cases; K073 runs after K072 and starts from its traces instead of repeating them:

| Sub-assessment | Takes over | Stays with this playbook |
|---|---|---|
| K072 (with K073 in `deep`) | Area B | API contracts (K040); area K |
| K074 | Dead, unreachable, unwired and duplicated code in area A; disconnected features in area D | The rest of areas A and D |
| K079 | Area I | Area H |

   **Delegation.** Where the platform supports subagents, each sub-assessment runs in its own session under an assignment record (AI-ORCH-001). Besides that rule's fields, the record states what replaces the sub-assessment's own text:
   - use the named discovery report; do not run K070 again;
   - cover only its part of the table above, within the audit's `focus_areas`, `exclusions` and `authorized_environments`;
   - for K079, name the running instance to use, or say that none is authorized yet; the sub-assessment does not ask the owner itself;
   - write its own report, with its findings as drafts in it;
   - write nothing to the findings and tasks registers, and no remediation plan.

   Only the session running this playbook writes to those registers (steps 5 and 7), so no two sessions change the same record (AI-ORCH-002). Without subagents, write each assignment as a self-contained brief (AI-ORCH-007). If one session then works through the briefs in turn, the same limits apply until step 5.

   **Start them first.** When discovery is done, start every sub-assessment the depth calls for before assessing any area yourself. In `deep`, K073 is the exception: start it as soon as K072 has reported, and do not hold your own areas for it. The user's request, or the playbook that called this one, sets the depth: do not lower it during the audit. Leave a sub-assessment out only for one of these reasons, written in the coverage row of its area:
   - its whole part is excluded, outside `focus_areas`, or absent from the project;
   - it was started and failed again after a retry with a changed approach (AI-ORCH-006): quote the error, and escalate it in the final message (AI-ORCH-004);
   - a run limit was reached (AI-LLMSEC-009): give the limit and the amount used at that point, and escalate it in the final message (AI-ORCH-004);
   - the platform has no subagents and its brief waits for a separate session: name the brief.

   The expected cost or length of the work is not a reason.
3. **Assess each area** that step 2 leaves with this playbook, recording controls with K095 and problems with K090. For security findings, take the WSTG v4.2 IDs from the rule-to-standard mapping in K110 for the rule the finding violates (SEC-BASE-006), and the ASVS 5.0.0 requirements from K110's requirement-level mapping, cited in `security.asvs_5_0` in the official `v5.0.0-<chapter>.<section>.<requirement>` form, never a bare chapter such as `V12` (D-60, D-61).

| Area | What to assess | Standards |
|---|---|---|
| A. Architecture and code quality | Consistency; separation of responsibilities; modularity; reusability; duplication; dead or unreachable code; functions with no identifiable callers (**candidates only**: K074); unused dependencies; missing error handling; tight coupling; module boundaries and circular dependencies (ARC-DES-013); file and folder organization; excessive complexity; naming and conventions; type safety; dependency management and outdated packages; configuration management; technical debt. Judge structure by CQ-QUAL-007, and do not recommend rewrites for stylistic reasons. Fill the standards enforcement table below. | K030, K031 |
| B. Security | Application, API, database, secrets and configuration, infrastructure and deployment; access to personal data and its exposure (its lawful use is area K); LLM and agent features | K032–K038, K040, K050, K054 Part B |
| C. Database and data integrity | Schema, constraints, indexes, validation, consistency, access, migration safety and rollback, transactions and concurrency, backup and recovery, retention | K041, K034 |
| D. Functionality and business logic (D12 only) | Actual workflows; incomplete or broken functionality; authorization at every operation; invalid state transitions; duplicate submissions and race conditions; calculations and critical rules; frontend/backend inconsistencies; disconnected features | K038 SEC-BIZ-001, K045 |
| E. Performance and reliability | Query efficiency, N+1, missing indexes, pagination, caching, API response times, unnecessary network requests, large frontend bundles, images, memory and CPU, background processing and queue requirements, concurrency and race conditions, timeouts, retries, failure recovery, scalability bottlenecks. Identify measurable improvements; if measurements are unavailable, recommend how to obtain them. | K046, K055 |
| F. Testing and QA | Existing coverage; missing scenarios; code that exists but was never tested or executed; critical workflows without automated verification; CI validation. Recommend tests based on the actual architecture. | K045 |
| G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency; release and rollback; incident response procedure | K048, K049, K037, K026, K027, K047 |
| H. Frontend | Component structure; state handling; data fetching; client-side error handling; type safety across the API boundary | K042 |
| I. UX and accessibility | User journeys; navigation; consistency; forms; loading, empty, error and success states; responsive behaviour; accessibility. When no running interface was reached (UX-UI-011), `coverage_status` is at most PARTIAL | K043, K044 |
| J. Documentation | Setup instructions (DOC-ENG-008); architecture and API documentation; operating procedures; agreement between documentation and code | K051 |
| K. Legal and compliance | Obligations register; published legal texts against the system; consent; data-subject requests; third parties that receive personal data; trackers; ownership of code and assets; sales and subscriptions; promotional messages. End the area with the questions for counsel (LEGAL-OBL-002). Parts the project does not have are NOT_APPLICABLE with a reason | K056, K050, K115 for Colombia |

   A standard that the Conditional context table lists is loaded only when its condition holds.

   **Standards enforcement table (area A).** It shows what keeps the code from getting worse, not only its state today. Put it with the detailed results (K099 T2 item 4), one row per standard that applies: formatting, linting, type checking, static analysis, tests, dependency scanning, duplication, complexity, module boundaries, and each naming or structure convention the project has.

| Column | Content |
|---|---|
| Documented | Where the standard is written down, or "no" |
| Configured | The tool, its version and its configuration file, and which folders it covers and leaves out |
| Runs locally | The command, or "no" |
| CI mode | none, report-only or blocking |
| Latest result | The result of a run, with any figure it measured and its evidence, or NOT_RUN |
| Exceptions | Suppressions and exclusions, and whether each has a reason |

   A configuration file does not show that a check runs (GOV-EVID-005). Separate a missing standard from one that exists but is not enforced: they need different tasks. This playbook fills the table; when K074 runs, the duplicate findings come from its report and are added in step 5; the measured figure comes from the project's own tool, or is NOT_RUN. List the structural candidates without a shown cost (CQ-QUAL-007) below the table. Do not recommend a second tool for a capability the project already covers.

4. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
5. **Consolidate.** Read every sub-assessment report. If one is missing and none of the reasons in step 2 applies, run that sub-assessment now. When K074 ran, complete the duplication row of the standards enforcement table from its report. Merge findings that share a root cause into one record that keeps each location, and name the assessments that raised it in its `description`. List each draft ID with its final ID in the audit report, so references in the sub-assessment reports still resolve. Where two assessments disagree on severity or confidence, check the evidence and record in the audit report which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
6. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.

   Candidate tools for each capability, with their licence and cost status, are listed in the tooling catalog (K111).
7. **Remediation plan.** Write one plan for the whole audit; a sub-assessment does not publish its own. Create a task (K091) for every actionable finding. Each task created here must also fill `depends_on`, `regression_risk` and `tests` (D03 §9). Group the tasks into the D03 §9 categories:
   1. critical security;
   2. high security and reliability;
   3. functional and data integrity;
   4. code quality and architecture;
   5. performance;
   6. testing and automation;
   7. long-term improvements.

   Order the tasks by dependency, following D-18. Keep immediate fixes separate from optional improvements.
8. If a check cannot be performed, state the exact command, access or evidence needed.
9. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019). Compare the standards enforcement table with the previous audit's, and report each row that moved forward or back; when that audit has no table, this one is the baseline. Compare duplication, complexity and dependency-cycle figures only when the same tool, version and configuration produced both; otherwise record a new baseline.
10. **Close.** Before the final message, check every completion criterion below and finish what is still open. If something prevents that, report the audit as unfinished and name what is missing (GOV-DOD-003).

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Audit report | K099 T2 | `docs/reviews/engineering-audit.md` |
| Findings | K090 | `docs/registers/findings` |
| Coverage table | K099 T2 item 14 | inside the audit report |
| Sub-assessment reports | The report each playbook declares, without its remediation plan or register entries (step 5) | the location that playbook declares |
| Control assessment | K095 | inside the audit report |
| Remediation tasks | K091 | `docs/registers/tasks` |
| Files reviewed | list | audit report appendix |

## Completion criteria

- [ ] All in-scope areas A–K are assessed or justified as N/A
- [ ] Every area A–K has a coverage row with its status, reason and number of findings
- [ ] Every sub-assessment the depth calls for has its own report, or its coverage row gives one of the reasons listed in step 2
- [ ] Area A has its standards enforcement table, or its coverage row says why not
- [ ] Area K lists the questions for counsel, or says that there are none, or its coverage row says why it was not assessed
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
- the audit depth, and the coverage table;
- totals by severity;
- confirmed vs likely vs unverified;
- the most important security, functional and performance risks;
- testing gaps;
- immediate actions;
- items needing access;
- the questions for counsel from area K;
- estimated remediation complexity.

Closing principle (D12, verbatim): *Understand before changing. Evidence over assumptions.*

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-engineering-audit",
  "name": "Engineering Audit",
  "purpose": "Run an independent, read-only engineering assessment of an existing project across every domain it has: architecture and code quality, security, data integrity, functionality, performance, testing, DevOps, frontend, UX and accessibility, documentation, and legal and compliance. It is the entry point for general audits: it runs the specialist audits as sub-assessments and ends in one report, one set of findings, a coverage table and one prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).",
  "when_to_use": "For any general audit, health check, or full or comprehensive review of an existing project, whatever words the user uses and even when an installed skill offers one. The user names no domains: the playbook covers all of them and runs K072, K073, K074 and K079 itself where they apply. When the request names a single subject, use the playbook for that subject if there is one; otherwise use this one, limited with `focus_areas`.",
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
    "K070 with the audit, security and ux extensions, once",
    "Areas A–K",
    "Sub-assessments K072, K073, K074 and K079, by audit depth"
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
    "SEC-BASE-006",
    "GOV-PRIN-014",
    "GOV-EVID-011",
    "GOV-EVID-018",
    "CQ-QUAL-007",
    "ARC-DES-013",
    "DOC-ENG-008",
    "AI-ORCH-001",
    "AI-ORCH-002",
    "AI-ORCH-004",
    "AI-ORCH-006",
    "AI-ORCH-007",
    "AI-SPEND-002",
    "AI-SPEND-004",
    "AI-LLMSEC-009",
    "GOV-DOD-003",
    "LEGAL-OBL-002",
    "LEGAL-DOC-001"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Installing or configuring tools during the audit (GOV-AUTH-002)",
    "Calling an audit comprehensive when a sub-assessment that applies did not run"
  ],
  "execution_steps": [
    "Discovery",
    "Coverage plan",
    "Start the sub-assessments",
    "Assess the remaining areas",
    "Consolidate",
    "Automation recommendations",
    "Remediation tasks",
    "Check the completion criteria",
    "Report"
  ],
  "validation_requirements": [
    "All in-scope areas A–K are assessed or justified as N/A",
    "Every area A–K has a coverage row with its status, reason and number of findings",
    "Every sub-assessment the depth calls for has its own report, or its coverage row gives one of the reasons listed in step 2",
    "Area A has its standards enforcement table, or its coverage row says why not",
    "Area K lists the questions for counsel, or says that there are none, or its coverage row says why it was not assessed",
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
      "name": "audit_depth",
      "description": "quick, comprehensive (default) or deep",
      "required": false
    },
    {
      "name": "authorized_environments",
      "description": "Environments where dynamic tests are permitted (GOV-AUTH-003)",
      "required": false
    },
    {
      "name": "focus_areas",
      "description": "Subset of areas A–K",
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
