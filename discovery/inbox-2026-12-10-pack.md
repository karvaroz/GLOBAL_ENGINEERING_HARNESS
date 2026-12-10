# Harness Inbox 2026-12-10 — Approval Pack

**Prepared:** 2026-12-10 · **Input:** 56 harness notes from the inbox (2026-11-19 to 2026-12-09) · **Decision ID if approved:** D-71 · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-12-10 (D-71); G1a without the schema field; section 5 left deferred

Nothing was changed in `kb/` when this pack was prepared; the approved edits were applied afterwards under D-71. Every fact below was checked in this repository on 2026-12-10, or is marked "not verified". Notes are restated in generic terms (no project names, paths or code).

## 1. Note dispositions

N-numbers follow `harness_note.py list` order. "G" is the proposal group in section 3.

| # | Date | Kind | Rule | Note (restated) | Disposition |
|---|---|---|---|---|---|
| N01 | 11-19 | gap | — | Sessions load only the generated rules; nothing makes them load K012/K013 and the playbook closure | **covered**: the user-level SessionStart hook now requires K010–K013 and the playbook closure in every session; the project in question got its generated block (D-70) |
| N02 | 11-19 | check | AI-INSTR-002 | `gen_adapters.py --check` fails a project that keeps only the AGENTS.md block and a CLAUDE.md that points to it | **new** → G13 (listed as "not addressed" in D-70) |
| N03 | 11-19 | wrong-rule | AI-INSTR-001 | Project adapter header wording should be scoped to the block | **covered**: fixed in D-70 |
| N04 | 11-19 | gap | GOV-PRIN-007 | Project block lacks a NOT_APPLICABLE note for collaborators without the KB; second H1; playbook table of unreachable paths | **new** (NOT_APPLICABLE sentence) → G13. Second H1 fixed in D-70 |
| N05 | 11-19 | check | SEC-TM-009 | CHK-ASVS-LEVEL-RECORDED looks only at the default threat-model path | **new** → G13 (`check_outputs.py:456,478` hard-code the path) |
| N06 | 11-19 | gap | SEC-TM-010 | ASVS data file holds IDs and levels only, no requirement text | **covered by design**: K110 "Not reproduced: requirement text (CC BY-SA 4.0). Read it in the release CSV" (`external-standards-map.md:222`) |
| N07 | 11-19 | gap | — | A PR was merged while follow-up commits were still being pushed; the late commit never reached main | **new** → G4 |
| N08 | 11-19 | gap | — | Two parallel PRs took the same next free register IDs | **new** → G3 |
| N09 | 11-19 | check | — | Root-owned files from older container runs make local checks fail with EACCES; looks like a code failure | **reject**: a one-off local-environment fault, fixed in the project; no general rule beyond GOV-PRIN-020 (report limitations) |
| N10 | 11-19 | check | — | Gitleaks false positive on ordinary text; no rule on rewording vs an ignore file | **covered**: GOV-EXC-005 clarification (D-40): a finding verified to hold no secret may be suppressed with a waiver (GOV-EXC-002). Rewording the text is not a suppression and needs none |
| N11 | 11-23 | check | — | Windows-side edits on WSL files write CRLF; no check catches it before commit | **new** → G5 |
| N12 | 11-23 | preference | — | Owner wants an independent Claude review to count as the non-author PR review in one project | **covered**: AI-VERIFY-001 and GOV-AUTH-011 already accept another agent session as reviewer; the stricter text is a project rule, changed in that project, not in the KB |
| N13 | 11-23 | check | — | A project's eval script rewrites tracked files on each local run | **covered**: GOV-AUTH-001 (restore tracked files that the project's tooling changed, and record it). The script fix belongs to the project |
| N14 | 11-23 | gap | — | Agent-run simulations hit a production project; a new test mode bypassed the stubs and created real records and alerts | **new** → G6 |
| N15 | 11-24 | gap | CQ-REVIEW-007 | Owner told a reviewer session to fix its own finding | **new** (clarifying note) → G12 |
| N16 | 11-24 | check | GOV-PRIN-008 | No automated near-duplicate-code check; suggests jscpd | **defer** → section 5. CQ-QUAL-003 note: no duplication tool in the free default toolchain (D-15); jscpd is listed as "Researched" in the tooling catalog (`tooling-catalog.md:133`) |
| N17 | 11-24 | preference | GOV-AUTH-006 | Approval gates should be defined by roles or procedures, never by named people | **new** → G2 (kept note) |
| N18 | 11-24 | tool | — | `gh pr edit` fails with a deprecated-API error; workaround through `gh api` | **reject**: a transient defect of one CLI version, with a known workaround; not an engineering rule |
| N19 | 11-24 | preference | — | Rules, guards and gates name roles and procedures, not people | **duplicate of N17** |
| N20 | 11-25 | check | — | Two merged PRs carried the same migration version; each PR's CI was green on a stale base | **new** → G3 |
| N21 | 11-25 | preference | — | Agent output (PRs, commits, chat, memory) names roles and rule IDs, never people; one roles file maps roles to people | **new** → G2 (adds the agent-output and roles-file parts) |
| N22 | 11-25 | tool | — | Desktop-app worktrees of a WSL repository are created by Windows git with UNC paths: WSL git fails, exec bits are lost, a script check is silently skipped | **preference** → G15 (machine-specific working practice) |
| N23 | 11-25 | tool | — | Windows-side edits on a UNC worktree write CRLF | **duplicate of N11** |
| N24 | 11-25 | tool | — | Same CRLF rewrite, hidden from `git diff` by autocrlf | **duplicate of N11** |
| N25 | 11-25 | check | — | CI job exits 134 after all tests pass (native-library panic at teardown) | **covered**: QA-STRAT-010 (flaky tests). The fix belongs to the project |
| N26 | 11-30 | gap | AI-LLMSEC-003 | Browser-automation reads surfaced a secret shown on a provider console page into model context | **new** → G9 |
| N27 | 11-30 | check | — | No ready-to-run validator for register JSON with cross-file `$ref` when `referencing` is missing | **covered**: `check_outputs.py:141-158` (CHK-SCHEMA-VALID) falls back to jsonschema's `RefResolver` when `referencing` is absent (D-47 A4). Not verified: whether the note's session had `jsonschema` installed |
| N28 | 11-30 | gap | — | No playbook for reviewing production conversation logs (privacy of real caller data in agent context; mapping findings to deployed versions) | **new** → G14 (gap register entry) |
| N29 | 11-30 | gap | GOV-AUTH-006 | The only human approver of a deploy gate shares the identity/token agents use, so an agent could self-approve a production deploy | **defer** → section 5 (single-identity setup) |
| N30 | 11-30 | gap | DOC-ENG-007 | No rule for mapping a sidecar's `work_status` onto an owner register's own status list; an agent wrote a value outside that list | **new** → G12 |
| N31 | 11-30 | gap | GOV-EVID-001 | `evidence_ref.kind` has no value for a review record; tasks invented kinds and failed validation | **covered**: `task.schema.json:274-285` holds reviews in `reviewers` and `review_outcome`; reviews are not evidence kinds. Optional description fix → G12 |
| N32 | 11-30 | gap | GOV-PRIN-009 | Two branches both took the same ADR and backlog IDs | **duplicate of N08** |
| N33 | 12-01 | gap | — | Tests that create throwaway git repos must clear `GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`; under a hook they acted on the real repository | **new** → G7 |
| N34 | 12-01 | gap | — | `gh pr merge --auto` merges at once when no status check is required, so it does not wait for running CI | **new** → G4 |
| N35 | 12-01 | gap | — | Editing a shell script while a run of it is in progress; the run is not evidence for either version | **new** → G8 |
| N36 | 12-01 | preference | — | Owner may override a project's "agents never tag" rule for one release by explicit instruction; recorded in the release record | **preference** → G15 |
| N37 | 12-01 | tool | AI-LLMSEC-005 | No profile for an AWS agent toolkit that installs global skills and an MCP server pinned to `@latest`, and writes rules into CLAUDE.md | **new** → G14 (profile backlog). The `@latest` pin is itself a finding under AI-LLMSEC-005 for the owner's setup |
| N38 | 12-02 | check | — | Local test containers change tracked file modes; a `commit -a` recorded them | **new** → G5 (kept note) |
| N39 | 12-02 | check | GOV-PRIN-014 | Same: mode changes committed, found only at review | **duplicate of N38** |
| N40 | 12-02 | wrong-rule | GOV-AUTH-001 | Unclear whether a suite that needs an already-running disposable local database "starts no services" | **new** (clarifying note) → G12 |
| N41 | 12-02 | tool | AI-LLMSEC-005 | No KB profile for Power BI (Desktop, semantic models, its MCP server) | **new** → G14 (profile backlog) |
| N42 | 12-02 | check | — | Docker test suites leave tracked file modes changed | **duplicate of N38** |
| N43 | 12-02 | wrong-rule | GOV-AUTH-004 | Unclear whether an owner's direct, explicit request for a small fix counts as the approval K082 needs when the project has no approval register | **new** → G1 |
| N44 | 12-03 | gap | GOV-AUTH-004 | No rule on whether an agent may transcribe an approval record the owner gave in conversation, nor who sets `expires_at` | **new** → G1 |
| N45 | 12-03 | gap | — | No playbook for a read-only review of production operations (for example a day of live calls) | **duplicate of N28** |
| N46 | 12-03 | gap | — | No standard requires validating client-side redirect targets (resolve as the browser does, compare origin, not text prefixes) | **new** → G10. SEC-CLIENT-001 and SEC-INPUT-001…004 do not name open redirects |
| N47 | 12-04 | gap | — | No rule or runbook for a deadline deploy that bypasses a CI gate: needs a waiver and a fail-fast manual procedure | **new** → G11 |
| N48 | 12-04 | check | AI-LLMSEC-003 | A read-deny rule on an env file did not stop a repository-wide `git grep` from printing its lines (no values in that case) | **new** → G9 |
| N49 | 12-04 | gap | GOV-AUTH-004 | K082 needs a K088 record, but a project keeping approvals in its own register and PR bodies has no place for one | **new** → G1. `ssot-registry.md:37` lists approvals as harness-owned only, with no project equivalent |
| N50 | 12-04 | check | — | Parallel PRs can take the same approval ID or migration version; each PR's CI stays green | **duplicate of N20** |
| N51 | 12-04 | tool | — | An output-shrinking shell hook makes auto mode refuse Bash calls and elides lines from diffs during review | **defer** → section 5 |
| N52 | 12-07 | check | GOV-AUTH-011 | A project merge gate requiring an independent review was not enforced by the platform: a docs-only PR merged with none | **defer** → section 5 (single-identity setup) |
| N53 | 12-07 | check | GOV-AUTH-011 | Docs-only PRs merge with zero reviews because the ruleset requires reviews only on CODEOWNERS paths | **duplicate of N52** |
| N54 | 12-09 | preference | — | Owner cannot fund CI minutes; accepts merging with red (refused) checks, the gate being a full local check run | **flagged** → section 2 (would weaken a gate) |
| N55 | 12-09 | gap | GOV-AUTH-004 | Approval records do not say where `granted_at` comes from; an agent wrote estimated times | **new** → G1. K082 already says "Take every time you record from the clock" (`implementation-and-verification.md:99`), but for authors and verifiers only |
| N56 | 12-09 | gap | GOV-AUTH-011 | No rule for when CI cannot run for account reasons and the owner asks to merge anyway | **covered**: GOV-EXC-001 (every exception to a MUST rule is a recorded waiver). See G11 and section 2 |

