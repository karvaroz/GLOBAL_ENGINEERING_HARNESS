# Control Coverage Assessment

**Date:** 2026-12-24 · **Revision:** `cb6b8fa` · **Playbook:** K075, stage 1, read-only, no approval · **Status:** recommendations only; no rule, schema, playbook or script was changed

**Input:** an external review of the harness (pasted in session) that asks for a coverage assessment of 14 control domains, A to N. The "previous audit prompt" it refers to was not available.

## 1. Conclusion

The KB is broader than the review assumes. Its main weakness is reach: several operations rules exist, but no playbook loads them, so an agent following a playbook never meets them.

- No domain is COMPLETE. Eleven are PARTIAL and three (A, G, I) are DOCUMENTED_ONLY.
- Fix the wiring before adding rules. Real content gaps are recovery objectives, the lifecycle of AI features, test data, vendor exit and product outcomes.

## 2. Main findings

### F1. Four approved standards are loaded by no playbook (High)

Measured from each playbook's `depends_on` closure and a search of its text:

| Standard | Loaded by | Effect |
|---|---|---|
| K027 Incident response | none; not mentioned in any playbook | OBS-IR-001 to -006 are never reached |
| K047 Observability | none; not mentioned in any playbook | OBS-MON-001 to -008 are never reached |
| K055 Backend engineering | none; K080 only maps it for adoption | Timeouts, retries, idempotent jobs and money rules are never reached |
| K054 AI security | none; K080 uses it only to generate adapters | Part A reaches agents through `AGENTS.md`, except AI-LLMSEC-014, which only K079 cites. Part B (AI-LLMSEC-011 to -013, AI features in target applications) reaches nobody |

Also: K026 (release) is loaded only by K078 and K080, not by K082. K050 (privacy) and K040 (API) are dependencies of K083 only.

K071 shows the effect. Its area E asks about timeouts and retries but cites only K046, and its area G asks about monitoring but does not cite K047 (`kb/05-playbooks/engineering-audit.md`, step 2).

Technology profiles are also outside the closures, but by design: playbooks select them from the detected stack (GOV-PROF-001).

### F2. Enforcement depends on someone running the scripts (High)

- This repository has no CI workflow. Branch protection and rulesets cannot be used on it: GitHub answers HTTP 403, "Upgrade to GitHub Pro or make this repository public".
- Pull request 1 merged with no GitHub review; its only check was GitGuardian. A review recorded elsewhere would not show there.
- `check_outputs.py --strict` is the blocking mechanism for project records. K082's verifier runs it, but neither K048, K062 nor K080 tells a project to put it in CI.
- 122 of 469 rules name a check. 26 of the 88 rules classed E-DET name none. A named check may still be unimplemented: K100 marks CHK-GHA-PINNED-ACTIONS and the three Next.js checks "not implemented".
- Most project checks (group C) are report-only. Pilot 3 confirmed one automatic production deployment that this mode reports but does not stop.

### F3. Nothing watches for expired waivers as such (Medium)

`check_project.py` rejects an expired waiver only when a suppression or licence uses it. No check lists expired or review-overdue waivers (GOV-EXC-003, GOV-EXC-004).

### F4. Recovery has no objectives and no general restore test (High)

"RTO" and "RPO" appear nowhere in the KB. SEC-BASE-004 only assesses the ability to restore, REL-DEPLOY-005 covers irreversible migrations, and SEC-SUPA-013 covers Supabase. No universal rule requires a dated restore test.

### F5. Stale text (Low)

- `gap-register.md` counts 1 open gap but lists 2 (GAP-I18N, GAP-OPSREVIEW).
- K045 says K021 "has not been written yet"; it exists and is approved.
- K047 still calls K027 a planned gap; it is approved.
- SEC-BASE-016 says threat modelling "will live in K039 (gap)"; K039 is approved.

## 3. Coverage by domain

Enforcement: **Block** = a blocking check exists, **Report** = report-only, **None** = text only.

