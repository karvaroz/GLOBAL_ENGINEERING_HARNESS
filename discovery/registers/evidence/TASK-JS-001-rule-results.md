# TASK-JS-001: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

The change is one document (K066), its entries in the rule files, a small change in how `kb/tools/rule_report.py` reads covering profiles, and lists and counts. An independent reviewer, in a separate read-only session, confirmed every answer at `73f1099` (third review), and again at `ec5d25d` (fourth review). The records of these reviews and of the owner's answer came later.

## Report of applicable rules

[The report](TASK-JS-001-rule-report.md) was made at commit `edc7db9d20e85a7805a0f6b566f0b50f4b8b3b37`, with no uncommitted files, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger harness --trigger new-behaviour --trigger ai --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| `README.md`, `APR-JS-001.json`, `APR-JS-002.json` and `requirements-traceability.md` match no pattern | Counts, approval records and a table row. They need no other trigger |
| The earlier report and this file match no pattern | Records. They need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE), `ai` (agents follow the profile and K084), `delegation` (the reviewer is a separate agent) |
| `stack:browser-js` not raised | Right: this repository has no web page |
| `removal` | Lines were replaced. No rule, file or check was removed |

## Result must pass

| Rule | Result | Evidence |
|---|---|---|
| SEC-INPUT-001 | PASSED | The new trigger patterns read files of a project as text. Every repetition in them is bounded to 300 characters. Names in the report still go through the same `show` and `places` functions. A policy file whose `covered_by` names an unknown trigger is refused, as before |
| SEC-INPUT-002 | PASSED | The changed lines start no program and build no path or HTML. The new self-test cases use the existing helper |
| SEC-ERR-001 | PASSED | The change adds no error handling and removes none. The self-test passes, including its cases for broken policy files |
| SEC-BIZ-001 | PASSED | The way to get less than the right rules: a page that the pattern misses. When the page loads script files, the report then says that JavaScript has no profile, and the owner is asked (self-test: server JavaScript). A page with only event attributes or unusual inline code is not noticed; the pack names this limit, and the "Not raised" table is where the agent declares it. `covered_by` still asks the reader to confirm |
| SEC-SECRETS-002 | PASSED | Gitleaks on the branch: no leaks |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-006 stays covered in part, as the requirements table says. No contradiction found with K042, K035 or K063 |
| BE-ENG-001 | One local process, with no cache, queue, retry or network. The existing time limit of the report command is unchanged |

## Left out

| Rules | Result | Reason |
|---|---|---|
| SEC-INPUT-003, AI-LLMSEC-011 | NOT_APPLICABLE | No request is received and no language-model feature is added |
| PLAN-007 | NOT_APPLICABLE | Raised by the task record. The change makes no plan |
| SEC-TM-003 | NOT_APPLICABLE | Raised by the decision log and by words. The report command reads the same files as before; no new trust boundary |
| UX-A11Y-001, DB-ENG-001, DB-ENG-002, FE-ENG-001, LEGAL-DOC-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PRIV-DATA-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-LOG-002, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-CRYPTO-001, SEC-BASE-002, SEC-BASE-003, SEC-BASE-004, SEC-BASE-005, SEC-BASE-011, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-BASE-016, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 | NOT_APPLICABLE | Raised only by words: the pattern file, the rule map, the profile and the test data of the report command name these subjects. The change adds no screen, server, database, personal data, payment, sign-in, permission, workflow or package |
| REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006 | NOT_APPLICABLE | Their triggers were not raised |

The report raises `auth` and `legal` by words only. Only the owner can rule out these two facets (GOV-DOD-007). The owner did so on 2026-12-30: "They don't apply", in answer to "Do you confirm that the sign-in and legal rules don't apply to this change?".

No rule has the result PROOF_NOT_AVAILABLE, and none is due at a later step.
