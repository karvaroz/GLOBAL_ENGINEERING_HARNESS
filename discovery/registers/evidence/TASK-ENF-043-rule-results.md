# TASK-ENF-043: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task. The change puts approved texts into GOV-EXC-008, GOV-DOD-010 and TASK-ENF-028, and generates the rule index again. No program changes. The independent reviewer confirmed the answers at `1b76d8a`, apart from the row `auth`, where the reviewer reported and the owner decided; no rule text has changed since then.

## Report of applicable rules

[The report](TASK-ENF-043-rule-report.md) was made at commit `8006372`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123). No Python file changes |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | The approval pack, an approval record and the requirements table; they need no other trigger |
| Triggers that files cannot show | Declared: `delegation` (reviewing agent). `new-behaviour` does not hold: the command is the same |
| Other triggers | `removal`: lines are replaced, nothing is removed. `exception`: the file with the rules about waivers changes, but no waiver is created or used. `several-languages`: a sample record; this repository has English only |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change |

## Does not apply

26 of the marked rules that the report raised, and the 36 whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `auth` | Words in the generated index. No sign-in, session, permission or role of an application changes. Ruled out by the owner (APR-ENF-046) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `backend` | Words in the generated index. No service, endpoint, input or program changes | BE-ENG-001, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-BIZ-001, SEC-BASE-005 |
| `ai` | Words in the index that the change leaves as they were. No language-model feature | AI-LLMSEC-011, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `money` | A word in the plan. Nothing is sold, billed or paid | SEC-LOG-002, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | One task that applies approved texts, and one new dependency. No new project plan | PLAN-007 |
| Trigger not raised | That is the reason | The 36 rules that the report lists under "Trigger not raised" |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE. 62 are NOT_APPLICABLE.
