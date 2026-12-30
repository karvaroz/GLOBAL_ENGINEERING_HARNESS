# Verdict, Project Status, Deviations and Baseline: Rule Texts (Approval Pack)

**Prepared:** 2026-12-30 · **Task:** TASK-ENF-013 · **Approval to draft:** APR-ENF-020 · **Design:** DESIGN-ENF-002, sections 5, 7 and 8 · **Applies to:** `kb/` at 90cda85 · **Approver:** the KB maintainer · **Outcome:** all six decisions approved on 2026-12-30, until 2027-01-31 (APR-ENF-022, DESIGN-VERDICT-001)

Nothing in `kb/` has changed. TASK-ENF-015 applies the approved texts, word for word; TASK-ENF-016 and 017 build the command that follows them. Quoted texts are the proposed wording; everything else explains it.

## 1. Decisions

| # | Decision | Effect | Recommended |
|---|---|---|---|
| V1 | What stops a merge in a connected project (GOV-DOD-010) | New MUST | Approve |
| V2 | When a result counts, so that nobody can write "passed" by hand or keep an old result (GOV-DOD-011) | New MUST | Approve |
| V3 | One of three statuses for each connected project (GOV-DOD-012) | New MUST | Approve |
| V4 | Somebody other than the author confirms a deviation from a recommended rule; for 20 rules the owner too (GOV-EXC-007) | Stricter SHOULD, **for every project** | Approve |
| V5 | A list of old breaches, so that only new ones stop work (GOV-EXC-008) | New MUST. **Ordinary work stops** until the list, the conventions record and the first status exist, and while a secret is exposed or authorization is missing. A breach of one of 37 security rules is treated as such until you confirm that it is not | Approve |
| V6 | Two record formats, and the steps that use them (GOV-DOD-009, K080, K082, K084, K091, K099) | Playbook steps, two schemas | Approve |

**What depends on what.** V1, V2, V3, V5 and V6 are one system. If one of them is rejected, none of the five is applied until its text is corrected and shown again. V4 can be decided alone. If it is rejected, V1 is corrected and shown again, because it uses V4 for deviations.

**Count if all are approved:** four new mandatory rules. TASK-ENF-014 runs first and changes the totals too, so TASK-ENF-015 states them.

## 2. When it starts, and for whom

- **Connected projects only:** V1, V2, V3, V5 and the parts of V6 that say so. GOV-DOD-010 defines "connected". No project is connected today; the first one is step 4 of the design, which needs its own approval.
- **Every other project, this repository included:** the texts of GOV-DOD-007 to 009 stay as they are, apart from the sentences that name connected projects.
- **V4** applies everywhere, to deviations recorded after TASK-ENF-015 is merged.

Until step 4, `rule_verdict.py` only reports, and nothing stops a merge by itself. Until the gateway works, an agent can bypass it (ADR-005).

## 3. What the merged TASK-ENF-008 changed since the design

The design was written before D-130. Each difference, with the proposal:

| # | Design, section 5 or 7 | Rules today (D-130 to D-132) | Proposal |
|---|---|---|---|
| 1 | 442 mandatory and 62 recommended rules; 41 deviations that a reviewer confirms | 456 and 63; 42 | The texts name no totals |
| 2 | The author gives inputs; the command works out the results | The author fills in one results file and a reviewer confirms it | In a connected project the command works them out (V2). Elsewhere it stays |
| 3 | A result belongs to a hash of the application files | "Recorded by rule ID and commit" | Both, in a connected project (V2) |
| 4 | "Not applicable" needs a confirmed reason | Rules left out for the same trigger may share one reason | Keep the shared reason |
| 5 | No row for a result that is due at a later step | It does not stop the task, and is listed as due | Keep it; a new row of the merge table (V1) |
| 6 | A breach that is known now but due later is not mentioned | It is FAILED now | Keep it |
| 7 | Rules outside the marked 63 "can also stop a merge" | GOV-DOD-008 already says so for FAILED and for a reason that nobody confirmed | V1 adds rules with a blocking check, and areas that the owner adds |
| 8 | "Partly enforced" is a status | GOV-DOD-008 uses "fully" and "partly enforced" in reports | In a connected project, reports give the status instead (V3) |
| 9 | "Decided rule through `auth` or `legal`": the owner decides | GOV-DOD-007 says this for the 63 marked rules | Extended to every decided rule (V1) |
| 10 | The owner rules out a whole `auth` or `legal` facet | Since D-130 a reviewer may, when the words are only in text that the change leaves as it was | Keep it. The row of the merge table reads "when it was declared or the change touches it" |
| 11 | The verdict is attached with the report | "The other rules get no `rule_result` yet" | Changed for connected projects (V6) |
| 12 | GOV-DOD-007 and 008 change | They now carry duties for every project | Three separate rules for connected projects, so nothing changes for the others |

