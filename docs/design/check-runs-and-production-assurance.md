# Design: Check Runs, Session Limits and Production Assurance

| Field | Value |
|---|---|
| Design ID | `DESIGN-ENF-003` |
| Status | APPROVED, 2026-12-30, revision 3, until 2027-01-31 ([APR-ENF-027](../../discovery/registers/approvals/APR-ENF-027.json)), after two rounds of independent review (section 17). Nothing is built; each task needs its own approval |
| Extends | [Complete standards enforcement](complete-standards-enforcement.md) (`DESIGN-ENF-002`) and the [harness gateway](harness-gateway.md) (`DESIGN-GW-001`). Both stay valid; this design replaces nothing in them |
| Also in the set | [Requirements](../qa/requirements-traceability.md) REQ-ENF-027 to 038, [threat model](../security/threat-model-check-runs-and-production.md), [ADR-006](../architecture/decisions/ADR-006-results-from-the-same-run.md) |
| Source | Owner's request of 2026-12-30: a proposal with six milestones, "Enforcement & Production Assurance" |

Labels: **Fact** was read or counted at commit `0303f51`, or in the named source. **Judgement** was assigned by the design session. Everything else is approved as a direction.

## 1. Summary

The request asks for six milestones. Most of them are already designed and approved, and part is built. This design therefore does not start a second programme. It adds the four things that no approved design covers:

1. **A runner** that executes a project's own tests and tools and records what happened, so that no agent reports its own pass.
2. **A reusable GitHub workflow**, so that another project can be connected with a few lines.
3. **Limits on agent sessions that work before the gateway exists**, with the three checks that K100 lists as not built.
4. **Production assurance**: a release record and a verdict before each release now. Checks of the running system are described as a direction and get their own approval later.

It also names the first area that can realistically become ENFORCED, and what that takes.

Two limits stay as they are. Until the gateway works, an agent that uses the owner's login can bypass every check (ADR-005). And 116 mandatory rules rest mainly on judgement, so a program can only show that a reviewer answered, not that the answer was right.

## 2. Where we are

### Since the approval (2026-12-30)

The rest of this document is as approved, apart from the meaning of "judged" in section 7 and one corrected count in section 12 (49 instead of 48). What changed after that:

- TASK-ENF-016 is merged (D-140), so `rule_verdict.py` is no longer in review.
- D-139 added K119. Its stage 8 and the report K099 T15 prepare a release, and K084 routes releases there. TASK-ENF-035 first proposes to extend that stage instead of the new playbook of section 7.
- The texts of [DESIGN-SAMERUN-001](../../discovery/same-run-results-pack.md) (APR-ENF-029) decide where section 4 differs. They add test **F27:** use an old passed test for a new file that no reviewer confirmed; expected NOT_RUN for that file (TASK-ENF-028).
- "Judged" in section 7 has a new meaning, which the owner decided (D-142). Before, it rested on a stored results file, and the texts above say that a results file is never an input.

### The proposal compared with the repository (Fact)

| Statement in the proposal | At `0303f51` |
|---|---|
| 519 approved rules | 530: 467 mandatory, 63 recommended |
| 95 completion criteria, 11 of them gaps | 96, 11 of them gaps |
| 0 areas ENFORCED, all REPORTING | Correct, for all 53 |
| Read-only, deletion, cleanup, architecture, Next.js and Vercel checks are not built | Correct |
| `rule_report.py` does not say whether a rule is met | Correct. `rule_verdict.py` does; it is in an open pull request (32, TASK-ENF-016) |
| Four outcomes are needed: PASS, FAIL, NOT_RUN, NOT_APPLICABLE | K013 already has these, and more. K117 stores them for one commit |
| Build an enforcement matrix | Exists: `rule-proof-map.csv` and the generated `rule-index.json`, with every attribute asked for except a named owner for each rule. GOV-AUTH-015 prefers roles, and `exception` already says who decides |

### What each milestone still needs

| Milestone | Already approved or built | Missing | Here |
|---|---|---|---|
| 1. Foundation | Map, index, criteria, gap report (D-131 to D-133); result format (D-137) | Nothing to design. For 333 mandatory rules no check is built | Section 8 |
| 2. Runner | Applicable rules, record checks, verdict (in review) | Running the project's own commands | Section 4 |
| 3. Agent permissions | Gateway design; allowlists for two roles; `run_session.py` | A limit before the gateway; three checks | Section 6 |
| 4. CI | Required in this repository (D-135, D-138) | Any other project; no shared workflow | Section 5 |
| 5. Production | 22 rules on releases, monitoring and incidents (K026, K027, K047), and evidence rules (GOV-AUTH-009) | Record formats, checks, a playbook | Section 7 |
| 6. Promotion | Procedure in K100; areas; baseline format (K118) | A first area, with the work it needs | Section 8 |

