---
id: K015
title: Exceptions and Waivers
layer: governance
domains: [GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.1
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K010, K011, K013]
related: [K048, K100]
sources: [C062, C024, D05 §4, D05 §13, decision-log D-NEXT]
supersedes: []
---

# Exceptions and Waivers

## Purpose

This document defines how a rule may be lawfully departed from. It is based on D05 §4 ("Exceptions and approval process") and D05 §13 ("Exception approval. Exception expiration. Periodic review.").

## Waiver record

Waivers are stored in `docs/registers/waivers.md`, or the project's equivalent, as allowed by D-08. The record format is `06-schemas/waiver.schema.json` (K089).

```json
{
  "id": "WVR-001",
  "rule_ids": ["<RULE-ID>"],
  "scope": ["TASK-031"],
  "justification": "...",
  "risk_accepted": "...",
  "approver": "<human identity>",
  "granted_at": "2026-11-12",
  "expires_at": "2027-02-12",
  "review_at": "2027-01-12"
}
```

## Typical uses

| Situation | Decision |
|---|---|
| A bug fix without a regression test | D-16 (QA-STRAT-007 is MUST) |
| A rule that is temporarily infeasible during a report-only to blocking transition | C233 |
| An inherited lint violation that cannot be fixed safely yet | C093 |

## Rules

### GOV-EXC-001 · MUST

Every exception to a **MUST** rule is a recorded waiver that has an approver, an expiry date, and a periodic review.

- **Concepts:** C062
- **Sources:** D05§4; D05§13; decision-log D-24
- **Origin:** source
- **Status:** approved
- **Verification:** waiver.schema.json (K089).
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### GOV-EXC-006 · MUST

A waiver record also states the rule ID(s) it applies to, its scope (files, components, task IDs), the justification, and the risk accepted.

- **Concepts:** —
- **Sources:** decision-log D-24
- **Origin:** new
- **Status:** approved
- **Verification:** waiver.schema.json (K089).
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID
- **Note:** These fields are not in the sources (D-24). Approved by Karina Vargas Rios on 2026-11-17 (D-32, W1 approval pack).

### GOV-EXC-007 · SHOULD

A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver.

- **Concepts:** C062
- **Sources:** D05§4; D05§13; decision-log D-24
- **Origin:** decision
- **Status:** approved
- **Verification:** Review.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-EXC-002 · MUST

Any suppression added to lint, static-analysis, security-scanner or test configuration references a valid, unexpired waiver ID.

- **Concepts:** C024
- **Sources:** D05§13; D06§12; D12§7
- **Origin:** new
- **Status:** approved
- **Verification:** Diff check on suppression annotations and config.
- **Enforceability:** E-DET
- **Checks:** CHK-SUPPRESSION-WAIVER
- **Note:** The sources forbid suppressing findings to pass (D06 §12) and require exception approval (D05 §13). Tying suppressions to waiver IDs is an extension. Approved by Karina Vargas Rios on 2026-11-17 (D-32, W1 approval pack).

### GOV-EXC-003 · MUST

An expired waiver no longer exempts anything. The affected check fails until the waiver is renewed or the issue is fixed.

- **Concepts:** C062
- **Sources:** D05§4; D05§13
- **Origin:** source
- **Status:** approved
- **Verification:** Check runner compares expiry with run date.
- **Enforceability:** E-DET
- **Checks:** CHK-WAIVER-DUE

### GOV-EXC-004 · MUST

Review each waiver no later than its review date. List open waivers, with their review and expiry dates, in the waiver register.

- **Concepts:** C062
- **Sources:** D05§4; D05§13
- **Origin:** source
- **Status:** approved
- **Verification:** Waiver register report.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-WAIVER-DUE

### GOV-EXC-005 · MUST

A waiver never covers exposing secrets or skipping authorization enforcement. Those problems must be fixed.

- **Concepts:** C030, C014
- **Sources:** D05§2.5; D05§7; D12§7; D03§1.8; D05§2; D06§3; D08§2; D09§1.9; D10§5; D10§13; D11§13; D12§9
- **Origin:** new
- **Status:** approved
- **Verification:** Waiver validation rejects these rule IDs.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** New in W1: derived from GOV-PRIN-012 and GOV-PRIN-017. Approved by Karina Vargas Rios on 2026-11-17 (D-32, W1 approval pack). Clarification (D-40): a scanner finding verified as containing no secret is not an exposure; suppressing it is allowed with a waiver under GOV-EXC-002 that records the verification (first case: WVR-001). This rule still forbids waiving a real secret.
