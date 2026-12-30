---
id: K082
title: Implementation and Verification
layer: playbook
domains: [GOV, AI-VERIFY, QA, CQ]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 11.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K010, K011, K012, K013, K014, K016, K024, K025, K045, K053, K088, K091, K092]
related: [K061, K099, K100, K081, K043, K044, K079, K055, K046, K049, K084]
sources: [discovery/pilot-2-report.md, discovery/pilot-3-report.md, discovery/k082-implementation-playbook-draft.md, decision-log D-47, decision-log D-48, decision-log D-49, decision-log D-71, decision-log D-74, decision-log D-80, decision-log D-104, decision-log D-105, decision-log D-106, decision-log D-109, decision-log D-114, decision-log D-122, decision-log D-124, decision-log D-125, decision-log D-130, decision-log D-127, decision-log D-134]
supersedes: []
---

# Implementation and Verification

## Purpose

Carry approved tasks through implementation, review, independent verification and acceptance, leaving evidence that the harness-output checks can read. This is the stage every other playbook hands over to (GOV-AUTH-004).

## When to use

After an approver has granted an approval record (K088), or a project register entry that counts as one (GOV-AUTH-013), whose scope names the tasks. Never without one. A LIGHT task follows the short procedure in K084 instead.

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `approval_id` | yes | The approval record (K088) that authorizes the work |
| `task_ids` | yes | Tasks in the approval's scope to carry out in this run |
| `role` | yes | `implementer` or `verifier`. One session never takes both roles for the same task (GOV-AUTH-011, AI-VERIFY-001) |
| `session_id` | yes | The identity this session records as `author` or `reviewer`. Recorded by hand until the harness records it (D-48) |
| `evidence_dir` | no | Where run outputs are stored. Default `docs/test-runs/`, unless the project already keeps test evidence elsewhere (GOV-SSOT-002) |

## Required context

Load these KB documents, plus their `depends_on` closure: K010, K011, K012, K013, K014, K016, K024, K025, K045, K053, K088, K091, K092.

## Conditional context

| Condition | Documents or sections |
|---|---|
| The task changes backend error handling, a background job, a cache, a call to an external service, money handling, or the limits or usage measurement of a resource that several tenants share | K055 |
| The task changes an API | K040 |
| The task changes a database schema, or prepares a release or deployment | K026 |
| The task changes logging, monitoring or alerts, or adds a service or scheduled job | K047 |
| The task adds or changes the handling of personal data | K050 |
| The task adds or changes an LLM or agent feature | K054 Part B |
| The task contains, recovers from or follows up an incident | K027, K026 |
| The project has a load target (K046), or the task runs a load test, states a capacity or changes scaling (D-105) | K046, K049, K055 |
| The task changes a user interface (D-74) | The approved interface specification with its mock-ups, or the text mock-up in the task; K043, K044, K079 sections "Roles (optional delegation)" and "Design criteria (default rubric)" |
| The task has any facet of K084 | The documents the K084 Facets table lists for it, including the matching technology profile, in both roles |
| The task builds or changes an application | K058 for the marked rules that apply, the section "Area states" of K100, and the rule map `kb/policy/rule-proof-map.csv`, in both roles |

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| GOV-AUTH-004 | approval before implementation |
| GOV-AUTH-013 | project approval register |
| GOV-AUTH-014 | approvals given in a session |
| GOV-AUTH-003 | dynamic tests only where authorized |
| GOV-AUTH-006 | no production changes |
| GOV-AUTH-007 | no destructive changes |
| GOV-AUTH-011 | author is not the verifier |
| GOV-PRIN-004 | stated, verified batches |
| GOV-PRIN-003 | preserve functionality |
| QA-STRAT-007 | regression test fails then passes |
| QA-STRAT-008 | tests for a feature's criteria |
| GOV-EVID-006 | no pass claim without a run |
| GOV-EVID-001 | evidence for every claim |
| GOV-VOC-005 | work status and roles |
| GOV-TRC-003 | task traceability |
| GOV-TRC-005 | test traceability |
| CQ-REVIEW-002 | checks before review |
| CQ-REVIEW-010 | CI platform cannot run |
| CQ-REVIEW-004 | security review pass |
| CQ-REVIEW-007 | read-only reviewer |
| AI-VERIFY-001 | independent verification |
| DOC-ENG-007 | sidecar records |
| GOV-DOD-002 | Definition of Done in the task |
| GOV-DOD-007 | results that must pass when an application changes |
| GOV-DOD-008 | what each rule result means |
| GOV-DOD-009 | report of applicable rules attached to an application change |
| AI-LLMSEC-008 | log modifying commands |
| UX-UI-009 | verifying a UI change (UI tasks) |
| UX-UI-013 | scored design criteria (UI tasks) |
| UX-UI-016 | build from the approved design, render and compare before review (UI tasks) |
| UX-A11Y-002 | accessibility check per UI change (UI tasks) |
| UX-UI-014 | visual-regression baselines change only in an approved task; the verifier never updates one (UI tasks) |
| AI-ORCH-008 | run ID and resource manifest |
| AI-ORCH-009 | remove only run-owned temporary resources |
| AI-ORCH-010 | cleanup report before the run ends |

