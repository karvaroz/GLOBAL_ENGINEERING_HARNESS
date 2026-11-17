# Topic Classification

**Phase:** 2, Content Classification
**Inputs:** the 13 source files (all read in full), `taxonomy.md`, `concept-register.csv` (207 concepts)
**Legend for matrices:**
- **P** = primary subject
- **S** = substantive secondary subject (at least one dedicated section or list)
- **m** = mention only (one bullet or phrase)
- blank = absent

---

## 1. Document × Domain matrix

| Doc | GOV | REQ | ARC | SEC | BE | FE | API | DB | UX | QA | CICD | INF | REL | PERF | OBS | DOC | AI | PRIV | PLAN | CQ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D01 DCA | S | m | m | m | m | m | m | m | m | S | m |  |  |  | m | m | m |  | S | **P** |
| D02 PLN | S | S | m | m | m | m | m | m | m | m |  | m |  | m | m | S | S | m | **P** |  |
| D03 CQA | S |  | S | **P** | m | m | S | S |  | S | S | S |  | S | m | m |  |  | S | **P** |
| D04 ICR | **P** |  | m | m |  |  |  |  |  | S |  |  |  | m |  | S | S |  | S | S |
| D05 BFW | **P** |  | S | S | m | m | m | S | m | S | S | m | m | S | m | S | S | m | S | S |
| D06 GEF | **P** |  | m | S |  | m | m | S |  | S | S | m | m | S | S | S | S |  | S | S |
| D07 RQA | S | S |  | S |  | m | S | S | m | **P** |  | m | S | m | m | S |  | m |  |  |
| D08 SEC | S |  | m | **P** | m | m | S | S |  | m | m | S |  |  | m | S |  | m | S |  |
| D09 WST | S |  | m | **P** |  | S | m | m |  | S | m | m |  |  |  | S |  |  | S |  |
| D10 UEE | **P** | m | S | S | m | S | m | S | S | S | S | m | S | S | S | S | S | m | S | S |
| D11 SYS | S |  | **P** | S |  |  | m | m |  |  | S | **P** | S | m | m | S | m | m | S |  |
| D12 UPA | **P** |  | S | S | m |  | m | S |  | S | S | S | m | S | m | S |  | m | S | S |
| D13 UXA | S |  |  |  |  | S |  |  | **P** | m |  |  |  | m |  | m |  |  | S |  |

### 1.1 Primary-domain summary per document

| Doc | Primary domain(s) | Doc type | Lifecycle stages | Consumer role |
|---|---|---|---|---|
| D01 | CQ-DEAD | Audit + implementation playbook | S0, S6, S4 | R-AUD, R-IMPL |
| D02 | PLAN | Planning playbook | S0, S1, S3 | R-PLAN |
| D03 | SEC, CQ | Audit playbook | S0, S6 | R-AUD |
| D04 | GOV-EVID, AI-VERIFY | Verification playbook (parameterized) | S6, S3 | R-VER |
| D05 | GOV (framework bootstrap) | Meta-playbook | S0–S9 | R-PLAN, R-IMPL |
| D06 | GOV (framework bootstrap) | Meta-playbook | S0–S9 | R-PLAN, R-IMPL |
| D07 | QA | Planning playbook | S1, S6, S7 | R-AUD (QA), R-PLAN |
| D08 | SEC (standards mapping) | Audit playbook | S0, S6, S4 | R-AUD |
| D09 | SEC-TEST (WSTG) | Testing playbook | S0, S6 | R-AUD, R-VER |
| D10 | GOV (framework bootstrap) | Meta-playbook | S0–S9 | R-PLAN |
| D11 | ARC, INF | Documentation playbook | S0, S2 | R-DISC, R-PLAN |
| D12 | GOV-EVID, multi-domain audit | Audit playbook | S0, S6 | R-AUD |
| D13 | UX | Audit + implementation playbook | S0, S2, S4, S6 | R-AUD |

**Observation:** none of the 13 documents is primarily a *standard*. All 13 are playbooks. Domain standards live only as embedded checklists. This drives the main recommendation: decompose the playbooks rather than merge them (see `consolidation-plan.md`).

---

## 2. Concept distribution (from `concept-register.csv`)

The register holds 207 concepts at "atomic rule / checklist / schema" granularity.

