# Implementation Plan: Harness Gateway

## Gate 1: design approval

**Granted** on 2026-12-29 for `DESIGN-GW-001`, until 2027-01-31 ([APR-GW-001](../../discovery/registers/approvals/APR-GW-001.json)). It covers [requirements](../qa/requirements-traceability.md) REQ-GW-001 to 019, the [design](../design/harness-gateway.md) revision 3, the [threat model](../security/threat-model-harness-gateway.md) 0.3, and ADR-001 to ADR-004. First project: the harness repository. Security level: ASVS L2.

It does not allow building, installing, changing GitHub settings, creating an App, removing credentials, spending money or changing KB rules.

ADR-002 (where the gateway runs) and ADR-003 (identities and approvals) stay PROPOSED: their decisions D1 and D2 are still the owner's to make, before phases 1 and 2.

## Phase 0

Tasks 1 to 4 were approved on 2026-12-29, until 2027-01-15 ([APR-GW-002](../../discovery/registers/approvals/APR-GW-002.json)). On 2026-12-29 tasks 2 to 4 were verified. Task 1 is merged but not complete: one criterion was not met. The owner accepted that, and the waiver still needs its dates. Details are in the task records.

**Objective:** changes reach `main` of the harness repository only through a pull request whose KB check passed, and the owner knows what access agents have today. It is useful even if no later phase is built.

| Order | Task | What changes | Kind |
|---|---|---|---|
| 1 | [TASK-GW-001](../../discovery/registers/tasks/TASK-GW-001.json) Publish the design set without machine and account details | Documents, one pull request | Documents |
| 2 | [TASK-GW-002](../../discovery/registers/tasks/TASK-GW-002.json) Correct the merge instructions | README, one skill step, one workflow comment | Documents |
| 3 | [TASK-GW-003](../../discovery/registers/tasks/TASK-GW-003.json) Protect `main` | One GitHub ruleset | Setting |
| any time | [TASK-GW-004](../../discovery/registers/tasks/TASK-GW-004.json) List reachable credentials | Nothing; a private list | Read-only |

Critical path: 1, 2, 3. Task 4 shares no files with the others and can run beside them. Everything is effort S, except task 4 (M). No dates are set.

**What changes for the owner after task 3:** work can no longer be merged locally and pushed to `main`. Every change, from any session, goes through a pull request.

**Done when** all acceptance criteria are met with recorded evidence, a session that did not write the change has reviewed it, and the owner has accepted it.

## Open items

| Item | Blocks | Who |
|---|---|---|
| Recheck of design revision 3 by the reviewer | Nothing in phase 0; needed before phase 1 is planned | Reviewer session |
| D1, D9, D10 (place, model payment, terminal) | Phase 1 | Owner |
| D2, D5 (approvals and access, register rule) | Phases 2 and 3 | Owner |
| D6, D7 (retention, limits) | End of phase 3; after phase 1 measurements | Owner |
| ASVS IDs for the security requirements | Planning of phase 1 | Planning session |

## Risks in phase 0

| Risk | Likelihood | Impact | Mitigation | If it happens |
|---|---|---|---|---|
| Machine and account details become public | Medium | High | Task 1 before any push; search of all pushed commits | Treat them as known; bring the credential changes forward |
| GitHub Actions is down and nothing can merge | Low | Medium | None needed beforehand | Owner switches the ruleset off, merges and switches it on |
| Another session still merges to its local `main` | Medium | Low | Task 2 first | Move the commits to a branch and open a pull request |
| A decision placeholder reaches `main`, because pull requests only warn about it | Medium | Low | Instruction in task 2 | The check on `main` fails; assign the ID in a new pull request |
| The ruleset is mistaken for full enforcement | Medium | Medium | Task 3 and the report say that an administrator's login can switch it off | Phase 3 closes it |

GitHub's documentation confirms one assumption that was open when the design was approved: an App can ask for a token with fewer permissions than it holds.

# Implementation Plan: Every Rule Has a Proof

