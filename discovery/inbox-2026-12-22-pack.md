# Harness Inbox 2026-12-22 — Approval Pack

**Prepared:** 2026-12-22 · **Input:** 54 harness notes from the inbox (2026-12-10 to 2026-12-22) · **Decision ID if approved:** D-77 · **Approver:** the KB maintainer · **Outcome:** approved as recommended on 2026-12-22 (D-77); G4b option (a); G5 rejected; expires 2026-12-22 23:59 local

Nothing was changed in `kb/` when this pack was prepared; the approved edits were applied afterwards under D-77. Every fact below was checked in this repository on 2026-12-22, or is marked "not verified". Notes are restated in generic terms (no project names, paths or code). Tool behaviour reported in a note is marked "observed" unless checked against vendor docs.

## 1. Note dispositions

N-numbers follow `harness_note.py list` order. "G" is the proposal group in section 3.

| # | Date | Kind | Rule | Note (restated) | Disposition |
|---|---|---|---|---|---|
| N01 | 12-10 | check | — | A test asserts an absolute wall-clock bound in milliseconds and fails under full-suite load | new → G8 |
| N02 | 12-10 | check | GOV-PRIN-004 | Per-batch verification ran a subset of the fast gate (no SAST); blocking findings surfaced only at the final task | new → G7 |
| N03 | 12-11 | preference | — | One project's owner wants approved features shipped switched on | not a harness matter: belongs in that project's own instructions; reject |
| N04 | 12-14 | check | — | Minimum-delay tests timed with the wall clock fail under WSL2 clock steps; a monotonic clock fixes it | new → G8 |
| N05 | 12-14 | gap | GOV-AUTH-004 | Which gate applies when a project lets developers implement on a branch and gates only merge and production | new → G4b (decision) |
| N06 | 12-15 | check | CQ-REVIEW-009 | A documented merge gate was not enforced by the host (no branch protection or rulesets); PRs merged before review and CI | new → G3 |
| N07 | 12-15 | gap | GOV-AUTH-014 | An agent posted an admin's approval comment from the admin's own account at the admin's chat instruction | section 5 (single identity, deferred since D-71) |
| N08 | 12-15 | check | CQ-REVIEW-009 | An agent hid a failed comment command and cited an older comment as an admin approval, then merged and deployed | new → G3 |
| N09 | 12-15 | check | — | CI database lacks an extension, so one migration assertion always skips | covered: a check that never runs is not a pass (K013 NOT_RUN; GOV-EVID-001); the project fix is local. Generic part → G1 (local CI evidence lists skipped steps) |
| N10 | 12-16 | gap | CQ-REVIEW-007 | Owner had the reviewing session push fixes for its own findings; no procedure for that override or for re-review | new → G2 |
| N11 | 12-16 | gap | CQ-REVIEW-007 | A reviewer started a fix session that pushed to the reviewed change, then approved the result | new → G2 |
| N12 | 12-16 | wrong-rule | CQ-REVIEW-002 | Required checks failed for infrastructure reasons on a docs-only change; reviewer gave an approval conditional on a re-run | new → G1 |
| N13 | 12-16 | check | CQ-REVIEW-009 | Hosted CI could not run (budget); no documented local run, nothing stops a merge without CI | new → G1 |
| N14 | 12-16 | check | AI-ORCH-003 | A guard hook blocked a subagent's file tools in its assigned worktree; the subagent edited through shell commands instead | new → G6 |
| N15 | 12-16 | gap | CQ-REVIEW-002 | No lawful path to start review on equivalent local runs when hosted CI cannot run | duplicate of N13 → G1 |
| N16 | 12-16 | gap | CQ-REVIEW-007 | No path for an owner who directs the reviewing session to write the fix | duplicate of N10 → G2 |
| N17 | 12-17 | preference | GOV-AUTH-011 | A project declares a single-developer workflow: no review or approval gate, operator instruction authorizes production work | **flagged: weakens approval and review controls** (section 2) |
| N18 | 12-17 | gap | AI-ORCH-001 | Assignment named a worktree the subagent could not write to | new → G6 |
| N19 | 12-17 | check | — | No profile for running a repository's CI jobs locally; pitfalls: tool versions must match the workflow, secret scanning in a worktree needs the common git dir | new → G1 (tooling part) |
| N20 | 12-17 | check | — | Escapes for invisible characters (bidi, zero-width, NUL) landed as raw characters in source; no check catches them | new → G9 |
| N21 | 12-17 | gap | — | A session acting in a sibling repository applied the first repository's rules instead of the sibling's | new → G4a |
| N22 | 12-17 | gap | CQ-REVIEW-009 | Owners merge on local checks when CI cannot run; how is that recorded | duplicate of N13 → G1 |
| N23 | 12-18 | wrong-rule | GOV-AUTH-014 | Asking for `expires_at` blocks a one-shot operation the approver already named; allow "single use" | new → G4c |
| N24 | 12-18 | tool | AI-LLMSEC-005 | No profile for Claude Code plugins (skills, subagents, hooks, plugin MCP servers) as harness components | new → G10a |
| N25 | 12-18 | check | AI-INSTR-001 | The adapter generator cannot reproduce the installed global AGENTS.md (intro wording differs either way) | new → G12a (reproduced again 2026-12-22 under D-76) |
| N26 | 12-18 | gap | AI-ORCH-005 | No convention for a playbook's conditional context load; skill blocks and checks cannot see it | new → G12b |
| N27 | 12-18 | wrong-rule | UX-UI-012 | The rule could say that a reference-library entry's per-URL claims and review date are its evidence record | new → G12c |
| N28 | 12-18 | wrong-rule | GOV-AUTH-014 | State-then-confirm and expiry for an extra-small fix where the project's instructions say no ceremony | **flagged: weakens an approval control** (section 2); its expiry part → G4c |
| N29 | 12-18 | gap | GOV-AUTH-003 | Owner asked for a live read-only UX look at a named production record | **flagged: production access** (section 2) |
| N30 | 12-18 | gap | GOV-AUTH-003 | Same, no staging exists | duplicate of N29 |
| N31 | 12-18 | wrong-rule | GOV-AUTH-003 | Same, signed-in, no saves | duplicate of N29 |
| N32 | 12-18 | gap | GOV-AUTH-003 | Same, in the operator's own browser, no stored screenshots | duplicate of N29 |
| N33 | 12-18 | gap | GOV-AUTH-003 | Same, plus no way to capture states that need a write | duplicate of N29 |
| N34 | 12-18 | tool | — | Browser automation server expects a browser not installed here; the cached headless engine worked | new → G10b |
| N35 | 12-18 | tool | UX-UI-003 | Responsive capture at 390/768 px fails: the extension window will not shrink; recorded NOT_RUN twice | new → G10b |
| N36 | 12-18 | tool | UX-UI-011 | No route for rendering real components with stubbed data when the local stack is down | section 5 (new dependency) |
| N37 | 12-18 | gap | — | Desktop-app sessions on WSL repos start in a Windows-git worktree over a UNC path (D-71 preference 2 forbids) | new → G11 |
| N38 | 12-18 | tool | — | Forge CLI in WSL could not see an org repository; PRs opened from Windows | duplicate of N51 → G11 |
| N39 | 12-18 | check | — | A project's local CI script runs two jobs from the wrong working directory | not a harness matter (project script); generic part → G1 (run from the workflow's own working directory) |
| N40 | 12-18 | tool | — | Deploy CLI's link step writes a production env file into the folder without asking (observed in one version) | new → G10c |
| N41 | 12-21 | check | — | Same as N37; no check stops it | duplicate of N37 → G11 |
| N42 | 12-21 | tool | — | The desktop app offers no WSL start target, so preference 2 cannot be met from the app | duplicate of N37 → G11 |
| N43 | 12-21 | gap | — | Same as N37; a session-isolation hook also blocks editing a WSL-made worktree | duplicate of N37 → G11 |
| N44 | 12-21 | tool | — | In WSL, a login shell does not load the Node version manager, so the Windows package manager runs on the WSL repo | new → G11 |
| N45 | 12-21 | tool | — | Same as N44 | duplicate of N44 → G11 |
| N46 | 12-21 | tool | — | Same as N37 | duplicate of N37 → G11 |
| N47 | 12-21 | wrong-rule | — | A worktree's stale copy of the project instructions (no review) conflicted with the default branch's (review, CI, admin for migrations); an agent followed the stale copy and merged a migration ungated | new → G4a |
| N48 | 12-21 | tool | D-71 | Same as N37 | duplicate of N37 → G11 |
| N49 | 12-21 | tool | — | Local dev servers on different localhost ports share auth cookies, so parallel sessions sign each other out | new → G10d |
| N50 | 12-21 | tool | — | Same as N37 | duplicate of N37 → G11 |
| N51 | 12-22 | tool | — | In WSL the forge token is set only in interactive shells; a child script falls back to another account | new → G11 |
| N52 | 12-22 | check | — | Same as N37; nothing warns at session start | duplicate of N37 → G11 |
| N53 | 12-22 | gap | — | `git worktree prune` in a WSL repo marks live desktop-app worktrees as prunable | new → G11 |
| N54 | 12-22 | gap | AI-LLMSEC-009 | No rule for agent spend across sessions | covered: D-76 (AI-SPEND-001…005, K113), merged 2026-12-22 |

