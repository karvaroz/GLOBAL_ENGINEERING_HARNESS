# TASK-ENF-011: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change adds a report to the index generator, a data file with the domain of each document, a register of bypass test runs, and the first run. The independent reviewer confirmed the answers at `bf4e062`.

## Report of applicable rules

[The report](TASK-ENF-011-rule-report.md) was made at commit `1e31f02d75a685bf05bfe6211886fcb98b7efc33`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0. The earlier report was replaced after the first review.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | README, the requirements table and three evidence files. They describe the change; they need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agents). `harness` was detected |
| `removal` was detected | Lines were replaced in documents and records. No file, function, check or rule is removed |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | Each row of the domains file and of the bypass runs is checked: known document or test, one row each for domains, a real date that is not in the future, a commit, a known result and an existing evidence file. Self-test: eight wrong runs, a missing, a double, a misspelled and an unknown domain |
| SEC-INPUT-002 | The path of an evidence file must stay inside the repository; one that leaves it is refused (self-test). No command is built from a cell, and text from a record cannot leave its table cell (self-test) |
| SEC-ERR-001 | When a waiver, a run or the table of tests cannot be read, no report is printed; the reason is shown and the exit code is 1, or 2 for a missing source. The self-test covers wrong runs and an unreadable waiver |
| SEC-BIZ-001 | The misuse that matters is a report that claims more than is true. The first review found one wrong number (69 instead of 65). Self-test: the numbers in sections 3 to 7 and 9 are counted a second time, domains add up to the total, a test that has not run says so, the latest run counts, an expired waiver is marked, and with no enforced area the report says that no rule is enforced |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-022 is covered for the harness's own parts; the parts of a project are TASK-ENF-016 and step 4. REQ-ENF-026 is covered for the gap list: the report names every rule without a working check by ID. The list of rules without an answer, for a change and a project, is TASK-ENF-016 |
| BE-ENG-001 | One process with no cache on disk, queue, retry or network. The report takes under a second |

## Does not apply

56 rules are NOT_APPLICABLE: 26 by the rows of the report that raised them, and the 30 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `data` | Words in code and test data. No database | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Names of rules and domains in data files. No sign-in, session or permission changes. Ruled out by the owner (APR-ENF-021) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | A test identity (`t@t`) and a word list. No personal data is read or stored | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | The input rules have a result above. The change adds no language-model feature to an application | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. The generator reads files of this repository, as the other tools do. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `money` | Raised by the word "total". Nothing is sold, billed or paid | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | PLAN-007: only a task record changes. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, UX-A11Y-001, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
