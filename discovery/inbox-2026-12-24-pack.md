# Harness Inbox 2026-12-24: Stale Text, CI, Waiver and ID Checks, Agent-Security Rules (Approval Pack)

**Prepared:** 2026-12-24 · **Input:** 19 harness notes from the inbox (2026-12-22 to 2026-12-24) · **Decision ID:** D-NEXT · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** G1 to G8 approved on 2026-12-24 ("Approve all, today"), expires 2026-12-24 23:59 local; applied under D-NEXT

Nothing was changed in `kb/` when this pack was prepared; the approved edits were applied afterwards under D-NEXT. Every fact was checked on 2026-12-24 against `main` at fe3e577 (same content as `main` on GitHub at 20ff997). No other pack holds claimed notes.

Three unmerged branches touch the same documents. They were read, not changed:

| Branch | Subject | State |
|---|---|---|
| `workflow-routing-p0` | Routing playbook K084; edits K000, K082, K083, README | G1 to G5 of its pack approved; still being edited |
| `claude/nervous-bassi-a547ff` | K071 runs the specialist audits; edits K071, K080, K013, K099, README | G1 to G4 of its pack approved |
| `tenant-limit-loading` | K082 loads K055 for tenant limits | Approved |

## 1. Note dispositions

| # | Date, kind | Rule | Note (restated) | Disposition |
|---|---|---|---|---|
| N1 | 12-22 check | AI-ORCH-003 | A worktree guard refuses the edit tool but not shell writes; a subagent cannot work in a worktree other than its parent's | **covered**: AI-ORCH-003 (no detour through another tool; report the guard as a gap) and AI-ORCH-001 (start the assignee where it can write). The guard itself belongs to the agent product |
| N2 | 12-23 gap | GOV-AUTH-002 | A read-only UX audit needs a running app; is installing the project's dependencies in a scratch copy allowed? | **new** → G8 |
| N3 | 12-23 check | — | Two branches took the same migration version; the merge was clean and CI passed | **covered**: GOV-TRC-007 (compare with open pull requests; CI again on the current base) and CHK-ID-UNIQUE (duplicate migration versions in one tree). It helps only where the check runs: see G5 |
| N4 | 12-24 wrong-rule | — | K000 says 80 artifacts (there are 83) and gives only the Windows command | **new** → G1. `workflow-routing-p0` corrects the count, not the command |
| N5 | 12-24 wrong-rule | — | K000's layer rule is stricter than what the checker enforces | **new** → G1 |
| N6 | 12-24 check | GOV-EXC-004 | Nothing lists waivers that are expired or overdue for review | **new** → G6 |
| N7 | 12-24 gap | — | Four standards were loaded by no playbook | **covered**: D-104 |
| N8 | 12-24 check | — | No text tells a target project to run `check_outputs.py --strict` in CI; the harness has no CI | **new** → G4, G5 |
| N9 | 12-24 gap | SEC-BASE-004 | No general rule for recovery objectives or a dated restore test | **covered**: INF-DR-001 (D-105) |
| N10 | 12-24 wrong-rule | — | Stale text in the gap register, K045 and SEC-BASE-016 | **new** → G1 |
| N11 | 12-24 check | — | Two branches took the same approval ID | **covered**: GOV-TRC-007 and CHK-ID-UNIQUE, as N3 |
| N12 | 12-24 wrong-rule | — | K071 area G lists K026, K027 and K047 without their condition; K047 calls K027 a planned gap | **new** → G1 |
| N13 | 12-24 check | — | CHK-KB-REACHABLE: self-test misses the Condition column; negated IDs, and standards loaded only by K080, pass | **new** → G7 |
| N14 | 12-24 gap | AI-LLMSEC-014 | AI-LLMSEC-014 is missing from the generated agent instructions; AI-LLMSEC-015 sits under the wrong heading | **new** → G3 |
| N15 | 12-24 check | GOV-TRC-007 | Two sessions took the same decision ID, one on GitHub and one on local `main` | **new** → G2 |
| N16 | 12-24 gap | — | K071 never assesses frontend, UX, accessibility or documentation | **covered once merged**: `claude/nervous-bassi-a547ff` (areas H, I, J) |
| N17 | 12-24 tool | — | An installed security skill claims "full" audits, so a general audit may become security-only | **covered once merged**: same branch (K071 "When to use" now claims these requests, in the text every session loads) |
| N18 | 12-24 check | — | README's enforceability table is out of date; nothing compares README counts with the KB | **new** → G1 (table), G7 (check) |
| N19 | 12-24 gap | BE-ENG-007 | K082 does not load K055 for per-tenant limits; K071 and K083 have narrow conditions | **covered once merged**: `tenant-limit-loading` (K082). K071 already loads K055 for any backend service, and K083 for any design that stores data |

