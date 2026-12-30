---
id: K014
title: Definition of Done
layer: governance
domains: [GOV, GOV-DOD]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 4.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K011, K012, K013, K016]
related: [K024, K025, K045, K015, K017]
sources: [C063, D05 §4, D05 §11, discovery/missing-coverage.md GAP-DOD, decision-log D-109, decision-log D-122, decision-log D-124, decision-log D-125, decision-log D-NEXT]
supersedes: []
---

# Definition of Done

## Purpose

D05 names a Definition of Done twice (§4 #22, §11 "Establish a clear Definition of Done") but never defines it (GAP-DOD). This document defines it.

The work-status lifecycle (GOV-VOC-005) already says **when** a task may move to VERIFIED and DONE. This document says **what must be true** first: a universal checklist for every task, plus extra items per `task_type` (K013).

Rules 001 to 006 are `origin: new` and were approved by Karina Vargas Rios on 2026-11-17 (D-34). GOV-DOD-007 and GOV-DOD-008 are `origin: decision` and were approved on 2026-12-29 (D-122), and GOV-DOD-009 on the same day (D-124). The wording of GOV-DOD-007 (rules left out) and GOV-DOD-008 (where results are listed) was changed on 2026-12-30 (D-NEXT).

## How the checklist relates to other rules

Most checklist items are not new obligations. They point to the rule that already requires them, so this document is the single place where those obligations are gathered for a completion check. The rule text stays in its home document.

### Universal checklist (every task that changes tracked files)

| # | Item | Home rule |
|---|---|---|
| U1 | Acceptance criteria are met, each with evidence | GOV-EVID-013, GOV-EVID-016 |
| U2 | Linked as GOV-TRC-003 requires | GOV-TRC-003 |
| U3 | Reviewed by someone other than the author | GOV-AUTH-011, K024 |
| U4 | Verified by someone other than the author | AI-VERIFY-001 |
| U5 | Relevant tests, lint, type checks and build were run and pass | GOV-PRIN-004 |
| U6 | No existing functionality lost without named approval | GOV-PRIN-003, GOV-AUTH-005 |
| U7 | No suppressed finding without a waiver; no weakened test or threshold | GOV-PRIN-010, GOV-EXC-002 |
| U8 | No secrets or personal data introduced in code, logs, fixtures or docs | GOV-PRIN-017, SEC-SECRETS-001, SEC-LOG-001 |
| U9 | Documentation updated in the same change | GOV-SSOT-003 |
| U10 | Registers updated in place (findings, decisions, waivers, debt) | GOV-PRIN-019 |
| U11 | Limitations and unverified items are reported | GOV-PRIN-020 |
| U12 | Application changes: each marked rule has a result that lets the task advance, or is due at a later step. The item's note links the results file, lists by ID every rule that is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE, PROOF_NOT_AVAILABLE or due later, and says how many are NOT_APPLICABLE | GOV-DOD-007, GOV-DOD-008 |
| U13 | Application changes: a complete report of applicable rules is attached, and its open points are answered | GOV-DOD-009 |

### Extra items per task type

| task_type | Extra items | Home rule |
|---|---|---|
| FEATURE | Documented acceptance criteria and automated tests for them | QA-STRAT-008 |
| BUGFIX | A regression test that fails before the fix and passes after; root cause recorded | QA-STRAT-007, GOV-DOD-004 |
| SECURITY_FIX | Vulnerability retested; finding updated with the retest evidence; security review pass | GOV-EVID-006, CQ-REVIEW-004 |
| REFACTOR | Behaviour unchanged: existing tests pass without being weakened; no public contract changed | GOV-PRIN-003, GOV-DOD-004 |
| REMOVAL | Named approval for each removed item; no remaining references; docs updated | GOV-AUTH-005 |
| DOCS | Content matches the implementation; links and references resolve | GOV-SSOT-003 |
| AUDIT | Report validates against its schema; every finding has evidence and a task or disposition; no tracked files changed beyond declared outputs | GOV-TRC-002, GOV-AUTH-002 |
| CHORE | Build and tests pass; any new or changed dependency has a dependency record | GOV-PRIN-005 |

U3–U5 do not apply to AUDIT tasks, which change no code. U3–U4 do not apply to DOCS tasks unless the project's own conventions require review of documentation.

## Rules

### GOV-DOD-001 · MUST

A task moves to VERIFIED only when every item of the universal checklist and every extra item for its `task_type` is satisfied with an evidence reference, or is marked NOT_APPLICABLE with a justification.

- **Concepts:** C063
- **Sources:** D05§4; D05§11; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Task record review: every checklist item has a status and an evidence reference or justification.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-002 · MUST

Record the Definition of Done in the task itself, as a checklist that lists each item, its status (met, not met, NOT_APPLICABLE) and its evidence reference or justification. A claim that a task is done without this checklist is not accepted.

- **Concepts:** C063
- **Sources:** D05§11; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Task record review: the `dod` field of task.schema.json (K091), one entry per item with status MET, NOT_MET, WAIVED (with `waiver_id`) or NOT_APPLICABLE (with a justification) (D-47, D-49).
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-003 · MUST

When any checklist item is not met, the task does not advance. It stays IN_PROGRESS, or becomes BLOCKED with the blocker named, and the report lists the unmet items. Partial completion is reported as partial, never as done.

- **Concepts:** C063
- **Sources:** D05§11; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Status transition review against the checklist.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-004 · MUST

A BUGFIX task records the root cause of the defect. A REFACTOR task demonstrates unchanged behaviour: the existing tests pass without being modified to weaken them, and no public contract (API, schema, URL, permission) changes.

- **Concepts:** C063
- **Sources:** missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Review of the task record and the diff of test files.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-005 · SHOULD

A project may add items to the Definition of Done in its own owner artifact (K017). It removes a universal item only through a waiver (K015) when the item derives from a MUST rule.

- **Concepts:** C063
- **Sources:** missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Review of the project's Definition of Done against this document.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### GOV-DOD-007 · MUST

When a task builds or changes an application, the result of each rule marked "result must pass" in the rule map (`kb/policy/rule-proof-map.csv`) must pass. Writing the assessment is not enough. For each rule marked "analysis complete, findings settled", the analysis is complete, and each finding is fixed, covered by a waiver, or has a task or a recorded disposition (GOV-TRC-002). Both groups are "marked rules" below.

An application is anything that runs or is delivered: a program, script, function, job, workflow, configuration, infrastructure definition, or text published to users. Internal documents and records are not. When it is unclear, it is an application.

- **Condition.** For a "result must pass" rule, the pass condition that K058 states is true for everything the change adds, alters or newly exposes, or whose behaviour, protection or truth it can affect. For a new application, it is true for the whole application.
- **Evidence.** It is recorded by rule ID and commit (GOV-EVID-001), and a reviewer who is not the author confirms it (GOV-AUTH-011).
- **Owner.** When a rule applies through the `auth` or `legal` facet (K084) and its proof includes a review, the reviewer reports and the owner decides, once for the whole group. This holds for PROOF_NOT_AVAILABLE too.
- **Rules left out.** Each marked rule that is left out or NOT_APPLICABLE is listed with its reason, and a reviewer who is not the author confirms it (GOV-EVID-008). Rules left out because the same trigger was not raised, or does not apply although it was raised, may share one reason. Only the owner rules out the `auth` or `legal` facet when it was declared or when the diff touches it. The diff does not touch a facet that the report finds only in text that the change leaves as it was, unless the change affects its behaviour or protection. A reviewer who is not the author confirms every other facet that is ruled out. When it is unclear whether a rule applies, it applies.
- **Breach.** A condition that is not true is a breach. It is fixed, or covered by a waiver where K015 allows one.

A pass condition never narrows its rule: where the rule text asks for more, the rule text decides. GOV-DOD-008 says what each result means for the task.

In an audit or other read-only work, the literal reading of these rules stays: the assessment is complete, and a failed assessment becomes a finding.

- **Concepts:** C063
- **Sources:** docs/design/rule-enforcement.md §7; discovery/rule-enforcement-pack.md; decision-log D-120
- **Origin:** decision
- **Status:** approved
- **Verification:** The task or its report gives, for each marked rule, the result with its evidence, the later step at which it is due, or the reason why it was left out; the reviewer compares the list with the rule map, the section "Marked rules" of the report (GOV-DOD-009) and the diff.
- **Enforceability:** E-JUDG
- **Checks:** —

### GOV-DOD-008 · MUST

Each rule in the scope that K100 states gets one `rule_result` (K013) when it applies to a task. Each area is REPORTING or ENFORCED (`area_state`, K013), as recorded in K100. The `blocks` column of the rule map says when a result is due. For the rules that GOV-DOD-007 covers, the result decides whether that step may happen, for example whether the task may move to VERIFIED ("before done") or the release may start ("before release"):

| Result | REPORTING area | ENFORCED area |
|---|---|---|
| PASSED | Yes | Yes |
| NOT_APPLICABLE | Yes, when a reviewer who is not the author has confirmed the reason | The same |
| PROOF_NOT_AVAILABLE | Yes, when a reviewer who is not the author has confirmed the reason and answered for the rule, citing a file and line or a captured result | No |
| FAILED | No | No |
| NOT_RUN, BLOCKED, INCONCLUSIVE | No | No |

- A rule can have several parts. Its result is that of its worst part, in this order: FAILED; then NOT_RUN, BLOCKED or INCONCLUSIVE; then PROOF_NOT_AVAILABLE; then PASSED. A NOT_APPLICABLE part is left out of this order and listed. Every part that is not PASSED is named.
- A result that is due at a later step does not stop the task from being VERIFIED. The task, its report and the pull request list the rule by ID as due at that step, never as passed. A breach that is already known is FAILED now, also when the result is due later, and it stops the task.
- "No" holds until the cause is resolved, or a waiver that K015 allows covers the rule. When the reviewer's answer is that the rule is not met, the result is FAILED.
- Every result other than PASSED is listed by rule ID, with its reason, in one results file, before the merge is decided. The task and the pull request link to that file. They also list by ID every rule that is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE, PROOF_NOT_AVAILABLE or due later, and say how many are NOT_APPLICABLE.
- PROOF_NOT_AVAILABLE is never counted, shown or summarized as passed, met or verified. A test that the task could write and run now is not unavailable: it is NOT_RUN.
- For a rule that GOV-DOD-007 does not cover, a REPORTING area shows NOT_RUN, BLOCKED and INCONCLUSIVE without stopping the task. The other rows apply.
- REPORTING relaxes nothing. A check that K100 lists as blocking, the project's own merge gate and every human approval gate keep blocking.
- A report calls a project "fully enforced" only when every applicable rule has a working proof (K100), every technology it uses has a profile, and every check that covers only part of its rule is completed by another proof. Otherwise the report says "partly enforced" and lists what is missing.

- **Concepts:** C063
- **Sources:** docs/design/rule-enforcement.md §6 and §9; discovery/rule-enforcement-pack.md; decision-log D-120
- **Origin:** decision
- **Status:** approved
- **Verification:** One results file lists every rule whose result is not PASSED, with its reason; the task and the pull request link it, list the same open rule IDs and the same number of NOT_APPLICABLE rules, and no summary counts them as passed; K100 gives the state of each area.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-DOD-009 · MUST

When a task builds or changes an application, the report of applicable rules (`kb/tools/rule_report.py` with `--base`) is attached to the task before its review.

- **Run.** The author runs it on the last commit that changes the application, and declares with `--trigger` each trigger that applies but that files cannot show. The report is stored unchanged as evidence, with its command and commit, and linked in the task and the pull request.
- **Open points.** The author answers each one: every technology without a profile, every file that no pattern explains, and every trigger that was not raised although the request suggests it. Points with the same reason may share one answer.
- **Reviewer.** A reviewer who is not the author runs it again on the commit under review, compares the two reports, and confirms the answers.
- **Not finished.** A report that is missing, marked INCOMPLETE or ended with exit code 2 does not count. The task is not VERIFIED until a complete one exists. An author who cannot run the command says so, and the reviewer's run is attached instead.
- **Meaning.** The report shows which rules apply. It is never evidence that a rule is met. The marked rules get their results under GOV-DOD-007. The other rules get no `rule_result` yet.

- **Concepts:** C063
- **Sources:** docs/design/rule-enforcement.md §9; decision-log D-122, D-124
- **Origin:** decision
- **Status:** approved
- **Verification:** The task links a complete report with its command and commit; every open point has an answer; the reviewer's own run on the commit under review shows the same rules, or the difference is explained.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-REPORT-ATTACHED

### GOV-DOD-006 · MUST

A milestone is done only when each of its tasks is DONE, or has been removed from the milestone with recorded human approval.

- **Concepts:** C063
- **Sources:** D02§9; missing-coverage.md GAP-DOD
- **Origin:** new
- **Status:** approved
- **Verification:** Milestone register review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).