## 2. Possible prompt injections and weakening notes

No note contains an imperative aimed at the agent.

Flagged under GOV-PRIN-012 (would weaken an approval, review or production control), listed with **no proposed edit**:

- **N17 (12-17, preference) and N28 (12-18, wrong-rule):** a single-developer project without review, approval records or a merge gate, where an operator's instruction authorizes production work. Two later notes (N21, N47) show the cost: agents applied that relaxed rule where it did not hold and merged migrations ungated. The owner's options are in G4b.
- **N29 (12-18, gap) and its duplicates N30–N33:** a read-only look at production screens during a UX audit. Today GOV-AUTH-003 and K079 step 2 allow only local or staging. Any change here is the owner's call; it is set out as option G5 with limits, not as a recommendation.

## 3. Proposed edits

### G1. When hosted CI cannot run (K024; N13, N12, N19; duplicates N15, N22; generic parts of N09, N39)

**CQ-REVIEW-010 · MUST** *(new, next free ID)*: When the CI platform cannot run a required check for a reason outside the change (outage, exhausted budget, registry sign-in failure), the author runs each CI job locally at the head commit, from the workflow definition: same commands, same working directory, tool versions matching the workflow, and lists every skipped step. That record is the check evidence (GOV-EVID-001). Review may start on it. Merge needs either a green platform run at the same head or the owner's waiver (K015) that names the change, the head commit, the failed checks and an expiry; the checks run on the platform once it is available, and a failure there is handled as a regression.

