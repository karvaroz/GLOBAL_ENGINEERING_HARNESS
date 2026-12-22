# Run cleanup and resource reconciliation, Approval Pack

**Prepared:** 2026-12-22 · **Applies to:** branch `claude/great-driscoll-4d7a78` (from `main` at 96ce69c) · **Decision ID if approved:** D-80 · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-22 as D-80 ("Approve with P5 now"; expires end of today)

The owner pasted (2026-12-22) a proposal for a final "Cleanup & Resource Reconciliation" phase: at the
end of every harness run, remove the temporary worktrees, branches, Docker resources, files and
processes the run created, never the deliverable, unmerged work or shared resources, driven by a
per-run resource manifest, and end with a cleanup report.

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

*Note added at merge:* applied as D-80 on a later `main`, so the version numbers in P1–P3 moved on (K053 1.2.0 → 2.0.0, K082 1.5.0 → 1.6.0, K100 2.7.0 → 2.8.0); see the D-80 entry in the decision log, rows Merge and Deviations.

**How this was checked (2026-12-22):** read K000, K001, K010, K011 (GOV-AUTH-001, -002, -005, -007),
K014 (DoD checklists), K049 (INF-ENV-001…003), K053 AI-ORCH-001…007, K054 AI-LLMSEC-008, -009, -014,
K082 1.4.0 (procedure, outputs, completion criteria), K099 section list, `kb/tools/run_session.py`,
`kb/tools/allowlists/README.md`, D-71…D-75. Searched `kb/` for worktree, Docker, cleanup, teardown,
run ID and manifest. Tool facts in §F.

## What the KB already has

| Proposal item | Already in the KB | Gap |
|---|---|---|
| Throwaway worktree removed after use | K082 verifier step 3 (D-61): outside the project tree, in a location the approval names, removed after the run | Only the verifier's "fails before" worktree; no safety check before removal; nothing for other worktrees, branches or containers |
| Never delete without approval | GOV-AUTH-005 (named approval to remove functionality), GOV-AUTH-007 (no destructive or irreversible operation without explicit approval) | These forbid most of the cleanup unless the approval covers it; nothing says what a run may delete on its own |
| Preserve user work | GOV-PRIN-013 (never overwrite or discard user changes), GOV-PRIN-019 | None |
| Run IDs | K016 `RUN-<date>-<nn>`, but that names a stored test output, not an agent run | No identifier for an agent run that resources can carry |
| Logging of what the run did | AI-LLMSEC-008 (tool-call log), AI-CONDUCT-003 (T3 report lists commands) | No list of resources created, so cleanup would have to guess from names |
| Stop Docker stacks after use | Only in the owner's machine notes (global CLAUDE.md, WSL freezes) | No KB rule |
| Report what was left | GOV-PRIN-020 (report limitations) | No cleanup section in any report template |

The proposal's principle ("clean up everything the harness owns, preserve everything it does not own")
is new to the KB. No existing rule conflicts with it except GOV-AUTH-005 and GOV-AUTH-007, resolved in
P1 below by making the manifest the record of what the run may remove.

## P1. K053 1.0.0 → 2.0.0 (MAJOR: three new MUST rules)

Home: K053, next to AI-ORCH-001…007, because it binds every agent run whatever the playbook, and its
rules already reach every project through the generated AGENTS.md block. All three are Origin: new.

### AI-ORCH-008 · MUST *(proposed)*

Every agent run that creates a resource outside its declared outputs gets a run ID and keeps a resource
manifest from its first such action. The run records each resource in the manifest when it creates it,
before using it: git worktrees and local branches; Docker containers, Compose projects, networks,
volumes and images; temporary files and directories; background processes and the ports they listen on;
temporary databases and fixtures. Each entry names the resource, how it was created, and whether it is
temporary or a deliverable. A resource that existed before the run is never added to the manifest. The
manifest lives outside the repository, with the run's notes, and contains no secret values
(GOV-PRIN-017).

- **Verification:** the run's manifest exists and lists every resource its tool-call log shows it created.
- **Enforceability:** E-STRUCT · **Checks:** CHK-RUN-CLEANUP (P4)

