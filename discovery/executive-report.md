# Executive Report — Engineering Knowledge Base Discovery Audit

**Phase:** 6, Final Audit and Recommendation
**Date:** 2026-11-12
**Mode:** Read-only. No source file was modified, renamed, moved or deleted. All deliverables are new files in `discovery/`.
**Status:** All 19 conflicts were decided on 2026-11-12 (`decision-log.md`). No consolidation has started. KB location decided: `kb/` in this folder. The remaining preconditions are online version validation (OUT-01 … OUT-16) and approval to begin W1.

---

## Headline findings

1. **The corpus is 13 agent playbooks, not a standards library.** Every document is a role-prompt that tells an AI agent to inspect a repository and produce reports. The engineering knowledge is embedded as checklists, behavioural rules and output schemas. The right move is to **decompose** these playbooks into governance, standards, schemas and thin playbooks, not to merge them into "standards".
2. **The duplication is structural.** All 13 documents restate the same governance rules (inspect first, never invent, evidence-only, preserve functionality, read-only until approved) and overlapping security checklists. Once each rule is stated once and cited by ID, this redundancy disappears.
3. **The real problem is inconsistency, not duplication.**
   - **10 different verdict / evidence / confidence vocabularies.**
   - **7 status lifecycles.**
   - **6 different definitions of P0–P3.**
   - **7 different documentation layouts.**

   An orchestrator cannot aggregate outputs across playbooks until these are unified. 18 decisions are needed from you.
4. **The corpus is strong on *auditing* existing systems and weak on *building* them.** Requirements, user stories, threat modeling, API contracts, code review, incident response and AI/LLM security are missing or thin. That matters, because the target harness must also build software.

---

## 1. Files discovered and read

| Metric | Value |
|---|---|
| Files discovered (recursive) | **13** |
| `.md` files | **0**. All 13 are `.txt` with Markdown syntax. You confirmed on 2026-11-12 that these 13 files are the complete corpus. |
| Files read in full | **13 / 13** (5,160 lines, 155,770 bytes, about 20,440 words) |
| Unreadable, empty or inaccessible | 0 |
| Exact duplicates | 0 (distinct SHA-256 hashes) |
| Headings catalogued (verbatim) | 260 |

Details: `file-inventory.csv`, `document-catalog.md`, `source-map.yaml`.

## 2. Unique engineering concepts

**207 atomic concepts** were identified and registered with source references (`concept-register.csv`).

| Repetition | Concepts |
|---|---|
| In 1 document only (unique) | 75 |
| In 2–4 documents | 91 |
| In ≥ 5 documents (core duplication) | 41 |

| By type | Count |
|---|---|
| Rules | 75 |
| Checklists | 44 |
| Schemas | 22 |
| References | 22 |
| Vocabularies | 17 |
| Processes | 15 |
| Deliverables | 7 |
| Principles | 5 |

| By scope | Count |
|---|---|
| Universal | 199 |
| Technology-specific | 8 |
| Project-specific | **0** |

## 3. Duplicates and overlaps

**48 overlap findings** in total (`duplicate-analysis.md`):

| Category | Count |
|---|---|
| Exact duplicates | 0 |
| Near-duplicate document groups | 2, covering 5 documents |
| Repeated rules | 19 |
| Repeated checklists | 9 |
| Repeated schemas / templates | 7 |
| Repeated examples | 3 |
| Complementary (additive) overlaps | 8 |

The two near-duplicate groups:
- **D05 + D06 + D10** (framework bootstrap): 64 of their 129 concepts appear in at least two of the three.
- **D03 + D12** (project audit): 6 of 7 review areas match.

**One false positive:** "Senior Application Security" and "…Security 2" (D08 and D09) are *not* versions of each other. They use complementary methods (OWASP Top 10 / ASVS mapping vs WSTG testing). Both should be preserved.

## 4. Contradictions requiring decisions

**19 contradictions** (`conflict-analysis.md`). **18 need your decision.** One (CF-13) has a recommended precedence rule that only needs your confirmation.

