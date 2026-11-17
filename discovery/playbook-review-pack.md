# Playbook Review Pack — consolidation-plan §8 item 6

**Prepared:** 2026-11-17 · **Reviewer:** Karina Vargas Rios (all 12 sections reviewed and signed off 2026-11-17) · **Purpose:** the one open "nothing was lost" condition. A person compares each playbook with the source prompts it came from.

Agents have already reviewed the playbooks (W1–W3 independent review) and the W6 pilot ran three of them. This review is different: **you** judge whether your prompts' intent survived, because you wrote them.

## How to review

For each playbook, open it next to its source prompt(s). The table lists every source section and where §3 of the consolidation plan says its content went. Tick one box per row:

| Verdict | Means |
|---|---|
| **Kept** | The instruction is present, in the playbook or in the cited rule/document, with the same meaning and strength |
| **Changed** | Present, but weaker, stronger or different in a way you did not intend: say how in Notes |
| **Lost** | Not present anywhere it should be: say what is missing |

Things worth watching for:
- **Strength.** A plain instruction in your prompt should be MUST; "should / consider" should be SHOULD (D-30). "Consider / inspect" lists became "Assess …" rules (D-25).
- **Moved, not lost.** Many targets are rules in standards (K0xx), not the playbook itself, because each rule has one home (GOV-SSOT-001). Follow the target.
- **Added content.** Anything not in your prompt should be `origin: new` and approved. You approved all such rules in D-32 to D-41.
- **Edits since generation.** The playbooks marked below were changed after the independent review; check them first.

Rows marked "Lost" or "Changed" go into a follow-up pack like the earlier waves.

## Review order and effort

| # | Playbook | Sources | Source lines | Sections to check | Why this position |
|---|---|---|---|---|---|
| 1 | [K080 Framework Bootstrap](../kb/05-playbooks/framework-bootstrap.md) | D05, D06, D10 | 1802 | 51 | Merges three sources; stages D–H were removed from the playbook by D-20. |
| 2 | [K071 Engineering Audit](../kb/05-playbooks/engineering-audit.md) | D03, D12 | 638 | 33 | Merges two near-duplicate sources (DUP-02). |
| 3 | [K077 Project Planning](../kb/05-playbooks/project-planning.md) | D02 | 359 | 13 | Procedure rewritten to cite rules instead of D02 text. |
| 4 | [K078 Architecture Blueprint](../kb/05-playbooks/architecture-blueprint.md) | D11 | 450 | 15 | Procedure rewritten to cite rules instead of D11 text. |
| 5 | [K079 UX Audit](../kb/05-playbooks/ux-audit.md) | D13 | 267 | 12 | Partly rewritten to cite UX rules; question lists kept. |
| 6 | [K075 Review Validation](../kb/05-playbooks/review-validation.md) | D04 | 256 | 12 | Validation method changed by the pilot. |
| 7 | [K070 Project Discovery](../kb/05-playbooks/project-discovery.md) | 13 sources (sections) | — | discovery sections | Built from the discovery sections of all 13 sources (CL-01), not from one source. |
| 8 | [K072 Security Audit (OWASP)](../kb/05-playbooks/security-audit-owasp-standards.md) | D08 | 315 | 19 | Kept separate from K073 (not a duplicate, NOT-DUP-01). |
| 9 | [K073 Security Testing (WSTG)](../kb/05-playbooks/security-testing-wstg.md) | D09 | 430 | 12 | Kept separate from K072. |
| 10 | [K074 Dead Code and Wiring Audit](../kb/05-playbooks/dead-code-and-wiring-audit.md) | D01 | 266 | 8 | Method kept in the playbook; principles moved to K031 (CQ-DEAD). |
| 11 | [K076 Requirements to QA Plan](../kb/05-playbooks/requirements-to-qa-plan.md) | D07 | 377 | 16 | QA standard content moved to K045. |
| 12 | [K081 Playbook Skeleton](../kb/05-playbooks/_playbook-skeleton.md) | shared structure of all 13 | — | structure only | Shared structure only; no source content of its own. |

**Total:** 191 section rows across 11 playbooks with whole-document sources, plus K070 (discovery sections of all 13 sources) and K081 (structure). The 13 prompts total 5160 lines.

---

## K080 — [Framework Bootstrap](../kb/05-playbooks/framework-bootstrap.md)

**Why review here:** Merges three sources; stages D–H were removed from the playbook by D-20.

**Edits since generation:**
- D-39: greenfield mode now runnable; outputs name K095 control assessments; owner-register rule in Outputs

### Source D05 — [MASTER PROMPT — BUILD A PROJECT-SPECIFIC GLOBAL ENGINEERING FRAMEWORK](../archive/sources/%23%20MASTER%20PROMPT%20%E2%80%94%20BUILD%20A%20PROJECT-S.txt) (606 lines, 19 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| §1 MISSION | K080, K017 (CF-09) | C021 | ☑ Kept ☐ Changed ☐ Lost |  |
| §2 NON-NEGOTIABLE PRINCIPLES 1–12 | K010, K011, K012 | C001, C009, C012, C016, C023, C025, C030 | ☐ Kept ☑ Changed ☐ Lost | From review: principle 7 "automation first" is no longer a principle (spread over CICD-PIPE-001/002/004); principle 9 "test before refactoring" binds only during bootstrap (K080 prohibition, D-18), not as a universal rule. |
| §3 PHASE 1 — COMPLETE PROJECT DISCOVERY | K070 | C070, C072 | ☐ Kept ☑ Changed ☐ Lost | From review: separate project-inventory.md merged into the discovery report (D-08); "do not assume a dependency, feature, endpoint… is used just because it exists" is not stated in K070 (nearest: GOV-EVID-003, CQ-DEAD-001). |
| §4 PHASE 2 — DESIGN THE ENGINEERING FRAMEWORK (22 standards + schema) | K097, K080, K014 (gap) | C059, C063 | ☑ Kept ☐ Changed ☐ Lost |  |
| §5 PHASE 3 — TECHNOLOGY-SPECIFIC PROFILES | K061 | C089 | ☑ Kept ☐ Changed ☐ Lost |  |
| §6 PHASE 4 — CODE QUALITY AND AUTOMATION | K048, K111, K052 | C232, C017 | ☐ Kept ☑ Changed ☐ Lost | From review: tooling catalog K111 has no candidates for 6 of the 14 tool categories (unit/integration/E2E test frameworks, performance testing, accessibility testing, code coverage, build validation); the rules still require evaluating them. |
| §7 PHASE 5 — SECURITY ENGINEERING | K032–K038 | C116–C126 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 PHASE 6 — DATABASE AND PERFORMANCE ENGINEERING | K041, K046, K030 | C081, C210, C211 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 PHASE 7 — TESTING AND QUALITY ASSURANCE | K045, K016 | C058, C191 | ☐ Kept ☑ Changed ☐ Lost | From review: the five implementation states map to work_status (D-03b), but "partially implemented" has no status of its own (falls under IN_PROGRESS, or the PARTIAL verdict for controls). |
| §10 PHASE 8 — AI AGENT INSTRUCTIONS AND SKILLS | K053, K096 (CF-06, CF-07) | C060, C260, C263 | ☑ Kept ☐ Changed ☐ Lost |  |
| §11 PHASE 9 — TRACKING AND GOVERNANCE | K051, K091, K099, K014 | C057, C290, C291 | ☑ Kept ☐ Changed ☐ Lost | Follow-up (KB staleness, not a loss): DOC-ENG-005 still says "K098 (planned)"; K098 was written in W7. |
| §12 PHASE 10 — REPOSITORY AND DOCUMENTATION STRUCTURE | K051, K017 (CF-08) | C021, C280 | ☑ Kept ☐ Changed ☐ Lost |  |
| §13 PHASE 11 — STRICT ENFORCEMENT | K013, K015, K048 | C061, C062, C233 | ☑ Kept ☐ Changed ☐ Lost |  |
| §14 PHASE 12 — IMPLEMENTATION ROADMAP | K013 (CF-01), K091, K080 | C049 | ☑ Kept ☐ Changed ☐ Lost |  |
| §15 EXECUTION RULES (Stages A–H) | K011, K080 | C025 | ☑ Kept ☐ Changed ☐ Lost | Follow-up (KB staleness, not a loss): K080 stage D still says AGENTS.md is generated "from K010, K011 and K053"; since D-38 it is generated by gen_adapters.py and also includes K054 Part A. |
| §16 FINAL DELIVERABLES; FINAL OBJECTIVE | K080, K099, K010 | — | ☑ Kept ☐ Changed ☐ Lost |  |