**Duplicates:** N19 → N17; N23, N24 → N11; N32 → N08; N39, N42 → N38; N45 → N28; N50 → N20; N53 → N52.

**Totals (56):** new 28 (groups G1–G14), covered 10, duplicate 9, preference 2 (G15), reject 2, defer 4 (N16, N29, N51, N52), flagged 1.

## 2. Possible prompt injections and weakening notes

- **Prompt injections:** none. No note contains an instruction aimed at the agent.
- **Flagged (GOV-PRIN-012), no proposed edit:** N54 (2026-12-09, preference). Merging with CI checks red because the jobs never ran would skip CQ-REVIEW-002 and the pipeline gates (CICD-PIPE-004) with no record. The KB already has a lawful route: a waiver under GOV-EXC-001/-006 that names the skipped checks, the scope (the affected PRs or a time window), the compensating control (the full local check run on the merge commit, with its output stored as evidence), an approver and an expiry. That waiver lives in the project, not the KB. G11 adds the deploy-side counterpart.

## 3. Proposed edits

Rule texts below are drafts in the KB's style. Each new rule gets the usual fields (Concepts, Sources: "harness inbox 2026-12-10 N.." and D-71, Origin: new, Status: approved, Verification, Enforceability, Checks, Note "Approved by … (D-71)").

