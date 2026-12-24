# Codebase Health: Judging Structure and Stopping Its Decline (Approval Pack)

**Prepared:** 2026-12-24 · **Applies to:** `main` at de646a6 (D-109) · **Input:** an external proposal ("Codebase Organization, Consistency & Maintainability") pasted by the owner in session, audited read-only against the KB · **Decision ID if approved:** the next free one, assigned at merge (GOV-TRC-007) · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** G1 to G5 approved on 2026-12-24 ("Approve, end of today"), expires 2026-12-24 23:59 local

Nothing in `kb/` had changed when this pack was prepared; the approved edits were applied afterwards under D-112. The owner chose to extend existing documents rather than add a playbook, and asked for this pack. That request is not an approval of its edits (GOV-AUTH-014).

**Evidence basis (AI-INSTR-004) for every group: `reported`.** The gaps come from reading the KB. No recorded session shows them and no trial ran, so the effect on audits is unproven.

## 1. Summary

| Group | Gap | Change | Strength | Recommended |
|---|---|---|---|---|
| G1 | Nothing says how to judge structure | K031: new rule CQ-QUAL-007 | MUST | Approve |
| G2 | No rule on module boundaries or dependency cycles | K030: new rule ARC-DES-013 | SHOULD | Approve |
| G3 | K071 sends setup instructions to K051, which has no rule for them | K051: new rule DOC-ENG-008 | MUST | Approve |
| G4 | Audits do not ask what stops the code from getting worse | K071: a standards enforcement table, and a comparison on re-runs | Mandatory step | Approve |
| G5 | Duplication, complexity and cycles have no check; cycles have no tool | K100: three report-only checks. K111: three tools | None: reference and catalog | Approve |

**Dependencies:** G4 cites the rules of G1, G2 and G3. G5 names ARC-DES-013 (G2) and CQ-QUAL-007 (G1), and the K031 and K030 rules name its checks (CQ-QUAL-003 and ARC-DES-013). Approve all five together, or say which to drop and the text will be reworked before it is applied.

## 2. Validation of the proposal

| Claim or request | Status | Basis |
|---|---|---|
| Add codebase health as a control domain with eight dimensions | ALREADY_FIXED | CQ-QUAL-001 and ARC-DES-001 already require these dimensions, apart from the gaps below |
| Formatter, linter, type checker and static analysis, run locally and in CI | ALREADY_FIXED | CQ-QUAL-002, CICD-PIPE-001 to CICD-PIPE-004 |
| Progressive enforcement, no mass reformatting | ALREADY_FIXED | CQ-QUAL-005, CQ-QUAL-006, CICD-PIPE-005, CICD-GHA-008 |
| No default to microservices or rewrites | ALREADY_FIXED | ARC-DES-002, ARC-DES-003, GOV-PRIN-016 |
| Universal standards separate from technology standards | ALREADY_FIXED | GOV-PROF-003, GOV-PROF-004 |
| No rigid thresholds; similar code is not always duplication; restructure only for a real problem | CONFIRMED | No rule states these tests (G1) |
| Architecture drift, circular dependencies, unclear module ownership | CONFIRMED | A search of `kb/` finds no rule on cycles or on recording module boundaries (G2) |
| Developer onboarding | PARTIALLY_CONFIRMED | CICD-PIPE-009 assesses the developer setup and K071 area J names setup instructions, but no rule says what they must contain (G3) |
| Documented, configured, enforced, verified: a four-level model | PARTIALLY_CONFIRMED | The distinction is useful and missing from the audit. A new scale would overlap with `evidence_level` (K013) and check modes (K100), so G4 uses columns |
| Judge whether mechanisms prevent decline, not only today's state | CONFIRMED | K071 step 9 updates findings on a re-run but compares nothing else (G4) |
| 15 audit deliverables | ALREADY_FIXED | K099 T2 holds them; the enforcement table is the addition |
| Changes to K042, K077 and K082 | FALSE_POSITIVE | FE-ENG-001, FE-ENG-002, PLAN-004 and the K082 procedure already cover the frontend, roadmap and implementation parts |

## 3. Proposed edits

Appendix A holds the exact text. The main points:

- **G1, CQ-QUAL-007.** A structural finding must name the maintenance cost it causes. A number over a limit is only a candidate. Copies are merged only if they share a responsibility and change together. K074, which owns duplicated code in a full audit, already loads K031, but its own text does not apply the rule yet (review, N3; G7).
- **G2, ARC-DES-013.** The project records its modules, their owner roles and their allowed dependencies. Existing projects start from the boundaries the code already has. It is a SHOULD so that small projects are not forced into the record.
- **G3, DOC-ENG-008.** The README leads to working setup instructions. They are verified by following them; otherwise the setup is marked NOT_VERIFIED.
- **G4, K071.** Area A gets one row per standard: documented, configured, run locally, CI mode, latest result, exceptions. Re-runs report which rows moved. Figures are compared only when the same tool, version and configuration produced them.
- **G5, K100 and K111.** Duplication and complexity stay report-only permanently. Boundaries may move to blocking after two triaged runs. The harness implements none of them: they run the project's own tool where it has one.

## 4. Version effect

| Document | From → To | Why |
|---|---|---|
| K031 | 1.0.0 → 2.0.0 | New MUST (G1) |
| K030 | 3.0.0 → 3.1.0 | New SHOULD (G2) |
| K051 | 1.0.1 → 2.0.0 | New MUST (G3) |
| K071 | 3.0.1 → 4.0.0 (6.0.0 after the merges with `main`, see Addendum 2) | Mandatory step widened (G4) |
| K100 | 2.14.0 → 2.15.0 | New rows (G5) |
| K111 | 1.9.0 → 1.10.0 | New rows (G5) |

Rules go from 475 to 478: 418 MUST and 60 SHOULD. The README counts change with them. The generated adapters in `dist/` do not change.

## 5. Checks run on the edits

All in a throwaway clone.

