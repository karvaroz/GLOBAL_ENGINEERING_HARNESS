# Legal Rules: Closing the Wiring Gaps (Approval Pack)

**Prepared:** 2026-12-29 · **Applies to:** `main` at 6d6e48b (D-116) · **Input:** the owner's question whether the D-116 rules are connected and automatic, and "Propose the fixes" · **Decision ID if approved:** D-NEXT, assigned at merge (GOV-TRC-007) · **Approver:** the KB maintainer · **Outcome:** G1 to G3 approved on 2026-12-29 ("Approve all, merge"), expires 2026-12-29 23:59 local; merge to local `main` after an approving review; no push

Nothing in `kb/` or the root `README.md` had changed when this pack was prepared. The request for this pack is not an approval of its edits (GOV-AUTH-014).

## 1. Summary

D-116 connected the legal rules to routing, audits, design, implementation, incidents and the release gate. Reading the files shows five places where they can still be missed:

| # | Gap | Evidence |
|---|---|---|
| 1 | A change routed only as `personal-data` does not load K056, which holds the obligations register that PRIV-DATA-007 relies on | K084 Facets table |
| 2 | The setup playbook maps "each standard (K030–K055)" to a project, so K056 is skipped | K080 stage B |
| 3 | A project that already uses the harness is never told that it has no obligations register | K080 stage D creates registers only at adoption |
| 4 | Entries have a next review date, but nothing reports one that has passed | LEGAL-OBL-001; no check reads it |
| 5 | No automated check covers any of the D-116 rules | K056, "Checks: —" on every rule |

| Group | Change | Closes | Recommended |
|---|---|---|---|
| G1 | Two corrections to the routing and setup playbooks | 1, 2 | Approve |
| G2 | One discovery step: report a missing register or an overdue review | 3, 4 | Approve |
| G3 | A standard layout for the register, and one report-only check that reads it | 4, 5 | Approve |

No rule is added, removed or reworded. The count stays at 493.

## 2. G1: routing and setup

| Document | Now | Becomes |
|---|---|---|
| K084 (4.0.0 → 5.0.0), facet `personal-data` | K050, K036 | K050, K036, K056; also K115 for Colombia |
| K080 (3.0.0 → 4.0.0), stage B | "For each standard (K030–K055)" | "For each standard (every document in `kb/03-standards/`)" |

Naming the folder instead of a range means that the next new standard cannot be skipped the same way. `kb/tools/build/gen_w3_playbooks.py` holds the old text; it is a historical generator and stays as it is.

## 3. G2: discovery

K070 (3.0.0 → 4.0.0) gets a new step 5. "Reuse findings" becomes step 6.

> 5. **Legal obligations register.** At any depth, look for the project's obligations register (LEGAL-OBL-001). Report it when there is none, or when an entry's next review date has passed, and propose one task for the owners to create or review it. When an open task or a recorded owner decision already covers this, cite it instead of proposing another. This does not stop the current request unless LEGAL-OBL-003 blocks what the request changes.

The completion criteria and the skill block get: "The state of the obligations register is reported". The step list in the skill block gets "Legal obligations register" before "Reuse findings".

**Effect:** the ASSESS, DESIGN_FIRST and STANDARD tracks run K070, so an existing project gets the reminder on its next request of that kind. LIGHT edits, questions and incidents do not get it.

## 4. G3: register layout and check

### Layout

K056 (1.0.0 → 1.1.0) gets a section "Register layout" after "Purpose":

> The default register, `docs/registers/legal-obligations.md`, has a "Facts" section and one obligations table with these columns:
>
> | ID | Obligation | Source | Requirement | Status | Decided by | Decided on | Control | Evidence | Next review |
> |---|---|---|---|---|---|---|---|---|---|
>
> Status is PROPOSED, APPLIES or DOES_NOT_APPLY. Only an entry decided by the owners or their counsel leaves PROPOSED. Dates are YYYY-MM-DD.
>
> A register that holds only the facts has, in place of the table, the line "No obligation applies. Confirmed by: *name or role*. Date: YYYY-MM-DD. Next review: YYYY-MM-DD."
>
> A project with its own register keeps its format (GOV-SSOT-002); the check then reports that it could not read it.

It stays one Markdown file, as D-116 approved, because owners and counsel read and edit it. It has no record schema, so DOC-ENG-007 does not ask for one JSON file per entry.

### Check

`CHK-LEGAL-REGISTER` in `kb/tools/check_outputs.py`, for LEGAL-OBL-001. A new option, `--legal-register PATH`, names a register kept elsewhere.

