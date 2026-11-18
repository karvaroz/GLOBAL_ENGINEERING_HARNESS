---
id: K044
title: Accessibility
layer: standard
domains: [UX, UX-A11Y]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K012, K043, K110]
related: [K042, K045, K079, K111]
sources: [C181, D13 §4, D13 §10, D13 §11, D10 §8, decision-log D-17, W3C WCAG 2.2 REC 2024-12-12, axe-core v4.14.1 rule-descriptions]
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

- a testing method: the procedure for manual checks (keyboard-only, screen reader, zoom and reflow) and which assistive technologies and browsers to use. The checklist's Check column names *what* is automated, not *how* to test.

Until it exists, assessments use UX-A11Y-001's areas and the checklist below, and cite the WCAG 2.2 criterion directly (UX-A11Y-003).

## WCAG 2.2 A and AA checklist (INFO)

**INFO — reference checklist, not a rule (GAP-UXSPEC, D-59):** the 55 WCAG 2.2 level A and AA success criteria, from the W3C Recommendation of 12 December 2024 (pinned in K110). It helps you apply UX-A11Y-001 and cite criteria under UX-A11Y-003. It adds no obligation and does not replace any UX-A11Y rule. The UX-A11Y rules and the Recommendation stay authoritative. "Automated (partial)" means axe-core (K111) has a rule that can report failures for some cases. A pass from the tool never shows the criterion is met (GOV-EVID-010), and every criterion still needs the manual review its row names. 4.1.1 Parsing is obsolete and removed in WCAG 2.2: do not cite it. Tool coverage: axe-core 4.14.1, checked 2026-11-18; refreshed as a PATCH when K111's axe-core entry is reviewed. Names and levels: https://www.w3.org/TR/WCAG22/; each criterion's Understanding page is `https://www.w3.org/WAI/WCAG22/Understanding/<anchor>.html`.

