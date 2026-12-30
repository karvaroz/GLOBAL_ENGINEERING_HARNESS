# Proposal: fewer false warnings, shorter lists, and a warning for outdated instructions

**Prepared:** 2026-12-30 · **Applies to:** `main` at 072346c (D-125) · **Status:** approved on 2026-12-30 (APR-ENF-013); built as TASK-ENF-007 and TASK-ENF-008 · **Decision ID:** D-128 for fixes 1 and 3; fix 2 gets its own

## Why

The report of applicable rules (GOV-DOD-009) and its check (CHK-REPORT-ATTACHED) were tried on 24 past changes of two real projects, 12 each, in temporary copies. Both work. Three problems make them hard to use every day.

| Problem | Seen in the trial |
|---|---|
| Pictures, mockups and test logs under `docs/` count as application files | 9 of 24 changes. In 4 of them it was the only warning left when everything else was right |
| Too many results to write | 43 and 39 marked rules per change on average. A wording fix in 4 files had 38 |
| Outdated instructions go unnoticed | One project's generated block was six weeks old, had 71 rules against 92, and pointed to a folder that has moved |

## Fix 1: evidence under `docs/` is not an application

**Change.** In the top-level `docs/` folder, these file types count as documents: pictures, video, `.pdf`, `.txt`, `.log`, `.csv`, `.tsv` and `.har`. The check and the report use the same list. The report also reads `docs/registers/` as records, as the check already does.

**Still an application:** programs, `.html`, `.yml` and `.json` under `docs/`, because a documentation website may use them.

**Effect in the trial.** The 4 changes with only a false warning get none. In one deployment change, the marked rules fall from 30 to 17, because words in task records no longer raise them.

**Limit.** A picture or text file that a website publishes from `docs/` is missed. K100 will say so.

## Fix 2: a results sheet that is mostly filled in

**What does not work.** Counting only changed lines was measured. It lowers the marked rules from 43 to 37 and from 39 to 36. It also hides rules that matter: for a change that lowered the size limit of uploaded receipts, the file-upload rules disappeared. So no rule is removed.

**Change in the report.** A new section, "Marked rules", has:

1. One row for each trigger that was raised: its marked rules, where it was found, and whether that place is in the changed text (up to 3 lines away) or only in text that the change does not touch.
2. The marked rules whose trigger was not raised, already listed with that reason.

The author answers by row: "does not apply, because ...", or a result for each rule in it.

**Effect in the trial.** About 10 and 9 rows per change instead of 43 and 39 separate reasons. Two rows per change, on average, are found only in untouched text. Rules that do apply still need their own result and evidence, so a change to sign-in or payments stays as much work as today.

**Fewer questions for the owner.** Sign-in rules were raised in 22 of 24 changes, and today the owner is asked each time. In 7 of the 22 the words were only in untouched text. There, the reviewer would confirm instead.

### Rule text to approve

GOV-DOD-007, "Rules left out". Today:

> Rules left out because the same trigger was not raised may share one reason. Only the owner rules out a whole facet that was declared or that the diff touches.

New:

> Rules left out because the same trigger was not raised, or does not apply although it was raised, may share one reason. Only the owner rules out the `auth` or `legal` facet when it was declared or when the diff touches it. The diff does not touch a facet that the report finds only in text that the change leaves as it was, unless the change affects its behaviour or protection. A reviewer who is not the author confirms every other facet that is ruled out.

GOV-DOD-008, fifth point. Today:

> Every result other than PASSED is listed by rule ID in the task, its report and the pull request before the merge is decided. NOT_APPLICABLE and PROOF_NOT_AVAILABLE are listed with their reason.

New:

> Every result other than PASSED is listed by rule ID, with its reason, in one results file, before the merge is decided. The task and the pull request link to that file. They also list by ID every rule that is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE, PROOF_NOT_AVAILABLE or due later, and say how many are NOT_APPLICABLE.

U12, the Verification lines of both rules, K082 and K099 change to match. GOV-DOD-009 stays as it is.

**This relaxes two things.** The owner no longer decides alone on facets other than `auth` and `legal`, which today's text can be read to require. And the list of rules that do not apply is written once instead of three times. No result, evidence or review is dropped.

**No separate form for "small" changes.** It would need a definition of small, and that is easy to misuse. The rows get fewer by themselves when a change is small.

## Fix 3: say when a project's instructions are outdated

**Change.** A new option of `gen_adapters.py` compares the generated block of a project with today's rules. It prints one line when rules are missing, changed or removed, or when a folder it points to does not exist. It prints nothing when the block is current or when there is none, and it changes nothing.

**Where it runs.** In the session-start step on the owner's machine that already refreshes the global rules. The project itself cannot check this on GitHub, because it has no copy of the harness. This adds one command to `~/.claude/settings.json`, outside the repository.

**Limit.** Only sessions on this machine show the line.

## Order of work

| Task | Content | Pull request |
|---|---|---|
| TASK-ENF-007 | Fix 1 and fix 3 | First |
| TASK-ENF-008 | Fix 2, with the two rule texts | Second, after the first is merged |

TASK-ENF-007 also closes what the review of D-125 left open: one inexact message and the seven missing tests.

**Files.** First: `check_outputs.py`, `rule_report.py`, `gen_adapters.py`, K100, README. Second: `rule_report.py`, K014, K082, K099, K100, the rule map if its text changes, README. Both: decision log, plan, requirements table and task records.

**Tests.** Each fix gets cases that fail before it. The 24 changes are run again, and the results are compared with this proposal. An independent reviewer tries each change to find a wrong pass.

**Undo.** Each pull request can be reverted alone. Fix 3 is removed by deleting its command.

## Not included

- Making the check block anything.
- Adding the check to other projects, or changing their files.
- A project that has no task records: it still gets a warning on every pull request. The owner decides per project how tasks are recorded.
- Finer word lists. Changing the money words, for example, helped in 1 of 24 changes.

## Decisions

1. Fix 1 as described?
2. Fix 2 with the two rule texts as written?
3. Fix 3, with the added command on the owner's machine?
4. Until when does the approval last?

**Evidence basis (AI-INSTR-004):** `trial` for the numbers, from a throwaway version of fix 1 and of the changed-line search. The results sheet and fix 3 were not built, so their benefit in daily use is unproven.
