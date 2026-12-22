# Grilling skill: interview the owner to settle decisions before commitment, Approval Pack

**Prepared:** 2026-12-22 · **Applies to:** `main` at 227ab19 · **Decision ID if approved:** D-77 (next free at drafting) · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-22 as D-78 (drafted as D-77; renumbered at merge, D-77 was taken meanwhile) ("Approve as recommended"), expires 2026-12-22 23:59 local

The owner asked how to bring the `/grill-me` skill (aihero.dev/skills-grill-me) into the global harness, then asked
for a draft. Nothing in `kb/`, `.claude/skills/` or `~/.claude/` has been changed. This pack proposes changes and you
decide them.

**How this was checked (2026-12-22):**
- Read the aihero.dev pages for grill-me and grilling (no skill text on them).
- Read the upstream files via `gh api` at the pinned commit 6634aff3416b6cd9cc6ac825ab68349096ff35eb of
  https://github.com/mattpocock/skills:
  - `skills/productivity/grilling/SKILL.md`, the method;
  - `skills/productivity/grill-me/SKILL.md`, which is only "Call the Skill tool with "grilling"" plus
    `disable-model-invocation: true`.
- Licence: `LICENSE` at that commit is MIT, Copyright (c) 2026 Matt Pocock. The SPDX id was checked with
  `gh api …/license`.
- Read in the KB:
  - REQ-ENG-003 (K020), GOV-PRIN-015, GOV-AUTH-001/012/014 and ARC-ADR-001 (K023);
  - the procedure of K083 1.0.0;
  - the skill schema K096, and the check CHK-KB-SKILL-BLOCKS in `kb_check.py`.
- Facts about Claude Code skill invocation come from code.claude.com/docs/en/skills (via Context7):
  - by default both the user (`/name`) and Claude can invoke a skill;
  - personal skills live in `~/.claude/skills/<name>/SKILL.md`.

## Already covered (no change)

| Upstream idea | Covered by |
|---|---|
| Finding facts is the agent's job, never the user's | GOV-PRIN-015 |
| Don't fill gaps with guesses | GOV-PRIN-002 |
| Record what's ambiguous or depends on an outside decision | REQ-ENG-003 (records the defect; says nothing on how to resolve it) |
| Owner decisions listed before design approval | K083 step 8 ("List the decisions only the owner can make") |

## Gap

The harness says what to record and when to stop for the owner. It has no procedure for *getting* the owner's
decisions. Nothing tells the agent how to:
- find every open decision;
- ask the questions in dependency order;
- separate looked-up facts from owner choices;
- know when it is done.

The inbox note of 2026-12-22 (kind gap, REQ-ENG-003) records this.

## P1. New repository skill `.claude/skills/grilling/` (draft ready)

Draft files: `discovery/drafts/grilling/SKILL.md` and `discovery/drafts/grilling/LICENSE-upstream`, the upstream
MIT text verbatim. Once approved, both move to `.claude/skills/grilling/`.

**From upstream, kept:**
- the design tree;
- rounds over the whole frontier;
- numbered ❓ questions, each with a ➡️ recommended answer;
- each question worded so "yes" accepts the recommendation;
- facts looked up by a subagent, decisions left to the user;
- stop when the frontier is empty;
- a confirmation gate before anything is acted on.

**Harness additions:**

| Addition | Why |
|---|---|
| Fact provenance (source plus CONFIRMED / INFERRED / UNKNOWN) | GOV-PRIN-002, K012 |
| Passive agreement check: if every recommendation is accepted, confirm the 1–2 highest-impact ones with their consequence stated | Upstream docs name "agreed, agreed, agreed" as the main failure mode |
| "Needs prototype or spike" open item for questions talk can't settle | Upstream sends these to a `prototype` skill the harness doesn't have |
| **Record mode**: writes `docs/design/grilling-<topic>-YYYY-MM-DD.md`, and ADR drafts (`proposed`) for decisions meeting ARC-ADR-001; the owner's existing decision store wins (GOV-SSOT-002). **Chat-only mode** writes nothing, as upstream does | Upstream's grilling is stateless; decisions would otherwise leave no evidence |
| Confirmation gate is not an approval; an approval goes through GOV-AUTH-014 as a separate step | Upstream docs: weaker models skip the gate and start building |
| Subagents for facts are read-only and on the standard tier | AI-SPEND-002 |
| K096 skill block | AI-SKILL-001; validated by CHK-KB-SKILL-BLOCKS |