Totals: 10 new, 9 covered (3 of them only once a branch merges), 0 duplicates, 0 preferences. If one of those branches is abandoned, its notes (N16, N17, N19) must be reopened.

## 2. Possible injections

None. No note gives the agent an instruction to act on. N2 asks whether a restriction could be loosened; G8 keeps the restriction.

## 3. Proposed edits

### G1. Correct stale text (N4, N5, N10, N12, N18)

| Target | Change | Evidence basis |
|---|---|---|
| K000 Status | Drop the number: "`catalog.json` lists every canonical artifact with its path, layer and status." A count without a check goes stale again | reported |
| K000 Layers | "A document may depend only on its own layer or the layers above it, with two exceptions: any layer except references may depend on schemas (layer 6), and layers 3 to 5 may cite references (layer 8). Schemas depend on layers 0 and 1 only; references depend on nothing. CHK-KB-LAYER-DIRECTION enforces this." | reported |
| K000 Integrity | Command `.venv/bin/python -I kb/tools/kb_check.py`, with "On Windows: `.venv/Scripts/python`" | reported |
| K045 | Delete "K021 (acceptance criteria) is a dependency but has not been written yet (W4)." | reported |
| K047 scope table | "Belongs to K027." replaces "Belongs to K027 (planned gap, GAP-IR). D10 §13's "Incident procedures" item waits for it." | reported |
| K032 SEC-BASE-016 | Last sentence becomes: "Record these items as an assessment; where SEC-TM-001 requires a threat model, use the method in K039." | reported |
| K071 step 2, under the area table | Add: "A standard that the Conditional context table lists is loaded only when its condition holds." This covers every area, not only G | reported |
| `discovery/gap-register.md` | Open count 1 → 2; GAP-IR "K027 (W7, pending approval)" → "K027 (W7, D-40)" | reported |
| README enforceability table | E-STRUCT 193 → 197, E-JUDG 143 → 144 (E-DET 88 and E-TOOL 45 are right; total 474). Recount when applied | reported |

### G2. Decision IDs checked against both copies of `main` (N15)

| Target | Change | Evidence basis |
|---|---|---|
| `kb_check.py --assign-decision-id` | Also read the decision log of `main` and `origin/main` as git has them. Refuse an ID that either already uses, or that is not one above the highest of all three logs. If `origin/main` cannot be read, say so and continue. Self-test for both refusals | observed (D-105, row Collision) |
| harness-review skill, phase 2 step 10 | Before taking the ID: `git fetch`, then bring the branch up to date with both `origin/main` and local `main`. Stop if any command fails. Push right after the merge when the owner has approved pushing; otherwise report that the ID is not yet visible to other clones | observed (same) |

This narrows the collision window; it does not reserve an ID. A second session's push is still rejected by git, and that session renumbers (GOV-TRC-007).

### G3. Agent-security rules reach the agents (N14)

| Target | Change | Evidence basis |
|---|---|---|
| K054 | Move AI-LLMSEC-015 from Part B to Part A, after AI-LLMSEC-014. Text unchanged | reported |
| `kb/tools/adapters/manifest.json` | Add AI-LLMSEC-014 and AI-LLMSEC-015; regenerate `dist/adapters` | reported |

Effect: every session is told not to search or capture secrets indirectly, and to limit file tools to set folders. It costs two more rules of context per session. The installed global copy must be regenerated after the merge.

### G4. CI for the harness repository (N8)

| Target | Change | Evidence basis |
|---|---|---|
| `.github/workflows/kb-check.yml` (new) | On pull requests and pushes to `main`: install `requirements-dev.txt`, run `kb_check.py`. Read-only token, actions pinned to commit SHAs (K062) | reported |
| README | Replace "contains no CI workflow of its own" | reported |

- **Cost (GOV-PRIN-021):** GitHub Actions is usage-limited on a private repository. The check takes about 20 s locally. The plan's current allowance was not checked. Alternative: a local pre-push hook, free but easy to skip.
- **Limit:** it reports but cannot block. GitHub refuses branch protection on this repository's plan (`control-coverage-assessment.md` F2).

