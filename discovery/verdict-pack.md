# Verdict, Project Status, Deviations and Baseline: Rule Texts (Approval Pack)

**Prepared:** 2026-12-30 · **Task:** TASK-ENF-013 · **Approval to draft:** APR-ENF-020 · **Design:** DESIGN-ENF-002, sections 5, 7 and 8 · **Applies to:** `kb/` at 90cda85 · **Approver:** the KB maintainer · **Outcome:** waiting for the owner

Nothing in `kb/` has changed. TASK-ENF-015 applies the approved texts, word for word; TASK-ENF-016 and 017 build the command that follows them. Quoted texts are the proposed wording; everything else explains it.

## 1. Decisions

| # | Decision | Effect | Recommended |
|---|---|---|---|
| V1 | Which results stop a merge, and which are only listed (GOV-DOD-008) | Wider MUST, for connected projects | Approve |
| V2 | A result belongs to the application files it was made for, and the author cannot write "passed" (GOV-DOD-007, GOV-DOD-008, K013) | Wider MUST, for connected projects | Approve |
| V3 | The verdict is attached together with the report of applicable rules (GOV-DOD-009) | Wider MUST, for connected projects | Approve |
| V4 | A deviation from a recommended rule is confirmed by a reviewer, and for 20 rules also by the owner (GOV-EXC-007, K013) | Wider SHOULD, for every project | Approve |
| V5 | One of three statuses for each connected project (GOV-DOD-010, K013) | New MUST | Approve |
| V6 | A list of old breaches that lets new ones block (GOV-EXC-008, K100) | New MUST; one condition in K100 is relaxed | Approve |
| V7 | Two record formats and the playbook steps that use them (K082, K084, K080, K091, K099) | Playbook steps, two schemas | Approve; V1 to V6 need it |

**What depends on what.** V2, V3 and V5 need V1. V6 needs V1 and V5. V4 can be decided alone; without V1 its sentence that cites GOV-DOD-008 is left out. If V1 is rejected, only V4 remains.

**Count if all are approved:** two new mandatory rules. TASK-ENF-014 runs first and changes the totals too, so TASK-ENF-015 states them.

## 2. When it starts

A project is **connected** from the date that its owner records in its approval register (K080, step in V7). No project is connected today; the first one is step 4 of the design, which needs its own approval.

- **Connected project:** all texts below apply to tasks approved on or after that date. A task approved earlier finishes under the texts it started with.
- **Any other project, this repository included:** GOV-DOD-007 to 009 keep today's duties. The texts below say so where they differ.
- **V4** applies in every project, to deviations recorded after TASK-ENF-015 is merged.

Nothing blocks a merge by itself. Until step 4, `rule_verdict.py` only reports. Until the gateway works, an agent can bypass it (ADR-005).

## 3. What the merged TASK-ENF-008 changed since the design

The design was written before D-130. Each difference, with the proposal:

| # | Design, section 5 or 7 | Rules today (D-130) | Proposal |
|---|---|---|---|
| 1 | 442 mandatory and 62 recommended rules | 456 and 63 | The texts name no totals |
| 2 | The author gives inputs; the command writes the results file | The author fills in one results file and a reviewer confirms it | In a connected project the command writes it, and the author's sheet becomes an input (V2). Elsewhere it stays as it is |
| 3 | A result belongs to a hash of the application files | "Recorded by rule ID and commit"; K013 says "on the reviewed commit" | Application files in a connected project, commit elsewhere (V2) |
| 4 | "Not applicable" needs a confirmed reason | Rules left out for the same trigger may share one reason | Keep the shared reason |
| 5 | No row for a result that is due at a later step | Such a result does not stop the task, and is listed as due | Keep it; it is a row of the merge table now (V1) |
| 6 | A breach that is known now but due later is not mentioned | It is FAILED now | Keep it |
| 7 | "Beyond E2: rules outside the marked 63 can also stop a merge" | GOV-DOD-008 already says this for FAILED and for a reason that nobody confirmed | V1 adds only: rules with a blocking check, and areas that the owner adds |
| 8 | "Fully enforced" and "partly enforced" are statuses of a project | GOV-DOD-008 uses the two words in reports | "Fully enforced" stays a statement about proofs. The status is a new value (V5) |
| 9 | "Decided rule through `auth` or `legal`": the owner decides | GOV-DOD-007 says this for the 63 marked rules | Extended to every decided rule, as the design's table says (V1) |
| 10 | The verdict is attached with the report | GOV-DOD-009 ends with "The other rules get no `rule_result` yet" | Changed for connected projects (V3) |

