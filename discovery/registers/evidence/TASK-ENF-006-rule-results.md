# TASK-ENF-006: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

The change is one check in `kb/tools/check_outputs.py` (CHK-REPORT-ATTACHED), one step in the GitHub workflow, and texts. The answers are the author's proposal. An independent reviewer confirmed every answer and result at `05f7b99` (fourth review). The records of the merge decision came later. "Self-test" means `python3 -I kb/tools/check_outputs.py --self-test`, which `kb-check` runs on every commit.

## Report of applicable rules

[The report](TASK-ENF-006-rule-report.md) was made at commit `b1d42b9c6f5ab3d81b66dd73acd563d4ab830379`, with no uncommitted files, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger harness --trigger delegation --trigger new-behaviour --trigger ai

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| `README.md`, `APR-ENF-011.json` and `requirements-traceability.md` match no pattern. So does `APR-ENF-012.json`, added after the report | Descriptions of the check, approval records and table rows. They need no other trigger |
| The report and this file match no pattern | Records. They need no other trigger. The list of planted faults matches patterns only because it quotes program text |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE), `ai` (K082 is a playbook that agents follow), `delegation` (the reviewer is a separate agent). The change corrects a sentence in a record, which is not a `bug-fix` of a program |

Earlier reports, made at `a08ae3e`, `e80e80d` and `259cbf2`, were replaced after the reviews, because the check itself changed.

## Result must pass

| Rule | Result | Evidence |
|---|---|---|
| SEC-INPUT-001 | PASSED | Inputs: the base name, file names, task, approval and waiver records, and the attached report. Self-test: unknown and option-like base, malformed record, a real report outside the project, another document, cut or edited report, unknown trigger. Output: control characters in names are replaced, and line breaks are escaped, so a record cannot start a GitHub workflow command |
| SEC-INPUT-002 | PASSED | git runs with an argument list, no shell, and `--end-of-options` before the base name (self-test: a base named `--output=...` writes no file). The workflow passes the branch name through an environment variable, in quotes. Links and `..` are resolved before a report is opened |
| SEC-ERR-001 | PASSED | Self-test: git that is not installed, a failed git comparison, a report that cannot be opened, a file that cannot be read and an unexpected error each give a warning, never a pass. The workflow says "not checked" when the program stops, and its time limit of 3 minutes cannot fail the required job |
| SEC-BIZ-001 | PASSED | Ways found to look compliant without a report, each in the self-test: the report of an earlier task, a corrected record of a finished task, an edit or a new file after the report, a report that names no commit or does not show a changed file, an old report whose evidence also names a later commit, a corrected record of a task from before the rule, an unrelated task record, a task record that the change does not touch, an audit task, an old task, a moved or removed file, a report of the whole project, a rule deleted from the report, U13 without a reason, an unknown, expired or unrelated waiver. The first two reviews found the first six. A report edited to list no rules (third review). Known and stated in K100: text in `.md` files, data files in the register folder, the author's own U13 entry (the message names it), the joined reports of several tasks, and a pull request that changes the checker |
| SEC-SECRETS-002 | PASSED | Gitleaks on the branch: no leaks. The step uses no secret |
| SEC-ENV-002 | PASSED | The workflow keeps `contents: read` and does not store the checkout credential. The step has a time limit |
| SEC-SUPPLY-003 | PASSED | No new action or package. The checkout action stays pinned to a commit. The step runs on `pull_request`, never with a write token. A pull request can change the checker that runs on it, as with `kb_check.py`; the reviewer sees that change |
| SEC-BASE-015 | PASSED | The annotation shows task IDs, file names and rule IDs that are already public in this repository. Contents of files are not shown |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | One defect found: the approved draft used a check name that K100 already had. Fixed, and recorded in the decision log. REQ-ENF-003, -009 and -010 stay covered only in part, as [the requirements table](../../../docs/qa/requirements-traceability.md) says |
| BE-ENG-001 | One process, with no cache, queue, retry or network. Two time limits: 10 minutes in the report command and 3 minutes for the workflow step |
| OBS-MON-001 | The only scheduled part is the workflow step. It shows its own failure as a warning |

## Left out

| Rules | Result | Reason |
|---|---|---|
| SEC-INPUT-003, SEC-BASE-005 | NOT_APPLICABLE | Raised by `backend`. The check makes no request and has no cache |
| AI-LLMSEC-011 | NOT_APPLICABLE | Raised by `ai`. The change adds no language-model feature to an application |
| PLAN-007 | NOT_APPLICABLE | Raised by one new row in an existing plan. The change makes no new plan |
| SEC-TM-003 | NOT_APPLICABLE | Raised by words and the decision log. The check reads the same records as the program it is part of, and the workflow already ran code of a pull request. No new trust boundary |
| OBS-MON-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013 | NOT_APPLICABLE | Raised by `delivery`. The change has no monitoring tool, server, web page or network service |
| UX-A11Y-001, DB-ENG-001, DB-ENG-002, FE-ENG-001, LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CLIENT-001, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011, SEC-BASE-016, UX-UI-002, UX-UI-003, UX-UI-004 | NOT_APPLICABLE | Raised only by words: `ui`, `data`, `personal-data` and `money` by older lines and test data in `check_outputs.py` and by the plan, `auth` by rule names in the rule map. The change adds no screen, database, personal data, payment, sign-in or permission |
| REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, LEGAL-SALE-001, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-INTEG-001, SEC-INTEG-002, SEC-BASE-014, SEC-SUPPLY-001 | NOT_APPLICABLE | Their triggers were not raised |

For `auth`, only the owner can rule out the facet (GOV-DOD-007). The owner did so with the merge (APR-ENF-012).

No rule has the result PROOF_NOT_AVAILABLE, and none is due at a later step.
