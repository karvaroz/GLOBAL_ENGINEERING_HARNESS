# Consolidation Plan (Proposed)

**Phase:** 5, Canonical Knowledge Architecture
**Status:** PROPOSAL. Nothing in this plan has been executed. No source file has been modified.
**Companion:** `knowledge-architecture.md` (K-IDs), `concept-register.csv` (C-IDs), `conflict-analysis.md` (CF-IDs).

---

## 1. Preconditions (must be met before any consolidation)

| # | Precondition | Owner | Reference |
|---|---|---|---|
| P1 | Approve the taxonomy and the canonical architecture, or amend them | Human | `taxonomy.md`, `knowledge-architecture.md` |
| P2 | ~~Decide CF-01 to CF-19~~ **Done 2026-11-12** | Human | `decision-log.md` |
| P3 | ~~Confirm the corpus scope~~ **Done 2026-11-12:** the 13 files are the complete corpus | Human | `document-catalog.md` §1.1 |
| P4 | Validate external standard versions and tool status | Human or online validation step | `outdated-content.md` §5 |
| P5 | ~~Decide KB location~~ **Done 2026-11-12:** `kb/` at the root of `GLOBAL_ENGINEERING_HARNESS` | Human | `decision-log.md` D-P5 |
| P6 | ~~Decide first profiles~~ **Done:** GitHub Actions (D-14) | Human | `decision-log.md` |

---

## 2. Disposition of each source document

No original file will be deleted.

After consolidation is approved and verified, the originals move **unchanged** into `archive/sources/` together with their SHA-256 hashes (`source-map.yaml`). They remain as the provenance record. Every canonical rule cites them as `Dxx §heading`.

| Source | Final disposition | Becomes | Notes |
|---|---|---|---|
| D01 DCA | **Decompose → playbook** | K074 + rules in K031, K013, K011 | Keep all of D01 §3 method |
| D02 PLN | **Decompose → playbook** | K077 + K022, K020, K053, K013 | Delegation model → K053 |
| D03 CQA | **Merge** with D12 | K071 + K032–K036, K040, K046, K045, K048, K111 | Keep D03-only items (DUP-02) |
| D04 ICR | **Decompose → playbook** | K075 + K025, K013 | Placeholders become declared parameters |
| D05 BFW | **Merge** with D06, D10 | K080 + K010, K011, K015, K061, K097, K048 | Keep D05-only items (DUP-01) |
| D06 GEF | **Merge** with D05, D10 | K080 + K053, K060, K048, K047, K095 | Supabase block → K060 |
| D07 RQA | **Decompose → playbook** | K076 + K045, K016, K092, K093, K020, K021 | QA standard content → K045 |
| D08 SEC | **Preserve as playbook** | K072 + K032–K038, K110 | Not a duplicate of D09 |
| D09 WST | **Preserve as playbook** | K073 + K025, K012, K032–K038, K110 | Not a duplicate of D08 |
| D10 UEE | **Merge** with D05, D06 | K080 + K030, K026, K043, K042, K016, K051 | Release and UX content → standards |
| D11 SYS | **Decompose → playbook** | K078 + K030, K049, K052, K036, K039 | Doppler → profile (CF-14) |
| D12 UPA | **Merge** with D03 | K071 + K012, K013 | Evidence ladder → K012 |
| D13 UXA | **Decompose → playbook** | K079 + K043, K044, K090 (UX ext.) | — |

**Summary of actions:**
- **Merge:** 5 sources into 2 playbooks (D05 + D06 + D10 → K080; D03 + D12 → K071).
- **Preserve:** 8 sources as distinct playbooks (D01, D02, D04, D07, D08, D09, D11, D13). Their embedded standards are extracted.
- **Cross-reference:** every playbook cites rule IDs instead of restating them.
- **Retire:** no source is retired as *knowledge*. All 13 are retired as *operational documents* once their playbook replacements are verified, and are archived unchanged.

---

## 3. Section-level traceability (source heading → canonical target)

`§` numbers follow each source's own headings. Verbatim headings with line numbers are in `source-map.yaml`.

### D01 — DEAD CODE & UNWIRED FUNCTIONALITY AUDIT

| Source section | Target(s) | Concepts |
|---|---|---|
| §1 OBJECTIVE | K074, K031 | C100 |
| §2 SCOPE OF INVESTIGATION | K074, K070 | C102 |
| §3 A / B / C (identify, trace, purpose) | K074 | C101, C102, C103 |
| §4 CLASSIFY EVERY FINDING | K013 (disposition enum), K074 | C047 |
| §5 REQUIRED INVESTIGATION REPORT A–E | K074, K090 (dead-code ext.), K091, K099 | C053, C054 |
| §6 IMPLEMENTATION RULES | K011, K010, K031, K074 (batch loop) | C015, C016, C022, C105 |
| §7 COMPLETION CRITERIA | K031, K074 | C104 |
| §8 EXECUTION INSTRUCTIONS | K011 (CF-11), K074 | C010, C011 |

### D02 — UNIVERSAL PROJECT PLANNING & EXECUTION STRATEGY

| Source section | Target(s) | Concepts |
|---|---|---|
| ROLE; §1 UNDERSTAND THE PROJECT | K077, K010 | C270, C004 |
| §2 ANALYZE REQUIREMENTS | K020, K093 | C271, C272, C005 |
| §3 IDENTIFY PROJECT WORKSTREAMS | K022 (examples INFO) | C273 |
| §4 DEFINE PRIORITIES | K013 (CF-01), K022 | C049, C274 |
| §5 BREAK DOWN WORK INTO ACTIONABLE TASKS | K091, K022 | C054, C265 |
| §6 PLAN DELEGATION AND PARALLEL EXECUTION | K053, K022 | C264 |
| §7 IDENTIFY EVERYTHING NEEDED | K022, K010 | C275, C027 |
| §8 IDENTIFY RISKS | K022 | C276 |
| §9 DEFINE MILESTONES | K022 | C277 |
| §10 DEFINE PROJECT TRACKING | K013 (CF-03), K016 | C050 |
| §11 REQUIRED PLANNING DELIVERABLES | K077, K051 (CF-08) | C278 |
| §12 FINAL REPORT A–K | K099, K077 | — |
| OPERATING PRINCIPLES 1–13 | K010, K020 | C001, C002, C009, C016 |

### D03 — MASTER PROMPT — UNIVERSAL CODE QUALITY, SECURITY & ENGINEERING AUDIT

| Source section | Target(s) | Concepts |
|---|---|---|
| Role | K071 | — |
| §1 Critical Rules 1–12 | K010, K011, K052 | C001–C017 |
| §2 Phase 1 — Project Discovery | K070 | C070 |
| §3 Phase 2 — Security Audit (application) | K033, K034, K035, K032 | C116–C124 |
| §3 … API security | K040, K038 | C130, C161 |
| §3 … Database security | K034, K041 | C134 |
| §3 … Secrets and configuration | K036 | C125 |
| §3 … Infrastructure and deployment | K049, K032 | C124, C145 |
| §3 closing paragraph (Top 10 / API / ASVS; N/A rule) | K110, K012 | C019, C110–C112 |
| §4 Phase 3 — Code Quality and Architecture | K031, K030 | C090, C082 |
| §5 Phase 4 — Performance and Reliability | K046, K055 | C212, C213 |
| §6 Phase 5 — Testing and QA | K045 | C190, C191 |
| §7 Phase 6 — Developer Experience and Automation | K048, K111 | C142, C236 |
| §8 Phase 7 — Evidence and Findings | K012, K013, K090 | C043, C053 |
| §9 Phase 8 — Prioritized Remediation Plan | K091, K071 (CF-18) | C054 |
| §10 Required Deliverables A–H | K071, K099 | — |
| §11 Final Audit Summary | K099 | C139 |
| Execution Instructions | K011, K071 | C010, C026 |

