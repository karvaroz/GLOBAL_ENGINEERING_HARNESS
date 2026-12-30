# Project Conventions and Internationalization: Rule Texts (Approval Pack)

**Prepared:** 2026-12-30 · **Task:** TASK-ENF-012 · **Approval to draft:** APR-ENF-015 · **Design:** DESIGN-ENF-002, section 6 and decision S3 · **Applies to:** `kb/` at 072346c · **Approver:** the KB maintainer · **Outcome:** C1 to C7 approved on 2026-12-30 ("Approve all seven") as `DESIGN-CONV-001`, until 2027-01-31 (APR-ENF-016, D-127); applied by TASK-ENF-014 (D-136)

Nothing in `kb/` has changed. TASK-ENF-014 applies the approved texts, word for word, and builds the check. Quoted texts below are the proposed wording; everything else explains it.

## 1. Decisions

| # | Decision | Effect | Recommended |
|---|---|---|---|
| C1 | Each application repository keeps a conventions record, and new code follows it (CQ-CONV-001, CQ-CONV-002) | Two new MUST rules | Approve |
| C2 | Intended modules and their allowed dependencies are mandatory for applications (ARC-DES-013) | SHOULD becomes MUST | Approve |
| C3 | One error-handling strategy is mandatory for backends (BE-ENG-002) | SHOULD becomes MUST | Approve |
| C4 | Each technology profile has a "Layout and conventions" section (GOV-PROF-002) | Wider MUST | Approve |
| C5 | Defaults for Next.js, Supabase and PHP | Guidance for new projects, not rules | Approve |
| C6 | An internationalization standard (K059: UX-I18N-001 to 005) | Three new MUST rules, two SHOULD | Approve |
| C7 | Format of the record, one report-only check, and the steps in the playbooks that use them | Playbook steps, one schema, one check | Approve; C1 needs it |

**What depends on what:** C1 and C7 go together. C2, C3, C4 and C6 build on C1, and each can be rejected without affecting the others, except that C5 needs C4.

- If C1 is rejected, C2 to C7 come back as a new draft, because C2 and C3 take their start date from the conventions record.
- If C6 is rejected, the K059 entries, the `locale` field and the `several-languages` trigger are dropped.

**Count if all are approved:** 504 rules become 511: 442 MUST become 449, and 62 SHOULD stay 62 (two leave, two arrive).

## 2. What changes for a project

- **New project:** it takes the defaults of its profiles, the owner changes what they want, and approves the record once.
- **Existing project:** the record describes what most of its code already does. Nothing is moved or renamed. Old code that differs is not a breach; only new and changed code is checked.
- **Small fix in old code:** only the changed lines count. It never forces a move or a rename.
- **When it starts:** at connection to the harness (K080). A project that is already connected needs the record before its next FEATURE or REFACTOR task. A defect or security fix never waits for it.
- **Small repository:** it needs a record too, because GOV-DOD-007 counts scripts, workflows and configuration as applications. Topics that do not apply are marked so, and may share one reason. A repository with documents only needs no record.
- **This harness repository** needs one as well, for `kb/tools/`. It can link to K001 for names and layout.

## 3. C1: the conventions record

### New rules in K031, MAJOR version

