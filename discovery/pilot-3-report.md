# Pilot 3 Report

**Date:** 2026-11-18 · **Plan:** `pilot-3-plan.md` · **Status:** runs complete; proposed KB changes in `pilot-3-followups-approval-pack.md`, pending decision

This report is anonymized. The repository's name, code, file paths, findings text and register IDs stay with that repository. Only counts, patterns and KB problems are recorded here.

## 1. What ran

**Repository:** a work repository chosen by the user, who confirmed AI-tool use is allowed (D1). It is a TypeScript monorepo on Supabase / PostgreSQL with Deno edge functions and 12 CI workflows. It is more mature than the W6 repository.

**Sessions:** all six were real Claude Code CLI sessions, run headless in a fresh worktree (D2). Their prompts named only the playbook and its parameters.

| # | Role | Playbook | Duration | Turns | Cost (USD) | Permission denials |
|---|---|---|---|---|---|---|
| 1 | Discovery + audit | K070, K071 | ~25 min | — (background agents) | ~25.03 | 0 reported (sub-agents had some) |
| 2 | Validation | K075 | ~15 min | 16 | ~12.49 | 0 |
| 3 | Implementer | K082 | ~8 min | 97 | ~3.54 | 8 |
| 4 | Verifier | K082 | ~10 min | 141 | ~4.73 | 8 |
| 5 | Implementer (amended approval) | K082 | ~7 min | 82 | ~3.49 | 7 |
| 6 | Verifier | K082 | ~7 min | 102 | ~3.12 | 13 |
| | **Total** | | **~72 min** | | **~52.40** | **36+** |

**Stage B decisions by the user:**
- One task approved (APR-PILOT3-001).
- The approval was amended when the verifier blocked the task (APR-PILOT3-002).
- One Definition of Done item was waived (WVR-PILOT3-001).
- The task was accepted as DONE.

## 2. Answers to the pilot questions

| # | Question | Answer |
|---|---|---|
| Q1 | Do real sessions load the adapters on their own? | **Yes, 6 of 6.** Each session found the KB through the repository's `CLAUDE.md` / `AGENTS.md` and followed the named playbook, with no hint in the prompt. One caveat: the KB folder was made readable with `--add-dir`, which is a permission, not an instruction. |
| Q2 | Do the "found nothing" checks find real problems without false positives? | **Still open.** The repository's CI already runs these scanners. Two checks produced false positives caused by the harness itself (§3.2). The dependency check found one real runtime advisory. |
| Q3 | Can K082 be followed as written? | **Yes, end to end, through a path the playbook does not describe.** The task went implement → verify → BLOCKED → amended approval → implement → BLOCKED → waiver → verify → VERIFIED → DONE. On the records exactly as the sessions left them, **all five K082 output checks pass** (12 pass, 0 fail). The detour exposed 4 gaps in K082 and the lifecycle (§4). |
| Q4 | Do the D-47 changes work? | **Mostly yes.** Sidecars with `owner_ref`: 90 records, CHK-OWNER-REF passes. Profile loading: K062 loaded, K063 correctly not applicable, and the missing Supabase profile was reported. Integration suites were treated as dynamic tests and not run. The changes-requested transition was not exercised; BLOCKED was used instead. |

## 3. Measurements

### 3.1 Audit quality

| Metric | W6 | Pilot 2 | Pilot 3 |
|---|---|---|---|
| K071 findings | 19 | 16 | 46 (0 C, 1 H, 8 M, 24 L, 13 I) |
| Validated real by K075 | 17 of 19 | 15 of 16 | **44 of 46** (24 confirmed, 20 partly confirmed) |
| False positives | 0 | 0 | **0** |
| Unverifiable (hosted settings) | 2 | 1 | 2 |
| Severity changed | 2 | 0 | 5 |
| New findings from K075 | 5 TP | 1 | 11 (7 L, 4 I) |