### D04 — Independent Code Review Validation & Implementation Planning

| Source section | Target(s) | Concepts |
|---|---|---|
| ROLE | K075, K025 | C266 |
| §1 PROJECT DISCOVERY | K070 | C070 |
| §2 REVIEW DOCUMENT ANALYSIS | K075 | — |
| §3 INDEPENDENT CODE VALIDATION + Validation status | K025, K013, K031 (CF-13) | C044, C102 |
| §4 IDENTIFY MISSING ISSUES | K075, K090 | C003 |
| §5 ROOT CAUSE AND SOLUTION ANALYSIS | K090, K091 | C053 |
| §6 PRIORITIZATION | K013 (CF-01) | C049 |
| §7 IMPLEMENTATION ROADMAP (task table) | K091, K022 | C054, C265 |
| §8 REQUIRED DOCUMENTATION (15 sections + traceability matrix) | K075, K016, K099 | C058 |
| §9 SCOPE AND EXCLUSIONS (placeholders) | K075 (parameters), K010 | C032 |
| §10 EXECUTION RULES | K011, K010 | C010, C002 |
| §11 FINAL VERIFICATION; FINAL OBJECTIVE | K075 | — |

### D05 — MASTER PROMPT — BUILD A PROJECT-SPECIFIC GLOBAL ENGINEERING FRAMEWORK

| Source section | Target(s) | Concepts |
|---|---|---|
| §1 MISSION | K080, K017 (CF-09) | C021 |
| §2 NON-NEGOTIABLE PRINCIPLES 1–12 | K010, K011, K012 | C001, C009, C012, C016, C023, C025, C030 |
| §3 PHASE 1 — COMPLETE PROJECT DISCOVERY | K070 | C070, C072 |
| §4 PHASE 2 — DESIGN THE ENGINEERING FRAMEWORK (22 standards + schema) | K097, K080, K014 (gap) | C059, C063 |
| §5 PHASE 3 — TECHNOLOGY-SPECIFIC PROFILES | K061 | C089 |
| §6 PHASE 4 — CODE QUALITY AND AUTOMATION | K048, K111, K052 | C232, C017 |
| §7 PHASE 5 — SECURITY ENGINEERING | K032–K038 | C116–C126 |
| §8 PHASE 6 — DATABASE AND PERFORMANCE ENGINEERING | K041, K046, K030 | C081, C210, C211 |
| §9 PHASE 7 — TESTING AND QUALITY ASSURANCE | K045, K016 | C058, C191 |
| §10 PHASE 8 — AI AGENT INSTRUCTIONS AND SKILLS | K053, K096 (CF-06, CF-07) | C060, C260, C263 |
| §11 PHASE 9 — TRACKING AND GOVERNANCE | K051, K091, K099, K014 | C057, C290, C291 |
| §12 PHASE 10 — REPOSITORY AND DOCUMENTATION STRUCTURE | K051, K017 (CF-08) | C021, C280 |
| §13 PHASE 11 — STRICT ENFORCEMENT | K013, K015, K048 | C061, C062, C233 |
| §14 PHASE 12 — IMPLEMENTATION ROADMAP | K013 (CF-01), K091, K080 | C049 |
| §15 EXECUTION RULES (Stages A–H) | K011, K080 | C025 |
| §16 FINAL DELIVERABLES; FINAL OBJECTIVE | K080, K099, K010 | — |

### D06 — MASTER PROMPT — GLOBAL ENGINEERING FRAMEWORK

| Source section | Target(s) | Concepts |
|---|---|---|
| §1 ROLE AND OBJECTIVE (critical rule) | K080, K010, K011 (CF-12) | C009 |
| §2 NON-NEGOTIABLE ENGINEERING PRINCIPLES + external standards | K010, K110 | C028 |
| §3 PHASE 1 — PROJECT DISCOVERY (15-section report) | K070, K099 | C070, C075 |
| §4 PHASE 2 — ENGINEERING STANDARDS (9 files, agent files) | K051, K053, K017 | C021, C260 |
| §5 PHASE 3 — CODE QUALITY | K031, K111 (CF-15) | C091–C095 |
| §6 PHASE 4 — SECURITY ENGINEERING (incl. Supabase block) | K032–K038, K060, K090 | C120, C125, C131, C135, C136, C141 |
| §7 PHASE 5 — AUTOMATED TESTING | K045 | C192–C194 |
| §8 PHASE 6 — CI/CD AND AUTOMATION | K048, K026 | C230, C234 |
| §9 PHASE 7 — PERFORMANCE ENGINEERING | K046 | C210, C211 |
| §10 PHASE 8 — MONITORING AND OBSERVABILITY | K047, K111 | C220–C223 |
| §11 PHASE 9 — ENGINEERING TRACKING | K091, K013 (CF-03) | C050, C292 |
| §12 PHASE 10 — AI ENGINEERING WORKFLOW | K053 | C261, C262 |
| §13 IMPLEMENTATION EXECUTION RULES (12-step loop) | K080, K011, K010 | C015 |
| §14 REQUIRED REPORTING FORMAT | K095, K099 (CF-04) | C040, C055, C056 |
| §15 FIRST ACTION — DISCOVERY ONLY | K011 (CF-10), K080 | C010 |
| FINAL OBJECTIVE | K080 | — |

### D07 — MASTER PROMPT — REQUIREMENTS TO COMPREHENSIVE QA & TEST PLAN

| Source section | Target(s) | Concepts |
|---|---|---|
| ROLE | K076 | — |
| §1 DISCOVER AND ANALYZE THE SOURCE | K020, K076, K012 | C005, C006, C272 |
| §2 REQUIREMENTS TRACEABILITY MATRIX | K016, K093, K045 | C058, C202, C271 |
| §3 FUNCTIONAL TEST CASES | K092, K045, K021 | C197, C198 |
| §4 USER JOURNEY AND END-TO-END TESTING | K045 | C200 |
| §5 ROLES, PERMISSIONS AND ACCESS CONTROL | K034, K045 | C117, C118, C199 |
| §6 SECURITY TESTING | K032–K038, K045 | C140 |
| §7 DATA INTEGRITY AND DATABASE TESTING | K041, K045 | C173, C174 |
| §8 API AND INTEGRATION TESTING | K040, K045 | C160 |
| §9 NON-FUNCTIONAL TESTING | K045, K046, K044 | C201 |
| §10 TEST AUTOMATION STRATEGY | K045, K048 | C190 |
| §11 DEFECT AND GAP REGISTER | K045, K020 | C203 |
| §12 RELEASE READINESS AND ACCEPTANCE CRITERIA | K026, K045 | C204 |
| §13 REQUIRED DELIVERABLES (docs/qa/) | K076, K051 (CF-08) | — |
| §14 EXECUTION RULES | K011, K010 | C010, C151 |
| §15 FINAL QUALITY REVIEW; FINAL REPORT | K076, K099 | C202 |

### D08 — ROLE: Senior Application Security Engineer & OWASP Security Auditor

| Source section | Target(s) | Concepts |
|---|---|---|
| §1 PRIMARY OBJECTIVE (standards) | K110 (CF-17) | C110–C114 |
| §2 MANDATORY RULES | K010, K011, K012 | C001–C014 |
| §3 A01 Broken Access Control | K034 | C118 |
| §3 A02 Security Misconfiguration | K032 | C124 |
| §3 A03 Software Supply Chain Failures | K037, K036 | C131, C125 |
| §3 A04 Cryptographic Failures | K036 | C126 |
| §3 A05 Injection | K035 | C120 |
| §3 A06 Insecure Design | K039, K038 | C129, C144 |
| §3 A07 Authentication Failures | K033 | C116, C119 |
| §3 A08 Software or Data Integrity Failures | K037, K038, K035 | C130, C122 |
| §3 A09 Security Logging and Alerting Failures | K038 | C127 |
| §3 A10 Mishandling of Exceptional Conditions | K038 | C128 |
| §4 ADDITIONAL TECHNICAL SECURITY CHECKS | K032, K034, K035, K038, K050, K041 | C121, C133, C134, C145 |
| §5 AUDIT METHODOLOGY (Phases 1–7) | K072, K012, K013, K045 | C137, C143 |
| §6 REQUIRED DELIVERABLES | K072, K051 (CF-08) | — |
| §7 REPORT FORMAT (+ verdict definitions) | K095, K012 (CF-02, CF-04) | C040 |
| §8 AUTOMATED SECURITY TOOLING | K111 | C142 |
| §9 FINAL REQUIREMENTS | K072, K099 | — |
| §10 EXECUTION INSTRUCTIONS | K011, K032 | C139 |

