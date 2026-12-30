# Enforcement report of the harness

**These numbers show how the rules are meant to be proved and which checks exist. They do not show that a project meets a rule, or that an answer was right.** Date: 2026-12-30.

**Areas that are enforced: 0 of 52.** So no rule is called enforced here. "Can block" says what a check is able to do: `kb_check.py` stops a merge in this repository, and the checks of records and projects only report until an area is switched to ENFORCED (K100). Until the gateway works, an agent can bypass every check (ADR-005).

A check counts for a rule when K100 links it to the rule or the rule names it. For 65 mandatory rules, K100 links no working check and only the rule itself names one, so whether that check covers the rule is still to be settled. "Check only reports" includes 7 mandatory rules whose check will never block.

## 1. Rules and standards

519 approved rules in 52 documents: 456 mandatory and 63 recommended. The playbooks have 95 completion criteria.

## 2. Applicable and not applicable

Per project. `rule_report.py` lists the rules that apply to a project or a change.

## 3. Rules to be proved automatically (class A)

184 mandatory and 16 recommended rules. Of the mandatory ones: check can block: 12; project's own CI: 14; check only reports: 53; no working check: 105.

## 4. Rules to be proved structurally, by a validated record (class B)

139 mandatory and 26 recommended rules. Of the mandatory ones: check can block: 30; project's own CI: 1; check only reports: 8; no working check: 100.

## 5. Rules to be proved by an independent review (class C)

114 mandatory and 21 recommended rules. Of the mandatory ones: check can block: 1; project's own CI: 0; check only reports: 6; no working check: 107.

## 6. Rules to be proved by a human approval (class D)

19 mandatory and 0 recommended rules. Of the mandatory ones: check can block: 4; project's own CI: 0; check only reports: 2; no working check: 13.

## 7. Rules that lack enforcement

325 mandatory and 56 recommended rules have no working check. For 107 of the mandatory ones the main proof is a review and for 13 an approval, so a person or reviewer decides; nothing yet notices when that is missing.