### Source D06 — [MASTER PROMPT — GLOBAL ENGINEERING FRAMEWORK](../archive/sources/%23%20MASTER%20PROMPT%20%E2%80%94%20GLOBAL%20ENGINEERIN.txt) (530 lines, 18 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| §1 ROLE AND OBJECTIVE (critical rule) | K080, K010, K011 (CF-12) | C009 | ☑ Kept ☐ Changed ☐ Lost |  |
| §2 NON-NEGOTIABLE ENGINEERING PRINCIPLES + external standards | K010, K110 | C028 | ☐ Kept ☑ Changed ☐ Lost | From review: "Secure SDLC" maps to nothing (OUT-10 framework choice never decided); OWASP Secure Coding Practices replaced by the OWASP Developer Guide (D-29); OWASP Top 10 / ASVS pinned to 2025 / 5.0.0 (D-17). |
| §3 PHASE 1 — PROJECT DISCOVERY (15-section report) | K070, K099 | C070, C075 | ☑ Kept ☐ Changed ☐ Lost |  |
| §4 PHASE 2 — ENGINEERING STANDARDS (9 files, agent files) | K051, K053, K017 | C021, C260 | ☑ Kept ☐ Changed ☐ Lost |  |
| §5 PHASE 3 — CODE QUALITY | K031, K111 (CF-15) | C091–C095 | ☑ Kept ☐ Changed ☐ Lost |  |
| §6 PHASE 4 — SECURITY ENGINEERING (incl. Supabase block) | K032–K038, K060, K090 | C120, C125, C131, C135, C136, C141 | ☐ Kept ☑ Changed ☐ Lost | From review: Supabase block only partly kept (RLS, policies/roles, SECURITY DEFINER in SEC-AUTHZ-006; service-role keys in SEC-SECRETS-002); Edge Function auth, storage bucket policies and database grants have no home while K060 is deferred; D-14 says the content is "kept verbatim in the consolidation backlog" but no backlog file exists. |
| §7 PHASE 5 — AUTOMATED TESTING | K045 | C192–C194 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 PHASE 6 — CI/CD AND AUTOMATION | K048, K026 | C230, C234 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 PHASE 7 — PERFORMANCE ENGINEERING | K046 | C210, C211 | ☑ Kept ☐ Changed ☐ Lost |  |
| §10 PHASE 8 — MONITORING AND OBSERVABILITY | K047, K111 | C220–C223 | ☑ Kept ☐ Changed ☐ Lost |  |
| §11 PHASE 9 — ENGINEERING TRACKING | K091, K013 (CF-03) | C050, C292 | ☑ Kept ☐ Changed ☐ Lost |  |
| §12 PHASE 10 — AI ENGINEERING WORKFLOW | K053 | C261, C262 | ☑ Kept ☐ Changed ☐ Lost |  |
| §13 IMPLEMENTATION EXECUTION RULES (12-step loop) | K080, K011, K010 | C015 | ☑ Kept ☐ Changed ☐ Lost |  |
| §14 REQUIRED REPORTING FORMAT | K095, K099 (CF-04) | C040, C055, C056 | ☑ Kept ☐ Changed ☐ Lost |  |
| §15 FIRST ACTION — DISCOVERY ONLY | K011 (CF-10), K080 | C010 | ☑ Kept ☐ Changed ☐ Lost |  |
| FINAL OBJECTIVE | K080 | — | ☑ Kept ☐ Changed ☐ Lost |  |

