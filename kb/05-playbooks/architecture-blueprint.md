---
id: K078
title: Architecture Blueprint, Providers and Costs
layer: playbook
domains: [ARC, INF, INF-COST]
scope: universal
modes: [brownfield-audit, brownfield-feature]
status: draft
version: 0.1.0
owner: unassigned
last_reviewed: 2026-11-12
depends_on: [K070, K030, K049, K052, K036, K048, K026, K017]
related: [K039, K023]
sources: [D11]
supersedes: []
---

# Architecture Blueprint, Providers and Costs

## Purpose

Produce a visual and technical blueprint of the whole technology ecosystem: architecture, data flows, SDLC and CI/CD, environments and secrets, providers and verified costs, and security architecture. Existing and proposed states are kept clearly apart. The result is the architecture owner artifact (K017).

## When to use

When a project needs an architecture and cost baseline, before infrastructure decisions, or when onboarding stakeholders.

**Modes:** brownfield-audit, brownfield-feature

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `pricing_date` | yes | Date pricing is checked (all prices carry it) |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K030, K049, K052, K036, K017.

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| GOV-PRIN-001 | inspect first |
| GOV-PRIN-002 | never invent |
| GOV-AUTH-001 | read-only tier |
| GOV-AUTH-002 | forbidden in read-only |
| GOV-EVID-001 | evidence for every claim |
| GOV-EVID-002 | facts vs assumptions |
| GOV-PRIN-017 | no secrets in outputs |
| GOV-PRIN-020 | report limitations |
| GOV-EVID-007 | no fabricated prices |
| GOV-PRIN-021 | cost disclosure |
| GOV-PRIN-003 | preserve functionality |
| GOV-PRIN-009 | record decisions |
| GOV-PRIN-019 | preserve documentation |
| GOV-SSOT-003 | docs match implementation |
| GOV-AUTH-006 | no deployments |
| SEC-ENV-001 | environment isolation |
| SEC-SECRETS-001 | no committed secrets |
| SEC-SECRETS-003 | secrets manager |
| SEC-BASE-011 | trust boundaries |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)
- Read official provider pricing pages

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Infrastructure changes or deployments

## Procedure

1. **Discover** (K070 with the `architecture` extension). Classify every fact as CONFIRMED, INFERRED, PROPOSED or UNKNOWN (`provenance`, K013).
2. **System architecture.** For each component, record: name, technology, provider, purpose, environment, inbound and outbound connections, data exchanged, dependencies and security considerations. Show every path with directional arrows.
3. **Data flows.** Cover user requests, authentication, frontend↔backend, APIs, business logic, database, external providers, webhooks, jobs, notifications, file processing, errors, and logging. Mark each flow as synchronous or asynchronous. Show where information originates, travels, is processed, stored and retrieved. Use separate diagrams for complex processes.
4. **SDLC and deployment.** Local development → IDE → local environment → version control → feature branches → pull request → automated CI checks → code review → staging → integration and E2E tests → approval → production → post-deployment validation → monitoring and rollback. Adapt the flow to the project. Identify the branching strategy, CI provider, builds, tests, scans, triggers, approval gates, migrations, rollback and release management.
5. **Environments and secrets.** Map local, development, test, staging, production, CI and preview environments to the resources and providers they use. Describe the secrets-manager design (SEC-SECRETS-003). If the project uses Doppler, cover project and environment structure, references, developer access, CI authentication, staging and production integration, rotation, access control, auditability and leak prevention. Verify integration capabilities; do not assume them.
6. **Provider inventory:** Provider | Service | Purpose | Current Plan | Recommended Plan | Dependencies. Mark each as free, paid or usage-based, and note overlaps and elimination candidates.
7. **Pricing**, from official sources only. Record: product, pricing URL, plans, recommended plan, free tier, monthly and annual price, usage pricing, quotas, limits, overages, extras, and upgrade triggers. Calculate:
   - A. minimum viable cost;
   - B. recommended production cost;
   - C. monthly operating cost;
   - D. annual operating cost;
   - E. cost at scale.

   Separate fixed, variable, one-time, optional, development-only and production costs. Use USD. Date every price and mark it as verified or estimated.
8. **Security architecture.** Cover identity, authorization, API, database, encryption, secrets, network boundaries, rate limiting, data protection, backup, logging, scanning, CI/CD security and incident response. Mark trust boundaries, sensitive data flows and attack surfaces (input to K039).
9. **Optimization review.** Look for redundant technologies, unnecessary subscriptions, overlaps, missing integrations, single points of failure, security weaknesses, bottlenecks, scalability limits, complexity, vendor lock-in, and opportunities for automation and cost reduction. For each recommendation, record: current situation, problem, proposal, justification, cost, risks and priority. Do not replace existing technologies without a clear technical or financial justification.
10. **Roadmap.** Separate items that are already implemented, partially implemented, missing, recommended, and optional future work. Turn every actionable item into a K091 task, with expected benefit and cost implications in `priority_rationale`. Default priority order is by dependency (D-18).