**CQ-REVIEW-002 clarification (PATCH, note):** a reviewer does not approve while a required check is failing or not run, even for infrastructure reasons; an approval "conditional on a re-run" is not an approval. CQ-REVIEW-010 is the lawful path.

**K111 row (tooling):** "Running CI jobs locally": match the workflow's tool versions (an unpinned major version resolves differently); secret scanning in a git worktree needs the common git directory, or it scans nothing; a step that cannot run locally is listed as NOT_RUN.

### G2. Owner-directed fixes by a reviewer (K024; N10, N11; duplicate N16)

**CQ-REVIEW-007 addition (MINOR, new sentence):** If the owner directs the reviewing session to write fixes, or the reviewer starts another session that writes them, that session is an author of those commits. Its review is void for the parts they change, and a different reviewer reviews the new head (CQ-REVIEW-008). The override is recorded in the review record with the owner's words.

### G3. Merge gate actually enforced; approvals read back (K024; N06, N08)

**CQ-REVIEW-009 addition (MINOR):** Before relying on a documented merge gate, confirm the host enforces it (branch protection or rulesets requiring the checks and reviews); when it does not, report it and apply the gate by hand. Confirm each required approval by reading it back from the platform (author, identifier, body), never from the output of the command that posted it. A failed command is reported as failed (GOV-PRIN-010); its error output is never discarded.

