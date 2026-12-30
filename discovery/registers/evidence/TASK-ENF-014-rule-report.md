# Rule report: `enf-009-rule-map-bc8c01`

**Status: partly enforced.** This report shows which mandatory and recommended rules apply. It reads no results, so every rule below is not proven here.

**Technologies without a profile: Python, AWS deployment (CDK, SAM, Serverless, Amplify, CodeBuild).** Before design or building, each one needs the owner's recorded answer (K084, step 4).

Compared with commit `205a26197192` (where the work parted from `refs/remotes/origin/main`), uncommitted work included: 66 changed files.

## Technologies

| Technology | Profile | Found in |
|---|---|---|
| PHP with Composer | yes | `kb/tools/output-fixtures/good/src/orders.php` |
| GitHub Actions | yes | `.github/workflows/kb-check.yml` |
| Claude Code | yes | `.claude/skills/grilling/LICENSE-upstream`, `.claude/skills/grilling/SKILL.md`, `.claude/skills/harness-review/SKILL.md` and 1 more |
| Python | **no** | `kb/tools/build/gen_asvs_data.py`, `kb/tools/build/gen_fixtures.py`, `kb/tools/build/gen_top10_cwe.py` and 17 more |
| AWS deployment (CDK, SAM, Serverless, Amplify, CodeBuild) | **no** | `kb/policy/trigger-patterns.json` |

## Triggers

A trigger decides which rules apply.

**Declared:** `new-behaviour`, `delegation`.

| Detected | Because of |
|---|---|
| `every-run` | every run |
| `every-change` | any changed file |
| `ui` | `kb/policy/trigger-patterns.json`:37, `kb/tools/check_outputs.py`:1529 |
| `api` | `kb/policy/trigger-patterns.json`:64 |
| `data` | `kb/06-schemas/conventions.schema.json`, `kb/policy/trigger-patterns.json`:90, `kb/tools/check_outputs.py`:771 and 2 more |
| `auth` | `discovery/gap-register.md`, `kb/00-meta/catalog.json`:188, `kb/policy/domains.csv` and 6 more |
| `personal-data` | `kb/04-profiles/_profile-template.md`, `kb/04-profiles/browser-javascript.md`, `kb/04-profiles/claude-code.md` and 9 more |
| `legal` | `kb/policy/trigger-patterns.json`:197 |
| `integration` | `kb/policy/trigger-patterns.json`:46 |
| `backend` | `kb/00-meta/catalog.json`:20, `kb/03-standards/backend-engineering.md`, `kb/04-profiles/github-actions.md` and 4 more |
| `ai` | `discovery/registers/tasks/TASK-ENF-014.json`:25, `kb/00-meta/catalog.json`:740, `kb/policy/rule-index.json`:66 and 1 more |
| `delivery` | `kb/policy/trigger-patterns.json`:297, `kb/tools/output-fixtures/good/Makefile` |
| `dependency` | `kb/tools/output-fixtures/good/package.json` |
| `stack:php` | `kb/tools/output-fixtures/good/src/orders.php` |
| `stack:github-actions` | `.github/workflows/kb-check.yml` |
| `stack:claude-code` | `.claude/skills/grilling/LICENSE-upstream`, `.claude/skills/grilling/SKILL.md`, `.claude/skills/harness-review/SKILL.md` and 1 more |
| `removal` | `README.md`, `discovery/conventions-pack.md`, `discovery/gap-register.md` and 24 more |
| `new-infrastructure` | `kb/policy/trigger-patterns.json`:297 |
| `significant-decision` | `discovery/decision-log.md` |
| `several-languages` | `kb/tools/fixtures/conventions/valid-several-languages.json`:19 |
| `file-upload` | `kb/policy/trigger-patterns.json`:442 |
| `money` | `kb/policy/trigger-patterns.json`:194, `kb/tools/check_outputs.py`:126, `kb/tools/gen_rule_index.py`:472 |
| `exception` | `kb/policy/trigger-patterns.json`:490 |
| `dynamic-test` | `kb/policy/trigger-patterns.json`:503 |
| `planning` | `discovery/registers/tasks/TASK-ENF-014.json` |
| `harness` | `kb/00-meta/catalog.json`, `kb/01-governance/ssot-registry.md`, `kb/03-standards/architecture-and-system-design.md` and 54 more |

**Not raised.** Confirm that each one really does not apply. If one does, run the report again with `--trigger`.

