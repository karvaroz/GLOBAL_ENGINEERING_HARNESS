---
id: K053
title: AI Agent Conduct and Orchestration
layer: standard
domains: [AI, AI-CONDUCT, AI-ORCH, AI-SKILL, AI-INSTR, AI-SPEND]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 4.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K010, K011, K012, K014, K022]
related: [K054, K096, K025, K024, K077, K081, K099, K000, K052, K113, K013, K082, K100]
sources: [C056, C060, C260, C261, C262, C263, C264, D02 §6, D05 §10, D06 §4, D06 §12, D06 §14, D10 §10, D10 §15, decision-log D-06, decision-log D-07, discovery/missing-coverage.md GAP-ORCH, decision-log D-76, decision-log D-77, decision-log D-79, decision-log D-80, decision-log D-82, decision-log D-109, decision-log D-NEXT]
supersedes: []
---

# AI Agent Conduct and Orchestration

## Purpose

This standard governs how AI agents behave while working on a project and how several agents are coordinated. It covers agent conduct (D06 §12, D05 §10), agent instruction files (D05 §10, D06 §4, D-06), skills (D05 §10, D10 §10, D-07), delegation and handoff (D02 §6), implementation reporting (D06 §14), and agent spend (D-76). The orchestration protocol (file ownership, escalation, retry, context loading) is a gap in the sources (GAP-ORCH); those rules are `origin: new`.

**Split of C264 (delegation) with K022.** K022 owns the *planning* half: classifying tasks as parallel, sequential, shared or blocked, and recording the shared artifacts each one touches (PLAN-005). This document owns the *execution* half: the assignment record handed to an agent, keeping concurrent assignments apart, escalation and handoff.

## Agent conduct: where each source rule lives

D06 §12 lists what agents must and must never do. Almost every item is already a rule elsewhere; this table points to it instead of repeating it.

| D06 §12 item | Home rule |
|---|---|
| Inspect files before modifying them | GOV-PRIN-001 |
| Understand existing conventions; search for existing implementations; avoid duplicating business logic | GOV-PRIN-008 |
| Explain proposed changes; review security implications | AI-CONDUCT-002 |
| Work in small, reviewable increments; run relevant tests | GOV-PRIN-004 |
| Document significant decisions | GOV-PRIN-009 |
| Report changed files, test results and unresolved risks | AI-CONDUCT-003 |
| Never invent project architecture | GOV-PRIN-002 |
| Never delete existing functionality without authorization | GOV-AUTH-005 |
| Never replace working implementations unnecessarily | GOV-PRIN-003 |
| Never change database schemas without authorization | GOV-AUTH-008 |
| Never introduce dependencies without justification | GOV-PRIN-005 |
| Never hardcode secrets | SEC-SECRETS-001 |
| Never claim tests passed without executing them | GOV-EVID-006 |
| Never suppress security findings to pass | GOV-PRIN-010, GOV-EXC-002 |

Security of the agents themselves (prompt injection, tool permissions, secrets in context, audit log, run limits) is in K054.

## Rules

### AI-CONDUCT-001 · MUST

An agent reads the project's engineering standards (this KB and the project's own standards documents) and follows them before it implements any change.

- **Concepts:** C261
- **Sources:** D05§10
- **Origin:** source
- **Status:** approved
- **Verification:** Session log shows the required context was loaded (AI-ORCH-005).
- **Enforceability:** E-STRUCT
- **Checks:** —

### AI-CONDUCT-002 · MUST

An agent explains each change it proposes and reviews that change's security implications, using the applicable security standards (K032–K039, K054).

- **Concepts:** C261
- **Sources:** D06§12
- **Origin:** source
- **Status:** approved
- **Verification:** Proposal or pull-request description contains the explanation and a security note.
- **Enforceability:** E-JUDG
- **Checks:** —

### AI-CONDUCT-003 · MUST

An agent ends each implementation batch with an implementation report in the T3 format of K099. The report lists the files created and modified, configuration changes, commands executed, tests performed with their results and evidence references, outstanding risks and remaining tasks.

- **Concepts:** C056, C261
- **Sources:** D06§12; D06§14
- **Origin:** source
- **Status:** approved
- **Verification:** Report review against template T3.
- **Enforceability:** E-STRUCT
- **Checks:** —

### AI-CONDUCT-004 · SHOULD

A project keeps a pitfalls register in its owner artifact (default `docs/registers/pitfalls.md`): each mistake an agent made that cost rework, what it cost, and the rule, check or instruction that now prevents it. An agent reads it before its first change in a session. Lessons about the harness itself go to harness notes instead.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-4-pack.md; decision-log D-82
- **Origin:** new
- **Status:** approved
- **Verification:** The register exists and its entries name a preventing rule, check or instruction.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-82, "Approve as recommended"), G3.

