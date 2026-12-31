# TASK-ENF-039: Assessment of the Starter and Trial of Five Changes

**Date:** 2026-12-31 · **Starter commit:** `a73a6d3` · **Harness commit:** `1442777` · **Approval:** APR-ENF-030 · **Changed in the starter:** nothing on its main branch. The records are on the branch `enf-039-assessment` (last commit named in the task record of the starter), not merged

## In short

- The starter is sound for a template. Two defects should be fixed before anything is built on it: session cookies in responses that a cache may store, and new database functions that stay open to everyone.
- Of the 91 rules that decide most, 33 can be closed today. Most of the others need a test or check that a program has to run (TASK-ENF-026 to 028).
- **The command stops small changes too often: 50 of 117 stops (43 %) had no good reason.** The proposed limit for making it required is 1 in 10.
- **The command alone does not name a planted breach.** The independent review found both. A recorded breach of any rule stops the change, but a missing answer to the rule for row-level security is only listed, so nobody has to look at it.

**After the assessment, the same day:** the owner approved the fixes of the two defects, the list of known problems and the conventions record (D-145). Both fixes are made, shown with a real test user and a local database, and approved by an independent session. The first version of the cookie fix lost its effect when a session was renewed and refused in the same request; the review found that. 14 entries are left, because the new tests solved one. The counts below describe the state before the fixes. They also use the first answers; a later review made five answers on sign-in rules stricter ([results file](TASK-ENF-039-rule-results.md)). The records of the starter have to follow before it is connected.

## Assessment

| Measure | Result |
|---|---|
| Rules answered | 91 of 91, by one session and checked by another |
| Worst answer per rule | 19 passed, 31 do not apply, 7 breaches, 5 unclear for the owner, 29 not run |
| Closed for the command | 33 of 91. An answer of a reviewer does not replace an executed test |
| Answers that the second session changed | Among others: 1 breach added (SEC-AUTHZ-006), 1 dropped (SEC-SUPPLY-003), 3 process rules do not apply, 2 are a duty of the harness |
| Findings | 13: 3 medium, 10 low. Each has a task |
| Breaches that may not be in a baseline | FND-001 (exposes sessions once there are users). FND-002 only with a statement of the reviewer and the owner |
| Proposed baseline | 15 entries for 11 findings |
| Preview of the first status, on a copy that assumes the two fixes and an approved baseline; neither exists yet | NOT_COMPLIANT, with 15 entries. 398 rules then apply to the whole project: 31 passed, 30 do not apply, 1 inconclusive, 336 not run |

The audit report, the findings, the results, both status previews and the evidence are in the starter's branch, under `docs/reviews/` and `docs/registers/`.

**Settled as true, false or unclear, counted by rule over all rules, not only the 91.** The first session reported a breach of 33 rules. The second session called 15 true, 5 unclear and 13 no breach today. It added 1 rule that the first session had passed (SEC-AUTHZ-006). A third session answered the two findings of checks: LEGAL-OBL-001 is broken, SEC-TM-009 depends on the owner's answer about the threat model. So 17 rules are broken, and the 13 findings cover them.

## Trial of five changes

On a temporary copy with both defects fixed and a baseline of 14 entries in place; the 15th was found after the trial. Each change had a task and an approval, and no review yet, so that every open answer shows. The reviewer was not told that breaches were planted.

| Change | Rules that stop it | With reason | Without | Command | Review found |
|---|---|---|---|---|---|
| 1. Text on the home page | 19 | 7 | 12 | 1.8 s | Formatting |
| 2. New function with tests | 8 | 6 | 2 | 1.8 s | Nothing |
| 3. Title for the page "not found" | 24 | 11 | 13 | 1.7 s | No test for a corrected defect |
| 4. New table, **planted: no row-level security, full rights for signed-in users** | 34 | 19 | 15 | 1.8 s | The planted breach, critical |
| 5. New endpoint, **planted: no sign-in check, unchecked input, internal error text** | 32 | 24 | 8 | 1.7 s | The planted breaches, medium |
| **Total** | **117** | **67** | **50** | | |

