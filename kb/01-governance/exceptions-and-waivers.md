---
id: K015
title: Exceptions and Waivers
layer: governance
domains: [GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 5.0.0
owner: kb-maintainer
last_reviewed: 2026-12-31
depends_on: [K010, K011, K013]
related: [K048, K100]
sources: [C062, C024, D05 §4, D05 §13, decision-log D-108, decision-log D-134, decision-log D-145, decision-log D-148, decision-log D-149]
supersedes: []
---

# Exceptions and Waivers

## Purpose

This document defines how a rule may be lawfully departed from. It is based on D05 §4 ("Exceptions and approval process") and D05 §13 ("Exception approval. Exception expiration. Periodic review.").

## Waiver record

Waivers are stored in `docs/registers/waivers.md`, or the project's equivalent, as allowed by D-08. The record format is `06-schemas/waiver.schema.json` (K089).

```json
{
  "id": "WVR-001",
  "rule_ids": ["<RULE-ID>"],
  "scope": ["TASK-031"],
  "justification": "...",
  "risk_accepted": "...",
  "approver": "<human identity>",
  "granted_at": "2026-11-12",
  "expires_at": "2027-02-12",
  "review_at": "2027-01-12"
}
```

## Typical uses

| Situation | Decision |
|---|---|
| A bug fix without a regression test | D-16 (QA-STRAT-007 is MUST) |
| A rule that is temporarily infeasible during a report-only to blocking transition | C233 |
| An inherited lint violation that cannot be fixed safely yet | C093 |

## Rules

### GOV-EXC-001 · MUST

Every exception to a **MUST** rule is a recorded waiver that has an approver, an expiry date, and a periodic review.

- **Concepts:** C062
- **Sources:** D05§4; D05§13; decision-log D-24
- **Origin:** source
- **Status:** approved
- **Verification:** waiver.schema.json (K089).
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID

### GOV-EXC-006 · MUST

A waiver record also states the rule ID(s) it applies to, its scope (files, components, task IDs), the justification, and the risk accepted.

- **Concepts:** —
- **Sources:** decision-log D-24
- **Origin:** new
- **Status:** approved
- **Verification:** waiver.schema.json (K089).
- **Enforceability:** E-DET
- **Checks:** CHK-SCHEMA-VALID
- **Note:** These fields are not in the sources (D-24). Approved by Karina Vargas Rios on 2026-11-17 (D-32, W1 approval pack).

### GOV-EXC-007 · SHOULD

A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver, unless the rule map says so for that kind of task.

A reviewer who is not the author confirms the justification. Where the `exception` column of the rule map says "reviewer and owner", the owner confirms it too. The record names who confirmed it and when. A deviation that is not confirmed is reported as open.

A deviation covers the change it was recorded for. One that is meant to last for the whole project says so, and has a date on which it is looked at again. Deviations recorded before 2026-12-30 need no confirmation.

- **Concepts:** C062
- **Sources:** D05§4; D05§13; decision-log D-24; docs/design/complete-standards-enforcement.md §5; discovery/verdict-pack.md
- **Origin:** decision
- **Status:** approved
- **Verification:** The record names the rule, the reason, who confirmed it and the date; where the map asks for the owner, the owner's confirmation is in the approval register.
- **Enforceability:** E-STRUCT
- **Checks:** —

### GOV-EXC-008 · MUST

A connected project (GOV-DOD-010) lists the known breaches of its main branch in one baseline, so that a new breach stops a change and an old one is worked off. The file is `docs/registers/baseline.json` (format: `baseline.schema.json`). It also records the connection date and the first project status.

- **Before other work.** Until the main branch has the connection date, a baseline that the owner approved, a conventions record (CQ-CONV-001) and a first project status (GOV-DOD-012), only work that creates them, or that fixes an exposed secret or missing authorization, may be merged. This does not hold for tasks that finish under GOV-DOD-008 (GOV-DOD-010). A new application has all of them before its first implementation; its baseline may be empty. Adding the project's workflow for the harness and its check plan (GOV-DOD-011) before the connection does not count as that implementation.
- **First baseline.** It comes from an assessment of the main branch (K080): K071, every check including those that only report, and an answer for each finding.
- **Later entries.** They are added only in one of these cases, as one batch that the owner approves:
  1. a check starts to work or changes its version, and finds breaches that the main branch already has;
  2. the main branch had the breach before the change; anyone may propose the entry. It says how the breach got there, for example through an expired waiver or a merge without the check;
  3. a rule is new, or its text has changed.
- **Proof.** For each entry, the breach itself is confirmed on the main branch: by a run of the check there, or by the answer of a reviewer who is not the author. Where the rule map links a built check to the rule, the reviewer's answer counts only when it names each such check and says why that check cannot show the breach. This holds whatever proof the answer is recorded under. In addition, for each of these checks, one of two things is true: the check has finished on the whole main branch, with the same application files as the answer, and did not report the breach; or no run of the check can count here, because of how the check works or because of what GOV-DOD-011 lets it prove. In that case the reviewer says why, and the owner has accepted, in a record that names the entry, the rule, the check and this reason, that the reviewer's answer stands in for it. That a run is missing, did not finish or was never set up is no such reason. A breach that one of these checks has reported is confirmed by its run only. That the file or the line exists there is not enough. A breach that only the change contains is never accepted.
- **Which entries count for a change.** Those on the main branch, and those that the change adds with that proof and the owner's approval. An entry that the change removes still counts as a known breach until the fix is confirmed.
- **What it does not do.** It is not a waiver and excuses nothing. The project stays NOT_COMPLIANT until every entry is fixed or waived. When a change alters the code of an entry, that entry no longer protects it.
- **Working it off.** Each entry has a finding, a task, an owner role and a date by which it is to be fixed. An entry past that date is shown as overdue with every status.
- **Leaving.** An entry leaves when its breach is fixed, and the fix is confirmed as for any finding (GOV-EVID-006).
- **Never in a baseline:** an exposed secret or missing authorization (GOV-EXC-005). A breach of a rule whose `exception` in the rule map is `none` counts as one, unless a reviewer who is not the author has recorded why it exposes no secret and leaves no authorization missing, and the owner has confirmed it. While such a breach is open, only work that does nothing else than fix it, or create what "Before other work" names, may be merged. This also holds for tasks that finish under GOV-DOD-008.

- **Concepts:** C062
- **Sources:** docs/design/complete-standards-enforcement.md §8; CICD-GHA-008; discovery/verdict-pack.md
- **Origin:** decision
- **Status:** approved
- **Verification:** The baseline validates; each entry added by a change names its case, the run or answer that confirms the breach on the main branch, and the owner's approval; no entry is for a breach that may never be in a baseline.
- **Enforceability:** E-DET
- **Checks:** CHK-RULE-VERDICT

### GOV-EXC-002 · MUST

Any suppression added to lint, static-analysis, security-scanner or test configuration references a valid, unexpired waiver ID.

- **Concepts:** C024
- **Sources:** D05§13; D06§12; D12§7
- **Origin:** new
- **Status:** approved
- **Verification:** Diff check on suppression annotations and config.
- **Enforceability:** E-DET
- **Checks:** CHK-SUPPRESSION-WAIVER
- **Note:** The sources forbid suppressing findings to pass (D06 §12) and require exception approval (D05 §13). Tying suppressions to waiver IDs is an extension. Approved by Karina Vargas Rios on 2026-11-17 (D-32, W1 approval pack).

### GOV-EXC-003 · MUST

An expired waiver no longer exempts anything. The affected check fails until the waiver is renewed or the issue is fixed.

- **Concepts:** C062
- **Sources:** D05§4; D05§13
- **Origin:** source
- **Status:** approved
- **Verification:** Check runner compares expiry with run date.
- **Enforceability:** E-DET
- **Checks:** CHK-WAIVER-DUE

### GOV-EXC-004 · MUST

Review each waiver no later than its review date. List open waivers, with their review and expiry dates, in the waiver register.

- **Concepts:** C062
- **Sources:** D05§4; D05§13
- **Origin:** source
- **Status:** approved
- **Verification:** Waiver register report.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-WAIVER-DUE

### GOV-EXC-005 · MUST

A waiver never covers exposing secrets or skipping authorization enforcement. Those problems must be fixed.

- **Concepts:** C030, C014
- **Sources:** D05§2.5; D05§7; D12§7; D03§1.8; D05§2; D06§3; D08§2; D09§1.9; D10§5; D10§13; D11§13; D12§9
- **Origin:** new
- **Status:** approved
- **Verification:** Waiver validation rejects these rule IDs.
- **Enforceability:** E-DET
- **Checks:** —
- **Note:** New in W1: derived from GOV-PRIN-012 and GOV-PRIN-017. Approved by Karina Vargas Rios on 2026-11-17 (D-32, W1 approval pack). Clarification (D-40): a scanner finding verified as containing no secret is not an exposure; suppressing it is allowed with a waiver under GOV-EXC-002 that records the verification (first case: WVR-001). This rule still forbids waiving a real secret.