### AI-INSTR-001 · MUST

The harness generates the agent instruction files from this KB: `AGENTS.md` as the canonical, tool-neutral file and `CLAUDE.md` as a thin adapter derived from it. Neither is edited by hand. Other tool files (`.github/copilot-instructions.md`, `.cursor/rules/`) are not generated for now; adding one later needs only a new adapter template, never a change to KB content.

- **Concepts:** C260
- **Sources:** D05§10; D06§4; decision-log D-06
- **Origin:** decision
- **Status:** approved
- **Verification:** Regenerating the files from the KB produces no diff.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** The generator is W5 work (consolidation-plan §7).

### AI-INSTR-002 · MUST

Create instruction files only for the coding agents the project actually uses. Where a project already has an equivalent instruction file, do not add a second, duplicate or conflicting one: integrate with the existing file, keeping it the owner (GOV-SSOT-002).

- **Concepts:** C260
- **Sources:** D05§10; D06§4
- **Origin:** source
- **Status:** approved
- **Verification:** Repository review for duplicate or conflicting instruction files.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** How generated content is merged into an existing hand-written file (for example a delimited generated section) is not yet specified; it belongs to the W5 adapter design.

### AI-INSTR-003 · MUST

An agent acting in a repository applies that repository's own instruction files, read from its default branch, for every action there. On entering another repository during a session, it loads that repository's instruction files before acting. Where a worktree's copy differs from the default branch's, the stricter rule applies and the difference is reported.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-pack.md; decision-log D-77
- **Origin:** new
- **Status:** approved
- **Verification:** Session log names the instruction files loaded per repository acted in.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended"), G4a; harness notes of 2026-12-17 and 2026-12-21, where agents applied another repository's or a stale copy's relaxed rules and merged migrations without the gate.

### AI-INSTR-004 · MUST

A proposed change to the harness's own rules, playbooks, skills or agent instruction files states its evidence basis: `reported` (a session noted it), `observed` (a recorded session shows the behaviour, with its reference) or `trial` (a base-versus-candidate trial ran). Where a trial ran, each changed component gets one `edit_effect` (K013) with the runs it rests on. A change whose only support is `CONFOUNDED` rows is presented as unproven, never as shown to help. A trial result informs the owner's decision; it never approves or applies a change by itself (GOV-AUTH-004).

- **Concepts:** —
- **Sources:** discovery/harness-trials-pack.md; decision-log D-79
- **Origin:** new
- **Status:** approved
- **Verification:** Each proposed edit in an approval pack names its evidence basis; trial rows carry an `edit_effect`, a `confidence` and run references.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-79, "Approve as recommended"), P2. The trial procedure is in the `harness-review` skill. Adapted from the per-edit verdict and blind comparison in an external research project (Harness², Apache-2.0); ideas restated, no text copied.

### AI-SKILL-001 · MUST

Define every skill with the fields of the skill schema (K096) and validate it against that schema: purpose, when to use, required context, inspection procedure, required evidence, applicable standards, allowed actions, prohibited actions, execution steps, validation requirements, expected report format, acceptance criteria, inputs, outputs and dependencies.

- **Concepts:** C060
- **Sources:** D05§10; D10§10; decision-log D-07
- **Origin:** decision
- **Status:** approved
- **Verification:** skill.schema.json validation.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### AI-SKILL-002 · SHOULD

Provide specialized skills for the engineering areas the project actually has. The D05 §10 and D10 §10 catalogues (discovery, architecture, code quality, security, database, performance, testing, UX/UI, API, privacy, documentation, deployment, technical debt, operations) are the candidate list, not a required set.

- **Concepts:** C263
- **Sources:** D05§10; D10§10
- **Origin:** source
- **Status:** approved
- **Verification:** Skill inventory compared with the project's discovered stack.
- **Enforceability:** E-JUDG
- **Checks:** —

### AI-SKILL-003 · SHOULD

Avoid redundant skills, and generic instructions that do not improve actual development quality.

- **Concepts:** C263
- **Sources:** D10§10
- **Origin:** source
- **Status:** approved
- **Verification:** Skill inventory review for overlap.
- **Enforceability:** E-JUDG
- **Checks:** —

### AI-ORCH-001 · MUST

Every piece of delegated work is handed over as an assignment record. The record is the handoff message that AI-LLMSEC-007 refers to and contains:

