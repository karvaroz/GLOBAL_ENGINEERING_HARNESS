# K090: `severity_if_proven` Never Below `severity` — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("fix the severity_if_proven check"), an open item since D-89 · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. Found by reading the D-89 schema in session; no trial ran.

## 1. The problem

- GOV-EVID-019 (K012, evidence-and-verification-model.md:195) says a finding with an unproven step rates the proven part as `severity`, and records in `severity_if_proven` "the severity it would have if proven".
- Proving one more step of a path can only keep or raise the impact. So `severity_if_proven` below `severity` is a contradiction: most likely the two fields were swapped, and triage would then under-rate the worst case.
- `finding.schema.json` (K090) checks that the two new fields come together and are absent on CONFIRMED findings (D-89). It does not compare their values, so a finding with `severity: High` and `severity_if_proven: Low` passes validation today.

## 2. Proposed edit

### G1 — K090 schema: `severity_if_proven` at least `severity`

In `kb/06-schemas/finding.schema.json`, add four items to the top-level `allOf`, one per `severity` value above Informational. Each item applies only when both fields are present, and limits `severity_if_proven` to that value or higher (severity order from K013: Critical > High > Medium > Low > Informational):

| `severity` | Allowed `severity_if_proven` |
|---|---|
| Critical | Critical |
| High | Critical, High |
| Medium | Critical, High, Medium |
| Low | Critical, High, Medium, Low |
| Informational | any (no item needed) |

Item shape (High shown):

```json
{
  "if": {
    "properties": { "severity": { "const": "High" } },
    "required": ["severity", "severity_if_proven"]
  },
  "then": {
    "properties": { "severity_if_proven": { "enum": ["Critical", "High"] } }
  }
}
```

The `severity_if_proven` description gains: "Never below `severity` (D-NEXT)."

New fixture `kb/tools/fixtures/finding/invalid-severity-if-proven-below-severity.json`: a copy of `valid-likely-unproven-step.json` with `severity: High` and `severity_if_proven: Medium`. kb_check already runs every fixture, so this fixture becomes the regression proof. It must fail only on the new rule.

Equal values stay allowed. A finding whose unproven step would not change its severity may still record the step, because GOV-EVID-019 asks for that step to be named.

## 3. Alternative not proposed

Strictly above (`severity_if_proven` > `severity`). Rejected because GOV-EVID-019 asks for the missing step to be recorded whenever the path is not established. Forbidding equal values would force an agent to drop a step it must name, or to inflate the worst case (GOV-PRIN-018).

## 4. Version effect

- `finding.schema.json` has no version field. As with D-89 G2, the schema change is recorded in the decision log.
- No KB document text changes, so no document version is bumped. GOV-EVID-019 already implies the order, and the schema now enforces it.

## Decision

### G1 — K090 schema: `severity_if_proven` never below `severity`

☑ Approve ☐ Reject

*Notes:* "Approve, end of today"; approval expires 2026-12-22 23:59 local, set by the approver.
