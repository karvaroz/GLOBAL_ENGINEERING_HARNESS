---
id: K098
title: ADR Template
layer: schema
domains: [ARC, DOC]
scope: template
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K013]
related: [K023, K051, K017]
sources: [C023, D05 §11, D10 §2, D11 §11, discovery/missing-coverage.md GAP-ADR]
supersedes: []
---

# ADR Template

## Purpose

The template for an architecture decision record. **When** an ADR is required, its required fields and its lifecycle are rules in K023 (ARC-ADR-001…005). This file only gives their shape, so every ADR looks the same. Status values come from the `adr_status` vocabulary in K013.

Default location: `docs/architecture/decisions/ADR-NNN-short-title.md`, with an index line in `docs/registers/decisions-log.md` (DOC-ENG-001). A project's existing ADR location and format stay the owner (GOV-SSOT-002); map its fields to the ones below.

## Status lifecycle

| Status | Meaning | Set by |
|---|---|---|
| PROPOSED | Written, awaiting a decision | Author (person or agent) |
| ACCEPTED | Approved by a named human; binds later work (ARC-ADR-004) | Approver |
| REJECTED | Not adopted; kept for the record | Approver |
| SUPERSEDED | Replaced by a later ADR, which is linked | Approver of the new ADR |
| DEPRECATED | No longer applies and has no replacement | Approver |

PROPOSED → ACCEPTED or REJECTED. ACCEPTED → SUPERSEDED or DEPRECATED. An ACCEPTED ADR is never edited in substance (ARC-ADR-003).

## Template

```markdown
# ADR-NNN: <short title>

| Field | Value |
|---|---|
| ID | ADR-NNN (never reused) |
| Status | PROPOSED · ACCEPTED · REJECTED · SUPERSEDED · DEPRECATED |
| Date | YYYY-MM-DD (date of the current status) |
| Deciders | <named approver(s)>; <author> |
| Supersedes / superseded by | ADR-NNN, or — |
| Related | REQ-…, FND-…, TASK-…, ADR-… |

## Context
The problem and the constraints, with evidence (file:line, measurements, requirements). Facts and assumptions are labelled (GOV-EVID-002).

## Options considered
1. <option> — benefits, costs, risks
2. <option> — benefits, costs, risks
(Include "keep the current approach" where it applies; ARC-DES-010.)

## Decision
The option chosen, stated as a rule later work must follow.

## Consequences
What becomes easier or harder; risks; costs (cost class per INF-COST-004); migration or rollback needs.

## Status history
| Date | Status | By |
|---|---|---|
| YYYY-MM-DD | PROPOSED | <author> |
```