| Highest impact | Why it matters |
|---|---|
| CF-01 Priority vs severity (6 P0–P3 definitions) | Findings and tasks cannot be ranked across playbooks |
| CF-02 Verdict / evidence / confidence (10 vocabularies; "CONFIRMED" has 5 meanings) | The evidence model is the harness's core trust mechanism |
| CF-03 Status lifecycles (7 variants; "Done" is undefined) | Progress tracking and Definition of Done |
| CF-08 Documentation layout (7 variants; same artefact in up to 3 places) | Agents will write to inconsistent locations |
| CF-10 / CF-11 What read-only permits; approval-gate strength | Safety of autonomous execution |
| CF-12 Greenfield in scope? | The corpus assumes existing projects only |
| CF-14 Vendor assumptions (Supabase, Doppler, Grafana, PHP) in universal documents | Agent-agnostic and stack-agnostic goal |
| CF-17 Unversioned OWASP references (2021 vs 2025 numbering) | Security mapping consistency |

## 5. Outdated or incomplete documents

- **No document is clearly outdated.** References are recent: OWASP Top 10:2025, CVSS 4.0, WCAG 2.2, Grafana Alloy, SonarQube for IDE. No document carries a date or version, so age cannot be proven.
- **16 version-sensitive or tool-status references need validation** (OUT-01 … OUT-16). The main risks are:
  - unversioned "OWASP Top 10" in 5 documents,
  - unversioned ASVS,
  - the WSTG v4.2 baseline,
  - "OWASP ZAP" naming.
- **6 current practices are absent** (OUT-17 … OUT-22): LLM/agent security, supply-chain provenance, SLOs, progressive delivery, structured threat modeling, privacy regulation.
- **10 incomplete sections** (INC-01 … INC-10). The most important: **D05 and D06 name 22 and 9 standards respectively but contain no content for them**, and **"Definition of Done" is named twice and never defined**. D04 contains intentional template placeholders.

Details: `outdated-content.md`.

## 6. Well-covered domains

| Domain | Evidence |
|---|---|
| Governance and evidence discipline | 34 + 22 vocabulary / schema concepts, consistent across all 13 documents |
| Security assessment | 39 concepts: OWASP Top 10:2025, API Top 10, ASVS, WSTG 11 categories, CWE |
| Testing and QA | D07 in full, plus D05, D06, D10: RTM, test-case schema, permission matrix, journeys, release gates |
| Planning and work breakdown | D02 in full: delegation model, registers, critical path |
| Dead-code and wiring analysis | D01: unique and rigorous method |
| Independent verification | D04 and D09 §6 |

## 7. Significant gaps

Of the 17 lifecycle areas in your brief:
- **1 existing:** implementation planning.
- **2 existing with minor gaps:** test strategy, independent verification.
- **10 incomplete.**
- **4 missing:** user stories / use cases, threat-modeling method, API contracts (design side), code review.

There are also **12 additional gaps**. The most serious are:
- **AI/LLM/agent security.** It is entirely missing, which is critical for an autonomous harness.
- **Incident response.** It is mentioned only twice.
- **Definition of Done.**
- **Agent orchestration protocol** (handoffs, locking, escalation).
- **Privacy.**

Details: `missing-coverage.md`.

## 8. Canonical documents to create

**71 canonical artefacts:** 61 Markdown documents plus 10 schemas or templates, in 9 layers (`knowledge-architecture.md`).

| Origin | Count |
|---|---|
| Consolidated from several sources | 33 |
| Consolidated with partial gaps | 13 |
| Extracted from a single source | 11 |
| Playbook merges | 2 |
| Structural (no domain content needed) | 6 |
| Full gaps (need new, human-approved content) | 6 |

All 207 concepts and all 260 source headings are mapped to targets (`consolidation-plan.md` §3).

## 9. Merge, preserve, cross-reference, retire

| Action | What |
|---|---|
| **Merge** | D05 + D06 + D10 → one framework-bootstrap playbook; D03 + D12 → one engineering-audit playbook; 19 repeated rules → governance; 9 checklists → domain standards; 7 schema families → 10 canonical schemas |
| **Preserve** | D01, D02, D04, D07, D08, D09, D11, D13 as distinct playbooks (their embedded standards are extracted); every "unique content" item; all specialised vocabularies (disposition, validation status, provenance) |
| **Cross-reference** | Playbooks cite rule IDs and never restate rules; tools move to a tooling catalog; vendor content moves to technology profiles |
| **Retire** | No knowledge is retired. The 13 originals become archived provenance (unchanged, hash-verified) only after their replacements are verified. |

## 10. Candidates for deterministic automated checks

**43 candidate checks** (`consolidation-plan.md` §6), each bound to the rule it enforces:

**23 target-project checks.** Examples:
- secrets in tree and history,
- new vulnerable dependencies,
- lockfile,
- unjustified new dependencies,
- new lint suppressions without a waiver,
- build and critical tests,
- no automatic production deploy in CI,
- reversible migrations,
- CORS policy,
- *(Supabase profile)* RLS enabled on every exposed table,
- *(Supabase profile)* service-role key never client-side.