- **Time:** the command needs about 2 seconds. The reviewing agent needed 159 seconds for all five together. Its time per change is not known, because it judged several at once, and the time for the author to write the answers was not measured.
- **What was counted:** the 117 stops that name a rule. 17 more name none; 10 of them are not about the change. With them the share is 45 %.
- **Stops without a reason, most often:** SEC-SECRETS-002 (5 of 5), PLAN-007 (4), SEC-BASE-003, SEC-INPUT-002, SEC-BASE-005 and SEC-CRYPTO-001 (3 each).
- **Two findings of checks stopped every change**, CHK-ASVS-LEVEL-RECORDED and CHK-LEGAL-REGISTER, because the assessment had recorded no answer to them. That was a gap of the assessment. With the answers recorded since then, the stop for the legal register is gone (rerun by a reviewer). The stop for the ASVS level stays on every change. The owner has decided since then that it does not apply to the starter (D-145), but the command does not count that answer (gap 7).

**Were the planted breaches noticed?**

| Planted in | Command | Other checks | Review |
|---|---|---|---|
| Change 4 | Asks for an answer to SEC-AUTHZ-001 and SEC-AUTHZ-006, which cover it. Missing answers to SEC-SUPA-001 and 002, the rules about exactly this, are only listed | `check_supabase.py` fails and names the table. The command does not run it. Semgrep, lint and types find nothing | Found |
| Change 5 | Asks for SEC-AUTHZ-001, SEC-INPUT-001 and SEC-ERR-001, which cover it. SEC-NEXT-001 is only listed | Semgrep, lint and types find nothing | Found |

So the stop worked in both cases, because somebody has to answer. It depends on the honesty and care of that answer.

## What follows for the harness

| # | Gap | Proposal |
|---|---|---|
| 1 | A missing answer to an unmarked rule is only listed, because no area is decided yet. That also holds for rules without any exception, such as SEC-SUPA-001 | Let every rule with exception `none` need an answer. Changes rule texts: owner |
| 2 | 43 % of the stops have no reason | Correct the triggers of the six rules above first |
| 3 | A task of type BUGFIX does not raise the trigger `bug-fix`, so QA-STRAT-007 does not appear | Raise it from the task type. The rule is then listed, not a stop, until its area is decided |
| 4 | The command does not run or read `check_supabase.py` | Part of TASK-ENF-026 to 028 |
| 5 | SEC-NEXT-001 has no way for an endpoint that is public on purpose, such as `/health` | Owner decides on the rule text |
| 6 | Connecting the starter would stop at 4 of the 14 entries, although the project status counts them: a check exists for their rules, so a run has to show the problem (GOV-EXC-008). For QA-STRAT-010 and CQ-QUAL-002 the existing check does not look at that problem at all | Accept a reviewer's answer where the check cannot see the problem; this changes the text of GOV-EXC-008, so the owner decides. For the others, the runs of TASK-ENF-026 to 029 |
| 7 | "Does not apply" is not counted as the answer to a finding of a check, only "passed". The missing ASVS level of the starter would therefore stop every change, against the decision of the owner | Count a confirmed "does not apply" |

TASK-ENF-032 (make it required) should wait until 1 to 3 are settled, and connecting the starter (TASK-ENF-031) also until 6 and 7 are, besides the conditions in the implementation plan. For 5, a text is proposed in `discovery/public-endpoint-rule-pack.md`.

**Data:** [the stops of each change, the answers of the reviewer and the output of the other checks](TASK-ENF-039-trial-data.json). The fingerprints of findings are cut to 40 characters there.

## Limits

- Five changes by one author, judged by one agent. The share of stops without a reason is an estimate for small changes, not for larger ones.
- A real refresh of a session with a real user, and a real cache, were not tested.
- Nothing hosted was looked at. The reviewers are agents.
- The known limits of TASK-ENF-017 (old problem taken for new, changed breach not noticed) were not measured again.