## 4. V1 and V2: results (K014, MAJOR)

### GOV-DOD-007

One bullet changes; the rest of the rule stays.

| Today | New |
|---|---|
| **Evidence.** It is recorded by rule ID and commit (GOV-EVID-001), and a reviewer who is not the author confirms it (GOV-AUTH-011). | **Evidence.** It is recorded by rule ID and commit, and in a connected project by the application files it was made for (GOV-DOD-008, GOV-EVID-001). A reviewer who is not the author confirms it (GOV-AUTH-011). |

### GOV-DOD-008

**Today:** the text in K014 4.0.0. **New,** complete:

> ### GOV-DOD-008 · MUST
>
> Each rule in the scope that K100 states gets one `rule_result` (K013) when it applies to a task. Each area is REPORTING or ENFORCED (`area_state`, K013), as recorded in K100. The `blocks` column of the rule map says when a result is due. The result decides whether that step may happen, for example whether the task may move to VERIFIED and be merged ("before done") or the release may start ("before release").
>
> A project is **connected** from the date that its owner records in its approval register. There, every applicable rule is in scope, mandatory or recommended, and is one of two kinds:
>
> - **Decided:** a rule that GOV-DOD-007 covers; a rule with a linked check that K100 lists as blocking, for the part that the check covers; and every rule of an area that is ENFORCED or that K100 lists as decided.
> - **Listed:** every other rule, and the parts of a rule that its blocking check does not cover.
>
> In any other project, the rules that GOV-DOD-007 covers are decided. No other rule needs a result there, but a known breach of one is FAILED.
>
> | Result | Decided, REPORTING area | Decided, ENFORCED area | Listed |
> |---|---|---|---|
> | PASSED | Yes | Yes | Yes |
> | NOT_APPLICABLE | Yes, when a reviewer who is not the author has confirmed the reason | The same | The same |
> | DEVIATION_RECORDED (recommended rules only) | Yes, when it is confirmed as GOV-EXC-007 says | The same | The same |
> | PROOF_NOT_AVAILABLE | Yes, when a reviewer who is not the author has confirmed the reason and answered for the rule, citing a file and line or a captured result | No | Yes, and listed |
> | FAILED | No | No | No |
> | NOT_RUN, BLOCKED, INCONCLUSIVE | No | No | Yes, and listed |
>
> - A rule can have several parts. Its result is that of its worst part, in this order: FAILED; then NOT_RUN, BLOCKED or INCONCLUSIVE; then PROOF_NOT_AVAILABLE; then DEVIATION_RECORDED; then PASSED. A NOT_APPLICABLE part is left out of this order and listed. Every part that is not PASSED is named.
> - A result that is due at a later step does not stop the task from being VERIFIED. The task, its report and the pull request list the rule by ID as due at that step, never as passed. A breach that is already known is FAILED now, also when the result is due later, and it stops the task.
> - "No" holds until the cause is resolved, or a valid waiver that K015 allows covers the rule. When the reviewer's answer is that the rule is not met, the result is FAILED.
> - When a decided rule applies through the `auth` or `legal` facet and its proof includes a review, the reviewer reports and the owner decides, as in GOV-DOD-007. Until then the step does not happen, whether or not a proof exists.
> - A finding of a check that only reports is triaged by a reviewer who is not the author. A confirmed breach is FAILED. Until it is triaged, the step does not happen.
> - An old breach that is in the baseline, and that the change does not touch, does not stop a change (GOV-EXC-008).
> - Every result other than PASSED is listed by rule ID, with its reason, in one results file, before the merge is decided. The task and the pull request link to that file. They also list by ID every rule that is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE, PROOF_NOT_AVAILABLE, DEVIATION_RECORDED or due later, and say how many are NOT_APPLICABLE. In a connected project, the listed rules without an answer may be given as a number with a link.
> - PROOF_NOT_AVAILABLE is never counted, shown or summarized as passed, met or verified. A test that the task could write and run now is not unavailable: it is NOT_RUN.
> - REPORTING relaxes nothing. A check that K100 lists as blocking, the project's own merge gate and every human approval gate keep blocking.
> - A report calls a project "fully enforced" only when every applicable rule has a working proof (K100), every technology it uses has a profile, and every check that covers only part of its rule is completed by another proof. Otherwise the report says "partly enforced" and lists what is missing.
>
> **Results in a connected project.**
>
> - **Who writes them.** `kb/tools/rule_verdict.py` works out the results from stored check runs, reviewers' answers, approvals, waivers and the baseline, and writes the results file. The author gives reasons why a rule does not apply, deviations, and links to runs. A result that the author states as passed does not count.
> - **What they belong to.** A result records whether it covers a change or the whole project, and a hash of the application files (GOV-DOD-007) it was made for. Harness records are not application files. A reviewer's answer for part of the application records the files of that part.
> - **What they rely on.** A result also records the hash of each record it relied on, and the version of its rule, map row, pass condition (K058), trigger patterns, conventions record and check. When one of them is different, the result is NOT_RUN. So is a result whose expiry date has passed. A result that depends on outside data, such as known vulnerabilities, has an expiry date.
> - **What keeps them.** A commit that changes only other records keeps them, and so does a squash merge that leaves the same application files. A change to the application ends the results of the rules that the change raises.
> - **What cannot be read** counts as NOT_RUN. An error never leads to a better result.
>
> - **Concepts:** C063
> - **Sources:** docs/design/rule-enforcement.md §6 and §9; docs/design/complete-standards-enforcement.md §7; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** One results file lists every rule whose result is not PASSED, with its reason; the task and the pull request link it, list the same open rule IDs and the same number of NOT_APPLICABLE rules, and no summary counts them as passed; K100 gives the state of each area. In a connected project, a new run of `rule_verdict.py` on the commit under review gives the same results.
> - **Enforceability:** E-STRUCT
> - **Checks:** CHK-RULE-VERDICT

