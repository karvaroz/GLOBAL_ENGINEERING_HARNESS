# Document Catalog

**Phase:** 1, Discovery and Inventory
**Date:** 2026-11-12
**Source root:** `C:\Users\KarinaVargasRios\Projects\GLOBAL_ENGINEERING_HARNESS\`
**Mode:** Read-only. No source file was modified, renamed, moved or deleted.

## 1. Discovery result

| Metric | Value |
|---|---|
| Files found (all types, recursive) | 13 |
| `.md` files found | **0** |
| `.txt` files with Markdown syntax | 13 |
| Nested directories | 0 (before `discovery/` was created for these deliverables) |
| Files read in full | 13 / 13 |
| Unreadable, inaccessible or empty files | 0 |
| Total size | 155,770 bytes |
| Total lines | 5,160 |
| Total words (approx., `wc -w`) | 20,440 |
| Exact duplicates (SHA-256) | 0 |

### 1.1 Scope deviation that needs your attention

The brief describes "a large collection of Markdown (`.md`) files". The source root has **no `.md` files**. It holds 13 `.txt` files that use Markdown syntax. I treated these 13 files as the corpus.

**Resolved 2026-11-12:** the user confirmed that these 13 files are the complete corpus. There are no other source directories.

### 1.2 The most important finding about the corpus

None of the 13 documents is an engineering standard in the usual sense. All 13 are **agent role-prompts**: executable procedures that tell an AI agent to adopt a role, inspect a repository, and produce audit, plan or framework documents.

The engineering knowledge is embedded *inside* these procedures, in three forms:

1. **Checklists** of things to inspect, for example the OWASP A01–A10 lists.
2. **Behavioural rules** for the agent, for example "never claim tests passed without executing them".
3. **Output schemas** such as finding tables, task tables, verdict vocabularies and directory layouts.

This matters for consolidation. The corpus does not need to be merged into "standards". It needs to be **decomposed** into:

- governance rules,
- domain standards (mostly checklists today),
- shared vocabularies and schemas, and
- thin playbooks that reference all of the above.

`knowledge-architecture.md` is built on this decomposition.

## 2. Document IDs

The IDs below are used in every deliverable. Filenames are long, truncated and often begin with `# `, so each file also has a stable ID and a 3-letter code.

| ID | Code | File (verbatim) | H1 title (verbatim) |
|---|---|---|---|
| D01 | DCA | `DEAD CODE & UNWIRED FUNCTIONALITY AUDIT.txt` | GENERIC PROMPT — FULL REPOSITORY DEAD CODE & UNWIRED FUNCTIONALITY AUDIT |
| D02 | PLN | `PROJECT PLANNING.txt` | UNIVERSAL PROJECT PLANNING & EXECUTION STRATEGY |
| D03 | CQA | `UNIVERSAL CODE QUALITY, SECURITY & ENGINEERING AUDIT.txt` | MASTER PROMPT — UNIVERSAL CODE QUALITY, SECURITY & ENGINEERING AUDIT |
| D04 | ICR | `# Independent Code Review Validatio.txt` | Independent Code Review Validation & Implementation Planning |
| D05 | BFW | `# MASTER PROMPT — BUILD A PROJECT-S.txt` | MASTER PROMPT — BUILD A PROJECT-SPECIFIC GLOBAL ENGINEERING FRAMEWORK |
| D06 | GEF | `# MASTER PROMPT — GLOBAL ENGINEERIN.txt` | MASTER PROMPT — GLOBAL ENGINEERING FRAMEWORK |
| D07 | RQA | `# MASTER PROMPT — REQUIREMENTS TO C.txt` | MASTER PROMPT — REQUIREMENTS TO COMPREHENSIVE QA & TEST PLAN |
| D08 | SEC | `# ROLE Senior Application Security.txt` | ROLE: Senior Application Security Engineer & OWASP Security Auditor |
| D09 | WST | `# ROLE Senior Application Security 2.txt` | ROLE: Senior Application Security Auditor — OWASP WSTG |
| D10 | UEE | `# UNIVERSAL ENGINEERING EXCELLENCE.txt` | UNIVERSAL ENGINEERING EXCELLENCE FRAMEWORK |
| D11 | SYS | `# UNIVERSAL MASTER PROMPT — SYSTEM.txt` | UNIVERSAL MASTER PROMPT — SYSTEM ARCHITECTURE, TECHNOLOGY ECOSYSTEM, PROVIDERS, COSTS & DEVOPS |
| D12 | UPA | `# UNIVERSAL PROJECT AUDIT & ENGINEE.txt` | UNIVERSAL PROJECT AUDIT & ENGINEERING IMPROVEMENT PROMPT |
| D13 | UXA | `# UNIVERSAL UXUI & USER EXPERIENCE.txt` | UNIVERSAL UX/UI & USER EXPERIENCE AUDIT AND IMPROVEMENT PROMPT |

