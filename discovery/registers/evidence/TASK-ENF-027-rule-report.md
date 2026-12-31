# Rule report: `dreamy-elbakyan-ec2342`

**Status: partly enforced.** This report shows which mandatory and recommended rules apply. It reads no results, so every rule below is not proven here.

**Technologies without a profile: Python, AWS deployment (CDK, SAM, Serverless, Amplify, CodeBuild).** Before design or building, each one needs the owner's recorded answer (K084, step 4).

Compared with commit `dd6308ce4477` (where the work parted from `refs/remotes/origin/main`), uncommitted work included: 45 changed files.

## Technologies

| Technology | Profile | Found in |
|---|---|---|
| PHP with Composer | yes | `kb/tools/output-fixtures/good/src/orders.php` |
| GitHub Actions | yes | `.github/workflows/kb-check.yml` |
| Claude Code | yes | `.claude/skills/grilling/LICENSE-upstream`, `.claude/skills/grilling/SKILL.md`, `.claude/skills/harness-review/SKILL.md` and 1 more |
| Python | **no** | `kb/tools/build/gen_asvs_data.py`, `kb/tools/build/gen_fixtures.py`, `kb/tools/build/gen_top10_cwe.py` and 21 more |
| AWS deployment (CDK, SAM, Serverless, Amplify, CodeBuild) | **no** | `kb/policy/trigger-patterns.json` |

## Triggers

A trigger decides which rules apply.

**Declared:** `new-behaviour`, `delegation`.

| Detected | Because of |
|---|---|
| `every-run` | every run |
| `every-change` | any changed file |
| `ui` | `kb/tools/run_checks_test.py`:434 |
| `data` | `discovery/registers/evidence/TASK-ENF-027-planted-faults.json`:687, `kb/06-schemas/check-plan.schema.json`, `kb/tools/kb_check.py`:174 and 2 more |
| `auth` | `discovery/registers/evidence/TASK-ENF-027-planted-faults.json`:814, `kb/00-meta/catalog.json`:188, `kb/tools/fixtures/check-plan/invalid-absolute-report.json`:17 and 29 more |
| `personal-data` | `kb/tools/kb_check.py`:360, `kb/tools/run_checks_test.py`:570 |
| `integration` | `kb/tools/run_checks_test.py`:305 |
| `backend` | `discovery/registers/evidence/TASK-ENF-027-planted-faults.json`:741, `kb/00-meta/catalog.json`:20, `kb/06-schemas/check-plan.schema.json`:36 and 33 more |
| `ai` | `kb/00-meta/catalog.json`:772 |
| `stack:php` | `kb/tools/output-fixtures/good/src/orders.php` |
| `stack:github-actions` | `.github/workflows/kb-check.yml` |
| `stack:claude-code` | `.claude/skills/grilling/LICENSE-upstream`, `.claude/skills/grilling/SKILL.md`, `.claude/skills/harness-review/SKILL.md` and 1 more |
| `removal` | `README.md`, `discovery/registers/tasks/TASK-ENF-027.json`, `docs/engineering/implementation-plan.md` and 3 more |
| `significant-decision` | `discovery/decision-log.md` |
| `several-languages` | `kb/tools/fixtures/conventions/valid-several-languages.json`:19 |
| `money` | `docs/engineering/implementation-plan.md`, `kb/06-schemas/check-plan.schema.json`, `kb/tools/fixtures/check-plan/invalid-absolute-report.json` and 31 more |
| `planning` | `discovery/registers/tasks/TASK-ENF-027.json`, `docs/engineering/implementation-plan.md`, `kb/06-schemas/check-plan.schema.json` and 32 more |
| `release` | `kb/tools/fixtures/check-plan/valid-release-on-staging.json` |
| `harness` | `kb/00-meta/catalog.json`, `kb/06-schemas/check-plan.schema.json`, `kb/07-checks/check-catalog.md` and 35 more |

**Not raised.** Confirm that each one really does not apply. If one does, run the report again with `--trigger`.

| Trigger | Applies when | Why not raised |
|---|---|---|
| `assessment` | The run is an audit or produces a report of findings | No file matched |
| `api` | K084 facet | No file matched |
| `legal` | K084 facet | No file matched |
| `performance` | K084 facet | No file matched |
| `delivery` | K084 facet | No file matched |
| `dependency` | K084 facet | No file matched |
| `stack:nextjs` | The project uses it | No file matched |
| `stack:supabase` | The project uses it | No file matched |
| `stack:vercel` | The project uses it | No file matched |
| `stack:browser-js` | Pages load JavaScript of the project, with no framework and no build step | No file matched |
| `bug-fix` | The task corrects a defect | Task type BUGFIX or SECURITY_FIX |
| `refactor` | Structure changes and behaviour does not | Task type REFACTOR |
| `new-system-or-module` | A new application or a new top-level module | Not seen in the change |
| `new-infrastructure` | A queue, cache, CDN, server or service is added | No file matched |
| `substantial-ui` | UX-UI-010 defines it | Task field interface_change |
| `file-upload` | The app receives files | No file matched |
| `paid-service` | Something with a price is added | Files do not show prices |
| `exception` | A waiver is created or used | No file matched |
| `dynamic-test` | A test sends requests or starts services | No file matched |
| `read-only-stage` | The run has no approval to change files | Whether the run has an approval is known only to the run |
| `project-setup` | The project is connected or created | Connecting or creating a project is an event, not a file |
| `milestone` | A milestone is closed | No file matched |
| `ci-outage` | A required check cannot run on the platform | Known only from the platform |
| `incident` | Production is failing | No file matched |
| `dead-code` | The run judges code as unused | A judgement of the run |
| `cost-analysis` | The run states costs | No file matched |
| `standards-assessment` | Playbook K085 runs | No file matched |

