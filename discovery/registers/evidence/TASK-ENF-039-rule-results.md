# TASK-ENF-039: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task for the change in this repository: records, a trial report and a proposed text. It changes no program, rule or check. The starter has results of its own on its branch. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-039-rule-report.md) was made at commit `4a6fc28`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation --trigger assessment

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | An approval record, the trial report, the traceability table, and this file with its report. They need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE), `delegation` (reviewing agents) and `assessment` (the starter was audited) |
| `removal` was detected | Lines were replaced in documents. No file, function, check or rule is removed |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. The security pass of the independent review of pull request 38 found no private data |

## Does not apply

36 of the 37 marked rules that the report raised, and the 26 whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `assessment` | The audit is about the starter, and its answers are records there. This change builds no application or workflow | REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, SEC-BASE-011 |
| `api` | A proposed rule text about endpoints. No endpoint is added or changed | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-LOG-002, SEC-ERR-001, SEC-ABUSE-001, SEC-BIZ-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `auth` | Words in the data of the trial. The proposed rule text for a public address, D-145 and APR-ENF-031 also speak about sign-in and permissions. The change has no sign-in, session or permission code, setting or rule in force of this repository. **Only the owner can rule this out; the owner is asked before the merge** | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | Words in a record and in the data of the trial. The trial used invented data | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `new-behaviour` | Declared for the type of the task. This repository gets no new behaviour; the fixes are in the starter | REQ-ENG-003, SEC-BIZ-001 |
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `money` | Words in the data of the trial and in the plan. Nothing is sold, billed or paid | SEC-LOG-002, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | One task record and one line of the plan change. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | The 26 rules that the report lists under "Trigger not raised" |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE. The row `auth` waits for the owner.
