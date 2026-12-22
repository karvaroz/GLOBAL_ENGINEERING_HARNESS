---
id: K043
title: UX/UI and Design System
layer: standard
domains: [UX, UX-DS]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 4.0.1
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K010, K012, K013]
related: [K042, K044, K079, K090, K091, K046, K111]
sources: [C180, C182, C183, C184, C185, C186, C187, D13 §1-§12, D10 §8, discovery/missing-coverage.md GAP-UXSPEC, decision-log D-72, decision-log D-73, decision-log D-74]
supersedes: []
---

# UX/UI and Design System

## Purpose

This standard says how user interfaces are judged and what a project's design system contains. It consolidates D13 (UX/UI audit) and D10 §8 (frontend, UX/UI and design system).

D13's core principle frames it: technology adapts to users; users should not have to adapt to technical complexity.

| Topic | Where |
|---|---|
| The audit procedure, including the full question set per screen and the replacement-pattern examples | Playbook K079 |
| Accessibility | K044 |
| Frontend engineering (components, backend interaction, client-side concerns) | K042 |
| Performance perception and frontend performance measurement | K046 |
| UX finding record | K090, `ux` extension |

## Rules that apply here

These rules govern UX work. Their text lives in their home documents.

| Rule | Topic |
|---|---|
| GOV-PRIN-001, GOV-PRIN-002 | Inspect the actual code first; never invent functionality, business rules or roles (D13 §3) |
| GOV-PRIN-018 | A personal design preference is not a usability defect (D13 §12) |
| GOV-AUTH-008 | UX work never changes backend contracts, database structures, permissions or business rules without named approval (D13 §10) |
| GOV-PRIN-003 | Preserve existing functionality and workflows |
| GOV-PRIN-004 | Incremental batches |
| GOV-PRIN-005, GOV-PRIN-008 | Justified dependencies; reuse existing components |
| GOV-VOC-002 | Severity for findings, priority for tasks |
| GOV-EVID-001, GOV-EVID-002 | Evidence for findings; verified problems kept apart from assumptions and opportunities (D13 §7) |
| QA-NFR-001 | Measurable usability and responsiveness tests, with documented thresholds only |

## Gaps (not yet covered)

GAP-UXSPEC remains open for these items. No rules are written for them yet:

- a UX specification format beyond UX-UI-010 and the K099 T9 interface-specification template (D-64): content and microcopy, error-message standard;
- a design-token specification (naming, tiers, format) beyond UX-DS-001's list of contents and UX-DS-003's single machine-readable source (D-73);
- a component acceptance checklist;
- a usability-testing method.

## Rules

### UX-UI-001 · MUST

Judge an interface by how effectively its users understand it and complete their tasks with it, not by its appearance alone. An interface that technically works is not assumed to be good; identify interfaces that are confusing, unintuitive, unnecessarily complicated, outdated or inconsistent.

- **Concepts:** —
- **Sources:** D13§1; D13§2
- **Origin:** source
- **Status:** approved
- **Verification:** Review of UX findings: each states the user impact, not only a visual observation.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-UI-002 · MUST

Assess every relevant screen, component and workflow from the user's perspective across usability, forms and inputs, navigation, visual design, interactions and workflow efficiency. The question set for each area is in K079.

- **Concepts:** C180
- **Sources:** D13§4; D10§8
- **Origin:** source
- **Status:** approved
- **Verification:** UX audit report covers each area for each in-scope screen.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-UI-003 · MUST

Verify that the experience works naturally on every supported screen size. Do not treat responsive design as shrinking a desktop layout.

- **Concepts:** C182
- **Sources:** D13§4; D10§8
- **Origin:** source
- **Status:** approved
- **Verification:** Responsive checks recorded per supported size (desktop, tablet, mobile where applicable).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Graded MUST by D-30 (plain imperatives in D13 §4) although the concept register marks C182 as recommended.

### UX-UI-004 · MUST

Assess the feedback an interface gives in every state: loading, empty, error and success. Assess whether validation is clear and immediate, whether errors appear where they occur, and whether users can correct mistakes easily.