## Paths that no pattern explains

No pattern matches 3 files. A person must say which triggers they need, if any.

- `README.md`
- `discovery/registers/approvals/APR-ENF-041.json`
- `docs/qa/requirements-traceability.md`

## Changed files and what each one raised

Check that nothing is missing in a row. A pattern list is never complete. Triggers that any change raises are not repeated here.

| File | Triggers |
|---|---|
| `README.md` | removal |
| `discovery/decision-log.md` | significant-decision |
| `discovery/registers/approvals/APR-ENF-041.json` | **none** |
| `discovery/registers/evidence/TASK-ENF-027-planted-faults.json` | data, auth, backend |
| `discovery/registers/tasks/TASK-ENF-027.json` | planning, removal |
| `docs/engineering/implementation-plan.md` | planning, money, removal |
| `docs/qa/requirements-traceability.md` | removal |
| `kb/00-meta/catalog.json` | auth, backend, ai, harness |
| `kb/06-schemas/check-plan.schema.json` | data, backend, planning, money, harness |
| `kb/07-checks/check-catalog.md` | harness, removal |
| `kb/tools/fixtures/check-plan/invalid-absolute-report.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-blank-classname.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-blank-test-name.json` | backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-command-as-a-line.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-empty-argument.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-empty-command.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-entry-without-command.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-entry-without-environment.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-entry-without-id.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-entry-without-stage.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-entry-without-time-limit.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-id-of-a-harness-check.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-id-too-long.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-no-entries.json` | planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-production.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-proof-automatic-check.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-proof-without-rule.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-proof-without-test-case.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-report-outside.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-test-case-id.json` | backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-test-without-name.json` | backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-time-limit-as-text.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-time-limit-too-long.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-time-limit-zero.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-unknown-entry-field.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-unknown-field.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-unknown-stage.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-variable-twice.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/invalid-variable-with-value.json` | auth, planning, money, harness |
| `kb/tools/fixtures/check-plan/valid-release-on-staging.json` | auth, backend, planning, money, harness, release |
| `kb/tools/fixtures/check-plan/valid-test-of-one-file.json` | auth, backend, planning, money, harness |
| `kb/tools/fixtures/check-plan/valid.json` | auth, backend, planning, money, harness |
| `kb/tools/kb_check.py` | data, backend, harness, personal-data, removal |
| `kb/tools/run_checks.py` | data, auth, backend, harness |
| `kb/tools/run_checks_test.py` | data, auth, backend, harness, personal-data, ui, integration |

## Files not fully read

None.

## Marked rules

43 of 63 marked rules apply. When this work builds or changes an application, each one needs a result (GOV-DOD-007). Answer row by row: "does not apply, because ...", or a result for each rule in it. A rule that is in several rows is left out only when none of them applies.

"No" means that the words are only in text more than 3 lines away from any change. The change can still affect its behaviour or protection; then the row counts as touched.

| Trigger | In or near changed text | Found in | Marked rules |
|---|---|---|---|
| `every-change` | yes | any changed file | SEC-SECRETS-002 |
| `ui` | yes | `kb/tools/run_checks_test.py`:434 | UX-A11Y-001, FE-ENG-001, SEC-INPUT-001, SEC-INPUT-002, SEC-CLIENT-001, SEC-ERR-001, SEC-BASE-003, SEC-BASE-005, UX-UI-002, UX-UI-003, UX-UI-004 |
| `data` | yes | `discovery/registers/evidence/TASK-ENF-027-planted-faults.json`:687 | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-INPUT-001, SEC-INPUT-002, SEC-ERR-001, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | yes; only the owner can rule it out | `discovery/registers/evidence/TASK-ENF-027-planted-faults.json`:814 | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | yes | `kb/tools/run_checks_test.py`:570 | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `integration` | yes | `kb/tools/run_checks_test.py`:305 | SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | yes | `discovery/registers/evidence/TASK-ENF-027-planted-faults.json`:741 | BE-ENG-001, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-BIZ-001, SEC-BASE-005 |
| `ai` | no | `kb/00-meta/catalog.json`:772 | AI-LLMSEC-011, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `new-behaviour` | declared | declared | REQ-ENG-003, SEC-BIZ-001 |
| `significant-decision` | yes | `discovery/decision-log.md` | SEC-TM-003 |
| `money` | yes | `docs/engineering/implementation-plan.md` | SEC-LOG-002, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | yes | `discovery/registers/tasks/TASK-ENF-027.json` | PLAN-007 |
| `release` | yes | `kb/tools/fixtures/check-plan/valid-release-on-staging.json` | SEC-SUPPLY-001 |

**Trigger not raised.** These 20 do not apply, for that reason: REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, LEGAL-SALE-001, OBS-MON-001, OBS-MON-002, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006, SEC-INPUT-004, SEC-ENV-002, SEC-BASE-002, SEC-BASE-013, SEC-BASE-014, SEC-BASE-015, SEC-SUPPLY-003.

## Rules that apply, by area

294 of 468 mandatory rules apply.