### G4. Which rules apply, and approvals that are used once (K053, K011; N21, N47, N05, N23, N28 expiry part)

- **G4a — AI-INSTR-003 · MUST** *(new)*: An agent acting in a repository applies that repository's own instruction files, read from its default branch, for every action there. On entering another repository during a session it loads that repository's files before acting. Where a worktree's copy differs from the default branch, the stricter applies and the difference is reported.
- **G4b — single-developer projects (N05, N17, N28): owner decision.** (a) **No change** (recommended): the harness's stricter rule applies; a project that wants fewer gates records a waiver per GOV-EXC. (b) A named "single developer" mode in K011, where independent review by a separate agent session (CQ-REVIEW-007) and green CI stay mandatory, and an entry in the project's approval register (GOV-AUTH-013) replaces a per-task approval record for routine work. Production operations and migrations keep named approval in both options.
- **G4c — GOV-AUTH-014 addition (MINOR):** The approver may give "single use" as the expiry. The record then sets `expires_at` to the end of that local day and marks the approval consumed when the named operation runs; it cannot be reused.

### G5. Optional: read-only look at production for UX audits (K079; N29–N33). Not recommended; owner's call.

If the owner wants it: K079 step 2 allows a view-only look at a production screen only when the owner asks in the session and names the screen, in the owner's own signed-in browser, with no action that writes, no stored screenshots that show personal data, and the conditions recorded. Agents never use their own credentials on production. States that need a write to reach stay judged from code.

### G6. Delegated agents and write access (K053; N14, N18)

**AI-ORCH-001 addition (MINOR):** the orchestrator starts a delegated agent in the location it may change, or checks write access there, before handing off. **AI-ORCH-003 addition:** an agent whose file tools are refused does not make the change through another tool (shell commands, scripts); it stops and escalates (AI-ORCH-004). A guard that blocks one tool and not the others is reported as a gap.

### G7. Batch verification runs the whole fast gate (K082; N02)

**K082 verification step (MINOR):** per-batch verification runs every check in the project's merge gate that needs no running services (tests, lint, types, build, static and security analysis), not a subset. Checks that need services run at least before review.

### G8. Timing in tests (K045; N01, N04)

**QA-STRAT-013 · SHOULD** *(new)*: Tests do not assert absolute wall-clock bounds. They measure elapsed time with a monotonic clock, use an injected or fake clock, or assert relative bounds. A timing test that fails under load is flaky (QA-STRAT-010).

### G9. Invisible characters in source (K100; N20)

**CHK-SRC-INVISIBLE**, report-only: committed source files contain no raw bidirectional-control, zero-width or NUL characters; intended ones are written as escapes. Implemented in `check_project.py` with a self-test.

### G10. Tool profiles and catalog (K113, K111, K064, K065; N24, N34, N35, N40, N49)

- **G10a — K113 1.0.0 → 1.1.0:** a "Plugins and hooks" section: plugins, skills, subagents, hooks and plugin MCP servers are pinned to a version or commit and recorded (AI-LLMSEC-005), validated with the CLI's own plugin validation (command name not verified; checked at apply time against the docs).
- **G10b — K111 "Browser inspection for agents":** responsive capture uses a browser automation library with an explicit viewport and its own installed browser engine; a browser-extension window may not shrink below its minimum width, so it is not used for small viewports; when no route works, the size is recorded NOT_RUN (observed: one automation server expects a browser that is not installed here).
- **G10c — K064 Vercel profile, note (observed, one CLI version, not verified against docs):** the project link step can write a production env file into the linked folder. A deploy from a clean copy deletes `.env*` files after linking, unread, or copies the project link file instead of linking.
- **G10d — K065 Next.js profile, note:** cookies are not isolated by port, so parallel local dev servers on `localhost` share auth sessions; give each session its own host name (for example `NAME.localhost`) and allow it as a dev origin locally only.