## 4. V1: what stops a merge (K014, MAJOR)

> ### GOV-DOD-010 · MUST
>
> In a connected project, the results of the rules decide whether a change may be merged. There, this rule takes the place of the result table of GOV-DOD-008 and of its points on several parts, on waivers and on rules that GOV-DOD-007 does not cover. The rest of GOV-DOD-008 stays.
>
> **Connected.** A project is connected from the date in its baseline file on the main branch, which cites the owner's approval (GOV-EXC-008). The connection does not expire with that approval. It ends only when the owner decides so in a recorded approval; removing or changing the file does not end it. A task whose approval record was on the main branch before that date finishes under GOV-DOD-008, for the files and the work that the record named then.
>
> **Which rules.** Every rule that applies to the change gets one `rule_result` (K013), mandatory or recommended. Each proof that the rule map names for a rule, main or "also needs", is a part of it, for each application file it applies to. Where the report of applicable rules names no changed file for a rule, the rule applies to all application files that the change adds or alters; if there are none, it has one part for the whole change. A part without an answer is NOT_RUN. Each part is one of two kinds:
>
> - **Decided:** the rule is covered by GOV-DOD-007; or a check that K100 lists as blocking covers this part; or the area of the rule is ENFORCED, or K100 lists it as decided.
> - **Listed:** every other part.
>
> **May the change be merged?**
>
> | Result of the part | Decided, REPORTING area | Decided, ENFORCED area | Listed |
> |---|---|---|---|
> | PASSED | Yes | Yes | Yes |
> | NOT_APPLICABLE, DEVIATION_RECORDED | Yes, when confirmed | Yes, when confirmed | Yes, when confirmed |
> | PROOF_NOT_AVAILABLE | Yes, when a reviewer who is not the author has confirmed the reason and answered for the rule, citing a file and line or a captured result | No | Yes, and listed |
> | FAILED | No | No | No |
> | NOT_RUN, BLOCKED, INCONCLUSIVE | No | No | Yes, and listed |
>
> - **Confirmed** means: by a reviewer who is not the author, and by the owner where GOV-DOD-007 or GOV-EXC-007 asks for that. While a NOT_APPLICABLE or a deviation is proposed and not confirmed, the change is not merged, for a listed rule too. The author may withdraw the proposal; the part is then NOT_RUN.
> - **Several parts.** The worst part decides, in this order: FAILED; an unconfirmed proposal; NOT_RUN, BLOCKED or INCONCLUSIVE; PROOF_NOT_AVAILABLE; DEVIATION_RECORDED; PASSED. Only a confirmed NOT_APPLICABLE part is left out of this order. A later answer of the same check or person replaces its earlier one, except FAILED (GOV-DOD-011), and an answer of a reviewer replaces the author's proposal. When the remaining answers for a part differ, the worst counts.
> - **Waiver and baseline.** A valid waiver (K015), or an entry of the baseline that the change does not touch (GOV-EXC-008), lifts only the breach in its own scope. Everything else still counts.
> - **Sign-in and legal.** When a decided rule applies through the `auth` or `legal` facet and its proof includes a review, the reviewer reports and the owner decides, as in GOV-DOD-007, whether or not a proof exists. Leaving out all rules of such a facet one by one is the same as ruling out the facet.
> - **Findings of a check that only reports.** For each finding that is new, or that is in a file that the change adds or alters and has no answer yet, a reviewer who is not the author says whether it is a breach. A breach is FAILED. Until each has an answer, the change is not merged.
> - **Work that may go first.** Work that GOV-EXC-008 allows before other work, or while a secret is exposed or authorization is missing, is stopped by breaches that the change itself adds, and not by the old ones.
> - **When it is due.** Results due before work starts, before design approval, during the run or before done are needed for the merge. So are those due before a report is accepted, when the change contains that report. Results due before a release, on a schedule or before an incident closes are listed as due later. A known breach stops the merge whenever it is due. The same table decides whether a later step, for example a release, may happen, with the results due at that step.
> - **Also needed for a merge:** a valid approval that covers every changed file, apart from the result records of GOV-DOD-011 (GOV-AUTH-004); an independent review with the outcome APPROVE that covers the application files as they are now (GOV-AUTH-011, CQ-REVIEW-008); and an answer to every open point of the report of applicable rules (GOV-DOD-009).
> - **Lists.** DEVIATION_RECORDED is listed by rule ID like the other results of GOV-DOD-008. Listed parts without an answer may be given as a number with a link.
>
> - **Concepts:** C063
> - **Sources:** docs/design/complete-standards-enforcement.md §7; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** A new run of `rule_verdict.py` on the commit under review gives the outcome that the task and the pull request state.
> - **Enforceability:** E-DET
> - **Checks:** CHK-RULE-VERDICT

