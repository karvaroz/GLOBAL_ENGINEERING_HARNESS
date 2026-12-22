# Agent spend governance: model tiers, session hygiene, fan-out limits, spend review, Approval Pack

**Prepared:** 2026-12-22 · **Applies to:** `main` at 96ce69c · **Decision ID if approved:** D-76 · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-22 as D-76 ("Approve as recommended"), expires 2026-12-22 23:59 local

The owner pasted (2026-12-22) a conversation about Claude usage spend and asked to integrate it into the
harness. Its findings, as reported in that conversation (not re-measured here):

- billed usage $1,108.73 of a $3,000 monthly limit by Dec 22, 96% of it Claude Code, +78.7% on the prior period;
- local transcripts (Windows only, `ccusage`, list-rate estimate): 86% of the estimate fell on Dec 14–18, 99% of it
  on the top model tier, 440 sessions in five days, about 97% of tokens were cache reads (long contexts resent);
- subagent rows were mostly on the top tier;
- the owner's target is $1,500 a month. `"model": "sonnet"` was set in both the Windows and WSL user settings.

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

**How this was checked (2026-12-22):** read K052 1.0.0 (INF-COST-001…004), K053 1.0.0 (AI-CONDUCT, AI-ORCH),
AI-LLMSEC-009 in K054, K077, the global `~/.claude/CLAUDE.md` (WSL section: "about 4–5 parallel Claude
sessions"), the WSL `~/.claude/settings.json` keys (`model: sonnet`, `ANTHROPIC_BASE_URL` → local proxy
`127.0.0.1:8787`, custom "Auto" model option), and the harness inbox (no note on agent spend).
**Not verified:** every product fact in the pasted text (see V1–V6). Observed: this planning session runs on the top
tier although WSL settings say `sonnet`; why is unknown (the app's model picker may override the setting).

## Already covered (no change)

| Pasted item | Covered by |
|---|---|
| Bound each run with a token or cost budget, stop and escalate at the limit | AI-LLMSEC-009 (limits "set per project") |
| Prices only from official pages, with URL, check date and verified / estimated / assumed label | INF-COST-002 (applies to plan prices and the ccusage-vs-billed gap) |
| Before a paid tool (for example a LiteLLM gateway): cost class, benefit, alternatives | GOV-PRIN-021, GOV-PRIN-005 |
| Don't retry the same failing step (a big token sink) | AI-ORCH-006 |
| Parallel sessions limited to 4–5 | `~/.claude/CLAUDE.md` WSL section, but for memory, not spend |

## Gap

The harness governs the cost of what a *project* buys (K052) and bounds a *single run* (AI-LLMSEC-009). It has
no rule for the operator's own agent spend across sessions: which model tier a task gets, what subagents and
workflows run on, when to start a fresh session, how much fan-out is allowed, where the monthly cap is set, and
how spend is reviewed. AI-LLMSEC-009 also does not say where a task's budget is written down.

## P1. K053 1.0.0 → 1.1.0 (MINOR: new rules) — section "Agent spend"

Rules name tiers and roles, never model names or prices (GOV-AUTH-015, K052 purpose). The mapping of tier to
model and the cap amount live in the owner's config (P4), not in the KB.

### AI-SPEND-001 · MUST *(proposed, Origin: new)*

Each task runs on the lowest model tier that meets it. The project's owner artifact maps task classes to tiers;
by default, routine edits, searches, summaries and mechanical changes use the standard tier, and the top tier is
for design, security review, independent review (CQ-REVIEW-007) and debugging that a lower tier did not resolve.
A session that changes tier for a task says so in its report.

### AI-SPEND-002 · MUST *(proposed, Origin: new)*

A delegated agent (subagent, workflow agent, background session) gets its model tier set explicitly in its
assignment record (AI-ORCH-001), chosen under AI-SPEND-001. It does not inherit the delegating session's tier by
default.

### AI-SPEND-003 · SHOULD *(proposed, Origin: new)*

Start a fresh session (or clear the context) when a task ends. Carry facts forward through the records the
harness already keeps (task, assignment, T3 report, running-state file), not through conversation history.
This is consistent with AI-ORCH-005.

### AI-SPEND-004 · MUST *(proposed, Origin: new)*

The owner's config sets a concurrency limit: the maximum parallel sessions and the maximum agents per fan-out
(workflow, parallel subagents). An agent that would exceed it asks first.

### AI-SPEND-005 · MUST *(proposed, Origin: new)*

Spend is reviewed on a fixed cadence set in the owner's config. The review reports billed spend from the
provider's usage page separately from local estimates (labelled `estimated`, INF-COST-002), covers every machine
and environment that runs agents (for example Windows and WSL), and names the top days, sessions and model
tiers. A review that misses an environment says so (GOV-PRIN-020).

## P2. K054: AI-LLMSEC-009 note (PATCH, no new obligation)

Add: "A task's limits are recorded in its assignment record (AI-ORCH-001); session-wide limits are in the owner's
config (AI-SPEND-004)." AI-ORCH-001's field list gains "model tier and budget".

## P3. New tool profile K113 `kb/04-profiles/claude-code.md` (from `_profile-template.md`)

How the rules above map onto Claude Code: the user-settings `model` key, subagent model selection, clearing
context, the per-session cost command, the print-mode budget flag, and local transcript analysis. Every statement
is checked against current docs before it is written (V1–V5); unverified ones are left out.

## P4. Owner config (outside `kb/`)

Add a "Spend" section to `~/.claude/CLAUDE.md` (hand-written part, like the WSL section) holding the values the
rules point to: tier mapping, concurrency limit (proposed: reuse the 4–5 sessions; fan-out at most 5 agents,
which matches the current workflow size guideline), review cadence (proposed: weekly, Mondays, since the usage
page names Monday as the heaviest day), and the monthly cap amount. Record the owner's $1,500 target as a
preference under D-71 style.

## P5. Optional: spend review helper (needs a dependency record)

A read-only script `kb/tools/spend_review.py` that runs `ccusage` for both environments and prints the
AI-SPEND-005 report. `ccusage` is an npm package run through `npx`: GOV-PRIN-005 and AI-LLMSEC-005 need a
dependency record with a pinned version. Alternative: run `ccusage` by hand from the profile (no new code).

## Facts to verify before P3 is written

| ID | Claim from the pasted text | Verify against |
|---|---|---|
| V1 | Subagents inherit the main session's model unless set | Claude Code docs (Context7 / claude-code-guide) |
| V2 | `--max-budget-usd` exists for print mode | Claude Code CLI reference |
| V3 | No built-in daily cap; plan limits are monthly | Claude Help Center |
| V4 | Usage credits limit is adjustable at Settings → Usage → Adjust limit | the support article cited in the paste |
| V5 | `/cost` or `/usage` shows session spend | Claude Code docs |
| V6 | Whether the local proxy at `127.0.0.1:8787` can enforce a daily budget | its own docs or config; unknown today |

## Verification results (2026-12-22, read-only)

| ID | Result |
|---|---|
| V1 | Confirmed: "By default, a subagent you define runs on the same model as the conversation that starts it." Order: invocation `model`, definition `model`, `CLAUDE_CODE_SUBAGENT_MODEL`, main model (code.claude.com/docs/en/sub-agents.md) |
| V2 | Confirmed: `--max-budget-usd`, print mode only, client-side estimate, may overshoot (cli-reference.md) |
| V3 | Confirmed as far as the docs go: no daily cap found; limits are monthly (costs.md) |
| V4 | Confirmed: Settings → Usage → Usage credits → "Adjust limit"; monthly; applies to Claude Code (support article 12429409, dated 2026-11-10) |
| V5 | `/usage` is the command; `/cost` and `/stats` are aliases; session figure is a list-price estimate (commands.md, costs.md) |
| V6 | Unknown: `caveman-proxy` has no `--help` and no budget option was found in its files; credentials and databases not opened |

## Questions for the approver

- **U1 — daily cap.** (a) Monthly cap only, set by you on the usage page (no new tool). (b) Investigate whether the
  existing local proxy can enforce a daily budget (V6). (c) Add a gateway such as LiteLLM (new dependency,
  GOV-PRIN-021 record needed). Recommended: (a) now, (b) as a follow-up.
- **U2 — P5.** Script, or manual `ccusage` from the profile? Recommended: manual first.
- **U3 — "Auto" model option.** Keep it available, or remove it from WSL settings because its choices may favour
  the top tier? Recommended: keep, and let AI-SPEND-001 govern.

## Implementation order once approved

1. V1–V6 checked (read-only), results recorded in this pack.
2. P1 + P2 in K053/K054, catalog and adapters regenerated (`gen_adapters.py`), `kb_check.py` passes.
3. P3 profile from verified facts only.
4. P4 owner config edit (outside the repo; shown to you before saving).
5. Independent read-only review (CQ-REVIEW-007), re-review after fixes, D-76 entry in `decision-log.md`.

Account actions stay with you: lowering the monthly limit to $1,500 is done on the usage page; the harness does
not touch account settings (GOV-AUTH-006 spirit, outward-facing).