**12 harness-output checks.** These are the most valuable for an autonomous orchestrator:
- schema and vocabulary validity,
- **PASS / CONFIRMED requires evidence**,
- N/A requires justification,
- "tests passed" must reference a real test-run artefact,
- the RTM has no orphaned requirements,
- implementation references approved task IDs,
- diff stays within declared files,
- verifier is independent of implementer.

**8 KB-integrity checks.** Examples:
- rule ID uniqueness,
- layer direction,
- provenance present,
- all 207 concepts covered,
- no rule text restated in playbooks,
- external standard versions pinned.

Judgment-heavy rules are **not** proposed as deterministic checks. Examples: "is this abstraction necessary", UX preference vs problem, exploitability. The corpus itself forbids treating scanner output as a verdict (C137, C102).

---

## Prioritized migration roadmap (summary)

| Wave | Priority | Content |
|---|---|---|
| W0 | P0 | Your decisions on CF-01 … CF-19; version validation (scope already confirmed) |
| W1 | P0 | Governance layer, vocabularies, schemas, KB checks (the foundation for everything else) |
| W2 | P1 | Security and testing standards, plus the standards reference map and Supabase profile |
| W2b | P1 (parallel, human-authored) | AI/LLM/agent security, threat modeling, code review, Definition of Done |
| W3 | P1 | Rewrite the 11 playbooks to cite rule IDs |
| W4 | P2 | Remaining standards |
| W5 | P2 | Harness-output checks; generated agent adapters (`AGENTS.md` etc.) |
| W6 | P2 | Pilot on one real repository, checks in report-only mode |
| W7 | P3 | Remaining gaps; move checks to blocking |
| W8 | P3 | Archive originals unchanged, with hash verification |

**Critical path:** W0 → W1 → W2 → W3 → W6. Details: `consolidation-plan.md` §7.

---

## Evidence vs assumptions in this audit

| Kind | Examples |
|---|---|
| **Evidence (verified by reading the files)** | All counts, quotes, section references, hashes, the concept register, and the conflict quotations |
| **Measured** | Overlap statistics, computed from the concept register |
| **Assumptions (flagged where used)** | External standard versions and tool status, labelled "reviewer knowledge" in `outdated-content.md`; the inferred origin stack (PHP + JS/TS + Supabase, finance or investor domain) in CF-14 |
| **Recommendations (mine, not source content)** | Every "Recommendation" block in `conflict-analysis.md`; the canonical architecture; the check catalog; the roadmap. Gap analysis names candidate external frameworks only as **[suggestion]** |
| **Not done** | No web validation (offline, read-only); D09's two URLs were not fetched; no consolidation performed |

## Deliverables index (`discovery/`)

| Phase | File | Content |
|---|---|---|
| 1 | `file-inventory.csv` | 13 rows: path, size, lines, words, hash, encoding, headings, subjects, audience, purpose, quality, issues |
| 1 | `document-catalog.md` | Per-document catalog, corpus quality observations, suspicious similarities |
| 1 | `source-map.yaml` | Full SHA-256, verbatim heading outline (260 headings), canonical targets per source |
| 2 | `taxonomy.md` | 7-dimension taxonomy (domain, type, normativity, scope, lifecycle stage, consumer role, enforceability) |
| 2 | `topic-classification.md` | Document × domain matrix, concept distribution, coverage verdicts |
| 2 | `concept-register.csv` | 207 concepts with domain, type, normativity, scope, sources |
| 3 | `duplicate-analysis.md` | 48 overlap findings with unique-content preservation lists |
| 3 | `conflict-analysis.md` | 19 contradictions with verbatim quotes and recommendations |
| 3 | `outdated-content.md` | 22 version / tool / practice items, 10 incomplete sections, validation checklist |
| 4 | `missing-coverage.md` | 17 brief areas + 12 extra gaps, existing / incomplete / missing |
| 5 | `knowledge-architecture.md` | 71-artefact canonical structure, document contract, dependency graph, harness integration |
| 5 | `consolidation-plan.md` | Source dispositions, section-level traceability, rules, 43 checks, roadmap, completeness proof |
| 6 | `executive-report.md` | This report |
| — | `coverage-log.md` | Progress and coverage record for this audit |

**Next step:** review the deliverables and record decisions on CF-01 … CF-19. Consolidation starts only after your approval.
