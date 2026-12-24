# Load the Tenant-Fairness Rule for Tenant-Limit Tasks (Approval Pack)

**Prepared:** 2026-12-24 · **Applies to:** `main` at 20ff997 · **Input:** open follow-up from the D-105 resolution review · **Decision ID:** D-NEXT · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** approved on 2026-12-24 ("Apply now, today", G1 and G2), expires 2026-12-24 23:59 local

Nothing was changed in `kb/` when this pack was prepared; the approved edits were applied afterwards under D-NEXT.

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

## 5. Overlap with the workflow-routing branch

Read on 2026-12-24 at 9782e85 (`workflow-routing-p0`, approved in part, not merged). It branched from cb6b8fa, before D-104 and D-105, and edits the same K082 table.

- Its new playbook K084 loads documents by facet. The `backend` facet ("Jobs, queues, server functions or money") loads K055, so it covers some tenant-limit tasks, though it does not name them. A per-tenant API rate limit fits the `api` facet better, which does not load K055.
- Its `performance` facet loads K046 only. If the facets replace K082's conditional rows when that branch is merged, the D-105 load-target row (K046, K049, K055) must be kept, or a load-target task may miss BE-ENG-006 and INF-SCALE-001.

**Recommended timing:** decide now, but apply G1 after that branch is merged, in whichever table then selects K055. If the facets have replaced the row, G1 becomes: add "or limits on what a tenant can consume" to the `backend` facet. Applying G1 first also works, at the cost of one more conflict for that branch.

## 6. Once approved

Apply G1 and G2, run `kb_check.py` (0 FAIL), get an independent read-only review (CQ-REVIEW-007), then open a pull request. The decision ID is assigned just before merge, after a fetch, against `main` on GitHub (GOV-TRC-007).

## Decisions

**Decision G1 (K055 row; K082):** ☑ Approve ☐ Reject — *Notes:* "Apply now, today", 2026-12-24 (D-NEXT)

**Decision G2 (D-105 status; decision log):** ☑ Approve ☐ Reject — *Notes:* "Apply now, today", 2026-12-24 (D-NEXT)
