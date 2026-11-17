# Conflict Analysis

**Phase:** 3, Duplicate and Overlap Analysis (contradictions and conflicting assumptions)
**Rule applied:** no conflict is resolved silently. Every item below shows:
- the exact source text,
- the type of conflict,
- my recommendation, labelled as a **recommendation, not a decision**, and
- whether a human decision is required.

The recommendations are mine. They are not present in the source material.

**Conflict types:**
- **VOCAB**: different closed vocabularies for the same field
- **SEMANTIC**: the same term with different meanings
- **RULE**: opposing or differently-strict instructions
- **SCOPE**: different applicability assumptions
- **TECH**: a technology assumption inside a supposedly universal text
- **STRUCT**: different locations, names or formats for the same artifact
- **SEQ**: different ordering

---

## Summary

| ID | Conflict | Type | Sources | Human decision |
|---|---|---|---|---|
| CF-01 | Priority and severity scales; 6 different P0–P3 definitions | VOCAB / SEMANTIC | D01 D02 D03 D04 D05 D06 D07 D08 D09 D12 D13 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-02 | 10 verdict / evidence / confidence vocabularies; "CONFIRMED" has 5 meanings | VOCAB / SEMANTIC | D01 D03 D04 D06 D08 D09 D11 D12 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-03 | 7 status lifecycles (work, requirement, test, roadmap) | VOCAB | D02 D05 D06 D07 D10 D11 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-04 | Control-assessment table: 4 vs 5 columns | STRUCT | D06 D08 D12 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-05 | Complexity / effort scales: L/M/H vs S/M/L vs Small/Medium/Large | VOCAB | D02 D03 D04 D05 D09 D13 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-06 | Which agent instruction files to generate | TECH / STRUCT | D05 D06 D10 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-07 | Two different 9-field skill schemas | STRUCT | D05 D10 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-08 | Documentation root, folder names, file-name casing, duplicated deliverables | STRUCT | D01 D02 D04 D05 D06 D07 D08 D09 D10 D11 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-09 | Four documents each claim "single source of truth" | SCOPE | D05 D06 D10 D11 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-10 | What "read-only discovery" permits (installing or running tools, dynamic tests) | RULE | D03 D06 D09 D10 D12 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-11 | Approval-gate strength; audit playbooks that also implement and delete | RULE | D01 D04 D06 D08 D09 D13 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-12 | Existing-only vs greenfield applicability | SCOPE | D06 D10 D05 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-13 | When code may be called "dead" (tool output vs traced disposition) | RULE | D01 D03 D04 D06 D10 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-14 | Vendor and stack assumptions inside universal documents | TECH | D06 D09 D11 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-15 | SonarQube server vs IDE-only vs minimal-infrastructure principle | TECH / RULE | D03 D05 D06 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-16 | Strength of the regression-test obligation | RULE | D01 D04 D08 D09 D10 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-17 | External standard versions: OWASP Top 10 unversioned vs 2025; WSTG v4.2 | TECH | D03 D06 D07 D08 D09 D10 D12 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-18 | Default sequencing of improvement work | SEQ | D03 D05 D10 D11 | **DECIDED 2026-11-12** (`decision-log.md`) |
| CF-19 | "Production verified" status vs the ban on agents touching production | SEMANTIC / RULE | D06 D10 D11 D12 | **DECIDED 2026-11-12** (`decision-log.md`) |

**Total: 19 contradictions. All 19 were decided on 2026-11-12. See `decision-log.md`.**

---

## CF-01 — Priority and severity scales

**Type:** VOCAB + SEMANTIC (priority and severity are conflated)

### Priority definitions, verbatim

