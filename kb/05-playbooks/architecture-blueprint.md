---
id: K078
title: Architecture Blueprint, Providers and Costs
layer: playbook
domains: [ARC, INF, INF-COST]
scope: universal
modes: [brownfield-audit, brownfield-feature]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K070, K030, K049, K052, K036, K048, K026, K017]
related: [K039, K023, K046]
sources: [D11, decision-log D-NEXT]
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

Load these KB documents, plus their `depends_on` closure: K070, K030, K049, K052, K036, K048, K026, K017.

## Conditional context

| Condition | Documents or sections |
|---|---|
| The project has a load target (K046) (D-NEXT) | K046 |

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
| ARC-DES-004 | component attributes |
| ARC-DES-005 | data flows |
| ARC-DES-006 | existing vs proposed diagrams |
| ARC-DES-007 | diagram formats |
| ARC-DES-008 | optimization review |
| ARC-DES-009 | recommendation record |
| ARC-DES-010 | keep technologies without justification |
| CICD-PIPE-007 | environment flow |
| CICD-PIPE-008 | pipeline assessment |
| REL-DEPLOY-003 | deployment assessment |
| INF-ENV-001 | environment map |
| INF-ENV-002 | verify integrations |
| INF-ENV-003 | security architecture view |
| INF-COST-001 | provider inventory |
| INF-COST-002 | official pricing |
| INF-COST-003 | cost scenarios |
| INF-COST-004 | cost classes |
| SEC-TM-001 | threat-model triggers |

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
2. **System architecture.** Record every component with the attributes in ARC-DES-004. Draw existing and proposed architecture per ARC-DES-006 and ARC-DES-007.
3. **Data flows** (ARC-DES-005). Use separate diagrams for complex processes.
4. **SDLC and deployment.** Document the flow between environments (CICD-PIPE-007) and assess the pipeline (CICD-PIPE-008) and the deployment process (REL-DEPLOY-003).
5. **Environments and secrets.** Map environments to resources and providers (INF-ENV-001), verifying integration capabilities rather than assuming them (INF-ENV-002). Describe the secrets-manager design (SEC-SECRETS-003). Which product to use is settled in a technology profile (GOV-PROF-004).

   **INFO** (D11 §5, non-binding example, D-44): if the project uses Doppler, cover its project and environment structure; secret references and configuration; local developer access; CI/CD authentication; staging and production deployment integration; secret rotation; access control; auditability; and prevention of credential exposure.
6. **Provider inventory** (INF-COST-001). Note overlaps and elimination candidates.
7. **Pricing and cost scenarios**, from official sources only (INF-COST-002), with the scenarios in INF-COST-003 and the cost classes in INF-COST-004.
8. **Security architecture** (INF-ENV-003). Mark trust boundaries, sensitive data flows and attack surfaces as input to the threat model (K039, SEC-TM-001).
9. **Optimization review** (ARC-DES-008). Record each recommendation in the ARC-DES-009 format. Keep existing technologies unless ARC-DES-010's justification exists.
10. **Roadmap.** Separate items that are already implemented, partially implemented, missing, recommended, and optional future work. Turn every actionable item into a K091 task, with expected benefit and cost implications in `priority_rationale`. Default priority order is by dependency (D-18).

    **INFO** (D11 §12, example order, D-44; D-18 dependency ordering stays the rule): critical security issues; infrastructure reliability; environment isolation; CI/CD automation; testing and quality; monitoring and observability; cost optimization; scalability improvements.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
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
    "K048",
    "K026",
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
    "SEC-BASE-011",
    "ARC-DES-004",
    "ARC-DES-005",
    "ARC-DES-006",
    "ARC-DES-007",
    "ARC-DES-008",
    "ARC-DES-009",
    "ARC-DES-010",
    "CICD-PIPE-007",
    "CICD-PIPE-008",
    "REL-DEPLOY-003",
    "INF-ENV-001",
    "INF-ENV-002",
    "INF-ENV-003",
    "INF-COST-001",
    "INF-COST-002",
    "INF-COST-003",
    "INF-COST-004",
    "SEC-TM-001"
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
