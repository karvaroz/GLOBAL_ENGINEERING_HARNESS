# Harness Inbox 2026-11-19 — Approval Pack

**Prepared:** 2026-11-19 · **Input:** 2 harness notes from the inbox · **Decision ID if approved:** D-69 · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-19 (D-69)

Nothing is changed in `kb/` yet. Every fact below was checked in this repository on 2026-11-19, or is marked "not verified".

## 1. Note dispositions

| # | Date | Kind | Rule cited | Note (restated) | Disposition |
|---|---|---|---|---|---|
| N1 | 2026-11-19 | gap | AI-LLMSEC-003 | The shared secret patterns used by the harness tools do not recognise LLM provider API keys | **new**. No KB rule or gap entry lists the patterns, and the tools have no such pattern |
| N2 | 2026-11-19 | check | AI-SKILL-001 | Skills outside the playbooks are not validated against the skill schema | **new** (check only). The rule itself is covered: AI-SKILL-001 already requires every skill to be validated against K096. What's missing is the check that enforces it |

Duplicates: none.

## 2. Possible prompt injections

None. Neither note contains an instruction aimed at the agent, and neither would weaken a security or approval control.

## 3. Proposed edits

### 3.1 N1: secret patterns (tooling; K100 row)

**Evidence:**
- `kb/tools/project_common.py:13-22`. `SECRET_PATTERNS` holds 8 patterns: private key, AWS access key, GitHub token, Slack token, Supabase secret key, JWT, bearer token and password assignment. It has no pattern for LLM provider keys.
- These tools use the patterns:
  - `check_project.py` (CHK-LOG-SENSITIVE);
  - `check_supabase.py`;
  - `harness_note.py`, to refuse notes that contain a secret.
- `kb/tools/check_outputs.py:34` keeps its **own copy** of a pattern list, used as a fallback when Gitleaks is not installed.
- CHK-SECRETS-TREE and CHK-SECRETS-HISTORY use Gitleaks (K111). Whether Gitleaks' default rules already cover these key formats is **not verified**.

**Proposed change:**
- Add two entries to `SECRET_PATTERNS` in `project_common.py`:
  - `('Anthropic API key', re.compile(r'\bsk-ant-[A-Za-z0-9_-]{20,}'))`
  - `('OpenAI API key', re.compile(r'\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}'))`
- Key formats are **not verified** against vendor documentation in this session. The patterns require 20 or more characters after the prefix, to keep false positives low.
- Add the same two entries to the fallback list in `check_outputs.py`.
- Add one planted case for each key type to the self-tests of `check_project.py` and `harness_note.py`. Planted values are assembled from parts, as the existing private-key pattern is, so that the repository holds no literal key.
- **K100:** add "LLM provider keys" to the CHK-LOG-SENSITIVE row's description of what it detects.

**Option (separate checkbox):** remove the duplicate list in `check_outputs.py` and import `project_common.SECRET_PATTERNS` instead. This leaves one list to maintain (GOV-SSOT-001). Risk: `check_outputs.py` currently does not import `project_common`, so this adds a dependency between two tools.

### 3.2 N2: validate skills in `.claude/skills/` (kb_check; K100 row)

**Evidence:**
- `kb/tools/kb_check.py:531-579`. CHK-KB-SKILL-BLOCKS reads ```` ```json skill ```` blocks only from the playbooks in `kb/05-playbooks/`.
- `.claude/skills/harness-review/SKILL.md` has such a block. It was checked against `kb/06-schemas/skill.schema.json` by hand during D-68.

**Proposed change:**
- Extend CHK-KB-SKILL-BLOCKS so it also checks every `.claude/skills/*/SKILL.md` that contains a ```` ```json skill ```` block:
  - schema validation when `jsonschema` is installed, otherwise a check that every required key is present;
  - every ID in `applicable_standards`, `required_context` and `depends_on` must resolve.
- Leave out the playbook-only checks (Required context table, Governing rules table).
- A `SKILL.md` without a skill block is ignored, because not every Claude skill is a harness skill.
- Add a planted invalid skill to the self-test (a block missing `prohibited_actions`), reusing `kb/tools/fixtures/skill/invalid-missing-prohibited-actions.json`.
- **K100:** change the CHK-KB-SKILL-BLOCKS description from "Playbook skill blocks valid and consistent" to "Playbook and repository skill blocks (`.claude/skills/`) valid and consistent".

## 4. Version effect

| Document | Now | After | Why |
|---|---|---|---|
| K100 `kb/07-checks/check-catalog.md` | 2.3.2 | 2.3.3 (PATCH) | Two row descriptions widened; no check added, no mode changed |

No standard (K053, K054) changes: AI-SKILL-001 and AI-LLMSEC-003 already say what is needed. The tool changes are not KB documents and carry no version.

## 5. Not proposed

- A new KB rule that lists required secret patterns. The rules already require redaction of secret patterns (AI-LLMSEC-003, GOV-PRIN-017); which patterns to use is a tooling detail, so it stays out of the KB.
- Checking Gitleaks' coverage of the new key formats. That needs Gitleaks installed and a test run. It can be a follow-up note if wanted.

## Decision

- **N1, add the LLM provider key patterns (3.1):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-19 (D-69, "Approve all").
- **N1 option, one shared pattern list (`check_outputs.py` imports `project_common`):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-19 (D-69, "Approve all").
- **N2, validate `.claude/skills/` skill blocks in CHK-KB-SKILL-BLOCKS (3.2):** ☑ Approve ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-19 (D-69, "Approve all").