| Area | Rules | No check | Reports only | Can block |
|---|---|---|---|---|
| authority and approval gates | 11 | 4 | 1 | 6 |
| classification vocabularies | 5 | 2 | 0 | 3 |
| definition of done | 9 | 5 | 4 | 0 |
| evidence and verification model | 13 | 7 | 0 | 6 |
| exceptions and waivers | 4 | 1 | 2 | 1 |
| operating principles | 17 | 10 | 4 | 3 |
| ssot registry | 4 | 3 | 0 | 1 |
| traceability model | 6 | 1 | 1 | 4 |
| acceptance criteria and edge cases | 4 | 4 | 0 | 0 |
| architecture decision records | 4 | 4 | 0 | 0 |
| code review | 8 | 7 | 0 | 1 |
| incident response | 1 | 1 | 0 | 0 |
| independent verification | 2 | 1 | 0 | 1 |
| planning and work breakdown | 10 | 9 | 0 | 1 |
| release deployment and rollback | 4 | 3 | 1 | 0 |
| requirements engineering | 7 | 6 | 0 | 1 |
| accessibility | 2 | 1 | 1 | 0 |
| ai agent conduct and orchestration | 24 | 22 | 1 | 1 |
| ai llm and agent security | 15 | 15 | 0 | 0 |
| architecture and system design | 3 | 3 | 0 | 0 |
| backend engineering | 8 | 8 | 0 | 0 |
| code quality and maintainability | 6 | 3 | 3 | 0 |
| cost and provider management | 1 | 1 | 0 | 0 |
| database engineering | 3 | 3 | 0 | 0 |
| documentation | 4 | 2 | 0 | 2 |
| environments and infrastructure | 2 | 2 | 0 | 0 |
| frontend engineering | 2 | 2 | 0 | 0 |
| legal and regulatory compliance | 5 | 4 | 1 | 0 |
| internationalization | 3 | 2 | 1 | 0 |
| privacy and data protection | 7 | 7 | 0 | 0 |
| authentication and sessions | 6 | 6 | 0 | 0 |
| authorization and access control | 6 | 6 | 0 | 0 |
| input handling and injection | 4 | 3 | 1 | 0 |
| logging errors and abuse resistance | 7 | 6 | 1 | 0 |
| secrets cryptography and environments | 4 | 2 | 2 | 0 |
| security baseline | 5 | 4 | 1 | 0 |
| supply chain security | 2 | 0 | 2 | 0 |
| threat modeling | 8 | 6 | 1 | 1 |
| standards compliance and ai governance | 2 | 2 | 0 | 0 |
| testing and quality assurance | 17 | 12 | 3 | 2 |
| ux ui and design system | 13 | 9 | 3 | 1 |
| profile template | 4 | 4 | 0 | 0 |
| claude code | 3 | 3 | 0 | 0 |
| github actions | 7 | 4 | 3 | 0 |
| php composer | 12 | 4 | 8 | 0 |
| **All** | 294 | 214 | 45 | 35 |

"Can block" means that a linked check exists and can stop work. It may cover only part of its rule, and it was not run here.

## Every rule that applies

Result of every rule: not proven here.

### authority and approval gates

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-AUTH-004 | every-change | gateway control + validated record | before work starts | can block |
| GOV-AUTH-005 | removal | automatic check + owner approval | before done | no check |
| GOV-AUTH-006 | release | gateway control + owner approval | before release | reports only |
| GOV-AUTH-007 | every-run | gateway control + owner approval | during the run | can block |
| GOV-AUTH-008 | data, auth, new-behaviour, money | automatic check + owner approval | before done | no check |
| GOV-AUTH-009 | release | validated record | before done | can block |
| GOV-AUTH-010 | every-run | gateway control + validated record | before work starts | no check |
| GOV-AUTH-011 | every-change | gateway control + independent review | before done | can block |
| GOV-AUTH-012 | data, auth, significant-decision | owner approval + validated record | before design approval | can block |
| GOV-AUTH-013 | every-change | validated record | before work starts | can block |
| GOV-AUTH-014 | every-change | owner approval + gateway control | before work starts | no check |

### classification vocabularies

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-VOC-001 | every-change | validated record | before done | can block |
| GOV-VOC-002 | every-change | validated record | before done | can block |
| GOV-VOC-003 | every-change | independent review | before work starts | no check |
| GOV-VOC-004 | every-change | validated record | before done | can block |
| GOV-VOC-005 | every-change | gateway control + validated record | before done | no check |

### definition of done

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-DOD-001 | every-change | validated record + independent review | before done | no check |
| GOV-DOD-002 | every-change | validated record | before done | no check |
| GOV-DOD-003 | every-change | gateway control | before done | no check |
| GOV-DOD-007 | every-change | independent review + executed test + owner approval | before done | no check |
| GOV-DOD-008 | every-change | validated record + independent review | before done | no check |
| GOV-DOD-009 | every-change | validated record + independent review | before done | reports only |
| GOV-DOD-010 | every-change | automatic check + independent review | before done | reports only |
| GOV-DOD-011 | every-change | automatic check + independent review | before done | reports only |
| GOV-DOD-012 | every-change | automatic check + independent review | before done | reports only |

### evidence and verification model

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-EVID-001 | every-run | validated record + independent review | before done | can block |
| GOV-EVID-002 | every-run | validated record + independent review | before done | no check |
| GOV-EVID-003 | every-change | executed test + validated record | before done | can block |
| GOV-EVID-005 | every-run | validated record + independent review | before done | no check |
| GOV-EVID-006 | every-change | gateway control + validated record | before done | can block |
| GOV-EVID-007 | every-run | independent review + validated record | before done | no check |
| GOV-EVID-008 | every-run | validated record | before done | can block |
| GOV-EVID-010 | every-run | independent review | before done | no check |
| GOV-EVID-011 | every-run | independent review | before done | no check |
| GOV-EVID-013 | every-change | validated record | before done | can block |
| GOV-EVID-014 | every-change | validated record | before done | can block |
| GOV-EVID-015 | every-run | independent review | before done | no check |
| GOV-EVID-017 | every-run | independent review + validated record | during the run | no check |

