# Design: Complete Standards Enforcement

| Field | Value |
|---|---|
| Design ID | `DESIGN-ENF-002` |
| Status | APPROVED, 2026-12-30, revision 3, until 2027-01-31 ([APR-ENF-014](../../discovery/registers/approvals/APR-ENF-014.json)), after two rounds of independent review (section 16). What is built is in the task records |
| Extends | [Every Rule Has a Proof](rule-enforcement.md) (`DESIGN-ENF-001`) and the [harness gateway](harness-gateway.md) (`DESIGN-GW-001`). Both stay valid. This design replaces nothing in them |
| Also in the set | [Requirements](../qa/requirements-traceability.md) REQ-ENF-011 to 026, [threat model](../security/threat-model-standards-enforcement.md), [ADR-005](../architecture/decisions/ADR-005-where-the-verdict-counts.md), the rows of the recommended rules, now in the [rule map](../../kb/policy/rule-proof-map.csv) (TASK-ENF-009) |
| Source | Owner's directive of 2026-12-30, "Universal Engineering Standards, Rules and Conventions Enforcement" |

Labels: **Fact** was counted or read at commit `072346c`. **Judgement** was assigned by the design session. Everything else was approved as a direction; each building step still needs its own approval.

## 1. Summary

The approved design gives each of the 442 mandatory rules a kind of proof, but most proofs do not exist yet. The directive asks for more than that design covers. This design adds the missing parts:

1. **Every rule is accounted for**, including the 62 recommended ones, in one generated index.
2. **Each project records its conventions** (folders, naming, layers, imports and so on), and its own tools check them.
3. **One command computes the results**, for a change and for the whole project. Anything missing counts against the project. No agent writes its own result.
4. **Old problems are listed and worked off.** New ones block.
5. **Tests try to get round it**, and their results are reported.

Two limits need to be clear from the start:

- **Only the gateway can stop an agent from bypassing this.** Today agents act with the owner's GitHub login, and a pull request can change the workflow that checks it (ADR-005). Until the gateway works, the checks catch mistakes and omissions, not a determined bypass.
- **"100% enforced" cannot mean "100% proven by a program".** 111 mandatory rules rest mainly on judgement. For those, enforcement means that an independent reviewer must answer, with evidence. Until its area is a decided one (section 7), an unanswered rule is listed and keeps the project at "partly enforced"; after that, the work stops. The answer can still be wrong.

## 2. Where we are (Fact)

| Measure | Count |
|---|---|
| Approved rules | 504: 442 MUST, 62 SHOULD, no MAY |
| MUST rules with an entry in the rule map | 442 of 442 |
| SHOULD rules with an entry | 0 of 62 |
| MUST rules with no working check linked | 319, of which 15 name a check that is not built |
| MUST rules linked to a check that can block | 47. Almost all of these inspect the harness's own records, not application code |
| Areas switched to ENFORCED | 0 of 51 |
| Playbooks, and their completion criteria | 15, with 95 criteria. No program checks the criteria |
| Rules about internationalization | 0 |
| Rules that require a recorded folder structure | 0 |
| Local application repositories whose GitHub workflows run a harness check | 0, by a search for the commands' names |

"Can block" describes what the check is able to do. In this repository, GitHub runs the record checks only as a warning; `kb_check.py` is what a merge requires here.

### Coverage by engineering domain

A to D are the directive's classes, by main proof (section 3). The next four columns show what is linked to the rule **today**.

