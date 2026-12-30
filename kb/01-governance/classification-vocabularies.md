---
id: K013
title: Classification Vocabularies
layer: governance
domains: [GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 3.6.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K001]
related: [K012, K090, K091, K093, K095]
sources: [C040–C052, C061, decision-log D-01 D-02 D-03 D-05, decision-log D-79, decision-log D-89, decision-log D-107, decision-log D-116, decision-log D-117, decision-log D-122, decision-log D-134, decision-log D-NEXT]
supersedes: []
---

# Classification Vocabularies

## Purpose

This document defines one canonical set of values for every classification field. It resolves CF-01, CF-02, CF-03 and CF-05.

**Machine-readable source:** `vocabularies.json`. That file holds the values and the synonym map. This document gives their meanings. `06-schemas/common.defs.schema.json` mirrors the enums, and `kb_check.py` verifies that the two stay in sync.

## Severity (findings) — D-01a


The sources name the five levels (D03 §8, D08 §5, D09 §7, D12 §5) but never define them. The definitions below are **origin new**. Approved by Karina Vargas Rios on 2026-11-17 (D-32).

| Severity | Definition |
|---|---|
| Critical | Exploitable or already-occurring issue with severe impact: unauthorized data exposure, authentication or authorization bypass, data loss or corruption, exposed secrets, or system-wide failure |
| High | Significant security, functional or reliability impact that is likely to be exploited or encountered |
| Medium | Real defect with limited impact, or one that needs uncommon conditions to occur |
| Low | Minor impact |
| Informational | No direct impact: a hardening note or observation |

**Factors to weigh** (sources: D08 §5 PHASE 4 "exploitability, business impact, data sensitivity, exposure, and affected users"; D12 §5 "actual risk, business impact, exploitability, and dependencies"):
- exploitability;
- business impact;
- data sensitivity;
- exposure;
- affected users;
- dependencies.

## Priority (tasks and requirements) — D-01b, D-01c


| Priority | Universal definition (origin: decision D-01b; new wording approved 2026-11-17, D-32) | Domain examples (verbatim, kept per D-01b) |
|---|---|---|
| P0 | Must be resolved before anything else ships. Covers active critical exposure, data-integrity or data-loss risk, exposed secrets, or a blocker that prevents all other work. | Defects D04: "Critical security, data exposure, or system failure." · Security D09: "Critical security exposure." · Dead code D01: "Critical security, data integrity, or business functionality." · Planning D02: "Security vulnerabilities, critical failures, and essential blockers." · UX D13: "Prevents task completion or creates severe usability/accessibility problems." · Roadmap D05: "Critical security, data loss, exposed secrets, or severe reliability risks." |
| P1 | Required for core functionality, or a foundation that unblocks significant later work. High-severity issues. | D04: "Significant functional, security, or reliability problems." · D09: "High-risk vulnerabilities." · D01: "Broken or incomplete core workflows." · D02: "Core functionality and foundational dependencies." · D13: "Significant friction, confusion, or inefficient workflows." · D05: "Essential quality, security, and testing foundations." |
| P2 | Important improvements and medium-severity issues, scheduled after P0 and P1 | D04: "Important defects, performance, or maintainability improvements." · D09: "Medium-risk vulnerabilities." · D01: "Missing interfaces and integrations." · D02: "Important functionality and improvements." · D13: "Inconsistent behavior, unnecessary steps, or discoverability issues." · D05: "Architecture, automation, performance, and maintainability." |
| P3 | Opportunistic enhancements, optimization and cleanup | D04: "Minor improvements and technical debt." · D09: "Low-risk weaknesses and hardening." · D01: "Optimization, redundancy, and cleanup." · D02: "Enhancements and optimizations." · D13: "Visual polish and minor convenience improvements." · D05: "Optimization and continuous improvement." |

D07's requirement priorities map one-to-one onto P0–P3: Critical = P0, High = P1, Medium = P2, Low = P3.

## Verdict, evidence level and confidence — D-02