| Source | P0 | P1 | P2 | P3 |
|---|---|---|---|---|
| D04 §6 PRIORITIZATION | "Critical: Critical security, data exposure, or system failure." | "High: Significant functional, security, or reliability problems." | "Medium: Important defects, performance, or maintainability improvements." | "Low: Minor improvements and technical debt." |
| D05 §14 PHASE 12 | "Critical security, data loss, exposed secrets, or severe reliability risks." | "Essential quality, security, and testing foundations." | "Architecture, automation, performance, and maintainability." | "Optimization and continuous improvement." |
| D09 §10 REMEDIATION PLANNING | "Critical security exposure." | "High-risk vulnerabilities." | "Medium-risk vulnerabilities." | "Low-risk weaknesses and hardening." |
| D01 §5E | "Critical security, data integrity, or business functionality." | "Broken or incomplete core workflows." | "Missing interfaces and integrations." | "Optimization, redundancy, and cleanup." |
| D02 §4 DEFINE PRIORITIES | "Critical: Security vulnerabilities, critical failures, and essential blockers." | "High: Core functionality and foundational dependencies." | "Medium: Important functionality and improvements." | "Low: Enhancements and optimizations." |
| D13 §8 PRIORITIZATION | "Critical: Prevents task completion or creates severe usability/accessibility problems." | "High: Significant friction, confusion, or inefficient workflows." | "Medium: Inconsistent behavior, unnecessary steps, or discoverability issues." | "Low: Visual polish and minor convenience improvements." |

### Severity scales

| Source | Scale |
|---|---|
| D03 §8, D08 §5 PHASE 4, D09 §7, D12 §5 | Critical / High / Medium / Low / **Informational** (5 levels) |
| D06 §11 | "Prioritize findings using: Critical. High. Medium. Low." This labels a **severity** scale as *priority*, and has 4 levels. |
| D07 §2–3 | Requirement and test-case **priority** = Critical / High / Medium / Low |
| D13 §7 vs §8 | Internal inconsistency: the finding table uses "Priority \| Critical / High / Medium / Low", but §8 uses P0–P3 |

### What actually differs

1. **P1 and P2 meanings diverge by domain.** In D05, P1 is about *foundations*: building the framework. In D04 and D09, P1 is about *defects or vulnerabilities*. A security P2 (medium vulnerability) and a dead-code P2 (missing interface) are not comparable.
2. **Requirement priority.** D02 uses P0–P3 and D07 uses Critical–Low, for the same object.
3. **Informational** exists in 4 documents and is missing in 3.

**Context:** each playbook defined the scale for its own domain. None of them considered cross-playbook aggregation, which the harness needs.

**Recommendation (not a decision):**
- **Severity** is attached to *findings*. Use 5 levels: Critical / High / Medium / Low / Informational. Give a domain-neutral definition based on impact × likelihood, and attach domain *example* annexes so that the D13, D01 and D09 examples are preserved.
- **Priority** is attached to *tasks and requirements*. Use P0–P3. Define it by *urgency and blocking effect*, derived from severity plus dependency plus business value. Keep D05's "foundation" framing as an example of P1 *roadmap* work, not as the definition.
- D07's Critical–Low requirement priority maps to P0–P3.

**Safe to merge:** no, until decided. **Human decision:** **yes.**

---

## CF-02 — Verdict, evidence and confidence vocabularies

**Type:** VOCAB + SEMANTIC

| # | Source | Field purpose | Values (verbatim) |
|---|---|---|---|
| V1 | D06 §14 REQUIRED REPORTING FORMAT | Control verdict | PASS, FAIL, PARTIAL, NOT VERIFIED, NOT APPLICABLE |
| V2 | D08 §7 REPORT FORMAT | Control verdict | PASS, FAIL, PARTIAL, UNVERIFIED, N/A (with definitions) |
| V3 | D09 §6 PHASE 5 | Documented-control validation | CONFIRMED, PARTIALLY CONFIRMED, NOT CONFIRMED, NOT TESTED, NOT APPLICABLE |
| V4 | D09 §1 rule 14, §7 | Test result / finding status | NOT TESTED, INCONCLUSIVE; finding Status = Confirmed / Potential / Inconclusive |
| V5 | D12 §4 EVIDENCE AND VERIFICATION RULES | Evidence state | CONFIRMED, PARTIALLY CONFIRMED, IMPLEMENTED IN CODE, CONFIGURED, DOCUMENTED, NOT VERIFIED, FAILED, NOT APPLICABLE |
| V6 | D03 §8 PHASE 7 | Finding confidence | Confirmed, Likely, Unverified |
| V7 | D04 §3 Validation status | External-finding validation | CONFIRMED, PARTIALLY CONFIRMED, FALSE POSITIVE, ALREADY FIXED, UNVERIFIABLE, OUT OF SCOPE |
| V8 | D11 §1 | Fact provenance | CONFIRMED, INFERRED, PROPOSED, UNKNOWN |
| V9 | D01 §4 | Disposition + confidence | 10 classes; HIGH / MEDIUM / LOW |
| V10 | D06 §3 | Discovery finding | "severity, and confidence"; "confirmed issues … potential risks … items requiring verification" |

