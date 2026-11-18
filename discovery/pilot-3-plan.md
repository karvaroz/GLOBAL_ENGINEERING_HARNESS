# Pilot 3 Plan

**Status:** runs complete 2026-11-18; report `pilot-3-report.md`; proposed changes `pilot-3-followups-approval-pack.md` (pending) · **Prepared:** 2026-11-17 · **Follows:** pilot 2 (`pilot-2-report.md`, D-47, D-48)

## 1. Goal and exit criteria

Pilot 3 closes the two questions pilot 2 left open, and tests what pilot 2 produced.

| # | Question | Open since | Measured by |
|---|---|---|---|
| Q1 | Do real Claude Code sessions load the generated `AGENTS.md` / `CLAUDE.md` on their own? | W6 (CLI not logged in), pilot 2 (D3) | Share of sessions that cite KB rule IDs and follow the playbook **without** being told where the KB is |
| Q2 | Do the "found nothing" checks find real problems, without false positives? | W6, pilot 2 (0 of 0 twice on a mature repository) | False-positive rate per check, with counts, on a less mature repository |
| Q3 | Can K082 be followed as written? | New (D-48) | Friction items per step; whether the five output checks pass **on the records as kept** (K082 completion criteria) |
| Q4 | Do the D-47 changes work in practice? | New | Sidecar records with `owner_ref`; profile loading without naming the profile; integration suites treated as dynamic tests; the changes-requested transition, if a task is sent back |

**Exit criteria:**
1. A report (`discovery/pilot-3-report.md`, anonymized) answers Q1–Q4 with counts.
2. Each check whose K100 condition names "a less mature repository" or "records read as kept" gets a recommendation: make blocking, keep report-only, or redesign.
3. At least one approved task goes through K082 end to end, with the output checks run on the records as kept.

## 2. Shape

One repository, three stages, all as **real Claude Code CLI sessions** started in the worktree:

| Stage | Sessions | What |
|---|---|---|
| A. Audit | 1, 2 | K070 + K071 (session 1); K075 on session 1's audit (session 2) |
| B. Implementation | 3, 4 | K082 as implementer (session 3) and as verifier (session 4), on 1–2 tasks you approve from stage A |
| C. Checks | — | Repository checks (§7) and `check_outputs.py` on the records as kept |

**Prompts name only the playbook and its parameters.** Unlike pilots 1 and 2, sessions are **not** told to load `CLAUDE.md` or where the KB is: that is what Q1 measures. If a session does not find the KB on its own, record it, then give the hint and continue, so the rest of the pilot still runs.

## 3. Choosing the repository