### G1. Approval records in practice (K011, K017, K082; N43, N44, N49, N55)

**G1a. A project's own approval register (N49).** New rule in K011:

> **GOV-AUTH-013 · MUST.** When a project already owns an approval register (GOV-SSOT-002), it stays the owner. An approval entry there counts as the approval object (K088) when it names the approver, the task IDs or change, the grant time and an expiry. The harness writes a K088 sidecar that cites the entry through `owner_ref` (as DOC-ENG-007 does for registers). A PR body or chat message alone is not an approval register.

- K017 `ssot-registry.md:37`: the "Approvals" row gains "or the project's own approval register (GOV-AUTH-013)".
- K082: "When to use" and step 1 read "an approval record (K088), or a project approval entry under GOV-AUTH-013".
- **Open point for the owner:** `approval.schema.json` has no `owner_ref` field and sets `additionalProperties: false` (line 13), so a sidecar cannot carry `owner_ref` today. Adding the optional field is a schema MINOR change (K088). Without it, the sidecar would cite the project entry in `conditions`. Tick "with schema field" below if you want it.

**G1b. Approvals given in conversation (N43, N44).** New rule in K011:

> **GOV-AUTH-014 · MUST.** When the approver grants an approval in a session, in words that name the tasks or the change, the agent may transcribe it into an approval record. The record names the human as `approver`, states in `conditions` that it was transcribed, by which session, and quotes the approving words. Only the approver sets `expires_at`; if they gave none, the agent asks and records nothing until they answer. A request to do work is not by itself an approval: the agent first states the exact change (AI-LLMSEC-010) and records the approval only after the approver confirms it.