### "CONFIRMED" has 5 different meanings

| Source | Meaning of CONFIRMED |
|---|---|
| D04 | The *reported issue* exists |
| D09 §6 | The *documented control* is implemented |
| D12 | *Verified* through evidence or executed tests (strongest) |
| D11 | A *fact* is verified in code, config or official documentation |
| D03 / D09 §7 | The *vulnerability* is demonstrated |

### Near-synonyms with different strength

- **UNVERIFIED** (D08), **NOT VERIFIED** (D06, D12), **NOT TESTED** (D09), **UNVERIFIABLE** (D04), **UNKNOWN** (D11).
- *Not yet verified* is different from *cannot be verified*.
- **INCONCLUSIVE** (D09) means "tested, but the result is ambiguous". It is not the same as "not tested".

**Context:** each vocabulary answers a different question:
- Does the control pass?
- How far has it been verified?
- How sure is the assessor?
- What happened to an external claim?

The corpus merges these questions differently in each document.

**Recommendation (not a decision):** use four orthogonal fields and keep specialised enumerations as typed extensions.

1. `verdict` (controls): PASS | FAIL | PARTIAL | NOT_VERIFIED | NOT_APPLICABLE, with D08's definitions.
2. `evidence_level` (D12 ladder plus the D10 environment levels): DOCUMENTED → CONFIGURED → IMPLEMENTED_IN_CODE → VERIFIED_LOCAL → VERIFIED_TEST → VERIFIED_STAGING → VERIFIED_PRODUCTION.
3. `confidence` (findings): CONFIRMED | LIKELY | UNVERIFIED, plus INCONCLUSIVE for executed-but-ambiguous tests.
4. Keep as domain enums:
   - `validation_status` (D04),
   - `disposition` (D01),
   - `provenance` (D11),
   - `control_claim_status` (D09).

Publish a synonym map so that legacy reports can be normalised.

**Human decision:** **yes.** Specifically:
- whether to keep INCONCLUSIVE,
- whether UNVERIFIABLE stays separate from NOT_VERIFIED, and
- whether the evidence ladder is strictly ordered.

---

## CF-03 — Status lifecycles

**Type:** VOCAB

| Source | Object | Values (verbatim) |
|---|---|---|
| D06 §11 | Implementation task | Not Started; In Progress; Implemented — Unverified; Verified; Blocked; Not Applicable |
| D10 §11 | Feature / work | Not started; In progress; Implemented; Tested locally; Tested in staging; Production verified; Blocked |
| D02 §10 | Task | Not started; Ready; In progress; Blocked; In review; Implemented, unverified; Verified; Done |
| D05 §9 | Requirement verification | Implemented and tested; Implemented but unverified; Partially implemented; Not implemented; Blocked by external dependencies |
| D07 §3 | Test case | Not run / Pass / Fail / Blocked |
| D10 §9 | Test | implemented; executed; passed; failed; not executed; blocked by missing infrastructure |
| D11 §12 | Roadmap item | Already implemented; Partially implemented; Missing; Recommended; Optional future improvements |

**Conflicts:**
- D10 merges the *work state* with the *verification environment*.
- D02 has both "Verified" and "Done" without defining the difference.
- D06 rule C292 says "Keep implementation progress and verification status separate", which D10's list violates.

**Recommendation (not a decision):** use three separate state machines.
1. **Work status:** D02's 8 values + Not Applicable (from D06). Define "Done" as "Verified and accepted by the approver".
2. **Verification level:** see CF-02 `evidence_level`.
3. **Test result:** Not run / Passed / Failed / Blocked / Inconclusive.

Implementation coverage (D05 §9 and D11 §12) becomes a *derived* view.

**Human decision:** **yes.** In particular: the definition of Done, and whether "In review" is mandatory.

---

## CF-04 — Control-assessment table format

**Type:** STRUCT