### AI-ORCH-009 · MUST *(proposed)*

At the end of every run, whether it succeeded, failed or was stopped, the run reconciles its manifest
and removes each temporary resource that passes all of these checks:

1. it is in this run's manifest (ownership is never inferred from a name, label or age);
2. no other project, process or run uses it (for example a volume declared `external`, a network another
   container is attached to, a database another stack reads);
3. nothing unique would be lost: a worktree has no uncommitted, untracked or unpushed work; a branch is
   an ancestor of the target branch or of a pushed ref the run recorded; a database or volume holds only
   data the run seeded;
4. it is not the deliverable: the branch or worktree meant for review, merge or hand-over, and the
   evidence the run keeps (runs, logs, reports, screenshots), always stay.

Removal uses the non-forcing form of each command (`git worktree remove` without `--force`,
`git branch -d`, `docker compose -p <run project> down`) and names the resource. A run never uses
global or unscoped cleanup (`docker system prune`, `docker volume prune`, `docker image prune`,
`docker builder prune`, `git clean` outside its own worktree), never deletes a remote branch, and
never removes a resource whose checks it could not complete: it keeps it and reports it. A resource
that passes the checks and was recorded in the manifest at creation is covered by the run's approval
(or, in a read-only phase, by GOV-AUTH-001 as scratch); removing anything else needs the approvals in
GOV-AUTH-005 and GOV-AUTH-007.

- **Verification:** each removal in the cleanup report maps to a manifest entry with all four checks
  recorded; the tool-call log shows no unscoped or forcing cleanup command.
- **Enforceability:** E-JUDG · **Checks:** CHK-RUN-CLEANUP (P4)

### AI-ORCH-010 · MUST *(proposed)*

A run is not finished until it has written a cleanup report (K099 T10) that lists, per resource type,
what it created, removed and kept, with the reason for each kept item, every resource it could not
identify or remove, and the manual steps left for a human. `git worktree prune` is run after removals so
the repository's worktree list matches the disk. A run that ends without the report is reported as
unfinished (GOV-DOD-003).

- **Verification:** the T10 report exists for the run and its counts match the manifest.
- **Enforceability:** E-STRUCT · **Checks:** CHK-RUN-CLEANUP (P4)

**Notes to attach (INFO):**

- *Docker ownership.* Start the run's stacks with a project name from the run ID
  (`docker compose -p h-<run-id> …`): Compose then labels every container, network and volume with
  `com.docker.compose.project=h-<run-id>`, which the run can list and remove by. Resources created with
  `docker run`, `docker network create`, `docker volume create` or `docker build` carry
  `--label com.harness.run-id=<run-id>`. A label shows ownership only together with a manifest entry
  (check 1).
- *Volumes.* `down --volumes` removes named volumes declared in the Compose file and anonymous ones; it
  never removes volumes declared `external`. Add `--volumes` only when every named volume is in the
  manifest as run-only; a database volume a developer reuses between runs is never run-owned.
- *Images.* `--rmi local` removes only the project's locally built images; `--rmi all` also removes
  pulled images other projects may use, so it is not used.
- *Stacks the run did not start* (for example a shared local Supabase stack) are never stopped by
  cleanup, even when the run used them.
