---
id: K111
title: Tooling Catalog
layer: reference
domains: [CQ, SEC, CICD, OBS]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: draft
version: 0.1.0
owner: unassigned
last_reviewed: 2026-11-17
depends_on: []
related: [K031, K032, K037, K047, K048, K062, K110]
sources: [C091, C092, C142, C220, D03 §7, D06 §5, D06 §6, D06 §10, D08 §8, D09 §5, D10 §3, discovery/duplicate-analysis.md CL-07, decision-log D-15 (revised), decision-log D-28, discovery/outdated-content.md §6.2]
supersedes: []
---

# Tooling Catalog

## Purpose

Standards and playbooks name **capabilities** ("secret detection"), not tools. This catalog maps each capability to candidate tools, so tool names, licences and costs are kept in one place and can change without touching any rule (CL-07).

This is a reference. It contains no rules. Choosing and adding a tool is governed by:
- GOV-PRIN-005: no dependency or tool without demonstrated need and a record;
- GOV-PRIN-006: prefer free and open-source tools;
- GOV-PRIN-021: disclose the cost class of any paid service first;
- CICD-GHA-005: the free default toolchain (D-15 revised, D-28);
- GOV-PRIN-007: adapt to the actual stack.

## How to read the status columns

| Column | Meaning |
|---|---|
| Default | **Yes**: in the D-15 (revised) default toolchain. **Optional**: may be used, never part of a gate. **Candidate**: named in the sources; choose per stack. |
| Licence / cost | Only what was verified in `outdated-content.md` §6.2 (2026-11-12). Anything else says **not verified**: check before adoption (GOV-PRIN-021). No prices are stated unless verified. |

## Code quality

| Capability | Tool | Stack | Default | Licence / cost | Source |
|---|---|---|---|---|---|
| Type checking | TypeScript compiler (`tsc`) | TypeScript | Candidate | not verified | D06 §5 |
| Lint | ESLint | JavaScript, TypeScript | Candidate | not verified | D06 §5 |
| Static analysis | PHPStan | PHP | Candidate | not verified | D06 §5 |
| Lint and format | Ruff | Python | Candidate | not verified | D06 §5 |
| Type checking | mypy | Python | Candidate | not verified | D06 §5 |
| Format | Prettier | JavaScript, TypeScript, others | Candidate | not verified | D06 §5 |
| Coding standard | PHP_CodeSniffer | PHP | Candidate | not verified | D06 §5 |
| Editor consistency | EditorConfig | Any | Candidate | not verified | D06 §5 |
| Lint, format, type-check (any other stack) | The stack's own linter, formatter and type checker | Per profile | **Yes** (D-15 revised) | Per tool, not verified | D06 §5, D10 §3 |
| Quality platform | SonarQube Community Build | Any | **Optional**: main-branch analysis only, never a gate | Free, open source. Branch and PR analysis, and PR quality-gate status, are listed only under the paid Developer edition (OUT-16). | D06 §5, D-15 revised |
| Quality platform | SonarQube Cloud | Any | **Optional** | Free tier for private projects up to 50k LOC; PR analysis on the free tier **not confirmed**. Team tier "from $34/month" (OUT-16, 2026-11-12). | D06 §5 |
| Quality platform | SonarQube Server Developer, Enterprise, Data Center | Any | Not default | Paid, per instance per year by LOC; no figures verified (OUT-16) | D06 §5 |
| In-editor issue detection | SonarQube for IDE (formerly SonarLint) | Any | **Optional** | not verified (OUT-12, not re-checked) | D03 §7 |
| Duplication and complexity metrics | — | — | **Gap** | The free default toolchain has none (D-15 revised). Left to stack profiles. | D10 §3 |
| Licence auditing | — | — | **Gap** | Capability named in D10 §3; no tool named in the sources. | D10 §3 |

## Security

