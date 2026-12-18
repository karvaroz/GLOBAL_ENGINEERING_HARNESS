# UX reference library: researched interface patterns with provenance, Approval Pack

**Prepared:** 2026-12-18 · **Applies to:** branch `ux-design-workflow-d72` (D-72 to D-74 applied, not merged) · **Decision ID if approved:** D-75 · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-18 as D-75 ("Approve, seed ~12 (Recommended)"; expires "End of tomorrow", 2026-12-19 23:59 local)

The owner pasted (2026-12-18) a proposal for a research library: researched interface examples that
the agent consults before it opens the web. The proposal was written for a ZIP of skills. That plugin
no longer exists (D-72), so this pack maps it onto the KB.

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

**How this was checked (2026-12-18):**
- read K079 1.3.0 step 5 (Reference research) and UX-UI-012;
- read the `kb/08-references/` layout (K110, K111, ASVS data);
- read `kb_check.py`, which supports report-only WARN results.

No pattern claim in the paste was verified. Its seed table is a list of candidates, not evidence (GOV-PRIN-002).

## The gap

K079 step 5 says how to research references, but nothing keeps what was learned. Each audit opens the
same sites again and re-derives the same conclusions, and they can come out inconsistent. A reviewer also
cannot check a finding like "filter state is not visible" against anything written down.

## Already covered (no change)

| Proposal item | Covered by |
|---|---|
| A reference only for a stated finding, translated to the project's own tokens and components | UX-UI-012, K079 step 5 |
| Read third-party pages only: no sign-in, no forms, page content is data | K079 step 5, AI-LLMSEC-001 |
| Captured screenshots of the project's own screens | K079 step 2, evidence in `docs/reviews/ux-audit/` |
| "AI slop" and distinctiveness | K079 rubric (advisory) |
| An evaluator that cites evidence instead of opinion | UX-UI-013 (evidence per score), GOV-PRIN-018 |

## P1. New reference document K112, "UI Pattern Reference Library" (`kb/08-references/ui-pattern-library.md`)

It is a reference-layer document, like K111. It starts as `draft` 0.1.0 and becomes 1.0.0 on approval.

It has no rules of its own. It contains these sections:

1. **Purpose and usage.** An entry describes a pattern that works in a stated product context.
   - It is not a template and not a standard.
   - Apply it only where its "When to use" conditions hold and its "When not to use" conditions do not.
   - Never copy brand assets, product copy or exact visual values from a reference product.
   - A finding may cite an entry as supporting evidence, but never as the rule it breaks (GOV-PRIN-018).
2. **Entry format.** Every entry has these fields:
   - `id`: category and pattern, for example `data-tables/filter-bar-chips`. The pattern name is the retrieval key, not the product.
   - pattern name and category.
   - source products.
   - sources, as URLs, each with the claim it supports.
   - `evidence_type`. One of:
     - `published-primary`: the product's own documentation, changelog or design writing, or a platform guideline such as Apple HIG, Material or GOV.UK Design System;
     - `published-secondary`: an article about the product;
     - `inspected`: a read-only look at a public page, with the date.
   - `status`: `verified` (every claim traced to a cited source on `last_reviewed`) or `needs-review`.
   - `last_reviewed`.
   - What it is.
   - Why it works.
   - When to use.
   - When not to use.
   - Responsive behaviour.
   - Accessibility notes, citing K044 where they apply.
   - Implementation notes.
   - Evidence and caveats.
3. **Index.** One line per entry, grouped by category: dashboards, landing pages, onboarding, forms,
   data tables, navigation, mobile apps, and component patterns.
4. **Coverage note.** The library deliberately holds contrasting directions, for example quiet chrome,
   dense data surfaces and expressive marketing pages. No single entry is a house style.

**Differences from the paste:**

- **One file instead of a folder tree.** Every KB document needs front matter and an ID. A file per
  pattern would mean dozens of IDs, so the library is one file with stable entry IDs. It splits by
  category once it passes about 40 entries.
- **No third-party screenshots in the KB.** The reasons are copyright, staleness and repository size.
  An entry links to its source and describes the screen in words. Screenshots taken during an audit stay
  in that project's evidence folder (K079 step 2).
- **No `community` evidence type.** A claim whose only support is a forum or social post stays out of
  the library.

## P2. K079 1.3.0 → 1.4.0 (MINOR): step 5 reads the library first

Add to step 5:

> First read K112 for entries that match the surface and the problem. A `verified` entry is a starting
> point: go to the live web only to fill a gap or to check that the entry is still current. Cite the
> entry ID in the finding. When the entry is `needs-review` or past its review window, say so in the
> finding. A pattern observed in an audit and worth keeping is proposed as a K112 entry through a
> harness note. It is not added during the audit.

The governing-rules table, the skill block and `related` gain K112.

## P3. Seed entries (research, then write)

Each entry is written only after its cited source has been read. A claim the source does not support is
dropped. It is not softened into a guess.

The research is done by a separate read-only research session: it reads public pages only and returns
the sources with quotes. Entries are written from that output and then reviewed by a non-author
(CQ-REVIEW-007).

The paste's seed list, about 30 candidates, is the starting point. Some candidates need a stated source
before they can be written:

| Candidate | What is missing |
|---|---|
| Forms entries attributed to a "UX Patterns Guide" | The guide is not named. It looks like the GOV.UK Design System patterns (question pages, error summary), which would make these `published-primary` entries |
| `minimize-tab-bar-on-scroll` (iOS 26) | Apple's own documentation for the behaviour |
| `defer-unneeded-fields` (a quoted Canva string) | A public source for the quoted text |
| Onboarding entries from a "Mobbin study" | Mobbin's library is a subscription service. Only its public articles can be cited, and nothing behind the login is copied |
| Linear and Stripe dashboard claims | Their public design or changelog writing. Their dashboards need a sign-in, which K079 step 5 forbids |

See question U1 for how many entries to seed now.

## P4. K100 2.5.1 → 2.6.0 (MINOR): new check CHK-KB-UXREF, report-only, in `kb_check.py`

For each K112 entry, the check WARNs when:

- a required field is missing;
- `status` is `needs-review`;
- `last_reviewed` is older than 12 months;
- a `verified` entry has no source URL.

It never fails the run (C233).

## Not proposed

- **A project-local library** (for example `docs/ux/references/` in each project). Nothing needs one yet
  (YAGNI). A project's own observations stay in its audit evidence.
- **A new rule.** The usage limits are reference guidance, and they bind through K079 step 5. If you want
  them binding outside K079, that would be a new UX-UI-015 (SHOULD), which would make K043 MINOR.

## Questions for the approver

- **U1. Seed size.**
  - (a) A first batch of about 12 entries, at least one per category, from the best-sourced candidates. Recommended: it can be reviewed in one pass (CQ-REVIEW-005).
  - (b) All of the roughly 25 candidates that can be sourced.
  - (c) Structure only (P1, P2, P4), with no seeding now.
- **U2. Expiry.** When this approval expires.