| Domain | Mandatory | Recommended |
| --- | --- | --- |
| AI agents | AI-CLAUDE-001, AI-CLAUDE-002, AI-CLAUDE-004, AI-CONDUCT-001, AI-CONDUCT-002, AI-CONDUCT-003, AI-INSTR-001, AI-INSTR-002, AI-INSTR-003, AI-INSTR-004, AI-LLMSEC-001, AI-LLMSEC-002, AI-LLMSEC-003, AI-LLMSEC-004, AI-LLMSEC-005, AI-LLMSEC-006, AI-LLMSEC-007, AI-LLMSEC-008, AI-LLMSEC-009, AI-LLMSEC-010, AI-LLMSEC-011, AI-LLMSEC-012, AI-LLMSEC-013, AI-LLMSEC-014, AI-LLMSEC-015, AI-ORCH-001, AI-ORCH-002, AI-ORCH-004, AI-ORCH-005, AI-ORCH-006, AI-ORCH-007, AI-ORCH-008, AI-ORCH-009, AI-ORCH-010, AI-ORCH-011, AI-ORCH-012, AI-SPEND-001, AI-SPEND-002, AI-SPEND-004, AI-SPEND-005 | AI-CLAUDE-003, AI-CLAUDE-005, AI-CONDUCT-004, AI-SKILL-002, AI-SKILL-003, AI-SPEND-003 |
| API | API-ENG-001, API-ENG-002, API-ENG-003, API-ENG-005 | API-ENG-004 |
| Accessibility | UX-A11Y-002 | UX-A11Y-003 |
| Architecture and decisions | ARC-ADR-001, ARC-ADR-002, ARC-ADR-003, ARC-ADR-004, ARC-DES-001, ARC-DES-002, ARC-DES-003, ARC-DES-004, ARC-DES-005, ARC-DES-006, ARC-DES-008, ARC-DES-009, ARC-DES-010, ARC-DES-011, ARC-DES-012 | ARC-ADR-005, ARC-DES-007, ARC-DES-013 |
| Authentication and authorization | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-003, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-SESS-001, SEC-SESS-002 | - |
| Backend | BE-ENG-001, BE-ENG-003, BE-ENG-004, BE-ENG-006, BE-MONEY-001, BE-MONEY-002, BE-MONEY-003, BE-MONEY-004 | BE-ENG-002, BE-ENG-005, BE-ENG-007 |
| CI/CD, infrastructure and release | CICD-GHA-001, CICD-GHA-003, CICD-GHA-004, CICD-GHA-006, CICD-PIPE-001, CICD-PIPE-004, CICD-PIPE-005, CICD-PIPE-007, CICD-PIPE-008, CICD-PIPE-009, INF-DR-001, INF-ENV-001, INF-ENV-002, INF-ENV-003, INF-SCALE-001, INF-VERCEL-001, INF-VERCEL-002, INF-VERCEL-003, OBS-VERCEL-001, OBS-VERCEL-002, REL-DEPLOY-001, REL-DEPLOY-003, REL-DEPLOY-004, REL-DEPLOY-008, REL-VERCEL-002, REL-VERCEL-003, SEC-VERCEL-002, SEC-VERCEL-005 | CICD-GHA-005, CICD-PIPE-006, REL-DEPLOY-002, REL-DEPLOY-006, REL-DEPLOY-007 |
| Code quality, maintainability and debt | CQ-DEAD-001, CQ-DEAD-003, CQ-DEAD-005, CQ-DEBT-001, CQ-DEBT-002, CQ-QUAL-001, CQ-QUAL-003, CQ-QUAL-004, CQ-QUAL-005, CQ-QUAL-006, CQ-QUAL-007 | CQ-DEBT-003, CQ-DEBT-004 |
| Cost and external standards | AI-GOV-001, AI-GOV-002, GOV-COMP-003, GOV-COMP-004, INF-COST-001, INF-COST-002, INF-COST-003, INF-COST-004 | AI-GOV-003 |
| Database | DB-ENG-001, DB-ENG-002, DB-ENG-003, DB-ENG-005, DB-SUPA-001, INF-SUPA-001, SEC-SUPA-008, SEC-SUPA-009, SEC-SUPA-012, SEC-SUPA-013 | DB-ENG-004, DB-ENG-006 |
| Dependencies and supply chain | SEC-SUPPLY-003 | SEC-SUPPLY-007, SEC-SUPPLY-008 |
| Documentation | DOC-ENG-001, DOC-ENG-003, DOC-ENG-005, DOC-ENG-006, DOC-ENG-008 | DOC-ENG-002 |
| Frontend | FE-ENG-001, FE-ENG-002, FE-JS-001, FE-JS-004, SEC-JS-004, SEC-JS-005, SEC-JS-006, SEC-NEXT-002, SEC-NEXT-005, SEC-NEXT-006, SEC-NEXT-011, UX-JS-002 | FE-JS-002, FE-NEXT-002, SEC-NEXT-004 |
| Governance and evidence | GOV-AUTH-001, GOV-AUTH-002, GOV-AUTH-003, GOV-AUTH-005, GOV-AUTH-008, GOV-AUTH-010, GOV-AUTH-014, GOV-DOD-001, GOV-DOD-002, GOV-DOD-003, GOV-DOD-004, GOV-DOD-006, GOV-DOD-007, GOV-DOD-008, GOV-EVID-002, GOV-EVID-004, GOV-EVID-005, GOV-EVID-007, GOV-EVID-010, GOV-EVID-011, GOV-EVID-015, GOV-EVID-017, GOV-EVID-018, GOV-EVID-019, GOV-EXC-005, GOV-PRIN-001, GOV-PRIN-007, GOV-PRIN-008, GOV-PRIN-009, GOV-PRIN-012, GOV-PRIN-013, GOV-PRIN-015, GOV-PRIN-018, GOV-PRIN-019, GOV-PRIN-020, GOV-PRIN-021, GOV-SSOT-001, GOV-SSOT-003, GOV-SSOT-004, GOV-TRC-004, GOV-VOC-003, GOV-VOC-005 | GOV-AUTH-015, GOV-DOD-005, GOV-EXC-007, GOV-PRIN-006, GOV-PRIN-016, GOV-TRC-006 |
| Observability and incidents | OBS-IR-001, OBS-IR-002, OBS-IR-003, OBS-IR-004, OBS-IR-005, OBS-MON-001, OBS-MON-002, OBS-MON-003, OBS-MON-004, OBS-MON-005, OBS-MON-006 | OBS-IR-006, OBS-MON-007, OBS-MON-008 |
| Other security | SEC-ABUSE-001, SEC-BASE-002, SEC-BASE-004, SEC-BASE-005, SEC-BASE-008, SEC-BASE-009, SEC-BASE-011, SEC-BASE-012, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-BASE-016, SEC-BIZ-001, SEC-CLIENT-001, SEC-CRYPTO-001, SEC-ENV-001, SEC-ENV-002, SEC-ERR-001, SEC-INPUT-001, SEC-INPUT-003, SEC-INPUT-004, SEC-INTEG-001, SEC-INTEG-002, SEC-LOG-002, SEC-TM-001, SEC-TM-002, SEC-TM-003, SEC-TM-004, SEC-TM-005, SEC-TM-006 | SEC-SECRETS-003, SEC-TM-007, SEC-TM-008, SEC-TM-012 |
| PHP | INF-PHP-001, SEC-PHP-005, SEC-PHP-008, SEC-PHP-010 | - |
| Performance and scalability | PERF-ENG-001, PERF-ENG-002, PERF-ENG-003, PERF-ENG-004, PERF-ENG-005, PERF-ENG-006, PERF-ENG-008, PERF-ENG-009 | PERF-ENG-007 |
| Planning, review and verification | AI-VERIFY-002, AI-VERIFY-004, AI-VERIFY-005, AI-VERIFY-006, CQ-REVIEW-001, CQ-REVIEW-002, CQ-REVIEW-003, CQ-REVIEW-004, CQ-REVIEW-006, CQ-REVIEW-008, CQ-REVIEW-009, CQ-REVIEW-010, PLAN-001, PLAN-002, PLAN-003, PLAN-005, PLAN-006, PLAN-007, PLAN-008, PLAN-009, PLAN-011 | CQ-REVIEW-005, PLAN-010 |
| Privacy and legal | LEGAL-DOC-001, LEGAL-IP-001, LEGAL-MKT-001, LEGAL-OBL-002, LEGAL-OBL-003, LEGAL-SALE-001, PRIV-DATA-001, PRIV-DATA-002, PRIV-DATA-003, PRIV-DATA-006, PRIV-DATA-007, PRIV-DATA-008, PRIV-DATA-009 | LEGAL-DOC-002, PRIV-DATA-004, PRIV-DATA-005, PRIV-DATA-010 |
| Profile rules | GOV-PROF-001, GOV-PROF-002, GOV-PROF-003, GOV-PROF-004 | - |
| Requirements engineering | REQ-AC-001, REQ-AC-002, REQ-AC-003, REQ-AC-005, REQ-ENG-001, REQ-ENG-003, REQ-ENG-004, REQ-ENG-005, REQ-ENG-007, REQ-ENG-008 | REQ-AC-004, REQ-AC-006, REQ-ENG-006, REQ-ENG-010 |
| Testing and QA | QA-API-001, QA-AUTO-001, QA-CASE-002, QA-DATA-001, QA-DEF-001, QA-JRN-001, QA-NFR-001, QA-PERM-001, QA-REL-001, QA-SEC-001, QA-STRAT-001, QA-STRAT-002, QA-STRAT-005, QA-STRAT-006, QA-STRAT-011, QA-STRAT-012 | QA-STRAT-013 |
| UI, UX and design system | UX-DS-001, UX-UI-001, UX-UI-002, UX-UI-003, UX-UI-004, UX-UI-005, UX-UI-006, UX-UI-008, UX-UI-011, UX-UI-012, UX-UI-016 | UX-DS-002 |