### exceptions and waivers

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-EXC-001 | every-change | owner approval + validated record | before done | can block |
| GOV-EXC-008 | every-change | automatic check + independent review + owner approval | before done | reports only |
| GOV-EXC-002 | every-change | automatic check + validated record | before done | reports only |
| GOV-EXC-005 | every-change | automatic check | before done | no check |

### operating principles

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-PRIN-001 | every-run | independent review + validated record | before work starts | no check |
| GOV-PRIN-002 | every-run | automatic check + independent review | before done | can block |
| GOV-PRIN-003 | every-change | executed test + independent review | before done | reports only: the project's own CI |
| GOV-PRIN-004 | every-change | gateway control + validated record | during the run | can block |
| GOV-PRIN-007 | every-change | independent review + validated record | before done | no check |
| GOV-PRIN-008 | every-change | independent review | before done | no check |
| GOV-PRIN-009 | every-change | independent review + validated record | before design approval | no check |
| GOV-PRIN-010 | every-change | automatic check + independent review | before done | reports only |
| GOV-PRIN-011 | every-change | independent review + executed test | before done | reports only |
| GOV-PRIN-012 | auth, personal-data | independent review + executed test | before done | no check |
| GOV-PRIN-013 | every-run | gateway control | during the run | no check |
| GOV-PRIN-014 | every-run | automatic check + independent review | before done | reports only |
| GOV-PRIN-015 | every-run | independent review | before work starts | no check |
| GOV-PRIN-017 | every-run | gateway control + automatic check | during the run | can block |
| GOV-PRIN-018 | every-run | independent review | before done | no check |
| GOV-PRIN-019 | every-change | automatic check + independent review | before done | no check |
| GOV-PRIN-020 | every-run | validated record + independent review | before done | no check |

### ssot registry

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-SSOT-001 | every-change | independent review + validated record | before done | no check |
| GOV-SSOT-002 | every-change | independent review | before done | can block |
| GOV-SSOT-003 | every-change | independent review | before done | no check |
| GOV-SSOT-004 | every-change | independent review | before done | no check |

### traceability model

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-TRC-001 | every-change | validated record | before done | can block |
| GOV-TRC-002 | every-change | validated record | before done | can block |
| GOV-TRC-003 | every-change | validated record | before work starts | can block |
| GOV-TRC-004 | every-change | validated record | before done | no check |
| GOV-TRC-005 | every-change | validated record | before done | can block |
| GOV-TRC-007 | every-change | automatic check | before done | reports only |

### acceptance criteria and edge cases

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| REQ-AC-001 | new-behaviour | independent review | before work starts | no check |
| REQ-AC-002 | new-behaviour | validated record + independent review | before work starts | no check |
| REQ-AC-003 | new-behaviour | validated record | before work starts | no check |
| REQ-AC-005 | new-behaviour | owner approval + validated record | before work starts | no check |

### architecture decision records

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| ARC-ADR-001 | significant-decision | independent review | before design approval | no check |
| ARC-ADR-002 | significant-decision | validated record + independent review | before design approval | no check |
| ARC-ADR-003 | significant-decision | owner approval + validated record | before design approval | no check |
| ARC-ADR-004 | every-change | independent review | before done | no check |

### code review

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| CQ-REVIEW-001 | every-change | validated record | before done | no check |
| CQ-REVIEW-002 | every-change | gateway control | before done | no check |
| CQ-REVIEW-003 | every-change | independent review + validated record | before done | no check |
| CQ-REVIEW-004 | auth, personal-data, ai, money | independent review + validated record + owner approval | before done | no check |
| CQ-REVIEW-006 | every-change | gateway control + validated record | before done | no check |
| CQ-REVIEW-007 | every-change | gateway control | before done | can block |
| CQ-REVIEW-008 | every-change | gateway control | before done | no check |
| CQ-REVIEW-009 | every-change | gateway control | before done | no check |

### incident response

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| OBS-IR-001 | release | validated record + independent review | before release | no check |

### independent verification

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| AI-VERIFY-001 | every-change | gateway control | before done | can block |
| AI-VERIFY-006 | every-run | validated record + independent review | before done | no check |

### planning and work breakdown

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| PLAN-001 | planning | validated record + independent review | before work starts | no check |
| PLAN-002 | planning | validated record + independent review | before work starts | no check |
| PLAN-003 | planning | validated record + independent review | before work starts | no check |
| PLAN-004 | every-change | validated record + independent review | before work starts | can block |
| PLAN-005 | planning | validated record | before work starts | no check |
| PLAN-006 | planning | validated record | before work starts | no check |
| PLAN-007 | planning | validated record + independent review (analysis complete, findings settled) | before work starts | no check |
| PLAN-008 | planning | validated record + independent review | before work starts | no check |
| PLAN-009 | planning | validated record | before work starts | no check |
| PLAN-011 | planning | validated record + independent review | before work starts | no check |

### release deployment and rollback

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| REL-DEPLOY-001 | release | gateway control + validated record | before release | no check |
| REL-DEPLOY-004 | release | validated record + owner approval | before release | no check |
| REL-DEPLOY-005 | data | executed test + independent review | before done | reports only |
| REL-DEPLOY-008 | release | owner approval + validated record | before release | no check |

### requirements engineering

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| REQ-ENG-001 | new-behaviour | validated record + independent review | before work starts | no check |
| REQ-ENG-002 | new-behaviour | validated record | before work starts | can block |
| REQ-ENG-003 | new-behaviour | independent review (analysis complete, findings settled) | before work starts | no check |
| REQ-ENG-004 | new-behaviour | independent review | before work starts | no check |
| REQ-ENG-005 | new-behaviour | owner approval + validated record | before work starts | no check |
| REQ-ENG-007 | new-behaviour | validated record | before work starts | no check |
| REQ-ENG-008 | new-behaviour | validated record | before done | no check |