| Source | Columns |
|---|---|
| D06 §14 | `\| # \| Engineering Control \| Verdict \| Evidence \| Description \|` |
| D08 §7 | `\| # \| Security Control \| Verdict \| Evidence \| Description \|` |
| D12 §6 | `\| # \| Control / Finding \| Verdict and Evidence \| Description \|` |

D12 combines verdict and evidence into one cell, so tools cannot parse them separately.

**Recommendation:** use 5 columns with separate Verdict and Evidence, plus `Rule ID` and `Evidence level` columns for harness traceability.

**Human decision:** **yes** (low impact).

---

## CF-05 — Complexity and effort scales

**Type:** VOCAB

| Source | Scale |
|---|---|
| D04 §5, D13 §7 | Low / Medium / High |
| D09 §10 | S / M / L |
| D03 §9 | Small / Medium / Large |
| D02 §5 | "Estimated effort: Expected complexity and time" (free text) |
| D05 §11, D05 §14 | "Estimated complexity" / "Estimated effort" (undefined) |

The documents conflate **complexity** (risk or difficulty) with **effort** (size).

**Recommendation:** use two fields:
- `complexity`: Low / Medium / High
- `effort`: S / M / L / XL, with no time units

D02 §9 forbids inventing deadlines, so time units should stay out.

**Human decision:** **yes** (low impact).

---

## CF-06 — Agent instruction files

**Type:** TECH / STRUCT

| Source | Files / tools named |
|---|---|
| D05 §10 | `AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`. Tools: Claude Code, GitHub Copilot, VS Code. |
| D06 §4 | `AGENTS.md`, `.github/copilot-instructions.md`, `.cursor/rules/`. **No CLAUDE.md.** |
| D10 §10 | Tools: Claude Code, GitHub Copilot, Cursor, VS Code. No file names. |

The brief requires an **agent-agnostic** harness.

**Recommendation (not a decision):** keep one canonical source, `AGENTS.md` generated from the KB. Thin per-tool adapters (`CLAUDE.md`, `.github/copilot-instructions.md`, `.cursor/rules/`) are *generated* from it and never hand-edited. This is consistent with C021 (single source of truth).

**Human decision:** **yes**: which agent tools are first-class targets.

---

## CF-07 — Skill definition schema

**Type:** STRUCT

| Source | Fields |
|---|---|
| D05 §10 | Purpose; Required context; Inspection procedure; Required evidence; Applicable standards; Allowed actions; Prohibited actions; Expected report format; Acceptance criteria |
| D10 §10 | Purpose; When to use; Required project context; Inspection procedure; Applicable standards; Execution steps; Validation requirements; Expected deliverables; Acceptance criteria |

Only D05 has allowed and prohibited actions, which are essential for agent permissioning. Only D10 has *When to use*, which is essential for routing.

**Recommendation:** use the union of 12 fields. Add `inputs`, `outputs` (schema references) and `depends_on` (rule IDs).

**Human decision:** **yes** (low impact).

---

## CF-08 — Documentation locations, naming and duplicated deliverables

**Type:** STRUCT

| Source | Location / naming |
|---|---|
| D06 §3–4, §11 | `docs/engineering/DISCOVERY-REPORT.md`, `ENGINEERING-STANDARDS.md` … `IMPLEMENTATION-PLAN.md` (UPPER-KEBAB) |
| D05 §3 | `docs/engineering/project-inventory.md` (lower-kebab) |
| D10 §12 | `docs/{architecture, engineering-standards, security, testing, performance, database, deployment, operations, requirements, decisions, reviews, reports}/` |
| D11 §11 | `docs/architecture/*.md` + `diagrams/*.mmd` (lower-kebab) |
| D08 §6 | `docs/security/SECURITY_AUDIT.md`, `OWASP_MAPPING.md`, `REMEDIATION_PLAN.md`, `SECURITY_TEST_PLAN.md`, `SECURITY_CONTROLS.md` (UPPER_SNAKE) |
| D09 §8 | `security/wstg-audit/01-…md` to `10-…md` (**repo root, not under `docs/`**) |
| D07 §13 | `docs/qa/*.md` (lower-kebab) |
| D04 §8, D01 §5 | `docs/review/…` (singular) vs D10 `docs/reviews/` (plural) |
| D02 §11, D03 §10, D12 §8 | Unspecified ("adapt", "recommend a location first") |