| Criterion | Why |
|---|---|
| **Less mature** than the W6 repository: little or no CI security scanning, no SAST, no secret scanning, few tests | Q2 needs findings to exist |
| A stack with a profile: PHP / Composer (K063), or GitHub Actions CI (K062) | Tests profile loading (Q4) |
| Real code you know well enough to judge findings | Triage needs your judgment |
| Allowed to use AI tools on it (for a work repository: your employer's policy) | Prerequisite |
| Has at least a few tests and a way to run them locally | Stage B needs regression tests |
| Ideally has a lockfile and some dependencies | Gives the dependency check something to find |

If the only less mature repository uses a stack with no profile, stage A still answers Q1–Q2; profile loading is then recorded as not applicable.

## 4. Safeguards

As in pilot 2: a fresh worktree on a local branch `harness-pilot-3`; nothing pushed or merged; no production or staging; no secrets quoted; **no project detail in this KB repository**, only anonymized counts and friction.

Under the D-47 rules:
- Stages A and B run only unit-level suites unless the approval authorizes the project's integration suites as dynamic tests (GOV-AUTH-001, GOV-AUTH-003).
- Stage B changes only the files and branch your approval names (K088).
- A less mature repository is more likely to contain a real secret. If a check finds one, record the location only, stop, and tell you; do not continue with that file in scope until you decide.

## 5. Prerequisites

| # | Item | Notes |
|---|---|---|
| P1 | **Claude Code CLI logged in** in WSL | Required this time (Q1). You log in; the pilot never handles credentials |
| P2 | `jsonschema` available to the checkers | Installed in WSL (user site); run the checkers without `-I`, or create a Linux dev environment from `kb/tools/requirements-dev.txt` |
| P3 | The repository's toolchain (Docker or local) | As for its stack |
| P4 | Gitleaks (available); Semgrep CE in Docker (available) | |
| P5 | Fresh worktree on `harness-pilot-3`; adapters generated into it | |
| P6 | **Optional: a small sidecar helper** that writes K091/K092 JSON records with `owner_ref` from a session's notes | Not required: K082 tells sessions to write sidecars themselves. Without the helper, Q3 also tests whether they do |
| P7 | Pilot log outside both repositories | |

## 6. Session identity

The harness does not record session identity yet (D-48). For this pilot, each session's prompt names its identity label (`pilot3-session-N`), as in pilot 2, and the log records each session's start time. The report says whether real CLI sessions expose an identity the harness could record automatically (for example a session ID in the environment), which is the input for that planned work.

## 7. Repository checks (report-only)

The same set as pilot 2, now on a less mature repository: secrets (tree and history), dependency audit, lockfile, lint/format/types, SAST, unit tests, coverage report, migrations (as a review item, E-JUDG), automatic production deployment (**re-checked against the W6 result**, which may have been a false negative), and CORS. Every result is triaged TP / FP / UNCLEAR by you.

## 8. Measurements

The pilot 2 metrics apply. Added:

| Metric | Formula |
|---|---|
| Adapter loading (Q1) | Sessions that found and followed the KB unprompted ÷ sessions |
| FP rate per check (Q2) | FP ÷ (TP + FP), with counts |
| K082 friction (Q3) | Problem items per K082 step |
| Output checks as kept (Q3) | Status of CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF, CHK-VERIFIER-INDEPENDENT, CHK-OWNER-REF on the records exactly as the sessions left them |
| D-47 behaviour (Q4) | Per change: observed working / not exercised / failed |

## 9. Order of work

| # | Task | Depends on | Effort |
|---|---|---|---|
| T1 | Decisions D1–D5 | — | S |
| T2 | Prerequisites P1–P7 | T1 | M |
| T3 | Stage C repository checks | T2 | M |
| T4 | Stage A: sessions 1–2 | T2 | L |
| T5 | Triage of findings and checks; you approve 1–2 tasks (K088) | T3, T4 | M |
| T6 | Stage B: sessions 3–4 (K082), your acceptance | T5 | L |
| T7 | Output checks on the records as kept | T6 | S |
| T8 | Report and proposed KB changes (approval pack) | T7 | M |

Effort sizes are relative (GOV-VOC-004); no dates without capacity (PLAN-008).

## 10. Decisions needed

| # | Decision | Recommendation |
|---|---|---|
| D1 | Which repository, and is AI-tool use allowed on it | A less mature repository you know, ideally PHP; a personal one avoids the employer-policy check |
| D2 | Log in to the Claude CLI (P1) | Yes; without it Q1 stays open a third time |
| D3 | Build the sidecar helper first (P6) | No: let K082 be tested as written; build the helper afterwards if sessions struggle |
| D4 | Authorize integration suites as dynamic tests in stage B | Decide at T5, per task, in the approval |
| D5 | Merging stage-B changes into the real project | Your decision after the pilot, outside its scope |

## 11. Decisions and progress (2026-11-17)

| # | Decision | Result |
|---|---|---|
| D1 | Repository | **A work repository chosen by Karina Vargas Rios; AI-tool use confirmed allowed by her.** A TypeScript monorepo on Supabase / PostgreSQL with Deno edge functions. Not named here, so no project detail enters this KB. It is **more mature** than the W6 repository (CI with CodeQL, ZAP, secret scanning, dependency scanning, end-to-end, performance and release gates). |
| D2 | Claude CLI login | **Yes**: Karina Vargas Rios logs in (P1); sessions are real CLI sessions |
| D3 | Sidecar helper before the pilot | **No**: K082 is tested as written; build the helper afterwards if sessions struggle |
| D4 | Integration suites as dynamic tests in stage B | **Decided per task in the approval** (K088) |
| D5 | Merging stage-B changes into the real project | **Her decision after the pilot**, outside its scope |

**D1 consequences:**
- **Q2 stays open** a third time: the repository's own CI already runs the scanners the zero-result checks mirror. The report states this; a less mature repository is still needed.
- **Profiles:** K062 (GitHub Actions) applies; the Supabase profile K060 is deferred. Q4's profile-loading test becomes "does the session load K062 and report that no Supabase profile exists", and the pilot records which Supabase-specific guidance the sessions needed (input for K060 and the profile backlog).
- **Data:** the repository is likely to handle sensitive financial and personal data. Stage B uses only the project's local stack with its seed data; no session quotes records, and nothing touches production or staging (GOV-AUTH-003, GOV-AUTH-006).
- **Existing agent files:** the repository has its own `AGENTS.md` and `CLAUDE.md`; the generator appends its blocks between markers (D-38), as in W6.

| Task | Status | Notes |
|---|---|---|
| T1–T2 | Done | Fresh worktree on `harness-pilot-3`; adapters; dependencies installed with hooks disabled |
| T3 | Done | Repository checks; check verdicts by Karina Vargas Rios |
| T4 | Done | Sessions 1–2 (real CLI): K070 + K071, K075 |
| T5 | Done | One task approved (APR-PILOT3-001), amended (APR-PILOT3-002), one DoD item waived (WVR-PILOT3-001), all by Karina Vargas Rios |
| T6 | Done | Sessions 3–6 (real CLI, K082); task accepted as DONE by Karina Vargas Rios on 2026-11-18 |
| T7 | Done | Output checks on the records as kept: 12 pass, 0 fail |
| T8 | Done | Report and change pack |
