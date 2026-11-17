# Pilot 2 Report

**Date:** 2026-11-17 · **Plan:** `pilot-2-plan.md` · **Status:** runs complete; triage of new findings (T7) pending the user; proposed KB changes in `pilot-2-followups-approval-pack.md`, pending decision

This report is anonymized, like the W6 report. The repository's name, code, file paths, findings text and register IDs stay with that repository. Only counts, patterns and KB problems are recorded here.

## 1. What was tested

| Part | Repository | What ran |
|---|---|---|
| A. Audit | The W6 pilot repository (two related PHP web applications, mature CI) on a fresh branch from its current main (D1) | Repository checks; session 1 K070 + K071 with the new PHP profile K063; session 2 K075 on session 1's audit; session 3 K075 on the project team's own security findings register (outside input) |
| B. Implementation | Same repository, after part A | Approval APR-PILOT2-001 by the user for two tasks from part A; session 4 implemented; session 5 verified independently; the user accepted both |

**Deviations from the plan:**
- **D3:** sessions ran as fresh sub-agents told to load the generated `CLAUDE.md` and `AGENTS.md`, not as real Claude Code CLI sessions. **Q4 (automatic adapter loading) remains untested.**
- **D2:** the W6 directory-scope issue planned for part B was already fixed on the main branch. The user replaced it with a password-rehash finding from session 1.
- **Session 1 ran local dynamic tests.** It ran the project's integration, upgrade and restore suites against a local Docker stack, which the plan's safeguards excluded. These were local only, with test data, and the session restored the file modes the suites changed. Sessions 2 and 3 were told explicitly not to run them. Section 5, item U1, covers the rule problem behind this.

| Session | Role | Duration | Tool calls | Tokens (approx.) |
|---|---|---|---|---|
| 1 | Discovery + audit (K070, K071, K063) | ~29 min | 162 | ~418k |
| 2 | Validation of session 1 (K075) | ~18 min | 121 | ~320k |
| 3 | Validation of the team's own register (K075) | ~19 min | 110 | ~357k |
| 4 | Implementation of 2 tasks | ~12 min | 79 | ~184k |
| 5 | Independent verification | ~9 min | 40 | ~150k |

## 2. Answers to the pilot questions

| # | Question | Answer |
|---|---|---|
| Q1 | Does K063 apply cleanly to a real PHP project? | **Mostly, with three fit problems.** The 14 rules break down as 6 PASS, 5 PARTIAL, 2 FAIL in one of the two applications, and 1 UNVERIFIABLE (production configuration not readable). The rule findings matched an independent probe of the code. Fit problems: SEC-PHP-001 and INF-PHP-001 assume each application has its own Composer manifest (here only the tooling has one); SEC-PHP-008 gives no guidance when the project uses an equivalent control instead of `use_strict_mode`. |
| Q2 | Do the zero-result checks find real problems without false positives? | **Still open.** The mature repository again gave 0 of 0 for secrets (tree and history), dependency audit and SAST. Their false-positive rate is 0 of 0 in two pilots, but their ability to find real problems is untested. A less mature repository is still needed. |
| Q3 | Does the implementation stage work? | **Yes, end to end, but from the rules alone and with heavy friction.** 2 of 2 approved tasks reached DONE: approval, stated batches, regression test failing before and passing after, independent verification that reproduced every claim, and user acceptance. But **all four implementation-stage output checks were N/A** on the records as kept (section 3.3), and the implementer and verifier logged 21 friction items between them (10 and 11). |
| Q4 | Do real sessions load the adapters automatically? | Not tested (D3). |

## 3. Measurements

### 3.1 Audit quality

| Metric | W6 | Pilot 2 |
|---|---|---|
| K071 findings | 19 | 16 (0 Critical, 0 High, 1 Medium, 12 Low, 3 Informational) |
| Validated as real by K075 (CONFIRMED or PARTIALLY_CONFIRMED) | 17 of 19 | **15 of 16** (14 + 1) |
| False positives | 0 | **0** |
| Unverifiable without hosting access | 2 | 1 |
| Partly misdescribed | 5 | 1 partly confirmed, plus several corrected locations and one wrong control-assessment row |
| Severity changed by validation | 2 | 0 |
| Real issues the audit missed (K075 new findings) | 5 TP | 1 (session 2), triage pending |

