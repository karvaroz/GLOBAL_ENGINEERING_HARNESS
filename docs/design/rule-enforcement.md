# Design: Every Rule Has a Proof

| Field | Value |
|---|---|
| Design ID | `DESIGN-ENF-001` |
| Status | APPROVED, 2026-12-29, revision 3, until 2027-01-31 ([APR-ENF-001](../../discovery/registers/approvals/APR-ENF-001.json)). What is built so far is in the task records |
| Extends | [Harness gateway](harness-gateway.md) (`DESIGN-GW-001`), sections 3, 5 and 8. It fills what `kb/policy/gates.json` would hold |
| Data | [rule-proof-map.csv](../../kb/policy/rule-proof-map.csv): one row per mandatory rule. [rule-triggers.csv](../../kb/policy/rule-triggers.csv): when rules apply and how that is detected. Both moved to the knowledge base with TASK-ENF-001 |
| Source | Owner's directive of 2026-12-29: no agent may silently disregard an applicable standard, convention or requirement, for any technology or type of application |

Labels: **Fact** was counted from the knowledge base at `e20dd08`. **Judgement** was assigned by the design session. **Proposal** was approved with the design as a direction; each building step still needs its own approval.

## 1. Summary

The harness has 439 mandatory rules. The map gives each one a proof, the moment when that proof is required, and the kind of work it applies to. A task is done only when every rule that applies has its proof, a recorded reason why it does not apply, or a waiver. While proofs are still being built, a missing one is listed openly (section 6).

The rules stay where they are. The map holds IDs, never rule text (GOV-SSOT-001).

## 2. What exists today

| Linked check today (Fact) | Rules |
|---|---|
| No check | 302 |
| Reports only | 58 |
| Can block | 46 |
| In the catalog, but not built | 12 |
| Follows the project's own CI | 11 |
| Reports only, permanently by decision | 6 |
| Names a check that the catalog does not have | 4 |

- **No harness check that can block inspects an application's code.** The 46 rules rely on checks of harness records or of the knowledge base. The project checks (catalog group C) report only, or follow the project's own CI. A project's own CI may still block, for example in a project created from a starter.
- API, backend, database, frontend, performance and observability have 32 mandatory rules together, and none has a linked check.
- A linked check can cover only part of its rule. The map does not show how much (section 11).
- Five check names used by rules are missing from the catalog: CHK-DELETION-NAMED-APPROVAL, CHK-FIX-HAS-REGRESSION-TEST, CHK-PROD-EVIDENCE-SOURCE, CHK-READONLY-NO-WRITES and CHK-REVIEWER-NOT-AUTHOR.

## 3. Six kinds of proof (Proposal)

| Proof | What counts | Who produces it | Rules, main proof |
|---|---|---|---|
| Gateway control | The action is impossible, or happens only through the gateway | Gateway | 38 |
| Automatic check | A tool ran on the exact commit and passed | Gateway | 75 |
| Executed test | A test ran against the built app and passed; its output is stored | Verifier | 60 |
| Validated record | Required fields are present, links resolve, and referenced files exist | Gateway | 137 |
| Independent review | A reviewer who is not the author answers for that rule ID, citing files and lines | Reviewer | 110 |
| Owner approval | The owner approves the named item outside the agent's reach | Owner | 19 |

249 rules also name further proofs, and then all are required. The exception is a check that K100 keeps report-only permanently: it informs the review and does not have to pass. The author's own statement is never proof (REQ-GW-007).

- A validated record shows that something was written down, not that it is true. That is why 62 of the 137 also need a review.
- **Sign-in, permissions and legal judgement belong to the owner** (gateway design, section 3, rule 9). When a review row applies through `auth` or `legal`, the reviewer reports and the owner decides, once for the whole group.
- **Tests that need a running app** need an environment the owner has authorized (GOV-AUTH-003), and the gateway's verifier has no network. Unit and database tests that run without a network can run there. All others stay "no proof available" until such an environment is designed. A restore test needs an authorized person.

## 4. Which rules apply (Proposal)

1. The gateway combines the declared triggers with those found in the real diff (REQ-GW-003). [rule-triggers.csv](../../kb/policy/rule-triggers.csv) defines each trigger and how it is detected. It uses K084's facet names and adds narrower ones.
2. The gateway lists the matching rules before work starts and again on the final diff. New matches are added, never dropped.
3. **Every trigger that was not raised is listed too**, with a short reason. The reviewer confirms the list against the diff. Without this, a trigger nobody thought of would leave no trace.
4. A changed path that no trigger explains is UNRESOLVED and blocks (REQ-GW-004).
5. A single rule leaves the list only with a recorded reason that the reviewer confirms (GOV-EVID-008). Only the owner can rule out a whole facet.
6. When it is unclear whether a rule applies, it applies.
7. **Unsupported technology is reported before work starts.** Profiles exist for Next.js, PHP, Supabase, Vercel, GitHub Actions and Claude Code. For any other technology the general rules still apply, and the owner chooses whether to continue (E3).
8. Security rules do not wait for someone to notice a security topic. For example, "does every endpoint require sign-in?" applies to every API, data or backend change, not only to changes marked as sign-in work.

