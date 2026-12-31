# Results of the Same Run: Rule Texts (Approval Pack)

**Prepared:** 2026-12-30 · **Task:** TASK-ENF-025 · **Approval to draft:** APR-ENF-028 · **Design:** DESIGN-ENF-003 section 4, decision P7; ADR-006 · **Applies to:** K014 at `0303f51`, and the same quoted texts in pull request 32 (`7f4671e`, compared again after its merge, at `525a121`) · **Approver:** the KB maintainer · **Outcome:** S1 to S5 approved on 2026-12-30, S3 as option A, until 2027-01-31 (APR-ENF-029, DESIGN-SAMERUN-001); not applied yet

No rule is changed by this document. TASK-ENF-026 would apply the approved texts word for word. Quoted texts are the wording; everything else explains it.

## 1. In short

Today a stored "passed" can count for a merge, and the author writes what is stored. With these texts, a passed check or test counts only when a program produced it in the same workflow run. A stored "failed" and a stored open finding keep counting.

Two rules change, GOV-DOD-010 and GOV-DOD-011. No rule is added, so the totals stay. Only **connected** projects are affected, and there is none.

## 2. Decisions

| # | Decision | Effect | Recommended |
|---|---|---|---|
| S1 | A passed check or test counts only from the same run | Stricter. A check that the workflow does not run is NOT_RUN | Approve |
| S2 | The owner approves the list of which test shows which rule (the check plan), by its exact hash | You approve again each time the plan changes | Approve |
| S3 | **Not in the approved design.** A passed test counts for a file only after a reviewer confirmed that it shows the rule there | More answers from the reviewer; closes a real gap (below) | Approve |
| S4 | A reviewer answers for each changed test, test setting, script, plan or workflow | More answers; weakened tests become visible | Approve |
| S5 | Without a workflow run, the command gives only a preview | No merge is decided on a laptop. One exception: when GitHub cannot run, you may allow one change and commit by a waiver | Approve |

S1, S2, S4 and S5 are one system: if one is rejected, none is applied until its text is corrected. S3 can be decided alone, but the texts need one of its three options: without a choice, a passed test would count for all files (option C).

Other points that are not in the design:

- **Stricter:** an unclear file counts as watched; a FAILED counts even when its job did not finish; a run ends with the first end date of anything it used.
- **More lenient:** the exception for an outage (S5); a plan that was approved only after its merge counts from then on.
- **Details:** the line for removing a plan; a confirmation from a merged change also counts for the project status.

### Why S3

The design says which **rule** a test shows, but not for which **files**. The verdict works per file. Without an answer, an old test that a signed-out user is refused on page A would also make the rule "passed" for a new page B that nobody tested. That is the false "passed" that this design is meant to prevent.

| Option | Effect |
|---|---|
| **A. A reviewer confirms each file (S3, recommended)** | Safe. One answer may cover several files and rules. It ends when the file or the test changes |
| B. The plan lists path patterns | Less work, but a new file that fits the pattern counts as tested |
| C. Every passed test counts for all files | No work; hides untested files |

Its cost is not measured. The first project (TASK-ENF-031) counts the answers for three real changes, before anything is required.

## 3. The texts

Every sentence of the two rules that is not shown here stays as it is.

### T1. GOV-DOD-010, "Also needed for a merge", last part (S2, S4)

**Today:**

> and an answer to every open point of the report of applicable rules (GOV-DOD-009).

**New:**

> an answer to every open point of the report of applicable rules (GOV-DOD-009); when the change adds, alters or removes the check plan (GOV-DOD-011), the owner's approval of that change to the plan, as "Check plan" in GOV-DOD-011 describes it; and, for each watched file that the change adds, alters or removes, the answer of a reviewer who is not the author, for that file as it is now, that this hides no failure and weakens no test or check. Watched files are the check plan, the tests and their configuration, the scripts that the plan runs, and the workflow that runs the checks. The command lists them. When it is unclear whether a file is watched, it is.

### T2. GOV-DOD-010, Verification (S1)

**Today:**

> A new run of `rule_verdict.py` on the commit under review gives the outcome that the task and the pull request state.

**New:**

> A new run of `rule_verdict.py` on the last commit of the change, with the folder of the run for that commit (GOV-DOD-011), gives the outcome that the task and the pull request state.

### T3. GOV-DOD-011, first sentence (S1)

**Today:**