- **Concepts:** C187
- **Sources:** D13§3; D13§4; D13§6; D10§8
- **Origin:** source
- **Status:** approved
- **Verification:** UX audit report records the state coverage of each in-scope screen.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-UI-005 · MUST

Address the interaction model when it is the cause of the problem, not only styling. Choose the approach that fits the actual use case. The replacement patterns listed in K079 are examples, not required solutions.

- **Concepts:** C184
- **Sources:** D13§5
- **Origin:** source
- **Status:** approved
- **Verification:** Review of recommendations against the findings they address.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-UI-006 · MUST

Prefer targeted improvements to redesign. Do not recommend redesigning a whole application when targeted changes solve the problem, and do not change an established workflow without documenting the expected benefit.

- **Concepts:** C186
- **Sources:** D13§9; D10§8
- **Origin:** source
- **Status:** approved
- **Verification:** Each redesign or workflow change in a proposal states its expected benefit.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-UI-007 · MUST

Record every UX problem as a finding with the `ux` extension of K090: module or screen, component, current behaviour, user impact, expected benefit and acceptance criteria. Give the finding a severity (K013). D13's P0–P3 levels apply to the task created from the finding, using the UX examples in K013, never to the finding itself.

- **Concepts:** C185
- **Sources:** D13§7; D13§8; decision-log D-01
- **Origin:** decision
- **Status:** approved
- **Verification:** Finding schema validation (K090 `ux` extension); task priority set on the K091 task.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### UX-UI-008 · MUST

Make every recommendation specific: say exactly what is wrong, where it happens, why it matters to users and what should replace it. Generic advice such as "improve the design" or "make it more user friendly" is not a recommendation.

- **Concepts:** —
- **Sources:** D13§12
- **Origin:** source
- **Status:** approved
- **Verification:** Review of recommendations.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-UI-009 · MUST

Verify an implemented UX change by validating the affected user interactions, checking responsive behaviour (UX-UI-003) and accessibility (UX-A11Y-002), confirming that existing workflows still work, and adding or updating automated tests.

- **Concepts:** —
- **Sources:** D13§10; D13§11
- **Origin:** source
- **Status:** approved
- **Verification:** Task Definition of Done (K014) and test evidence.
- **Enforceability:** E-STRUCT
- **Checks:** —

### UX-UI-010 · SHOULD

Before UI tasks for a new screen or flow are approved, its interface specification states: the user journey; the screens and, for each, its loading, empty, error and success states; validation messages; the differences between roles; and the accessibility checks (K044). For a small change, a text mock-up in the task is enough.