**Conflicts:**
- **Root:** `docs/` vs `security/`.
- **Folders:** `docs/engineering/` vs `docs/engineering-standards/`; `docs/qa/` vs `docs/testing/`; `docs/review/` vs `docs/reviews/`.
- **File-name casing:** three conventions (UPPER-KEBAB, UPPER_SNAKE, lower-kebab).
- **Same artifact in several places:**
  - Security test plan: D07 `docs/qa/security-test-plan.md` vs D08 `docs/security/SECURITY_TEST_PLAN.md` vs D09 `02-wstg-test-matrix.md`.
  - Implementation plan: D06 `IMPLEMENTATION-PLAN.md`, D02 `implementation-plan.md`, D11 `implementation-roadmap.md`.
  - Remediation plan: D08 `REMEDIATION_PLAN.md`, D09 `09-remediation-plan.md`.
  - Decisions: D02 `decisions.md`, D11 `architecture-decisions.md`, D10 `docs/decisions/`.

**Mitigating context:** most sources say to adapt to the existing repository's conventions.

**Recommendation (not a decision):**
- The harness defines one **default output layout** with lower-kebab names under `docs/`.
- One canonical home per artifact type (see `knowledge-architecture.md` §6).
- Repository conventions override the default when they already exist.

**Human decision:** **yes.**

---

## CF-09 — Competing single-source-of-truth claims

**Type:** SCOPE

| Source | Claim |
|---|---|
| D05 §1 | The framework must be "the project's single source of truth for" 13 areas, including *architecture and system design* and *deployment*. |
| D06 §2 principle 6 | "Single source of truth for engineering standards." |
| D10 §11 | "Establish a single source of truth for engineering progress." |
| D11 §14 | The architecture blueprint "acts as the project's SINGLE SOURCE OF TRUTH". It covers architecture and deployment, which overlaps D05. |

**Recommendation:** keep an explicit **SSOT registry**: one owner artifact per information type, with every other artifact linking to it. Examples:
- standards → KB
- architecture → architecture docs
- work status → backlog
- findings → findings register

**Human decision:** **yes.**

---

## CF-10 — What read-only discovery permits

**Type:** RULE

| Source | Text (verbatim) |
|---|---|
| D06 §15 | "Do not install tools, create configuration files, modify source code, alter database schemas, or change production infrastructure during the initial discovery phase." |
| D03 §7 | "Do not install tools or modify workflows during the audit." |
| D10 §18 | "Do not modify files, install dependencies, change configurations, migrate databases or deploy anything during the initial assessment." |
| D09 §5 | "If a safe local or authorized staging environment exists, validate applicable findings dynamically. Use appropriate tools where available: OWASP ZAP…" |
| D12 §4 | CONFIRMED = "Directly verified through reliable evidence **or executed tests**". This implies running tests during the audit. |
| D03 §1.7 | "Do not execute … potentially disruptive tests." |

**Conflict:** it is unclear whether an auditing agent may:
- run the existing test suite,
- run scanners that are already installed,
- run dynamic tests against staging, or
- install a scanner temporarily.

**Recommendation (not a decision):** define read-only mode precisely.

- **Allowed:**
  - read files,
  - run non-mutating commands,
  - run existing test suites and already-installed analysers locally, with output only to a scratch area.
- **Allowed with environment authorization:** dynamic tests against local or staging environments that the user has explicitly authorized (D09 rules).
- **Forbidden:**
  - installing packages,
  - modifying tracked files or config,
  - any write against shared or production systems.

**Human decision:** **yes.**

---

## CF-11 — Approval-gate strength and implementation inside audit playbooks

**Type:** RULE

| Source | Text (verbatim) |
|---|---|
| D01 §8 | "After reviewing the findings, proceed with implementation in manageable batches." It does not say *who* reviews. |
| D01 §7 | Completion requires "Confirmed dead code is safely removed." |
| D06 §12 | AI agents must never "Delete existing functionality without authorization." |
| D04 §10, §FINAL | "Do not implement fixes." "Do not start implementation." |
| D09 §10 | "Wait for explicit authorization before modifying application code." |
| D08 §5 PHASE 6 | "Only begin implementation after the audit and plan have been reviewed and approved." |
| D13 §11 | Phase 6 Approval precedes Phase 7 Implementation. |

