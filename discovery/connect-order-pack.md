# Connecting a Project: One Exception and the Right Order (Approval Pack)

**Prepared:** 2026-12-31 · **Task to apply it:** TASK-ENF-040 · **Request:** "Draft both corrections", in answer to "What should I do next?" · **Applies to:** `main` at `fe3811a` · **Design:** DESIGN-ENF-003, ADR-006 · **Approver:** the KB maintainer · **Outcome:** all texts approved on 2026-12-31, until 2027-01-31 (APR-ENF-035); applied by TASK-ENF-040 (D-NEXT)

This document itself changes no rule, playbook or task; TASK-ENF-040 does. Quoted texts are the wording; everything else explains it.

## 1. In short

Since D-144, a project gets a status only from a run of its workflow, and a stored results file is never an input. Two texts do not fit that yet:

1. **The command has to read one stored file.** It compares the stored first project status with the baseline file. The rule forbids it.
2. **The steps for connecting are in the wrong order.** The starter would be connected before it has the workflow. Then nothing can produce its first status, and until it has one, the change that adds the workflow may not be merged, unless its task was approved before the connection date.

No project is connected, so nothing is broken today.

## 2. Decisions

| # | Decision | Effect | Recommended | Needed before |
|---|---|---|---|---|
| C1 | The command may read the stored first project status, only to compare it | Allows what the approved baseline (D-141) already needs. It still takes no result of a rule from a stored file | Approve | TASK-ENF-028 |
| C2 | K080 and GOV-EXC-008: workflow, check plan and checks come before the connection | Stricter: more has to exist before a project is connected. One point is more lenient: a new application may add its workflow and check plan before its baseline | Approve | TASK-ENF-031 |
| C3 | TASK-ENF-031 and the step 4 plan follow the same order | The starter is connected later in part B, not at its start | Approve with C2 | TASK-ENF-031 |

C1 can be decided alone. C2 and C3 belong together.

## 3. The texts

### C1. GOV-DOD-011, "Run folder"

**Today:**

> A results file is never an input of the command.

**New:**

> A results file is never an input of the command, with one exception: the stored output that the baseline file names as the first project status (GOV-EXC-008). The command takes no result of a rule from it. It only checks that the output is not a preview, that it fits the baseline file and the main branch, and that no later change alters it. Without that, the project has no first project status.

### C2. K080, "Connect"

**Today:**