**Design approved** on 2026-12-29 for `DESIGN-ENF-001`, until 2027-01-31 ([APR-ENF-001](../../discovery/registers/approvals/APR-ENF-001.json)). It covers the [design](../design/rule-enforcement.md) revision 3 and decisions E1 to E4. Tasks 1 and 2 were approved for building on 2026-12-29, until 2027-01-31 ([APR-ENF-002](../../discovery/registers/approvals/APR-ENF-002.json)). Task 3 was approved for building on the same day, until the same date ([APR-ENF-007](../../discovery/registers/approvals/APR-ENF-007.json)). The current state is in the task records.

| Order | Task | What changes | Effort |
|---|---|---|---|
| 1 | [TASK-ENF-001](../../discovery/registers/tasks/TASK-ENF-001.json) Map in the knowledge base, with a blocking check (step A) | `kb/policy/`, `kb_check.py`, K100 | M |
| any time | [TASK-ENF-002](../../discovery/registers/tasks/TASK-ENF-002.json) Draft the exact rule changes for E1 to E3 (step A) | One proposal in `discovery/`; no rule | L |
| 2 | [TASK-ENF-003](../../discovery/registers/tasks/TASK-ENF-003.json) Report per project (step B) | One read-only command | M |
| after TASK-ENF-002 | [TASK-ENF-004](../../discovery/registers/tasks/TASK-ENF-004.json) Apply the approved wording for E1 to E3 (approved until 2027-01-31, [APR-ENF-005](../../discovery/registers/approvals/APR-ENF-005.json)) | Two rules, K058, K084 step, K100, rule map | M |
| after TASK-ENF-003 | [TASK-ENF-005](../../discovery/registers/tasks/TASK-ENF-005.json) Attach the report to each application change (approved until 2027-01-31, [APR-ENF-009](../../discovery/registers/approvals/APR-ENF-009.json)) | One rule, K082, K084, K099, K100, rule map | S |
| after TASK-ENF-005 | [TASK-ENF-006](../../discovery/registers/tasks/TASK-ENF-006.json) Warn when a change has no usable report (approved until 2027-01-31, [APR-ENF-011](../../discovery/registers/approvals/APR-ENF-011.json)) | `check_outputs.py`, GitHub workflow, K100, K082, rule map | M |
| after TASK-ENF-006 | [TASK-ENF-007](../../discovery/registers/tasks/TASK-ENF-007.json) Fewer false warnings, and a line for outdated project instructions (approved until 2027-01-31, [APR-ENF-013](../../discovery/registers/approvals/APR-ENF-013.json)) | `check_outputs.py`, `rule_report.py`, `gen_adapters.py`, K100 | S |
| after TASK-ENF-007 | [TASK-ENF-008](../../discovery/registers/tasks/TASK-ENF-008.json) A results sheet in the report, and shorter lists (approved until 2027-01-31, [APR-ENF-013](../../discovery/registers/approvals/APR-ENF-013.json)) | `rule_report.py`, K014, K082, K099, K100 | M |
| after TASK-ENF-010 | [TASK-ENF-018](../../discovery/registers/tasks/TASK-ENF-018.json) Failing record checks stop a merge here (step C; approved until 2027-01-31, [APR-ENF-022](../../discovery/registers/approvals/APR-ENF-022.json)) | `check_outputs.py`, GitHub workflow, K100 | S |
| after TASK-ENF-018 | [TASK-ENF-019](../../discovery/registers/tasks/TASK-ENF-019.json) A missing or outdated report stops a merge here (step C; same approval) | `check_outputs.py`, GitHub workflow, K100 | M |

TASK-ENF-001, TASK-ENF-004 and TASK-ENF-003 change some of the same files, so they run one after the other, in that order. TASK-ENF-002 comes before TASK-ENF-004, which edits its proposal. Each is one pull request. No dates are set.

**Done when** all acceptance criteria are met with recorded evidence, a session that did not write the change has reviewed it, and the owner has accepted it. After task 3 the owner can see what is missing in a project. Nothing blocks an app yet: that starts with steps C to F of the design.