See K012 for the definitions and the minimum evidence each claim needs.

| Confidence | Meaning (sources: D03 §8, D09 §7) |
|---|---|
| CONFIRMED | Direct evidence demonstrates the issue |
| LIKELY | Evidence shows a credible risk, but more validation is needed |
| UNVERIFIED | No test or check has been run yet (D-02b). If the issue *cannot* be verified with the available access, use verdict UNVERIFIABLE on the control instead (D-02c). |
| INCONCLUSIVE | Tested, but the result is ambiguous (D-02b) |

## Work status — D-03b

| Value | Meaning |
|---|---|
| NOT_STARTED | No work begun |
| READY | Dependencies are met and acceptance criteria are defined |
| IN_PROGRESS | Being implemented |
| IN_REVIEW | Under review by a reviewer who is not the author (GOV-AUTH-011) |
| IMPLEMENTED_UNVERIFIED | Review passed; verification still pending |
| VERIFIED | Acceptance criteria met, with evidence (GOV-EVID-013) |
| DONE | VERIFIED and accepted by the approver, recorded in `accepted_by` |
| BLOCKED | Waiting on a decision, access or dependency. The blocker must be named. |
| NOT_APPLICABLE | Not applicable. The `justification` field is required. |

## Test result — D-03a

NOT_RUN, PASSED, FAILED, BLOCKED, INCONCLUSIVE.

## Rule result, area state and project status — D-120, D-134

`rule_result` is the result of one rule for one task (GOV-DOD-008). It is not a control verdict (K012) and not a test result.

| Value | Meaning |
|---|---|
| PASSED | The proof ran on the reviewed commit and shows that the rule is met. A first run counts |
| FAILED | The rule is not met. This is a known breach: it is fixed, or covered by a waiver (GOV-EXC-001). In a connected project also: a recommended rule applies, is not followed, and no deviation is proposed |
| BLOCKED | The proof exists but is temporarily stopped, for example because a recorded value or a decision is missing. The blocker is named |
| INCONCLUSIVE | The proof ran, but its result is ambiguous |
| NOT_RUN | The proof exists or could be written now, and has not run on this commit |
| NOT_APPLICABLE | The rule does not apply to this change. The reason is given (GOV-EVID-008) |
| PROOF_NOT_AVAILABLE | No proof can be produced yet: the check or test does not exist and the task cannot supply it, or no authorized environment exists (GOV-AUTH-003). Nobody has shown whether the rule is met. Never counted as passed |
| DEVIATION_RECORDED | Connected projects only: a recommended rule applies and was not followed, and the reason is recorded. It counts only when confirmed (GOV-EXC-007), and never as passed |

In a connected project, 'on the reviewed commit' and 'on this commit' mean that the result counts for that commit under GOV-DOD-011.

`area_state` is the state of one area. K100 defines an area and records its state.

| Value | Meaning |
|---|---|
| REPORTING | Not every rule of the area has a working proof. Missing proofs are listed. What already blocks keeps blocking |
| ENFORCED | Every rule of the area has a working proof. PROOF_NOT_AVAILABLE no longer lets a task advance |

`project_status` is the status of one connected project (GOV-DOD-012). `kb/tools/rule_verdict.py` works it out.

| Value | Meaning |
|---|---|
| NOT_COMPLIANT | At least one known breach has no valid waiver |
| PARTLY_ENFORCED | No such breach is known, but something is missing, out of date or cannot be checked |
| FULLY_VERIFIED | Every rule that applies to the whole project has a current result, and the gateway guards every merge |

## Edit effect (harness changes) — D-79

Used for each changed component of the harness's own rules, playbooks, skills or agent instruction files when a trial ran (AI-INSTR-004). Confidence uses the `confidence` vocabulary.

| Value | Meaning |
|---|---|
| HELPED | A run with the change did better on the stated criterion than a run without it, and the change is the only difference between the runs |
| HURT | As HELPED, but worse |
| NO_OBSERVED_EFFECT | The runs did not differ on the criterion |
| CONFOUNDED | The runs differed, but more than one thing changed between them |

