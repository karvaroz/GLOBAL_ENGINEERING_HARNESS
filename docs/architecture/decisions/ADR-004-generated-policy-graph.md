# ADR-004: Generate the policy graph from the knowledge base

| Field | Value |
|---|---|
| ID | ADR-004 |
| Status | ACCEPTED |
| Date | 2026-12-29 |
| Deciders | Karina Vargas Rios (approver, APR-GW-001); design session (author) |
| Supersedes / superseded by | — |
| Related | REQ-GW-002, 003, 004; THR-GW-09, 12 |

## Context
The gateway needs tracks, facets, documents and gates as data. K084 already holds the tracks and facets as tables, and every document lists its dependencies. The directive suggests one manifest per workflow. Written by hand, these would repeat K084 and drift from it (GOV-SSOT-001).

## Options considered
1. **A hand-written manifest per workflow.** Easy to read; duplicates K084 for every combination of facets.
2. **The gateway reads the Markdown at run time.** No copy; a formatting change could silently drop a policy.
3. **Generate one graph, check it in CI, and keep only new information by hand.** The generator fails on any row it cannot read.

## Decision
Option 3. `kb/policy/policy-graph.json` is generated. `kb/policy/gates.json` holds what the KB does not say today: gates per track and facet, and paths that suggest a facet. A KB check fails if the graph is out of date, if a facet or track has no gate entry, or if an entry names an unknown document or check. The workflow manifest of a run is the combination the resolver returns, stored with its KB commit.

## Consequences
- A new facet in K084 cannot be merged without its gates.
- The KB gains a folder, one generator and one check, through a normal approval pack.
- Path rules need care per project; a project may add rules and never remove shared ones.

## Status history
| Date | Status | By |
|---|---|---|
| 2026-12-29 | PROPOSED | Design session |
| 2026-12-29 | ACCEPTED | Karina Vargas Rios (APR-GW-001) |
