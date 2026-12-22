# FALSE_POSITIVE Meets the Ruled-Out Bar (K013, K075) — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the FALSE_POSITIVE alignment"), open item since D-83 · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), Option A

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. I read K012, K013 and K075 side by side in this session. No trial ran.

## 1. The problem

There are two different bars for closing a finding as "not real":

| Where | What it requires |
|---|---|
| GOV-EVID-018, ruled out (evidence-and-verification-model.md:179) | The control that prevents the issue is named, with its location (file and line, or the observed behaviour) and evidence that it runs on every path that can reach the issue. None of these is enough on its own: general trust in a library, framework or helper; the absence of a tool alert; one failed probe. |
| K013 `validation_status` FALSE_POSITIVE (classification-vocabularies.md:126) | "The issue does not exist: the control or behaviour the finding says is missing is present." There is no location, no path evidence, and no list of things that do not count. |

GOV-EVID-018 closes the gap only for one case: "When a tool's report is validated through K075, a candidate marked FALSE_POSITIVE must also meet the ruled-out evidence above" (:182).

K075 does not repeat that bar anywhere. Its step 3 (review-validation.md:86) asks for AI-VERIFY-002's eight answers and nothing more specific. As a result:

- an agent that follows K075 and K013 can mark a finding FALSE_POSITIVE because "the control is present", without showing where it runs or that every path goes through it;
- a finding from a human review gets a lower bar than the same finding from a tool, although the claim being closed ("this control is missing") is the same.

## 2. Proposed edits

### G1 — K013: FALSE_POSITIVE meaning carries the bar

Replace the FALSE_POSITIVE row in "Validation status meanings (D-47)" with:

> | FALSE_POSITIVE | The issue does not exist: the control or behaviour the finding says is missing is present. The evidence names that control, where it is (file and line, or the observed behaviour) and shows that it runs on every path that can reach the issue, the ruled-out bar of GOV-EVID-018. General trust in a library, framework or helper, the absence of a tool alert, or one failed probe is not enough. Includes register entries that record a verified control rather than a weakness. |

### G2 — K075 step 3: point to the bar

Append to step 3 ("Validate."):

> A finding is FALSE_POSITIVE only with the evidence K013 requires for it: the control, its location and its path evidence (GOV-EVID-018), whoever raised the finding.

GOV-EVID-018's own sentence (:182) stays as it is. It remains true and is now a special case of the general rule.

## 3. Choice for the owner

| Option | Scope | Trade-off |
|---|---|---|
| **A (proposed)** | Every FALSE_POSITIVE, whether the finding came from a tool, an agent or a human review | One bar for one claim. AI-VERIFY-005 already asks the same of documented controls: locate the implementation, check that it is active, check for bypasses. |
| B | Only candidates from a tool's report, which is what GOV-EVID-018 already requires | Restates the current rule where agents read it, and changes no obligation. Findings from human reviews keep the lower bar. |

The Decision block below approves Option A. To take B, write "Option B" in *Notes*. G1 then opens with "For a candidate from a tool's report, …" and G2 ends with "…for a candidate from a tool's report", in place of "whoever raised the finding".

## 4. Version effect

| Document | Option A | Option B |
|---|---|---|
| classification-vocabularies.md (K013) | 2.1.1 → **3.0.0 (MAJOR)**: the meaning now requires more evidence for every FALSE_POSITIVE (kb-conventions.md §2.1, D-88) | 2.1.1 → 2.1.2 (PATCH): restates GOV-EVID-018 |
| review-validation.md (K075) | 1.0.1 → **2.0.0 (MAJOR)**: mandatory step 3 widened | 1.0.1 → 1.0.2 (PATCH) |

`last_reviewed` stays 2026-12-22. No schema change: `validation_status` keeps its values.

## 5. Not in scope

- K073 step 6 ("For every false positive, explain why it is not exploitable", security-testing-wstg.md:131) fits under both options, and is left as it is.
- Enforcing the bar with a schema field, for example a structured `ruled_out` block on `review_validation`, would be a separate design change.

## Decision

### G1 + G2 — FALSE_POSITIVE carries the ruled-out bar (Option A unless Notes say otherwise)

☑ Approve ☐ Reject

*Notes:* "A, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