### 2.1 By domain

| Register domain | Taxonomy code | Concepts | Strength |
|---|---|---|---|
| security | SEC (+ DB-SEC, API-SEC) | 39 | Strong for assessment; weak for implementation requirements |
| governance | GOV-PRIN / GOV-AUTH / GOV-EVID | 34 | Strong. The most-repeated content in the corpus. |
| testing | QA | 17 | Strong |
| vocabulary | GOV-VOC | 14 | Strong but **conflicting** (see CF-01..CF-05) |
| architecture | ARC | 10 | Moderate |
| planning | PLAN | 10 | Strong |
| ux | UX | 9 | Moderate (single source: D13) |
| schema | GOV-VOC (schemas) | 8 | Strong but variant-ridden |
| cicd | CICD | 8 | Moderate |
| ai-engineering | AI | 7 | Moderate (conduct rules only) |
| discovery | GOV / S0 | 6 | Strong |
| code-quality | CQ | 6 | Moderate |
| dead-code | CQ-DEAD | 6 | Strong (single source: D01) |
| database | DB | 5 | Weak to moderate |
| observability | OBS | 5 | Weak |
| performance | PERF | 4 | Moderate |
| cost | INF-COST | 4 | Moderate (single source: D11) |
| documentation | DOC | 4 | Moderate |
| api | API | 3 | **Weak** |
| release | REL | 3 | Weak |
| tracking | DOC-REG | 3 | Moderate |
| privacy | PRIV | 2 | **Weak** |
| **Total** | | **207** | |

Domains in the brief with **no dedicated concepts**:
- BE (backend engineering): only scattered bullets on error handling, jobs and caching.
- FE (frontend engineering): only D10 §8 and D13.
- OBS-IR (incident response): mentioned twice, never defined.

### 2.2 By knowledge type

| Type | Count |
|---|---|
| Rule | 75 |
| Checklist | 44 |
| Reference | 22 |
| Schema | 22 |
| Vocabulary | 17 |
| Process | 15 |
| Deliverable | 7 |
| Principle | 5 |

### 2.3 By scope

| Scope | Count | Concepts |
|---|---|---|
| Universal | 199 | — |
| Technology-specific | 8 | C089 tech profiles schema; C091 per-language linters; C092 SonarQube; C135 Supabase profile; C142 security tool set; C147 Doppler; C220 Grafana stack; C260 agent instruction files |
| Project-specific | **0** | None. The corpus contains no project facts. |
| Template parameter | 1 doc-level | D04 §9 placeholders |

### 2.4 By normativity, as stated in the source

| Normativity | Count |
|---|---|
| Mandatory (MUST / MUST-assess) | 160 |
| Recommended (SHOULD) | 44 |
| Optional (MAY) | 3: C092 SonarQube, C184 UX replacement patterns, C220 Grafana stack |
| Examples (INFO), at document level | D02 §3 workstream examples ("Examples include… Adapt"); D05 §5 profile examples ("Do not introduce technologies just because they appear in these examples"); D13 §5 replacement patterns ("These are examples, not mandatory solutions"); D11 §11 doc tree ("Adapt paths") |

### 2.5 Concept repetition

| Number of source docs stating the concept | Concepts |
|---|---|
| 1 doc only (unique) | 75 |
| 2–4 docs | 91 |
| ≥ 5 docs | 41 |

The 41 concepts stated in five or more documents are the core duplication. They are almost entirely governance rules (C001–C016) and security checklist items (C116–C125, C134, C145).

---

## 3. Classification of distinct knowledge kinds within documents

The brief asks to distinguish six categories. The table below shows where each appears.

### 3.1 Universal engineering standards

These are present only as **assessment checklists** and **agent rules**. Examples:
- C117: authorization must be enforced server-side, at resource and operation level (D03 §3, D07 §5, D09 §4, D10 §5).
- C173: failed operations must not leave partial data (D07 §7).
- C172: migration safety and rollback (D06, D07, D10, D12).
- C210: measure before optimizing (D03, D05, D06, D10).

### 3.2 Technology-specific standards