| Risk | Likelihood | Impact | Mitigation | If it happens |
|---|---|---|---|---|
| The report is mistaken for enforcement | Medium | High | It says "partly enforced" and lists what is missing | Correct the wording; nothing depends on it |
| The new check stops unrelated rule work | Medium | Low | Its message says which field to fill in | Add the row, or revert the check |
| The 43 pass conditions turn out vague | Medium | Medium | Drafted and reviewed before any rule changes | Leave those rules as assessments |

# Implementation Plan: Complete Standards Enforcement

**Design approved** on 2026-12-30 for `DESIGN-ENF-002`, until 2027-01-31 ([APR-ENF-014](../../discovery/registers/approvals/APR-ENF-014.json)): the [design](../design/complete-standards-enforcement.md) revision 3, decisions S1 to S5, REQ-ENF-011 to 026, the [threat model](../security/threat-model-standards-enforcement.md) with ASVS L2, and [ADR-005](../architecture/decisions/ADR-005-where-the-verdict-counts.md).

TASK-ENF-009, 010, 011 and 013 to 017 were approved for building on 2026-12-30, until 2027-01-31 ([APR-ENF-020](../../discovery/registers/approvals/APR-ENF-020.json)). 015, 016 and 017 waited for the texts of 013, which the owner approved on the same day ([APR-ENF-023](../../discovery/registers/approvals/APR-ENF-023.json)). The current state is in the task records. Steps 4 to 8 of the design are not planned yet.

| Task | What changes | Step | Effort | After | Kind |
|---|---|---|---|---|---|
| [TASK-ENF-009](../../discovery/registers/tasks/TASK-ENF-009.json) Recommended rules in the map | Rule map, `kb_check.py`, `rule_report.py` | 1 | M | 008 | Sequential |
| [TASK-ENF-010](../../discovery/registers/tasks/TASK-ENF-010.json) Index of every rule and criterion | One generator, one blocking knowledge base check | 1 | L | 009 | Sequential |
| [TASK-ENF-011](../../discovery/registers/tasks/TASK-ENF-011.json) Enforcement report | One option, one data file | 1 | S | 010 | Sequential |
| [TASK-ENF-012](../../discovery/registers/tasks/TASK-ENF-012.json) Draft convention and internationalization texts | One proposal; no rule | 2 | M | - | **Parallel** |
| [TASK-ENF-013](../../discovery/registers/tasks/TASK-ENF-013.json) Draft verdict and baseline texts | One proposal; no rule | 3 | M | 008 | **Parallel** with 009 to 012 |
| [TASK-ENF-014](../../discovery/registers/tasks/TASK-ENF-014.json) Apply convention texts, check the record | Standards, profiles, schema, report-only check | 2 | L | 010, 012 and approval of its texts | Sequential |
| [TASK-ENF-015](../../discovery/registers/tasks/TASK-ENF-015.json) Apply verdict texts and formats | Completion rules, two schemas | 3 | M | 010, 013, 014 and approval of its texts | Sequential |
| [TASK-ENF-016](../../discovery/registers/tasks/TASK-ENF-016.json) Compute change result and project status | One report-only command | 3 | L | 015 | Sequential |
| [TASK-ENF-017](../../discovery/registers/tasks/TASK-ENF-017.json) Baseline | The same command, K080 step | 3 | M | 016 | Sequential |

**Critical path:** 008, 009, 010, 014, 015, 016, 017. TASK-ENF-012 and 013 decide how fast it goes, because their texts need the owner's approval. TASK-ENF-011 is off the path.

**Shared files.** 009, 010, 014 and 015 all change the rule map, `kb_check.py` or K100, so they never run at the same time. Drafts 012 and 013 write only their own proposal. Every task also adds to the plan, the requirements and the decision log; that is merged by hand.

**Smallest useful result:** 009 to 011. Every rule is then accounted for, no new mandatory rule gets in without a mechanism, and the report shows the gaps.

