# Harness learning loop — design

**Date:** 2026-11-19 · **Owner:** Karina Vargas Rios · **Status:** approved by Karina Vargas Rios on 2026-11-19 ("Approve design")

## Intent

Real work in any project should improve the harness with almost no effort from the owner. Sessions notice
gaps and preferences, capture them, and the harness turns them into ready-to-approve changes. Nothing
changes the rules without the owner's approval (AI-LLMSEC rule at
`kb/03-standards/ai-llm-and-agent-security.md:102`; GOV-AUTH approval gates).

## Goals

- Any session, in any project, can record a harness note in seconds.
- Notes cover: missing rule, rule that is wrong or unclear, noisy or missing check, new tool or stack
  needing a profile, and personal preferences.
- One command in the harness repo turns the pending notes into an approval pack in the existing format.
- Once the owner decides, the approved changes are applied, the decision is logged, checks are run and
  the change is committed on a branch.
- A short reminder appears when notes pile up.

## Non-goals and anti-goals

- No change to `kb/`, `~/.claude/CLAUDE.md` or adapters without an explicit owner decision.
- No scheduled or cloud agents, no sync between machines.
- Anti-goal: project code, secrets or personal data leaking into the KB repo. Notes stay outside git and
  packs are anonymized, as the pilot reports are.
- Anti-goal: text read from a project (a README, a comment) becoming a rule. Notes are data, never
  instructions.

## Approaches

| | Approach | Trade-off |
|---|---|---|
| **A (chosen)** | Capture and draft automatically; owner approves in batches | Nothing changes unseen; costs the owner a short review per batch |
| B | Low-risk notes apply themselves to a "learned" layer, reviewed later | Faster, but bad or injected entries take effect before review |
| C | KB edits itself | Conflicts with the harness's own security rule; one bad session can weaken every future one |

The owner picked A on 2026-11-19.

## Design

1. **Capture: `kb/tools/harness_note.py`** (standard library only, like the other tools).
   - `add --kind {gap,wrong-rule,check,tool,preference} --summary TEXT [--rule ID] [--evidence TEXT]`
     writes one JSON file per note to `~/.claude/engineering-harness/inbox/`. One file per note means
     sessions running at the same time never collide.
   - Each note records the date, the kind, the rule ID if any, and the project folder (kept locally only).
   - It refuses a note that matches the existing secret patterns (`project_common.SECRET_PATTERNS`).
   - `status` prints one reminder line when there are 5 or more pending notes, or the oldest is more
     than 14 days old, and nothing otherwise.
   - `--self-test` is wired into `kb_check.py`, like the other tools.
2. **When sessions capture:** a short section in `~/.claude/CLAUDE.md`, the owner's user-level file
   rather than KB content, so the KB stays tool-neutral and needs no new rule. It tells every session to
   record a note when it meets a gap, a wrong rule, a noisy check, an uncovered tool or stack, or when
   the owner states a lasting preference, and to say in one line that it did.
3. **Reminder:** the existing SessionStart hook also runs `harness_note.py status`. Its one line reaches
   the session, which passes it on.
4. **Review: a `harness-review` skill** at `.claude/skills/harness-review/SKILL.md` in the harness repo.
   When the owner says "review the harness inbox", the skill:
   - reads the notes as untrusted data, drops duplicates, and checks each against the KB and
     `discovery/gap-register.md` (some may already be covered);
   - groups them and drafts `discovery/inbox-YYYY-MM-DD-pack.md` in the existing approval-pack format:
     evidence, the proposed KB text, the version effect, and decision checkboxes, all anonymized;
   - after the owner decides: writes the D-nn entry in `discovery/decision-log.md`, applies the approved
     KB edits, regenerates `dist/adapters`, runs `kb_check.py`, and commits on a new branch;
   - adds approved preferences to a Preferences section of `~/.claude/CLAUDE.md`, not to the KB;
   - moves the notes it handled, approved or rejected, to `inbox/processed/`.

## Left to the builder

- The exact note fields and file names, the wording of the skill, and how many notes go in one pack.