| Tree | Result |
|---|---|
| `main` at de646a6, unedited | `kb_check.py`: 28 pass, 0 fail, 1 warn (the known K114 one) |
| The same, with Appendix A | 27 pass, 0 fail, 2 warn. The second warning is the unassigned decision ID, expected on a branch |

Tool licences and versions were read from the npm, PyPI and Packagist registries on 2026-12-24. Repository activity was not checked, and no tool was installed or run.

**Not tested:** agent behaviour, and the three new checks.

## 6. Risks

- **More work per audit.** Area A gains a table with evidence in each row. No agent session is added.
- **Fewer structural findings.** CQ-QUAL-007 can hide a real problem whose cost is hard to show. Correction (review, B1): the approved text gives such a case no permitted outcome in the candidate log. G6 fixes this.
- **DOC-ENG-008 applies to every project.** Existing projects without setup instructions will get a finding at their next audit.
- **Other sessions.** `main` moved from b5bd7b0 to de646a6 while this pack was written, and only the README counts had to be redone. If it moves again before the edits are applied, recompute those counts and rerun the checks.

## 7. Not proposed

- **A separate codebase-health playbook:** it would add an agent session to every full audit and overlap with K074. K071 with `focus_areas` set to A and J already runs this subject alone.
- **Python, SQL and non-Next.js React profiles:** each needs its own research and approval, best done when a project needs it.
- **Harness code for the new checks:** the tools already exist, and there is no result yet to show that a wrapper is needed.

## 8. Order once approved

1. Record the decision in `discovery/decision-log.md`, apply Appendix A on a branch from the current `main`, and run `kb_check.py` with 0 FAIL. If the approval date is not 2026-12-24, correct the date in the three rule Notes.
2. Independent read-only review by a separate session (CQ-REVIEW-007).
3. Merge only at the owner's go-ahead. The decision ID is assigned at merge.

Sessions read `kb/` from the main checkout, so the merge takes effect for new sessions at once. The installed global `AGENTS.md` needs no update for these edits.

## Decisions

**Decision G1 to G5 (K031, K030, K051, K071, K100, K111, README):** ☑ Approve all ☐ Approve except: ____ ☐ Reject — "Approve, end of today", 2026-12-24, in answer to "Do you approve KB edits G1 to G5, expiring at the end of today?" (D-112)

**Expiry of the approval (GOV-AUTH-014):** 2026-12-24 23:59 local

## Appendix A. Exact edits

Against `main` at de646a6.

