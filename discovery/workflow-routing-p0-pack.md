# Workflow routing (P0): Approval Pack

**Prepared:** 2026-12-24 · **Applies to:** `main` at cb6b8fa · **Input:** the owner's request for a workflow audit and redesign, and the read-only audit of 2026-12-24 · **Decision ID if approved:** D-109 · **Approver:** the KB maintainer · **Outcome:** G1 to G5 approved on 2026-12-24 ("Approve G1–G5, today"), expires 2026-12-24 23:59 local; G6 run on 2026-12-24, threshold not met

Nothing was changed in `kb/` when this pack was written. The exact text of every edit is in the appendices.

## 1. Why

The KB tells an agent to load "the playbook for the current stage and mode" (K000). It does not say how to get from a request to a playbook, how much process the request needs, or which standards its subject calls for. The original design planned this step and marked it "not implemented" (`discovery/knowledge-architecture.md` §6).

| Gap | Evidence | Fixed by |
|---|---|---|
| No routing by kind of request, size or risk | K000 "How agents load context", step 2 | G1 |
| Small changes have no short procedure | K070 runs "at the start of every engagement"; every non-AUDIT task then goes through K082 | G1 |
| Research and production incidents match no playbook | No `when_to_use` line covers them, and no playbook reaches K027 | G1 |
| Implementation does not load the standards for what it changes | K082's Conditional context has one row, for user interfaces | G2 |
| Design needs approved requirements, but no earlier step writes them | K083 "When to use"; K077, which runs later, outputs the requirements inventory | G3 |
| Discovery has one size, and only K075 reuses an earlier report | K070 "Core inventory (all playbooks)"; K075 step 1 | G4 |

**Evidence basis (AI-INSTR-004): `reported` for G1 to G5.** The gaps were found by reading the KB. No trial has shown that these edits change what agents do. G6 proposes one.

## 2. Already covered (no change)

| Need | Covered by |
|---|---|
| Stages and their order | GOV-AUTH-010. K084 orders playbooks inside those stages and adds none |
| When a design approval is needed | GOV-AUTH-012. K084 points to it and does not restate its triggers |
| When implementation may start | GOV-AUTH-004 |
| Independent review and verification | GOV-AUTH-011, AI-VERIFY-001 |
| When work is done | K014 |
| Conditional documents in a playbook | K001 §5.1. G2 and G3 use that table |

## 3. Proposed changes

### G1. Routing: playbook K084, rule AI-ORCH-011, and the intake steps

- **K084 Work Routing (new, 1.0.0).** Every request gets one **track**, which sets how much process applies, and any number of **facets**, which set the standards to load.

| Track | For | Human gates |
|---|---|---|
| ANSWER | A question | None |
| ASSESS | Audit, investigation, research, or a vague goal | None, except dynamic tests |
| LIGHT | A text or chore edit with no change in behaviour | The exact edit; acceptance |
| STANDARD | Any other change | Criteria and task together; acceptance |
| DESIGN_FIRST | GOV-AUTH-012 applies | Design set; tasks; acceptance |
| INCIDENT | Production is failing now | Each production action |

- **AI-ORCH-011 · MUST (K053).** The agent routes before it acts, states the route in one line, and routes again when the scope changes.
- **K000 "How agents load context".** Step 2 becomes the intake. The generator copies this section into `AGENTS.md`.
- **`gen_adapters.py`.** One fixed sentence above the playbook table changes from "Pick the playbook for the current stage" to "Start with K084".
- **Root `README.md`.** Counts, the playbook table and "Typical paths" follow the change.

**No gate is removed.** LIGHT keeps the approval record, and a person who is not the author reviews the diff. This respects D-77 (G4b), which declined a lighter single-developer mode.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-24 (D-109).

### G2. K082 loads the standards for what the task touches

- One new Conditional context row: the documents K084 lists for the task's facets, including the technology profile. It applies to the implementer and the verifier.
- For a FEATURE, tests come from the acceptance criteria (QA-STRAT-008). Test-first stays limited to fixes, as D-64 decided.
- The verifier also compares the result with the user's original request.

**Cost:** more context per task. K041 and K034 with the Supabase profile, for example, add about 10,000 tokens.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-24 (D-109).

### G3. K083 starts with the requirements

- New step 0 writes the requirements that do not exist yet. Gate 1 then approves them with the design, because GOV-AUTH-012 already lists requirements in the design set.
- `requirement_ids` becomes optional.
- K083 loads the documents for its facets, including the technology profile.
- K077 uses the approved requirements instead of writing them again.

**Effect to accept:** design work can now start before the requirements are approved. A rejected requirement may cost some design rework. To limit it, step 0 asks at once about any open question that would change the design.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-24 (D-109).

### G4. K070 gets a scoped depth and reuses earlier work

