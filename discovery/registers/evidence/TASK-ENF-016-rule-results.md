# TASK-ENF-016: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change adds one command that reads records and prints a verdict, its self-test, and the catalog and map rows for it. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-016-rule-report.md) was made at commit `aedd7e7`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | README and the requirements table describe the change; the example verdict and the static analysis are its evidence. They need no other trigger |
| Conventions record (CQ-CONV-001, CQ-CONV-002) | The record is on main (APR-ENF-025, APR-ENF-026). Followed: file, function, class and check names; one program for one job, with what it cannot see and its exit codes in its first text; only the standard library and `kb/tools/`; no import cycle (the self-test is a program of its own that the command starts); unknown input never counts as passed; errors by type only; settings as options; planted faults. The self-test is a second file because the command alone has about 1,200 lines |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agents). `harness` was detected |
| `removal` was detected | Lines were replaced in documents and data. No file, function, check or rule is removed |
| `exception` was detected | Made-up waivers in the self-test. No waiver is created or changed |
| `several-languages` was detected | A sample record of TASK-ENF-014 lists three languages. This repository has English only |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. The self-test builds a made-up key from two parts, and shows that it is in no output. Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | Every record is untrusted input: read from the commit, with each key once, checked against its format before use, and refused otherwise. Cases: cut, empty, deep nesting, NaN, double keys, unknown fields, values and rules, broken letters, a link in place of a file, and result and task records of the main branch or of earlier commits that cannot be read (`r5_records_that_cannot_be_read`, `s6_broken_history`). A broken approval or waiver in an earlier commit is not reported: it can only permit something, and it permits nothing |
| SEC-INPUT-002 | git runs with argument lists and no shell. Paths come from git's own listing and are looked up in the commit, not on disk. File names with `$(...)`, `;`, a line break or a leading `--`, and git settings, filters and hooks that name a program run nothing (case `nothing_is_changed_or_run`). Static analysis: [the result](TASK-ENF-016-static-analysis.json) |
| SEC-ERR-001 | An error in the harness, in a check or in the history (missing or cut file, crash, unknown result, a history that is not complete, a lost baseline) gives exit code 2 and no verdict, with the type of the error only. A record that cannot be read stops the change, and gives no project status, unless a breach is known without it. Cases: `e10_checks_that_crash`, `r5_records_that_cannot_be_read`, `r6_lost_history` |
| SEC-BIZ-001 | The misuse that matters is a false "may merge". Cases: the author who passes, reviews or ends a breach of their own work, also under another task whose record the change adds or alters, or after a change of the author's name; an open finding whose file is renamed or deleted; an approval by an author; removed, rewritten or unreadable breaches; an end for another rule, proof, file or time; results for other files or versions; a stored run that was rewritten; a widened file list; a waiver or approval that has not started or has ended. Two reviews broke twelve of these; each now has a case (`r1` to `r12`, `s1` to `s7`). Not prevented: made-up names, runs and commits, and a changed command; that needs the gateway (ADR-005), and the output says so |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | The ten requirements of the task have cases in the self-test: REQ-ENF-012, 016, 026 (`e11_and_e15_silence_is_shown`), 013 and 020 (`merge_table`), 015 (`e4_not_applicable`, `e18_owner_decides`, `r2_owner_and_reviewer`), 017 (`e19_only_records_change`, `nothing_is_changed_or_run`), 019 (`e9_who_answers`, `r1_authors_and_approvers`, `s1_another_task`), 024 (`no_secret_in_the_output`, `r8_no_text_of_a_record`), 025 (`e2_deleted_or_moved_results`, `e21_what_a_result_used`, `r7_runs_and_double_answers`). REQ-ENF-018 and 021 follow with TASK-ENF-017 |
| BE-ENG-001 | No service. One program that reads local files with a time limit; no queue, retry or network. It keeps what it read in memory for one run only, and history is limited to 500 commits and 10 older versions; beyond that a result is out of date |

## Does not apply

56 rules are NOT_APPLICABLE: 29 by the rows of the report that raised them, and the 27 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `api` | An endpoint that the self-test writes into a temporary project, to show that its rules are found. The repository has none. The input, error and misuse rules have a result above | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-LOG-002, SEC-ABUSE-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `data` | The words "table" and "schema": tables in documents, JSON formats, and an SQL line that the self-test writes into a temporary project. No database. The input and error rules have a result above | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Words in rule names, the index and the map, such as "session" for the session of an agent. No sign-in, session or permission changes. Ruled out by the owner (APR-ENF-021) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | A record has the name or session of the person who answered, as approval records already have; the command prints no name and no other free text of a record, and hides what looks like a known kind of secret (case `r8_no_text_of_a_record`) | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | Words in the catalog and the index. The change adds no language-model feature to an application | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR: the command follows DESIGN-ENF-002 and ADR-005 | SEC-TM-003 |
| `file-upload` | The same made-up endpoint of the self-test. Nothing accepts a file | SEC-INPUT-004 |
| `planning` | PLAN-007: only a task record changes. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, UX-A11Y-001, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-CLIENT-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