- **Concepts:** —
- **Sources:** owner's proposal "Global Software Engineering Lifecycle" (2026-11-18); discovery/design-first-lifecycle-pack.md P6; decision-log D-64
- **Origin:** decision
- **Status:** approved
- **Verification:** The interface specification (or the task's text mock-up) exists before the UI task is approved and covers each listed item.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Default location `docs/design/interface-spec.md` (DOC-ENG-001, K083 step 6). Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

### UX-UI-011 · MUST

When a running interface is available, base findings on visual design, interactions, states and responsive behaviour on the rendered interface at each supported screen size, with a screenshot, accessibility snapshot or reproducible steps as evidence. Source code alone is enough only to locate a problem, or when no running interface can be reached, which the report then states (GOV-PRIN-020).

- **Concepts:** —
- **Sources:** owner's request 2026-12-18 (UX design workflow); discovery/ux-design-workflow-pack.md P2; decision-log D-72
- **Origin:** new
- **Status:** approved
- **Verification:** Each such finding in the UX audit report cites rendered evidence, or the report records why none was possible.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Browser tools for agents are listed in K111. Approved by Karina Vargas Rios on 2026-12-18 (D-72, "Approve all"; grade MUST chosen).

### UX-UI-012 · MUST

When studying other products for design direction, adapt their principles and patterns, never their identity. Do not copy logos, illustrations, written copy, trademarked names, proprietary fonts, or a palette or layout so close that the result passes as the other product. Record each reference with its URL, the date it was accessed and the captured evidence. Report only references actually accessed: a page behind a login or paywall that could not be opened is a limitation, not a source. Assess usability separately from visual appeal.

- **Concepts:** —
- **Sources:** owner's request 2026-12-18 (UX design workflow); discovery/ux-design-workflow-pack.md P2; decision-log D-72
- **Origin:** new
- **Status:** approved
- **Verification:** The References section of the audit or proposal lists URL, date and evidence per reference; review of the proposed design for copied identity.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-18 (D-72, "Approve all"). Clarified 2026-12-22 (D-77, G12c): a K112 entry's per-URL claims and `last_reviewed` date are the captured evidence this rule asks for; approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").

### UX-UI-013 · MUST

The verifier of a UI change (AI-VERIFY-001) scores it against the project's design criteria: each criterion has a written scale and a pass threshold, and each score cites rendered evidence (UX-UI-011). A criterion below its threshold fails the round, and the task goes back to implementation within the retry limit (AI-ORCH-006). Criteria that express taste rather than user impact are advisory and never fail a round (GOV-PRIN-018).

- **Concepts:** —
- **Sources:** owner's request 2026-12-18 (UX design gates); discovery/ux-design-gates-pack.md P1; decision-log D-73
- **Origin:** new
- **Status:** approved
- **Verification:** The verification record lists each criterion, its score, threshold and evidence, and the round outcome.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** A default rubric for projects without their own is in K079. Approved by Karina Vargas Rios on 2026-12-18 (D-73, "Approve D-73 as proposed").

### UX-UI-014 · MUST

A visual-regression baseline changes only as part of an approved task (GOV-AUTH-004) whose record names the screens whose baselines change and why. The verifier never updates a baseline. A baseline diff with no such task is a regression until a person decides otherwise.

- **Concepts:** —
- **Sources:** owner's request 2026-12-18 (UX design operations); discovery/ux-design-operations-pack.md P1; decision-log D-74
- **Origin:** new
- **Status:** approved
- **Verification:** Each baseline change in a commit maps to an approved task that names it.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-UI-VISUAL-REGRESSION
- **Note:** Approved by Karina Vargas Rios on 2026-12-18 (D-74, "Approve D-74, option a").

### UX-DS-001 · MUST

Where the project has a user interface, establish or improve a reusable design system that defines:

- design tokens;
- colour palette;
- typography;
- spacing;
- layout rules;
- components, including buttons, forms, tables, modals, notifications and navigation;
- responsive breakpoints;
- interaction states;
- the accessibility standard it meets (K044).

- **Concepts:** C183
- **Sources:** D10§8; D13§6
- **Origin:** source
- **Status:** approved
- **Verification:** Design-system documentation or code covers each listed element, or records why it does not apply.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Graded MUST by D-30 ("Establish or improve" is a plain imperative in D10 §8) although the concept register marks C183 as recommended. GOV-PRIN-007 applies: a project without a user interface marks this NOT_APPLICABLE.

### UX-DS-002 · SHOULD

Prefer improving shared components to building one-off solutions. Consolidate duplicated components that behave inconsistently into the design system. Avoid replacing an existing UI library without a recorded justification.

- **Concepts:** C183
- **Sources:** D13§6
- **Origin:** source
- **Status:** approved
- **Verification:** Review of component changes against the design system.
- **Enforceability:** E-JUDG
- **Checks:** —

### UX-DS-003 · SHOULD

Keep the design system's token values in one machine-readable source that both people and agents read: the project's existing token source where it has one (GOV-SSOT-002), otherwise a DESIGN.md in the Google Labs format. UI code resolves colours, type, spacing, radii and motion from it; a value that is missing is added to the source first, not hard-coded. Validate the source with a linter where one exists.

- **Concepts:** —
- **Sources:** owner's request 2026-12-18 (UX design gates); discovery/ux-design-gates-pack.md P1; decision-log D-73
- **Origin:** new
- **Status:** approved
- **Verification:** The token source exists and lints; review finds no hard-coded values where a token exists.
- **Enforceability:** E-TOOL
- **Checks:** CHK-DESIGN-TOKENS
- **Note:** SHOULD because the DESIGN.md format is still `alpha` (verified 2026-12-18, github.com/google-labs-code/design.md). Tools in K111. Approved by Karina Vargas Rios on 2026-12-18 (D-73, "Approve D-73 as proposed").
