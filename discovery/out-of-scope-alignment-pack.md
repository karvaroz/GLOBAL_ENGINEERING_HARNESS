# OUT_OF_SCOPE: One Meaning in `candidate_outcome` and K075 — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the OUT_OF_SCOPE mismatch with K075"), following the open item left after D-89 and D-91 · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. Found by reading the two definitions side by side in this session; no trial ran.

## 1. The problem

The value OUT_OF_SCOPE appears in two K013 vocabularies, with different meanings:

| Vocabulary | Where | Meaning today | Reference |
|---|---|---|---|
| `validation_status` (D-47) | classification-vocabularies.md:129 | "Not assessed: excluded, or in neither `focus_areas` nor `exclusions` (K075)." | — |
| `candidate_outcome` (D-89) | classification-vocabularies.md:141 | "Excluded by the assessment's declared scope (GOV-PRIN-014)" | "The scope exclusion" |

- K075 step 1 (review-validation.md:84) assesses only the `focus_areas` and lists anything in neither `focus_areas` nor `exclusions` as OUT_OF_SCOPE.
- K075 also routes a tool's `refuted`, `not-security` or `rejected` candidates to FALSE_POSITIVE or OUT_OF_SCOPE (review-validation.md:101), and GOV-EVID-018 applies to those candidates.
- So a candidate that falls outside K075's focus has no exclusion to cite. Under the `candidate_outcome` reference column it cannot be recorded, although K075 tells the agent to record it as OUT_OF_SCOPE.
- K074 uses only declared exclusions (dead-code-and-wiring-audit.md:145), so it fits either reading.

GOV-EVID-018 itself says "not assessed here: out of scope (GOV-PRIN-014)". GOV-PRIN-014 covers "the declared scope and exclusions of a task", and a declared focus is part of that scope. The narrow wording is in K013 only.

## 2. Proposed edit

### G1 — K013: widen the `candidate_outcome` OUT_OF_SCOPE row to K075's meaning

In "Candidate outcome (GOV-EVID-018) — D-89", replace the OUT_OF_SCOPE row:

> | OUT_OF_SCOPE | Not assessed: excluded by the assessment's declared scope, or outside the focus it declares (for K075, in neither `focus_areas` nor `exclusions`) (GOV-PRIN-014). Same meaning as `validation_status` OUT_OF_SCOPE. | The exclusion, or the declared focus the candidate falls outside |

Nothing else changes:

- `vocabularies.json` and `common.defs.schema.json` hold values only; the value set is unchanged.
- K075 keeps its wording; K074's text already names its exclusion as the reference.
- GOV-EVID-018 (K012) already covers both cases through GOV-PRIN-014.

## 3. Alternative not proposed

Narrow K075 instead: give "outside the focus" its own value (for example NOT_ASSESSED) in `validation_status`. Rejected because it changes K075's procedure, the `validation_status` enum in vocabularies.json and common.defs.schema.json, and every existing T5 matrix that uses OUT_OF_SCOPE that way, to fix a wording gap in a table added on 2026-12-22.

## 4. Version effect

- classification-vocabularies.md (K013): 2.1.0 → **2.1.1 (PATCH)**. A correction that aligns a meaning with the one K075 already applies; no new obligation, no value added or removed. If the independent review finds that the change widens an obligation, MAJOR (3.0.0) is taken instead.
- `last_reviewed` 2026-12-22.

## 5. Risk

Widening the meaning lets more candidates close as "not assessed". The guard is unchanged: the row must name the exclusion or the declared focus, so a candidate inside the declared focus can never be OUT_OF_SCOPE, and the report still lists it (GOV-EVID-018: never dropped without an outcome).

## Decision

### G1 — K013 `candidate_outcome` OUT_OF_SCOPE aligned with K075

☑ Approve ☐ Reject

*Notes:* "Approve, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
