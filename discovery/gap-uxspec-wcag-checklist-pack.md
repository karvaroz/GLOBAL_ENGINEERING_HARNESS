# GAP-UXSPEC: WCAG 2.2 A/AA Checklist, Approval Pack (D-56)

**Prepared:** 2026-11-18 · **Applies to:** `main` at `52d2242` · **Decision ID if approved:** the next free ID after D-56 · **Approver:** the KB maintainer · **Outcome:** ☐ pending

D-56 asked for a pack on GAP-UXSPEC. The pack follows the recommendation in `licence-policy-and-gaps-pack.md` §B.1 GAP-UXSPEC, option a (1): add a WCAG 2.2 level A and AA success-criteria checklist to K044 as an **INFO** reference table. The table is built from the W3C Recommendation and has a column that says whether a criterion can be partly checked by an automated tool or needs manual review. The UX spec format, the token specification, the component acceptance checklist and the usability-testing method stay open.

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

**How this was checked (2026-11-18):** I downloaded the WCAG 2.2 Recommendation from w3.org and parsed every success criterion's number, title and conformance level from its markup. I read the "New Features", 4.1.1 and Change Log sections. All 55 W3C "Understanding" pages for the A/AA criteria, plus 4.1.1, returned HTTP 200 at `https://www.w3.org/WAI/WCAG22/Understanding/<id>.html`. I read the "Understanding Parsing" and "Understanding Conformance" pages. For axe-core, I read `doc/rule-descriptions.md`, `README.md` and `doc/API.md` at tag `v4.14.1`, the latest release on github.com/dequelabs/axe-core. I mapped each rule's `wcagNNN` tags to success criteria, and spot-checked that three rule pages on dequeuniversity.com/rules/axe/4.14 exist. I also read K044, K110, K111 (row "Accessibility testing"), K100 (CHK-A11Y-AUTO) and `kb-conventions.md` §2.1 and §4.

## F. Verified facts

| # | Fact | Source (checked 2026-11-18) |
|---|---|---|
| F1 | WCAG 2.2 is a **W3C Recommendation**. The current edition is dated **12 December 2024**: it was republished with errata, and the first publication was **5 October 2023** | https://www.w3.org/TR/WCAG22/ (header "W3C Recommendation 12 December 2024"; Change Log, Appendix A) |
| F2 | The dated URL of this edition is https://www.w3.org/TR/2024/REC-WCAG22-20241212/. The latest-version URL is https://www.w3.org/TR/WCAG22/ | https://www.w3.org/TR/WCAG22/ (document header) |
| F3 | WCAG 2.2 has **86** success criteria: **31 at level A**, **24 at level AA** and 31 at level AAA. A and AA together give **55**, which is the scope of K044's target (AA, D-17) | Parsed from https://www.w3.org/TR/WCAG22/ (one conformance-level marker per criterion) |
| F4 | **4.1.1 Parsing** (level A in 2.1) is "Obsolete and removed". Its number stays in the document, it has no level, and the note says: "This criterion no longer has utility and is removed." It is not counted in F3 | https://www.w3.org/TR/WCAG22/#parsing; https://www.w3.org/WAI/WCAG22/Understanding/parsing.html |
| F5 | **9 criteria are new in 2.2:** 2.4.11 Focus Not Obscured (Minimum) (AA); 2.4.12 Focus Not Obscured (Enhanced) (AAA); 2.4.13 Focus Appearance (AAA); 2.5.7 Dragging Movements (AA); 2.5.8 Target Size (Minimum) (AA); 3.2.6 Consistent Help (A); 3.3.7 Redundant Entry (A); 3.3.8 Accessible Authentication (Minimum) (AA); 3.3.9 Accessible Authentication (Enhanced) (AAA). **6 of them are in scope** (2 A, 4 AA) | https://www.w3.org/TR/WCAG22/#new-features-in-wcag-2-2 |
| F6 | New criteria were appended to their guideline, so numbering is kept and "success criteria in each guideline are no longer grouped by conformance level" | Same section ("Numbering in WCAG 2.2") |
| F7 | W3C: "Testing the success criteria would involve a combination of automated testing and human evaluation" | https://www.w3.org/WAI/WCAG22/Understanding/conformance |
| F8 | axe-core 4.14.1 is the latest release. Its README says it finds "on average 57% of WCAG issues automatically", and that it returns "incomplete" results where "manual review is needed" | https://github.com/dequelabs/axe-core/releases/tag/v4.14.1; README.md at v4.14.1 |
| F9 | axe-core's **WCAG 2.2 rules are "disabled by default"**. In 4.14.1 there is one such rule, `target-size` (2.5.8). Experimental and deprecated rules are also disabled by default | https://github.com/dequelabs/axe-core/blob/v4.14.1/doc/rule-descriptions.md |
| F10 | K110 already pins "WCAG **2.2**, level AA" with source w3.org/WAI/standards-guidelines/wcag (`verified_on: 2026-11-12`). It does not record the edition date | `kb/08-references/external-standards-map.md` |