### D09 — ROLE: Senior Application Security Auditor — OWASP WSTG

| Source section | Target(s) | Concepts |
|---|---|---|
| Preamble (WSTG refs, v4.2) | K110 (CF-17) | C115 |
| §1 NON-NEGOTIABLE RULES 1–15 | K010, K011, K012, K032 | C002, C006, C139 |
| §2 PHASE 1 — REPOSITORY DISCOVERY | K070 (security ext.), K039 | C071, C073 |
| §3 PHASE 2 — WSTG TEST MATRIX (4.1–4.11) | K073, K110, K033–K038 | C115–C132 |
| §4 PHASE 3 — STATIC SECURITY AUDIT | K073, K034 | C117 |
| §5 PHASE 4 — DYNAMIC SECURITY VALIDATION | K073, K011 (CF-10), K050 | C138, C140, C151 |
| §6 PHASE 5 — VALIDATE EXISTING SECURITY CONTROLS | K025, K012 | C045 |
| §7 PHASE 6 — FINDING CLASSIFICATION | K090, K013, K012 | C065, C136 |
| §8 PHASE 7 — REQUIRED REPORTS | K073, K051 (CF-08) | C141 |
| §9 EXECUTIVE SUMMARY | K099, K012 | C064 |
| §10 REMEDIATION PLANNING | K091, K013 (CF-01, CF-05) | — |
| §11 FINAL EXECUTION RULES | K073, K011 | C138 |

### D10 — UNIVERSAL ENGINEERING EXCELLENCE FRAMEWORK

| Source section | Target(s) | Concepts |
|---|---|---|
| Preamble | K080 | — |
| §1 PROJECT DISCOVERY AND TECHNICAL ASSESSMENT | K070, K012 | C006, C072 |
| §2 SOFTWARE ARCHITECTURE AND SYSTEM DESIGN | K030, K023 | C080, C081, C023 |
| §3 CODE QUALITY AND ENGINEERING STANDARDS | K031, K048 | C090, C093 |
| §4 AUTOMATION AND CI/CD (A–D) | K048 | C231 |
| §5 SECURITY ENGINEERING — DEVSECOPS | K032–K038, K050 | C150 |
| §6 DATABASE ENGINEERING | K041 | C170, C171 |
| §7 PERFORMANCE ENGINEERING | K046 | C210, C212 |
| §8 FRONTEND, UX/UI AND DESIGN SYSTEM | K043, K042, K044 | C183, C187 |
| §9 TESTING AND QUALITY ASSURANCE | K045 (CF-16) | C195, C196, C205 |
| §10 AI ENGINEERING SKILLS AND DEVELOPMENT STANDARDS | K053, K096 (CF-07) | C263 |
| §11 PROJECT TRACKING AND TRACEABILITY | K016, K013 (CF-03), K051 | C058, C290 |
| §12 DOCUMENTATION AND KNOWLEDGE MANAGEMENT | K051 (CF-08) | C280, C281 |
| §13 OBSERVABILITY AND OPERATIONS | K047, K027 | C222, C224 |
| §14 DEPLOYMENT AND RELEASE ENGINEERING | K026 | C240–C242 |
| §15 IMPLEMENTATION ROADMAP | K080 (CF-18) | C279 |
| §16 ENGINEERING RULES — NON-NEGOTIABLE (incl. greenfield) | K010, K011 (CF-12) | C001–C016 |
| §17 REQUIRED FINAL DELIVERABLES | K080, K099, K052 | C253 |
| §18 EXECUTION INSTRUCTIONS (A–J) | K011, K080 | C010 |

### D11 — UNIVERSAL MASTER PROMPT — SYSTEM ARCHITECTURE … COSTS & DEVOPS

| Source section | Target(s) | Concepts |
|---|---|---|
| ROLE | K078 | — |
| §1 DISCOVER THE EXISTING PROJECT (provenance classes) | K070, K013 | C046 |
| §2 COMPLETE SYSTEM ARCHITECTURE DIAGRAM | K030, K078 | C084 |
| §3 DATA FLOW AND INTEGRATION DIAGRAMS | K030 | C085 |
| §4 DEVELOPMENT, CI/CD AND DEPLOYMENT ARCHITECTURE | K048, K026 | C235, C237 |
| §5 ENVIRONMENT AND SECRETS MANAGEMENT | K036, K049, profile (CF-14) | C146, C147 |
| §6 PROVIDER AND TECHNOLOGY INVENTORY | K052 | C250 |
| §7 PROVIDER PRICING AND COST ANALYSIS | K052 | C251–C253 |
| §8 SECURITY AND INFRASTRUCTURE ARCHITECTURE | K039, K032, K049 | C144 |
| §9 ARCHITECTURE EVALUATION AND OPTIMIZATION | K030 | C086, C087 |
| §10 REQUIRED VISUAL DELIVERABLES | K078, K030 | C083, C088 |
| §11 REQUIRED DOCUMENTATION | K078, K051 (CF-08) | — |
| §12 IMPLEMENTATION ROADMAP | K091, K078 (CF-03) | — |
| §13 EXECUTION RULES | K010, K011, K052 | C008, C251 |
| §14 FINAL EXPECTATION (SSOT) | K017 (CF-09), K078 | C021 |

### D12 — UNIVERSAL PROJECT AUDIT & ENGINEERING IMPROVEMENT PROMPT

| Source section | Target(s) | Concepts |
|---|---|---|
| ROLE; §1 PRIMARY OBJECTIVE | K071 | — |
| §2 DISCOVERY FIRST | K070, K010 | C001, C002 |
| §3 A Architecture and Code Quality | K030, K031 | C090 |
| §3 B Security | K032–K038 | — |
| §3 C Database and Data Integrity | K041 | C172 |
| §3 D Functionality and Business Logic | K071, K038, K045 | C129 |
| §3 E Performance and Reliability | K046, K055 | C212 |
| §3 F Testing and QA | K045 | — |
| §3 G Infrastructure and DevOps | K049, K048 | — |
| §4 EVIDENCE AND VERIFICATION RULES | K012, K013 (CF-02) | C041, C042 |
| §5 FINDINGS AND PRIORITIZATION | K090 | C020, C053 |
| §6 REPORT FORMAT | K095, K099, K051 (CF-04) | C055, C282 |
| §7 IMPLEMENTATION RULES | K011, K010 | C031 |
| §8 FINAL DELIVERABLES | K071, K051 | C283 |
| §9 FINAL QUALITY CHECK; FINAL PRINCIPLE | K071, K010 | — |

### D13 — UNIVERSAL UX/UI & USER EXPERIENCE AUDIT AND IMPROVEMENT PROMPT

