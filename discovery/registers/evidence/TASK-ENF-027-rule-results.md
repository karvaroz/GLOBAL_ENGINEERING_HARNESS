# TASK-ENF-027: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change adds the check plan format (K120) with samples, `run_checks.py` with its self-test, and the rows that name them. The answers are the author's proposals. The independent reviewer confirmed them at fef4be3, apart from REQ-ENG-003, which was corrected after that, and the rules of the `auth` row, which wait for the owner.

## Report of applicable rules

[The report](TASK-ENF-027-rule-report.md) was made at commit `1b34404`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | README and the requirements table describe the change; the approval and the planted faults are its records. They need no other trigger |
| Conventions record (CQ-CONV-001, CQ-CONV-002) | Followed: file, function and check names; one program for one job, with its limits and exit codes in its first text; only the standard library and `kb/tools/`; no import cycle; errors by type only; planted faults. The self-test is a file of its own, as for `rule_verdict.py` |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agent). `harness` was detected |
| `removal` was detected | Lines were replaced in documents. No file, function, check or rule is removed |
| `several-languages` was detected | A sample conventions record that is older than this change |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. The self-test builds a made-up key from two parts and shows that the runner stores it nowhere (`f13_output`). Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | Plan, records and test report are untrusted input. The plan is read from the commit, with each key once, and checked against K120 and the rule map; with one problem nothing of it is used. The report must be a regular file inside the project that was not there before the command started, at most 20 MB, without a document type declaration. Outputs are JSON and a Markdown table, in which file names are escaped and IDs are limited by their format. Cases: `f11_plan_rules`, `f12_report`, `report_as_untrusted_input`, `plan_that_is_a_link` |
| SEC-INPUT-002 | Commands are argument lists without a shell, and a plan that hands a line to a shell is refused. git runs with argument lists too. Cases: `f14_no_shell`, `f11_plan_rules`. Semgrep 1.140.0, rule sets p/python and p/command-injection, on both new files: one result, settled: the self-test makes its own temporary plan file executable |
| SEC-ERR-001 | Every error gives a worse result, never PASSED: exit code 2 without `run.json`, or INCONCLUSIVE or NOT_RUN with a fixed reason. Unexpected errors show only their type. Cases: `repositories_that_cannot_be_judged`, `f12_report`, `starting` |
| SEC-BIZ-001 | The misuse that matters is a test or plan that counts and should not. Cases: a plan altered, added or removed without an approval, with one that ended, is for another task, is only mentioned or comes from an author; an old report; a test skipped or renamed, or of the same name in another file when the plan gives its `classname`; a failure in the report beside a pass; a file of the commit changed during the run. A test that passed when it was repeated is not noticed when the report does not show the first failure. Hostile code of the project can still fake its own job (R4, accepted until 2027-01-31) |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-027 and 036 have cases: `f10_changed_plan`, `unchanged_plan`, `approval_on_main`, `removed_plan`, `results`; and `f11_plan_rules` (F20: production, credential). F15 belongs to TASK-ENF-028. Two defects of the requirements were found: REQ-ENF-027, conflicting (who may approve a plan that is not changed), and REQ-ENF-036, not feasible in full (a program cannot recognize every credential). Both are in [the requirements table](../../../docs/qa/requirements-traceability.md), which is where this repository keeps them, and in the decision entry, row "Requirement defects found" |
| BE-ENG-001 | No service. One program that runs local commands one after the other, each with a time limit; no queue, retry or network of its own |

## Does not apply

56 rules are NOT_APPLICABLE: 36 by the rows of the report that raised them, and the 20 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `ui` | A sign in the self-test that looks like a page element. No interface. The input and error rules have a result above | UX-A11Y-001, FE-ENG-001, SEC-CLIENT-001, SEC-BASE-003, SEC-BASE-005, UX-UI-002, UX-UI-003, UX-UI-004 |
| `data` | The word "schema" and tables in documents: a JSON format. No database. The input and error rules have a result above | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | **Only the owner can rule this out; the answer is open.** Words: rule IDs and test names in the samples of the plan, and names that the program refuses as credentials. No sign-in, session or permission of an application changes | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | Made-up addresses of the self-test. The program stores no names; outcomes hold IDs, results, times and the printed output of the project | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `integration` | No other service is called | SEC-INPUT-003, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | Words in the catalog. No language-model feature | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. The trust boundary "project code to the runner" is in the threat model already (THR-RUN-01 to 08), and the change follows DESIGN-ENF-003 and ADR-006 | SEC-TM-003 |
| `money` | Words such as "plan". Nothing is paid or priced | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | PLAN-007: only a task record and its rows change. No new plan | PLAN-007 |
| `release` | A sample with the stage "release". No dependency, build or release changes | SEC-SUPPLY-001 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-003 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later. The owner's answer on the `auth` row is missing.