How many runs support a value is expressed through `confidence`: one pair of runs is at most LIKELY. A single pair with no difference is NO_OBSERVED_EFFECT at LIKELY or lower.

## Complexity and effort — D-05

- **complexity:** LOW, MEDIUM, HIGH. Measures risk and difficulty.
- **effort:** S, M, L, XL. Measures size. No time units.

## Domain codes

`vocabularies.json` lists the domain codes. `PRIV` covers personal data; `LEGAL` (D-116) covers obligations, published legal texts, ownership, sales terms and promotional messages (K056).

## Domain enumerations (kept verbatim from their sources)

| Field | Source | Values |
|---|---|---|
| validation_status | D04 §3 | CONFIRMED, PARTIALLY_CONFIRMED, FALSE_POSITIVE, ALREADY_FIXED, UNVERIFIABLE, OUT_OF_SCOPE |
| disposition | D01 §4 | See the table below |
| disposition_confidence | D01 §4 | HIGH, MEDIUM, LOW |
| provenance | D11 §1 | CONFIRMED, INFERRED, PROPOSED, UNKNOWN |
| control_claim_status | D09 §6 | CONFIRMED, PARTIALLY_CONFIRMED, NOT_CONFIRMED, NOT_TESTED, NOT_APPLICABLE |
| applicability | D05 §13 | MANDATORY, RECOMMENDED, OPTIONAL, NOT_APPLICABLE |
| test_type | D07 §3 | POSITIVE, NEGATIVE, EDGE_CASE |

## Validation status meanings (D-47)

Used by K075 for each finding of a reviewed document.

| Value | Meaning |
|---|---|
| CONFIRMED | The issue exists as described, with evidence. An accepted risk is CONFIRMED, with the acceptance recorded as the finding's disposition (GOV-TRC-002). |
| PARTIALLY_CONFIRMED | Part of the issue exists; another part of the description, scope or location is wrong. The correction is recorded. |
| FALSE_POSITIVE | The issue does not exist: the control or behaviour the finding says is missing is present. The evidence names that control, where it is (file and line, or the observed behaviour) and shows that it runs on every path that can reach the issue, the ruled-out bar of GOV-EVID-018. General trust in a library, framework or helper, the absence of a tool alert, or one failed probe is not enough (D-102). Includes register entries that record a verified control rather than a weakness. |
| ALREADY_FIXED | The issue existed and is fixed in the reviewed revision; record the evidence level of the fix (K012). |
| UNVERIFIABLE | The available access or evidence cannot establish it; name what would. |
| OUT_OF_SCOPE | Not assessed: excluded, or in neither `focus_areas` nor `exclusions` (K075). |

Also (D-49): a finding whose repository part is confirmed but whose hosted part cannot be checked is PARTIALLY_CONFIRMED, with the unverifiable part named (`unverifiable_part`). K075's own new findings are labelled NEW in the T5 matrix; they have no validation status. An accepted risk keeps the severity it had before acceptance.

## Candidate outcome (GOV-EVID-018) — D-89

One value per candidate in a candidate log (K099 T11).

| Value | Meaning | Reference the row gives |
|---|---|---|
| FINDING | Recorded as a finding at the confidence its evidence supports | The finding ID (K090) |
| RULED_OUT | A named control prevents it on every path that can reach it | The control, its location (file and line, or the observed behaviour) and the path evidence |
| OUT_OF_SCOPE | Not assessed: excluded by the assessment's declared scope, or outside the focus it declares (for K075, in neither `focus_areas` nor `exclusions`) (GOV-PRIN-014). Same meaning as `validation_status` OUT_OF_SCOPE (D-93). | The exclusion, or the declared focus the candidate falls outside |
| HANDED_OFF | Left for another playbook to assess | The receiving playbook |

## Statement outcome (REQ-ENG-011) — D-NEXT

One value per statement in a source register (K099 T13). The source classes and UNREAD in that template describe documents, not statements.

