# Pilot 4 Plan

**Status:** done 2026-11-18 (report: `pilot-4-report.md`; follow-ups: `pilot-4-followups-approval-pack.md`) · **Prepared:** 2026-11-18 · **Follows:** pilot 3 (`pilot-3-report.md`, D-49, D-50, D-51)

This plan is anonymized. Candidate repositories are called A, B and C; their names, paths and the survey behind the ranking are kept in the private pilot notes, outside this repository.

## 1. Goal and exit criteria

Pilot 4 closes the question three pilots left open, and grades the checks whose K100 condition waits on it.

| # | Question | Open since | Measured by |
|---|---|---|---|
| Q2 | Do the "found nothing" checks find real problems, without false positives? | W6; pilot 2 and pilot 3 (0 of 0 on mature repositories) | FP ÷ (TP + FP) per check, with counts, on a **less mature** repository |
| Q5 | Do the five implementation-stage checks hold on a K082 run **without detours**? | Pilot 3 (D-49: "one more K082 run without detours") | Status of each check on the records as kept, for a task that goes IN_PROGRESS → IN_REVIEW → VERIFIED → DONE with no amended approval, no waiver and no BLOCKED state |
| Q6 | Does `run_session.py` record identity well enough for CHK-VERIFIER-INDEPENDENT? | D-48, D-49 A6 | Every session record carries `session_id` and clock times from the runner; CHK-VERIFIER-INDEPENDENT compares runner-recorded identities |
| Q7 | Does the Supabase profile K060 hold on a real repository? (**only if the chosen repository uses Supabase**) | D-50 | Sessions load K060 unprompted; the four Supabase checks graded TP / FP / UNCLEAR |

**Exit criteria:**
1. A report (`discovery/pilot-4-report.md`, anonymized) answers Q2, Q5, Q6 (and Q7 if it applies) with counts.
2. Each check listed in §6 gets a recommendation with counts: make blocking, keep report-only, redesign, or "still not gradable" with the reason (for example 0 of 0 again, or N/A on this repository).
3. At least one approved task goes through K082 end to end, every session started with `run_session.py`, and the output checks run on the records as kept. If that run has a detour, the report says so and Q5 stays open.

## 2. Shape

One repository (O1), three stages, real Claude Code CLI sessions started with `kb/tools/run_session.py` (identities `pilot4-session-N`; records, raw output and final reports written to the pilot notes folder, outside both repositories).

| Stage | Sessions | What |
|---|---|---|
| A. Audit | 1, 2 | K070 + K071 (session 1); K075 on session 1's audit (session 2). Adapter loading is no longer measured (Q1 closed in D-49) but is still recorded |
| B. Implementation | 3, 4 | K082 as implementer (session 3) and verifier (session 4), on **one** task you approve from stage A, chosen and scoped so that it can finish without a detour (§5) |
| C. Checks | — | Project checks (§6) on the repository before stage A; output checks on the records as kept after stage B |

Stage C's project checks run **before** stage A, so the audit cannot influence them and their triage is independent.

## 3. Candidates (summary)

Full survey in the private notes. All three are work repositories, so each needs O2.

| Candidate | Maturity | For Q2 | Supabase (K060) | Profiles that apply | Limits |
|---|---|---|---|---|---|
| **A** | Least mature: no CI, no linter or scanner configuration, no remote, a handful of commits, no docs or registers; offline unit tests and a lockfile exist | Every zero-result check runs on a repository nobody has scanned; personal data in fixtures and logs exercises CHK-LOG-SENSITIVE | Client references only: CHK-SERVICE-KEY-CLIENT applies; the migration checks are N/A | None (Node, no GitHub Actions) | Small, so counts will be low; CHK-CI-LOCAL-PARITY N/A; an untracked local environment file exists and stays out of scope |
| **B** | Middle: one CI workflow with secret scanning and tests; no dependency audit, no SAST, no Python lint, no lockfile for one runtime | SAST, dependency audit and lockfile checks are new to it; tracked session transcripts exercise secrets and log checks | **Yes** (migrations in a subproject, not at the root) | K062, K060 | Secrets may stay 0 of 0 (its CI already scans); mixed Python / Deno / SQL makes triage heavier |
| **C** | Most mature of the three: CI with secret scanning, dependency audit, lint, typecheck, tests and build; no SAST | Little new for Q2 beyond SAST | **Yes** (migrations at the root) | K062, K060 | Likely 0 of 0 again for secrets and dependencies |