### accessibility

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| UX-A11Y-001 | ui | executed test + independent review (result must pass) | before done | reports only |
| UX-A11Y-002 | ui | executed test + validated record | before done | no check |

### ai agent conduct and orchestration

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| AI-CONDUCT-001 | every-run | independent review + validated record | during the run | no check |
| AI-CONDUCT-002 | every-change | independent review + validated record | before done | no check |
| AI-CONDUCT-003 | every-change | validated record | before done | no check |
| AI-INSTR-001 | harness | automatic check | before done | no check |
| AI-INSTR-002 | harness | independent review | before done | no check |
| AI-INSTR-003 | every-run | independent review + validated record | during the run | no check |
| AI-INSTR-004 | harness | owner approval + validated record | before done | no check |
| AI-SKILL-001 | harness | validated record | before done | can block |
| AI-ORCH-001 | delegation | validated record | during the run | no check |
| AI-ORCH-002 | delegation | gateway control | during the run | no check |
| AI-ORCH-003 | every-change | gateway control + automatic check | during the run | reports only |
| AI-ORCH-004 | every-run | independent review + validated record | during the run | no check |
| AI-ORCH-005 | every-run | gateway control + validated record | during the run | no check |
| AI-ORCH-006 | every-run | independent review + validated record | during the run | no check |
| AI-ORCH-007 | delegation | validated record | during the run | no check |
| AI-ORCH-008 | every-run | gateway control + validated record | during the run | no check |
| AI-ORCH-009 | every-run | gateway control + validated record | before done | no check |
| AI-ORCH-010 | every-run | validated record | before done | no check |
| AI-ORCH-011 | every-run | gateway control + independent review | before work starts | no check |
| AI-ORCH-012 | every-run | gateway control | during the run | no check |
| AI-SPEND-001 | every-run | independent review + validated record | on a schedule | no check |
| AI-SPEND-002 | delegation | gateway control + validated record | during the run | no check |
| AI-SPEND-004 | every-run | gateway control | during the run | no check |
| AI-SPEND-005 | every-change | validated record + owner approval | on a schedule | no check |

### ai llm and agent security

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| AI-LLMSEC-001 | every-run | executed test + independent review | on a schedule | no check |
| AI-LLMSEC-002 | every-run | gateway control | during the run | no check |
| AI-LLMSEC-003 | every-run | gateway control + executed test | during the run | no check |
| AI-LLMSEC-004 | every-run, ai | independent review + executed test | before done | no check |
| AI-LLMSEC-005 | harness | validated record + independent review | before done | no check |
| AI-LLMSEC-006 | every-run | independent review | during the run | no check |
| AI-LLMSEC-007 | delegation | validated record | during the run | no check |
| AI-LLMSEC-008 | every-run | gateway control | during the run | no check |
| AI-LLMSEC-009 | every-run | gateway control | during the run | no check |
| AI-LLMSEC-010 | every-change | owner approval + independent review | before work starts | no check |
| AI-LLMSEC-014 | every-run | gateway control | during the run | no check |
| AI-LLMSEC-015 | harness | gateway control + executed test | before done | no check |
| AI-LLMSEC-011 | ai | independent review + validated record (result must pass) | before done | no check |
| AI-LLMSEC-012 | ai | independent review + executed test | before done | no check |
| AI-LLMSEC-013 | ai | executed test + independent review | before done | no check |

### architecture and system design

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| ARC-DES-011 | data, auth, significant-decision | validated record + independent review | before design approval | no check |
| ARC-DES-012 | data, integration, backend, money | independent review + validated record | before design approval | no check |
| ARC-DES-013 | every-change | automatic check + validated record + independent review | before done | no check |

### backend engineering

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| BE-ENG-001 | backend | independent review (analysis complete, findings settled) | before done | no check |
| BE-ENG-003 | integration, backend | executed test + independent review | before done | no check |
| BE-ENG-004 | backend | executed test + independent review | before done | no check |
| BE-MONEY-001 | money | independent review + automatic check | before done | no check |
| BE-MONEY-002 | money | executed test + independent review | before done | no check |
| BE-MONEY-003 | money | executed test + independent review | before done | no check |
| BE-MONEY-004 | money | validated record + executed test | before release | no check |
| BE-ENG-002 | backend | independent review + validated record | before done | no check |

### code quality and maintainability

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| CQ-QUAL-002 | every-change | automatic check | before done | reports only: the project's own CI |
| CQ-QUAL-006 | every-change | independent review | before done | no check |
| CQ-CONV-001 | new-behaviour | validated record + owner approval | before work starts | reports only |
| CQ-CONV-002 | every-change | automatic check + independent review | before done | reports only: the project's own CI |
| CQ-DEBT-001 | every-change | validated record | before done | no check |
| CQ-DEBT-002 | every-change | independent review + validated record | before done | no check |

### cost and provider management

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| INF-COST-001 | integration | validated record + independent review | before done | no check |

### database engineering

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| DB-ENG-001 | data | independent review (analysis complete, findings settled) | before done | no check |
| DB-ENG-002 | data | independent review + automatic check (analysis complete, findings settled) | before done | no check |
| DB-ENG-005 | data | validated record + independent review | before design approval | no check |

### documentation

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| DOC-ENG-001 | every-change | automatic check | before done | no check |
| DOC-ENG-003 | every-change | validated record | before done | no check |
| DOC-ENG-004 | every-change | validated record | before done | can block |
| DOC-ENG-007 | every-change | validated record | before done | can block |

### environments and infrastructure

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| INF-ENV-002 | integration | independent review + validated record | before design approval | no check |
| INF-DR-001 | data | owner approval + validated record | before release | no check |