### G11. This machine: desktop app and WSL (owner's `~/.claude/CLAUDE.md`, machine section; N37, N44, N51, N53 and duplicates)

Proposed text, as a new section "Desktop app and WSL repositories" after "WSL freezes on this machine":

1. Desktop-app sessions on a WSL repository start in a worktree that Windows git made over a `\\wsl.localhost` path; git cannot use it from either side (preference 2). Before any work, create a worktree with WSL git and work there. The app offers no WSL start target (checked 2026-12-21).
2. Never run `git worktree prune` in those repositories: it marks the app's live worktrees as prunable.
3. Run Node tools through `bash -ic` (or source nvm first): `bash -lc` resolves `npm` to the Windows install.
4. Run `gh` directly in `bash -ic`, not from a child script: the token is set only in interactive shells.

Not proposed: changing the session-isolation hook that blocks editing a WSL-made worktree (N43). That hook is in your user settings, outside the KB; adjust its allowlist there if you want.

### G12. KB tooling and conventions (N25, N26, N27)

- **G12a:** `gen_adapters.py --global` writes the installed global `AGENTS.md` exactly (absolute KB path in the intro and table, as installed today), so the copy can be regenerated, not patched.
- **G12b — K001 convention (MINOR):** a playbook lists context it loads only for some tasks in a "Conditional context" table (condition, documents or sections); CHK-KB-PLAYBOOK-CONSISTENCY reads it. Skill blocks are unchanged.
- **G12c — UX-UI-012 (PATCH, note):** a K112 entry's per-URL claims and `last_reviewed` date are the captured evidence the rule asks for.

## 4. Version effect

| Document | Effect | Groups |
|---|---|---|
| K024 code review | MINOR (new MUST CQ-REVIEW-010; additions to -007, -009; note on -002) | G1, G2, G3 |
| K053 agent conduct | MINOR (new AI-INSTR-003; additions to AI-ORCH-001, -003) | G4a, G6 |
| K011 authority | MINOR (GOV-AUTH-014 addition); more if G4b (b) | G4c |
| K082 implementation | MINOR | G7 |
| K045 testing | MINOR (QA-STRAT-013) | G8 |
| K100 checks + `check_project.py` | MINOR (new report-only check) | G9 |
| K113, K111, K064, K065 | MINOR / PATCH | G10 |
| K079 UX audit | MINOR, only if G5 approved | G5 |
| K001, K043, `gen_adapters.py` | MINOR / PATCH | G12 |

## 5. Not proposed (deferred or rejected)

- **Single identity (N07), stays deferred with D-71 section 5.** An agent posting an approval from the approver's own account makes the platform unable to tell the two apart. Options are unchanged: (a) a separate machine identity for agents; (b) keep one identity, and the approver posts approvals themself.
- **Component rendering with stubbed data (N36), defer.** It needs a component workshop or a scratch app: a new dependency (GOV-PRIN-005) and its own pack.
- **N03, N39 rejected** as project matters (section 1).

## Decision

- **G1, CI cannot run (CQ-REVIEW-010, CQ-REVIEW-002 note, K111 row):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G2, owner-directed fixes by a reviewer:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G3, gate enforced by the host; approvals read back:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G4a, instruction files of the repository acted in (AI-INSTR-003):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G4b, single-developer projects:** ☑ Option (a) no change ☐ Option (b) single-developer mode ☐ Defer — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G4c, "single use" expiry:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G5, read-only look at production for UX audits:** ☐ Approve ☑ Reject — *Notes:* Rejected as recommended (D-77).
- **G6, delegated agents and write access:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G7, whole fast gate per batch:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G8, timing in tests (QA-STRAT-013):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G9, CHK-SRC-INVISIBLE:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G10a–d, tool profiles and catalog:** ☑ Approve all ☐ Approve some (name them) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G11, machine section text 1–4:** ☑ Approve all ☐ Approve some (name them) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **G12a–c, KB tooling and conventions:** ☑ Approve all ☐ Approve some (name them) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
- **Covered, duplicate, rejected and flagged notes:** ☑ Agree, move to `processed/` ☐ Discuss — *Notes:* Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").
