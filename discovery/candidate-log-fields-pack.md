# Candidate Log and Unproven-Step Fields for GOV-EVID-018/019 — Approval Pack

**Prepared:** 2026-12-22 · **Input:** owner request in session ("add the template and schema fields for GOV-EVID-018"), following two non-blocking comments of the D-83 independent review · **Decision ID if approved:** D-NEXT (assigned at merge, D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-22 (decision-log D-NEXT), G1–G4, and applied

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`. The D-83 independent review found that GOV-EVID-018 requires a list of every candidate with its outcome, but no report template or schema holds that list (review comment 5). The re-review found that GOV-EVID-019 requires the severity a finding would have if its missing step were proven, but the finding schema has no field for it (re-review comment 3). No trial ran.

## 1. What the harness has today

- **GOV-EVID-018 (K012):** the assessment report lists every candidate with one of these outcomes: a finding, ruled out with a named control, or not assessed here. No template section, table or vocabulary exists for that list.
- **GOV-EVID-019 (K012):** an unproven finding names its missing step and records its would-be severity "in the finding's description". That is free text, so no check or reader can find it.
- **K090 `finding.schema.json`:** this has `severity` and `confidence`, but no field for the unproven step. `review_validation.reported_severity` exists only for external findings.
- **K099:** T1 §18 already lists discovery's candidates "for other playbooks", which is the hand-off outcome. T2 (audit report) and K073's `05-security-findings.md` have no candidate list.

## 2. Proposed edits

### G1 — Candidate outcome vocabulary (K013, `vocabularies.json`, `common.defs.schema.json`)

Add a new section to K013, after "Validation status meanings":

> ## Candidate outcome (GOV-EVID-018) — D-NEXT
>
> One value per candidate in a candidate log (K099 T11).
>
> | Value | Meaning | Reference the row gives |
> |---|---|---|
> | FINDING | Recorded as a finding at the confidence its evidence supports | The finding ID (K090) |
> | RULED_OUT | A named control prevents it on every path that can reach it | The control, its location (file and line, or the observed behaviour) and the path evidence |
> | OUT_OF_SCOPE | Excluded by the assessment's declared scope (GOV-PRIN-014) | The scope exclusion |
> | HANDED_OFF | Left for another playbook to assess | The receiving playbook |

Add the same four values as `candidate_outcome` to `vocabularies.json` (applies to: agent-raised candidate; source: GOV-EVID-018), and as an `enum` in `common.defs.schema.json`. CHK-KB-VOCAB-SYNC requires the two to match.

### G2 — Unproven-step fields (K090 `finding.schema.json`)

Add two optional properties:

| Field | Type | Meaning |
|---|---|---|
| `unproven_step` | string, non-empty | The step of the exploit or failure path that is not proven (GOV-EVID-019) |
| `severity_if_proven` | K013 severity | The severity the finding would have if that step were proven |

Add these constraints:
- Each field requires the other (`dependentRequired`).
- A finding with confidence CONFIRMED carries neither field, because a confirmed path has no unproven step.
- `severity` still rates the proven part (GOV-EVID-019).

Add three fixtures under `kb/tools/fixtures/finding/`:
- `valid-likely-unproven-step.json`: a LIKELY finding with both fields.
- `invalid-severity-if-proven-without-step.json`
- `invalid-confirmed-with-unproven-step.json`

### G3 — Candidate log template (K099) and its use (T2, K073)

Add a new K099 section after T10:

> ## T11 — Candidate log (GOV-EVID-018, D-NEXT)
>
> One row per candidate an agent raised during the assessment, whether from a tool, a code read, a crawl or a request probe.
>
> | Column | Content |
> |---|---|
> | ID | Candidate ID, unique in the report |
> | Candidate | What was suspected, and where |
> | Raised by | The tool and rule, or the method (code read, crawl, request probe) |
> | Outcome | K013 `candidate_outcome` |
> | Reference | What the outcome requires (K013): finding ID; control, location and path evidence; scope exclusion; or receiving playbook |
>
> Candidates with one root cause, such as repeated alerts of one rule on one code pattern, may share a row that lists their IDs and the shared cause. A candidate never leaves the log without an outcome.

Wire it in at two places:
- **T2:** add item 13, "Candidate log (T11)".
- **K073 outputs:** the `05-security-findings.md` row's format becomes "Markdown + K090 findings + K099 T11 candidate log".

### G4 — Point the rules at the new places (K012)

- **GOV-EVID-018, Verification:** "The assessment report lists every candidate raised, with its outcome…" becomes "The assessment report's candidate log (K099 T11) lists every candidate raised, with its outcome (K013 `candidate_outcome`)…". The rest is unchanged.
- **GOV-EVID-019, statement:** "record in the finding's description the severity it would have if that step were proven" becomes "record that step and the severity it would have if proven in the finding (`unproven_step`, `severity_if_proven`, K090)". The obligation is the same; only where it is recorded changes.
- **GOV-EVID-019, Verification:** add "(`unproven_step`, `severity_if_proven`)".

## 3. Version effect (K001 §2.1)

| Document | Change | Effect |
|---|---|---|
| K013 | New vocabulary section, no new obligation | 2.0.0 → **2.1.0** (MINOR) |
| K099 | New section T11; T2 gains an item | 1.2.0 → **1.3.0** (MINOR) |
| K012 | Wording and Verification lines; the obligation itself is unchanged | 2.0.0 → **2.0.1** (PATCH) |
| K073 | Output format cell | 1.0.2 → **1.0.3** (PATCH) |
| K090 schema, `vocabularies.json`, `common.defs.schema.json` | Optional fields, a vocabulary and fixtures | No version field. Recorded in the decision log |

## 4. Not proposed

- **A JSON schema for the candidate log.** It is a report table, like T5. Its outcome values are typed through K013, and GOV-EVID-018 stays E-JUDG. A schema can follow if a check ever needs to read logs.
- **Aligning K075 and K013 FALSE_POSITIVE with the ruled-out bar.** GOV-EVID-018 already requires it for tool reports validated through K075 (D-83). Editing K075's definition is a separate change.
- **Changes to other audit playbooks (K071, K072, K074, K079).** They use T2, so they gain the candidate log through T2 item 13.

## Decision

**Decision (D-NEXT), G1–G4 together** (they reference each other):
☑ Approve ☐ Approve without G2's CONFIRMED constraint ☐ Reject — *Notes:* Approved by the owner on 2026-12-22 ("Approve, end of today").