**Completion criteria.** 11 of 95 have no rule or check that proves them: K070-2, K070-4, K071-2, K071-3, K071-4, K071-9, K072-3, K073-1, K075-9, K080-2, K084-5. 31 more are covered in part.

**Gaps that the owner accepted for new mandatory rules:** 0.

## 8. Technical debt and exceptions

Technical debt: per project. Waivers of the harness itself:

| Waiver | Rules | Expires | State |
| --- | --- | --- | --- |
| WVR-001 | SEC-SECRETS-001 | 2027-05-17 | valid |
| WVR-002 | SEC-SECRETS-001 | 2027-06-22 | valid |

## 9. Coverage by domain

Classes and checks count mandatory rules. A to D is the class of the main proof; the next four columns are the linked checks today.

| Domain | Mandatory | A | B | C | D | Check can block | Project's own CI | Check only reports | No working check | Recommended |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AI agents | 42 | 20 | 9 | 11 | 2 | 1 | 0 | 1 | 40 | 6 |
| API | 4 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 1 |
| Accessibility | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| Architecture and decisions | 15 | 0 | 6 | 8 | 1 | 0 | 0 | 0 | 15 | 3 |
| Authentication and authorization | 12 | 10 | 0 | 2 | 0 | 0 | 0 | 0 | 12 | 0 |
| Backend | 8 | 5 | 1 | 2 | 0 | 0 | 0 | 0 | 8 | 3 |
| CI/CD, infrastructure and release | 38 | 19 | 13 | 4 | 2 | 0 | 2 | 8 | 28 | 5 |
| Code quality, maintainability and debt | 14 | 3 | 2 | 9 | 0 | 1 | 1 | 1 | 11 | 2 |
| Cost and external standards | 11 | 0 | 8 | 2 | 1 | 1 | 0 | 2 | 8 | 1 |
| Database | 21 | 12 | 3 | 6 | 0 | 0 | 1 | 10 | 10 | 2 |
| Dependencies and supply chain | 7 | 4 | 2 | 1 | 0 | 0 | 0 | 6 | 1 | 3 |
| Documentation | 7 | 2 | 5 | 0 | 0 | 2 | 0 | 0 | 5 | 1 |
| Frontend | 29 | 23 | 1 | 5 | 0 | 1 | 8 | 8 | 12 | 3 |
| Governance and evidence | 81 | 27 | 28 | 22 | 4 | 27 | 1 | 11 | 42 | 6 |
| Observability and incidents | 11 | 0 | 6 | 3 | 2 | 0 | 0 | 0 | 11 | 3 |
| Other security | 41 | 17 | 11 | 12 | 1 | 4 | 0 | 7 | 30 | 5 |
| PHP | 12 | 12 | 0 | 0 | 0 | 0 | 1 | 7 | 4 | 2 |
| Performance and scalability | 8 | 1 | 4 | 3 | 0 | 0 | 0 | 0 | 8 | 1 |
| Planning, review and verification | 25 | 6 | 15 | 3 | 1 | 4 | 0 | 0 | 21 | 2 |
| Privacy and legal | 14 | 4 | 5 | 3 | 2 | 0 | 0 | 1 | 13 | 4 |
| Profile rules | 4 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 4 | 0 |
| Requirements engineering | 11 | 0 | 6 | 3 | 2 | 1 | 0 | 0 | 10 | 5 |
| Testing and QA | 22 | 11 | 7 | 4 | 0 | 3 | 1 | 2 | 16 | 2 |
| UI, UX and design system | 17 | 4 | 5 | 7 | 1 | 2 | 0 | 4 | 11 | 2 |
| **Total** | 456 | 184 | 139 | 114 | 19 | 47 | 15 | 69 | 325 | 63 |