The full heading outline of each file, verbatim with line numbers, is in `source-map.yaml`.

## 3. Per-document catalog

Section references use the source's own numbering, for example `§3` means the heading "3. …" in that file.

---

### D01 — Dead Code & Unwired Functionality Audit (DCA)

- **Size / lines:** 9,447 B / 266 lines / 17 headings
- **Main subject:** Investigating dead code and finding out *why* something is unused.
- **Secondary subjects:** Bidirectional dependency tracing, missing UI/caller/worker detection, disposition classes, cleanup backlog, batch implementation.
- **Technology dependencies:** None. Mentions RPCs, cron and feature flags in generic terms.
- **Audience:** AI coding agent or senior engineer.
- **Purpose:** An audit procedure, followed by an implementation loop that runs after the findings are reviewed.
- **Structure:** §1 Objective → §2 Scope → §3 Methodology (A identify, B trace, C purpose) → §4 Classification → §5 Report (A–E) → §6 Implementation rules → §7 Completion criteria → §8 Execution.
- **Unique contributions:**
  - The principle "unused ≠ unnecessary" (C100).
  - Forward and reverse tracing (C101).
  - A 10-value disposition vocabulary with confidence levels (C047).
  - "100% disposition coverage, not 100% utilization" (C104).
- **Quality:** 5/5. Complete, specific and internally consistent.
- **Issues:**
  - The filename and the H1 differ.
  - The approval gate is weaker than in the other documents. It says "After reviewing the findings, proceed with implementation" and does not require explicit approval. See CF-11.

### D02 — Project Planning (PLN)

- **Size / lines:** 11,256 B / 359 lines / 26 headings
- **Main subject:** Planning and execution strategy for a project.
- **Secondary subjects:** Requirements inventory, workstreams, P0–P3 prioritization, critical path, task schema, delegation to agents, dependency and risk registers, milestones, task statuses.
- **Technology dependencies:** None.
- **Audience:** Technical PM, engineering lead, or AI agent coordinator.
- **Purpose:** A planning procedure. It only produces a plan and does not implement anything.
- **Unique contributions:**
  - The delegation model: parallel, sequential, shared and blocked work, plus "prevent conflicting modifications" (C264). This is the most orchestration-relevant content in the corpus.
  - Dependency and readiness register (C275), risk register (C276), and "do not invent deadlines" (C277).
  - An 8-value task status lifecycle.
- **Quality:** 5/5.
- **Issues:** The filename and the H1 differ.

### D03 — Universal Code Quality, Security & Engineering Audit (CQA)

- **Size / lines:** 11,266 B / 373 lines / 27 headings
- **Main subject:** A read-only engineering audit covering security, code quality, performance, testing and developer experience.
- **Secondary subjects:**
  - OWASP Top 10, API Top 10 and ASVS. The Top 10 version is not stated.
  - Database security, including RLS.
  - Recommended tooling table.
  - Remediation plan in 7 groups.