````diff
diff --git a/README.md b/README.md
index 0a74f32..cefea6a 100644
--- a/README.md
+++ b/README.md
@@ -207,14 +207,14 @@ To load the rules in *every* project instead, see [the global install](#global-i
 
 ## 5. Knowledge base architecture
 
-The KB has 84 catalogued artifacts, each with a permanent `K###` ID in [`catalog.json`](kb/00-meta/catalog.json). Together they hold **475 approved rules: 416 MUST and 59 SHOULD**.
+The KB has 84 catalogued artifacts, each with a permanent `K###` ID in [`catalog.json`](kb/00-meta/catalog.json). Together they hold **478 approved rules: 418 MUST and 60 SHOULD**.
 
 | Layer | Folder | Artifacts | Rules | Holds |
 |---|---|---:|---:|---|
 | 0 Meta | `00-meta` | 2 | 0 | Index and authoring conventions |
 | 1 Governance | `01-governance` | 8 | 84 | Rules that apply to all work |
 | 2 Lifecycle | `02-lifecycle` | 8 | 62 | Rules for each stage of delivery |
-| 3 Standards | `03-standards` | 26 | 253 | Rules by engineering domain |
+| 3 Standards | `03-standards` | 26 | 256 | Rules by engineering domain |
 | 4 Profiles | `04-profiles` | 7 | 76 | Rules by technology |
 | 5 Playbooks | `05-playbooks` | 15 | 0 | Procedures that cite rules |
 | 6 Schemas | `06-schemas` | 13 | 0 | Record formats and templates |
@@ -278,8 +278,8 @@ Every rule has the same shape, defined in [K001](kb/00-meta/kb-conventions.md) a
 |---|---|---:|
 | `E-DET` | A machine can decide pass or fail | 88 |
 | `E-STRUCT` | A machine can confirm that an artifact exists and has the right shape, not that it is correct | 197 |
-| `E-TOOL` | A tool finds candidates and a person or agent judges them | 45 |
-| `E-JUDG` | Needs expert judgment | 145 |
+| `E-TOOL` | A tool finds candidates and a person or agent judges them | 46 |
+| `E-JUDG` | Needs expert judgment | 147 |
 
 The class describes what is *possible*. A rule classed `E-DET` may still have no script today; its `Checks` line shows whether one exists.
 
@@ -817,7 +817,7 @@ The `v1.0.0` tag marks a release, and documents have moved on individually since
 ## 19. Known limits
 
 - **Rules do not enforce themselves.** An agent can ignore an instruction. Checks catch only what they cover, after the fact.
-- **Most rules are not fully machine-decidable.** Of the 475, fewer than one in five is classed `E-DET`.
+- **Most rules are not fully machine-decidable.** Of the 478, fewer than one in five is classed `E-DET`.
 - **Independence is checked by label.** `CHK-VERIFIER-INDEPENDENT` compares recorded identities and cannot prove who did the work.
 - **Real-world evidence is limited:** four pilots on three repositories. Several checks lack enough results to judge their false-positive rate.
 - **Static Supabase analysis has blind spots**, including SQL inside `DO` blocks, functions and dynamic statements.
diff --git a/kb/03-standards/architecture-and-system-design.md b/kb/03-standards/architecture-and-system-design.md
index 643d9c5..27e90d3 100644
--- a/kb/03-standards/architecture-and-system-design.md
+++ b/kb/03-standards/architecture-and-system-design.md
@@ -6,12 +6,12 @@ domains: [ARC]
 scope: universal
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 3.0.0
+version: 3.1.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
+last_reviewed: 2026-12-24
 depends_on: [K010, K012, K023]
 related: [K039, K046, K049, K052, K078, K031, K114]
-sources: [C080, C081, C082, C083, C084, C085, C086, C087, C088, D10 §2, D10 §16, D10 §17, D11 §2, D11 §3, D11 §9, D11 §10, D03 §4, D05 §8, decision-log D-85]
+sources: [C080, C081, C082, C083, C084, C085, C086, C087, C088, D10 §2, D10 §16, D10 §17, D11 §2, D11 §3, D11 §9, D11 §10, D03 §4, D05 §8, decision-log D-85, decision-log D-112]
 supersedes: []
 ---
 
@@ -191,3 +191,18 @@ A write that must change more than one data store or service consistently states
 - **Enforceability:** E-JUDG
 - **Checks:** —
 - **Note:** K114 entry `consistency/distributed-transactions` lists the options. Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve as recommended").
+
+### ARC-DES-013 · SHOULD
+
+Record the project's intended modules. For each one, state its responsibility, where its code lives, the role that owns it, and which other modules it may depend on. The allowed dependencies contain no cycles.
+
+An existing project starts from the boundaries its code already follows. Each departure from the record is fixed, accepted in the record with its reason, or entered as technical debt (CQ-DEBT-001). Where the stack has a tool for it, check the code against the record automatically, starting report-only (CICD-PIPE-005). A project with a single module marks this NOT_APPLICABLE.
+
+- **Concepts:** C095
+- **Sources:** D10§2; D06§5; ARC-DES-001; ARC-DES-002; decision-log D-112
+- **Origin:** new
+- **Status:** approved
+- **Verification:** The record exists; the actual imports between modules are compared with it, and every departure has one of the three outcomes.
+- **Enforceability:** E-TOOL
+- **Checks:** CHK-DEP-BOUNDARIES
+- **Note:** Approved by the KB maintainer on 2026-12-24 (D-112).
diff --git a/kb/03-standards/code-quality-and-maintainability.md b/kb/03-standards/code-quality-and-maintainability.md
index bce4b8a..0023d92 100644
--- a/kb/03-standards/code-quality-and-maintainability.md
+++ b/kb/03-standards/code-quality-and-maintainability.md
@@ -6,12 +6,12 @@ domains: [CQ, CQ-DEAD]
 scope: universal
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.0.0
+version: 2.0.0
 owner: kb-maintainer
-last_reviewed: 2026-11-18
+last_reviewed: 2026-12-24
 depends_on: [K010, K012, K013, K111]
 related: [K024, K030, K048, K062, K071, K074]
-sources: [C090, C093, C094, C095, C101, C103, C104, D06 §5, D10 §3, D03 §4, D12 §3A, D01 §1, D01 §3, D01 §6, D01 §7, decision-log D-15 (revised)]
+sources: [C090, C093, C094, C095, C101, C103, C104, D06 §5, D10 §3, D03 §4, D12 §3A, D01 §1, D01 §3, D01 §6, D01 §7, decision-log D-15 (revised), decision-log D-112]
 supersedes: []
 ---
 
@@ -89,7 +89,7 @@ Identify dead code, unused dependencies, duplicated logic, overly complex functi
 - **Status:** approved
 - **Verification:** Audit report lists these findings, each with evidence.
 - **Enforceability:** E-TOOL
-- **Checks:** —
+- **Checks:** CHK-DUPLICATION, CHK-COMPLEXITY
 - **Note:** The free default toolchain has no duplication or complexity metrics (D-15 revised). Covering them is left to the stack profiles.
 
 ### CQ-QUAL-004 · MUST
@@ -128,6 +128,23 @@ Do not fix all static-analysis and lint findings automatically. Review them, the
 - **Enforceability:** E-JUDG
 - **Checks:** —
 
+### CQ-QUAL-007 · MUST
+
+Report a structural problem (size, complexity, nesting, naming, duplication, abstraction, or where files and folders sit) as a finding only when the finding names the maintenance cost it causes in this project, with evidence: for example a defect it led to, a change that had to be repeated in several places, or a responsibility whose home cannot be found.
+
+- A size or complexity value above a limit is a candidate (GOV-EVID-009), never a finding on its own. Weigh the language, the framework and the purpose of the code.
+- Recommend merging similar code only when the copies serve the same responsibility and are expected to change together. Otherwise record why they stay apart.
+- Recommend moving, splitting or renaming files or folders only when the finding shows what the current layout costs. The recommendation gives the before and after trees, the existing conventions it keeps, and steps that can each be made and verified alone.
+
+- **Concepts:** C090, C095
+- **Sources:** D10§3; D03§4; D12§3A; GOV-PRIN-016; GOV-PRIN-018; decision-log D-112
+- **Origin:** new
+- **Status:** approved
+- **Verification:** Each structural finding states its maintenance cost with evidence; each merge recommendation states the shared responsibility; each layout recommendation has both trees and its steps.
+- **Enforceability:** E-JUDG
+- **Checks:** —
+- **Note:** Approved by the KB maintainer on 2026-12-24 (D-112).
+
 ### CQ-DEAD-001 · MUST
 
 Never assume that code without an apparent caller is unnecessary. It may point to missing functionality, an unfinished workflow, a missing interface or integration, or an undocumented operational process. Establish why it is unused before deciding what to do with it.
diff --git a/kb/03-standards/documentation.md b/kb/03-standards/documentation.md
index 534e526..78abf4a 100644
--- a/kb/03-standards/documentation.md
+++ b/kb/03-standards/documentation.md
@@ -6,12 +6,12 @@ domains: [DOC]
 scope: universal
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.0.1
+version: 2.0.0
 owner: kb-maintainer
-last_reviewed: 2026-11-18
+last_reviewed: 2026-12-24
 depends_on: [K013, K015, K017]
 related: [K001, K014, K023, K024, K026, K045, K098, K099]
-sources: [C057, C059, C280, C290, C291, D05 §4, D05 §11, D05 §12, D06 §4, D10 §11, D10 §12, decision-log D-08 D-09 D-64]
+sources: [C057, C059, C280, C290, C291, D05 §4, D05 §11, D05 §12, D06 §4, D10 §11, D10 §12, decision-log D-08 D-09 D-64, decision-log D-112]
 supersedes: []
 ---
 
@@ -163,3 +163,24 @@ When the harness creates a register under the default layout (DOC-ENG-001), it s
 - **Enforceability:** E-DET
 - **Checks:** CHK-SCHEMA-VALID
 - **Note:** Codifies the format both pilot sessions chose independently. Approved by Karina Vargas Rios on 2026-11-17 (D-39, W6 follow-ups pack). Amended by Karina Vargas Rios on 2026-11-17 (D-47, pilot 2 follow-up A2): JSON sidecars with `owner_ref` when the project owns the register. Amended by Karina Vargas Rios on 2026-11-18 (D-51): dependency records (K087) added to the schema list.
+
+### DOC-ENG-008 · MUST
+
+Keep setup documentation, reachable from the repository's README, from which a developer new to the project can get it running. It covers, where they exist:
+
+- the required tools and their versions, and how to install the dependencies;
+- each configuration variable: its name, its purpose, and an example value that is not a real secret;
+- how to create the local database, apply its migrations and load test data;
+- the commands that run, test, check and debug the project;
+- where the architecture, the conventions and the way to contribute are described.
+
+A change that alters a setup step updates this documentation in the same change (GOV-SSOT-003).
+
+- **Concepts:** —
+- **Sources:** GOV-SSOT-003; CICD-PIPE-001; CICD-PIPE-009; decision-log D-112
+- **Origin:** new
+- **Status:** approved
+- **Verification:** Follow the steps in a clean environment and record the result. Where that is not possible, compare each command, version and variable with the repository and mark the setup NOT_VERIFIED.
+- **Enforceability:** E-JUDG
+- **Checks:** —
+- **Note:** Approved by the KB maintainer on 2026-12-24 (D-112).
diff --git a/kb/05-playbooks/engineering-audit.md b/kb/05-playbooks/engineering-audit.md
index c2dbd23..3ec52aa 100755
--- a/kb/05-playbooks/engineering-audit.md
+++ b/kb/05-playbooks/engineering-audit.md
@@ -6,12 +6,12 @@ domains: [GOV, SEC, CQ, QA, PERF]
 scope: universal
 modes: [brownfield-audit]
 status: approved
-version: 3.0.1
+version: 4.0.0
 owner: kb-maintainer
 last_reviewed: 2026-12-24
 depends_on: [K070, K012, K013, K030, K031, K032, K033, K034, K035, K036, K037, K038, K041, K045, K046, K048, K049, K062, K090, K091, K095, K099, K022, K110]
 related: [K072, K073, K074, K079, K075]
-sources: [D03, D12, duplicate-analysis DUP-02, decision-log D-104, decision-log D-107, decision-log D-108]
+sources: [D03, D12, duplicate-analysis DUP-02, decision-log D-104, decision-log D-107, decision-log D-108, decision-log D-112]
 supersedes: []
 ---
 
@@ -88,6 +88,9 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | GOV-PRIN-014 | respect exclusions |
 | GOV-EVID-011 | coverage with denominator |
 | GOV-EVID-018 | candidate outcomes |
+| CQ-QUAL-007 | structural findings need a cost |
+| ARC-DES-013 | module boundaries |
+| DOC-ENG-008 | setup documentation |
 | AI-ORCH-001 | assignment record |
 | AI-ORCH-002 | no concurrent shared writes |
 | AI-ORCH-007 | self-contained briefs |
@@ -139,7 +142,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 
 | Area | What to assess | Standards |
 |---|---|---|
-| A. Architecture and code quality | Consistency; separation of responsibilities; modularity; reusability; duplication; dead or unreachable code; functions with no identifiable callers (**candidates only**: K074); unused dependencies; missing error handling; tight coupling; excessive complexity; naming and conventions; type safety; dependency management and outdated packages; configuration management; technical debt. Do not recommend rewrites for stylistic reasons. | K030, K031 |
+| A. Architecture and code quality | Consistency; separation of responsibilities; modularity; reusability; duplication; dead or unreachable code; functions with no identifiable callers (**candidates only**: K074); unused dependencies; missing error handling; tight coupling; module boundaries and circular dependencies (ARC-DES-013); file and folder organization; excessive complexity; naming and conventions; type safety; dependency management and outdated packages; configuration management; technical debt. Judge structure by CQ-QUAL-007, and do not recommend rewrites for stylistic reasons. Fill the standards enforcement table below. | K030, K031 |
 | B. Security | Application, API, database, secrets and configuration, infrastructure and deployment; privacy; LLM and agent features | K032–K038, K040, K050, K054 Part B |
 | C. Database and data integrity | Schema, constraints, indexes, validation, consistency, access, migration safety and rollback, transactions and concurrency, backup and recovery, retention | K041, K034 |
 | D. Functionality and business logic (D12 only) | Actual workflows; incomplete or broken functionality; authorization at every operation; invalid state transitions; duplicate submissions and race conditions; calculations and critical rules; frontend/backend inconsistencies; disconnected features | K038 SEC-BIZ-001, K045 |
@@ -148,10 +151,23 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency; release and rollback; incident response procedure | K048, K049, K037, K026, K027, K047 |
 | H. Frontend | Component structure; state handling; data fetching; client-side error handling; type safety across the API boundary | K042 |
 | I. UX and accessibility | User journeys; navigation; consistency; forms; loading, empty, error and success states; responsive behaviour; accessibility. When no running interface was reached (UX-UI-011), `coverage_status` is at most PARTIAL | K043, K044 |
-| J. Documentation | Setup instructions; architecture and API documentation; operating procedures; agreement between documentation and code | K051 |
+| J. Documentation | Setup instructions (DOC-ENG-008); architecture and API documentation; operating procedures; agreement between documentation and code | K051 |
 
    A standard that the Conditional context table lists is loaded only when its condition holds.
 
+   **Standards enforcement table (area A).** It shows what keeps the code from getting worse, not only its state today. Put it with the detailed results (K099 T2 item 4), one row per standard that applies: formatting, linting, type checking, static analysis, tests, dependency scanning, duplication and complexity, module boundaries, and each naming or structure convention the project has.
+
+| Column | Content |
+|---|---|
+| Documented | Where the standard is written down, or "no" |
+| Configured | The tool and its configuration file, and which folders it covers and leaves out |
+| Runs locally | The command, or "no" |
+| CI mode | none, report-only or blocking |
+| Latest result | The result of a run, with its evidence, or NOT_RUN |
+| Exceptions | Suppressions and exclusions, and whether each has a reason |
+
+   A configuration file does not show that a check runs (GOV-EVID-005). Separate a missing standard from one that exists but is not enforced: they need different tasks. Do not recommend a second tool for a capability the project already covers.
+
 4. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
 5. **Consolidate.** Read every sub-assessment report. Merge findings that share a root cause into one record that keeps each location, and name the assessments that raised it in its `description`. List each draft ID with its final ID in the audit report, so references in the sub-assessment reports still resolve. Where two assessments disagree on severity or confidence, check the evidence and record in the audit report which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
 6. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.
@@ -168,7 +184,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 
    Order the tasks by dependency, following D-18. Keep immediate fixes separate from optional improvements.
 8. If a check cannot be performed, state the exact command, access or evidence needed.
-9. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019).
+9. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019). Compare the standards enforcement table with the previous audit's, and report each row that moved forward or back. Compare duplication, complexity and dependency-cycle figures only when the same tool, version and configuration produced both; otherwise record a new baseline.
 
 ## Outputs
 
