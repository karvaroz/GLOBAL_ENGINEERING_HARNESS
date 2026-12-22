# K074: `disposition_confidence` Limits a Finding's Confidence — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the disposition_confidence limit"). The item was left open by the D-91 review · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), Option A

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. The gap was named in the D-91 review ("left open") and confirmed by reading K074, K013 and the K090 schema in this session. No trial ran.

## 1. The problem

A K074 finding carries two confidence values:

- **`dead_code.disposition_confidence`** (HIGH, MEDIUM, LOW; K013, D01 §4) says how sure the audit is of the classification: for example, that a component really has no caller. K013 gives the three levels no meanings.
- **`confidence`** (K013, D-02) says how well the evidence demonstrates the finding. CONFIRMED means "direct evidence demonstrates the issue".

Nothing links the two. K074 says only that the master table holds `disposition_confidence` and that the finding records its own confidence (dead-code-and-wiring-audit.md:145). As a result, a finding classified DEAD with `disposition_confidence` LOW can be CONFIRMED, and the K090 schema accepts it. That overstates the evidence (GOV-PRIN-018, GOV-EVID-019): if the audit is not sure the component is dead, direct evidence has not demonstrated that it is.

The one existing dead-code fixture (`valid-dead-code-no-task.json`: UNCLEAR, LOW, LIKELY) already follows the proposed rule.

## 2. Proposed edits

### G1 — K074 step D: the limit

Add after the sentence "…a finding's K090 confidence is recorded on the finding its row cites." (dead-code-and-wiring-audit.md:145):

> A finding is CONFIRMED only when its `disposition_confidence` is HIGH. With MEDIUM or LOW, the finding's confidence is LIKELY, INCONCLUSIVE or UNVERIFIED, and the finding names what would raise the classification to HIGH (GOV-EVID-018).

### G2 — K090 schema: enforce it

Add one item to the top-level `allOf` in `kb/06-schemas/finding.schema.json`:

```json
{
  "if": {
    "properties": {
      "dead_code": {
        "properties": { "disposition_confidence": { "enum": ["MEDIUM", "LOW"] } },
        "required": ["disposition_confidence"]
      }
    },
    "required": ["dead_code"]
  },
  "then": {
    "properties": { "confidence": { "not": { "const": "CONFIRMED" } } }
  }
}
```

Add a new fixture, `kb/tools/fixtures/finding/invalid-confirmed-with-low-disposition-confidence.json`. It is a copy of `valid-dead-code-no-task.json` with disposition DEAD, `disposition_confidence` LOW and confidence CONFIRMED, plus whatever CONFIRMED already requires, so that it fails only on the new item. kb_check runs every fixture, so this fixture is the regression proof.

## 3. Choice for the owner

| Option | Rule | Trade-off |
|---|---|---|
| **A (proposed)** | CONFIRMED needs HIGH; MEDIUM and LOW cap at LIKELY | One clear line. "Direct evidence demonstrates" matches only a classification the audit is sure of |
| B | Only LOW is barred from CONFIRMED; MEDIUM may be CONFIRMED | Narrower change, but it leaves MEDIUM undefined and still allows a CONFIRMED finding on a classification the audit is not sure of |

The Decision block below approves Option A. Write "Option B" in *Notes* to take B instead: G1 then reads "…only when its `disposition_confidence` is HIGH or MEDIUM. With LOW…", and the G2 enum becomes `["LOW"]`.

## 4. Version effect

- dead-code-and-wiring-audit.md (K074): 2.0.0 → **3.0.0 (MAJOR)**. This adds a constraint to the mandatory classification step D, which counts as a widened mandatory step (kb-conventions.md §2.1, D-88).
- `finding.schema.json` has no version field, so the change is recorded in the decision log, as D-89 and D-97 did.
- `last_reviewed` stays 2026-12-22.

## Decision

### G1 + G2 — K074 limit and K090 enforcement (Option A unless Notes say otherwise)

☑ Approve ☐ Reject

*Notes:* "Approve A, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