## Allowed actions

- Change only the files the approval's conditions name, on the branch it names
- Run the tests and dynamic tests the approval authorizes (GOV-AUTH-003)
- Restore tracked files the project's own tooling changed, and record it (GOV-AUTH-001)
- Write task, test-case and evidence records: the owner register plus sidecars (DOC-ENG-007)

## Prohibited actions

- Anything outside the approval's scope, files or branch; widening scope needs a new approval
- Pushing, merging or deploying, unless the approval says so
- An implementer setting VERIFIED or DONE; a verifier changing application code
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

### Implementer

1. **Check the approval** is unexpired and names the task. Stop otherwise. Load the documents for the task's facets (Conditional context). Read the project's conventions record. When a FEATURE or REFACTOR task finds none, stop and propose the task that creates it (CQ-CONV-001).
2. **Plan batches.** Before each batch, write what it changes and why (GOV-PRIN-004) in the run log under `evidence_dir`.
3. **Red.** Add the regression test (QA-STRAT-007). Run it against the unchanged code and store the failing output as a run (`RUN-<YYYY-MM-DD>-<nn>`, K016). Do not commit a failing test on its own *(guidance)*. For a FEATURE, derive the tests from the acceptance criteria (QA-STRAT-008), including the failure and access cases; they are written with the change and need no failing run first.
4. **Green.** Make the change. For an interface change other than static text, capture the existing screens before the first edit, build from the approved design, then render, compare and fix as UX-UI-016 asks, in at most three rounds unless the task sets another limit (AI-LLMSEC-009). Rerun the test and the suites the approval names, storing each output as a run. Each batch also runs every check of the project's merge gate that needs no running services (tests, lint, types, build, static and security analysis), not a subset (GOV-PRIN-004, D-77); checks that need services run at least before review.
5. **Commit** the test with its change, citing the task ID and approval ID in the message. If register entries the task must update hold other sessions' uncommitted edits, update them in place, leave them uncommitted, and say so in the report *(guidance)*.
6. **Record**, in the owner register and its sidecar: `work_status` IN_REVIEW (GOV-VOC-005), or BLOCKED with the item and reason named if a Definition of Done item cannot be met within the approval; your `session_id` added to `authors`; `approval_id`; `tests` and the test-case records, linked by `finding_ids` or `requirement_ids`; evidence references to the stored runs; for an application change, the report of applicable rules with the answers to its open points (GOV-DOD-009); in a connected project also the author's proposals and links to runs, as a result record (GOV-DOD-011); and the `dod` checklist (K014) as far as the author can tick it. Where the owner register keeps its own status list, write the value that the project's recorded mapping gives for the `work_status`; record that mapping once (for example in the discovery report) and never write a value outside the owner's list.
7. **Report** with K099 T3: batches, commits, the runs before and after, deviations (for a UI task also the captures), and what is left for the verifier.
8. **Finalize** (D-80), also when an earlier step failed or the task is BLOCKED: reconcile the run's manifest, remove only the temporary resources that pass AI-ORCH-009, keep the approved branch, and write the K099 T10 cleanup report (AI-ORCH-010).

**Feature slices** (D-64). Where the plan groups tasks into feature slices (K077 step 5), verify each slice before the next one starts. A task under Gate 1 (GOV-AUTH-012) builds only what its cited design approval (`design_approval_id`) covers; a design change goes back to K083 and a new design approval.

**Both roles.** Take every time you record from the clock, or run the session through `kb/tools/run_session.py`, which records identity and times (AI-LLMSEC-008). Record every worktree, branch, container, temporary path and background process you create in the run's manifest when you create it (AI-ORCH-008); `kb/tools/run_cleanup.py record` appends the entry, and `run_session.py` creates the run ID and manifest and names both in the prompt. When the harness runs a session, it starts from the allowlist templates in `kb/tools/allowlists/` (single-command forms: tool allowlists do not match `git -C …` or `cd && …`), passes a scratch directory with `--scratch-dir` for the verifier's throwaway worktree, says in the prompt how tests are kept offline (`--offline-note`), and uses `--settings` to switch off a user-level hook that rewrites commands *(guidance, D-61)*. If you find a problem outside the task, record it as a finding candidate in the report, and as a finding record where the approval allows. Never fix it within the task.