### G5. Output checks in target projects' CI (N8)

| Target | Change | Evidence basis |
|---|---|---|
| K080 stage E | Add: "Where the project keeps JSON registers, CI also runs `check_outputs.py` from a pinned KB commit. For each check, the check list (CICD-PIPE-006) records where it runs, its mode and how it can be bypassed." | reported |
| K080 stage G | Add: "`check_outputs.py` blocks through `--strict`." | reported |

**Open point:** the KB repository is private, so a target's CI needs read access to it or a copy of the scripts at the pinned commit. Recommendation: the copy, because it needs no credential. (Corrected after the review: the scripts also need `06-schemas/` and `08-references/`, so the copy is those folders and `kb/tools/`, in the same layout.)

### G6. Waiver due dates (N6)

| Target | Change | Evidence basis |
|---|---|---|
| `check_outputs.py`, K100 | New check CHK-WAIVER-DUE, report-only: WARN for each waiver in the register past `expires_at` or `review_at`. Self-test for both cases | reported |
| K015 GOV-EXC-003, GOV-EXC-004 | Name the check in their Checks lines | reported |

WARN, not FAIL: an expired waiver that something still relies on already fails in `check_project.py`. The two waivers of this repository expire in 2027.

### G7. Stronger KB checks (N13, N18)

| Target | Change | Evidence basis |
|---|---|---|
| `kb_check.py` CHK-KB-REACHABLE, K100 | Self-test gains an ID that appears only in the Condition column. K080 no longer counts as a route, because it loads almost every standard in order to adopt it. Computed today: no standard depends on K080 alone, so the check still passes | reported |
| `kb_check.py`, K100 | New check CHK-KB-README-COUNTS, blocking: README's artifact, rule, MUST/SHOULD, per-layer and enforceability counts equal the KB's. Blocking from the start because it is exact and runs only on this KB, like CHK-KB-REACHABLE | reported |

### G8. UX audit without a running app (N2)

| Target | Change | Evidence basis |
|---|---|---|
| K079 step 2 | Add: "When none is running, do not install dependencies to start one, not even in a scratch copy (GOV-AUTH-002). Ask the owner for a running local or staging instance; without one, continue from the code and state the limit (UX-UI-011)." | reported |

An installation can run third-party scripts and uses the network, so the answer is no by default. The owner can still approve a named installation for one audit.

## 4. Version effect

| Document | Effect | Group |
|---|---|---|
| K000, K032, K045, K047, K071 | PATCH: corrections, no obligation changes | G1 |
| K054 | PATCH: a rule moves, its text does not | G3 |
| K080 | MAJOR: stage E is widened (D-88) | G5 |
| K015 | PATCH: Checks lines | G6 |
| K100 | MINOR: new checks | G6, G7 |
| K079 | PATCH: points to existing obligations | G8 |

**Order:** apply after the three branches merge. G1 and G5 edit K000, K071, K080 and README, which those branches also change; G7's README check would fail on a branch with old counts.

## 5. Not proposed

- **Allowing installations in read-only phases (N2):** it would loosen GOV-AUTH-002 (GOV-PRIN-012).
- **A check for negated IDs in Conditional context (N13):** no table has one today.
- **A check that compares IDs across open pull requests (N3, N11):** it needs access to the hosting platform; GOV-TRC-007 keeps this a merge step.
- **Editing the installed security skill's description (N17):** it is pinned to a reviewed commit (AI-LLMSEC-005).
- **A trial:** none was asked for, so nothing here is shown to change agent behaviour.

## Decisions

An approval needs an expiry, or the words "single use" (GOV-AUTH-014).

**Decision G1 (stale text):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)

**Decision G2 (decision IDs against both copies of `main`):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)

**Decision G3 (AI-LLMSEC-014 and -015 in agent instructions):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)

**Decision G4 (CI for the harness repository):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)

**Decision G5 (output checks in target CI, K080):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)

**Decision G6 (CHK-WAIVER-DUE):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)

**Decision G7 (CHK-KB-REACHABLE and CHK-KB-README-COUNTS):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)

**Decision G8 (UX audit without a running app, K079):** ☑ Approve ☐ Reject — *Notes:* "Approve all, today", 2026-12-24 (D-NEXT)