"CHK-RULE-VERDICT" is added to the new rules by TASK-ENF-016, when the check exists. TASK-ENF-015 writes "—".

### GOV-DOD-008

One paragraph is added directly after the table: "In a connected project, GOV-DOD-010 says which rules get a result and what each result allows." Nothing else changes.

### K013, `rule_result` (MINOR)

| Value | Today | New |
|---|---|---|
| FAILED | (unchanged) | The same, then: "In a connected project also: a recommended rule applies, is not followed, and no deviation is proposed" |
| DEVIATION_RECORDED | - | Connected projects only: a recommended rule applies and was not followed, and the reason is recorded. It counts only when confirmed (GOV-EXC-007), and never as passed |

### K100 (MINOR)

**Today:** "**Rules that get a `rule_result` today:** the rules that GOV-DOD-007 covers. For the other mandatory rules, the task attaches the report of applicable rules (GOV-DOD-009). The owner decides when they get results too, and the change is recorded here."

**New:** the same text, then:

> In a connected project, every applicable rule gets a result (GOV-DOD-010).
>
> **Decided areas in connected projects.** The owner adds whole areas here, one by one. An area then includes the recommended rules of its document. The change is recorded here and in the decision log.
>
> | Area | Decided since | Decision |
> |---|---|---|
> | None yet | - | - |

## 5. V2: when a result counts (K014, same MAJOR version)

> ### GOV-DOD-011 · MUST
>
> In a connected project, a result counts only when `kb/tools/rule_verdict.py` can trace it to a stored check run, a reviewer's answer, the owner's answer, a waiver or the baseline. The command works out all results. Its output is stored unchanged as the results file of GOV-DOD-008.
>
> **Who may say what**
>
> - The author may propose NOT_APPLICABLE, DEVIATION_RECORDED or PROOF_NOT_AVAILABLE, state BLOCKED, and link to runs. "Passed", written by the author, does not count.
> - An answer or confirmation of a reviewer or the owner is a record of its own. It names the session or person, who is not among the authors of the change. An answer of the owner names the approval that holds it.
>
> **What a result belongs to**
>
> - It says whether it covers one change or the whole project, its commit, and the application files it covers (GOV-DOD-007), with their hashes. Harness records are not application files.
> - It keeps a hash of what it used from each record, and the version of its rule, map row, pass condition (K058), trigger patterns, conventions and check. From a task record it uses only what describes the work, not its state, evidence, review or verdict.
>
> **How long it counts**
>
> - A result for a change counts for each file it covers while that file stays the same. A result that covers all application files ends when any of them changes. A commit that changes only other records keeps results, and so does a squash merge that leaves the same application files.
> - A result for the whole project counts until a change raises its rule again. It stays current after that change only when the change has its own result for the rule: PASSED, or a confirmed NOT_APPLICABLE or deviation. A result for a change never creates one for the project. A confirmed deviation for the whole project also answers later changes, until the date on which it is looked at again; then it is NOT_RUN.
> - Every result ends when something that it used is different, or when its expiry date has passed. A result that depends on outside data expires after the time that K100 gives. An ended result is NOT_RUN.
>
> **What never goes away by itself**
>
> - FAILED does not end like the others. It ends only when the check that found it passes on the current files, or when a reviewer who is not the author records that it is fixed or was wrong, with evidence. The command lists every FAILED result that ended as wrong. A breach recorded in an earlier commit of the change still counts.
> - A record that cannot be read, or that another record names and that is missing, stops the merge. So does a change that removes a record of an open breach from the main branch. No error leads to a better result.
>
> The results of GOV-DOD-010, 011 and 012 come from the command's own run, not from a stored result.
>
> - **Concepts:** C063
> - **Sources:** docs/design/complete-standards-enforcement.md §7; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** A new run of `rule_verdict.py` on the commit under review gives the same results as the stored file, and each result other than NOT_RUN names the record it comes from.
> - **Enforceability:** E-DET
> - **Checks:** CHK-RULE-VERDICT

### K013, `rule_result` (MINOR)

One sentence is added under the table: "In a connected project, 'on the reviewed commit' and 'on this commit' mean that the result counts for that commit under GOV-DOD-011."