**Conflict:**
- D01 can be read as letting the agent review its own findings and then delete code.
- Some playbooks include implementation (D01, D08, D13) and others forbid it (D04, D09).

**Recommendation (not a decision):**
- Playbooks never self-authorize.
- The harness owns one **approval gate** object. Its fields are: approver, scope (task IDs), timestamp, and expiry.
- Implementation is a separate harness stage that consumes approved tasks.
- Deletion of functionality always needs a task-level approval that names the specific items.

**Human decision:** **yes.**

---

## CF-12 — Existing-project-only vs greenfield

**Type:** SCOPE

| Source | Text (verbatim) |
|---|---|
| D06 §1 | "This is an existing application, not a greenfield project." |
| D05 §1 | "improve the existing project without unnecessarily rewriting it" |
| D10 §16 | "For existing applications, use progressive refactoring. For new applications, establish standards before implementation." |
| All others | Assume an existing repository ("inspect the existing project") |

The brief's Phase 4 asks about requirements, user stories, architecture decisions and UX specifications. These are **greenfield and new-feature** lifecycle stages. The corpus is almost entirely written for brownfield audits.

**Recommendation:** the harness supports three modes:
- `brownfield-audit`
- `brownfield-feature`
- `greenfield`

Playbooks declare which modes they support.

**Human decision:** **yes**: confirm that greenfield is in scope.

---

## CF-13 — When code may be called dead

**Type:** RULE (precedence)

| Source | Text (verbatim) |
|---|---|
| D03 §4 | Evaluate "Dead or unused code … Functions with no identifiable callers." |
| D06 §5 | "Identify dead code and unused dependencies." |
| D10 §3 | "Dead-code detection" as a tool category. |
| D01 §4 | "Never classify something as dead simply because an automated search finds no references." |
| D04 §3 | "Do not classify functionality as unused or dead without considering indirect references, dynamic execution, routing, events, RPCs, and integrations." |

This is not a true contradiction. However, D03, D06 and D10 can be read as allowing direct classification from tool output.

**Recommendation:** use a precedence rule. Tool output produces *candidates* only. The disposition (C047) requires D01's tracing method.

**Human decision:** **no**. The rule is safe to adopt. Please confirm it.

---

## CF-14 — Vendor and stack assumptions in universal documents

**Type:** TECH

| Source | Assumption | Phrasing |
|---|---|---|
| D06 §6 | Supabase (RLS, Edge Functions, storage, service-role key) | Conditional: "For Supabase projects, additionally evaluate" |
| D06 §5 | PHP, TypeScript, Python toolchains | "Equivalent tools for other languages" |
| D06 §8 | GitHub Actions | "or the existing CI/CD platform" |
| D06 §10 | Grafana, Prometheus, Alloy, OpenTelemetry | "Evaluate whether … appropriate" |
| D11 §5 | Doppler | "Evaluate Doppler or an equivalent", but then "For Doppler specifically, explain:" with 10 items |
| D09 §2, §5 | Composer / PHP, package.json, Docker, RLS; "investor data" | Lists of files to inspect |

Every document also says not to assume a technology stack (C001, C018). The vendor content is useful, but it sits in the wrong layer.

**Inference (not evidence):** the original project was probably PHP + JavaScript/TypeScript + Supabase/PostgreSQL, in a finance or investor domain.

**Recommendation:**
- Move vendor content into technology profiles (`04-profiles/`) and the tooling catalog.
- Universal standards name *capabilities* (for example "secrets manager with per-environment scoping"). Profiles name *products*.

**Human decision:** **yes**: which profiles to build first (Supabase/PostgreSQL? PHP? Node/TS?), and whether Doppler is the organisational default.

---

## CF-15 — SonarQube server vs IDE vs minimal infrastructure

**Type:** TECH / RULE

| Source | Text |
|---|---|
| D06 §5 | SonarQube with "Quality gates" (implies a SonarQube server or SonarQube Cloud) |
| D03 §7 | "SonarQube for IDE" (local only) |
| D05 §2.6 | "MINIMAL COMPLEXITY: Avoid unnecessary … infrastructure" |
| D06 §2.9 | "No unnecessary paid services." |

