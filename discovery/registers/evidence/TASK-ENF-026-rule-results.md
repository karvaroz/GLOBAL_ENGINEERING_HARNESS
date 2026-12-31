# TASK-ENF-026: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change applies nine approved texts to two rules and one review question, adds one sentence to the check catalog, and generates the rule index again. No program changes. The independent reviewer confirmed the answers at `02f35f4`; the marked rules are the same since then.

## Report of applicable rules

[The report](TASK-ENF-026-rule-report.md) was made at commit `91df304`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123). No Python file changes |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | Documents and records of the change; they need no other trigger |
| Triggers that files cannot show | Declared: `delegation` (reviewer agent). `new-behaviour` does not hold: no user can do something new, and the command is the same |
| `removal` was detected | Lines were replaced, as approved. No file, function, check or rule is removed |
| `several-languages` was detected | A sample record lists three languages. This repository has English only |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks on `kb/01-governance`, 2026-12-31: no leaks. The secret scan of the pull request covers the whole change |

## Does not apply

62 rules are NOT_APPLICABLE: 26 by the rows of the report that raised them, and 36 whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `auth` | Words in the generated index and in the table of review questions, on or near the changed lines of GOV-DOD-010 and 011. No sign-in, session, permission or role changes. The reviewer found no real sign-in, session, permission or legal text. **Only the owner can rule this out; the answer is open** | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `backend` | A word in the generated index. No service, endpoint, input, error path or program changes | BE-ENG-001, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-BIZ-001, SEC-BASE-005 |
| `ai` | Words in the index that the change leaves as they were. No language-model feature | AI-LLMSEC-011, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. The decision itself is ADR-006, with its threat model, both approved (APR-ENF-027). This change adds no trust boundary | SEC-TM-003 |
| `money` | A word in the plan. Nothing is sold, billed or paid | SEC-LOG-002, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | Only the state of tasks changes in the plan, and one condition is added. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | The 36 rules under "Trigger not raised" in the report |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later. The owner's answer on the `auth` row is missing.