### K100 (MINOR)

> **Results that depend on outside data** expire in a connected project: CHK-DEPS-VULN after 7 days. A check that is added later and uses such data gets its time here.

Seven days is our proposal: it matches the weekly run in section 9 of the design.

## 6. V3: project status (K014, same MAJOR version)

> ### GOV-DOD-012 · MUST
>
> A connected project (GOV-DOD-010) has one `project_status` (K013). `kb/tools/rule_verdict.py` works it out; nobody writes it by hand. It is the first of these that fits:
>
> 1. **NOT_COMPLIANT:** at least one known breach has no valid waiver. It does not matter whether the breach is old or new, or in the baseline.
> 2. **FULLY_VERIFIED:** all of these are true:
>    - the conditions for "fully enforced" in GOV-DOD-008;
>    - every rule that applies to the whole project has a current result for the whole project (GOV-DOD-011): PASSED, a confirmed NOT_APPLICABLE or deviation, or a breach with a valid waiver;
>    - no record, evidence or approval that the status needs is missing or unreadable;
>    - the harness gateway's own check is required for every merge of the project.
> 3. **PARTLY_ENFORCED:** anything else.
>
> - A change that may be merged says nothing about the rest of the project. Only this status may say "fully verified".
> - The status is shown with its date, its commit, its number of valid waivers and baseline entries, and a "valid until": the earliest expiry among the waivers, approvals and results it rests on. After that date it is worked out again.
> - Reports about a connected project give this status, and not the words "fully enforced" or "partly enforced" of GOV-DOD-008.
> - A check that only reports is shown as reporting, never as enforcement.
>
> - **Concepts:** C063
> - **Sources:** docs/design/complete-standards-enforcement.md §7; docs/architecture/decisions/ADR-005-where-the-verdict-counts.md; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** Every status that a record or report gives for the project equals the output of `rule_verdict.py` at the commit it names, with its date and "valid until".
> - **Enforceability:** E-DET
> - **Checks:** CHK-RULE-VERDICT

**FULLY_VERIFIED cannot be reached today,** because the gateway does not exist yet. Before it does, results and reviewers' identities could be made with the owner's login.

### K013, new vocabulary `project_status` (MINOR)

| Value | Meaning |
|---|---|
| NOT_COMPLIANT | At least one known breach has no valid waiver |
| PARTLY_ENFORCED | No such breach is known, but something is missing, out of date or cannot be checked |
| FULLY_VERIFIED | Every rule that applies to the whole project has a current result, and the gateway guards every merge |

## 7. V4: deviations (K015, MAJOR)

**Today:** "A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver."

**New:**

> ### GOV-EXC-007 · SHOULD
>
> A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver, unless the rule map says so for that kind of task.
>
> A reviewer who is not the author confirms the justification. Where the `exception` column of the rule map says "reviewer and owner", the owner confirms it too. The record names who confirmed it and when. A deviation that is not confirmed is reported as open.
>
> A deviation covers the change it was recorded for. One that is meant to last for the whole project says so, and has a date on which it is looked at again. Deviations recorded before *date of the merge of TASK-ENF-015* need no confirmation.
>
> - **Concepts:** C062
> - **Sources:** D05§4; D05§13; decision-log D-24; docs/design/complete-standards-enforcement.md §5; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** The record names the rule, the reason, who confirmed it and the date; where the map asks for the owner, the owner's confirmation is in the approval register.
> - **Enforceability:** E-STRUCT
> - **Checks:** —

"SHOULD" stays the level, as today. Only in a connected project does an unconfirmed deviation stop a merge (GOV-DOD-010). The rule map lists 42 rules with "reviewer", 20 with "reviewer and owner" (security, privacy, legal, release, AI evaluation, tenant limits and log format; decision S2), and QA-STRAT-008, which needs a waiver on a FEATURE task because GOV-DOD-001 makes it mandatory there.

## 8. V5: baseline (K015, same MAJOR version)

