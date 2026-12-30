# TASK-ENF-014: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change applies approved rule texts, and adds a record format, a report-only check with samples, and a trigger. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-014-rule-report.md) was made at commit `148b439`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | README, documents, data files and samples of the check. They describe or test the change; they need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agents). `harness` was detected |
| `removal` was detected | Lines were replaced in documents, data and records; the older wording of ARC-DES-013 and BE-ENG-002 was replaced as approved. No file, function, check or rule is removed |
| `several-languages`, `dependency` and `delivery` were detected | They come from samples of the check: a record with three languages, a `package.json` without dependencies and a `Makefile` that prints a word |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | Inputs: the record, the names in the project's manifests and the approval records. The record is checked field by field. Tested: 23 invalid samples, a key given twice, wrong JSON, 200,000 nested levels, a path longer than 4,096 characters, a character that no file name can hold, a `Makefile` with a line of 1.5 million characters. All are reported or passed over, not trusted, and end in seconds. Output is only the place of a problem, never the text of the record |
| SEC-INPUT-002 | Links, the path of the record and manifests must stay inside the project after symbolic links are resolved; eight self-test cases. Static analysis at `148b439`: [one result](TASK-ENF-014-static-analysis.json), on a line older than this change, settled as no injection. Command names are compared with the names in the manifests; none is run and none reaches a shell. Messages name the place of a problem, never the text of the record |
| SEC-ERR-001 | A record that cannot be read gives WARN with the reason, never PASS. A malformed record gives FAIL. With no readable manifest the check says that it could not look up the commands. Tested: an unexpected error in this check becomes its own FAIL with the type of the error only, and the other checks still give their results |
| SEC-BIZ-001 | The misuse that matters is a record that is taken for proof. The PASS message says "this does not show that the code follows it"; an approval that is not found gives WARN; the check stays report-only (self-test) |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-014 is covered: a topic without a convention, a source, or a check or "review" makes the record invalid. Running the project's own checks is step 4, as the requirements table says |
| BE-ENG-001 | One process that reads files; no cache on disk, queue, retry or network |

## Does not apply

56 rules are NOT_APPLICABLE: 46 by the rows of the report that raised them, and the 10 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `ui` | Words in patterns and test data. No interface. The input and error rules have a result above | UX-A11Y-001, FE-ENG-001, SEC-CLIENT-001, SEC-BASE-003, SEC-BASE-005, UX-UI-002, UX-UI-003, UX-UI-004 |
| `api` | Words in the pattern file. No endpoint. The input, error and misuse rules have a result above | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-LOG-002, SEC-ABUSE-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `data` | The word "schema": a JSON format. No database | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Names of rules and profile sections. No sign-in, session or permission changes. Ruled out by the owner (APR-ENF-021) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | Words in rule texts and profiles. No personal data is read or stored | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `legal` | Words in the pattern file. No published legal text and no sale. Ruled out by the owner (APR-ENF-021) | LEGAL-DOC-001, LEGAL-SALE-001 |
| `integration` | Words in the pattern file. No connection to another system | SEC-INPUT-003, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | The input rules have a result above. The change adds no language-model feature to an application | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `delivery` | A `Makefile` that is a sample. Nothing is deployed | OBS-MON-001, OBS-MON-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-003 |
| `dependency` | A `package.json` that is a sample and lists no dependency | SEC-SUPPLY-001 |
| `significant-decision` | Raised by the decision log. The check reads files of the project, as the other record checks do. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `file-upload` | Words in the pattern file. No upload | SEC-INPUT-004 |
| `money` | The words "currencies" and "total". Nothing is sold, billed or paid | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | PLAN-007: only a task record changes. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
