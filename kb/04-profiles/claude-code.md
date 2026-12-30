---
id: K113
title: Claude Code Profile
layer: profile
domains: [AI, AI-SPEND, AI-CLAUDE]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.4.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K061, K052, K053, K054]
related: [K111, K012]
sources: [decision-log D-76, code.claude.com/docs/en/sub-agents.md, code.claude.com/docs/en/cli-reference.md, code.claude.com/docs/en/costs.md, code.claude.com/docs/en/commands.md, code.claude.com/docs/en/settings-reference.md, code.claude.com/docs/en/model-config.md, code.claude.com/docs/en/plugins/, code.claude.com/docs/en/permissions.md, code.claude.com/docs/en/skills.md, support.claude.com/en/articles/12429409, decision-log D-82, decision-log D-127]
supersedes: []
---

# Claude Code Profile

## Purpose

This profile applies wherever Claude Code (CLI, desktop app or IDE extension) runs the harness's agents. It implements the agent spend rules (AI-SPEND-001…005, K053) and the run limits (AI-LLMSEC-009, K054) for Claude Code, following the profile template (K061). It never relaxes a universal rule (GOV-PROF-003).

Facts were verified on 2026-12-22 against the pages in `sources`; each rule names its page. Quotes are verbatim. Anything not found there is marked unknown (GOV-PRIN-002). This profile states no prices (K052).

## Implements

