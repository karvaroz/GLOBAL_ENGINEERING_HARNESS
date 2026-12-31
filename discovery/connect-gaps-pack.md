# Two Gaps before the Starter Can Be Connected (Approval Pack)

**Prepared:** 2026-12-31 · **Request:** "Draft the proposal", in answer to "Shall I draft a proposal for the two gaps that block connecting the starter?" · **Applies to:** `main` at `f688e25` · **Input:** gaps 6 and 7 of the [trial report](registers/evidence/TASK-ENF-039-trial.md) · **Approver:** the KB maintainer · **Outcome:** all texts approved on 2026-12-31, until 2027-01-31 (APR-ENF-042); applied by TASK-ENF-042 (D-148)

This document itself changes no rule, program or task; TASK-ENF-042 applies the texts. Quoted texts are the wording; everything else explains it.

## 1. In short

A project gets connected with a list of its known problems. For the starter, the command `rule_verdict.py` would stop that step in two places without a good reason:

1. **It refuses known problems that a reviewer found, when a check exists for the rule.** That is right when the check can see the problem. For three of the starter's 14 entries it cannot, so no run will ever show them. The command refuses two of these three; the third (BSL-4) it accepts, although the text of the rule does not allow it.
2. **It does not accept "the rule does not apply" as the answer to a finding of a check.** The starter is a template. The owner decided that each project built from it chooses its own security level (the ASVS level, which says how strict the security requirements are; D-146). The command keeps asking the starter for one.

No project is connected, so nothing is broken today.

## 2. Decisions

| # | Decision | Effect | Recommended | Needed before |
|---|---|---|---|---|
| G1 | GOV-EXC-008: a reviewer's answer may prove a known problem that the check cannot show | More lenient than the text of today, under conditions. Stricter than the command of today, which accepts such an answer when it is recorded as a review | Approve | TASK-ENF-031 |
| G2 | GOV-DOD-010: three possible answers to a finding of a check, "does not apply" included | Clearer; the command becomes more lenient | Approve | TASK-ENF-031 |
| G3 | TASK-ENF-028 builds both into the command | Two more acceptance criteria. This does not approve building that task | Approve with G1 and G2 | TASK-ENF-028 |

G1 and G2 can be decided one by one. G3 then covers only what was approved.

## 3. The texts

### G1. GOV-EXC-008, "Proof"

**Today:**

> For each entry, the breach itself is confirmed on the main branch: by a run of the check there, or, where no check exists, by the answer of a reviewer who is not the author.

**New:**

> For each entry, the breach itself is confirmed on the main branch: by a run of the check there, or by the answer of a reviewer who is not the author. Where the rule map links a built check to the rule, the reviewer's answer counts only when it names each such check and says why that check cannot show the breach. This holds whatever proof the answer is recorded under. In addition, for each of these checks, one of two things is true: the check has finished on the whole main branch, with the same application files as the answer, and did not report the breach; or no run of the check can count here, and the owner has accepted, in a record that names the entry, the rule and the check, that the reviewer's answer stands in for it. A breach that one of these checks has reported is confirmed by its run only.

The two sentences after it stay as they are: that the file or the line exists is not enough, and a breach that only the change contains is never accepted.

**Example.** The browser setting in BSL-7 breaks a rule that has a check. The check looks for something else. The reviewer names the check and says so, and the check runs once over the whole project without reporting it. Then the entry counts.

**Why "the whole main branch".** CHK-SUPPRESSION-WAIVER normally reads only the lines that a change adds. Such a run says nothing about old problems.

**Why the owner may accept instead.** Some checks run the project's own code or need the running application, for example CHK-LINT-FORMAT-TYPES and CHK-A11Y-AUTO. A job that runs project code may answer only the proof "executed test" (GOV-DOD-011, "Code of the project"). As long as these checks work that way, the workflow cannot hand over a result of them that counts, and the entry could never count either.

### G2. GOV-DOD-010, "Findings of a check that only reports"

**Today:**

> For each finding that is new, or that is in a file that the change adds or alters and has no answer yet, a reviewer who is not the author says whether it is a breach. A breach is FAILED.

**New:**

> For each finding that is new, or that is in a file that the change adds or alters and has no answer yet, a reviewer who is not the author says whether it is a breach. The answer is one of three, with its reason: it is a breach (FAILED); it is none (PASSED); or the rule does not apply (NOT_APPLICABLE, given for each rule that the rule map links to the check and that applies to the change or project; "Confirmed" as described above; for a rule that applies through `auth` or `legal`, the owner confirms it too). When the remaining answers to a finding differ, the worst counts. An open breach of the same finding ends only as GOV-DOD-011 describes.

