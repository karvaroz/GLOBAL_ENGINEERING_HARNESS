---
id: K016
title: Traceability Model
layer: governance
domains: [GOV, REQ, QA]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 3.1.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K013]
related: [K020, K022, K045, K094]
sources: [C058, C202, C292, D04 §8, D05 §9, D06 §7, D07 §2, D10 §11, D02 §10, decision-log D-87, decision-log D-109, decision-log D-NEXT]
supersedes: []
---

# Traceability Model

## Purpose

This document defines one traceability graph. It unifies six source chains (`discovery/duplicate-analysis.md` SC-04):

| Source | Chain |
|---|---|
| D05 | Requirement → Component → Implementation → Test → Evidence → Status |
| D06 | Requirements → Components → Tests → Results |
| D07 | 14-field requirements traceability matrix |
| D10 | Feature → frontend, backend, database, permissions, security, tests, evidence |
| D04 | Finding → validation → task |
| D02 | Task → requirement → milestone |

## Nodes

Each node is identified by its ID prefix:

| Node | ID prefix |
|---|---|
| Source document, and statement in it | `SRC-`, `SRC-<nnn>-S<nn>` (REQ-ENG-011) |
| Requirement | `REQ-` |
| Acceptance criterion | `AC-` |
| Component | `CMP-` |
| Task | `TASK-` |
| Test case | `TC-` |
| Test run / evidence | `RUN-`, `EVD-` |
| Finding | `FND-` |
| Decision | `ADR-` |
| Milestone | `MS-` |
| Release | `REL-` |
| Waiver | `WVR-` |
| Approval | `APR-` |

Run IDs take the form `RUN-<YYYY-MM-DD>-<nn>` (for example `RUN-2026-11-17-03`) and are unique within the project. Each run ID names one stored output: the command, its environment and its full result. A test case may cite the run by `run_id` or by a `test_run` evidence reference to the stored output (D-47).

## Link types

Values come from `vocabularies.json` → `trace_link_type`.

| Link | From → To |
|---|---|
| SATISFIES | task → requirement |
| IMPLEMENTS | component → requirement |
| VERIFIES | test case → requirement or acceptance criterion |
| EVIDENCES | test run or evidence → test case, control or task |
| ADDRESSES | task → finding |
| DEPENDS_ON / BLOCKS | task ↔ task |
| DERIVED_FROM | requirement or test → source document, source statement or threat |
| SUPERSEDES | any → same type |
| PART_OF | task → milestone; acceptance criterion → requirement |
| RELEASED_IN | task → release |

Links are stored as records that follow `06-schemas/trace-link.schema.json` (K094).

### Reading a finding's status and prerequisites

A finding record (K090) has no status or prerequisites field of its own (D-44, follow-up B5). Read them from its links:

- **Status:** the finding's disposition (GOV-TRC-002) if it has one; otherwise the `work_status` of the tasks that ADDRESS it. A finding is resolved when every such task is DONE.
- **Prerequisites:** the `depends_on` of those tasks.

## Rules

### GOV-TRC-001 · MUST

Every requirement is linked to at least one test case (VERIFIES) or to an explicit, named blocker.

- **Concepts:** C202
- **Sources:** D07§2; D07§15
- **Origin:** source
- **Status:** approved
- **Verification:** Graph completeness check.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-RTM-COMPLETE

### GOV-TRC-002 · MUST

Every finding with confidence CONFIRMED or LIKELY is linked to a task (ADDRESSES) or carries an explicit disposition. Dispositions include FALSE_POSITIVE, ALREADY_FIXED, OUT_OF_SCOPE, an accepted waiver, or NOT_APPLICABLE.

- **Concepts:** C058
- **Sources:** D04§8; D05§9; D06§7; D07§2; D10§11; D02§10; D01 §7
- **Origin:** source
- **Status:** approved
- **Verification:** Graph completeness check.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-FINDING-DISPOSITION

### GOV-TRC-003 · MUST

Every task is linked to at least one requirement (SATISFIES) or finding (ADDRESSES), and to the milestone it belongs to (PART_OF) when milestones exist. A DOCS or CHORE task may instead quote the request it carries out in `request_ref`.

- **Concepts:** C058, C265
- **Sources:** D04§8; D05§9; D06§7; D07§2; D10§11; D02§10; D02§5; D04§7
- **Origin:** source
- **Status:** approved
- **Verification:** task.schema.json linkage condition; graph check.
- **Enforceability:** E-DET
- **Checks:** CHK-TASK-COMPLETE, CHK-SCHEMA-VALID

### GOV-TRC-004 · MUST

Preserve original requirement IDs and source references. Record an imported item's original identifier in `source_ref`.

- **Concepts:** C271, C272
- **Sources:** D02§2; D07§2; D07§1; D07§11
- **Origin:** source
- **Status:** approved
- **Verification:** Requirement records carry source_ref.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-TRC-005 · MUST

Every PASSED, FAILED or INCONCLUSIVE test result is linked to an evidence artifact (EVIDENCES). A BLOCKED result names its blocker.

- **Concepts:** C007, C058
- **Sources:** D03§8; D05§2.12; D05§16; D06§6; D06§12; D07§14; D08§5; D09§1.5; D10§9; D12§4; D04§8; D05§9; D06§7; D07§2; D10§11; D02§10
- **Origin:** source
- **Status:** approved
- **Verification:** test-case.schema.json conditions; graph check.
- **Enforceability:** E-DET
- **Checks:** CHK-TEST-CLAIM-BACKED, CHK-SCHEMA-VALID

### GOV-TRC-006 · SHOULD

Trace each feature to its business requirement, frontend implementation, backend implementation, database dependencies, permissions, security requirements, automated tests and verification evidence.

- **Concepts:** C058
- **Sources:** D04§8; D05§9; D06§7; D07§2; D10§11; D02§10
- **Origin:** source
- **Status:** approved
- **Verification:** Feature trace report.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-TRC-007 · MUST

IDs that a branch allocates (register entries, ADR numbers, approval IDs, migration versions) are unique on the merge target. Before merging, check them against the current default branch and the other open pull requests; on a collision the branch that merges later renumbers and updates every reference. CI runs again on the current base before merge.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Duplicate-ID check on the tree; merge procedure review.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-ID-UNIQUE
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G3; harness notes of 2026-11-19, 2026-11-25, 2026-11-30 and 2026-12-04). CHK-ID-UNIQUE checks one tree only; the comparison with other open pull requests stays a merge-procedure step. The harness's own decision log avoids collisions by assigning decision IDs at merge: a branch writes the placeholder `D-NEXT`, and the merging session replaces it with the next free ID on `main` (harness-review skill, Phase 2; CHK-KB-DECISION-PLACEHOLDER; D-87).