| Universal rule | Implemented or tightened by |
|---|---|
| AI-SPEND-001 (lowest tier that meets the task) | AI-CLAUDE-001 |
| AI-SPEND-002 (delegated agents get an explicit tier) | AI-CLAUDE-002 |
| AI-SPEND-003 (fresh session per task) | Recommended practice below |
| AI-SPEND-004 (concurrency limit) | Owner's config only. Claude Code's `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (sub-agents.md) caps subagents far above the owner's limit by default, so it is not relied on |
| AI-SPEND-005 (spend review, billed separate from estimated) | AI-CLAUDE-004 |
| AI-LLMSEC-009 (token or cost budget per run) | AI-CLAUDE-003 |

## Recommended architecture

NOT_APPLICABLE: Claude Code is the agent runtime, not part of the project's architecture.

## Layout and conventions

NOT_APPLICABLE: AI-INSTR-001 and AI-INSTR-002 say which instruction files exist.

## Coding standards

NOT_APPLICABLE: the profile governs agent configuration, not project code.

## Security requirements

Covered by K054. Spend-related only: a spend limit is changed by the account owner, never by an agent (GOV-AUTH-006 applies by analogy: an account setting is outward-facing).

## Testing strategy

NOT_APPLICABLE: no project code is produced by this profile.

## Performance considerations

Each turn resends the session's context, so cost grows with session length. Practice for AI-SPEND-003: run `/clear` or start a new session when a task ends. `/usage` (alias `/cost`) shows the session's "Estimated cost": "Claude Code computes the dollar figure locally from token counts at list price" (costs.md).

## Recommended tooling

| Tool | Use | Cost class | Note |
|---|---|---|---|
| `/usage` (alias `/cost`, `/stats`) | Session estimate and plan usage | free (built in) | "Show session cost, plan usage limits, and activity stats." (commands.md) |
| claude.ai Settings → Usage | Billed spend and the monthly usage-credits limit | free (built in) | The billed figure; the source of truth for AI-SPEND-005 |
| `ccusage` (npm, run with `npx`) | Per-day and per-session estimate from local transcripts | not verified (no K111 entry; licence not recorded) | Not adopted as a harness dependency (D-76 U2). Run by hand, pinned (`npx ccusage@<version>`); version not yet recorded (unknown). Its figures are list-rate estimates. It reads only the transcripts of the environment it runs in, so run it in each one (Windows and WSL) |

## Plugins and hooks (D-77)

Plugins, skills, subagents, hooks and plugin MCP servers are harness components (AI-LLMSEC-005): each is pinned, recorded and reviewed before adoption and on every change. Facts from code.claude.com/docs/en/plugins/, checked 2026-12-22:

- **Pin.** Marketplace sources of type `github`, `url` and `git-subdir` take `ref` and `sha`; "When you set both `ref` and `sha`, Claude Code checks out `sha`" (marketplace reference). Pin with a full commit `sha`. A plugin's `version` in `plugin.json` "pins the plugin to that version until you change it".
- **Validate.** `claude plugin validate <path>` checks a plugin or marketplace manifest; `--strict` turns warnings into failures. It does not catch a missing source directory, which fails at install.
- **Record.** `~/.claude/plugins/installed_plugins.json` records each install with its scope, install path and version; `enabledPlugins` in settings records what is on. There is no lock file of commit hashes, so the dependency record (GOV-PRIN-005) keeps the pinned `sha`.
- **Review.** Plugins can bundle hooks and MCP servers. Whether bundled hooks run with the user's full permissions was not found in the docs (2026-12-22); review them as code that runs with them.

## Permissions (D-82)

How AI-LLMSEC-002 (least privilege per role) and AI-ORCH-003 (change only listed files) map onto Claude Code. Facts from code.claude.com/docs/en/permissions.md, settings.md, cli-reference.md and skills.md, checked 2026-12-22:

- **Rules.** Settings hold `allow`, `ask` and `deny` lists with rules per tool and path, for example `Read(./secrets/**)` or `Bash(git push *)`. "Rules are evaluated in order: deny, then ask, then allow"; "An allow rule can't carve an exception out of a deny rule."
- **Scopes.** "If a tool is denied at any level, no other level can allow it." A session or a lower settings scope can add restrictions but cannot lift a higher scope's deny. An agent therefore tightens its own permissions (for example a skill's `disallowed-tools`, or `--disallowedTools`) and never loosens them; a skill's `allowed-tools` only pre-approves tools and restricts nothing.
- **Out-of-scope folders.** Deny `Read` and `Edit` rules for paths outside the assignment's file list. They cover the built-in file tools and some recognised shell commands, but "In Bash, some commands can still read or change a denied file", and Bash rules are not a security boundary. Where the boundary matters, use sandboxing or a PreToolUse hook as well; an agent that meets a refused tool escalates instead of working around it (AI-ORCH-003).
- **Non-interactive runs.** `--permission-prompt-tool` names an MCP tool that answers permission prompts; `--permission-prompts none` (v2.1.259 or later) or the `permissions.denyInsteadOfPrompting` setting denies them instead.

## Headless child sessions (D-88)

How AI-LLMSEC-002 and AI-CLAUDE-005 map onto runners that start `claude -p` children for delegated agents. Facts from `claude --help` of Claude Code 2.1.334, checked 2026-12-22:

- **`--bare`** skips hooks from settings and plugins (the organization's managed plugins' hooks are not skipped), plugin sync, auto-memory and CLAUDE.md auto-discovery. Under `--bare` sign-in is only `ANTHROPIC_API_KEY` or `apiKeyHelper` via `--settings`: OAuth and the keychain are never read, so a subscription sign-in does not work and Anthropic usage is billed to the API key (GOV-PRIN-021). Third-party providers (Bedrock, Vertex, Foundry) use their own credentials.
- **`--safe-mode`** starts with all customizations disabled: CLAUDE.md, skills, installed plugins, hooks, MCP servers, custom commands and agents, output styles and more. Admin-managed (policy) settings and managed plugins' hooks still apply; sign-in, model selection, built-in tools and permissions work normally. `run_session.py --instructions` uses it (D-87). Whether it stops every user-level instruction file from loading has not been tested in a run.
- **`--setting-sources`** takes a comma-separated list of the settings files to load (`user`, `project`, `local`). Whether leaving out `user` also stops the user-level CLAUDE.md from loading is not verified.
- **`--strict-mcp-config`** loads only the MCP servers given with `--mcp-config`.

## Automated checks

None. A spend-review helper was not adopted (D-76 U2).

## Compatibility requirements

`CLAUDE_CODE_SUBAGENT_MODEL_FORCE` needs Claude Code v2.1.257 or later; `Budget limit reached` for subagent spawns needs v2.1.217 or later (sub-agents.md, cli-reference.md).

## Rules

### AI-CLAUDE-001 · MUST

Set the user-settings `model` key to the standard-tier alias in every environment that runs agents (for example Windows and WSL user settings). Select the top tier per task with `/model` or the model picker, under AI-SPEND-001. The key sets "the model every new session uses"; it "doesn't stop you from switching mid-session" (settings-reference.md). Aliases include `default`, `sonnet`, `opus`, `haiku`, `best`, `fable`, `sonnet[1m]`, `opus[1m]` and `opusplan` (model-config.md).

- **Concepts:** —
- **Sources:** code.claude.com/docs/en/settings-reference.md; code.claude.com/docs/en/model-config.md; implements AI-SPEND-001
- **Origin:** new
- **Status:** approved
- **Verification:** Each environment's user settings file has the key.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Whether the desktop app's model picker overrides the key was not found in the docs (2026-12-22); a D-76 planning session ran on the top tier with the key set to `sonnet`. Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-CLAUDE-002 · MUST

Every subagent definition sets `model` in its frontmatter, and every fresh subagent or workflow agent started for delegated work sets its model in the invocation, chosen under AI-SPEND-001. A fork always runs on the delegating session's model (sub-agents.md lists "A fork" among subagents that "still run on their parent conversation's model"), so use a fork only when that tier is right under AI-SPEND-001; otherwise start a fresh subagent with an explicit model. "By default, a subagent you define runs on the same model as the conversation that starts it" (sub-agents.md); resolution order is the invocation's `model`, then the definition's `model`, then `CLAUDE_CODE_SUBAGENT_MODEL`, then the main conversation's model. The owner may set `CLAUDE_CODE_SUBAGENT_MODEL` to the standard tier as the fallback; by itself it "doesn't change the model the built-in Explore and Plan subagents run on"; adding `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` (v2.1.257 or later) forces it on subagents except those sub-agents.md lists as still running on the parent's model, forks included.

- **Concepts:** —
- **Sources:** code.claude.com/docs/en/sub-agents.md; implements AI-SPEND-002
- **Origin:** new
- **Status:** approved
- **Verification:** Agent definitions and assignment records name a model.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-CLAUDE-003 · SHOULD

A non-interactive run (`claude -p`) passes `--max-budget-usd` with the task's budget. The flag "Stop[s] the run once estimated spend on API calls reaches this amount (print mode only)"; it is a client-side estimate, subagent spend counts, and spend can overshoot the cap (cli-reference.md). Interactive sessions have no per-session budget flag documented; their limits come from AI-SPEND-004 and AI-LLMSEC-009.

- **Concepts:** —
- **Sources:** code.claude.com/docs/en/cli-reference.md; implements AI-LLMSEC-009
- **Origin:** new
- **Status:** approved
- **Verification:** Scripted `claude -p` invocations carry the flag.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-CLAUDE-004 · MUST

The spend review (AI-SPEND-005) takes billed spend from claude.ai Settings → Usage, and labels `/usage` and `ccusage` figures `estimated`. The monthly cap is the usage-credits limit, set there with "Adjust limit"; "Usage credits apply to both Claude conversations and Claude Code terminal usage" (support article 12429409). No daily cap was found in the docs (costs.md, 2026-12-22); a daily limit would need a gateway, which is a new dependency (GOV-PRIN-005, GOV-PRIN-021).

- **Concepts:** —
- **Sources:** support.claude.com/en/articles/12429409; code.claude.com/docs/en/costs.md; implements AI-SPEND-005
- **Origin:** new
- **Status:** approved
- **Verification:** Review records cite the usage page for billed figures.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-CLAUDE-005 · SHOULD

A runner that starts headless child sessions for delegated agents (`claude -p`) states which user-level settings, hooks, plugins, MCP servers and instruction files each child loads, and excludes those the assignment does not need, using the CLI's isolation options. The run record lists the options used. Where a child must load user-level items, the assignment record says so (AI-ORCH-001).

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-8-pack.md; decision-log D-88; implements AI-LLMSEC-002
- **Origin:** new
- **Status:** approved
- **Verification:** Run records of headless runners list the isolation options per child; assignment records name any user-level items a child needs.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-88, "Approve as recommended"), G1; harness note of 2026-12-22 (a third-party agent runner loaded user hooks, plugins and global instructions into every delegated reviewer).
