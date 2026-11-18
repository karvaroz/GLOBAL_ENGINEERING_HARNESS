# Pilot 4 Follow-ups — Approval Pack

**Prepared:** 2026-11-18 · **Source:** `pilot-4-report.md` · **Decision ID if approved:** D-61 · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-18 (decision-log D-61) and applied

Pilot 4 proposes 6 changes. Nothing is applied in `kb/` yet, except the `--settings` option in `run_session.py`, which stage B needed and which was committed during the pilot (`2f20341`). After you decide, the approved items are made, a full rebuild must reproduce `kb/`, and all KB checks must pass.

## Summary

| # | Change | From | Where | Version effect |
|---|---|---|---|---|
| B1 | Approver checklist names test-case records; verifier "fails before" method and what it needs | Detours 1 and 2 | K082 | K082 1.0.0 → 1.1.0 (text in an existing section; no new rule) |
| B2 | Session tooling: allowlist template per K082 role; `default` permission mode by default; a throwaway-directory option; prompts state how tests stay offline | Stage A–B denials, detour 2 | `run_session.py`, K082 note | Tool change; K082 note (PATCH, folded into B1) |
| B3 | Identity fields: CHK-VERIFIER-INDEPENDENT warns when singular and list fields disagree | Session 7 | `check_outputs.py`, K100 | K100 PATCH |
| B4 | K071 cites ASVS as `v5.0.0-` IDs in finding records | CHK-SECREQ-ASVS-REF WARN ×6 | K071 | K071 PATCH |
| B5 | K100 records the Q2 counts; no mode changes | Stage C | K100 | Folded into B3 |
| B6 | One more K082 run with B1–B2 in place, to close Q5 | Q5 open | Next pilot | — |

---

## B1 — K082 approver checklist and the verifier's "fails before"

- **Approver checklist** (K082 "Approver"): for a SECURITY_FIX or BUGFIX task, the approval also names the **test-case records** (K092) the task will create under `docs/registers/test-cases/` (or the project's own location), and the run files under `docs/test-runs/`.
- **Verifier step "fails before"**: state the method: a throwaway worktree of the commit before the fix, **outside the project tree**, with the project's dependencies available (installed, or linked from the worktree when the dependency files are unchanged), the new tests copied in, and only the test command run there; then the throwaway worktree is removed. A test file that fails to load is not a "fails before". The approval names the throwaway location and the commands.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-61, "approve all recommended").

## B2 — Session tooling

- `run_session.py`:
  - default `--permission-mode default` instead of `acceptEdits` (acceptEdits also auto-accepts edits inside the KB folder passed with `--add-dir`);
  - a `--scratch-dir DIR` option that creates an empty directory, passes it with `--add-dir`, and reports whether it was left empty;
  - the clock line it appends already covers times; add one line on how tests are kept offline when the caller says so (`--offline-note TEXT`).
- `kb/tools/allowlists/k082-implementer.txt` and `k082-verifier.txt`: the allowlists that worked in pilot 4 (single-command forms; no `git -C`, no `cd &&`; `git worktree add/remove` for the verifier), referenced from K082's note.
- The per-session `--settings` option (already committed) is documented in the same note: use it when a user-level hook rewrites commands.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-61, "approve all recommended").

## B3 — Identity fields

CHK-VERIFIER-INDEPENDENT reads `authors` / `reviewers` and the old singular fields. Proposed: WARN when a record has both and they disagree (session 7 added singular fields next to the lists). No schema change.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-61, "approve all recommended").

## B4 — K071 ASVS IDs

K071's finding output cites ASVS in the official `v5.0.0-<chapter>.<section>.<requirement>` form (D-60), or the chapter name in the text, never a bare `V12` in `security.asvs_5_0`. A PATCH to K071's step text; K090 is unchanged (D-60 D5).

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-61, "approve all recommended").

## B5 — K100 counts (no mode change)

| Check | Pilot 4 (suggested triage) | Mode |
|---|---|---|
| CHK-DEPS-VULN | 2 TP | Report-only (needs your triage and a second repository) |
| CHK-LICENSE | 1 TP | Report-only (its condition asks for two real runs; this is the first with a true positive) |
| CHK-SAST-NEW | 0 TP, 2 FP, 2 UNCLEAR | Report-only |
| CHK-SECRETS-TREE / -HISTORY | 0 | Report-only |
| Five K082 output checks | PASS as kept, but with 2 detours | Report-only (Q5 open) |
| CHK-VERIFIER-INDEPENDENT | Runner identities 7 of 7; records carry labels only | Report-only |

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-61, "approve all recommended").

## B6 — Next K082 run

After B1–B2: one more approved task on the same repository (for example one of the stage-A tasks the pilot suggested), with the allowlist templates and the scratch-directory option, to test "no detours" (Q5). Needs your task approval at the time.

**Decision:** ☑ Plan it ☐ Not now — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-61, "approve all recommended").

## Not proposed

- **The project's findings and the stage C triage:** yours to decide, in the private notes (`stage-c-triage.md`).
- **Merging the pilot branch:** outside the pilot (O10). The branch holds the fix, the KB adapters and the audit records.