| Trigger | Applies when | Why not raised |
|---|---|---|
| `assessment` | The run is an audit or produces a report of findings | No file matched |
| `performance` | K084 facet | No file matched |
| `stack:nextjs` | The project uses it | No file matched |
| `stack:supabase` | The project uses it | No file matched |
| `stack:vercel` | The project uses it | No file matched |
| `stack:browser-js` | Pages load JavaScript of the project, with no framework and no build step | No file matched |
| `bug-fix` | The task corrects a defect | Task type BUGFIX or SECURITY_FIX |
| `refactor` | Structure changes and behaviour does not | Task type REFACTOR |
| `new-system-or-module` | A new application or a new top-level module | Not seen in the change |
| `substantial-ui` | UX-UI-010 defines it | Task field interface_change |
| `paid-service` | Something with a price is added | Files do not show prices |
| `read-only-stage` | The run has no approval to change files | Whether the run has an approval is known only to the run |
| `project-setup` | The project is connected or created | Connecting or creating a project is an event, not a file |
| `release` | A version goes to production | No file matched |
| `milestone` | A milestone is closed | No file matched |
| `ci-outage` | A required check cannot run on the platform | Known only from the platform |
| `incident` | Production is failing | No file matched |
| `dead-code` | The run judges code as unused | A judgement of the run |
| `cost-analysis` | The run states costs | No file matched |
| `standards-assessment` | Playbook K085 runs | No file matched |

## Paths that no pattern explains

No pattern matches 6 files. A person must say which triggers they need, if any.

- `README.md`
- `discovery/conventions-pack.md`
- `discovery/registers/evidence/TASK-ENF-014-planted-faults.json`
- `discovery/registers/evidence/TASK-ENF-014-rule-report.md`
- `discovery/registers/evidence/TASK-ENF-014-rule-results.md`
- `discovery/registers/evidence/TASK-ENF-014-trial-record.md`

## Changed files and what each one raised

Check that nothing is missing in a row. A pattern list is never complete. Triggers that any change raises are not repeated here.

| File | Triggers |
|---|---|
| `README.md` | removal |
| `discovery/conventions-pack.md` | removal |
| `discovery/decision-log.md` | significant-decision |
| `discovery/gap-register.md` | auth, removal |
| `discovery/registers/evidence/TASK-ENF-014-planted-faults.json` | **none** |
| `discovery/registers/evidence/TASK-ENF-014-rule-report.md` | **none** |
| `discovery/registers/evidence/TASK-ENF-014-rule-results.md` | **none** |
| `discovery/registers/evidence/TASK-ENF-014-trial-record.md` | **none** |
| `discovery/registers/tasks/TASK-ENF-014.json` | ai, planning, removal |
| `kb/00-meta/catalog.json` | auth, ai, backend, harness |
| `kb/01-governance/ssot-registry.md` | harness, removal |
| `kb/03-standards/architecture-and-system-design.md` | harness, removal |
| `kb/03-standards/backend-engineering.md` | backend, harness, removal |
| `kb/03-standards/code-quality-and-maintainability.md` | harness, removal |
| `kb/03-standards/documentation.md` | harness, removal |
| `kb/03-standards/internationalization.md` | harness |
| `kb/04-profiles/_profile-template.md` | harness, personal-data, removal |
| `kb/04-profiles/browser-javascript.md` | harness, personal-data, removal |
| `kb/04-profiles/claude-code.md` | harness, personal-data, removal |
| `kb/04-profiles/github-actions.md` | backend, harness, personal-data, removal |
| `kb/04-profiles/nextjs.md` | harness, personal-data, removal |
| `kb/04-profiles/php-composer.md` | harness, personal-data, removal |
| `kb/04-profiles/supabase-postgresql.md` | harness, personal-data, removal |
| `kb/04-profiles/vercel.md` | harness, personal-data, removal |
| `kb/05-playbooks/framework-bootstrap.md` | harness, removal |
| `kb/05-playbooks/implementation-and-verification.md` | harness, removal |
| `kb/05-playbooks/work-routing.md` | harness, removal |
| `kb/06-schemas/conventions.schema.json` | harness, data |
| `kb/07-checks/check-catalog.md` | harness, removal |
| `kb/policy/domains.csv` | auth, harness |
| `kb/policy/rule-index.json` | auth, ai, backend, harness, removal |
| `kb/policy/rule-mechanisms.csv` | auth, harness |
| `kb/policy/rule-proof-map.csv` | auth, harness, removal |
| `kb/policy/rule-triggers.csv` | auth, harness |
| `kb/policy/trigger-patterns.json` | auth, ai, harness, personal-data, data, ui, api, legal, integration, delivery, new-infrastructure, file-upload, money, exception, dynamic-test |
| `kb/tools/check_outputs.py` | backend, harness, personal-data, data, ui, money, removal |
| `kb/tools/fixtures/conventions/invalid-code-without-evidence.json` | harness |
| `kb/tools/fixtures/conventions/invalid-convention-and-link.json` | harness |
| `kb/tools/fixtures/conventions/invalid-currency-symbol.json` | harness |
| `kb/tools/fixtures/conventions/invalid-default-language-name.json` | harness |
| `kb/tools/fixtures/conventions/invalid-empty-approval.json` | harness |
| `kb/tools/fixtures/conventions/invalid-empty-check.json` | harness |
| `kb/tools/fixtures/conventions/invalid-empty-locale.json` | harness |
| `kb/tools/fixtures/conventions/invalid-empty-topic.json` | harness |
| `kb/tools/fixtures/conventions/invalid-extra-field.json` | harness |
| `kb/tools/fixtures/conventions/invalid-language-name.json` | harness |
| `kb/tools/fixtures/conventions/invalid-missing-topic.json` | harness |
| `kb/tools/fixtures/conventions/invalid-neither-convention-nor-link.json` | harness |
| `kb/tools/fixtures/conventions/invalid-no-check.json` | harness |
| `kb/tools/fixtures/conventions/invalid-no-languages.json` | harness |
| `kb/tools/fixtures/conventions/invalid-no-locale.json` | harness |
| `kb/tools/fixtures/conventions/invalid-no-paths-listed.json` | harness |
| `kb/tools/fixtures/conventions/invalid-no-source.json` | harness |
| `kb/tools/fixtures/conventions/invalid-not-applicable-without-reason.json` | harness |
| `kb/tools/fixtures/conventions/invalid-part-without-paths.json` | harness |
| `kb/tools/fixtures/conventions/invalid-time-zone-offset.json` | harness |
| `kb/tools/fixtures/conventions/invalid-unknown-source.json` | harness |
| `kb/tools/fixtures/conventions/invalid-unknown-topic.json` | harness |
| `kb/tools/fixtures/conventions/invalid-version-text.json` | harness |
| `kb/tools/fixtures/conventions/valid-several-languages.json` | harness, several-languages |
| `kb/tools/fixtures/conventions/valid.json` | harness |
| `kb/tools/gen_rule_index.py` | auth, backend, harness, personal-data, data, money, removal |
| `kb/tools/kb_check.py` | backend, harness, personal-data, data, removal |
| `kb/tools/output-fixtures/good/Makefile` | harness, delivery |
| `kb/tools/output-fixtures/good/docs/engineering/conventions.json` | harness |
| `kb/tools/output-fixtures/good/package.json` | harness, dependency |