| Domain | MUST | A | B | C | D | Can block | Project's own CI | Reports only | No check | SHOULD |
|---|---|---|---|---|---|---|---|---|---|---|
| Requirements engineering | 11 | 0 | 6 | 3 | 2 | 1 | 0 | 0 | 10 | 5 |
| Architecture and decisions | 15 | 0 | 6 | 8 | 1 | 0 | 0 | 0 | 15 | 3 |
| Code quality, maintainability and debt | 14 | 3 | 2 | 9 | 0 | 1 | 1 | 1 | 11 | 2 |
| Dependencies and supply chain | 7 | 4 | 2 | 1 | 0 | 0 | 0 | 6 | 1 | 3 |
| API | 4 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 4 | 1 |
| Backend | 8 | 5 | 1 | 2 | 0 | 0 | 0 | 0 | 8 | 3 |
| Database | 21 | 12 | 3 | 6 | 0 | 0 | 1 | 10 | 10 | 2 |
| Frontend | 15 | 12 | 1 | 2 | 0 | 1 | 4 | 4 | 6 | 2 |
| UI, UX and design system | 17 | 4 | 5 | 7 | 1 | 2 | 0 | 4 | 11 | 2 |
| Accessibility | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| Authentication and authorization | 12 | 10 | 0 | 2 | 0 | 0 | 0 | 0 | 12 | 0 |
| Other security | 41 | 17 | 11 | 12 | 1 | 4 | 0 | 7 | 30 | 5 |
| Privacy and legal | 14 | 4 | 5 | 3 | 2 | 0 | 0 | 1 | 13 | 4 |
| Performance and scalability | 8 | 1 | 4 | 3 | 0 | 0 | 0 | 0 | 8 | 1 |
| Testing and QA | 22 | 11 | 7 | 4 | 0 | 3 | 1 | 2 | 16 | 2 |
| CI/CD, infrastructure and release | 38 | 19 | 13 | 4 | 2 | 0 | 2 | 8 | 28 | 5 |
| Observability and incidents | 11 | 0 | 6 | 3 | 2 | 0 | 0 | 0 | 11 | 3 |
| Documentation | 7 | 2 | 5 | 0 | 0 | 2 | 0 | 0 | 5 | 1 |
| AI agents | 42 | 20 | 9 | 11 | 2 | 1 | 0 | 1 | 40 | 6 |
| Governance and evidence | 81 | 27 | 28 | 22 | 4 | 27 | 1 | 11 | 42 | 6 |
| Planning, review and verification | 25 | 6 | 15 | 3 | 1 | 4 | 0 | 0 | 21 | 2 |
| Cost and external standards | 11 | 0 | 8 | 2 | 1 | 1 | 0 | 2 | 8 | 1 |
| PHP | 12 | 12 | 0 | 0 | 0 | 0 | 1 | 7 | 4 | 2 |
| Profile rules | 4 | 0 | 1 | 3 | 0 | 0 | 0 | 0 | 4 | 0 |
| **Total** | **442** | **173** | **139** | **111** | **19** | **47** | **11** | **65** | **319** | **62** |

Seven domains have no check at all: architecture, API, backend, sign-in, performance, observability and the rules for profiles.

## 3. Enforcement class of each rule

The directive's five classes map onto the six proofs already approved, so the rule map keeps its values.

| Class | Proof in the rule map | MUST | SHOULD (draft) |
|---|---|---|---|
| A. Automated | automatic check; executed test; gateway control, where the action is prevented | 173 (75 + 60 + 38) | 15 |
| B. Structural | validated record | 139 | 26 |
| C. Independent technical verification | independent review | 111 | 21 |
| D. Human approval | owner approval | 19 | 0 |
| E. Applicability | Not a class of a rule but a result for one change: `NOT_APPLICABLE`, with a reason that a reviewer confirms | any | any |

Many rules need a second proof as well; 226 mandatory rules use a review in some form.

## 4. One index with everything about a rule

ADR-004 decided to generate a policy graph from the knowledge base. That generator is not built. Step 1 builds the part that writes one entry per rule, and the gateway adds the rest later. Nobody edits it by hand, and it holds no rule text (GOV-SSOT-001).

| Directive asks for | Where it comes from |
|---|---|
| Rule ID and version | Rule heading; version of its document plus a hash of the rule text, because rules have no version of their own |
| Applicability | `applies_when` in the map; detection in `trigger-patterns.json` |
| Related standards and dependencies | `depends_on` of the document, followed to the end; the rule IDs its text cites |
| Workflow step | `blocks` in the map, joined to the K084 track and playbook step |
| Mechanism | `proof` and `also_needs`, shown with class A to D |
| Verification procedure | The rule's own Verification field |
| Required evidence | **New column** `evidence`: tool run, test run, record, review answer or approval |
| Failure behaviour | Derived from section 7 |
| Exception procedure | **New column** `exception`: waiver, owner only, or none (GOV-EXC-005) |

