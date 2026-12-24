# Load the Tenant-Fairness Rule for Tenant-Limit Tasks (Approval Pack)

**Prepared:** 2026-12-24 · **Applies to:** `main` at 20ff997 · **Input:** open follow-up from the D-105 resolution review · **Decision ID:** D-NEXT · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** pending

Nothing is changed in `kb/` yet.

## 1. Problem

BE-ENG-007 (SHOULD, K055) asks a project whose tenants share resources to limit and measure what each tenant consumes. K082 loads K055 through two rows: one lists kinds of backend change, the other needs a load target. A task that changes only per-tenant limits or usage measurement, in a project without a load target, matches neither, so its session may never load the rule.

Evidence basis (AI-INSTR-004): `reported`. The rows were read and compared on 2026-12-24; no session has been seen to miss the rule.

| Playbook | Loads K055 for this case? |
|---|---|
| K071 (audit) | Yes: any project with a backend service |
| K083 (design) | Yes: any design that stores data |
| K082 (implementation) | **No** → G1 |
| K076 (QA plan) | Only with a load target. No change proposed, see section 4 |

## 2. Proposed edits

### G1. Widen the K055 row (K082, Conditional context)

| | Text of the condition |
|---|---|
| Current | The task changes backend error handling, a background job, a cache, a call to an external service, or money handling |
| Proposed | The task changes backend error handling, a background job, a cache, a call to an external service, money handling, **or the limits or usage measurement of a resource that several tenants share** |

The row still loads K055. No rule changes.

### G2. Correct the D-105 status (decision log)

| | Text |
|---|---|
| Current | Done 2026-12-24 at the owner's go-ahead ("Resolve it"): merged to local `main`. Not pushed |
| Proposed | Done 2026-12-24 at the owner's go-ahead ("Resolve it"): merged to local `main`**, then to `main` on GitHub through pull request 3 (20ff997)** |

The row's K082 follow-up stays as written; the entry for this pack closes it.

## 3. Version effect

| Document | From → To | Why |
|---|---|---|
| K082 | 2.2.0 → 2.3.0 | MINOR, as for the earlier conditional rows (D-104, D-105): more tasks load K055, but no procedure step changes |

## 4. Not proposed

- **A separate row for tenants:** it would load the same document as the existing row.
- **"Any backend change" as the condition:** it is simpler, but it was dropped in favour of D-104's narrower row, and it would load K055 for tasks its rules do not touch.
- **K076:** BE-ENG-007 is a SHOULD, and the QA plan already covers rate limits under QA-API-001. Revisit if a pilot shows missing tenant tests.

## 5. Once approved

Apply G1 and G2, run `kb_check.py` (0 FAIL), get an independent read-only review (CQ-REVIEW-007), then open a pull request. The decision ID is assigned just before merge, after a fetch, against `main` on GitHub (GOV-TRC-007).

## Decisions

**Decision G1 (K055 row; K082):** ☐ Approve ☐ Reject — *Notes:*

**Decision G2 (D-105 status; decision log):** ☐ Approve ☐ Reject — *Notes:*