> ### GOV-EXC-008 · MUST
>
> A connected project (GOV-DOD-010) lists the known breaches of its main branch in one baseline, so that a new breach stops a change and an old one is worked off. The file is `docs/registers/baseline.json` (format: `baseline.schema.json`). It also records the connection date and the first project status.
>
> - **Before other work.** Until the main branch has the connection date, a baseline that the owner approved, a conventions record (CQ-CONV-001) and a first project status (GOV-DOD-012), only work that creates them, or that fixes an exposed secret or missing authorization, may be merged. This does not hold for tasks that finish under GOV-DOD-008 (GOV-DOD-010). A new application has all of them before its first implementation; its baseline may be empty.
> - **First baseline.** It comes from an assessment of the main branch (K080): K071, every check including those that only report, and an answer for each finding.
> - **Later entries.** They are added only in one of these cases, as one batch that the owner approves:
>   1. a check starts to work or changes its version, and finds breaches that the main branch already has;
>   2. the main branch had the breach before the change; anyone may propose the entry. It says how the breach got there, for example through an expired waiver or a merge without the check;
>   3. a rule is new, or its text has changed.
> - **Proof.** For each entry, the breach itself is confirmed on the main branch: by a run of the check there, or, where no check exists, by the answer of a reviewer who is not the author. That the file or the line exists there is not enough. A breach that only the change contains is never accepted.
> - **Which entries count for a change.** Those on the main branch, and those that the change adds with that proof and the owner's approval. An entry that the change removes still counts as a known breach until the fix is confirmed.
> - **What it does not do.** It is not a waiver and excuses nothing. The project stays NOT_COMPLIANT until every entry is fixed or waived. When a change alters the code of an entry, that entry no longer protects it.
> - **Working it off.** Each entry has a finding, a task, an owner role and a date by which it is to be fixed. An entry past that date is shown as overdue with every status.
> - **Leaving.** An entry leaves when its breach is fixed, and the fix is confirmed as for any finding (GOV-EVID-006).
> - **Never in a baseline:** an exposed secret or missing authorization (GOV-EXC-005). A breach of a rule whose `exception` in the rule map is `none` counts as one, unless a reviewer who is not the author has recorded why it exposes no secret and leaves no authorization missing, and the owner has confirmed it. While such a breach is open, only work that does nothing else than fix it, or create what "Before other work" names, may be merged. This also holds for tasks that finish under GOV-DOD-008.
>
> - **Concepts:** C062
> - **Sources:** docs/design/complete-standards-enforcement.md §8; CICD-GHA-008; discovery/verdict-pack.md
> - **Origin:** decision
> - **Status:** approved
> - **Verification:** The baseline validates; each entry added by a change names its case, the run or answer that confirms the breach on the main branch, and the owner's approval; no entry is for a breach that may never be in a baseline.
> - **Enforceability:** E-DET
> - **Checks:** CHK-RULE-VERDICT

Today 37 rules have the exception `none`. Most are about secrets and authorization. Some are wider, for example personal data in logs (SEC-LOG-001) and access to preview addresses (SEC-VERCEL-002). For those, the owner can confirm that a breach exposes no secret and leaves no authorization missing; it then goes into the baseline like any other.

### K100, "How a check moves to blocking", step 4 (MINOR)

| Today | New |
|---|---|
| Existing violations are fixed or covered by waivers (K015) before the switch, so the first blocking run is green. | The same, then: "In a connected project they may instead be in the approved baseline (GOV-EXC-008); the check then blocks only new ones." |

An area still becomes ENFORCED only when its breaches are fixed or waived. That text does not change.

## 9. V6: formats and steps

### `kb/06-schemas/rule-result.schema.json` (new)

One file holds the results that one check run, one reviewer, the owner or the author gave at one time. Default place: `docs/registers/results/`.

| Field | Content | Required |
|---|---|---|
| `id` | `RES-` and a name | Yes |
| `scope` | `change` or `project` | Yes |
| `task_ids` | The tasks of the change | When the scope is `change` |
| `commit` | The commit it was made on | Yes |
| `covers` | `all`, with one SHA-256 over the paths and contents of all application files; or a list of application files, each with its hash | Yes |
| `source` | `kind` (`check`, `review`, `owner` or `author`) and `identity`: the check with its version and the command, or the session or person. A role alone is not enough | Yes |
| `approval_id` | The approval that holds the owner's answer | When the kind is `owner` |
| `recorded_at` | Date and time | Yes |
| `results` | One or more entries, below | Yes |