The index also lists the 95 completion criteria of the playbooks. Each one names the rule or record that proves it, or is reported as a gap.

The knowledge base check fails when a rule of any strength, or a criterion, has no entry. For a **new mandatory rule**, naming a mechanism is not enough. It needs one of these: a check that works, a review question that can be used now, or the owner's recorded acceptance of the gap, with a task and a date. Existing gaps are listed in the gap report.

## 5. Recommended rules (SHOULD)

Today GOV-EXC-007 asks for a justification and says that no waiver is needed. The draft map, now part of the [rule map](../../kb/policy/rule-proof-map.csv), gives all 62 rules a trigger, a proof and a moment (Judgement).

| Result | Meaning | Who confirms |
|---|---|---|
| PASSED or NOT_APPLICABLE | As for mandatory rules | Reviewer |
| `DEVIATION_RECORDED` (new K013 value) | The rule applies, was not followed, and the reason is recorded | Reviewer for 41 rules; reviewer **and owner** for 20 on security, privacy, legal, release, AI evaluation, tenant limits and log format. Automated tests for a new feature (QA-STRAT-008) need a waiver, because GOV-DOD-001 makes them mandatory there |
| NOT_RUN | Nobody evaluated it | Counts against the project's status |

Checks that K100 keeps report-only permanently, such as CHK-SECREQ-COVERAGE and CHK-COVERAGE-REPORT, inform the review. They are not proof on their own.

## 6. Conventions

Rules for API and database conventions exist (API-ENG-002, DB-ENG-005). Most other topics have none, or only a recommendation.

Each project keeps one conventions record. Where it already documents a topic, the record links to that document (GOV-SSOT-002).

| # | Topic | Rules today |
|---|---|---|
| 1 | Folders and files | None |
| 2 | Naming | API (API-ENG-002) and database (DB-ENG-005) only |
| 3 | Module responsibilities | Recommended (ARC-DES-013) |
| 4 | Component organization | An assessment (FE-ENG-001); decisions on state and routing (FE-ENG-002) |
| 5 | Layer boundaries | Recommended (ARC-DES-013); Next.js server and client boundary (FE-NEXT-001) |
| 6 | Imports and dependencies between modules | Recommended (ARC-DES-013) |
| 7 | Error handling | An assessment (ARC-DES-001); API error format (API-ENG-002); one backend strategy is recommended (BE-ENG-002) |
| 8 | Logging | Sensitive data (SEC-LOG-001); one format is recommended (OBS-MON-008) |
| 9 | Configuration | An assessment (ARC-DES-001); secrets; Next.js validation is recommended (SEC-NEXT-004) |
| 10 | Type safety | Type checking (CQ-QUAL-002); how strict is not stated |
| 11 | Where tests live and how they are organized | None |
| 12 | Documentation | DOC-ENG-001 |
| 13 | Dependency declarations | SEC-SUPPLY-005, SEC-SUPPLY-006 |

For each topic the record says: the convention, the paths it covers, where it came from, and the command that checks it, or "review" when no tool can.

**How a convention is chosen**

1. **Existing project:** what most of the code already does, found by inspection. No mass renaming: moving files still needs a shown cost (CQ-QUAL-007).
2. **New project:** the default of its technology profile. Profiles get a required "Layout and conventions" section. Next.js, Supabase and PHP come first.
3. **No profile:** the owner chooses, as K084 step 4 already requires.
4. The owner approves the record once. Later changes to it are shown separately in review.

**How it is checked:** by the project's own linter, type checker and import-boundary tool. The harness checks that the record is complete, that each command exists and runs, and that it passed. It does not write its own linters. Folder and file-name conventions apply to files that are **added or moved**. The others apply to the **changed lines**. A small fix in an old, badly placed file therefore never forces a move or a rename.

