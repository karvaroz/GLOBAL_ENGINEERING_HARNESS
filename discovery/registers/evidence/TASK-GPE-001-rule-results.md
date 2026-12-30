# TASK-GPE-001: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task: every result other than PASSED is here, with its reason. The change applies approved texts: one playbook, one rule, three report templates, one list of six values, and the entries that index them. No program changes. The independent reviewer confirmed the answers below at `1e585ef`, except the `auth` row, which needs the owner; the reviewer found no sign-in, session, role or permission change in it.

## Report of applicable rules

[The report](TASK-GPE-001-rule-report.md) was made at commit `7dde4d3`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base refs/remotes/origin/main --trigger new-behaviour --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123). This change alters no Python file |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Paths that no pattern explains | Documents, tables, records and evidence of the harness. They need no other trigger |
| Conventions record (CQ-CONV-001) | It exists: `docs/engineering/conventions.json`. The new files follow its rules for folders and names |
| Triggers that files cannot show | Declared: `new-behaviour` (task type FEATURE) and `delegation` (reviewer agent). `harness` was detected |
| `new-system-or-module`, `release`, `project-setup`, `paid-service` | Subjects of the new playbook, not of this change: nothing is created, released, connected or bought |
| `removal` was detected | Lines were replaced in documents and data, as approved. No file, rule or check is removed |
| `several-languages`, `stack:php` | Raised by samples that this change does not touch |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change. Gitleaks 2026-12-30 on the working tree: no leaks |

## Analysis complete, findings settled

| Rule | Analysis |
|---|---|
| REQ-ENG-003 | REQ-GPE-001 to 003 were checked for gaps, conflicts and duplicates. The scope decision has no rule that covers it: accepted by the owner with the pack (section 7) and listed in the decision log. The first review found two faults that affect REQ-GPE-003 (a release run alone could not meet the completion criteria; gates could be passed without a waiver). Both are corrected with G7 (APR-GPE-002) |

## Does not apply

61 rules are NOT_APPLICABLE: 33 by the rows of the report that raised them, and the 28 of the last row, whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `data` | Words such as "schema" and "tables". The one schema file gets a list of six allowed words; no program reads it for input, and there is no database | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-INPUT-001, SEC-INPUT-002, SEC-ERR-001, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | Words such as "authorization" and "role" in the playbook, the catalog and the index. No sign-in, session or permission of any system changes. **Waiting for the owner**, who alone can rule this row out | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | Words in vocabularies and in the playbook, which tells agents not to copy documents that hold personal data. Nothing is read or stored by this change | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `integration` | Words in the generated instruction files. No outside service is called | SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | Words in the catalog and the index. No endpoint, job or function | BE-ENG-001, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-BIZ-001, SEC-BASE-005 |
| `ai` | The facet applies, because K084 counts instructions for agents. These rules drop out because they concern a model feature of an application, and none is added; no tool permission is widened. K119 tells the agent to treat supplied documents as data (AI-LLMSEC-001) | AI-LLMSEC-011, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `new-behaviour` | REQ-ENG-003 has a result above. No application has a workflow here that could be misused | SEC-BIZ-001 |
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `money` | The word "money" in the playbook. Nothing is sold, billed or paid | SEC-LOG-002, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | Raised by the task record. No plan with several tasks | PLAN-007 |
| Trigger not raised | That is the reason | REL-DEPLOY-003, UX-A11Y-001, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-CLIENT-001, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 |

## Open

The owner's answer about the `auth` row. No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE, and none is due later.
