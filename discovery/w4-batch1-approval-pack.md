# W4 Batch 1 (K053, K022, K031, K048, K026, K111) Approval Pack

**Prepared:** 2026-11-17 · **Applies to:** working tree on top of commit `df95f4a` · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-17 (decision-log D-35)

Rule text is copied verbatim from `kb/` by script. Same format as the earlier packs: new content first, then rules from your decisions, then rules from your source prompts.

## Summary

| Part | What | Count | Effort |
|---|---|---|---|
| A | **New content** — not in your source prompts | 8 | Read each |
| B | **Decision rules** | 3 | Check each matches your decision |
| C | **Source rules** | 41 | Skim; bulk approve |
| | **Total** | **52** | 46 MUST, 6 SHOULD, 0 MAY |

| K-ID | Document | Rules |
|---|---|---|
| K053 | [AI Agent Conduct and Orchestration](../kb/03-standards/ai-agent-conduct-and-orchestration.md) | 15 |
| K022 | [Planning and Work Breakdown](../kb/02-lifecycle/planning-and-work-breakdown.md) | 11 |
| K031 | [Code Quality and Maintainability](../kb/03-standards/code-quality-and-maintainability.md) | 11 |
| K048 | [CI/CD and Automation](../kb/03-standards/ci-cd-and-automation.md) | 9 |
| K026 | [Release, Deployment and Rollback](../kb/02-lifecycle/release-deployment-and-rollback.md) | 6 |

**K111 Tooling Catalog** ([tooling-catalog.md](../kb/08-references/tooling-catalog.md)) is a reference with no rules. It maps capabilities to candidate tools. Licence and cost entries are only those verified in `outdated-content.md` §6.2 on 2026-11-12 (Semgrep CE, CodeQL, Gitleaks, ZAP, SonarQube editions, including the one price quoted: SonarQube Cloud Team "from $34/month"). Every other tool says **not verified**.

**K111 decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## Choices worth your attention

| # | Choice | Where |
|---|---|---|
| 1 | **Ownership and locking:** an agent changes only the files its assignment lists; needing another file means stop and escalate | AI-ORCH-003 (new) |
| 2 | **Escalation triggers:** outside assignment, missing approval, run limit, retries exhausted → task BLOCKED, agent continues unblocked work | AI-ORCH-004 (new) |
| 3 | **Retry only with a changed approach**, never the identical action | AI-ORCH-006 (new) |
| 4 | AI-ORCH-001 (the handoff record) is labelled *source* (D02 §6 fields) but adds the approval ID and an out-of-scope list from AI-LLMSEC-007. It could be relabelled *new*. | AI-ORCH-001 |
| 5 | **Rollback plan before every production deploy**, with decision time limit, and post-deployment validation before closing the release | REL-DEPLOY-004 (new) |
| 6 | **Expand/contract migrations**; irreversible migrations flagged and preceded by a verified backup | REL-DEPLOY-005 (new) |
| 7 | Release record is **SHOULD**, because D10 §14 says "Every release should have" (the concept register calls it mandatory) | REL-DEPLOY-002 |
| 8 | Three "establish / document / recommend" items graded **MUST** under D-30 although the concept register says recommended | CICD-PIPE-003, -007, -009 |
| 9 | D-18's sequencing tie-break (security P0 → test baseline → CI gates) gets its rule home here; it was only cited by playbooks before | PLAN-003 |
| 10 | CQ-DEAD-005 is a second rule for concept C105 next to GOV-AUTH-005, with different content (no interface without a need; document what is kept) | CQ-DEAD-005 |

## Follow-ups not in this pack

These edits touch documents you already approved, so they are proposed separately rather than made now:
- K062: note on CICD-GHA-001/007/008 that they implement CICD-PIPE-003/002/004.
- K077 project-planning playbook: cite PLAN-* and AI-ORCH-* instead of paraphrasing D02.
- K054: AI-LLMSEC-007's Note can point to AI-ORCH-001 instead of "K053 (planned)".
- K000: the context-loading section can cite AI-ORCH-005.
- K071 engineering-audit playbook: point to K111 instead of "the D03 tool table".


## How approvals are applied

Approved rules get `Status: approved` in `kb/`; origin-new rules also name the approver in their Note. The approval is logged as D-35. Or reply in chat, e.g. "approve everything".

---
## Part A — New content

### K053 — [AI Agent Conduct and Orchestration](../kb/03-standards/ai-agent-conduct-and-orchestration.md)

#### AI-ORCH-003 · MUST

