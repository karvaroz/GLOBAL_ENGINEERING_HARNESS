# TASK-ENF-016: trial on past changes, and an example

This repository is not connected, so nothing here decided a merge.

## Four past changes

`rule_verdict.py` ran on the last commit of four merged pull requests, compared with the main branch of that time, with the rules of today. All four are STOPPED, as they have to be: their records are older than the result format, so no answer counts.

| Change | Commit | Rules that apply | Decided, at least in part (measured before, D-134) | Reasons to stop | Rules that stop | Of these, "does not apply" in the reviewed results |
|---|---|---|---|---|---|---|
| D-128 | `a292ce0` | 341 | 77 (78) | 80 | 49 | 37 |
| D-129 | `095730e` | 374 | 85 (86) | 91 | 56 | 42 |
| D-130 | `b8b1c75` | 349 | 78 (79) | 82 | 50 | 37 |
| D-136 | `b95f49e` | 376 | 85 | 91 | 56 | 43 |

The numbers of decided rules are one lower than those in section 12 of the pack. D-137 added four rules that apply to every change. Five that were counted there are only listed now: a check of theirs can block, but their proof is a review, a test or the gateway, which no check can give (GOV-AUTH-007, GOV-AUTH-011, GOV-SSOT-002, CQ-REVIEW-007, AI-VERIFY-001). For GOV-AUTH-011 the command asks for the review itself, as a condition of its own.

### False blocks

These rules would stop the change although its reviewer had confirmed that they do not apply. The words that raise them are in rule texts, tables and tools of the harness; an application has fewer such texts.

- **D-128** (TASK-ENF-007): AI-LLMSEC-011, DB-ENG-001, DB-ENG-002, FE-ENG-001, PLAN-007, PRIV-DATA-001, SEC-ABUSE-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-CLIENT-001, SEC-CRYPTO-001, SEC-ERR-001, SEC-INPUT-001, SEC-INPUT-003, SEC-INPUT-004, SEC-INTEG-001, SEC-INTEG-002, SEC-LOG-002, SEC-SESS-001, SEC-SESS-002, SEC-TM-003, UX-A11Y-001, UX-UI-002, UX-UI-003, UX-UI-004.
- **D-129** (TASK-JS-001): AI-LLMSEC-011, DB-ENG-001, DB-ENG-002, FE-ENG-001, OBS-MON-001, OBS-MON-002, PLAN-007, PRIV-DATA-001, SEC-ABUSE-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-BASE-002, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-013, SEC-BASE-014, SEC-BASE-016, SEC-CLIENT-001, SEC-CRYPTO-001, SEC-ENV-002, SEC-INPUT-003, SEC-INPUT-004, SEC-INTEG-001, SEC-INTEG-002, SEC-LOG-002, SEC-SESS-001, SEC-SESS-002, SEC-SUPPLY-001, SEC-SUPPLY-003, SEC-TM-003, UX-A11Y-001, UX-UI-002, UX-UI-003, UX-UI-004.
- **D-130** (TASK-ENF-008): AI-LLMSEC-011, BE-ENG-001, DB-ENG-001, DB-ENG-002, FE-ENG-001, PLAN-007, PRIV-DATA-001, SEC-ABUSE-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-CLIENT-001, SEC-CRYPTO-001, SEC-INPUT-003, SEC-INPUT-004, SEC-INTEG-001, SEC-INTEG-002, SEC-LOG-002, SEC-SESS-001, SEC-SESS-002, SEC-SUPPLY-001, SEC-TM-003, UX-A11Y-001, UX-UI-002, UX-UI-003, UX-UI-004.
- **D-136** (TASK-ENF-014): AI-LLMSEC-011, BE-ENG-001, DB-ENG-001, DB-ENG-002, FE-ENG-001, OBS-MON-001, OBS-MON-002, PLAN-007, PRIV-DATA-001, SEC-ABUSE-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-BASE-002, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-013, SEC-BASE-014, SEC-BASE-016, SEC-CLIENT-001, SEC-CRYPTO-001, SEC-ENV-002, SEC-INPUT-003, SEC-INPUT-004, SEC-INTEG-001, SEC-INTEG-002, SEC-LOG-002, SEC-SESS-001, SEC-SESS-002, SEC-SUPPLY-001, SEC-SUPPLY-003, SEC-TM-003, UX-A11Y-001, UX-UI-002, UX-UI-003, UX-UI-004.