Rules that apply to example changes, counted from the map:

| Change | Rules | With a review | With the owner |
|---|---|---|---|
| Question or read-only run | 42 | 24 | 1 |
| Interface change, Next.js | 153 | 70 | 7 |
| Backend bug fix | 132 | 61 | 6 |
| New API with table and sign-in, Next.js and Supabase | 215 | 100 | 16 |
| New full SaaS on Next.js, Supabase and Vercel, with payments, uploads and personal data | 358 | 180 | 33 |

"With the owner" counts rules, not interruptions, and does not include the group decisions of section 3. **LIGHT changes** keep K084's short procedure: automatic proofs run as usual, and the owner's review of the diff answers the review rows. Runs that change nothing do not get the `every-change` rules. They get `every-run`, `read-only-stage` and any other trigger raised, such as `assessment`.

## 5. When proof is required (Proposal)

| Moment | Rules |
|---|---|
| During the run | 31 |
| Before work starts | 37 |
| Before done | 255 |
| Before release | 25 |
| Before design approval | 38 |
| Before a report is accepted | 41 |
| On a schedule | 8 |
| Before an incident closes | 4 |

A report counts as done when it is accepted. Results use the K013 test results: PASSED, FAILED, BLOCKED, INCONCLUSIVE or NOT_RUN. A new commit sets them back to NOT_RUN (REQ-GW-008). A scheduled proof counts only while its last result is PASSED and within its interval. Otherwise it is treated as missing.

## 6. While proofs are still being built (Proposal)

An area (for example API) is either **reporting** or **enforced**. The owner switches it, following K100's procedure. **Reporting never relaxes** a gate of the gateway design, a check that already blocks in K100, or a project's own CI. Those block from the start.

| | Reporting | Enforced |
|---|---|---|
| Rule has a working proof | Result is shown | Must be PASSED, NOT_APPLICABLE with a reason, or waived |
| Rule has no working proof yet | `PROOF_NOT_AVAILABLE`: a reviewer answers for the rule with evidence, and the task and pull request list it by ID. The owner sees the list before merging | Cannot happen: an area is switched only when all its proofs work |
| A breach is found | Handled as today: fix it, or a waiver (GOV-EXC-001) | The same, and it blocks |

`PROOF_NOT_AVAILABLE` is a new value in K013. It is never shown as passed. It says that nobody has shown whether the rule is met, which differs from a known breach. A known breach always needs a waiver.

## 7. Rules that say "assess" (Proposal)

63 rules ask for an assessment. An example is SEC-AUTHN-001: assess whether every protected endpoint requires authentication. Read literally, an agent complies by writing the assessment, even when the answer is no.

| When building or changing an app | Rules |
|---|---|
| The **result** must pass | 43 |
| The analysis must be complete and each finding settled, because there is no single right answer | 20 |

The column `assess_rule_when_building` holds the choice. In an audit, the literal reading stays. The first group widens an obligation, so it needs the owner's approval and a MAJOR version (E1). Each rule in it also needs a stated pass condition before it can block, for example what "rate limiting is adequate" means.

## 8. How review stays honest (Proposal)

110 rules rest mainly on judgement, and 223 use a review in some form. No script can settle those.

- The reviewer gets only the rules that apply, and answers each by ID. An unanswered rule is NOT_RUN.
- An answer without a file, line or captured result does not count.
- Large lists are split by area, so one session never answers for everything.
- The reviewer is tested regularly with planted defects. The share it misses is reported.
- An AI review is reported as an AI review. It lowers risk; it does not prove correctness.

## 9. Order of work (Proposal)

| Work, by main proof | Rules |
|---|---|
| Add to the reviewer's checklist | 110 |
| Define required fields and validate them | 101 |
| Define the test, run by the verifier | 60 |
| Triage a report-only check, then make it block | 49 |
| Build into the gateway | 38 |
| Run an existing blocking check at the gate | 30 |
| Build a missing check | 26 |
| Add an owner's gate | 19 |
| Let the gateway run a check that the project's CI runs today | 6 |

| Step | Content | Can start |
|---|---|---|
| A | Map and triggers in the knowledge base, with checks that keep them complete. Draft of the exact rule changes for E1 to E3, for the owner to approve | After approval, before the gateway exists |
| B | Report per project: which rules apply and which have a check. It blocks nothing and does not read test results yet | After A |
| C | Existing checks: triage results, then block. A record that ties each result to a rule and a commit | After A, in small batches |
| D | Reviewer checklist by rule ID, with planted defects | After A |
| E | Tests for API, data, sign-in, accessibility and load | After an app type is chosen |
| F | Gateway enforces the results | Gateway phases 2 and 3 |