> An agent changes only the files that its assignment record lists. The orchestrator records which active assignment owns each listed file until that assignment ends. If the agent finds it needs a file outside its list, it stops changing files and escalates (AI-ORCH-004) instead of widening its own scope.

- **Based on:** missing-coverage.md GAP-ORCH
- **Note:** Ownership and locking model (GAP-ORCH).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### AI-ORCH-004 · MUST

> An agent escalates to a human instead of proceeding when: it needs to act outside its assignment; an action needs an approval it does not hold (K011); it reaches a run limit (AI-LLMSEC-009); or a step still fails after its retries (AI-ORCH-006). The escalation states the task ID, what is blocked, the options considered and the evidence. The task becomes BLOCKED with the blocker named, and the agent continues with any work the blocker does not affect.

- **Based on:** missing-coverage.md GAP-ORCH
- **Note:** Escalation protocol (GAP-ORCH).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### AI-ORCH-005 · MUST

> Each agent session loads its context explicitly: the always-loaded governance documents and the transitive `depends_on` closure of its playbook, as listed in K000, plus its assignment record. It does not rely on another session's conversation history for facts it acts on.

- **Based on:** missing-coverage.md GAP-ORCH
- **Note:** Codifies the loading order in K000 as a rule (GAP-ORCH).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### AI-ORCH-006 · MUST

> Retry a failing step only with a changed approach or new information, never by repeating the identical action, and within the retry limit set under AI-LLMSEC-009. When the limit is reached, the agent stops and escalates (AI-ORCH-004). Changes left unfinished are reported as unverified (GOV-DOD-003); they are never presented as complete.

- **Based on:** missing-coverage.md GAP-ORCH
- **Note:** Retry and abandon rules (GAP-ORCH).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K048 — [CI/CD and Automation](../kb/03-standards/ci-cd-and-automation.md)

#### CICD-PIPE-006 · SHOULD

> Keep a list of checks with each check's mode (report-only or blocking) and the condition or date for moving a report-only check to blocking.

- **Based on:** D05§13
- **Note:** The sources require progressive enforcement but no record of it.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K026 — [Release, Deployment and Rollback](../kb/02-lifecycle/release-deployment-and-rollback.md)

#### REL-DEPLOY-004 · MUST

> Before a production deployment, record the rollback plan: the signals that trigger a rollback, who decides, the time limit for deciding, and the rollback or roll-forward procedure. After the deployment, run post-deployment validation on the critical paths before the release is closed.

- **Based on:** D11§4; missing-coverage.md GAP-REL
- **Note:** D11 §4 names post-deployment validation and rollback as stages; decision criteria and time limits are new (GAP-REL).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REL-DEPLOY-005 · MUST

> Keep database schema changes compatible across a deployment (expand and contract): add new structures, deploy code that works with both old and new, migrate the data, and remove the old structures in a later release. Mark a migration that cannot be reversed as irreversible in the release record, and verify a restorable backup before running it.

- **Based on:** missing-coverage.md GAP-REL; D10§14
- **Note:** Expand/contract and the irreversible-migration marking are new (GAP-REL, OUT-20). Approval for destructive migrations stays with GOV-AUTH-007.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### REL-DEPLOY-006 · SHOULD

> Choose and record a deployment strategy for each deployable service (for example rolling, blue-green, canary, or release behind a feature flag) that allows rollback within the time limit in REL-DEPLOY-004. Give every feature flag an owner and a planned removal date.

- **Based on:** missing-coverage.md GAP-REL
- **Note:** Progressive delivery and the feature-flag lifecycle are new (GAP-REL, OUT-20).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---
## Part B — Rules derived from your decisions

### K053 — [AI Agent Conduct and Orchestration](../kb/03-standards/ai-agent-conduct-and-orchestration.md)

#### AI-INSTR-001 · MUST

> The harness generates the agent instruction files from this KB: `AGENTS.md` as the canonical, tool-neutral file and `CLAUDE.md` as a thin adapter derived from it. Neither is edited by hand. Other tool files (`.github/copilot-instructions.md`, `.cursor/rules/`) are not generated for now; adding one later needs only a new adapter template, never a change to KB content.

- **Implements:** D-06 — The harness generates two first-class files from the KB
- **Note:** The generator is W5 work (consolidation-plan §7).

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### AI-SKILL-001 · MUST

> Define every skill with the fields of the skill schema (K096) and validate it against that schema: purpose, when to use, required context, inspection procedure, required evidence, applicable standards, allowed actions, prohibited actions, execution steps, validation requirements, expected report format, acceptance criteria, inputs, outputs and dependencies.