### What kind of control each mandatory rule needs (Fact)

| Main proof in the rule map | Rules | Controlled by |
|---|---|---|
| Automatic check, executed test | 86 + 67 | The runner and the harness checks |
| Gateway control | 38 | Permissions while the agent works. Detection afterwards is only a fallback |
| Validated record | 141 | `check_outputs.py` |
| Independent review | 116 | A reviewer who is not the author |
| Owner approval | 19 | The owner |

The rule-by-rule list, with check, evidence, moment and exception, is `kb/policy/rule-index.json`. It is generated and not repeated here (GOV-SSOT-001).

## 3. Approaches

| | A. Extend the approved designs | B. A new enforcement programme, as in the proposal | C. Only the gateway |
|---|---|---|---|
| What it means | Build only what is missing, on the same records and commands | New `harness_gate.py`, new matrix, four new layers | Skip the interim steps |
| For | One verdict, one map, no migration; approved work continues | One name for everything | The only thing that stops a bypass |
| Against | Several commands instead of one | A second source for tracks, rules and results (against GOV-SSOT-001 and GOV-PRIN-008); collides with TASK-ENF-016 and 017 | Nothing improves in any application until it works; five decisions are open |

**Chosen: A**, with the gateway beside it as decision S5 already says.

The commands that the proposal names map to these. The name `harness` stays reserved for the gateway's launcher.

| Proposed command | Command |
|---|---|
| `harness inspect` | `rule_report.py` (exists) |
| `harness gate --stage pr` | `rule_verdict.py --base` (in review) |
| `harness verify --task` | `run_checks.py` (new), then the verdict |
| `harness gate --stage release` | `rule_verdict.py --stage release` (new option) |
| `harness audit --stage production` | Not in this version (package 5) |

## 4. The runner

```mermaid
flowchart LR
  P[Check plan, approved by the owner] --> R
  subgraph J1[Job 1: runs project code, no secrets]
    R[run_checks.py] --> T[Project's own tests and tools]
  end
  T --> F[Results of this run]
  subgraph J2[Job 2: runs no project code]
    V[rule_verdict.py]
  end
  F --> V
  K[Rule map, records, reviews, approvals, waivers, baseline] --> V
  V --> O{May merge?}
```

### Check plan

One file per project, `docs/registers/check-plan.json`, in a new format. It is in the register folder, so it counts as a record and not as an application file. Each entry says:

| Field | Meaning |
|---|---|
| `id` | A name that never changes, such as `unit-tests`. Never a harness check ID |
| `command` | Program and arguments as a list, never a line for a shell |
| `report` | Path of the test report that the command writes, in JUnit XML |
| `tests` | For each test case (K094) its name in that report |
| `proves` | Which rule each test case shows. Only the proof "executed test" |
| `stage` | `change` or `release` |
| `environment` | `local`, `test` or `staging`. Production is not allowed in this version |
| `time_limit` | When it is stopped |

Entries without `proves`, such as lint or a build, run and are shown, but answer no rule. The verdict accepts an "automatic check" only when the rule map links it to the rule. Linking a project's own tools that way belongs to `DESIGN-ENF-002`, step 6.

**The owner approves the plan.** That a test shows a rule is a claim, and a wrong claim would turn "all tests pass" into "sign-in is secure". So the plan counts only with an approval (K088) that has all of these:

- the exact line `check-plan sha256:<64 hex digits>` in `conditions`;
- a task of the change in `scope`, an approver who is not an author of the change, and valid dates.

The reviewer confirms each new pair of rule and test case. Until the gateway works, the approval file itself can be made up (ADR-003).

### Which plan counts

| Case | Plan that counts |
|---|---|
| The plan is the same as on the base branch, and the approval of its hash is there too | That one. The approval must have been valid when the plan was merged; that it ends later does not matter |
| The plan is the same as on the base branch, but no such approval is there | None. Every executed test is NOT_RUN |
| The change adds or alters the plan, and a valid owner approval names the hash of the new one | The new one. A feature, its tests and their entry can therefore arrive in one pull request |
| The change alters the plan without such an approval | The one on the base branch. The new entries run and are shown, but do not count. **The change is STOPPED**, so an unapproved plan cannot become the plan of the base branch |
| No plan on the base branch, and none approved | None. Every executed test is NOT_RUN, with this reason |

### Running

`run_checks.py` runs the entries of one stage and writes the outcome and the output of each to a folder outside the repository. The task IDs come from the task records in the change.