| Field of an entry | Content | Required |
|---|---|---|
| `rule_id` | The rule | Yes |
| `proof` | Which proof of the rule map it answers | Yes |
| `result` | `rule_result` (K013). For the kind `author`: only NOT_APPLICABLE, DEVIATION_RECORDED, PROOF_NOT_AVAILABLE and BLOCKED | Yes |
| `covers` | As above, when it differs from the file's | No |
| `confirms` | ID of the author's record that this answer confirms | When a review or the owner confirms a proposal |
| `finding` | ID in the finding register; or the check, the place and the hash of the code around it. An answer FAILED means a breach, PASSED means that it is none | When the entry answers a finding |
| `ends` | ID of the record with the FAILED result that this answer ends | When a reviewer records that a breach is fixed or was wrong |
| `versions` | `rule`, `map_row` and `patterns`, and where they were used `pass_condition`, `conventions` and `check`: a hash or a version each | Yes |
| `used` | For each record used: its path, the part used, and the hash of that part. May be empty | Yes |
| `evidence` | Evidence references as in the task schema | Yes; at least one for PASSED, FAILED and INCONCLUSIVE |
| `reason` | Text | For every result other than PASSED |
| `expires_at` | Date | When the result depends on outside data |
| `look_again_at` | Date | For a deviation that lasts for the whole project |

**One criterion of TASK-ENF-015 changes with this.** Its record says "A deviation without the person who confirmed it is invalid". Here, the author's proposal is a valid record that does not count, and the confirmation is a second record. The criterion becomes "A deviation without a confirming record of someone else never counts".

### `kb/06-schemas/baseline.schema.json` (new)

| Field | Content | Required |
|---|---|---|
| `connected` | `date` and `approval_id` | Yes |
| `baseline_approval_id` | The owner's approval of the first list, which may be empty | No. Without it, "Before other work" applies |
| `first_status` | `status`, `commit`, `date` and the path of the output | No. Same consequence |
| `entries` | List, may be empty | Yes |

| Field of an entry | Content | Required |
|---|---|---|
| `id` | `BSL-` and a number | Yes |
| `rule_id` | The rule | Yes |
| `found_by` | `check` with its version, or `review` | Yes |
| `place` | Either `file` with `context_hash`: SHA-256 of the lines of the breach with the three lines before and after, white space at the line ends left out. Or `project` with a description, for something that is missing or is not in a file | Yes |
| `finding_id`, `task_id`, `owner_role`, `fix_by` | Links, the role that works it off, and the date | Yes |
| `case` | `first-baseline`, `check-started`, `already-on-main` or `rule-changed` | Yes |
| `origin` | How the breach got there | When the case is `already-on-main` |
| `confirmed` | `commit` of the main branch, and the `result_id` that shows the breach there | Yes |
| `not_exposed` | IDs of the reviewer's and the owner's answers that the breach exposes no secret and leaves no authorization missing | When the rule map says `none` for the rule |
| `approval_id` | The approval of the batch | Yes |

An entry with the place `project` protects nothing when the change is about the missing thing itself. A reviewer decides that.

### Output of `rule_verdict.py`

The command writes nothing into the project. It prints a text for people, or JSON with `--json`, with: the commit; the harness version; the outcome for the change (`MAY_MERGE` or `STOPPED`) with each reason and rule ID; the project status with its date and "valid until"; the open rule IDs; and the records it used. TASK-ENF-016 fixes the format.

### K091 (task record)

One new optional field, `verdict`: `ref` (path of the results file), `commit` and `outcome`. Every existing record stays valid.

### GOV-DOD-009 (K014)

| Bullet | Today | New |
|---|---|---|
| **Reviewer** | A reviewer who is not the author runs it again on the commit under review, compares the two reports, and confirms the answers. | The same, then: "In a connected project the reviewer then runs `rule_verdict.py` on that commit, and its output is attached together with the report." |
| **Meaning** | The report shows which rules apply. It is never evidence that a rule is met. The marked rules get their results under GOV-DOD-007. The other rules get no `rule_result` yet. | The report shows which rules apply. It is never evidence that a rule is met. The marked rules get their results under GOV-DOD-007. In a connected project every other applicable rule gets a result too (GOV-DOD-010); elsewhere the other rules get no `rule_result` yet. |

### Playbook steps