### frontend engineering

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| FE-ENG-001 | ui | independent review (analysis complete, findings settled) | before done | no check |
| FE-ENG-002 | ui | validated record + independent review | before design approval | no check |

### legal and regulatory compliance

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| LEGAL-OBL-001 | personal-data | owner approval + validated record | before work starts | reports only |
| LEGAL-OBL-002 | personal-data | independent review | before done | no check |
| LEGAL-OBL-003 | personal-data | validated record + owner approval | before release | no check |
| LEGAL-DOC-001 | personal-data | independent review + owner approval (result must pass) | before release | no check |
| LEGAL-IP-001 | ui | validated record + owner approval | before release | no check |

### internationalization

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| UX-I18N-001 | new-behaviour | validated record + owner approval | before work starts | reports only |
| UX-I18N-002 | ui, data, backend | independent review + executed test | before done | no check |
| UX-I18N-004 | several-languages | executed test + independent review | before done | no check |

### privacy and data protection

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| PRIV-DATA-001 | personal-data | independent review (result must pass) | before done | no check |
| PRIV-DATA-002 | personal-data | validated record + independent review | before done | no check |
| PRIV-DATA-003 | personal-data | validated record + executed test | before done | no check |
| PRIV-DATA-006 | personal-data | owner approval + validated record | before release | no check |
| PRIV-DATA-007 | personal-data | executed test + independent review | before done | no check |
| PRIV-DATA-008 | personal-data | executed test + independent review | before release | no check |
| PRIV-DATA-009 | personal-data | validated record + owner approval | before done | no check |

### authentication and sessions

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-AUTHN-001 | data, auth, backend | executed test + automatic check (result must pass) | before done | no check |
| SEC-AUTHN-002 | auth | executed test (result must pass) | before done | no check |
| SEC-AUTHN-003 | auth | executed test + independent review (result must pass) | before done | no check |
| SEC-AUTHN-004 | auth | executed test (result must pass) | before done | no check |
| SEC-SESS-001 | auth | executed test (result must pass) | before done | no check |
| SEC-SESS-002 | auth | executed test + independent review (result must pass) | before done | no check |

### authorization and access control

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-AUTHZ-001 | data, auth, backend | executed test + independent review (result must pass) | before done | no check |
| SEC-AUTHZ-002 | data, auth, backend | executed test (result must pass) | before done | no check |
| SEC-AUTHZ-003 | data, auth, integration | independent review + automatic check + owner approval | before done | no check |
| SEC-AUTHZ-004 | data, auth, backend | executed test (result must pass) | before done | no check |
| SEC-AUTHZ-005 | data, auth, backend | independent review + executed test + owner approval (result must pass) | before done | no check |
| SEC-AUTHZ-006 | data, auth, personal-data | automatic check + executed test (result must pass) | before done | no check |

### input handling and injection

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-INPUT-001 | ui, data, integration, backend, ai | executed test + independent review (result must pass) | before done | no check |
| SEC-INPUT-002 | ui, data, integration, backend, ai | automatic check + executed test (result must pass) | before done | reports only |
| SEC-INPUT-003 | integration, backend, ai | executed test (result must pass) | before done | no check |
| SEC-CLIENT-001 | ui | executed test (result must pass) | before done | no check |

### logging errors and abuse resistance

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-LOG-001 | every-change | automatic check + executed test + independent review | before done | reports only |
| SEC-LOG-002 | auth, personal-data, money | independent review + executed test (result must pass) | before done | no check |
| SEC-ERR-001 | ui, data, integration, backend | executed test + independent review (result must pass) | before done | no check |
| SEC-ABUSE-001 | auth, integration, ai | executed test (result must pass) | before done | no check |
| SEC-BIZ-001 | backend, new-behaviour, money | executed test + independent review (result must pass) | before done | no check |
| SEC-INTEG-001 | integration | executed test + independent review (result must pass) | before done | no check |
| SEC-INTEG-002 | integration | independent review + executed test (result must pass) | before done | no check |

### secrets cryptography and environments

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-SECRETS-001 | every-change | automatic check | before done | reports only |
| SEC-SECRETS-002 | every-change | automatic check (result must pass) | before done | reports only |
| SEC-ENV-001 | integration | validated record + automatic check + independent review | before done | no check |
| SEC-CRYPTO-001 | data, auth, personal-data, integration, money | independent review + automatic check (result must pass) | before done | no check |

### security baseline

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-BASE-003 | ui | executed test + automatic check (result must pass) | before done | reports only |
| SEC-BASE-004 | data | independent review + executed test (result must pass) | before release | no check |
| SEC-BASE-005 | ui, auth, personal-data, backend | independent review + executed test (result must pass) | before done | no check |
| SEC-BASE-011 | data, auth, money | independent review + validated record (analysis complete, findings settled) | before done | no check |
| SEC-BASE-016 | auth, integration, money | independent review (analysis complete, findings settled) | before design approval | no check |

### supply chain security

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-SUPPLY-001 | release | automatic check + independent review (result must pass) | before done | reports only |
| SEC-SUPPLY-002 | release | automatic check | before done | reports only |

### threat modeling

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-TM-001 | auth, personal-data, integration, ai, significant-decision | independent review + validated record | before design approval | no check |
| SEC-TM-002 | auth, personal-data, integration, ai, significant-decision | validated record + independent review | before design approval | no check |
| SEC-TM-003 | auth, personal-data, integration, ai, significant-decision | independent review (analysis complete, findings settled) | before design approval | no check |
| SEC-TM-004 | auth, personal-data, integration, ai, significant-decision | validated record + owner approval | before design approval | no check |
| SEC-TM-005 | auth, personal-data, integration, ai, significant-decision | executed test + validated record | before done | no check |
| SEC-TM-006 | auth, personal-data, integration, ai, significant-decision | independent review + validated record | before design approval | no check |
| SEC-TM-009 | auth, personal-data, integration, ai, significant-decision | owner approval + validated record | before design approval | reports only |
| SEC-TM-010 | auth, personal-data, ai | validated record + independent review | before design approval | can block |

