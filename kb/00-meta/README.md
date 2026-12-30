---
id: K000
title: Engineering Knowledge Base — Index
layer: meta
domains: [GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 3.2.0
owner: kb-maintainer
last_reviewed: 2026-12-29
depends_on: []
related: [K001, K010, K013]
sources: [discovery/knowledge-architecture.md, decision-log D-108, decision-log D-109, decision-log D-114, decision-log D-116, decision-log D-117]
supersedes: []
---

# Engineering Knowledge Base

This knowledge base is the canonical, agent-agnostic source for the Global Engineering Harness. It was consolidated from 13 source prompts (D01–D13); `discovery/` holds the audit trail.

## Status

| Wave | Content | Status |
|---|---|---|
| W1 | Governance layer, vocabularies, schemas, KB checks | All 70 governance rules approved 2026-11-17 (D-32). Document front-matter stays draft. |
| W2 | Security standards K032–K038, testing K045, independent verification K025, GitHub Actions profile K062, standards map K110 | All 84 rules and the K110 mapping approved 2026-11-17 (D-33). Document front-matter stays draft. |
| W2b | Gap documents: Definition of Done K014, code review K024, threat modeling K039, AI/LLM and agent security K054 | Written and all 35 rules approved 2026-11-17 (D-34). Document front-matter stays draft. |
| W3 | Playbook skeleton K081, discovery module K070, playbooks K071–K080 | Written. Independent-review fixes applied; reviewed against the sources and signed off (D-43). Document front-matter stays draft. |
| W4 batch 1 | Agent conduct K053, planning K022, code quality K031, CI/CD K048, release K026, tooling catalog K111 | Written and all 52 rules approved 2026-11-17 (D-35). Document front-matter stays draft. |
| W4 batch 2 | The remaining 17 W4 documents (K020, K021, K023, K030, K040–K044, K046, K047, K049–K052, K055, K061) | Written and all 94 rules approved 2026-11-17 (D-36). All 207 concepts accounted for. Document front-matter stays draft. |
| W5 (adapters) | Generated `AGENTS.md` and `CLAUDE.md` (`kb/tools/gen_adapters.py`, `dist/adapters/`) | Generated and approved 2026-11-17 (D-38). Harness-output checks (§6.2) not started. |
| W5 (output checks) | §6.2 harness-output checks (`kb/tools/check_outputs.py`) | Built 2026-11-17, report-only; self-test wired into kb_check. |
| W6 | Pilot on one real repository (anonymized) | Done 2026-11-17: `discovery/w6-pilot-report.md`. Follow-up KB changes approved and applied (D-39). |
| W7 batch 1 | Incident response K027, ADR template K098, check catalog K100, first waiver | Approved 2026-11-17 (D-40). Exceptions process exercised (WVR-001). |
| W7 batch 2 | Technical debt, supply chain and dependency-update rules | Approved 2026-11-17 (D-41). W7 exit criterion met; 4 gaps accepted as open (D-42). |
| W8 | Archive the 13 source prompts unchanged | Done 2026-11-17 (D-42): `archive/sources/`, 13 / 13 hashes match. Human review of playbooks against sources signed off 2026-11-17 (D-43): 0 Lost, 19 Changed; follow-ups applied (D-44). |
| Pilots 2 and 3 | Two more real repositories (anonymized) | Done 2026-11-17 and 2026-11-18: `discovery/pilot-2-report.md`, `discovery/pilot-3-report.md`; follow-ups applied (D-47, D-49). Q2 still open |
| Profiles | PHP / Composer K063, Supabase / PostgreSQL K060, Vercel K064, Next.js K065, browser JavaScript K066 | Written and all rules approved (D-46: 14 rules; D-50: 17 rules; D-57: 13 rules; D-66: 15 rules; D-129: 15 rules) |
| Implementation | Implementation and verification playbook K082; dependency record schema K087 | Approved (D-48, D-51) |
| Project checks | `kb/tools/check_project.py`, `kb/tools/check_supabase.py` (K100 group C) | Built 2026-11-18, report-only; self-tests wired into kb_check |
| Design-first lifecycle | Design approval GOV-AUTH-012 (Gate 1), System Design playbook K083, `docs/design/` homes and templates (K099 T6–T9), ARC-DES-011, API-ENG-005, DB-ENG-006, UX-UI-010 | Approved 2026-11-18 (D-64) |
| Version 1.0 | Move every document to `approved`, version `1.0.0`, owner `kb-maintainer` | **Done 2026-11-18 (D-53, D-55): all 66 documents approved and the 11 schemas reviewed. KB release 1.0.0.** |
| Work routing | Routing playbook K084, AI-ORCH-011, intake steps in "How agents load context" | Approved (D-109) |
| Legal and compliance | Standard K056, Colombia reference K115, PRIV-DATA-007 to -010, audit area K, `legal` facet, release gate | Approved (D-116) |
| Standards compliance | Compliance catalog (K110), K057, K085, K086 | Approved (D-117) |
| Greenfield product engineering | Playbook K119, REQ-ENG-011, templates T13 to T15 (K099) | Approved (D-NEXT); no pilot has run |
| Learning loop | harness_note.py, harness-review skill | Approved and built 2026-11-19 (D-68) |

`00-meta/catalog.json` lists every canonical artifact with its path, layer and status (`written`, `planned`, `planned-gap`, `deferred`).

## Layers

A document may depend only on its own layer or the layers above it in this table, with two exceptions: any layer except references may depend on schemas (layer 6), and layers 3 to 5 may cite references (layer 8). Schemas depend on layers 0 and 1 only; references depend on nothing. CHK-KB-LAYER-DIRECTION enforces this.

| # | Layer | Folder |
|---|---|---|
| 0 | Meta | `00-meta/` |
| 1 | Governance | `01-governance/` |
| 2 | Lifecycle | `02-lifecycle/` |
| 3 | Domain standards | `03-standards/` |
| 4 | Technology profiles | `04-profiles/` |
| 5 | Playbooks | `05-playbooks/` |
| 6 | Schemas | `06-schemas/` (may depend on 0–1 only) |
| 7 | Checks | `07-checks/` |
| 8 | References | `08-references/` |

## How agents load context

1. Always load K010 (principles), K011 (authority), K012 (evidence) and K013 (vocabularies).
2. **Route the request yourself** with K084 (AI-ORCH-011). The user does not need to name a playbook. Choose one track:
   - INCIDENT: production is failing now.
   - ANSWER: a question; nothing is produced or changed.
   - ASSESS: an audit, investigation or research, or a goal too vague to build.
   - DESIGN_FIRST: GOV-AUTH-012 or UX-UI-010 requires a design approval, or probably will. Choose it now, not after discovery, when the request is likely to need one, for example a new or changed table, API contract, role, permission or business rule, new infrastructure, a new module, or a new or redesigned screen. Step down to STANDARD only when discovery shows that none is needed. A fix that restores intended behaviour without changing any of these is STANDARD.
   - LIGHT: a text or chore edit that can be stated exactly now, changes no behaviour and is easy to undo.
   - STANDARD: any other change.

   Take the first that fits. When unsure, take the one with more process.
3. Load the track's playbooks for the current stage and mode with their transitive `depends_on` closure, the documents K084 lists for each facet the work touches, and the assignment record (AI-ORCH-005).
4. Look for what already exists before designing or writing anything new, and record what you reuse (GOV-PRIN-008).
5. Move through read-only stages without asking. Stop at the human gates, and change files only under an approval that names the task (GOV-AUTH-004).
6. Finish with proof: check the result against the original request, and report what was not verified. Implemented is not done (GOV-VOC-005).
7. Validate every output against the schemas in `06-schemas/`.

## Integrity

Run the full KB checks, including schema validation against fixtures, with:

```bash
.venv/bin/python -I kb/tools/kb_check.py
```

On Windows: `.venv/Scripts/python`.

`.venv` is a project-local environment. Its pinned dev-only dependencies are listed in `kb/tools/requirements-dev.txt`. The same command run with plain `python` runs every other check and reports schema validation as N/A.

## Written in W1

| ID | Document |
|---|---|
| K001 | `00-meta/kb-conventions.md` |
| K010 | `01-governance/operating-principles.md` |
| K011 | `01-governance/authority-and-approval-gates.md` |
| K012 | `01-governance/evidence-and-verification-model.md` |
| K013 | `01-governance/classification-vocabularies.md` + `vocabularies.json` |
| K015 | `01-governance/exceptions-and-waivers.md` |
| K016 | `01-governance/traceability-model.md` |
| K017 | `01-governance/ssot-registry.md` |
| K087–K097 | `06-schemas/*.schema.json` (+ `common.defs.schema.json`) |
| K099 | `06-schemas/report-templates.md` |
