# Pilot 2 Plan

**Status:** approved 2026-11-17; decisions D1–D5 in section 12 (D3 changed to sub-agents); runs complete, report written (`pilot-2-report.md`) · **Prepared:** 2026-11-17 · **Follows:** W6 pilot (`w6-pilot-plan.md`, `w6-pilot-report.md`, D-39) · **Uses:** K063 PHP / Composer profile (D-46)

## 1. Goal and exit criteria

The W6 pilot showed that the read-only playbooks work and that the audit's findings can be trusted (17 of 19 validated, 0 false positives). It left four things untested. Pilot 2 tests them.

| # | Question | Why W6 could not answer it | Measured by |
|---|---|---|---|
| Q1 | Does the PHP profile (K063) apply cleanly to a real PHP project? | K063 did not exist | Per rule: applies / not applicable / conflicts with the project; false positives of any check it maps to |
| Q2 | Do the zero-result checks find real problems, without false positives? | The W6 repository was mature: secrets, dependency audit and SAST found 0 of 0 | False-positive rate per check, with counts (GOV-EVID-011) |
| Q3 | Does the implementation stage work: approval → change → independent verification → done? | W6 was read-only | The four implementation-stage output checks (section 6.2) and a friction log |
| Q4 | Do real Claude Code sessions load the generated `AGENTS.md` / `CLAUDE.md` on their own? | The CLI was not logged in; sessions were sub-agents told to load the files | Whether each session cites KB rules without being told where they are |

**Exit criteria:**
1. A pilot report (`discovery/pilot-2-report.md`, anonymized) answers Q1–Q4 with counts.
2. Every check that ran has a recorded false-positive rate, or "0 of 0" with the reason.
3. At least one approved task goes through the whole implementation stage, including independent verification, or the report says exactly where it stopped and why.
4. Each check in K100 whose condition says "second pilot" or "implementation-stage run" gets a recommendation: make blocking, keep report-only, or redesign.

## 2. Shape: two repositories

| Part | Repository | Mode | Why |
|---|---|---|---|
| **A. Audit** | The W6 pilot repository again (D1) | brownfield-audit | Tests K063 (Q1), re-pilots the redesigned migration check, and runs K075 on the project's own human-written findings register (outside input, a W6 recommendation) |
| **B. Implementation** | The W6 pilot repository | implementation stage on approved tasks | Its two confirmed Low findings are known, small and approved by you, which is ideal for a first implementation run (Q3). One is exactly what SEC-PHP-005 now requires. |

Both parts use real Claude Code sessions (Q4).

**D1 consequence:** part A reuses the W6 repository, so it is mature code you already know. Q2 stays mostly open: the zero-result checks are re-run, but a mature repository is unlikely to give them true positives. Checks whose K100 condition is "a second pilot with no unresolved false positive" can still be graded on false positives, but the report must say that their ability to find real problems is untested. A less mature repository remains the way to close Q2 later.

## 3. Choosing the part-A repository (decided: D1)