- Each of them needs one record with the answer "not applicable" from the reviewer, and ten of them, those about sign-in and permissions, an answer of the owner as well.
- CHK-SECREQ-COVERAGE and CHK-LEGAL-REGISTER, and before D-138 CHK-CONVENTIONS-RECORD, warn on every change here, so each change needs an answer to them.
- The report of applicable rules counts as outdated in all four changes, because main has gained rules since. Where a report is missing or outdated, the command gives that reason twice: once for GOV-DOD-009 and once as a finding of CHK-REPORT-ATTACHED.

The other rules in the column "Rules that stop" had an answer in the older form. They stop only because a record in the new form is missing.

## Example: this change, before its records were written

### Rule verdict

**Report-only.** Nothing requires this result yet, and it can be gone around until the harness gateway works. It rests on records that whoever can write to the project can make up.

Commit `342169e25a40`, harness version `4af667b383532407`, registers in `discovery/registers`.

#### This change: STOPPED

Compared with `0303f51d4c9f`. Tasks: TASK-ENF-016.

**This project is not connected**, so GOV-DOD-008 decides about the merge. This is what the verdict would be if it were connected.

Stopped for 67 reasons:

| Reason | Rule | Proof | Files | Record |
|---|---|---|---|---|
| the change adds these files to its own task, and no reviewer has answered | GOV-AUTH-004 | - | `discovery/registers/evidence/TASK-ENF-016-rule-report.md`, `discovery/registers/evidence/TASK-ENF-016-rule-results.md`, `discovery/registers/evidence/TASK-ENF-016-static-analysis.json` and 5 more | - |
| no independent review with the outcome APPROVE | GOV-AUTH-011 | - | - | `TASK-ENF-016` |
| the independent review does not cover the files as they are now | GOV-AUTH-011 | independent review | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| no reviewer has confirmed the answers to the open points for the files as they are now | GOV-DOD-009 | independent review | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| the report of applicable rules is not attached, or not for this change | GOV-DOD-009 | - | - | - |
| NOT_RUN | GOV-EVID-006 | validated record | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | GOV-PRIN-017 | automatic check | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | GOV-TRC-001 | validated record | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | GOV-TRC-002 | validated record | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | PLAN-007 | validated record | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | PLAN-007 | independent review | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | REQ-ENG-003 | independent review | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | AI-LLMSEC-011 | independent review | `kb/policy/rule-index.json` | - |
| NOT_RUN | AI-LLMSEC-011 | validated record | `kb/policy/rule-index.json` | - |
| NOT_RUN | BE-ENG-001 | independent review | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | DB-ENG-001 | independent review | `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py`, `kb/tools/rule_verdict_test.py` | - |
| NOT_RUN | DB-ENG-002 | independent review | `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py`, `kb/tools/rule_verdict_test.py` | - |
| NOT_RUN | DB-ENG-002 | automatic check | `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py`, `kb/tools/rule_verdict_test.py` | - |
| NOT_RUN | PRIV-DATA-001 | independent review | `kb/tools/kb_check.py`, `kb/tools/rule_verdict_test.py` | - |
| NOT_RUN | SEC-AUTHN-001 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHN-001 | automatic check | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHN-002 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-AUTHN-003 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| no reviewer has reported | SEC-AUTHN-003 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-AUTHN-004 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-SESS-001 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-SESS-002 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| no reviewer has reported | SEC-SESS-002 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-AUTHZ-001 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| no reviewer has reported | SEC-AUTHZ-001 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHZ-002 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHZ-004 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| no reviewer has reported | SEC-AUTHZ-005 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHZ-005 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHZ-005 | owner approval | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHZ-006 | automatic check | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-AUTHZ-006 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-INPUT-001 | executed test | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-INPUT-001 | independent review | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-INPUT-002 | automatic check | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-INPUT-002 | executed test | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-INPUT-003 | executed test | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-INPUT-004 | executed test | `kb/tools/rule_verdict_test.py` | - |
| NOT_RUN | SEC-INPUT-004 | independent review | `kb/tools/rule_verdict_test.py` | - |
| no reviewer has reported | SEC-LOG-002 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-LOG-002 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-ERR-001 | executed test | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-ERR-001 | independent review | `kb/policy/rule-index.json`, `kb/tools/kb_check.py`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-ABUSE-001 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| NOT_RUN | SEC-BIZ-001 | executed test | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | SEC-BIZ-001 | independent review | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| NOT_RUN | SEC-SECRETS-002 | automatic check | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| no reviewer has reported | SEC-CRYPTO-001 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-CRYPTO-001 | automatic check | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-BASE-003 | executed test | `kb/tools/rule_verdict_test.py` | - |
| NOT_RUN | SEC-BASE-003 | automatic check | `kb/tools/rule_verdict_test.py` | - |
| no reviewer has reported | SEC-BASE-005 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-BASE-005 | executed test | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| no reviewer has reported | SEC-BASE-011 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-BASE-011 | validated record | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/kb_check.py` and 2 more | - |
| NOT_RUN | SEC-BASE-014 | executed test | `kb/tools/rule_verdict_test.py` | - |
| NOT_RUN | SEC-BASE-014 | independent review | `kb/tools/rule_verdict_test.py` | - |
| no reviewer has reported | SEC-BASE-016 | independent review | `kb/policy/rule-index.json`, `kb/policy/rule-proof-map.csv`, `kb/tools/rule_verdict.py` and 1 more | - |
| no reviewer has reported | SEC-TM-003 | independent review | `kb/01-governance/definition-of-done.md`, `kb/07-checks/check-catalog.md`, `kb/policy/rule-index.json` and 4 more | - |
| a finding has no answer | - | - | - | `CHK-REPORT-ATTACHED c9a5e01346ff6e2c6f9c537dfdbf64cbe7de0d45e959fe4e33dfa70cb488dda4` |
| a finding has no answer | - | - | - | `CHK-SECREQ-COVERAGE 8305825d4adb8684996eacf97765f2bec54d5c98c9c91b0d5810f873b87d6c86` |
| a finding has no answer | - | - | - | `CHK-LEGAL-REGISTER 7f67300c7074789029fe145ed11cbb02801e88ad77db5fa5586c23c0b64b82a9` |

##### Listed, and not stopping the merge

- NOT_RUN: 234: AI-CLAUDE-002, AI-CLAUDE-003, AI-CLAUDE-005, AI-CONDUCT-001, AI-CONDUCT-002, AI-CONDUCT-003, AI-CONDUCT-004, AI-GOV-001, AI-GOV-002, AI-INSTR-001, AI-INSTR-002, AI-INSTR-003, AI-INSTR-004, AI-LLMSEC-002, AI-LLMSEC-003, AI-LLMSEC-004, AI-LLMSEC-005, AI-LLMSEC-006, AI-LLMSEC-007, AI-LLMSEC-008, AI-LLMSEC-009, AI-LLMSEC-010, AI-LLMSEC-012, AI-LLMSEC-013, AI-LLMSEC-014, AI-LLMSEC-015, AI-ORCH-001, AI-ORCH-002, AI-ORCH-003, AI-ORCH-004, AI-ORCH-005, AI-ORCH-006, AI-ORCH-007, AI-ORCH-008, AI-ORCH-009, AI-ORCH-010, AI-ORCH-011, AI-ORCH-012, AI-SKILL-002, AI-SKILL-003, AI-SPEND-002, AI-SPEND-004, AI-VERIFY-001, AI-VERIFY-006, API-ENG-001, API-ENG-002, API-ENG-003, API-ENG-004, API-ENG-005, ARC-ADR-001, ARC-ADR-002, ARC-ADR-003, ARC-ADR-004, ARC-ADR-005, ARC-DES-007, ARC-DES-011, ARC-DES-012, ARC-DES-013, BE-ENG-002, BE-ENG-003, BE-ENG-004, BE-ENG-005, BE-ENG-007, CICD-GHA-001, CICD-GHA-002, CICD-GHA-003, CICD-GHA-004, CICD-GHA-005, CICD-GHA-006, CICD-GHA-007, CICD-GHA-008, CQ-CONV-001, CQ-CONV-002, CQ-DEBT-001, CQ-DEBT-002, CQ-DEBT-003, CQ-PHP-001, CQ-PHP-002, CQ-QUAL-002, CQ-QUAL-006, CQ-REVIEW-001, CQ-REVIEW-002, CQ-REVIEW-003, CQ-REVIEW-004, CQ-REVIEW-005, CQ-REVIEW-006, CQ-REVIEW-007, CQ-REVIEW-008, CQ-REVIEW-009, DB-ENG-004, DB-ENG-005, DB-ENG-006, DOC-ENG-001, DOC-ENG-003, GOV-AUTH-004, GOV-AUTH-005, GOV-AUTH-007, GOV-AUTH-008, GOV-AUTH-010, GOV-AUTH-011, GOV-AUTH-012, GOV-AUTH-014, GOV-AUTH-015, GOV-DOD-001, GOV-DOD-002, GOV-DOD-003, GOV-DOD-005, GOV-DOD-007, GOV-DOD-008, GOV-DOD-009, GOV-EVID-001, GOV-EVID-002, GOV-EVID-003, GOV-EVID-005, GOV-EVID-006, GOV-EVID-007, GOV-EVID-010, GOV-EVID-011, GOV-EVID-015, GOV-EVID-017, GOV-EXC-001, GOV-EXC-005, GOV-EXC-007, GOV-EXC-008, GOV-PRIN-001, GOV-PRIN-002, GOV-PRIN-003, GOV-PRIN-004, GOV-PRIN-007, GOV-PRIN-008, GOV-PRIN-009, GOV-PRIN-010, GOV-PRIN-011, GOV-PRIN-012, GOV-PRIN-013, GOV-PRIN-014, GOV-PRIN-015, GOV-PRIN-016, GOV-PRIN-017, GOV-PRIN-018, GOV-PRIN-019, GOV-PRIN-020, GOV-PROF-001, GOV-PROF-002, GOV-PROF-003, GOV-PROF-004, GOV-SSOT-001, GOV-SSOT-002, GOV-SSOT-003, GOV-SSOT-004, GOV-TRC-004, GOV-TRC-006, GOV-VOC-003, GOV-VOC-005, INF-PHP-001, LEGAL-OBL-001, LEGAL-OBL-002, OBS-MON-008, PERF-ENG-007, PLAN-001, PLAN-002, PLAN-003, PLAN-004, PLAN-005, PLAN-006, PLAN-008, PLAN-009, PLAN-010, PLAN-011, PRIV-DATA-002, PRIV-DATA-003, PRIV-DATA-004, PRIV-DATA-005, PRIV-DATA-007, PRIV-DATA-009, PRIV-DATA-010, QA-API-001, QA-CASE-002, QA-DATA-001, QA-DEF-001, QA-JRN-001, QA-NFR-001, QA-PERM-001, QA-PHP-001, QA-SEC-001, QA-STRAT-003, QA-STRAT-004, QA-STRAT-005, QA-STRAT-006, QA-STRAT-008, QA-STRAT-012, QA-STRAT-013, REL-DEPLOY-005, REQ-AC-001, REQ-AC-002, REQ-AC-003, REQ-AC-004, REQ-AC-005, REQ-AC-006, REQ-ENG-001, REQ-ENG-004, REQ-ENG-005, REQ-ENG-006, REQ-ENG-007, REQ-ENG-008, REQ-ENG-009, REQ-ENG-010, SEC-AUTHZ-003, SEC-LOG-001, SEC-PHP-001, SEC-PHP-002, SEC-PHP-003, SEC-PHP-004, SEC-PHP-005, SEC-PHP-006, SEC-PHP-007, SEC-PHP-008, SEC-PHP-009, SEC-SECRETS-001, SEC-TM-001, SEC-TM-002, SEC-TM-004, SEC-TM-005, SEC-TM-006, SEC-TM-007, SEC-TM-008, SEC-TM-009, SEC-TM-010, SEC-TM-012, UX-I18N-001, UX-I18N-002, UX-I18N-003, UX-I18N-004, UX-I18N-005

##### Due at a later step

- INCONCLUSIVE: 1: SEC-TM-011
- NOT_RUN: 15: AI-CLAUDE-001, AI-CLAUDE-004, AI-GOV-003, AI-LLMSEC-001, AI-SPEND-001, AI-SPEND-003, AI-SPEND-005, INF-DR-001, LEGAL-DOC-001, LEGAL-DOC-002, LEGAL-OBL-003, PRIV-DATA-006, PRIV-DATA-008, SEC-BASE-004, SEC-PHP-010

##### What each result rests on

A check named here ran just now. Everything else is a record.

| Rule | Proof | Result | From |
|---|---|---|---|
| AI-SKILL-001 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| CQ-CONV-001 | validated record | PASSED | `CHK-CONVENTIONS-RECORD` |
| DOC-ENG-004 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| DOC-ENG-007 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| GOV-AUTH-004 | validated record | PASSED | `CHK-APPROVAL-REF` |
| GOV-AUTH-012 | validated record | PASSED | `CHK-APPROVAL-REF` |
| GOV-AUTH-013 | validated record | PASSED | `CHK-APPROVAL-REF` |
| GOV-DOD-009 | validated record | INCONCLUSIVE | `CHK-REPORT-ATTACHED` |
| GOV-EVID-001 | validated record | PASSED | `CHK-EVIDENCE-REQUIRED`, `CHK-SCHEMA-VALID` |
| GOV-EVID-003 | validated record | PASSED | `CHK-EVIDENCE-REQUIRED` |
| GOV-EVID-008 | validated record | PASSED | `CHK-NA-JUSTIFIED` |
| GOV-EVID-013 | validated record | PASSED | `CHK-EVIDENCE-REQUIRED` |
| GOV-EVID-014 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| GOV-EXC-001 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| GOV-EXC-002 | automatic check | PASSED | `CHK-SUPPRESSION-WAIVER` |
| GOV-EXC-002 | validated record | PASSED | `CHK-SUPPRESSION-WAIVER` |
| GOV-EXC-003 | automatic check | PASSED | `CHK-WAIVER-DUE` |
| GOV-EXC-004 | validated record | PASSED | `CHK-WAIVER-DUE` |
| GOV-EXC-006 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| GOV-PRIN-002 | automatic check | PASSED | `CHK-EVIDENCE-REQUIRED` |
| GOV-PRIN-004 | validated record | PASSED | `CHK-TASK-COMPLETE` |
| GOV-PRIN-010 | automatic check | PASSED | `CHK-SUPPRESSION-WAIVER` |
| GOV-TRC-003 | validated record | PASSED | `CHK-SCHEMA-VALID`, `CHK-TASK-COMPLETE` |
| GOV-TRC-005 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| GOV-TRC-007 | automatic check | PASSED | `CHK-ID-UNIQUE` |
| GOV-VOC-001 | validated record | PASSED | `CHK-SCHEMA-VALID`, `CHK-VOCAB-VALID` |
| GOV-VOC-002 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| GOV-VOC-004 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| LEGAL-OBL-001 | validated record | INCONCLUSIVE | `CHK-LEGAL-REGISTER` |
| PLAN-004 | validated record | PASSED | `CHK-SCHEMA-VALID`, `CHK-TASK-COMPLETE` |
| QA-CASE-001 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| QA-STRAT-008 | validated record | PASSED | `CHK-TASK-COMPLETE` |
| QA-STRAT-009 | validated record | PASSED | `CHK-VOCAB-VALID` |
| QA-STRAT-010 | automatic check | PASSED | `CHK-SUPPRESSION-WAIVER` |
| QA-STRAT-010 | validated record | PASSED | `CHK-SUPPRESSION-WAIVER` |
| REQ-ENG-002 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| REQ-ENG-009 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| SEC-TM-009 | validated record | PASSED | `CHK-ASVS-LEVEL-RECORDED` |
| SEC-TM-010 | validated record | PASSED | `CHK-SCHEMA-VALID` |
| SEC-TM-011 | validated record | INCONCLUSIVE | `CHK-SECREQ-COVERAGE` |
| UX-I18N-001 | validated record | PASSED | `CHK-CONVENTIONS-RECORD` |

#### The project: PARTLY_ENFORCED

On 2026-12-30. Valid until: 2027-01-31. Waivers: 0. Baseline entries: 0. Open breaches: none known.

FULLY_VERIFIED is not possible: the harness gateway does not exist yet.

417 rules apply to the whole project:

- INCONCLUSIVE: 1
- NOT_RUN: 389
- PASSED: 27

Without a current result (390): AI-CLAUDE-001, AI-CLAUDE-002, AI-CLAUDE-003, AI-CLAUDE-004, AI-CLAUDE-005, AI-CONDUCT-001, AI-CONDUCT-002, AI-CONDUCT-003, AI-CONDUCT-004, AI-GOV-001, AI-GOV-002, AI-GOV-003, AI-INSTR-001, AI-INSTR-002, AI-INSTR-003, AI-INSTR-004, AI-LLMSEC-001, AI-LLMSEC-002, AI-LLMSEC-003, AI-LLMSEC-004, AI-LLMSEC-005, AI-LLMSEC-006, AI-LLMSEC-008, AI-LLMSEC-009, AI-LLMSEC-010, AI-LLMSEC-011, AI-LLMSEC-012, AI-LLMSEC-013, AI-LLMSEC-014, AI-LLMSEC-015, AI-ORCH-003, AI-ORCH-004, AI-ORCH-005, AI-ORCH-006, AI-ORCH-008, AI-ORCH-009, AI-ORCH-010, AI-ORCH-011, AI-ORCH-012, AI-SKILL-002, AI-SKILL-003, AI-SPEND-001, AI-SPEND-003, AI-SPEND-004, AI-SPEND-005, AI-VERIFY-001, AI-VERIFY-002, AI-VERIFY-003, AI-VERIFY-004, AI-VERIFY-005, AI-VERIFY-006, API-ENG-001, API-ENG-002, API-ENG-003, API-ENG-004, API-ENG-005, ARC-ADR-001, ARC-ADR-002, ARC-ADR-003, ARC-ADR-004, ARC-ADR-005, ARC-DES-001, ARC-DES-002, ARC-DES-003, ARC-DES-007, ARC-DES-008, ARC-DES-009, ARC-DES-011, ARC-DES-012, ARC-DES-013, BE-ENG-001, BE-ENG-002, BE-ENG-003, BE-ENG-004, BE-ENG-005, BE-ENG-006, BE-ENG-007, BE-MONEY-001, BE-MONEY-002, BE-MONEY-003, BE-MONEY-004, CICD-GHA-001, CICD-GHA-002, CICD-GHA-003, CICD-GHA-004, CICD-GHA-005, CICD-GHA-006, CICD-GHA-007, CICD-GHA-008, CICD-PIPE-001, CICD-PIPE-002, CICD-PIPE-003, CICD-PIPE-004, CICD-PIPE-005, CICD-PIPE-006, CICD-PIPE-007, CICD-PIPE-008, CICD-PIPE-009, CQ-CONV-002, CQ-DEBT-001, CQ-DEBT-002, CQ-DEBT-003, CQ-PHP-001, CQ-PHP-002, CQ-QUAL-001, CQ-QUAL-002, CQ-QUAL-003, CQ-QUAL-004, CQ-QUAL-005, CQ-QUAL-006, CQ-QUAL-007, CQ-REVIEW-001, CQ-REVIEW-002, CQ-REVIEW-003, CQ-REVIEW-004, CQ-REVIEW-005, CQ-REVIEW-006, CQ-REVIEW-007, CQ-REVIEW-008, CQ-REVIEW-009, DB-ENG-001, DB-ENG-002, DB-ENG-003, DB-ENG-004, DB-ENG-005, DB-ENG-006, DOC-ENG-001, DOC-ENG-003, FE-ENG-001, FE-ENG-002, GOV-AUTH-003, GOV-AUTH-004, GOV-AUTH-005, GOV-AUTH-006, GOV-AUTH-007, GOV-AUTH-008, GOV-AUTH-010, GOV-AUTH-011, GOV-AUTH-012, GOV-AUTH-014, GOV-AUTH-015, GOV-COMP-001, GOV-COMP-002, GOV-COMP-003, GOV-COMP-004, GOV-COMP-005, GOV-DOD-001, GOV-DOD-002, GOV-DOD-003, GOV-DOD-005, GOV-DOD-007, GOV-DOD-008, GOV-DOD-009, GOV-EVID-001, GOV-EVID-002, GOV-EVID-003, GOV-EVID-004, GOV-EVID-005, GOV-EVID-006, GOV-EVID-007, GOV-EVID-009, GOV-EVID-010, GOV-EVID-011, GOV-EVID-015, GOV-EVID-017, GOV-EVID-018, GOV-EVID-019, GOV-EXC-001, GOV-EXC-005, GOV-EXC-007, GOV-EXC-008, GOV-PRIN-001, GOV-PRIN-002, GOV-PRIN-003, GOV-PRIN-004, GOV-PRIN-006, GOV-PRIN-007, GOV-PRIN-008, GOV-PRIN-009, GOV-PRIN-010, GOV-PRIN-011, GOV-PRIN-012, GOV-PRIN-013, GOV-PRIN-014, GOV-PRIN-015, GOV-PRIN-016, GOV-PRIN-017, GOV-PRIN-018, GOV-PRIN-019, GOV-PRIN-020, GOV-PROF-001, GOV-PROF-002, GOV-PROF-003, GOV-PROF-004, GOV-SSOT-001, GOV-SSOT-002, GOV-SSOT-003, GOV-SSOT-004, GOV-TRC-001, GOV-TRC-002, GOV-TRC-004, GOV-VOC-003, GOV-VOC-005, INF-COST-001, INF-COST-002, INF-COST-003, INF-COST-004, INF-DR-001, INF-ENV-001, INF-ENV-002, INF-PHP-001, INF-SCALE-001, LEGAL-DOC-001, LEGAL-DOC-002, LEGAL-IP-001, LEGAL-MKT-001, LEGAL-OBL-001, LEGAL-OBL-002, LEGAL-OBL-003, LEGAL-SALE-001, OBS-IR-001, OBS-IR-002, OBS-IR-003, OBS-IR-004, OBS-IR-005, OBS-IR-006, OBS-MON-001, OBS-MON-002, OBS-MON-003, OBS-MON-004, OBS-MON-005, OBS-MON-006, OBS-MON-007, OBS-MON-008, PERF-ENG-001, PERF-ENG-002, PERF-ENG-003, PERF-ENG-004, PERF-ENG-005, PERF-ENG-006, PERF-ENG-007, PERF-ENG-008, PERF-ENG-009, PLAN-001, PLAN-002, PLAN-003, PLAN-004, PLAN-005, PLAN-006, PLAN-007, PLAN-008, PLAN-009, PLAN-010, PLAN-011, PRIV-DATA-001, PRIV-DATA-002, PRIV-DATA-003, PRIV-DATA-004, PRIV-DATA-005, PRIV-DATA-006, PRIV-DATA-007, PRIV-DATA-008, PRIV-DATA-009, PRIV-DATA-010, QA-API-001, QA-CASE-002, QA-DATA-001, QA-DEF-001, QA-JRN-001, QA-NFR-001, QA-PERM-001, QA-PHP-001, QA-REL-001, QA-SEC-001, QA-STRAT-003, QA-STRAT-004, QA-STRAT-005, QA-STRAT-006, QA-STRAT-011, QA-STRAT-012, QA-STRAT-013, REL-DEPLOY-001, REL-DEPLOY-002, REL-DEPLOY-003, REL-DEPLOY-004, REL-DEPLOY-005, REL-DEPLOY-006, REL-DEPLOY-007, REL-DEPLOY-008, REQ-AC-004, REQ-ENG-006, REQ-ENG-010, SEC-ABUSE-001, SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-003, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-BASE-001, SEC-BASE-002, SEC-BASE-003, SEC-BASE-004, SEC-BASE-005, SEC-BASE-008, SEC-BASE-009, SEC-BASE-010, SEC-BASE-011, SEC-BASE-012, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-BASE-016, SEC-BIZ-001, SEC-CLIENT-001, SEC-CRYPTO-001, SEC-ENV-001, SEC-ENV-002, SEC-ERR-001, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-INPUT-004, SEC-INTEG-001, SEC-INTEG-002, SEC-LOG-001, SEC-LOG-002, SEC-PHP-001, SEC-PHP-002, SEC-PHP-003, SEC-PHP-004, SEC-PHP-005, SEC-PHP-006, SEC-PHP-007, SEC-PHP-008, SEC-PHP-009, SEC-PHP-010, SEC-SECRETS-001, SEC-SECRETS-002, SEC-SECRETS-003, SEC-SESS-001, SEC-SESS-002, SEC-SUPPLY-001, SEC-SUPPLY-002, SEC-SUPPLY-003, SEC-SUPPLY-004, SEC-SUPPLY-005, SEC-SUPPLY-006, SEC-SUPPLY-007, SEC-SUPPLY-008, SEC-SUPPLY-009, SEC-SUPPLY-010, SEC-TM-001, SEC-TM-002, SEC-TM-003, SEC-TM-004, SEC-TM-005, SEC-TM-006, SEC-TM-007, SEC-TM-008, SEC-TM-009, SEC-TM-010, SEC-TM-011, SEC-TM-012, UX-A11Y-001, UX-A11Y-002, UX-A11Y-003, UX-DS-001, UX-DS-002, UX-DS-003, UX-I18N-002, UX-I18N-003, UX-I18N-004, UX-I18N-005, UX-UI-001, UX-UI-002, UX-UI-003, UX-UI-004, UX-UI-005, UX-UI-006, UX-UI-008, UX-UI-009, UX-UI-011, UX-UI-013, UX-UI-014, UX-UI-016.

#### Also look at

- the file list of the task comes from this change for 8 files

Records used: none.
