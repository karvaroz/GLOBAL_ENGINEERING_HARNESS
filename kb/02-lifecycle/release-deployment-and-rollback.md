---
id: K026
title: Release, Deployment and Rollback
layer: lifecycle
domains: [REL, CICD]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K011, K012, K013, K016]
related: [K045, K048, K041, K047, K049, K027, K062, K064]
sources: [C240, C241, C242, D10 §14, D11 §4, discovery/missing-coverage.md GAP-REL, decision-log D-82, decision-log D-NEXT]
supersedes: []
---

# Release, Deployment and Rollback

## Purpose

This document covers the end of the delivery flow (CICD-PIPE-007): preparing a release, deploying it, validating it, and rolling it back. It consolidates D10 §14 and the deployment stages of D11 §4. Deployment strategy and migration rollback were missing from the sources (GAP-REL); the rules for them are `origin: new`.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| QA-REL-001 | Release readiness gates (K045) |
| GOV-AUTH-006 | No production deployment without explicit human authorization; no automatic production deploy |
| GOV-AUTH-007 | Destructive migrations and production writes need explicit approval |
| GOV-AUTH-008 | Schema, contract and permission changes need named approval |
| GOV-AUTH-009 | Who may produce VERIFIED_PRODUCTION evidence |
| CICD-PIPE-003 | Release-preparation checks (stage C) |
| CICD-GHA-002 | Manual approval step for production jobs on GitHub Actions |
| REL-VERCEL-001 | Human authorization before a Vercel deployment takes the production domains |

The release record's location follows the project's existing convention (GOV-SSOT-002). If the project has none, propose one first (GOV-SSOT-004).

## Rules

### REL-DEPLOY-001 · MUST

Never deploy unverified changes to production. A change is verified when its task has reached VERIFIED (GOV-VOC-005) and the release passes the readiness gates in QA-REL-001.

- **Concepts:** C242
- **Sources:** D10§14
- **Origin:** source
- **Status:** approved
- **Verification:** Every task in the release record is VERIFIED or DONE; readiness gate record exists.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The second sentence links the source rule to the existing status and gate definitions; it adds no new obligation.

### REL-DEPLOY-002 · SHOULD

Every release has a release record with:

- version identifier;
- change summary;
- associated tasks;
- test results;
- security status;
- migration information;
- deployment instructions;
- rollback instructions.

The change summary names each change to behaviour that users already rely on, with what changed, why, and how to change it back. Where a release gathers many changes, each change carries its own note file, and the release record collects them.

- **Concepts:** C240
- **Sources:** D10§14
- **Origin:** source
- **Status:** approved
- **Verification:** Release record review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Graded SHOULD because the source says "Every release should have" (D-30), although the concept register lists C240 as mandatory. REL-DEPLOY-004 makes the rollback part mandatory. User-facing change notes added by D-82 (G4); approved by Karina Vargas Rios on 2026-12-22 (D-82, "Approve as recommended").

### REL-DEPLOY-003 · MUST

Assess the existing deployment process for:

- build reproducibility;
- environment separation;
- configuration management;
- release versioning;
- database migrations;
- deployment validation;
- rollback procedures;
- backup verification;
- post-deployment smoke tests;
- release documentation.

- **Concepts:** C241
- **Sources:** D10§14; D11§4
- **Origin:** source
- **Status:** approved
- **Verification:** Assessment section in the audit or architecture report.
- **Enforceability:** E-JUDG
- **Checks:** —

### REL-DEPLOY-004 · MUST

Before a production deployment, record the rollback plan: the signals that trigger a rollback, who decides, the time limit for deciding, and the rollback or roll-forward procedure. After the deployment, run post-deployment validation on the critical paths before the release is closed.

- **Concepts:** C241
- **Sources:** D11§4; missing-coverage.md GAP-REL
- **Origin:** new
- **Status:** approved
- **Verification:** Release record contains the rollback plan and the post-deployment validation result.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** D11 §4 names post-deployment validation and rollback as stages; decision criteria and time limits are new (GAP-REL). Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack).

### REL-DEPLOY-005 · MUST

Keep database schema changes compatible across a deployment (expand and contract): add new structures, deploy code that works with both old and new, migrate the data, and remove the old structures in a later release. Mark a migration that cannot be reversed as irreversible in the release record, and verify a restorable backup before running it.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-REL; D10§14
- **Origin:** new
- **Status:** approved
- **Verification:** Migration review against the release record.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Expand/contract and the irreversible-migration marking are new (GAP-REL, OUT-20). Approval for destructive migrations stays with GOV-AUTH-007. Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack).

### REL-DEPLOY-006 · SHOULD

Choose and record a deployment strategy for each deployable service (for example rolling, blue-green, canary, or release behind a feature flag) that allows rollback within the time limit in REL-DEPLOY-004. Give every feature flag an owner and a planned removal date.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-REL
- **Origin:** new
- **Status:** approved
- **Verification:** Deployment documentation and flag inventory review.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Progressive delivery and the feature-flag lifecycle are new (GAP-REL, OUT-20). Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack).

### REL-DEPLOY-007 · SHOULD

Version releases with a documented scheme. By default use semantic versioning, so that a version number shows whether a release breaks compatibility for its consumers.

- **Concepts:** C240
- **Sources:** D10§14; missing-coverage.md GAP-DEPS
- **Origin:** new
- **Status:** approved
- **Verification:** Release record versions follow the documented scheme.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-DEPS (W7). Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

### REL-DEPLOY-008 · MUST

A deploy that bypasses a CI gate needs a waiver (GOV-EXC-001) that names the skipped checks, and a written procedure that stops at the first failed step (each step chained, or the script run with fail-on-error), with the rollback plan (REL-DEPLOY-004) recorded before it starts. The skipped checks are run afterwards and their outcome is recorded.

- **Concepts:** C062
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Waiver record and procedure for every deploy that bypassed a gate; recorded outcome of the skipped checks.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G11; harness notes of 2026-12-04 and 2026-12-09).