- **Implements:** D-07 — The skill schema has 15 fields

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K022 — [Planning and Work Breakdown](../kb/02-lifecycle/planning-and-work-breakdown.md)

#### PLAN-003 · MUST

> When prioritizing, weigh business impact, user value, security and operational risk, technical dependencies, implementation complexity, cost, urgency and the effect on other workstreams. Record why each major item received its priority. Identify the critical path and the tasks that unlock the most later work, and order the roadmap by it, using the D-18 tie-break.

- **Implements:** D-18 — Sequencing is dependency-driven

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---
## Part C — Rules restated from the source prompts

**Bulk decision:** ☑ Approve all Part C rules except: *none*

### K053 — [AI Agent Conduct and Orchestration](../kb/03-standards/ai-agent-conduct-and-orchestration.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| AI-CONDUCT-001 | MUST | An agent reads the project's engineering standards (this KB and the project's own standards documents) and follows them before it implements any change. | D05§10 | ☐ |
| AI-CONDUCT-002 | MUST | An agent explains each change it proposes and reviews that change's security implications, using the applicable security standards (K032–K039, K054). | D06§12 | ☐ |
| AI-CONDUCT-003 | MUST | An agent ends each implementation batch with an implementation report in the T3 format of K099. The report lists the files created and modified, configuration changes, commands executed, tests performed with their results and evidence references, outstanding risks and remaining tasks. | D06§12; D06§14 | ☐ |
| AI-INSTR-002 | MUST | Create instruction files only for the coding agents the project actually uses. Where a project already has an equivalent instruction file, do not add a second, duplicate or conflicting one: integrate with the existing file, keeping it the owner (GOV-SSOT-002). | D05§10; D06§4 | ☐ |
| AI-SKILL-002 | SHOULD | Provide specialized skills for the engineering areas the project actually has. The D05 §10 and D10 §10 catalogues (discovery, architecture, code quality, security, database, performance, testing, UX/UI, API, privacy, documentation, deployment, technical debt, operations) are the candidate list, not a required set. | D05§10; D10§10 | ☐ |
| AI-SKILL-003 | SHOULD | Avoid redundant skills, and generic instructions that do not improve actual development quality. | D10§10 | ☐ |
| AI-ORCH-001 | MUST | Every piece of delegated work is handed over as an assignment record. The record is the handoff message that AI-LLMSEC-007 refers to and contains:<br><br>- the assignee (agent or role); - the task IDs (K091) and the approval ID it operates under (K088); - responsibilities and scope boundaries, including what is out of scope; - the required context to load; - expected deliverables and acceptance criteria; - dependencies on other assignments; - the files and modules it may change; - how and when to report back (AI-CONDUCT-003). | D02§6; missing-coverage.md GAP-ORCH | ☐ |
| AI-ORCH-002 | MUST | Concurrent assignments never modify the same shared file, database schema, API contract or common component. Work that must touch the same artifact is sequenced or merged into one assignment. | D02§6; D10§15 | ☐ |
| AI-ORCH-007 | MUST | Where the platform supports subagents, delegate through bounded assignments (AI-ORCH-001). Where it does not, write each assignment as a self-contained brief that a separate development session can carry out on its own. | D02§6 | ☐ |