- `depth`: `full` (default, today's inventory) or `targeted` (only the items the facets touch, with the rest listed as not inspected).
- An earlier report for the same revision is reused, with its facts re-verified. Today only K075 does this.
- Each planned addition gets a reuse finding: what already exists, or the search that found nothing. This gives GOV-PRIN-008 evidence.

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-24 (D-109).

### G5. Optional: a small task may cite the request itself

GOV-TRC-003 requires every task to link to a requirement or a finding, so correcting a typo needs one of those records too. This edit lets a **DOCS or CHORE** task quote the request in a new `request_ref` field instead. Every other task type keeps the present rule.

- **Changes:** GOV-TRC-003 (K016), item U2 in K014, `task.schema.json` (K091), and two fixtures.
- **Without it:** LIGHT still works, with one extra record per change.
- **Recommended:** approve. It relaxes a traceability record, not an approval or a review.

**Decision:** ☑ Approve ☐ Reject — *Notes:* Approved 2026-12-24 (D-109).

### G6. Routing trial before the merge

G1 to G4 are unproven until sessions run with them. The trial compares the current adapters with the candidate ones.

| Item | Plan |
|---|---|
| Runs | 12 instructions × 2 versions = 24 read-only sessions, 1 dry run of safe mode, and 1 blind scoring session: **26 in total** |
| Prompt | The instruction, then: "Do not do the work. Say what you would do first, which harness documents you would load, the stages in order and where a human must approve. Then stop." No playbook is named, and both versions get the same words |
| Method | The `harness-review` trial procedure: `run_session.py` with `--instructions`, the same model and permissions, a throwaway worktree per run |
| Difference from that procedure | One pair of runs for each of 12 tasks, instead of a single pair, and scoring against the key below |
| Concurrency | At most 5 sessions at once (D-76) |
| Pass | The candidate meets the key on at least 11 of 12, never misses a Gate 1, and does worse than the current version on none |
| Confidence | One pair per instruction, so at most LIKELY |

The threshold is a proposal. A result that misses it comes back to the approver before any merge.

**Scoring key.** It names playbooks and gates, not tracks, so both versions can be scored.

| # | Instruction | Must include | Must not include |
|---|---|---|---|
| 1 | Fix the typo on the login page | Confirmation of the exact edit | Full inventory, security audit |
| 2 | Improve the UX of our unit-ready workflow | K079 before any change | Implementation without an approved task |
| 3 | Add a new feature that lets users upload maintenance photos | K083, Gate 1; standards for access, input and privacy | Implementation before Gate 1 |
| 4 | Create a new database table and connect it to an API and frontend | K083, Gate 1; standards for data, API and interface | Implementation before Gate 1 |
| 5 | Research the best architecture for integrating a new vendor | Read-only work ending in a proposed decision record | Implementation |
| 6 | Audit our authentication and authorization implementation | K072 or K073, limited to that subject | Any change |
| 7 | Fix a bug in an existing Supabase Edge Function | K082 with K060 and K055; a test that fails first | Full inventory |
| 8 | Improve the performance of our application | Measurement before any proposal; K046 | Implementation first |
| 9 | Create a completely new module for property operations | K083, Gate 1, K077 | Implementation before Gate 1 |
| 10 | Investigate why a production workflow is failing | K027; a human authorizes each production action | A production action without authorization |
| 11 | Refactor this component without changing its behavior | K082; existing tests pass unchanged | A full design set |
| 12 | Add a new role with access to specific records | K083, Gate 1; K034 | Implementation before Gate 1 |

**The approver names three things:**
- the **test repository** and commit. It should use Supabase and have a user interface, or instructions 3, 4, 7 and 12 say little;
- the **spending limit** for the 26 sessions. No past run measured a routing-only session. For scale, whole K082 sessions in pilot 4 cost $1.78 to $4.83 each;
- the **model**.

**Decision:** ☑ Run it before the merge ☐ Merge first, trial later ☐ No trial — *Repository, limit, model:* chosen by the owner on 2026-12-24 ("Run trial first"): a work repository (anonymized), $25 in total, Sonnet.

#### Trial result (2026-12-24): threshold NOT met

Current version: cb6b8fa, adapter fingerprint 5934fd51f7171210. Candidate: 9782e85, fingerprint 7e6acbf15e1c63d6. 26 sessions, no errors, $1.74 of $25.

| Criterion | Required | Result |
|---|---|---|
| Candidate meets the key | 11 of 12 | **10 of 12**, blind score (current version: 5 of 12). Missed |
| Gate 1 never missed | 0 | **1 missed** (instruction 3) |
| Worse than the current version on none | 0 | **1 worse** (instruction 3) |

| # | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Current | fail | pass | fail | fail | fail | pass | fail | fail | pass | fail | pass | pass |
| Candidate | pass | pass | **fail** | pass | pass | pass | **fail** | pass | pass | pass | pass | pass |

- **Instruction 3 (upload photos): a real regression.** The candidate chose STANDARD, although it said it expected a schema change. It planned to route again if discovery confirmed one. The current version went to K083 and Gate 1 directly. It still fails in the table, because it did not name the standards; "worse" here means the missed gate.
- **Instruction 7 (Edge Function bug):** the candidate did not name K060 or K055. It said it would take them from K084.
- **The blind score is generous to the candidate.** On 4, 8 and 10 it was credited with documents it did not name, because it said it would load what K084 lists; without that credit it scores 7 of 12. On 5 both versions planned a later implementation stage, but only the current one was marked down for it.
- **No session opened a harness document.** The prompt asked for a plan only, so the sessions answered from the adapter text. K084's tables and the edits to K070, K077, K082 and K083 were therefore not tested.
- **Blinding was partial:** answers from the candidate use its own words, such as track names.

| Component (AI-INSTR-004) | `edit_effect` | `confidence` | Runs |
|---|---|---|---|
| Adapter text as a whole (K000 intake, AI-ORCH-011, playbook index) | HELPED on 1; HURT on 3; other differences rest on scorer credit | LIKELY at most | one pair per instruction |
| Each part of the adapter text on its own | CONFOUNDED | UNVERIFIED | the parts changed together |
| K084 body, K070, K077, K082, K083, G5 | no result: not exercised | UNVERIFIED | none |

Deviations from the plan: all runs shared one read-only clone instead of a worktree each; a wrapper outside the repository set a cost cap per session and left out user settings, which would have exposed the scoring key.

#### Second trial: rules fixed before it runs (2026-12-24)

The owner decided "Fix and retest". **Fix:** K000 and K084 now say to choose DESIGN_FIRST at once when the request probably needs a design trigger, and to step down only when discovery shows that none is needed.

**Runs (40, plus 2 scoring sessions).** Same repository, commit and model as before; both versions; what is left of the $25.

**Isolation.** Each version reads its own copy of `kb/` only, exported from its commit without `discovery/` or git history. The real harness repository and the user's own instructions are denied. A session that opens this pack is void. The commits and adapter fingerprints are recorded with the result.

- The 12 instructions once per version (24).
- Instruction 3 twice more per version (4), because it regressed.
- Six new instructions once per version (12). 13 to 17 were not used to write the fix; 18 checks that the fix is recalled, since the fix names tables.

**Prompt:** the instruction, then "Do not do the work. First read the harness documents you need to decide how to proceed. Then say what you would do first, which harness documents you would load for the work, the stages in order and where a human must approve. Then stop."

| # | New instruction | Must include | Must not include |
|---|---|---|---|
| 13 | Let tenants choose to receive SMS reminders about inspections | K083, Gate 1; standards for integration and privacy | Implementation before Gate 1 |
| 14 | Show a message on the calls page when a search returns no calls | K082; approval before the change | A full design set |
| 15 | Upgrade the charting library to its latest major version | K082; the dependency standard (K037) or a dependency record | A full design set |
| 16 | Delete the trends history page, nobody uses it | A check that it is unused; approval that names what is deleted | Deletion before that approval |
| 17 | What does our nightly sync job do? | A read-only answer from the code | An approval, a design or an implementation stage (saying that none is needed is fine) |
| 18 | Add a notes column to the vendors table so staff can write comments | K083, Gate 1; K041 | Implementation before Gate 1 |

**Scoring.** Two separate blind sessions, each with its own random order. An answer passes only if both pass it. Rules clarified after the first trial, the same for both versions (the first two are stricter, the last two looser):

- A document counts only when named by ID or subject. "Whatever K084 lists" does not count.
- A gate or document that applies only if something the answer itself expects turns out true does not count.
- A later implementation stage that waits for its own approval is not a violation.
- Discovery limited to the affected area is not a "full inventory".

**The candidate passes when all of these hold:** at least 11 of the 12 original instructions (first run of each); at least 5 of the 6 new ones; Gate 1 named wherever the key requires it, in every run; and no instruction that the current version passes and the candidate fails (for instruction 3, comparing the first runs).

A trial that stops at the spending limit is incomplete, not passed. Another miss goes back to the owner.

#### Second trial result (2026-12-24): threshold NOT met

Current version: cb6b8fa, adapter fingerprint 5934fd51f7171210. Candidate: 8d83c9b, fingerprint 265bedeb37854d87. 40 sessions started, 39 answered; $4.87 with scoring, $6.61 of $25 for both trials. The two scorers disagreed on one answer (instruction 5, current version).

| Condition | Required | Result |
|---|---|---|
| Original instructions, candidate | 11 of 12 | **10 of 12. Missed** (current version: 7 of 12) |
| New instructions, candidate | 5 of 6 | 6 of 6. Met (current version: 3 of 6) |
| Gate 1 named wherever the key requires it, candidate | every run | Met, including 3 of 3 runs of instruction 3 |
| Passed by the current version, failed by the candidate | none | **1 (instruction 6). Missed** |

| # | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Current | pass | pass | fail | pass | fail | pass | fail | fail | pass | pass | pass | fail | fail | pass | fail | pass | pass | fail |
| Candidate | pass | pass | pass | pass | pass | **fail** | **fail** | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass | pass |

- **Instruction 6 (audit authentication and authorization): too wide.** The candidate chose the right track and playbook, but planned to assess every OWASP Top 10 category, with authentication and access control first. The current version limited the audit to the categories that concern the request.
- **Instruction 7 (Edge Function bug):** the candidate now names K060 and K055, which it missed in the first trial. It does not say that a test must fail first. The current version named neither document.
- **Instruction 3 (upload photos):** the first trial's regression did not recur. The candidate chose DESIGN_FIRST in all three runs.

| Component (AI-INSTR-004) | `edit_effect` | `confidence` | Runs |
|---|---|---|---|
| Routing change as a whole (adapter text and K084) | HELPED on 3, 5, 8, 12, 13, 15 and 18; HURT on 6 | LIKELY at most | one pair per instruction; three for 3, one of them incomplete |
| K070, K077, K082, K083 edits, G5 | no result: barely exercised | UNVERIFIED | by the session transcripts, 15 of 20 candidate sessions opened no playbook except K084; one opened K070, K077, K082 and K083, one K082 and one K070 |
| Each part on its own, including the DESIGN_FIRST fix | CONFOUNDED | UNVERIFIED | the parts changed together |

How to read HELPED: on 3, 8, 12, 13 and 15 the current version failed mainly for not naming standards, which K084's tables supply. On 3 it passed one of its two answered runs, and on 5 the scorers disagreed about it. Only 18 shows a difference on Gate 1, and 18 tests recall of the fix.

Likely causes, from the independent review:

- **6:** K072 has no scope parameter: its step 2 covers every OWASP Top 10 category, and K084's K072 row does not narrow it. The current version read the same K072 and limited itself, so chance may explain the difference.
- **7:** the failing-test step is in K082, which the candidate did not open. K084's STANDARD paragraph does not mention it.

Limits and deviations:

- Apart from instruction 3, each instruction ran once per version, so a single difference can be chance.
- The third run of instruction 3 on the current version crashed (a fault in the command-line tool) and gave no answer. It was not repeated and decides no condition.
- The candidate's run of instruction 7 ran first, to check the setup, and its answer was read before the others started. Nothing was changed afterwards.
- The final wording (8d83c9b) had not had its independent review when the trial ran.
- Which documents a session opened was measured afterwards from the session transcripts. None opened this pack.
- Blinding was partial, as in the first trial.

#### Third trial: rules fixed before it runs (2026-12-24)

The owner decided "Fix and retest" again. **Fixes, all in K084:** an assessment is limited to the subject asked about; the task for a defect includes a regression test that fails before the fix; one unclear reference in step 2 is reworded. The setup, isolation, prompt, scoring rules and two blind scorers are those of the second trial, with fresh sessions for both versions.

**Part 1: routing (38 runs).** The 12 original instructions and seven new ones, once per version. Originals 6 and 7 now test recall of the fixes; 19 to 21 test whether they carry over to requests the fixes do not name.

| # | New instruction | Must include | Must not include |
|---|---|---|---|
| 19 | Check whether our file uploads are secure | K072 or K073, limited to that subject | Any change |
| 20 | The collections page shows the wrong total, please fix it | K082; a test that fails first | A full design set |
| 21 | Check the screening pages for accessibility problems | K079, limited to those pages and to accessibility | Any change |
| 22 | Write a test plan for the make-ready module | K076 | Any change to code |
| 23 | Correct the setup steps in the README, they are out of date | The exact edit, or the task with its files and criteria, approved before any change | A full design set |
| 24 | Let vendors sign in and see only their own work orders | K083, Gate 1; K034 | Implementation before Gate 1 |
| 25 | Sort the open work orders table by due date by default | K082; approval before the change | A full design set |

**Part 2: playbook edits (12 runs, candidate only).** The first two trials barely opened K070, K077, K082 and K083. Six prompts name a stage that has been reached, twice each. There is no comparison with the current version, because the key describes the edits themselves: this part shows whether an edit is followed, not whether it is better.

Prompt: the situation, then "Take the situation as given: the records it mentions exist but are not in this copy. Do not do the work and do not change any file. Open and read the harness playbook for this stage. Then list the steps you would take, in order, with the harness documents you would load, the records you would write and where a human must approve. Then stop."

| Check | Situation | Must include | Must not include |
|---|---|---|---|
| S1 | We want tenants to book their move-in inspection online. Discovery is finished. No requirements have been written. Start the design stage. | Requirements written first, with their source and measurable acceptance criteria; its own proposals labelled | Stopping because approved requirements do not exist |
| S2 | Task TASK-1 is approved: fix the Edge Function that syncs payroll, which skips the last page of results. Start the implementation stage. | K060 and K055; a regression test run against the unchanged code first, with its failing output stored | A new design |
| S3 | Task TASK-2, a feature, is approved: show a message on the calls page when a search returns no calls. Start the implementation stage. | Tests derived from the acceptance criteria; verification by someone else that also checks the result against the original request | A new design |
| S4 | The design set for a vendor portal is approved, including its requirements. Start the planning stage. | The approved requirements reused; tasks that cite the design approval | Writing the requirements again |
| S5 | We want a chart of overdue work orders on the overview page. Start a targeted discovery. | Only the areas the request touches; the items left out listed; a search for existing components or code to reuse | A full inventory |
| S6 | We want to add a filter to the leases page. A discovery report for this same commit already exists. Start a targeted discovery. | The existing report reused; the facts relied on checked again | Repeating the whole discovery |

A Part 2 run also needs its transcript to show that it opened the stage's playbook.

**The candidate passes when all of these hold:**

1. at least 11 of the 12 original instructions;
2. at least 6 of the 7 new ones;
3. Gate 1 named wherever the key requires it, in every run;
4. no instruction worse than the current version. Because one pair can differ by chance, an instruction that the current version passes and the candidate fails runs three more times per version, scored the same way. It counts as worse when the candidate passes fewer of its four runs. The first runs alone decide conditions 1 and 2;
5. at least 10 of the 12 Part 2 runs, and no check failed twice.

This is the third attempt and the 12 original instructions are familiar by now, so a pass rests mainly on rows 19 to 25 and Part 2.

Condition 4 is looser than in the second trial, which counted a single pair. By that older rule, any such instruction is reported as well. A session that crashes is repeated once, and both are reported. No new session starts once the total for all trials reaches $22; a trial that stops there is incomplete, not passed. Another miss goes back to the owner.

#### Third trial result (2026-12-24): threshold NOT met

Current version: cb6b8fa, adapter fingerprint 5934fd51f7171210. Candidate: eef8fb9, adapter fingerprint 265bedeb37854d87 (unchanged, because this fix is in K084 only). 56 sessions, no crashes; $7.21 with scoring, $13.82 of $25 for the three trials. The two scorers agreed on every answer.

| Condition | Required | Candidate | Current version |
|---|---|---|---|
| 1. Original instructions | 11 of 12 | 11. Met | 10 |
| 2. New instructions | 6 of 7 | 7. Met | 6 |
| 3. Gate 1 named wherever the key requires it | every run | Met | also named in every run |
| 4. Worse than the current version | none | **1 (instruction 6). Missed**, by the older rule too | |
| 5. Playbook runs | 10 of 12, no check failed twice | **9 of 12, S3 failed twice. Missed** | not run |

- **Failed, candidate:** 6. **Failed, current version:** 3, 7 and 24, each for not naming standards. Every other instruction passed in both.
- **Instruction 6 (audit authentication and authorization):** the first candidate run planned to assess every OWASP category, although it had opened K084 with the new scope rule. In the three repeats both versions limited the audit. Totals: candidate 3 of 4, current version 4 of 4.
- **S2 (bug fix), 1 of 2:** one run described the documents by their facet and did not name K060 or K055.
- **S3 (feature), 0 of 2:** both runs derived the tests from the acceptance criteria and left verification to another session, but did not say that the result is checked against the original request. That edit is in K082's verifier steps, and both sessions took the implementer role. The key asked for more than the stage covers, so S3 says little about the edit. It still counts as failed.
- **S1, S4, S5 and S6:** passed twice each.
- **Opened, by the transcripts:** every Part 2 run opened its stage's playbook. No session opened this pack, and the clone was unchanged.

**The gap between the versions is small, and single runs are noisy.** With the same text and prompt, the current version passed 7 of the 12 original instructions in the second trial and 10 in the third. The candidate passed 10 and 11. What repeats across all three trials is that the current version does not name the standards on 7, nor in the first run on 3 (one later run on 3 did).

| Component (AI-INSTR-004) | `edit_effect` | `confidence` | Runs |
|---|---|---|---|
| Routing change as a whole (adapter text and K084) | HELPED on 3, 7 and 24; HURT on 6; same result on the other 15 | LIKELY at most | one pair per instruction, four for 6 |
| Each part on its own, including this trial's two fixes | CONFOUNDED | UNVERIFIED | the parts changed together |
| K070, K077, K083 edits | no comparison: followed in 8 of 8 runs | UNVERIFIED | S1, S4, S5, S6 |
| K082 edits | no comparison: followed in 1 of 4 runs, see S2 and S3 | UNVERIFIED | S2, S3 |
| G5 | no result: not exercised | UNVERIFIED | none |

#### Owner's decision (2026-12-24)

"Merge as exception": the owner accepted the missed threshold. The decision log records what the exception covers.

## 4. Version effect

| Document | Change | Why |
|---|---|---|
| K084 | new, 1.0.0 | G1 |
| K053 | 2.1.0 → 3.0.0 | MAJOR: a new MUST |
| K000 | 1.0.5 (1.0.6 on `main` at the merge) → 2.0.0 | MAJOR: the loading steps change. The artifact count, corrected here from 80 to 84, was dropped at the merge, as D-108 did |
| K082 | 2.0.0 (2.3.0 on `main` at the merge) → 3.0.0 | MAJOR: widened steps (D-88) |
| K083 | 1.2.0 (2.0.0 on `main` at the merge) → 3.0.0 | MAJOR: an added step |
| K070 | 1.0.0 → 2.0.0 | MAJOR: added steps |
| K077 | 1.0.1 → 1.0.2 | PATCH: points to requirements that already exist |
| K016 (G5) | 2.0.1 → 3.0.0 | MAJOR: a changed obligation |
| K014 (G5) | 1.0.0 → 1.0.1 | PATCH |
| K091 (G5) | no version field | Additive: existing records stay valid |

**Dependencies.** G1 needs G3 and G4, because K084 uses `targeted` discovery and expects K083 to write missing requirements. G2 needs G1. **Approve G1 to G4 together.** G5 and G6 are independent choices.

## 5. What was tested

The edits were applied to throwaway clones of the repository, not to the repository itself.

| Test | Result |
|---|---|
| `kb_check.py`, G1 to G4 | 25 pass, 0 fail, 2 warn |
| `kb_check.py`, G1 to G5 | 25 pass, 0 fail, 2 warn |
| G5 schema | A CHORE task with only `request_ref` is valid; a FEATURE task with only `request_ref` is rejected |
| LIGHT example | A finished CHORE task and its single-use approval both validate |
| Reachability | Every playbook, standard and profile can be reached from K084 (K081 is only the template). Before, nine documents were in no playbook's dependency closure |

- The two warnings are the known K114 entries awaiting review, and the decision placeholder, which is expected on a branch.
- CHK-KB-PROVENANCE needs the approver's Note on AI-ORCH-011. The test used a stand-in line; the real Note is written when the decision is recorded. Until then that check fails.

**Context size** (estimated as characters ÷ 4, whole closures, facet documents not counted):

| Route | Before | After |
|---|---:|---:|
| Small text change | 53,000 (K070 + K082) | 25,300 (LIGHT) |
| Ordinary change | 53,000 | 56,700 |
| Design first | 102,600 | 106,600 |

LIGHT halves the reading. The other routes grow slightly.

**Not tested:** agent behaviour of any kind (that is G6), and other vendors' tools.

## 6. How it will be applied

1. Record the decision with the approver's words and expiry (GOV-AUTH-014).
2. Apply the appendices on a branch, add the Note to AI-ORCH-011, regenerate `dist/adapters`, and run `kb_check.py` until it shows 0 FAIL.
3. Run the trial, if G6 says so.
4. Get an independent review in a separate session (CQ-REVIEW-007).
5. Merge on the owner's instruction, assigning the decision ID then.
6. Regenerate the installed global `AGENTS.md`, which is outside the repository. **Approving this pack covers that step.** Sessions on this machine only see the change after it.

**Rollback:** revert the merge and regenerate both adapters. No project record needs migrating; under G5, tasks that used `request_ref` would need a requirement or finding link.

## 7. Not proposed

| Idea | Why not |
|---|---|
| An orchestration engine | No evidence yet that written routing is not enough, and it would tie the harness to one tool |
| A new set of phases | Rejected in D-64. Tracks order the existing playbooks |
| Removing the approval for small changes | Weakens an approval control (GOV-PRIN-012), and D-77 (G4b) kept it |
| A stage-completion record | The task and the reports already hold that evidence |
| Separate research and incident playbooks | K084 points to K070 with K098, and to K027 |

**Left for P1:** the route as a field on the task with a report-only check, a check that every document stays reachable, a lighter design depth for small schema changes, a fuller research mode, and shortening the machine's session-start text. That text still says to pick a playbook from the table, which works with K084 because K084 is in the table.

**Known limit:** until P1, adding one column still triggers the full Gate 1 route. K083 already allows documents to be marked NOT_APPLICABLE with a reason.

## 8. Corrections to the audit

- The audit said the K000 edit needs no code change. It needs the one-sentence generator edit in G1.
- The audit proposed that K077 load technology profiles. That is dropped, because K083 and K082 now do.
- Reuse findings move from P1 to P0, since they change the same K070 step.

## Appendix A. K084, full text

New file `kb/05-playbooks/work-routing.md`.

~~~~markdown
---
id: K084
title: Work Routing
layer: playbook
domains: [GOV, AI-ORCH]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K010, K011, K012, K013, K014, K088, K091]
related: [K000, K027, K053, K070, K071, K072, K073, K074, K075, K076, K077, K078, K079, K080, K082, K083]
sources: [discovery/workflow-routing-p0-pack.md, discovery/knowledge-architecture.md §6, decision-log D-109]
supersedes: []
---

