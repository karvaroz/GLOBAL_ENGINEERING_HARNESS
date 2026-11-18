# Pilot 4 Report

**Date:** 2026-11-18 · **Plan:** `pilot-4-plan.md` (O1–O10 decided) · **Status:** complete; follow-ups approved and applied (D-61); stage C triaged by the user on 2026-11-18

This report is anonymized. The repository's name, code, paths and finding text stay in the private pilot notes, outside this repository. Only counts, patterns and KB problems are recorded here.

## 1. What ran

**Repository:** candidate A, a small Node.js worker in a work repository, chosen as the least mature candidate: no CI, no linter or scanner configuration, a few commits, offline unit tests. The user confirmed in writing that AI-tool use is allowed (O2). A fresh local worktree on `harness-pilot-4`; nothing pushed, no remote, the original checkout untouched, the gitignored local environment file never opened.

**Sessions:** seven real Claude Code CLI sessions, all started with `run_session.py`, which recorded each session's ID, clock start and end, cost, turns and permission denials.

| # | Role | Playbook | Clock (UTC) | Cost (USD) | Turns | Denials |
|---|---|---|---|---|---|---|
| 1 | Discovery + audit | K070, K071 | 16:36–16:56 | 9.33 | 154 | 19 |
| 2 | Validation | K075 | 16:57–17:08 | 5.38 | 132 | 10 |
| 3 | Implementer | K082 | 17:45–17:55 | 3.59 | 76 | 12 |
| 4 | Verifier | K082 | 17:56–18:03 | 2.96 | 85 | 11 |
| 5 | Implementer (amended approval) | K082 | 18:11–18:14 | 1.78 | 53 | 5 |
| 6 | Verifier | K082 | 18:15–18:24 | 3.41 | 56 | 2 |
| 7 | Verifier | K082 | 18:27–18:39 | 4.65 | 90 | 5 |
| | **Total** | | **~74 min** | **31.10** | **646** | **64** |

**Stage B:** one task approved by the user (a Low security fix with an offline regression test). It went NOT_STARTED → IN_REVIEW → BLOCKED → (amended approval) → BLOCKED → VERIFIED → **DONE**, accepted by the user.

## 2. Answers to the pilot questions

| # | Question | Answer |
|---|---|---|
| Q2 | Do the checks that found nothing before find real problems, without false positives, on a less mature repository? | **Answered for this repository.** Real problems found: 2 dependency advisories (one unused package chain) and 1 licence problem (a non-commercial licence), all TP by user triage. SAST: 4 results, 1 TP (low-impact ReDoS from remote input) and 3 FP. Secrets in tree and history: 0, with no evidence of a miss. CHK-LOG-SENSITIVE: 4 TP on stage-B run files |
| Q5 | Can K082 run without detours? | **Yes, after the D-61 fixes (B6, section 7).** In the first task: still open. The task reached DONE, but through **2 detours** (BLOCKED twice), both caused by the harness: the approval did not name test-case records (the K082 approver checklist does not mention them), and the verifier's permissions blocked its independent "fails before" run twice (allowlist form, then writes outside the working directories) |
| Q6 | Are identities and times recorded by the runner? | **Yes, 7 of 7 sessions.** 0 session-written times disagreed with the clock. One hand-written time was wrong: the operator's own `granted_at` in the first approval, 22 minutes off, corrected from the clock before use |
| Q7 | K060 on a Supabase repository | Not applicable: candidate A is not a Supabase repository (O3). CHK-SERVICE-KEY-CLIENT ran: PASS |

## 3. Measurements

### 3.1 Audit quality

| Metric | Pilot 3 | Pilot 4 |
|---|---|---|
| K071 findings | 46 | 14 (0 C, 0 H, 4 M, 8 L, 2 I) |
| Validated real by K075 | 44 of 46 | **14 of 14** (11 confirmed, 3 partly confirmed) |
| False positives | 0 | **0** |
| Severity changed | 5 | 0 |
| New findings from K075 | 11 | 2 (Low) |

The stage-B task fixed one of K075's two new findings.

### 3.2 Project checks (stage C, before the audit; user triage 2026-11-18)

| Check | Result | TP | FP | UNCLEAR |
|---|---|---|---|---|
| CHK-SECRETS-TREE, -HISTORY | 0 | 0 | 0 | 0 |
| CHK-DEPS-VULN | 2 high (one chain) | 2 | 0 | 0 |
| CHK-LOCKFILE | pass | — | — | — |
| CHK-SAST-NEW | 4 | 1 | 3 | 0 |
| CHK-LICENSE | 1 WARN (non-commercial licence) | 1 | 0 | 0 |
| CHK-SUPPRESSION-WAIVER | 0 suppressions | — | — | — |
| CHK-SERVICE-KEY-CLIENT | pass | — | — | — |
| CHK-NO-PROD-AUTODEPLOY | 0 (manual deploy script) | — | — | — |
| CHK-CORS-POLICY, CHK-CI-LOCAL-PARITY, migration and Supabase checks | N/A | | | |
| Unit tests | 151 / 151 offline (loopback-only network) | | | |

### 3.3 Implementation stage (K082)