> ### CQ-CONV-001 · MUST
>
> Each repository that holds an application (GOV-DOD-007) keeps one conventions record, by default `docs/engineering/conventions.json` (format: `conventions.schema.json`). It has one entry for each topic of the table "Convention topics" below. An entry states:
>
> - the convention, in words that let a reader say whether a file follows it;
> - the paths it covers;
> - its source: the existing code, a profile or the owner;
> - how it is checked: a command that the project defines, or "review" when no tool can check it.
>
> Where another document of the project already holds the convention, or another rule asks for one, the entry links to it and does not repeat it (GOV-SSOT-001, GOV-SSOT-002). A topic that does not apply, to the repository or to some of its paths, is marked NOT_APPLICABLE with a reason. Several topics may share one reason.
>
> In an existing project, the record describes what most of the code already does, with evidence. Where the code has no main pattern, the owner chooses. In a new project, a topic starts from the default of the technology's profile, and the owner may choose otherwise. Where there is no profile, or it has no default, the owner chooses. The owner approves the record, and later each change to it.
>
> A new project has the record before the first task that adds application code. An existing project has it when it is connected to the harness (K080), or, if it already is, before its next FEATURE or REFACTOR task.
>
> - **Concepts:** C091
> - **Sources:** docs/design/complete-standards-enforcement.md §6; D06§5; D10§3
> - **Origin:** new
> - **Status:** approved
> - **Verification:** The record validates, has all topics, its links and commands exist, and the owner's approval is recorded. In an existing project, the reviewer compares three entries with the code.
> - **Enforceability:** E-STRUCT
> - **Checks:** CHK-CONVENTIONS-RECORD
> - **Note:** Approved by the KB maintainer on *date* (*decision ID*, conventions pack).

> ### CQ-CONV-002 · MUST
>
> New and changed code follows the project's conventions record. Conventions for folders and file names apply to files that the change adds or moves. All others apply to the lines that the change adds or alters. A change is not required to move, rename or restyle anything else; doing so needs its own reason (CQ-QUAL-007) and approval.
>
> When a change cannot follow a convention, the record is corrected first, with the owner's approval, or the departure is covered by a waiver (K015). The author does not decide this alone. Where another rule accepts a recorded reason for a deviation (for example DB-ENG-005), the owner's approval is still needed.
>
> - **Concepts:** C091
> - **Sources:** docs/design/complete-standards-enforcement.md §6; CQ-QUAL-005; CQ-QUAL-007
> - **Origin:** new
> - **Status:** approved
> - **Verification:** The commands named in the record pass for the change. For each entry checked by "review", the reviewer names the convention and says whether the changed files follow it.
> - **Enforceability:** E-TOOL
> - **Checks:** CHK-LINT-FORMAT-TYPES, CHK-DEP-BOUNDARIES
> - **Note:** Approved by the KB maintainer on *date* (*decision ID*, conventions pack).

### Convention topics (table in K031, binding through CQ-CONV-001)

| # | Topic | The entry answers | Rule that already covers part of it |
|---|---|---|---|
| 1 | Folders and files | Which top-level folders exist and what belongs in each; how files are named | - |
| 2 | Naming | How code elements, endpoints, tables and columns are named; which language names, comments and documents use | API-ENG-002, DB-ENG-005 |
| 3 | Module responsibilities | Where the list of modules is | ARC-DES-013 |
| 4 | Component organization | Where shared and feature components live, and when one becomes shared | FE-ENG-001, FE-ENG-002 |
| 5 | Layer boundaries | Which layer may use which; what never reaches the client | ARC-DES-013 and the profile |
| 6 | Imports and module dependencies | How imports are written; which are forbidden; no cycles | ARC-DES-013 |
| 7 | Error handling | Where the strategy is | BE-ENG-002, API-ENG-002 |
| 8 | Logging | Which logger and format; which fields never appear | SEC-LOG-001, OBS-MON-008 |
| 9 | Configuration | Where settings are read and checked; how a new one is added | SEC-ENV-002, SEC-SECRETS-001 |
| 10 | Type safety | How strict the type checker is, and which escapes need a reason | CQ-QUAL-002 |
| 11 | Tests | Where each kind of test lives and how it is named | QA-STRAT-001 |
| 12 | Documentation | Where documents live, and which code needs comments | DOC-ENG-001 |
| 13 | Dependency declarations | Which package manager, how versions are written, where the reasons are recorded | SEC-SUPPLY-005, SEC-SUPPLY-006 |

**No contradiction with existing rules:** CQ-QUAL-005 asks for gradual introduction, and only new and changed code is checked. CQ-QUAL-007 asks for a shown cost before anything moves, and CQ-CONV-002 repeats that limit. GOV-SSOT-002 keeps existing documents as owners, and the entry links to them.