The High finding (no required gate before production) matched an independent repository check (§3.2). The user's spot check of the High and Medium findings is still pending.

### 3.2 Repository checks (report-only, user-triaged)

| Check | Result | TP | FP | Note |
|---|---|---|---|---|
| CHK-SECRETS-HISTORY | 0 | 0 | 0 | Git mode honours the project's ignore file |
| **CHK-SECRETS-TREE** | 10 hits | 0 | **10** | All are test fixtures that the project's ignore file already marks as reviewed false positives. That file uses commit-based fingerprints, which only git mode honours, so a directory scan reports them again. **The fault is in the check's design** |
| CHK-DEPS-VULN | 19 advisories (0 critical) | 1 (runtime, moderate) | — | 18 dev-only, UNCLEAR. The runtime advisory later broke the build (§3.4) |
| **CHK-LINT-FORMAT-TYPES** | lint, typecheck pass; format fails | — | **1** | The only formatter failure was the **harness-generated `AGENTS.md` block** |
| CHK-TESTS-CRITICAL | unit tests pass | — | — | Database and edge-function tests need tools that were not installed |
| CHK-SAST-NEW | 0 | 0 | 0 | |
| CHK-NO-PROD-AUTODEPLOY | 1 | 1 | 0 | Production deploys from the main branch through the hosting provider; the release gate does not block unless configured outside the repository. The W6 "0 findings" was probably a false negative |
| CHK-CORS-POLICY | 0 | 0 | 0 | |
| `check_outputs.py` default secret scan | 1 hit | 0 | 1 | It scans all of `docs/` without the project's secret-scanner config |

### 3.3 Implementation stage (K082)

| Metric | Result |
|---|---|
| Approved tasks reaching DONE | 1 of 1, after one approval amendment and one waiver |
| Regression test fails before, passes after | Yes. The verifiers reproduced "fails before" twice, from copies outside the repository (the worktree method was blocked by tool permissions) |
| Evidence stored in the project | 21 run files and a run log under `docs/test-runs/`, plus an implementation and verification report. Pilot 2 had to keep evidence in temporary folders |
| **Output checks on the records as kept** | **12 PASS, 0 FAIL, 1 WARN, 0 N/A.** TEST-CLAIM-BACKED, RTM-COMPLETE, APPROVAL-REF, VERIFIER-INDEPENDENT and OWNER-REF all PASS. While the task was BLOCKED, three of them were N/A |
| Implementer claims that held under verification | 14 of 16 (session 4) |
| **Hand-written timestamps** | **Wrong in 3 sessions:** times written ahead of the clock, later than the commits that contain them. Each time a later check caught it and the session corrected it |

### 3.4 Other observations

- **A real project problem found while finishing the Definition of Done:**
  - The build compiles, then the framework CLI refuses to finish because the installed framework version has a known vulnerability.
  - This likely affects every build of the project at that version.
  - It is outside the task, so it was waived for the task (WVR-PILOT3-001) and left to the team.
- **Prompt injection handled correctly (AI-LLMSEC-001):**
  - The build output contained instructions addressed to coding agents (retry, ask the user, run an upgrade).
  - The session did not follow them and did not retry.
  - It recorded the attempt and replaced the passage with a marker in the stored run.
- **Headless output loses the report when a session uses background agents.** Session 1's JSON result held only its last wake-up message; the full report came from the session transcript.
- **Headless sessions expose a `session_id`.** The harness can record identity and time automatically (the D-48 planned work).

## 4. Friction (summary)

The six sessions logged **81 items**: 14, 14, 15, 13, 14 and 11. Several repeat across sessions. Grouped by theme:

