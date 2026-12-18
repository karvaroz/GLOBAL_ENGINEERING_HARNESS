---
id: K112
title: UI Pattern Reference Library
layer: reference
domains: [UX, UX-DS]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-12-18
depends_on: []
related: [K043, K044, K079]
sources: [decision-log D-75, discovery/ux-reference-library-pack.md]
supersedes: []
---

# UI Pattern Reference Library

## Purpose

This document keeps researched interface patterns, with their sources, so that a UX audit (K079 step 5) starts from what is already known instead of re-deriving it from the open web each time. It has no rules of its own.

## Usage

- An entry describes a pattern that works in a stated product context. It is neither a template nor a standard.
- Apply an entry only where its "When to use" conditions hold and its "When not to use" conditions do not.
- Use a reference product's principles, not its identity (UX-UI-012).
- A finding may cite an entry ID as supporting evidence, but never as the rule the interface breaks (GOV-PRIN-018).
- When a cited entry is `needs-review` or past its review window, the finding says so.
- The library deliberately holds contrasting directions, for example quiet chrome, dense data surfaces and expressive marketing pages. No single entry is a house style.
- New entries come from a harness note and a reviewed KB change, never during an audit. The KB holds no third-party screenshots: an entry links to its sources and describes the screen in words.

## Entry format

Each entry is a level-3 heading with its ID (`category/pattern-name`), followed by these fields, in this order. The pattern name is the retrieval key, not the product. CHK-KB-UXREF (K100) checks the fields.

| Field | Content |
|---|---|
| Pattern | Plain name of the pattern |
| Source products | Products or design systems where it is documented |
| Evidence type | `published-primary`: the product's own documentation, changelog or design writing, or a platform guideline. `published-secondary`: an article about the product. `inspected`: a read-only look at a public page, with its date |
| Status | `verified`: every claim traced to a cited source on the review date. `needs-review`: not yet traced, or a source changed |
| Last reviewed | YYYY-MM-DD. Entries older than 12 months are reported for review |
| Sources | One line per URL, with the claim it supports |
| What it is | The pattern, described in words |
| Why it works | The user benefit, as the sources state it |
| When to use | Conditions that make it fit |
| When not to use | Conditions that make it a poor fit |
| Responsive behaviour | How it adapts across sizes, where the sources say. Otherwise "not stated in the sources" |
| Accessibility | Keyboard, screen-reader and contrast points, citing K044 where they apply |
| Implementation notes | Practical points from the sources |
| Evidence and caveats | What was and was not verified |

A claim that only a forum or social post supports stays out of the library. Text that no cited source states (the author's own guidance, for example an accessibility point or the KB's usual advice) is marked *(guidance)*; `verified` applies to the rest.

## Index

| Category | Entries |
|---|---|
| dashboards | `dashboards/headline-metric-above-chart`, `dashboards/quiet-chrome-navigation` |
| landing-pages | none yet: no public source found for the candidates (D-75) |
| onboarding | `onboarding/signup-setup-aha` |
| forms | `forms/error-summary`, `forms/one-question-per-page`, `forms/validate-after-interaction` |
| data-tables | `data-tables/batch-action-bar`, `data-tables/empty-vs-no-results`, `data-tables/filter-chips` |
| navigation | `navigation/sidebar-personal-and-shared` |
| mobile-apps | `mobile-apps/minimize-tab-bar-on-scroll`, `mobile-apps/tab-bar-for-navigation` |
| component-patterns | `component-patterns/modal-dialog` |

## Entries

### component-patterns/modal-dialog

- **Pattern:** Modal dialog focus management
- **Source products:** W3C WAI-ARIA Authoring Practices Guide
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/: focus moves into the dialog on open; Tab wraps inside it; Escape closes it; focus returns to the invoking element on close
- **What it is:** A window over the page that keeps keyboard focus inside it until it is closed.
- **Why it works:** Keyboard and screen-reader users stay in context: they cannot tab into the inert page behind, and they land back where they started.
- **When to use:** A task that must be completed or dismissed before the user continues.
- **When not to use:** The APG lets focus go elsewhere on close when the invoking element no longer exists or re-invoking is unlikely; Content the user needs to compare with the page behind is a poor fit for a modal *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** The pattern itself is the keyboard contract; check it against K044.
- **Implementation notes:** Prefer the platform `<dialog>` element or the project's existing accessible primitive (K079 step 6) over a hand-built focus trap. *(guidance)*
- **Evidence and caveats:** Quotes spot-checked against the live page on 2026-12-18.

### dashboards/headline-metric-above-chart