@@ -189,6 +205,7 @@ Default locations apply only where the project has no owner artifact for that in
 - [ ] All in-scope areas A–J are assessed or justified as N/A
 - [ ] Every area A–J has a coverage row with its status, reason and number of findings
 - [ ] Every sub-assessment the depth calls for ran, or its row says why not
+- [ ] Area A has its standards enforcement table, or its coverage row says why not
 - [ ] Every finding has evidence, severity and confidence
 - [ ] No duplicate findings
 - [ ] Severity levels are reasonable
@@ -288,6 +305,9 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
     "GOV-PRIN-014",
     "GOV-EVID-011",
     "GOV-EVID-018",
+    "CQ-QUAL-007",
+    "ARC-DES-013",
+    "DOC-ENG-008",
     "AI-ORCH-001",
     "AI-ORCH-002",
     "AI-ORCH-007",
@@ -318,6 +338,7 @@ Closing principle (D12, verbatim): *Understand before changing. Evidence over as
     "All in-scope areas A–J are assessed or justified as N/A",
     "Every area A–J has a coverage row with its status, reason and number of findings",
     "Every sub-assessment the depth calls for ran, or its row says why not",
+    "Area A has its standards enforcement table, or its coverage row says why not",
     "Every finding has evidence, severity and confidence",
     "No duplicate findings",
     "Severity levels are reasonable",