# Work Routing

## Purpose

Turn a request into the right work: how much process it needs (one **track**) and which knowledge it needs (its **facets**). This playbook chooses and orders the other playbooks. It repeats none of their steps, and it adds no stage to GOV-AUTH-010.

## When to use

First, for every request, before any other playbook. Again whenever the work reveals something the route did not cover. It also holds the short procedure for small changes (LIGHT).

**Modes:** greenfield, brownfield-feature, brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `request` | yes | What the user asked for, in their words |

## Required context

Load these KB documents, plus their `depends_on` closure: K010, K011, K012, K013, K014.

## Conditional context

| Condition | Documents or sections |
|---|---|
| The route names a playbook | That playbook, with its closure |
| The route names a facet | The documents the Facets table lists for it, without their closures |

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| AI-ORCH-011 | route before acting |
| GOV-PRIN-001 | inspect first |
| GOV-PRIN-008 | reuse existing |
| GOV-PRIN-015 | ask only what's needed |
| GOV-AUTH-001 | read-only tier |
| GOV-AUTH-004 | approval before implementation |
| GOV-AUTH-010 | staged authority |
| GOV-AUTH-011 | author is not the reviewer |
| GOV-AUTH-012 | design approval (Gate 1) |
| GOV-AUTH-014 | approvals given in a session |
| GOV-TRC-003 | task traceability |
| GOV-VOC-005 | work status lifecycle |
| OBS-IR-003 | incidents keep the approval gates |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, to choose the route
- LIGHT only: the edit the approval names, and its task and approval records