| Milestone | Tasks | Done when |
|---|---|---|
| Everything accounted for | 009, 010, 011 | The report's totals equal the index, and removing any entry fails the check |
| Conventions defined | 012, 014 | The approved texts are in the knowledge base, and a trial record for the starter is complete |
| Verdict available | 013, 015, 016, 017 | The bypass tests named in the tasks have run, with their results stored |

For each, all acceptance criteria are met with recorded evidence, a session that did not write the change has reviewed it, and the owner has accepted it. **After these milestones nothing blocks an application yet**: that starts with step 4.

**Step 4:** the [plan for the first application](../../discovery/step-4-starter-plan.md) has part A approved (APR-ENF-030, until 31 January 2027); parts B and C are not. It adds [TASK-ENF-039](../../discovery/registers/tasks/TASK-ENF-039.json) before TASK-ENF-031. The assessment and the trial are done ([report](../../discovery/registers/evidence/TASK-ENF-039-trial.md)); the owner approved the conventions record, the known problems and two fixes (D-146). The branch of the starter is not merged. It does not contain `docs/registers/baseline.json`; adding that file connects the starter, needs an approval of its own and is part B.

| Needed | For | Who | Can work go on without it? |
|---|---|---|---|
| TASK-ENF-007 and 008 merged | 009, 013 | The session that builds them | Yes: 012 |
| Approval to build each task | Given on 2026-12-30 ([APR-ENF-020](../../discovery/registers/approvals/APR-ENF-020.json)) | Owner | - |
| Approval of the rule texts | 014: given on 2026-12-30 ([APR-ENF-016](../../discovery/registers/approvals/APR-ENF-016.json)). 015, 016 and 017: given on 2026-12-30 ([APR-ENF-023](../../discovery/registers/approvals/APR-ENF-023.json)) | Owner | - |
| Gateway decisions D1, D9, D10 | Gateway phase 1, which decision S5 starts beside step 1 | Owner | Yes: all tasks here |
| GitHub repository for the starter, and whether its plan can block merges | Step 4 | Owner | Yes: all tasks here |

| Risk | Likelihood | Impact | Mitigation | If it happens |
|---|---|---|---|---|
| The verdict says that something passes when it does not | Medium | High | Report-only; planted faults; a reviewer who looks for that first | Keep it report-only; correct and repeat the tests |
| New duties make small changes slow | High | Medium | Drafts show the effect on past changes; LIGHT stays short | Narrow the decided rules, with the owner's approval |
| Two sessions edit the same files | High | Medium | The order above; look at the other branches before each start | Merge one, then redo the other on top |
| The report is mistaken for enforcement | Medium | High | It says "partly enforced" and what is missing | Correct the wording |
| A trigger is too narrow and hides a rule | Medium | High | Row-by-row review in 009 | Add the trigger and check past changes again |
| The approval expires before the work is done | Medium | Low | Milestones can stop after each task | Ask for a new date |

No cost beyond model use, no new dependency, no personal data and no outside service are planned.

# Implementation Plan: Check Runs, Session Limits and Production Assurance

**Design approved** on 2026-12-30 for `DESIGN-ENF-003`, until 2027-01-31 ([APR-ENF-027](../../discovery/registers/approvals/APR-ENF-027.json)): the [design](../design/check-runs-and-production-assurance.md) revision 3, decisions P1 to P7, REQ-ENF-027 to 038 without 035, the [threat model](../security/threat-model-check-runs-and-production.md) with ASVS L2 and risks R4 to R6, and [ADR-006](../architecture/decisions/ADR-006-results-from-the-same-run.md).

The [rule texts](../../discovery/same-run-results-pack.md) of TASK-ENF-025 are approved (APR-ENF-029) and applied by TASK-ENF-026 (APR-ENF-032); TASK-ENF-040 applies the order of connecting a project (APR-ENF-035); TASK-ENF-042 applies the texts for known problems that a check cannot show and for "does not apply" (APR-ENF-042), and TASK-ENF-043 makes both clearer (APR-ENF-045). TASK-ENF-027 builds the check plan and the runner (APR-ENF-041). The task records give their state. **No other task of these packages is approved for building.** TASK-ENF-030 waits for the owner, with the [check of the starter](../../discovery/registers/evidence/TASK-ENF-030-starter-check.md). Package 5 (checks of the running system) and the gateway are not planned here.