## Files not fully read

None.

## Marked rules

53 of 63 marked rules apply. When this work builds or changes an application, each one needs a result (GOV-DOD-007). Answer row by row: "does not apply, because ...", or a result for each rule in it. A rule that is in several rows is left out only when none of them applies.

"No" means that the words are only in text more than 3 lines away from any change. The change can still affect its behaviour or protection; then the row counts as touched.

| Trigger | In or near changed text | Found in | Marked rules |
|---|---|---|---|
| `every-change` | yes | any changed file | SEC-SECRETS-002 |
| `ui` | yes | `kb/tools/check_outputs.py`:1529 | UX-A11Y-001, FE-ENG-001, SEC-INPUT-001, SEC-INPUT-002, SEC-CLIENT-001, SEC-ERR-001, SEC-BASE-003, SEC-BASE-005, UX-UI-002, UX-UI-003, UX-UI-004 |
| `api` | no | `kb/policy/trigger-patterns.json`:64 | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-LOG-002, SEC-ERR-001, SEC-ABUSE-001, SEC-BIZ-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `data` | yes | `kb/06-schemas/conventions.schema.json` | DB-ENG-001, DB-ENG-002, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-INPUT-001, SEC-INPUT-002, SEC-ERR-001, SEC-CRYPTO-001, SEC-BASE-004, SEC-BASE-011 |
| `auth` | yes; only the owner can rule it out | `discovery/gap-register.md` | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | yes | `kb/04-profiles/_profile-template.md` | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `legal` | no | `kb/policy/trigger-patterns.json`:197 | LEGAL-DOC-001, LEGAL-SALE-001 |
| `integration` | no | `kb/policy/trigger-patterns.json`:46 | SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-ABUSE-001, SEC-INTEG-001, SEC-INTEG-002, SEC-CRYPTO-001, SEC-BASE-016, SEC-TM-003 |
| `backend` | yes | `kb/00-meta/catalog.json`:396 | BE-ENG-001, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-BIZ-001, SEC-BASE-005 |
| `ai` | yes | `kb/policy/rule-index.json`:66 | AI-LLMSEC-011, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `delivery` | yes | `kb/tools/output-fixtures/good/Makefile` | OBS-MON-001, OBS-MON-002, SEC-ENV-002, SEC-BASE-002, SEC-BASE-003, SEC-BASE-013, SEC-BASE-015, SEC-SUPPLY-003 |
| `dependency` | yes | `kb/tools/output-fixtures/good/package.json` | SEC-SUPPLY-001 |
| `new-behaviour` | declared | declared | REQ-ENG-003, SEC-BIZ-001 |
| `significant-decision` | yes | `discovery/decision-log.md` | SEC-TM-003 |
| `file-upload` | yes | `kb/policy/trigger-patterns.json`:442 | SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-004 |
| `money` | yes | `kb/tools/check_outputs.py`:126 | SEC-LOG-002, SEC-BIZ-001, SEC-CRYPTO-001, SEC-BASE-011, SEC-BASE-016 |
| `planning` | yes | `discovery/registers/tasks/TASK-ENF-014.json` | PLAN-007 |