### Source D10 — [UNIVERSAL ENGINEERING EXCELLENCE FRAMEWORK](../archive/sources/%23%20UNIVERSAL%20ENGINEERING%20EXCELLENCE.txt) (666 lines, 20 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| Preamble | K080 | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §1 PROJECT DISCOVERY AND TECHNICAL ASSESSMENT | K070, K012 | C006, C072 | ☑ Kept ☐ Changed ☐ Lost |  |
| §2 SOFTWARE ARCHITECTURE AND SYSTEM DESIGN | K030, K023 | C080, C081, C023 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 CODE QUALITY AND ENGINEERING STANDARDS | K031, K048 | C090, C093 | ☐ Kept ☑ Changed ☐ Lost | From review: licence auditing and duplication/complexity metrics have no candidate tool in K111 (rules SEC-SUPPLY-004 and CQ-QUAL-003 exist, tool list does not). |
| §4 AUTOMATION AND CI/CD (A–D) | K048 | C231 | ☑ Kept ☐ Changed ☐ Lost |  |
| §5 SECURITY ENGINEERING — DEVSECOPS | K032–K038, K050 | C150 | ☐ Kept ☑ Changed ☐ Lost | From review: the finding schema has no "status" field; a finding’s status is only derivable from its linked task, disposition note or validation status (GOV-TRC-002). |
| §6 DATABASE ENGINEERING | K041 | C170, C171 | ☑ Kept ☐ Changed ☐ Lost |  |
| §7 PERFORMANCE ENGINEERING | K046 | C210, C212 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 FRONTEND, UX/UI AND DESIGN SYSTEM | K043, K042, K044 | C183, C187 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 TESTING AND QUALITY ASSURANCE | K045 (CF-16) | C195, C196, C205 | ☐ Kept ☑ Changed ☐ Lost | From review: "define coverage expectations" is still undefined (left open by D-26; GAP-TEST partly open). Regression test per fix became MUST by D-16. |
| §10 AI ENGINEERING SKILLS AND DEVELOPMENT STANDARDS | K053, K096 (CF-07) | C263 | ☑ Kept ☐ Changed ☐ Lost |  |
| §11 PROJECT TRACKING AND TRACEABILITY | K016, K013 (CF-03), K051 | C058, C290 | ☑ Kept ☐ Changed ☐ Lost |  |
| §12 DOCUMENTATION AND KNOWLEDGE MANAGEMENT | K051 (CF-08) | C280, C281 | ☐ Kept ☑ Changed ☐ Lost | From review: the 12-folder docs/ structure was replaced by the 6-folder D-08 layout; performance, database, deployment, operations, requirements and reports have no folders of their own. |
| §13 OBSERVABILITY AND OPERATIONS | K047, K027 | C222, C224 | ☑ Kept ☐ Changed ☐ Lost |  |
| §14 DEPLOYMENT AND RELEASE ENGINEERING | K026 | C240–C242 | ☑ Kept ☐ Changed ☐ Lost |  |
| §15 IMPLEMENTATION ROADMAP | K080 (CF-18) | C279 | ☑ Kept ☐ Changed ☐ Lost |  |
| §16 ENGINEERING RULES — NON-NEGOTIABLE (incl. greenfield) | K010, K011 (CF-12) | C001–C016 | ☑ Kept ☐ Changed ☐ Lost |  |
| §17 REQUIRED FINAL DELIVERABLES | K080, K099, K052 | C253 | ☑ Kept ☐ Changed ☐ Lost |  |
| §18 EXECUTION INSTRUCTIONS (A–J) | K011, K080 | C010 | ☑ Kept ☐ Changed ☐ Lost |  |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): Stages A-H; applicability classes; exception expiry; tech profiles; no mocks; progress vs verification separate; 15-section discovery report; implementation report; AGENTS.md generation; Supabase block (K060 deferred); A-J presentation; 12 phases as INFO; greenfield rule; regression test per bug.

**Overall for K080:** ☐ Accept ☑ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 51 sections, 41 Kept, 10 Changed, 0 Lost. Follow-ups: the 10 Changed rows above, plus two staleness fixes (DOC-ENG-005 "K098 (planned)"; K080 stage D AGENTS.md sources).

---

## K071 — [Engineering Audit](../kb/05-playbooks/engineering-audit.md)

**Why review here:** Merges two near-duplicate sources (DUP-02).

**Edits since generation:**
- D-37: tool list replaced by a pointer to K111
- D-39: owner-register rule in Outputs; ASVS/WSTG references step; SEC-BASE-006 added

### Source D03 — [MASTER PROMPT — UNIVERSAL CODE QUALITY, SECURITY & ENGINEERING AUDIT](../archive/sources/UNIVERSAL%20CODE%20QUALITY%2C%20SECURITY%20%26%20ENGINEERING%20AUDIT.txt) (373 lines, 27 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| Role | K071 | — | ☑ Kept ☐ Changed ☐ Lost | The "not a code generator" wording is not kept as such; its meaning is (K071 purpose: independent, read-only; GOV-AUTH-001). |
| §1 Critical Rules 1–12 | K010, K011, K052 | C001–C017 | ☑ Kept ☐ Changed ☐ Lost |  |
| §2 Phase 1 — Project Discovery | K070 | C070 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 Phase 2 — Security Audit (application) | K033, K034, K035, K032 | C116–C124 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 … API security | K040, K038 | C130, C161 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 … Database security | K034, K041 | C134 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 … Secrets and configuration | K036 | C125 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 … Infrastructure and deployment | K049, K032 | C124, C145 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 closing paragraph (Top 10 / API / ASVS; N/A rule) | K110, K012 | C019, C110–C112 | ☑ Kept ☐ Changed ☐ Lost | Standard versions now pinned (K110, D-17). |
| §4 Phase 3 — Code Quality and Architecture | K031, K030 | C090, C082 | ☑ Kept ☐ Changed ☐ Lost | "Consistent validation and error handling" is no longer a separate principle; area A keeps "missing error handling". |
| §5 Phase 4 — Performance and Reliability | K046, K055 | C212, C213 | ☑ Kept ☐ Changed ☐ Lost |  |
| §6 Phase 5 — Testing and QA | K045 | C190, C191 | ☑ Kept ☐ Changed ☐ Lost |  |
| §7 Phase 6 — Developer Experience and Automation | K048, K111 | C142, C236 | ☑ Kept ☐ Changed ☐ Lost | Tools moved to the K111 catalog with licence and cost status. |
| §8 Phase 7 — Evidence and Findings | K012, K013, K090 | C043, C053 | ☑ Kept ☐ Changed ☐ Lost | Finding schema: "Category" became domain; confidence adds INCONCLUSIVE. |
| §9 Phase 8 — Prioritized Remediation Plan | K091, K071 (CF-18) | C054 | ☑ Kept ☐ Changed ☐ Lost | Size Small/Medium/Large became complexity LOW/MEDIUM/HIGH. |
| §10 Required Deliverables A–H | K071, K099 | — | ☐ Kept ☑ Changed ☐ Lost | The 8 separate documents (A–H) became one T2 audit report (12 sections covering A–H) plus findings and tasks registers; content kept, format changed. Path conventions via GOV-SSOT-002, DOC-ENG-001. |
| §11 Final Audit Summary | K099 | C139 | ☑ Kept ☐ Changed ☐ Lost | Confidence split is now Confirmed/Likely/Unverified. |
| Execution Instructions | K011, K071 | C010, C026 | ☑ Kept ☐ Changed ☐ Lost | Closing line "not a generic checklist" not kept as text; meaning carried by the evidence rules. Defect found during review: the D-39 SEC-BASE-006 governing-rule row sits inside K071 Outputs table (engineering-audit.md:122) and breaks it. |

