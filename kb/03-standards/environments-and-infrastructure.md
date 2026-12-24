---
id: K049
title: Environments and Infrastructure
layer: standard
domains: [INF]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K012, K036]
related: [K026, K030, K032, K039, K048, K052, K078, K064, K046, K050, K055]
sources: [C146, D11 §5, D11 §8, D10 §14, decision-log D-NEXT]
supersedes: []
---

# Environments and Infrastructure

## Purpose

This standard covers how a project's environments and infrastructure are described and kept separate. It consolidates D11 §5 and §8 and the environment items of D10 §14.

Most of the security content in these sections already has a home in the security standards, so this document is short. It adds the environment map, the rule against assuming provider integrations, the security architecture view, recovery targets with restore tests (INF-DR-001), and scaling limits (INF-SCALE-001).

Rules that apply here and are not repeated:

| Rule | Topic |
|---|---|
| SEC-ENV-001 | Environment isolation: development never uses production credentials; independent staging; restricted production access |
| SEC-ENV-002 | Assess configuration differences and permissive permissions between environments |
| SEC-SECRETS-001 | No secrets in source control or code |
| SEC-SECRETS-003 | Secrets manager with per-environment scoping, CI authentication, rotation, access control and auditability |
| SEC-BASE-013 | Assess infrastructure and network exposure, hosting configuration, TLS termination |
| SEC-BASE-011 | Trust boundaries and attack paths |
| GOV-AUTH-006 | No production change or deployment without explicit human authorization |
| REL-DEPLOY-003 | Assess environment separation and configuration management in the deployment process |
| CICD-PIPE-007 | How code moves between environments |

## Gaps

The sources do not cover infrastructure as code or network design beyond the security architecture view. These are recorded as gaps and are not invented here. Capacity planning is covered by PERF-ENG-008 (the estimate) and INF-SCALE-001 (scaling limits) (D-NEXT).

## Rules

### INF-ENV-001 · MUST

Record the environments the project actually uses (for example local development, development, testing, staging, production, CI/CD and preview environments). For each one, record the applications, databases and external providers it connects to, and how its secrets and configuration are supplied.

- **Concepts:** C146
- **Sources:** D11§5
- **Origin:** source
- **Status:** approved
- **Verification:** Environment map in the architecture owner artifact (K017).
- **Enforceability:** E-STRUCT
- **Checks:** —

### INF-ENV-002 · MUST

Before a design relies on a provider integration (for example a secrets manager syncing into a hosting platform), confirm from the provider's documentation or a test that the integration exists and works as needed. Never assume that a provider supports another tool natively.

- **Concepts:** —
- **Sources:** D11§5
- **Origin:** source
- **Status:** approved
- **Verification:** The design cites the documentation or test that confirms each integration.
- **Enforceability:** E-JUDG
- **Checks:** —

### INF-ENV-003 · MUST

Maintain a security and infrastructure architecture view that covers, where they apply: identity and authentication; authorization and access control; API security; database security; encryption; secrets management; network boundaries; rate limiting; data protection; backup and recovery; logging and auditing; vulnerability scanning; CI/CD security; and monitoring and incident response. The view shows where the trust boundaries lie, which flows carry sensitive data, and which surfaces are exposed to attack. Improvements recommended from it are based on the project's actual requirements.

- **Concepts:** —
- **Sources:** D11§8
- **Origin:** source
- **Status:** approved
- **Verification:** Security architecture view exists and covers each applicable area or marks it NOT_APPLICABLE.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The threat model (K039) builds on this view; trust-boundary analysis itself is SEC-BASE-011.

### INF-DR-001 · MUST

For each production data store, record a recovery time objective (how long restoration may take) and a recovery point objective (how much recent data may be lost), each with its source (REQ-ENG-007). A missing target is an outstanding question for the owner, never an invented number. Restore a backup into a separate, non-production environment on a schedule the project records, and compare the measured time and data loss with the targets. An authorized human runs a restore of real data; an agent only reads its record (GOV-AUTH-003). Restored personal data keeps the protection it has in production (K050).

Use more than one region only where a recovery, latency or data-location requirement cannot be met in one (ARC-DES-003).

- **Concepts:** —
- **Sources:** decision-log D-NEXT; discovery/scalability-pack.md
- **Origin:** new
- **Status:** approved
- **Verification:** Each production data store has both targets or an open question, and a dated restore record with measured results.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Backup security (access, exposure, ability to restore) stays with SEC-BASE-004. Approved by the KB maintainer on 2026-12-24 (D-NEXT, "Approve all").

### INF-SCALE-001 · MUST

Where the project has a load target (K046), record for each component that scales, automatically or by hand:

- the signal that triggers scaling, and the minimum and maximum size;
- how long new capacity takes to become useful, and how load is handled until then;
- the platform quotas and limits that cap it, each with its source and check date;
- the load its maximum size puts on each shared dependency (for example database connections, queue consumers or a third-party rate limit), compared with that dependency's limit;
- the cost at maximum size (INF-COST-003).

Set the maximum size so that no shared dependency exceeds its limit.

- **Concepts:** —
- **Sources:** decision-log D-NEXT; discovery/scalability-pack.md
- **Origin:** new
- **Status:** approved
- **Verification:** Scaling record per component; for each shared dependency, maximum instances × use per instance is at or below its limit.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by the KB maintainer on 2026-12-24 (D-NEXT, "Approve all").