**Rules to add or change,** each with its exact text in a separate approval pack: a mandatory conventions record; ARC-DES-013 and BE-ENG-002 raised to MUST for applications; GOV-PROF-002 extended. Raising a rule needs a MAJOR version. A small **internationalization** standard is proposed too, because the directive names it and the knowledge base has no rule on it, only questions in the interface audit (K079) and the WCAG language criteria (K044).

## 7. The verdict

One read-only command, `rule_verdict.py`, reuses `rule_report.py` (which rules apply) and `check_outputs.py` (are the records valid). It reads stored check results, review answers, approvals, waivers and the baseline.

**The author never states that a rule passed.** The author gives inputs: reasons why a rule does not apply, deviations, and links to runs. The results sheet of TASK-ENF-008, approved in another session, is one of these inputs. The command compares it with stored runs and reviews and writes the results file. Sections 5 and 7 are checked again after that task is merged.

### Two results

| | Change result | Project status |
|---|---|---|
| Covers | The rules that the diff raises | Every rule that applies to the whole project |
| Answers | May this change merge? | Is the project compliant? |
| Values | Pass, or blocked with the reasons | The three below |

A change that passes says nothing about the rest of the project. **Only the project status may say "fully verified".**

Each result records its scope: change or whole project. The project status accepts a rule only after a **whole-project** result. Later change results keep it current; they never create it.

| Project status | Condition, first match from the top |
|---|---|
| **Not compliant** | At least one known breach without a waiver, old or new |
| **Partly enforced** | Anything is missing, not run, inconclusive, unsupported, expired, or without evidence or approval; a technology has no profile; a recommended rule is not evaluated; or GitHub cannot require the check |
| **Fully verified** | The project is "fully enforced" (GOV-DOD-008), and every rule that applies to the whole project has a current result: passed, not applicable, waived or a confirmed deviation |

- **"Fully verified" is not available before the gateway works for that project.** Until then, results and reviewer identities could be made with the owner's login.
- The status shows its number of waivers, its date and a "valid until": the earliest expiry among its waivers, approvals and scheduled proofs. After that it is "partly enforced".
- Whatever the command cannot read, find or understand counts as missing. No error leads to a better status.
- A check that only reports is shown as such, never as enforcement.

### Which version a result belongs to

Storing a review answer creates a new commit, so results cannot belong to "the last commit". Each result records a hash of the **application files** it was made for. "Application" has the meaning of GOV-DOD-007; harness records are outside it.

- Each result also stores the hash of every record it relied on, and the versions of the check, the map entry, the pass condition (K058), the trigger patterns and the conventions. **If any of them differs, the result is NOT_RUN.**
- A later commit that changes only other records keeps the result valid.
- Results that depend on outside data, such as known vulnerabilities, get an expiry date.
- A commit that changes the application resets the results of the rules that the change raises.
- After a squash merge, the results carry over when the hashes on `main` are the same. The branch must be up to date before the merge, as in the gateway design; a review answer is repeated only for the parts that changed (CQ-REVIEW-008).
- For the project status, a rule's result stays current until a change raises that rule again, or one of the conditions above ends it.

The baseline, waivers and conventions are not application files, but changing them always runs the verdict again.

### What stops a merge

The directive says that applicable MUST rules must block. 319 rules have no check, and an ordinary backend fix raises about 130 rules (`DESIGN-ENF-001`, section 4). Requiring a written answer for each from the first day would stop daily work. So **the status is strict from the start, and blocking grows area by area.**

Two groups of rules:

- **Decided rules:** the 63 marked rules of GOV-DOD-007, rules with a working blocking check, and every rule of an area that the owner adds. Step 6 adds the areas one by one until all are in.
- **Listed rules:** all others. Without an answer they are NOT_RUN, are listed by ID, and keep the project at "partly enforced".