**Trigger not raised.** These 10 do not apply, for that reason: REL-DEPLOY-003, ARC-DES-001, ARC-DES-008, CICD-PIPE-008, CICD-PIPE-009, CQ-QUAL-001, CQ-QUAL-003, PERF-ENG-002, PERF-ENG-003, PERF-ENG-006.

## Rules that apply, by area

323 of 463 mandatory rules apply.

| Area | Rules | No check | Reports only | Can block |
|---|---|---|---|---|
| authority and approval gates | 11 | 5 | 1 | 5 |
| classification vocabularies | 5 | 2 | 0 | 3 |
| definition of done | 6 | 5 | 1 | 0 |
| evidence and verification model | 13 | 7 | 0 | 6 |
| exceptions and waivers | 6 | 1 | 3 | 2 |
| operating principles | 18 | 10 | 5 | 3 |
| ssot registry | 4 | 3 | 0 | 1 |
| traceability model | 6 | 1 | 1 | 4 |
| acceptance criteria and edge cases | 4 | 4 | 0 | 0 |
| architecture decision records | 4 | 4 | 0 | 0 |
| code review | 8 | 7 | 0 | 1 |
| independent verification | 2 | 1 | 0 | 1 |
| planning and work breakdown | 10 | 9 | 0 | 1 |
| release deployment and rollback | 1 | 0 | 1 | 0 |
| requirements engineering | 7 | 6 | 0 | 1 |
| accessibility | 2 | 1 | 1 | 0 |
| ai agent conduct and orchestration | 24 | 22 | 1 | 1 |
| ai llm and agent security | 15 | 15 | 0 | 0 |
| api engineering | 4 | 4 | 0 | 0 |
| architecture and system design | 4 | 4 | 0 | 0 |
| backend engineering | 8 | 8 | 0 | 0 |
| ci cd and automation | 6 | 4 | 2 | 0 |
| code quality and maintainability | 8 | 5 | 3 | 0 |
| cost and provider management | 1 | 1 | 0 | 0 |
| database engineering | 3 | 3 | 0 | 0 |
| documentation | 4 | 2 | 0 | 2 |
| environments and infrastructure | 3 | 3 | 0 | 0 |
| frontend engineering | 2 | 2 | 0 | 0 |
| legal and regulatory compliance | 7 | 6 | 1 | 0 |
| internationalization | 3 | 2 | 1 | 0 |
| observability and monitoring | 6 | 6 | 0 | 0 |
| privacy and data protection | 7 | 7 | 0 | 0 |
| authentication and sessions | 6 | 6 | 0 | 0 |
| authorization and access control | 6 | 6 | 0 | 0 |
| input handling and injection | 5 | 4 | 1 | 0 |
| logging errors and abuse resistance | 7 | 6 | 1 | 0 |
| secrets cryptography and environments | 5 | 3 | 2 | 0 |
| security baseline | 9 | 8 | 1 | 0 |
| supply chain security | 7 | 1 | 6 | 0 |
| threat modeling | 8 | 6 | 1 | 1 |
| standards compliance and ai governance | 2 | 2 | 0 | 0 |
| testing and quality assurance | 17 | 12 | 3 | 2 |
| ux ui and design system | 13 | 9 | 3 | 1 |
| profile template | 4 | 4 | 0 | 0 |
| claude code | 3 | 3 | 0 | 0 |
| github actions | 7 | 4 | 3 | 0 |
| php composer | 12 | 4 | 8 | 0 |
| **All** | 323 | 238 | 50 | 35 |