The next sentence stays: until each has an answer, the change is not merged.

### G3. TASK-ENF-028, `acceptance_criteria`

**Added:**

> A baseline entry that a reviewer confirmed for a rule with a built check counts only under the conditions of GOV-EXC-008, "Proof", whatever proof it is recorded under; each condition has a case in the self-test, and a run that read only the added lines does not count

> A confirmed NOT_APPLICABLE with a reason answers a finding of a check; an answer of the author, one without a reason, INCONCLUSIVE, and for a rule through `auth` or `legal` one without the owner, do not; neither does one given for only some of the rules linked to the check; when the remaining answers differ, the worst counts; an open breach ends only as GOV-DOD-011 describes

## 4. What happens to the starter's entries

Nine of the 14 entries stay as they are: eight have no built check, and the check of BSL-15 has shown its problem itself.

| Entry | Rule | Problem | With G1 |
|---|---|---|---|
| BSL-2, BSL-3 | SEC-SUPPLY-001 | Four development packages with known vulnerabilities (one entry for the proof by the check, one for the review) | No rule change needed. CHK-DEPS-VULN can show it, so its run in the workflow has to (TASK-ENF-029), and both entries are then recorded as found by that check. Until then they do not count |
| BSL-4 | UX-A11Y-001 | The page "not found" has the title of the home page | Counts with a reason and the owner's acceptance. CHK-A11Y-AUTO sees that a title exists, not that it is the wrong one |
| BSL-7 | QA-STRAT-010 | A browser test that fails once and then passes counts as passed | Counts with a reason and a run on the whole main branch. CHK-SUPPRESSION-WAIVER looks for skipped tests and suppressions, not for retries |
| BSL-14 | CQ-QUAL-002 | The code security scan has no local command | Counts with a reason and the owner's acceptance. CHK-LINT-FORMAT-TYPES runs the tools that exist and does not notice a missing one |

The two acceptances and the owner's own record for the security level are asked for when the starter is connected, not now.

## 5. Tried on a copy

A changed copy of the command ran on a copy of the starter (`da477af`). Nothing of this is in the repository.

| Case | Today | With G1 and G2 |
|---|---|---|
| Reasons for BSL-4, 7 and 14, acceptances and the owner's record are there | BSL-2, 3, 7 and 14 refused; the security level has no answer | Only BSL-2 and 3 refused; the security level is answered |
| No reason for BSL-4 | - | BSL-4 is refused too |
| No acceptance by the owner | - | BSL-4 and 14 are refused too |
| CHK-SUPPRESSION-WAIVER did not finish on the main branch | - | BSL-7 is refused too |
| BSL-2 and 3 recorded only as a review, not as a check | Both count, against the text of the rule | Both stay refused |
| "Does not apply" from the reviewer, without the owner (a sign-in rule) | - | Does not count |
| "Does not apply" from the author | - | Does not count |
| "Does not apply" without a reason, or INCONCLUSIVE | - | Does not count |
| One answer says that it is a breach | - | FAILED |

**What the trial did not test.** The runs on the main branch and the owner's acceptances were switches, not records. That a check reported the same breach itself, that its run had the same application files, and that a run read the whole branch was not checked by the changed copy. CHK-SUPPRESSION-WAIVER itself was run on the whole starter: it reports nothing, so not this problem either. For G2, every rule that can apply through sign-in or legal counted as one that does. A finding of a check that serves several rules, answers that differ, and an unclear or unexplained answer of the reviewer (instead of the owner) were not tried. The acceptance named the rule and the check, not the entry, and whether a run of the check could count was not checked. TASK-ENF-028 has to test all of this.

The self-test of the command ran with the changed copy. Two of its cases (`baseline_found_by_a_check`, `baseline_check_not_built`) fail, both because they expect the old wording of the refusal; the entries in them are still refused. TASK-ENF-028 would adapt them.

## 6. Risks and limits

- **A reviewer may be wrong about what a check can see.** The conditions narrow this: the check has finished without reporting the problem, or the owner has decided, and the reason is there to read. The entry still needs a finding, a task, a date and the owner's approval.
- **"Does not apply" could become the easy answer.** It needs a reason and a reviewer who is not the author, and for sign-in and legal rules the owner too. When a check serves several rules, it has to be given for each of them that applies.
- **The command cannot judge a reason.** It can only see that there is one and that it names the check.
- **Still in the way of connecting the starter, and not part of this document:** the workflow and the check plan (D-145), five answers on sign-in rules that a later review made stricter, and the missing report of applicable rules.

**Evidence basis (AI-INSTR-004):** `trial`: a changed copy against the present one, on one project, by the author of this text. `observed` for both gaps.
