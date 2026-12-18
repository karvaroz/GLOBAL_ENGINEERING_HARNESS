# UX design operations: blocked runs, baselines, scope and budget, fixtures, harness evaluation, Approval Pack

**Prepared:** 2026-12-18 · **Applies to:** branch `ux-design-workflow-d72` (D-72 and D-73 applied, not merged) · **Decision ID if approved:** D-74 · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-18 as D-74 ("Approve D-74, option a")

The owner pasted (2026-12-18) a second proposal, a full plugin design with an independent evaluator,
QA gate contract, Stop hook and DESIGN.md, followed by a critique of it. Most of it is already in the KB
after D-72 and D-73. This pack covers what is still missing, and asks one open question about
delivery as a Claude Code plugin.

Nothing in `kb/` has been changed. This pack proposes changes and you decide them.

**How this was checked (2026-12-18):** read K079 1.2.0, K043 3.0.0, K100 rows CHK-A11Y-AUTO,
CHK-UI-VISUAL-REGRESSION, CHK-DESIGN-TOKENS, the test-result vocabulary in K013 (D-03a), PERF-ENG-001…003
headings, QA-NFR-001, AI-INSTR-001, D-67 (pilot pattern). Tool facts are from D-73 §F. I did not verify
`claude plugin eval` beyond its description in this session's tool list.

## Already covered (no change)

| Proposal item | Covered by |
|---|---|
| Evaluator is a separate, read-only role | AI-VERIFY-001, CQ-REVIEW-007, K079 Roles |
| Scored criteria with thresholds, evidence per score | UX-UI-013, K079 default rubric |
| PASS / FAIL / BLOCKED, "a check that never ran is not a pass" | K013 test result vocabulary (NOT_RUN, PASSED, FAILED, BLOCKED, INCONCLUSIVE); GOV-EVID-001, GOV-PRIN-010 |
| Bounded correction rounds, then report | AI-ORCH-006, AI-LLMSEC-009 |
| Axe, responsive, visual regression, functional tests | CHK-A11Y-AUTO, UX-UI-003, CHK-UI-VISUAL-REGRESSION, UX-UI-009 |
| DESIGN.md as the single token source, drift check | UX-DS-003, CHK-DESIGN-TOKENS (`@google/design.md diff`) |
| External page content is data | AI-LLMSEC-001, K079 step 2 |
| "Originality" not a hard gate | UX-UI-013, K079 rubric (advisory) |
| Form, keyboard, error and empty-state reviews | K079 step 3 (Forms, Accessibility), UX-UI-004 |
| Handoff file | AI-ORCH-001 assignment records, AI-CONDUCT-003 T3 reports |

## P1. K043 3.0.0 → 4.0.0 (MAJOR: new MUST)

### UX-UI-014 · MUST *(proposed, Origin: new)*

A visual-regression baseline changes only as part of an approved task (GOV-AUTH-004) whose record
names the screens whose baselines change and why. The verifier never updates a baseline. A baseline
diff with no such task is a regression until a person decides otherwise.

- **Verification:** each baseline change in a commit maps to an approved task that names it.
- **Enforceability:** E-STRUCT · **Checks:** CHK-UI-VISUAL-REGRESSION (condition widened, P3)

## P2. K079 1.2.0 → 1.3.0 (MINOR: new sections)

1. **Verification outcome.** The verifier's round outcome uses K013 test results: PASSED only when every
   required check ran and passed; BLOCKED when the app, a route, a browser, test data or a baseline was
   unavailable; never PASSED with missing evidence.
2. **Rubric source of truth.** Whether user journeys work comes from the project's functional tests
   (UX-UI-009), not from a score; the rubric is for what tests cannot judge.
3. **Scope and budget** (INFO): run checks on the screens the change touches plus a small smoke set;
   deterministic checks (accessibility, overflow, functional tests) always; visual regression and full
   rubric scoring when the change touches styling, layout or tokens. Set the round, time and token limits
   per task (AI-LLMSEC-009); when a limit is reached, report the open findings.
4. **Test fixtures** (in step 2, citing GOV-AUTH-003): a test account without destructive permissions,
   seeded synthetic data and the feature-flag states in scope; the verifier performs no destructive
   action even where the UI offers one.
5. **Token changes.** An intentional token change is part of an approved task and shown by
   `design.md diff`; a drift finding is a token value in code that no approved task introduced.
6. **More review questions** in step 3: theme parity (light, dark, high contrast where supported);
   text expansion, truncation and right-to-left layout where the product is localized; Core Web Vitals
   (LCP, CLS, INP) as an assessment question for perceived performance. No KB rule names them yet
   (checked 2026-12-18), so they are measured against thresholds only where the project documents
   them (QA-NFR-001).

## P3. K100 2.5.0 → 2.5.1 (PATCH: condition text)

CHK-UI-VISUAL-REGRESSION condition gains: "a baseline file changed in the diff is reported unless an
approved task names it (UX-UI-014)".

## P3b. K082 implementation playbook: load the UX rules for UI tasks (MINOR)

The D-73 review found that a K082 verifier never loads UX-UI-013, the K079 rubric, UX-UI-009 or
UX-A11Y-002: K082's `depends_on` closure contains neither K043, K044 nor K079. Proposed: for a task
that changes a user interface, K082's required context adds K043 and K044, and its verification step
points to the K079 default rubric. Alternative: move the rubric into K043 as INFO content.

## P4. Pilot: evaluate the workflow itself (like D-67)

A one-off, read-only pilot on one of your frontend repositories, on a local copy:
1. Seed known defects on a branch that is never merged (a removed focus ring, a contrast failure,
   overflow at 320 px, a token bypass, a broken empty state).
2. Run K079 with the verifier twice per defect, and once on the clean branch.
3. Record anonymised counts only: defects caught, false failures, score variance between runs.

This measures whether the verifier is calibrated before anyone relies on it. Results go in a "D-74
pilot record", as D-67's did. The repository is chosen by you at run time.

## Open question: delivery as a Claude Code plugin

Both pasted proposals deliver the workflow as a Claude Code plugin, for automatic routing and
enforcement (a Stop hook that blocks "done" until the QA gate passed). D-72 chose to keep the
workflow in the KB, and AI-INSTR-001 generates only AGENTS.md and CLAUDE.md "for now; adding one later
needs only a new adapter template". So the KB already allows a third path that is not a separate
harness:

- **U1-a (recommended for now):** stay with AGENTS.md routing (the K079 row). No plugin.
- **U1-b:** a later pack for a **generated** Claude Code adapter: a plugin built by `gen_adapters.py`
  from K079 (a skill from its skill block, a read-only verifier agent, a pinned Playwright MCP, an
  optional Stop hook keyed to a task-scoped `qa_required` state file), with a `claude plugin eval`
  suite. It would be regenerated from the KB, never edited by hand, so it is not a second harness.

## Not adopted

| Item | Why |
|---|---|
| A hand-written plugin with its own skills, criteria and templates | D-72; AI-INSTR-001 (see U1-b for the generated alternative) |
| A Stop hook now | Needs U1-b; without a plugin it would be a per-user settings change that nothing regenerates |
| Ten-point thresholds per criterion | D-73 chose 1–5 with pass at 3; a project may set its own |
| Separate skills for form, keyboard, content, data density, empty states | Covered by K079 step 3 and UX-UI-004; content and microcopy stay in GAP-UXSPEC |

## Decisions for you

- **D1:** approve P1, P2, P3, P3b and P4 (or name the parts to drop).
- **U1:** plugin delivery: a (no plugin, recommended) or b (prepare a pack for a generated adapter).