| Value | Meaning | What the row gives |
|---|---|---|
| REQUIREMENT | It became one or more requirements, or repeats one that exists | The requirement IDs (K093) |
| DESIGN_INPUT | It proposes how to build something: an option for the design, not a decision | The design record or ADR that considered it |
| CONTEXT | Background that asks for nothing | Where the product definition uses it, or "not used" |
| DEFERRED | Wanted, but not in this release | The owner's decision |
| REJECTED | Not wanted, or replaced by a statement that contradicts it | The owner's decision, and the other statement if there is one |
| OPEN_QUESTION | Nobody has decided yet | The question and who answers it |

## Coverage status (audit areas) — D-107

One value per row of an audit's coverage table (K099 T2 item 14), and one per compliance entry (K086). It says how much was examined, never how good the result is: an area can be ASSESSED and have many findings, and ASSESSED with no findings does not mean the area is sound (GOV-EVID-010).

| Value | Meaning | What the row gives |
|---|---|---|
| ASSESSED | Everything in the area's scope was examined | What was examined, and the evidence |
| PARTIAL | Some of it was examined, including when the audit's depth left parts out | What was not, why, and what would complete it |
| NOT_ASSESSED | None of it was examined | Why, and the access, authorization or evidence needed |
| NOT_APPLICABLE | The project has nothing in this area | The justification (GOV-EVID-008) |

A control verdict of PARTIAL means the control is partly in place; a coverage status of PARTIAL means the review is incomplete. Each stays in its own field (GOV-EVID-012).

## Compliance values — D-117

Used by the compliance entry (K086) and, for the last two fields, by K095 rows. K085 says when each applies.

| Field | Value | Meaning |
|---|---|---|
| compliance_decision | APPLIES | The condition in the K110 catalog holds |
| compliance_decision | DOES_NOT_APPLY | The condition does not hold, with evidence or the owner's confirmation |
| compliance_decision | UNKNOWN | The owner has not answered, or the evidence is not enough. Never treated as "no" |
| compliance_decision | NOT_REQUESTED | A SELECT entry that the owner, when asked, did not name |
| obligation | law, contract, adopted_standard, good_practice | Why the project would follow the entry: a law or a regulator's instruction calls for it, as recorded in the obligations register (LEGAL-OBL-001); an agreement; the owner's choice to adopt it; engineering advice |
| assessment_method | static_analysis, test, code_inspection, config_review, document_review, human_assessment | How the result was obtained |
| review_needed | none, human, legal | Who must still review the result. With `human` or `legal`, the verdict is never PASS; a failure already shown stays FAIL |

An entry's decision says whether a standard applies. It never says whether the project meets it: that is the verdict of each rule.

## Disposition meanings (D01 §4, verbatim)

| Value | Meaning |
|---|---|
| CONNECTED | Functionality is implemented and properly connected. |
| MISSING_UI | Backend exists but a justified user interface is missing. |
| MISSING_CALLER | Required application or integration caller is missing. |
| MISSING_WORKER | Background processing or scheduled execution is missing. |
| INCOMPLETE | Implementation or workflow is unfinished. |
| MANUAL | Intentionally operated manually. |
| DUPLICATE | Redundant implementation exists. |
| OBSOLETE | Superseded or no longer required. |
| DEAD | Confirmed unnecessary functionality. |
| UNCLEAR | Insufficient evidence to determine its purpose. |

## ADR status — W7 (approved 2026-11-17, D-40)

Used by architecture decision records (ARC-ADR-003; template K098).

| Value | Meaning |
|---|---|
| PROPOSED | Written, awaiting a decision |
| ACCEPTED | Approved by a named human; binds later work (ARC-ADR-004) |
| REJECTED | Not adopted; kept for the record |
| SUPERSEDED | Replaced by a later ADR, which is linked |
| DEPRECATED | No longer applies and has no replacement |

## New in W1 (approved 2026-11-17, D-32)

**task_type:** FEATURE, BUGFIX, SECURITY_FIX, REFACTOR, REMOVAL, DOCS, AUDIT, CHORE.