| Source section | Target(s) | Concepts |
|---|---|---|
| §1 ROLE (core principle) | K079, K043 | — |
| §2 OBJECTIVE | K043 | — |
| §3 DISCOVERY FIRST | K070 (UX ext.), K079 | C187 |
| §4 REVIEW EVERY INTERFACE (Usability … Workflow Efficiency) | K043, K044 | C180, C181, C182 |
| §5 THINK BEYOND THE EXISTING IMPLEMENTATION | K079 (INFO examples), K043 | C184 |
| §6 COMPONENT AND DESIGN SYSTEM REVIEW | K043 | C183 |
| §7 REQUIRED FINDINGS FORMAT | K090 (UX ext.) | C185 |
| §8 PRIORITIZATION | K013 (CF-01) | C049 |
| §9 IMPROVEMENT PROPOSALS | K079 | — |
| §10 IMPLEMENTATION RULES | K011, K043, K053 | C188 |
| §11 EXECUTION PHASES | K079, K011 | C025 |
| §12 FINAL EXPECTATIONS | K043, K079 | C186 |

---

## 4. Consolidation rules (to be applied once approved)

1. **Union, never intersection.** When several sources state the same rule, the canonical rule includes every qualifier, example and exception found in any of them. The "unique content" lists in `duplicate-analysis.md` are the minimum checklist.
2. **Provenance on every rule.** `sources:` lists every `Dxx §heading` that states the rule, not only the first one.
3. **Decided conflicts only.** A rule affected by an open CF-xx is written with `status: draft` and a `pending_decision: CF-xx` field. It does not become `approved`.
4. **Normativity is preserved, not upgraded.** A SHOULD in the source stays SHOULD unless a CF decision says otherwise. Upgrading needs a recorded decision.
5. **Examples stay examples.** INFO-level content (D02 §3, D05 §5, D13 §5, D11 §11) is kept in playbooks or annexes and marked non-normative.
6. **Assessment ≠ implementation.** Every MUST-assess checklist item becomes a *verification* entry. A matching *requirement* is written only when a source states one. Otherwise it is listed as a gap (GAP-SECREQ).
7. **Technology content goes into profiles.** No vendor or tool name appears in a universal standard's rule statement (CF-14).
8. **Playbooks cite, never restate.** A post-consolidation check (CHK-KB-NO-RESTATE) flags rule text duplicated in playbooks.
9. **Gap documents contain no invented standards.** They hold scope, the known fragments with sources, and an explicit "content required" marker.

---

## 5. Merge, preserve, cross-reference and retire

| Action | Items |
|---|---|
| **Merge** | DUP-01 (D05 + D06 + D10 → K080); DUP-02 (D03 + D12 → K071); RR-01 … RR-19 → K010 / K011 / K012 / K045 / K046 / K030 / K032 / K034; CL-01 → K070; CL-02 → K032–K038; CL-03 → K045; CL-04 → K046; CL-05 → K041; CL-06 → K031; CL-08 → K043; CL-09 → K047; SC-01 … SC-07 → K090 … K099 |
| **Preserve as distinct** | D08 and D09 (NOT-DUP-01); D01, D02, D04, D07, D11, D13 as playbooks; all unique-content lists; all INFO examples; the D09 coverage-denominator rule; the D01 disposition vocabulary; the D04 validation vocabulary; the D11 provenance vocabulary |
| **Cross-reference** | CO-01 … CO-08; CL-07 tools → K111; EX-01 → K095 worked example; D07 security tests → SEC rule IDs; D11 security architecture → K039; D04 ↔ D09 §6 → K025 |
| **Retire** (as operational docs, archived unchanged) | All 13 sources after their replacements pass the verification in §8. No knowledge is retired. |

---

## 6. Deterministic automated checks (initial check catalog for K100)

These candidates come from rules found in the corpus. Each is tagged with taxonomy dimension 7:

- **E-DET**: fully deterministic.
- **E-STRUCT**: structural presence or shape.
- **E-TOOL**: a tool produces candidates; it does not decide on its own (C137, C102).

### 6.1 Checks on target projects (repositories)

| Check ID | Check | Rule source | Level | Default mode |
|---|---|---|---|---|
| CHK-SECRETS-TREE | No secrets in tracked files, scanned in git mode so the project's own ignore file applies (D-49: a raw directory scan re-reported 10 suppressed fixtures in pilot 3) | C125, C014 | E-DET | Blocking |
| CHK-SECRETS-HISTORY | No secrets in Git history | C125 (D03 §3 "Secrets committed to Git history") | E-DET | Report → blocking |
| CHK-DEPS-VULN | No new Critical / High known-vulnerable dependencies without a waiver | C131, C230 | E-DET | Blocking for new ones |
| CHK-LOCKFILE | Lockfile present and consistent with the manifest | C131 | E-DET | Blocking |
| CHK-NEW-DEP-JUSTIFIED | New dependency requires a justification entry | C016, C262 | E-STRUCT | Blocking |
| CHK-LICENSE | Dependency licences comply with policy (once the policy is defined) | C074 | E-DET | Report |
| CHK-LINT-FORMAT-TYPES | Lint, format and type-check pass with no *new* violations | C091, C093 | E-DET | Blocking (baseline-diff) |
| CHK-SUPPRESSION-WAIVER | New lint / SAST suppressions need a waiver reference | C024, C015 | E-DET | Blocking |
| CHK-SAST-NEW | SAST runs; new findings are triaged into the findings register | C143, C137 | E-TOOL | Report → blocking for new Critical |
| CHK-BUILD | Build succeeds | C230 | E-DET | Blocking |
| CHK-TESTS-CRITICAL | Critical-path tests pass | C191, C230 | E-DET | Blocking |
| CHK-COVERAGE-REPORT | Coverage is reported, never used as a pass criterion | C192 | E-DET | Report only |
| CHK-CI-LOCAL-PARITY | Local check script runs the same set as CI | C232 | E-STRUCT | Report |
| CHK-NO-PROD-AUTODEPLOY | No production deploy without a manual approval step, in CI or through the hosting provider's Git integration, unless a required, enforced gate exists (D-49) | C234, C012 | E-DET | Blocking |
| CHK-MIGRATION-REVERSIBLE | Each applied migration step has a rollback note, in the migration file **or a central upgrade script or migrations index**, or is declared irreversible with an approval reference. Excludes schema dumps, one-off runner scripts and documentation copies (W6 pilot: 94% false positives with the per-file version, D-39) | C172 | E-JUDG | Report only, permanently: a review item (pilot 2, D-47) |
| CHK-SEC-HEADERS | Required security headers present (authorized environment only) | C124 | E-DET | Report |
| CHK-VERCEL-CONFIG *(Vercel profile, D-57)* | `vercel.json` gates production, defines headers, respects plan limits; pipelines pin the CLI | C234, C124 | E-DET | Report |
| CHK-VERCEL-PUBLIC-ENV *(Vercel profile, D-57)* | No secret-like browser-prefixed variable names | C125 | E-DET | Report |
| CHK-CORS-POLICY | No wildcard origin combined with credentials | C124 | E-DET | Blocking |
| CHK-RLS-ENABLED *(Supabase profile)* | Every table in exposed schemas has RLS enabled | C135 | E-DET | Blocking |
| CHK-SECDEF-INVENTORY *(Supabase profile)* | SECURITY DEFINER functions inventoried and each reviewed | C134, C135 | E-TOOL | Report |
| CHK-SERVICE-KEY-CLIENT *(Supabase profile)* | Service-role key never referenced in client code or public env vars | C135 | E-DET | Blocking |
| CHK-SUPA-ADVISORS *(Supabase profile, D-50)* | Supabase security advisor lints: ERROR lints are findings, WARN lints triaged | C135 | E-TOOL | Report |
| CHK-A11Y-AUTO | Automated accessibility scan of key pages (covers only a subset of WCAG) | C181 | E-TOOL | Report |
| CHK-LOG-SENSITIVE | Test-run logs scanned for secret and personal-data patterns | C127, C014 | E-TOOL | Report |
| CHK-DEAD-CANDIDATES | Dead-code tooling output becomes *candidates* for the D01 procedure | C102 (CF-13) | E-TOOL | Never blocking |

