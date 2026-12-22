---
id: K024
title: Code Review
layer: lifecycle
domains: [CQ, GOV, SEC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K011, K012, K013, K014]
related: [K025, K031, K032, K048, K054, K062, K075, K015, K111]
sources: [C015, C261, C266, C291, D05 §4, D05 §11, D11 §4, discovery/missing-coverage.md GAP-CR, decision-log D-77, decision-log D-81, decision-log D-82]
supersedes: []
---

# Code Review

## Purpose

Code review is the IN_REVIEW stage of the work lifecycle (GOV-VOC-005). GOV-AUTH-011 requires that every code change passes it with a reviewer who is not the author. The sources name code review (D05 §4 #20, D05 §11, D11 §4) but never describe how it is done (GAP-CR). This document does.

Code review is different from two neighbouring activities:

| Activity | Question it answers | Where |
|---|---|---|
| Code review | Should this change be merged as written? | This document |
| Independent verification | Does the merged behaviour actually work, with evidence? | K025 |
| Review validation | Are the findings in an external review document true? | K075 |

Everything here is `origin: new`. All rules were approved by Karina Vargas Rios on 2026-11-17 (D-34).

## What automation covers and what needs judgement

Reviewers spend judgement only where tooling cannot decide.

| Automated (CI, K062 / K048) | Needs reviewer judgement |
|---|---|
| Formatting, lint, type checks | Correctness against the acceptance criteria |
| Build and test pass | Whether the tests actually test the change |
| SAST, secret scanning, dependency audit | Security design of the change; authorization logic |
| New-violation gates (CICD-GHA-008) | Scope creep; unrequested changes |
| Required status checks (CICD-GHA-006) | Readability, naming, maintainability |
| | Preservation of existing behaviour |

## Rules

### CQ-REVIEW-001 · MUST

Every change submitted for review states: the task ID(s) it implements, what changed and why, how it was tested (with evidence references), known risks and limitations, and the approval ID(s) it relies on.

- **Concepts:** C291, C261
- **Sources:** D05§11; D06§12; missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Pull request description review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### CQ-REVIEW-002 · MUST

Review of judgement items starts only after the required automated checks pass. A reviewer may look at a failing change only to help diagnose the failure, and does not approve it; when the CI platform cannot run, CQ-REVIEW-010 applies.

- **Concepts:** —
- **Sources:** D11§4; missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Required status checks precede approval (platform setting).
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack). Clarified 2026-12-22 (D-77, G1): checks that fail or did not run for infrastructure reasons still block approval; an approval "conditional on a re-run" is not an approval. CQ-REVIEW-010 is the path when the CI platform cannot run.

### CQ-REVIEW-003 · MUST

Assess each change against this checklist and record the result:

- correctness against the task's acceptance criteria;
- scope: the change does only what the task asks (GOV-PRIN-014);
- preservation of existing behaviour (GOV-PRIN-003);
- tests: they exercise the changed behaviour, including failure and edge cases, and are not weakened;
- error handling and failure modes;
- security impact, using the applicable standards K032–K038 and K054;
- new dependencies have a record (GOV-PRIN-005);
- no suppressions without a waiver (GOV-EXC-002);
- documentation updated (GOV-SSOT-003);
- readability and maintainability.

- **Concepts:** C261, C262
- **Sources:** D05§4; D06§12; missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Review record lists each checklist item.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### CQ-REVIEW-004 · MUST

A change that touches authentication, authorization, session handling, cryptography, secrets, input parsing of untrusted data, payment, or LLM and agent tool permissions gets a security-focused review pass, recorded separately from the general review.

- **Concepts:** C029
- **Sources:** missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Review record has a security section for changes touching the listed areas.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack). The diff review of the code-level hunt skill pinned in K111 may supply evidence for this pass. Its result is input for the reviewer, not the review: the reviewer still records the outcome (CQ-REVIEW-006) and runs separately from the author (CQ-REVIEW-007). A CI job that runs it is not adopted until a pilot shows its false-positive rate (D-81).