| Capability | Tool | Stack | Default | Licence / cost | Source |
|---|---|---|---|---|---|
| SAST | Semgrep CE | Many languages | **Yes** | Engine under LGPL 2.1. Semgrep-maintained rules are under the **Semgrep Rules License v1.0**, which restricts use to internal, non-competing, non-SaaS contexts; internal CI use is fine. Cross-file taint analysis reportedly needs the paid platform (secondary sources). (OUT-14a) | D03 §7, D06 §6, D08 §8, D09 §5 |
| SAST / code security | GitHub CodeQL | Many languages | **Optional, public repositories only** (D-28) | Free on public repositories. Private repositories need paid GitHub Code Security; pricing **not verified** (OUT-14b). | D08 §8, D09 §5 |
| Secret detection | Gitleaks | Any | **Yes** | CLI under MIT. `gitleaks-action` needs a free licence key for organization accounts (OUT-14c). | D03 §7, D06 §6, D08 §8 |
| Dependency, container and configuration scanning | Trivy | Any | Candidate | not verified (OUT-14d) | D08 §8 |
| Dependency vulnerability monitoring | Dependabot | GitHub | **Yes** | not verified (OUT-14d) | D08 §8 |
| Dependency audit | npm audit | Node.js | **Yes** (stack-native audit) | not verified (OUT-14d) | D03 §7, D08 §8 |
| Dependency audit | Composer Audit | PHP | **Yes** (stack-native audit) | not verified (OUT-14d) | D08 §8 |
| DAST | ZAP (formerly "OWASP ZAP"; now "ZAP by Checkmarx", still an independent open-source project) | Web | **Yes**, authorized environments only (GOV-AUTH-003) | Open source (OUT-11). Latest stable seen: 2.17.0. | D03 §7, D08 §8, D09 §5 |
| Manual request testing | curl | Any | Candidate | not verified | D09 §5 |
| Manual client-side inspection | Browser developer tools | Web | Candidate | not verified | D09 §5 |
| Database and permission testing | Database-native testing tools (for example policy and permission checks of the database itself) | Per database | Candidate | Per tool, not verified | D03 §7, D09 §5 |

These tools do not cover the whole WSTG v4.2 methodology (D09 §5). Passing them proves nothing on its own (GOV-EVID-010).

## CI/CD

| Capability | Tool | Stack | Default | Licence / cost | Source |
|---|---|---|---|---|---|
| CI platform | GitHub Actions | GitHub | First profile (D-14, K062) | not verified | D03 §7 |
| Pre-commit checks | Git pre-commit hooks running the local check scripts | Any | Candidate | — | D03 §7 |

## Observability

Monitoring choices depend on the actual hosting. Do not assume root access, Docker, agents or server-level monitoring are available (D06 §10). The standard for this area is K047.

| Capability | Tool | Default | Licence / cost | Source |
|---|---|---|---|---|
| Dashboards | Grafana | Candidate | not verified | D06 §10 |
| Metrics | Prometheus | Candidate | not verified | D06 §10 |
| Telemetry collection | Grafana Alloy (successor to Grafana Agent) | Candidate | not verified (OUT-13, not re-checked) | D06 §10 |
| Telemetry standard | OpenTelemetry | Candidate | not verified | D06 §10 |
| Uptime monitoring | — | Gap | No tool named in the sources | D06 §10 |
| Error tracking | — | Gap | No tool named in the sources | D06 §10 |

## Categories without candidates

The rules require these capabilities to be evaluated, but no candidate is listed yet. Adding stack-neutral candidates, each with licence, cost and a `verified_on` date, is an approved research task (D-44, follow-up B7). Stack-specific test frameworks belong in technology profiles (K061).

| Capability | Rule | Status | Source |
|---|---|---|---|
| Unit and integration test frameworks | QA-STRAT-002 | Gap: per-stack, profile | D05 §6 |
| End-to-end test frameworks | QA-STRAT-002 | Gap | D05 §6 |
| Performance and load testing | QA-NFR-001 | Gap | D05 §6 |
| Accessibility testing | UX-A11Y-001 | Gap | D05 §6 |
| Code coverage | QA-STRAT-004 | Gap: per-stack, profile | D05 §6 |
| Build validation | CICD-PIPE-003 | Gap: project build tool | D05 §6 |
| Licence auditing | SEC-SUPPLY-004 | Gap | D10 §3 |
| Duplication and complexity metrics | CQ-QUAL-003 | Gap | D10 §3 |

## Maintenance

- Re-check each "not verified" entry before a project adopts that tool, and record the result here with the date and source URL.
- When a tool changes licence or pricing, update this catalog only. Rules cite capabilities, so they do not change.