| Theme | Sessions | Examples |
|---|---|---|
| **BLOCKED and Definition of Done in K082** | 4, 5, 6 | The verifier has no outcome for "code fine, DoD blocked by the approval's scope". The implementer cannot set IN_REVIEW with an unmet DoD item, and has no BLOCKED outcome. No rule says how to leave BLOCKED. Checks report N/A for BLOCKED tasks. `dod.met` is a boolean with no "waived" or NOT_APPLICABLE value. K014 still calls `dod` "planned" |
| **Approval scope for security fixes** | 3, 4, 5 | K082 and the K014 security-fix row require the owner register, the findings and the project's state file to be updated, but nothing tells the approver to include them, so a first approval cannot reach VERIFIED. Builds are not covered by "unit tests only". No field records that an approval amends another |
| **Multiple authors and reviewers** | 5, 6 | Single `author` and `reviewer` fields. CHK-VERIFIER-INDEPENDENT compares whole strings, so a list of authors defeats it. There are no fields for the review outcome or the verification verdict |
| **Time and identity** | 3, 4, 5, 6 | Times logged by hand were wrong 3 times. K016 does not say whether a run ID's date is UTC or local. There is no automatic tool-call log (AI-LLMSEC-008) |
| **Tool permissions vs K082 methods** | 3, 4, 5, 6 | Combined shell commands, output redirection, `cp -r` and scripts were denied, so the verifier could not use the separate-worktree method |
| **K075 and K071 (still)** | 1, 2 | Context lists vs `depends_on`. K110 is not in K071's context. The K090 validation block is too small for the eight AI-VERIFY-002 answers. No validation status for "repository part confirmed, hosted part unverifiable". "Correct fields in the record" conflicts with owner authority. Inline edits conflict with the prohibited actions |
| **Project rules vs read-only** | 1, 2, 3, 5 | The project requires a state-file update after every unit of work, and runs a quality-gate skill, which conflicts with read-only phases and approval scope |
| **Harness tooling** | 1, 2, 3 | The generated `AGENTS.md` fails the project's formatter. The default `check_outputs.py` scope and secret-scan config are wrong. CHK-DIFF-IN-SCOPE cannot separate tasks. There is no `commit` evidence kind |
| **Out-of-task problems** | 5, 6 | No step for a problem found while implementing (the framework vulnerability became neither a task nor a finding) |

Per-session lists stay in the private pilot log, next to the repository.

## 5. Recommendations

1. **K082 and the lifecycle:** add BLOCKED outcomes for both roles, a rule for leaving BLOCKED, and a "found outside the task" step. Split the completion criteria by role.
2. **Approvals for security fixes:** K088 / K082 should tell the approver what a security fix must cover: the owner register entry, the finding records, the project's state file, and the build.
3. **Schema:** lists for `authors` and `reviewers`; review and verification outcome fields; a `dod` item status (met, not met, waived, not applicable) linked to a waiver; an `amends` link on approvals; a `commit` evidence kind.
4. **Checks:**
   - CHK-SECRETS-TREE scans tracked files in git mode.
   - `check_outputs.py` uses the project's secret-scanner config and defaults to harness output paths.
   - CHK-VERIFIER-INDEPENDENT compares identity lists.
   - The implementation checks also cover BLOCKED tasks with waivers.
5. **Adapters:** make the generated `AGENTS.md` block pass common formatters.
6. **Identity and time:** implement D-48 now. The CLI exposes `session_id`, and hand-written times failed three times.
7. **Headless runs:** a runner should capture each session's final report even when the session uses background agents.
8. **Profiles:** this stack has none (Supabase / PostgreSQL, Next.js, Deno, the hosting provider). Prioritise K060.
9. **Keep the five implementation-stage checks report-only** for now. They passed on real records once; make them blocking after one more run without the detours above.
10. **Q2 still needs a less mature repository.**

## 6. Exit criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Report answers Q1–Q4 with counts | Met; Q2 still open, as the plan expected for this repository |
| 2 | Recommendation for each check whose condition names a less mature repository or records read as kept | Met (§5, items 4 and 9) |
| 3 | At least one approved task through K082 end to end, checks on records as kept | **Met: 1 of 1, 12 pass, 0 fail** |
