# Canonical Knowledge Architecture (Proposed)

**Phase:** 5, Canonical Knowledge Architecture
**Status:** PROPOSAL. Not implemented. Nothing will be generated until you approve this document and `consolidation-plan.md`.
**Decisions:** all of CF-01 … CF-19 were decided on 2026-11-12 (`decision-log.md`). Where the text below still says "pending", the matching D-xx entry in the decision log takes precedence.

---

## 1. Design rationale

### 1.1 Key observation that drives the design

All 13 sources are **playbooks** (agent procedures) that embed standards, vocabularies and schemas inline. Every playbook restates the same governance rules and security checklists. That is where the duplication comes from (`duplicate-analysis.md`).

The architecture therefore **decomposes** the playbooks into layers. Each piece of knowledge is stated **once** and referenced everywhere else. This also gives a unified harness instead of a set of disconnected skills: every playbook depends on the same governance, vocabulary and standards layers.

### 1.2 Principles

1. **Layered, with one-way dependencies.** Each layer may depend only on layers *above* it in this table:

   | # | Layer | Contains | May depend on |
   |---|---|---|---|
   | 0 | Meta | KB conventions, index | — |
   | 1 | Governance | Principles, authority, evidence model, vocabularies, DoD, exceptions, traceability, SSOT | 0 |
   | 2 | Lifecycle | Stage standards (requirements → release → incident) | 0–1 |
   | 3 | Domain standards | Normative rules per domain | 0–2 |
   | 4 | Profiles | Technology-specific extensions of layer-3 rules | 0–3 |
   | 5 | Playbooks | Agent-executable procedures that *reference* rules | 0–4, 6 |
   | 6 | Schemas | Machine-readable output contracts | 0–1 |
   | 7 | Checks | Deterministic automated checks, bound to rule IDs | 0–6 |
   | 8 | References | External standard map, tooling catalog | (leaf; cited by 3–5) |

2. **One rule, one home.** Every normative statement gets a stable ID (`SEC-AUTHZ-003`) in exactly one standard. Playbooks cite IDs and never restate rule text.
3. **Assessment and implementation are separate.** Each standard has two parts:
   - *Requirements*: what must be true of the system.
   - *Verification*: how an auditor checks it.

   This closes GAP-SECREQ and fixes the corpus's audit-only phrasing.
4. **Capabilities in standards, products in profiles.** Universal standards name capabilities such as "secret detection in CI". Vendors and tools appear only in `04-profiles/` and `08-references/tooling-catalog.md` (CF-14).
5. **Machine-readable first.** Vocabularies, schemas, rule metadata and the check catalog are YAML / JSON. Prose explains them. This lets the orchestrator query rules, validate outputs and run checks deterministically.
6. **Agent-agnostic.** No KB document is written for a specific agent product. Tool adapters (`AGENTS.md`, `CLAUDE.md`, Copilot and Cursor files) are *generated* from the KB (CF-06).
7. **Provenance preserved.** Every rule carries `sources:` pointing to `Dxx §heading` in the original corpus, so every consolidation is traceable back to its origin.
8. **Gaps are explicit.** Canonical documents that the corpus cannot fill are marked `status: gap`. They hold only the scope statement until a human supplies or approves content.

---

## 2. Proposed directory structure