The last line is added by TASK-ENF-016, when the check exists. TASK-ENF-015 leaves today's value.

### K013, `rule_result` (MINOR)

| Value | Today | New |
|---|---|---|
| PASSED | The proof ran on the reviewed commit and shows that the rule is met. A first run counts | The proof ran on the reviewed commit, or in a connected project on the same application files, and shows that the rule is met. A first run counts |
| NOT_RUN | The proof exists or could be written now, and has not run on this commit | The proof exists or could be written now, and has not run on this commit or, in a connected project, on these application files. Also a result that is out of date or cannot be read (GOV-DOD-008) |
| DEVIATION_RECORDED | - | A recommended rule applies and was not followed. The reason is recorded. It lets a task advance only when it is confirmed (GOV-EXC-007). Never counted as passed |

### K100 (MINOR)

**Today:** "**Rules that get a `rule_result` today:** the rules that GOV-DOD-007 covers. For the other mandatory rules, the task attaches the report of applicable rules (GOV-DOD-009). The owner decides when they get results too, and the change is recorded here."

**New:**

> **Rules that get a `rule_result`:** in a connected project (GOV-DOD-008), every applicable rule. In any other project, the rules that GOV-DOD-007 covers; for the other rules, the task attaches the report of applicable rules (GOV-DOD-009).
>
> **Decided areas.** Besides the rules that GOV-DOD-007 covers and the rules with a blocking check, the owner adds whole areas here, one by one. An area then includes the recommended rules of its document. The change is recorded here and in the decision log.
>
> | Area | Decided since | Decision |
> |---|---|---|
> | None yet | - | - |