"Can block" means that a linked check exists and can stop work. It may cover only part of its rule, and it was not run here.

## Every rule that applies

Result of every rule: not proven here.

### authority and approval gates

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-AUTH-003 | dynamic-test | gateway control + validated record | during the run | no check |
| GOV-AUTH-004 | every-change | gateway control + validated record | before work starts | can block |
| GOV-AUTH-005 | removal | automatic check + owner approval | before done | no check |
| GOV-AUTH-006 | delivery | gateway control + owner approval | before release | reports only |
| GOV-AUTH-007 | every-run | gateway control + owner approval | during the run | can block |
| GOV-AUTH-008 | api, data, auth, new-behaviour, money | automatic check + owner approval | before done | no check |
| GOV-AUTH-010 | every-run | gateway control + validated record | before work starts | no check |
| GOV-AUTH-011 | every-change | gateway control + independent review | before done | can block |
| GOV-AUTH-012 | api, data, auth, significant-decision | owner approval + validated record | before design approval | can block |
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
| GOV-EXC-006 | exception | validated record | before done | can block |
| GOV-EXC-002 | every-change | automatic check + validated record | before done | reports only |
| GOV-EXC-003 | exception | automatic check | before done | reports only |
| GOV-EXC-004 | exception | validated record | on a schedule | reports only |
| GOV-EXC-005 | every-change | automatic check | before done | no check |

### operating principles

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| GOV-PRIN-001 | every-run | independent review + validated record | before work starts | no check |
| GOV-PRIN-002 | every-run | automatic check + independent review | before done | can block |
| GOV-PRIN-003 | every-change | executed test + independent review | before done | reports only: the project's own CI |
| GOV-PRIN-004 | every-change | gateway control + validated record | during the run | can block |
| GOV-PRIN-005 | dependency | automatic check + validated record | before done | reports only |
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
| CQ-REVIEW-004 | api, auth, personal-data, ai, file-upload, money | independent review + validated record + owner approval | before done | no check |
| CQ-REVIEW-006 | every-change | gateway control + validated record | before done | no check |
| CQ-REVIEW-007 | every-change | gateway control | before done | can block |
| CQ-REVIEW-008 | every-change | gateway control | before done | no check |
| CQ-REVIEW-009 | every-change | gateway control | before done | no check |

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
| REL-DEPLOY-005 | data | executed test + independent review | before done | reports only |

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

### api engineering

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| API-ENG-001 | api | validated record | before design approval | no check |
| API-ENG-002 | api | independent review | before design approval | no check |
| API-ENG-003 | api | automatic check + independent review | before done | no check |
| API-ENG-005 | api | automatic check + validated record | before done | no check |

### architecture and system design

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| ARC-DES-003 | new-infrastructure | validated record + independent review | before design approval | no check |
| ARC-DES-011 | api, data, auth, significant-decision | validated record + independent review | before design approval | no check |
| ARC-DES-012 | data, integration, backend, money | independent review + validated record | before design approval | no check |
| ARC-DES-013 | every-change | automatic check + validated record + independent review | before done | no check |

### backend engineering

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| BE-ENG-001 | backend | independent review (analysis complete, findings settled) | before done | no check |
| BE-ENG-003 | api, integration, backend | executed test + independent review | before done | no check |
| BE-ENG-004 | backend | executed test + independent review | before done | no check |
| BE-MONEY-001 | money | independent review + automatic check | before done | no check |
| BE-MONEY-002 | money | executed test + independent review | before done | no check |
| BE-MONEY-003 | money | executed test + independent review | before done | no check |
| BE-MONEY-004 | money | validated record + executed test | before release | no check |
| BE-ENG-002 | api, backend | independent review + validated record | before done | no check |

### ci cd and automation

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| CICD-PIPE-001 | delivery | automatic check | before done | no check |
| CICD-PIPE-002 | delivery | automatic check | before done | reports only |
| CICD-PIPE-003 | delivery | validated record + independent review | before done | reports only: the project's own CI |
| CICD-PIPE-004 | delivery | automatic check | before done | no check |
| CICD-PIPE-005 | delivery | validated record | before done | no check |
| CICD-PIPE-007 | delivery | validated record + independent review | before done | no check |

### code quality and maintainability

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| CQ-QUAL-002 | every-change | automatic check | before done | reports only: the project's own CI |
| CQ-QUAL-004 | delivery | automatic check | before done | no check |
| CQ-QUAL-005 | delivery | independent review | before done | no check |
| CQ-QUAL-006 | every-change | independent review | before done | no check |
| CQ-CONV-001 | new-behaviour | validated record + owner approval | before work starts | reports only |
| CQ-CONV-002 | every-change | automatic check + independent review | before done | reports only: the project's own CI |
| CQ-DEBT-001 | every-change | validated record | before done | no check |
| CQ-DEBT-002 | every-change | independent review + validated record | before done | no check |

