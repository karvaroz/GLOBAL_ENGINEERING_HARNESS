# W6 Pilot Plan

**Status:** complete, 2026-11-17 (report: `w6-pilot-report.md`) · **Wave:** W6 (consolidation-plan §7) · **Depends on:** W3 playbooks, W5 adapters (both done)

## 1. Goal and exit criteria

Run the harness end to end on one real repository for the first time, and measure whether its output can be trusted.

The roadmap's exit criteria for W6:

1. A pilot report is produced.
2. The false-positive rate of each repository check is recorded.

This plan adds three questions the pilot must answer:

| # | Question | Measured by |
|---|---|---|
| Q1 | Are the audit's findings real? | Share of K071 findings that K075 rates CONFIRMED or PARTIALLY_CONFIRMED |
| Q2 | Does the audit miss things? | Number of new findings K075 adds (AI-VERIFY-004) |
| Q3 | Can the playbooks be followed as written? | Friction log: steps that were ambiguous, contradictory, impossible or skipped |

## 2. Choosing the pilot repository

| Criterion | Why |
|---|---|
| Real code, actively used, at least a few thousand lines | Toy repositories hide most failure modes |
| Low risk: no production credentials in the working tree, not safety-critical | The pilot is read-only, but secrets could still surface in reports |
| You know it well | You must judge which findings are true |
| Has CI, tests and a lockfile | So most §6.1 checks have something to check |
| Using it with AI tools is allowed by its owner (for a work repository: your employer's policy) | Prerequisite for any work repository |

A personal repository is the safer first pilot. A work repository gives more realistic results but needs the policy check first.

## 3. Safeguards

- **Read-only.** Discovery and audit are read-only phases (GOV-AUTH-001). The only files written are the playbooks' declared outputs (D-21). AUDIT tasks need no approval (D-22).
- **Throwaway branch.** Run in a separate git worktree of the pilot repository on a local branch `harness-pilot`. Generated `AGENTS.md`, `CLAUDE.md` and all `docs/` outputs go there. Nothing is pushed or merged.
- **Confidential results stay with the pilot repository.** Reports, findings and code excerpts never enter this KB repository. Only anonymized numbers and playbook friction notes come back (section 8).
- **No dynamic testing.** No DAST, no request probing and no running against shared environments (GOV-AUTH-003). Static checks only.
- **Secrets.** Reports never quote secrets (GOV-PRIN-017). If a secret is found, record its location only and tell the repository owner.

## 4. Prerequisites

| # | Item | Notes |
|---|---|---|
| P1 | `sudo apt install python3.12-venv`, then `.venv-wsl` with `kb/tools/requirements-dev.txt` | Needed to validate pilot outputs against the KB schemas (CHK-SCHEMA-VALID) |
| P2 | Repository check tools for the pilot stack, from K111 | Minimum: Gitleaks (secrets), a dependency audit for the stack, the project's own lint and test commands. Semgrep CE optional. |
| P3 | Worktree: `git -C <repo> worktree add ../<repo>-harness-pilot -b harness-pilot` | Keeps the pilot away from your working copy |
| P4 | Adapters: `python3 -I kb/tools/gen_adapters.py --out <worktree> --kb-path <relative path to this repo>/kb` | Agents in the worktree load `AGENTS.md` through `CLAUDE.md` |
| P5 | A pilot log file outside both repositories | Timings, friction notes, triage decisions |

## 5. Runs

Each run is a separate, fresh agent session, so the verifier never shares the author's context (AI-VERIFY-001, CQ-REVIEW-007).

| Run | Session | Playbook | Input | Output (in the worktree) |
|---|---|---|---|---|
| R1 | A | K070 project discovery, `audit` extension | `repo_path` | `docs/engineering/discovery-report.md` |
| R2 | A | K071 engineering audit | `repo_path`, discovery report | `docs/reviews/engineering-audit.md`, findings, tasks |
| R3 | B (fresh) | K075 review validation | `review_path` = R2's audit report | `docs/reviews/code-review-validation-and-implementation-plan.md` |
| R4 | You | Triage | R2, R3 and the check results | Triage sheet (section 7) |

Using R2's report as R3's input tests the harness against itself: does an independent session confirm, correct and extend the first one's findings? If the pilot repository already has a human-written review or audit, run R3 a second time on that document; it is a better test of K075.

**Prompt for each session:** name the playbook and its parameters only, for example "Run K071 on this repository, all areas, no exclusions." Do not add hints about what to look for: the pilot measures the playbooks, not the prompt.

## 6. Repository checks (§6.1, report-only)

The check catalog (K100) is not written yet, so the pilot runs a minimal set by hand or by small script and records the raw results. Every check is **report-only**: none blocks anything (CICD-PIPE-005).

| Check | How in the pilot | Kind |
|---|---|---|
| CHK-SECRETS-TREE | Gitleaks on the working tree | E-DET |
| CHK-SECRETS-HISTORY | Gitleaks on Git history | E-DET |
| CHK-DEPS-VULN | Stack's dependency audit | E-DET |
| CHK-LOCKFILE | Lockfile present and matches the manifest | E-DET |
| CHK-LINT-FORMAT-TYPES | Project's own lint, format and type commands | E-DET |
| CHK-BUILD | Project's build command | E-DET |
| CHK-TESTS-CRITICAL | Project's test command | E-DET |
| CHK-COVERAGE-REPORT | Coverage if configured; reported, never a pass criterion | E-DET |
| CHK-NO-PROD-AUTODEPLOY | Read CI configuration | E-DET |
| CHK-CORS-POLICY | Search configuration and code for wildcard origin with credentials | E-DET |
| CHK-MIGRATION-REVERSIBLE | Each migration has a down step or is marked irreversible | E-STRUCT |
| CHK-SAST-NEW | Semgrep CE, if installed | E-TOOL |
| CHK-DEAD-CANDIDATES | Any unused-code tool for the stack; candidates only | E-TOOL |

Skip any check that does not apply and record it as NOT_APPLICABLE with the reason (GOV-EVID-008). Also skipped: CHK-SEC-HEADERS and CHK-A11Y-AUTO (need a running environment), CHK-LICENSE (no licence policy yet), and the Supabase checks (K060 deferred).

On the pilot outputs, also run the harness-output checks that need no new tooling: CHK-SCHEMA-VALID (with P1), CHK-EVIDENCE-REQUIRED and CHK-FINDING-DISPOSITION (by reading the outputs).

## 7. Triage and measurements

For every check result and every finding, record one verdict:

| Verdict | Meaning |
|---|---|
| TP | True positive: real issue |
| FP | False positive: not an issue |
| UNCLEAR | Cannot tell without more work; say what would decide it |

| Metric | Formula |
|---|---|
| False-positive rate per check (exit criterion) | FP ÷ (TP + FP), with the counts shown (GOV-EVID-011) |
| K071 precision | (CONFIRMED + PARTIALLY_CONFIRMED) ÷ K071 findings, from K075's validation statuses |
| K071 misses | New findings in K075 that you mark TP |
| Your agreement with K075 | Share of K075 statuses you agree with |
| Evidence quality | Share of findings whose evidence reference resolves to a real file and line |
| Schema validity | Share of output records that validate against K090, K091 and K095 |
| Playbook friction | Count and list of problem steps, each with playbook ID and step number |
| Effort | Elapsed time and, if available, token use per run |

## 8. Pilot report

Written in this repository as `discovery/w6-pilot-report.md`, anonymized:

1. Pilot repository profile: stack, size and age class, no name or code.
2. What ran, what was skipped and why.
3. The section 7 measurements, with counts.
4. False-positive rate per check, with the five most common false-positive patterns.
5. Playbook friction log, each item proposed as a KB change.
6. Rules that were unclear or contradictory in practice.
7. Recommendations: which checks can become blocking (W7), and what to fix before a second pilot.

KB changes proposed by the pilot go through an approval pack like the earlier waves.

## 9. Order of work

| # | Task | Depends on | Effort |
|---|---|---|---|
| T1 | Choose the pilot repository and confirm it is allowed | — | S |
| T2 | Prerequisites P1–P5 | T1 | S |
| T3 | Repository checks (section 6), raw results saved | T2 | M |
| T4 | R1 discovery | T2 | M |
| T5 | R2 audit | T4 | L |
| T6 | R3 review validation (fresh session) | T5 | L |
| T7 | Triage (R4) of check results and findings | T3, T6 | M |
| T8 | Pilot report | T7 | M |

T3 can run alongside T4–T6. Effort sizes are relative (GOV-VOC-004); no dates are given without capacity information (PLAN-008).

## 10. Decisions needed

| # | Decision | Recommendation |
|---|---|---|
| D1 | Which repository | A personal repository you know well for the first pilot |
| D2 | If a work repository: confirmed allowed under your employer's AI-tool policy | Required before T2 |
| D3 | Review document for R3 | R2's audit report; plus an existing human review if one exists |
| D4 | Which agent runs the sessions | Claude Code, since `CLAUDE.md` is the only generated adapter |
| D5 | Which checks you will install tools for | Gitleaks and the stack's dependency audit as the minimum |

## 11. Known limitations

- The check catalog (K100) and the §6.2 checks are not built, so some checks are run by hand. The pilot shows which ones to automate first.
- One repository is a small sample; the false-positive rates are indicative, not final.
- K080's greenfield statement is stale (see consolidation-plan W5 part 1). It does not affect this pilot, which uses brownfield-audit mode.

## 12. Decisions and progress (2026-11-17)

| # | Decision | Result |
|---|---|---|
| D1 | Pilot repository | A PHP application with CI, chosen by the user. Not named here, so no project detail enters this KB. |
| D2 | Allowed to use AI tools on it | Confirmed by the user |
| D3 | Review document for R3 | R2's audit report (default) |
| D4 | Agent for the sessions | Claude Code (default) |
| D5 | Check tools | Gitleaks available. PHP and Composer are not installed in WSL, so lint, static analysis, tests and the dependency audit need a decision (install PHP, or run them in Docker). |

| Task | Status | Notes |
|---|---|---|
| T1 | Done | |
| T2 | Partly done | Worktree on local branch `harness-pilot`; adapters generated and drift-checked; notes folder outside both repositories. P1 (venv) and the PHP toolchain are open. |
| T3 | Done | 10 checks ran (plus `composer validate`), 3 skipped (build, coverage, dead-code candidates). Secrets (tree, history), dependency audit and SAST: 0 findings each, so no false-positive rate (0 of 0). Lint, static analysis, code style, unit tests, lockfile, production-deploy gate and CORS: pass. Migration reversibility: 18 of 22 files flagged; triage 1 TP, 17 FP. PHP checks ran in the project's own Docker tools image, matching CI. |

**First observation:** the pilot repository already had a hand-written `AGENTS.md` (75 lines) and a one-line `CLAUDE.md`. The generator kept both and appended its blocks, as D-38 specifies. Whether the hand-written rules conflict with the KB rules is for R1–R3 and the friction log to show.

| Task | Status | Notes |
|---|---|---|
| T4–T6 | Done (deviation) | The Claude CLI in WSL was not logged in, so R1–R3 ran as fresh general-purpose sub-agents with no shared conversation context. Each was told to load the project's CLAUDE.md and AGENTS.md, which a real session would do automatically. R1+R2: ~21 min, 83 tool calls. R3: ~18 min, 62 tool calls. Both stayed in scope. |
| Preliminary results | | Audit: 19 findings (0 Critical/High/Medium). Validation: 12 confirmed, 5 partly confirmed, 2 unverifiable, 0 false positives (precision 17 of 19); 2 severities lowered; 8 new findings (2 Low, 6 Informational). 10 playbook friction items logged. |
| T7 | Done | User accepted the suggested triage: migrations 1 TP / 17 FP; new findings 5 TP / 0 FP / 3 UNCLEAR |
| T8 | Done | `w6-pilot-report.md`. **W6 exit criteria met.** |