### standards compliance and ai governance

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| AI-GOV-001 | ai | validated record + independent review | before done | no check |
| AI-GOV-002 | ai | independent review + owner approval | before design approval | no check |

### testing and quality assurance

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| QA-STRAT-003 | every-change | executed test + validated record | before done | reports only: the project's own CI |
| QA-STRAT-004 | every-change | independent review + automatic check | before done | reports only |
| QA-STRAT-005 | every-change | independent review | before done | no check |
| QA-STRAT-006 | every-change | gateway control + automatic check | during the run | no check |
| QA-STRAT-009 | every-change | validated record | before done | can block |
| QA-STRAT-010 | every-change | automatic check + validated record | before done | reports only |
| QA-STRAT-012 | every-change | independent review | before done | no check |
| QA-CASE-001 | every-change | validated record | before done | can block |
| QA-CASE-002 | every-change | validated record + independent review | before done | no check |
| QA-PERM-001 | data, auth | executed test + validated record | before done | no check |
| QA-JRN-001 | ui, auth, new-behaviour | executed test + validated record | before done | no check |
| QA-SEC-001 | auth, personal-data, money | executed test + validated record | before done | no check |
| QA-DATA-001 | data | executed test | before done | no check |
| QA-API-001 | integration | executed test + validated record | before done | no check |
| QA-NFR-001 | new-behaviour | executed test + validated record | before done | no check |
| QA-DEF-001 | every-change | validated record | before done | no check |
| QA-REL-001 | release | validated record + owner approval | before release | no check |

### ux ui and design system

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| UX-UI-001 | ui | independent review | before done | no check |
| UX-UI-002 | ui | independent review (analysis complete, findings settled) | before done | no check |
| UX-UI-003 | ui | executed test + independent review (result must pass) | before done | no check |
| UX-UI-004 | ui | executed test + independent review (result must pass) | before done | no check |
| UX-UI-005 | ui | independent review | before done | no check |
| UX-UI-006 | ui | independent review | before done | no check |
| UX-UI-007 | ui | validated record | before done | can block |
| UX-UI-009 | ui | executed test + validated record | before done | reports only |
| UX-UI-011 | ui | validated record + independent review | before done | no check |
| UX-UI-013 | ui | independent review + validated record | before done | reports only |
| UX-UI-014 | ui | automatic check + owner approval | before done | reports only |
| UX-UI-016 | ui | validated record + independent review | before done | no check |
| UX-DS-001 | ui | validated record + independent review | before done | no check |

### profile template

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-PROF-001 | harness | independent review | before done | no check |
| GOV-PROF-002 | harness | validated record | before done | no check |
| GOV-PROF-003 | harness | independent review | before done | no check |
| GOV-PROF-004 | harness | independent review | before done | no check |

### claude code

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| AI-CLAUDE-001 | stack:claude-code | automatic check | on a schedule | no check |
| AI-CLAUDE-002 | stack:claude-code | automatic check | during the run | no check |
| AI-CLAUDE-004 | stack:claude-code | validated record | on a schedule | no check |

### github actions

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| CICD-GHA-001 | stack:github-actions | automatic check | before done | no check |
| CICD-GHA-002 | stack:github-actions | automatic check | before done | reports only |
| CICD-GHA-003 | stack:github-actions | automatic check | before done | no check |
| CICD-GHA-004 | stack:github-actions | automatic check | before done | no check |
| CICD-GHA-006 | stack:github-actions | automatic check | before done | no check |
| CICD-GHA-007 | stack:github-actions | automatic check | before done | reports only |
| CICD-GHA-008 | stack:github-actions | automatic check | before done | reports only: the project's own CI |

### php composer

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| CQ-PHP-001 | stack:php | automatic check | before done | reports only: the project's own CI |
| SEC-PHP-001 | stack:php | automatic check | before done | reports only |
| SEC-PHP-002 | stack:php | automatic check | before done | reports only |
| SEC-PHP-003 | stack:php | automatic check + independent review | before done | reports only |
| SEC-PHP-004 | stack:php | automatic check + independent review | before done | reports only |
| SEC-PHP-005 | stack:php | executed test + independent review | before done | no check |
| SEC-PHP-006 | stack:php | automatic check | before done | reports only |
| SEC-PHP-007 | stack:php | automatic check + independent review | before done | reports only |
| SEC-PHP-008 | stack:php | automatic check + independent review | before done | no check |
| SEC-PHP-009 | stack:php | automatic check | before done | reports only |
| SEC-PHP-010 | stack:php | automatic check + executed test | before release | no check |
| INF-PHP-001 | stack:php | automatic check | before done | no check |

## Recommended rules that apply

55 of 63 recommended rules apply. They are not in the numbers above. Result of every rule: not proven here. When one is not followed, record why (GOV-EXC-007).

