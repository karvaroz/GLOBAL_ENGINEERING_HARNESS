---
id: K112
title: UI Pattern Reference Library
layer: reference
domains: [UX, UX-DS]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: []
related: [K043, K044, K079, K083]
sources: [decision-log D-75, discovery/ux-reference-library-pack.md, decision-log D-114]
supersedes: []
---

# UI Pattern Reference Library

## Purpose

This document keeps researched interface patterns, with their sources, so that a UX audit (K079 step 5) and the design of a new screen (K083 step 6) start from what is already known instead of re-deriving it from the open web each time. It has no rules of its own.

## Usage

- An entry describes a pattern that works in a stated product context. It is neither a template nor a standard; templates have their own section.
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

## Starting templates

A place to start a mock-up or a screen from, so that the layout is not invented each time. Checked on 2026-12-24: licences read from each repository's LICENSE file, except GOV.UK's, which its site states; "seen" means the public demo was opened and looked at, at 1440 px wide only. A template is a starting structure, never a finished design: its colours, sample content and extra widgets go. Using it as a layout reference needs nothing more. Copying its code needs a dependency record (GOV-PRIN-005) and keeps its licence notice.

| Screen type | React, Tailwind and shadcn/ui | Server-rendered HTML with plain CSS |
|---|---|---|
| Application shell | shadcn/ui block `sidebar-07` (seen) | Tabler layouts |
| Dashboard | shadcn/ui example "Dashboard" (seen) | Tabler CRM dashboard (seen) |
| Index table with filters | shadcn-admin, Tasks page (seen) | Tabler datatables (seen) |
| Record page | Atomic CRM, contact page (seen; layout reference only) | none found |
| Settings, long form | shadcn-admin, Settings page (seen) | Tabler settings (seen); GOV.UK question pages |
| Multi-step form | none found; use `forms/one-question-per-page` | GOV.UK question pages |
| Board | Atomic CRM, Deals page (seen; layout reference only) | Tabler Kanban |
| Sign-in | shadcn/ui blocks `login-01` to `login-05` | Tabler sign-in |

