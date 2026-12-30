# TASK-ENF-010: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change adds a generator and its index of every rule and completion criterion, two data files, and the blocking check CHK-KB-RULE-INDEX. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-010-rule-report.md) was made at commit `4b2a9364c8807f477f0d3f6c0e5948262cf3700b`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0. The earlier report was replaced after the first review.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | README and the requirements table. Both describe the change; they need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agents). `harness` was detected |
| `removal` was detected | Lines were replaced in documents and records. No file, function, check or rule is removed |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | Each cell of the two new files is compared with known rules, checks, approvals, tasks and a real date. A repeated, unknown or incomplete row fails. The CSV reader is the one of the rule map, with its size limit. Self-test: 55 cases |
| SEC-INPUT-002 | git is started from a list of arguments, without a shell; a base that starts with "-" is refused, and file names come from git itself. No path or command is built from a cell |
| SEC-ERR-001 | What cannot be read, git history included, gives NOT_RUN and exit code 2, and `kb_check.py` counts that as failed. A problem that was already found is still shown. Self-test: seven cases |
| SEC-BIZ-001 | The misuse that matters is a new mandatory rule that enters without a mechanism. The first review found one way: a rule that names an existing check itself. Now only a check that K100 links to the rule counts. Cases: that one, a recommended rule made mandatory, a check that is not built or may never block, a question that asks nothing or belongs to a rule nobody reviews, and a gap without a task or date, or without an approval that names the rule and lasts as long |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-011 is covered. REQ-ENF-012 is covered for the data; the verdict is TASK-ENF-016 and running it before work is the gateway. The requirements table says so |
| BE-ENG-001 | One process with no cache on disk, queue, retry or network. Generation takes about 0.3 s, the check about 1 s and the self-test about 15 s |

## Does not apply

56 rules are NOT_APPLICABLE: 26 by the rows of the report that raised them, and the 30 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `data` | Words in code and test data. No database | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Names of rules, triggers and checks in the index and its data files. No sign-in, session or permission changes. Ruled out by the owner (APR-ENF-021) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | A test identity (`t@t`) and a word list. No personal data is read or stored | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | The input rules have a result above. The change adds no language-model feature to an application | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. The generator reads files of this repository, as the other tools do. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `planning` | PLAN-007: only a task record changes. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, UX-A11Y-001, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