### Verifier (a different session)

1. **Check independence.** Your `session_id` is not in the task's `authors`, and you have not seen the author's context. One non-author session may do both review and verification (GOV-VOC-005).
2. **Review** the change (K024), including the security pass. When the CI platform cannot run, follow CQ-REVIEW-010. Answer the conventions that the record marks `review` for the changed files (CQ-CONV-002).
3. **Reproduce "fails before"** without changing code: run the committed test against the previous revision in a throwaway environment, then store the output as a run. Method (D-61): a throwaway worktree of the commit before the fix, **outside the project tree** and in a location the approval names, with the project's dependencies available there (installed, or linked from the project worktree when the dependency files are unchanged); copy the new tests in, run only the test command, then remove the throwaway worktree. The throwaway worktree is recorded in the run's manifest when it is created (AI-ORCH-008), so Finalize can confirm it is gone. A test file that fails to load is not a "fails before": the run must show the new tests themselves failing.
4. **Verify** (K025): rerun the tests and suites, check every acceptance criterion, check the result against the user's original request, and compare the changed files with the approval. When the task builds or changes an application, answer the K058 condition of each "result must pass" rule that applies, and confirm that the analysis of each other marked rule is complete, by rule ID and with the evidence. Confirm the reason for each marked rule that was left out, and check that the results file lists every rule whose result is not PASSED. Run the report of applicable rules again on the commit under review, compare it with the author's, and confirm the answers to its open points (GOV-DOD-009). In a connected project, record your answers as a result record of your own, including one for each proposal and each finding of a check that only reports, and run `rule_verdict.py` on the commit under review. The task is not VERIFIED while the outcome is STOPPED. For a UI task, also apply UX-UI-009 and UX-A11Y-002. Unless only static text changes, also apply UX-UI-013, with the K079 default rubric where the project has no criteria of its own, and record the round outcome (K079 Roles). For that round, make your own captures; the implementer's are a claim to check, not evidence. When you cannot render the screens, ask the approver for captures of the changed commit; without them the round is BLOCKED and the task is not VERIFIED. Never update a visual-regression baseline (UX-UI-014).
5. **Decide**, recording `review_outcome` and `verification_outcome` and adding your `session_id` to `reviewers`:
   - **Changes requested:** set IN_PROGRESS with the reasons, and for a UI task the number of the design round, and stop. After the third FAILED design round of a UI task, unless the task sets another limit, set BLOCKED instead and escalate with the open findings (AI-ORCH-004).
   - **Blocked:** the code passes but a Definition of Done item cannot be met within the approval. Set BLOCKED and name what would unblock it (an amended approval or a waiver). When it is resolved, the task returns to the state it was in (GOV-VOC-005).
   - **Pass:** set IMPLEMENTED_UNVERIFIED, then VERIFIED, with the evidence level and the environment. A DoD item covered by a waiver is recorded as WAIVED with the waiver ID.
6. **Record** the verdicts where the author recorded theirs, with the `dod` items you confirm and, for a UI task, the round in `ui_round` (K091), and report with K099 T3. Update only the records the approval names. A change other records need once the task is accepted (for example an audit control row) goes into your verification report as a proposal; the approver, or the session that records DONE, applies it (D-63).
7. **Finalize** as the implementer's step 8: reconcile your own run's manifest and write T10. Never remove a resource from the implementer's manifest.

### Approver

**Before granting the approval** (K088) for a SECURITY_FIX or BUGFIX task, name everything the Definition of Done touches: the code and test files; the owner-register entry and finding records; the **test-case records** (K092) the task creates and the run files under `docs/test-runs/` (D-61); the project's running-state file if its own rules require it; the build and static checks, with whether they may reach the network (GOV-AUTH-004 note); and the throwaway location and commands for the verifier's "fails before" run; the target branch, the branch that is the deliverable, and any resource the run may create that is meant to persist (for example a database volume kept for the next run), so that Finalize knows what is not temporary (D-80). A later change of scope is a new approval that `amends` the first.

For a task that changes an interface, name the instance the sessions may run and render (GOV-AUTH-003), the supported sizes, and where the captures are kept.