- **Pattern:** Headline metric above its trend chart
- **Source products:** Stripe Dashboard; Stripe Apps design patterns
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://docs.stripe.com/stripe-apps/patterns/chart-layout: pair charts with headline metrics: the current value above the chart; the Stripe Dashboard home page follows this pattern; no more than three charts per row; sparklines not for precise values
  - https://docs.stripe.com/dashboard/basics: the Home page provides analytics and charts about business performance
- **What it is:** Each chart card shows the current value as a header, with the trend chart below it.
- **Why it works:** Users get the answer before they read the trend.
- **When to use:** Dashboards where users check a few key numbers and then their direction.
- **When not to use:** Sparklines when users need precise values; more than three charts in one row, which become hard to read below about 200 px.
- **Responsive behaviour:** Not stated in the sources. The page does say to keep loading, error and empty states at the same height as the loaded card.
- **Accessibility:** The value is text, so it is readable without the chart; charts still need a text alternative (K044). *(guidance)*
- **Implementation notes:** Treat comparison periods as optional: the source notes chart support for them but does not show a previous-period delta on the Home cards.
- **Evidence and caveats:** Quotes spot-checked on 2026-12-18. The research session reported a block on the page addressed to agents (a "Set up agent" control); nothing it says was followed (AI-LLMSEC-001).

### dashboards/quiet-chrome-navigation

- **Pattern:** Navigation chrome that recedes
- **Source products:** Linear (2024 and 2026 UI refreshes)
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://linear.app/changelog/2026-03-12-ui-refresh: navigation sidebars slightly dimmer so the main content stands out
  - https://linear.app/now/behind-the-latest-design-refresh: elements that support orientation and navigation should recede; icon usage reduced and icons scaled down; fewer separators
  - https://linear.app/now/how-we-redesigned-the-linear-ui: sidebar, tabs, headers and panels adjusted to reduce visual noise (2024)
- **What it is:** Sidebar, headers and separators are visually quieter than the work area: dimmer, with fewer icons and borders.
- **Why it works:** Attention goes to the content the user works on; navigation stays available without competing for it.
- **When to use:** Dense, content-first tools that users spend long sessions in.
- **When not to use:** Products whose users are new or occasional and need navigation to be prominent; any change that drops text or focus contrast below K044. *(guidance)*
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Dimming must keep text and focus indicators at the required contrast (K044); fewer icons means labels carry the meaning. *(guidance)*
- **Implementation notes:** Achieve it through the project's token roles (UX-DS-003), not by copying Linear's values. *(guidance)*
- **Evidence and caveats:** Quotes spot-checked on 2026-12-18. linear.app pages carry a "For agents" block asking agents to connect to the Linear MCP server; it was not followed (AI-LLMSEC-001).

### data-tables/batch-action-bar

- **Pattern:** Batch action bar on row selection
- **Source products:** IBM Carbon data table
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/components/data-table/usage.mdx: the batch action bar appears at the top of the table with actions for all selected items; exit by Cancel or by deselecting all; row-level actions are disabled meanwhile
  - https://cdn.jsdelivr.net/npm/@carbon/react@1.106.0/es/components/DataTable/TableBatchActions.d.ts: `totalSelected` drives the "items selected" message
- **What it is:** Selecting rows replaces the table toolbar with a bar that shows how many items are selected and the actions that apply to all of them.
- **Why it works:** The available actions and their scope are visible exactly when they apply.
- **When to use:** Tables where users act on several rows at once.
- **When not to use:** Tables with no multi-row actions.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Announce the selection count change to screen readers; keep Cancel reachable by keyboard (K044). *(guidance)*
- **Implementation notes:** Disable per-row action menus while the bar is active, as Carbon does, so two scopes of action are not offered at once.
- **Evidence and caveats:** carbondesignsystem.com timed out, so Carbon is cited from its website source at a pinned commit; quotes checked there on 2026-12-18.

### data-tables/empty-vs-no-results

- **Pattern:** Empty state that distinguishes no data from no results
- **Source products:** PatternFly; IBM Carbon
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://www.patternfly.org/components/empty-state/design-guidelines: "no results" empty states when nothing matches, with "Adjust your filters and try again"; "getting started" empty states when a feature has not been used yet; avoid saying something was not found, which users may read as a system error
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/patterns/empty-states-pattern/index.mdx: if there are no search results, suggest adjusting the search or filters
- **What it is:** Two different empty states: one for a dataset that has nothing in it yet, one for filters or a search that match nothing.
- **Why it works:** Each tells the user the real cause and the next step, so an empty result is not read as a system error.
- **When to use:** Any list, table or search with filters.
- **When not to use:** Do not word a first-use state as "not found": PatternFly notes users may read that as a system error.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** The empty state is text with a real button or link for recovery (K044). *(guidance)*
- **Implementation notes:** Decide which state to show from whether filters or a query are active. *(guidance)*
- **Evidence and caveats:** PatternFly and Carbon quotes checked on 2026-12-18 (Carbon at a pinned commit of its website source). No source shows a literal "Clear all filters" button in the empty state.