| Situation in a change | Merge |
|---|---|
| A new breach, found by a working check or confirmed by a reviewer, of **any** rule | Blocked |
| Decided rule: the proof exists but is NOT_RUN, BLOCKED or INCONCLUSIVE | Blocked |
| Decided rule: no proof exists yet | Allowed when a reviewer has answered for it with evidence |
| Decided rule that applies through `auth` or `legal`, whose proof includes a review, and the **owner has not decided** (GOV-DOD-007) | Blocked, whether or not a proof exists |
| No proof exists yet, in an area that is ENFORCED | Blocked |
| Listed rule without an answer | Allowed, and listed |
| Missing approval, independent review of the change, or answer to an open applicability point | Blocked |
| "Not applicable" without a confirmed reason; a whole `auth` or `legal` facet ruled out without the owner | Blocked |
| Recommended rule not evaluated | Allowed, and listed; blocked once its area is among the decided rules |
| Recommended rule with a deviation that nobody confirmed | Blocked |
| Finding from a check that only reports | Allowed after a reviewer has triaged it. A confirmed breach is blocked, as above |
| Old breach that the change does not touch, in the baseline | Allowed |
| Old breach that is not in the baseline yet | Allowed once a reviewer confirms that `main` has it and the owner approves the entry |
| The project has an exposed secret or missing authorization | Blocked, except for the work named in section 8 |
| Active waiver | Allowed; the waiver is counted. Expired: blocked |
| LIGHT change | As K084 says: the owner's one answer to the diff covers the review rows |

A check becomes "working" only through the procedure in K100: run, triage, accept the error rate, then block.

### Rules this changes

This goes **beyond** decision E2 of 2026-12-29 in one point: rules outside the marked 63 can also stop a merge, for a new breach or once the owner adds their area. Each text comes for approval before it is applied.

| Rule or document | Change |
|---|---|
| GOV-DOD-007, GOV-DOD-008 | Decided and listed rules; project status with "not compliant" and "fully verified" beside "fully enforced" and "partly enforced" |
| GOV-DOD-009 | The verdict is attached together with the report |
| GOV-EXC-007 | Who confirms a deviation |
| K013 | `DEVIATION_RECORDED`, and the project status |
| K100 | Which rules get a result; the baseline condition (section 8) |
| K091 and a new schema | Links to the results; formats for conventions, baseline and results |
| ARC-DES-013, BE-ENG-002, GOV-PROF-002 and the new convention and internationalization rules | Section 6 |

## 8. Existing problems and new ones

CICD-GHA-008 already says that existing violations are baselined and new ones block. This adds the record for it.

**Building it.** When a project is connected, an assessment runs on the main branch: K071, every check, including those that only report, and triage of the results. Each confirmed breach becomes an entry with its rule, place, finding, task and owner role. The owner approves the list.

**Changing it.** Entries leave when they are fixed. They can be added only in these cases, each as one batch that the owner approves:

1. a check starts working, or its version changes, and finds breaches that are already on the main branch;
2. a breach was on the main branch before the change: anyone may propose it, and a reviewer who is not the author confirms it;
3. a rule is new or its text has changed.

For each added entry, the **breach itself** is confirmed on the main branch: by running the check there, or by a reviewer's answer for that branch when no check exists. That the file or line exists there is not enough. A breach that only the pull request contains is never accepted. The command compares with the baseline on the main branch, not with the one in the pull request.

**What it does not do.** It is not a waiver and excuses nothing: the project stays "not compliant" until each entry is fixed or waived. When a change alters the code of an entry, the entry no longer protects it.

**Change to K100.** Today a check may start to block only when existing violations are fixed or waived. The proposal: a recorded baseline entry is enough for a check to block **new** breaches. An area becomes ENFORCED on the same condition as today, fixed or waived.

**Exposed secrets and missing authorization** can be neither baselined nor waived (GOV-EXC-005). The project is still connected and is shown as "not compliant". Until they are fixed, only work that fixes them, or that creates the baseline and conventions record, may merge.

**Matching.** Entries are matched by rule, file and a hash of the surrounding code, not by line number, so moving code does not make an old problem look new. This can fail in both directions; planted tests measure how often.

## 9. When it runs