**Verified:** a scratch copy of the KB with the draft placed in `.claude/skills/grilling/` passes CHK-KB-SKILL-BLOCKS
("13 playbook and 2 repository skill blocks valid against skill.schema.json; cited rules and KB ids resolve").
The copy's only other failure was CHK-KB-ARCHIVE-HASHES. That failure comes from the copy itself, which left out
`archive/`.

One skill, not two. Upstream splits a model-invocable `grilling` from a user-only `/grill-me` wrapper. In Claude
Code, one skill can be invoked both ways by default, so `/grilling` works and K083 can use it too.

Not a dependency record (K087). No package is installed: the harness owns the adapted text. The source, commit and
licence are recorded in the skill's "Source and licence" section and in this decision (AI-LLMSEC-005).

## P2. Make it global: `~/.claude/skills/grilling` (owner config, outside `kb/`)

A skill in the harness repo's `.claude/skills/` loads only in sessions inside the harness repo. To reach every
project it must also be a personal skill.

- **(a) Recommended.** A symlink `~/.claude/skills/grilling` → `<harness main checkout>/.claude/skills/grilling`.
  There is one source (GOV-SSOT-001), and approved KB changes reach every project when `main` is updated.
- **(b)** A copy, refreshed by hand at each change, the same way `~/.claude/engineering-harness/AGENTS.md` is.

## P3. K083 1.0.0 → 1.1.0 (MINOR: new optional output)

- **Step 8**, insert before "List the decisions only the owner can make":
  > Where decisions only the owner can make are still open, clear them first with the grilling skill in record
  > mode and cite its record.
- **Outputs**, add the row:
  > `| Grilling record (optional) | grilling skill, record mode | docs/design/grilling-<topic>-YYYY-MM-DD.md |`

No new rule, no new obligation. The step is optional ("where … still open").

## Not proposed

- A `/grill-me` alias skill. `/grilling` already works (U2).
- Upstream's `grill-with-docs`, `domain-modeling` and `prototype` skills. These were not read, and no need has been
  shown (GOV-PRIN-005).
- Changing K070. Discovery takes an inventory of what exists; it does not settle decisions (U3).

## Questions for the approver

- **U1.** Should P2 use the symlink (a, recommended) or a copy (b)?
- **U2.** Should there also be a `/grill-me` alias for the upstream name? Recommended: no.
- **U3.** Should K070 greenfield mode also point to grilling? Recommended: no.

## Implementation order once approved

1. Create the branch from `main`. Append D-77 to `discovery/decision-log.md`.
2. Move `discovery/drafts/grilling/*` to `.claude/skills/grilling/`, and replace "D-nn (pending)" with D-77.
3. Apply P3 to K083, bumping `version` and `last_reviewed`. Run `gen_adapters.py`.
4. Run `kb_check.py`: 0 FAIL.
5. Run an independent read-only review in a separate session (CQ-REVIEW-007).
6. Apply P2 after the branch is merged, so the symlink points at `main`.
7. Move the 2026-12-22 gap note to `processed/`. Report in T3 format.

## Decision

**P1 grilling skill** ☑ Approve ☐ Reject · *Notes:* "Approve as recommended"

**P2 global install** ☑ Approve (a) ☐ Approve (b) ☐ Reject · *Notes:* "Approve as recommended" (U1 a, U2 no alias, U3 no K070 change)

**P3 K083 step 8** ☑ Approve ☐ Reject · *Notes:* "Approve as recommended"

**Expiry of this approval:** "End of today" = 2026-12-22 23:59 local (approver set it when asked, GOV-AUTH-014)