This field is needed to apply three decisions:
- D-16: every bug fix has a regression test.
- D-11: removals need named approval.
- D-22: AUDIT tasks need no approval.

`task.schema.json` already requires the field so these decisions can be enforced. The values were approved by Karina Vargas Rios on 2026-11-17 (D-32).

## Rules

### GOV-VOC-001 · MUST

Every enumerated field in a harness artifact (finding, task, requirement, test case, control assessment, report, KB document) uses only the values defined in `vocabularies.json`. Legacy terms are converted with the synonym map before they are stored.

- **Concepts:** C040, C048, C049, C050, C051, C052
- **Sources:** D06§14; D08§7; D03§8; D06§11; D07§2; D08§5P4; D09§7; D12§5; D01§5E; D02§4; D04§6; D05§14; D09§10; D13§8; D02§10; D05§9; D10§11; D07§3; D10§9; D03§9; D04§5; D10§15; D13§7; decision-log D-01 D-02 D-03 D-05
- **Origin:** decision
- **Status:** approved
- **Verification:** Schema enum validation.
- **Enforceability:** E-DET
- **Checks:** CHK-VOCAB-VALID, CHK-KB-VOCAB-SYNC

### GOV-VOC-002 · MUST

Severity applies to findings, and priority applies to tasks and requirements. Never use a severity value as a priority, or a priority value as a severity.

- **Concepts:** C048, C049
- **Sources:** D03§8; D06§11; D07§2; D08§5P4; D09§7; D12§5; D01§5E; D02§4; D04§6; D05§14; D09§10; D13§8; decision-log D-01
- **Origin:** decision
- **Status:** approved
- **Verification:** Schema: finding has severity, task has priority.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### GOV-VOC-003 · MUST

Assign priority by judgment, informed by severity, dependencies (critical path) and business value. It is not computed mechanically from severity.

- **Concepts:** C274
- **Sources:** D02§4; D04§6; decision-log D-01b
- **Origin:** decision
- **Status:** approved
- **Verification:** Review.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-VOC-004 · MUST

Record complexity (risk and difficulty) and effort (size) as separate fields. Effort never uses time units.

- **Concepts:** C052, C277
- **Sources:** D03§9; D04§5; D09§10; D10§15; D13§7; D02§9; decision-log D-05
- **Origin:** decision
- **Status:** approved
- **Verification:** Schema.
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### GOV-VOC-005 · MUST

Work status follows this lifecycle:

NOT_STARTED → READY → IN_PROGRESS → IN_REVIEW → IMPLEMENTED_UNVERIFIED → VERIFIED → DONE

BLOCKED and NOT_APPLICABLE may be entered from any state.

- READY requires the dependencies to be met and the acceptance criteria to be defined.
- BLOCKED requires the blocker to be named.
- NOT_APPLICABLE requires a justification.
- DONE requires VERIFIED **and** acceptance by the approver (`accepted_by`).
- The author sets IN_REVIEW when the work is ready for review. A reviewer who is not the author moves it to IMPLEMENTED_UNVERIFIED (K024), and a verifier who is not the author sets VERIFIED (K025). One non-author session may do both steps and records both.
- Changes requested: from IN_REVIEW or IMPLEMENTED_UNVERIFIED the task returns to IN_PROGRESS, with the reason recorded.
- Leaving BLOCKED: when the named blocker is resolved (an amended approval, a waiver, or the dependency done), the task returns to the state it was in when it was blocked, and the resolution is recorded.

- **Concepts:** C050
- **Sources:** D02§10; D05§9; D06§11; D10§11; decision-log D-03b
- **Origin:** decision
- **Status:** approved
- **Verification:** Status transition validation.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** Amended by Karina Vargas Rios on 2026-11-17 (D-47, pilot 2 follow-up A6): who sets each review status, and the changes-requested transition. Amended by Karina Vargas Rios on 2026-11-18 (D-49, pilot 3 follow-up A1): leaving BLOCKED.