diff --git a/kb/07-checks/check-catalog.md b/kb/07-checks/check-catalog.md
index d909636..4c08d93 100644
--- a/kb/07-checks/check-catalog.md
+++ b/kb/07-checks/check-catalog.md
@@ -6,12 +6,12 @@ domains: [GOV, CICD, QA]
 scope: universal
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 2.14.0
+version: 2.15.0
 owner: kb-maintainer
 last_reviewed: 2026-12-24
 depends_on: [K011, K012, K013, K015, K048]
 related: [K062, K111, K045, K025]
-sources: [discovery/consolidation-plan.md §6, discovery/w6-pilot-report.md, C233, decision-log D-75, decision-log D-80, decision-log D-84, decision-log D-85, decision-log D-87, decision-log D-104, decision-log D-108]
+sources: [discovery/consolidation-plan.md §6, discovery/w6-pilot-report.md, C233, decision-log D-75, decision-log D-80, decision-log D-84, decision-log D-85, decision-log D-87, decision-log D-104, decision-log D-108, decision-log D-112]
 supersedes: []
 ---
 
@@ -130,6 +130,9 @@ The modes below are the harness's assessment modes. A project's own merge gate f
 | CHK-DIFF-HYGIENE | GOV-PRIN-014, GOV-PRIN-003 | — (new, D-71) | Report-only, WARN only | `check_project.py --diff-base`: files whose mode changed, and text files that gained CRLF line endings, in the committed changes. CRLF that `core.autocrlf` converts on commit never reaches a blob and is not reported |
 | CHK-SRC-INVISIBLE | GOV-PRIN-011 | — (new, D-77) | Report-only, WARN only | `check_project.py`: tracked text files with raw bidirectional-control, zero-width or NUL characters; reports file, line and code point, never the line. Intended characters are written as escapes |
 | CHK-DEAD-CANDIDATES | CQ-DEAD-002 | Not run | Never blocking | Candidates only (§6.1) |
+| CHK-DUPLICATION | CQ-QUAL-003, CQ-QUAL-007 | — (new, D-112) | Report-only, permanently | Not implemented by the harness: runs the project's own duplication tool (K111) where it has one. Results are candidates; CQ-QUAL-007 decides whether copies should be merged |
+| CHK-COMPLEXITY | CQ-QUAL-003, CQ-QUAL-007 | — (new, D-112) | Report-only, permanently | Not implemented by the harness: runs the project's own complexity tool or lint rule (K111). A value over the limit is a candidate, never a finding on its own |
+| CHK-DEP-BOUNDARIES | ARC-DES-013 | — (new, D-112) | Report-only | Not implemented by the harness: runs the project's own boundary tool (K111) for dependency cycles and for imports the module record does not allow. Without a module record it reports cycles only. Blocking after two runs on real repositories with every result triaged |
 | CHK-RLS-ENABLED | SEC-SUPA-001 | Deferred | Report-only | `check_supabase.py`: replays the migrations (static). First run on a Supabase repository (pilot 3 worktree, 260 migrations): 0 tables in exposed schemas, correct by spot check (tables live in non-exposed schemas). Needs a repository with exposed tables before any move to blocking |
 | CHK-SECDEF-INVENTORY | SEC-SUPA-005 | Deferred | Report-only | `check_supabase.py`: inventory with search_path, schema and EXECUTE grants (default privileges modelled). First run: 596 functions, 0 problems, 203 RPCs to confirm; one function checked by hand. E-TOOL: an inventory to review, report-only permanently |
 | CHK-SERVICE-KEY-CLIENT | SEC-SUPA-007, SEC-NEXT-003 | Deferred | Report-only | `check_supabase.py`: tracked files, public env-var names, client files, optional `--build-dir`. First run: 0 on 1,927 tracked files (no built output scanned). Needs a run with a real exposure, or a less mature repository (Q2) |
