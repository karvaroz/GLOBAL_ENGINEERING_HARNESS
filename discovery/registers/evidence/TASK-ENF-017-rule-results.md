# TASK-ENF-017: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change adds the baseline of known breaches to `rule_verdict.py`, its cases in the self-test, the step "Connect" of K080, and the catalog and map rows. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-017-rule-report.md) was made at commit `6d78100`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | README and the requirements table describe the change; the list of moves and edits, the planted faults and the static analysis are its evidence. They need no other trigger |
| Conventions record (CQ-CONV-001, CQ-CONV-002) | The record is on main (APR-ENF-025, APR-ENF-026). Followed: file, function, class and check names; one program for one job, with what it cannot see and its exit codes in its first text; only the standard library and `kb/tools/`; no import cycle (the self-test is a program of its own that the command starts); unknown input never counts as passed; errors by type only; settings as options; planted faults. The self-test is a second file because the command alone has about 1,500 lines |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agents). `harness` was detected |
| `removal` was detected | Lines were replaced in documents and data. No file, function, check or rule is removed |
| `exception` was detected | Made-up waivers in the self-test. No waiver is created or changed |
| `several-languages` was detected | A sample conventions record lists three languages. This repository has English only |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. The self-test builds a made-up key from two parts, and shows that a proposal does not print it (`baseline_proposal`). Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | The baseline is untrusted input like every other record: read from the commit, with each key once, checked against its format, and a file that cannot be read stops with exit code 2. IDs that are used twice, dates that do not exist, places that are not in the file and names of missing records are refused. Cases: `e5_breach_with_its_entry`, `baseline_places`, `baseline_first_status`, `baseline_shows_no_text` |
| SEC-INPUT-002 | Nothing new is run. Paths of entries are looked up in the commit, not on disk, and git runs with argument lists and no shell. The case of TASK-ENF-016 for hostile file names still passes. Static analysis: [the result](TASK-ENF-017-static-analysis.json) |
| SEC-ERR-001 | A baseline that is broken, or gone from the main branch, gives exit code 2 and no verdict; an entry that does not count lifts nothing, and says why. Cases: `connection`, `e5_breach_with_its_entry` |
| SEC-BIZ-001 | The misuse that matters is a breach that is called old and is not. Cases: an entry whose breach is not on the main branch, for another place, rule, finding or check, altered with an older approval, approved by nobody, for other numbers or excluded by its approval, or past its date; an exposure put into the baseline, also with answers that an author gave or that no approval holds; a second breach in the record of an approved one, also with the same evidence; an entry removed while its breach is open; a first status that was written by hand; a breach that was changed, moved or got one more place (`e5_breach_with_its_entry`, `baseline_never`, `baseline_leaving`, `baseline_first_status`, `baseline_found_by_a_check`, `baseline_lifts_only_its_own`, `baseline_answers_of_an_author`, `baseline_two_breaches_in_one_record`, `baseline_what_an_approval_says`, `baseline_records_that_it_names`). Not prevented: made-up records, which needs the gateway (ADR-005). Measured: a breach written in other words or made worse from another place is not noticed by this command in 6 of 12 tries, and only the independent review can find it |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | The three requirements of the task have cases: REQ-ENF-018 (`e5_breach_with_its_entry`, `baseline_lifts_only_its_own`, `baseline_found_by_a_check`), 020 (the two baseline rows of the merge table: `baseline_known_breach`, `e5_breach_with_its_entry`; and `baseline_never`), 021 (`baseline_first_status`, `connection`, `e22_exposed_secret`) |
| BE-ENG-001 | No service. One program that reads local files with a time limit; no queue, retry or network. Matching compares seven lines around each place, in the files that an entry or the change names |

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
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR: the change follows DESIGN-ENF-002 and ADR-005 | SEC-TM-003 |
| `file-upload` | The same made-up endpoint of the self-test. Nothing accepts a file | SEC-INPUT-004 |
| `planning` | PLAN-007: only a task record changes. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, UX-A11Y-001, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-CLIENT-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