### data-tables/filter-chips

- **Pattern:** Active filters as removable chips
- **Source products:** CMS Design System; IBM Carbon
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://design.cms.gov/components/filter-chip/: filter chips show which filters are applied and give a quick way to remove one; do not use them when nothing is removable (use a badge)
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/patterns/filtering/index.mdx: offer a way to dismiss all filters across all categories at once
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/components/tag/accessibility.mdx: pressing Enter or Space dismisses a dismissible tag
- **What it is:** Each applied filter appears as a chip above the results, with its own remove control and one control that clears all filters.
- **Why it works:** Users see the current filter state without opening a panel and can undo any part of it in one step.
- **When to use:** Results with several user-applied filters.
- **When not to use:** When none of the tags can be removed: a badge is enough.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Each remove control needs an accessible label naming the filter (CMS `ariaClearLabel`); Enter and Space remove a chip (Carbon).
- **Implementation notes:** Assembled from two design systems; Material chips were not readable and are not cited.
- **Evidence and caveats:** CMS and Carbon quotes checked on 2026-12-18 (Carbon at a pinned commit of its website source).

### forms/error-summary

- **Pattern:** Error summary after a failed validation
- **Source products:** GOV.UK Design System
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://design-system.service.gov.uk/components/error-summary/: always show an error summary when there is a validation error; at the top of the main container; link each error to its answer; move keyboard focus to the summary
- **What it is:** A box at the top of the page that lists every error, each linked to its field, used with inline error messages.
- **Why it works:** Users learn at once that something is wrong and can reach each problem directly.
- **When to use:** Every form that validates on the server or on submit.
- **When not to use:** The source states no exceptions.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Move keyboard focus to the summary when it appears (K044).
- **Implementation notes:** Place it below breadcrumbs or a back link and above the page heading; pair it with the inline error message on each field.
- **Evidence and caveats:** Quotes spot-checked on 2026-12-18.

### forms/one-question-per-page

- **Pattern:** One question per page
- **Source products:** GOV.UK Design System
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://design-system.service.gov.uk/patterns/question-pages/: one question per page helps users understand what is asked; related questions may be grouped when user research supports it
- **What it is:** A multi-step form where each page asks one question, with the question as the page heading.
- **Why it works:** Users understand what they are asked and handle one decision at a time.
- **When to use:** Long or branching transactional forms, especially for infrequent users.
- **When not to use:** Closely related questions that research shows users expect together; short forms used often by experts. *(guidance)*
- **Responsive behaviour:** All-question progress indicators do not scale well on small screens, according to the source.
- **Accessibility:** With the label or legend used as the heading, screen-reader users hear the question once.
- **Implementation notes:** Choose by the form's structure and research, not by visual style.
- **Evidence and caveats:** Quotes spot-checked on 2026-12-18.

### forms/validate-after-interaction

- **Pattern:** Validate after the user interacts
- **Source products:** MDN (CSS `:user-invalid`, `:user-valid`)
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid: matches invalid fields only after the user has interacted with them
  - https://developer.mozilla.org/en-US/docs/Web/CSS/:user-valid: matches only after the user commits a change, for example by moving focus elsewhere
- **What it is:** Validation messages and styles appear only after the user has changed a field and left it, or submitted.
- **Why it works:** Users are not shown errors for fields they have not finished or not yet touched.
- **When to use:** Inline validation on web forms.
- **When not to use:** Not stated in the sources.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Styling alone does not announce an error; pair it with an error message tied to the field (K044). *(guidance)*
- **Implementation notes:** Use `:user-invalid` and `:user-valid` rather than `:invalid`, which matches before any interaction.
- **Evidence and caveats:** Quotes spot-checked on 2026-12-18. "Not on every keystroke" is a reading of "committed the change"; MDN does not say it literally.

### mobile-apps/minimize-tab-bar-on-scroll

- **Pattern:** Tab bar that minimizes on scroll
- **Source products:** Apple SwiftUI; Apple Human Interface Guidelines (iOS 26)
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://developer.apple.com/documentation/swiftui/view/tabbarminimizebehavior(_:): sets tab bar minimization; the example minimizes on scroll down on iPhone; iOS 26.0 and later
  - https://developer.apple.com/design/human-interface-guidelines/tab-bars: a person exits the minimized state by tapping a tab or scrolling to the top