| Concept | Source | Technology |
|---|---|---|
| RLS on every exposed table, SECURITY DEFINER, Edge Function auth, storage bucket policies, service-role key exposure, grants | D06 §6 ("For Supabase projects") | Supabase / PostgreSQL |
| PHPStan, tsc, ESLint, Ruff, mypy, Prettier, PHP_CodeSniffer, EditorConfig | D06 §5 | PHP, TS/JS, Python |
| Semgrep, CodeQL, Gitleaks, Trivy, Dependabot, ZAP, npm/Composer audit | D03 §7, D06 §6, D08 §8, D09 §5 | Multi |
| SonarQube (server); SonarQube for IDE | D06 §5; D03 §7 | Multi |
| Grafana, Prometheus, Grafana Alloy, OpenTelemetry | D06 §10 | Observability |
| Doppler | D11 §5 | Secrets management |
| AGENTS.md, CLAUDE.md, `.github/copilot-instructions.md`, `.cursor/rules/` | D05 §10, D06 §4 | AI coding tools |
| GitHub Actions | D03 §7, D06 §8 | CI |

### 3.3 Project-specific guidance

**None found.** Every document is written for "the existing project" in the abstract. D09 mentions "real customer or investor data" (§5). That hints at the origin project's domain (finance or investment), but it is not project guidance.

### 3.4 Optional recommendations

C092, C184, C220. Also every "Consider…" or "Evaluate whether…" construction, for example D06 §10 "Evaluate whether Grafana and complementary monitoring tools are appropriate."

### 3.5 Mandatory requirements

These are the 160 concepts flagged mandatory in the register. The highest-confidence mandatory set appears in ≥ 8 documents with consistent wording: C001, C002, C003, C007, C009, C010, C011, C014.

### 3.6 Examples and reference material

- External standard references: C110–C115, C181. See `outdated-content.md` for version validation.
- Example lists: D02 §3, D05 §5, D13 §5, D11 §2 ("where applicable").
- Template tables containing example rows: D08 §7 (rows "Authentication enforcement", "Authorization enforcement"), D12 §6 ("Example control").

---

## 4. Per-domain coverage verdict

This summary feeds `missing-coverage.md`.

| Domain | Verdict | Main sources | Reason |
|---|---|---|---|
| GOV | **Well covered** | All | Repeated, consistent rules. Vocabularies conflict but are rich. |
| SEC (assessment) | **Well covered** | D08, D09, D03, D06 | Top 10:2025 + API Top 10 + ASVS + WSTG + CWE |
| SEC (requirements / threat modeling) | **Gap** | — | No STRIDE / attack-tree method. No security requirements to implement. |
| QA | **Well covered** | D07, D06, D10 | Strategy, schema, RTM, permissions, journeys, release gates |
| PLAN | **Well covered** | D02, D04 | — |
| CQ / CQ-DEAD | **Covered** | D01, D03, D06, D10 | — |
| ARC | **Partially covered** | D10, D11 | Evaluation and diagrams covered. ADR template and design principles per style are missing. |
| INF / COST | **Partially covered** | D11 | Single source. Vendor-specific (Doppler). |
| CICD | **Partially covered** | D05, D06, D10, D11 | Gates and stages covered. Pipeline hardening, branch protection and provenance are missing. |
| PERF | **Partially covered** | D05, D06, D10, D03 | Method covered. Budgets and targets are missing (deliberately: "do not invent"). |
| DB | **Partially covered** | D07, D10, D12, D05 | Audit and test covered. Design and migration standard missing. |
| UX | **Partially covered** | D13, D10 | Audit covered. Spec format and content standards missing. |
| DOC | **Partially covered** | D10, D11, D12 | Structure variants conflict. |
| AI | **Partially covered** | D06, D05, D10, D02, D04 | Conduct, skills and delegation covered. Orchestration protocol and LLM security missing. |
| REL | **Weak** | D10 §14 | Release record only. No strategy for deployment or rollback. |
| OBS | **Weak** | D06 §10, D10 §13 | Tooling and dashboards only. No incident response, SLO or alerting standard. |
| API | **Weak** | D07 §8, D03 §3 | Test and security side only. No design or contract standard. |
| BE | **Weak** | scattered | — |
| FE | **Weak** | D10 §8, D13 | — |
| PRIV | **Weak** | scattered bullets | No data classification, retention or regulatory mapping. |
| REQ | **Partial** | D02 §2, D07 §1–2 | Analysis covered. Elicitation, story format and AC format missing. |
