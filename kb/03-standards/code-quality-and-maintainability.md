---
id: K031
title: Code Quality and Maintainability
layer: standard
domains: [CQ, CQ-DEAD]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 3.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K010, K012, K013, K111]
related: [K024, K030, K048, K062, K071, K074]
sources: [C090, C093, C094, C095, C101, C103, C104, D06 §5, D10 §3, D03 §4, D12 §3A, D01 §1, D01 §3, D01 §6, D01 §7, decision-log D-15 (revised), decision-log D-112, decision-log D-127]
supersedes: []
---

# Code Quality and Maintainability

## Purpose

This standard covers how code quality is assessed and improved, and the principles behind dead-code work. It consolidates D06 §5, D10 §3, D03 §4, D12 §3A and the principles of D01.

The dead-code **method** (candidate types, tracing steps, the ten purpose questions, report format) lives in playbook K074. This standard holds only the principles that the method serves.

Rules that apply here and are not repeated:

| Rule | Topic |
|---|---|
| GOV-PRIN-003 | Preserve existing functionality |
| GOV-PRIN-005 | No dependencies or abstractions without demonstrated need |
| GOV-PRIN-008 | Reuse before creating; do not duplicate business logic |
| GOV-PRIN-010 | Never suppress findings or lower thresholds to pass |
| GOV-PRIN-016 | SOLID, DRY, KISS, YAGNI where they fit; no stylistic rewrites |
| GOV-EVID-009 | Tool output is a candidate; classification needs a traced execution path |
| GOV-AUTH-005 | Removing functionality needs named approval |
| GOV-EXC-002 | Suppressions reference a waiver |
| CICD-GHA-008 | Quality gates block new violations against the default branch |
| CQ-REVIEW-003 | Code-review checklist |

Tools are cited by capability. Candidate tools per capability, with licence and cost class, are in K111.

## Rules

### CQ-QUAL-001 · MUST

Assess code quality on these dimensions, for the components that exist:

- readability, naming conventions and code organization;
- type safety;
- complexity;
- duplication;
- dead, unused or unreachable code, and functions with no identifiable callers;
- unused and outdated dependencies;
- error handling, input validation and logging;
- separation of responsibilities and coupling;
- reusability, maintainability and testability;
- configuration management;
- documentation;
- technical debt.

- **Concepts:** C090
- **Sources:** D10§3; D03§4; D12§3A; D06§5
- **Origin:** source
- **Status:** approved
- **Verification:** Audit report covers each dimension or marks it NOT_APPLICABLE.
- **Enforceability:** E-JUDG
- **Checks:** —

### CQ-QUAL-002 · MUST

Configure consistent coding standards for the project's actual stack: linting, formatting, type checking and static analysis. Run the same checks locally and in CI (CICD-GHA-007).

- **Concepts:** C091
- **Sources:** D06§5; D10§3
- **Origin:** source
- **Status:** approved
- **Verification:** Configuration files present and active (GOV-EVID-005); CI runs them.
- **Enforceability:** E-TOOL
- **Checks:** CHK-LINT-FORMAT-TYPES

### CQ-QUAL-003 · MUST

Identify dead code, unused dependencies, duplicated logic, overly complex functions, weak typing and architectural inconsistencies. Use duplication, complexity, dead-code and dependency analysis where the stack has tools for them.

- **Concepts:** C095
- **Sources:** D06§5; D10§3
- **Origin:** source
- **Status:** approved
- **Verification:** Audit report lists these findings, each with evidence.
- **Enforceability:** E-TOOL
- **Checks:** CHK-DUPLICATION, CHK-COMPLEXITY
- **Note:** The free default toolchain has no duplication or complexity metrics (D-15 revised). Covering them is left to the stack profiles.

### CQ-QUAL-004 · MUST

Configure sensible quality thresholds for the project. How a threshold may and may not change is governed by GOV-PRIN-010.

- **Concepts:** C093
- **Sources:** D10§3
- **Origin:** source
- **Status:** approved
- **Verification:** Thresholds recorded in tool configuration.
- **Enforceability:** E-STRUCT
- **Checks:** —

### CQ-QUAL-005 · MUST

Introduce new quality rules into an existing project gradually. Do not break existing functionality just to satisfy a new linting or formatting rule.

- **Concepts:** C093
- **Sources:** D10§3; D06§5
- **Origin:** source
- **Status:** approved
- **Verification:** New rules are baselined or report-only first; behaviour-changing lint fixes go through tests.
- **Enforceability:** E-JUDG
- **Checks:** —

### CQ-QUAL-006 · MUST

