# TASK-ENF-019: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change makes a missing or outdated report of applicable rules stop a merge in this repository.

## Report of applicable rules

[The report](TASK-ENF-019-rule-report.md) was made at commit `c265059bbee70a6713022dc89ee609b80311143b`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0. It replaces earlier ones, from before the first review, before main was brought in with D-137, before the opening text of the program was corrected, and before the conventions record was added.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation --trigger bug-fix

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | The requirements table, the corrected results file of TASK-ENF-018, the two approval records, the conventions record, and the earlier report and results of this task. They describe the change and need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE), `delegation` (reviewer agent) and `bug-fix` (planned tasks, records that git ignores) |
| `removal` was detected | Lines were replaced. `records_in_change` became `unchanged_files` and `is_unchanged`, with the same purpose. No check or rule is removed |
| `several-languages` was detected | A sample file of the conventions check. The repository has no translated interface |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | Inputs: task, approval and waiver records, the attached report, the base name and the paths git prints. A malformed record fails by name; a base that git does not know fails the check. Record text is only printed to the job log, and line breaks in it are escaped |
| SEC-INPUT-002 | git is started from a list of arguments, without a shell, and the base comes after `--end-of-options`. The workflow passes the base branch through an environment variable in quotes. Semgrep 1.140.0 (p/python, p/github-actions, p/security-audit): no finding in the changed program and workflow |
| SEC-ERR-001 | A comparison that is not possible, an unreadable report and an unexpected error fail the check. When git cannot name the unchanged files, every task is judged, which is the stricter result. The workflow step has no `continue-on-error`, so a crash or the time limit fails the job. Self-test: "an unknown base", "git is not installed", "an unexpected error", "git ls-tree fails" and others |
| SEC-BIZ-001 | Abuse cases: a planned task that covers the file, a report of an earlier change, a cut report, a waiver that is over or for another rule, and a record that git ignores all fail. 38 faults planted by the author in the changed functions: all caught; 33 by the reviewer: one real miss, which has a case now. Not refused, and stated in K100 and the decision log: a file added to a started task approved before D-124 (a warning), changing the check or workflow itself, a false reason in U13, wrong answers, and FAILED or NOT_RUN results |
| SEC-SUPPLY-003 | One workflow, one job, triggers `pull_request` and push to `main`, permission `contents: read`, no secrets, credentials not kept after checkout, action pinned by commit. The changed step adds no action, permission or download. Nothing is deployed |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-003, 004 and 010 are covered in part: the report stops a merge here; rules without proof, reason or waiver do not yet (TASK-ENF-015, 016), and no project is blocked. The requirements table says so |
| BE-ENG-001 | One process with no cache, queue, retry or network. The step takes a few seconds and has a limit of 3 minutes |

## Does not apply

55 rules are NOT_APPLICABLE: 32 by the rows of the report that raised them, and the 23 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `ui` | Words in a check of interface records. No interface | UX-A11Y-001, FE-ENG-001, SEC-CLIENT-001, SEC-BASE-003, SEC-BASE-005, UX-UI-002, UX-UI-003, UX-UI-004 |
| `data` | Words in code and test data. No database | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `personal-data` | A test identity (`t@t`). No personal data is read or stored | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `backend` | The input, error, misuse and reliability rules have a result above. The others need an endpoint, a session or an outbound request, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `delivery` | SEC-SUPPLY-003 has a result above. The others need a running application, a host or a production configuration. The job only checks files | OBS-MON-001, OBS-MON-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-015 |
| `significant-decision` | The place of the check and its limits were decided in ADR-005 and its threat model. No new trust boundary | SEC-TM-003 |
| `money` | The word is in the plan and in test data. No payment or price | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | Two task records and one row in an existing plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, AI-LLMSEC-011, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, LEGAL-SALE-001, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-INPUT-004, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-BASE-014, SEC-SUPPLY-001 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
