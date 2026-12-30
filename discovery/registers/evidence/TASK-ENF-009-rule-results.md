# TASK-ENF-009: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change moves the 62 draft rows of recommended rules into the rule map and adds a row for FE-JS-002, which is newer than the draft. It adds the columns `level`, `evidence` and `exception`, makes CHK-KB-RULE-PROOF check them, and lists recommended rules in their own section of the report. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-009-rule-report.md) was made at commit `8791b3a39abdb4d45687c37cba86dfa7edfc44ce`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0. An earlier report, made at `b0bc7b8`, was replaced after the first review.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | Descriptions of the change, two approval records, this task's report and results and the draft map that was moved. They need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE). `harness` was detected |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | Every cell of the map is compared with a list of known values; a value that is unknown, empty or repeated fails the check. Self-test: 61 planted problems, 17 more than before. The size limit of the CSV reader stays |
| SEC-INPUT-002 | No command, query or path is built from a cell of the map |
| SEC-ERR-001 | A row that cannot be read fails the check, and a row with an unknown level stops the report with exit code 2. Self-test of both |
| SEC-BIZ-001 | The misuse that matters is a recommended rule that hides or replaces a mandatory one. The level must equal the rule text (4 planted problems), and the report keeps the two apart. The mandatory lists of this repository are the same before and after, for the whole project and for a change |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-011 is covered in part: the index and the playbook criteria are TASK-ENF-010. REQ-ENF-013 is covered in part: results for recommended rules are TASK-ENF-015 and 016. The requirements table says so |
| BE-ENG-001 | One process, with no cache, queue, retry or network. The report reads the map twice, which adds a few milliseconds |

## Does not apply

56 rules are NOT_APPLICABLE: 39 by the rows of the report that raised them, and the 17 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `ui` | No screen or page. The words are in test data | UX-A11Y-001, FE-ENG-001, SEC-CLIENT-001, SEC-BASE-003, SEC-BASE-005, UX-UI-002, UX-UI-003, UX-UI-004 |
| `api` | No endpoint. The words are in test data | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-LOG-002, SEC-ABUSE-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `data` | Words in test code. No database or stored data | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Names of rules and triggers in the map. No sign-in, session or permission changes. Ruled out by the owner (APR-ENF-021) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | A pattern list and test data. No personal data is read or stored | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `legal` | Test text that the change leaves as it was. No legal text or duty changes. Ruled out by the owner (APR-ENF-021) | LEGAL-DOC-001, LEGAL-SALE-001 |
| `integration` | Raised because the programs start git, a local command. No connected service | SEC-INPUT-003, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | The input rules have a result above. The change adds no language-model feature to an application | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `dependency` | No package is added. The words are in test data | SEC-SUPPLY-001 |
| `significant-decision` | Raised by the decision log. SEC-TM-003: the tools read the same files as before. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `file-upload` | No upload. The words are in test data | SEC-INPUT-004 |
| `money` | No payment or price. The words are in the plan and in test data | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | PLAN-007: the plan only records an approval that was given. It makes no new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-003 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