Do not fix all static-analysis and lint findings automatically. Review them, then prioritize changes by impact and risk.

- **Concepts:** C094
- **Sources:** D06§5
- **Origin:** source
- **Status:** approved
- **Verification:** Bulk auto-fix commits are absent, or each is justified and reviewed.
- **Enforceability:** E-JUDG
- **Checks:** —

### CQ-QUAL-007 · MUST

Report a structural problem (size, complexity, nesting, naming, duplication, abstraction, or where files and folders sit) as a finding only when the finding names the maintenance cost it causes in this project, with evidence: for example a defect it led to, a change that has to be repeated in several places, or a responsibility whose home cannot be found.

- A size or complexity value above a limit is a candidate (GOV-EVID-009), never a finding on its own. Weigh the language, the framework and the purpose of the code.
- A structural candidate with no such cost shown is not a defect candidate under GOV-EVID-018. The report still lists it, apart from the findings, with its location, its value and why no cost was shown. Values raised by one tool rule may share a row. A candidate that also points to a security problem or wrong behaviour stays under GOV-EVID-018.
- Recommend merging similar code only when the copies serve the same responsibility and are expected to change together. Otherwise record why they stay apart.
- Recommend moving, splitting or renaming files or folders only when the finding shows what the current layout costs. The recommendation gives the before and after trees, the existing conventions it keeps, and steps that can each be made and verified alone.

- **Concepts:** C090, C095
- **Sources:** D10§3; D03§4; D12§3A; GOV-PRIN-016; GOV-PRIN-018; decision-log D-112
- **Origin:** new
- **Status:** approved
- **Verification:** Each structural finding states its maintenance cost with evidence; each merge recommendation states the shared responsibility; each layout recommendation has both trees and its steps; structural candidates without a cost are listed with their reason.
- **Enforceability:** E-JUDG
- **Checks:** CHK-DUPLICATION, CHK-COMPLEXITY
- **Note:** Approved by the KB maintainer on 2026-12-24 (D-112).

### CQ-CONV-001 · MUST

Each repository that holds an application (GOV-DOD-007) keeps one conventions record, by default `docs/engineering/conventions.json` (format: `conventions.schema.json`). It has one entry for each topic of the table "Convention topics" below. An entry states:

- the convention, in words that let a reader say whether a file follows it;
- the paths it covers;
- its source: the existing code, a profile or the owner;
- how it is checked: a command that the project defines, or "review" when no tool can check it.

Where another document of the project already holds the convention, or another rule asks for one, the entry links to it and does not repeat it (GOV-SSOT-001, GOV-SSOT-002). A topic that does not apply, to the repository or to some of its paths, is marked NOT_APPLICABLE with a reason. Several topics may share one reason.

In an existing project, the record describes what most of the code already does, with evidence. Where the code has no main pattern, the owner chooses. In a new project, a topic starts from the default of the technology's profile, and the owner may choose otherwise. Where there is no profile, or it has no default, the owner chooses. The owner approves the record, and later each change to it.

A new project has the record before the first task that adds application code. An existing project has it when it is connected to the harness (K080), or, if it already is, before its next FEATURE or REFACTOR task.

- **Concepts:** C091
- **Sources:** docs/design/complete-standards-enforcement.md §6; D06§5; D10§3
- **Origin:** new
- **Status:** approved
- **Verification:** The record validates, has all topics, its links and commands exist, and the owner's approval is recorded. In an existing project, the reviewer compares three entries with the code.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-CONVENTIONS-RECORD
- **Note:** Approved by the KB maintainer on 2026-12-30 (D-127, conventions pack).

### CQ-CONV-002 · MUST

New and changed code follows the project's conventions record. Conventions for folders and file names apply to files that the change adds or moves. All others apply to the lines that the change adds or alters. A change is not required to move, rename or restyle anything else; doing so needs its own reason (CQ-QUAL-007) and approval.

When a change cannot follow a convention, the record is corrected first, with the owner's approval, or the departure is covered by a waiver (K015). The author does not decide this alone. Where another rule accepts a recorded reason for a deviation (for example DB-ENG-005), the owner's approval is still needed.

- **Concepts:** C091
- **Sources:** docs/design/complete-standards-enforcement.md §6; CQ-QUAL-005; CQ-QUAL-007
- **Origin:** new
- **Status:** approved
- **Verification:** The commands named in the record pass for the change. For each entry checked by "review", the reviewer names the convention and says whether the changed files follow it.
- **Enforceability:** E-TOOL
- **Checks:** CHK-LINT-FORMAT-TYPES, CHK-DEP-BOUNDARIES
- **Note:** Approved by the KB maintainer on 2026-12-30 (D-127, conventions pack).

