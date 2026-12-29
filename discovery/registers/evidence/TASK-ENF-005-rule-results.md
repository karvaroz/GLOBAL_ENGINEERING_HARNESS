# TASK-ENF-005: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

The change is rule text, plus one row in the rule map (`kb/policy/rule-proof-map.csv`). A command reads that map, so the change counts as an application change. The answers are the author's proposal. An independent reviewer confirmed every answer and result at `1632651` (second review of 2026-12-29). The records of the merge decision came later.

## Report of applicable rules

[The report](TASK-ENF-005-rule-report.md) was made at commit `0baeb7bd818458107147dee2798d58fe010934a5`, with no uncommitted files, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger harness --trigger delegation --trigger new-behaviour --trigger ai

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123). No Python file changes |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| `README.md`, `APR-ENF-009.json` and `requirements-traceability.md` match no pattern. So does `APR-ENF-010.json`, added after the report | Counts, approval records and three table rows. They need no other trigger |
| The two evidence files of this task match no pattern | Records. They need no other trigger |
| Triggers that files cannot show | Declared: `new-behaviour`, because the task type is FEATURE; `ai`, because the change edits playbooks that agents follow; `delegation`, because the reviewer is a separate agent. The request suggests no other |

The first version of this file said that no trigger was missing. The reviewer found that `new-behaviour` and `ai` were.

## Results

| Rules | Result | Reason and evidence |
|---|---|---|
| SEC-SECRETS-002 | PASSED | Gitleaks on the branch: no leaks |
| REQ-ENG-003 | Analysis complete | REQ-ENF-003, -009 and -010 stay covered only in part, as [the requirements table](../../../docs/qa/requirements-traceability.md) says. The review found four places where the approved rule text could be clearer. The owner kept the text as approved (decision-log D-124, row "Wording offered") |
| DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-INPUT-001, SEC-INPUT-002, SEC-LOG-002, SEC-ERR-001, SEC-ABUSE-001, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016 | NOT_APPLICABLE | Raised by words (`auth` by rule names in the rule map, `data` by the report template, `money` by the plan), or by `new-behaviour` and `ai`. The new behaviour is a step for authors and reviewers. The change adds no sign-in, data, input, payment or program code |
| AI-LLMSEC-011 | NOT_APPLICABLE | Raised by `ai`. The change adds no language-model feature to an application |
| SEC-INPUT-003 | NOT_APPLICABLE | Raised by `ai`. The change makes no request to an address that a user supplies |
| PLAN-007 | NOT_APPLICABLE | Raised by one new row in an existing plan. The change makes no new plan |
| SEC-TM-003 | NOT_APPLICABLE | Raised by the decision log and the declared triggers. The change adds no trust boundary |
| REL-DEPLOY-003, UX-A11Y-001, ARC-DES-001, ARC-DES-008, BE-ENG-001, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-DOC-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, PRIV-DATA-001, SEC-INPUT-004, SEC-CLIENT-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 | NOT_APPLICABLE | Their triggers were not raised |

For `auth`, only the owner can rule out the facet (GOV-DOD-007). The owner did so with the merge (APR-ENF-010).

No rule has the result PROOF_NOT_AVAILABLE, and none is due at a later step.