Steps A to D need no gateway. Until F, an agent outside the gateway can still ignore the result, and only the project's protected branch can stop it.

A project is **fully enforced** only when every applicable rule has working proof, every technology it uses has a profile, and partial checks have been confirmed to cover their rules. Otherwise the report says **partly enforced** and lists what is missing.

## 10. Requirements and tests (proposed)

| ID | The system | Test |
|---|---|---|
| REQ-ENF-001 | has exactly one entry for each approved mandatory rule, with a defined trigger | Add a mandatory rule without an entry, and an entry with an undefined trigger: the KB check fails for both |
| REQ-ENF-002 | names only checks that exist, with their real mode | Name an unknown check: the KB check fails |
| REQ-ENF-003 | lists every applicable rule before work starts and again on the final diff | A diff with an undeclared migration adds the `data` rules |
| REQ-ENF-004 | in an enforced area, blocks done while an applicable rule has no proof, reason or waiver | Remove one result: done is refused, naming the rule |
| REQ-ENF-005 | rejects a review answer without evidence, or from the author | Submit both: neither counts |
| REQ-ENF-006 | reports unsupported technology before work starts | Start a project with a technology without a profile: it waits for the owner |
| REQ-ENF-007 | never reports "fully enforced" while a proof is missing | Take one proof away: the status changes |
| REQ-ENF-008 | measures how many planted defects each check and reviewer finds | A planted defect that is missed appears in the report |
| REQ-ENF-009 | lists the triggers that were not raised, with reasons, for the reviewer | Add an upload handler without declaring `file-upload`: the reviewer's step cannot finish until it is settled |
| REQ-ENF-010 | shows rules without a working proof in the task and pull request | Submit work in a reporting area: the list appears and nothing in it reads as passed |

## 11. What this does not solve

- **The assignments are judgement**, by one session and corrected by one reviewer. A trigger that is too narrow leaves a rule out. Section 4, points 3 and 4, limits that risk but does not remove it.
- **Partial checks.** For each linked check, someone must still confirm how much of the rule it covers.
- **Missing standards.** The map covers only rules that exist. Technologies without a profile, internationalization and production operations have gaps.
- **SHOULD rules.** The 62 recommended rules are not mapped.
- **The gateway's limits stay:** production deployment, reading secrets and projects whose tests need Docker are outside its first version.
- **Effort and cost are not estimated.** Reviews use model tokens, and the example counts suggest several review passes for a large app.

## 12. Decisions

The owner accepted all four recommendations on 2026-12-29.

| ID | Decision | Recommendation |
|---|---|---|
| E1 | For building work, must the result of an "assess" rule pass? | Yes, for the 43 rules marked so |
| E2 | What happens to rules whose proof is not built yet? | Section 6: allow the work, list those rules openly, and enforce area by area. Blocking everything at once would stop all work. A yes also accepts the new K013 value, which still goes through the normal rule-change procedure |
| E3 | Technology without a profile | Stop before work starts and ask the owner: write the profile first, or continue with the general rules only and the status "partly enforced" |
| E4 | What to build first | Steps A and B: complete map, then the report |

The approval allows planning steps A and B: [TASK-ENF-001](../../discovery/registers/tasks/TASK-ENF-001.json) to [TASK-ENF-003](../../discovery/registers/tasks/TASK-ENF-003.json). It changes no rule, no check's mode and no project.

## 13. Review record

| Round | Reviewer | Outcome |
|---|---|---|
| Revision 1 | Independent AI reviewer, separate read-only session, top tier | Request changes: 7 blocking and 8 non-blocking comments, about 85 row corrections. Main cause: triggers too narrow, so rules would have been skipped silently |
| Revision 2 | The same reviewer | Request changes, small: 3 blocking and 5 non-blocking comments. The reviewer sees no need for another full round if they are applied as written |
| Revision 3 | Design session | All 8 comments applied. The reviewer later confirmed them in the review of the commit that publishes this design |

Not covered by the review: the wording of every rule was not read in full, and no check was run to confirm the catalog's notes.

## Appendix: triggers used in the examples

- Question or read-only run: `every-run read-only-stage`
- Interface change, Next.js: `every-run read-only-stage every-change ui stack:nextjs`
- Backend bug fix: `every-run read-only-stage every-change backend bug-fix`
- New API with table and sign-in, Next.js and Supabase: `every-run read-only-stage every-change new-behaviour api data auth significant-decision stack:nextjs stack:supabase`
- New full SaaS on Next.js, Supabase and Vercel, with payments, uploads and personal data: `every-run read-only-stage every-change new-behaviour api data auth ui substantial-ui backend money personal-data legal integration delivery dependency performance new-system-or-module significant-decision planning project-setup release file-upload paid-service new-infrastructure delegation dynamic-test stack:nextjs stack:supabase stack:vercel stack:github-actions`
