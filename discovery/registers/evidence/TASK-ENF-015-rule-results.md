# TASK-ENF-015: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change applies approved rule texts and adds two record formats with samples. The independent reviewer confirmed the answers at `f0ee07d`; the reason in the row about the conventions record was corrected as the reviewer asked.

## Report of applicable rules

[The report](TASK-ENF-015-rule-report.md) was made at commit `8f6b1f3`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123) |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | README, the pack, the requirements table and a list with the evidence. They describe the change; they need no other trigger |
| Conventions record (CQ-CONV-001) | This repository has none yet. The rule is due before work starts, and it reached the main branch (13:50) after the files of this change were written (13:15 on the same day); only one self-test case, and the removal of an unused definition, came later. The reviewer accepts this for this task only. The record that the owner approved on 2026-12-30 enters with TASK-ENF-016, before its program |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agents). `harness` was detected |
| `removal` was detected | Lines were replaced in documents and data, as approved. No file, function, check or rule is removed |
| `exception` and `assessment` were detected | `exception`: the texts about waivers and the samples of the baseline. No waiver is created or changed. `assessment`: the word "finding" in names of samples |
| `several-languages` was detected | A sample record of TASK-ENF-014 lists three languages. This repository has English only |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks on the branch: no leaks |
| SEC-INPUT-001 | The two formats refuse values outside their type, form or list of values: 103 sample files, valid and invalid, judged as expected by `kb_check.py`. No program reads such a record yet; TASK-ENF-016 checks each record again when it reads one |
| SEC-INPUT-002 | The formats refuse paths that leave the project (samples `invalid-path-outside`, `invalid-file-outside`). The one program that changes, `gen_rule_index.py`, reads tables of the knowledge base; no input reaches a query, command or page. Static analysis at `f7e4f65`: [the result](TASK-ENF-015-static-analysis.json); since then only one self-test case was added |
| SEC-ERR-001 | The changed table reader of `gen_rule_index.py` reports an error, and the check fails, when the table has other headings or an unknown state; its self-test plants both |
| SEC-BIZ-001 | The misuse that matters is an author who confirms their own work. The formats refuse "passed", "failed", a confirmation and the end of a breach from the author, and an owner's answer without an approval (samples). They cannot see whether a stated identity is true; that needs the gateway (ADR-005) |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-ENF-013, 015, 018 and 025 each have a format or a text here. Their proof by a program is TASK-ENF-016 and 017, as the requirements table says |
| BE-ENG-001 | No service. One program reads local tables; no cache on disk, queue, retry or network |

## Does not apply

56 rules are NOT_APPLICABLE: 33 by the rows of the report that raised them, and the 23 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `assessment` | The word "finding" in names of samples. No assessment ran and none is changed | REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, SEC-BASE-011 |
| `data` | The word "schema": JSON formats. No database. The input and error rules have a result above | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Words in rule texts, formats and samples, such as "role" and "identity". No sign-in, session or permission changes. Ruled out by the owner (APR-ENF-021) | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | Words in vocabularies. Nothing is read or stored by this change. The result format has a field for the session or person who answered, as approval records already have for the approver | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `backend` | BE-ENG-001 and the input, error and misuse rules have a result above. The others need an endpoint, a session or a cache, and there is none | SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-003, SEC-BASE-005 |
| `ai` | Words in the catalog and the index. The change adds no language-model feature to an application | AI-LLMSEC-011, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `money` | The word "total". Nothing is sold, billed or paid | SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | PLAN-007: only a task record changes. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | UX-A11Y-001, FE-ENG-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