- **Technology dependencies:** Semgrep, Gitleaks, SonarQube for IDE, npm audit, OWASP ZAP, GitHub Actions.
- **Audience:** AI agent acting as an independent auditor. It explicitly covers "AI-assisted / vibe coding" projects.
- **Unique contributions:**
  - Confidence scale Confirmed / Likely / Unverified (C043).
  - "Do not mark an inapplicable control as a failure" (C019).
  - API security list including webhook signatures and enumeration (C161).
- **Quality:** 5/5.
- **Issues:** Its scope is a near-duplicate of D12. See DUP-02.

### D04 — Independent Code Review Validation (ICR)

- **Size / lines:** 8,570 B / 256 lines / 15 headings
- **Main subject:** Independently validating an external code review or audit against the real code.
- **Secondary subjects:** Validation statuses, discovery of new findings, root-cause analysis, P0–P3, task table, traceability matrix.
- **Technology dependencies:** None.
- **Audience:** AI agent in a checker role.
- **Unique contributions:**
  - Validation vocabulary including FALSE POSITIVE, ALREADY FIXED and OUT OF SCOPE (C044).
  - Scope and exclusion handling (C032).
  - The "maker/checker" stance (C266). This is the main source for the harness's *independent verification* stage.
- **Quality:** 5/5 as a template.
- **Issues:**
  - §9 contains 4 unfilled placeholders: `[PROVIDE FILE PATH]`, `[SPECIFY AREAS…]`, `[SPECIFY WHAT MUST NOT…]`, `[OPTIONAL…]`. This is intentional template design, not an error. The harness must supply these parameters.
  - The filename is truncated.

### D05 — Build a Project-Specific Global Engineering Framework (BFW)

- **Size / lines:** 16,049 B / 606 lines / 19 headings
- **Main subject:** Bootstrapping a project-specific engineering framework. This is a meta-procedure: it produces standards.
- **Secondary subjects:**
  - 12 non-negotiable principles.
  - A list of 22 standards, with an 8-field schema per standard (C059).
  - Technology profiles (C089).
  - Automation requirements (C232).
  - Security, DB and performance audits (an 8-step optimization justification).
  - Testing with an RTM.
  - AI agent files and 13 skills (C060).
  - Governance tracking (C057) and templates (C291).
  - Enforcement levels (C061, C062, C233).
  - P0–P3.
  - Stages A–H.
- **Technology dependencies:** Names Claude Code, GitHub Copilot and VS Code. Uses Redis only as an example of something not to introduce without need.
- **Audience:** Principal architect or AI agent.
- **Unique contributions:**
  - Standard schema.
  - Mandatory / Recommended / Optional / N/A classification.
  - Exception expiration.
  - Report-only → blocking enforcement.
  - Stages A–H lifecycle.
  - Explicit "Definition of Done". It is named but never defined. See GAP-DOD.
- **Quality:** 5/5.
- **Issues:**
  - Overlaps D06 and D10. Of the 129 concepts across the three documents, 64 appear in at least two of them. See DUP-01.
  - Truncated filename.

### D06 — Global Engineering Framework (GEF)

- **Size / lines:** 14,639 B / 530 lines / 18 headings
- **Main subject:** An engineering framework for an existing (non-greenfield) project.
- **Secondary subjects:**
  - Principles plus named external standards (OWASP Top 10, ASVS, SOLID and others).
  - A 15-section discovery report.
  - 9 named standards files under `docs/engineering/`.
  - Code-quality tooling per language.
  - Security, including a **Supabase-specific block**.
  - Testing rules, CI quality gates, performance record, Grafana-stack monitoring.
  - A 6-value status set, AI agent MUST / MUST NOT lists, and a 5-column verdict table.
- **Technology dependencies:** SonarQube, PHPStan, TypeScript, ESLint, Ruff, mypy, Prettier, PHP_CodeSniffer, EditorConfig, Semgrep, GitHub Actions, Grafana, Prometheus, Grafana Alloy, OpenTelemetry, Supabase.
- **Audience:** Principal engineer, DevSecOps, or AI agent.
- **Unique contributions:**
  - The most explicit AI agent behaviour rules (C261, C262).
  - Supabase profile (C135).
  - Concrete CI quality gates (C230).
  - "Do not replace working functionality with mocks" (C193).
  - "Keep implementation progress and verification status separate" (C292).
  - Monitoring dashboards (C221).