## 5. V3: GOV-DOD-009 (K014, same MAJOR version)

Two bullets change; the rest of the rule stays.

| Bullet | Today | New |
|---|---|---|
| **Reviewer** | A reviewer who is not the author runs it again on the commit under review, compares the two reports, and confirms the answers. | A reviewer who is not the author runs it again on the commit under review, compares the two reports, and confirms the answers. In a connected project the reviewer then runs `rule_verdict.py` on that commit, and its output is attached together with the report. |
| **Meaning** | The report shows which rules apply. It is never evidence that a rule is met. The marked rules get their results under GOV-DOD-007. The other rules get no `rule_result` yet. | The report shows which rules apply. It is never evidence that a rule is met. The results come under GOV-DOD-008. |

## 6. V4: deviations (K015, MAJOR)

### GOV-EXC-007

**Today:** "A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver."

**New:**

> ### GOV-EXC-007 · SHOULD
>
> A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver, unless the rule map says so for that kind of task.
>
> A reviewer who is not the author confirms the justification. Where the `exception` column of the rule map says "reviewer and owner", the owner confirms it too. The record names who confirmed it and when. Until then the deviation does not let the task advance (GOV-DOD-008).
>
> A deviation covers the change it was recorded for. One that is meant to last for the whole project says so, and has a date on which it is looked at again.
>
> - **Concepts:** C062
> - **Sources:** D05§4; D05§13; decision-log D-24; docs/design/complete-standards-enforcement.md §5; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** The record names the rule, the reason, who confirmed it and the date; where the map asks for the owner, the owner's confirmation is in the approval register.
> - **Enforceability:** E-STRUCT
> - **Checks:** —

"SHOULD" stays the level, as today; what an unconfirmed deviation stops is in GOV-DOD-008, which is mandatory. This text depends on V1 for that sentence only. The rule map lists 42 rules with "reviewer", 20 with "reviewer and owner" (security, privacy, legal, release, AI evaluation, tenant limits and log format; decision S2), and QA-STRAT-008, which needs a waiver on a FEATURE task because GOV-DOD-001 makes it mandatory there.

## 7. V5: project status (K014, same MAJOR version)

> ### GOV-DOD-010 · MUST
>
> A connected project (GOV-DOD-008) has one `project_status` (K013). `kb/tools/rule_verdict.py` works it out; nobody writes it by hand. It is the first of these that fits:
>
> 1. **NOT_COMPLIANT:** at least one known breach has no valid waiver. It does not matter whether the breach is old or new, or in the baseline.
> 2. **PARTLY_ENFORCED:** anything is missing, not run, inconclusive, unsupported or expired, or has no evidence or approval; a technology has no profile; a recommended rule has no result; or the platform cannot require the check before a merge.
> 3. **FULLY_VERIFIED:** the project is fully enforced (GOV-DOD-008), and every rule that applies to the whole project has a current result for the whole project: PASSED, NOT_APPLICABLE, DEVIATION_RECORDED, or a valid waiver.
>
> - A result for one change never stands for the whole project. A change that may be merged says nothing about the rest of the project, and only this status may say "fully verified".
> - FULLY_VERIFIED is not available until the harness gateway's own check is required for the project's merges. Before that, results and reviewers' identities could be made with the owner's login.
> - The status is shown with its date, its number of valid waivers and baseline entries, and a "valid until": the earliest expiry among the waivers, approvals and results it rests on. After that date it is at most PARTLY_ENFORCED.
> - What the command cannot read, find or understand counts as missing. No error leads to a better status.
> - A check that only reports is shown as reporting, never as enforcement.
>
> - **Concepts:** C063
> - **Sources:** docs/design/complete-standards-enforcement.md §7; docs/architecture/decisions/ADR-005-where-the-verdict-counts.md; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** Every status that a record or report gives for the project equals the output of `rule_verdict.py` at the commit it names, with its date and "valid until".
> - **Enforceability:** E-DET
> - **Checks:** CHK-RULE-VERDICT