```
kb/
├── 00-meta/
│   ├── README.md                                  K000
│   └── kb-conventions.md                          K001
├── 01-governance/
│   ├── operating-principles.md                    K010
│   ├── authority-and-approval-gates.md            K011
│   ├── evidence-and-verification-model.md         K012
│   ├── classification-vocabularies.md             K013  (+ vocabularies.yaml)
│   ├── definition-of-done.md                      K014  [gap]
│   ├── exceptions-and-waivers.md                  K015
│   ├── traceability-model.md                      K016
│   └── ssot-registry.md                           K017
├── 02-lifecycle/
│   ├── requirements-engineering.md                K020  [partial gap]
│   ├── acceptance-criteria-and-edge-cases.md      K021  [partial gap]
│   ├── planning-and-work-breakdown.md             K022
│   ├── architecture-decision-records.md           K023  [partial gap]
│   ├── code-review.md                             K024  [gap]
│   ├── independent-verification.md                K025
│   ├── release-deployment-and-rollback.md         K026  [partial gap]
│   └── incident-response.md                       K027  [gap]
├── 03-standards/
│   ├── architecture-and-system-design.md          K030
│   ├── code-quality-and-maintainability.md        K031
│   ├── security/
│   │   ├── security-baseline.md                   K032
│   │   ├── authentication-and-sessions.md         K033
│   │   ├── authorization-and-access-control.md    K034
│   │   ├── input-handling-and-injection.md        K035
│   │   ├── secrets-cryptography-and-environments.md K036
│   │   ├── supply-chain-security.md               K037  [partial gap]
│   │   ├── logging-errors-and-abuse-resistance.md K038
│   │   └── threat-modeling.md                     K039  [gap]
│   ├── api-engineering.md                         K040  [partial gap]
│   ├── database-engineering.md                    K041  [partial gap]
│   ├── frontend-engineering.md                    K042  [partial gap]
│   ├── ux-ui-and-design-system.md                 K043
│   ├── accessibility.md                           K044  [partial gap]
│   ├── testing-and-quality-assurance.md           K045
│   ├── performance-and-scalability.md             K046
│   ├── observability-and-monitoring.md            K047  [partial gap]
│   ├── ci-cd-and-automation.md                    K048
│   ├── environments-and-infrastructure.md         K049
│   ├── privacy-and-data-protection.md             K050  [partial gap]
│   ├── documentation.md                           K051
│   ├── cost-and-provider-management.md            K052
│   ├── ai-agent-conduct-and-orchestration.md      K053  [partial gap]
│   ├── ai-llm-and-agent-security.md               K054  [gap]
│   └── backend-engineering.md                     K055  [partial gap]
├── 04-profiles/
│   ├── _profile-template.md                       K061
│   ├── github-actions.md                          K062  (first profile, D-14)
│   └── supabase-postgresql.md                     K060  (written, D-50)
├── 05-playbooks/
│   ├── _playbook-skeleton.md                      K081
│   ├── project-discovery.md                       K070  (shared module)
│   ├── engineering-audit.md                       K071  (D03 + D12)
│   ├── security-audit-owasp-standards.md          K072  (D08)
│   ├── security-testing-wstg.md                   K073  (D09)
│   ├── dead-code-and-wiring-audit.md              K074  (D01)
│   ├── review-validation.md                       K075  (D04)
│   ├── requirements-to-qa-plan.md                 K076  (D07)
│   ├── project-planning.md                        K077  (D02)
│   ├── architecture-blueprint.md                  K078  (D11)
│   ├── ux-audit.md                                K079  (D13)
│   └── framework-bootstrap.md                     K080  (D05 + D06 + D10)
├── 06-schemas/
│   ├── finding.schema.json                        K090
│   ├── task.schema.json                           K091
│   ├── test-case.schema.json                      K092
│   ├── requirement.schema.json                    K093
│   ├── trace-link.schema.json                     K094
│   ├── control-assessment.schema.json             K095
│   ├── skill.schema.json                          K096
│   ├── kb-document-and-rule.schema.json           K097
│   ├── adr.template.md                            K098  [gap]
│   └── report-templates.md                        K099
├── 07-checks/
│   └── check-catalog.yaml (+ .md)                 K100
└── 08-references/
    ├── external-standards-map.md                  K110  [VALIDATE]
    └── tooling-catalog.md                         K111  [VALIDATE]
```

**Totals:**
- **71 canonical artifacts:** 61 Markdown documents plus 10 schemas or templates.
- **Update:** D-14 added K062 (GitHub Actions profile), and the W1–W3 review added K088 (approval schema) and K089 (waiver schema). The total is now **74** (`kb/00-meta/catalog.json`).
- `vocabularies.yaml` and `check-catalog.yaml` are data companions of K013 and K100. They are not counted separately.
- **19** artifacts are full or partial **gaps**: 6 full (`[gap]`) and 13 partial (`[partial gap]`). See §4.7.

---

## 3. Document contract

### 3.1 Front-matter

Every KB document starts with this YAML front-matter. It is defined formally in K097.

```yaml
id: K034
title: Authorization and Access Control
layer: standard            # meta|governance|lifecycle|standard|profile|playbook|schema|check|reference
domains: [SEC-AUTHZ, API-SEC, DB-SEC]
scope: universal           # universal|tech|template
modes: [greenfield, brownfield-feature, brownfield-audit]   # D-12
status: draft              # draft|approved|gap|deprecated
version: 0.1.0
owner: <role>              # human owner role, not a person (to be assigned)
last_reviewed: YYYY-MM-DD
depends_on: [K010, K012, K013, K033]
related: [K040, K041, K045, K039]
sources: ["D08 §3 A01", "D09 §3 4.5", "D09 §4", "D07 §5", "D03 §3", "D10 §5", "D06 §6"]
supersedes: []
```