### 6.2 Checks on harness / agent outputs

| Check ID | Check | Rule source | Level |
|---|---|---|---|
| CHK-SCHEMA-VALID | Every finding / task / test case / report validates against K090–K099 | C053, C054, C197 | E-DET |
| CHK-VOCAB-VALID | All enum fields use K013 values | C040–C052 | E-DET |
| CHK-EVIDENCE-REQUIRED | PASS / CONFIRMED / Verified requires a non-empty evidence reference (file:line, command output or artefact ID) | C003, C007 | E-DET |
| CHK-NA-JUSTIFIED | NOT_APPLICABLE requires a justification | C019 | E-DET |
| CHK-TEST-CLAIM-BACKED | "Passed" claims reference an existing test-run artefact | C007, C008 | E-DET |
| CHK-RTM-COMPLETE | Every requirement has ≥ 1 test or an explicit blocker | C202 | E-STRUCT |
| CHK-TASK-COMPLETE | Every task has AC, tests, dependencies and affected files | C054, C265 | E-STRUCT |
| CHK-FINDING-DISPOSITION | Every finding maps to a task or an explicit disposition | C044, D04 §8, D01 §7 | E-STRUCT |
| CHK-APPROVAL-REF | Implementation changes reference approved task IDs | C011 | E-DET |
| CHK-DIFF-IN-SCOPE | Changed files ⊆ the task's declared files (warn otherwise) | C015, C264 | E-DET |
| CHK-NO-SECRETS-IN-OUTPUTS | Secret scan of generated reports and docs | C014 | E-DET |
| CHK-VERIFIER-INDEPENDENT | Verifier session ≠ implementer session | C266 (GAP-IV) | E-DET |

### 6.3 Checks on the KB itself

| Check ID | Check |
|---|---|
| CHK-KB-FRONTMATTER | Front-matter validates against K097 |
| CHK-KB-RULE-ID-UNIQUE | Rule IDs are unique and well-formed |
| CHK-KB-LAYER-DIRECTION | `depends_on` follows layer order and has no cycles |
| CHK-KB-LINKS | All K-ID and rule-ID references resolve |
| CHK-KB-PROVENANCE | Every rule has ≥ 1 `sources` entry, or `origin: new` with an approver |
| CHK-KB-CONCEPT-COVERAGE | All 207 concepts in `concept-register.csv` map to ≥ 1 rule or are explicitly dispositioned |
| CHK-KB-NO-RESTATE | Rule text is not duplicated in playbooks |
| CHK-KB-VERSIONS-PINNED | Every external standard in K110 has a version and a verified-on date |

**Total: 43 candidate checks.** After the decisions in `decision-log.md`: 7 checks added, then 1 removed (CHK-SONAR-GATE, per revised D-15), and 3 Supabase checks deferred, giving **46 active candidates**. (23 project, 12 harness-output, 8 KB). Enforcement starts in report-only mode and becomes blocking progressively (C233). Waivers follow K015.

---

## 7. Prioritized migration roadmap

Ordering is dependency-driven, following the critical-path principle in D02 §4.

| Wave | Priority | Objective | Artifacts | Depends on | Exit criteria |
|---|---|---|---|---|---|
| **W0** | P0 | Decisions and validation | Decision log for CF-01 … CF-19; OUT-01 … OUT-16 validated (P3 scope already confirmed) | — | Every CF has a recorded decision; versions pinned |
| **W1** | P0 | Governance foundation and contracts | K001, K097, K013 + `vocabularies.yaml`, K012, K010, K011, K015, K016, K017; schemas K090–K096, K099; KB checks (§6.3) | W0 | Schemas validate sample outputs converted from the D04, D08 and D07 formats; KB checks green |
| **W2** | P1 | Security and testing standards (richest sources, highest risk) | K032–K038, K110, K045, K025, K062 (K060 deferred per D-14) | W1 | 100% of security and testing concepts mapped; CHK-KB-CONCEPT-COVERAGE green for these domains |
| **W2b** | P1 (parallel human track) | Highest-impact gap authoring | **K054** AI / LLM / agent security, K039 threat modeling, K024 code review, K014 Definition of Done | W1 (format only) | Human-approved content; marked `origin: new` |
| **W3** | P1 | Playbook refactor | K081, K070, K071–K080 (rewritten to cite rule IDs) | W2 | Each playbook's unique-content list checked off; CHK-KB-NO-RESTATE green |
| **W4** | P2 | Remaining standards | K020–K023, K026, K030, K031, K040–K044, K046–K053, K055, K061, K111 | W1, W3 | All 207 concepts mapped; gap sections explicitly marked |
| **W5** | P2 | Harness-output checks and agent adapters | §6.2 checks; generated `AGENTS.md` + per-tool adapters (CF-06) | W1, W3 | Adapters regenerate deterministically from the KB |
| **W6** | P2 | Pilot on a real repository | Run K070 → K071 → K075 on one project; implement §6.1 checks in report-only mode | W3, W5 | Pilot report produced; false-positive rate of checks recorded |
| **W7** | P3 | Remaining gaps and enforcement | K027, K098, remaining partial gaps; move checks from report-only to blocking | W6 | Exceptions process exercised at least once |
| **W8** | P3 | Archive sources | Move D01–D13 unchanged to `archive/sources/` with hashes | W3 verified | Hashes match `source-map.yaml` |

**Critical path:** W0 → W1 → W2 → W3 → W6.
**Parallel opportunities:** W2b alongside W2; W4 alongside W5. No shared files between those tracks.

---

## 8. How we will prove nothing was lost

The consolidation is complete only when all of the following hold:

1. **Concept coverage.** 207 / 207 concepts in `concept-register.csv` are mapped to a canonical rule, or explicitly dispositioned (merged into C-xxx, or kept as INFO).
2. **Heading coverage.** 260 / 260 source headings (`source-map.yaml`) appear in §3 or are marked structural (titles, ROLE lines).
3. **Unique-content checklists.** Every "unique to" item in `duplicate-analysis.md` DUP-01, DUP-02, CL-01 … CL-09 and SC-01 … SC-07 is ticked with the K-ID / rule ID where it now lives.
4. **Conflict closure.** Every CF-xx has a decision, and every affected rule has left `draft`.
5. **Hash integrity.** The archived originals match the SHA-256 values in `source-map.yaml`.
6. **Human review** of the diff between the playbooks and their source documents.

---

## 9. Execution log

### W1 — Governance foundation (executed 2026-11-12, status: **written, awaiting review**)

| Artifact | Path | Notes |
|---|---|---|
| K000 | `kb/00-meta/README.md` | Index and loading rules |
| K001 | `kb/00-meta/kb-conventions.md` | Front-matter, rule format, naming. Records the JSON-instead-of-YAML deviation. |
| — | `kb/00-meta/catalog.json` | All 72 artifacts with path, layer and status |
| K010 | `kb/01-governance/operating-principles.md` | 20 rules (GOV-PRIN) |
| K011 | `kb/01-governance/authority-and-approval-gates.md` | 11 rules (GOV-AUTH); approval object |
| K012 | `kb/01-governance/evidence-and-verification-model.md` | 15 rules (GOV-EVID) |
| K013 | `kb/01-governance/classification-vocabularies.md` + `vocabularies.json` | 5 rules (GOV-VOC); 28 vocabularies plus a synonym map |
| K015 | `kb/01-governance/exceptions-and-waivers.md` | 5 rules (GOV-EXC) |
| K016 | `kb/01-governance/traceability-model.md` | 6 rules (GOV-TRC) |
| K017 | `kb/01-governance/ssot-registry.md` | 4 rules (GOV-SSOT) |
| K090–K097 | `kb/06-schemas/*.schema.json` + `common.defs.schema.json` | Enums generated from `vocabularies.json` |
| K099 | `kb/06-schemas/report-templates.md` | Templates T1–T5 |
| KB checks | `kb/tools/kb_check.py` | Standard library only. Implements §6.3, plus JSON, catalog, vocab-sync and schema-ref checks. |

