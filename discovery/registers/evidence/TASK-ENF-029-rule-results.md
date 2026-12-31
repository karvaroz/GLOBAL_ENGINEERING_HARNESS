# TASK-ENF-029: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change adds a reusable workflow for projects, the program with its steps, and their documents. The independent reviewer confirmed the answers, the last of them at 2b3312b. **The `auth` row waits for the owner.**

## Report of applicable rules

[The report](TASK-ENF-029-rule-report.md) was made at commit `480afde`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation --trigger dependency

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | The approval, the dependency records, the evidence and the requirements table are records of the change; `dependency` is declared for the scanners and actions |
| Conventions record (CQ-CONV-001, CQ-CONV-002) | Followed: only the standard library and `kb/tools/`; a program and its self-test in two files; planted faults |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE), `delegation` (reviewer agent), `dependency`. `dynamic-test` is not declared: the runs on GitHub test the workflow itself, with a made-up project, and send no request to an application |
| `removal` was detected | Lines were replaced. No file, check or rule is removed |
| `several-languages`, `exception` were detected | Samples and words in the self-test |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. The self-test uses the word PLANTED instead of a real-looking key. Output of the scanners is stored without the value of a secret (`--redact`), and all stored text goes through the filter for known kinds of secrets |
| SEC-INPUT-001 | The project, the folders of the other jobs and the answers of the scanners are untrusted input. Each folder must have the hash that its job gave; links make a folder unusable; an answer that is not the expected JSON is INCONCLUSIVE; the name of the run may hold only a few characters. Cases: `a_folder_that_was_replaced`, `hash_of_a_folder`, `tools_that_do_not_work`, `lockfiles`, `command_line` |
| SEC-INPUT-002 | Programs start with argument lists, never a shell. The workflow gives values of the event to its steps only as environment variables; `workflow_file` fails when an expression stands inside a command. Title and text of a pull request are searched for task IDs only |
| SEC-INPUT-003 | The audits go to registry.npmjs.org and packagist.org. Only the names and versions are taken from the manifest, so a registry, repository or ignore setting of the project has no effect (case `vulnerabilities`). The scanners have no network |
| SEC-ERR-001 | A tool that is missing, stops, takes too long or answers something unexpected gives NOT_RUN or INCONCLUSIVE, never PASSED; a job that did not end with success counts as missing. Cases: `tools_that_do_not_work`, `of_the_harness`, `no_outcomes`, `f19_a_job_that_did_not_end_well` |
| SEC-BIZ-001 | The misuse that matters is a pass that should not count: a replaced folder, a job that was skipped, a call without a pin, an author who answers under another task, a scanner switched off by the project, a second lockfile, a pull request to another branch. Each has a case; the last three were found or completed by the independent review. Code of the project can still fake its own job (R4, accepted until 2027-01-31) |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-033 has cases for F19, F20 and the rights of each job. They ran on GitHub too (TASK-ENF-029-workflow-tests.md). No open defect of a requirement was found |
| BE-ENG-001 | No service. One program for each step; nothing is repeated on its own, and each call has a time limit |
| SEC-ENV-002 | Each job may only read the repository, the clone keeps no token, and the workflow takes no secret. Checked by `workflow_file`; the logs of the first attempts on GitHub say `Contents: read` and `Metadata: read` |
| SEC-SUPPLY-001 | Both scanners, the rules and the actions are pinned to a digest or commit, with a record each (DEP-H002, H005 to H007). The images themselves were not scanned; they run without network and rights |
| SEC-SUPPLY-003 | Untrusted updates: every pin is a full commit or digest, and the tools must come from the commit of the workflow. The build machine `ubuntu-24.04`, with its npm, Composer and Docker, is kept by GitHub and not pinned. A pull request can change the call and its pin until the gateway works (THR-RUN-05, R5) |
| SEC-INTEG-002 | Tampering between the jobs: the hash of each folder is an output of its job, which code of the project in another job cannot change |
| SEC-TM-003 | New trust boundary "outcomes between the jobs of a run": in the threat model as THR-RUN-05 to 07. A replaced folder was not foreseen in the design and is added as THR-RUN-17, and a pull request to another branch, found by the review, as THR-RUN-18, and an old base as THR-RUN-19 |

## Does not apply

50 rules are NOT_APPLICABLE: 31 by the rows of the report that raised them, and the 19 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `data` | The words "schema" and "table". No database. The input and error rules have a result here | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | **Proposed; only the owner can rule this out.** Rule IDs, and the name of a test. No sign-in, session or permission of an application changes | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016 |
| `personal-data` | Words in the text and names of the self-test. The output holds file names, rule names, results and names of packages | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005 |
| `integration` | SEC-INTEG-002 and the input and error rules have a result here. No webhook, no sign-in to another service | SEC-ABUSE-001, SEC-INTEG-001, SEC-CRYPTO-001, SEC-BASE-016 |
| `backend` | The words are in documents and in the program. BE-ENG-001 and the input, error and misuse rules have a result here. No endpoint, session or cache | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-BASE-005 |
| `ai` | Text of other rules in the index. No model is called | AI-LLMSEC-011, SEC-ABUSE-001 |
| `delivery` | SEC-ENV-002 and SEC-SUPPLY-003 have a result here. The others need a server, a deployment or a running application, and there is none | OBS-MON-001, OBS-MON-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-015 |
| `money` | The word "plan" and the plan of the tasks. Nothing is paid or priced | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | Only a task record and its rows change. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, UX-A11Y-001, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-SALE-001, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-BASE-014, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

No rule is FAILED, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later. The task stays IN_REVIEW until the owner has answered the list of marked rules without a check.
