# Approval pack: routing follow-ups (after D-109)

**Prepared:** 2026-12-24 · **Applies to:** `main` at de646a6 · **Decision ID if approved:** the next free one at merge (`D-NEXT`) · **Approver:** the KB maintainer (owner approval per the approval register) · **Status:** G1 to G3 approved on 2026-12-24 ("Approve all, today"), expires 23:59 local

**Evidence basis (AI-INSTR-004): `reported`** for every group, from reading the files in session. No trial ran.

| Group | Problem | Change | Recommendation |
|---|---|---|---|
| G1 | The session-start message still tells sessions to pick a playbook from the table | Point it to the router | Approve |
| G2 | K084's row for single-subject audits omits functionality, which K071 covers (area D) | Add it | Approve |
| G3 | Two decisions assume that the installed rules wait for a manual step; a hook refreshes them at every session start | Correct the record | Approve |

## G1. Session-start message

**File:** `~/.claude/engineering-harness-session.md`. It is machine configuration and not in this repository. A `SessionStart` hook prints it in every session.

**Why:** step 2 sends the agent straight to the playbook table, while AI-ORCH-011 and the installed `AGENTS.md` say to route with K084 first. Step 3 asks for the playbook, stage and approval, not for the route. The routing trials ran without this message, so its effect beside the new rules is unknown.

**Now (steps 2 and 3):**

```text
2. Pick the playbook for the current stage from the "Playbooks" table in ~/.claude/engineering-harness/AGENTS.md
   and read it with the transitive closure of its `depends_on` list.
3. In your first reply, state in one line: the playbook, the stage (GOV-AUTH-010) and the approval ID you work under,
   or "none: read-only" when no approval exists.
```

**Proposed (steps 2 and 3):**

```text
2. Route the request yourself with K084 (/home/karinavargasrios/code/personal/GLOBAL_ENGINEERING_HARNESS/kb/05-playbooks/work-routing.md, AI-ORCH-011). Then load the
   playbook of the current stage with the transitive closure of its `depends_on` list, and the documents K084 lists for
   each facet the work touches. Load a later stage's playbook when that stage starts.
3. In your first reply, state the route in one line (K084 step 4): the track, the facets, the playbooks, the stage (GOV-AUTH-010)
   and the approval ID you work under, or "read-only" when no approval exists. A question that changes nothing (ANSWER) needs no route line.
```

Steps 1, 4 and 5, the introduction and the last line stay as they are. To apply it: back up the file in `~/.claude/backups/`, replace the two steps, and compare the result with this text. To undo it: restore the backup.

## G2. K084, ASSESS table

**File:** `kb/05-playbooks/work-routing.md`

- **Now:** `| An audit of one subject with no row here (code quality, data, tests, delivery, frontend, documentation) | K071, limited with `focus_areas` |`
- **Proposed:** `| An audit of one subject with no row here (code quality, data, functionality or business logic, tests, delivery, frontend, documentation) | K071, limited with `focus_areas` |`

**Why:** without it, "audit our business logic" can be read as "Any other investigation", which loads K070 only (review comment Y1 on 78581ab).

**Version:** K084 1.0.0 → 1.0.1. The row already covers any single subject without a row of its own; the list only gives examples, so no obligation changes.

**Tested:** with the row applied to a working copy, `kb_check.py` shows 28 pass, 0 fail, 1 warn; the edit was then reverted.

## G3. When the installed rules change

**File:** `discovery/decision-log.md`, one row added to this pack's own entry. Earlier entries stay as written.

**Proposed row:** "Correction to D-107 and D-109: both treat regenerating the installed global `AGENTS.md` as a separate step after the merge. A `SessionStart` hook in the owner's user settings regenerates it from the main checkout whenever a session starts, so it changes at the first session start after that checkout is updated, if the generator succeeds. An order such as 'trial first, then regenerate' therefore does not hold; a trial that must come first has to run before the merge."

**Alternative, not recommended:** remove the generator from the hook, so that the installed rules change only by hand. They would then go stale unnoticed.

## Not covered

- D-107's own trial (its G5) has no recorded decision on repository, limit or model.
- Whether agents follow the new message: no trial is proposed for changes this small.

## Decision

**G1 (session-start message, outside the repository):** ☑ Approve ☐ Reject

**G2 (K084 row):** ☑ Approve ☐ Reject

**G3 (record correction):** ☑ Approve ☐ Reject

**Expiry (GOV-AUTH-014):** 2026-12-24 23:59 local; "Approve all, today", in answer to "Do you approve G1 to G3, until 23:59 today?" · The full path in G1 and the timing in G3 were reworded after the review and approved the same day ("Approve both", until 23:59) · Push and merge approved the same day ("Push and merge").