diff --git a/kb/08-references/tooling-catalog.md b/kb/08-references/tooling-catalog.md
index 9ccdedb..fa9f935 100644
--- a/kb/08-references/tooling-catalog.md
+++ b/kb/08-references/tooling-catalog.md
@@ -6,12 +6,12 @@ domains: [CQ, SEC, CICD, OBS]
 scope: tech
 modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.9.0
+version: 1.10.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
+last_reviewed: 2026-12-24
 depends_on: []
 related: [K031, K032, K037, K047, K048, K060, K062, K063, K064, K110]
-sources: [C091, C092, C142, C220, D03 §7, D06 §5, D06 §6, D06 §10, D08 §8, D09 §5, D10 §3, discovery/duplicate-analysis.md CL-07, decision-log D-15 (revised), decision-log D-28, decision-log D-81, discovery/outdated-content.md §6.2, decision-log D-84]
+sources: [C091, C092, C142, C220, D03 §7, D06 §5, D06 §6, D06 §10, D08 §8, D09 §5, D10 §3, discovery/duplicate-analysis.md CL-07, decision-log D-15 (revised), decision-log D-28, decision-log D-81, discovery/outdated-content.md §6.2, decision-log D-84, decision-log D-112]
 supersedes: []
 ---
 
@@ -151,6 +151,9 @@ The rules require these capabilities to be evaluated; the sources name no tool f
 | Dead-code candidates (JavaScript, TypeScript) | CQ-DEAD-002 | Knip | JS/TS | Researched (D-65); report-only, never blocking (CHK-DEAD-CANDIDATES) | ISC, free (verified 2026-11-18, npm registry) | github.com/webpro-nl/knip |
 | SBOM generation | SEC-SUPPLY-007 | `npm sbom --sbom-format cyclonedx --omit dev` (npm built-in) | Node.js | Researched (D-65); run at release, kept with the release record | npm licence not verified | docs.npmjs.com |
 | Performance budgets in CI | QA-NFR-001 | Lighthouse CI (`@lhci/cli`) | Web | Researched (D-65); only when the requirements set targets | Apache-2.0, free (verified 2026-11-18, npm registry) | github.com/GoogleChrome/lighthouse-ci |
+| Module boundaries and dependency cycles | ARC-DES-013 | dependency-cruiser | JS/TS | Researched (D-112); report-only (CHK-DEP-BOUNDARIES) | MIT, free (verified 2026-12-24, npm registry, 18.9.1); activity not checked | github.com/sverweij/dependency-cruiser |
+| Module boundaries and dependency cycles | ARC-DES-013 | import-linter | Python | Researched (D-112); report-only (CHK-DEP-BOUNDARIES) | BSD-2-Clause, free (verified 2026-12-24, PyPI, 2.18); activity not checked | github.com/import-linter/import-linter |
+| Module boundaries and dependency cycles | ARC-DES-013 | Deptrac | PHP 8.2 or newer | Researched (D-112); report-only (CHK-DEP-BOUNDARIES) | MIT, free (verified 2026-12-24, Packagist, 4.7.3); activity not checked | github.com/deptrac/deptrac |
 | Complexity metrics | CQ-QUAL-003 | Lizard | Many languages; Python | Researched | MIT licence text, with exceptions for some parts documented in LICENSE.txt; free | github.com/terryyin/lizard (LICENSE.txt) |
 
 Automated accessibility tools cover only part of WCAG 2.2 (CHK-A11Y-AUTO stays report-only, K100). k6 is under AGPL-3.0, a strong copyleft licence; check it against the project's licence policy before adopting it (SEC-SUPPLY-004).
````

## Addendum (2026-12-24): corrections from the independent review

The review of d77accd asked for changes: 1 blocking, 6 non-blocking. It confirmed that the applied text equals Appendix A. The pack's own wording errors (N5, N6, sections 1, 3, 6 and 7) are corrected above. The rest changes KB text and needed a new approval, given below.

| Group | Change | Why |
|---|---|---|
| G6 | K031: a structural candidate with no shown cost is not a defect candidate under GOV-EVID-018; it is listed apart from the findings with its reason. The rule names its two checks | B1: the rule forbade a finding, and the candidate log has no other outcome that fits. N5 |
| G6 | K071: tool version and measured figure in the table; duplication and complexity in separate rows; who supplies the duplication result; first audit is the baseline | N1, N2 |
| G6 | K030: concept C080 instead of C095; D06 §5 dropped from the sources | N4 |
| G7 | K074 3.0.1 → 4.0.0: DUPLICATE only for copies that should be merged; the finding names the places that must change together | N3 |

**Effect to weigh in G6:** it narrows what the candidate log must hold. Structural values are still reported, in a separate list, so nothing is dropped silently.

G6 is needed before a merge. G7 is recommended with it: without it, K074 can still report copies as findings that CQ-QUAL-007 says to leave apart. K031 and K071 keep the versions of section 4, which are not merged yet.

**Checked** in a throwaway clone of the branch: 27 pass, 0 fail, 2 warn, as before. No trial ran (`reported`).

**Decision G6 and G7:** ☑ Approve both ☐ G6 only ☐ Reject — "Approve, end of today", 2026-12-24, in answer to "Do you approve corrections G6 and G7, expiring at the end of today?"; expires 23:59 local (D-112)

### Exact edits for G6 and G7

Against d77accd.