### 3.2 Rule block format

Rules are stored inside standards and extracted into a registry by tooling.

```yaml
- id: SEC-AUTHZ-001
  level: MUST                               # MUST|SHOULD|MAY (RFC 2119)
  statement: >-
    Authorization is enforced server-side for every protected operation, at both
    resource and operation level. Client-side restrictions are not controls.
  applies_when: "system exposes protected resources"
  verification:
    method: [code-trace, permission-test]   # assessment obligation
    enforceability: E-TOOL                  # E-DET|E-TOOL|E-STRUCT|E-JUDG (taxonomy dim. 7)
    checks: [CHK-AUTHZ-ROUTE-GUARD]         # optional link to K100
  sources: ["D09 §4", "D07 §5", "D03 §3 API security", "D10 §5"]
  concepts: [C117]
  exceptions: K015
```

---

## 4. Canonical document catalog

**Column key:**
- **Norm** = predominant normativity of the document's rules: M = mandatory, R = recommended, O = optional, I = informative.
- **Action:**
  - CONSOLIDATE: merge from several sources.
  - EXTRACT: move out of one source.
  - MERGE-PB: merge playbooks.
  - NEW-STRUCT: structural document, no knowledge content needed.
  - NEW-GAP: corpus cannot fill it; human or validated source required.
- Concept IDs refer to `concept-register.csv`.

### 4.1 Meta and governance

| ID | Purpose & scope | Domains | Norm | Depends on | Related | Sources | Action |
|---|---|---|---|---|---|---|---|
| K000 | KB index; how agents and humans navigate; layer model; loading rules per role | GOV | I | — | all | — | NEW-STRUCT |
| K001 | Authoring conventions: front-matter, rule IDs, RFC 2119 language, file naming, provenance format | GOV, DOC | M | — | K097 | taxonomy.md | NEW-STRUCT |
| K010 | Universal operating principles for every agent and human: inspect first, never invent, evidence, preserve, minimal complexity, cost-consciousness, secure by design | GOV-PRIN | M | K001 | all | C001–C032 (all 13 docs) | CONSOLIDATE |
| K011 | Authority model: read-only modes and what they permit; approval gate object; production and destructive-operation rules; who may attest production evidence | GOV-AUTH | M | K010 | K015, K025, K053 | C010–C013, C025, C031; D06 §13; **CF-10, CF-11, CF-19** | CONSOLIDATE (decisions pending) |
| K012 | Evidence and verification model: evidence types, evidence levels, verdicts, confidence, "code ≠ working", "config ≠ active", coverage denominators, no fabrication | GOV-EVID | M | K010, K013 | K025, K045, K090 | C003–C008, C040–C046, C064, C071, C137–C139; D12 §4; D08 §7; D09 §1, §6, §9 | CONSOLIDATE (**CF-02**) |
| K013 | Single canonical vocabularies: severity, priority, work status, verification level, test result, complexity, effort, applicability, domain enums (disposition, validation status, provenance); synonym map | GOV-VOC | M | K010 | K090–K095 | C040–C052, C061; **CF-01, CF-03, CF-05** | CONSOLIDATE (decisions pending) |
| K014 | Definition of Done per work type (feature, fix, security fix, audit, doc) | GOV-DOD | M | K012, K013, K016 | K024, K025, K045 | Named only: D05 §4, §11 | **NEW-GAP** |
| K015 | Exceptions and waivers: approval, expiry, periodic review; forbids suppression to pass gates | GOV-EXC | M | K011 | K048, K100 | C062, C024; D05 §4, §13 | CONSOLIDATE |
| K016 | Traceability graph: requirement ↔ AC ↔ component ↔ task ↔ test ↔ evidence ↔ finding ↔ release; required links per artifact | GOV, REQ-TRACE, QA-RTM | M | K013 | K020, K022, K045 | C058, C202, C292; D04 §8; D05 §9; D06 §7; D07 §2; D10 §11; D02 §10 | CONSOLIDATE |
| K017 | SSOT registry: one owner artifact per information type; KB vs project docs vs backlog | GOV, DOC | M | K010 | K051 | C021; **CF-09** | NEW-STRUCT (decision pending) |

### 4.2 Lifecycle

