# W1–W3 Review Guide

**Purpose:** a short path through what needs your judgment. Everything here is in `kb/`, and all of it is `status: draft`.

**Size:** 33 Markdown documents and 13 JSON data/schema files, 154 rules.

**Updated 2026-11-12:** the independent-review fixes have been applied (`w1-w3-independent-review.md` §5).

## 1. Decisions only you can make (highest priority)

These items are **not** from the source corpus, or are my own interpretation. Approve, edit or reject each one.

| # | Item | Where | What to decide |
|---|---|---|---|
| 1 | GOV-EXC-005, GOV-EXC-006, GOV-EXC-002 (origin new) | `kb/01-governance/exceptions-and-waivers.md` | 005: a waiver never covers exposed secrets or skipped authorization checks. 006: the extra waiver fields (rule IDs, scope, justification, risk accepted). 002: suppressions must reference a waiver ID. |
| 2 | CICD-GHA-004 (origin new) | `kb/04-profiles/github-actions.md` | Least-privilege `permissions:` required in every workflow |
| 3 | CICD-GHA-002 note | same file | Example mechanism for the production approval gate: a GitHub environment with required reviewers |
| 4 | Severity and priority definitions | `kb/01-governance/classification-vocabularies.md` | The per-level wording is mine. The source examples beside it are verbatim. |
| 5 | `task_type` vocabulary | `kb/01-governance/vocabularies.json` | New values: FEATURE, BUGFIX, SECURITY_FIX, REFACTOR, REMOVAL, DOCS, AUDIT, CHORE |
| 6 | Rule → standard mapping | `kb/08-references/external-standards-map.md`, last table | My mapping to Top 10:2025 category, ASVS chapter and WSTG ID. **Review before using it for compliance reporting.** |

## 2. Rules to approve, by document (145)

Suggested order: governance first, because everything else depends on it.

| Order | Document | Rules | Lines |
|---|---|---|---|
| 1 | `01-governance/operating-principles.md` | 21 | 292 |
| 2 | `01-governance/authority-and-approval-gates.md` | 11 | 209 |
| 3 | `01-governance/evidence-and-verification-model.md` | 16 | 262 |
| 4 | `01-governance/classification-vocabularies.md` | 5 | 200 |
| 5 | `01-governance/exceptions-and-waivers.md` | 7 | 137 |
| 6 | `01-governance/traceability-model.md` | 6 | 143 |
| 7 | `01-governance/ssot-registry.md` | 4 | 89 |
| 8 | `03-standards/security/*.md` (7 files) | 50 | 1,034 |
| 9 | `03-standards/testing-and-quality-assurance.md` | 20 | 395 |
| 10 | `02-lifecycle/independent-verification.md` | 6 | 124 |
| 11 | `04-profiles/github-actions.md` | 8 | 146 |

### What to check on each rule

- Does the statement match the intent of the listed sources (`Dxx §`)?
- Is the MUST / SHOULD level right? A source SHOULD was never silently upgraded. The only upgrade is D-16, which made regression tests MUST.
- For an "Assess …" rule: is the checklist complete compared with its sources?

### How to approve

1. Change `- **Status:** draft` to `- **Status:** approved` on the rule.
2. For `origin: new` rules, also add `approved by <name>, <date>` to the Note line. `kb_check.py` rejects an approved origin-new rule that has no named approver.
3. Once all of a document's rules are approved, set its front-matter `status: approved`.

## 3. Playbooks against their sources (consolidation-plan §8 item 6)

The automated retention check sampled 58 items, which is not exhaustive. Read each playbook beside its source:

| Playbook | Source(s) |
|---|---|
| `05-playbooks/engineering-audit.md` | `UNIVERSAL CODE QUALITY, SECURITY & ENGINEERING AUDIT.txt` + `# UNIVERSAL PROJECT AUDIT & ENGINEE.txt` |
| `05-playbooks/security-audit-owasp-standards.md` | `# ROLE Senior Application Security.txt` |
| `05-playbooks/security-testing-wstg.md` | `# ROLE Senior Application Security 2.txt` |
| `05-playbooks/dead-code-and-wiring-audit.md` | `DEAD CODE & UNWIRED FUNCTIONALITY AUDIT.txt` |
| `05-playbooks/review-validation.md` | `# Independent Code Review Validatio.txt` |
| `05-playbooks/requirements-to-qa-plan.md` | `# MASTER PROMPT — REQUIREMENTS TO C.txt` |
| `05-playbooks/project-planning.md` | `PROJECT PLANNING.txt` |
| `05-playbooks/architecture-blueprint.md` | `# UNIVERSAL MASTER PROMPT — SYSTEM.txt` |
| `05-playbooks/ux-audit.md` | `# UNIVERSAL UXUI & USER EXPERIENCE.txt` |
| `05-playbooks/framework-bootstrap.md` | `# MASTER PROMPT — BUILD A PROJECT-S.txt` + `…GLOBAL ENGINEERIN.txt` + `# UNIVERSAL ENGINEERING EXCELLENCE.txt` |

**Main question for each pair:** does anything in the source fail to appear either in the playbook or in a rule the playbook cites?

## 4. Deviations already made (for awareness)

| Deviation | Reason | Where recorded |
|---|---|---|
| JSON data files instead of YAML; rules in a strict Markdown format | No YAML library; no unjustified dependencies | `kb/00-meta/kb-conventions.md` §1 |
| jsonschema 4.23.0 in `.venv` (dev-only) | Approved by you | `kb/tools/requirements-dev.txt` |
| Supabase profile (K060) deferred; GitHub Actions (K062) first | D-14 | `decision-log.md` |
| Checker layer rule loosened for references (K110/K111) | Matches architecture §1.2 | `consolidation-plan.md` W3 log |

## 5. Still open (not blocking W4)

| Item | Status |
|---|---|
| OUT-10 | Which Secure SDLC framework, if any |
| OWASP Top 10 for LLM Applications | Edition to pin (official pages conflict) |
| OWASP Developer Guide | Has no version number |

## 6. Verify locally

```bash
.venv/Scripts/python -I kb/tools/kb_check.py
```

```bash
python -I kb/tools/retention_check.py
```