### K013, new vocabulary `project_status` (MINOR)

| Value | Meaning |
|---|---|
| NOT_COMPLIANT | At least one known breach has no valid waiver |
| PARTLY_ENFORCED | No such breach is known, but something is missing, out of date or cannot be checked |
| FULLY_VERIFIED | Fully enforced, and every rule that applies to the whole project has a current result |

## 8. V6: baseline (K015, same MAJOR version)

> ### GOV-EXC-008 · MUST
>
> A connected project (GOV-DOD-008) lists the breaches that its main branch already has in one baseline, so that a new breach stops a change and an old one is worked off. The default place is `docs/registers/baseline.json` (format: `baseline.schema.json`). Each entry has the rule, the check or review that found it, the file, a hash of the surrounding code, a finding, a task, an owner role, the reason for the entry and the approval.
>
> - **Before other work.** While a connected project has no approved baseline, no conventions record (CQ-CONV-001) or no first project status (GOV-DOD-010), only work that creates them, or that fixes an exposed secret or missing authorization, may be merged. A new application has all three before its first implementation; its baseline may be empty.
> - **First baseline.** It comes from an assessment of the main branch when the project is connected (K080): K071, every check including those that only report, and the triage of their results. The owner approves the list.
> - **Later entries.** They are added only in one of these cases, as one batch that the owner approves:
>   1. a check starts to work or changes its version, and finds breaches that the main branch already has;
>   2. the main branch had the breach before the change; anyone may propose the entry;
>   3. a rule is new, or its text has changed.
> - **Proof.** For each entry, the breach itself is confirmed on the main branch: by a run of the check there, or, where no check exists, by the answer of a reviewer who is not the author. That the file or the line exists there is not enough. A breach that only the change contains is never accepted.
> - **Which baseline counts.** A change is compared with the baseline of the main branch, not with its own copy.
> - **What it does not do.** It is not a waiver and excuses nothing. The project stays NOT_COMPLIANT until every entry is fixed or waived. When a change alters the code of an entry, that entry no longer protects it.
> - **Leaving.** An entry leaves when its breach is fixed, and the fix is confirmed as for any finding (GOV-EVID-006).
> - **Never in a baseline:** exposed secrets and missing authorization (GOV-EXC-005). While one is open, only work that fixes it, or that creates the baseline, the conventions record or the first project status, may be merged.
>
> - **Concepts:** C062
> - **Sources:** docs/design/complete-standards-enforcement.md §8; CICD-GHA-008; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** The baseline validates; each entry added by a change names its case, the run or answer that confirms the breach on the main branch, and the owner's approval; no entry is for an exposed secret or missing authorization.
> - **Enforceability:** E-DET
> - **Checks:** CHK-RULE-VERDICT

### K100, "How a check moves to blocking", step 4

| Today | New |
|---|---|
| Existing violations are fixed or covered by waivers (K015) before the switch, so the first blocking run is green. | Existing violations are fixed, covered by waivers (K015) or, in a connected project, entered in the approved baseline (GOV-EXC-008) before the switch, so that the check blocks only new ones. |

An area still becomes ENFORCED only when its breaches are fixed or waived. That text does not change.

## 9. V7: formats and playbook steps

### `kb/06-schemas/rule-result.schema.json` (new)