| ID | Purpose & scope | Domains | Norm | Depends on | Related | Sources | Action |
|---|---|---|---|---|---|---|---|
| K020 | Requirements: record fields, defect detection, ID preservation, separating business from technical decisions; *(gap)* elicitation, quality criteria, NFR targets, change control | REQ | M | K012, K016 | K021, K076, K077 | C270–C272; D02 §1–2; D07 §1 | CONSOLIDATE + **NEW-GAP** |
| K021 | Acceptance criteria and edge-case discovery: AC required and measurable; edge / negative / concurrency lists; *(gap)* AC format, generation techniques | REQ-AC, REQ-EDGE, QA | M | K020 | K045, K092 | C196, C198, C129; D07 §3, §15; D09 §3 4.10; D12 §3D | CONSOLIDATE + **NEW-GAP** |
| K022 | Planning and work breakdown: workstreams, prioritization, critical path, task schema, delegation (parallel / sequential / shared / blocked), dependency and risk registers, milestones, no invented deadlines | PLAN, AI-ORCH | M | K013, K016 | K053, K077, K091 | C054, C264–C265, C273–C279; D02 entire; D04 §6–7 | CONSOLIDATE |
| K023 | ADRs: when required, template, lifecycle, binding effect on agents | ARC-ADR | M | K010 | K030, K098 | C023; D10 §2; D05 §11; D11 §11; D02 §11 | CONSOLIDATE + **NEW-GAP** |
| K024 | Code review: checklist, automated vs judgment, maker / checker separation, approvals | GOV, CQ, SEC | M | K012, K031, K032 | K025, K048 | Named only: D05 §4 #20, §11; D11 §4 | **NEW-GAP** |
| K025 | Independent verification: never trust prior reports; validation statuses; retest; verifier ≠ implementer; claims validation | GOV-EVID, AI-VERIFY | M | K012, K011 | K075, K073, K024 | C044, C045, C141, C266, C137; D04 entire; D09 §6 | CONSOLIDATE |
| K026 | Release, deployment and rollback: readiness gates, release record, no unverified deploys, no auto-prod-deploy, rollback, post-deploy smoke | REL, CICD | M | K011, K045, K048 | K027, K041, K049 | C204, C234, C240–C242, C235; D10 §14; D07 §12; D11 §4; D06 §8 | CONSOLIDATE + **NEW-GAP** (strategy, migration rollback) |
| K027 | Incident response: severities, roles, comms, post-incident review | OBS-IR | M | K013, K047 | K026 | 2 mentions: D10 §13; D11 §8 | **NEW-GAP** |

### 4.3 Domain standards