### Source D12 — [UNIVERSAL PROJECT AUDIT & ENGINEERING IMPROVEMENT PROMPT](../archive/sources/%23%20UNIVERSAL%20PROJECT%20AUDIT%20%26%20ENGINEE.txt) (265 lines, 19 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| ROLE; §1 PRIMARY OBJECTIVE | K071 | — | ☑ Kept ☐ Changed ☐ Lost | The five role titles are not kept as a list; all 12 review areas map into areas A–G. |
| §2 DISCOVERY FIRST | K070, K010 | C001, C002 | ☑ Kept ☐ Changed ☐ Lost | "Partially implemented" has no work status (same follow-up as K080 D05 §9). |
| §3 A Architecture and Code Quality | K030, K031 | C090 | ☑ Kept ☐ Changed ☐ Lost | Logging sits in K038, input validation in area B. |
| §3 B Security | K032–K038 | — | ☑ Kept ☐ Changed ☐ Lost | Area B points to K032–K038 instead of listing the 13 items (CHK-KB-NO-RESTATE). |
| §3 C Database and Data Integrity | K041 | C172 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 D Functionality and Business Logic | K071, K038, K045 | C129 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 E Performance and Reliability | K046, K055 | C212 | ☑ Kept ☐ Changed ☐ Lost | Monitoring and error reporting moved to area G. |
| §3 F Testing and QA | K045 | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 G Infrastructure and DevOps | K049, K048 | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §4 EVIDENCE AND VERIFICATION RULES | K012, K013 (CF-02) | C041, C042 | ☐ Kept ☑ Changed ☐ Lost | The 8 classifications became two fields: verdict (PASS/FAIL/PARTIAL/NOT_VERIFIED/UNVERIFIABLE/NOT_APPLICABLE) and evidence_level (DOCUMENTED/CONFIGURED/IMPLEMENTED_IN_CODE/VERIFIED_*); CONFIRMED = PASS + environment (CF-02, D-23). Synonym table maps old terms. 6 environments kept. |
| §5 FINDINGS AND PRIORITIZATION | K090 | C020, C053 | ☐ Kept ☑ Changed ☐ Lost | Finding schema has no dependencies/prerequisites or implementation-status field; both reach the finding only via linked tasks (task_ids → depends_on, work_status) or disposition_note. Same gap as K080 D10 §5. |
| §6 REPORT FORMAT | K095, K099, K051 (CF-04) | C055, C282 | ☑ Kept ☐ Changed ☐ Lost | Example 4-column table replaced by K095 control-assessment rows (T2 §4). |
| §7 IMPLEMENTATION RULES | K011, K010 | C031 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 FINAL DELIVERABLES | K071, K051 | C283 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 FINAL QUALITY CHECK; FINAL PRINCIPLE | K071, K010 | — | ☑ Kept ☐ Changed ☐ Lost | K071 completion criteria omit "existing functionality has not been changed"; enforced by read-only GOV-AUTH-001. |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): vibe-coded scope; exact command when check impossible; 7 remediation groups; business logic area D; files reviewed; closing principle; evidence ladder; do not overwrite user changes.

**Overall for K071:** ☑ Accept ☐ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 33 sections, 30 Kept, 3 Changed, 0 Lost. Changed rows (D03 §10, D12 §4, D12 §5) accepted as they are. Defect logged separately: misplaced SEC-BASE-006 row in the K071 Outputs table (engineering-audit.md:122). 

---

## K077 — [Project Planning](../kb/05-playbooks/project-planning.md)

**Why review here:** Procedure rewritten to cite rules instead of D02 text.

**Edits since generation:**
- D-37: steps 1–10 now cite PLAN-001…011, REQ-ENG-001…004, AI-ORCH-001/002/007
- D-39: owner-register rule in Outputs

### Source D02 — [UNIVERSAL PROJECT PLANNING & EXECUTION STRATEGY](../archive/sources/PROJECT%20PLANNING.txt) (359 lines, 26 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| ROLE; §1 UNDERSTAND THE PROJECT | K077, K010 | C270, C004 | ☑ Kept ☐ Changed ☐ Lost | The 5 role titles are not kept as a list. |
| §2 ANALYZE REQUIREMENTS | K020, K093 | C271, C272, C005 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 IDENTIFY PROJECT WORKSTREAMS | K022 (examples INFO) | C273 | ☑ Kept ☐ Changed ☐ Lost |  |
| §4 DEFINE PRIORITIES | K013 (CF-01), K022 | C049, C274 | ☑ Kept ☐ Changed ☐ Lost | P0–P3 definitions merged with D04/D09/D01 (CF-01); P0 adds data loss and exposed secrets. |
| §5 BREAK DOWN WORK INTO ACTIONABLE TASKS | K091, K022 | C054, C265 | ☑ Kept ☐ Changed ☐ Lost | "Estimated effort: complexity and time" became complexity + effort, never in time units (GOV-VOC-004). |
| §6 PLAN DELEGATION AND PARALLEL EXECUTION | K053, K022 | C264 | ☑ Kept ☐ Changed ☐ Lost |  |
| §7 IDENTIFY EVERYTHING NEEDED | K022, K010 | C275, C027 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 IDENTIFY RISKS | K022 | C276 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 DEFINE MILESTONES | K022 | C277 | ☑ Kept ☐ Changed ☐ Lost |  |
| §10 DEFINE PROJECT TRACKING | K013 (CF-03), K016 | C050 | ☑ Kept ☐ Changed ☐ Lost | DONE also requires accepted_by (GOV-VOC-005). |
| §11 REQUIRED PLANNING DELIVERABLES | K077, K051 (CF-08) | C278 | ☑ Kept ☐ Changed ☐ Lost | Default paths follow D-08 (registers under docs/registers/). |
| §12 FINAL REPORT A–K | K099, K077 | — | ☑ Kept ☐ Changed ☐ Lost | Defect: D-37 inserted 18 governing-rule rows between sections D and E of the A–K table (project-planning.md:134); same bug in K071, K078, K079. |
| OPERATING PRINCIPLES 1–13 | K010, K020 | C001, C002, C009, C016 | ☑ Kept ☐ Changed ☐ Lost |  |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): 8 understanding questions; delegation categories; readiness register; no invented dates; report A-K + first 5-10 tasks.

**Overall for K077:** ☐ Accept ☑ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 13 sections, 13 Kept, 0 Changed, 0 Lost. Follow-up: fix the governing-rule rows that D-37 inserted into the A–K final-report table (project-planning.md:134), together with the same defect in K071, K078 and K079, and add a check that catches rule rows outside the Governing rules table. 

---

## K078 — [Architecture Blueprint](../kb/05-playbooks/architecture-blueprint.md)

**Why review here:** Procedure rewritten to cite rules instead of D11 text.

**Edits since generation:**
- D-37: steps 2–9 now cite ARC-DES, CICD-PIPE, REL-DEPLOY, INF-ENV, INF-COST, SEC-TM-001
- D-39: owner-register rule; K048 and K026 added to Required context