### cost and provider management

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| INF-COST-001 | integration, new-infrastructure | validated record + independent review | before done | no check |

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
| INF-ENV-001 | delivery | validated record + independent review | before done | no check |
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
| LEGAL-OBL-001 | personal-data, legal | owner approval + validated record | before work starts | reports only |
| LEGAL-OBL-002 | personal-data, legal | independent review | before done | no check |
| LEGAL-OBL-003 | personal-data, legal | validated record + owner approval | before release | no check |
| LEGAL-DOC-001 | personal-data, legal | independent review + owner approval (result must pass) | before release | no check |
| LEGAL-IP-001 | ui, legal | validated record + owner approval | before release | no check |
| LEGAL-SALE-001 | legal | executed test + independent review (result must pass) | before release | no check |
| LEGAL-MKT-001 | legal | executed test + independent review | before done | no check |

### internationalization

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| UX-I18N-001 | new-behaviour | validated record + owner approval | before work starts | reports only |
| UX-I18N-002 | ui, api, data, backend | independent review + executed test | before done | no check |
| UX-I18N-004 | several-languages | executed test + independent review | before done | no check |

### observability and monitoring

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| OBS-MON-001 | delivery | independent review (analysis complete, findings settled) | before done | no check |
| OBS-MON-002 | delivery | independent review (analysis complete, findings settled) | before design approval | no check |
| OBS-MON-003 | delivery | independent review + validated record | before design approval | no check |
| OBS-MON-004 | delivery | validated record + independent review | before release | no check |
| OBS-MON-005 | delivery | validated record + executed test | before release | no check |
| OBS-MON-006 | delivery | validated record + independent review | before release | no check |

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
| SEC-AUTHN-001 | api, data, auth, backend | executed test + automatic check (result must pass) | before done | no check |
| SEC-AUTHN-002 | auth | executed test (result must pass) | before done | no check |
| SEC-AUTHN-003 | auth | executed test + independent review (result must pass) | before done | no check |
| SEC-AUTHN-004 | auth | executed test (result must pass) | before done | no check |
| SEC-SESS-001 | auth | executed test (result must pass) | before done | no check |
| SEC-SESS-002 | api, auth | executed test + independent review (result must pass) | before done | no check |

### authorization and access control

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-AUTHZ-001 | api, data, auth, backend | executed test + independent review (result must pass) | before done | no check |
| SEC-AUTHZ-002 | api, data, auth, backend | executed test (result must pass) | before done | no check |
| SEC-AUTHZ-003 | data, auth, integration, new-infrastructure | independent review + automatic check + owner approval | before done | no check |
| SEC-AUTHZ-004 | api, data, auth, backend | executed test (result must pass) | before done | no check |
| SEC-AUTHZ-005 | api, data, auth, backend | independent review + executed test + owner approval (result must pass) | before done | no check |
| SEC-AUTHZ-006 | data, auth, personal-data | automatic check + executed test (result must pass) | before done | no check |

### input handling and injection

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-INPUT-001 | ui, api, data, integration, backend, ai, file-upload | executed test + independent review (result must pass) | before done | no check |
| SEC-INPUT-002 | ui, api, data, integration, backend, ai, file-upload | automatic check + executed test (result must pass) | before done | reports only |
| SEC-INPUT-003 | api, integration, backend, ai | executed test (result must pass) | before done | no check |
| SEC-INPUT-004 | file-upload | executed test + independent review (result must pass) | before done | no check |
| SEC-CLIENT-001 | ui | executed test (result must pass) | before done | no check |

### logging errors and abuse resistance

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-LOG-001 | every-change | automatic check + executed test + independent review | before done | reports only |
| SEC-LOG-002 | api, auth, personal-data, money | independent review + executed test (result must pass) | before done | no check |
| SEC-ERR-001 | ui, api, data, integration, backend | executed test + independent review (result must pass) | before done | no check |
| SEC-ABUSE-001 | api, auth, integration, ai | executed test (result must pass) | before done | no check |
| SEC-BIZ-001 | api, backend, new-behaviour, money | executed test + independent review (result must pass) | before done | no check |
| SEC-INTEG-001 | integration | executed test + independent review (result must pass) | before done | no check |
| SEC-INTEG-002 | integration | independent review + executed test (result must pass) | before done | no check |

