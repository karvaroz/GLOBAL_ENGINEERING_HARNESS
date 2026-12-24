---
id: K052
title: Cost and Provider Management
layer: standard
domains: [INF, INF-COST]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K010, K012]
related: [K030, K049, K078, K111, K046]
sources: [C250, C251, C252, C253, D11 §6, D11 §7, D10 §17, decision-log D-NEXT]
supersedes: []
---

# Cost and Provider Management

## Purpose

This standard covers how providers are inventoried and how costs are researched and presented. It consolidates D11 §6–7 and the cost item of D10 §17.

This document never states prices. Its rules require prices to come from official sources with a URL and a check date, so that cost figures in a project can be traced and re-checked.

Rules that apply here and are not repeated:

| Rule | Topic |
|---|---|
| GOV-PRIN-006 | Prefer free and open-source tools when they meet the requirement |
| GOV-PRIN-021 | Before introducing a paid service: cost class, benefit, alternatives |
| GOV-EVID-007 | Never fabricate evidence, including prices |
| GOV-EVID-002 | Label facts, assumptions, recommendations and unknowns |
| ARC-DES-008 | Assess unnecessary subscriptions, overlapping providers and cost-reduction opportunities |
| ARC-DES-009 | Recommendation record, including cost implications |

## Rules

### INF-COST-001 · MUST

Keep an inventory of every provider and technology the project uses, recording for each: provider, service, purpose, current plan, recommended plan and dependencies. Classify each entry as an existing subscription, a free service, a paid service or a usage-based service, and flag services whose functionality overlaps and services that could be eliminated. Do not assume that a provider requires a paid subscription.

- **Concepts:** C250
- **Sources:** D11§6
- **Origin:** source
- **Status:** approved
- **Verification:** Provider inventory in the architecture owner artifact (K017).
- **Enforceability:** E-STRUCT
- **Checks:** —

### INF-COST-002 · MUST

Take every price from the provider's official website. For each provider record: the official product name; the pricing page URL; the available and recommended plans; the free tier; monthly and annual prices; usage-based pricing, included quotas, limits and overage fees; additional costs; upgrade requirements; and the date the pricing was checked. Mark each figure as verified, estimated or assumed. Never invent a price, plan name or provider capability.

- **Concepts:** C251
- **Sources:** D11§7
- **Origin:** source
- **Status:** approved
- **Verification:** Every price carries a URL, a check date and a verified / estimated / assumed label.
- **Enforceability:** E-STRUCT
- **Checks:** —

### INF-COST-003 · MUST

When a cost analysis is produced, calculate in USD: the minimum viable infrastructure cost; the recommended production infrastructure cost; the expected monthly and annual operating cost; and the potential cost at increased usage or scale. Where the project has a load target (K046), also give the cost at average and at peak load, and the cost per unit that matters to the business (for example per active user, request, transaction or tenant), using the volumes of the capacity estimate (PERF-ENG-008). Name the cost that grows fastest with load.

- **Concepts:** C252
- **Sources:** D11§7
- **Origin:** source
- **Status:** approved
- **Verification:** Cost analysis contains the five figures, each traceable to INF-COST-002 entries; with a load target, also the average-load, peak-load and unit costs.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** D11 states these as imperatives, so D-30 grades them MUST; the concept register lists C252 as recommended. Load and unit costs added on 2026-12-24 (D-NEXT, "Approve all").

### INF-COST-004 · MUST

In a cost analysis, separate fixed recurring costs, variable usage costs, one-time costs, optional services, development-only costs and production costs.

- **Concepts:** C253
- **Sources:** D11§7; D10§17
- **Origin:** source
- **Status:** approved
- **Verification:** Cost analysis groups costs by these classes.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** These classes describe how a cost behaves; GOV-PRIN-021's classes (free, usage-limited, paid, recurring) describe what a tool costs to adopt. Both apply.