| Document | Today | New | Version |
|---|---|---|---|
| K082, implementer step 6 | "for an application change, the report of applicable rules with the answers to its open points (GOV-DOD-009);" | The same, then "in a connected project also the author's proposals and links to runs, as a result record (GOV-DOD-011);" | MAJOR |
| K082, verifier step 4 | "...and confirm the answers to its open points (GOV-DOD-009)." | The same, then "In a connected project, record your answers as a result record of your own, including one for each proposal and each finding of a check that only reports, and run `rule_verdict.py` on the commit under review. The task is not VERIFIED while the outcome is STOPPED." | |
| K082, completion criteria | - | "Verifier: in a connected project, the output of `rule_verdict.py` on the commit under review is attached, and its outcome is MAY_MERGE" | |
| K084, LIGHT, "Marked rules in LIGHT" | "The approver's answer to the diff also answers the marked rules that need a review, and confirms the list of rules left out." | The same, then "In a connected project, the same answer also covers the other decided parts that need a review, the deviations and the findings of checks that only report. Each is shown by its ID before the approver answers. Listed parts that were not shown stay NOT_RUN." | MAJOR |
| K080, connection | - | "**Connect** (only with the owner's approval): record the connection date in the baseline file, make the conventions record, assess the main branch, propose the first baseline (GOV-EXC-008), have the owner approve it, and run `rule_verdict.py` for the first project status." Applied by TASK-ENF-017 | MAJOR |
| K099, T3 item 8 | "...PROOF_NOT_AVAILABLE or due later, and the number that are NOT_APPLICABLE (GOV-DOD-008); or "none"" | The same, then "in a connected project also DEVIATION_RECORDED, and the outcome of `rule_verdict.py`" | - |
| K014, item U12 | "...PROOF_NOT_AVAILABLE or due later, and says how many are NOT_APPLICABLE" | The same, then "; in a connected project it also names the deviations" | with V1 |
| K014, item U13 | "a complete report of applicable rules is attached, and its open points are answered" | The same, then "; in a connected project the verdict is attached too" | - |

## 10. The merge table, row by row

Each row of the table in section 7 of the design, and the text it follows from. "010" is GOV-DOD-010.

| Situation in a change | Merge | Follows from |
|---|---|---|
| A new breach of any rule, found by a working check or confirmed by a reviewer | Stopped | 010, FAILED, every column |
| Decided rule: the proof exists but is NOT_RUN, BLOCKED or INCONCLUSIVE | Stopped | 010, last row of the table |
| Decided rule: no proof exists yet | Allowed when a reviewer has answered with evidence | 010, PROOF_NOT_AVAILABLE, REPORTING |
| Decided rule through `auth` or `legal` whose proof includes a review; the owner has not decided | Stopped, whether or not a proof exists | 010, "Sign-in and legal" |
| No proof exists yet, in an area that is ENFORCED | Stopped | 010, PROOF_NOT_AVAILABLE, ENFORCED |
| Listed rule without an answer | Allowed, and listed | 010, last row, Listed |
| Missing approval, independent review of the change, or answer to an open point | Stopped | 010, "Also needed for a merge" |
| "Not applicable" without a confirmed reason | Stopped | 010, "Confirmed" |
| A whole `auth` or `legal` facet ruled out without the owner, when it was declared or the change touches it | Stopped | GOV-DOD-007, "Rules left out"; 010, "Confirmed" |
| Recommended rule not evaluated | Allowed, and listed; stopped once its area is decided | 010, last row; K100, "Decided areas" |
| Recommended rule with a deviation that nobody confirmed | Stopped | 010, "Confirmed"; GOV-EXC-007 |
| Finding from a check that only reports | Allowed after a reviewer has answered it; a breach is stopped | 010, "Findings" |
| Old breach that the change does not touch, in the baseline | Allowed | 010, "Waiver and baseline" |
| Old breach that is not in the baseline yet | Allowed once a reviewer or a check confirms that `main` has it and the owner approves the entry, in the same change | GOV-EXC-008, "Later entries" and "Which entries count" |
| The project has an exposed secret or missing authorization | Stopped, except for the work that fixes it or creates the baseline, conventions record or first status | GOV-EXC-008, "Never in a baseline"; 010, "Work that may go first" |
| Valid waiver | Allowed, and counted. Expired: stopped | 010, "Waiver and baseline"; GOV-EXC-003 |
| LIGHT change | The owner's one answer to the diff covers the review rows | K084, LIGHT |
| **New:** a result due at a later step | Allowed, and listed as due | 010, "When it is due" |
| **New:** the project has no approved baseline, conventions record or first status yet | Stopped, except for the work that creates them or fixes an exposed secret or missing authorization | GOV-EXC-008, "Before other work" (REQ-ENF-021); 010, "Work that may go first" |
| **New:** a record cannot be read, or one that is named is missing | Stopped | GOV-DOD-011, "What never goes away by itself" |

## 11. Rows for the rule map, and the mechanism of the new rules

| Rule | Applies when | Main proof | Also needs | Due | Evidence | Exception | Today |
|---|---|---|---|---|---|---|---|
| GOV-DOD-010, 011, 012 | `every-change` | Automatic check | Independent review | Before done | Tool run, review answer | Owner only | No check, until TASK-ENF-016 |
| GOV-EXC-008 | `every-change` | Automatic check | Independent review, owner approval | Before done | Tool run, review answer, approval | Owner only | No check, until TASK-ENF-017 |