## 4. Safeguards

As in pilot 3: a fresh worktree on a local branch `harness-pilot-4`; nothing pushed or merged; no production or staging; no secrets quoted; **no project detail in this KB repository**, only anonymized counts and friction. Under the D-47 and D-49 rules:

- Stages A and B run only offline unit-level suites unless the approval authorizes more as a dynamic test (GOV-AUTH-001, GOV-AUTH-003). For candidate A this means **no live run against the external data source** it reads (O5).
- Stage B changes only the files and branch your approval names (K088); project quality gates run only if the approval names them (D-49 A8).
- A less mature repository is more likely to contain a real secret. If a check finds one: record the location only, stop, and tell you; the file stays out of scope until you decide (rotation is yours, outside the pilot).
- **Untracked local secret files** (for example a local environment file ignored by git) are never opened, scanned or copied into the worktree. CHK-SECRETS-TREE runs in git mode over tracked files (D-49), so they are out of its scope by design; the report records that limit.
- Check output that may contain findings (`--json` files) goes to the pilot notes folder, never into either repository.

## 5. A K082 run "without detours"

Pilot 3's task reached DONE only through an amended approval, a waiver and two BLOCKED states. For Q5 the run must avoid those **because of good scoping, not by hiding them**:

- You choose a small task from stage A (a finding fix with a clear regression test).
- The approval uses the K082 approver checklist for SECURITY_FIX / BUGFIX (D-49 A2): it names the owner register entry, the finding records, any running-state file, the build, and which suites may run.
- If a detour happens anyway, it is recorded and the checks are still run and reported; the five checks then stay report-only and Q5 stays open (O7).

## 6. Checks in this pilot and their mode

Every K100 check whose condition waits on a less mature repository, on "one more K082 run without detours", on runner-recorded identities, or on real true positives. **All run report-only in this pilot**; checks already blocking keep their mode (`check_outputs.py --strict`). Every result is triaged TP / FP / UNCLEAR by you.

### 6.1 Project checks (stage C, before stage A)

| Check | K100 condition being tested | How it runs | On A | On B | On C |
|---|---|---|---|---|---|
| CHK-SECRETS-TREE | Re-pilot on a less mature repository (git mode, D-49) | Gitleaks, git mode, tracked files | Yes | Yes | Yes |
| CHK-SECRETS-HISTORY | Same | Gitleaks over history | Yes | Yes | Yes |
| CHK-DEPS-VULN | Same | The ecosystem's audit tool against the lockfile (needs advisory data: O6) | Yes | Yes | Yes |
| CHK-LOCKFILE | Same | Manifest vs lockfile presence and sync, read only | Yes | Yes (one runtime has none) | Yes |
| CHK-SAST-NEW | 0 of 0 in two pilots: a less mature repository | Semgrep CE in Docker, whole tree (first run, no baseline) | Yes | Yes | Yes |
| CHK-NEW-DEP-JUSTIFIED | Not graded: no new dependency in three task diffs | `check_project.py --diff-base` on the stage-B diff | Only if the task adds a dependency | Same | Same |
| CHK-SUPPRESSION-WAIVER | Inventories untriaged | `check_project.py` inventory; you triage a sample (O8) | Yes | Yes | Yes |
| CHK-CI-LOCAL-PARITY | Two results untriaged | `check_project.py` | N/A (no GitHub Actions) | Yes | Yes |
| CHK-LOG-SENSITIVE | One run, 2 TP | `check_project.py --logs` on stage-B test runs | Yes | Yes | Yes |
| CHK-NO-PROD-AUTODEPLOY | 1 TP; W6 result a probable false negative | Read CI and deploy configuration | Yes (deploy kit) | Yes | Yes |
| CHK-CORS-POLICY | Next pilot | Read configuration | Yes if it serves HTTP | Yes | Yes |
| CHK-SERVICE-KEY-CLIENT | A real exposure or a less mature repository (Q2) | `check_supabase.py`, tracked files | Yes (client references) | Yes | Yes |
| CHK-RLS-ENABLED | A repository with exposed tables | `check_supabase.py` (B: `--root` at the subproject, O9) | N/A | Yes | Yes |
| CHK-SUPA-ADVISORS | Not yet run on real output | Needs advisor output from the local stack: a dynamic test (O5) | N/A | Only if O5 approves | Only if O5 approves |

