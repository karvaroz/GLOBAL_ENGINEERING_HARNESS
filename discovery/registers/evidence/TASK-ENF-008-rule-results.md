# TASK-ENF-008: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change is a new section in the report of applicable rules, two rule texts that the owner approved word for word, the places that follow them, and three small leftovers of D-128. The answers are the author's proposal. An independent reviewer confirmed them at `1de58dc` (third review). The records of the merge decision came later.

## Report of applicable rules

[The report](TASK-ENF-008-rule-report.md) was made at commit `cc2f9ec2068c000fe1ed22f672a51781207766a8`, with no uncommitted files, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger harness --trigger delegation --trigger new-behaviour --trigger ai

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | Descriptions of the change, records and the list of planted faults. They need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE), `ai` (agents follow K082 and read the report), `delegation` (the reviewer is a separate agent) |

Earlier reports, made at `f343ed1` and `190b2f8`, were replaced, because the program changed: after the first review, and when D-129 was brought in with the tests of the second review.

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | The section reads the same project files as before. File names go through the same function that removes characters that could change the table. Self-test: contents never appear in the report. The number of lines and of equal pairs that are compared is limited (self-test: 20,000 equal lines); above it the text counts as changed. The time limit of the command stays |
| SEC-INPUT-002 | No new command, query or path is built from project text |
| SEC-ERR-001 | What cannot be compared counts as changed, never as untouched. Self-test: new, deleted and binary versions, text with letters that cannot be read exactly, a new file mode, versions stored in HEAD or the index only, and changes that are too large to compare line by line. A changed file that was not fully read is named in the section |
| SEC-BIZ-001 | A wrong "no" would let a sign-in or legal rule be ruled out without the owner. The first review found one, in a file with letters that cannot be read exactly; it is fixed. Self-test: that case, a removed check, a line next to the change, a second match far from the first, a declared trigger, a second file. No rule leaves the report because of a "no": on 24 past changes the lists stayed the same |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-009 and REQ-ENF-010 stay covered only in part, as the requirements table says. One defect was found while building: counting lines again for each match would have been slow on large files. Fixed. The first review found the wrong "no" and a slow comparison; both are fixed and tested |
| BE-ENG-001 | One process, with no cache, queue, retry or network. The 24 past changes took 0 to 11 seconds each |

## Does not apply

39 rules, by the row of the report that raised them. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `ui` | No screen or page. The words are in test data and patterns | UX-A11Y-001, FE-ENG-001, SEC-CLIENT-001, SEC-BASE-003, SEC-BASE-005, UX-UI-002, UX-UI-003, UX-UI-004 |
| `api` | No endpoint. The words are in test data | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-LOG-002, SEC-ABUSE-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `data` | Raised by a file name with "template" or "data" words and by test code. No database or stored data | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Words in test code (`requireUser`) and in the names of the rules. No sign-in, session or permission changes. Ruled out by the owner (APR-ENF-019) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | A pattern list and test data. No personal data is read or stored | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `legal` | Test text ("privacy policy") and rule names. No legal text or duty changes. Ruled out by the owner (APR-ENF-019) | LEGAL-DOC-001, LEGAL-SALE-001 |
| `integration` | Raised because the programs start git, a local command. No connected service | SEC-INPUT-003, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | The input rules have a result above. The change adds no language-model feature to an application | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `dependency` | No package or downloaded file is added. The words are in test data | SEC-SUPPLY-001 |
| `significant-decision` | SEC-TM-003: the report reads the same files as before, and shows only file names, line numbers and rule IDs. No new trust boundary | SEC-TM-003 |
| `file-upload` | No upload. The words are in test data | SEC-INPUT-004 |
| `money` | No payment or price. The words are in test data | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | PLAN-007: records of existing tasks. The change makes no new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-003 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
