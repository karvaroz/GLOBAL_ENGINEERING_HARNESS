# W6 Pilot Report

**Date:** 2026-11-17 · **Plan:** `w6-pilot-plan.md` · **Status:** complete; the proposed KB changes in section 7 were approved and applied on 2026-11-17 (D-39)

This report is anonymized. The pilot repository's name, code, findings text and file paths stay with that repository. Only counts, patterns and KB problems are recorded here.

## 1. Pilot repository profile

| Attribute | Value |
|---|---|
| Kind | Two related PHP web applications in one repository (a public-facing site and an internal platform) |
| Size | ~850 tracked files; ~500 PHP files; ~1,170 unit tests |
| History | ~190–330 commits (counts differ by tool), active in the last week |
| Engineering maturity | High: CI with quality, security, integration, E2E and deploy workflows; static analysis with a baseline; secret scanning; SAST with self-tested custom rules; a hand-written `AGENTS.md`; its own security findings register and ADRs |
| Mode | brownfield-audit |

A mature repository is a demanding test: most easy findings were already fixed, so the harness had to find what the project's own process missed.

## 2. What ran

| Run | Playbook | How it ran | Duration | Tool calls | Tokens (approx.) |
|---|---|---|---|---|---|
| R1 + R2 | K070 discovery (audit extension), K071 engineering audit | Fresh sub-agent, session A | ~21 min | 83 | ~271k |
| R3 | K075 review validation of R2's report | Fresh sub-agent, session B (no shared context with A) | ~18 min | 62 | ~225k |
| Checks | 10 §6.1 repository checks, report-only | By hand and the project's own Docker tooling, matching its CI | ~3 min of tool time | — | — |

**Deviation from the plan:** the Claude Code CLI in this environment was not logged in, so R1–R3 ran as fresh general-purpose sub-agents instead of separate Claude Code sessions. They had no access to the KB-authoring conversation, but they did not load the project's `CLAUDE.md` automatically; each was told to load it. The results show how the playbooks perform; they do not test automatic adapter loading.

**Scope held:** both sessions wrote only their declared outputs. The project's main checkout, its git configuration and the KB repository were unchanged after each run.

**Skipped checks:** build (no build step), coverage (only via an optional scanner), dead-code candidates (no tool), security headers and automated accessibility (need a running environment), licences (no policy yet), and the three Supabase checks (K060 deferred).

## 3. Measurements

### 3.1 Audit quality (K071, judged by K075 and the user)

| Metric | Value |
|---|---|
| Findings | 19: 0 Critical, 0 High, 0 Medium, 12 Low, 7 Informational |
| Validated as real (CONFIRMED or PARTIALLY_CONFIRMED) | **17 of 19** |
| False positives | **0 of 19** |
| Unverifiable without hosting access | 2 of 19 |
| Partly misdescribed | 5 of 19 |
| Severity lowered by validation | 2 of 19 (Low → Informational) |
| Real issues the audit missed (K075 new findings, user-triaged TP) | **5** (2 Low, 3 Informational); 3 more UNCLEAR |
| User disagreement with K075's statuses | none recorded |

Both new Low findings were confirmed in code during triage: an upload check that validates extension and file type separately, and a list that applies a permission check but not the directory scope that every sibling list applies.

### 3.2 Repository checks (§6.1)

| Check | Result | TP | FP | FP rate |
|---|---|---|---|---|
| CHK-SECRETS-TREE | 0 findings | 0 | 0 | n/a (0 of 0) |
| CHK-SECRETS-HISTORY | 0 findings | 0 | 0 | n/a (0 of 0) |
| CHK-DEPS-VULN | 0 advisories | 0 | 0 | n/a (0 of 0) |
| CHK-SAST-NEW | 0 findings | 0 | 0 | n/a (0 of 0) |
| CHK-LOCKFILE | pass | — | — | n/a |
| CHK-LINT-FORMAT-TYPES | pass (lint, static analysis ×3, code style) | — | — | n/a |
| CHK-TESTS-CRITICAL | pass (unit suite only) | — | — | n/a |
| CHK-NO-PROD-AUTODEPLOY | pass on configuration; live environment setting not verifiable | — | — | n/a |
| CHK-CORS-POLICY | pass | — | — | n/a |
| **CHK-MIGRATION-REVERSIBLE** | **18 flagged** | **1** | **17** | **94% (17 of 18)** |

Only one check produced candidates, so the exit criterion "false-positive rate recorded" is met for one check and recorded as n/a (0 of 0) for the rest (GOV-EVID-011). A single mature repository is too small a sample to judge the zero-result checks.

**Why CHK-MIGRATION-REVERSIBLE failed:** the project documents every rollback **centrally**, next to each step of its single upgrade script, including an explicit "irreversible" note where one applies. The check looked for a rollback note **inside each migration file**, and it also matched files that are not migrations: two fresh-install schema dumps, five temporary runner scripts and a documentation copy. Pattern summary:

| False-positive pattern | Count |
|---|---|
| Rollback documented centrally, not in the file | 9 |
| Temporary runner script, not a migration | 5 |
| Full schema dump, not a migration | 2 |
| Documentation copy of a migration | 1 |

The one true positive was a legacy one-off script with a data change and no rollback anywhere.

