---
id: K044
title: Accessibility
layer: standard
domains: [UX, UX-A11Y]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K012, K043, K110]
related: [K042, K045, K079]
sources: [C181, D13 §4, D13 §10, D13 §11, D10 §8, decision-log D-17]
supersedes: []
---

# Accessibility

## Purpose

This standard sets the accessibility target for every user interface and how accessibility is checked. The target is **WCAG 2.2, level AA**, pinned in K110 (D-17).

The sources name the standard and the areas to check (D13 §4) but contain no success-criteria checklist and no testing method. Both are marked as gaps below rather than invented.

## Rules that apply here

| Rule | Topic |
|---|---|
| QA-NFR-001 | Measurable accessibility tests, using documented thresholds only |
| GOV-EVID-010 | No finding, or a passing automated tool, is not proof of conformance |
| UX-DS-001 | The design system states the accessibility standard it meets |
| UX-UI-009 | Accessibility is part of verifying any UX change |

## Gaps (not yet covered)

GAP-UXSPEC lists accessibility requirements beyond the standard's name as missing. Still open:

- a project-level checklist of the WCAG 2.2 level A and AA success criteria, with their numbers, verified against the W3C Recommendation;
- a testing method: which checks are automated, which are manual (keyboard-only, screen reader, zoom and reflow), and with which assistive technologies.

Until these exist, assessments use UX-A11Y-001's areas and cite the WCAG 2.2 criterion directly where it can be identified (UX-A11Y-003).

## Rules

### UX-A11Y-001 · MUST

Assess every user interface against the applicable WCAG 2.2 level AA requirements, pinned in K110. Cover at least:

- keyboard navigation;
- visible focus states;
- semantic markup;
- colour contrast;
- screen-reader support;
- form labels;
- accessible feedback for status, validation and errors.

- **Concepts:** C181
- **Sources:** D13§4; D10§8; decision-log D-17
- **Origin:** source
- **Status:** approved
- **Verification:** Accessibility section of the UX audit report, per in-scope screen.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-A11Y-002 · MUST

Check accessibility for every change to a user interface before the change is verified, and include accessibility in the verification of the affected workflows.

- **Concepts:** C181
- **Sources:** D13§10; D13§11
- **Origin:** source
- **Status:** approved
- **Verification:** Accessibility check recorded in the task's evidence (K014).
- **Enforceability:** E-STRUCT
- **Checks:** —

### UX-A11Y-003 · SHOULD

Each accessibility finding names the WCAG 2.2 success criterion it fails, where one applies.

- **Concepts:** C181
- **Sources:** D13§4; D13§7
- **Origin:** new
- **Status:** approved
- **Verification:** Accessibility findings carry a WCAG 2.2 criterion reference.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** The sources require WCAG 2.2 AA but not a per-criterion reference. Makes findings comparable and checkable. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).