- the assignee (agent or role);
- the task IDs (K091) and the approval ID it operates under (K088);
- responsibilities and scope boundaries, including what is out of scope;
- the required context to load;
- expected deliverables and acceptance criteria;
- dependencies on other assignments;
- the files and modules it may change, in a location the assignee can write to: the orchestrator starts the assignee there, or checks write access, before handing off;
- the model tier (AI-SPEND-002) and the task's run limits (AI-LLMSEC-009);
- how and when to report back (AI-CONDUCT-003).

- **Concepts:** C264
- **Sources:** D02§6; missing-coverage.md GAP-ORCH
- **Origin:** source
- **Status:** approved
- **Verification:** Assignment records validate against the field list.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Fields from D02 §6; the approval ID and the explicit out-of-scope list are added from GAP-ORCH and AI-LLMSEC-007. A machine-readable assignment schema is not yet written. The model tier and run-limits item was added by D-76. Scope (W6 pilot, D-39): the assignment record is required when work is delegated to another session or agent that can change files. A read-only helper inside one session (for example a sub-agent that only reads code) needs only a one-line brief in the run report: what it read and why. Write-access item added by D-77 (G6); approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").

### AI-ORCH-002 · MUST

Concurrent assignments never modify the same shared file, database schema, API contract or common component. Work that must touch the same artifact is sequenced or merged into one assignment.

- **Concepts:** C264
- **Sources:** D02§6; D10§15
- **Origin:** source
- **Status:** approved
- **Verification:** Compare the declared file scopes of concurrently active assignments.
- **Enforceability:** E-DET
- **Checks:** —

### AI-ORCH-003 · MUST

An agent changes only the files that its assignment record lists. The orchestrator records which active assignment owns each listed file until that assignment ends. If the agent finds it needs a file outside its list, it stops changing files and escalates (AI-ORCH-004) instead of widening its own scope. An agent whose file tools are refused does not make the change through another tool (shell commands, scripts); it stops and escalates. A guard that blocks one tool and not the others is reported as a gap.

- **Concepts:** C264
- **Sources:** missing-coverage.md GAP-ORCH
- **Origin:** new
- **Status:** approved
- **Verification:** Diff of the assignment's changes compared with its declared file list.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** Ownership and locking model (GAP-ORCH). Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack). Refused-tool sentences added by D-77 (G6, harness note of 2026-12-16); approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").

### AI-ORCH-004 · MUST

An agent escalates to a human instead of proceeding when: it needs to act outside its assignment; an action needs an approval it does not hold (K011); it reaches a run limit (AI-LLMSEC-009); or a step still fails after its retries (AI-ORCH-006). The escalation states the task ID, what is blocked, the options considered and the evidence. The task becomes BLOCKED with the blocker named, and the agent continues with any work the blocker does not affect.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-ORCH
- **Origin:** new
- **Status:** approved
- **Verification:** Escalation records carry the listed fields; task status is BLOCKED.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Escalation protocol (GAP-ORCH). Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack).

### AI-ORCH-005 · MUST

Each agent session loads its context explicitly: the always-loaded governance documents and the transitive `depends_on` closure of its playbook, as listed in K000, plus its assignment record. It does not rely on another session's conversation history for facts it acts on.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-ORCH
- **Origin:** new
- **Status:** approved
- **Verification:** Session log lists the documents loaded.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Codifies the loading order in K000 as a rule (GAP-ORCH). Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack).

### AI-ORCH-006 · MUST

Retry a failing step only with a changed approach or new information, never by repeating the identical action, and within the retry limit set under AI-LLMSEC-009. When the limit is reached, the agent stops and escalates (AI-ORCH-004). Changes left unfinished are reported as unverified (GOV-DOD-003); they are never presented as complete.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-ORCH
- **Origin:** new
- **Status:** approved
- **Verification:** Session log review of retried steps.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Retry and abandon rules (GAP-ORCH). Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack).

### AI-ORCH-007 · MUST

Where the platform supports subagents, delegate through bounded assignments (AI-ORCH-001). Where it does not, write each assignment as a self-contained brief that a separate development session can carry out on its own.

- **Concepts:** C264
- **Sources:** D02§6
- **Origin:** source
- **Status:** approved
- **Verification:** Assignment records or briefs exist for every delegated task.
- **Enforceability:** E-STRUCT
- **Checks:** —

### AI-ORCH-008 · MUST

Every agent run that creates a resource outside its declared outputs gets a run ID and keeps a resource manifest from its first such action. The run records each resource in the manifest when it creates it, before using it: git worktrees and local branches; Docker containers, Compose projects, networks, volumes and images; temporary files and directories; background processes and the ports they listen on; temporary databases and fixtures. Each entry names the resource, how it was created, and whether it is temporary, a deliverable or persistent. A resource that existed before the run is never added to the manifest. The manifest lives outside the repository, with the run's notes, and contains no secret values (GOV-PRIN-017).