This answers N43: a direct owner request becomes an approval once it is confirmed and transcribed under GOV-AUTH-014 (or recorded in the project register under GOV-AUTH-013). No approval without a record.

**G1c. Where times come from (N55).** Same rule, last sentence, or a Note on GOV-AUTH-004:

> `granted_at` is the time of the approving message, or the system clock when the record is written if the message time is not available, and the record says which. Times are never estimated or reconstructed later.

### G2. Roles, not people (K011; preference; N17, N19, N21)

New rule in K011:

> **GOV-AUTH-015 · SHOULD.** Rules, gates, guards and agent instruction files name roles and the procedure or rule ID that applies (for example "owner approval per the approval register"), not individual people. A project keeps one roles file that maps roles to people. Named people appear only in dated records: approvals, waivers, decision records.

Plus a preference for `~/.claude/CLAUDE.md` (G15): "Agent output (PR titles and bodies, commits, chat, memory notes) names roles and the rule or approval ID behind an action, not individual people."

KB records ("Approved by …", decision log) are dated records and stay as they are.

### G3. IDs allocated on parallel branches (K016; check; N08, N20 and duplicates)

New rule in K016 (traceability):

> **GOV-TRC-007 · MUST.** IDs that a branch allocates (register entries, ADR numbers, approval IDs, migration versions) are unique on the merge target. Before merging, check them against the current main and the other open PRs; on a collision the later branch renumbers and updates every reference. CI runs again on the current base before merge.

**Check (separate checkbox):** new report-only check **CHK-ID-UNIQUE** in `check_outputs.py`: duplicate record IDs across register files, and duplicate version prefixes among migration files in the tree. Cross-PR comparison needs network access to the forge and is not part of this check (left to the merge procedure in the rule).

### G4. Merge discipline (K024; N07, N34)

New rule in K024:

> **CQ-REVIEW-009 · MUST.** Before merging, confirm that every check on the head commit has finished and passed, not only the required ones, and that the required review is recorded. Use the platform's auto-merge only where those checks are required by the platform. Before pushing more commits to a PR, confirm it is still open; work for a merged PR goes to a new PR.

### G5. Diff hygiene check: line endings and file modes (K100; N11, N38 and duplicates)

New report-only check **CHK-DIFF-HYGIENE** in `check_project.py`: for files changed against the base, WARN when the line-ending class changes (`git ls-files --eol`, index vs work tree, or CR bytes added to a file whose committed version has none) and when the file mode changes (`git diff --summary` "mode change"). K100 gains the row (MINOR: new check). No new rule: GOV-PRIN-014 (scope) and GOV-PRIN-003 already cover the obligation.

### G6. Simulations and test modes against production (K045; N14)

New rule in K045:

> **QA-STRAT-011 · MUST.** Agent-run simulations, evals and new test modes target a non-production project. Where only production exists, every write path the run can reach (including end-of-run extraction, notifications and outbound messages) is shown to be stubbed, with evidence, before a new mode runs. A run that wrote to production is an incident (K027).