### Source D11 — [UNIVERSAL MASTER PROMPT — SYSTEM ARCHITECTURE … COSTS & DEVOPS](../archive/sources/%23%20UNIVERSAL%20MASTER%20PROMPT%20%E2%80%94%20SYSTEM.txt) (450 lines, 16 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| ROLE | K078 | — | ☑ Kept ☐ Changed ☐ Lost | The six role titles are not kept as a list. |
| §1 DISCOVER THE EXISTING PROJECT (provenance classes) | K070, K013 | C046 | ☑ Kept ☐ Changed ☐ Lost |  |
| §2 COMPLETE SYSTEM ARCHITECTURE DIAGRAM | K030, K078 | C084 | ☑ Kept ☐ Changed ☐ Lost | The 13 component types are no longer listed; ARC-DES-004 keeps the 9 attributes. |
| §3 DATA FLOW AND INTEGRATION DIAGRAMS | K030 | C085 | ☑ Kept ☐ Changed ☐ Lost | The 13 flow types are no longer listed; ARC-DES-005 keeps the rest. |
| §4 DEVELOPMENT, CI/CD AND DEPLOYMENT ARCHITECTURE | K048, K026 | C235, C237 | ☑ Kept ☐ Changed ☐ Lost | The 14 stages are grouped into 6 phases in the same order (CICD-PIPE-007). |
| §5 ENVIRONMENT AND SECRETS MANAGEMENT | K036, K049, profile (CF-14) | C146, C147 | ☐ Kept ☑ Changed ☐ Lost | The 10 Doppler-specific points (project/environment structure, secret references, local developer access, CI auth, staging and production integration, rotation, access control, auditability, leak prevention) were removed from K078 in D-37; SEC-SECRETS-003 keeps 5 generic capabilities, and the Doppler profile (CF-14, C147) is not scheduled. |
| §6 PROVIDER AND TECHNOLOGY INVENTORY | K052 | C250 | ☑ Kept ☐ Changed ☐ Lost |  |
| §7 PROVIDER PRICING AND COST ANALYSIS | K052 | C251–C253 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 SECURITY AND INFRASTRUCTURE ARCHITECTURE | K039, K032, K049 | C144 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 ARCHITECTURE EVALUATION AND OPTIMIZATION | K030 | C086, C087 | ☑ Kept ☐ Changed ☐ Lost |  |
| §10 REQUIRED VISUAL DELIVERABLES | K078, K030 | C083, C088 | ☑ Kept ☐ Changed ☐ Lost | SVG/PNG are exports of the editable source only (ARC-DES-007). |
| §11 REQUIRED DOCUMENTATION | K078, K051 (CF-08) | — | ☐ Kept ☑ Changed ☐ Lost | Per D-08: architecture-decisions.md became the ADR folder; implementation-roadmap.md and risks-and-recommendations.md are link stubs to the registers. |
| §12 IMPLEMENTATION ROADMAP | K091, K078 (CF-03) | — | ☐ Kept ☑ Changed ☐ Lost | The 8-step priority order (security, reliability, environment isolation, CI/CD, testing, monitoring, cost, scale) was replaced by D-18 dependency order (ties: security P0, test baseline, CI gates); not kept even as an INFO example. |
| §13 EXECUTION RULES | K010, K011, K052 | C008, C251 | ☑ Kept ☐ Changed ☐ Lost |  |
| §14 FINAL EXPECTATION (SSOT) | K017 (CF-09), K078 | C021 | ☑ Kept ☐ Changed ☐ Lost |  |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): 8 diagrams; cost scenarios A-E; provenance classes; SDLC flow; env isolation.

**Overall for K078:** ☐ Accept ☑ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 15 sections, 12 Kept, 3 Changed, 0 Lost. Follow-ups: the 3 Changed rows above (§5 Doppler checklist, §11 docs layout, §12 priority order), and the 18 governing-rule rows misplaced in the Outputs table (same defect as K071, K077, K079). 

---

## K079 — [UX Audit](../kb/05-playbooks/ux-audit.md)

**Why review here:** Partly rewritten to cite UX rules; question lists kept.

**Edits since generation:**
- D-37: accessibility, responsive, component and findings steps cite UX rules
- D-39: owner-register rule in Outputs

### Source D13 — [UNIVERSAL UX/UI & USER EXPERIENCE AUDIT AND IMPROVEMENT PROMPT](../archive/sources/%23%20UNIVERSAL%20UXUI%20%26%20USER%20EXPERIENCE.txt) (267 lines, 21 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| §1 ROLE (core principle) | K079, K043 | — | ☑ Kept ☐ Changed ☐ Lost | The seven role titles are not kept as a list. |
| §2 OBJECTIVE | K043 | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 DISCOVERY FIRST | K070 (UX ext.), K079 | C187 | ☑ Kept ☐ Changed ☐ Lost |  |
| §4 REVIEW EVERY INTERFACE (Usability … Workflow Efficiency) | K043, K044 | C180, C181, C182 | ☑ Kept ☐ Changed ☐ Lost | Accessibility and responsive cite UX-A11Y-001 and UX-UI-003 instead of repeating them. |
| §5 THINK BEYOND THE EXISTING IMPLEMENTATION | K079 (INFO examples), K043 | C184 | ☑ Kept ☐ Changed ☐ Lost |  |
| §6 COMPONENT AND DESIGN SYSTEM REVIEW | K043 | C183 | ☑ Kept ☐ Changed ☐ Lost |  |
| §7 REQUIRED FINDINGS FORMAT | K090 (UX ext.) | C185 | ☑ Kept ☐ Changed ☐ Lost | Priority and complexity sit on the K091 task; the finding carries severity (UX-UI-007, GOV-VOC-002). |
| §8 PRIORITIZATION | K013 (CF-01) | C049 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 IMPROVEMENT PROPOSALS | K079 | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §10 IMPLEMENTATION RULES | K011, K043, K053 | C188 | ☑ Kept ☐ Changed ☐ Lost |  |
| §11 EXECUTION PHASES | K079, K011 | C025 | ☑ Kept ☐ Changed ☐ Lost | Phases 7–8 are later gated stages (GOV-AUTH-004, UX-UI-009). |
| §12 FINAL EXPECTATIONS | K043, K079 | C186 | ☑ Kept ☐ Changed ☐ Lost | Defect (not a source loss): 11 UX rule rows sit in the Outputs table instead of Governing rules (logged under K077). |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): core principle; think-beyond (INFO); proposal format; component review list; WCAG 2.2 AA.

**Overall for K079:** ☐ Accept ☑ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 12 sections, 12 Kept, 0 Changed, 0 Lost. Follow-up: move the 11 UX rule rows from the Outputs table to Governing rules (same defect as K071, K077, K078). 

---

## K075 — [Review Validation](../kb/05-playbooks/review-validation.md)

**Why review here:** Validation method changed by the pilot.

**Edits since generation:**
- D-39: reuse of a same-revision discovery report; in-place validation of reviewed records; control-row scope; trace links declared