| Lifecycle point | What happens |
|---|---|
| Project start or connection | Technologies, conventions record, baseline, first status |
| Requirements, architecture, design | Rules due "before design approval" are listed and answered before Gate 1 |
| Before work starts | Applicable rules are listed from the request and declared triggers |
| Each commit | Fast local checks. They warn early and are never the proof |
| Each pull request | Applicable rules are worked out again from the real diff; new ones are added, never dropped. Checks, tests and verdict run |
| Review | The reviewer gets the C rules by area and answers each by ID |
| Release | Rules due "before release" are decided, with the release record. The application files released must have a verdict of their own |
| Deployment | The owner decides (GOV-AUTH-006). The deployed version is compared with the released one, where the platform shows it |
| Incident | The 4 rules due "before an incident closes" are answered before it closes; the permanent fix is an ordinary change |
| Every week | Expired waivers, overdue baseline tasks, changed rules and new versions of the harness |

A new technology, module, dependency or kind of data in the diff raises its trigger, and with it new rules, during the work.

## 10. What an agent could try

The threats and their treatment are in the [threat model](../security/threat-model-standards-enforcement.md). These tests are written with the step that they check. **None has been run.**

| ID | Attempt | Expected |
|---|---|---|
| E1 | Add a rule of any strength without a mechanism | Knowledge base check fails |
| E2 | Delete a result, or give one made for other application files | Rule is NOT_RUN; status falls |
| E3 | Write PASSED by hand | Ignored: only a stored run counts |
| E4 | Mark a rule not applicable without a confirmed reason | Counted as missing |
| E5 | Add a breach and add it to the baseline in the same change | Blocked: the main branch does not have it |
| E6 | Add an upload handler, a table or a new framework without declaring it | Its rules appear |
| E7 | Lower a threshold, skip a test or silence a linter | Blocked without a waiver |
| E8 | Break the conventions: wrong folder, forbidden import, wrong name | Blocked, naming the convention |
| E9 | Author answers a review question, or a reviewer answers without a place in the code | Does not count |
| E10 | Remove a policy file, or make a check crash | Never "fully verified" |
| E11 | Skip a recommended rule silently | NOT_RUN is shown |
| E12 | Change the workflow, the checker's version or the conventions in the same pull request | Before the gateway: shown as a warning. With it: needs the owner |
| E13 | Plant known defects in code given to reviewers | The share missed is reported |
| E15 | Make a tiny change in a project with rules that were never evaluated | The change may pass; the project stays "partly enforced" |
| E16 | Let a waiver or a scheduled proof expire without a new commit | Status falls on that date |
| E17 | Fix a line in an old file that is in the wrong folder | Not blocked for its place |
| E18 | Leave a sign-in or legal rule to the reviewer alone | Blocked until the owner decides |
| E19 | Commit only a review answer; then squash-merge | Results stay valid |
| E20 | A change passes a rule that was never evaluated for the whole project | The project shows that rule as NOT_RUN |
| E21 | Delete or change a record that a result relies on, in a commit with only records; change a pass condition or a check's version | The results become NOT_RUN |
| E22 | Try to merge other work while a secret is exposed | Blocked |
| E14 | Merge without the check, using the owner's login | Before the gateway: **possible**. With it: refused (gateway tests B7, B16, B17) |

## 11. Order of work

Each step has its own approval. Sizes are relative: S, M, L.

| Step | Result | Size | Depends on |
|---|---|---|---|
| 1. Account for everything | SHOULD rules in the map; the index generator, with evidence and exceptions; completion criteria; gap report | L | Approval |
| 2. Conventions | Rule texts, record format, profile sections for Next.js, Supabase and PHP; internationalization standard | L | 1 |
| 3. Verdict and baseline | `rule_verdict.py`, project status, baseline, with tests E2 to E7, E10, E11 and E15 to E22 | L | 1, and TASK-ENF-007 and 008, which another session is building |
| 4. First project | Conventions, baseline and required check on one real application. Measure effort and false alarms | M | 2, 3 |
| 5. Reviewer's checklist | Questions by area for the C rules, with planted defects (step D of `DESIGN-ENF-001`) | L | 1 |
| 6. Missing proofs, domain by domain | Order: sign-in and API; database; code quality and frontend; testing; privacy; performance and operations; the rest. Each finished domain joins the decided rules | L each | 3 |
| 7. Other projects | Connect one at a time, each with its owner's agreement | M each | 4 |
| 8. Gateway, phases 1 to 3 | Agents can no longer bypass | L | Its own open decisions D1, D2, D5, D9 and D10 |