### CQ-DEAD-001 · MUST

Never assume that code without an apparent caller is unnecessary. It may point to missing functionality, an unfinished workflow, a missing interface or integration, or an undocumented operational process. Establish why it is unused before deciding what to do with it.

- **Concepts:** C100
- **Sources:** D01§1; D04§3
- **Origin:** source
- **Status:** approved
- **Verification:** Each dead-code finding records the established reason (K074 report).
- **Enforceability:** E-JUDG
- **Checks:** —

### CQ-DEAD-002 · MUST

Before concluding that a component is unused, or that a connection is missing, trace in both directions: forward from the component to everything that calls, consumes or schedules it, and backward from each major business workflow to the components it should reach. The tracing checklist is in K074.

- **Concepts:** C101
- **Sources:** D01§3B
- **Origin:** source
- **Status:** approved
- **Verification:** Findings record both tracing directions.
- **Enforceability:** E-JUDG
- **Checks:** —

### CQ-DEAD-003 · MUST

Determine the intended business purpose of each potentially unused component from repository evidence: code, commit history where available, documentation, migrations, tests and established patterns. The purpose questions are in K074.

- **Concepts:** C103
- **Sources:** D01§3C
- **Origin:** source
- **Status:** approved
- **Verification:** Each finding cites the evidence for its stated purpose, or marks it UNCLEAR.
- **Enforceability:** E-JUDG
- **Checks:** —

### CQ-DEAD-004 · MUST

Measure dead-code work by disposition coverage, not code utilization. The target is that every finding is investigated and has a disposition (K013), every retained component has a justified purpose, and every unresolved item has an explanation and an owner or next step. Components may legitimately exist for internal, administrative, security, integration or operational use.

- **Concepts:** C104
- **Sources:** D01§7
- **Origin:** source
- **Status:** approved
- **Verification:** Disposition coverage stated with numerator and denominator (GOV-EVID-011).
- **Enforceability:** E-STRUCT
- **Checks:** CHK-FINDING-DISPOSITION

### CQ-DEAD-005 · MUST

Do not create an interface for unused functionality without identifying a real user or business need. Document functionality that is kept on purpose for manual or external use.

- **Concepts:** C105
- **Sources:** D01§6
- **Origin:** source
- **Status:** approved
- **Verification:** Retained-for-manual-use items appear in the report or project documentation.
- **Enforceability:** E-JUDG
- **Checks:** —

### CQ-DEBT-001 · MUST

Record each known piece of technical debt in the debt register (DOC-ENG-003) with: a description and location; a category (code, design or architecture, dependency or end-of-life, test, documentation, infrastructure); whether it was taken on deliberately or arose unnoticed; its impact, meaning what it slows down or puts at risk; the estimated effort to remove it (GOV-VOC-004); and an owner.

- **Concepts:** C290
- **Sources:** D05§4; missing-coverage.md GAP-DEBT
- **Origin:** new
- **Status:** approved
- **Verification:** Debt register entries have every field.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-DEBT (W7). Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

### CQ-DEBT-002 · MUST

When debt is taken on deliberately, record it when the shortcut is made, with the reason and the condition for paying it back. Recording debt never covers a breach of a MUST rule: that needs a waiver (K015).

- **Concepts:** C290
- **Sources:** missing-coverage.md GAP-DEBT
- **Origin:** new
- **Status:** approved
- **Verification:** Shortcut tasks link to a debt entry; no debt entry stands in for a waiver.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** GAP-DEBT (W7). Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

### CQ-DEBT-003 · SHOULD

Prioritize debt by its impact (the cost of keeping it) against the effort to remove it. Debt that creates a security, data or reliability risk is also recorded as a finding with a severity (K090), so it is ranked with other risks.

- **Concepts:** C290
- **Sources:** missing-coverage.md GAP-DEBT
- **Origin:** new
- **Status:** approved
- **Verification:** Debt entries with risk link to findings.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** GAP-DEBT (W7). Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

### CQ-DEBT-004 · SHOULD

Review the debt register on a cadence the project records (for example at each milestone), and plan capacity for paying debt back alongside new work (PLAN-008).

- **Concepts:** C290
- **Sources:** missing-coverage.md GAP-DEBT
- **Origin:** new
- **Status:** approved
- **Verification:** Register shows the date of its last review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** GAP-DEBT (W7). The cadence is set by the project. Approved by Karina Vargas Rios on 2026-11-17 (D-41, W7 batch 2 approval pack).

## Convention topics

The conventions record has one entry for each topic (CQ-CONV-001).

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