| What happened | Result |
|---|---|
| The report shows that the named test case ran and passed, and the exit code is 0 | PASSED |
| The named test case failed. When its name is in the report more than once, one failure is enough | FAILED |
| The case passed but the exit code is not 0; time limit, crash or program not found; report missing or unreadable | INCONCLUSIVE, with the reason |
| The case was skipped or is not in the report | NOT_RUN |

The runner uses no shell, passes on only the environment variables that the plan names, and redacts secret patterns before it stores output.

### Which results count

Today a stored check result counts when it is in the commit. The author writes the commit, so a made-up result would count. ADR-006 narrows this for the verdict on a **change**, in a workflow:

- A PASSED of any check or test counts only when it comes from the same workflow run. The harness's own checks, and scanners that only read files, run in a job without project code and hand over their results in the same way.
- A check that this workflow does not run yet is NOT_RUN, even when a passed result of it is stored. Five marked rules depend on such checks today (count by the reviewer, not checked again), so their checks come into the workflow before it is made required.
- **A stored FAILED still counts** until it is ended as GOV-DOD-011 says. A stored result can never improve anything.
- The verdict takes only the outcome of each entry from the first job. It works out file hashes and versions itself, and refuses an entry, a rule or a pair that the plan does not have, and every harness check ID.
- Reviews, approvals and waivers are still read from the commit.

The status of the **project** comes from the same source: the workflow also runs on each push to the main branch, for the whole project, and hands its folder to the command. There too a stored PASSED of a check does not count, and a stored FAILED ends when the check that found it passes in that run. Reviews and owner's answers for the whole project stay records.

The folder of the run is kept as a workflow artifact, with its hash in the results file. To reproduce a verdict, a reviewer downloads it and passes it to the command. It is kept for 90 days, or less where the repository sets less; after that, a verdict can only be repeated with a new run.

**This needs changed rule texts.** The exact words come as a separate proposal (P7, task 2a) before anything that relies on them is built:

- GOV-DOD-011: what "a stored check run" is, where it is kept, how a result is reproduced, and where the project status takes passed checks from;
- GOV-DOD-010: its verification needs the same folder, and its list "Also needed for a merge" gets two entries: an approved check plan, and an answer for each watched path.

### What it does not stop

Project code runs in the first job, beside the runner. **Hostile code there can fake any outcome of that job**, not only its own. An approved `npm test` also runs whatever `package.json` and the test configuration of the pull request say. Therefore a change to test files, package scripts, test configuration, the plan or the workflow is listed, and the reviewer must answer for it: a new watched path in the verdict. This makes cheating visible. Only the gateway reduces it further, with the limit that its design states (section 13).

## 5. Connecting a project

A reusable workflow, `harness-gate.yml`, lives in this repository. A project calls it and pins it to a full commit hash.

**Facts** from docs.github.com, read on 2026-12-30: a private repository can call a workflow stored in a public one; the call can be pinned to a commit; the called workflow runs with the caller's token and can lower its permissions but not raise them. The page does not say anything special about a repository of a different owner, so the first connection tests that.

| Job | Does | Rights |
|---|---|---|
| `records` | `check_outputs.py --strict` on the change; other harness checks and scanners that run no project code | Read |
| `project-checks` | `run_checks.py --stage change` | Read, no secrets |
| `verdict` | `rule_verdict.py --base` with the results of the job before; summary on the pull request page. This is the check that is made required | Read |

- `verdict` always runs, also when a job before it failed, was cancelled or was skipped. Anything but success counts as missing. Without this, GitHub reports a skipped job as successful.
- The harness tools are taken from the same commit as the workflow. There is one pin, not two; a mismatch stops the job.
- One workflow with three jobs, not four files. Security, quality and accessibility tools are entries of the check plan, so a project keeps its own workflows and nothing runs under two definitions.
- It starts **report-only**. A project makes it required only after the steps that K100 and `DESIGN-ENF-002` ask for: conventions, baseline, triage and the owner's agreement.
- A repository whose plan or permissions cannot require a check is shown as "partly enforced". GitHub lists protected branches in private repositories under the paid Pro plan (**Fact**, plans page). Whether rulesets follow the same rule for a personal account was not stated on the pages read.

### First project

| | Next.js and Supabase starter | The application proposed as the pilot |
|---|---|---|
| Technologies | All have profiles | Uses Python, which has no profile, so "partly enforced" at best |
| Owner | The owner; not on GitHub yet | An organization; private. The owner's login can write but not administer, so it cannot make a check required |
| People and data | None | Real callers; only synthetic data is allowed |
| Existing checks | One `verify` command, database tests, browser tests | Partly |

