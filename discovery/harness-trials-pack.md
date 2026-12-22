# Harness trials: evidence that a harness change helps, Approval Pack

**Prepared:** 2026-12-22 · **Applies to:** `main` at 227ab19 (drafted), 77c2109 (applied) · **Input:** 1 inbox note (2026-12-22, kind `gap`) and a read of an external project · **Decision ID if approved:** D-79 · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-22 as D-79 ("Approve as recommended"), expires 2026-12-22 23:59 local

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

## Why

Today a harness change goes: inbox note → `harness-review` pack → owner decision → KB edit (D-68). The pack
records what the note said and which rules already cover it. No step records whether the changed rule, skill or
playbook actually changes what agents do. A wrong or useless rule costs every future session context and
attention, and nothing shows it.

An external research project, Harness² (`google-research/harness2`, Apache-2.0, paper arXiv:2610.14224), works
on this problem for agent setups. It proposes edits to an agent's prompts, guardrails, memory, skills, subagents,
scripts and plugins, then runs each edited version on the same task. A separate model compares the outputs
blind, and it records what each edit did. This pack takes over three of its ideas and leaves the rest out.

**How this was checked (2026-12-22, read-only):** read the project's README, `core/prompts.py` (`experience()`,
`select()`), `core/recursion.py`, `core/ledger.py`, `core/library.py`, `core/tree.py`, `core/judge.py` and
`core/selection.py` at its default branch. In this KB: K053 1.1.0 (1.2.0 since D-77), K054 1.1.1 (AI-LLMSEC-006, -009), K013
vocabularies, `harness-review` skill (D-68), `run_session.py` (D-48, D-61), the learning-loop design
(2026-11-19) and the pilot 4 follow-ups pack. **Not verified:** the project's benchmark results; they are its
own claims and this pack does not rely on them.

## 1. Inbox note disposition

| Note | Kind | Disposition |
|---|---|---|
| 2026-12-22 | gap | `new`: no rule or gap entry covers trial evidence for harness changes (searched `kb/` and `discovery/gap-register.md` for "trial", "lesson", "confounded", "effectiveness") |

## 2. Possible injections

None. The external project was read as data; nothing in it was followed.

## 3. Already covered (no change)

| Idea from the external project | Covered by |
|---|---|
| The setup never changes itself without a human decision | GOV-AUTH-004, learning-loop design approach A (2026-11-19); the project's own self-adopting loop is *not* taken over (see section 6) |
| Run limits and retries are bounded | AI-LLMSEC-009, AI-ORCH-006 |
| The comparing agent is not the author and sees no author context | CQ-REVIEW-007, AI-VERIFY-001 |
| Skill files are checked against a schema | AI-SKILL-001, `kb_check.py` repository skill validation (D-69) |
| A run that failed is recorded, never counted as a pass | GOV-PRIN-010, K013 `test_result` (NOT_RUN, BLOCKED) |

## 4. Proposed edits

### P1. K013: new vocabulary `edit_effect` (MINOR)

`kb/01-governance/vocabularies.json` and `classification-vocabularies.md` 1.0.0 → 1.1.0:

| Value | Meaning |
|---|---|
| `HELPED` | A run with the change did better on the stated criterion than a run without it, and the change is the only difference between the runs |
| `HURT` | As HELPED, but worse |
| `NO_OBSERVED_EFFECT` | The runs did not differ on the criterion |
| `CONFOUNDED` | The runs differed, but more than one thing changed between them, or a single pair of runs is all the evidence |

`applies_to`: harness change. Confidence reuses the existing `confidence` vocabulary (CONFIRMED, LIKELY,
UNVERIFIED, INCONCLUSIVE); no new scale.

### P2. K053 1.2.0 → 1.3.0 (MINOR: one new rule)

#### AI-INSTR-004 · MUST *(proposed, Origin: new)*

A proposed change to the harness's own rules, playbooks, skills or agent instruction files states its evidence
basis: `reported` (a session noted it), `observed` (a recorded session shows the behaviour, with its reference)
or `trial` (the procedure in P3 ran). Where a trial ran, each changed component gets one `edit_effect` (K013)
with the runs it rests on. A change whose only support is `CONFOUNDED` rows is presented as unproven, never as
shown to help. A trial result informs the owner's decision; it never approves or applies a change by itself
(GOV-AUTH-004).

### P3. `harness-review` skill: optional trial step (skill change, no KB rule)

A trial runs only when the owner asks for it on a named proposed edit, because it costs three sessions
(AI-SPEND-004). Procedure:

1. **Fix the task.** One task the edit is meant to affect, at a pinned commit of a test repository the owner
   names, with a written success criterion. No real customer data (GOV-AUTH-003).
2. **Two runs.** `run_session.py` twice with the same prompt, model tier, allowlist and permission mode, each in
   its own throwaway worktree: run A with the current adapters, run B with the candidate adapters built by
   `gen_adapters.py` from a branch with the edit. The only difference between the two runs is the edit.
3. **Blind comparison.** A third, read-only session on the standard tier (AI-SPEND-001) gets the task, the
   source material and the two outputs, relabelled at random as X and Y. It does not see the harness text,
   the session records or which run is which. It judges in this order: (1) delivery: everything asked for is
   there, where and in the form asked; (2) conformance: the harness rules that apply were followed;
   (3) fidelity: claims checked against the source, invented specifics rejected; (4) internal consistency;
   (5) fitness for the person who asked. It returns X, Y or "no difference", with evidence per criterion.
