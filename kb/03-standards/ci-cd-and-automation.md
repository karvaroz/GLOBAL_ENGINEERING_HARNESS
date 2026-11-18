---
id: K048
title: CI/CD and Automation
layer: standard
domains: [CICD]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K010, K011, K012, K015]
related: [K026, K031, K037, K045, K062, K100, K111]
sources: [C231, C232, C233, C235, C236, C237, D03 §7, D05 §6, D05 §13, D06 §8, D10 §4, D11 §4]
supersedes: []
---

# CI/CD and Automation

## Purpose

This is the platform-neutral standard for automated engineering checks: local scripts, CI, check placement by stage, enforcement modes, and the documented SDLC flow. It consolidates D05 §6 and §13, D06 §8, D10 §4, D11 §4 and D03 §7.

Platform specifics live in technology profiles. For GitHub Actions, K062 implements this standard:

| Concern | Neutral rule (here) | GitHub Actions implementation (K062) |
|---|---|---|
| Local scripts | CICD-PIPE-001 | — |
| CI runs the same checks as local scripts | CICD-PIPE-002 | CICD-GHA-007 |
| Check set on pull requests | CICD-PIPE-003 (stage B) | CICD-GHA-001 |
| Quality gates and required checks | CICD-PIPE-004 | CICD-GHA-006, CICD-GHA-008 |
| Report-only to blocking | CICD-PIPE-005, CICD-PIPE-006 | CICD-GHA-008 (baselining) |
| No automatic production deploy | GOV-AUTH-006 | CICD-GHA-002 |

A project on another CI platform gets its own profile (K061) that implements the same neutral rules.

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-AUTH-006 | No production deployment without explicit human authorization; CI/CD never deploys to production automatically |
| GOV-PRIN-010 | Never hide failures, suppress findings or lower thresholds to pass |
| GOV-EXC-001 … 004 | Waivers for exceptions to MUST rules, expiry and review |
| GOV-PRIN-006, GOV-PRIN-021 | Prefer free tools; disclose cost classes before adding paid services |
| GOV-PRIN-008 | Reuse the existing CI/CD platform and tools before adding new ones |
| SEC-SUPPLY-002, SEC-SUPPLY-003 | Dependency vulnerability review before merge; pipeline integrity |
| QA-REL-001 | Release readiness gates (K045) |

Release, deployment and rollback are in K026. Tool choices per capability are in K111.

## Rules

### CICD-PIPE-001 · MUST

Create reusable scripts that run the project's checks locally. The scripts:

- give clear terminal output;
- return meaningful exit codes;
- print actionable error messages;
- produce reproducible results;
- produce reports and artifacts where useful;
- never expose secrets;
- add no unnecessary paid services;
- are compatible with the existing environment.

- **Concepts:** C232
- **Sources:** D05§6
- **Origin:** source
- **Status:** approved
- **Verification:** Run each script; check exit code on a passing and a failing case.
- **Enforceability:** E-DET
- **Checks:** —

### CICD-PIPE-002 · MUST

Create CI/CD workflows, on the project's existing CI/CD platform, that run the same checks as the local scripts automatically.

- **Concepts:** C232
- **Sources:** D05§6; D06§8; D10§4
- **Origin:** source
- **Status:** approved
- **Verification:** Compare the CI job definitions with the local scripts.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** CICD-GHA-007 is the GitHub Actions implementation of this rule.

### CICD-PIPE-003 · MUST

Establish the checks that apply to the actual stack at each stage:

- **A. Local development:** syntax validation, linting, formatting, static analysis, unit tests, secret scanning, dependency checks.
- **B. Pull requests and commits:** automated quality checks, security scanning, integration tests, regression tests, database validation, build validation, artifact validation.
- **C. Release preparation:** build reproducibility, environment configuration validation, migration validation, dependency verification, secret exclusion, deployment readiness.
- **D. Production:** application health, error monitoring, scheduled jobs, backup verification, integration health, performance monitoring.

Record the reason for any listed check that is not applicable (GOV-PRIN-007).

- **Concepts:** C231
- **Sources:** D10§4
- **Origin:** source
- **Status:** approved
- **Verification:** Check placement table in the project's CI/CD documentation.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Production-stage checks (D) are run by monitoring (K047), not by the deployment pipeline.

### CICD-PIPE-004 · MUST

Define the mandatory controls and configure automated enforcement for: local validation, CI validation, pull-request requirements, security gates, testing gates and deployment validation. Exceptions follow K015.

- **Concepts:** —
- **Sources:** D05§13
- **Origin:** source
- **Status:** approved
- **Verification:** Enforcement configuration review (required checks, gate settings).
- **Enforceability:** E-DET
- **Checks:** —

### CICD-PIPE-005 · MUST

When a project has existing problems, start a new check in baseline (report-only) mode to document them. Move it to blocking enforcement progressively.

- **Concepts:** C233
- **Sources:** D05§13; D10§3
- **Origin:** source
- **Status:** approved
- **Verification:** Each check's mode is visible in the CI configuration.
- **Enforceability:** E-STRUCT
- **Checks:** —

### CICD-PIPE-006 · SHOULD

Keep a list of checks with each check's mode (report-only or blocking) and the condition or date for moving a report-only check to blocking.

- **Concepts:** C233
- **Sources:** D05§13
- **Origin:** new
- **Status:** approved
- **Verification:** Check list review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The sources require progressive enforcement but no record of it. Approved by Karina Vargas Rios on 2026-11-17 (D-35, W4 batch 1 approval pack).

### CICD-PIPE-007 · MUST

Document exactly how code moves between environments, adapting the reference flow to the actual project. The reference flow has these stages, in order:

1. Develop: the code editor or IDE and the local environment.
2. Integrate: version control, a feature branch, then a pull request.
3. Check: the automated CI/CD checks, then code review.
4. Stage: deployment to staging, then integration and end-to-end testing.
5. Release: approval, then the production deployment.
6. Operate: validation after deployment, monitoring, and rollback when needed.

- **Concepts:** C235
- **Sources:** D11§4
- **Origin:** source
- **Status:** approved
- **Verification:** SDLC diagram or description exists and matches the CI/CD configuration.
- **Enforceability:** E-STRUCT
- **Checks:** —

### CICD-PIPE-008 · MUST

Assess and record for the project: the Git branching strategy, repository structure, CI/CD provider, build processes, unit and integration tests, E2E and regression tests, security scanning, code-quality checks, deployment triggers, approval gates, database migrations, rollback procedures and release management.

- **Concepts:** C237
- **Sources:** D11§4
- **Origin:** source
- **Status:** approved
- **Verification:** Discovery or architecture report section.
- **Enforceability:** E-JUDG
- **Checks:** —

### CICD-PIPE-009 · MUST

Assess the developer setup and recommend a practical configuration for: local development, the existing IDE, terminal commands, Git pre-commit checks, the existing CI platform, automated dependency scanning, security scanning, test execution and build validation. Distinguish free capabilities, paid features and external service costs.

- **Concepts:** C236
- **Sources:** D03§7
- **Origin:** source
- **Status:** approved
- **Verification:** Audit or bootstrap report section.
- **Enforceability:** E-JUDG
- **Checks:** —
