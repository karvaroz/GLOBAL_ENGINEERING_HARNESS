---
id: K042
title: Frontend Engineering
layer: standard
domains: [FE]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K023, K035, K043, K044, K046]
related: [K040, K034, K031, K045, K079, K098]
sources: [D10 §2, D10 §7, D10 §8, D10 §16, D03 §5, D13 §3, D07 §9, discovery/missing-coverage.md GAP-BE / GAP-FE]
supersedes: []
---

# Frontend Engineering

## Purpose

This standard covers the engineering side of user-facing code. The sources treat the frontend mostly through other lenses (UX, accessibility, performance, client-side security), so this document is chiefly an index to where each frontend concern lives, plus the assessment the sources state for frontend code (FE-ENG-001) and the rule for recording frontend architecture decisions (FE-ENG-002).

## Where frontend concerns live

| Concern | Home |
|---|---|
| Usability, interaction states, design system | K043 (UX-UI-*, UX-DS-*) |
| Accessibility | K044 (UX-A11Y-*) |
| Frontend performance: loading time, bundle and asset size, images, rendering, network requests | K046 |
| Client-side security: DOM vulnerabilities, client storage, web messaging, clickjacking | SEC-CLIENT-001 |
| Frontend restrictions are not access controls; the backend enforces them | SEC-AUTHZ-002 |
| Browser caching of sensitive data | SEC-BASE-005 |
| Code quality: linting, types, duplication | K031 |
| Measurable non-functional tests (browser compatibility, responsiveness), using documented thresholds only | QA-NFR-001 |
| Backend contracts the frontend depends on | K040; changes need approval (GOV-AUTH-008) |
| Frontend architecture decisions: rendering model, state, routing, data fetching, budgets | FE-ENG-002, recorded as ADRs (K023) |

## Frontend architecture (GAP-FE)

The sources name frontend architecture, state management and performance as things to review (D10 §2, §7) but prescribe no choice. The KB does not prescribe one either. The project records its decisions as ADRs (FE-ENG-002). Budgets come only from documented project thresholds (QA-NFR-001). Framework-specific guidance belongs in technology profiles (K061).

## Rules

### FE-ENG-001 · MUST

Assess the frontend code for:

- component structure, reusability and duplicated implementations;
- consistency between components and the design system (K043);
- how components call backend services, including the handling of failed and slow calls;
- client-side validation and the feedback it gives.

- **Concepts:** —
- **Sources:** D13§3; D10§8
- **Origin:** source
- **Status:** approved
- **Verification:** Frontend section of the audit report.
- **Enforceability:** E-JUDG
- **Checks:** —

### FE-ENG-002 · MUST

Record the project's frontend architecture decisions as ADRs (K023, template K098). Cover each of these:

- the rendering model: client-side, server-side, static or mixed, and where the server/client boundary lies;
- state management: which state lives where, and what owns it;
- routing;
- data fetching and client-side caching;
- performance budgets.

A budget states its target and where the target comes from (REQ-ENG-007). A missing target is recorded as requiring clarification, never invented (QA-NFR-001). In an existing codebase, record the decisions as found in the code, with evidence; a decision that is unclear or inconsistent is an open question (ARC-ADR-005). A topic that does not apply is marked NOT_APPLICABLE in the decisions index with a reason (GOV-PRIN-007). A project with no user-facing frontend marks this rule NOT_APPLICABLE.

- **Concepts:** C023
- **Sources:** D10§2; D10§16; D10§7; D07§9; D03§5; D13§3; missing-coverage.md GAP-BE / GAP-FE; decision-log D-56
- **Origin:** new
- **Status:** approved
- **Verification:** The decisions index has an ADR, an open question or a NOT_APPLICABLE entry for each of the five topics. Each budget ADR names its target's source or says it requires clarification.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Frontend architecture (GAP-FE). Applies ARC-ADR-001 to frontend topics; when an ADR is needed, its fields and lifecycle stay in K023 (ARC-ADR-001…004). The sources name the topics (D10 §2, §7) and ask for ADRs (D10 §2, §16), but prescribe no choice. Framework specifics come from technology profiles (the Next.js profile in the backlog). Approved by Karina Vargas Rios on 2026-11-18 (D-59, GAP-STORY and GAP-FE pack).