> **Connect** (only with the owner's approval): record the connection date in the baseline file, make the conventions record, assess the main branch, propose the first baseline (GOV-EXC-008), have the owner approve it, and run `rule_verdict.py` for the first project status.

**New:**

> **Connect** (only with the owner's approval), in this order. Until the baseline file of step 4 is on the main branch, the project is not connected, so GOV-DOD-008 decides about the merges of steps 1 to 4.
>
> 1. Merge the conventions record (CQ-CONV-001), the project's workflow for the harness and the check plan that the owner approved (GOV-DOD-011), together with the record of that approval. An application without tests gets its check plan with its first tests. For a new application, GOV-EXC-008 allows this before the baseline. The workflow runs every built check that the rule map links to a rule of GOV-DOD-007 and that applies to the project, or the owner has accepted in a record how that part is answered instead.
> 2. Let the workflow run on the main branch. Go on only when none of its jobs was skipped or cancelled, each ran to its end, and `rule_verdict.py` has read the run folder.
> 3. Assess the main branch, propose the first baseline (GOV-EXC-008), and have the owner approve it and the connection with its date. Breaches that may never be in a baseline are fixed first.
> 4. Merge the baseline file with the connection date and the entries. The project is now connected.
> 5. Take the first project status from a finished run of the workflow on the main branch: on the commit of step 4, or on a later one when that run could not finish or the baseline has changed since. Store its output unchanged, and name it in the baseline file, in a second change. A reviewer who is not the author compares it with the output of that run. Until this change is merged, only the work that "Before other work" in GOV-EXC-008 names may be merged.

### C2a. GOV-EXC-008, "Before other work"

**Today:**

> A new application has all of them before its first implementation; its baseline may be empty.

**New:**

> A new application has all of them before its first implementation; its baseline may be empty. Adding the project's workflow for the harness and its check plan (GOV-DOD-011) before the connection does not count as that implementation.

### C3a. TASK-ENF-031, `proposed_solution`

**Today:**

> In the starter: merge the branch of TASK-ENF-039 (conventions record and baseline), which connects the starter, and store the first project status; then check plan with named test cases for the marked rules that apply, and the call of the workflow pinned to a commit. The owner approves the connection with its date, and the plan; conventions and baseline are approved in TASK-ENF-039. Results that are out of date by then are made again. Follow the starter's own AGENTS.md. Before starting, the exact files of the starter are listed and approved.

**New:**

> In the starter, in the order of "Connect" in K080: first merge what the branch of TASK-ENF-039 contains besides the baseline file (conventions record, assessment records and the fixes that the owner approved), the check plan with named test cases for the marked rules that apply, and the call of the workflow pinned to a commit; let the workflow run on the main branch; make results again that are out of date by then, and correct the baseline where the assessment changed; then merge the baseline file, which connects the starter; then store the first project status from a run on the main branch, as step 5 there says. The owner approves the plan, and the connection with its date; conventions and baseline are approved in TASK-ENF-039, and a corrected baseline is approved again. Follow the starter's own AGENTS.md. Before starting, the exact files of the starter are listed and approved.

### C3b. TASK-ENF-031, one more acceptance criterion

**New:**

> Before the baseline file is merged, the workflow has run on the main branch: no job was skipped or cancelled, and each ran to its end

### C3c. `discovery/step-4-starter-plan.md`, "In short"

**Today:**

> Merging that branch connects the starter, and needs a separate word of the owner. Then a check runs on its pull requests. The check only reports at first.

**New:**

> Merging its baseline file connects the starter, and needs a separate word of the owner. Before that, a check already runs on its pull requests and its main branch, because only such a run can give the first status. The check only reports at first.

### C3d. The same plan, table of parts, row B

**Today:**

> B. Connect: merge the branch of A, store the first status, then a report-only check on pull requests

**New:**

> B. Connect: first the check plan and a report-only check, then the baseline file of A, then the first status

### C3e. The same plan, end of part A

**Today:**

> Both are the first step of part B. The owner then approves the connection by name, with its date.

**New:**

> Both belong to part B, after the check plan and the workflow are on the main branch and have run there ("Connect" in K080). The owner then approves the connection by name, with its date.

## 4. What was considered and left out

| Alternative | Why not |
|---|---|
| Remove the comparison from the command instead of C1 | Then anybody could write any first status into the baseline file, and the project would count as ready for other work |
| Let GOV-EXC-008 allow the workflow as work that may go first, instead of C2 | The project would be connected while no change can get a valid verdict. A workflow that does not work would be noticed only after the connection |
| Accept a preview as the first status | It would bring back what D-144 ended: a status that no run shows |

## 5. What this means for other work

| Place | Effect |
|---|---|
| Versions | K014 7.0.0, K015 3.0.0 and K080 8.0.0, all MAJOR: what is required or forbidden changes. No rule is added |
| GOV-EXC-008 | One sentence is added (C2a), because the literal text would ask for the baseline before the workflow. The first status is still made by "work that creates them" |
| TASK-ENF-028 | The command has to refuse a preview as the first status. TASK-ENF-040 adds this as an acceptance criterion there |
| TASK-ENF-029 | No change: its workflow already runs on the main branch too |
| Implementation plan | The three notes about these open points are replaced by a pointer to the decision. TASK-ENF-028 and 031 then wait for TASK-ENF-040 |
| Publishing the starter | Still open (P4). The workflow needs a repository on GitHub, so that decision now comes before the connection, not with it |
| Pull request 38 (TASK-ENF-039, open) | It does not change the texts quoted here. Its trial found more points to settle before the starter is connected (its gaps 6 and 7). They are not part of this proposal. It also writes "merging it connects the starter" into the implementation plan; TASK-ENF-040 corrects that sentence if pull request 38 is merged first |

## 6. Limits that stay

- Until the gateway works (ADR-005), someone who can write to the project can make up the stored first status. The comparison finds a file that does not fit, not one that was invented well. That is why step 5 asks a reviewer to compare it with the run.
- When the workflow breaks between steps 4 and 5, its repair is not work that may go first, unless a task approved before the connection date names the workflow file (GOV-DOD-010); the command stops it even then. Otherwise the owner can end the connection by a recorded decision and start again at step 1. The baseline file must stay in place, because the command gives no verdict once it is deleted. Step 2 makes this unlikely.
- The folder of the run is kept for 90 days at most. After that, nobody can compare the first status with it again.
- Whether copying a starter into a new repository is already the "first implementation" of GOV-EXC-008 is not settled here. It has to be decided before the first new application is created from the starter.

## 7. Basis (AI-INSTR-004)

`observed`: reviews of TASK-ENF-026 found both conflicts by reading the rules against `kb/tools/rule_verdict.py` and decision D-143. Another independent reviewer (CQ-REVIEW-007, top tier) read the first version of this proposal and asked for changes: 2 blocking and 7 smaller findings. In the second round, one of the two needed a changed rule (C2a) instead of a sentence in the playbook. All are applied. The command reads the stored output in `first_status_fits`, and without a first status it lets only records and fixes of exposures through (`connection`, `creates_records`). **No trial ran**: no workflow for the harness exists yet.