## R1: The proposed checklist table

**How the "Check" column was filled (choice made for you, see U2):**
- **automated (partial):** axe-core 4.14.1 has at least one rule tagged with this criterion. The rule must sit in its WCAG 2.0, 2.1 or 2.2 A/AA rule set and must be able to report a *failure*, not only "needs review". Experimental and deprecated rules do not count. "Partial" always applies: a pass from the tool never shows the criterion is met (GOV-EVID-010).
- **manual:** no such rule exists, or the only rules are experimental, deprecated or review-only. Where I was unsure, I marked the criterion manual.
- Names and levels come from https://www.w3.org/TR/WCAG22/. Reasons paraphrase the normative text of each criterion. Each row's Understanding page is `https://www.w3.org/WAI/WCAG22/Understanding/<anchor>.html`, where the anchor is the criterion's id in the Recommendation (for example `non-text-content`).
- Rule IDs come from `doc/rule-descriptions.md` at axe-core v4.14.1. Each rule has a page at `https://dequeuniversity.com/rules/axe/4.14/<rule-id>`.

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

Not a row: **4.1.1 Parsing** is "Obsolete and removed" (F4). The proposed K044 note states this, so that findings do not cite it. axe-core's `duplicate-id` and `duplicate-id-active` were tagged 4.1.1 and are deprecated.

**Totals:**

| | Level A | Level AA | Total |
|---|---|---|---|
| Success criteria | 31 | 24 | **55** |
| automated (partial) | 11 | 6 | **17** |
| manual | 20 | 18 | **38** |

**Decision:** ☑ Approve the table as above ☐ Approve with changes (list) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

## R2: Where it goes in K044, and its framing

**Placement (choice made for you):** a new section `## WCAG 2.2 A and AA checklist (INFO)` between "## Gaps (not yet covered)" and "## Rules". This follows K037, where the "Licence policy (D-54)" section sits before "## Rules". Rule parsing is not affected, because the table contains no `### <rule-id>` headings.

**Proposed lead text (INFO framing, following the existing `**INFO — …:**` pattern, for example in K022):**

> **INFO — reference checklist, not a rule (GAP-UXSPEC):** the 55 WCAG 2.2 level A and AA success criteria, from the W3C Recommendation of 12 December 2024 (pinned in K110). It helps you apply UX-A11Y-001 and cite criteria under UX-A11Y-003. It adds no obligation and does not replace any UX-A11Y rule. The UX-A11Y rules and the Recommendation stay authoritative. "Automated (partial)" means axe-core (K111) has a rule that can report failures for some cases. A pass from the tool never shows the criterion is met (GOV-EVID-010), and every criterion still needs the manual review its row names. 4.1.1 Parsing is obsolete and removed in WCAG 2.2: do not cite it. Tool coverage: axe-core 4.14.1, checked 2026-11-18.

**Gaps section rewording (choice made for you):**
- Remove the first bullet (the checklist).
- Reword the second bullet to: "a testing method: the procedure for manual checks (keyboard-only, screen reader, zoom and reflow) and which assistive technologies and browsers to use. The checklist's Check column names *what* is automated, not *how* to test."
- Change the closing sentence to point to the checklist and UX-A11Y-001's areas.