## Outputs

| Output | Format / schema | Default location (D-08) |
|---|---|---|
| Diagram: system architecture | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/system-architecture.mmd` |
| Diagram: provider ecosystem | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/provider-ecosystem.mmd` |
| Diagram: data flow | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/data-flow.mmd` |
| Diagram: CI/CD pipeline | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/cicd-pipeline.mmd` |
| Diagram: environments | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/environment-architecture.mmd` |
| Diagram: secrets management | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/secrets-management.mmd` |
| Diagram: security architecture | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/security-architecture.mmd` |
| Diagram: deployment | Mermaid (.mmd), editable; legend required | `docs/architecture/diagrams/deployment-architecture.mmd` |
| Architecture docs | Markdown | `docs/architecture/` (README, executive-overview, system-architecture, technology-inventory, provider-inventory, provider-pricing, integrations, data-flows, infrastructure, environments, secrets-management, deployment-architecture, security-architecture) |
| Roadmap tasks | K091 | `docs/engineering/implementation-plan.md` (single home, D-08); `docs/architecture/implementation-roadmap.md` is a link stub only |
| Risks and recommendations | Register | `docs/registers/risks.md` (K017); `docs/architecture/risks-and-recommendations.md` is a link stub only |
| Decisions | ADR (K023) | `docs/architecture/decisions/` |

## Completion criteria

- [ ] Diagrams use a legend and distinct styles for existing vs proposed components, external providers, internal services, databases, security boundaries, and development/staging/production environments
- [ ] Diagrams are not overcrowded and are readable by non-technical stakeholders
- [ ] Every price has a source URL and check date
- [ ] No fabricated plans or capabilities
- [ ] A reader can answer the D11 §14 questions: how the system works, which technologies are used, why each provider is needed, how everything connects, how data moves, how environments are isolated, how secrets are managed, how development becomes production, what it costs, what needs improvement, and how it can evolve

## Final report

Present the work in this order: **first** discovery findings, **then** the proposed architecture and diagrams, **then** documentation and cost analysis. Wait for approval before any change.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-architecture-blueprint",
  "name": "Architecture Blueprint, Providers and Costs",
  "purpose": "Produce a visual and technical blueprint of the whole technology ecosystem: architecture, data flows, SDLC and CI/CD, environments and secrets, providers and verified costs, and security architecture. Existing and proposed states are kept clearly apart. The result is the architecture owner artifact (K017).",
  "when_to_use": "When a project needs an architecture and cost baseline, before infrastructure decisions, or when onboarding stakeholders.",
  "modes": [
    "brownfield-audit",
    "brownfield-feature"
  ],
  "required_context": [
    "K070",
    "K030",
    "K049",
    "K052",
    "K036",
    "K017"
  ],
  "inspection_procedure": [
    "K070 architecture extension",
    "Official pricing pages"
  ],
  "required_evidence": [
    "file/config per component",
    "pricing URL + date"
  ],
  "applicable_standards": [
    "GOV-PRIN-001",
    "GOV-PRIN-002",
    "GOV-AUTH-001",
    "GOV-AUTH-002",
    "GOV-EVID-001",
    "GOV-EVID-002",
    "GOV-PRIN-017",
    "GOV-PRIN-020",
    "GOV-EVID-007",
    "GOV-PRIN-021",
    "GOV-PRIN-003",
    "GOV-PRIN-009",
    "GOV-PRIN-019",
    "GOV-SSOT-003",
    "GOV-AUTH-006",
    "SEC-ENV-001",
    "SEC-SECRETS-001",
    "SEC-SECRETS-003",
    "SEC-BASE-011"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)",
    "Read official provider pricing pages"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Infrastructure changes or deployments"
  ],
  "execution_steps": [
    "Discover",
    "Architecture",
    "Data flow",
    "SDLC",
    "Environments",
    "Providers",
    "Pricing",
    "Security",
    "Optimization",
    "Roadmap"
  ],
  "validation_requirements": [
    "Diagrams use a legend and distinct styles for existing vs proposed components, external providers, internal services, databases, security boundaries, and development/staging/production environments",
    "Diagrams are not overcrowded and are readable by non-technical stakeholders",
    "Every price has a source URL and check date",
    "No fabricated plans or capabilities",
    "A reader can answer the D11 §14 questions: how the system works, which technologies are used, why each provider is needed, how everything connects, how data moves, how environments are isolated, how secrets are managed, how development becomes production, what it costs, what needs improvement, and how it can evolve"
  ],
  "expected_report_format": "docs/architecture/ set",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "repo_path",
      "description": "Project root",
      "required": true
    },
    {
      "name": "pricing_date",
      "description": "Date pricing is checked (all prices carry it)",
      "required": true
    }
  ],
  "outputs": [],
  "depends_on": [
    "K070",
    "K030",
    "K049",
    "K052",
    "K036",
    "K048",
    "K026",
    "K017"
  ]
}
```