### CQ-REVIEW-005 · SHOULD

Keep each change reviewable in one pass: one task per change. Split a change that exceeds 400 changed lines, excluding generated files and lockfiles, unless the reviewer agrees it cannot be split. A project may set its own limit in its owner artifact.

- **Concepts:** C015
- **Sources:** D01§6; D05§14; missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Diff size check (report-only).
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** The 400-line default is a common industry heuristic, not taken from the sources. Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### CQ-REVIEW-006 · MUST

Every review ends in one recorded outcome: approve, request changes, or reject. Mark each comment as blocking or non-blocking. A blocking comment cites the file and line, and the rule ID or requirement it relies on where one exists. Approval requires every blocking comment to be resolved. Record the reviewer's identity.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Review record review.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### CQ-REVIEW-007 · MUST

An agent acting as reviewer runs in a separate session from the author, with no access to the author's conversation context. It has read-only access to the change. It never pushes fixes to the change it reviews: requested changes go back to the author. If the owner directs the reviewer session to fix a finding, or the reviewer starts another session that writes the fixes, that session is an author of the change: its review no longer counts, the new head needs a fresh independent review (CQ-REVIEW-008), and the override is recorded in the review record with the owner's words.

- **Concepts:** C266
- **Sources:** D04§ROLE; decision-log D-03c; missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Session and identity comparison; permission configuration of the reviewer role.
- **Enforceability:** E-DET
- **Checks:** CHK-VERIFIER-INDEPENDENT
- **Note:** Extends GOV-AUTH-011 from "not the author" to "not the author's session". Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack). The owner-directed fix sentences were added as a clarification on 2026-12-10 (D-71, G12b), widened to reviewer-started sessions on 2026-12-22 (D-77, G2), and moved from this note into the statement on 2026-12-22 (D-82, G8; wording unchanged).

### CQ-REVIEW-008 · MUST

A commit added after approval invalidates the approval for the parts it changes. Those parts are reviewed again before merge.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-CR
- **Origin:** new
- **Status:** approved
- **Verification:** Platform setting that dismisses stale approvals, or review record comparison.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-34, W2b approval pack).

### CQ-REVIEW-009 · MUST

Before merging, confirm that every check on the head commit has finished and passed, not only the required ones, and that the required review is recorded. Use the platform's auto-merge only where the platform requires those checks. Before pushing more commits to a pull request, confirm it is still open; work for a merged pull request goes to a new one. Before relying on a documented merge gate, confirm the host enforces it (branch protection or rulesets that require the checks and reviews); when it does not, report it and apply the gate by hand. Confirm each required approval by reading it back from the platform (author, identifier, body), never from the output of the command that posted it; a failed command is reported as failed, and its error output is never discarded (GOV-PRIN-010).

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-10-pack.md; decision-log D-71
- **Origin:** new
- **Status:** approved
- **Verification:** Merge record: check states at merge time and review record.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-10 (D-71, harness inbox 2026-12-10 pack, G4; harness notes of 2026-11-19 and 2026-12-01). With no required status check, auto-merge merges at once without waiting for running CI. Host-enforcement and read-back sentences added by D-77 (G3, harness notes of 2026-12-15); approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").

### CQ-REVIEW-010 · MUST

When the CI platform cannot run a required check for a reason outside the change (an outage, an exhausted budget, a registry sign-in failure), the author runs each CI job locally at the head commit from the workflow definition: the same commands, the same working directory and tool versions that match the workflow, listing every skipped step as NOT_RUN. That record is the check evidence (GOV-EVID-001), and review may start on it. Merge needs either a green platform run at the same head or the owner's waiver (K015) that names the change, the head commit, the failed checks and an expiry. The checks run on the platform once it is available; a failure there is handled as a regression.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-pack.md; decision-log D-77
- **Origin:** new
- **Status:** approved
- **Verification:** Merge record cites either the platform run or the local-run record and waiver ID.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended"), G1; harness notes of 2026-12-16 and 2026-12-17. Tooling pitfalls for local runs are in K111 ("Running CI jobs locally").