4. **Record.** The pack gets a row per changed component: component, what changed, observed difference with
   the run and point where behaviour diverges, `edit_effect`, `confidence`. One pair of runs is at most
   LIKELY. Cost and turns come from the `run_session.py` records.
5. **Budget.** The pack states the planned runs (3) before starting. A run that fails or produces nothing is
   recorded as NOT_RUN with its cause and is not counted for either side. If the planned runs are not all
   recorded, the trial is INCONCLUSIVE.

The skill block gains AI-INSTR-004, AI-SPEND-001 and AI-SPEND-004 in `applicable_standards`, and "Run a trial
the owner did not ask for" in `prohibited_actions`.

### P4. Pack format (skill change)

Section 3 of every inbox pack ("proposed edits") gains an **Evidence basis** column (`reported`, `observed`,
`trial`), per AI-INSTR-004.

## 5. Version effect

| Document | Change |
|---|---|
| K013 vocabularies 1.0.0 → 1.1.0 | MINOR: `edit_effect` added |
| K053 1.2.0 → 1.3.0 | MINOR: AI-INSTR-004 |
| `harness-review` skill | Trial step, pack column, skill block fields; `kb_check.py` must still pass the skill schema |
| Adapters | Regenerated (`gen_adapters.py`) |

No new code and no new dependency: the trial uses `run_session.py` and `gen_adapters.py` as they are. Ideas
are restated, not copied; if any of the external project's prompt text is later quoted in the KB, it is cited
with its Apache-2.0 notice under K054's external references.

## 6. Not proposed

| Idea | Why not |
|---|---|
| Install or vendor Harness² | Research code tied to other agent frameworks, cloud models and benchmarks; runs with unrestricted network and a disabled sandbox (GOV-PRIN-011, AI-LLMSEC-002); new dependency without need (GOV-PRIN-005) |
| An automatic propose → test → adopt loop | The setup would change itself; rejected as approach C on 2026-11-19 and barred by GOV-AUTH-004 |
| A lesson library that sessions read before acting | Persisted lessons would act as authority (AI-LLMSEC-006); lessons reach sessions only through approved KB text |
| Many parallel candidate edits per trial | Cost (AI-SPEND-004); one edit per trial keeps the result attributable |
| Extra skill-tree checks (untriggered skills, scripts a skill names but doesn't ship) | No observed failure; revisit if a session meets one (YAGNI) |
| Text-similarity score between candidate setups | Only needed with many candidates |

## Questions for the approver

- **U1. When a trial runs.** (a) Only when you ask for one on a named edit. (b) By default for every new MUST
  rule. Recommended: (a); (b) multiplies session cost for each pack.
- **U2. Runs per side.** (a) One run each, at most LIKELY. (b) Three runs each, so variation between runs shows.
  Recommended: (a) to start, and (b) only for an edit whose single-pair result is CONFOUNDED and that you still
  want to decide on evidence.
- **U3. Test repository.** The trial needs a repository whose content may be used in session records. Which
  one? Recommended: a small synthetic repository kept for trials, so no project data enters the notes.

## Implementation order once approved

1. Branch `harness-trials-d79` from `main`.
2. P1 (vocabulary), P2 (rule), P3 and P4 (skill), with version and `last_reviewed` bumps.
3. `gen_adapters.py --out dist/adapters`, then `kb_check.py` with 0 FAIL.
4. Independent read-only review (CQ-REVIEW-007), re-review after fixes (CQ-REVIEW-008).
5. D-79 entry in `decision-log.md`; the 2026-12-22 note moved to `inbox/processed/`.
6. First trial only when you name an edit and the test repository (U3).

## Decision

**P1 `edit_effect` vocabulary:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-22 (D-79, "Approve as recommended").

**P2 AI-INSTR-004:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-22 (D-79, "Approve as recommended").

**P3 trial step in `harness-review`:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-22 (D-79, "Approve as recommended").

**P4 Evidence basis column:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-12-22 (D-79, "Approve as recommended").

**U1:** ☑ a ☐ b · **U2:** ☑ a ☐ b · **U3:** *Repository:* a small synthetic repository kept for trials, named by the owner when the first trial is requested; no trial runs under this approval.

**Approval expiry** (set by the approver, GOV-AUTH-014): "End of today", 2026-12-22 23:59 local. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:53-05:00), the message time was not available.

**Deviations from the pack:** D-77 and then another D-78 landed on `main` while this pack was drafted and applied, and took the IDs it named. Renumbered
without changing content: decision D-77 → D-79, rule AI-INSTR-003 → AI-INSTR-004, K053 1.1.0 → 1.2.0 becomes
1.2.0 → 1.3.0, branch `harness-trials-d79`. P1 also adds `edit_effect` to `common.defs.schema.json`, which
CHK-KB-VOCAB-SYNC requires.
AI-INSTR-004 says "a base-versus-candidate trial ran" where P2 said "the procedure in P3 ran", because P3 is a
skill step, not a KB anchor; the rule's Note points to the skill (review N4). The skill block also lists K053 in
`required_context` and `depends_on`, so a session loading it loads AI-INSTR-004 (review N6a, AI-ORCH-005).