| Situation | Result |
|---|---|
| No register at the default or given path | WARN: LEGAL-OBL-001 asks for one |
| The file has neither the table nor the confirmation line | WARN: could not be read, review by hand |
| An entry with status APPLIES or DOES_NOT_APPLY has no "Decided by" or no valid "Decided on" date | FAIL |
| The confirmation line has no name or no valid date | FAIL |
| A status outside the three values | FAIL |
| An entry with status APPLIES has no "Source" | FAIL |
| A next review date is missing or has passed, for APPLIES, DOES_NOT_APPLY or the confirmation line | WARN |
| Entries still PROPOSED | Counted in the message; no failure |
| Otherwise | PASS: "the register is complete and current; this says nothing about legal compliance" |

- **Mode:** report-only (CICD-PIPE-005). It does not fail `--strict`. It becomes a candidate for blocking after a pilot.
- **Self-test:** a good register, a good facts-only register, and one planted fault for each FAIL and WARN row.
- **What it cannot see:** whether an obligation is missing from the list, whether the decision was right, or whether a control works.
- **Records:** K100 (2.16.0 → 2.17.0) lists it, the LEGAL-OBL-001 "Checks" line names it, and section 11 of `README.md` adds it to the report-only list.

## 5. Files that change

| Group | Files |
|---|---|
| G1 | `kb/05-playbooks/work-routing.md`, `kb/05-playbooks/framework-bootstrap.md` |
| G2 | `kb/05-playbooks/project-discovery.md` |
| G3 | `kb/03-standards/legal-and-regulatory-compliance.md`, `kb/tools/check_outputs.py`, `kb/07-checks/check-catalog.md`, `README.md` |
| All | `discovery/decision-log.md` (new entry; the D-116 status row is corrected from "not pushed" to "pushed 2026-12-29, KB check passed"), this pack |

K070, K080 and K084 take a MAJOR step because a mandatory playbook step is widened (K001 §2.1, D-88). K056 and K100 take a MINOR step. `dist/adapters/` is regenerated only if its check asks for it.

## 6. Not proposed

- **A scheduled reminder.** The check runs when someone runs it or when the project's CI does. A project that nobody touches gets no reminder. A scheduled CI job would have to be set up in each project, and a WARN notifies nobody, so it would look like a safeguard without being one.
- **Checks that search code** for trackers, consent forms or policy texts. They were rejected in the D-116 pack: many false results, and a green check would suggest compliance.
- **Blocking mode.** Not before a pilot.

## 7. Evidence and limits (AI-INSTR-004)

- **Basis:** `observed` for gaps 1, 2 and 5, read in the KB files; `reported` for the harm they cause. No trial ran, so the effect on agents is unproven.
- **Cost:** gap 1 adds one document to every change that touches personal data, and G2 adds one lookup to every discovery.
- **Order:** trying area K on one real project would show whether the layout in G3 suits a real register. G1 and G2 do not depend on that.

## 8. After approval

Apply the approved groups on this branch, run `kb_check.py` and the self-tests, then have a separate session review it (CQ-REVIEW-007). Merging and pushing need their own approval.

**Approval requested:** groups G1 to G3, or a subset, with an expiry date.

**Decision G1 (routing and setup):** ☑ Approve ☐ Reject — *Notes:* "Approve all, merge", 2026-12-29 (D-NEXT)

**Decision G2 (discovery step):** ☑ Approve ☐ Reject — *Notes:* "Approve all, merge", 2026-12-29 (D-NEXT)

**Decision G3 (register layout and check):** ☑ Approve ☐ Reject — *Notes:* "Approve all, merge", 2026-12-29 (D-NEXT)

## Addendum: G4, three improvements after the independent review

**Prepared:** 2026-12-29, after the review of b91453a. **Outcome:** approved on 2026-12-29 as single use and applied; merge to local `main` after an approving recheck; no push. The code fixes from the same review are within G3 and are listed in the decision log.

| # | Target | Change | Why |
|---|---|---|---|
| N4 | CHK-LEGAL-REGISTER | WARN when the register has no "Facts" section, or an entry with status APPLIES has an empty Control or Evidence cell. The PASS message becomes "every decided entry says who and when, and no review is overdue; this says nothing about legal compliance" | "Complete and current" says more than the check verifies, and LEGAL-OBL-001 requires the facts, the control and the evidence |
| N7 | K070 step 5 | Add: "Read K056 when a register exists or a legal gap is found." | The step refers to LEGAL-OBL-003, whose table is only in K056 |
| N8 | K099 T1, item 16 | Add the state of the obligations register | K070 now requires it to be reported, and the report template has no place for it |

**Files:** `kb/tools/check_outputs.py`, `kb/07-checks/check-catalog.md`, `kb/05-playbooks/project-discovery.md`, `kb/06-schemas/report-templates.md`, the decision log and this pack.

**Evidence basis (AI-INSTR-004):** `reported` (independent review). No trial ran.

**Decision G4 (N4, N7 and N8):** ☑ Approve ☐ Reject — *Notes:* "Approve G4, apply it, recheck, then merge", 2026-12-29 (D-NEXT)