| Task | Package | Priority | Effort | After | Also needs | Kind |
|---|---|---|---|---|---|---|
| [TASK-ENF-021](../../discovery/registers/tasks/TASK-ENF-021.json) Notice changes made by a read-only session | 1 | P1 | S | 017 | - | Sequential |
| [TASK-ENF-022](../../discovery/registers/tasks/TASK-ENF-022.json) Compare deletions with the approval | 1 | P1 | M | 021 | - | Sequential |
| [TASK-ENF-023](../../discovery/registers/tasks/TASK-ENF-023.json) Compare a run's resources with its cleanup report | 1 | P2 | S | 022 | - | Sequential |
| [TASK-ENF-024](../../discovery/registers/tasks/TASK-ENF-024.json) Session roles with a sandbox | 1 | P1 | M | 023 | P5: two programs installed | Sequential |
| [TASK-ENF-025](../../discovery/registers/tasks/TASK-ENF-025.json) Draft the rule texts for results of the same run | 2 | P0 | S | - | - | **Parallel, can start first** |
| [TASK-ENF-026](../../discovery/registers/tasks/TASK-ENF-026.json) Apply the approved rule texts | 2 | P0 | S | 025, 017 | Approved (APR-ENF-032) | Sequential |
| [TASK-ENF-027](../../discovery/registers/tasks/TASK-ENF-027.json) Check plan and runner | 2 | P0 | L | 026 | Approved (APR-ENF-041, 047) | Sequential |
| [TASK-ENF-028](../../discovery/registers/tasks/TASK-ENF-028.json) Verdict from the results of the same run | 2 | P0 | M | 027, 040, 042, 043 | Approved (APR-ENF-049, 050) | Sequential |
| [TASK-ENF-040](../../discovery/registers/tasks/TASK-ENF-040.json) Exception for the first status, and the order of connecting | 2 | P0 | S | 026 | Approved (APR-ENF-035) | Sequential |
| [TASK-ENF-042](../../discovery/registers/tasks/TASK-ENF-042.json) Known problems that a check cannot show, and "does not apply" | 2 | P0 | S | 039, 040 | Approved (APR-ENF-042) | Sequential |
| [TASK-ENF-043](../../discovery/registers/tasks/TASK-ENF-043.json) Clearer texts for both | 2 | P0 | S | 042 | Approved (APR-ENF-045) | Sequential |
| [TASK-ENF-029](../../discovery/registers/tasks/TASK-ENF-029.json) Reusable workflow for projects | 2 | P1 | M | 028 | Approved (APR-ENF-051). Open: the owner accepts the list of marked rules without a check (K062) | Sequential |
| [TASK-ENF-030](../../discovery/registers/tasks/TASK-ENF-030.json) Look for private content in the starter before it is published | 2 | P1 | S | - | - | **Parallel, can start first** |
| [TASK-ENF-031](../../discovery/registers/tasks/TASK-ENF-031.json) Connect the starter, report-only | 2 | P1 | M | 029, 030, 039, 040 | P4: GitHub repository; approval of the connection and the plan | Sequential, other repository |
| [TASK-ENF-032](../../discovery/registers/tasks/TASK-ENF-032.json) Make the verdict required in the starter | 2 | P2 | S | 031 | Owner accepts the counts | Sequential, setting |
| [TASK-ENF-033](../../discovery/registers/tasks/TASK-ENF-033.json) Release record and its check | 3 | P1 | M | 027 | - | Sequential |
| [TASK-ENF-034](../../discovery/registers/tasks/TASK-ENF-034.json) Verdict before a release | 3 | P1 | M | 028, 029, 033 | - | Sequential |
| [TASK-ENF-035](../../discovery/registers/tasks/TASK-ENF-035.json) Steps for release verification | 3 | P2 | M | 031, 034 | Approval of the texts; a staging environment | Sequential |
| [TASK-ENF-036](../../discovery/registers/tasks/TASK-ENF-036.json) Triage the dependency checks in two projects | 4 | P2 | M | 031 | Name of the second project | Parallel with package 3 |
| [TASK-ENF-037](../../discovery/registers/tasks/TASK-ENF-037.json) Missing proofs of the dependency area | 4 | P2 | M | 036 | Owner accepts the rate of each check | Sequential |
| [TASK-ENF-038](../../discovery/registers/tasks/TASK-ENF-038.json) Switch the dependency area to ENFORCED | 4 | P2 | S | 037 | Owner names the area | Sequential |