**Results:**
- **66 rules**, all `status: draft`.
- **73 of 207 concepts** are now mapped to rules. The rest are mapped in W2–W4.
- `kb_check.py`: **9 pass, 0 fail.**
- Negative test: 4 injected defects (duplicate rule ID, layer violation, unknown K-ID, vocabulary drift) all detected, exit code 1.

**Deviations from the plan:**
- JSON is used instead of YAML for data files, and rules use a strict Markdown format instead of YAML blocks. No YAML or JSON-Schema library is available, and GOV-PRIN-005 forbids adding unjustified dependencies.
- ~~Schemas not validated against sample outputs.~~ **Resolved on 2026-11-12.** jsonschema 4.23.0 was approved as a dev-only dependency. It is pinned in `kb/tools/requirements-dev.txt` and installed in `.venv`, not globally.
  - `CHK-KB-SCHEMA-SAMPLES`: 9 schemas validate against draft 2020-12; 10 valid fixtures pass; 20 invalid fixtures are rejected, each for its intended rule.
  - The fixtures exposed one schema defect: `if` clauses matched even when the field they test was absent. It was fixed in the control-assessment, finding, test-case and task schemas.
  - **The W1 exit criterion is now met.**

**Items needing human approval:**

| Item | What needs approval |
|---|---|
| GOV-EXC-005 | `origin: new` rule: waivers cannot cover secrets or authorization |
| `task_type` vocabulary | New field (FEATURE … CHORE) |
| Severity and priority definition wording | `origin: new` text in K013 |
| All 66 rules | Promotion from `draft` to `approved` |

> **Resolved 2026-11-17 (D-32):** all of the above approved, together with GOV-EXC-002 and GOV-EXC-006 — 70 W1 rules in total after the review fixes. See `w1-approval-pack.md`.

### W2 — Security and testing standards (executed 2026-11-12, status: **written, awaiting review**)

| Artifact | Path | Rules |
|---|---|---|
| K032 | `kb/03-standards/security/security-baseline.md` | 14 (SEC-BASE) |
| K033 | `…/authentication-and-sessions.md` | 6 (SEC-AUTHN, SEC-SESS) |
| K034 | `…/authorization-and-access-control.md` | 6 (SEC-AUTHZ) |
| K035 | `…/input-handling-and-injection.md` | 5 (SEC-INPUT, SEC-CLIENT) |
| K036 | `…/secrets-cryptography-and-environments.md` | 6 (SEC-SECRETS, SEC-ENV, SEC-CRYPTO) |
| K037 | `…/supply-chain-security.md` | 4 (SEC-SUPPLY); GAP-SUPPLY recorded, not invented |
| K038 | `…/logging-errors-and-abuse-resistance.md` | 7 (SEC-LOG, SEC-ERR, SEC-ABUSE, SEC-BIZ, SEC-INTEG) |
| K045 | `kb/03-standards/testing-and-quality-assurance.md` | 20 (QA-*) |
| K025 | `kb/02-lifecycle/independent-verification.md` | 6 (AI-VERIFY) |
| K062 | `kb/04-profiles/github-actions.md` | 5 (CICD-GHA). Replaces K060 in W2, per D-14 |
| K110 | `kb/08-references/external-standards-map.md` | — (reference) |

**K110 content:**
- Pinned versions with `verified_on`.
- OWASP Top 10:2025 categories.
- ASVS 5.0.0 chapters, taken from the v5.0.0 tag.
- The full **WSTG v4.2 test-ID list, from the v4.2 tag's `checklist/checklist.json`.** This was verified because `master` already uses different IDs (`INJT` instead of `INPV`, a new `SESS-10` JWT test).
- A rule → standard mapping. **This mapping is an analyst mapping (origin new) and needs your review.** *Approved 2026-11-17 (D-33), three rows corrected after CWE verification.*

**Results:**
- **79 new rules**, 145 in total, all draft.
- **131 of 207 concepts** are now mapped to rules.
- Every W2-domain concept is mapped except **C135** (Supabase profile, deferred per D-14).
- `kb_check.py` (with `.venv`): **11 pass, 0 fail.** `CHK-KB-VERSIONS-PINNED` is now implemented. A negative test confirmed it catches an unversioned "OWASP ASVS" reference and an empty version row.

**Deviations:**
- None from scope.
- Assessment checklists are written as "Assess …" rules. Requirement rules were written only where a source states the requirement (consolidation rule 6).

**Needs human approval:**

| Item | What needs approval |
|---|---|
| CICD-GHA-004 | `origin: new`: least-privilege workflow token permissions |
| CICD-GHA-002 note | Mechanism example (GitHub environment with required reviewers) |
| K110 | Rule → standard mapping |
| W2 rules | 79 rules in draft |

**Carried forward:**
- The OWASP Top 10 for LLM Applications edition is still unpinned (conflicting official pages).
- The OWASP Developer Guide has no version number.

### W3 — Playbook refactor (executed 2026-11-12, status: **written, awaiting review**)

| Artifact | Path | Replaces |
|---|---|---|
| K081 | `kb/05-playbooks/_playbook-skeleton.md` | Shared structure of all 13 sources |
| K070 | `…/project-discovery.md` | CL-01: core inventory + 6 extension blocks |
| K071 | `…/engineering-audit.md` | D03 + D12 |
| K072 | `…/security-audit-owasp-standards.md` | D08 |
| K073 | `…/security-testing-wstg.md` | D09 |
| K074 | `…/dead-code-and-wiring-audit.md` | D01 |
| K075 | `…/review-validation.md` | D04 |
| K076 | `…/requirements-to-qa-plan.md` | D07 |
| K077 | `…/project-planning.md` | D02 |
| K078 | `…/architecture-blueprint.md` | D11 |
| K079 | `…/ux-audit.md` | D13 |
| K080 | `…/framework-bootstrap.md` | D05 + D06 + D10 |

**Results:**
- Each playbook carries a `json skill` block that **validates against K096**.
- Each playbook cites rule IDs in a "Governing rules" table instead of restating them.
- Implementation is always handed off through GOV-AUTH-004. No playbook implements.

**New KB checks in `kb_check.py`:**
- `CHK-KB-SKILL-BLOCKS`: schema validity; cited rules and KB IDs resolve; skill and front-matter agree on depends_on and modes.
- `CHK-KB-NO-RESTATE`: no 10-word run of any rule statement appears in a playbook. **Blocking.**

`kb_check.py` result: **13 pass, 0 fail.**

**Defects found by the new checks during W3:**
1. K072 restated SEC-BASE-001's pinned-version list. It now references K110, avoiding drift when versions change.
2. K080 depended on K100, which is in the checks layer and below the playbook layer. It was moved to `related`.
3. The layer check was stricter than the architecture: references are cite-able leaves for layers 3–5 (§1.2). The checker was corrected.

**Unique-content retention** (`kb/tools/retention_check.py`): **58 of 58** sampled items from the duplicate-analysis unique-content lists are present in `kb/`.
- This is a phrase sample per item, **not exhaustive proof**. The human review of playbooks against their sources (§8 item 6) is still required.
- Ten items are planned for W4 documents that are not yet written:
  - local scripts and exit codes, CI quality gates, CI stage placement → K048;
  - dashboards → K047;
  - release record → K026;
  - design tokens → K043;
  - SonarQube for IDE and database-native tools → K111;
  - 8 template types → K051;
  - Definition of Done → K014 (gap);
  - Supabase profile → K060 (deferred).

**Exit criterion "unique-content checked off, no-restate green": met**, subject to the human review above.

### Review fixes for W1–W3 (2026-11-12)

The independent review found 92 findings (`w1-w3-independent-review.md`). All are resolved:

