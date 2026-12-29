---
id: K057
title: Standards Compliance and AI Governance
layer: standard
domains: [GOV, AI]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: [K012, K013, K056, K110]
related: [K052, K054, K085, K086, K095]
sources: [discovery/standards-compliance-pack.md, discovery/standards-compliance-edits-pack.md, decision-log D-NEXT]
supersedes: []
---

# Standards Compliance and AI Governance

## Purpose

This standard says how the harness decides which external standards apply to a project, how it reports results against them, and what a project records about its AI features. The list of standards is the compliance catalog in K110. The procedure is K085.

It certifies nothing (GOV-EVID-010). Laws, legal texts and personal data are covered elsewhere and are not repeated here:

| Rule | Topic |
|---|---|
| LEGAL-OBL-001 to LEGAL-OBL-003 | Obligations register, no legal judgement, what a gap blocks (K056) |
| LEGAL-DOC-001, LEGAL-DOC-002 | Published legal texts (K056) |
| PRIV-DATA-001 to PRIV-DATA-010 | Personal data (K050) |
| GOV-PRIN-007 | Do not impose what does not apply |
| GOV-EVID-008 | A control that does not apply is not a failure |
| GOV-EVID-010 | No claim of compliance or certification |
| GOV-EVID-016 | What supports PASS |
| AI-LLMSEC-011 to AI-LLMSEC-013 | Security of AI features |

## Gaps

| Gap | State |
|---|---|
| Rules for document formats and fonts | **Open.** The catalog marks them "No rule yet"; written when a project needs them |
| Clause-level mapping to ISO standards | **Open.** Needs a person with a licensed copy |

## Rules

### GOV-COMP-001 · MUST

Record an applicability decision, with its reason, for every CHECK and SELECT entry of the compliance catalog in K110.

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** One K086 record per catalog entry.
- **Enforceability:** E-DET
- **Checks:** CHK-COMP-COVERAGE
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).

### GOV-COMP-002 · MUST

Take from the project's owner the facts that code cannot show: the contracts and adopted standards that call for an entry of the catalog. Record who confirmed them and when. An unanswered fact is UNKNOWN, never a "no". Laws, countries and users come from the obligations register (LEGAL-OBL-001).

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** K086 records whose `obligation` is a law, a contract or an adopted standard name who confirmed them and when.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-SCHEMA-VALID
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).

### GOV-COMP-003 · MUST

State how each result was checked and whether a person or a lawyer must still review it. Once the owner has recorded that something is required, its absence is a fact and is FAIL.

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** Every K095 row of a K085 report has `method` and `review_needed`; review of the wording.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Questions that need legal judgement follow LEGAL-OBL-002. Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).

### GOV-COMP-004 · MUST

Never store the text of a licensed standard, or give it to an agent. Keep its number, title, edition and requirements in the harness's own words.

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** Review of every catalog change and of the evidence in K085 reports.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** ISO's licence terms restrict the use of its content with AI tools. Text under a licence that allows it, such as WCAG, is not affected. Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).

### GOV-COMP-005 · MUST

Report the edition used, its catalog status and its `verified_on` date. Mark an entry not re-checked for 12 months as stale in the report.

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** K086 records compared with the K110 catalog.
- **Enforceability:** E-DET
- **Checks:** CHK-COMP-EDITION
- **Note:** The period is origin new. Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).

### AI-GOV-001 · MUST

Keep an inventory of AI features: purpose, model and version, data sent and the person responsible, with a link to the provider inventory (INF-COST-001).

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** Inventory compared with the model calls found in the code.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Applies to the project's own AI features, not to the agents that build it. Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).

### AI-GOV-002 · MUST

For each AI output that affects a person's rights, money or access, define who can review and override it.

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** The review path for each such output, traced in the application.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).

### AI-GOV-003 · SHOULD

Evaluate each AI feature against recorded examples before release and after a model change.

- **Concepts:** —
- **Sources:** discovery/standards-compliance-pack.md; decision-log D-NEXT
- **Origin:** new
- **Status:** approved
- **Verification:** A stored evaluation run per release or model change.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-29 (D-NEXT, standards compliance edit pack).
