# TASK-ENF-039: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task for the change in this repository: records, a trial report and a proposed text. It changes no program, rule or check. The starter has results of its own on its branch. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-039-rule-report.md) was made at commit `2f21e13`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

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

## Sign-in rules, one by one

The owner decided on 2026-12-31 that the sign-in rules apply to this change (APR-ENF-038). The change itself adds no sign-in, session or permission code. What it reports on, and what this task altered, is the starter, so each rule is answered for the whole starter at its commit `fba00a3`. The later commits there change only records. The answers are those of the independent sessions R1 and R4, stored in the starter as `review-R1.json` and `review-R4.json`. The worst part decides (GOV-DOD-008). The reviewer of this change compared them with the pass conditions of K058 and made five of them stricter: SEC-AUTHZ-004, 005 and 006, SEC-BASE-005 and SEC-LOG-002. This table has the stricter answers.

| Rule | Result | Why |
|---|---|---|
| SEC-AUTHN-001 | NOT_RUN | Test passed: the only protected resource refuses a caller without sign-in. No test uses invalid credentials, and the automatic check does not exist |
| SEC-AUTHN-002 | NOT_RUN | No test of repeated failed sign-ins against the sign-in service |
| SEC-AUTHN-003 | NOT_RUN | Review passed: the settings in the repository are sound. The tests of the sign-in service were not run, and encryption needs a hosted project |
| SEC-AUTHN-004 | NOT_RUN | No test whether sign-up and recovery reveal that an account exists |
| SEC-SESS-001 | FAILED | Session cookies lack the Secure attribute (FND-005, low, TASK-START-005, due 28 February 2027, entry BSL-1 of the list that the owner approved). The other session tests were not run |
| SEC-SESS-002 | NOT_APPLICABLE | No request changes data |
| SEC-AUTHZ-001 | PASSED | Review and test: the only table refuses every operation |
| SEC-AUTHZ-002 | NOT_APPLICABLE | The interface shows no restriction |
| SEC-AUTHZ-004 | BLOCKED | Test passed: no access to rows of other people. There is no matrix of roles and permissions to test against (QA-PERM-001); each project writes one with its first role |
| SEC-AUTHZ-005 | BLOCKED | Review and test passed. The owner has accepted the results for these records only, not the access design of the starter |
| SEC-AUTHZ-006 | NOT_RUN | Database tests passed for rights, row-level security and, since the fix of FND-002, new functions. No test shows that a role cannot raise its own rights, and encrypted connections need a hosted project |
| SEC-LOG-002 | NOT_RUN | No test shows that sign-ins at the sign-in service and refused permissions are logged. The application itself has no security event yet |
| SEC-ABUSE-001 | NOT_RUN | No test of request limits. The application sets none |
| SEC-CRYPTO-001 | NOT_RUN | Review passed: the platform does all cryptography, and no key is in the code. The list of allowed methods, the records of the keys, the test of encrypted connections and the automatic check do not exist |
| SEC-BASE-005 | NOT_RUN | Review and tests passed since the fix of FND-001: responses that change the session forbid storing. No test with two users and a real shared cache was made |
| SEC-BASE-011 | PASSED | Review and record: `docs/security/threat-model.md` of the starter |
| SEC-BASE-016 | PASSED | Review |
| SEC-TM-003 | PASSED | Review: every element and flow has an answer in every category |

**The proposed text H1** loosens SEC-NEXT-001 for public addresses. It allows no protected operation without sign-in, because the answer must be a constant. SEC-AUTHN-001 asks for a recorded reason for each public address, and the text asks for the same.

## Does not apply

18 of the 37 marked rules that the report raised, and the 26 whose trigger was not raised. The 18 sign-in rules are answered above, also where another row raised them. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `assessment` | The audit is about the starter, and its answers are records there. This change builds no application or workflow | REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003 |
| `api` | A proposed rule text about endpoints. No endpoint is added or changed | SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-BIZ-001, SEC-BASE-003, SEC-BASE-014 |
| `personal-data` | Words in records and in the data of the trial. The trial used invented data | LEGAL-DOC-001, PRIV-DATA-001 |
| `new-behaviour` | Declared for the type of the task. This repository gets no new behaviour; the fixes are in the starter | REQ-ENG-003, SEC-BIZ-001 |
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR | None besides the sign-in rules above |
| `money` | Words in the data of the trial and in the plan. Nothing is sold, billed or paid | SEC-BIZ-001 |
| `planning` | Two task records and one line of the plan change. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | The 26 rules that the report lists under "Trigger not raised" |

## Open

- **FAILED (1):** SEC-SESS-001.
- **NOT_RUN (9):** SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005.
- **BLOCKED (2):** SEC-AUTHZ-004, SEC-AUTHZ-005.
- **NOT_APPLICABLE:** 2 sign-in rules, and the rules of the section "Does not apply".

These results are due before the task is done. TASK-ENF-039 therefore stays IN_REVIEW and does not become VERIFIED while they are open. The owner accepted them as a group for the merge of these records, after the report of the reviewer (GOV-DOD-007, APR-ENF-038).