Also run, for context but not graded towards blocking: CHK-SECDEF-INVENTORY (report-only permanently), CHK-MIGRATION-REVERSIBLE (review item), CHK-COVERAGE-REPORT, CHK-DEAD-CANDIDATES. Also run report-only: CHK-LICENSE (licence policy D-54; O8). Not run: CHK-SEC-HEADERS (needs an authorized environment), CHK-A11Y-AUTO (not applicable to a worker without UI; otherwise report-only permanently). CHK-LINT-FORMAT-TYPES, CHK-BUILD and CHK-TESTS-CRITICAL "follow the project's own CI mode"; candidate A has no CI and no linter, so their mode there is an open question (O8).

### 6.2 Output checks (after stage B, records as kept)

| Check | K100 condition being tested | Mode in this pilot |
|---|---|---|
| CHK-TEST-CLAIM-BACKED | One more K082 run without detours | Report-only; `check_outputs.py` default and `--strict-all` both recorded |
| CHK-RTM-COMPLETE | Same | Same |
| CHK-APPROVAL-REF | Same | Same |
| CHK-OWNER-REF | Same | Same |
| CHK-VERIFIER-INDEPENDENT | A run whose identities `run_session.py` recorded | Same |
| CHK-SCHEMA-VALID (incl. K087 dependency records) | Already blocking | `--strict` |

## 7. Prerequisites

| # | Item | Notes |
|---|---|---|
| P1 | Claude Code CLI logged in in WSL | You log in; the pilot never handles credentials |
| P2 | `jsonschema` available to the checkers | As in pilot 3 |
| P3 | The repository's toolchain, installed in the worktree only, with install hooks disabled | Per stack; nothing installed on the original checkout |
| P4 | Gitleaks; Semgrep CE in Docker; the ecosystem's audit tool | Advisory data needs network or a local mirror (O6) |
| P5 | Fresh worktree on `harness-pilot-4`; adapters generated into it | |
| P6 | `run_session.py --dry-run` on the worktree before session 1 | Confirms the notes folder, identities and permissions |
| P7 | Pilot notes folder outside both repositories | Already holds the candidate survey |

## 8. Measurements

The pilot 3 metrics apply. Added or changed:

| Metric | Formula |
|---|---|
| FP rate per check (Q2) | FP ÷ (TP + FP), with counts; UNCLEAR counted separately |
| Detours (Q5) | Amended approvals, waivers, BLOCKED and changes-requested transitions in the stage-B task (target 0) |
| Output checks as kept (Q5) | Status of the five checks on the records exactly as the sessions left them |
| Identity coverage (Q6) | Session records with runner-recorded `session_id` and clock times ÷ sessions |
| Hand-written times (Q6) | Times in records that disagree with the runner's clock (pilot 3: 3) |
| K060 behaviour (Q7, if applies) | Sessions that loaded K060 unprompted ÷ sessions; Supabase check results triaged |

## 9. Order of work

| # | Task | Depends on | Effort |
|---|---|---|---|
| T1 | Decisions O1–O10 | — | S |
| T2 | Prerequisites P1–P7 | T1 | M |
| T3 | Stage C project checks and your triage | T2 | M |
| T4 | Stage A: sessions 1–2 | T3 | L |
| T5 | You approve one task (K088), scoped for no detours (§5) | T4 | S |
| T6 | Stage B: sessions 3–4 (K082), your acceptance | T5 | M |
| T7 | Output checks and CHK-LOG-SENSITIVE / CHK-NEW-DEP-JUSTIFIED on the stage-B records | T6 | S |
| T8 | Report and proposed KB changes (approval pack), including any K100 mode changes | T7 | M |

