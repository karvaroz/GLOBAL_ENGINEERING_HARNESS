# K074: UNCLEAR Findings Never LIKELY or CONFIRMED — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("Draft the pack"), following the D-98 independent review (non-blocking comments N1 and N3) · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1, G2 and G3

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. The D-98 review found the mismatch, and this session confirmed it by reading the files. No trial ran.

## 1. The problem

- Since D-91, K074's mapping says an UNCLEAR candidate becomes a FINDING whose K090 confidence is INCONCLUSIVE or UNVERIFIED (dead-code-and-wiring-audit.md:143).
- The K090 schema does not enforce this. The only valid dead-code fixture, `valid-dead-code-no-task.json`, is UNCLEAR at LIKELY, and kb_check passes it as a model of a valid finding.

The rule is the correct side:

- UNCLEAR means "insufficient evidence to determine its purpose" (K013).
- LIKELY means "evidence shows a credible risk" (K013, D-02), which is a positive claim that the evidence does not support. The same holds for CONFIRMED.
- The fixture's own note says "Awaiting D01 tracing", which means no check has run yet. That is UNVERIFIED (K013, D-02b).

So the fixture is wrong, and the schema should keep it from coming back. In passing, the D-98 review (N3) noted that K074's `sources:` front matter does not cite D-98.

## 2. Proposed edits

### G1 — Fixture: UNCLEAR at UNVERIFIED

In `kb/tools/fixtures/finding/valid-dead-code-no-task.json`, change `confidence` from LIKELY to UNVERIFIED. Nothing else changes, and the fixture still covers what its name says: a dead-code finding with no task.

### G2 — K090 schema: enforce the UNCLEAR row

Add one item to the top-level `allOf` in `kb/06-schemas/finding.schema.json`:

```json
{
  "if": {
    "properties": {
      "dead_code": {
        "properties": { "disposition": { "const": "UNCLEAR" } },
        "required": ["disposition"]
      }
    },
    "required": ["dead_code"]
  },
  "then": {
    "properties": { "confidence": { "enum": ["INCONCLUSIVE", "UNVERIFIED"] } }
  }
}
```

Add a new fixture, `kb/tools/fixtures/finding/invalid-unclear-likely.json`: the old fixture as it stands today (UNCLEAR at LIKELY). It must fail only on the new item. kb_check runs every fixture, so this fixture is the regression proof.

### G3 — K074 `sources:` front matter

Change `sources: [D01, D04 §3, decision-log D-11 D-13, decision-log D-91]` to `[D01, D04 §3, decision-log D-11 D-13, decision-log D-91 D-98 D-NEXT]`.

## 3. Alternative not proposed

Loosen K074 to allow LIKELY for UNCLEAR. Rejected: that reverses a D-91 review fix (N4), and a finding whose evidence is insufficient would be presented as a credible risk (GOV-PRIN-018).

## 4. Not in scope

- `kb/tools/build/gen_fixtures.py` still writes the old fixture. The generators already trail the hand-made changes from D-89, D-97 and D-98 (fixtures and schema items), and they are not run on changes. Bringing them back in line is a separate item.
- The D-98 review's N2 (which field holds "what would raise the classification to HIGH") needs a design choice. It is not proposed here.

## 5. Version effect

- dead-code-and-wiring-audit.md (K074): 3.0.0 → **3.0.1 (PATCH)**. Only the `sources:` list changes (references, kb-conventions.md §2.1). The obligation already exists since D-91, and G2 only enforces it.
- `finding.schema.json` has no version field. The change is recorded in the decision log, as D-89, D-97 and D-98 did.
- `last_reviewed` stays 2026-12-22.

## Decision

### G1 + G2 + G3 — UNCLEAR confidence enforced, fixture corrected, sources updated

☑ Approve ☐ Reject

*Notes:* "Approve, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