- **Quality:** 5/5.
- **Issues:**
  - Technology-specific content (Supabase) sits inside a universal document.
  - "Existing project, not greenfield" is stated as a hard constraint, which conflicts with D10. See CF-12.
  - Truncated filename.

### D07 — Requirements to Comprehensive QA & Test Plan (RQA)

- **Size / lines:** 11,686 B / 377 lines / 18 headings
- **Main subject:** Turning requirements into a traceable QA and test plan.
- **Secondary subjects:** RTM fields, functional test case schema, user journeys, role-permission matrix, security tests, DB integrity, API and integration tests, non-functional tests, automation strategy, defect and gap register, release readiness, 12 `docs/qa/` deliverables.
- **Technology dependencies:** None. Mentions RLS generically.
- **Audience:** QA architect or AI agent.
- **Unique contributions:** The richest testing content in the corpus:
  - Test case schema (C197) and positive / negative / edge types (C198).
  - Permission matrix (C199) and journeys (C200).
  - "Every requirement maps to a test or a blocker" (C202).
  - API test fields including idempotency (C160).
  - "Failed operations must not leave partial data" (C173).
  - "Do not invent performance targets" (C201).
- **Quality:** 5/5.
- **Issues:** Truncated filename.

### D08 — Senior Application Security Engineer & OWASP Auditor (SEC)

- **Size / lines:** 10,137 B / 315 lines / 21 headings
- **Main subject:** A security audit mapped to the OWASP Top 10:2025, API Top 10, ASVS, CWE Top 25 and Secure Coding Practices.
- **Secondary subjects:** A01–A10 checklists, additional technical checks, a 7-phase methodology including implementation and verification, a verdict table with definitions, a tooling list, and `docs/security/` deliverables.
- **Technology dependencies:** Semgrep, CodeQL, Gitleaks, Trivy, Dependabot, OWASP ZAP, npm audit, Composer Audit.
- **Audience:** AppSec engineer or AI agent.
- **Unique contributions:**
  - The only document that states a Top 10 version (2025) and lists its categories.
  - Verdict definitions (C040).
  - "Never report a vulnerability based only on a keyword or scanner" (C137).
  - "Do not automatically mark the application as OWASP compliant" (C139).
  - Cache isolation (C133).
- **Quality:** 5/5.
- **Issues:**
  - The filename suggests that D09 ("…Security 2") is its revision. **It is not.** D09 uses a different methodology.
  - Category names should be re-validated against the published OWASP Top 10:2025. See OUT-01.

### D09 — Senior Application Security Auditor — OWASP WSTG (WST)

- **Size / lines:** 13,489 B / 430 lines / 23 headings
- **Main subject:** Security *testing* that follows the OWASP WSTG v4.2 methodology.
- **Secondary subjects:**
  - 15 non-negotiable rules.
  - Repository discovery with trust boundaries.
  - A WSTG test matrix covering 11 categories.
  - Static audit priorities (20 items).
  - Dynamic validation rules.
  - Existing-control validation with its own verdicts.
  - Finding schema with WSTG ID and CVSS 4.0.
  - 10 numbered reports.
  - Coverage denominators.
- **Technology dependencies:** OWASP ZAP, Semgrep, CodeQL, curl. Mentions package.json, Composer, Docker and RLS.
- **External references:**
  - `https://github.com/OWASP/wstg/`
  - `https://owasp.org/www-project-web-security-testing-guide/`
  - These were **not fetched**, because this audit is read-only and offline. Link validity is unverified.