One file holds the results that one check run, one reviewer or the owner gave at one time. Default place: `docs/registers/results/`.

| Field | Content | Required |
|---|---|---|
| `id` | `RES-` and a name | Yes |
| `scope` | `change` or `project` | Yes |
| `task_id` | The task, for a change | When the scope is `change` |
| `application_hash` | SHA-256 over the paths and contents of the application files | Yes |
| `source` | `kind` (`check`, `review`, `owner` or `author`) and `identity` (check name with version, session, or role) | Yes |
| `recorded_at` | Date and time | Yes |
| `results` | One or more entries, below | Yes |

| Field of an entry | Content | Required |
|---|---|---|
| `rule_id` | The rule | Yes |
| `part` | The part of the rule, when it has several | No |
| `result` | `rule_result` (K013). With the source `author` only NOT_APPLICABLE, DEVIATION_RECORDED, BLOCKED and PROOF_NOT_AVAILABLE are valid | Yes |
| `files` | Application files that the answer covers, when it is not all of them, each with its hash | No |
| `versions` | `rule`, `map_row` and `patterns`, and where they were used `pass_condition`, `conventions` and `check`: a hash or a version each | Yes |
| `relied_on` | Path and SHA-256 of each record used; may be empty | Yes |
| `evidence` | Evidence references as in the task schema | Yes; at least one for PASSED, FAILED and INCONCLUSIVE |
| `reason` | Text | For every result other than PASSED |
| `confirmed_by` | `identity`, `role` (`reviewer` or `owner`), `date`, and for the owner `approval_id`. One entry for each person | For DEVIATION_RECORDED |
| `expires_at` | Date | When the result depends on outside data, or a deviation lasts for the whole project |

An author's NOT_APPLICABLE or PROOF_NOT_AVAILABLE is a proposal. It counts only when a file with the source `review`, or `owner` where the owner decides, gives the same result for the same rule and application files.

### `kb/06-schemas/baseline.schema.json` (new)

| Field | Content | Required |
|---|---|---|
| `version` | Whole number, raised with each approved change | Yes |
| `entries` | List, may be empty | Yes |
| `id` | `BSL-` and a number | Yes |
| `rule_id` | The rule. GOV-EXC-005 lists what can never be here | Yes |
| `found_by` | `check` with its version, or `review` | Yes |
| `file` | Path in the project | Yes |
| `context_hash` | SHA-256 of the lines of the breach with the three lines before and after, white space at the line ends left out | Yes |
| `finding_id`, `task_id`, `owner_role` | Links and the role that works it off | Yes |
| `reason` | `first-baseline`, `check-started`, `already-on-main` or `rule-changed` | Yes |
| `confirmed` | `commit` of the main branch, and `run` or `result_id` that shows the breach there | Yes |
| `approval_id` | The approval of the batch | Yes |
| `added_at` | Date | Yes |

### K091 (task record)

One new optional field, `verdict`: `ref` (path of the results file), `application_hash` and `outcome` (`MAY_MERGE` or `STOPPED`). Every existing record stays valid.

### Playbook steps

