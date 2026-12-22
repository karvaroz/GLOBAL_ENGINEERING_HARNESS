# D-102 Review Follow-ups (K013, K073, K075) — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the D-102 review follow-ups"): three non-blocking comments from the independent review of D-102 · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1, G2 and G3

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. The three comments come from the D-102 review, and I confirmed each one by reading the files in this session. No trial ran.

## 1. The problems

1. **K013 decision tag** (classification-vocabularies.md:126). The FALSE_POSITIVE meaning reads "…the ruled-out bar of GOV-EVID-018 (D-102). General trust…". With the tag right after the rule ID, D-102 can read as GOV-EVID-018's decision. That rule's decision is D-83.
2. **K073 step 6** (security-testing-wstg.md:131) says only "For every false positive, explain why it is not exploitable." It does not point to the evidence that K013 (D-102) and GOV-EVID-018 now require. K073 does not cite GOV-EVID-018 anywhere, in its text or in its skill block.
3. **K075 skill block** (review-validation.md:184–204). Since D-102, step 3 cites GOV-EVID-018, but `applicable_standards` does not list it.

## 2. Proposed edits

### G1 — K013: move the tag

On line 126, remove " (D-102)" after "GOV-EVID-018" and put it at the end of the sentence that ends "…is not enough": "…or one failed probe is not enough (D-102)." The wording is otherwise unchanged.

### G2 — K073: step 6 points to the bar

- Step 6, last sentence, becomes: "For every false positive, explain why it is not exploitable, with the evidence K013 requires for FALSE_POSITIVE: the control, its location and that it runs on every path that can reach the issue (GOV-EVID-018)."
- Add `GOV-EVID-018` to the skill block's `applicable_standards`, after `AI-VERIFY-006`.
- Add `decision-log D-NEXT` to `sources:`.

### G3 — K075: list the rule

- Add `GOV-EVID-018` to the skill block's `applicable_standards`, after `GOV-EVID-009`.
- Add `decision-log D-102 D-NEXT` to `sources:`.

## 3. Version effect

| Document | Change | Why |
|---|---|---|
| classification-vocabularies.md (K013) | 3.0.0 → **3.0.1 (PATCH)** | Reference position only |
| security-testing-wstg.md (K073) | 1.0.3 → **1.0.4 (PATCH)** | GOV-EVID-018 already binds K073's candidates (MUST, D-83), and K013 already sets the FALSE_POSITIVE bar (D-102). Step 6 now points to an obligation that already exists, so no obligation changes (kb-conventions.md §2.1) |
| review-validation.md (K075) | 2.0.0 → **2.0.1 (PATCH)** | Skill-block reference and sources only |

`last_reviewed` stays 2026-12-22. If the independent review reads G2 as widening step 6, K073 takes MAJOR (2.0.0) instead.

## Decision

### G1 + G2 + G3 — D-102 review follow-ups

☑ Approve ☐ Reject

*Notes:* "Approve, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