A new mandatory rule needs a mechanism (K001 section 3.2). Until the check exists, the reviewer answers. In a project that is not connected, the rules are NOT_APPLICABLE. GOV-EXC-008 is also NOT_APPLICABLE to a change that leaves the baseline as it is, once "Before other work" is met.

| Rule | Question |
|---|---|
| GOV-DOD-010 | Does the outcome that the task states follow from the table of the rule, for every decided part, proposal and finding of this change? |
| GOV-DOD-011 | Does each result that counts name a stored run or an answer of someone who is not an author, for the files as they are now? |
| GOV-DOD-012 | Is every status that this change states for a project the output of `rule_verdict.py` at the commit it names, with its date and "valid until"? |
| GOV-EXC-008 | For each baseline entry that this change adds: which run or answer shows the breach on the main branch, and which approval covers the entry? |

## 12. Effect on three past changes

Measured with `rule_report.py` on three merged changes of this repository, as if it were connected.

| Change | Applicable rules | Need a result today | Decided under V1, at least in part | Listed only |
|---|---|---|---|---|
| D-128, a change to two programs | 269 mandatory, 45 recommended | 44 | 78 | 191 mandatory, 45 recommended |
| D-129, a new technology profile | 299 mandatory, 48 recommended | 52 | 86 | 213 mandatory, 48 recommended |
| D-130, a change to the report and two rules | 276 mandatory, 46 recommended | 45 | 79 | 197 mandatory, 46 recommended |

- **Extra work for people:** the 34 added rules are decided through a check that already runs on the records. The command is planned to answer that part, so nobody would write it.
- **New stops:** a finding without an answer, a proposal that nobody confirmed, a result made for other application files, and a damaged record.
- **A new version of the harness** can end stored results, because rules, map rows and checks change. How much has to be repeated is not measured.
- **Not measured:** the time a review takes. Step 4 of the design measures it on the first application.
- The three changes belong to one repository without screens, users or a database. An application raises other rules.

## 13. Evidence and limits (AI-INSTR-004)

- **`observed`:** the numbers in section 12, and the differences in section 3, read in K014 4.0.0 and K100 2.26.0. Every text under "Today" was compared with the knowledge base at 90cda85 and is there word for word, apart from parts left out with "..." or marked "(unchanged)". CQ-CONV-001 is approved (APR-ENF-016) and enters with TASK-ENF-014.
- **`reported`:** that listing old breaches separately makes it possible to connect an existing project. No trial ran.
- **What only the gateway can close.** Until it works, an agent with the owner's login can:
  - make up a check run, a reviewer's answer or an approval;
  - merge without the check, or rewrite the branch so that an earlier breach is no longer in it;
  - change the workflow or the version of the checker in the same change (THR-ENF-01).

  The command shows what it can see of this as a warning. That is why FULLY_VERIFIED needs the gateway.
- **Which files are application files** follows CHK-REPORT-ATTACHED, with its known limits: text that a website publishes from a `.md` file is taken for a document.
- **The hash of the surrounding code** can take an old breach for a new one, and the reverse. TASK-ENF-017 measures how often.

## 14. What happens after approval

The approval of these texts gets its own record. TASK-ENF-015 applies V1 to V6 except the K080 step, after TASK-ENF-014. TASK-ENF-016 builds the command, and TASK-ENF-017 the baseline and the K080 step.

| Change | Documents |
|---|---|
| MAJOR | K014, K015, K082, K084; K080 with TASK-ENF-017 |
| MINOR | K013, K100 |
| New | `rule-result.schema.json`, `baseline.schema.json` |
| Changed without a version of their own | K091, K099, `vocabularies.json`, `common.defs.schema.json` |

## 15. Review record

| Round | Reviewer | Outcome |
|---|---|---|
| 1, 2026-12-30, at c94a589 | Independent read-only agent session, top tier (CQ-REVIEW-007) | Request changes, general and security: 17 blocking findings. All are worked in here. The main change: connected projects get rules of their own, and GOV-DOD-007 and 008 keep their duties for every other project |
| 2, 2026-12-30, at 0384953 | The same reviewer | Request changes, general and security: 10 blocking sentences, no earlier finding left open. All are worked in here |
| 3, 2026-12-30, at ae260f4 | The same reviewer | Approve, general and security: all earlier findings closed. Three non-blocking points, worked in since |
| 4, 2026-12-30, at 392ec1d | The same reviewer | Approve, general and security: the three changed points are sound. For TASK-ENF-016: exempt a file from the approval only when it is in the results folder and valid, or is the command's stored output; count a fix's own tests and records as part of the fix |