### secrets cryptography and environments

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-SECRETS-001 | every-change | automatic check | before done | reports only |
| SEC-SECRETS-002 | every-change | automatic check (result must pass) | before done | reports only |
| SEC-ENV-001 | integration, delivery | validated record + automatic check + independent review | before done | no check |
| SEC-ENV-002 | delivery | independent review + automatic check (result must pass) | before done | no check |
| SEC-CRYPTO-001 | data, auth, personal-data, integration, money | independent review + automatic check (result must pass) | before done | no check |

### security baseline

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-BASE-002 | delivery | automatic check + independent review (result must pass) | before done | no check |
| SEC-BASE-003 | ui, api, delivery | executed test + automatic check (result must pass) | before done | reports only |
| SEC-BASE-004 | data | independent review + executed test (result must pass) | before release | no check |
| SEC-BASE-005 | ui, api, auth, personal-data, backend | independent review + executed test (result must pass) | before done | no check |
| SEC-BASE-011 | api, data, auth, money | independent review + validated record (analysis complete, findings settled) | before done | no check |
| SEC-BASE-013 | delivery | independent review (result must pass) | before done | no check |
| SEC-BASE-014 | api | executed test + independent review (result must pass) | before done | no check |
| SEC-BASE-015 | delivery | executed test (result must pass) | before release | no check |
| SEC-BASE-016 | api, auth, integration, money | independent review (analysis complete, findings settled) | before design approval | no check |

### supply chain security

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-SUPPLY-001 | dependency | automatic check + independent review (result must pass) | before done | reports only |
| SEC-SUPPLY-002 | dependency | automatic check | before done | reports only |
| SEC-SUPPLY-003 | delivery | independent review + automatic check (result must pass) | before done | no check |
| SEC-SUPPLY-005 | delivery, dependency | automatic check | before done | reports only |
| SEC-SUPPLY-006 | dependency | validated record + independent review | before done | reports only |
| SEC-SUPPLY-009 | dependency | validated record + automatic check | on a schedule | reports only |
| SEC-SUPPLY-010 | dependency | automatic check + owner approval | before done | reports only |

### threat modeling

| Rule | Raised by | Proof needed | Due | Linked check |
|---|---|---|---|---|
| SEC-TM-001 | api, auth, personal-data, integration, ai, significant-decision | independent review + validated record | before design approval | no check |
| SEC-TM-002 | api, auth, personal-data, integration, ai, significant-decision | validated record + independent review | before design approval | no check |
| SEC-TM-003 | api, auth, personal-data, integration, ai, significant-decision | independent review (analysis complete, findings settled) | before design approval | no check |
| SEC-TM-004 | api, auth, personal-data, integration, ai, significant-decision | validated record + owner approval | before design approval | no check |
| SEC-TM-005 | api, auth, personal-data, integration, ai, significant-decision | executed test + validated record | before done | no check |
| SEC-TM-006 | api, auth, personal-data, integration, ai, significant-decision | independent review + validated record | before design approval | no check |
| SEC-TM-009 | api, auth, personal-data, integration, ai, significant-decision | owner approval + validated record | before design approval | reports only |
| SEC-TM-010 | api, auth, personal-data, ai, file-upload | validated record + independent review | before design approval | can block |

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
| QA-STRAT-011 | dynamic-test | gateway control + independent review | during the run | no check |
| QA-STRAT-012 | every-change | independent review | before done | no check |
| QA-CASE-001 | every-change | validated record | before done | can block |
| QA-CASE-002 | every-change | validated record + independent review | before done | no check |
| QA-PERM-001 | api, data, auth | executed test + validated record | before done | no check |
| QA-JRN-001 | ui, auth, new-behaviour | executed test + validated record | before done | no check |
| QA-SEC-001 | api, auth, personal-data, file-upload, money | executed test + validated record | before done | no check |
| QA-DATA-001 | data | executed test | before done | no check |
| QA-API-001 | api, integration | executed test + validated record | before done | no check |
| QA-NFR-001 | new-behaviour | executed test + validated record | before done | no check |
| QA-DEF-001 | every-change | validated record | before done | no check |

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

52 of 63 recommended rules apply. They are not in the numbers above. Result of every rule: not proven here. When one is not followed, record why (GOV-EXC-007).