| Area | Rule | Raised by | Proof needed | Due | Linked check | Who confirms a deviation |
|---|---|---|---|---|---|---|
| authority and approval gates | GOV-AUTH-015 | ai, stack:claude-code, harness | independent review | before done | no check | reviewer |
| definition of done | GOV-DOD-005 | planning | independent review | before done | no check | reviewer |
| exceptions and waivers | GOV-EXC-007 | every-change | validated record + independent review | before done | no check | reviewer |
| operating principles | GOV-PRIN-006 | integration | independent review | before done | no check | reviewer |
| operating principles | GOV-PRIN-016 | every-change | independent review | before done | no check | reviewer |
| traceability model | GOV-TRC-006 | new-behaviour | validated record | before done | no check | reviewer |
| acceptance criteria and edge cases | REQ-AC-004 | new-behaviour, planning | independent review | before work starts | no check | reviewer |
| acceptance criteria and edge cases | REQ-AC-006 | new-behaviour | independent review | before work starts | no check | reviewer |
| architecture decision records | ARC-ADR-005 | significant-decision, planning | validated record | before design approval | no check | reviewer |
| code review | CQ-REVIEW-005 | every-change | automatic check + independent review | before done | no check | reviewer |
| incident response | OBS-IR-006 | release | validated record | on a schedule | no check | reviewer |
| planning and work breakdown | PLAN-010 | planning | independent review | before a report is accepted | no check | reviewer |
| release deployment and rollback | REL-DEPLOY-002 | release | validated record | before release | no check | reviewer and owner |
| release deployment and rollback | REL-DEPLOY-006 | release | independent review | before release | no check | reviewer and owner |
| release deployment and rollback | REL-DEPLOY-007 | release | validated record | before release | no check | reviewer and owner |
| requirements engineering | REQ-ENG-006 | new-behaviour, planning | independent review | before work starts | no check | reviewer |
| requirements engineering | REQ-ENG-009 | new-behaviour | validated record + independent review | before work starts | can block | reviewer |
| requirements engineering | REQ-ENG-010 | auth, personal-data, ai, new-behaviour | independent review | before work starts | no check | reviewer and owner |
| accessibility | UX-A11Y-003 | ui | validated record | before a report is accepted | no check | reviewer |
| ai agent conduct and orchestration | AI-CONDUCT-004 | every-change | validated record | before done | no check | reviewer |
| ai agent conduct and orchestration | AI-SKILL-002 | ai | independent review | before done | no check | reviewer |
| ai agent conduct and orchestration | AI-SKILL-003 | ai | independent review | before done | no check | reviewer |
| ai agent conduct and orchestration | AI-SPEND-003 | every-run | independent review | on a schedule | no check | reviewer |
| architecture and system design | ARC-DES-007 | every-change | automatic check | before done | no check | reviewer |
| backend engineering | BE-ENG-005 | ui, backend | validated record | before done | no check | reviewer |
| backend engineering | BE-ENG-007 | data, backend | executed test + validated record | before done | no check | reviewer and owner |
| code quality and maintainability | CQ-DEBT-003 | every-change, planning | independent review | before done | no check | reviewer |
| database engineering | DB-ENG-004 | data | validated record + independent review | before done | no check | reviewer |
| database engineering | DB-ENG-006 | data | validated record | before design approval | no check | reviewer |
| legal and regulatory compliance | LEGAL-DOC-002 | personal-data | validated record | before release | no check | reviewer and owner |
| internationalization | UX-I18N-003 | ui, backend | independent review | before done | no check | reviewer |
| internationalization | UX-I18N-005 | several-languages | independent review | before done | no check | reviewer |
| observability and monitoring | OBS-MON-007 | release | validated record | before release | no check | reviewer |
| observability and monitoring | OBS-MON-008 | backend | automatic check + independent review | before done | no check | reviewer and owner |
| performance and scalability | PERF-ENG-007 | every-change | independent review | before done | no check | reviewer |
| privacy and data protection | PRIV-DATA-004 | data, personal-data | validated record | before done | no check | reviewer and owner |
| privacy and data protection | PRIV-DATA-005 | ui, data, personal-data | independent review | before done | no check | reviewer and owner |
| privacy and data protection | PRIV-DATA-010 | ui, personal-data, integration | executed test + validated record | before done | no check | reviewer and owner |
| secrets cryptography and environments | SEC-SECRETS-003 | integration | independent review | before design approval | no check | reviewer and owner |
| supply chain security | SEC-SUPPLY-007 | release | automatic check + validated record | before release | no check | reviewer and owner |
| supply chain security | SEC-SUPPLY-008 | release | validated record | before release | no check | reviewer and owner |
| threat modeling | SEC-TM-007 | auth, personal-data, integration, ai, significant-decision | validated record | before design approval | no check | reviewer and owner |
| threat modeling | SEC-TM-008 | auth, personal-data, integration, ai, significant-decision | validated record | before design approval | no check | reviewer and owner |
| threat modeling | SEC-TM-011 | auth, personal-data, ai, release | validated record | before release | reports only | reviewer and owner |
| threat modeling | SEC-TM-012 | auth, personal-data, integration, ai, significant-decision | validated record | before design approval | no check | reviewer and owner |
| standards compliance and ai governance | AI-GOV-003 | ai | executed test + validated record | before release | no check | reviewer and owner |
| testing and quality assurance | QA-STRAT-008 | new-behaviour | validated record + executed test | before done | can block | reviewer; waiver for a FEATURE task |
| testing and quality assurance | QA-STRAT-013 | every-change | independent review | before done | no check | reviewer |
| ux ui and design system | UX-DS-002 | ui | independent review | before done | no check | reviewer |
| ux ui and design system | UX-DS-003 | ui | automatic check + independent review | before done | reports only | reviewer |
| claude code | AI-CLAUDE-003 | stack:claude-code | automatic check | before done | no check | reviewer |
| claude code | AI-CLAUDE-005 | stack:claude-code, delegation | validated record | before done | no check | reviewer |
| github actions | CICD-GHA-005 | stack:github-actions | validated record | before done | no check | reviewer |
| php composer | CQ-PHP-002 | stack:php | automatic check | before done | reports only | reviewer |
| php composer | QA-PHP-001 | stack:php | automatic check | before done | reports only | reviewer |