| Domain | Existing rules | Existing playbooks | Coverage | Enforcement | Evidence | Gap | Recommendation |
|---|---|---|---|---|---|---|---|
| A. Production operations | OBS-MON-001…008, OBS-IR-001…006, REL-DEPLOY-001…004, QA-REL-001 | K076 (QA-REL-001 only) | DOCUMENTED_ONLY | None | Release checklist, incident record; no template for either | K027 and K047 unreachable; no readiness review, error budgets, service handoff or graceful degradation | R1, R4 |
| B. Recovery and continuity | SEC-BASE-004, REL-DEPLOY-003, -005, QA-DATA-001, SEC-SUPA-013 | K071 area C, K076 | PARTIAL | None | Restore record required only for Supabase | RTO/RPO, restore cadence, failover, disaster scenarios, provider outage | R3 |
| C. Data governance | PRIV-DATA-001…006, DB-ENG-001, -005, -006, ARC-DES-005, SEC-AUTHZ-004, SEC-LOG-001 | K083; K071 (database) | PARTIAL | Report (log scan) | Personal-data inventory | Ownership and classification beyond personal data (the latter a SHOULD), residency, migration reconciliation outside money, test data | R1, R6 |
| D. Supply chain | SEC-SUPPLY-001…010, CICD-GHA-003 | K071, K072, K073, K080 | PARTIAL | Report | Dependency records, SBOM, provenance in release record | SBOM and provenance are SHOULD; no attestation level; pinned-action check not implemented | R8 |
| E. Distributed systems | BE-ENG-001…005, BE-MONEY-003, ARC-DES-012, SEC-ABUSE-001, DB-SUPA-001; K114 patterns | K083; K071 area E | PARTIAL | None | ADR for multi-store writes | K055 unreachable; circuit breakers, bulkheads, event ordering, event contracts | R1, R9 |
| F. API and database evolution | API-ENG-002…005, REL-DEPLOY-005, GOV-AUTH-008, DB-SUPA-002 | K083 | PARTIAL | Report (permanent for migrations) | API contract, release record | Consumer-driven contracts, event schemas, migration reconciliation | R1, R9 |
| G. Release and change risk | REL-DEPLOY-001…008, GOV-AUTH-006, REL-VERCEL-001…003 | None performs a release; K078 describes one | DOCUMENTED_ONLY | Report | Release record; no schema or template | Rollback is recorded, not rehearsed; no blast-radius limit; no playbook after K082 | R4 |
| H. Testing effectiveness | QA-STRAT-001…013, QA-NFR-001, QA-DATA-001, REQ-AC-002, -006 | K076, K071, K082 | PARTIAL | Block (test claims, traceability); project's own CI mode for tests | Stored runs, test cases | Test data and environments (known gap GAP-TEST); mutation, property-based, fuzz, soak and resilience tests | R6, R9 |
| I. AI governance | Coding agents: K053, AI-LLMSEC-001…010, -014, -015. Applications: AI-LLMSEC-011…013 | Agents: K082, K080. Applications: none | DOCUMENTED_ONLY for applications; PARTIAL for coding agents | Block for reviewer independence and approvals; none for applications | Run records, approvals | Prompt and model versioning, evaluation sets, regression evaluations, human fallback, provider fallback | R1, R5 |
| J. Product outcomes and process integrity | REQ-ENG-001…010, SEC-BIZ-001, BE-ENG-001, QA-JRN-001, GOV-VOC-005 | K076, K077, K071 area D | PARTIAL | Block (traceability) | Approved criteria, acceptance of tasks | Success measures, user validation, post-release evaluation; state models are assessed, not required | R9 |
| K. Internationalization and accessibility | UX-A11Y-001…003, UX-UI-010, QA-NFR-001 | K079, K083, K082 (interface tasks) | PARTIAL | Report | WCAG checklist, screenshots | Manual assistive-technology method (known); i18n missing by decision D-56 | R9 |
| L. Vendors | INF-COST-001…004, INF-ENV-002, PLAN-006, ARC-DES-008, PRIV-DATA-002, BE-ENG-003 | K078, K077 | PARTIAL | None | Provider inventory | Due diligence, outage plan, exit and data retrieval, quota handling | R7 |
| M. Architecture lifecycle | ARC-DES-001…011, ARC-ADR-001…005, CQ-DEBT-001…004, SEC-SUPPLY-009 | K071, K078, K083 | PARTIAL | None | ADRs, debt register | ADR review triggers, fitness functions, component deprecation | R9 |
| N. Enforcement | CICD-PIPE-001…007, CICD-GHA-001…008, GOV-EXC-001…007, CQ-REVIEW-009, -010, REL-DEPLOY-008 | K080 stages E to H | PARTIAL | Mixed (see F2, F3) | Check catalog, run files | No per-project map of what blocks and what can be bypassed; no periodic schedule | R2 |

### Domain N: where controls run

| Question | Answer |
|---|---|
| Run locally | `kb_check.py`, `check_outputs.py`, `check_project.py`, `check_supabase.py`; all on demand |
| Run in CI | None in this repository. In targets, whatever K080 stage E adds; no live target pipeline was inspected |
| Block pull requests | Only where the project's host requires the checks (CICD-GHA-006, CICD-GHA-008). CQ-REVIEW-009 already makes agents confirm this |
| Block deployments | Human authorization (GOV-AUTH-006). CHK-NO-PROD-AUTODEPLOY is report-only |
| Need human review | 143 rules are E-JUDG and 45 E-TOOL |
| Documentation only | 347 rules name no check |
| Bypass possible | Yes, wherever branch protection is absent. A gate bypass on deploy needs a waiver (REL-DEPLOY-008), which is itself text only |
| Evidence retained | Yes by rule (K016 run files); reproducibility depends on the verifier in K082 |
| Waivers monitored | Not as a register (F3) |
| Periodic controls scheduled | No scheduler; cadence rules (OBS-IR-006, CQ-DEBT-004, GOV-EXC-004) rely on someone remembering |

## 4. The review's own claims