**Front matter (choice made for you):** add K111 to `related` (`related` is not `depends_on`, so CHK-KB-DOC-STATUS is unaffected). Add `W3C WCAG 2.2 REC 2024-12-12` and `axe-core v4.14.1 rule-descriptions` to `sources`. Set `last_reviewed` to the apply date.

**Version:** K044 **1.0.0 → 1.1.0**. Under `kb-conventions.md` §2.1, a new section is a MINOR change. No obligation changes: no rule is added or regraded, and the table is INFO. `status` stays `approved`.

**Decision:** ☑ Approve placement, framing and 1.1.0 ☐ Approve with changes (list) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

## R3: How CHK-A11Y-AUTO relates

K100 lists CHK-A11Y-AUTO (rule UX-A11Y-001, group C, project tooling from K111). Its status is "Not run" and its mode is "Report-only, permanently", with the note "Covers only part of WCAG (E-TOOL)". The checklist confirms that note: only 17 of 55 criteria have any automated coverage, and all of it is partial. The check stays report-only permanently. **This pack does not change its mode.**

**Proposed (optional PATCH to K100, 1.0.0 → 1.0.1):** extend the Condition cell to read: "Covers only part of WCAG (E-TOOL): 17 of 55 A/AA criteria, partially (K044 checklist). Enable axe-core's WCAG 2.2 rules (`wcag22aa` tag), which are off by default. Map each violation to its criterion (UX-A11Y-003). 'incomplete' results are review items, not passes."

**Decision:** ☑ Amend K100 as proposed ☐ Leave K100 unchanged — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

## U. Further decisions

### U1: Scope of the "automated (partial)" column

| Option | Rule | Count |
|---|---|---|
| **a (recommended)** | A rule that can report failures, in axe's WCAG A/AA sets, including `target-size` with the "off by default" note (as in R1) | 17 |
| b | As a, but exclude rules that are off by default (2.5.8 becomes manual) | 16 |
| c | As a, plus rules that only report "needs review" (1.2.2, 1.4.2, 2.4.1, 3.3.2) | 21 |

**Recommended: a.** It records what a correctly configured run can catch. Option c would call a criterion automated when the tool only asks a human to look.

**Decision:** ☑ a ☐ b ☐ c — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

### U2: Keeping tool coverage current

The Check column is a snapshot of axe-core 4.14.1. **Recommended:** name the tool version and check date in the lead text (as in R2), and refresh it as a K044 PATCH when K111's axe-core entry is reviewed. Pa11y and Lighthouse (also in K111) are not mapped: Pa11y can run axe-core, Lighthouse's accessibility audits are built on axe-core, and neither was verified here.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

### U3: Record the edition in K110

**Recommended:** add "Recommendation of 12 December 2024 (first published 5 October 2023); 4.1.1 removed" to the WCAG row's Notes in K110, with the TR URL and `verified_on` 2026-11-18. This is a PATCH, 1.0.0 → 1.0.1. The pinned version does not change.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

### U4: Gap register

**Recommended:** GAP-UXSPEC stays under "Partly open". Add K044's checklist to "Covered by". "Still open" becomes: "UX spec format, token specification, component acceptance checklist, usability-testing method; accessibility testing method (manual procedure and assistive technologies)".

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-59, "approve both packs as recommended").

## After this pack

If R1 and R2 are approved, K044 becomes 1.1.0 with the INFO checklist. R3, U3 and U4 are separate small edits, to K100, K110 and the gap register. Then run `kb_check.py` and CHK-KB-DOC-STATUS, and record the decision in the decision log.

## Not verified / limits

- axe-core's mapping comes from its own documentation (rule tags). I did not run it against a page, and I did not read each rule's implementation.
- Pa11y and Lighthouse coverage is not checked.
- W3C's "Understanding" pages were confirmed to exist (HTTP 200). The reasons in R1 paraphrase the Recommendation's normative text, not each Understanding page in full.
- The table covers web content only, because WCAG 2.2 is written for web content. How WCAG applies to native apps is out of scope.

## Not in this pack

- UX spec format, design-token specification, component acceptance checklist, usability-testing method (GAP-UXSPEC remainder).
- Any new or regraded UX-A11Y rule.
- Level AAA criteria.