| Document | Today | New | Version |
|---|---|---|---|
| K082, implementer step 6 | "for an application change, the report of applicable rules with the answers to its open points (GOV-DOD-009);" | the same, then "in a connected project also the author's reasons, deviations and links to runs as a result file (GOV-DOD-008);" | MAJOR |
| K082, verifier step 4 | "...and confirm the answers to its open points (GOV-DOD-009)." | the same, then "In a connected project, record your answers as a result file, including one for each deviation (GOV-EXC-007) and each finding of a check that only reports, and run `rule_verdict.py` on the commit under review. The task is not VERIFIED while it says STOPPED." | |
| K082, completion criteria | - | "Verifier: in a connected project, the output of `rule_verdict.py` on the commit under review is attached and does not say STOPPED" | |
| K084, LIGHT, "Marked rules in LIGHT" | "The approver's answer to the diff also answers the marked rules that need a review, and confirms the list of rules left out." | the same, then "In a connected project this one answer also covers the listed rules, the deviations and the findings to triage of that edit." | MAJOR |
| K080, connection | - | "**Connect** (only with the owner's approval): run the assessment of the main branch, propose the first baseline (GOV-EXC-008), have the owner approve it, record the connection date in the approval register, and run `rule_verdict.py` for the first project status." Applied by TASK-ENF-017 | MAJOR |
| K099, T3 item 8 | "...PROOF_NOT_AVAILABLE or due later, and the number that are NOT_APPLICABLE (GOV-DOD-008); or "none"" | adds DEVIATION_RECORDED to the list and, in a connected project, the outcome of `rule_verdict.py` | - |
| K014, item U12 | "...PROOF_NOT_AVAILABLE or due later, and says how many are NOT_APPLICABLE" | adds DEVIATION_RECORDED to the list | with V1 |
| K014, item U13 | "a complete report of applicable rules is attached, and its open points are answered" | the same, then "; in a connected project the verdict is attached too" | with V3 |

## 10. The merge table, row by row

Each row of the table in section 7 of the design, and the text it follows from.

| Situation in a change | Merge | Follows from |
|---|---|---|
| A new breach of any rule, found by a working check or confirmed by a reviewer | Stopped | GOV-DOD-008, FAILED, every column |
| Decided rule: the proof exists but is NOT_RUN, BLOCKED or INCONCLUSIVE | Stopped | GOV-DOD-008, last row of the table |
| Decided rule: no proof exists yet | Allowed when a reviewer has answered with evidence | GOV-DOD-008, PROOF_NOT_AVAILABLE, REPORTING |
| Decided rule through `auth` or `legal` whose proof includes a review; the owner has not decided | Stopped, whether or not a proof exists | GOV-DOD-007 (Owner); GOV-DOD-008 for the other decided rules |
| No proof exists yet, in an area that is ENFORCED | Stopped | GOV-DOD-008, PROOF_NOT_AVAILABLE, ENFORCED |
| Listed rule without an answer | Allowed, and listed | GOV-DOD-008, last row, Listed |
| Missing approval | Stopped | GOV-AUTH-004 |
| Missing independent review of the change | Stopped | GOV-AUTH-011, AI-VERIFY-001 |
| Missing answer to an open applicability point | Stopped | GOV-DOD-009 |
| "Not applicable" without a confirmed reason | Stopped | GOV-DOD-008, NOT_APPLICABLE, every column |
| A whole `auth` or `legal` facet ruled out without the owner | Stopped | GOV-DOD-007 (Rules left out) |
| Recommended rule not evaluated | Allowed, and listed; stopped once its area is decided | GOV-DOD-008, last row; K100 "Decided areas" |
| Recommended rule with a deviation that nobody confirmed | Stopped | GOV-EXC-007; GOV-DOD-008, DEVIATION_RECORDED |
| Finding from a check that only reports | Allowed after a reviewer has triaged it; a confirmed breach is stopped | GOV-DOD-008, bullet on findings |
| Old breach that the change does not touch, in the baseline | Allowed | GOV-EXC-008; GOV-DOD-008 |
| Old breach that is not in the baseline yet | Allowed once a reviewer confirms that `main` has it and the owner approves the entry | GOV-EXC-008, case 2 |
| The project has an exposed secret or missing authorization | Stopped, except for the work that fixes it or creates the baseline or conventions record | GOV-EXC-005; GOV-EXC-008, "Never in a baseline" |
| **New row:** the project has no approved baseline, conventions record or first status yet | Stopped, except for the work that creates them or fixes an exposed secret or missing authorization | GOV-EXC-008, "Before other work" (REQ-ENF-021) |
| Valid waiver | Allowed, and counted. Expired: stopped | GOV-EXC-001, GOV-EXC-003; GOV-DOD-008 |
| LIGHT change | The owner's one answer to the diff covers the review rows | K084, LIGHT |
| **New row:** result due at a later step | Allowed, and listed as due | GOV-DOD-008 |