- **Decisions:** D-20 … D-31 (`decision-log.md`).
- **Method:** the generators were patched and `kb/` was regenerated, so the earlier hand edits and the new fixes stay consistent.
- **Result:** 154 rules; 74 catalogued artifacts (new K088 approval schema and K089 waiver schema); `kb_check.py` 13 pass / 0 fail; 53 fixtures (18 valid, 35 invalid) behave as intended; retention 58 / 58.
- **Pending your approval (origin new):** ~~GOV-EXC-002, GOV-EXC-005, GOV-EXC-006; the `task_type` values; the severity and priority definition wording~~ (approved 2026-11-17, D-32); ~~CICD-GHA-004; the K110 mapping~~ (approved 2026-11-17, D-33).

### W2b — Highest-impact gap authoring (executed 2026-11-17, status: **written, approved 2026-11-17 (D-34)**)

| Artifact | Path | Rules |
|---|---|---|
| K014 | `kb/01-governance/definition-of-done.md` | 6 (GOV-DOD): universal checklist + extra items per `task_type` |
| K024 | `kb/02-lifecycle/code-review.md` | 8 (CQ-REVIEW): PR contents, automation vs judgement, checklist, security pass, size, outcomes, agent-reviewer separation, stale approvals |
| K039 | `kb/03-standards/security/threat-modeling.md` | 8 (SEC-TM): triggers, artifact, STRIDE per element, dispositions, threat → requirement → test |
| K054 | `kb/03-standards/ai-llm-and-agent-security.md` | 13 (AI-LLMSEC): 10 for the harness itself, 3 for LLM features in target apps |

**Results:**
- **35 new rules**, all `origin: new`, `status: draft`; 189 rules in total. Concepts mapped: 136 / 207.
- Checklist items in K014 point to the rules that already require them instead of restating them (GOV-SSOT-001).
- K110 updated: OWASP Top 10 for LLM Applications pinned to **2026** (published 4 Aug 2026, verified in the project repository), resolving OUT-17a; Agentic Applications 2026 entries listed. The agentic entry titles come from a secondary source and are flagged for re-check.
- K032's index row for K039 updated. Catalog: K014, K024, K039, K054 → `written` (also in `gen_w1_data.py`, so a rebuild keeps them).
- `kb_check.py`: 12 pass, 0 fail. A full rebuild from the generators leaves `kb/` unchanged.

**Open items:**
- `task.schema.json` has no `dod` field yet (GOV-DOD-002 notes it as planned).
- K017 has no registry entry for the threat model artifact yet; K039 uses the D-08 default `docs/security/threat-model.md`.
- The handoff schema that AI-LLMSEC-007 relies on belongs to K053 (W4).
- Approval: all 35 rules, X1 and X2 approved 2026-11-17 (D-34); see `w2b-approval-pack.md`. **W2b exit criterion met.**

### W4 batch 1 — Standards the playbooks already route to (executed 2026-11-17, status: **written, approved 2026-11-17 (D-35)**)

| Artifact | Path | Rules |
|---|---|---|
| K053 | `kb/03-standards/ai-agent-conduct-and-orchestration.md` | 15 (AI-CONDUCT, AI-INSTR, AI-SKILL, AI-ORCH); 4 origin new (GAP-ORCH: ownership, escalation, context loading, retry) |
| K022 | `kb/02-lifecycle/planning-and-work-breakdown.md` | 11 (PLAN); D-18 sequencing now has its rule home (PLAN-003) |
| K031 | `kb/03-standards/code-quality-and-maintainability.md` | 11 (CQ-QUAL, CQ-DEAD); the dead-code method stays in K074 |
| K048 | `kb/03-standards/ci-cd-and-automation.md` | 9 (CICD-PIPE); platform-neutral, K062 is the GitHub implementation |
| K026 | `kb/02-lifecycle/release-deployment-and-rollback.md` | 6 (REL-DEPLOY); 3 origin new (GAP-REL) |
| K111 | `kb/08-references/tooling-catalog.md` | reference, no rules; unverified licences marked "not verified" |

**Method:** drafted by three parallel sessions from the source prompts; reviewed by reading all 52 statements and spot-checking five source claims (D10 §14 "should", D06 §5 auto-fix, D02 deadlines, D05 exit codes, D-06) and the one quoted price (OUT-16). All matched.

**Results:** 241 rules in total; concepts mapped 163 / 207; `kb_check.py` 12 pass, 0 fail. Catalog and `gen_w1_data.py` mark the six documents written.

**Retention items now homed:** local scripts and exit codes, CI quality gates, CI stage placement → K048; release record → K026; SonarQube for IDE and database-native tools → K111.

**Approval:** all 52 rules and K111 approved 2026-11-17 (D-35); see `w4-batch1-approval-pack.md`. Proposed follow-up edits to approved documents are listed in the pack.

**Remaining W4:** K020, K021, K023, K030, K040–K044, K046, K047, K049–K052, K055, K061.

### W4 batch 2 — Remaining standards (executed 2026-11-17, status: **written, approved 2026-11-17 (D-36)**)

17 documents, 94 rules (62 source, 3 decision, 29 new), drafted by six parallel sessions from the source prompts:
K020, K021, K023 (requirements, acceptance criteria, ADRs) · K030, K049, K052 (architecture, environments, cost) · K040, K055, K041 (API, backend, database) · K043, K044, K042 (UX/design system, accessibility, frontend) · K046, K047, K050 (performance, observability, privacy) · K051, K061 (documentation, profile template).

**Review:** every origin-new and decision rule read; five source claims spot-checked (D06 premature optimization, D11 USD, D02 principle 5, D05 §11 templates, D13 §1 appearance), all matched. A scan for vendor names in universal rules found four "for example" mentions. To reconcile them with D-14, GOV-PROF-004 was reworded to allow non-binding examples, so the approved SEC-SECRETS-003 does not conflict.

**Concept coverage (W4 exit criterion):** 197 / 207 mapped to rules; the other 10 are dispositioned to non-rule homes in `discovery/concept-dispositions.csv` (2 deferred: C135 → K060, C224 → K027). `kb_check.py` now validates that file. 0 concepts open.

**Retention items now homed:** dashboards → K047 (OBS-MON-004); design tokens → K043 (UX-DS-001); 8 template types → K051 (DOC-ENG-005).

**Results:** 335 rules in total; catalog and `gen_w1_data.py` mark all 17 documents written; `kb_check.py` 12 pass, 0 fail.

**Approval:** all 94 rules and the concept dispositions approved 2026-11-17 (D-36); see `w4-batch2-approval-pack.md`. **W4 exit criterion met.**

### Follow-ups to approved documents (2026-11-17, D-37)

Ten of the eleven proposed follow-up edits from the W4 packs were applied; the `adr_status` vocabulary is deferred to W7 with K098. Playbooks K071, K077, K078 and K079 now cite the W4 rules instead of paraphrasing the sources, and are frozen against regeneration. `kb_check.py`: 12 pass, 0 fail. Full rebuild reproduces `kb/`.

### W5 part 1 — Generated agent adapters (executed 2026-11-17, status: **approved 2026-11-17 (D-38)**)

| Artifact | Path | Purpose |
|---|---|---|
| Manifest | `kb/tools/adapters/manifest.json` | Which documents and rules go into AGENTS.md |
| Generator | `kb/tools/gen_adapters.py` | Standard library only; `--out DIR` writes or merges, `--check DIR` reports drift; `--kb-ref`, `--kb-path` describe where the KB lives |
| Reference output | `dist/adapters/AGENTS.md`, `dist/adapters/CLAUDE.md` | 315 + 10 lines |
| KB check | CHK-KB-ADAPTERS in `kb_check.py` | **Blocking**: fails when dist/adapters differs from a fresh generation, or when a selected rule is not approved |

