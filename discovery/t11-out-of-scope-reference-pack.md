# K099 T11 Reference Column Aligned with K013 OUT_OF_SCOPE — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("Draft the pack"), following the D-93 independent review (non-blocking comment N1) · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. The D-93 independent review (N1) found the two texts reading differently; no trial ran.

## 1. The problem

- D-93 widened K013 `candidate_outcome` OUT_OF_SCOPE: its reference is now "the exclusion, or the declared focus the candidate falls outside" (classification-vocabularies.md:141).
- K099 T11's Reference column still lists only "scope exclusion" for that outcome (report-templates.md:125).
- The column says "(K013)", so K013 governs and nothing is broken. But an agent reading only the template would think a candidate outside K075's `focus_areas` has no valid reference.

## 2. Proposed edit

### G1 — K099 T11: Reference column

At report-templates.md:125, replace "scope exclusion" with "scope exclusion or declared focus". The row then reads:

> | Reference | What the outcome requires (K013): finding ID; control, location and path evidence; scope exclusion or declared focus; or receiving playbook |

Nothing else changes.

## 3. Version effect

- report-templates.md (K099): 1.3.1 → **1.3.2 (PATCH)**. The change aligns the wording with K013 (D-93) and changes no obligation.
- `last_reviewed` stays 2026-12-22.

## Decision

### G1 — K099 T11 Reference column aligned with K013

☑ Approve ☐ Reject

*Notes:* "Approve, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