> can trace it to a stored check run, a reviewer's answer, the owner's answer, a waiver or the baseline.

**New:**

> can trace it to a check or test of the same run, a reviewer's answer, the owner's answer, a waiver or the baseline. A stored check run never counts for PASSED. A FAILED or an open finding in it keeps counting.

### T4. GOV-DOD-011, new part before "Who may say what" (S1, S2, S3, S5)

**Today:**

> **Who may say what**

**New:**

> **Checks and tests: the same run**
>
> - **Same run.** PASSED of a check or test counts only when it comes from the same run: one run of the project's own workflow for the harness, on the commit that is judged. Either the command ran the check itself, or another job of that run handed over the outcome in the run folder. PASSED from anywhere else counts for nothing, also when it is stored in the repository.
> - **Nothing usable.** The part is NOT_RUN when the run does not contain the check, when its job did not finish, or when the folder or the outcome is missing, unreadable or for another commit. A FAILED for this commit counts even then, when a check of the run or a pair of the plan gave it.
> - **Code of the project.** This includes its dependencies, its scripts, and configuration that runs as code. A job that runs any of it answers only the proof "executed test", and only with the pairs of rule and test case in the check plan that counts. Anything else that it hands over is refused and listed. The command knows the job from the workflow run, never from what the job wrote.
> - **Check plan.** The plan is `docs/registers/check-plan.json`. The owner approves it in a record (K088) whose `conditions` contain a line of its own that is exactly `check-plan sha256:<64 lower-case hex digits>`: the SHA-256 of the file as git stores it. For the removal of the plan, the line is exactly `check-plan removed`, and the record is valid now, names a task of the change, and its approver is not an author of the change. A plan that the change leaves as it is counts when that record is on the base branch and was valid when the plan or the record, whichever came later, was merged. A plan that the change adds or alters counts when the record is valid now, names a task of the change, and its approver is not an author of the change. Otherwise the approved plan of the base branch counts. Where there is none, every executed test is NOT_RUN.
> - **Which files a test covers.** A passed test answers for an application file only when a reviewer who is not the author has confirmed, for that file and that test as they are now, that the test shows the rule there. The confirmation names the file that holds the test. For every other file, the part is NOT_RUN. Where a part has no file, the confirmation is for the whole change or project. A confirmation given in a merged change also counts for the project status while the file and the test stay the same; it is not a result. A failed test counts for every file to which the rule applies.
> - **Project status.** Here the same run is one on the main branch, on the commit that the status names. Its checks and tests replace those of earlier changes.
> - **Run folder.** The results file names the run and the SHA-256 of its folder, so that a reviewer can repeat the verdict with it. The folder is kept for 90 days, or for less where the host keeps it for less; after that a verdict needs a new run. A results file is never an input of the command. The merge rests on the run for the last commit of the change, and only until the first end date of anything that the run used.
> - **Preview.** Without the folder of such a run, the output of the command is a preview, and says so. It decides no merge and no later step, and gives no project status. When the platform cannot run the workflow, CQ-REVIEW-010 applies: the change may be merged only with the owner's waiver for that change and commit. The waiver stands in only for the missing run. The results stay NOT_RUN, and a FAILED, an open finding, a missing approval or a missing review still stops the merge. Where these rules ask for a run or an output of `rule_verdict.py`, they mean one with that folder.
>
> **Who may say what**

### T5. GOV-DOD-011, "What a result belongs to", second point (S1)

**Today:**

> It keeps a hash of what it used from each record, and the version of its rule, map row, pass condition (K058), trigger patterns, conventions and check.

**New:**

> It keeps a hash of what it used from each record, and the version of its rule, map row, pass condition (K058), trigger patterns, conventions and check. For a check or test of the same run, the command works out the commit, the hashes and the versions itself.

### T6. GOV-DOD-011, "How long it counts", new first point (S1)

**Today:**

> - A result for a change counts for each file it covers while that file stays the same.

**New:**

> - PASSED of a check or test counts only for the run it comes from, and no longer than the time that K100 gives for outside data, counted from the start of that run. The points on files and on the whole project are about answers of a reviewer or the owner.
> - A result for a change counts for each file it covers while that file stays the same.

### T7. GOV-DOD-011, "What never goes away by itself", first point (S1)

**Today:**

> It ends only when the check that found it passes on the current files, or

**New:**