**Design (D-06, AI-INSTR-001, AI-INSTR-002):**
- AGENTS.md is canonical and tool-neutral. It contains the K000 loading steps, an index of the 11 playbooks with their "when to use" text, and 57 approved rules quoted verbatim with IDs: K010 (21), K011 (11), K053 (15) and K054 Part A (10).
- CLAUDE.md is a thin adapter that imports AGENTS.md with Claude Code's `@AGENTS.md` import. Copilot and Cursor adapters stay deferred (D-06).
- Generated content sits between BEGIN/END markers. An existing file keeps everything outside the markers; a file without markers gets the block appended. This settles the merge question left open in AI-INSTR-002's Note.
- Determinism: no timestamps; the fingerprint is a hash of the generated content and the manifest.

**Verified:** all 57 rules present once and verbatim; re-running is idempotent; hand-written CLAUDE.md content kept; tampering inside the block detected and repaired; content after the block kept; a draft rule makes the generator refuse and the check fail; fresh output is byte-identical to `dist/adapters`. **W5 exit criterion "adapters regenerate deterministically from the KB": met** (approved D-38).

**Approved in D-38:**
- K054 Part A (AI-LLMSEC-001…010) is included although knowledge-architecture §7 names only K010, K011 and K053.
- The marker-based merge rule (fills AI-INSTR-002's open Note).

**Found during W5:** K080's `when_to_use` still says greenfield mode is "not runnable until the greenfield gap documents (K020, K021, K023, K039, K040) are approved (D-12)". All five were approved on 2026-11-17 (D-34, D-36), so the statement is stale. Updating it would enable greenfield mode and needs a decision.

**Remaining W5:** the harness-output checks in §6.2.

### W5 part 2 — Harness-output checks §6.2 (executed 2026-11-17, status: **built, report-only**)

| Artifact | Path |
|---|---|
| Checker | `kb/tools/check_outputs.py` (standard library; jsonschema optional) |
| Fixture projects | `kb/tools/output-fixtures/good`, `…/bad` (one planted violation per check; the fake secret is written to a temp folder at test time, never committed) |
| KB check | CHK-KB-OUTPUT-CHECKS in `kb_check.py` (blocking): the checker's self-test must pass |

All 12 §6.2 checks are implemented:

| Check | What it checks | Rule |
|---|---|---|
| CHK-SCHEMA-VALID | Every register record against its schema (needs jsonschema; N/A without) | GOV-VOC-001 |
| CHK-VOCAB-VALID | Enumerated fields, including control rows, use K013 values | GOV-VOC-001 |
| CHK-EVIDENCE-REQUIRED | CONFIRMED / VERIFIED_* need evidence; PASS rows need ≥ IMPLEMENTED_IN_CODE plus verification evidence; WARN for code/config paths that do not resolve | GOV-EVID-013, -016 |
| CHK-NA-JUSTIFIED | NOT_APPLICABLE has a justification | GOV-EVID-008 |
| CHK-TEST-CLAIM-BACKED | PASSED / FAILED / INCONCLUSIVE reference a run; BLOCKED names a blocker | GOV-EVID-006, GOV-TRC-005 |
| CHK-RTM-COMPLETE | Requirements link to existing test cases or a blocker | GOV-TRC-001 |
| CHK-TASK-COMPLETE | Tasks have acceptance criteria, affected files, tests and depends_on (type-aware) | PLAN-004 |
| CHK-FINDING-DISPOSITION | CONFIRMED / LIKELY findings link to existing tasks or a disposition | GOV-TRC-002 |
| CHK-APPROVAL-REF | Tasks past READY (not AUDIT) cite an existing, unexpired approval that lists them | GOV-AUTH-004 |
| CHK-DIFF-IN-SCOPE | Changed files ⊆ the task's affected files (WARN) | AI-ORCH-003 |
| CHK-NO-SECRETS-IN-OUTPUTS | Gitleaks on output folders (redacted), pattern fallback without it | GOV-PRIN-017 |
| CHK-VERIFIER-INDEPENDENT | Reviewer recorded and different from author; attestations not by the author | GOV-AUTH-011, AI-VERIFY-001 |

**Run on the W6 pilot outputs (67 records):** 6 pass, 0 fail, 0 warn, 6 n/a (no test cases, requirements, approvals or verified tasks in an audit-only run; no jsonschema). A first run showed 4 unresolved-evidence warnings that were the checker's own false positives (refs with notes or globs); the parser was fixed and the self-test re-run.

**Limitations:** CHK-VERIFIER-INDEPENDENT compares recorded identities only: the schemas have no session identity, so "different session" (CQ-REVIEW-007) is not machine-checkable yet. CHK-SCHEMA-VALID was not exercised here (jsonschema missing in WSL).

**W5 status:** both parts done (adapters D-38; output checks report-only). Moving checks to blocking is W7.

### W7 batch 1 — Gap documents, check catalog, first waiver (executed 2026-11-17, status: **approved (D-40)**)

- K027 incident response (6 rules, origin new); C224 is now mapped to rules, so its deferred disposition was removed (198 / 207 mapped, 9 dispositioned, 1 deferred: C135).
- K098 ADR template and the `adr_status` vocabulary (generated into `vocabularies.json` and `common.defs`; documented in K013).
- K100 check catalog: 17 KB, 12 output and 23 project checks with current and proposed modes.
- Gap register (`gap-register.md`): 15 closed, 9 partly open, 5 open.
- Proposed first waiver WVR-001 (Gitleaks false positive) and a clarifying Note on GOV-EXC-005.
- Approval: D-40. Seven output checks are blocking under `check_outputs.py --strict`; WVR-001 granted and referenced by `.gitleaksignore`; this repository scans clean. **W7 exit criterion (exceptions process exercised) met.** Gap selection still open.

### W7 batch 2 — Technical debt, supply chain, dependency updates (2026-11-17, **approved D-41**)

10 new rules: CQ-DEBT-001…004 (K031), SEC-SUPPLY-005…009 (K037), REL-DEPLOY-007 (K026). Gap register: 18 closed, 7 partly open, 4 open. **W7 exit criterion met** (exceptions exercised, D-40); K027 and K098 written; checks moved to blocking where the pilot supports it (K100). Open: the decision on the 4 remaining gaps.

### W8 — Archive sources (executed 2026-11-17)

The 13 prompts are in `archive/sources/`, byte-identical to the originals. **W8 exit criterion "hashes match `source-map.yaml`": met** (13 / 13), and now enforced on every KB check (CHK-KB-ARCHIVE-HASHES).

### §8 "How we prove nothing was lost": status

| # | Condition | Status | Evidence |
|---|---|---|---|
| 1 | Concept coverage | **Met** | 207 / 207: 198 mapped to rules, 9 dispositioned (1 deferred: C135 → K060). CHK-KB-CONCEPT-COVERAGE |
| 2 | Heading coverage | **Met at section level** | §3 maps every one of the 13 sources by section; `source-map.yaml` holds all 260 headings. A heading-by-heading check is not automated. |
| 3 | Unique-content checklists | **Met for the sample** | 58 / 58 sampled items present, now blocking (CHK-KB-RETENTION). A sample, not exhaustive proof. |
| 4 | Conflict closure | **Met** | 19 / 19 conflicts decided; every rule approved (353 / 353 after D-44) |
| 5 | Hash integrity | **Met** | 13 / 13 archived originals match (CHK-KB-ARCHIVE-HASHES) |
| 6 | Human review of playbooks against their sources | **Met** (D-43) | Reviewed and signed off by Karina Vargas Rios on 2026-11-17: 205 source sections, 186 Kept, 19 Changed, **0 Lost** (`playbook-review-pack.md`). Follow-ups approved and applied (D-44). |

**Roadmap status:** W0–W8 executed and all six §8 conditions met (item 6 by D-43). The consolidation is complete. The review follow-ups were approved and applied (D-44).