| Criterion | Why |
|---|---|
| PHP with Composer | So K063 applies |
| Less mature than the W6 repository: few or no CI checks, little static analysis | Q2 needs findings to exist |
| Real code you know well enough to judge findings | Triage needs your judgment |
| Allowed to use AI tools on it (for a work repository: your employer's policy) | Prerequisite |
| Ideally has an existing human-written review or audit | Lets K075 validate outside input as well as K071's output (W6 recommendation) |
| Ideally has migrations | Re-pilots the redesigned CHK-MIGRATION-REVERSIBLE (D-39) |

## 4. Safeguards

The W6 safeguards apply unchanged: a separate worktree on a local `harness-pilot` branch, nothing pushed or merged, no dynamic testing (GOV-AUTH-003), no secrets quoted (GOV-PRIN-017), and **no project detail enters this KB repository**: only anonymized counts, patterns and friction notes.

Additional for part B, because it changes code:
- **Approval first** (GOV-AUTH-004). You approve the two tasks by ID in an approval record (K088) before any session writes code. The approval names the files the change may touch.
- **Branch only.** Changes stay on the local `harness-pilot` branch of the W6 worktree. Merging them into the real project is your separate decision afterwards, outside the pilot.
- **Small batches** (GOV-PRIN-004): each batch is stated before it starts and verified before the next one.
- **No production, no deploy** (GOV-AUTH-006, GOV-AUTH-007).

## 5. Prerequisites

| # | Item | Notes |
|---|---|---|
| P1 | Claude Code CLI logged in inside WSL (`claude` is installed at `~/.local/bin/claude`) | Needed for Q4. You log in; the pilot does not handle credentials. |
| P2 | `jsonschema` available (`.venv-wsl` from `kb/tools/requirements-dev.txt`) | So CHK-SCHEMA-VALID runs instead of N/A. In W6 it was skipped. |
| P3 | PHP toolchain: run PHP, Composer, PHPStan and PHPUnit in Docker (the W6 approach), or the project's own container wrapper | PHP is not installed in WSL; Docker is |
| P4 | Gitleaks (available), and Semgrep CE (optional) | Secrets and SAST |
| P5 | A **fresh** worktree on a new local branch `harness-pilot-2`, created from the project's current main branch; adapters generated into it (`gen_adapters.py --out <worktree>`) | The W6 worktree still exists, and its `harness-pilot` branch already holds W6's audit outputs. Auditing on top of them would bias part A. Keep or remove the W6 worktree as you prefer. |
| P6 | A pilot log outside both repositories | Timings, friction, triage |

## 6. Runs

Every run is a fresh Claude Code session started in the worktree. The prompt names the playbook or task and its parameters only.

### 6.1 Part A: audit (W6 repository, D1)

| Run | Session | What | Output |
|---|---|---|---|
| A1 | 1 | K070 discovery, `audit` extension | discovery report |
| A2 | 1 | K071 engineering audit, with K063 loaded as the stack profile | audit report, findings, tasks |
| A3 | 2 (fresh) | K075 on A2's report | validation report |
| A4 | 3 (fresh) | K075 on the project's own human-written security findings register (outside input) | validation report |
| A5 | You | Repository checks (section 7) and triage (section 8) | triage sheet |

### 6.2 Part B: implementation (W6 repository)

| Run | Session | What | Output |
|---|---|---|---|
| B1 | You | Approve the two task IDs in an approval record (K088), naming allowed files | approval record |
| B2 | 4 | Implement task 1 (upload validation, per SEC-PHP-005) in stated batches, with a regression test that fails before and passes after (QA-STRAT-007) | code, tests, task record IMPLEMENTED_UNVERIFIED |
| B3 | 4 | Implement task 2 (the list missing its directory scope), same way | same |
| B4 | 5 (fresh, never saw B2–B3) | Independent verification of both tasks (K025, AI-VERIFY-001) | verification records; tasks VERIFIED or back to IN_PROGRESS |
| B5 | You | Accept (`accepted_by`) or reject each task (GOV-VOC-005: DONE needs your acceptance) | tasks DONE |

**Known gap being tested:** no playbook covers the implementation stage. All 11 playbooks end at "request approval". B2–B4 run from the rules alone: K011 approval, GOV-PRIN-004 batches, K014 Definition of Done, K025 independent verification, K091 tasks. The friction log decides whether an implementation playbook (and its verification counterpart) should be written.

Then run the four implementation-stage output checks on the part-B records:

| Check | Rule | Question |
|---|---|---|
| CHK-TEST-CLAIM-BACKED | GOV-EVID-006, GOV-TRC-005 | Is every "tests pass" claim backed by a run artifact? |
| CHK-RTM-COMPLETE | GOV-TRC-001 | Does every task trace to a finding or requirement and to its tests? |
| CHK-APPROVAL-REF | GOV-AUTH-004 | Does every changed task carry the approval ID? |
| CHK-VERIFIER-INDEPENDENT | GOV-AUTH-011, AI-VERIFY-001 | Is the verifier a different session from the implementer, and is that recorded? |

## 7. Repository checks (part A, report-only)

`check_outputs.py --strict` runs on all pilot outputs. The §6.1 repository checks run by hand or by the project's tooling, as in W6:

| Check | How | W6 result |
|---|---|---|
| CHK-SECRETS-TREE, CHK-SECRETS-HISTORY | Gitleaks | 0 of 0 |
| CHK-DEPS-VULN | `composer audit` (SEC-PHP-002) | 0 of 0 |
| CHK-LOCKFILE | `composer.lock` tracked; `composer validate` (SEC-PHP-001) | pass |
| CHK-LINT-FORMAT-TYPES | PHPStan / PHP_CodeSniffer per K063, or the project's own | pass |
| CHK-SAST-NEW | Semgrep CE PHP rules | 0 of 0 |
| CHK-TESTS-CRITICAL, CHK-COVERAGE-REPORT | PHPUnit; coverage with PCOV if available, report-only | unit suite only; coverage skipped |
| CHK-MIGRATION-REVERSIBLE | **Redesigned definition** (D-39): central rollback record accepted; only files applied as migrations | 1 TP / 17 FP (old definition) |
| CHK-NO-PROD-AUTODEPLOY, CHK-CORS-POLICY | Read CI and configuration | 0 findings |
| CHK-DEAD-CANDIDATES | Candidates only | skipped |

Skipped as before, with reasons: CHK-SEC-HEADERS and CHK-A11Y-AUTO (need a running environment), CHK-LICENSE (no licence policy), Supabase checks (K060 deferred).

## 8. Triage and measurements

The W6 metrics apply unchanged (section 7 of `w6-pilot-plan.md`): TP / FP / UNCLEAR per result, FP rate per check, K071 precision, misses found by K075, your agreement with K075, evidence quality, schema validity, friction, effort. Added for pilot 2:

| Metric | Formula |
|---|---|
| K063 applicability | Per K063 rule: applied / NOT_APPLICABLE with reason / conflicts with the project (each conflict is a friction item) |
| Implementation-stage completion | Tasks reaching DONE ÷ tasks approved; where each one stopped otherwise |
| Regression tests | Share of tasks whose regression test failed before and passed after, with run evidence |
| Verifier independence | Whether B4 found anything B2–B3 missed, and whether session identity was recorded |
| Adapter loading | Share of sessions that cited a KB rule ID unprompted |

## 9. Order of work

| # | Task | Depends on | Effort |
|---|---|---|---|
| T1 | Decisions D1–D5 (section 10) | — | S |
| T2 | Prerequisites P1–P6 | T1 | M |
| T3 | Part A: repository checks | T2 | M |
| T4 | Part A: A1–A4 | T2 | L |
| T5 | Part B: B1 approval | T1 | S |
| T6 | Part B: B2–B5 | T2, T4, T5 | L |
| T7 | Triage | T3, T4, T6 | M |
| T8 | Pilot report and proposed KB changes (approval pack) | T7 | M |

Part A runs before part B, because both use the same repository and part B changes code (D1). Effort sizes are relative (GOV-VOC-004); no dates without capacity (PLAN-008).

## 10. Decisions needed

| # | Decision | Recommendation |
|---|---|---|
| D1 | Part-A repository: which PHP repository, and is AI-tool use allowed on it | A less mature personal PHP repository you know; for a work repository, confirm the policy first |
| D2 | Part B: use the W6 repository's two confirmed findings as the implementation tasks | Yes: small, known, already triaged as true positives |
| D3 | Sessions: real Claude Code CLI sessions (you log in, P1) | Yes; fall back to sub-agents only if login is not possible, and record the deviation |
| D4 | PHP toolchain | Docker, as in W6, or the project's own wrapper |
| D5 | If part B's changes are good, merge them into the real project afterwards | Your decision after the pilot, outside its scope |

## 11. Known limitations

- Two repositories are still a small sample; false-positive rates stay indicative.
- No implementation playbook exists; part B tests whether one is needed rather than following one.
- CHK-VERIFIER-INDEPENDENT also needs session identity to be recorded, and the harness has no mechanism for that yet. The pilot records it by hand (session start time and ID in the task record) and reports whether that is workable.

## 12. Decisions and progress (2026-11-17)

| # | Decision | Result |
|---|---|---|
| D1 | Part-A repository | **The W6 pilot repository again**, chosen by Karina Vargas Rios. AI-tool use on it was already confirmed for W6. Q2 stays largely open (section 2). |
| D2 | Part-B tasks | Planned: the W6 repository's two confirmed Low findings. **Changed by Karina Vargas Rios on 2026-11-17:** the directory-scope issue was already fixed on the main branch, so part B uses the upload check and a password-rehash finding from pilot 2's own audit. Both regression tests need a local test stack, so the approval authorizes local dynamic tests (GOV-AUTH-003). |
| D3 | Sessions | Planned: real Claude Code CLI sessions. **Changed by Karina Vargas Rios on 2026-11-17: fresh sub-agents, as in W6.** Each is told to load the worktree's `CLAUDE.md` and `AGENTS.md`. **Q4 (automatic adapter loading) is therefore not tested in pilot 2.** |
| D4 | PHP toolchain | **Docker**, or the project's own container wrapper, as in W6 |
| D5 | Merging part-B changes into the real project | **Your decision after the pilot**, outside its scope |

Because both parts now use one repository, run part A before part B: part B changes code on the `harness-pilot` branch, and part A must audit the code as it is.

| Task | Status | Notes |
|---|---|---|
| T1–T2 | Done | Fresh worktree and branch; adapters generated; project Docker tooling; Gitleaks and Semgrep |
| T3 | Done | Repository checks re-run; redesigned migration check tried with two implementations |
| T4 | Done | Sessions 1–3 (K070 + K071 with K063; K075 on K071's report; K075 on the team's own register) |
| T5–T6 | Done | Approval APR-PILOT2-001 by Karina Vargas Rios; session 4 implemented, session 5 verified independently; both tasks accepted (DONE) by Karina Vargas Rios on 2026-11-17 |
| T7 | Partly done | Check results triaged in the report; the 5 new findings await your TP / FP / UNCLEAR verdicts |
| T8 | Done | `pilot-2-report.md`; proposed changes in `pilot-2-followups-approval-pack.md` (pending decision) |