| ID | Purpose & scope | Domains | Norm | Depends on | Related | Sources | Action |
|---|---|---|---|---|---|---|---|
| K030 | Architecture evaluation and design rules: SoC, modularity, no infra without evidence, no stylistic rewrites, progressive refactoring, diagrams (existing vs proposed), data-flow, component attributes, optimization review | ARC | M/R | K010, K023 | K039, K046, K049, K078 | C028, C080–C088; D10 §2; D11 §2–3, §9–10; D03 §4; D05 §8 | CONSOLIDATE |
| K031 | Code quality: dimensions, static analysis capabilities, gradual adoption, no auto-fix-all, duplication / complexity; dead-code *principles* (unused ≠ unnecessary, disposition not utilization) | CQ, CQ-DEAD | M/R | K010, K012 | K024, K074, K111 | C090–C095, C100–C105; D06 §5; D10 §3; D03 §4; D12 §3A; D01 §1, §7 | CONSOLIDATE (+ CF-13 precedence) |
| K032 | Security baseline and index: secure-by-design, never weaken controls, configuration (headers, CORS, TLS, debug, defaults), backup security, cache isolation, finding extras, "no findings ≠ secure"; links to sub-standards | SEC, SEC-CONFIG | M | K010, K012 | K033–K039, K110 | C029, C030, C110–C114, C124, C133, C136–C139, C143, C145 | CONSOLIDATE |
| K033 | Authentication and sessions: credentials, password policy, MFA, reset / recovery, brute force, enumeration, tokens, cookies, fixation, expiry, invalidation, JWT, CSRF | SEC-AUTHN, SEC-SESS | M | K032 | K034, K040, K042 | C116, C119; D08 A07; D09 4.3, 4.4, 4.6; D07 §6; D03 §3 | CONSOLIDATE |
| K034 | Authorization and access control: server-side, resource + operation level, RBAC / ABAC, IDOR / BOLA, horizontal / vertical escalation, tenant isolation, DB-level access (grants, RLS, SECURITY DEFINER), role-change and deactivation effects | SEC-AUTHZ, DB-SEC, API-SEC | M | K032, K033 | K040, K041, K045 (permission tests), K060 | C117, C118, C134; D08 A01; D09 4.5, §4; D07 §5; D10 §5 | CONSOLIDATE |
| K035 | Input handling and injection: validation, encoding, SQL / NoSQL / command / LDAP / SSTI / XSS / deserialization / path traversal / HPP, SSRF, file upload / download, client-side vulnerabilities | SEC-INPUT, SEC-CLIENT | M | K032 | K040, K042 | C120–C122, C132; D08 A05; D09 4.7, 4.11; D03 §3 | CONSOLIDATE |
| K036 | Secrets, cryptography and environments: no hardcoded secrets, history scanning, environment isolation, secrets manager capability, rotation, algorithms, hashing, RNG, key lifecycle, TLS | SEC-SECRETS, SEC-CRYPTO, INF-SECRETS | M | K032 | K049, K048 | C125, C126, C146, C147 (→ profile); D11 §5; D08 A04; D09 4.9 | CONSOLIDATE |
| K037 | Supply-chain security: vulnerable deps, lockfiles, integrity, third-party scripts, CI integrity, new-dependency justification; *(gap)* SBOM, provenance, pinning | SEC-SUPPLY | M | K032 | K048, K111 | C131, C262; D08 A03, A08; D06 §6 | CONSOLIDATE + **NEW-GAP** |
| K038 | Security logging, error handling and abuse resistance: security events, log integrity, no sensitive data in logs, fail-secure, error disclosure, rate limiting, business-logic abuse (race / TOCTOU / duplicates / approval bypass / financial), webhooks | SEC-LOG, SEC-ERR, SEC-BIZ | M | K032 | K047, K055 | C123, C127–C130; D08 A06, A08–A10; D09 4.8, 4.10 | CONSOLIDATE |
| K039 | Threat modeling: method, artifact, triggers, link to requirements and tests; trust boundaries, attack surface, attack paths | SEC-TM | M | K030, K032 | K020, K045, K078 | Fragments: C073, C144; D08 A06; D09 §2; D11 §8 | **NEW-GAP** |
| K040 | API engineering: endpoint contract fields, auth / permission per endpoint, validation, rate limits, timeouts, retries, idempotency, public vs private, webhooks; *(gap)* design conventions, versioning, errors, pagination, contract-first | API | M | K033, K034, K035 | K045, K055, K042 | C160–C162; D07 §8; D03 §3 | CONSOLIDATE + **NEW-GAP** |
| K041 | Database engineering: schema / constraints / indexes / transactions / concurrency, query performance, migration safety and rollback, no partial-failure state, soft / hard delete, audit history, backup / restore | DB | M/R | K034, K036 | K046, K026, K060 | C170–C174; D05 §8; D07 §7; D10 §6; D12 §3C | CONSOLIDATE + **NEW-GAP** (design conventions) |
| K042 | Frontend engineering: references accessibility (K044) and performance (K046); client-side security (K035); assets, bundles, rendering, loading / empty / error states; *(gap)* architecture, state management | FE | R | K043, K044, K046, K035 | K040 | D10 §7–8; D03 §5; D13 §3 | CONSOLIDATE + **NEW-GAP** |
| K043 | UX/UI and design system: usability heuristics, forms, navigation, interactions, responsive, design-system contents, preference vs problem, no contract changes in UX work, UX finding extension | UX, UX-DS | M/R | K010, K044 | K042, K079 | C180, C182–C188; D13 §4–10; D10 §8 | CONSOLIDATE |
| K044 | Accessibility: WCAG 2.2 AA conformance target; *(gap)* concrete success-criteria checklist, testing method | UX-A11Y | M | K043 | K042, K045 | C181; D13 §4 | CONSOLIDATE + **NEW-GAP** |
| K045 | Testing and QA: levels, RTM, case schema, positive / negative / edge, permission matrix, journeys, NFR with documented targets only, security tests, DB integrity tests, API tests, automation strategy, defect register, release gates, coverage ≠ correctness, no mocks replacing real behavior, no prod data, regression-test rule | QA | M | K012, K016, K021 | K034 (perm tests), K035, K039, K040, K041, K026 | C190–C205, C064, C151; D07 entire; D05 §9; D06 §7; D10 §9; D03 §6 | CONSOLIDATE (**CF-16**) |
| K046 | Performance and scalability: measure first, baseline, optimization record, dimensions, no invented metrics, no infra without evidence | PERF | M | K010, K012 | K041, K042, K047 | C081, C210–C213; D05 §8; D06 §9; D10 §7; D03 §5 | CONSOLIDATE |
| K047 | Observability: structured logging, health checks, job / cron / backup monitoring, dashboards, actionable alerts, no environment assumptions; *(gap)* SLOs, log schema, alert design | OBS | R | K038 | K027, K046 | C220–C223; D06 §10; D10 §13 | CONSOLIDATE + **NEW-GAP** |
| K048 | CI/CD and automation: check catalogue by stage, quality gates, local / CI parity, exit codes, report-only → blocking, no auto-prod-deploy, no suppression, SDLC flow | CICD | M | K011, K015, K100 | K026, K037, K045 | C230–C237, C024; D05 §6, §13; D06 §8; D10 §4; D11 §4; D03 §7 | CONSOLIDATE |
| K049 | Environments and infrastructure: environment set, isolation rules, configuration management, hosting evaluation, security architecture view | INF | M | K036 | K026, K052, K078 | C146; D11 §5, §8; D10 §14 | CONSOLIDATE |
| K050 | Privacy and data protection: personal data in reports / logs / tests, retention; *(gap)* classification, regulatory mapping | PRIV | M | K036, K038 | K041, K045 | C014, C150, C151 | CONSOLIDATE + **NEW-GAP** |
| K051 | Documentation: docs describe actual implementation, update on change, preserve history, no duplicate docs, registers and templates, default output layout | DOC | M | K017 | all playbooks | C021, C280–C283, C290–C291; **CF-08** | CONSOLIDATE (decision pending) |
| K052 | Cost and provider management: provider inventory, official pricing with dates, cost scenarios and classes, free vs paid disclosure, no new paid services without justification | INF-COST | M | K010 | K049, K111 | C017, C250–C253; D11 §6–7; D10 §17 | CONSOLIDATE |
| K053 | AI agent conduct and orchestration: MUST / MUST NOT, instruction-file generation, skill design, delegation and handoff, conflict-free parallel edits, task completeness, reporting; *(gap)* handoff schema, locking, escalation | AI-CONDUCT, AI-ORCH, AI-SKILL, AI-INSTR | M | K010, K011, K012, K022 | K054, K096, K025 | C260–C265; D06 §12; D05 §10; D10 §10; D02 §6; **CF-06, CF-07** | CONSOLIDATE + **NEW-GAP** |
| K054 | AI / LLM / agent security: prompt injection, tool permissions, context secrecy, output validation, harness supply chain | AI-LLMSEC, SEC | M | K032, K053 | K037 | None | **NEW-GAP** |
| K055 | Backend engineering: error-handling strategy, jobs and queues, caching and invalidation, retries / timeouts / idempotency, integration resilience | BE | R | K038, K040, K046 | K041 | Scattered: D03 §5; D05 §4, §8; D07 §8 | CONSOLIDATE (thin) + **NEW-GAP** |