### K022 — [Planning and Work Breakdown](../kb/02-lifecycle/planning-and-work-breakdown.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| PLAN-001 | MUST | Start planning by recording answers, with evidence or an "unknown" label, to these project-understanding questions: the project's purpose; the problem it solves; who its users are; which functionality it requires; what already exists; what is missing; what needs improvement; and which decisions or information are still outstanding. | D02§1 | ☐ |
| PLAN-002 | MUST | Organize the work into workstreams or epics adapted to the actual project. Give each workstream an objective, its scope, its expected deliverables, the requirements it relates to, its dependencies, its risks and its completion criteria. | D02§3 | ☐ |
| PLAN-004 | MUST | Break every workstream into small, specific tasks that can each be verified on their own, recorded with the task schema (K091). A task is never vague (for example "Improve backend" or "Fix security"). It carries enough detail, including affected files, proposed solution, tests and acceptance criteria, that a developer or agent who did not do the planning can carry it out without rediscovering the project. | D02§5; D04§7; D05§14 | ☐ |
| PLAN-005 | MUST | Classify every task as one of: | D02§6; D10§15; D04§7 | ☐ |
| PLAN-006 | MUST | Keep a dependency and readiness register covering, where they apply: missing business information, technical decisions, credentials and access, external integrations and third-party services, infrastructure and development environments, test data, documentation, required approvals, external stakeholders and potential recurring costs. For each entry record why it is needed, which tasks it blocks, who must provide it, whether an alternative exists, and whether work can continue without it. | D02§7 | ☐ |
| PLAN-007 | MUST | Assess the project's risks of these kinds: technical, security, privacy, data integrity, third-party integrations, performance, scalability, long-term maintainability, cost, and project delivery. Record each significant risk in a risk register with its description, likelihood, impact, the workstreams it affects, a mitigation strategy and a contingency plan. | D02§8 | ☐ |
| PLAN-008 | MUST | Group the work into milestones derived from dependencies and priorities. Each milestone lists its objective, included workstreams, task IDs, dependencies, deliverables, acceptance criteria, verification requirements, estimated effort and Definition of Done (K014). Identify the minimum viable sequence that delivers useful functionality. Put no calendar dates on a roadmap unless team capacity and task complexity are known. | D02§9 | ☐ |
| PLAN-009 | MUST | Define how progress, blockers, decisions and scope changes are documented, and document them that way throughout the work. Use the project's existing project-management tools and documentation where possible. | D02§10 | ☐ |
| PLAN-010 | SHOULD | Cover these planning outputs, reusing existing project documents where they exist: project overview, requirements inventory, implementation plan, task board, dependencies and blockers, risk register, milestones, and decisions. They are a suggested set, not mandatory files. | D02§11 | ☐ |
| PLAN-011 | MUST | Introduce a large improvement programme in phases, never by transforming the whole project at once and never by rewriting it. Plan infrastructure setup separately from application refactoring. For each phase define its objectives, tasks, dependencies, priority, complexity, risk, expected outcome, acceptance criteria, verification procedure and required deliverables. Look for work that phases can run in parallel without conflicting. | D10§15; D05§14; D06§13; D11§12; decision-log D-18 | ☐ |

### K031 — [Code Quality and Maintainability](../kb/03-standards/code-quality-and-maintainability.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| CQ-QUAL-001 | MUST | Assess code quality on these dimensions, for the components that exist:<br><br>- readability, naming conventions and code organization; - type safety; - complexity; - duplication; - dead, unused or unreachable code, and functions with no identifiable callers; - unused and outdated dependencies; - error handling, input validation and logging; - separation of responsibilities and coupling; - reusability, maintainability and testability; - configuration management; - documentation; - technical debt. | D10§3; D03§4; D12§3A; D06§5 | ☐ |
| CQ-QUAL-002 | MUST | Configure consistent coding standards for the project's actual stack: linting, formatting, type checking and static analysis. Run the same checks locally and in CI (CICD-GHA-007). | D06§5; D10§3 | ☐ |
| CQ-QUAL-003 | MUST | Identify dead code, unused dependencies, duplicated logic, overly complex functions, weak typing and architectural inconsistencies. Use duplication, complexity, dead-code and dependency analysis where the stack has tools for them. | D06§5; D10§3 | ☐ |
| CQ-QUAL-004 | MUST | Configure sensible quality thresholds for the project. How a threshold may and may not change is governed by GOV-PRIN-010. | D10§3 | ☐ |
| CQ-QUAL-005 | MUST | Introduce new quality rules into an existing project gradually. Do not break existing functionality just to satisfy a new linting or formatting rule. | D10§3; D06§5 | ☐ |
| CQ-QUAL-006 | MUST | Do not fix all static-analysis and lint findings automatically. Review them, then prioritize changes by impact and risk. | D06§5 | ☐ |
| CQ-DEAD-001 | MUST | Never assume that code without an apparent caller is unnecessary. It may point to missing functionality, an unfinished workflow, a missing interface or integration, or an undocumented operational process. Establish why it is unused before deciding what to do with it. | D01§1; D04§3 | ☐ |
| CQ-DEAD-002 | MUST | Before concluding that a component is unused, or that a connection is missing, trace in both directions: forward from the component to everything that calls, consumes or schedules it, and backward from each major business workflow to the components it should reach. The tracing checklist is in K074. | D01§3B | ☐ |
| CQ-DEAD-003 | MUST | Determine the intended business purpose of each potentially unused component from repository evidence: code, commit history where available, documentation, migrations, tests and established patterns. The purpose questions are in K074. | D01§3C | ☐ |
| CQ-DEAD-004 | MUST | Measure dead-code work by disposition coverage, not code utilization. The target is that every finding is investigated and has a disposition (K013), every retained component has a justified purpose, and every unresolved item has an explanation and an owner or next step. Components may legitimately exist for internal, administrative, security, integration or operational use. | D01§7 | ☐ |
| CQ-DEAD-005 | MUST | Do not create an interface for unused functionality without identifying a real user or business need. Document functionality that is kept on purpose for manual or external use. | D01§6 | ☐ |

