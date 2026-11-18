---
id: K041
title: Database Engineering
layer: standard
domains: [DB]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K011, K012, K034, K036]
related: [K026, K045, K046, K050, K055, K060]
sources: [C170, C171, D10 §6, D05 §8, D12 §3C, D03 §5, D07 §7, discovery/missing-coverage.md GAP-DB]
supersedes: []
---

# Database Engineering

## Purpose

This standard covers how the database and the data-access layer are assessed. It consolidates D10 §6, D05 §8 (database part), D12 §3C and the database items of D03 §5.

Most database obligations already have a home elsewhere in the KB. They are cited here, not repeated:

| Rule | Topic |
|---|---|
| GOV-AUTH-006, GOV-AUTH-007 | No production data changes and no destructive migrations without explicit approval (D10 §6) |
| GOV-AUTH-008 | Schema changes need approval that names the change |
| REL-DEPLOY-005 | Expand/contract migrations; irreversible migrations flagged; backup verified first |
| REL-DEPLOY-003 | Assessing database migrations as part of the deployment process |
| SEC-AUTHZ-006 | Database access controls, row-level security, privileged functions |
| SEC-BASE-004 | Backup and recovery security |
| SEC-SECRETS-002 | Database credentials |
| QA-DATA-001 | Data-integrity testing, including "a failed operation never leaves partial or inconsistent data" |
| GOV-EVID-007 | Never fabricate measurements |

Performance work in general (baselines, optimization records) belongs to K046; data retention belongs to K050. Technology-specific database rules belong in profiles (for example K060 Supabase / PostgreSQL).

## Rules

### DB-ENG-001 · MUST

Assess the database and the data-access architecture that exist:

- schema design and relationships;
- constraints and indexes;
- query performance;
- transactions, concurrency, locking and deadlocks;
- data consistency and data validation;
- connection management;
- pagination, filtering and sorting;
- migration safety and rollback strategy;
- backup and restoration;
- data retention;
- access controls and permissions.

- **Concepts:** C170
- **Sources:** D10§6; D05§8; D12§3C
- **Origin:** source
- **Status:** approved
- **Verification:** Assessment report has a database section covering each applicable item, or marks it NOT_APPLICABLE with a justification.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Access controls are assessed under SEC-AUTHZ-006, backups under SEC-BASE-004 and retention under K050; this list only makes sure they are not skipped in a database review.

### DB-ENG-002 · MUST

Identify data-access problems: slow queries, missing indexes, unnecessary queries, N+1 query patterns, inefficient joins, unbounded result sets, redundant data and potential race conditions.

- **Concepts:** C171
- **Sources:** D10§6; D05§8; D03§5; D12§3E
- **Origin:** source
- **Status:** approved
- **Verification:** Each reported problem cites the query or code path and its evidence.
- **Enforceability:** E-JUDG
- **Checks:** —

### DB-ENG-003 · MUST

Confirm query-performance findings with execution plans and real measurements when they are available. When they are not, label the finding as unmeasured and state how the measurement can be obtained.

- **Concepts:** C171
- **Sources:** D10§6; D05§8; D03§5
- **Origin:** source
- **Status:** approved
- **Verification:** Performance findings carry an execution plan or measurement reference, or an "unmeasured" label with the method to measure.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** D10 §6 "Use execution plans and real measurements when available"; D03 §5 "If measurements are unavailable, recommend how to obtain them".

### DB-ENG-004 · SHOULD

Add a migration only when a schema or data change requires one, using the project's existing migration tool and conventions.

- **Concepts:** —
- **Sources:** D01§6
- **Origin:** new
- **Status:** approved
- **Verification:** Each migration in a change is linked to the schema or data change that needs it and follows the project's migration conventions.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-44, playbook review follow-up B3). D01 §6: "Use migrations only when justified and follow existing conventions."

### DB-ENG-005 · MUST

Record the project's database design conventions in its owner artifact (K017): naming, key strategy, constraint policy, and what triggers an index review. Every schema change follows them, or records why it deviates. A project without a database marks this rule NOT_APPLICABLE.

- **Concepts:** —
- **Sources:** D10§6; D12§3C; D07§7; D05§8; missing-coverage.md GAP-DB; decision-log D-56
- **Origin:** new
- **Status:** approved
- **Verification:** The conventions exist in the owner artifact, or a NOT_APPLICABLE justification is recorded; schema-change reviews cite them.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Mirrors API-ENG-001 (the project's own API standard). The sources name the topics (indexes, constraints, foreign keys) but prescribe no convention. Technology profiles may add defaults (for example K060). Approved by Karina Vargas Rios on 2026-11-18 (D-58, GAP-DB and GAP-TEST rules pack).

## Open gaps (GAP-DB)

The sources give no positive database *design* rules: naming, keys, normalization guidance, constraint policy, index review policy, or a data-retention implementation. This standard does not invent them. DB-ENG-005 (D-58) makes the project record its own conventions in its owner artifact (K017), and technology profiles add stack-specific rules. Migration authoring is partly covered by REL-DEPLOY-005 (expand/contract, irreversible migrations).