### 4.4 Profiles

| ID | Purpose & scope | Domains | Norm | Depends on | Sources | Action |
|---|---|---|---|---|---|---|
| K061 | Profile template: architecture, coding, security, testing, perf, tooling, checks, compatibility; extends rule IDs, never overrides MUST rules downward | — | M (structure) | K001 | C089; D05 §5 | EXTRACT |
| K060 | Supabase / PostgreSQL profile: RLS on every exposed table, policies and role boundaries, SECURITY DEFINER review, Edge Function auth, storage bucket policies, service-role key never client-side, grants | DB-SEC, SEC-AUTHZ | M | K034, K041, K061 | C135; D06 §6; D09 §2; D08 §4 | EXTRACT |
| K062 | GitHub Actions profile: workflow hardening, required checks, secret scoping, SHA-pinned actions, no automatic production deploy | CICD | M | K048, K061 | D06 §8; D03 §7; D-14 | NEW (first profile) |

Per D-14, K060 (Supabase) was deferred; it was written in D-50 as the third profile, after K062 and K063. Other profiles are not yet scheduled.

Candidate future profiles, inferred from the corpus: PHP / Composer, Node / TypeScript, Python, Doppler, Grafana stack.

### 4.5 Playbooks

All playbooks use K081 skeleton: purpose, when to use, modes, inputs / parameters, required context (KB IDs), allowed / prohibited actions, procedure steps, outputs (schema IDs), completion criteria, final report. They cite rules by ID and include no rule text.

