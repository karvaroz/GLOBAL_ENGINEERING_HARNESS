# Pilot 3 Follow-ups — Approval Pack

**Prepared:** 2026-11-18 · **Source:** `pilot-3-report.md` · **Decision ID if approved:** D-49 · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-18 (decision-log D-49)

Pilot 3 proposes 10 changes. **Nothing is drafted in `kb/` yet.** After you decide, the approved items are made in the generators or documents. A full rebuild must reproduce `kb/`, `kb_check.py` must pass, and the adapters are regenerated where rules change.

## Summary

| # | Change | From | Where | Proposed |
|---|---|---|---|---|
| A1 | BLOCKED in K082: outcomes for both roles, how to leave BLOCKED, a step for problems found outside the task, completion criteria by role | Sessions 4–6 | K082, K013 GOV-VOC-005 | Amend (rule text) |
| A2 | What an approval for a security fix must cover | Sessions 3–5 | K011 (GOV-AUTH-004 note), K082, K014 | Amend |
| A3 | Schema: author and reviewer lists, review and verification outcomes, DoD item status with waiver link, `amends` on approvals, `commit` evidence kind | Sessions 3–6 | K091, K088, common.defs, K014 | Fix |
| A4 | Checks: tree secret scan in git mode; project secret-scanner config; harness-only default scope; identity lists; BLOCKED tasks with waivers | Stage C, sessions 2–6 | `check_outputs.py`, K100 | Fix |
| A5 | Generated `AGENTS.md` block passes formatters | Stage C, session 1 | `gen_adapters.py` | Fix |
| A6 | Session runner: records identity, times, cost and the final report automatically (D-48 planned work) | All sessions | new `kb/tools/run_session.py`, AI-LLMSEC-008 note | Build |
| A7 | K071 and K075 fixes | Sessions 1–2 | K071, K075, K090 schema, K013 | Fix |
| A8 | A project's own agent rules that conflict with read-only phases | Sessions 1, 2, 3, 5 | K011 GOV-AUTH-001 | Option a or b |
| A9 | Supabase / PostgreSQL profile (K060) moves from deferred to next | Session 1 | Roadmap | Approve |
| A10 | Check catalog updates from pilot 3 | Stage C | K100 | Record |

---

## A1 — BLOCKED in K082 (rule text, applied after approval)

- **GOV-VOC-005:** a BLOCKED task returns to the state it was in when it was blocked once the blocker is resolved (an amended approval, a waiver, or the dependency done), and the resolution is recorded.
- **K082 implementer:** if a Definition of Done item cannot be met within the approval, set BLOCKED with the item and the reason named, instead of IN_REVIEW, and report it.
- **K082 verifier:** add a third outcome. If the code passes but a DoD item is blocked by the approval's scope, set BLOCKED and name what would unblock it.
- **K082, new step for both roles:** if a problem is found outside the task, record it as a finding candidate in the report (and as a finding record where the approval allows), and never fix it within the task.
- **K082 completion criteria:** split them by role.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A2 — What an approval for a security fix must cover

Add to K082 (an "Approver" checklist before granting) and as a note on GOV-AUTH-004. For a SECURITY_FIX or BUGFIX task, the approval should name:
- the code and test files;
- the owner-register entry for the task and its findings, and the finding records (K014 security-fix row);
- the project's running-state file, if the project's own rules require updating it;
- the build and static checks the Definition of Done needs, and whether they may reach the network.

Without these, the first approval cannot reach VERIFIED, as pilot 3 showed.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A3 — Schema fixes

1. **Task (K091):**
   - add `authors` and `reviewers` as lists of identities (the single fields stay for existing records);
   - add `review_outcome` (APPROVE, CHANGES_REQUESTED) and `verification_outcome` (VERIFIED, BLOCKED, CHANGES_REQUESTED).
2. **Task `dod` items:** replace `met: boolean` with `status` (MET, NOT_MET, WAIVED, NOT_APPLICABLE), plus `waiver_id` when WAIVED and a justification when NOT_APPLICABLE. Correct K014's "planned, not yet added" text.
3. **Approval (K088):** add an optional `amends` (the APR ID it amends). A task's `approval_id` names the latest one.
4. **Evidence kinds:** add `commit` (ref = commit hash).

Each change comes with fixtures and checker updates.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A4 — Check fixes