## 11. Rows for the rule map, and the mechanism of the new rules

| Rule | Applies when | Main proof | Also needs | Due | Evidence | Exception | Today |
|---|---|---|---|---|---|---|---|
| GOV-DOD-010 | `every-change` | Automatic check | Independent review | Before done | Tool run, review answer | Waiver | No check, until TASK-ENF-016 |
| GOV-EXC-008 | `every-change` | Automatic check | Independent review, owner approval | Before done | Tool run, review answer, approval | Owner only | No check, until TASK-ENF-017 |

A new mandatory rule needs a mechanism (K001 section 3.2). Until the check exists, the reviewer answers:

| Rule | Question |
|---|---|
| GOV-DOD-010 | Is every status that this change states for a project the output of `rule_verdict.py` at the commit it names, with its date and "valid until"? |
| GOV-EXC-008 | For each baseline entry that this change adds: which run or answer shows the breach on the main branch, and which approval covers the entry? |

## 12. Effect on three past changes

Measured with `rule_report.py` on three merged changes of this repository, as if it were connected.

| Change | Applicable rules | Need a result today | Decided under V1 | Listed only |
|---|---|---|---|---|
| D-128, a change to two programs | 269 mandatory, 45 recommended | 44 | 78 | 191 mandatory, 45 recommended |
| D-129, a new technology profile | 299 mandatory, 48 recommended | 52 | 86 | 213 mandatory, 48 recommended |
| D-130, a change to the report and two rules | 276 mandatory, 46 recommended | 45 | 79 | 197 mandatory, 46 recommended |

- **Extra work for people:** the 34 added rules are decided through a check that already runs on the records. The command answers them; nobody writes them.
- **New stops:** a finding that nobody triaged, a deviation that nobody confirmed, and a result made for other application files.
- **Not measured:** the time a review takes. Step 4 of the design measures it on the first application.
- The three changes belong to one repository without screens, users or a database. An application raises other rules.

## 13. Evidence and limits (AI-INSTR-004)

- **`observed`:** the numbers in section 12, and the differences in section 3, read in K014 4.0.0 and K100 2.26.0. Every text under "Today" was compared with the knowledge base at 90cda85 and is there word for word, apart from parts left out with "...". CQ-CONV-001 is approved (APR-ENF-016) and enters with TASK-ENF-014.
- **`reported`:** that listing old breaches separately makes it possible to connect an existing project. No trial ran.
- **Identity is not proven.** The command reads who confirmed a result from a record. Before the gateway, an agent with the owner's login can write such a record. That is why FULLY_VERIFIED is not available until then.
- **Which files are application files** follows CHK-REPORT-ATTACHED, with its known limits: text that a website publishes from a `.md` file is taken for a document.
- **The hash of the surrounding code** can take an old breach for a new one, and the reverse. TASK-ENF-017 measures how often.

## 14. What happens after approval

The approval of these texts gets its own record. TASK-ENF-015 applies V1 to V7 except the K080 step, after TASK-ENF-014. TASK-ENF-016 builds the command, and TASK-ENF-017 the baseline and the K080 step.

| Change | Documents |
|---|---|
| MAJOR | K014, K015, K082, K084; K080 with TASK-ENF-017 |
| MINOR | K013, K100 |
| New | `rule-result.schema.json`, `baseline.schema.json` |
| Changed without a version of their own | K091, K099, `vocabularies.json`, `common.defs.schema.json` |

A rejected decision leaves its rule as it is today; TASK-ENF-015 then leaves out what depends on it (section 1).

## 15. Review record

| Round | Reviewer | Outcome |
|---|---|---|
