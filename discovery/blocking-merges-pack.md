# Proposal: a missing or outdated rule report stops a merge

| Field | Value |
|---|---|
| Status | **APPROVED, 2026-12-30**, until 2027-01-31 ([APR-ENF-022](registers/approvals/APR-ENF-022.json)): decisions B1 to B4. What is built is in [TASK-ENF-018](registers/tasks/TASK-ENF-018.json) and [TASK-ENF-019](registers/tasks/TASK-ENF-019.json) |
| Fits in | [DESIGN-ENF-001](../docs/design/rule-enforcement.md) step C, [DESIGN-ENF-002](../docs/design/complete-standards-enforcement.md) section 7 ("What stops a merge") and [ADR-005](../docs/architecture/decisions/ADR-005-where-the-verdict-counts.md). It changes none of them |
| Covers | This repository only. Applications follow in step 4 of DESIGN-ENF-002 |
| Measured at | `2dd753d`, on 2026-12-30 |

## 1. Summary

GitHub already refuses a merge here when the job `kb-check` fails. The record checks and the report check run inside that job, but only as a warning. The proposal makes their failures count, in two steps:

1. **Record checks block.** K100 already calls them blocking; GitHub does not treat them so.
2. **The report check blocks** (CHK-REPORT-ATTACHED, GOV-DOD-009): an application change needs a report of applicable rules that is present, complete and made for that change.

One defect must be fixed first. Without that fix, every pull request would be refused from 2027-02-01 (section 3).

## 2. What was measured

The current checks were run again on the last nine merges to `main` and on the open pull request 24.

| Check | Would have stopped | Triage |
|---|---|---|
| Record checks, `--strict` | 0 of 10 | Nothing to triage |
| CHK-REPORT-ATTACHED | 3 of 10 | 1 false alarm: a task that was only planned (`c8b7f3e`). 2 merges from before the rule took effect (`dd0c1d5`, `d1a8ac7`): they cannot happen again |

- Limits: ten changes, all in this repository, seen only in their final state. The triage is the author's; K100 asks the owner to accept it.
- So far the report check has found **no real miss** here. These runs show how often it is wrong, not how much it catches. Its self-test covers the planted cases.

## 3. What must be fixed first

| # | Problem | Evidence | Fix |
|---|---|---|---|
| F1 | CHK-APPROVAL-REF compares each approval with **today**, also for work that was merged long ago | The same records pass for 2026-12-30 and fail for 2027-02-01, naming merged tasks | With `--diff-base`, an expired approval fails only for tasks whose record is in the change. For all others it is a warning. A missing approval, or one that does not name the task, still fails for every task |
| F2 | CHK-REPORT-ATTACHED asks for a report for a planned task | `c8b7f3e`: TASK-ENF-008 was `READY` | A task that has not started needs no report. It also covers no file: a changed application file with only a planned task gets "no task covers this file" |
| F3 | "Not checked" is only a warning | The step has `continue-on-error: true` and a limit of 3 minutes | In step 2, a check that cannot finish fails the job |

F1 keeps its force where it matters: work submitted under an expired approval is still refused.

## 4. What blocks, and what does not

| Situation in a pull request | Step 1 | Step 2 |
|---|---|---|
| Malformed record, unknown value, missing evidence, approval missing or not naming the task, secret in a record, author as verifier | Blocks | Blocks |
| Application file changed, and no started task covers it | Warns | Blocks |
| Report missing, incomplete, cut, or made before the last application change | Warns | Blocks |
| A rule applies to the final change but is not in the report | Warns | Blocks |
| Task finished, but its open points are not answered (U13) | Warns | Blocks |
| The report check crashes, times out or cannot compare | Warns | Blocks |
| Only documents changed | Passes | Passes |
| An answer in the report or results is wrong | Not seen | **Not seen**: the reviewer's work |
| A rule is FAILED or NOT_RUN in the results, or the owner has not decided a sign-in or legal rule | Not seen | **Not seen**: needs the verdict of TASK-ENF-015 and 016 |

The last row is the largest gap. It is left out because the verdict command is already planned, and a second reader of the results would have to be thrown away.

## 5. Changes

| Step | Files | GitHub setting |
|---|---|---|
| 1 | `check_outputs.py` (F1), the workflow, K100 | None: `kb-check` is already required |
| 2 | `check_outputs.py` (F2, F3, and the mode of the check), the workflow, K100, the rule map if its state column changes, K082 where it calls the check a warning | None |

Each step is its own task and pull request, with planted faults for every row of section 4, an independent review and the owner's approval to merge.

**Order.** TASK-ENF-010 (pull request 24) and TASK-ENF-014 change K100, and 010 also changes the rule checks. Step 1 starts after 010 is merged and is merged before 014 starts. Step 2 follows step 1. If 014 starts first, these steps wait for it.

**Before step 2 is switched on**, K100's procedure applies: every result triaged, the error rate accepted by the owner, the change recorded, and a green first run.

## 6. Ways round it

| Attempt | Today | After this proposal |
|---|---|---|
| Forget the report, or leave it outdated | Warning | Refused |
| Weaken the check or the workflow in the same pull request | Possible | **Still possible.** The reviewer must look for it |
| Change the ruleset with the owner's login | Possible | **Still possible** |
| Give a false reason for "no report needed" (U13) | Possible | **Still possible.** The reviewer confirms the reason |
| Put a program's text in a file that counts as a document | Possible | **Still possible**: known limit in K100 |

So this stops mistakes and omissions, not a determined bypass. ADR-005 calls it detection for that reason; only the gateway closes the middle rows. No report may claim more.

## 7. When it blocks wrongly

1. **Correct the record or the report.** This is the normal case.
2. **A waiver** for GOV-DOD-009 with an expiry (K015). The check already accepts it.
3. **Fix the check.** A pull request is checked with its own version of the check, so a correction can always be merged.
4. **Switch back** to warnings with one pull request that reverts the step. The owner decides, and K100 records it.

## 8. Applications come later

A project can be made to block only where GitHub can require a check. That was read on 2026-12-30: a private repository on a free plan cannot, and GitHub answers with a request to upgrade. A public one can. DESIGN-ENF-002 names the starter as the first application, and it has no GitHub repository yet.

An existing project also has old failures in its records. In one that was tried, all seven of its last merges would have been refused for the same three old problems. It needs the baseline of DESIGN-ENF-002 section 8, or those records corrected, before it blocks.

## 9. Decisions

| ID | Decision | Recommendation |
|---|---|---|
| B1 | Fix F1 and make the record checks block (step 1) | Yes. No false alarm in ten changes |
| B2 | Fix F2 and F3 and make the report check block (step 2) | Yes, after step 1 has run on at least three real pull requests |
| B3 | Accept the triage of section 2: 1 false alarm in 10, removed by F2 | Yes; asked again with the new counts before step 2 is switched on |
| B4 | Leave failed and unanswered rules to TASK-ENF-015 and 016 | Yes |

An approval of B1 to B4 allows writing the two tasks and building them, with a question before each merge. It changes no GitHub setting and no other project.

**Not checked:** the time that blocking adds, and pull requests in their earlier states. No independent reviewer had read this proposal when it was approved.