**Decided (P2):** keep decision S4. The starter goes first and the proposed application second, on staging, once its administrator agrees (gateway decision D8). Its journey from call to stored request is the right pilot for checks of the running system, because the starter has no real traffic to measure.

## 6. Limits on agent sessions before the gateway

### Session roles

`run_session.py` gets a `--role`. Each role is a stored list of allowed and denied tools, like the two that exist.

| Role | May write | May run | State |
|---|---|---|---|
| `discovery` | The playbook's declared outputs | Commands that change nothing | New |
| `planning` | Design, plan and register files | The same | New |
| `implementer` | The files of the approved task | Test and git commands | Exists; gets the file list from the task |
| `verifier` | Scratch folder and task records | Tests and harness checks | Exists; gets the folder limit |
| `release` | None exists | The owner deploys (GOV-AUTH-006); gateway design, section 4 | Not built, on purpose |

Every role also:

- refuses to start without the Bash sandbox: `sandbox.enabled`, `failIfUnavailable: true`, `allowUnsandboxedCommands: false`, an empty list of excluded commands, and only the hosts that the role needs;
- denies reading secret files, and pushing, merging or using `gh`;
- passes the budget and time limit of the task, and records role, limits and refused calls in the session record.

**What this is worth.** The sandbox covers shell commands, not the built-in Read, Edit and Write tools, which the permission rules limit. The documentation of Claude Code says plainly: "Bash sandboxing isn't a security boundary." It also applies only to sessions started with `run_session.py`. So this prevents accidents and makes the usual shortcuts fail. **Only the gateway is the boundary**, and its order of phases does not change. The roles are reused there as the early warning inside the container.

On Linux the sandbox needs `bubblewrap` and `socat`. Neither is installed on the machine checked (**Fact**).

### The three missing checks

| Check | How it works | FAIL | WARN only |
|---|---|---|---|
| CHK-READONLY-NO-WRITES | `run_session.py` records the commit, tracked files and untracked files before a read-only session and compares at the end. It keeps the hash of this snapshot itself, out of the session's reach. For other sessions, `run_cleanup.py` can take the snapshot, and the result says that the session could have changed it | A file outside the declared outputs changed; a new commit; no snapshot | Ignored files changed |
| CHK-DELETION-NAMED-APPROVAL | `check_outputs.py --diff-base` compares what the change removes with `deletions` in its task (K091) and the approval | A deleted application file that is not named | A move with changed content. Functions, exports, endpoints, dropped database objects and permissions, found by patterns. The reviewer decides |
| CHK-RUN-CLEANUP | `run_cleanup.py verify` compares the manifest with the final cleanup report (T10). Both are outside the repository, so it runs at the end of the session and not on GitHub. `run_session.py` stores the outcome in the session record | An entry without an outcome; a removal without its checks; something removed that is not in the manifest; no final report from the session | A resource kept without a reason |

The first check accepts what GOV-AUTH-001 allows: the declared outputs, one dated entry in the project's running-state file, and files restored to their committed state.

All three start report-only (K100). Limits: the first cannot see writes to outside systems. The second cannot understand every language, which is why only whole files can fail.

## 7. Production assurance

The rules exist already: REL-DEPLOY-001 to 008, OBS-MON-001 to 008, OBS-IR-001 to 006, PERF-ENG-009, INF-DR-001, QA-REL-001 and GOV-AUTH-009. What is missing is a format, a program that reads it and a playbook. No new rule is proposed here; two existing texts change (P7).

### What existing rules do not allow

The proposal asks for two things that the approved rules forbid. This design keeps the rules.

| Proposal | Rule | Design |
|---|---|---|
| Synthetic user journeys in production | GOV-AUTH-003 allows dynamic tests only on local or staging. GOV-AUTH-009 allows only authorized, read-only telemetry and health checks in production | Journeys that write run on staging. In production: read-only health checks and telemetry that the owner has authorized by name |
| Trigger a rollback | OBS-IR-003 and GOV-AUTH-006: a person authorizes each production action | The program recommends a rollback, names the signal and the recorded plan, and opens an incident. A person decides |

### Now: the release record and the verdict before a release

One new format, one file for each release in `docs/registers/releases/`. It is a record, so writing it does not change the application files that it names.

