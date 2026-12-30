---
id: K061
title: Profile Template
layer: profile
domains: [GOV, GOV-PROF]
scope: template
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K001, K010, K012, K013]
related: [K062, K060, K064, K065, K066, K111, K051]
sources: [C089, D05 §5, decision-log D-14, decision-log D-127]
supersedes: []
---

# Profile Template

## Purpose

A technology profile applies the universal standards (layer 3) to one technology in the project's stack: a language, framework, database, CI platform, cloud or hosting provider, and so on. D05 §5 asks for "dedicated profiles based on the technologies discovered". Under D-14, universal standards name only capabilities; tool and vendor names live in profiles and in the tooling catalog (K111).

This document is the template every profile follows. The first profile is K062 (GitHub Actions); the second is K063 (PHP / Composer); the third is K060 (Supabase / PostgreSQL, D-50); the fourth is K064 (Vercel, D-57); the fifth is K065 (Next.js, D-66). K066 (browser JavaScript without a framework or build step) was added in D-129.

## Profile structure

A profile is a KB document (K001) with `layer: profile` and `scope: tech`. Its `depends_on` lists the standards it implements. It contains these sections:

| Section | Content | Required |
|---|---|---|
| Purpose | Which technology, when the profile applies, which standards it implements | Yes |
| Implements | Table: universal rule ID → profile rule ID(s) that implement or tighten it | Yes |
| Recommended architecture | Technology-specific architecture guidance | Per GOV-PROF-002 |
| Layout and conventions | A default for each convention topic (K031) that this technology decides, with its source. Defaults are for new projects; an existing project keeps its own | Per GOV-PROF-002 |
| Coding standards | Conventions, linters, formatters, type checking | Per GOV-PROF-002 |
| Security requirements | Technology-specific controls for K032–K039, K054 | Per GOV-PROF-002 |
| Testing strategy | How K045 applies to this technology | Per GOV-PROF-002 |
| Performance considerations | Technology-specific performance concerns | Per GOV-PROF-002 |
| Recommended tooling | Tools, with licence and cost class from K111 | Per GOV-PROF-002 |
| Automated checks | Check IDs, with the stage (CICD-PIPE-003) and mode (report-only or blocking) | Per GOV-PROF-002 |
| Compatibility requirements | Supported versions, platforms and interoperability constraints | Per GOV-PROF-002 |
| Rules | Profile rules in the K001 rule format | Yes |

A section that does not apply to the technology says NOT_APPLICABLE with a one-line justification (GOV-EVID-008). For example, a CI-platform profile has no frontend performance section.

## Rules

### GOV-PROF-001 · MUST

Create a technology profile only for a technology the project actually uses and that needs technology-specific guidance. Candidates include the programming language, frontend and backend frameworks, database, API technology, cloud provider, hosting environment, infrastructure, authentication provider, storage, messaging and queues, and build and deployment tools. Never introduce a technology because it appears in this list.

- **Concepts:** C089
- **Sources:** D05§5
- **Origin:** source
- **Status:** approved
- **Verification:** Each profile maps to an entry in the discovery inventory.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-PROF-002 · MUST

Each profile defines its recommended architecture, layout and conventions, coding standards, security requirements, testing strategy, performance considerations, recommended tooling, automated checks and compatibility requirements, or marks a section NOT_APPLICABLE with a justification.

- **Concepts:** C089
- **Sources:** D05§5
- **Origin:** source
- **Status:** approved
- **Verification:** Section inventory of each profile against the template.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-PROF-003 · MUST

A profile implements or tightens universal rules; it never relaxes them. A profile rule may not lower a MUST to SHOULD or MAY, narrow a MUST rule's scope, or remove a required item. Every profile rule names the universal rule(s) it implements or tightens, in the profile's "Implements" table or in the rule's Sources. A real conflict between a universal MUST rule and a technology's constraints is handled by a waiver (K015), never by the profile.

- **Concepts:** —
- **Sources:** knowledge-architecture.md K061; missing-coverage.md GAP-CODE
- **Origin:** new
- **Status:** approved
- **Verification:** Review of each profile rule against the universal rule it cites.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** The "never relax" principle is stated in K062's Purpose and in the planned architecture, but in no source prompt or decision. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### GOV-PROF-004 · MUST

Require specific tools, products and vendors only in technology profiles and in the tooling catalog (K111). Universal standards name capabilities; a product may appear in them only as an explicit, non-binding example ("for example …") that does not make the product a requirement.

- **Concepts:** —
- **Sources:** decision-log D-14
- **Origin:** decision
- **Status:** approved
- **Verification:** Review of universal standards for product names outside examples marked INFO.
- **Enforceability:** E-JUDG
- **Checks:** —