| SC | Name (W3C title) | Level | Check | Reason |
|---|---|---|---|---|
| 1.1.1 | Non-text Content | A | automated (partial) | `image-alt`, `input-image-alt`, `object-alt`, `role-img-alt`, `svg-img-alt`, `aria-meter-name`, `aria-progressbar-name` find missing alternatives. Whether an alternative serves the equivalent purpose needs a human |
| 1.2.1 | Audio-only and Video-only (Prerecorded) | A | manual | Whether a media alternative is equivalent needs a human. axe's `audio-caption` is deprecated |
| 1.2.2 | Captions (Prerecorded) | A | manual | axe's `video-caption` only reports "needs review". Caption presence, accuracy and sync need a human |
| 1.2.3 | Audio Description or Media Alternative (Prerecorded) | A | manual | Judging video content and its description. No axe rule |
| 1.2.4 | Captions (Live) | AA | manual | Live captions can only be checked while content is live. No axe rule |
| 1.2.5 | Audio Description (Prerecorded) | AA | manual | Judging video content and its description. No axe rule |
| 1.3.1 | Info and Relationships | A | automated (partial) | `list`, `listitem`, `definition-list`, `dlitem`, `td-headers-attr`, `aria-required-children`, `aria-required-parent`, `aria-hidden-body` find structural markup errors. Whether visual structure is conveyed needs review |
| 1.3.2 | Meaningful Sequence | A | manual | Whether reading order preserves meaning is a judgment. No axe rule |
| 1.3.3 | Sensory Characteristics | A | manual | Instruction wording ("the round button on the right") needs a human |
| 1.3.4 | Orientation | AA | manual | axe's `css-orientation-lock` is experimental and off by default. Rotate the device or viewport |
| 1.3.5 | Identify Input Purpose | AA | automated (partial) | `autocomplete-valid` checks that `autocomplete` values are valid. Whether each user-data field carries the right purpose needs review |
| 1.4.1 | Use of Color | A | automated (partial) | `link-in-text-block` covers only links in text that differ from the text by colour alone. Other colour-only cues are manual |
| 1.4.2 | Audio Control | A | manual | axe's `no-autoplay-audio` only reports "needs review". Play the page and listen |
| 1.4.3 | Contrast (Minimum) | AA | automated (partial) | `color-contrast` computes text contrast. Text over images or gradients comes back as "needs review" |
| 1.4.4 | Resize Text | AA | automated (partial) | `meta-viewport` flags blocked zoom. Resizing to 200 % without loss of content needs a manual test |
| 1.4.5 | Images of Text | AA | manual | Whether an image contains text needs a human. No axe rule |
| 1.4.10 | Reflow | AA | manual | View at 320 CSS px width and 256 CSS px height and check for loss and two-way scrolling. No axe rule |
| 1.4.11 | Non-text Contrast | AA | manual | Contrast of component boundaries, states and graphics. No axe rule in the A/AA sets |
| 1.4.12 | Text Spacing | AA | automated (partial) | `avoid-inline-spacing` flags inline `!important` spacing. Loss of content under the spacing overrides needs a manual test |
| 1.4.13 | Content on Hover or Focus | AA | manual | Dismissible, hoverable and persistent behaviour needs interaction. No axe rule |
| 2.1.1 | Keyboard | A | automated (partial) | `scrollable-region-focusable` and `frame-focusable-content` find some unreachable regions. Operating all functions by keyboard is manual |
| 2.1.2 | No Keyboard Trap | A | manual | Needs keyboard interaction. No axe rule |
| 2.1.4 | Character Key Shortcuts | A | manual | Whether single-key shortcuts exist and can be turned off or remapped needs interaction. No axe rule |
| 2.2.1 | Timing Adjustable | A | automated (partial) | `meta-refresh` covers only timed `<meta>` refresh. Time limits set by scripts are manual |
| 2.2.2 | Pause, Stop, Hide | A | automated (partial) | `blink` and `marquee` cover obsolete elements only. Carousels, animations and auto-updates are manual |
| 2.3.1 | Three Flashes or Below Threshold | A | manual | Flash analysis of rendered content. No axe rule |
| 2.4.1 | Bypass Blocks | A | manual | axe's `bypass` only reports "needs review". Check that a skip link or landmarks work |
| 2.4.2 | Page Titled | A | automated (partial) | `document-title` checks that a title exists. Whether it describes the topic or purpose needs a human |
| 2.4.3 | Focus Order | A | manual | Whether the focus order preserves meaning needs keyboard traversal. No axe rule |
| 2.4.4 | Link Purpose (In Context) | A | automated (partial) | `link-name` and `area-alt` find links with no name. Whether the purpose is clear in context needs a human |
| 2.4.5 | Multiple Ways | AA | manual | A property of a set of pages (search, sitemap, navigation). No axe rule |
| 2.4.6 | Headings and Labels | AA | manual | Whether headings and labels are descriptive is a judgment. No axe rule |
| 2.4.7 | Focus Visible | AA | manual | Needs a visual check of the focus indicator on every control. No axe rule |
| 2.4.11 | Focus Not Obscured (Minimum) | AA | manual | Focus hidden by author content (for example sticky headers) needs keyboard traversal at real viewport sizes. No axe rule |
| 2.5.1 | Pointer Gestures | A | manual | Needs a review of gesture-driven functions and their single-pointer alternatives. No axe rule |
| 2.5.2 | Pointer Cancellation | A | manual | Down-event and up-event behaviour needs interaction. No axe rule |
| 2.5.3 | Label in Name | A | automated (partial) | `label-content-name-mismatch` compares visible text with the accessible name for content-labelled elements. Other label sources need review |
| 2.5.4 | Motion Actuation | A | manual | Motion-triggered functions and how to disable them need device testing. No axe rule |
| 2.5.7 | Dragging Movements | AA | manual | Single-pointer alternatives to dragging need interaction. No axe rule |
| 2.5.8 | Target Size (Minimum) | AA | automated (partial) | `target-size` checks size and spacing but is **off by default** (WCAG 2.2 rules, F9): enable it explicitly. The inline and essential exceptions need review |
| 3.1.1 | Language of Page | A | automated (partial) | `html-has-lang`, `html-lang-valid` and `html-xml-lang-mismatch` check presence and validity. Whether the language is correct needs a human |
| 3.1.2 | Language of Parts | AA | automated (partial) | `valid-lang` checks `lang` values. Whether every passage in another language is marked needs a human |
| 3.2.1 | On Focus | A | manual | A change of context on focus needs interaction. No axe rule |
| 3.2.2 | On Input | A | manual | A change of context on input needs interaction. No axe rule |
| 3.2.3 | Consistent Navigation | AA | manual | Consistency across a set of pages. No axe rule |
| 3.2.4 | Consistent Identification | AA | manual | Consistency across a set of pages. No axe rule |
| 3.2.6 | Consistent Help | A | manual | The order of help mechanisms across a set of pages. No axe rule |
| 3.3.1 | Error Identification | A | manual | Errors must be triggered and their text read. No axe rule |
| 3.3.2 | Labels or Instructions | A | manual | axe's `form-field-multiple-labels` only reports "needs review". Missing labels are caught under 4.1.2 (`label`); whether instructions are adequate needs a human |
| 3.3.3 | Error Suggestion | AA | manual | Errors must be triggered and their suggestions judged. No axe rule |
| 3.3.4 | Error Prevention (Legal, Financial, Data) | AA | manual | Review of the process: reversible, checked or confirmed. No axe rule |
| 3.3.7 | Redundant Entry | A | manual | Review of the process across steps. No axe rule |
| 3.3.8 | Accessible Authentication (Minimum) | AA | manual | Review of the authentication flow for cognitive function tests. No axe rule |
| 4.1.2 | Name, Role, Value | A | automated (partial) | `button-name`, `label`, `select-name`, `input-button-name`, `frame-title`, `nested-interactive`, `summary-name` and the `aria-*` validity and name rules check names, roles and ARIA. State changes during interaction are manual |
| 4.1.3 | Status Messages | AA | manual | Status messages must be triggered and announced. No axe rule |

| | Level A | Level AA | Total |
|---|---|---|---|
| Success criteria | 31 | 24 | **55** |
| automated (partial) | 11 | 6 | **17** |
| manual | 20 | 18 | **38** |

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
