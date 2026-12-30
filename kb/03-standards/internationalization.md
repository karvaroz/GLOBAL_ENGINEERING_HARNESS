---
id: K059
title: Internationalization
layer: standard
domains: [UX]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K010, K031]
related: [K041, K043, K044, K055, K056, K079]
sources: [docs/design/complete-standards-enforcement.md §6, postgresql.org/docs, developer.mozilla.org, w3.org/International, cldr.unicode.org, decision-log D-127]
supersedes: []
---

# Internationalization

## Purpose

This standard covers applications that show text, dates, numbers or amounts to people, or that store moments in time. It does not ask any project to support a second language. A project with one language needs no translation library or language files (GOV-PRIN-005). The language of a page and of its parts is covered by WCAG 3.1.1 and 3.1.2 through UX-A11Y-001 and is not repeated here.

## Rules

### UX-I18N-001 · MUST

Record which languages the application's users are offered, which one is the default, and which time zone and currencies it uses to display values. The owner decides them; one language is a valid answer. An agent does not assume them from the language of the code, the request or the user. The conventions record holds them, separately for each application in the repository where they differ, and they are due when CQ-CONV-001 asks for that record. An application that shows nothing to people marks this rule NOT_APPLICABLE.

- **Concepts:** —
- **Sources:** docs/design/complete-standards-enforcement.md §6
- **Origin:** new
- **Status:** approved
- **Verification:** The `locale` part of the conventions record is filled in and approved by the owner.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-CONVENTIONS-RECORD
- **Note:** Approved by the KB maintainer on 2026-12-30 (D-127, conventions pack).

### UX-I18N-002 · MUST

Store a moment in time so that it means the same everywhere: in UTC, or with its offset. When the original time zone matters later, store its name too. A date without a time (for example a birthday or a due date) is stored as a date. A future local appointment is stored as local time with its time zone name. Text that shows a time makes its time zone clear when readers may be in different zones.

This applies to what a change adds or alters. Known older cases that differ are recorded as technical debt (CQ-DEBT-001); this rule alone does not require changing them.

- **Concepts:** —
- **Sources:** docs/design/complete-standards-enforcement.md §6; PostgreSQL 19 documentation, date and time types
- **Origin:** new
- **Status:** approved
- **Verification:** Review of new or changed date and time fields. A test stores a value, and reads and shows it with the server set to another time zone.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by the KB maintainer on 2026-12-30 (D-127, conventions pack).

### UX-I18N-003 · SHOULD

Format dates, times, numbers, amounts and plurals for the reader's language with the platform's own functions, not with hand-written patterns.

- **Concepts:** —
- **Sources:** docs/design/complete-standards-enforcement.md §6; MDN, Intl
- **Origin:** new
- **Status:** approved
- **Verification:** Search the change for hand-written date, number or currency formatting in user-facing code, including e-mails and documents that a backend produces.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by the KB maintainer on 2026-12-30 (D-127, conventions pack).

### UX-I18N-004 · MUST

When the recorded languages of an application are more than one:

- text shown to users is kept apart from the code, under a key;
- a message is translated as a whole, with named placeholders. It is never built by joining translated pieces;
- plural forms use the plural categories of each language, not only "one" and "many";
- a change that adds or alters text does so in every recorded language, or lists the missing ones in its task;
- a change that adds a language lists in its task the existing texts that are not yet translated or are still in the code;
- a missing translation shows the text of the default language, never a key or an empty space, and is reported to the developers.

This applies to what a change adds or alters. Known older cases that differ are recorded as technical debt (CQ-DEBT-001); this rule alone does not require changing them. With one recorded language this rule is NOT_APPLICABLE.

- **Concepts:** —
- **Sources:** docs/design/complete-standards-enforcement.md §6; W3C, composite messages; Unicode CLDR, plural rules
- **Origin:** new
- **Status:** approved
- **Verification:** A comparison of keys and placeholders between languages finds no unlisted gap. A test removes one translation and sees the default text. The reviewer looks for joined messages.
- **Enforceability:** E-TOOL
- **Checks:** —
- **Note:** Approved by the KB maintainer on 2026-12-30 (D-127, conventions pack).

### UX-I18N-005 · SHOULD

When the recorded languages of an application are more than one, check the changed screens with the longest translation, and in right-to-left order when a recorded language is written that way. Text can wrap and containers can grow.

- **Concepts:** —
- **Sources:** docs/design/complete-standards-enforcement.md §6; W3C, text size in translation
- **Origin:** new
- **Status:** approved
- **Verification:** Screens captured in the longest language, and in one right-to-left language where recorded.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by the KB maintainer on 2026-12-30 (D-127, conventions pack).

## Sources read

| Rule | Source, read 2026-12-30 | What it says |
|---|---|---|
| 002 | [PostgreSQL date and time types](https://www.postgresql.org/docs/19/datatype-datetime.html) | `timestamp with time zone` is stored as UTC and does not keep the original zone |
| 003 | [MDN, Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl), 2026-11-13 | Functions for dates, numbers and plurals exist in the platform |
| 004 | [W3C, composite messages](https://www.w3.org/International/articles/composite-messages/) | Avoid sentences built from translatable pieces; name the variables |
| 004 | [Unicode CLDR plural rules](https://cldr.unicode.org/index/cldr-spec/plural-rules) | Six categories; only `other` is always required |
| 005 | [W3C, text size](https://www.w3.org/International/articles/article-text-size) | Let text wrap; short texts can double or triple in length |

These pages recommend; none of them obliges us. Making 002 and 004 mandatory is our proposal, because a breach shows people a wrong time or an unreadable text. 003 and 005 stay recommended, because a breach is mostly a matter of polish.

**Not covered:** translation quality, search and sorting by language, name and address formats, and legal language requirements (K056).