- **Concepts:** —
- **Sources:** discovery/run-cleanup-pack.md; decision-log D-80
- **Origin:** new
- **Status:** approved
- **Verification:** The run's manifest exists and lists every resource its tool-call log (AI-LLMSEC-008) shows it created.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-RUN-CLEANUP
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-80, run cleanup approval pack). `kb/tools/run_cleanup.py` (`init`, `record`) creates the run ID and manifest and appends entries; its docstring defines the entry format. `run_session.py` starts one per session. Docker ownership: start the run's stacks with the run ID as project name, or the run ID followed by `-` and a suffix (`docker compose -p <run-id> …`), so Compose labels every container, network and volume with that project name; `run_cleanup.py` keeps any Compose project whose name does not have this form; resources made with `docker run`, `docker network create`, `docker volume create` or `docker build` carry `--label com.harness.run-id=<run-id>`. A label shows ownership only together with a manifest entry.

### AI-ORCH-009 · MUST

At the end of every run, whether it succeeded, failed or was stopped, the run reconciles its manifest and removes each temporary resource that passes all of these checks:

1. it is in this run's manifest (ownership is never inferred from a name, label or age);
2. no other project, process or run uses it (for example a volume declared `external`, a network another container is attached to, a database another stack reads);
3. nothing unique would be lost: a worktree has no uncommitted, untracked or unrecorded ignored files and its commits are on a branch or pushed ref; a branch is an ancestor of the target branch or of a pushed ref the run recorded; a database or volume holds only data the run seeded;
4. it is not the deliverable: the branch or worktree meant for review, merge or hand-over, and the evidence the run keeps (runs, logs, reports, screenshots), always stay.

Removal uses the non-forcing form of each command (`git worktree remove` without `--force`, `git branch -d`, `docker compose -p <run-id> down`) and names the resource. A run never uses global or unscoped cleanup (`docker system prune`, `docker volume prune`, `docker image prune`, `docker builder prune`, `git clean` outside its own worktree), never deletes a remote branch, and never removes a resource whose checks it could not complete: it keeps it and reports it. A resource that passes the checks and was recorded in the manifest at creation is covered by the run's approval (or, in a read-only phase, by GOV-AUTH-001 as scratch); removing anything else needs the approvals in GOV-AUTH-005 and GOV-AUTH-007.

- **Concepts:** —
- **Sources:** discovery/run-cleanup-pack.md; decision-log D-80
- **Origin:** new
- **Status:** approved
- **Verification:** Each removal in the cleanup report maps to a manifest entry with all four checks recorded; the tool-call log shows no unscoped or forcing cleanup command.
- **Enforceability:** E-JUDG
- **Checks:** CHK-RUN-CLEANUP
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-80, run cleanup approval pack). `kb/tools/run_cleanup.py reconcile` applies these checks; it removes nothing without `--apply`. `git worktree remove` does not refuse because of ignored files (for example a local `.env`), so they are listed by path only, never read (AI-LLMSEC-003, AI-LLMSEC-014). `git branch -d` compares with the upstream or HEAD, not the target, so the target ancestry is checked first. `docker compose down --volumes` never removes `external` volumes, and is used only when every named volume is run-only; images go only with `--rmi local`, never `--rmi all`, which also removes pulled images other projects use. Stacks the run did not start (for example a shared local Supabase stack) are never stopped: they are never in the manifest, and the tool also keeps any Compose project not named from the run ID. Worktrees that the agent platform manages (for example the Claude desktop app's session worktrees) belong to the platform: the run did not create them, so they are never in its manifest. A process is identified by its PID, command line and start time; only that PID is signalled, never with SIGKILL.

### AI-ORCH-010 · MUST

A run is not finished until it has written a cleanup report (K099 T10) that lists, per resource type, what it created, removed and kept, with the reason for each kept item, every resource it could not identify or remove, and the manual steps left for a human. After removals the run confirms with `git worktree list` that no worktree it removed is still listed. It never runs `git worktree prune`, which is repository-wide and also drops the records of worktrees the run does not own. A run that ends without the report is reported as unfinished (GOV-DOD-003).

- **Concepts:** —
- **Sources:** discovery/run-cleanup-pack.md; decision-log D-80
- **Origin:** new
- **Status:** approved
- **Verification:** The T10 report exists for the run and its counts match the manifest.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-RUN-CLEANUP
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-80, run cleanup approval pack). `kb/tools/run_cleanup.py reconcile --report` writes T10 from the manifest.

