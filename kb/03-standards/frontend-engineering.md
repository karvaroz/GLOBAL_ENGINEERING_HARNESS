---
id: K042
title: Frontend Engineering
layer: standard
domains: [FE]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K035, K043, K044, K046]
related: [K040, K034, K031, K045, K079]
sources: [D10 §7, D10 §8, D03 §5, D13 §3, D07 §9, discovery/missing-coverage.md GAP-BE / GAP-FE]
supersedes: []
---

# Frontend Engineering

## Purpose

This standard covers the engineering side of user-facing code. The sources treat the frontend mostly through other lenses (UX, accessibility, performance, client-side security), so this document is chiefly an index to where each frontend concern lives, plus the one assessment the sources state for frontend code itself.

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

## Gaps (not yet covered)

GAP-FE remains open. The sources contain no content on:

- frontend architecture (application structure, routing, module boundaries);
- state management;
- performance budgets. D07 §9 forbids inventing targets, so budgets come only from documented project thresholds (QA-NFR-001).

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