| Area | Rule | Raised by | Proof needed | Due | Linked check | Who confirms a deviation |
|---|---|---|---|---|---|---|
| authority and approval gates | GOV-AUTH-015 | ai, stack:claude-code, harness | independent review | before done | no check | reviewer |
| definition of done | GOV-DOD-005 | planning | independent review | before done | no check | reviewer |
| exceptions and waivers | GOV-EXC-007 | every-change | validated record + independent review | before done | no check | reviewer |
| operating principles | GOV-PRIN-006 | integration, dependency, new-infrastructure | independent review | before done | no check | reviewer |
| operating principles | GOV-PRIN-016 | every-change | independent review | before done | no check | reviewer |
| traceability model | GOV-TRC-006 | new-behaviour | validated record | before done | no check | reviewer |
| acceptance criteria and edge cases | REQ-AC-004 | new-behaviour, planning | independent review | before work starts | no check | reviewer |
| acceptance criteria and edge cases | REQ-AC-006 | new-behaviour | independent review | before work starts | no check | reviewer |
| architecture decision records | ARC-ADR-005 | significant-decision, planning | validated record | before design approval | no check | reviewer |
| code review | CQ-REVIEW-005 | every-change | automatic check + independent review | before done | no check | reviewer |
| planning and work breakdown | PLAN-010 | planning | independent review | before a report is accepted | no check | reviewer |
| release deployment and rollback | REL-DEPLOY-006 | delivery | independent review | before release | no check | reviewer and owner |
| requirements engineering | REQ-ENG-006 | new-behaviour, planning | independent review | before work starts | no check | reviewer |
| requirements engineering | REQ-ENG-009 | new-behaviour | validated record + independent review | before work starts | can block | reviewer |
| requirements engineering | REQ-ENG-010 | api, auth, personal-data, ai, new-behaviour, file-upload | independent review | before work starts | no check | reviewer and owner |
| accessibility | UX-A11Y-003 | ui | validated record | before a report is accepted | no check | reviewer |
| ai agent conduct and orchestration | AI-CONDUCT-004 | every-change | validated record | before done | no check | reviewer |
| ai agent conduct and orchestration | AI-SKILL-002 | ai | independent review | before done | no check | reviewer |
| ai agent conduct and orchestration | AI-SKILL-003 | ai | independent review | before done | no check | reviewer |
| ai agent conduct and orchestration | AI-SPEND-003 | every-run | independent review | on a schedule | no check | reviewer |
| api engineering | API-ENG-004 | api | automatic check + validated record | before done | no check | reviewer |
| architecture and system design | ARC-DES-007 | every-change | automatic check | before done | no check | reviewer |
| backend engineering | BE-ENG-005 | ui, backend, new-infrastructure | validated record | before done | no check | reviewer |
| backend engineering | BE-ENG-007 | api, data, backend, new-infrastructure | executed test + validated record | before done | no check | reviewer and owner |
| ci cd and automation | CICD-PIPE-006 | delivery | validated record | before done | no check | reviewer |
| code quality and maintainability | CQ-DEBT-003 | every-change, planning | independent review | before done | no check | reviewer |
| database engineering | DB-ENG-004 | data | validated record + independent review | before done | no check | reviewer |
| database engineering | DB-ENG-006 | data | validated record | before design approval | no check | reviewer |
| legal and regulatory compliance | LEGAL-DOC-002 | personal-data, legal | validated record | before release | no check | reviewer and owner |
| internationalization | UX-I18N-003 | ui, backend | independent review | before done | no check | reviewer |
| internationalization | UX-I18N-005 | several-languages | independent review | before done | no check | reviewer |
| observability and monitoring | OBS-MON-008 | api, backend | automatic check + independent review | before done | no check | reviewer and owner |
| performance and scalability | PERF-ENG-007 | every-change | independent review | before done | no check | reviewer |
| privacy and data protection | PRIV-DATA-004 | data, personal-data | validated record | before done | no check | reviewer and owner |
| privacy and data protection | PRIV-DATA-005 | ui, data, personal-data | independent review | before done | no check | reviewer and owner |
| privacy and data protection | PRIV-DATA-010 | ui, personal-data, legal, integration, dependency | executed test + validated record | before done | no check | reviewer and owner |
| secrets cryptography and environments | SEC-SECRETS-003 | integration, delivery, new-infrastructure | independent review | before design approval | no check | reviewer and owner |
| supply chain security | SEC-SUPPLY-004 | dependency | automatic check | before done | reports only | reviewer and owner |
| threat modeling | SEC-TM-007 | api, auth, personal-data, integration, ai, significant-decision | validated record | before design approval | no check | reviewer and owner |
| threat modeling | SEC-TM-008 | api, auth, personal-data, integration, ai, significant-decision | validated record | before design approval | no check | reviewer and owner |
| threat modeling | SEC-TM-011 | api, auth, personal-data, ai, file-upload | validated record | before release | reports only | reviewer and owner |
| threat modeling | SEC-TM-012 | api, auth, personal-data, integration, ai, significant-decision | validated record | before design approval | no check | reviewer and owner |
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