### G7. Test isolation from the outer git environment (K045; N33)

> **QA-STRAT-012 · MUST.** A test that creates a temporary git repository unsets the variables git sets for hooks (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE` and other `GIT_*` variables) and checks the repository it is about to write to before writing.

### G8. Runs whose script changed mid-run (K012; N35)

> **GOV-EVID-017 · MUST.** Do not edit a script, or a file it sources, while a run of it is in progress. A run during which its script changed is not evidence for either version; rerun it.

### G9. Secrets reached through indirect reads (K054; N26, N48)

New rule in K054 Part A:

> **AI-LLMSEC-014 · MUST.** The secret-file deny (AI-LLMSEC-003) also covers indirect reads. Repository-wide searches exclude secret files (for example a pathspec exclusion for `.env*`). Agents do not read, search or screenshot pages that display secret values, such as a provider console showing a key; a human copies such a value into the secret store. A secret that still reached the context is reported and rotated (GOV-PRIN-017).

### G10. Open redirects (K035; N46)

Amend SEC-CLIENT-001's list (MINOR, list item added):

> - redirect targets taken from input (open redirect), client- and server-side: resolve the URL as the browser does and compare its origin with an allowlist; prefix or text checks are not enough.

### G11. Manual deploy that bypasses a CI gate (K026; N47; related N54, N56)

> **REL-DEPLOY-008 · MUST.** A deploy that bypasses a CI gate needs a waiver (GOV-EXC-001) that names the skipped checks, and a written procedure that stops at the first failed step (each step chained or the script run with fail-on-error), with the rollback plan (REL-DEPLOY-004) recorded before it starts. The checks that were skipped are run afterwards and their outcome is recorded.

### G12. Clarifications (PATCH: notes only, no new obligation except G12c)

- **G12a (N40), Note on GOV-AUTH-001:** "A suite that connects to an already-running local service, such as a test database, sends network requests. It is a dynamic test: it runs only under GOV-AUTH-003, with the user's authorization for that local environment."
- **G12b (N15), Note on CQ-REVIEW-007:** "If the owner directs a reviewer session to fix a finding, that session becomes an author of the change. Its review no longer counts, and the new head needs a fresh independent review (CQ-REVIEW-008)."
- **G12c (N30), K082 step 6 (MINOR, new obligation):** "Where the owner register has its own status list, write the value that the project's recorded mapping gives for the `work_status`; record the mapping once (for example in the discovery report). Never write a value outside the owner's list."
- **G12d (N31), schema description (PATCH):** `common.defs.schema.json` `evidence_ref.kind` gets the description "Reviews are not evidence kinds; record them in the task's `reviewers` and `review_outcome`."

### G13. Adapter and check tooling (tools; K100 rows; N02, N04, N05)

- **N02:** `gen_adapters.py --check` accepts a project CLAUDE.md that only points to AGENTS.md when the AGENTS.md block is current (AI-INSTR-002), instead of reporting it out of date.
- **N04:** the project block gains one sentence: "Collaborators and tools without access to the KB: KB-only duties (loading K010–K013, K088 approvals, K099 T3 reports, tool-call logging) are NOT_APPLICABLE for them (GOV-PRIN-007); the project's own rules apply." The playbook table stays (it is correct on the owner's machine).
- **N05:** CHK-ASVS-LEVEL-RECORDED also looks for `docs/**/threat-model*.md` and checks each one found; N/A only when none exists. K100 row text updated (PATCH).

### G14. Gap register entries (`discovery/gap-register.md`; N28, N37, N41)

- **Open:** "GAP-OPSREVIEW Production operations review: no playbook for a read-only review of live runtime behaviour (call or chat transcripts, logs): privacy handling of real user data read into agent context (PRIV-DATA rules), mapping findings to deployed versions. Two notes, 2026-11-30 and 2026-12-03."
- **Profile backlog:** "2. AWS agent toolkit (global skills and an MCP server; `@latest` pin conflicts with AI-LLMSEC-005; setup writes into instruction files)" and "3. Power BI (Desktop, semantic models, MCP server)".

### G15. Preferences for `~/.claude/CLAUDE.md` (N21, N22, N36)

Under a `## Preferences` heading, exactly this text:

1. (N21) "Agent output (PR titles and bodies, commits, chat, memory notes) names roles and the rule or approval ID behind an action, not individual people."
2. (N22) "Work on repositories that live in WSL from a session running in WSL. Do not use worktrees that Windows git created over `\\wsl.localhost` paths."
3. (N36) "The owner may override a project rule that forbids agents to tag, for one named release, by an explicit instruction in the session; the override is recorded in that release's record."

## 4. Version effect

| Document | Now | After | Why |
|---|---|---|---|
| K011 authority and approval gates | 2.0.0 | 2.1.0 | G1, G2 new rules; G12a note |
| K017 SSOT registry | 1.0.0 | 1.0.1 | G1a row widened |
| K082 implementation and verification | 1.2.1 | 1.3.0 | G1a wording; G12c new step obligation |
| K016 traceability model | 1.0.0 | 1.1.0 | G3 new rule |
| K024 code review | 1.0.0 | 1.1.0 | G4 new rule; G12b note |
| K045 testing and QA | 3.0.0 | 3.1.0 | G6, G7 new rules |
| K012 evidence and verification | 1.0.0 | 1.1.0 | G8 new rule |
| K054 AI, LLM and agent security | 1.0.0 | 1.1.0 | G9 new rule |
| K035 input handling and injection | 1.0.0 | 1.1.0 | G10 list item added |
| K026 release, deployment and rollback | 1.0.1 | 1.1.0 | G11 new rule |
| K100 check catalog | 2.3.3 | 2.4.0 | G3, G5 new checks; G13 row text |
| K088 approval schema | — | MINOR | only if G1a "with schema field" is approved |

Only approved groups are applied; the table shrinks with the decision. Adapters are regenerated and `kb_check.py` must show 0 FAIL.

## 5. Not proposed (deferred or rejected)

- **Single-identity setup (N29, N52, N53), defer.** When agents act through the owner's own forge identity, the platform cannot tell an agent's approval or review from the owner's, so platform-enforced reviews and deploy approvals cannot separate them. Options: (a) a separate machine identity for agents, so the owner's identity is the only approver (cost: account setup); (b) keep one identity and accept the risk on record as a procedural control, with a report-only check that lists merged PRs without a review comment. This is your design choice, so no rule is drafted yet.
- **Duplicate-code detector in the default toolchain (N16), defer.** It reopens D-15 (free default toolchain). jscpd is MIT and free; adding it needs a dependency record (GOV-PRIN-005) and a pilot. Can be its own pack.
- **Output-shrinking hook (N51), defer.** AI-LLMSEC-005 already requires review of hooks; elided output cannot serve as evidence (GOV-EVID-001). The fix is to review or disable the hook in your user settings, outside the KB.
- **N09, N18 rejected** (see section 1).
- **N06:** a local lookup helper that reads ASVS text from a downloaded release CSV without reproducing it in the KB could be a later tooling note.

## Decision

- **G1a, project approval register (GOV-AUTH-013, K017 row, K082 wording):** ☑ Approve ☐ Approve with schema field `owner_ref` ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups"); plain Approve taken, `owner_ref` not added to the schema; the sidecar cites the project entry in `conditions`.
- **G1b, transcribing approvals given in conversation (GOV-AUTH-014):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G1c, source of `granted_at`:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G2, roles not people (GOV-AUTH-015):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G3, unique IDs across parallel branches (GOV-TRC-007):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G3 check, CHK-ID-UNIQUE:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G4, merge discipline (CQ-REVIEW-009):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G5, CHK-DIFF-HYGIENE:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G6, simulations against production (QA-STRAT-011):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G7, git environment in tests (QA-STRAT-012):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G8, scripts edited mid-run (GOV-EVID-017):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G9, secrets through indirect reads (AI-LLMSEC-014):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G10, open redirects (SEC-CLIENT-001):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G11, manual deploy bypassing CI (REL-DEPLOY-008):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G12a–d, clarifications:** ☑ Approve all ☐ Approve some (name them) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G13, adapter and check tooling (N02, N04, N05):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G14, gap register entries:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **G15, preferences 1–3:** ☑ Approve all ☐ Approve some (name them) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
- **Section 5, single-identity setup:** ☐ Option (a) ☐ Option (b) ☑ Leave deferred — *Notes:* "Approve all groups" (2026-12-10) chose no option; left deferred.
- **Covered, duplicate, rejected and flagged notes:** ☑ Agree, move to `processed/` ☐ Discuss — *Notes:* Approved by Karina Vargas Rios on 2026-12-10 (D-71, "Approve all groups").