**Recommendation:** treat this as a profile decision. The default is linters and SAST already in CI. A SonarQube server is opt-in.

**Human decision:** **yes** (low impact).

---

## CF-16 — Strength of the regression-test obligation

**Type:** RULE

| Source | Text (verbatim) |
|---|---|
| D10 §9 | "Every bug fix should have a regression test when practical." (SHOULD, with an escape clause) |
| D08 §5 PHASE 6 | "Add regression tests." (security fixes; imperative) |
| D09 §7 | Required finding field: "Regression tests \| Tests required to prevent recurrence" |
| D04 §5 | "Required tests" for every confirmed finding |
| D01 §6 | "Add appropriate tests for every meaningful change." |

**Recommendation:**
- **MUST** for security, authorization and data-integrity fixes.
- **SHOULD** for other bug fixes. Skipping one requires a recorded justification as an exception (C062).

**Human decision:** **yes.**

---

## CF-17 — External standard versions

**Type:** TECH

| Source | Reference |
|---|---|
| D08 §1 | "OWASP Top 10:2025" (explicit), with A01–A10 category names |
| D03 §3, D06 §2, D07 §6, D10 §5, D12 §3B | "OWASP Top 10" / "OWASP guidance" (unversioned) |
| D08 §1, D06 §2, D03 §3 | "OWASP ASVS" (unversioned) |
| D08 §1, D03 §3 | "OWASP API Security Top 10" (unversioned) |
| D09 | "Stable testing baseline: WSTG v4.2. Consult newer WSTG guidance where relevant, but identify its version and maturity." |
| D09 §7 | CVSS 4.0 |
| D13 §4 | WCAG 2.2 AA |

**Conflict:** an unversioned "OWASP Top 10" can be read as the 2021 edition. That edition has different category numbering: for example, Injection is A03 in 2021 and A05 in D08's 2025 list. Findings mapped by category number would then be inconsistent across playbooks.

**Recommendation:** pin every external standard version in a single reference map (K110), with a "verified on" date. Playbooks cite only the map.

**Human decision:** **yes.** Confirm the target versions. See `outdated-content.md`.

---

## CF-18 — Default sequencing of improvement work

**Type:** SEQ

| Source | Order |
|---|---|
| D10 §15 | 1 Discovery → 2 Critical security / ops → 3 Standards → 4 Code-quality automation → **5 Testing → 6 CI/CD** → 7 Architecture → 8 DB/perf → 9 UX → 10 AI skills → 11 Monitoring → 12 Continuous improvement |
| D11 §12 | Security → Infra reliability → Environment isolation → **CI/CD → Testing** → Monitoring → Cost → Scalability |
| D03 §9 | Critical security → High security / reliability → Functional / data integrity → Code quality / architecture → Performance → **Testing & automation** → Long-term |
| D05 §14–15 | P1 includes "testing foundations". Stages D Foundation → E Automation → F Verification → G Enforcement. |

**Conflicts:**
- Testing comes before CI/CD in D10 and after it in D11.
- Testing is near the start in D05 and D10, and near the end in D03.
- AI skills come late in D10 (phase 10), but in a harness they are a foundation.

**Context:** D03 orders *remediation of findings*. D10 and D11 order *capability rollout*. These are partly different questions.

**Recommendation:** the harness uses dependency-driven ordering, which is critical-path per D02, and not a fixed phase list. Default tie-break: security P0 → test baseline → CI gates → everything else. This follows D05 principle 9, "Test before refactoring".

**Human decision:** **yes** (low impact).

---

## CF-19 — "Production verified" vs the ban on agents touching production

**Type:** SEMANTIC / RULE

| Source | Text |
|---|---|
| D10 §11 | Status "Production verified" |
| D12 §4 | Distinguish "Production verification" |
| D06 §2.12 | "No production changes without explicit authorization." |
| D11 §13 | "Do not modify production infrastructure." |

**Question:** who may produce production-verification evidence?

**Recommendation:** production evidence comes from one of two sources:
- read-only telemetry or health checks that the harness is authorized to query, or
- attestation by an authorized human.

Agents never act on production to obtain it.

**Human decision:** **yes.**