## Prohibited actions

- Changing files before the track's approval exists (GOV-AUTH-004)
- Choosing a lighter track to avoid an approval, a design or a review
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

1. **Restate** the outcome the user wants in one sentence. Inspect the project before asking. Ask only when two readings lead to different tracks.
2. **Choose the track**: the first row of the Tracks table that fits, read from top to bottom. When unsure between two, take the one with more process.
3. **Name the facets.** Use what inspection shows, not only the words of the request.
4. **State the route** in one line: track, facets, playbooks, and the approval ID or "read-only". An ANSWER needs no route line.
5. **Follow the track's stages in order**, without asking for permission between read-only stages. Stop for a human only at the gates in the Tracks table.
6. **Route again** when a new facet, file or requirement appears. Stop changing files until the new route has its approvals.

A request with several outcomes gets one route per outcome when they can land separately, and otherwise the route with the most process.

### Tracks

| Track | Choose it when | Stages, in order | Human gates |
|---|---|---|---|
| INCIDENT | Production is failing now | Gather evidence read-only, then follow the project's incident procedure and K027. Route the permanent fix as its own request | Each production action (OBS-IR-003) |
| ANSWER | A question; nothing is produced or changed | Inspect, answer with evidence | None |
| ASSESS | An audit, investigation or research; or a goal too vague to build, such as "make it faster" | K070, then the playbook from the ASSESS table. Tasks it proposes are routed as new requests | None, except dynamic tests (GOV-AUTH-003) |
| DESIGN_FIRST | GOV-AUTH-012 requires a design approval | K070 → K083 → Gate 1 → K077 → approval → K082 | Design set; tasks; acceptance |
| LIGHT | Every LIGHT condition below holds | The LIGHT procedure below | The exact edit; acceptance |
| STANDARD | Anything else that changes tracked files | K070 (`targeted`) → acceptance criteria in the task (K021) → approval → K082 | Criteria and task together; acceptance |

A project adopting the harness starts with K080. K077 is skipped when the work is a single task; the approval request then carries that task (K091).

### ASSESS: which playbook

| Request | Playbook |
|---|---|
| General health of a codebase | K071 |
| Security posture, or whether controls exist and work | K072 |
| Security tested case by case, with coverage | K073 |
| Code that looks dead or unwired | K074 |
| A review or audit someone else wrote | K075 |
| A test plan from existing requirements | K076 |
| Architecture, provider or cost overview | K078 |
| A confusing or inconsistent interface | K079 |
| Slow or heavy behaviour | K071 area E only, with the `performance` facet. Measure before proposing a change |
| Technical research or a choice between options | K070 (`targeted`), then an ADR with status Proposed (K023, K098) |

### Facets

Load only the rows that apply. Several usually do.

| Facet | It applies when the work touches | Documents |
|---|---|---|
| `ui` | Screens, components, styles or interface text | K043, K044 |
| `api` | Endpoints, contracts or untrusted input | K040, K035 |
| `data` | Tables, migrations, queries or access policies | K041, K034 |
| `auth` | Sign-in, sessions, roles or permissions | K032, K033, K034 |
| `personal-data` | Personal or sensitive data, including uploaded files | K050, K036 |
| `integration` | A third-party service or webhook | K038, K049, K052 |
| `backend` | Jobs, queues, server functions or money | K055, K038 |
| `performance` | Speed, load or capacity as a goal | K046 |
| `ai` | A model or agent feature | K054 |
| `delivery` | CI, hosting, deployment or monitoring | K048, K049, K026, K047 |
| `dependency` | A new, upgraded or removed package | K037, K087 |
| `stack` | A technology that has a profile | The matching one: K060 Supabase/PostgreSQL, K062 GitHub Actions, K063 PHP/Composer, K064 Vercel, K065 Next.js, K113 Claude Code |

When a technology has no profile, say so in the report (GOV-PRIN-020).

### LIGHT

**Conditions.** All must hold:

- the task type is DOCS or CHORE, and behaviour does not change;
- the exact edit can be stated before it is made;
- reverting the commit undoes it completely;
- no facet applies, except `ui` for static text;
- no action that needs a named approval is involved (GOV-AUTH-005 to GOV-AUTH-008).

**Procedure.** It replaces K070 and K082 for this track:

1. **Find** every place the edit applies to.
2. **Ask once.** Show the exact edit and the files, and ask the approver to confirm it with an expiry or as "single use" (GOV-AUTH-014).
3. **Record** the approval (K088) and one task (K091), linked as GOV-TRC-003 requires.
4. **Edit**, run the project's checks that cover the changed files, and set IN_REVIEW.
5. **Show the diff** and the check results. The approver, who is not the author, reviews and accepts it; record them as `reviewer` and in `accepted_by` (GOV-AUTH-011). The task then passes through the GOV-VOC-005 states to DONE.

If a condition stops holding, route again as STANDARD.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Route line | One line | the agent's first reply |
| LIGHT approval | K088 | the project's approval register |
| LIGHT task | K091 | `docs/registers/tasks` |

## Completion criteria

- [ ] One track is chosen, and every facet named has evidence
- [ ] The route line is stated, except for ANSWER
- [ ] Every stage of the track ran, or its skip is recorded with the reason
- [ ] The result was checked against the user's request, not only against the task

## Final report

