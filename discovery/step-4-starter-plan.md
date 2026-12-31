# Plan for Step 4: Connect the First Application

**Status:** part A approved on 2026-12-31 (APR-ENF-030, until 31 January 2027), parts B and C not approved, nothing built · **Date:** 2026-12-30 · **Application:** the Next.js and Supabase starter, commit `a73a6d3` · **Design:** step 4 of `DESIGN-ENF-002`, section 11

## In short

The starter gets a full assessment, a conventions record, a list of its known problems that the owner has approved, and a preview of its first project status. All of this stays on one branch. Merging its baseline file connects the starter, and needs a separate word of the owner. Before that, a check already runs on its pull requests and its main branch, because only such a run can give the first status. The check only reports at first. It is made required only after the owner has seen how often it stops a change without a good reason.

**This will not make the starter compliant.** The first status will probably be "not compliant" or "partly enforced". Until the gateway works, an agent with write access can also make up records (ADR-005).

## How it fits the other design

A second design, `DESIGN-ENF-003` (D-142), was approved on 2026-12-30 as a direction, not for building. It has tasks for the same step: TASK-ENF-029 (reusable workflow), 031 (connect, report-only) and 032 (make it required). This plan does not repeat them. It adds the part that comes before and does not need them, as one new task, so that it can start now and run beside TASK-ENF-026 to 029.

| Part | Task | Where | Size | After |
|---|---|---|---|---|
| A. Assess, and propose the first baseline | **TASK-ENF-039 (new)** | Starter: records only | M | 017 |
| B. Connect: first the check plan and a report-only check, then the baseline file of A, then the first status | TASK-ENF-031 | Starter: records, one workflow, check plan | M | A, 026 to 029, repository on GitHub |
| C. Make it required | TASK-ENF-032 | One GitHub setting | S | B, owner accepts the counts |

## Part A, step by step

| # | Step | Result | Who decides |
|---|---|---|---|
| 1 | Conventions record, from the trial record of TASK-ENF-014 | `docs/engineering/conventions.json` in the starter | Owner approves the record |
| 2 | Assess the main branch: a K071 audit fitted to the size of the starter, every check that can run here, also those that only report, and the 91 rules below one by one | One result per rule, with its evidence, by one agent; confirmed by another. An answer for each finding | Reviewer |
| 3 | Look at each breach: real, false or unclear | Counts, and corrections to triggers proposed as harness notes | Reviewer; owner for unclear ones |
| 4 | Report breaches that may never be in the baseline: exposed secrets, missing authorization, and any breach of a rule without exceptions, unless a reviewer has recorded why it exposes nothing and the owner has confirmed that (GOV-EXC-008) | Fixed before the starter is connected | Owner approves each fix |
| 5 | Propose the baseline with `--propose-baseline`; add a task and a date to each entry | List of known problems | Owner approves, naming the entries |
| 6 | Preview of the first project status, from a copy where the branch is merged; its output is stored on the branch | Status with its date | Computed |
| 7 | Trial on a copy where the branch is merged: five small changes, two of them with a planted breach | Time per change, stops without a good reason, breaches missed | - |

**Part A ends with a branch that is not merged.** The baseline file holds the connection date, so the starter is connected as soon as that file is on its main branch (GOV-DOD-010). The final first status can only be made after that merge, because it must name a commit of the main branch. Both belong to part B, after the check plan and the workflow are on the main branch and have run there ("Connect" in K080). The owner then approves the connection by name, with its date.

**What has to be assessed (measured on 2026-12-30).** 355 rules apply to the starter. 15 pass by a record check already. 340 are open:

| Rules | Number | In part A |
|---|---|---|
| Decide a merge | 64 | All. Their proofs: 36 need a review, 30 an executed test, 14 a record check, 13 an automatic check, 2 the owner. Some need more than one |
| Only listed, no exception allowed (rule map: `none`) | 27 | All, because a breach may never be in the baseline. Examples: committed secrets, row-level security, server boundaries |
| Only listed, the others | 249 | Through the K071 audit and the checks that can run. A rule that gets no answer stays "not run", listed by ID |

Of the 340 rules, 36 allow no exception: the 27 above and 9 of the 64.

The executed tests stay "not run" until TASK-ENF-027 and 028 exist: a program has to run them, and an agent's word does not count. So a complete result for the 64 rules needs part B. A test run by hand can still show a breach, and then it is recorded.

## Measures, and when to go on

| Measure | Known today | To go from B to C |
|---|---|---|
| Stops without a good reason, by rule | In this repository, "does not apply" was the reviewed answer for 37 to 43 of the 49 to 56 rules that stopped a change | The harness sets no limit: K100 asks for the counted rate and the owner's acceptance. Proposed: at most 1 stop in 10 without a good reason, over at least three real pull requests |
| Planted breach noticed | Self-test only | Each one planted in the trial |
| Old problem taken for a new one | 4 of 18 edits that did not touch it | Reported; the owner decides whether it is acceptable |
| Changed, copied or worsened breach not noticed | 6 of 12 | Reported; only the independent review can find these |
| Extra time for a small change | Not known | Owner decides with the number |
| Known gaps of the verdict command (D-140) | Open | All closed (TASK-ENF-028, acceptance criterion of TASK-ENF-032) |

If the first measure stays high, the triggers are corrected before anything else. The check is not made required to "see what happens".

## What part A may and may not do

- May: add records in the starter on one branch, and run its existing tests and checks on this machine with invented data. For that, only the starter's own web server and its local Supabase stack may start; they are stopped afterwards. Checks use tools that are already on this machine; a check whose tool is missing is listed as not run.
- May not: merge that branch, or connect the starter in another way; change its code, except a fix that the owner approves by name; publish it; create a repository; change a GitHub setting; deploy; add a dependency.
- Limits: standard model for the assessment and top model for the review; at most five agents at a time; stop and ask after three failed attempts at a step.
- Undo of part A: remove the branch. The starter works as before.
- After the merge in part B this is no longer enough: removing the baseline file does not end the connection, only a recorded decision of the owner does.

## Risks

| Risk | What we do |
|---|---|
| The assessment calls something fine that is not | A second session confirms each result; an author's own result does not count |
| The baseline hides real problems | Each entry has a place, a task and a date; the owner approves the list; the status stays "not compliant" |
| Two sessions work on step 4 | Part A is only in this plan, B and C only in the other; TASK-ENF-031 now depends on TASK-ENF-039 and starts from its branch |
| The starter changes while it is assessed | The results name the commit; changed files are assessed again |

## What the owner decides

Decision 1 was answered on 2026-12-31: "Approve part A" (APR-ENF-030, D-143). After that the independent review corrected part A: it assesses more rules and does not connect the starter. Decisions 2 and 3 are open.

| # | Decision | Recommendation |
|---|---|---|
| 1 | Approve part A (TASK-ENF-039), with an end date | Yes, until 31 January 2027 |
| 2 | Publish the starter as a public repository, for part B | Yes, but only when part B starts. The owner accepted this direction as P4 of `DESIGN-ENF-003`, and publishing still needs a word of its own. TASK-ENF-030 found no secret and no private name, but two points to settle first: there is no licence file, and the commits show a personal email address. After part A, publishing also shows the audit and the list of known problems. GitHub requires checks for free only in public repositories; private ones need a paid plan. Publishing cannot be undone |
| 3 | Parts B and C | Not now. Each needs its own approval later |