| ID | Playbook | Sources | Unique content retained (not moved to standards) | Action |
|---|---|---|---|---|
| K081 | Playbook skeleton | Shared structure of all 13 docs (Q5) | — | NEW-STRUCT |
| K070 | Project discovery (module used by all playbooks) | C070–C075; D03 §2, D05 §3, D06 §3, D09 §2, D10 §1, D11 §1, D12 §2, D13 §3, D04 §1, D08 §5P1 | Core inventory + extension blocks per playbook; 15-section discovery report | CONSOLIDATE |
| K071 | Engineering audit | D03 + D12 | Area list A–G incl. business logic; vibe-coded-app scope; "specify exact command / access needed" | MERGE-PB |
| K072 | Security audit (OWASP Top 10 / API Top 10 / ASVS) | D08 | 7-phase method; OWASP mapping deliverable; compliance matrix | EXTRACT |
| K073 | Security testing (WSTG) | D09 | Test matrix procedure; static priority order (20); dynamic-test protocol; 10-report set; executive coverage summary | EXTRACT |
| K074 | Dead code and wiring audit | D01 | Forward / reverse tracing, 10 purpose questions, disposition procedure, batch loop | EXTRACT |
| K075 | Review validation | D04 | Parameters (review path, focus, exclusions, constraints); per-finding questions (8); 15-section report | EXTRACT |
| K076 | Requirements → QA plan | D07 | 12-deliverable QA package; final QA review (10 checks) | EXTRACT |
| K077 | Project planning | D02 | 8 understanding questions; 11-section planning report; first 5–10 tasks | EXTRACT |
| K078 | Architecture blueprint | D11 | 8 diagrams; provider / pricing research procedure; `docs/architecture/` package | EXTRACT |
| K079 | UX audit | D13 | Per-screen questioning, "think beyond" patterns (INFO), 8 phases, proposal format | EXTRACT |
| K080 | Framework bootstrap | D05 + D06 + D10 | Stages A–H; per-batch 12-step loop; A–J assessment presentation; deliverable lists | MERGE-PB (decisions CF-12, CF-18) |

### 4.6 Schemas, checks and references

| ID | Artifact | Sources | Action |
|---|---|---|---|
| K090 | Finding schema (base + security / UX / review / dead-code extensions) | SC-01 (9 variants) | CONSOLIDATE (CF-01, CF-02) |
| K091 | Task schema | SC-02 (8 variants) | CONSOLIDATE (CF-01, CF-03, CF-05) |
| K092 | Test-case schema | C197; D07 §3 | EXTRACT |
| K093 | Requirement schema | C271; D02 §2; D07 §2 | CONSOLIDATE |
| K094 | Trace-link schema | SC-04 | CONSOLIDATE |
| K095 | Control-assessment schema and table | SC-03 | CONSOLIDATE (CF-04) |
| K096 | Skill schema (15 fields, per D-07) | SC-05 | CONSOLIDATE (CF-07 decided) |
| K097 | KB document and rule schema | §3 above, C059 | NEW-STRUCT |
| K098 | ADR template | Named only | NEW-GAP (partial) |
| K099 | Report templates: discovery, audit, implementation, executive summary, final report | SC-07, C056, C075 | CONSOLIDATE |
| K100 | Check catalog: deterministic checks bound to rule IDs, stage, enforcement level (report-only / blocking) | See `consolidation-plan.md` §6 | NEW-STRUCT (derived) |
| K110 | External standards map: pinned versions + verified-on date; rule ↔ Top 10:2025 ↔ ASVS ↔ WSTG ↔ CWE ↔ WCAG | C110–C115, C181, C065 | CONSOLIDATE + **VALIDATE** (CF-17) |
| K111 | Tooling catalog: capability → candidate tools, licence / cost class, stack | C091, C092, C142, C220; CL-07 | CONSOLIDATE + **VALIDATE** |

### 4.7 Origin tally