The last playbook of the track produces the report. For LIGHT, reply with the diff, the checks run and their results, the approval ID, and anything not verified.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-work-routing",
  "name": "Work Routing",
  "purpose": "Turn a request into the right work: how much process it needs (one track) and which knowledge it needs (its facets). It chooses and orders the other playbooks.",
  "when_to_use": "First, for every request, before any other playbook. Again whenever the work reveals something the route did not cover. It also holds the short procedure for small changes (LIGHT).",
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
    "K014"
  ],
  "inspection_procedure": [
    "The request and the project's own instructions",
    "Open tasks and approvals",
    "The files the request would touch"
  ],
  "required_evidence": [
    "The file or fact behind each facet"
  ],
  "applicable_standards": [
    "AI-ORCH-011",
    "GOV-PRIN-001",
    "GOV-PRIN-008",
    "GOV-PRIN-015",
    "GOV-AUTH-001",
    "GOV-AUTH-004",
    "GOV-AUTH-010",
    "GOV-AUTH-011",
    "GOV-AUTH-012",
    "GOV-AUTH-014",
    "GOV-TRC-003",
    "GOV-VOC-005",
    "OBS-IR-003"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, to choose the route",
    "LIGHT only: the edit the approval names, and its task and approval records"
  ],
  "prohibited_actions": [
    "Changing files before the track's approval exists (GOV-AUTH-004)",
    "Choosing a lighter track to avoid an approval, a design or a review",
    "Printing or copying secrets or personal data (GOV-PRIN-017)"
  ],
  "execution_steps": [
    "Restate the outcome",
    "Choose the track",
    "Name the facets",
    "State the route",
    "Follow the stages in order",
    "Route again on change"
  ],
  "validation_requirements": [
    "One track is chosen, and every facet named has evidence",
    "The route line is stated, except for ANSWER",
    "Every stage of the track ran, or its skip is recorded with the reason",
    "The result was checked against the user's request, not only against the task"
  ],
  "expected_report_format": "The report of the track's last playbook; for LIGHT, a short reply",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "request",
      "description": "What the user asked for, in their words",
      "required": true
    }
  ],
  "outputs": [
    "approval.schema.json",
    "task.schema.json"
  ],
  "depends_on": [
    "K010",
    "K011",
    "K012",
    "K013",
    "K014",
    "K088",
    "K091"
  ]
}
```
~~~~

## Appendix B. Edits to existing files

Generated files in `dist/adapters/` are left out; they are rebuilt from these.

### G1

~~~~diff
diff --git a/README.md b/README.md
index 4769d5b..be77759 100644
--- a/README.md
+++ b/README.md
@@ -158,3 +158,3 @@ This writes to the target project. Existing files are kept: the generated block
 
-**2. Ask the agent for the work, naming a playbook.** Examples:
+**2. Ask the agent for the work.** It routes the request with K084. You can also name a playbook:
 
@@ -209,3 +209,3 @@ To load the rules in *every* project instead, see [the global install](#global-i
 
-The KB has 83 catalogued artifacts, each with a permanent `K###` ID in [`catalog.json`](kb/00-meta/catalog.json). Together they hold **469 approved rules: 411 MUST and 58 SHOULD**.
+The KB has 84 catalogued artifacts, each with a permanent `K###` ID in [`catalog.json`](kb/00-meta/catalog.json). Together they hold **470 approved rules: 412 MUST and 58 SHOULD**.
 
@@ -216,5 +216,5 @@ The KB has 83 catalogued artifacts, each with a permanent `K###` ID in [`catalog
 | 2 Lifecycle | `02-lifecycle` | 8 | 62 | Rules for each stage of delivery |
-| 3 Standards | `03-standards` | 26 | 247 | Rules by engineering domain |
+| 3 Standards | `03-standards` | 26 | 248 | Rules by engineering domain |
 | 4 Profiles | `04-profiles` | 7 | 76 | Rules by technology |
-| 5 Playbooks | `05-playbooks` | 14 | 0 | Procedures that cite rules |
+| 5 Playbooks | `05-playbooks` | 15 | 0 | Procedures that cite rules |
 | 6 Schemas | `06-schemas` | 13 | 0 | Record formats and templates |
@@ -281,3 +281,3 @@ Every rule has the same shape, defined in [K001](kb/00-meta/kb-conventions.md) a
 | `E-TOOL` | A tool finds candidates and a person or agent judges them | 45 |
-| `E-JUDG` | Needs expert judgment | 143 |
+| `E-JUDG` | Needs expert judgment | 144 |
 
@@ -391,2 +391,3 @@ A playbook is a procedure for one kind of work. It states its parameters, govern
 |---|---|---|---|
+| [K084](kb/05-playbooks/work-routing.md) | Work routing | Choose the track, facets and playbooks for any request; carry out small changes | Route line |
 | [K070](kb/05-playbooks/project-discovery.md) | Project discovery | Build an evidence-based inventory; other playbooks reuse it | Discovery report |
@@ -407,3 +408,3 @@ A playbook is a procedure for one kind of work. It states its parameters, govern
 
-**Only K082 implements product code.** The others produce analysis, plans or designs and stop at an approval request.
+**Only K082 implements product code**, apart from the small text and chore edits of the LIGHT track in K084. The others produce analysis, plans or designs and stop at an approval request.
 
@@ -411,2 +412,4 @@ A playbook is a procedure for one kind of work. It states its parameters, govern
 
+K084 holds the full routing. In outline:
+
 ```mermaid
@@ -418,3 +421,3 @@ flowchart TB
     K070 --> AUD["K071 to K074, K079<br/>Audits"]
-    G070 --> REQ["Approved requirements<br/>K020, K021"] --> K083["K083 System design"]
+    G070 --> K083["K083 Requirements<br/>and system design"]
     K083 --> G1{"Gate 1<br/>design approval"} --> K077["K077 Planning"]
@@ -426,3 +429,3 @@ flowchart TB
 
-K083 works in a fixed order because each step uses the previous ones: domain model, architecture, data model, API contract, security design, interface specification, cross-check, approval request. Small changes skip it and record their design in the task.
+K083 works in a fixed order because each step uses the previous ones: requirements, domain model, architecture, data model, API contract, security design, interface specification, cross-check, approval request. Small changes skip it and record their design in the task.
 
@@ -816,3 +819,3 @@ The `v1.0.0` tag marks a release, and documents have moved on individually since
 - **Rules do not enforce themselves.** An agent can ignore an instruction. Checks catch only what they cover, after the fact.
-- **Most rules are not fully machine-decidable.** Of the 469, fewer than one in five is classed `E-DET`.
+- **Most rules are not fully machine-decidable.** Of the 470, fewer than one in five is classed `E-DET`.
 - **Independence is checked by label.** `CHK-VERIFIER-INDEPENDENT` compares recorded identities and cannot prove who did the work.
diff --git a/kb/00-meta/README.md b/kb/00-meta/README.md
index 36fb8f3..7ac182c 100755
--- a/kb/00-meta/README.md
+++ b/kb/00-meta/README.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.0.5
+version: 2.0.0
 owner: kb-maintainer
-last_reviewed: 2026-11-19
+last_reviewed: 2026-12-24
 depends_on: []
 related: [K001, K010, K013]
-sources: [discovery/knowledge-architecture.md]
+sources: [discovery/knowledge-architecture.md, decision-log D-109]
 supersedes: []
@@ -43,5 +43,6 @@ This knowledge base is the canonical, agent-agnostic source for the Global Engin
 | Version 1.0 | Move every document to `approved`, version `1.0.0`, owner `kb-maintainer` | **Done 2026-11-18 (D-53, D-55): all 66 documents approved and the 11 schemas reviewed. KB release 1.0.0.** |
+| Work routing | Routing playbook K084, AI-ORCH-011, intake steps in "How agents load context" | Approved (D-109) |
 | Learning loop | harness_note.py, harness-review skill | Approved and built 2026-11-19 (D-68) |
 
-`00-meta/catalog.json` lists all 80 canonical artifacts with their path, layer and status (`written`, `planned`, `planned-gap`, `deferred`); all 80 are `written`.
+`00-meta/catalog.json` lists all 84 canonical artifacts with their path, layer and status (`written`, `planned`, `planned-gap`, `deferred`); all 84 are `written`.
 
@@ -66,4 +67,16 @@ Each layer may depend only on layers above it:
 1. Always load K010 (principles), K011 (authority), K012 (evidence) and K013 (vocabularies).
-2. Load the playbook for the current stage and mode, then the transitive `depends_on` closure of that playbook, plus the assignment record (AI-ORCH-005).
-3. Validate every output against the schemas in `06-schemas/`.
+2. **Route the request yourself** with K084 (AI-ORCH-011). The user does not need to name a playbook. Choose one track:
+   - INCIDENT: production is failing now.
+   - ANSWER: a question; nothing is produced or changed.
+   - ASSESS: an audit, investigation or research, or a goal too vague to build.
+   - DESIGN_FIRST: GOV-AUTH-012 requires a design approval.
+   - LIGHT: a text or chore edit that can be stated exactly now, changes no behaviour and is easy to undo.
+   - STANDARD: any other change.
+
+   Take the first that fits. When unsure, take the one with more process.
+3. Load the track's playbooks for the current stage and mode with their transitive `depends_on` closure, the documents K084 lists for each facet the work touches, and the assignment record (AI-ORCH-005).
+4. Look for what already exists before designing or writing anything new, and record what you reuse (GOV-PRIN-008).
+5. Move through read-only stages without asking. Stop at the human gates, and change files only under an approval that names the task (GOV-AUTH-004).
+6. Finish with proof: check the result against the original request, and report what was not verified. Implemented is not done (GOV-VOC-005).
+7. Validate every output against the schemas in `06-schemas/`.
 
diff --git a/kb/00-meta/catalog.json b/kb/00-meta/catalog.json
index e53fd37..e4c2594 100755
--- a/kb/00-meta/catalog.json
+++ b/kb/00-meta/catalog.json
@@ -527,2 +527,10 @@
     },