**After verification**, read both reports. For a UI task, look at the captures before and after beside the approved design: an agent's score supports your judgement and does not replace it. Accept the task (`accepted_by`, DONE) or send it back (IN_PROGRESS with reasons). On acceptance, apply or decline the record changes the verifier proposed (D-63). Merging and deploying are separate decisions.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Code and tests | Commits on the approved branch | the repository |
| Run outputs and run log | `RUN-` files (K016) | `docs/test-runs/` |
| Task records | Owner register + K091 sidecars with `owner_ref` | owner register; `docs/registers/tasks` |
| Test-case records | Owner register + K092 sidecars with `owner_ref` | owner register; `docs/registers/test-cases` |
| Implementation and verification reports | K099 T3 | `docs/reviews/implementation-<task-id>.md` |
| Cleanup report | K099 T10 | `docs/reviews/cleanup-<run-id>.md` |
| Resource manifest | `run_cleanup.py` manifest (JSON Lines, AI-ORCH-008) | with the run's notes, outside the repository |

## Completion criteria

- [ ] Implementer: every changed file is in the approval's conditions
- [ ] Implementer: each fix has a regression test with a stored failing run and a stored passing run
- [ ] Implementer: the task is IN_REVIEW, or BLOCKED with the item and reason named
- [ ] Implementer: for an application change, a complete report of applicable rules is stored and linked, and its open points are answered
- [ ] Implementer: a UI task other than static text has captures per size and state, or NOT_RUN with the reason, and its deviations listed (UX-UI-016)
- [ ] Verifier: a UI task other than static text has a scored round on captures the verifier made or the approver supplied (UX-UI-013), or is BLOCKED
- [ ] Verifier: each marked rule that applies to an application change has a result and its evidence, or is listed as due at a later step, and every result other than PASSED is listed by ID, with its reason, in the results file
- [ ] Verifier: for an application change, the report of applicable rules was run again on the commit under review and compared, and the answers to its open points are confirmed
- [ ] Verifier: in a connected project, the output of `rule_verdict.py` on the commit under review is attached, and its outcome is MAY_MERGE
- [ ] Verifier: no reviewer is an author, and both are recorded
- [ ] Verifier: check_outputs.py on the project shows CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF, CHK-VERIFIER-INDEPENDENT and CHK-OWNER-REF as PASS on the records as kept, and each result of the report-only CHK-UI-DESIGN-RECORD, CHK-UI-ROUND and CHK-REPORT-ATTACHED explained in the report
- [ ] Verifier: the task is VERIFIED, BLOCKED or IN_PROGRESS, with the outcome recorded
- [ ] Both roles: the run's manifest is reconciled and its T10 cleanup report is written (AI-ORCH-009, AI-ORCH-010)
- [ ] Approver: DONE only by the approver

## Final report