### Source D04 — [Independent Code Review Validation & Implementation Planning](../archive/sources/%23%20Independent%20Code%20Review%20Validatio.txt) (256 lines, 15 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| ROLE | K075, K025 | C266 | ☑ Kept ☐ Changed ☐ Lost | The role titles are not kept as a list. |
| §1 PROJECT DISCOVERY | K070 | C070 | ☑ Kept ☐ Changed ☐ Lost | D-39: a same-revision discovery report is reused, with relied-on facts re-verified. |
| §2 REVIEW DOCUMENT ANALYSIS | K075 | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 INDEPENDENT CODE VALIDATION + Validation status | K025, K013, K031 (CF-13) | C044, C102 | ☑ Kept ☐ Changed ☐ Lost | D-39: existing register records are validated and updated in place; unrelated control rows listed as not re-validated. |
| §4 IDENTIFY MISSING ISSUES | K075, K090 | C003 | ☑ Kept ☐ Changed ☐ Lost |  |
| §5 ROOT CAUSE AND SOLUTION ANALYSIS | K090, K091 | C053 | ☑ Kept ☐ Changed ☐ Lost |  |
| §6 PRIORITIZATION | K013 (CF-01) | C049 | ☑ Kept ☐ Changed ☐ Lost |  |
| §7 IMPLEMENTATION ROADMAP (task table) | K091, K022 | C054, C265 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 REQUIRED DOCUMENTATION (15 sections + traceability matrix) | K075, K016, K099 | C058 | ☑ Kept ☐ Changed ☐ Lost | Path docs/review/ became docs/reviews/ (D-08). |
| §9 SCOPE AND EXCLUSIONS (placeholders) | K075 (parameters), K010 | C032 | ☑ Kept ☐ Changed ☐ Lost | Placeholders became playbook parameters. |
| §10 EXECUTION RULES | K011, K010 | C010, C002 | ☑ Kept ☐ Changed ☐ Lost | "Only the Markdown plan" widened: findings and tasks are also written to the registers (D-21, D-39). |
| §11 FINAL VERIFICATION; FINAL OBJECTIVE | K075 | — | ☑ Kept ☐ Changed ☐ Lost |  |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): 4 parameters; 8 validation questions; 15-section report; validation statuses.

**Overall for K075:** ☑ Accept ☐ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 12 sections, 12 Kept, 0 Changed, 0 Lost. No follow-ups. 

---

## K070 — [Project Discovery](../kb/05-playbooks/project-discovery.md)

**Why review here:** Built from the discovery sections of all 13 sources (CL-01), not from one source.

**Edits since generation:**
- D-39: owner-register rule in Outputs

**Sources:** the discovery sections of all 13 prompts (D01 §2, D02 §1, D03 §2, D04 §1, D05 §3, D06 §3, D07 §1, D08 §5 Phase 1, D09 §2, D10 §1, D11 §1, D12 §2, D13 §3), merged as checklist CL-01 in `duplicate-analysis.md`. Check that the core inventory plus the seven extension blocks cover each source's discovery section.