### K048 — [CI/CD and Automation](../kb/03-standards/ci-cd-and-automation.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| CICD-PIPE-001 | MUST | Create reusable scripts that run the project's checks locally. The scripts:<br><br>- give clear terminal output; - return meaningful exit codes; - print actionable error messages; - produce reproducible results; - produce reports and artifacts where useful; - never expose secrets; - add no unnecessary paid services; - are compatible with the existing environment. | D05§6 | ☐ |
| CICD-PIPE-002 | MUST | Create CI/CD workflows, on the project's existing CI/CD platform, that run the same checks as the local scripts automatically. | D05§6; D06§8; D10§4 | ☐ |
| CICD-PIPE-003 | MUST | Establish the checks that apply to the actual stack at each stage:<br><br>- **A. Local development:** syntax validation, linting, formatting, static analysis, unit tests, secret scanning, dependency checks. - **B. Pull requests and commits:** automated quality checks, security scanning, integration tests, regression tests, database validation, build validation, artifact validation. - **C. Release preparation:** build reproducibility, environment configuration validation, migration validation, dependency verification, secret exclusion, deployment readiness. - **D. Production:** application health, error monitoring, scheduled jobs, backup verification, integration health, performance monitoring.<br><br>Record the reason for any listed check that is not applicable (GOV-PRIN-007). | D10§4 | ☐ |
| CICD-PIPE-004 | MUST | Define the mandatory controls and configure automated enforcement for: local validation, CI validation, pull-request requirements, security gates, testing gates and deployment validation. Exceptions follow K015. | D05§13 | ☐ |
| CICD-PIPE-005 | MUST | When a project has existing problems, start a new check in baseline (report-only) mode to document them. Move it to blocking enforcement progressively. | D05§13; D10§3 | ☐ |
| CICD-PIPE-007 | MUST | Document exactly how code moves between environments, adapting the reference flow to the actual project. The reference flow has these stages, in order:<br><br>1. Develop: the code editor or IDE and the local environment. 2. Integrate: version control, a feature branch, then a pull request. 3. Check: the automated CI/CD checks, then code review. 4. Stage: deployment to staging, then integration and end-to-end testing. 5. Release: approval, then the production deployment. 6. Operate: validation after deployment, monitoring, and rollback when needed. | D11§4 | ☐ |
| CICD-PIPE-008 | MUST | Assess and record for the project: the Git branching strategy, repository structure, CI/CD provider, build processes, unit and integration tests, E2E and regression tests, security scanning, code-quality checks, deployment triggers, approval gates, database migrations, rollback procedures and release management. | D11§4 | ☐ |
| CICD-PIPE-009 | MUST | Assess the developer setup and recommend a practical configuration for: local development, the existing IDE, terminal commands, Git pre-commit checks, the existing CI platform, automated dependency scanning, security scanning, test execution and build validation. Distinguish free capabilities, paid features and external service costs. | D03§7 | ☐ |

### K026 — [Release, Deployment and Rollback](../kb/02-lifecycle/release-deployment-and-rollback.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| REL-DEPLOY-001 | MUST | Never deploy unverified changes to production. A change is verified when its task has reached VERIFIED (GOV-VOC-005) and the release passes the readiness gates in QA-REL-001. | D10§14 | ☐ |
| REL-DEPLOY-002 | SHOULD | Every release has a release record with:<br><br>- version identifier; - change summary; - associated tasks; - test results; - security status; - migration information; - deployment instructions; - rollback instructions. | D10§14 | ☐ |
| REL-DEPLOY-003 | MUST | Assess the existing deployment process for:<br><br>- build reproducibility; - environment separation; - configuration management; - release versioning; - database migrations; - deployment validation; - rollback procedures; - backup verification; - post-deployment smoke tests; - release documentation. | D10§14; D11§4 | ☐ |

---
## Sign-off

| | |
|---|---|
| Approver (name) | Karina Vargas Rios |
| Date | 2026-11-17 |
| Parts A–C decided | ☑ |