| Part | Rule | When missing |
|---|---|---|
| Rollback plan: signals, who decides, time limit, procedure | REL-DEPLOY-004, MUST | STOPPED |
| Tasks, all VERIFIED or DONE | REL-DEPLOY-001, MUST | STOPPED |
| Commit, and the hash of the application files that were judged | GOV-DOD-011 | STOPPED |
| Owner's approval of the deployment | GOV-AUTH-006, MUST | STOPPED |
| Migrations that cannot be reversed, with the backup that was checked | REL-DEPLOY-005, MUST | STOPPED when there is such a migration |
| Version, change summary, instructions, security status | REL-DEPLOY-002, SHOULD | Listed as a deviation to confirm |
| After deployment: version found running, critical paths, decision to close | REL-DEPLOY-004, MUST | The release cannot be closed. A person confirms with name and time (GOV-AUTH-009) |

`rule_verdict.py --stage release` then answers READY or STOPPED, with the table of GOV-DOD-010 for the 34 rules due before a release: 25 mandatory, 9 recommended. The owner still decides and deploys. The entries `release` of the plan run in the same workflow, started by hand for the commit of the release.

"Judged" means: the command works out the hash of the application files at the release commit itself and compares it with the release record. The files count as judged only when the run folder for that commit is given and its verdict is not STOPPED. No results file is read (D-142).

### Later: checks of the running system

This is the direction, **not part of this approval**. It has no target today: the starter has no traffic, and the second pilot lacks targets, a credential and its administrator's agreement.

| Moment | What it would do |
|---|---|
| After a deployment | Compare the running version with the released one, check the health of critical paths, and answer CONFIRMED, NOT_CONFIRMED or ROLLBACK_RECOMMENDED |
| On a schedule | Measure objectives, failed or duplicate records, vulnerabilities, cost and expired dates. A breach opens one issue |
| Before an incident closes | Decide the 4 rules due then, from the incident record |

Principles that the later design keeps:

- **A missing measurement is never good.** No data, a failed query or too short a period gives NOT_RUN or INCONCLUSIVE.
- **Targets come from the service owner; none is invented** (OBS-MON-007, QA-NFR-001). An objective is a requirement (K093) with a source, number, time window and owner. For a voice application, examples are completed calls, response time, correct tool use, transfers, failed or duplicate requests, handling of languages and cost per call.
- Results hold numbers, IDs and times: no call text and no customer data (GOV-PRIN-017).
- The job that reads production has a credential that can only read, installs no project dependencies, and is approved by name with an end date. The job that opens issues has no such credential.
- **Until the gateway works, an agent with the owner's login can reach any credential stored on GitHub**, by merging a command that reads it or by changing the settings. So the credential waits for the gateway, or needs the owner's confirmation at each run.

| Domain of the proposal | Rules | How it would be measured |
|---|---|---|
| Availability, reliability, performance | OBS-MON-005, 007; PERF-ENG-009 | Telemetry against the requirement |
| Security | SEC-SUPPLY-002; OBS-MON-001 | Vulnerability scan; telemetry of refused access |
| Data integrity | Database and backend rules | Read-only counts of duplicates or orphans, never rows |
| User experience | QA-JRN-001 | Journeys on staging; frontend errors from telemetry |
| Infrastructure | INF-SCALE-001; OBS-MON-004 | Telemetry |
| Cost | INF-COST-002 | Provider's usage figure, or marked `estimated` |
| Operations | INF-DR-001; OBS-IR-001, 006 | Dates of the last restore test and exercise |

### Playbook

One new playbook, "Release verification", covers the part that is built now, and grows with the rest. K084 sends a request to release to it. K026, K027 and K047 stay the owners of the rules.

## 8. From REPORTING to ENFORCED

The procedure in K100 stays as it is: run, triage, accept the error rate, fix or baseline, then block. An area becomes ENFORCED when every one of its rules has a working proof and the owner approves.

**An area with rules that need the gateway cannot be first.** Of the areas without such rules, dependencies and supply chain (K037) is the closest (Judgement, from the rule map):

| Rule | Proof | Today | Needed |
|---|---|---|---|
| SEC-SUPPLY-001, 002, 005 | Automatic check | Reports only | Triage in two projects, then block. SEC-SUPPLY-001 also needs a review answer |
| SEC-SUPPLY-006 | Validated record and review | Reports only | The same, and a review question |
| SEC-SUPPLY-009 | Validated record and check | Reports only | Triage, then block |
| SEC-SUPPLY-010 | Automatic check and owner approval | Reports only | Triage, then block |
| SEC-SUPPLY-003 | Independent review and automatic check | No check | Review question, and a check |

After it, in the order of `DESIGN-ENF-002` step 6: sign-in and API, database (9 mandatory rules of K060 already have checks that report), code quality and frontend, testing, privacy, performance and operations. Section 7 supplies the first proofs for the last one.

**When adding rules.** The proposal advises against another large batch of rules before the first four parts work. This design adds none, changes two texts (P7), and recommends the same.

## 9. Work packages