````diff
diff --git a/kb/03-standards/architecture-and-system-design.md b/kb/03-standards/architecture-and-system-design.md
index 27e90d3..96ba3f0 100644
--- a/kb/03-standards/architecture-and-system-design.md
+++ b/kb/03-standards/architecture-and-system-design.md
@@ -198,8 +198,8 @@ Record the project's intended modules. For each one, state its responsibility, w
 
 An existing project starts from the boundaries its code already follows. Each departure from the record is fixed, accepted in the record with its reason, or entered as technical debt (CQ-DEBT-001). Where the stack has a tool for it, check the code against the record automatically, starting report-only (CICD-PIPE-005). A project with a single module marks this NOT_APPLICABLE.
 
-- **Concepts:** C095
-- **Sources:** D10§2; D06§5; ARC-DES-001; ARC-DES-002; decision-log D-112
+- **Concepts:** C080
+- **Sources:** D10§2; ARC-DES-001; ARC-DES-002; decision-log D-112
 - **Origin:** new
 - **Status:** approved
 - **Verification:** The record exists; the actual imports between modules are compared with it, and every departure has one of the three outcomes.
diff --git a/kb/03-standards/code-quality-and-maintainability.md b/kb/03-standards/code-quality-and-maintainability.md
index 0023d92..f80c56a 100644
--- a/kb/03-standards/code-quality-and-maintainability.md
+++ b/kb/03-standards/code-quality-and-maintainability.md
@@ -130,9 +130,10 @@ Do not fix all static-analysis and lint findings automatically. Review them, the
 
 ### CQ-QUAL-007 · MUST
 
-Report a structural problem (size, complexity, nesting, naming, duplication, abstraction, or where files and folders sit) as a finding only when the finding names the maintenance cost it causes in this project, with evidence: for example a defect it led to, a change that had to be repeated in several places, or a responsibility whose home cannot be found.
+Report a structural problem (size, complexity, nesting, naming, duplication, abstraction, or where files and folders sit) as a finding only when the finding names the maintenance cost it causes in this project, with evidence: for example a defect it led to, a change that has to be repeated in several places, or a responsibility whose home cannot be found.
 
 - A size or complexity value above a limit is a candidate (GOV-EVID-009), never a finding on its own. Weigh the language, the framework and the purpose of the code.
+- A structural candidate with no such cost shown is not a defect candidate under GOV-EVID-018. The report still lists it, apart from the findings, with its location, its value and why no cost was shown. Values raised by one tool rule may share a row.
 - Recommend merging similar code only when the copies serve the same responsibility and are expected to change together. Otherwise record why they stay apart.
 - Recommend moving, splitting or renaming files or folders only when the finding shows what the current layout costs. The recommendation gives the before and after trees, the existing conventions it keeps, and steps that can each be made and verified alone.
 