- **CHK-SECRETS-TREE:** scan tracked files in git mode, so the project's ignore file applies. The 10 false positives in pilot 3 were all suppressed entries re-reported by a directory scan.
- **`check_outputs.py` CHK-NO-SECRETS-IN-OUTPUTS:** use the project's secret-scanner config when it has one. Default `--outputs` to the harness paths (`docs/registers`, `docs/test-runs`, and reports the records reference), not all of `docs/`.
- **CHK-VERIFIER-INDEPENDENT:** compare identity lists (`authors` / `reviewers`); fail if any reviewer is an author.
- **CHK-APPROVAL-REF and CHK-RTM-COMPLETE:** also check BLOCKED tasks, and accept a waiver for a named DoD item.
- **CHK-DIFF-IN-SCOPE:** compare only commits made under the task's approval, so other sessions' uncommitted edits are not flagged.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A5 — Generated `AGENTS.md` passes formatters

Wrap the generated block in formatter-ignore markers (`<!-- prettier-ignore-start -->` … `<!-- prettier-ignore-end -->`) inside the existing BEGIN / END markers, and keep its own output stable. Pilot 3's only formatter failure was this block.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A6 — Session runner (D-48 planned work)

A small `kb/tools/run_session.py` that:
- starts a headless `claude -p` session in a given worktree with a given prompt and tool allowlist;
- records a session record: CLI `session_id`, start and end times from the clock, cost, turns and permission denials;
- extracts the session's final report from its transcript when the JSON result holds only a wake-up message;
- writes everything to a notes folder outside the repository.

Then:
- K082 tells sessions to take times from the runner or the clock, never estimates (note on AI-LLMSEC-008).
- CHK-VERIFIER-INDEPENDENT can compare recorded session IDs, which removes the reason it stays report-only.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A7 — K071 and K075 fixes

1. **K071:** add K110 to Required context. Make Required context, `depends_on` and the skill block agree; extend CHK-KB-PLAYBOOK-CONSISTENCY to require it.
2. **K075:**
   - the same context alignment;
   - the skill outputs drop the trace-link schema, since trace links are T5 rows;
   - step 1's inline additions to the discovery report become an allowed action;
   - step 3 records corrections in the sidecar's validation block and leaves the owner entry with a pointer to them.
3. **K090 `review_validation`:** add fields for the eight AI-VERIFY-002 answers, corrections and the validator identity.
4. **K013 `validation_status`:** guidance for a finding whose repository part is confirmed and whose hosted part is unverifiable (PARTIALLY_CONFIRMED, with the unverifiable part named). A NEW label for K075's own findings in T5. An accepted risk keeps its severity.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A8 — A project's own agent rules vs read-only phases

The project's agent rules require updating its running-state file after every unit of work and running a quality-gate skill. GOV-AUTH-001 allows neither in a read-only phase.

**Options:**
- **a (recommended):** GOV-AUTH-001 allows appending one dated entry to a running-state file that the project's own agent instructions require; nothing else from those instructions overrides the KB tiers. The project's quality gates run only when an approval names them.
- **b:** no change. Sessions skip such project rules in read-only phases and record that as a limitation.

**Decision:** ☑ a ☐ b ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A9 — Supabase / PostgreSQL profile next

Pilot 3's stack had no profile apart from K062. Three backlog items already wait for K060: Edge Function auth, storage bucket policies, database grants. Pilot 3 adds RPC concurrency and idempotency guards, and row-level security probes.

**Proposed:** move K060 from deferred to the next profile to write, with an approval pack like K063's.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## A10 — Check catalog (K100)

| Check | Proposed condition |
|---|---|
| CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF, CHK-OWNER-REF | Passed once on real records as kept (pilot 3). Blocking after one more K082 run without detours, after A3–A4 |
| CHK-VERIFIER-INDEPENDENT | Blocking after A6 records session IDs and A4 compares lists |
| CHK-SECRETS-TREE | Redesigned (A4); re-pilot |
| CHK-NO-PROD-AUTODEPLOY | Definition: production deployment from a branch through the hosting provider's Git integration counts, unless a required, enforced gate exists. W6's 0 is recorded as a probable false negative |
| CHK-SECRETS-HISTORY, CHK-DEPS-VULN, CHK-SAST-NEW | Still need a less mature repository (Q2) |
| CHK-LINT-FORMAT-TYPES | The pilot 3 FP was harness-caused (A5) |

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all recommended").

## Not proposed

- **Project items:** the framework vulnerability that breaks the build, the 57 findings, and merging the pilot commits. These are for the project's team, not the KB.
- **Q2:** a less mature repository is still needed. That is pilot setup, not a KB change.