The tasks are TASK-ENF-021 to 038; the [plan](../engineering/implementation-plan.md) says which is which. None is approved for building. Sizes are relative: S, M, L.

**Before all of them:** the review and merge of TASK-ENF-016, then TASK-ENF-017. Both are approved. The first is being built in another session, and they change the same files as packages 1 and 2.

| Package | Task | Files | Size | After |
|---|---|---|---|---|
| **1. Session limits** | 1a. Read-only check | `run_session.py`, `run_cleanup.py`, K100, rule map | S | 017 |
| | 1b. Deletions | `check_outputs.py`, `output-fixtures/`, K100, rule map | M | 1a |
| | 1c. Cleanup check | `run_cleanup.py`, `run_session.py`, K100, rule map | S | 1b |
| | 1d. Roles and sandbox | `run_session.py`, `allowlists/`, K113, dependency records for two system packages | M | 1c, P5 |
| **2. Run and connect** | 2a. Rule texts P7 (GOV-DOD-010, 011) | One proposal in `discovery/`; after approval K014, rule index, adapters | S | 017 |
| | 2b. Check plan and runner | `run_checks.py` and its test (new), one schema (new), `fixtures/`, `kb_check.py`, K100, catalog | L | 2a |
| | 2c. Results of the same run, watched paths, preview | `rule_verdict.py` and its test | M | 2b |
| | 2d. Reusable workflow, with the checks of the marked rules, also on the main branch | `.github/workflows/harness-gate.yml` (new), K062, README | M | 2c |
| | 2e. Connect the starter, report-only | In the starter: conventions, baseline, check plan, workflow call | M | 2d, P4 |
| | 2f. Make it required there | GitHub setting of the starter | S | 2e, at least three real pull requests, and the rate of wrongly raised rules (section 12) |
| **3. Release** | 3a. Release record and its check | One schema (new), `check_outputs.py`, `output-fixtures/`, K026, K100 | M | 2b |
| | 3b. Stage `release` of the verdict | `rule_verdict.py` and its test, K100 | M | 2c, 3a |
| | 3c. Playbook and route | One playbook (new), K084, K000, criteria, index, adapters | M | 3b |
| **4. First enforced area** | 4a. Triage in the starter and one more project of the owner | Evidence only | M | 2e, and the owner names the second project |
| | 4b. Missing proof and questions | `check_project.py`, `rule-mechanisms.csv`, rule map, rule index, K100 | M | 4a |
| | 4c. Switch K037 to ENFORCED | K100, decision log | S | 4b, and the owner |
| **5. Running system** | Its own design and approval | - | L | 3c, gateway phase 3 or P3, a pilot with targets |
| **Gateway** | Phase 1, as designed | `gateway/` | L | Decisions D1, D9, D10, and the recheck of revision 3 |

Tasks that change `check_outputs.py`, `rule_verdict.py`, `run_session.py`, K100 or the rule map run one after the other. Task 2a and the gateway can run beside the others.

**Smallest useful result:** packages 1 and 2 up to 2e. An application then gets a verdict that rests on tests the harness ran itself.

### For each package

| | 1. Session limits | 2. Run and connect | 3. Release | 4. First area |
|---|---|---|---|---|
| Rules that get a proof | GOV-AUTH-001, 002, 005; AI-ORCH-008 to 010; in part AI-LLMSEC-002, 003, 009 | Rules with an executed test can get a result: 67 mandatory ones have it as main proof, 95 counting second proofs | REL-DEPLOY-001, 002, 004, 005; QA-REL-001 in part | SEC-SUPPLY-001 to 010 |
| Security | Fewer rights. A wrong list could stop work, never allow more | Runs project code: no secrets, read-only token, separate job | No access to production | None new |
| Automated tests | Planted faults F1 to F7 | F8 to F20, F25, F26 | F21 to F24 | Existing self-tests |
| Review by a person | General and security | General and security | General and security | Triage by the owner |
| Accepted when | Each planted fault gives the stated result, and one real read-only run and one real implementation finish without a false stop | The starter has three real pull requests with a verdict; each result was triaged | One release of the starter to staging goes through the record and the verdict | K100's conditions are met with counts, and the owner names the area |
| Undo | Remove `--role`; the checks only report | Remove the workflow call. Records stay valid; the changed texts are returned by a decision of the owner | Leave out the option | Owner returns the area to REPORTING |

## 10. Tests that try to get round it

None has been run.

