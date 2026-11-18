---
id: K047
title: Observability and Monitoring
layer: standard
domains: [OBS]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.1
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K012, K038, K111]
related: [K026, K027, K046, K049, K054, K064]
sources: [C220, C221, C222, C223, D06 §10, D10 §13, discovery/missing-coverage.md GAP-OBS]
supersedes: []
---

# Observability and Monitoring

## Purpose

This standard covers visibility into the health of a running application: logging, health checks, monitoring of jobs and backups, dashboards and alerts. It consolidates D06 §10 and D10 §13.

Candidate monitoring tools (Grafana, Prometheus, Grafana Alloy, OpenTelemetry, uptime and error-tracking services) are listed in K111 with their licence status. Rules here name capabilities, not tools.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| SEC-LOG-001 | Logs never contain passwords, tokens, secrets or personal data |
| SEC-LOG-002 | Security logging and alerting: authentication, authorization, admin actions, audit trails, log integrity |
| GOV-AUTH-009 | Production telemetry used as evidence is read-only and explicitly authorized |
| AI-LLMSEC-008 | Audit log of agent tool calls |
| GOV-PRIN-006, GOV-PRIN-021 | Prefer free tools; disclose cost classes before adding a paid service |
| GOV-PRIN-007 | Adapt controls to the actual stack |

## Gaps

The sources do not cover these. They are marked here, not invented:

| Gap | State |
|---|---|
| Service-level indicators and objectives | Minimal rule OBS-MON-007 (origin new); no default targets |
| Log schema | Minimal rule OBS-MON-008 (origin new) |
| Alert design | Minimal rule OBS-MON-006 (origin new) |
| Incident response (severity levels, roles, communication, post-incident review) | **Out of scope here.** Belongs to K027 (planned gap, GAP-IR). D10 §13's "Incident procedures" item waits for it. |

## Rules

### OBS-MON-001 · MUST

Assess, and implement where appropriate for the components that exist:

- structured application logging;
- error reporting and error tracking;
- application health checks;
- API monitoring, including latency;
- performance monitoring;
- background job monitoring;
- cron and scheduled-task monitoring;
- database monitoring and metrics;
- backup monitoring;
- uptime monitoring;
- infrastructure metrics;
- alerting.

- **Concepts:** C222
- **Sources:** D10§13; D06§10
- **Origin:** source
- **Status:** approved
- **Verification:** Observability assessment records each applicable item and its current state.
- **Enforceability:** E-JUDG
- **Checks:** —

### OBS-MON-002 · MUST

Evaluate whether candidate monitoring tools (K111) suit the project before recommending them. Base the evaluation on the actual hosting environment, cost class and existing tooling.

- **Concepts:** C220
- **Sources:** D06§10
- **Origin:** source
- **Status:** approved
- **Verification:** Recommendation record lists the alternatives considered and why the chosen tool fits the host.
- **Enforceability:** E-JUDG
- **Checks:** —

### OBS-MON-003 · MUST

Adapt monitoring to the actual hosting environment. Do not assume that root access, Docker, monitoring agents or server-level monitoring are available: confirm what the host permits before recommending a mechanism that needs them.

- **Concepts:** C223
- **Sources:** D06§10
- **Origin:** source
- **Status:** approved
- **Verification:** Monitoring design states the host's capabilities and their evidence.
- **Enforceability:** E-JUDG
- **Checks:** —

### OBS-MON-004 · MUST

Design dashboards, for the areas the project has, covering:

1. application health;
2. API performance;
3. error rates;
4. database performance;
5. security events;
6. infrastructure availability.

- **Concepts:** C221
- **Sources:** D06§10
- **Origin:** source
- **Status:** approved
- **Verification:** Dashboard inventory against this list, with NOT_APPLICABLE justifications.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Graded MUST under D-30 (plain imperative "Design dashboards for"), although the concept register marks C221 as recommended.

### OBS-MON-005 · MUST

Define operational metrics and actionable alerts for the running application.

- **Concepts:** C222
- **Sources:** D10§13
- **Origin:** source
- **Status:** approved
- **Verification:** Metrics and alert inventory exists.
- **Enforceability:** E-STRUCT
- **Checks:** —

### OBS-MON-006 · MUST

Every alert has an owner, a stated condition and threshold, and a linked response procedure. An alert that needs no action is removed or turned into a dashboard signal.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-OBS; D10§13
- **Origin:** new
- **Status:** approved
- **Verification:** Alert inventory review: owner, condition, threshold and procedure per alert.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Makes D10 §13's "actionable alerts" concrete (GAP-OBS alert design). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### OBS-MON-007 · SHOULD

For each user-critical service, define service-level indicators and objectives together with the service owner. Objectives come from documented targets only (QA-NFR-001); a missing target is recorded as open, never invented.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-OBS; outdated-content.md OUT-19
- **Origin:** new
- **Status:** approved
- **Verification:** SLO register review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-OBS (SLIs and SLOs). No default targets are set. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### OBS-MON-008 · SHOULD

Use one structured log format across the project's services. Each entry carries at least a timestamp, a level, the service name, an event name and a correlation or request ID. Fields that could carry secrets or personal data are excluded (SEC-LOG-001).

- **Concepts:** C222
- **Sources:** missing-coverage.md GAP-OBS; D10§13
- **Origin:** new
- **Status:** approved
- **Verification:** Log sample review against the field list.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** GAP-OBS (log schema). Minimal field set only. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).