**Critical path** to the first application with a verdict: TASK-ENF-016, 017, 026, 040, 027, 028, 029, 031. The texts of TASK-ENF-025 are approved.

**Changed after the design.** D-139 added K119, whose stage 8 prepares a release and is already routed by K084. TASK-ENF-035 therefore first proposes to extend that stage instead of a new playbook, and TASK-ENF-033 keeps its record apart from the report T15. The owner decides with that proposal. D-140 lists gaps of the verdict command; TASK-ENF-028 closes them, and TASK-ENF-032 makes nothing required before that. D-141 closed some of them; its row "Gaps of D-140" says which are still open. D-145 settles how a project is connected: the workflow and the check plan come first, and the command may compare the stored first project status ([approved texts](../../discovery/connect-order-pack.md)).

**Shared files.** Most tasks change K100, the rule map or one of `check_outputs.py`, `run_session.py` and `rule_verdict.py`, so tasks marked "Sequential" never run at the same time, in this package or another. When packages 1 and 2 are both open, package 2 goes first.

**Smallest useful result:** package 2 up to TASK-ENF-031. Package 1 is useful on its own and can be moved.

| Milestone | Tasks (TASK-ENF-) | Done when |
|---|---|---|
| Sessions are limited | 021, 022, 023, 024 | F1 to F7 have run with stored results, and one real session of each role finished without a false stop |
| First application has a verdict | 025, 026, 027, 028, 029, 030, 031 | F8 to F20, F25 to F27 have run, and three real pull requests were triaged |
| The verdict is required there | 032 | A planted breach cannot be merged |
| Releases are verified | 033, 034, 035 | F21 to F24 have run, and one release to staging went through all steps |
| First area is ENFORCED | 036, 037, 038 | The conditions of K100 are shown, and the owner has decided |

For each, all acceptance criteria are met with recorded evidence, a session that did not write the change has reviewed it, and the owner has accepted it.

| Needed | For (TASK-ENF-) | Who | Can work go on without it? |
|---|---|---|---|
| TASK-ENF-017 built (016 is merged, D-140) | All but 025, 030 | The session that builds them; owner | Yes: those two |
| Approval to build | All but the two of type AUDIT (030, 036) | Owner | Yes: 030 |
| `bubblewrap` and `socat` installed | 024 | Owner | Yes |
| GitHub repository for the starter | 031 | Owner, after 030 | Yes, up to 029 |
| Second project for the triage | 036 | Owner | Yes: packages 1 to 3 |
| Staging environment for the starter | 035 | Owner; whether one exists was not checked | Yes |

| Risk | Likelihood | Impact | Mitigation | If it happens |
|---|---|---|---|---|
| Another session changes the same commands | High | Medium | Start only after TASK-ENF-017; look at open branches first | Merge one, redo the other on top |
| Too many answers for a small change | High | High | Measured in TASK-ENF-031; not required before it is lower | Correct the triggers first |
| A named test does not show its rule | High | High | Owner's approval, reviewer's confirmation, planted faults | Remove the pair; the rule is NOT_RUN |
| The sandbox or the verdict is taken for a boundary | Medium | High | Every output says that it is not | Correct the wording; bring the gateway forward |
| The approval ends before the work is done | High | Low | Each milestone is useful alone | Ask for a new date |

No paid service is planned, except possibly a GitHub plan if the starter stays private. Time and model cost are not estimated.