Use **T3** for each role's report. The implementer lists batches, commits, the before and after runs and any deviation. The verifier lists each claim checked and its result, every concern with its severity, and the resulting status. The approver's acceptance is recorded in the task (`accepted_by`). Each role's run also ends with a **T10** cleanup report (AI-ORCH-010).

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-implementation-and-verification",
  "name": "Implementation and Verification",
  "purpose": "Carry approved tasks through implementation, review, independent verification and acceptance, leaving evidence that the harness-output checks can read. This is the stage every other playbook hands over to (GOV-AUTH-004).",
  "when_to_use": "After an approver has granted an approval record (K088), or a project register entry that counts as one (GOV-AUTH-013), whose scope names the tasks. Never without one. A LIGHT task follows the short procedure in K084 instead.",
  "modes": [
    "greenfield",
    "brownfield-feature",
    "brownfield-audit"
  ],
  "required_context": [
    "K010",
    "K011",
    "K012",
    "K013",
    "K014",
    "K016",
    "K024",
    "K025",
    "K045",
    "K053",
    "K088",
    "K091",
    "K092"
  ],
  "inspection_procedure": [
    "Approval check",
    "Batch plan",
    "Red run",
    "Green run",
    "Independent reproduction",
    "Review",
    "Verification"
  ],
  "required_evidence": [
    "stored RUN- output for every pass or fail claim",
    "commit hashes",
    "author and reviewer identities"
  ],
  "applicable_standards": [
    "GOV-AUTH-004",
    "GOV-AUTH-013",
    "GOV-AUTH-014",
    "GOV-AUTH-003",
    "GOV-AUTH-006",
    "GOV-AUTH-007",
    "GOV-AUTH-011",
    "GOV-PRIN-004",
    "GOV-PRIN-003",
    "QA-STRAT-007",
    "QA-STRAT-008",
    "GOV-EVID-006",
    "GOV-EVID-001",
    "GOV-VOC-005",
    "GOV-TRC-003",
    "GOV-TRC-005",
    "CQ-REVIEW-002",
    "CQ-REVIEW-010",
    "CQ-REVIEW-004",
    "CQ-REVIEW-007",
    "AI-VERIFY-001",
    "DOC-ENG-007",
    "GOV-DOD-002",
    "GOV-DOD-007",
    "GOV-DOD-008",
    "GOV-DOD-009",
    "AI-LLMSEC-008",
    "UX-UI-009",
    "UX-UI-013",
    "UX-UI-016",
    "UX-A11Y-002",
    "UX-UI-014",
    "AI-ORCH-008",
    "AI-ORCH-009",
    "AI-ORCH-010"
  ],
  "allowed_actions": [
    "Change only the files the approval's conditions name, on the branch it names",
    "Run the tests and dynamic tests the approval authorizes (GOV-AUTH-003)",
    "Restore tracked files the project's own tooling changed, and record it (GOV-AUTH-001)",
    "Write task, test-case and evidence records: the owner register plus sidecars (DOC-ENG-007)"
  ],
  "prohibited_actions": [
    "Anything outside the approval's scope, files or branch; widening scope needs a new approval",
    "Pushing, merging or deploying, unless the approval says so",
    "An implementer setting VERIFIED or DONE; a verifier changing application code",
    "Printing or copying secrets or personal data (GOV-PRIN-017)"
  ],
  "execution_steps": [
    "Check approval",
    "Plan batches",
    "Red",
    "Green",
    "Commit",
    "Record",
    "Report",
    "Finalize",
    "Verify",
    "Accept"
  ],
  "validation_requirements": [
    "Implementer: every changed file is in the approval's conditions",
    "Implementer: each fix has a regression test with a stored failing run and a stored passing run",
    "Implementer: the task is IN_REVIEW, or BLOCKED with the item and reason named",
    "Implementer: for an application change, a complete report of applicable rules is stored and linked, and its open points are answered",
    "Implementer: a UI task other than static text has captures per size and state, or NOT_RUN with the reason, and its deviations listed (UX-UI-016)",
    "Verifier: a UI task other than static text has a scored round on captures the verifier made or the approver supplied (UX-UI-013), or is BLOCKED",
    "Verifier: each marked rule that applies to an application change has a result and its evidence, or is listed as due at a later step, and every result other than PASSED is listed by ID, with its reason, in the results file",
    "Verifier: for an application change, the report of applicable rules was run again on the commit under review and compared, and the answers to its open points are confirmed",
    "Verifier: no reviewer is an author, and both are recorded",
    "Verifier: check_outputs.py on the project shows CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF, CHK-VERIFIER-INDEPENDENT and CHK-OWNER-REF as PASS on the records as kept, and each result of the report-only CHK-UI-DESIGN-RECORD, CHK-UI-ROUND and CHK-REPORT-ATTACHED explained in the report",
    "Verifier: the task is VERIFIED, BLOCKED or IN_PROGRESS, with the outcome recorded",
    "Both roles: the run's manifest is reconciled and its T10 cleanup report is written (AI-ORCH-009, AI-ORCH-010)",
    "Approver: DONE only by the approver"
  ],
  "expected_report_format": "report-templates.md T3, and T10 for the cleanup report",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "approval_id",
      "description": "The approval record (K088) that authorizes the work",
      "required": true
    },
    {
      "name": "task_ids",
      "description": "Tasks in the approval's scope to carry out in this run",
      "required": true
    },
    {
      "name": "role",
      "description": "`implementer` or `verifier`. One session never takes both roles for the same task (GOV-AUTH-011, AI-VERIFY-001)",
      "required": true
    },
    {
      "name": "session_id",
      "description": "The identity this session records as `author` or `reviewer`. Recorded by hand until the harness records it (D-48)",
      "required": true
    },
    {
      "name": "evidence_dir",
      "description": "Where run outputs are stored. Default `docs/test-runs/`, unless the project already keeps test evidence elsewhere (GOV-SSOT-002)",
      "required": false
    }
  ],
  "outputs": [
    "task.schema.json",
    "test-case.schema.json"
  ],
  "depends_on": [
    "K010",
    "K011",
    "K012",
    "K013",
    "K014",
    "K016",
    "K024",
    "K025",
    "K045",
    "K053",
    "K088",
    "K091",
    "K092"
  ]
}
```