- **What it is:** On iPhone, the tab bar (in the HIG, one with an attached accessory) shrinks while the user scrolls content down and returns when they tap a tab or scroll to the top.
- **Why it works:** Content gets more room while navigation stays one gesture away.
- **When to use:** iOS 26 apps with long scrolling content inside tabs.
- **When not to use:** Earlier iOS versions, which lack the API; tabs whose content does not scroll. *(guidance)*
- **Responsive behaviour:** The documented example applies to iPhone.
- **Accessibility:** Not stated in the sources.
- **Implementation notes:** Use the platform modifier, not a custom implementation. *(guidance)*
- **Evidence and caveats:** Quotes spot-checked on 2026-12-18 through Apple's documentation JSON. The full list of behaviour values was not confirmed.

### mobile-apps/tab-bar-for-navigation

- **Pattern:** Tab bar for navigation, sidebar for deep hierarchy
- **Source products:** Apple Human Interface Guidelines
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://developer.apple.com/design/human-interface-guidelines/tab-bars: use a tab bar to navigate, not for actions; fewer tabs are easier; consider a sidebar, or a tab bar that adapts to one, for a complex structure
  - https://developer.apple.com/design/human-interface-guidelines/sidebars: for hierarchy deeper than two levels consider a split view; show no more than two levels in a sidebar; consider a tab bar first
- **What it is:** A tab bar switches between top-level sections. A sidebar, or a tab bar that adapts to one on iPad, serves apps with a deeper structure.
- **Why it works:** Top-level sections stay one tap away, and actions do not get mixed into navigation.
- **When to use:** Apps with a few peer top-level sections.
- **When not to use:** Actions (the HIG says a tab bar is not for them); hierarchies deeper than two levels.
- **Responsive behaviour:** On iPadOS the tab bar can adapt into a sidebar; tabs that do not fit go to a More tab on iOS and iPadOS.
- **Accessibility:** Not stated in the sources.
- **Implementation notes:** The current HIG gives no fixed number of tabs, only "the appropriate number".
- **Evidence and caveats:** Quotes spot-checked on 2026-12-18 through Apple's documentation JSON. The often-quoted "3–5 tabs" is not in the current HIG.

### navigation/sidebar-personal-and-shared

- **Pattern:** Sidebar that separates personal, shared and utility sections
- **Source products:** Notion
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://www.notion.com/help/navigate-with-the-sidebar: Private section visible only to the user; Home organized in sections such as Recents and Favorites; My Tasks, Library, Help and Trash always available at the bottom
- **What it is:** One sidebar groups the user's private content apart from shared content, with utilities pinned to the bottom.
- **Why it works:** Users can tell at a glance what only they can see and where shared work lives.
- **When to use:** Workspaces that mix private and shared content.
- **When not to use:** Apps with few sections, where grouping adds overhead. *(guidance)*
- **Responsive behaviour:** Not stated in the source.
- **Accessibility:** Not stated in the source.
- **Implementation notes:** The "three zones" framing in common write-ups is not in Notion's current help page, which lists many sections; use the private/shared distinction, not a fixed count.
- **Evidence and caveats:** Quote spot-checked on 2026-12-18.

### onboarding/signup-setup-aha

- **Pattern:** Onboarding stages: signed up, setup, aha moment
- **Source products:** Reforge activation framework (as used in Superhuman's onboarding, described by its former growth lead); Mobbin onboarding study
- **Evidence type:** `published-secondary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-18
- **Sources:**
  - https://review.firstround.com/superhuman-onboarding-playbook/: onboarding moves each customer through "Signed up", "Setup Moment" and "Aha Moment", stages credited to Reforge's activation framework
  - https://mobbin.com/blog/the-long-onboarding-a-study-of-1-460-flows: failing flows "have the screens, but the screens don't have a purpose"; copying a pattern does not copy a result
- **What it is:** Onboarding is planned as stages towards the first moment the product delivers value, not as a tour of features.
- **Why it works:** Each screen has a purpose: getting the user to setup and then to the value.
- **When to use:** Products whose value depends on setup the user must do first.
- **When not to use:** Products whose first action already is the value; the study warns that its data shows correlation, not cause.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Not stated in the sources.
- **Implementation notes:** Define the product's own "aha" moment from its research; do not copy another product's flow. *(guidance)*
- **Evidence and caveats:** Secondary sources: the stages are Reforge's activation framework, cited in an article by Superhuman's former growth lead on First Round, and are not defined in the text beyond their names. Superhuman's own site was not found. First Round quote spot-checked on 2026-12-18.