| Metric | Result |
|---|---|
| Approved tasks reaching DONE | 1 of 1, after 2 detours |
| Regression tests fail before, pass after | Yes: on the old code exactly the 2 new tests failed (42 of 44 passed); after the fix 44 / 44 and the full suite 153 / 153 |
| Output checks on the records as kept (final) | **12 PASS, 0 FAIL, 1 WARN, 3 N/A**, the same with `--strict-all`. TEST-CLAIM-BACKED, RTM-COMPLETE, APPROVAL-REF, OWNER-REF and VERIFIER-INDEPENDENT all PASS |
| Changed files inside the approval | All |
| New dependencies, suppressions | 0, 0 |
| CHK-LOG-SENSITIVE on stage-B run files | 4 OS-username paths (WARN, all TP by user triage) |

## 4. Friction

| Theme | What happened |
|---|---|
| **Approval scope** | The approver checklist (K082) names code, tests, the owner register, findings, the running-state file and the build, but not test-case records (K092), so CHK-RTM-COMPLETE could not pass under the first approval |
| **Session permissions** | A user-level hook rewrote every shell command, so commands no longer matched their allowlists (stage A: 29 denials; sessions could not commit). Fixed for stage B with a per-session `--settings` override in `run_session.py`. Allowlist rules do not match `git -C …` or `cd && …`; `python3 -c` and `node -e` are denied, so sessions cannot parse JSON |
| **Verifier "fails before"** | K082 asks the verifier to rerun the new tests on the old code independently. Needed: a throwaway worktree, write access to it (only directories passed with `--add-dir`), and installed dependencies in it (a fresh worktree has none, and a test file that fails to load would look like a "fails before") |
| **Default permission mode** | `run_session.py` defaults to `acceptEdits`, which also auto-accepts edits inside the KB folder passed with `--add-dir`. Stage B ran in `default` mode with an explicit allowlist, with no denied edits |
| **Records** | Session 4 left its records uncommitted; the operator committed them. Session 7 added singular `author` / `reviewer` next to the lists. Finding records cite ASVS chapters (`V12`) instead of `v5.0.0-` IDs (CHK-SECREQ-ASVS-REF WARN) |
| **Offline tests** | Loopback-only network wrappers were needed; stage-B sessions 3–4 did not know about them, so their reports said "offline by design only" (fixed in the prompts for sessions 5–7) |
| **Approval times** | The operator wrote one approval time by hand, 22 minutes off; caught and corrected from the clock |

## 5. Recommendations

1. **K082 approver checklist:** add test-case records (K092) for SECURITY_FIX and BUGFIX tasks, and the verifier's "fails before" method and what it needs (a throwaway worktree with dependencies, outside the project tree).
2. **Session tooling:** a K082 allowlist template per role; `run_session.py` defaults to `default` permission mode; an option that creates a throwaway directory and passes it with `--add-dir`; the prompt states how tests are kept offline.
3. **Records:** CHK-VERIFIER-INDEPENDENT warns when singular and list identity fields disagree; K071 cites ASVS as `v5.0.0-` IDs (D-60).
4. **Checks:** keep the five implementation-stage checks report-only (Q5 open, 2 detours). Record the Q2 counts in K100; no check moves to blocking from one repository's results.
5. **Next:** the user's triage of the stage C results, then one more K082 run with the fixes above to close Q5.

## 6. Exit criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Report answers the questions with counts | Met; Q5 open |
| 2 | Stage C checks triaged | Met: user verdicts on 2026-11-18 (TP 5 results, FP 3, UNCLEAR 0) |
| 3 | One approved task through K082 to DONE, checks on records as kept | Met: DONE, 12 pass 0 fail; with 2 detours |

## 7. B6: second K082 run (D-62)

One more task on the same repository, approved by the user (a Low/P3 BUGFIX), with the D-61 changes in place: the K082 1.1.0 approver checklist (test-case records, run files, the throwaway location and commands named in the approval), the allowlist templates, `--scratch-dir`, `--offline-note`, `default` permission mode.

| # | Role | Clock (UTC) | Cost (USD) | Turns | Denials |
|---|---|---|---|---|---|
| 8 | Implementer | 19:03–19:18 | 4.83 | 103 | 0 |
| 9 | Verifier | 19:18–19:30 | 3.42 | 84 | 1 |
| | **Total** | **~27 min** | **8.25** | **187** | **1** |

| Metric | Result |
|---|---|
| Detours (BLOCKED, amended approvals, operator steps during sessions) | **0** |
| State | NOT_STARTED → IN_REVIEW → VERIFIED → **DONE**, accepted by the user |
| Fails before, pass after | Independent run in the throwaway worktree: exactly the 2 regression tests fail on their assertions (21 of 23 pass); after the fix 156 / 156 |
| Scratch directory after the session | Empty (worktree and dependency link removed) |
| Output checks on the records as kept | 12 PASS, 0 FAIL, 1 WARN (older findings' ASVS IDs), 3 N/A; same with `--strict-all` |
| Changed files inside the approval | All 20 |
| New dependencies, suppressions, secrets | 0, 0, 0 |
| CHK-LOG-SENSITIVE on the new run files | 0 (home paths written as `~`, as the approval asked) |
| The one denial | A `git -c … status` form not on the template allowlist; the session continued without it |

**Q5 answer:** with the approval naming everything the Definition of Done touches, K082 ran from approval to VERIFIED without a detour. Under D-49 this meets the condition for moving the implementation-stage checks out of report-only. That mode change is a separate decision for the user.

**Found by the verifier, for the user:** it changed one control row in the project's audit from PARTIAL to PASS before acceptance. K082 does not say whether a verifier may do that.