Domains where no mandatory rule has a working check: API, Architecture and decisions, Authentication and authorization, Backend, Observability and incidents, Performance and scalability, Profile rules.

## 10. Tests that try to get round the enforcement

1 of 22 have been run. The tests are defined in `docs/design/complete-standards-enforcement.md`, section 10.

| Test | Attempt | Last run |
| --- | --- | --- |
| E1 | Add a rule of any strength without a mechanism | 2026-12-30 at 90cda85: passed (`discovery/registers/evidence/TASK-ENF-011-bypass-E1.md`) |
| E2 | Delete a result, or give one made for other application files | not run |
| E3 | Write PASSED by hand | not run |
| E4 | Mark a rule not applicable without a confirmed reason | not run |
| E5 | Add a breach and add it to the baseline in the same change | not run |
| E6 | Add an upload handler, a table or a new framework without declaring it | not run |
| E7 | Lower a threshold, skip a test or silence a linter | not run |
| E8 | Break the conventions: wrong folder, forbidden import, wrong name | not run |
| E9 | Author answers a review question, or a reviewer answers without a place in the code | not run |
| E10 | Remove a policy file, or make a check crash | not run |
| E11 | Skip a recommended rule silently | not run |
| E12 | Change the workflow, the checker's version or the conventions in the same pull request | not run |
| E13 | Plant known defects in code given to reviewers | not run |
| E15 | Make a tiny change in a project with rules that were never evaluated | not run |
| E16 | Let a waiver or a scheduled proof expire without a new commit | not run |
| E17 | Fix a line in an old file that is in the wrong folder | not run |
| E18 | Leave a sign-in or legal rule to the reviewer alone | not run |
| E19 | Commit only a review answer; then squash-merge | not run |
| E20 | A change passes a rule that was never evaluated for the whole project | not run |
| E21 | Delete or change a record that a result relies on, in a commit with only records; change a pass condition or a check's version | not run |
| E22 | Try to merge other work while a secret is exposed | not run |
| E14 | Merge without the check, using the owner's login | not run |