- **Audience:** AppSec, pentest, or AI agent.
- **Unique contributions:**
  - Request-lifecycle authorization reasoning: "authentication ≠ authorization to *this* resource" (C117).
  - "Presence of config ≠ active config" (C071).
  - Existing-control verdicts (C045).
  - Coverage denominators (C064).
  - CVSS without invention (C065).
  - Client-side tests (C132).
  - "Tools don't cover methodology" (C138).
- **Quality:** 5/5.
- **Issues:**
  - Section numbering mixes the document's own numbering (§3 PHASE 2) with WSTG chapter numbers (4.1–4.11). This is intentional, but a reader can confuse the two.
  - The WSTG version baseline needs validation. See OUT-02.

### D10 — Universal Engineering Excellence Framework (UEE)

- **Size / lines:** 16,896 B / 666 lines / 20 headings
- **Main subject:** A comprehensive engineering excellence framework with a 12-phase roadmap.
- **Secondary subjects:**
  - Architecture with ADRs.
  - Code quality with gradual adoption.
  - CI split into 4 stages (local, PR, release, production).
  - DevSecOps, database and performance.
  - **The only frontend / design-system section** outside D13.
  - Testing.
  - An AI skills catalog of 25 skills in 6 categories.
  - Traceability with a 7-value status set.
  - Docs directory tree, observability, and **release engineering** (release record and rollback).
  - 15 non-negotiable rules.
  - Cost analysis.
- **Technology dependencies:** Claude Code, GitHub Copilot, Cursor, VS Code.
- **Audience:** Principal architect or AI engineering lead.
- **Unique contributions:**
  - Release record (C240).
  - CI stage placement (C231).
  - Verification levels "Tested locally / staging / Production verified".
  - "Every bug fix should have a regression test" (C195).
  - "Every new feature should have documented acceptance criteria" (C196).
  - **The only explicit greenfield rule:** "For new applications, establish standards before implementation."
- **Quality:** 4/5.
- **Issues:**
  - Every numbered section uses H1 (`# 1.`), which flattens the heading hierarchy. All other documents use H2 or H3.
  - Overlaps D05 and D06.

### D11 — System Architecture, Technology Ecosystem, Providers, Costs & DevOps (SYS)

- **Size / lines:** 12,366 B / 450 lines / 16 headings
- **Main subject:** An architecture blueprint covering diagrams, providers, costs, environments and secrets.
- **Secondary subjects:**
  - Provenance classes CONFIRMED / INFERRED / PROPOSED / UNKNOWN (C046).
  - System, data-flow and SDLC diagrams.
  - Environment isolation (C146).
  - Doppler-based secrets management (C147).
  - Provider inventory and pricing research with dates (C250–C253).
  - Security architecture.
  - An 8-diagram deliverable set and the `docs/architecture/` tree.
- **Technology dependencies:** Doppler (named), Mermaid, draw.io, SVG, PNG.
- **Audience:** Solutions architect or AI agent.
- **Unique contributions:**
  - The only cost and pricing content.
  - The only environment-isolation rules.
  - The only SDLC flow (C235).
  - The diagram conventions.
- **Quality:** 5/5.
- **Issues:**
  - Names a specific vendor (Doppler) in a document that says it works for "ANY project".
  - Claims to be the "SINGLE SOURCE OF TRUTH", which competes with D05, D06 and D10. See CF-09.
  - Truncated filename.

### D12 — Universal Project Audit & Engineering Improvement (UPA)

- **Size / lines:** 9,748 B / 265 lines / 19 headings
- **Main subject:** A read-only audit of an existing project.
- **Secondary subjects:**
  - Review areas A–G.
  - **An 8-level evidence-state vocabulary** (C041).
  - Verification-environment distinctions (C042).
  - A 10-field finding schema.
  - A 4-column report table.
  - Final quality check.
- **Technology dependencies:** None.
- **Audience:** Senior architect or AI agent.
- **Unique contributions:**
  - The richest evidence model: IMPLEMENTED IN CODE ≠ CONFIGURED ≠ DOCUMENTED ≠ CONFIRMED.
  - "Do not overwrite existing user changes" (C031).
  - "Recommend location before creating folders" (C283).
  - "Preserve historical findings" (C282).
