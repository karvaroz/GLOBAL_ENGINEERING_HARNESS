---
id: K014
title: Definition of Done
layer: governance
domains: [GOV, GOV-DOD]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 9.0.0
owner: kb-maintainer
last_reviewed: 2026-12-31
depends_on: [K011, K012, K013, K016]
related: [K024, K025, K045, K015, K017]
sources: [C063, D05 §4, D05 §11, discovery/missing-coverage.md GAP-DOD, decision-log D-109, decision-log D-122, decision-log D-124, decision-log D-125, decision-log D-130, decision-log D-134, decision-log D-142, decision-log D-145, decision-log D-148, decision-log D-149]
supersedes: []
---

# Definition of Done

## Purpose

D05 names a Definition of Done twice (§4 #22, §11 "Establish a clear Definition of Done") but never defines it (GAP-DOD). This document defines it.

The work-status lifecycle (GOV-VOC-005) already says **when** a task may move to VERIFIED and DONE. This document says **what must be true** first: a universal checklist for every task, plus extra items per `task_type` (K013).

Rules 001 to 006 are `origin: new` and were approved by Karina Vargas Rios on 2026-11-17 (D-34). GOV-DOD-007 and GOV-DOD-008 are `origin: decision` and were approved on 2026-12-29 (D-122), and GOV-DOD-009 on the same day (D-124). The wording of GOV-DOD-007 (rules left out) and GOV-DOD-008 (where results are listed) was changed on 2026-12-30 (D-130). GOV-DOD-010 to 012, and the sentences of GOV-DOD-008 and 009 about connected projects, were approved on 2026-12-30 (D-134, D-137).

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
| U12 | Application changes: each marked rule has a result that lets the task advance, or is due at a later step. The item's note links the results file, lists by ID every rule that is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE, PROOF_NOT_AVAILABLE or due later, and says how many are NOT_APPLICABLE; in a connected project it also names the deviations | GOV-DOD-007, GOV-DOD-008 |
| U13 | Application changes: a complete report of applicable rules is attached, and its open points are answered; in a connected project the verdict is attached too | GOV-DOD-009 |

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

In a connected project, GOV-DOD-010 says which rules get a result and what each result allows.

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
- **Reviewer.** A reviewer who is not the author runs it again on the commit under review, compares the two reports, and confirms the answers. In a connected project the reviewer then runs `rule_verdict.py` on that commit, and its output is attached together with the report.
- **Not finished.** A report that is missing, marked INCOMPLETE or ended with exit code 2 does not count. The task is not VERIFIED until a complete one exists. An author who cannot run the command says so, and the reviewer's run is attached instead.
- **Meaning.** The report shows which rules apply. It is never evidence that a rule is met. The marked rules get their results under GOV-DOD-007. In a connected project every other applicable rule gets a result too (GOV-DOD-010); elsewhere the other rules get no `rule_result` yet.

- **Concepts:** C063
- **Sources:** docs/design/rule-enforcement.md §9; decision-log D-122, D-124
- **Origin:** decision
- **Status:** approved
- **Verification:** The task links a complete report with its command and commit; every open point has an answer; the reviewer's own run on the commit under review shows the same rules, or the difference is explained.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-REPORT-ATTACHED

### GOV-DOD-010 · MUST

In a connected project, the results of the rules decide whether a change may be merged. There, this rule takes the place of the result table of GOV-DOD-008 and of its points on several parts, on waivers and on rules that GOV-DOD-007 does not cover. The rest of GOV-DOD-008 stays.

**Connected.** A project is connected from the date in its baseline file on the main branch, which cites the owner's approval (GOV-EXC-008). The connection does not expire with that approval. It ends only when the owner decides so in a recorded approval; removing or changing the file does not end it. A task whose approval record was on the main branch before that date finishes under GOV-DOD-008, for the files and the work that the record named then.

**Which rules.** Every rule that applies to the change gets one `rule_result` (K013), mandatory or recommended. Each proof that the rule map names for a rule, main or "also needs", is a part of it, for each application file it applies to. Where the report of applicable rules names no changed file for a rule, the rule applies to all application files that the change adds or alters; if there are none, it has one part for the whole change. A part without an answer is NOT_RUN. Each part is one of two kinds:

- **Decided:** the rule is covered by GOV-DOD-007; or a check that K100 lists as blocking covers this part; or the area of the rule is ENFORCED, or K100 lists it as decided.
- **Listed:** every other part.

**May the change be merged?**

| Result of the part | Decided, REPORTING area | Decided, ENFORCED area | Listed |
|---|---|---|---|
| PASSED | Yes | Yes | Yes |
| NOT_APPLICABLE, DEVIATION_RECORDED | Yes, when confirmed | Yes, when confirmed | Yes, when confirmed |
| PROOF_NOT_AVAILABLE | Yes, when a reviewer who is not the author has confirmed the reason and answered for the rule, citing a file and line or a captured result | No | Yes, and listed |
| FAILED | No | No | No |
| NOT_RUN, BLOCKED, INCONCLUSIVE | No | No | Yes, and listed |

- **Confirmed** means: by a reviewer who is not the author, and by the owner where GOV-DOD-007 or GOV-EXC-007 asks for that. While a NOT_APPLICABLE or a deviation is proposed and not confirmed, the change is not merged, for a listed rule too. The author may withdraw the proposal; the part is then NOT_RUN.
- **Several parts.** The worst part decides, in this order: FAILED; an unconfirmed proposal; NOT_RUN, BLOCKED or INCONCLUSIVE; PROOF_NOT_AVAILABLE; DEVIATION_RECORDED; PASSED. Only a confirmed NOT_APPLICABLE part is left out of this order. A later answer of the same check or person replaces its earlier one, except FAILED (GOV-DOD-011), and an answer of a reviewer replaces the author's proposal. When the remaining answers for a part differ, the worst counts.
- **Waiver and baseline.** A valid waiver (K015), or an entry of the baseline that the change does not touch (GOV-EXC-008), lifts only the breach in its own scope. Everything else still counts.
- **Sign-in and legal.** When a decided rule applies through the `auth` or `legal` facet and its proof includes a review, the reviewer reports and the owner decides, as in GOV-DOD-007, whether or not a proof exists. Leaving out all rules of such a facet one by one is the same as ruling out the facet.
- **Findings of a check that only reports.** For each finding that is new, or that is in a file that the change adds or alters and has no answer yet, a reviewer who is not the author says whether it is a breach. The answer is one of three, with its reason: it is a breach (FAILED); it is none (PASSED: what the check reports does not breach the rule, and the answer cites the file and line or the captured result that shows it); or the rule does not apply (NOT_APPLICABLE, "Confirmed" as described above; for a rule that applies through `auth` or `legal`, the owner confirms it too). A rule that does not apply is never answered with PASSED. When the rule map links several rules to the check, each of them that the report of applicable rules (GOV-DOD-009) raises gets its own answer. When the report raises none of them, the rule closest to what the check reports gets the answer. The answers may differ from rule to rule. The finding has an answer when all of these rules have one. When the remaining answers for the same rule differ, the worst counts. An open breach of the same finding ends only as GOV-DOD-011 describes. Until each has an answer, the change is not merged.
- **Work that may go first.** Work that GOV-EXC-008 allows before other work, or while a secret is exposed or authorization is missing, is stopped by breaches that the change itself adds, and not by the old ones.
- **When it is due.** Results due before work starts, before design approval, during the run or before done are needed for the merge. So are those due before a report is accepted, when the change contains that report. Results due before a release, on a schedule or before an incident closes are listed as due later. A known breach stops the merge whenever it is due. The same table decides whether a later step, for example a release, may happen, with the results due at that step.
- **Also needed for a merge:** a valid approval that covers every changed file, apart from the result records of GOV-DOD-011 (GOV-AUTH-004); an independent review with the outcome APPROVE that covers the application files as they are now (GOV-AUTH-011, CQ-REVIEW-008); an answer to every open point of the report of applicable rules (GOV-DOD-009); when the change adds, alters or removes the check plan (GOV-DOD-011), the owner's approval of that change to the plan, as "Check plan" in GOV-DOD-011 describes it; and, for each watched file that the change adds, alters or removes, the answer of a reviewer who is not the author, for that file as it is now, that this hides no failure and weakens no test or check. Watched files are the check plan, the tests and their configuration, the scripts that the plan runs, and the workflow that runs the checks. The command lists them. When it is unclear whether a file is watched, it is.
- **Lists.** DEVIATION_RECORDED is listed by rule ID like the other results of GOV-DOD-008. Listed parts without an answer may be given as a number with a link.

- **Concepts:** C063
- **Sources:** docs/design/complete-standards-enforcement.md §7; discovery/verdict-pack.md
- **Origin:** decision
- **Status:** approved
- **Verification:** A new run of `rule_verdict.py` on the last commit of the change, with the folder of the run for that commit (GOV-DOD-011), gives the outcome that the task and the pull request state.
- **Enforceability:** E-DET
- **Checks:** CHK-RULE-VERDICT

### GOV-DOD-011 · MUST

In a connected project, a result counts only when `kb/tools/rule_verdict.py` can trace it to a check or test of the same run, a reviewer's answer, the owner's answer, a waiver or the baseline. A stored check run never counts for PASSED. A FAILED or an open finding in it keeps counting. The command works out all results. Its output is stored unchanged as the results file of GOV-DOD-008.

**Checks and tests: the same run**

- **Same run.** PASSED of a check or test counts only when it comes from the same run: one run of the project's own workflow for the harness, on the commit that is judged. Either the command ran the check itself, or another job of that run handed over the outcome in the run folder. PASSED from anywhere else counts for nothing, also when it is stored in the repository.
- **Nothing usable.** The part is NOT_RUN when the run does not contain the check, when its job did not finish, or when the folder or the outcome is missing, unreadable or for another commit. A FAILED for this commit counts even then, when a check of the run or a pair of the plan gave it.
- **Code of the project.** This includes its dependencies, its scripts, and configuration that runs as code. A job that runs any of it answers only the proof "executed test", and only with the pairs of rule and test case in the check plan that counts. Anything else that it hands over is refused and listed. The command knows the job from the workflow run, never from what the job wrote.
- **Check plan.** The plan is `docs/registers/check-plan.json`. The owner approves it in a record (K088) whose `conditions` contain a line of its own that is exactly `check-plan sha256:<64 lower-case hex digits>`: the SHA-256 of the file as git stores it. For the removal of the plan, the line is exactly `check-plan removed`, and the record is valid now, names a task of the change, and its approver is not an author of the change. A plan that the change leaves as it is counts when that record is on the base branch and was valid when the plan or the record, whichever came later, was merged. A plan that the change adds or alters counts when the record is valid now, names a task of the change, and its approver is not an author of the change. Otherwise the approved plan of the base branch counts. Where there is none, every executed test is NOT_RUN.
- **Which files a test covers.** A passed test answers for an application file only when a reviewer who is not the author has confirmed, for that file and that test as they are now, that the test shows the rule there. The confirmation names the file that holds the test. For every other file, the part is NOT_RUN. Where a part has no file, the confirmation is for the whole change or project. A confirmation given in a merged change also counts for the project status while the file and the test stay the same; it is not a result. A failed test counts for every file to which the rule applies.
- **Project status.** Here the same run is one on the main branch, on the commit that the status names. Its checks and tests replace those of earlier changes.
- **Run folder.** The results file names the run and the SHA-256 of its folder, so that a reviewer can repeat the verdict with it. The folder is kept for 90 days, or for less where the host keeps it for less; after that a verdict needs a new run. A results file is never an input of the command, with one exception: the stored output that the baseline file names as the first project status (GOV-EXC-008). The command takes no result of a rule from it. It only checks that the output is not a preview, that it fits the baseline file and the main branch, and that no later change alters it. Without that, the project has no first project status. The merge rests on the run for the last commit of the change, and only until the first end date of anything that the run used.
- **Preview.** Without the folder of such a run, the output of the command is a preview, and says so. It decides no merge and no later step, and gives no project status. When the platform cannot run the workflow, CQ-REVIEW-010 applies: the change may be merged only with the owner's waiver for that change and commit. The waiver stands in only for the missing run. The results stay NOT_RUN, and a FAILED, an open finding, a missing approval or a missing review still stops the merge. Where these rules ask for a run or an output of `rule_verdict.py`, they mean one with that folder.

**Who may say what**

- The author may propose NOT_APPLICABLE, DEVIATION_RECORDED or PROOF_NOT_AVAILABLE, state BLOCKED, and link to runs. "Passed", written by the author, does not count.
- An answer or confirmation of a reviewer or the owner is a record of its own. It names the session or person, who is not among the authors of the change. An answer of the owner names the approval that holds it.

**What a result belongs to**

- It says whether it covers one change or the whole project, its commit, and the application files it covers (GOV-DOD-007), with their hashes. Harness records are not application files.
- It keeps a hash of what it used from each record, and the version of its rule, map row, pass condition (K058), trigger patterns, conventions and check. For a check or test of the same run, the command works out the commit, the hashes and the versions itself. From a task record it uses only what describes the work, not its state, evidence, review or verdict.

**How long it counts**

- PASSED of a check or test counts only for the run it comes from, and no longer than the time that K100 gives for outside data, counted from the start of that run. The points on files and on the whole project are about answers of a reviewer or the owner.
- A result for a change counts for each file it covers while that file stays the same. A result that covers all application files ends when any of them changes. A commit that changes only other records keeps results, and so does a squash merge that leaves the same application files.
- A result for the whole project counts until a change raises its rule again. It stays current after that change only when the change has its own result for the rule: PASSED, or a confirmed NOT_APPLICABLE or deviation. A result for a change never creates one for the project. A confirmed deviation for the whole project also answers later changes, until the date on which it is looked at again; then it is NOT_RUN.
- Every result ends when something that it used is different, or when its expiry date has passed. A result that depends on outside data expires after the time that K100 gives. An ended result is NOT_RUN.

**What never goes away by itself**

- FAILED does not end like the others. It ends only when the check or test that found it passes on the current files in the run for the commit that is judged, or when a reviewer who is not the author records that it is fixed or was wrong, with evidence. The command lists every FAILED result that ended as wrong. A breach recorded in an earlier commit of the change still counts.
- A record that cannot be read, or that another record names and that is missing, stops the merge. So does a change that removes a record of an open breach from the main branch. No error leads to a better result.

The results of GOV-DOD-010, 011 and 012 come from the command's own run, not from a stored result.

- **Concepts:** C063
- **Sources:** docs/design/complete-standards-enforcement.md §7; discovery/verdict-pack.md
- **Origin:** decision
- **Status:** approved
- **Verification:** A new run of `rule_verdict.py` on the commit that the stored file names, with the run folder, the harness version and the date that it names, gives the same results, and each result other than NOT_RUN names the record or the outcome it comes from.
- **Enforceability:** E-DET
- **Checks:** CHK-RULE-VERDICT

### GOV-DOD-012 · MUST

A connected project (GOV-DOD-010) has one `project_status` (K013). `kb/tools/rule_verdict.py` works it out; nobody writes it by hand. It is the first of these that fits:

1. **NOT_COMPLIANT:** at least one known breach has no valid waiver. It does not matter whether the breach is old or new, or in the baseline.
2. **FULLY_VERIFIED:** all of these are true:
   - the conditions for "fully enforced" in GOV-DOD-008;
   - every rule that applies to the whole project has a current result for the whole project (GOV-DOD-011): PASSED, a confirmed NOT_APPLICABLE or deviation, or a breach with a valid waiver;
   - no record, evidence or approval that the status needs is missing or unreadable;
   - the harness gateway's own check is required for every merge of the project.
3. **PARTLY_ENFORCED:** anything else.

- A change that may be merged says nothing about the rest of the project. Only this status may say "fully verified".
- The status is shown with its date, its commit, its number of valid waivers and baseline entries, and a "valid until": the earliest expiry among the waivers, approvals and results it rests on. After that date it is worked out again.
- Reports about a connected project give this status, and not the words "fully enforced" or "partly enforced" of GOV-DOD-008.
- A check that only reports is shown as reporting, never as enforcement.

- **Concepts:** C063
- **Sources:** docs/design/complete-standards-enforcement.md §7; docs/architecture/decisions/ADR-005-where-the-verdict-counts.md; discovery/verdict-pack.md
- **Origin:** decision
- **Status:** approved
- **Verification:** Every status that a record or report gives for the project equals the output of `rule_verdict.py` at the commit it names, with its date and "valid until".
- **Enforceability:** E-DET
- **Checks:** CHK-RULE-VERDICT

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