**Registry (K017, MINOR):** one row, "Project conventions | `docs/engineering/conventions.json` (CQ-CONV-001) | -". In DOC-ENG-001 (K051, MINOR, as D-116 did for the legal register) the `engineering/` line ends with "conventions".

## 4. C2: ARC-DES-013 (K030, MAJOR)

| Today | Proposed |
|---|---|
| SHOULD | **MUST** |
| "Record the project's intended modules. For each one, state its responsibility, where its code lives, the role that owns it, and which other modules it may depend on. The allowed dependencies contain no cycles." | "Record **the application's** intended modules. For each one, state its responsibility, where its code lives, the role that owns it, and which other modules it may depend on. The allowed dependencies contain no cycles. **The conventions record links to this record, which exists from the same moment (CQ-CONV-001).**" |
| "An existing project starts from the boundaries its code already follows. Each departure from the record is fixed, accepted in the record with its reason, or entered as technical debt (CQ-DEBT-001). Where the stack has a tool for it, check the code against the record automatically, starting report-only (CICD-PIPE-005). A project with a single module marks this NOT_APPLICABLE." | "An existing project starts from the boundaries its code already follows. Each departure **that existed when the record was made** is fixed, accepted in the record with its reason, or entered as technical debt (CQ-DEBT-001). **A change adds no new departure: it is fixed, or the record is changed first with the owner's approval.** Where the stack has a tool for it, check the code against the record automatically, starting report-only (CICD-PIPE-005). **An application** with a single module marks this NOT_APPLICABLE." |

Why: without this record, "wrong folder" and "forbidden import" have nothing to be compared with. The added sentence stops an author from accepting their own new departure.

## 5. C3: BE-ENG-002 (K055, MAJOR)

| Today | Proposed |
|---|---|
| SHOULD | **MUST** |
| "Define one error-handling strategy for the backend and follow it everywhere: how errors are classified (for example invalid input, failed dependency, internal fault), what each class returns to the caller, and what is logged." | "Define one error-handling strategy for the backend: how errors are classified (for example invalid input, failed dependency, internal fault), what each class returns to the caller, and what is logged. **New and changed code follows it. An existing backend starts from what most of its code does; older code known to differ is listed as technical debt (CQ-DEBT-001). The conventions record links to the strategy, which exists from the same moment (CQ-CONV-001). A project without a backend marks this rule NOT_APPLICABLE.**" |

"Follow it everywhere" is replaced on purpose: as a MUST, it would put every existing backend in breach on the first day. The rule does not ask for a search through all old code.

## 6. C4: GOV-PROF-002 (K061, MAJOR)

> Each profile defines its recommended architecture, **layout and conventions,** coding standards, security requirements, testing strategy, performance considerations, recommended tooling, automated checks and compatibility requirements, or marks a section NOT_APPLICABLE with a justification.

New row in the template's section table, after "Recommended architecture":

> | Layout and conventions | A default for each convention topic (K031) that this technology decides, with its source. Defaults are for new projects; an existing project keeps its own | Per GOV-PROF-002 |

The other three profiles get this line under that section, so that all six stay valid:

| Profile | Text |
|---|---|
| K062 GitHub Actions | "NOT_APPLICABLE: GitHub fixes the workflow folder, and the rules of this profile cover the content of the files." |
| K064 Vercel | "NOT_APPLICABLE: a hosting profile; the layout comes from the framework's profile." |
| K113 Claude Code | "NOT_APPLICABLE: AI-INSTR-001 and AI-INSTR-002 say which instruction files exist." |

## 7. C5: defaults in the profiles (each MINOR)

Labels: **Fixed** = the technology requires it. **Official** = its documentation recommends it. **Proposed** = our choice; the documentation leaves it open. Sources were read on 2026-12-30.

Topics that a profile does not list get: "No default: the owner decides, or another profile covers it."

### Next.js (K065)

