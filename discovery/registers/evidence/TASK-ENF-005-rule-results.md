# TASK-ENF-005: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

The change is rule text, plus one row in the rule map (`kb/policy/rule-proof-map.csv`). A command reads that map, so the change counts as an application change. The answers below are the author's proposal, for a reviewer who is not the author to confirm.

## Report of applicable rules

[The report](TASK-ENF-005-rule-report.md) was made at commit `a8b42abdbc7ca6ac7da22f68bfdb8d900f54f56a` with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger harness --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123). No Python file changes |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| `README.md`, `APR-ENF-009.json` and `requirements-traceability.md` match no pattern | Two counts, one approval record and three table rows. They need no other trigger |
| Triggers not raised | None is missing. `delegation` was declared, because the reviewer is a separate agent |

## Results

| Rules | Result | Reason and evidence |
|---|---|---|
| SEC-SECRETS-002 | PASSED | Gitleaks on the branch: no leaks |
| DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-INPUT-001, SEC-INPUT-002, SEC-LOG-002, SEC-ERR-001, SEC-ABUSE-001, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016 | NOT_APPLICABLE | Raised only by words: `auth` by rule names in the rule map, `data` by the report template, `money` by the plan. The change adds no sign-in, data, input or payment |
| PLAN-007 | NOT_APPLICABLE | Raised by one new row in an existing plan. The change makes no new plan |
| SEC-TM-003 | NOT_APPLICABLE | Raised by the decision log. The change adds no trust boundary |
| REL-DEPLOY-003, REQ-ENG-003, UX-A11Y-001, AI-LLMSEC-011, ARC-DES-001, ARC-DES-008, BE-ENG-001, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, FE-ENG-001, LEGAL-DOC-001, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, PRIV-DATA-001, SEC-INPUT-003, SEC-INPUT-004, SEC-CLIENT-001, SEC-INTEG-001, SEC-INTEG-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-001, SEC-SUPPLY-003, UX-UI-002, UX-UI-003, UX-UI-004 | NOT_APPLICABLE | Their triggers were not raised |

For `auth`, only the owner can rule out the facet (GOV-DOD-007). The owner is asked to confirm it with the merge.

No rule has the result PROOF_NOT_AVAILABLE, and none is due at a later step.