| Template | Licence and cost | Good for | Watch out for |
|---|---|---|---|
| [shadcn/ui blocks and examples](https://ui.shadcn.com/blocks) | MIT, free | The closest fit for projects already on shadcn/ui | The dashboard example gives four metrics equal weight: apply `dashboards/rank-then-size` |
| [shadcn-admin](https://github.com/satnaing/shadcn-admin) | MIT, free | Clear index table and settings pages with one primary action | Built with Vite, so routing code does not carry over to Next.js; some components are modified |
| [Atomic CRM](https://github.com/marmelab/atomic-crm) | MIT, free | Record page with a main and a side column; list with filters at the side | Tied to react-admin and Supabase. Shows contact status in lists by a coloured dot alone; logos overlap titles on the board at 1440 px |
| [Tabler](https://github.com/tabler/tabler) | MIT, free; paid extras exist | The widest set of pages in plain HTML | Built on Bootstrap; the datatable page aligns numbers left, against `data-tables/scannable-index` |
| [GOV.UK patterns](https://design-system.service.gov.uk/patterns/) | Content under the Open Government Licence v3.0, free | Long forms and step-by-step tasks | Do not copy the GOV.UK identity (UX-UI-012) |

Not chosen: Tailwind Plus and Vercel templates (pages could not be read), Kiranism's Next.js starter (its demo is behind a sign-in; uses Base UI instead of Radix), TailAdmin (a second component system beside shadcn/ui), Tremor Blocks (last change January 2025), Refine CRM (Ant Design), Untitled UI (page examples are paid).

## Index

| Category | Entries |
|---|---|
| dashboards | `dashboards/headline-metric-above-chart`, `dashboards/quiet-chrome-navigation`, `dashboards/rank-then-size` |
| landing-pages | none yet: no public source found for the candidates (D-75) |
| onboarding | `onboarding/signup-setup-aha` |
| forms | `forms/error-summary`, `forms/explicit-save`, `forms/one-question-per-page`, `forms/validate-after-interaction` |
| data-tables | `data-tables/batch-action-bar`, `data-tables/density-by-use`, `data-tables/empty-vs-no-results`, `data-tables/filter-chips`, `data-tables/panel-dialog-or-page`, `data-tables/scannable-index` |
| navigation | `navigation/sidebar-or-top-bar`, `navigation/sidebar-personal-and-shared` |
| mobile-apps | `mobile-apps/minimize-tab-bar-on-scroll`, `mobile-apps/tab-bar-for-navigation` |
| component-patterns | `component-patterns/cards-for-single-objects`, `component-patterns/modal-dialog`, `component-patterns/one-primary-action`, `component-patterns/small-type-scale`, `component-patterns/spacing-shows-grouping`, `component-patterns/status-with-label`, `component-patterns/undo-or-confirm` |
| record-pages | `record-pages/main-and-side-columns` |
| work-queues | `work-queues/board-and-list` |

## Entries

### component-patterns/cards-for-single-objects

- **Pattern:** Cards for single objects, not for every section
- **Source products:** PatternFly; U.S. Web Design System
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://www.patternfly.org/components/card/design-guidelines: never use a card for dense, repetitive, related content; use a data list or table
  - https://designsystem.digital.gov/components/card/: do not use a card as a substitute for a table row, or for any content just to put a border around it
- **What it is:** A card holds content and actions about one subject. Sections of a page are separated by headings and space instead.
- **Why it works:** Each border then means "this is one object", so users can scan objects without decoding boxes. *(guidance)*
- **When to use:** A collection of self-contained objects, such as dashboard metrics or a catalogue.
- **When not to use:** Records that users compare on the same attributes (use a table); a border around a form or page section; a card inside a card *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Keep card headings in the page's heading order. *(guidance)*
- **Implementation notes:** Before adding a card, try a heading and more space. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24. Neither source mentions nested cards; that point is guidance.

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

### component-patterns/one-primary-action

- **Pattern:** One primary action per view
- **Source products:** GOV.UK Design System; GitHub Primer
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://design-system.service.gov.uk/components/button/: use a default button for the main call to action; avoid several on one page; too many calls to action make it hard to know what to do next
  - https://primer.style/product/components/button/guidelines/: use only one primary button on a page whenever possible
- **What it is:** One button carries the strongest style; every other action uses a secondary or quieter one.
- **Why it works:** Users see what to do next without comparing buttons.
- **When to use:** Forms, record pages, wizards and any page with a main task.
- **When not to use:** Dense tools whose actions are equally likely: use secondary buttons for all of them *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** The style alone does not carry meaning: the label says what happens (K044). *(guidance)*
- **Implementation notes:** In a table, row actions are never primary; the page action is. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24. The two systems place the primary button differently, so follow the project's own convention.

### component-patterns/small-type-scale

- **Pattern:** A small type scale for product screens
- **Source products:** Atlassian Design System; U.S. Web Design System
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://atlassian.design/foundations/typography: 14 px body as the component default, 16 px for long-form content, 12 px used sparingly
  - https://designsystem.digital.gov/components/typography/: at least 16 px for most text; lines of 45 to 90 characters; line height of at least 1.5 for longer texts
- **What it is:** A few sizes and weights with fixed roles: page title, section title, body, secondary text.
- **Why it works:** Differences in size mean differences in importance, so headings can be scanned. *(guidance)*
- **When to use:** Every screen.
- **When not to use:** Not stated in the sources.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Text must stay readable at 200 % zoom (WCAG 1.4.4, K044). *(guidance)*
- **Implementation notes:** For operational screens, 14 px body and 12 px only for secondary text; 16 px for reading and for phones. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24. The sources disagree on 14 or 16 px body text: choose one per project and record it.

### component-patterns/spacing-shows-grouping

- **Pattern:** Spacing that shows grouping
- **Source products:** IBM Carbon; Atlassian Design System
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/elements/spacing/overview.mdx: scale 2, 4, 8, 12, 16, 24, 32, 40, 48 px and up; as space grows, the perceived relationship weakens
  - https://atlassian.design/foundations/spacing: 0 to 8 px for compact pieces, 12 to 24 px for larger ones, 32 to 80 px for the largest; group related items close together
- **What it is:** A short spacing scale where the gap between groups is clearly larger than the gap inside a group.
- **Why it works:** Users see what belongs together before they read, without lines or boxes.
- **When to use:** Every screen.
- **When not to use:** Large marketing-style gaps on operational screens *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Spacing must survive the text-spacing check of WCAG 1.4.12 (K044). *(guidance)*
- **Implementation notes:** A starting point: 4 to 8 px inside a pair such as label and field, 12 to 16 px between items, 24 to 32 px between groups. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24. Neither source assigns steps to "inside" and "between"; the starting point is guidance.

### component-patterns/status-with-label

- **Pattern:** Status shown by more than colour
- **Source products:** IBM Carbon; WCAG 2.2
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/patterns/status-indicator-pattern/index.mdx: combine at least three of symbol, shape, colour and label; do not show a status that needs no action or is not significant
  - https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html: colour is not the only visual means of conveying information
- **What it is:** Each status has a text label with an icon or shape; colour repeats the meaning.
- **Why it works:** People who cannot tell the colours apart still read the status, and colour stays free to mean something.
- **When to use:** Tables, boards and record headers with a status.
- **When not to use:** Decoration, or a status nobody acts on.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** WCAG 2.2 criterion 1.4.1 (K044). The "at least three" count is Carbon's own rule, not WCAG's.
- **Implementation notes:** Keep one map from status to colour, icon and label in the project's tokens. *(guidance)*
- **Evidence and caveats:** Carbon quote checked at the pinned commit on 2026-12-24. The WCAG wording was read by the research session on 2026-12-24.

### component-patterns/undo-or-confirm

- **Pattern:** Undo for routine actions, confirmation for the irreversible
- **Source products:** Nielsen Norman Group; PatternFly
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://www.nngroup.com/articles/confirmation-dialog/: no confirmation dialogs for routine actions; consider one before an action that cannot be undone; go to great lengths to provide undo
  - https://www.patternfly.org/components/modal/design-guidelines: when consequences are serious, add a step before the destructive button becomes active
- **What it is:** Reversible actions happen at once and offer undo. Irreversible ones ask first and name what will be lost.
- **Why it works:** Users do not learn to click confirmations away, so the rare one that matters is read.
- **When to use:** Delete, archive, send and bulk actions.
- **When not to use:** Confirming every save or status change.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** The undo message must be announced to screen readers and stay long enough to use (K044). *(guidance)*
- **Implementation notes:** The confirm button repeats the action, for example "Delete 3 orders", not "OK". *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24.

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

### dashboards/rank-then-size

- **Pattern:** Rank the content, then size it
- **Source products:** IBM Carbon; PatternFly; Cloudscape
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/data-visualization/dashboards/index.mdx: the most important at the top, with the highest contrast and the largest area; non-essential information only when needed
  - https://www.patternfly.org/patterns/dashboard/design-guidelines: each card conveys one metric or one group of closely related metrics; prioritize the list of cards
  - https://cloudscape.design/patterns/general/service-dashboard/: a dashboard summarizes the primary information of a service
- **What it is:** The questions users bring are ranked first; the top one gets the first position and the largest area, and the rest shrink or move to a detail page.
- **Why it works:** The eye lands on what matters instead of on a grid of equal boxes.
- **When to use:** Monitoring and triage: what changed, and what needs me.
- **When not to use:** When the job is to work through records or edit one object: use a table or a record page *(guidance)*.
- **Responsive behaviour:** PatternFly: a four-column layout becomes one column on mobile, so card order decides what is seen first.
- **Accessibility:** Each chart has a text alternative (K044). *(guidance)*
- **Implementation notes:** Write the ranked questions in the interface specification before drawing the screen. Pairs with `dashboards/headline-metric-above-chart`. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24. No source gives a maximum number of metrics.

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

### data-tables/density-by-use

- **Pattern:** Density by use
- **Source products:** Cloudscape
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://cloudscape.design/foundation/visual-foundation/content-density/: comfortable as the default; compact is an additional level for data-intensive views and can hinder readability
- **What it is:** A comfortable default, with a compact mode that users can choose for data-heavy work.
- **Why it works:** Experts see more rows; everyone else keeps readable text and targets. *(guidance)*
- **When to use:** Data-intensive views, such as dashboards and resource lists.
- **When not to use:** A single page or component on its own, unless the component offers a density setting: Cloudscape applies the mode to the whole application. Occasional users and touch screens *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Targets stay at least 24 by 24 CSS px (WCAG 2.5.8, K044). *(guidance)*
- **Implementation notes:** Change row height and padding, not the text size. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24.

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

### data-tables/panel-dialog-or-page

- **Pattern:** Side panel, dialog or page for one record
- **Source products:** Nielsen Norman Group; IBM Carbon; PatternFly
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://www.nngroup.com/articles/data-tables/: a dialog covers the neighbouring records; a nonmodal side panel shows one record while the table stays in view
  - https://www.nngroup.com/articles/modal-nonmodal-dialog/: dialogs are for short, direct exchanges
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/patterns/dialog-pattern/index.mdx: with much information, or when more is needed, consider a full page
  - https://www.patternfly.org/components/drawer/design-guidelines: an inline drawer sits beside the page content; an overlay drawer covers it
- **What it is:** Side panel to look through or lightly edit records in a list; dialog for one short decision; full page for long, linkable or complex work.
- **Why it works:** The user keeps the context the task needs, and only that.
- **When to use:** Choosing where a record opens from a list.
- **When not to use:** A long form or a table inside a dialog.
- **Responsive behaviour:** On phones the panel takes the full width and acts as a page. *(guidance)*
- **Accessibility:** Focus rules for dialogs: `component-patterns/modal-dialog` and K044.
- **Implementation notes:** Give the panel its own URL so it can be shared and reopened. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24.

### data-tables/scannable-index

- **Pattern:** An index table that can be scanned
- **Source products:** Nielsen Norman Group; GOV.UK Design System; PatternFly; Linear
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://www.nngroup.com/articles/data-tables/: first column is a human-readable identifier; column order follows importance; show clearly that filters are active; freeze headers when the table is larger than the screen
  - https://design-system.service.gov.uk/components/table/: align numbers to the right when columns are compared
  - https://www.patternfly.org/components/table/design-guidelines: when columns no longer fit, each row is stacked as attribute and value pairs
  - https://linear.app/docs/custom-views: saved, shareable filtered views
- **What it is:** Name first, then columns by importance, numbers right-aligned, search and filters above the table with their state visible.
- **Why it works:** Users find a record by its name and compare values down a column.
- **When to use:** Lists where users find, compare or act on many records.
- **When not to use:** Content that does not fit into columns, or needs more formatting than a table allows: PatternFly suggests a data list.
- **Responsive behaviour:** PatternFly stacks rows into attribute and value pairs.
- **Accessibility:** Real table markup with header cells (WCAG 1.3.1, K044). *(guidance)*
- **Implementation notes:** Offer saved views only for filters that a team repeats. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24.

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

### forms/explicit-save

- **Pattern:** One clear way to save
- **Source products:** GitHub Primer; Nielsen Norman Group; IBM Carbon
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://primer.style/product/ui-patterns/saving/: choose one saving pattern per form and never mix them; one save button per page
  - https://www.nngroup.com/articles/web-form-design/: fields in a single column; short related fields may share a row
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/patterns/forms-pattern/index.mdx: disable the main button of a short form until it is complete, but not that of a longer form
- **What it is:** Settings and long forms use one column, grouped by topic, with one save action.
- **Why it works:** Users always know whether their changes are kept.
- **When to use:** Settings, record editing and long forms.
- **When not to use:** Single switches whose effect is expected at once: save them directly, on their own *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Primer advises against disabling the save button; errors follow `forms/error-summary`.
- **Implementation notes:** On long pages keep the save action in view and show that there are unsaved changes. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24; the advice on disabling the button was read by the research session. Carbon recommends disabling it for short forms, so record the project's choice.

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

### navigation/sidebar-or-top-bar

- **Pattern:** Sidebar or top bar
- **Source products:** Nielsen Norman Group; IBM Carbon
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://www.nngroup.com/articles/vertical-nav/: vertical navigation fits broad or growing structures but takes more space
  - https://github.com/carbon-design-system/carbon-website/blob/5e9cd1da43c32d3d3b991dc947b427f674da61a8/src/pages/components/UI-shell-left-panel/usage.mdx: a left panel for more than five secondary items, or frequent switching
- **What it is:** A sidebar for many or growing sections; a top bar for a few stable ones.
- **Why it works:** The choice follows the number of destinations and how often users switch, not fashion.
- **When to use:** Setting up the shell of an application.
- **When not to use:** A sidebar for three or four sections on screens that need the width *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Mark the current place in more than colour (K044). *(guidance)*
- **Implementation notes:** Decide once per product; every screen shares the shell. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24.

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

### record-pages/main-and-side-columns

- **Pattern:** Record page with a main and a side column
- **Source products:** Shopify app design guidelines; HubSpot
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://shopify.dev/docs/api/app-home/patterns/templates/details: primary column for what defines the resource; secondary column for status, metadata and summaries
  - https://knowledge.hubspot.com/records/work-with-records: a record has a left sidebar, a middle column and a right sidebar
- **What it is:** A header with the name, status and main action; a wide column for the content or the history; a narrow one for facts and related records.
- **Why it works:** Users confirm they are on the right record, see its state and act, without reading everything. *(guidance)*
- **When to use:** Customers, orders, tickets, cases and properties. *(guidance)*
- **When not to use:** Records with a handful of fields: one column is enough *(guidance)*.
- **Responsive behaviour:** Not stated in the sources. On phones, put the header and status first, then the main column. *(guidance)*
- **Accessibility:** One heading for the record name, then section headings (K044). *(guidance)*
- **Implementation notes:** When people follow what happened, the main column is the timeline, as in HubSpot; when they edit the object, it is the content, as in Shopify. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live pages on 2026-12-24.

### work-queues/board-and-list

- **Pattern:** Board and list as two views of one queue
- **Source products:** Linear
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-24
- **Sources:**
  - https://linear.app/docs/board-layout: nearly all views can be shown as a board or a list; boards group by status by default
- **What it is:** The same filtered set of work shown as columns by status or as a list.
- **Why it works:** A board shows where work piles up; a list shows more facts per item. *(guidance)*
- **When to use:** Work that moves through a few statuses. *(guidance)*
- **When not to use:** Many statuses, many attributes or long queues: start with the list *(guidance)*.
- **Responsive behaviour:** Not stated in the sources.
- **Accessibility:** Moving a card needs an alternative to dragging (WCAG 2.5.7, K044). *(guidance)*
- **Implementation notes:** Show the next action on each item, so that nobody has to open it to find out. *(guidance)*
- **Evidence and caveats:** Quotes checked against the live page on 2026-12-24. No source was found on when to prefer a board, so those conditions are guidance.