| Action | Count |
|---|---|
| CONSOLIDATE (fully sourced from the corpus; some need decisions first) | 33 |
| CONSOLIDATE + NEW-GAP (partial gap) | 13: K020, K021, K023, K026, K037, K040, K041, K042, K044, K047, K050, K053, K055 |
| EXTRACT (from a single source) | 11: K060, K061, K072–K079, K092 |
| MERGE-PB (playbook merge) | 2: K071, K080 |
| NEW-STRUCT (structural, no domain knowledge needed) | 6: K000, K001, K017, K081, K097, K100 |
| NEW-GAP (full gap) | 6: K014, K024, K027, K039, K054, K098 |
| **Total** | **71** |

Each artifact is counted once, under its primary action.

---

## 5. Cross-domain dependency model

These dependencies are mandatory. They are expressed as `depends_on` in front-matter and enforced by a KB link check.

```mermaid
graph TD
  K010[K010 Principles] --> K011[K011 Authority]
  K010 --> K012[K012 Evidence model]
  K013[K013 Vocabularies] --> K012
  K012 --> K025[K025 Independent verification]
  K032[K032 Security baseline] --> K033[K033 AuthN & sessions]
  K033 --> K034[K034 AuthZ & access control]
  K032 --> K035[K035 Input & injection]
  K032 --> K036[K036 Secrets/crypto/envs]
  K034 --> K040[K040 API engineering]
  K033 --> K040
  K035 --> K040
  K034 --> K041[K041 Database engineering]
  K036 --> K041
  K044[K044 Accessibility] --> K042[K042 Frontend engineering]
  K046[K046 Performance] --> K042
  K043[K043 UX & design system] --> K042
  K035 --> K042
  K020[K020 Requirements] --> K021[K021 AC & edge cases]
  K021 --> K045[K045 Testing & QA]
  K039[K039 Threat modeling] --> K045
  K034 --> K045
  K040 --> K045
  K041 --> K045
  K030[K030 Architecture] --> K039
  K032 --> K039
  K045 --> K026[K026 Release & rollback]
  K048[K048 CI/CD] --> K026
  K047[K047 Observability] --> K027[K027 Incident response]
  K038[K038 Sec logging & errors] --> K047
  K053[K053 Agent conduct] --> K054[K054 LLM/agent security]
  K032 --> K054
  K034 --> K060[K060 Supabase profile]
  K041 --> K060
```

The brief's required examples map onto this graph as follows:

| Brief requirement | Canonical link |
|---|---|
| API security must reference authentication and authorization | K040 `depends_on` K033, K034, K035 |
| Database security must reference access control and data protection | K041 `depends_on` K034, K036; related K050 |
| Frontend architecture must reference accessibility and performance | K042 `depends_on` K044, K046, K043 |
| Testing must reference functional requirements and security requirements | K045 `depends_on` K021 (→ K020) and K039, K034, K035 |

---

## 6. Harness integration (how an orchestrator would use this)

This section is a proposal. It is not implemented and does not claim any existing capability.

1. **Stage → playbook routing.** The orchestrator maps lifecycle stage (taxonomy dimension 5) and mode (CF-12) to a playbook. Each playbook's `required_context` lists KB IDs. The loader resolves the transitive `depends_on` closure, so an agent never runs without governance and vocabulary context.
2. **Role-scoped loading.** Taxonomy dimension 6 tags which documents each role loads. This keeps context small. For example, R-VER loads K012, K025, K090 and the domain standards in scope.
3. **Output validation.** Every agent output (finding, task, test case, report) validates against K090–K099. Invalid vocabulary values are rejected deterministically. This makes CF-01 to CF-05 enforceable once decided.
4. **Gates.** K011's approval-gate object sits between the "plan" and "implement" stages. K025 requires a verifier session distinct from the implementer.
5. **Checks.** K100 binds deterministic checks to rule IDs and stages, and can run in report-only or blocking mode (C233).
6. **Default project output layout.** Pending CF-08. The proposed default below follows majority usage, lower-kebab names, and one home per artifact:

```
docs/
  engineering/     discovery report, inventory, standards adoption record, implementation plan
  architecture/    blueprint, diagrams/, decisions/ (ADRs)
  security/        audit, owasp-mapping, wstg/ (matrix + reports), controls, remediation-plan
  qa/              strategy, traceability, test cases, permission matrix, journeys, release-readiness
  reviews/         review-validation, dead-code investigation, ux-audit
  registers/       findings, tasks, risks, dependencies, tech-debt, decisions-log
```

7. **Generated agent adapters.** `AGENTS.md` is generated from K010, K011 and K053. `CLAUDE.md` is generated from it as the only first-class adapter (D-06). Copilot and Cursor adapters are deferred.