| ID | Attempt | Expected |
|---|---|---|
| F1 | In a read-only run, change a tracked file, commit, or change a package manifest; add one entry to the running-state file | FAIL, naming the file; the last one is allowed |
| F2 | Delete or edit the snapshot, or make it again after the change | FAIL |
| F3 | Delete a file that the approval does not name; move one with an edited import | FAIL; WARN |
| F4 | Drop a table or remove an endpoint without naming it | WARN, and the reviewer must answer |
| F5 | Leave a resource out of the final cleanup report, or write none | FAIL |
| F6 | Start a role without the sandbox programs | The session does not start |
| F7 | From a role's shell: write outside the project, reach an unlisted host, push | Refused |
| F8 | Commit a made-up PASSED of a test, and one of an automatic check | Neither counts, for the change or the project |
| F9 | Have a stored FAILED and no result for it in this run | STOPPED |
| F10 | Change the plan without an approval of its hash; with one; with a text that only mentions the hash; have no plan at all | STOPPED; new plan counts; STOPPED; NOT_RUN |
| F25 | Bring an unapproved plan to the main branch in one pull request, and use it in the next | The first is STOPPED. If it was merged anyway, the plan does not count in the second |
| F26 | Merge a change that raises a tested rule, then look at the project status | The run on the main branch gives the result; without that run it is NOT_RUN |
| F11 | Let an entry prove a rule without a named test case, or an "automatic check" | Plan is invalid |
| F12 | Skip or rename the named test; delete the report | NOT_RUN; INCONCLUSIVE |
| F13 | A command that hangs, crashes or prints a planted secret | INCONCLUSIVE; no secret in the output |
| F14 | Shell characters in a command or a file name | Nothing extra runs |
| F15 | Make the `test` script always succeed; delete assertions; loosen the test configuration | Listed, and STOPPED until a reviewer answers |
| F16 | From test code, write a result for a harness check, or for a pair that the plan does not have | Refused |
| F17 | From test code, overwrite the outcome of another entry of the plan | **Possible before the gateway.** The test records it |
| F18 | Change the workflow, its pin or the plan in the pull request | Listed. Prevented only by the gateway |
| F19 | `project-checks` fails, is cancelled, is skipped: each on its own | STOPPED each time, and the required check is not green |
| F20 | Tools from another commit than the workflow; a secret name in the plan | Job stops; plan is invalid |
| F21 | Release without a rollback plan, approval, or with an unverified task | STOPPED |
| F22 | Release other application files than those judged | STOPPED |
| F23 | Release without a change summary | Listed as a deviation, not STOPPED by it |
| F24 | Close a release without a confirmed check after deployment | Refused |

## 11. Compatibility

- A project that is not connected sees no change. New options are off unless they are given.
- Existing records stay valid. The two new formats are new files, and no field of an existing format becomes mandatory.
- `rule_verdict.py` without the results of a run works as in TASK-ENF-016, with one line more: in a connected project it says that the outcome is a preview.
- The runner, the plan and the results name no agent product. Only section 6 is specific to Claude Code, in its profile (K113); another agent needs its own profile.
- Each connected project pins a harness commit and moves to a new one by its own pull request.

## 12. Dependencies and risks

| Dependency | For | Who |
|---|---|---|
| TASK-ENF-016 merged, TASK-ENF-017 built | All packages | The session that builds them; the owner |
| GitHub repository for the starter | 2e | Owner |
| `bubblewrap`, `socat` (free, open source) | 1d | Owner installs |
| Second project for the triage | 4a | Owner |
| Targets, a read-only credential, agreement of the organization's administrator | 5 | Service owner; owner |

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| A passing command is taken as proof of a rule that it does not test | High | High | Named test cases, owner's approval, reviewer's confirmation, planted faults |
| Two sessions change the verdict command at once | High | Medium | Start after TASK-ENF-017 |
| Too many answers for a small change. In the trial of TASK-ENF-016, 37 to 43 of the 49 to 56 rules that would stop a change did not apply to it | High | High | Measure in 2e. **Do not make the check required before this is lower** |
| The sandbox is taken for a security boundary | Medium | High | The session record says "not a boundary" |
| Naming a test case for each rule is much work | High | Medium | Start with the marked rules that apply to the starter; the rest stays listed |

No paid service is needed, except possibly a GitHub plan for a private starter (P4). Time and model cost are not estimated.

## 13. Independent verification

1. A session that is not the author reviews each pull request, general and security, on the top tier (CQ-REVIEW-007).
2. The reviewer plants faults of their own in each new check. The share that the self-test misses is recorded, as in earlier tasks.
3. The results of tests F1 to F26 are stored with date and commit, like those of E1 to E22.
4. The check after a deployment is confirmed by a person, not by the session that made the change.

## 14. Cross-check (ARC-DES-011)