**Outside input (session 3, K075 on the team's own register of 51 entries):**
- 34 ALREADY_FIXED;
- 5 CONFIRMED (mostly accepted risks);
- 5 FALSE_POSITIVE, which are the register's own "verified control" entries (a vocabulary mapping that agrees with the register);
- 7 UNVERIFIABLE (hosting, GitHub, DNS or production access needed);
- no entry found wrong, no severity changed;
- 4 new findings (2 Low, 2 Informational), triage pending.

Of the 34 fixes, 22 are supported by code tracing only, because their proof tests are integration tests the session was not allowed to run.

### 3.2 Repository checks

| Check | Result | TP | FP |
|---|---|---|---|
| CHK-SECRETS-TREE, CHK-SECRETS-HISTORY | 0 findings | 0 | 0 |
| CHK-DEPS-VULN | 0 advisories | 0 | 0 |
| CHK-LOCKFILE | pass | — | — |
| CHK-LINT-FORMAT-TYPES | pass (lint, static analysis, code style) | — | — |
| CHK-TESTS-CRITICAL | unit suite pass; full integration suite pass in part B | — | — |
| CHK-SAST-NEW | 0 findings; the project's own rule self-tests pass | 0 | 0 |
| CHK-COVERAGE-REPORT | measured locally by session 1 (report-only); not in CI | — | — |
| **CHK-MIGRATION-REVERSIBLE (redesigned, D-39)** | 106 steps in the central upgrade scripts. Implementation 1 (comment-block heuristic): 4 flags, **1 TP, 3 FP**. Implementation 2 (name matching): 1 flag, an FP, and it **missed** the TP | 1 | 3 |
| CHK-NO-PROD-AUTODEPLOY, CHK-CORS-POLICY | Not run by hand in pilot 2. Session 1's control assessment marks automatic production deployment as FAIL, accepted by a project ADR rather than a K015 waiver; W6 had recorded "0 findings" for this check. **UNCLEAR:** the W6 result may have been a false negative | — | — |

**Migration check:** the redesigned definition is right; the real finding is one upgrade step with no rollback note. But free-text rollback notes cannot be checked reliably by a script. Both implementations either flagged correct notes or missed the missing one.

### 3.3 Output quality and the implementation-stage checks

| Metric | Result |
|---|---|
| Records validating against the KB schemas | Session 1: 33 of 33; session 2: 52 of 52; session 3: 90 of 90 (each validated with `jsonschema` directly) |
| `check_outputs.py` CHK-SCHEMA-VALID | N/A in every run: it needs the `referencing` package, which was not installed |
| Implementation-stage checks on the records as kept | **All four N/A.** The checker reads one JSON file per record (DOC-ENG-007). The project's owner registers are Markdown (GOV-SSOT-002, D-39), so the checker found no task or test records. The task records in the review reports still said NOT_STARTED |
| The same checks on a transcription of the real state into JSON (scratch copy) | CHK-TEST-CLAIM-BACKED, CHK-APPROVAL-REF, CHK-VERIFIER-INDEPENDENT and CHK-TASK-COMPLETE **pass**; CHK-RTM-COMPLETE stays N/A (it covers requirements, not finding-driven work) |
| Schema validity of the transcribed test-case records | **Fail.** `test-case.schema.json` has no link to a finding (only `requirement_ids`), and it requires a `run_id` for a PASSED result, but no run-ID convention exists. The checker passed records the schema rejects because its schema step was N/A |
| Regression tests failing before and passing after | 2 of 2, reproduced by the verifier with a read-only overlay of the old file in a throwaway test stack |
| Verifier independence | Recorded by hand as session labels; the verifier never saw the author's context. A mutation (removing one line of the fix) made the author's test fail, so the test guards the change |

## 4. Friction log (summary)

The five sessions logged 67 items: 23 (session 1), 11 (session 2), 12 (session 3), 10 (session 4) and 11 (session 5). Several sessions reported the same problem. Grouped by theme:

| Group | From sessions | Examples |
|---|---|---|
| **No implementation playbook** | 4, 5 (all 21 of their items) | Where test-run evidence and run logs go (author and verifier both used temporary folders); who sets IN_REVIEW; no "send back" transition; whether one session may review and verify; no field for the Definition of Done checklist; no T3 report location; how a verifier reproduces "fails before" without changing code; whether a failing test is committed first; what to do when register edits from earlier sessions are still uncommitted |
| **Owner registers vs harness records** (GOV-SSOT-002 with DOC-ENG-007, K013) | 1, 2, 3, 4, 5 | Project registers are Markdown with their own IDs, severities ("Info"), priorities (P1–P3), effort in days and statuses; no mapping to K013; K090/K091 fields have nowhere to go, so full records sit in report appendices; `check_outputs.py` cannot read them |
| **K075** | 2, 3 | Outputs says T2 + T5 but Final report says the D04 §8 15 sections; second run has no output-path rule; validation statuses undefined, with no value for accepted risk; items neither in focus nor exclusions; reuse of a discovery report made with another extension |
| **K070 / K071** | 1 | K071 never loads a stack profile and omits K090, K091, K095 and K022 from its context; T1 has no sections for several core items and candidates; GOV-SSOT-004 "recommend a location first" in an unattended run; provenance counts for mixed rows |
| **Read-only boundary** (GOV-AUTH-001/002/003) | 1, 4, 5 | Whether the project's integration suites are "existing suites" or dynamic tests; whether the wrapper's automatic dependency install counts as installing; the project's own suites change tracked files, and restoring them is not an allowed action |
| **Adapters and tooling** | 1, 2, 5 | K024/K025 review and verification rules are not in the generated `AGENTS.md`; `check_outputs.py` schema step needs `referencing`; the K000 integrity command uses a Windows path |
| **Other** | 1 | A project ADR accepting a risk instead of a K015 waiver; a KB verdict that disagrees with an existing register disposition |

Per-session summaries stay in the private pilot log, next to the pilot repository.

## 5. Rules unclear or contradictory in practice

- **U1, GOV-AUTH-001 vs GOV-AUTH-003:** "run existing test suites" (read-only tier) and "dynamic tests only where authorized" overlap for integration suites that start services and send HTTP requests on a local stack. Session 1 read them as existing suites; the plan treated them as dynamic.
- **U2, GOV-SSOT-002 vs DOC-ENG-007 and the harness-output checks:** writing to the project's owner register is correct, but then no check can read the result.
- **U3, GOV-VOC-005:** the lifecycle has no backward transition, and K024 review and K025 verification are not separated in it.
- **U4, GOV-PROF-003 with SEC-PHP-008:** an equivalent control cannot satisfy a profile MUST, and a profile cannot relax; the only route is a waiver, which the profile does not mention.

## 6. Recommendations

1. **Write an implementation-and-verification playbook** before anyone uses the harness to change code. It should answer the 21 implementation-stage friction items.
2. **Make harness records visible to the checks** when a project keeps Markdown registers, without creating a second source of truth (approval pack, item A2).
3. **Fix the schemas and the checker** so they agree: test cases link to findings; run IDs get a convention or are optional when a test-run reference is present; the task schema gets a Definition of Done field; CHK-SCHEMA-VALID works without the extra package.
4. **Keep the four implementation-stage checks report-only.** They passed only on a transcription, not on the records as kept.
5. **Reclassify CHK-MIGRATION-REVERSIBLE** as a review item (E-JUDG), permanently report-only.
6. **Keep the zero-result checks report-only.** Q2 needs a less mature repository.
7. **Re-check CHK-NO-PROD-AUTODEPLOY** against the W6 result, which may have been a false negative.
8. **Amend K063** for the tooling-only Composer manifest case, and add a note on equivalent controls (waiver route).
9. **Decide the integration-suite boundary** (U1) in K011.

## 7. Exit criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Report answers Q1–Q4 with counts | Met for Q1–Q3; Q4 not tested (D3), stated |
| 2 | Every check that ran has an FP rate or "0 of 0" with the reason | Met (section 3.2) |
| 3 | At least one approved task through the whole implementation stage | **Met: 2 of 2** |
| 4 | Recommendation for every K100 check whose condition names a second pilot or an implementation-stage run | Met (section 6, items 4–7); recorded in the approval pack |