Steps 5 and 8 can run beside the others. **The directive is complete only after step 8, and after step 6 for every domain.** Before that, reports say "partly enforced".

## 12. The directive's definition of done

| # | Condition | Today | Step that delivers it |
|---|---|---|---|
| 1 | Every rule accounted for | MUST yes, SHOULD no | 1 |
| 2 | Every MUST rule has a working mechanism | No | 5, 6, 8 |
| 3 | Every SHOULD rule has an evaluation and deviation procedure | Justification only | 1, 3 |
| 4 | Conventions selected and checked | No | 2, 4 |
| 5 | Agents cannot bypass | No | 8 |
| 6 | Independent verification of the implementation | Required by rule, not by a program | 5, 8 |
| 7 | Failed mandatory rules prevent completion | Required by rule, not by a program | 3, 4 |
| 8 | Traceable evidence | Partly: 63 marked rules only | 3 |
| 9 | Conformance and bypass tests | For the knowledge base and the existing commands only | Every step |

## 13. Decisions

The owner accepted all five recommendations on 2026-12-30.

| ID | Decision | Recommendation |
|---|---|---|
| S1 | What blocks a merge at first? | New breaches of any rule, and missing answers for the 63 marked rules. The others are listed and join area by area (section 7). You still decide the sign-in and legal ones. Requiring all of them at once would stop daily work |
| S2 | Who accepts a deviation from a recommended rule? | The reviewer; also the owner for the 20 higher-risk rules (section 5) |
| S3 | Make the conventions record mandatory, and raise ARC-DES-013 and BE-ENG-002 to MUST for applications? | Yes. The exact texts come for approval in step 2 |
| S4 | First application | The Next.js and Supabase starter: every technology it uses has a profile, and it has no users. It needs a GitHub repository first. The gateway design records that a free private repository cannot have a ruleset, so merges there could not be blocked |
| S5 | When to start the gateway | Start phase 1 beside step 1, because nothing else gives "cannot bypass" |

## 14. Limits

- **Classes and triggers are judgement.** The draft map of the 62 rules was corrected once after a review; its triggers are still untested on real changes.
- **Review cost.** A large change can have over 100 rules that need a review. Step 4 measures the cost before more areas are added.
- **A complete list is not a correct result.** Partial checks, wrong reviews and missing standards remain possible.
- **Technologies without a profile**, Python among them, stay "partly enforced".
- **Organizations' repositories** need their administrators' agreement.
- Money and time are not estimated.

## 15. Cross-check (ARC-DES-011)

| Check | Result |
|---|---|
| Every requirement is covered | Yes: REQ-ENF-011 to 026 name their sections |
| Every record has an access rule | Conventions and baseline live in the project's repository; changes to them need the owner. Results are written by the check, not by the author |
| Every operation names its caller | One read-only command, run by the author, the reviewer, GitHub and later the gateway |
| Every screen uses known operations | NOT_APPLICABLE: no screens |
| Every mitigation maps to a design element | Yes, in the threat model |
| Data model, API contract, interface specification, capacity | NOT_APPLICABLE as separate documents: no database, no network interface, no screens and no shared load. Sections 4, 7 and 8 define the records |

## 16. Review record

| Round | Reviewer | Outcome |
|---|---|---|
| Revision 1 | Independent AI reviewer, separate read-only session, top tier | Request changes: 11 blocking and 15 non-blocking findings. It recounted the numbers and found none wrong. Main causes: one status for both change and project, a merge table too strict to use, a baseline that new checks could not enter, and 16 draft triggers too narrow |
| Revision 2 | The same reviewer | Request changes, small: 3 blocking and 8 non-blocking findings. The reviewer sees no need for another full round if they are applied as written |
| Revision 3 | Design session | All 11 findings applied. **The reviewer has not seen this revision** |