Next.js "is unopinionated about how you organize and colocate your project files" and asks to "be consistent across the project" ([project structure](https://nextjs.org/docs/app/getting-started/project-structure), page of 2026-07-21). The proposed layout is the one that the harness starter already uses.

| Topic | Default | Label |
|---|---|---|
| 1 Folders and files | Code in `src/`; `public/`, configuration files and `.env*` stay at the root ([src folder](https://nextjs.org/docs/app/api-reference/file-conventions/src-folder), 2025-10-17) | Proposed; what stays at the root is Fixed |
| | `src/app/`: routes and the files Next.js names (`page`, `layout`, `route`, `error` and so on) | Fixed |
| | `src/server/`: code that must never reach the browser. `src/lib/`: code that both sides may use. `src/components/`: shared components. `src/types/`: generated types | Proposed |
| | File names in lower-kebab case, except names that Next.js fixes | Proposed |
| 2 Naming | Components and types in PascalCase; functions and variables in camelCase | Proposed |
| 4 Component organization | A component used by one route stays beside it, in a private folder such as `_components`. It moves to `src/components/` when a second route uses it | Proposed; private folders are a Next.js feature |
| 5 Layer boundaries | `src/server/` files import `server-only`. Client files never import from `src/server/` | FE-NEXT-001, FE-NEXT-002 |
| 6 Imports | Alias `@/*` for `src/*` across folders; relative paths within a folder. Checked with `import/no-restricted-paths` and `import/no-cycle`, or dependency-cruiser (K111) | Proposed; `@/*` is the default alias of `create-next-app` ([installation](https://nextjs.org/docs/app/getting-started/installation), 2026-12-04) |
| 9 Configuration | Two modules read and check the environment: a `server-only` one for server variables (for example `src/server/env.ts`), and one for `NEXT_PUBLIC_` variables (`src/lib/env.ts`). No other file reads `process.env` for application settings | Proposed; keeps FE-NEXT-001 and tightens SEC-NEXT-004 |
| 10 Type safety | Same as FE-NEXT-003, plus `noUncheckedIndexedAccess` | Proposed |
| 11 Tests | Unit tests beside the file, as `name.test.ts`; end-to-end tests in `tests/e2e/`, as `name.spec.ts` | Proposed |

### Supabase / PostgreSQL (K060)

The Supabase pages show no version or date.

| Topic | Default | Label |
|---|---|---|
| 1 Folders and files | `supabase/migrations/<timestamp>_<name>.sql`, created with `supabase migration new` ([migrations](https://supabase.com/docs/guides/deployment/database-migrations)); `supabase/functions/<name>/index.ts` ([functions](https://supabase.com/docs/guides/functions/quickstart)); `supabase/seed.sql` | Fixed by the tool |
| | Migration names in snake_case that say what changes, for example `add_orders_status` | Proposed; the examples in the documentation do this |
| 2 Naming | Table names in lower case with underscores ([tables](https://supabase.com/docs/guides/database/tables)) | Official |
| | Columns in the same style; tables in the plural; `<table>_<columns>_idx` for indexes. The project's own list is the DB-ENG-005 record | Proposed |
| 5 Layer boundaries | The schema, grants and policies change only through migrations; never directly in the remote database (same migrations page) | Official; DB-SUPA-002 |
| 10 Type safety | Database types are generated into one file, which nobody edits | Proposed; follows this profile's guidance for API-ENG-005 |
| 11 Tests | Database tests in `supabase/tests/database/`, as `name.test.sql`, run with `supabase test db` ([testing](https://supabase.com/docs/guides/database/testing)) | Official folder; the file name is Proposed |

### PHP / Composer (K063)

The PHP-FIG pages show no date; only PER shows a version.

| Topic | Default | Label |
|---|---|---|
| 1 Folders and files | Namespaces match folders and class names match file names, including upper and lower case ([PSR-4](https://www.php-fig.org/psr/psr-4/)). Each class has its own file ([PSR-1](https://www.php-fig.org/psr/psr-1/)) | Required by the standard, when a project adopts it |
| | Code in `src/`, tests in `tests/`, web entry points in `public/` | Proposed. A framework's own layout wins |
| 2 Naming | Classes in PascalCase, methods in camelCase, class constants in UPPER_CASE (PSR-1). [PER Coding Style 3.1](https://www.php-fig.org/per/coding-style/) requires PSR-1 and adds PascalCase for enum cases | Required by the standard, when a project adopts it |
| 5, 6 Layers and imports | No default layers. Checked with Deptrac, where the PHP version allows it | Proposed |
| 8 Logging | A logger with the PSR-3 interface. [PSR-3](https://www.php-fig.org/psr/psr-3/) does not define an output format; OBS-MON-008 does | Proposed |
| 10 Type safety | The PHPStan or Psalm level of CQ-PHP-001 is written in the record | Same as CQ-PHP-001 |
| 11 Tests | `tests/` mirrors `src/`; the class is named `<Class>Test` | Proposed |

**To check when applying:** K111 says that Deptrac needs PHP 8.2 or newer. Its current main page says 8.3 or newer. TASK-ENF-014 corrects K111 only after confirming the version.

## 8. C6: internationalization standard (new K059, `03-standards/internationalization.md`, 1.0.0)

**Purpose text:**

> This standard covers applications that show text, dates, numbers or amounts to people, or that store moments in time. It does not ask any project to support a second language. A project with one language needs no translation library or language files (GOV-PRIN-005). The language of a page and of its parts is covered by WCAG 3.1.1 and 3.1.2 through UX-A11Y-001 and is not repeated here.

> ### UX-I18N-001 · MUST
>
> Record which languages the application's users are offered, which one is the default, and which time zone and currencies it uses to display values. The owner decides them; one language is a valid answer. An agent does not assume them from the language of the code, the request or the user. The conventions record holds them, separately for each application in the repository where they differ, and they are due when CQ-CONV-001 asks for that record. An application that shows nothing to people marks this rule NOT_APPLICABLE.
>
> - **Concepts:** —
> - **Sources:** docs/design/complete-standards-enforcement.md §6
> - **Origin:** new
> - **Status:** approved
> - **Verification:** The `locale` part of the conventions record is filled in and approved by the owner.
> - **Enforceability:** E-STRUCT
> - **Checks:** CHK-CONVENTIONS-RECORD
> - **Note:** Approved by the KB maintainer on *date* (*decision ID*, conventions pack).

> ### UX-I18N-002 · MUST
>
> Store a moment in time so that it means the same everywhere: in UTC, or with its offset. When the original time zone matters later, store its name too. A date without a time (for example a birthday or a due date) is stored as a date. A future local appointment is stored as local time with its time zone name. Text that shows a time makes its time zone clear when readers may be in different zones.
>
> This applies to what a change adds or alters. Known older cases that differ are recorded as technical debt (CQ-DEBT-001); this rule alone does not require changing them.
>
> - **Concepts:** —
> - **Sources:** docs/design/complete-standards-enforcement.md §6; PostgreSQL 19 documentation, date and time types
> - **Origin:** new
> - **Status:** approved
> - **Verification:** Review of new or changed date and time fields. A test stores a value, and reads and shows it with the server set to another time zone.
> - **Enforceability:** E-JUDG
> - **Checks:** —
> - **Note:** Approved by the KB maintainer on *date* (*decision ID*, conventions pack).

> ### UX-I18N-003 · SHOULD
>
> Format dates, times, numbers, amounts and plurals for the reader's language with the platform's own functions, not with hand-written patterns.
>
> - **Concepts:** —
> - **Sources:** docs/design/complete-standards-enforcement.md §6; MDN, Intl
> - **Origin:** new
> - **Status:** approved
> - **Verification:** Search the change for hand-written date, number or currency formatting in user-facing code, including e-mails and documents that a backend produces.
> - **Enforceability:** E-JUDG
> - **Checks:** —
> - **Note:** Approved by the KB maintainer on *date* (*decision ID*, conventions pack).

> ### UX-I18N-004 · MUST
>
> When the recorded languages of an application are more than one:
>
> - text shown to users is kept apart from the code, under a key;
> - a message is translated as a whole, with named placeholders. It is never built by joining translated pieces;
> - plural forms use the plural categories of each language, not only "one" and "many";
> - a change that adds or alters text does so in every recorded language, or lists the missing ones in its task;
> - a change that adds a language lists in its task the existing texts that are not yet translated or are still in the code;
> - a missing translation shows the text of the default language, never a key or an empty space, and is reported to the developers.
>
> This applies to what a change adds or alters. Known older cases that differ are recorded as technical debt (CQ-DEBT-001); this rule alone does not require changing them. With one recorded language this rule is NOT_APPLICABLE.
>
> - **Concepts:** —
> - **Sources:** docs/design/complete-standards-enforcement.md §6; W3C, composite messages; Unicode CLDR, plural rules
> - **Origin:** new
> - **Status:** approved
> - **Verification:** A comparison of keys and placeholders between languages finds no unlisted gap. A test removes one translation and sees the default text. The reviewer looks for joined messages.
> - **Enforceability:** E-TOOL
> - **Checks:** —
> - **Note:** Approved by the KB maintainer on *date* (*decision ID*, conventions pack).

> ### UX-I18N-005 · SHOULD
>
> When the recorded languages of an application are more than one, check the changed screens with the longest translation, and in right-to-left order when a recorded language is written that way. Text can wrap and containers can grow.
>
> - **Concepts:** —
> - **Sources:** docs/design/complete-standards-enforcement.md §6; W3C, text size in translation
> - **Origin:** new
> - **Status:** approved
> - **Verification:** Screens captured in the longest language, and in one right-to-left language where recorded.
> - **Enforceability:** E-JUDG
> - **Checks:** —
> - **Note:** Approved by the KB maintainer on *date* (*decision ID*, conventions pack).

| Rule | Source, read 2026-12-30 | What it says |
|---|---|---|
| 002 | [PostgreSQL date and time types](https://www.postgresql.org/docs/19/datatype-datetime.html) | `timestamp with time zone` is stored as UTC and does not keep the original zone |
| 003 | [MDN, Intl](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Intl), 2026-11-13 | Functions for dates, numbers and plurals exist in the platform |
| 004 | [W3C, composite messages](https://www.w3.org/International/articles/composite-messages/) | Avoid sentences built from translatable pieces; name the variables |
| 004 | [Unicode CLDR plural rules](https://cldr.unicode.org/index/cldr-spec/plural-rules) | Six categories; only `other` is always required |
| 005 | [W3C, text size](https://www.w3.org/International/articles/article-text-size) | Let text wrap; short texts can double or triple in length |

These pages recommend; none of them obliges us. Making 002 and 004 mandatory is our proposal, because a breach shows people a wrong time or an unreadable text. 003 and 005 stay recommended, because a breach is mostly a matter of polish.

**Not covered:** translation quality, search and sorting by language, name and address formats, and legal language requirements (K056).

## 9. C7: format, check and playbook steps

### Format: `kb/06-schemas/conventions.schema.json`

One JSON file, because a program has to read it. Fields:

| Field | Content | Required |
|---|---|---|
| `version` | Whole number, raised with each approved change | Yes |
| `approval_id` | The approval record or register entry of this version | Yes |
| `topics` | Exactly one entry for each of the 13 keys `folders`, `naming`, `modules`, `components`, `layers`, `imports`, `errors`, `logging`, `configuration`, `types`, `tests`, `documentation`, `dependencies` | Yes |
| `locale` | A list with one entry for each application, or group of applications with the same answers. Each has `paths` and either `default_language`, `languages` (BCP 47 codes), `display_time_zone` (name from the IANA list, or `user`) and `currencies` (ISO 4217), or `not_applicable` with a reason | Yes |

A topic holds `not_applicable` with a reason, or a list. An item of the list is `paths` with `not_applicable` and a reason, or a convention:

| Field | Content | Required |
|---|---|---|
| `convention` or `link` | The text, or the path of the project document that holds it | Exactly one |
| `paths` | Path patterns it covers | Yes |
| `source` | `code`, `profile` or `owner` | Yes |
| `evidence` | For `code`: where the pattern was seen | When the source is `code` |
| `check` | The name of a command that the project defines, or `review` | Yes |

```json
{
  "version": 1,
  "approval_id": "APR-EXAMPLE-001",
  "locale": [
    { "paths": ["src/**"], "default_language": "en", "languages": ["en"], "display_time_zone": "user", "currencies": [] }
  ],
  "topics": {
    "tests": [
      { "convention": "Unit tests sit beside the file they test, as name.test.ts",
        "paths": ["src/**"], "source": "code", "evidence": "All 4 unit tests under src/", "check": "review" }
    ],
    "components": { "not_applicable": "The project has no user interface" }
  }
}
```

The example shows two topics; a real record has all 13.

The approval must be valid on the day the version is approved. When it expires later, the record stays in force.

### Check: `CHK-CONVENTIONS-RECORD` in `check_outputs.py`, report-only

| Situation | Result |
|---|---|
| No record, or the file cannot be read | WARN: CQ-CONV-001 asks for one |
| A topic is missing, or an entry breaks the format | FAIL |
| A linked file does not exist or lies outside the project | FAIL |
| `check` names a command that the project's manifest does not define | FAIL |
| The approval does not exist in the project's records, or could not be read | WARN |
| Otherwise | PASS: "the record is complete; this does not show that the code follows it" |

It reads names only and never runs a command. Whether the commands pass is CQ-CONV-002, through the project's own CI. It cannot see whether the record describes the code truthfully; the reviewer compares three entries.

K100 lists it (MINOR). As a report-only check it blocks nothing (CICD-PIPE-005).

### Playbook steps

| Document | Text | Version |
|---|---|---|
| K080, stage A | Add: "Look for the conventions that the code already follows, for each topic of K031, with evidence." | MAJOR |
| K080, stage B | Add: "Draft the conventions record (CQ-CONV-001) as part of the approval request, not as a separate file." | |
| K080, stage C, item K | Add: "Include the drafted conventions record; the owner approves it with the request." | |
| K080, stage D | Add: "Add the approved conventions record." | |
| K082, implementer step 1 | Add: "Read the project's conventions record. When a FEATURE or REFACTOR task finds none, stop and propose the task that creates it (CQ-CONV-001)." | MAJOR |
| K082, verifier step 2 | Add: "Answer the conventions that the record marks `review` for the changed files (CQ-CONV-002)." | |
| K084, facet `ui` | "K043, K044" becomes "K043, K044, **K059**" | MAJOR |
| K084, facet `data` | "K041, K034" becomes "K041, K034; **also K059 for dates and times**" | |
| K084, facet `api` | "K040, K035" becomes "K040, K035; **also K059 for dates and times**" | |
| K084, facet `backend` | "K055, K038" becomes "K055, K038; **also K059 for dates, times and text sent to people**" | |

LIGHT does not change: such an edit alters no behaviour, and the owner sees the whole diff.

## 10. Rows for the rule map

| Rule | Applies when | Main proof | Also needs | Blocks | Today | Checks |
|---|---|---|---|---|---|---|
| CQ-CONV-001 | `project-setup` or `new-behaviour` or `refactor` | Validated record | Owner approval | Before work starts | Listed, not built | CHK-CONVENTIONS-RECORD |
| CQ-CONV-002 | `every-change` | Automatic check | Independent review | Before done | Follows project CI | CHK-LINT-FORMAT-TYPES, CHK-DEP-BOUNDARIES |
| ARC-DES-013 | `every-change` | Automatic check | Validated record, independent review | Before done | Listed, not built | CHK-DEP-BOUNDARIES |
| BE-ENG-002 | `backend` or `api` | Independent review | Validated record | Before done | No check | - |
| UX-I18N-001 | `project-setup` or `new-behaviour` or `refactor` | Validated record | Owner approval | Before work starts | Listed, not built | CHK-CONVENTIONS-RECORD |
| UX-I18N-002 | `data` or `ui` or `api` or `backend` | Independent review | Executed test | Before done | No check | - |
| UX-I18N-003 | `ui` or `backend` | Independent review | - | Before done | No check | - |
| UX-I18N-004 | `several-languages` | Executed test | Independent review | Before done | No check | - |
| UX-I18N-005 | `several-languages` | Independent review | - | Before done | No check | - |

CHK-DEP-BOUNDARIES, the second check of CQ-CONV-002, is not built. TASK-ENF-014 also fills the columns that TASK-ENF-009 adds; for UX-I18N-003 and 005 the reviewer confirms a deviation.

When TASK-ENF-014 has built CHK-CONVENTIONS-RECORD, its two rows change to "reports only". K100 also adds CQ-CONV-002 to the rows of its two checks.

**New trigger `several-languages`:** the conventions record lists more than one language, or the project has folders or files of translations: `locale`, `locales`, `_locales`, `i18n`, `lang`, `messages`, `translations`, `values-xx`, `.po`, `.arb`, `.resx` or `.strings`. When there is no record, it is raised by the files alone. `messages` also matches chat features; the report then asks for confirmation. GOV-PROF-002 keeps its row.

**Questions the reviewer answers** where no check exists, so that no new mandatory rule enters without a usable mechanism:

| Rule | Question |
|---|---|
| CQ-CONV-002 | For each `review` entry that covers a changed file: does it follow it? Name the file |
| ARC-DES-013 | Does the change add an import between modules that the module record does not allow, a cycle, or code outside every recorded module? Name the file |
| BE-ENG-002 | Which class of the strategy does each new or changed error path belong to, and does it return and log what that class says? |
| UX-I18N-002 | For each new or changed date or time field: is it a moment, a date or a local appointment, and does its type fit? |
| UX-I18N-004 | Are there joined messages, or new texts missing in a recorded language? |

UX-I18N-004 needs an executed test, which the project writes. Until a shared key comparison exists, the reviewer's answer is the only common proof.

## 11. Evidence and limits (AI-INSTR-004)

- **`observed`:** no rule covers folders, tests or languages (search of `kb/` at 072346c). The Next.js and Supabase defaults were compared with the starter's files, configuration and one migration.
- **`reported`:** that a record reduces inconsistent code. No trial ran. TASK-ENF-014 makes a trial record for the starter.
- **Starter differences:** it has no `src/components/` yet and does not check import cycles. It reads `process.env.NEXT_RUNTIME` outside its environment module; that is a framework value, not an application setting.
- **Cost:** each project needs one inspection and one approval, and each review gets a few more questions. The size of that cost is unknown until the trial.
- **Not enforced yet:** nothing here blocks a merge. CHK-CONVENTIONS-RECORD reports, and CHK-DEP-BOUNDARIES only works where the project has a boundary tool.

## 12. What happens after approval

TASK-ENF-014 applies the texts. It needs its own approval, and TASK-ENF-009 and 010 first.

| Change | Files |
|---|---|
| MAJOR | K030, K031, K055, K061, K080, K082, K084 |
| MINOR | K017, K051, K060, K062, K063, K064, K065, K100, K113 |
| PATCH, if the Deptrac version is confirmed | K111 |
| New | K059, `conventions.schema.json` |
| Data and tools | `catalog.json`, rule map, `rule-triggers.csv`, `trigger-patterns.json`, rule index, `check_outputs.py` with its samples |
| Regenerated or updated | `dist/adapters/`, `README.md` |

The task's file list and dependencies were completed together with this pack. If its pull request exceeds the review limit, the texts and the check go in two.

## 13. Review record

| Round | Reviewer | Result |
|---|---|---|
| 1, 2026-12-30, at f36b87e | Independent read-only agent session, top tier (CQ-REVIEW-007) | Request changes: 7 blocking, 13 non-blocking. All are applied in this revision |
| 2, 2026-12-30, at 29e8346 | The same reviewer | Approve: all earlier findings resolved; 7 new non-blocking points. They are applied since and were not rechecked |
