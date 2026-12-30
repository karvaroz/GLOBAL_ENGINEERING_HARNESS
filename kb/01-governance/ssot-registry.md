---
id: K017
title: Single-Source-of-Truth Registry
layer: governance
domains: [GOV, DOC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.4.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K010]
related: [K051]
sources: [C021, decision-log D-08 D-09, decision-log D-116, decision-log D-117, decision-log D-127, decision-log D-NEXT]
supersedes: []
---

# Single-Source-of-Truth Registry

## Purpose

This document resolves CF-09. The sources make four competing SSOT claims: D05 §1, D06 §2, D10 §11 and D11 §14. Each is reduced to ownership of a single row below.

## Registry

| Information type | Owner artifact (default, D-08) | Claim it replaces |
|---|---|---|
| Reusable standards, rules, vocabularies, schemas, playbooks | `kb/` (this knowledge base) | D06 §2 "single source of truth for engineering standards"; D05 §1 |
| Project architecture, diagrams, ADRs | `docs/architecture/` (ADRs in `docs/architecture/decisions/`) | D11 §14 blueprint as "SINGLE SOURCE OF TRUTH" |
| Work status and tasks | `docs/registers/` task register / backlog | D10 §11 "single source of truth for engineering progress" |
| Findings (all domains) | `docs/registers/` findings register | — |
| Material supplied for a new product, and what became of each statement | `docs/input/`, `docs/engineering/source-register.md` (REQ-ENG-011) | — |
| Product definition and state of its delivery | `docs/engineering/project-overview.md` (K119) | — |
| Requirements and traceability | `docs/qa/` traceability and requirement records | D07 §13 |
| Risks, dependencies, technical debt, decision index | `docs/registers/` | D02 §11 |
| Waivers | `docs/registers/waivers.md` | D05 §13 |
| Defects and gaps (QA) | `docs/registers/defects-and-gaps.md` | D07 §11 |
| Feature inventory, release history, deployment records | `docs/registers/features.md`, `docs/registers/releases.md` | D10 §11 |
| Approvals | Harness approval objects (K011), or the project's own approval register (GOV-AUTH-013) | — |
| Legal obligations and who determined them | `docs/registers/legal-obligations.md` (LEGAL-OBL-001) | — |
| Project discovery facts | `docs/engineering/` discovery report | D06 §3, D05 §3 |
| Project conventions | `docs/engineering/conventions.json` (CQ-CONV-001) | — |
| Security audit outputs | `docs/security/` | D08 §6, D09 §8 |
| External standards that apply to the project, and who confirmed them | `docs/registers/compliance/` (K086) | — |

If a project already has its own conventions, they override these defaults (GOV-SSOT-002).

## Rules

### GOV-SSOT-001 · MUST

Each information type in the registry has exactly one owner artifact. Other artifacts reference the owner by path or ID and never copy its normative content.

- **Concepts:** C021
- **Sources:** D05§12; D06§2.6; D06§4; D10§11; D10§12; D11§14; D12§6; decision-log D-09
- **Origin:** decision
- **Status:** approved
- **Verification:** Registry review; duplicate-content check for KB (CHK-KB-NO-RESTATE).
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-SSOT-002 · MUST

When a project already has an owner artifact for an information type, that artifact stays the owner. Its location overrides the default layout.

- **Concepts:** C022, C280
- **Sources:** D01§6; D06§3; D07§10; D07§14; D13§6; D13§10; D05§12; D06§4; D10§12; D11§11; decision-log D-08
- **Origin:** decision
- **Status:** approved
- **Verification:** Discovery report records existing owners.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** A harness JSON sidecar (DOC-ENG-007) that mirrors an owner entry through `owner_ref` is derived, not a second owner (D-47).

### GOV-SSOT-003 · MUST

Documentation describes the actual implementation. Update it in the same change that alters architecture, workflows, APIs or operational procedures.

- **Concepts:** C281
- **Sources:** D10§12; D11§13
- **Origin:** source
- **Status:** approved
- **Verification:** Code review (K024).
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-SSOT-004 · MUST

Before creating a new folder or document type in a project, check for an existing location and recommend one first.

- **Concepts:** C283
- **Sources:** D12§8; decision-log D-30
- **Origin:** decision
- **Status:** approved
- **Verification:** Review.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** In an unattended harness run nobody can accept the recommendation, so the playbook's default location is used and the recommendation is recorded in the run's report for the owner to confirm (D-47, pilot 2 follow-up A8).