@@ -140,9 +141,9 @@ Report a structural problem (size, complexity, nesting, naming, duplication, abs
 - **Sources:** D10§3; D03§4; D12§3A; GOV-PRIN-016; GOV-PRIN-018; decision-log D-112
 - **Origin:** new
 - **Status:** approved
-- **Verification:** Each structural finding states its maintenance cost with evidence; each merge recommendation states the shared responsibility; each layout recommendation has both trees and its steps.
+- **Verification:** Each structural finding states its maintenance cost with evidence; each merge recommendation states the shared responsibility; each layout recommendation has both trees and its steps; structural candidates without a cost are listed with their reason.
 - **Enforceability:** E-JUDG
-- **Checks:** —
+- **Checks:** CHK-DUPLICATION, CHK-COMPLEXITY
 - **Note:** Approved by the KB maintainer on 2026-12-24 (D-112).
 
 ### CQ-DEAD-001 · MUST
diff --git a/kb/05-playbooks/dead-code-and-wiring-audit.md b/kb/05-playbooks/dead-code-and-wiring-audit.md
index 7b3cb59..b2ed85f 100755
--- a/kb/05-playbooks/dead-code-and-wiring-audit.md
+++ b/kb/05-playbooks/dead-code-and-wiring-audit.md
@@ -6,12 +6,12 @@ domains: [CQ-DEAD]
 scope: universal
 modes: [brownfield-audit]
 status: approved
-version: 3.0.1
+version: 4.0.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
+last_reviewed: 2026-12-24
 depends_on: [K070, K031, K012, K013, K011, K090, K091, K099]
 related: [K071, K075]
-sources: [D01, D04 §3, decision-log D-11 D-13, decision-log D-91 D-98 D-99]
+sources: [D01, D04 §3, decision-log D-11 D-13, decision-log D-91 D-98 D-99, decision-log D-112]
 supersedes: []
 ---
 
@@ -58,6 +58,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | GOV-TRC-002 | finding disposition |
 | GOV-PRIN-003 | preserve functionality |
 | GOV-PRIN-008 | connect before rebuilding |
+| CQ-QUAL-007 | when copies count as duplicates |
 
 ## Allowed actions
 
@@ -144,6 +145,8 @@ Assign a `disposition` and a `disposition_confidence` (K013, D01 §4). **Do not
 
 For a dead-code candidate, the control that rules it out is the verified connection or the evidenced operational use. CONNECTED and MANUAL candidates are not raised as findings. The master table's `Confidence` column holds `disposition_confidence`; a finding's K090 confidence is recorded on the finding its row cites. A finding is CONFIRMED only when its `disposition_confidence` is HIGH. With MEDIUM or LOW, the finding's confidence is LIKELY, INCONCLUSIVE or UNVERIFIED, and the finding names what would raise the classification to HIGH (GOV-EVID-018, D-98). Every candidate in scope is investigated (completion criteria). A candidate that the user's `candidates` input or scope excludes gets a row whose `Classification` holds its `candidate_outcome` (OUT_OF_SCOPE or HANDED_OFF) instead of a `disposition`, and whose `Outcome reference` names the exclusion or the receiving playbook.
 
+**Duplicates (CQ-QUAL-007).** Use DUPLICATE only for copies that should be merged under that rule. The finding names the places that have to change together, which is the cost of keeping them. Copies that should stay apart are classified by their own callers and use, and the row says why they stay apart.
+
 ### E. Backlog and hand-off
 
 - Write tasks P0–P3 (K091). Every task created here fills `depends_on`, `acceptance_criteria`, `tests` and `risks` (D01 §5E). Removals use `type: REMOVAL` with a named `deletions` list; approval comes later, before implementation (GOV-AUTH-005).
@@ -227,7 +230,8 @@ Then list:
     "GOV-AUTH-005",
     "GOV-TRC-002",
     "GOV-PRIN-003",
-    "GOV-PRIN-008"
+    "GOV-PRIN-008",
+    "CQ-QUAL-007"
   ],
   "allowed_actions": [
     "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
diff --git a/kb/05-playbooks/engineering-audit.md b/kb/05-playbooks/engineering-audit.md
index 3ec52aa..02f4974 100755
--- a/kb/05-playbooks/engineering-audit.md
+++ b/kb/05-playbooks/engineering-audit.md
@@ -155,18 +155,18 @@ This playbook applies the rules below. Their text lives only in the referenced s
 
    A standard that the Conditional context table lists is loaded only when its condition holds.
 
-   **Standards enforcement table (area A).** It shows what keeps the code from getting worse, not only its state today. Put it with the detailed results (K099 T2 item 4), one row per standard that applies: formatting, linting, type checking, static analysis, tests, dependency scanning, duplication and complexity, module boundaries, and each naming or structure convention the project has.
+   **Standards enforcement table (area A).** It shows what keeps the code from getting worse, not only its state today. Put it with the detailed results (K099 T2 item 4), one row per standard that applies: formatting, linting, type checking, static analysis, tests, dependency scanning, duplication, complexity, module boundaries, and each naming or structure convention the project has.
 
 | Column | Content |
 |---|---|
 | Documented | Where the standard is written down, or "no" |
-| Configured | The tool and its configuration file, and which folders it covers and leaves out |
+| Configured | The tool, its version and its configuration file, and which folders it covers and leaves out |
 | Runs locally | The command, or "no" |
 | CI mode | none, report-only or blocking |
-| Latest result | The result of a run, with its evidence, or NOT_RUN |
+| Latest result | The result of a run, with any figure it measured and its evidence, or NOT_RUN |
 | Exceptions | Suppressions and exclusions, and whether each has a reason |
 
-   A configuration file does not show that a check runs (GOV-EVID-005). Separate a missing standard from one that exists but is not enforced: they need different tasks. Do not recommend a second tool for a capability the project already covers.
+   A configuration file does not show that a check runs (GOV-EVID-005). Separate a missing standard from one that exists but is not enforced: they need different tasks. This playbook fills the table; when K074 ran, the duplication result comes from its report. Do not recommend a second tool for a capability the project already covers.
 
 4. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
 5. **Consolidate.** Read every sub-assessment report. Merge findings that share a root cause into one record that keeps each location, and name the assessments that raised it in its `description`. List each draft ID with its final ID in the audit report, so references in the sub-assessment reports still resolve. Where two assessments disagree on severity or confidence, check the evidence and record in the audit report which one holds and why. Then write the findings (K090) to the register, and close the coverage table: each row gets its `coverage_status` (K013), what was and was not examined, the number of findings, and what would complete it.
@@ -184,7 +184,7 @@ This playbook applies the rules below. Their text lives only in the referenced s
 
    Order the tasks by dependency, following D-18. Keep immediate fixes separate from optional improvements.
 8. If a check cannot be performed, state the exact command, access or evidence needed.
-9. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019). Compare the standards enforcement table with the previous audit's, and report each row that moved forward or back. Compare duplication, complexity and dependency-cycle figures only when the same tool, version and configuration produced both; otherwise record a new baseline.
+9. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019). Compare the standards enforcement table with the previous audit's, and report each row that moved forward or back; when that audit has no table, this one is the baseline. Compare duplication, complexity and dependency-cycle figures only when the same tool, version and configuration produced both; otherwise record a new baseline.
 
 ## Outputs
 
````

## Addendum 2 (2026-12-24): re-review and merge

The same reviewer approved 606dfa4 with no blocking comments (CQ-REVIEW-008). Three comments suggest KB text. Separately, `main` moved to 0e308aa: D-111 took K071 to 4.0.0, so this branch must take the next version, as D-111 records.

**G8. Exact wording**

| Place | Now | Proposed |
|---|---|---|
| K031, CQ-QUAL-007 (R1) | "Values raised by one tool rule may share a row." | The same, then: "A candidate that also points to a security problem or wrong behaviour stays under GOV-EVID-018." |
| K071, below the enforcement table (R2, R3) | "when K074 ran, the duplication result comes from its report." | "when K074 ran, the duplicate findings come from its report, and the measured figure from the project's own tool, or NOT_RUN. List the structural candidates without a shown cost (CQ-QUAL-007) below the table." |
| K099 T11, first line (R3) | "One row per candidate an agent raised during the assessment, whether from a tool, a code read, a crawl or a request probe." | The same, then: "Structural candidates without a shown cost are listed elsewhere (CQ-QUAL-007)." K099 1.4.0 → 1.4.1 |
| K071 version | 4.0.0 on this branch and on `main` | 5.0.0, with both decisions in `sources` |

**Merge.** Merge `main` into this branch, keep both sides' text (conflicts: the K071 `sources` line and the end of the decision log), apply G8, have the same reviewer check the result, assign the decision ID, then merge to local `main`. No push.

**Checked** in a throwaway clone: `main` at 0e308aa merged, conflicts resolved as above, G8 applied: `kb_check.py` 27 pass, 0 fail, 2 warn.

**Later change (2026-12-24).** D-107 (G9, G11) took K071 to 5.0.0 on `main` before this branch merged. K071 therefore becomes 6.0.0 here, which needs the approver's agreement.

**Decision G8 and the merge to local `main`:** ☑ Approve both ☐ G8 only, do not merge ☐ Reject — "Approve both, no push", 2026-12-24, in answer to "Approve G8 and the merge to local main, without pushing, until the end of today?"; expires 23:59 local (D-112)