> It ends only when the check or test that found it passes on the current files in the run for the commit that is judged, or

### T8. GOV-DOD-011, Verification (S1)

**Today:**

> A new run of `rule_verdict.py` on the commit under review gives the same results as the stored file, and each result other than NOT_RUN names the record it comes from.

**New:**

> A new run of `rule_verdict.py` on the commit that the stored file names, with the run folder, the harness version and the date that it names, gives the same results, and each result other than NOT_RUN names the record or the outcome it comes from.

### T9. Review question of GOV-DOD-011 in `kb/policy/rule-mechanisms.csv` (S1)

**Today:**

> Does each result that counts name a stored run or an answer of someone who is not an author, for the files as they are now?

**New:**

> Does each PASSED of a check or test come from the same run, and does each other result that counts come from a check, a waiver, the baseline or an answer of someone who is not an author, for the files as they are now?

## 4. What this means for other work

| Place | Effect |
|---|---|
| Projects that are not connected, this repository included | Nothing. GOV-DOD-008 still decides there |
| GOV-DOD-009 and 012, K082 | No new text. They ask for a run of the command, and the point "Preview" says which run is meant |
| GOV-DOD-008 | No new text. A stored results file is still attached; it is just never an input |
| CQ-REVIEW-010 (GitHub cannot run) | No new text there. T4, "Preview", keeps its way out: your waiver for one change and commit |
| GOV-EXC-008 (baseline) | No new text. A stored FAILED still confirms an old breach |
| TASK-ENF-016 (pull request 32) | Still correct for the rules of today. Its command accepts a stored PASSED, so between TASK-ENF-026 and 028 the command is more lenient than the rule. TASK-ENF-026 writes that into the CHK-RULE-VERDICT row of K100. Nothing requires the command in that time |
| TASK-ENF-017 | Its step in K080 must put **the workflow, the approved check plan and every built check that a marked rule is linked to before the connection date**. Five marked rules are linked to checks that `check_outputs.py` does not run: SEC-BASE-003, SEC-INPUT-002, SEC-SECRETS-002, SEC-SUPPLY-001 and CQ-QUAL-003. Adding the workflow is not the "first implementation" of a new application that GOV-EXC-008 means. After that date only a few kinds of work may be merged, and the first project status needs a run |
| TASK-ENF-026 | Needs two more files: K100 and `rule-mechanisms.csv` |
| TASK-ENF-027 and 028 | When S3 is approved: places in the result record (K117) for "this test shows the rule in this file" and for the answer to a watched file, and a test of an old test with a new file. In the command of pull request 32, a reviewer's answer about an executed test can only end a breach, so it needs a new case |

**Versions:** K014 MAJOR (6.0.0 after pull request 32), because what is required changes. K100 PATCH.

## 5. How the four review points of the design are answered

| Point | Answer |
|---|---|
| N1. An unapproved plan becomes valid by being merged | T1: the change needs the approval. T4, "Check plan": the approval must be on the base branch |
| N2. A typed PASSED of an automatic check | T3 and T4, "Same run": it holds for every check |
| N3. Where the project status takes passed checks from | T4, "Project status" |
| N4. Which texts change, and the form of the plan approval | Section 3; one exact line in `conditions` |

## 6. Limits that stay

- Code of a pull request can still fake every outcome of the job it runs in (R4, accepted). The points "Code of the project" and S4 limit and show it; they do not prevent it.
- Someone can hand the command an invented folder. Only the run on GitHub counts for a merge, and until the gateway works, a pull request can change its own workflow (ADR-005).
- A test that fails sometimes can be repeated until it passes. The rule sees only the last run; GitHub keeps the earlier attempts.
- A green run can be older than its outside data, for example new vulnerabilities, when the merge comes days later. The rule ends such a run after the time in K100, but GitHub keeps showing it as green, so somebody has to look or run it again.

## 7. Basis (AI-INSTR-004)

`observed`: decision D-140 (pull request 32) records that a made-up stored run gives a false "may merge", and its command accepts one. The gap behind S3 was found by reading the design and the command. An independent reviewer (CQ-REVIEW-007, top tier) read the first version and asked for changes: 6 blocking and 12 non-blocking findings. The second version had 2 blocking and 4 smaller ones. All are applied, the last ones in the reviewer's own words, without a third round, which the reviewer said is not needed. **No trial ran**, so that these texts help is not shown yet.
