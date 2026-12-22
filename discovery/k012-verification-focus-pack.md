# GOV-EVID-018 Verification Line Aligned with K013 OUT_OF_SCOPE — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("Draft the pack"), following the D-94 independent review (non-blocking comment N1) · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. The D-94 independent review (N1) found the gap; this session confirmed the line reads as quoted below. No trial ran.

## 1. The problem

- D-93 lets an OUT_OF_SCOPE candidate cite either a scope exclusion or the declared focus it falls outside (K013, classification-vocabularies.md:141), and D-94 aligned K099 T11 with it.
- GOV-EVID-018's Verification line (evidence-and-verification-model.md:188) still says "each not-assessed entry names the scope exclusion or the receiving playbook". A verifier reading only K012 would reject a valid entry that cites the declared focus.
- The rule text itself ("out of scope (GOV-PRIN-014)") already covers both cases; only the Verification line is narrow.
- The line is not in the generated adapters (they quote rule bodies only), so `dist/adapters` does not change.

## 2. Proposed edit

### G1 — K012 GOV-EVID-018 Verification line

At evidence-and-verification-model.md:188, replace "names the scope exclusion or the receiving playbook" with "names the scope exclusion, the declared focus it falls outside, or the receiving playbook". The line's end then reads:

> … each not-assessed entry names the scope exclusion, the declared focus it falls outside, or the receiving playbook.

Nothing else changes. The rule text, grade and Notes stay as they are.

## 3. Version effect

- evidence-and-verification-model.md (K012): 2.0.1 → **2.0.2 (PATCH)**. A Verification-line correction that matches K013 (D-93) and changes no obligation (kb-conventions.md §2.1: "wording, Notes, references and corrections that change no obligation").
- `last_reviewed` stays 2026-12-22.

## Decision

### G1 — GOV-EVID-018 Verification line aligned with K013

☑ Approve ☐ Reject

*Notes:* "Approve, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
