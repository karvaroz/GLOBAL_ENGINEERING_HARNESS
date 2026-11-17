# DRAFT — K082 Implementation and Verification (for review)

**Status:** approved by Karina Vargas Rios on 2026-11-17 (D-48) and added as `kb/05-playbooks/implementation-and-verification.md` (K082). This file is kept as the review record. · **Prepared:** 2026-11-17 · **Basis:** pilot 2 sessions 4 and 5 (21 friction items)

This draft follows the playbook skeleton (K081). It cites rules by ID and restates none. Lines marked *(guidance)* are practice no rule requires; by decision 2 below they stay playbook guidance.

---

## Purpose

Carry approved tasks through implementation, review, independent verification and acceptance, leaving evidence that the harness-output checks can read. This is the stage every other playbook hands over to (GOV-AUTH-004).

## When to use

After an approver has granted an approval record (K088) whose scope names the tasks. Never without one.

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `approval_id` | yes | The approval record (K088) that authorizes the work |
| `task_ids` | yes | Tasks in the approval's scope to carry out in this run |
| `role` | yes | `implementer` or `verifier`. One session never takes both roles for the same task (GOV-AUTH-011, AI-VERIFY-001) |
| `session_id` | yes | The identity this session records as `author` or `reviewer` |
| `evidence_dir` | no | Where run outputs are stored; default `docs/test-runs/`, unless the project already keeps test evidence elsewhere (GOV-SSOT-002) |

## Required context

K010, K011, K012, K013, K014, K016, K024, K025, K045, K091, K092, K088, plus the profiles (K061) that match the stack and each task's finding or requirement.

## Governing rules

| Rule | Topic |
|---|---|
| GOV-AUTH-004 | approval before implementation |
| GOV-AUTH-003 | dynamic tests only where authorized |
| GOV-AUTH-006, GOV-AUTH-007 | no production, no destructive change |
| GOV-AUTH-011 | author is not the verifier |
| GOV-PRIN-004 | stated, verified batches |
| GOV-PRIN-003 | preserve functionality |
| QA-STRAT-007 | regression test fails before, passes after |
| GOV-EVID-006 | no pass claim without a run |
| GOV-EVID-001 | evidence for every claim |
| GOV-VOC-005 | work-status lifecycle and who sets each status |
| GOV-TRC-003, GOV-TRC-005 | task and test traceability |
| CQ-REVIEW-002, CQ-REVIEW-004, CQ-REVIEW-007 | review conditions, security pass, read-only reviewer |
| AI-VERIFY-001 | independent verification |
| DOC-ENG-007 | sidecar records with `owner_ref` |
| GOV-DOD-002 | Definition of Done in the task |
| AI-LLMSEC-008 | log every modifying command |

## Allowed actions

- Change only the files in the approval's conditions, on the branch it names.
- Run the tests and dynamic tests the approval authorizes (GOV-AUTH-003).
- Restore tracked files the project's own tooling changed, and record it (GOV-AUTH-001).
- Write task, test-case and evidence records (owner registers plus sidecars, DOC-ENG-007).

## Prohibited actions

- Anything outside the approval's scope, files or branch. Widening scope needs a new approval.
- Push, merge or deploy, unless the approval says so.
- An implementer setting VERIFIED or DONE; a verifier changing application code.

## Procedure — implementer

1. **Check the approval** is unexpired and names the task; stop otherwise.
2. **Plan batches.** For each batch, write what it changes and why before starting (GOV-PRIN-004), in the run log under `evidence_dir`.
3. **Red.** Add the regression test (QA-STRAT-007). Run it against the unchanged code and store the failing output as `RUN-<date>-<nn>` (K016). Do not commit a failing test on its own (guidance).
4. **Green.** Make the change. Rerun the test and the suites the approval names; store each output as a run.
5. **Commit** the test with its change, citing the task ID and approval ID in the message. If register entries the task must update hold other sessions' uncommitted edits, update them in place and leave them uncommitted, and say so in the report (guidance).
6. **Record** in the owner register and the sidecar:
   - `work_status` IN_REVIEW (GOV-VOC-005);
   - `author` = `session_id`; `approval_id`;
   - `tests` and the test-case records (with `finding_ids` or `requirement_ids`);
   - evidence references to the stored runs;
   - the `dod` checklist (K014) as far as the author can tick it.
7. **Report** with K099 T3: batches, commits, before/after runs, deviations, what is left for the verifier.

## Procedure — verifier (a different session)

1. **Check independence:** your `session_id` differs from the task's `author`, and you have not seen the author's context. One non-author session may do both the review and the verification (GOV-VOC-005).
2. **Review** the change (K024: CQ-REVIEW-* including the security pass CQ-REVIEW-004). Local runs count for CQ-REVIEW-002 when CI has not run; record that (guidance).
3. **Reproduce "fails before"** without changing code: run the committed test against the previous revision in a throwaway environment (a separate worktree or a read-only overlay of the old files). Store the output as a run.
4. **Verify** (K025): rerun the tests and suites; check each acceptance criterion; check the files changed against the approval.
5. **Decide:**
   - **Changes requested:** set IN_PROGRESS with the reasons (GOV-VOC-005), and stop.
   - **Pass:** set IMPLEMENTED_UNVERIFIED then VERIFIED, with `reviewer` = `session_id`, the evidence level and the environment.
6. **Record** verdicts where the author recorded theirs, plus the `dod` items the verifier confirms. Report with K099 T3.

## Procedure — approver

Read both reports. Accept (`accepted_by`, DONE) or send back (IN_PROGRESS with reasons). Merging and deploying are separate decisions.

## Outputs

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Code and tests | Commits on the approved branch | repository |
| Run outputs and run log | `RUN-` files (K016) | `docs/test-runs/` |
| Task and test-case records | Owner register + K091 / K092 sidecars with `owner_ref` | owner register; `docs/registers/` |
| Implementation and verification reports | K099 T3 | `docs/reviews/implementation-<task-id>.md` |

## Completion criteria

- [ ] Every changed file is in the approval's conditions
- [ ] Each fix has a regression test with a stored failing and passing run
- [ ] Author and reviewer recorded and different
- [ ] `check_outputs.py --root <project>` shows CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF, CHK-VERIFIER-INDEPENDENT and CHK-OWNER-REF as PASS on the records as kept
- [ ] Tasks end VERIFIED (DONE only by the approver)

## Decisions on the open questions (Karina Vargas Rios, 2026-11-17)

| # | Question | Decision |
|---|---|---|
| 1 | Evidence location | `docs/test-runs/` by default; a project's existing evidence location owns it instead (GOV-SSOT-002) |
| 2 | Commit-test-with-fix and uncommitted-register-edits practices | Playbook guidance, not rules |
| 3 | One session for review and verification | Allowed (GOV-VOC-005 as amended in D-47) |
| 4 | Session identity | Planned harness work: the runner records session ID and start time in each record; manual labels until then. CHK-VERIFIER-INDEPENDENT stays report-only until it exists |

The text was approved on 2026-11-17 (D-48).