| Claim | Status | Correction or evidence |
|---|---|---|
| Controls may be defined but never run | CONFIRMED | F1, F2. Loading is a second cause the review did not name |
| README lists production operations review as an open gap | PARTIALLY_CONFIRMED | GAP-OPSREVIEW is about reading live transcripts and logs safely. It is not a production readiness review, which is a separate gap |
| Backups are not proof of recovery | CONFIRMED | F4 |
| Artifact-level supply-chain evidence may be missing | PARTIALLY_CONFIRMED | SEC-SUPPLY-007 and -008 cover SBOM, provenance and checksums or signatures, as SHOULD |
| Coding-agent and application AI need separate treatment | PARTIALLY_CONFIRMED | K054 already separates them (Parts A and B). Part B is security only, and unreachable |
| A control applicability model is needed | PARTIALLY_CONFIRMED | K080 stage B already marks each standard MANDATORY to NOT_APPLICABLE. What is missing is a criticality tier to decide it by |
| Separate severity, evidence, waivers and owners per control | FALSE_POSITIVE as a gap | K012, K013, K015 and K095 define these; `kb_check.py` and `check_outputs.py` validate them |
| SLSA 1.2 is the current specification | CONFIRMED | slsa.dev, searched 2026-12-24 |
| SSDF 1.2 is a draft, 1.1 is final | CONFIRMED as far as found | NIST lists 1.2 as the 2025-12-17 draft; no final version found on 2026-12-24. Neither is pinned, by decision D-44 |
| Three areas are P0 | Not adopted | K013 reserves P0 for active critical exposure or a full blocker. None was shown, so the highest priority here is P1 |

## 5. Recommendations, in order

Each extends an existing document. None needs a new standard.

| ID | Priority | Recommendation | Extend | Rationale |
|---|---|---|---|---|
| R1 | P1 | Make K027, K047, K055, K054 Part B, K026, K050 and K040 reachable. Use Conditional context tables, because K071 already loads 36 documents. Add a KB check that every approved standard is reachable from a playbook | K071, K072, K082, K100 | Activates existing approved rules; smallest change with the widest effect |
| R2 | P1 | Run `kb_check.py` in CI here. Have K080 stage E add `check_outputs.py --strict` to target pipelines and record, per control, where it runs, whether it blocks and how it can be bypassed. Add a waiver-register expiry check | K080, K048, K062, CICD-PIPE-006, K100 | Controls must execute |
| R3 | P1 | Require owner-set recovery objectives and a dated restore test. Keep "configured", "produced", "integrity checked", "restored" and "objective met" as separate claims | K026 or K049; QA-REL-001 | Data loss is the highest-impact uncovered risk |
| R4 | P2 | Add a criticality tier to the K080 adoption record, then a tiered readiness gate: owner, alerts, runbook, dependency failure, rehearsed rollback, cost. A release step after K082 applies it | K080, QA-REL-001, K026, K099 | The tier keeps small tools light, so it comes first |
| R5 | P2 | Add lifecycle rules for AI features: versioned prompts and models, an evaluation set, re-evaluation on change, fallback and human override | K054 Part B, K045 | Applies only to projects with AI features |
| R6 | P2 | Close GAP-TEST for test data and environments; add reconciliation evidence for data migrations | K045, K050, REL-DEPLOY-005 | Known open gap; affects personal data |
| R7 | P2 | Add outage behaviour, data retrieval and exit notes to the provider inventory | INF-COST-001 | The inventory already exists |
| R8 | P3 | Implement CHK-GHA-PINNED-ACTIONS. Raise SBOM and provenance to MUST only for the higher criticality tiers; consider pinning SLSA 1.2 | K037, K062, K110 | Rules exist; depends on R4 |
| R9 | P3 | Take on when a project needs them: circuit breakers and event contracts, mutation and fuzz testing, outcome measures, ADR review triggers, accessibility method, i18n | K055, K040, K045, K020, K023, K044 | No pilot has shown the need (GOV-PRIN-007) |

**Do not add:** separate standards for reliability, recovery or data governance (they would duplicate K026, K047, K050); a second evidence or waiver model; a second applicability vocabulary.

R1 and R2 can be done in parallel if one owner edits K100. R3 is independent. R4 comes before R8. Every change needs an approval pack and, under AI-INSTR-004, an evidence basis; here it is `reported`, confirmed by reading the files.

## 6. Method and limitations

- Extracted all 469 rules; read the statements in the domains concerned, some shortened in the listing. Computed playbook closures, searched the KB for the review's terms, and read the check catalog, gap register and matching lines of the pilot reports.
- `kb_check.py` on this revision: 26 pass, 0 fail, 1 warn (the known K114 `needs-review` entries).
- "Loaded by no playbook" describes the documents. An agent can still open a standard on its own, and no session transcripts were examined to see how often that happens.
- No target project was inspected, so this says nothing about how controls run in live pipelines. Establishing that needs read access to a target repository's workflows and branch rules.
- This is a coverage matrix, not the full 15-section K075 report. No K090 or K091 records were created; recommendations become tasks if the owner accepts them.
- One session wrote this, with no independent review.