### 3.3 Output quality

| Metric | Value |
|---|---|
| Records validating against KB schemas | 67 of 67 (as reported by each session; not re-run here because `jsonschema` is not installed) |
| Every CONFIRMED / LIKELY finding has a task or disposition | yes (both sessions) |
| Security findings with ASVS / WSTG references (SEC-BASE-006) | 0: CWE and OWASP Top 10:2025 only |

## 4. Playbook friction log

Ten places where the playbooks could not be followed as written:

| # | Where | Problem |
|---|---|---|
| F1 | K071, K075 outputs | Register paths `docs/registers/findings` and `…/tasks` have no file format; the agent invented one (one JSON file per record) |
| F2 | K071, K075 vs GOV-SSOT-002 | The project already owns findings and backlog registers. The playbooks' output paths conflict with "an existing owner stays the owner", and the agents could not resolve it, so both wrote parallel registers |
| F3 | K075 vs GOV-PRIN-019 | Validation cannot update the reviewed findings and tasks in place; it wrote separate validation records and left six task changes for a person |
| F4 | K075 step 1 | Discovery output already existed from the audit run; K075 forbids writing it again, so it could not "run K070" as written |
| F5 | K071 Required context | Omits K090, K091 and K095, although its `depends_on` includes them |
| F6 | K075 skill block | Lists `trace-link.schema.json` as an output; the playbook's output table does not |
| F7 | K071 tools vs GOV-AUTH-002 | The agent read "pulling a container image" as "installing a tool" and skipped SAST, dependency audit and JS lint, relying on CI configuration instead, although running the project's own containerised wrapper was available |
| F8 | SEC-BASE-006 | ASVS and WSTG references were not added to security findings; the K110 mapping is not easy enough to apply during an audit |
| F9 | AI-ORCH-001, AI-LLMSEC-008 | Both sessions delegated reading to their own read-only sub-agents without assignment records; per-tool-call logging is not available inside a session |
| F10 | K075 scope | The 40-row control assessment was not re-validated, only the 8 rows tied to findings; the playbook does not say which is expected |

## 5. Rules unclear or contradictory in practice

- **GOV-SSOT-002 vs playbook output paths** (F2): the highest-impact problem. In any project that already has registers, every audit and validation run hits it.
- **GOV-AUTH-002 "install"** (F7): unclear whether running a project's own containerised check wrapper counts as installing.
- **"Write only the declared outputs"** combined with **GOV-PRIN-019 "update registers in place"** (F3): contradictory for a validation run.

## 6. Recommendations

**Checks (for W7):**
- Do not make CHK-MIGRATION-REVERSIBLE blocking. Redesign it: accept a central rollback record (for example in the upgrade script or a migrations index), and limit it to files that are actually applied as migrations.
- The zero-result checks cannot be graded from one mature repository. Keep them report-only until a second pilot on a less mature repository.
- Checks that mirror the project's own CI (lint, static analysis, code style, unit tests) were reliable here and can follow the project's existing blocking settings.

**Before a second pilot:**
- Run the sessions as real Claude Code sessions (CLI login), to test automatic adapter loading.
- Use a repository with an existing human-written review, so K075 is tested on outside input as well as on K071's output.
- Prefer a less mature repository, to give the zero-result checks something to find.

## 7. Proposed KB changes

| # | Change | Fixes | Kind |
|---|---|---|---|
| P1 | Playbook outputs go to the project's owner register when one exists (GOV-SSOT-002); `docs/registers/` is the default only when none exists | F2 | Playbooks K071, K075 (and others with register outputs) |
| P2 | Define the default register file format (one JSON file per record, named by ID) in DOC-ENG-001 or the register schemas | F1 | Standard K051 |
| P3 | Let K075 annotate existing findings and tasks in place (append a `validation` block), with a declared-output exemption for that | F3 | K075, D-21 note |
| P4 | Let K075 reuse a recent discovery report instead of re-running K070 | F4 | K075 |
| P5 | New KB check: a playbook's Required context and skill outputs must match its `depends_on` and output table | F5, F6 | `kb_check.py` |
| P6 | Clarify in GOV-AUTH-002 / K071 that running the project's own existing check wrappers (including containerised ones) is allowed in read-only phases; installing new tools is not | F7 | K011 note or K071 |
| P7 | Add a short "how to add ASVS and WSTG references" step to K071/K072, pointing to the K110 mapping table | F8 | Playbooks |
| P8 | State that AI-ORCH-001 assignment records and AI-LLMSEC-008 logging apply to delegation across sessions, and say what is expected for read-only helpers inside one session | F9 | K053, K054 notes |
| P9 | K075: say whether the control assessment is re-validated, or only findings | F10 | K075 |
| P10 | Redesign CHK-MIGRATION-REVERSIBLE as in section 6 | Check result | Consolidation plan §6.1 / K100 |
| P11 | Update K080's stale greenfield statement (found in W5) | — | K080 |

Several of these touch approved documents, so they go through an approval pack like the earlier waves.

## 8. W6 exit criteria

| Criterion | Status |
|---|---|
| Pilot report produced | **Met** (this document) |
| False-positive rate of the checks recorded | **Met**: 94% for the one check with candidates; n/a (0 of 0) for the others, stated explicitly |