| Source discovery section | Verdict | Notes |
|---|---|---|
| [D01](../archive/sources/DEAD%20CODE%20%26%20UNWIRED%20FUNCTIONALITY%20AUDIT.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | The scope list lives word for word in K074 Scope, not in K070. |
| [D02](../archive/sources/PROJECT%20PLANNING.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K077 (planning extension, PLAN-001). |
| [D03](../archive/sources/UNIVERSAL%20CODE%20QUALITY%2C%20SECURITY%20%26%20ENGINEERING%20AUDIT.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K071. |
| [D04](../archive/sources/%23%20Independent%20Code%20Review%20Validatio.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K075 (review extension). |
| [D05](../archive/sources/%23%20MASTER%20PROMPT%20%E2%80%94%20BUILD%20A%20PROJECT-S.txt) discovery section | ☐ Kept ☑ Changed ☐ Lost | Same as K080 D05 §3: project-inventory.md merged into the discovery report (D-08); "do not assume used just because it exists" not stated as such. |
| [D06](../archive/sources/%23%20MASTER%20PROMPT%20%E2%80%94%20GLOBAL%20ENGINEERIN.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K080. |
| [D07](../archive/sources/%23%20MASTER%20PROMPT%20%E2%80%94%20REQUIREMENTS%20TO%20C.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Requirements part lives in K076 step 1, REQ-ENG-001/003, GOV-TRC-004, GOV-EVID-003. |
| [D08](../archive/sources/%23%20ROLE%20Senior%20Application%20Security.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Core inventory plus security extension. |
| [D09](../archive/sources/%23%20ROLE%20Senior%20Application%20Security%202.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Security extension keeps the 12 file types; "present ≠ active" is GOV-EVID-005; report path docs/security/wstg/ (D-08). |
| [D10](../archive/sources/%23%20UNIVERSAL%20ENGINEERING%20EXCELLENCE.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K080 (framework extension). |
| [D11](../archive/sources/%23%20UNIVERSAL%20MASTER%20PROMPT%20%E2%80%94%20SYSTEM.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K078 (architecture extension). |
| [D12](../archive/sources/%23%20UNIVERSAL%20PROJECT%20AUDIT%20%26%20ENGINEE.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K071 (audit extension). |
| [D13](../archive/sources/%23%20UNIVERSAL%20UXUI%20%26%20USER%20EXPERIENCE.txt) discovery section | ☑ Kept ☐ Changed ☐ Lost | Kept under K079 (ux extension). |

**Overall for K070:** ☑ Accept ☐ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 13 discovery sections, 12 Kept, 1 Changed, 0 Lost. The D05 change is tracked as a K080 follow-up (D05 §3). 

---

## K072 — [Security Audit (OWASP)](../kb/05-playbooks/security-audit-owasp-standards.md)

**Why review here:** Kept separate from K073 (not a duplicate, NOT-DUP-01).

**Edits since generation:**
- D-39: owner-register rule; Findings output declared

### Source D08 — [ROLE: Senior Application Security Engineer & OWASP Security Auditor](../archive/sources/%23%20ROLE%20Senior%20Application%20Security.txt) (315 lines, 21 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| §1 PRIMARY OBJECTIVE (standards) | K110 (CF-17) | C110–C114 | ☑ Kept ☐ Changed ☐ Lost | Versions pinned in K110; Secure Coding Practices replaced by the OWASP Developer Guide (D-29). |
| §2 MANDATORY RULES | K010, K011, K012 | C001–C014 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A01 Broken Access Control | K034 | C118 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A02 Security Misconfiguration | K032 | C124 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A03 Software Supply Chain Failures | K037, K036 | C131, C125 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A04 Cryptographic Failures | K036 | C126 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A05 Injection | K035 | C120 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A06 Insecure Design | K039, K038 | C129, C144 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A07 Authentication Failures | K033 | C116, C119 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A08 Software or Data Integrity Failures | K037, K038, K035 | C130, C122 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A09 Security Logging and Alerting Failures | K038 | C127 | ☑ Kept ☐ Changed ☐ Lost |  |
| §3 A10 Mishandling of Exceptional Conditions | K038 | C128 | ☑ Kept ☐ Changed ☐ Lost |  |
| §4 ADDITIONAL TECHNICAL SECURITY CHECKS | K032, K034, K035, K038, K050, K041 | C121, C133, C134, C145 | ☑ Kept ☐ Changed ☐ Lost | Stale: K072 step 2 says "record privacy as a gap until K050 exists"; K050 exists. |
| §5 AUDIT METHODOLOGY (Phases 1–7) | K072, K012, K013, K045 | C137, C143 | ☑ Kept ☐ Changed ☐ Lost | Phases 6–7 are separate gated stages (GOV-AUTH-004, K025). |
| §6 REQUIRED DELIVERABLES | K072, K051 (CF-08) | — | ☑ Kept ☐ Changed ☐ Lost | File names now lowercase-hyphen (security-audit.md etc.). |
| §7 REPORT FORMAT (+ verdict definitions) | K095, K012 (CF-02, CF-04) | C040 | ☑ Kept ☐ Changed ☐ Lost | UNVERIFIED became NOT_VERIFIED, N/A became NOT_APPLICABLE (K095, verdict vocabulary). |
| §8 AUTOMATED SECURITY TOOLING | K111 | C142 | ☑ Kept ☐ Changed ☐ Lost | Stale: K072 step 6 says "Follow K062 until K111 exists"; K111 exists. |
| §9 FINAL REQUIREMENTS | K072, K099 | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §10 EXECUTION INSTRUCTIONS | K011, K032 | C139 | ☑ Kept ☐ Changed ☐ Lost |  |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): compliance matrix; cache isolation; D08 §9 ten items.

**Overall for K072:** ☐ Accept ☑ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 19 sections, 19 Kept, 0 Changed, 0 Lost. Follow-ups: two staleness fixes in K072 (step 2 "until K050 exists"; step 6 "Follow K062 until K111 exists"), made in gen_w3_playbooks.py. 

---

## K073 — [Security Testing (WSTG)](../kb/05-playbooks/security-testing-wstg.md)

**Why review here:** Kept separate from K072.

**Edits since generation:**
- D-39: owner-register rule; findings, controls and remediation files name their schemas

### Source D09 — [ROLE: Senior Application Security Auditor — OWASP WSTG](../archive/sources/%23%20ROLE%20Senior%20Application%20Security%202.txt) (430 lines, 23 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| Preamble (WSTG refs, v4.2) | K110 (CF-17) | C115 | ☑ Kept ☐ Changed ☐ Lost | WSTG URLs live in K110; version and maturity via the wstg_version parameter. |
| §1 NON-NEGOTIABLE RULES 1–15 | K010, K011, K012, K032 | C002, C006, C139 | ☑ Kept ☐ Changed ☐ Lost |  |
| §2 PHASE 1 — REPOSITORY DISCOVERY | K070 (security ext.), K039 | C071, C073 | ☑ Kept ☐ Changed ☐ Lost | Kept under K070 (security extension). |
| §3 PHASE 2 — WSTG TEST MATRIX (4.1–4.11) | K073, K110, K033–K038 | C115–C132 | ☑ Kept ☐ Changed ☐ Lost | Items without a v4.2 ID are covered through the SEC rules K110 maps; checkpoint added after discovery and matrix. |
| §4 PHASE 3 — STATIC SECURITY AUDIT | K073, K034 | C117 | ☑ Kept ☐ Changed ☐ Lost |  |
| §5 PHASE 4 — DYNAMIC SECURITY VALIDATION | K073, K011 (CF-10), K050 | C138, C140, C151 | ☑ Kept ☐ Changed ☐ Lost | "Preserve logs" folded into reproducible evidence (GOV-AUTH-003); "investor data" generalised to real customer data. |
| §6 PHASE 5 — VALIDATE EXISTING SECURITY CONTROLS | K025, K012 | C045 | ☑ Kept ☐ Changed ☐ Lost |  |
| §7 PHASE 6 — FINDING CLASSIFICATION | K090, K013, K012 | C065, C136 | ☑ Kept ☐ Changed ☐ Lost | Status Confirmed/Potential/Inconclusive became confidence CONFIRMED/LIKELY/INCONCLUSIVE. |
| §8 PHASE 7 — REQUIRED REPORTS | K073, K051 (CF-08) | C141 | ☑ Kept ☐ Changed ☐ Lost | Folder moved from security/wstg-audit/ to docs/security/wstg/ (D-08). |
| §9 EXECUTIVE SUMMARY | K099, K012 | C064 | ☑ Kept ☐ Changed ☐ Lost |  |
| §10 REMEDIATION PLANNING | K091, K013 (CF-01, CF-05) | — | ☑ Kept ☐ Changed ☐ Lost |  |
| §11 FINAL EXECUTION RULES | K073, K011 | C138 | ☑ Kept ☐ Changed ☐ Lost |  |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): 20-item priority order; reports 01-10; coverage denominators; only supported files; config != active.

**Overall for K073:** ☑ Accept ☐ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 12 sections, 12 Kept, 0 Changed, 0 Lost. No follow-ups. 

---

## K074 — [Dead Code and Wiring Audit](../kb/05-playbooks/dead-code-and-wiring-audit.md)

**Why review here:** Method kept in the playbook; principles moved to K031 (CQ-DEAD).

**Edits since generation:**
- D-39: owner-register rule in Outputs

### Source D01 — [DEAD CODE & UNWIRED FUNCTIONALITY AUDIT](../archive/sources/DEAD%20CODE%20%26%20UNWIRED%20FUNCTIONALITY%20AUDIT.txt) (266 lines, 17 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| §1 OBJECTIVE | K074, K031 | C100 | ☑ Kept ☐ Changed ☐ Lost |  |
| §2 SCOPE OF INVESTIGATION | K074, K070 | C102 | ☑ Kept ☐ Changed ☐ Lost | Kept under K070; list is word for word in K074 Scope. |
| §3 A / B / C (identify, trace, purpose) | K074 | C101, C102, C103 | ☑ Kept ☐ Changed ☐ Lost | The two feature-flag candidate items are merged into one bullet. |
| §4 CLASSIFY EVERY FINDING | K013 (disposition enum), K074 | C047 | ☑ Kept ☐ Changed ☐ Lost |  |
| §5 REQUIRED INVESTIGATION REPORT A–E | K074, K090 (dead-code ext.), K091, K099 | C053, C054 | ☑ Kept ☐ Changed ☐ Lost | Path docs/review/ became docs/reviews/ (D-08); removals become type REMOVAL tasks with a named deletions list. |
| §6 IMPLEMENTATION RULES | K011, K010, K031, K074 (batch loop) | C015, C016, C022, C105 | ☐ Kept ☑ Changed ☐ Lost | Two rules are not stated anywhere: "before each batch, explain what will change and why" and "use migrations only when justified and follow existing conventions". The batch loop itself is GOV-PRIN-004. |
| §7 COMPLETION CRITERIA | K031, K074 | C104 | ☑ Kept ☐ Changed ☐ Lost | "Dead code safely removed" and "tests validate intended functionality" belong to the implementation stage. |
| §8 EXECUTION INSTRUCTIONS | K011 (CF-11), K074 | C010, C011 | ☑ Kept ☐ Changed ☐ Lost | Closing summary items "what was implemented/removed" belong to the implementation stage. |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): 10 purpose questions; forward/reverse tracing; disposition vocabulary; 100% disposition, not utilization; master table.

**Overall for K074:** ☐ Accept ☑ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 8 sections, 7 Kept, 1 Changed, 0 Lost. Follow-up: the §6 Changed row (add "explain each batch before starting it" and "migrations only when justified, following existing conventions"). 

---

## K076 — [Requirements to QA Plan](../kb/05-playbooks/requirements-to-qa-plan.md)

**Why review here:** QA standard content moved to K045.

**Edits since generation:**
- D-39: owner-register rule in Outputs

### Source D07 — [MASTER PROMPT — REQUIREMENTS TO COMPREHENSIVE QA & TEST PLAN](../archive/sources/%23%20MASTER%20PROMPT%20%E2%80%94%20REQUIREMENTS%20TO%20C.txt) (377 lines, 18 headings)

| Source section | Now lives in | Concepts | Verdict | Notes |
|---|---|---|---|---|
| ROLE | K076 | — | ☑ Kept ☐ Changed ☐ Lost | The role titles are not kept as a list. |
| §1 DISCOVER AND ANALYZE THE SOURCE | K020, K076, K012 | C005, C006, C272 | ☑ Kept ☐ Changed ☐ Lost | Kept under K070. |
| §2 REQUIREMENTS TRACEABILITY MATRIX | K016, K093, K045 | C058, C202, C271 | ☑ Kept ☐ Changed ☐ Lost | Critical/High/Medium/Low maps to P0–P3 (K013). |
| §3 FUNCTIONAL TEST CASES | K092, K045, K021 | C197, C198 | ☑ Kept ☐ Changed ☐ Lost | Status values became test_result (NOT_RUN/PASSED/FAILED/BLOCKED/INCONCLUSIVE). |
| §4 USER JOURNEY AND END-TO-END TESTING | K045 | C200 | ☑ Kept ☐ Changed ☐ Lost |  |
| §5 ROLES, PERMISSIONS AND ACCESS CONTROL | K034, K045 | C117, C118, C199 | ☑ Kept ☐ Changed ☐ Lost |  |
| §6 SECURITY TESTING | K032–K038, K045 | C140 | ☑ Kept ☐ Changed ☐ Lost | The 26 areas are not listed in QA-SEC-001; it points to K032–K038. |
| §7 DATA INTEGRITY AND DATABASE TESTING | K041, K045 | C173, C174 | ☑ Kept ☐ Changed ☐ Lost |  |
| §8 API AND INTEGRATION TESTING | K040, K045 | C160 | ☑ Kept ☐ Changed ☐ Lost |  |
| §9 NON-FUNCTIONAL TESTING | K045, K046, K044 | C201 | ☑ Kept ☐ Changed ☐ Lost |  |
| §10 TEST AUTOMATION STRATEGY | K045, K048 | C190 | ☑ Kept ☐ Changed ☐ Lost |  |
| §11 DEFECT AND GAP REGISTER | K045, K020 | C203 | ☑ Kept ☐ Changed ☐ Lost |  |
| §12 RELEASE READINESS AND ACCEPTANCE CRITERIA | K026, K045 | C204 | ☑ Kept ☐ Changed ☐ Lost |  |
| §13 REQUIRED DELIVERABLES (docs/qa/) | K076, K051 (CF-08) | — | ☑ Kept ☐ Changed ☐ Lost | Per D-08: security test plan moved to docs/security/ (shared with K072); defect register to docs/registers/. |
| §14 EXECUTION RULES | K011, K010 | C010, C151 | ☑ Kept ☐ Changed ☐ Lost |  |
| §15 FINAL QUALITY REVIEW; FINAL REPORT | K076, K099 | C202 | ☑ Kept ☐ Changed ☐ Lost |  |

**Sampled unique content the retention check tracks for these sources** (all present today; confirm they still mean what you meant): 12 deliverables; final quality review; failed ops no partial data; no invented NFR targets.

**Overall for K076:** ☑ Accept ☐ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17: 16 sections, 16 Kept, 0 Changed, 0 Lost. No follow-ups. 

---

## K081 — [Playbook Skeleton](../kb/05-playbooks/_playbook-skeleton.md)

**Why review here:** Shared structure only; no source content of its own.

**Check:** that the skeleton's sections (purpose, when to use, parameters, required context, governing rules, allowed and prohibited actions, procedure, outputs, completion criteria, final report, skill block) match the structure your prompts shared (`document-catalog.md` Q5) and the 15-field skill schema you decided in D-07.

**Verdict:** ☐ Kept ☑ Changed ☐ Lost — *Notes:* The skeleton follows the shared prompt pattern (Q5). Its mapping table names 12 of the 15 D-07 skill fields; required_evidence, acceptance_criteria and depends_on are not mapped to a section. skill.schema.json has 18 fields: D-07's 15 plus id, name and modes, which D-07 does not mention. The author rules do not say that rule rows belong only in the Governing rules table. 

**Overall for K081:** ☐ Accept ☑ Accept with follow-ups ☐ Needs rework — *Notes:* Reviewed with Karina Vargas Rios on 2026-11-17. Follow-ups: complete the mapping table (required_evidence, acceptance_criteria, depends_on); record id, name and modes against D-07; add the author rule "rule rows go only in the Governing rules table". 

---

## Sign-off

| | |
|---|---|
| Reviewer | Karina Vargas Rios |
| Date | 2026-11-17 |
| All 12 playbooks reviewed | ☑ |
| Rows marked Changed or Lost | 19 Changed, 0 Lost (of 205 rows; 186 Kept). Playbooks: 5 Accept, 7 Accept with follow-ups, 0 Needs rework. |

When signed, ask Claude to "apply the playbook review". Kept-only results close §8 item 6; Changed or Lost rows become a follow-up approval pack.