### AI-ORCH-011 · MUST

An agent routes every request before its first action, using K084: it chooses one track and the facets that apply, and states them in one line with the playbooks it will load and the approval ID, or "read-only". The user does not have to name a playbook. When the user names one, the agent uses it and says so if the route points elsewhere. The agent follows the track's stages in order, and skips one only where K084 allows it, recording the reason. When the work reveals a facet, a file or a requirement that the route did not cover, the agent stops changing files and routes again. A question that produces and changes nothing is answered without a route line.

- **Concepts:** —
- **Sources:** discovery/workflow-routing-p0-pack.md; discovery/knowledge-architecture.md §6; decision-log D-109
- **Origin:** new
- **Status:** approved
- **Verification:** The session's first reply on the request carries the route line, and the stages it names have outputs or a recorded reason for the skip.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-24 (D-109, "Approve G1–G5, today"), G1.

### AI-ORCH-012 · MUST

An agent does not write git configuration that outlives its own work or that other worktrees share: a repository's local configuration, or the user-level or system one. A linked worktree shares the repository's local configuration, so a plain `git config` run there changes every worktree and stays after that worktree is removed. A value needed for one command is passed with `git -c <name>=<value>`. A value a worktree needs for longer is set with `git config --worktree`, only where `extensions.worktreeConfig` is already on, and is unset when the work ends if the worktree stays. A throwaway commit identity is used only for commits that are never pushed. This does not apply to a repository the run itself created, to the branch tracking entries git writes on its own, or to a change that the user or an approved task names.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-24-4-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** The tool-call log shows no `git config` write outside these cases.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-24 (D-NEXT, harness inbox 2026-12-24 (4) pack, G1 and G5; harness note of 2026-12-24). Observed: a throwaway identity set in a temporary worktree stayed in the repository's configuration for 15 days after the worktree was removed.

## Agent spend

These rules govern what the agents themselves cost across sessions. K052 covers what a project buys, and AI-LLMSEC-009 bounds a single run. The rules name tiers and roles, never model names or prices. The tier mapping, the limits and the cap amount are values in the owner's config, the agent instruction file that the owner maintains outside the generated block. How the rules map onto a specific tool is in its profile, for example K113 (Claude Code).

### AI-SPEND-001 · MUST

Each task runs on the lowest model tier that meets it. The owner's config maps task classes to tiers. By default, routine edits, searches, summaries and mechanical changes use the standard tier. The top tier is for design, security review, independent review (CQ-REVIEW-007) and debugging that a lower tier did not resolve. A session that changes tier for a task says so in its report.

- **Concepts:** —
- **Sources:** decision-log D-76
- **Origin:** new
- **Status:** approved
- **Verification:** Session reports name the tier used; spend review (AI-SPEND-005) shows the share of each tier.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-SPEND-002 · MUST

A delegated agent (subagent, workflow agent or background session) gets its model tier set explicitly in its assignment record (AI-ORCH-001), chosen under AI-SPEND-001. It does not inherit the delegating session's tier by default.

- **Concepts:** —
- **Sources:** decision-log D-76
- **Origin:** new
- **Status:** approved
- **Verification:** Assignment records name a tier; agent definitions or invocations set a model.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-SPEND-003 · SHOULD

Start a fresh session, or clear the context, when a task ends. Carry facts forward through the records the harness already keeps (task, assignment record, T3 report, running-state file), not through conversation history (AI-ORCH-005).

- **Concepts:** —
- **Sources:** decision-log D-76
- **Origin:** new
- **Status:** approved
- **Verification:** Spend review (AI-SPEND-005) lists the longest sessions.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-SPEND-004 · MUST

The owner's config sets a concurrency limit: the maximum number of parallel sessions and the maximum number of agents per fan-out (workflow or parallel subagents). An agent that would exceed it asks the owner first.

- **Concepts:** —
- **Sources:** decision-log D-76
- **Origin:** new
- **Status:** approved
- **Verification:** Owner's config holds both limits; spend review reports peak concurrency where the data shows it.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").

### AI-SPEND-005 · MUST

Spend is reviewed on a cadence set in the owner's config. The review reports billed spend from the provider's usage page separately from local estimates, labelled `estimated` (INF-COST-002). It covers every machine and environment that runs agents, and names the top days, sessions and model tiers. A review that misses an environment says so (GOV-PRIN-020).

- **Concepts:** —
- **Sources:** decision-log D-76
- **Origin:** new
- **Status:** approved
- **Verification:** Review record with billed and estimated figures, environments covered and top items.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-76, "Approve as recommended").