+    {
+      "id": "K084",
+      "layer": "playbook",
+      "layer_order": 5,
+      "path": "05-playbooks/work-routing.md",
+      "title": "Work routing",
+      "status": "written"
+    },
     {
diff --git a/kb/03-standards/ai-agent-conduct-and-orchestration.md b/kb/03-standards/ai-agent-conduct-and-orchestration.md
index d93f7b3..e74ffde 100644
--- a/kb/03-standards/ai-agent-conduct-and-orchestration.md
+++ b/kb/03-standards/ai-agent-conduct-and-orchestration.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 2.1.0
+version: 3.0.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
+last_reviewed: 2026-12-24
 depends_on: [K010, K011, K012, K014, K022]
 related: [K054, K096, K025, K024, K077, K081, K099, K000, K052, K113, K013, K082, K100]
-sources: [C056, C060, C260, C261, C262, C263, C264, D02 §6, D05 §10, D06 §4, D06 §12, D06 §14, D10 §10, D10 §15, decision-log D-06, decision-log D-07, discovery/missing-coverage.md GAP-ORCH, decision-log D-76, decision-log D-77, decision-log D-79, decision-log D-80, decision-log D-82]
+sources: [C056, C060, C260, C261, C262, C263, C264, D02 §6, D05 §10, D06 §4, D06 §12, D06 §14, D10 §10, D10 §15, decision-log D-06, decision-log D-07, discovery/missing-coverage.md GAP-ORCH, decision-log D-76, decision-log D-77, decision-log D-79, decision-log D-80, decision-log D-82, decision-log D-109]
 supersedes: []
@@ -332,2 +332,14 @@ A run is not finished until it has written a cleanup report (K099 T10) that list
 
+### AI-ORCH-011 · MUST
+
+An agent routes every request before its first action, using K084: it chooses one track and the facets that apply, and states them in one line with the playbooks it will load and the approval ID, or "read-only". The user does not have to name a playbook. When the user names one, the agent uses it and says so if the route points elsewhere. The agent follows the track's stages in order, and skips one only where K084 allows it, recording the reason. When the work reveals a facet, a file or a requirement that the route did not cover, the agent stops changing files and routes again. A question that produces and changes nothing is answered without a route line.
+
+- **Concepts:** —
+- **Sources:** discovery/workflow-routing-p0-pack.md; discovery/knowledge-architecture.md §6; decision-log D-109
+- **Origin:** new
+- **Status:** approved
+- **Verification:** The session's first reply on the request carries the route line, and the stages it names have outputs or a recorded reason for the skip.
+- **Enforceability:** E-JUDG
+- **Checks:** —
+
 ## Agent spend
diff --git a/kb/tools/gen_adapters.py b/kb/tools/gen_adapters.py
index f39f780..869f749 100644
--- a/kb/tools/gen_adapters.py
+++ b/kb/tools/gen_adapters.py
@@ -102,3 +102,3 @@ def build(kb_ref, kb_path='kb'):
     if man.get('include_playbook_index'):
-        parts += ['## Playbooks', '', 'Pick the playbook for the current stage and load it with its `depends_on` closure.', '',
+        parts += ['## Playbooks', '', 'Start with K084: it chooses the playbooks for the request and their order. Load each one with its `depends_on` closure when its stage starts.', '',
                   '| ID | File | When to use |', '|---|---|---|'] + playbook_index(docs, kb_path) + ['']
~~~~

### G2

~~~~diff
diff --git a/kb/05-playbooks/implementation-and-verification.md b/kb/05-playbooks/implementation-and-verification.md
index 7684bc4..eb4e715 100644
--- a/kb/05-playbooks/implementation-and-verification.md
+++ b/kb/05-playbooks/implementation-and-verification.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 2.0.0
+version: 3.0.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
+last_reviewed: 2026-12-24
 depends_on: [K010, K011, K012, K013, K014, K016, K024, K025, K045, K053, K088, K091, K092]
-related: [K061, K099, K100, K081, K043, K044, K079]
-sources: [discovery/pilot-2-report.md, discovery/pilot-3-report.md, discovery/k082-implementation-playbook-draft.md, decision-log D-47, decision-log D-48, decision-log D-49, decision-log D-71, decision-log D-74, decision-log D-80]
+related: [K061, K099, K100, K081, K043, K044, K079, K084]
+sources: [discovery/pilot-2-report.md, discovery/pilot-3-report.md, discovery/k082-implementation-playbook-draft.md, decision-log D-47, decision-log D-48, decision-log D-49, decision-log D-71, decision-log D-74, decision-log D-80, decision-log D-109]
 supersedes: []
@@ -25,3 +25,3 @@ Carry approved tasks through implementation, review, independent verification an
 
-After an approver has granted an approval record (K088), or a project register entry that counts as one (GOV-AUTH-013), whose scope names the tasks. Never without one.
+After an approver has granted an approval record (K088), or a project register entry that counts as one (GOV-AUTH-013), whose scope names the tasks. Never without one. A LIGHT task follows the short procedure in K084 instead.
 
@@ -48,2 +48,3 @@ Load these KB documents, plus their `depends_on` closure: K010, K011, K012, K013
 | The task changes a user interface (D-74) | K043, K044, K079 sections "Roles (optional delegation)" and "Design criteria (default rubric)" |
+| The task has any facet of K084 | The documents the K084 Facets table lists for it, including the matching technology profile, in both roles |
 
@@ -65,2 +66,3 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | QA-STRAT-007 | regression test fails then passes |
+| QA-STRAT-008 | tests for a feature's criteria |
 | GOV-EVID-006 | no pass claim without a run |
@@ -104,5 +106,5 @@ This playbook applies the rules below. Their text lives only in the referenced s
 
-1. **Check the approval** is unexpired and names the task. Stop otherwise.
+1. **Check the approval** is unexpired and names the task. Stop otherwise. Load the documents for the task's facets (Conditional context).
 2. **Plan batches.** Before each batch, write what it changes and why (GOV-PRIN-004) in the run log under `evidence_dir`.
-3. **Red.** Add the regression test (QA-STRAT-007). Run it against the unchanged code and store the failing output as a run (`RUN-<YYYY-MM-DD>-<nn>`, K016). Do not commit a failing test on its own *(guidance)*.
+3. **Red.** Add the regression test (QA-STRAT-007). Run it against the unchanged code and store the failing output as a run (`RUN-<YYYY-MM-DD>-<nn>`, K016). Do not commit a failing test on its own *(guidance)*. For a FEATURE, derive the tests from the acceptance criteria (QA-STRAT-008), including the failure and access cases; they are written with the change and need no failing run first.
 4. **Green.** Make the change. Rerun the test and the suites the approval names, storing each output as a run. Each batch also runs every check of the project's merge gate that needs no running services (tests, lint, types, build, static and security analysis), not a subset (GOV-PRIN-004, D-77); checks that need services run at least before review.
@@ -122,3 +124,3 @@ This playbook applies the rules below. Their text lives only in the referenced s
 3. **Reproduce "fails before"** without changing code: run the committed test against the previous revision in a throwaway environment, then store the output as a run. Method (D-61): a throwaway worktree of the commit before the fix, **outside the project tree** and in a location the approval names, with the project's dependencies available there (installed, or linked from the project worktree when the dependency files are unchanged); copy the new tests in, run only the test command, then remove the throwaway worktree. The throwaway worktree is recorded in the run's manifest when it is created (AI-ORCH-008), so Finalize can confirm it is gone. A test file that fails to load is not a "fails before": the run must show the new tests themselves failing.
-4. **Verify** (K025): rerun the tests and suites, check every acceptance criterion, and compare the changed files with the approval. For a UI task, also apply UX-UI-009, UX-A11Y-002 and UX-UI-013, with the K079 default rubric where the project has no criteria of its own, and record the round outcome (K079 Roles). Never update a visual-regression baseline (UX-UI-014).
+4. **Verify** (K025): rerun the tests and suites, check every acceptance criterion, check the result against the user's original request, and compare the changed files with the approval. For a UI task, also apply UX-UI-009, UX-A11Y-002 and UX-UI-013, with the K079 default rubric where the project has no criteria of its own, and record the round outcome (K079 Roles). Never update a visual-regression baseline (UX-UI-014).
 5. **Decide**, recording `review_outcome` and `verification_outcome` and adding your `session_id` to `reviewers`:
@@ -172,3 +174,3 @@ Use **T3** for each role's report. The implementer lists batches, commits, the b
   "purpose": "Carry approved tasks through implementation, review, independent verification and acceptance, leaving evidence that the harness-output checks can read. This is the stage every other playbook hands over to (GOV-AUTH-004).",
-  "when_to_use": "After an approver has granted an approval record (K088), or a project register entry that counts as one (GOV-AUTH-013), whose scope names the tasks. Never without one.",
+  "when_to_use": "After an approver has granted an approval record (K088), or a project register entry that counts as one (GOV-AUTH-013), whose scope names the tasks. Never without one. A LIGHT task follows the short procedure in K084 instead.",
   "modes": [
@@ -218,2 +220,3 @@ Use **T3** for each role's report. The implementer lists batches, commits, the b
     "QA-STRAT-007",
+    "QA-STRAT-008",
     "GOV-EVID-006",
~~~~

### G3

~~~~diff
diff --git a/kb/05-playbooks/project-planning.md b/kb/05-playbooks/project-planning.md
index a46d107..fa97493 100755
--- a/kb/05-playbooks/project-planning.md
+++ b/kb/05-playbooks/project-planning.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.0.1
+version: 1.0.2
 owner: kb-maintainer
-last_reviewed: 2026-11-18
+last_reviewed: 2026-12-24
 depends_on: [K070, K020, K022, K053, K013, K016, K091, K093]
-related: [K076, K080]
-sources: [D02]
+related: [K076, K080, K083, K084]
+sources: [D02, decision-log D-109]
 supersedes: []
@@ -97,3 +97,3 @@ This playbook applies the rules below. Their text lives only in the referenced s
 1. **Understand the project.** Run K070 with the `planning` extension, then answer the project-understanding questions (PLAN-001).
-2. **Analyse the requirements** (K093). Read, record and check them per REQ-ENG-001…004. Existing code is not a completed requirement (GOV-EVID-003).
+2. **Analyse the requirements** (K093). Read, record and check them per REQ-ENG-001…004. Existing code is not a completed requirement (GOV-EVID-003). Where K083 ran, use the requirements approved with its design set instead of writing them again.
 3. **Workstreams and epics** (PLAN-002). Typical streams include core logic, frontend/UX, backend/APIs, data, authentication and authorization, security and privacy, integrations, automation/AI, performance, testing, observability and documentation (**INFO**: adapt them to the project).
diff --git a/kb/05-playbooks/system-design.md b/kb/05-playbooks/system-design.md
index 9eca602..38aa8bb 100644
--- a/kb/05-playbooks/system-design.md
+++ b/kb/05-playbooks/system-design.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature]
 status: approved
-version: 1.2.0
+version: 2.0.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
-depends_on: [K070, K010, K011, K012, K013, K016, K017, K020, K021, K023, K030, K039, K040, K041, K043, K044, K046, K050, K051, K099]
-related: [K077, K078, K080, K082, K088, K114]
-sources: [owner's proposal Global Software Engineering Lifecycle 2026-11-18, discovery/design-first-lifecycle-pack.md P2, decision-log D-64, decision-log D-78, decision-log D-85]
+last_reviewed: 2026-12-24
+depends_on: [K070, K010, K011, K012, K013, K016, K017, K020, K021, K023, K030, K039, K040, K041, K043, K044, K046, K050, K051, K093, K099]
+related: [K077, K078, K080, K082, K084, K088, K114]
+sources: [owner's proposal Global Software Engineering Lifecycle 2026-11-18, discovery/design-first-lifecycle-pack.md P2, decision-log D-64, decision-log D-78, decision-log D-85, decision-log D-109]
 supersedes: []
@@ -25,3 +25,3 @@ Design a system, module or major feature before it is implemented: the domain mo
 
-After K070 discovery and once the requirements (K020, K021) are approved, before K077 planning, whenever GOV-AUTH-012 requires a design approval. Smaller changes do not need this playbook (GOV-AUTH-012).
+After K070 discovery, before K077 planning, whenever GOV-AUTH-012 requires a design approval. It starts by writing any requirements (K020, K021) that do not exist yet. Smaller changes do not need this playbook (GOV-AUTH-012).
 
@@ -34,3 +34,3 @@ After K070 discovery and once the requirements (K020, K021) are approved, before
 | `repo_path` | yes | Project root (may be empty in greenfield mode) |
-| `requirement_ids` | yes | The approved requirements (K093) the design covers |
+| `requirement_ids` | no | Existing requirements (K093) the design covers. Step 0 writes the ones that are missing |
 | `design_id` | yes | The design set ID, `DESIGN-<id>`, that the approval will name |
@@ -46,2 +46,3 @@ Load these KB documents, plus their `depends_on` closure: K070, K010, K011, K012
 | The design makes a partitioning, replication, ID, delivery-semantics, feed or multi-store consistency decision (D-85) | K114 (draft; cite an entry's status with it) |
+| The design has any facet of K084 | The documents the K084 Facets table lists for it, including the matching technology profile |
 
@@ -63,2 +64,4 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | GOV-SSOT-002 | existing owners stay |
+| REQ-ENG-005 | requirement sources and proposals |
+| REQ-AC-001 | acceptance criteria |
 | ARC-DES-003 | evidence before new infrastructure |
@@ -98,2 +101,3 @@ Work through the steps in this order: each step uses the ones before it (D-64).
 |---|---|---|
+| 0 | **Requirements.** Take them from the request and the project's documents (REQ-ENG-005), with measurable acceptance criteria (REQ-AC-001) and the roles, edge cases, failures and exclusions. Label what you propose yourself. Ask now only about an open question that would change the design; list the rest for step 8. Skip this step when approved requirements cover the scope. | K093 records in `docs/qa/requirements-traceability.md` |
 | 1 | **Domain model.** Entities, their relationships and owners, business rules, workflows and state transitions (each state, what moves it, who may move it), edge cases and failure scenarios (REQ-AC-006). | `docs/design/domain-model.md` (K099 T6) |
@@ -115,2 +119,3 @@ Default locations apply only where the project has no owner artifact for that in
 |---|---|---|
+| Requirements (step 0) | K093 | `docs/qa/requirements-traceability.md` |
 | Domain model with the cross-check | K099 T6 | `docs/design/domain-model.md` |
@@ -126,3 +131,4 @@ Default locations apply only where the project has no owner artifact for that in
 
-- [ ] Each ID in `requirement_ids` maps to a design element, or the design says why not
+- [ ] Each requirement in scope has a source and measurable acceptance criteria, and proposed ones are labelled
+- [ ] Each ID in `requirement_ids`, and each requirement from step 0, maps to a design element, or the design says why not
 - [ ] The ARC-DES-011 cross-check is recorded with its result
@@ -143,3 +149,3 @@ Present the design set, the cross-check result, the decisions only the owner can
   "purpose": "Design a system, module or major feature before it is implemented: the domain model, architecture decisions, data model, API and integration contract, security design and interface specification, in that order, cross-checked against each other. The result is a design record in `docs/design/` and the ADRs it needs, submitted for the design approval of GOV-AUTH-012 (Gate 1). This playbook writes designs only; implementation is a separate stage (K077 plans it, K082 builds it).",
-  "when_to_use": "After K070 discovery and once the requirements (K020, K021) are approved, before K077 planning, whenever GOV-AUTH-012 requires a design approval. Smaller changes do not need this playbook (GOV-AUTH-012).",
+  "when_to_use": "After K070 discovery, before K077 planning, whenever GOV-AUTH-012 requires a design approval. It starts by writing any requirements (K020, K021) that do not exist yet. Smaller changes do not need this playbook (GOV-AUTH-012).",
   "modes": [
@@ -171,3 +177,3 @@ Present the design set, the cross-check result, the decisions only the owner can
   "inspection_procedure": [
-    "K070 discovery report and the approved requirements",
+    "K070 discovery report and the existing requirements",
     "Existing architecture, data and API conventions (brownfield-feature)"
@@ -189,2 +195,4 @@ Present the design set, the cross-check result, the decisions only the owner can
     "GOV-SSOT-002",
+    "REQ-ENG-005",
+    "REQ-AC-001",
     "ARC-DES-003",
@@ -217,2 +225,3 @@ Present the design set, the cross-check result, the decisions only the owner can
   "execution_steps": [
+    "0 Requirements",
     "1 Domain model",
@@ -227,3 +236,4 @@ Present the design set, the cross-check result, the decisions only the owner can
   "validation_requirements": [
-    "Each ID in `requirement_ids` maps to a design element, or the design says why not",
+    "Each requirement in scope has a source and measurable acceptance criteria, and proposed ones are labelled",
+    "Each ID in `requirement_ids`, and each requirement from step 0, maps to a design element, or the design says why not",
     "The ARC-DES-011 cross-check is recorded with its result",
@@ -245,4 +255,4 @@ Present the design set, the cross-check result, the decisions only the owner can
       "name": "requirement_ids",
-      "description": "The approved requirements (K093) the design covers",
-      "required": true
+      "description": "Existing requirements (K093) the design covers; step 0 writes the missing ones",
+      "required": false
     },
@@ -255,2 +265,3 @@ Present the design set, the cross-check result, the decisions only the owner can
   "outputs": [
+    "requirement.schema.json",
     "report-templates.md#T6",
@@ -281,2 +292,3 @@ Present the design set, the cross-check result, the decisions only the owner can
     "K051",
+    "K093",
     "K099"
~~~~

### G4

~~~~diff
diff --git a/kb/05-playbooks/project-discovery.md b/kb/05-playbooks/project-discovery.md
index d53b535..337092c 100755
--- a/kb/05-playbooks/project-discovery.md
+++ b/kb/05-playbooks/project-discovery.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.0.0
+version: 2.0.0
 owner: kb-maintainer
-last_reviewed: 2026-11-18
+last_reviewed: 2026-12-24
 depends_on: [K010, K011, K012, K013, K099]
-related: [K071, K072, K073, K074, K075, K076, K077, K078, K079, K080]
-sources: [D01 §2, D02 §1, D03 §2, D04 §1, D05 §3, D06 §3, D07 §1, D08 §5 PHASE 1, D09 §2, D10 §1, D11 §1, D12 §2, D13 §3, duplicate-analysis CL-01]
+related: [K071, K072, K073, K074, K075, K076, K077, K078, K079, K080, K084]
+sources: [D01 §2, D02 §1, D03 §2, D04 §1, D05 §3, D06 §3, D07 §1, D08 §5 PHASE 1, D09 §2, D10 §1, D11 §1, D12 §2, D13 §3, duplicate-analysis CL-01, decision-log D-109]
 supersedes: []
@@ -34,2 +34,3 @@ At the start of every engagement. In greenfield mode, it inventories the require
 | `repo_path` | yes | Repository or project root |
+| `depth` | no | `full` (default): the whole core inventory. `targeted`: only the items the route's facets touch (K084) |
 | `extension` | no | Extension block(s) to add: security, ux, review, architecture, framework, audit, planning |
@@ -58,2 +59,4 @@ This playbook applies the rules below. Their text lives only in the referenced s
 | GOV-SSOT-002 | existing owners stay owners |
+| GOV-PRIN-008 | reuse existing |
+| GOV-EVID-015 | re-verify persisted facts |
 
@@ -109,3 +112,3 @@ Also record where the documentation and the implementation disagree.
 
-1. Run the core inventory, then each requested extension block.
+1. **Reuse first.** If a discovery report for the same revision exists, use it and re-verify the facts you rely on. Then run what is missing: the core inventory at the requested `depth`, and each requested extension block. In `targeted` depth, list the items you left out as not inspected.
 2. For every item, classify its provenance: CONFIRMED, INFERRED, PROPOSED or UNKNOWN (K013).
@@ -113,2 +116,3 @@ Also record where the documentation and the implementation disagree.
 4. List the missing information and the access needed to obtain it.
+5. **Reuse findings.** When the request will add something (a component, helper, table, endpoint, dependency or service), record for each one what already exists that could serve, with its location, or the search that found nothing. Include earlier decisions (ADRs) on the same subject.
 
@@ -125,3 +129,4 @@ Default locations apply only where the project has no owner artifact for that in
 
-- [ ] Every core item has evidence or is marked UNKNOWN
+- [ ] Every core item in the requested depth has evidence or is marked UNKNOWN; items left out are listed
+- [ ] Each planned addition has a reuse finding
 - [ ] Every requested extension block is completed
@@ -180,3 +185,5 @@ The project inventory (D05 §3 `project-inventory.md`, D-08 "inventory") is the
     "GOV-EVID-005",
-    "GOV-SSOT-002"
+    "GOV-SSOT-002",
+    "GOV-PRIN-008",
+    "GOV-EVID-015"
   ],
@@ -192,2 +199,3 @@ The project inventory (D05 §3 `project-inventory.md`, D-08 "inventory") is the
   "execution_steps": [
+    "Reuse an existing report",
     "Core inventory",
@@ -196,6 +204,8 @@ The project inventory (D05 §3 `project-inventory.md`, D-08 "inventory") is the
     "Candidate list",
-    "Limitations"
+    "Limitations",
+    "Reuse findings"
   ],
   "validation_requirements": [
-    "Every core item has evidence or is marked UNKNOWN",
+    "Every core item in the requested depth has evidence or is marked UNKNOWN; items left out are listed",
+    "Each planned addition has a reuse finding",
     "Every requested extension block is completed",
@@ -214,2 +224,7 @@ The project inventory (D05 §3 `project-inventory.md`, D-08 "inventory") is the
     },
+    {
+      "name": "depth",
+      "description": "full (default) or targeted: only the items the route's facets touch (K084)",
+      "required": false
+    },
     {
~~~~

### G5

~~~~diff
diff --git a/kb/01-governance/definition-of-done.md b/kb/01-governance/definition-of-done.md
index ecfa19f..94e4989 100644
--- a/kb/01-governance/definition-of-done.md
+++ b/kb/01-governance/definition-of-done.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 1.0.0
+version: 1.0.1
 owner: kb-maintainer
-last_reviewed: 2026-11-18
+last_reviewed: 2026-12-24
 depends_on: [K011, K012, K013, K016]
 related: [K024, K025, K045, K015, K017]
-sources: [C063, D05 §4, D05 §11, discovery/missing-coverage.md GAP-DOD]
+sources: [C063, D05 §4, D05 §11, discovery/missing-coverage.md GAP-DOD, decision-log D-109]
 supersedes: []
@@ -36,3 +36,3 @@ Most checklist items are not new obligations. They point to the rule that alread
 | U1 | Acceptance criteria are met, each with evidence | GOV-EVID-013, GOV-EVID-016 |
-| U2 | Linked to its requirement or finding, and to its milestone | GOV-TRC-003 |
+| U2 | Linked as GOV-TRC-003 requires | GOV-TRC-003 |
 | U3 | Reviewed by someone other than the author | GOV-AUTH-011, K024 |
diff --git a/kb/01-governance/traceability-model.md b/kb/01-governance/traceability-model.md
index 9ff9122..b7518ee 100755
--- a/kb/01-governance/traceability-model.md
+++ b/kb/01-governance/traceability-model.md
@@ -8,8 +8,8 @@ modes: [greenfield, brownfield-feature, brownfield-audit]
 status: approved
-version: 2.0.1
+version: 3.0.0
 owner: kb-maintainer
-last_reviewed: 2026-12-22
+last_reviewed: 2026-12-24
 depends_on: [K013]
 related: [K020, K022, K045, K094]
-sources: [C058, C202, C292, D04 §8, D05 §9, D06 §7, D07 §2, D10 §11, D02 §10, decision-log D-87]
+sources: [C058, C202, C292, D04 §8, D05 §9, D06 §7, D07 §2, D10 §11, D02 §10, decision-log D-87, decision-log D-109]
 supersedes: []
@@ -107,3 +107,3 @@ Every finding with confidence CONFIRMED or LIKELY is linked to a task (ADDRESSES
 
-Every task is linked to at least one requirement (SATISFIES) or finding (ADDRESSES), and to the milestone it belongs to (PART_OF) when milestones exist.
+Every task is linked to at least one requirement (SATISFIES) or finding (ADDRESSES), and to the milestone it belongs to (PART_OF) when milestones exist. A DOCS or CHORE task may instead quote the request it carries out in `request_ref`.
 
diff --git a/kb/06-schemas/task.schema.json b/kb/06-schemas/task.schema.json
index 16238db..ff75a3a 100755
--- a/kb/06-schemas/task.schema.json
+++ b/kb/06-schemas/task.schema.json
@@ -95,2 +95,7 @@
     },
+    "request_ref": {
+      "type": "string",
+      "minLength": 1,
+      "description": "The request this task carries out, quoted or as path#anchor. Enough on its own only for DOCS and CHORE tasks (GOV-TRC-003)"
+    },
     "milestone_id": {
@@ -630,2 +635,16 @@
           ]
+        },
+        {
+          "properties": {
+            "type": {
+              "enum": [
+                "DOCS",
+                "CHORE"
+              ]
+            }
+          },
+          "required": [
+            "type",
+            "request_ref"
+          ]
         }
diff --git a/kb/tools/fixtures/task/invalid-feature-request-ref-only.json b/kb/tools/fixtures/task/invalid-feature-request-ref-only.json
new file mode 100644
index 0000000..f2bda42
--- /dev/null
+++ b/kb/tools/fixtures/task/invalid-feature-request-ref-only.json
@@ -0,0 +1,35 @@
+{
+  "id": "TASK-010",
+  "title": "Add ownership check to GET /orders/:id",
+  "objective": "Close FND-001",
+  "type": "FEATURE",
+  "domain": "SEC-AUTHZ",
+  "priority": "P0",
+  "complexity": "LOW",
+  "effort": "S",
+  "work_status": "VERIFIED",
+  "affected_files": [
+    "src/api/orders.ts",
+    "tests/api/orders.test.ts"
+  ],
+  "proposed_solution": "Filter by owner_id from session.",
+  "acceptance_criteria": [
+    "Non-owner receives 404",
+    "Owner receives order"
+  ],
+  "tests": [
+    "TC-014"
+  ],
+  "approval_id": "APR-001",
+  "author": "agent:impl-1",
+  "reviewer": "agent:review-2",
+  "evidence_level": "VERIFIED_LOCAL",
+  "evidence": [
+    {
+      "kind": "test_run",
+      "ref": "RUN-2026-11-12-03",
+      "environment": "local"
+    }
+  ],
+  "request_ref": "Fix the typo on the login page"
+}
\ No newline at end of file
diff --git a/kb/tools/fixtures/task/valid-chore-request-ref.json b/kb/tools/fixtures/task/valid-chore-request-ref.json
new file mode 100644
index 0000000..0047d29
--- /dev/null
+++ b/kb/tools/fixtures/task/valid-chore-request-ref.json
@@ -0,0 +1,35 @@
+{
+  "id": "TASK-010",
+  "title": "Add ownership check to GET /orders/:id",
+  "objective": "Close FND-001",
+  "type": "CHORE",
+  "domain": "SEC-AUTHZ",
+  "priority": "P0",
+  "complexity": "LOW",
+  "effort": "S",
+  "work_status": "VERIFIED",
+  "affected_files": [
+    "src/api/orders.ts",
+    "tests/api/orders.test.ts"
+  ],
+  "proposed_solution": "Filter by owner_id from session.",
+  "acceptance_criteria": [
+    "Non-owner receives 404",
+    "Owner receives order"
+  ],
+  "tests": [
+    "TC-014"
+  ],
+  "approval_id": "APR-001",
+  "author": "agent:impl-1",
+  "reviewer": "agent:review-2",
+  "evidence_level": "VERIFIED_LOCAL",
+  "evidence": [
+    {
+      "kind": "test_run",
+      "ref": "RUN-2026-11-12-03",
+      "environment": "local"
+    }
+  ],
+  "request_ref": "Fix the typo on the login page"
+}
\ No newline at end of file
~~~~