- *Worktrees managed by the agent platform* (for example the Claude desktop app's session worktrees)
  belong to the platform, not the run: they are kept and reported, and the platform's own cleanup
  removes them.
- *Ignored files.* `git worktree remove` refuses only tracked changes and untracked files; ignored files
  (for example a local `.env` or build output) do not stop it. Check 3 also lists ignored files
  (`git status --porcelain --ignored`) by path only, without reading their content (AI-LLMSEC-003,
  AI-LLMSEC-014); any path the manifest does not record as created by the run keeps the worktree.
- *Branch merge check.* `git branch -d` checks against the upstream or HEAD, not against the target
  branch, so check 3 uses `git merge-base --is-ancestor <branch> <target>` first.

## P2. K082 1.4.0 → 1.5.0 (MINOR: new step)

1. **Both roles**, new final step **Finalize**: apply AI-ORCH-009 and AI-ORCH-010 even when an earlier
   step failed or the task is BLOCKED; the verifier's throwaway worktree (step 3) is the first entry of
   its manifest.
2. **Approver, before granting**: the approval names the target branch, the deliverable branch, and any
   persistent resource the run may create (a database volume kept for the next run), so the run knows
   what is not temporary.
3. **Outputs** gains the T10 cleanup report (default `docs/reviews/cleanup-<run-id>.md`) and the
   manifest (with the run's notes, outside the repository). Completion criteria gain "T10 written".
4. `run_session.py` usage text and the allowlist README mention the run ID and manifest path (no code
   change in this item; see P5).

## P3. K099: new template T10 (MINOR)

**T10 — Cleanup report.** Header: run ID, playbook, task IDs, approval ID, outcome of the run, target and
deliverable branches. Table with one row per resource type (worktrees, branches, containers, networks,
volumes, images, temporary files, background processes, temporary databases and fixtures): Created,
Removed, Kept, Reason. Then four lists: removed, kept on purpose, could not identify or remove (with the
check that failed), manual steps left. "Not applicable" rows are allowed with a reason (GOV-PRIN-007).

## P4. K100: CHK-RUN-CLEANUP (report-only, new in D-80)

Reads a run's manifest and T10 report: every manifest entry appears in T10; every removal has its four
checks; no T10 removal lacks a manifest entry. Report-only, no checker code in this change (as D-73 did
for its checks).

## P5. Optional, later batch: `kb/tools/run_cleanup.py`

A standard-library script that takes `--manifest`, does the AI-ORCH-009 checks deterministically
(git and `docker` CLI read commands), removes only what passes, writes T10, and supports `--dry-run`.
`run_session.py` would create the run ID and manifest, pass both to the session, and call
`run_cleanup.py --dry-run` after the session exits for any reason, so a crashed session still gets a
report. The script makes the "finally" property real; without it, a session that dies before its last
step leaves no report. It would be a new tool under GOV-PRIN-004 (own tests, its own approval), so it is
proposed separately.

## Not adopted

| Item | Why |
|---|---|
| Remove worktrees once work is "otherwise saved" | Too vague to check; replaced by check 3 (committed and an ancestor of the target or a recorded pushed ref) |
| Cleanup decides ownership from resource names when the manifest is missing | The proposal itself says the manifest is the source of truth; without it the run keeps everything and reports it (AI-ORCH-009 check 1) |
| A dedicated "Final phase" playbook | A playbook is chosen per stage; cleanup ends every stage, so it is a K053 rule cited from K082, not a twelfth playbook |
| `docker system prune` or a shared build-cache clean, even scoped by time | Removes resources of other projects (the proposal forbids it too) |

## §F. Tool facts used (checked 2026-12-22)

- `git worktree remove`: "Only clean worktrees (no untracked files and no modification in tracked
  files) can be removed … The main worktree cannot be removed" (`man git-worktree`, git 2.43.0).
- `git branch -d`: "The branch must be fully merged in its upstream branch, or in HEAD if no upstream
  was set" (`man git-branch`, git 2.43.0).
- Docker Compose (`docker/compose` repository docs and source, via Context7): `down` removes the
  project's containers and networks; "Networks and volumes defined as external are never removed";
  `--volumes` removes named volumes declared in the file and anonymous volumes; `--rmi local` removes
  only images without a custom tag; every project resource carries the label
  `com.docker.compose.project`; `-p` sets the project name and takes precedence over
  `COMPOSE_PROJECT_NAME` and the file's `name:`.

Not verified: behaviour on Docker versions other than current upstream Compose v2; how the Claude
desktop app records the worktrees it manages.

## Decisions for you

- **D1:** approve P1–P4 (or name the parts to drop). P1 adds three MUST rules (K053 MAJOR).
- **D2:** P5: build `run_cleanup.py` now as a second batch, or later.
- **Expiry:** the approval needs an expiry you set (GOV-AUTH-014).