- **Quality:** 5/5.
- **Issues:** Near-duplicate of D03 (see DUP-02). Truncated filename.

### D13 — Universal UX/UI & User Experience Audit (UXA)

- **Size / lines:** 10,221 B / 267 lines / 21 headings
- **Main subject:** A UX/UI audit and improvement process.
- **Secondary subjects:**
  - User-perspective heuristics covering usability, forms, navigation, visual design, interactions, accessibility (WCAG 2.2 AA), responsive design and efficiency.
  - Examples of replacement patterns.
  - Component and design-system review.
  - UX finding schema and UX-specific P0–P3.
  - 8 phases.
- **Technology dependencies:** WCAG 2.2 AA.
- **Audience:** Product designer, UX specialist, frontend developer, or AI agent.
- **Unique contributions:**
  - The only accessibility standard reference.
  - The only UX finding schema.
  - "Preference ≠ usability problem" (C186).
  - "UX work must not change backend contracts or permissions" (C188).
- **Quality:** 4/5.
- **Issues:**
  - A bold span opens at line 265 (`**ULTIMATE GOAL: …`) and closes at line 267 across a blank line. Markdown does not render it correctly.
  - The filename drops the `/` in "UX/UI", which is a Windows filename constraint.

## 4. Corpus-level quality observations

| # | Observation | Evidence | Impact |
|---|---|---|---|
| Q1 | No `.md` extension. All files are `.txt`. | file-inventory.csv | Markdown tooling (linters, renderers, harness loaders) will not pick these files up by extension. |
| Q2 | 10 of 13 filenames begin with `# ` and are truncated at about 34 characters. | file-inventory.csv | The names look like copies of the first line. They are unsafe for shells and URLs, and ambiguous. |
| Q3 | Filenames do not reliably describe contents. In 4 files the filename differs materially from the H1, beyond truncation: D01, D02, D03 and D09. D09's "2" suffix falsely implies it is a revision of D08. | §3 above | Confirms the brief's instruction not to trust filenames. |
| Q4 | Heading hierarchy is inconsistent. D10 uses H1 for every section. The others use H1 title + H2/H3. | source-map.yaml | Automated section extraction must normalize headings. |
| Q5 | All 13 files share the same rhetorical template: ROLE → discovery-first → checklists → finding schema → deliverables → execution rules → "do not implement yet". | All | High structural redundancy. A shared playbook skeleton can absorb it. |
| Q6 | No metadata: no version, author, date, status or applicability in any file. | All | Provenance and outdatedness cannot be judged from the documents themselves. All 13 were last modified on 2026-11-12, between 10:45 and 11:10, which suggests a copy or save batch rather than authoring dates. |
| Q7 | No cross-references between documents. | All | Each prompt is self-contained, which causes the duplication. |
| Q8 | No broken internal links, because there are no internal links. There are 2 external URLs, in D09, which were not validated. | grep | — |
| Q9 | One file contains template placeholders (D04 §9). | grep | The harness must parameterize it. |
| Q10 | No secrets, credentials or personal data were observed in the corpus. | Full read | — |

## 5. Suspiciously similar documents

The detailed analysis is in `duplicate-analysis.md`.

| Pair / group | Similarity | Verdict |
|---|---|---|
| D05 / D06 / D10 | Same mission (build an engineering framework). 64 of 129 concepts are shared by at least 2 of the 3; 31 are shared by all 3. | Near-duplicate family. Merge into one playbook plus shared standards. |
| D03 / D12 | Same mission (read-only project audit). 6 of 7 review areas match; 28 of 73 concepts are shared. | Near-duplicate. Merge, keeping D12's evidence model and D03's API and DB security detail. |
| D08 / D09 | Similar filenames, same domain | **Not duplicates.** They use complementary methodologies: standards-mapping (Top 10/ASVS) and test-methodology (WSTG). Keep both as separate playbooks over one shared security standard. |