Effort sizes are relative (GOV-VOC-004); no dates without capacity (PLAN-008).

## 10. Decisions (2026-11-18)

| # | Question | Options | Recommendation | Decision |
|---|---|---|---|---|
| O1 | Which repository? | A; B; C; A plus B for stage C only | **A** for Q2 and the K082 run (least mature, offline tests). If Q7 is wanted in this pilot, add **B for stage C only** rather than a second full run | **A only** |
| O2 | AI-tool policy: does your employer's policy allow AI-tool use on the chosen repository (and on B if O1 adds it)? | Confirmed; not confirmed | **Confirm in writing in the private notes before T2.** All three candidates are work repositories; existing agent files in two of them are not a confirmation. If not confirmed, the pilot does not start on that repository | **Confirmed** by Karina Vargas Rios on 2026-11-18 for candidate A (recorded in the private notes) |
| O3 | Run K060 (Q7)? | Yes if the repository uses Supabase; no | **Only if O1 includes B or C.** On A alone, run CHK-SERVICE-KEY-CLIENT and record the migration checks as N/A | K060 not run as a profile (A is not a Supabase repository); CHK-SERVICE-KEY-CLIENT runs, migration checks N/A |
| O4 | Number of stage-B tasks | One; two | **One**, scoped for no detours (§5) | **One** task |
| O5 | Approve a dynamic test? (local Supabase stack for CHK-SUPA-ADVISORS; integration suites; any live run against an external service) | None; local stack only; per task in the approval | **None in stages A and C.** Decide per task in the approval at T5; never a live run against a third-party data source; local stack only if O3 applies and you want CHK-SUPA-ADVISORS graded | **None** in stages A and C; per task in the approval |
| O6 | Network for advisory data (dependency audit, Semgrep rules) | Allow for these tools only; offline | **Allow for the audit tool and the Semgrep rule download only**, from the worktree, with nothing from the repository sent anywhere | **Allow** for the audit tool and Semgrep rules only |
| O7 | What counts as a "detour" for the D-49 condition? | Any amended approval, waiver or BLOCKED; also any changes-requested loop | **Amended approval, waiver or BLOCKED.** A changes-requested loop is the normal review path; record it, but it does not reset Q5. Confirm, since D-49 does not define the term | **Amended approval, waiver or BLOCKED** |
| O8 | Modes and triage scope where K100 is silent: CHK-LINT-FORMAT-TYPES / CHK-BUILD / CHK-TESTS-CRITICAL on a repository with no CI; CHK-SUPPRESSION-WAIVER sample size; CHK-LICENSE | — | **Report-only** for the three CI-mode checks when there is no CI; triage **all** suppressions if fewer than 50, else a random 50; run **CHK-LICENSE** report-only (updated: the licence policy exists since D-54) | **Accepted**, with CHK-LICENSE **run report-only** (the licence policy exists since D-54) |
| O9 | Candidate B keeps its Supabase project in a subproject; `check_supabase.py` expects `supabase/` at `--root` | Point `--root` at the subproject; add a `--supabase-dir` option first | **Point `--root` at the subproject** for this pilot; record it as friction for a later change | Not needed (B not used) |
| O10 | Merging stage-B changes into the real project | — | **Your decision after the pilot**, outside its scope | **Your decision after the pilot** |

## 11. Not yet known

- Whether candidate A has any real secret, advisory or SAST finding; a pilot with 0 of 0 again would leave Q2 open, and the report must then say whether the checks are blind or the repository is clean (planted-problem self-tests already pass).
- Whether candidate A's unit tests pass offline as they are (nothing was run during the survey).
- Whether a K082 task on a small repository without registers needs register bootstrapping first, which may itself count as scope the approval must name.