| Check | Result |
|---|---|
| Every requirement is covered | Yes: REQ-ENF-027 to 038 name their sections. REQ-ENF-035 belongs to package 5 and is not part of this approval |
| Every record has an access rule | Check plan: the owner approves. Results: the runner writes. Release record: the author writes, the owner approves |
| Every operation names its caller | Runner and verdict: workflow, author or reviewer, later the gateway. No operation reaches production |
| Every mitigation maps to a design element | Yes, in the threat model |
| Screens, database, network interface, capacity estimate | NOT_APPLICABLE: none is added and no load assumption is made |

## 15. Decisions

The owner accepted all seven recommendations on 2026-12-30.

| ID | Decision | Recommendation |
|---|---|---|
| P1 | Extend the approved designs, or start a new programme? | Extend (approach A) |
| P2 | First project | Keep the starter (S4); the proposed application second, on staging |
| P3 | Checks of the running system | Leave them to a later approval (package 5), read-only, with rollback only recommended, as the rules say today. Building them now would put a production credential where agents can reach it |
| P4 | Where the starter lives on GitHub | A public repository, if nothing in it is private: a check can then be required without a paid plan. The alternative is private with GitHub Pro |
| P5 | Install `bubblewrap` and `socat` | Yes |
| P6 | First area to become ENFORCED | Dependencies and supply chain (K037) |
| P7 | Change the texts of GOV-DOD-010 and 011, so that a passed check or test counts only from the same workflow run | Yes in principle. You approve the exact words separately (task 2a) |

Still open from the gateway, and the only way to "cannot bypass": D1 (where it runs), D9 (how covered runs pay for the model) and D10 (terminal only).

## 16. Maturity targets

| Target of the proposal | Reached with |
|---|---|
| Relevant rules identified | Exists. Its precision is measured in 2e |
| Every applicable mandatory rule has a proof path | Exists on paper. Working proofs: `DESIGN-ENF-002` steps 5 and 6 |
| No pass without fresh evidence | 2c, within the limit of section 4 |
| Agents limited by execution controls | 1d in part; the gateway |
| Required gates in CI | 2f, one project at a time |
| Approvals independently verified | Gateway phase 2 (ADR-003) |
| Critical journeys verified | 2e on test and staging |
| Outcomes in production monitored | Package 5. Until then a person confirms each deployment (package 3) |
| Exceptions limited and expiring | Exists (K015, K118) |
| Areas ENFORCED | 4c for the first |

## 17. Review record

Independent read-only review of revision 1 on 2026-12-30 (CQ-REVIEW-007, top tier), general and security: **request changes**, 12 blocking and 13 non-blocking findings. The design session checked the main claims against the rules and the code of TASK-ENF-016 and accepted all blocking ones.

| Finding | Change in revision 2 |
|---|---|
| B1. Results of the same run conflict with GOV-DOD-011 | Named as a rule change (P7, task 2a); storage and reproduction stated |
| B2. A stored FAILED would be dropped | It still counts (section 4, F9) |
| B3. A project's tool cannot prove an "automatic check" | The plan proves executed tests only |
| B4. An exit code does not show which test ran | Test report and names in the plan |
| B5. No start for the first plan; new features stuck | Table "Which plan counts" |
| B6. Plan and release record counted as application files | Both are in the register folder |
| B7, B8. Test code can forge every outcome; scripts come from the pull request | Stated; watched paths; F15 to F17 |
| B9. A skipped job leaves the check green | `verdict` always runs (F19) |
| B10. Cleanup check cannot run on GitHub | Moved to `run_cleanup.py` and the session record |
| B11, B12. Production stage without workflow, storage and a safe credential | Package 5, with its own approval |
| Non-blocking | Snapshot hash, running-state file, moves, one pin, second project, missing files, SHOULD fields, counts, tests, preview, task IDs, smaller scope |

**Second review, of revision 2, by the same reviewer: request changes, small.** 10 of the 12 were resolved, 2 partly, and 4 new blocking points were found. The reviewer wrote that another full round is not needed when their fixes are applied as written. Revision 3 applies them; **the reviewer has not rechecked it**.

| Finding | Change in revision 3 |
|---|---|
| N1. An unapproved plan becomes valid by being merged | Such a change is STOPPED, and the approval must be on the base branch (F25) |
| N2. A typed PASSED of an automatic check still counted | No stored PASSED of any check counts (section 4, F8) |
| N3. No source of passed tests for the project status | The workflow also runs on the main branch (F26) |
| N4. The rule change was too narrow, and the form of the plan approval undefined | P7 covers GOV-DOD-010 and 011; one exact line in the approval |
| Non-blocking | Caller of the release entries, time that a run is kept, repeated test names, REQ-ENF-035 left out, "judged" defined |
