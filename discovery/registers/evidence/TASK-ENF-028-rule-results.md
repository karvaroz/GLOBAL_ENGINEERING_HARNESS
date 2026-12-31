# TASK-ENF-028: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change lets `rule_verdict.py` read the folder of a run, adds four answers to the result records (K117) with samples, and one field to the outcomes of a run (K120). The independent reviewer confirmed the answers at 6f523b9, all but the `auth` row. Only the owner can rule that one out, and it is still open.

## Report of applicable rules

[The report](TASK-ENF-028-rule-report.md) was made at commit `cf080a0`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | The approval, the planted faults and the requirements table are records of the change. They need no other trigger |
| Conventions record (CQ-CONV-001, CQ-CONV-002) | Followed: the program and its self-test stay in their two files; only the standard library and `kb/tools/`; errors by type only; planted faults. `rule_verdict.py` imports `run_checks.py` when a run is given, and that file imports `rule_verdict.py`. The import is inside the function that needs it, so loading either file works |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agent). `harness` was detected |
| `removal` was detected | Lines were replaced. No file, check or rule is removed |
| `several-languages`, `exception`, `file-upload` were detected | Samples and words in the self-test |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. The self-test builds its made-up key from two parts and shows that the output does not hold it (`what_test_code_can_write`) |
| SEC-INPUT-001 | The folder is untrusted input. It has to be outside the repository; links, pipes and more than 5,000 files or 300 MB are refused; each `run.json` is read with every key once and checked against K120; entries, test cases and checks that are not in the plan or catalog, or not linked to a rule, are refused and listed; a name with other characters is shown as "(no name)". Cases: `folder_that_cannot_be_used`, `what_test_code_can_write` |
| SEC-INPUT-002 | No command is built from the folder. git runs with argument lists. The files that an outcome names are only looked up in the list of hashes, never opened by that name |
| SEC-ERR-001 | Every error gives a worse result, never PASSED: exit code 2, or a reason to stop. A FAILED for this commit counts also when the folder cannot be used |
| SEC-BIZ-001 | The misuse that matters is a pass that counts and should not. Cases F8, F9, F15, F16, F26 and F27, a plan without approval, an old run, a waiver for something else, a preview as first status, answers that leave out a rule, and a baseline entry beside a check. Code of the project can still fake its own job (F17; R4, accepted until 2027-01-31) |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-028 has cases for every criterion of the task: `run_of_a_change` (F8, F9), `files_that_are_watched` (F15), `what_test_code_can_write` (F16, F17), `f26_status_of_the_main_branch`, `files_that_a_test_covers` (F27), `outage`, `first_status_is_no_preview`, `known_gaps`, `baseline_proof_beside_a_check`, `answers_to_a_finding`. No new defect of a requirement was found |
| BE-ENG-001 | No service. One local program that reads files; no queue, retry or network of its own |

## Does not apply

56 rules are NOT_APPLICABLE: 30 by the rows of the report that raised them, and the 26 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `api` | A made-up file of an earlier self-test case. No endpoint. The input, error and misuse rules have a result above | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-LOG-002, SEC-ABUSE-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `data` | The word "schema", and a made-up table in a sample: a JSON format. No database. The input and error rules have a result above | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | **For the owner to rule out.** Words: rule IDs, and names of sample tests. No sign-in, session or permission of an application changes | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | Made-up names of the self-test. The output holds IDs, results, times and file names | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `integration` | No other service is called | SEC-INPUT-003, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `significant-decision` | Raised by the decision log. The trust boundary "project code to the verdict" is in the threat model already, and the change follows DESIGN-ENF-003 and ADR-006 | SEC-TM-003 |
| `file-upload` | A made-up file of an earlier self-test case. Nothing is uploaded | SEC-INPUT-004 |
| `money` | The word "plan". Nothing is paid or priced | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | PLAN-007: only a task record and its rows change. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, UX-A11Y-001, AI-LLMSEC-011, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-CLIENT-001, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

No rule is FAILED, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later. The `auth` row waits for the owner.
