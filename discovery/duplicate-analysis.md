# Duplicate and Overlap Analysis

**Phase:** 3, Duplicate and Overlap Analysis
**Method:**
- Full reading of all 13 files.
- SHA-256 comparison to detect exact duplicates.
- Section-by-section alignment to compare content.
- Atomic concept mapping through `concept-register.csv`.

Similarity judgments are based on meaning, not text overlap.

**Rule applied throughout:** nothing is marked as discardable because it is similar. Every finding names the content unique to each source, which must survive consolidation.

**Treatment codes:**
- **MERGE**: combine into one canonical statement, keeping the union of details.
- **PRESERVE**: keep separately; it is not a duplicate.
- **XREF**: keep in one canonical home and reference it from the other places.
- **PARAM**: unify the structure and turn the differences into parameters.
- **DECIDE**: requires a human decision; see `conflict-analysis.md`.

---

## Summary

| Category | Findings |
|---|---|
| 1. Exact duplicates | 0 |
| 2. Near-duplicate documents | 2 groups (5 documents) + 1 false-positive pair |
| 3. Repeated engineering rules | 19 (RR-01 … RR-19) |
| 4. Repeated checklists (conceptual overlap) | 9 (CL-01 … CL-09) |
| 5. Repeated schemas / templates | 7 (SC-01 … SC-07) |
| 6. Repeated examples | 3 (EX-01 … EX-03) |
| 7. Complementary (overlapping but additive) | 8 (CO-01 … CO-08) |
| **Total overlap findings** | **48**, plus 1 non-duplicate confirmation |

---

## 1. Exact duplicates

**None.** All 13 SHA-256 hashes are distinct (see `source-map.yaml`). No two files share an identical section either: no repeated heading block contains identical body text.

---

## 2. Near-duplicate documents

### DUP-01 — Framework-bootstrap family: D05, D06, D10

**Similarity:** all three instruct an agent to discover a project, define standards, configure quality, security and testing automation, create AI agent instructions and skills, set up tracking, and roll out progressively with approval. Measured against the concept register:

- D05 has 66 concepts, D06 has 81, and D10 has 77.
- Their union is 129 concepts.
- **64 concepts (50%) appear in at least 2 of the 3 documents.**
- **31 concepts appear in all 3.**

At section level, 14 of the 21 topic rows in the alignment table below are covered by all three documents.

**Section alignment:**

| Topic | D05 BFW | D06 GEF | D10 UEE |
|---|---|---|---|
| Role / mission | §1 MISSION | §1 ROLE AND OBJECTIVE | preamble |
| Non-negotiable principles | §2 (12 principles) | §2 (12 principles + external standards) | §16 (15 rules) |
| Discovery | §3 PHASE 1 | §3 PHASE 1 | §1 |
| Standards set | §4 PHASE 2 (22 standards + 8-field schema) | §4 PHASE 2 (9 named files) | §3 (implicit) |
| Technology profiles | §5 PHASE 3 | — | — |
| Code quality / tools | §6 PHASE 4 | §5 PHASE 3 | §3 |
| Security | §7 PHASE 5 | §6 PHASE 4 (+ Supabase) | §5 |
| Database & performance | §8 PHASE 6 (8-step justification) | §9 PHASE 7 (6-field record) | §6, §7 |
| Testing | §9 PHASE 7 | §7 PHASE 5 | §9 |
| CI/CD | §6 (scripts + CI) | §8 PHASE 6 (quality gates) | §4 (4 stages A–D) |
| Monitoring | — | §10 PHASE 8 | §13 |
| UX / design system | — | — | §8 |
| AI agents & skills | §10 PHASE 8 (13 skills, 9-field schema) | §12 PHASE 10 (MUST / MUST NOT) | §10 (25 skills, different 9-field schema) |
| Tracking | §11 PHASE 9 | §11 PHASE 9 | §11 |
| Docs structure | §12 PHASE 10 | §4 (file list) | §12 (tree) |
| Enforcement | §13 PHASE 11 | — | — |
| Release engineering | — | — | §14 |
| Roadmap | §14 PHASE 12 | — | §15 (12 phases) |
| Execution rules | §15 (Stages A–H) | §13 + §15 | §18 (A–J presentation) |
| Report format | — | §14 | — |
| Deliverables | §16 (19 items) | §15 (9 items) | §17 (17 items) |

**Content unique to each document. All of it must be preserved.**

- **D05 only:**
  - 22-standard list
  - 8-field standard schema (C059)
  - technology profiles (C089)
  - local scripts with meaningful exit codes (C232)
  - 8-step optimization justification
  - Mandatory / Recommended / Optional / N/A classification (C061)
  - exception approval + expiration + periodic review (C062)
  - report-only → blocking enforcement (C233)
  - Stages A–H (C025)
  - governance tracked-item schema (C057)
  - 8 template types (C291)
  - Definition of Done (named only)
  - "Never equate code existence with verified functionality" with 5 implementation states
- **D06 only:**
  - Supabase block (C135)
  - named language tools (C091)
  - SonarQube gate items (C092)
  - concrete quality gates (C230)
  - "no mocks replacing working functionality" (C193)
  - "do not modify production data during tests" (C194)
  - Grafana-stack evaluation and 6 dashboards (C220, C221)
  - "do not assume root / Docker" (C223)
  - 6-value status set
  - "keep implementation progress and verification status separate" (C292)
  - AI MUST / MUST NOT lists (C261, C262)
  - 12-step per-batch execution loop (§13)
  - 5-column verdict table + implementation report (C055, C056)
  - 15-section discovery report (C075)
  - explicit external standards list (SOLID … Secure SDLC)
  - "No production changes without explicit authorization" as a principle
- **D10 only:**
  - frontend / UX / design system (§8)
  - CI stage placement A–D (C231)
  - license auditing
  - "every bug fix → regression test" (C195)
  - "every new feature → AC + tests" (C196)
  - 7-value status set with verification-environment levels
  - feature traceability to FE / BE / DB / permissions (§11)
  - docs tree (§12)
  - release record (C240) and rollback
  - 12-phase roadmap
  - 17 deliverables incl. cost analysis and success indicators
  - greenfield rule ("For new applications, establish standards before implementation")
  - A–J assessment presentation order

**Context differences:**
- D06 is explicitly *existing project only*.
- D10 covers existing and new.
- D05 is *project-specific*, yet its title says "GLOBAL".

**Treatment:** **MERGE** into one `framework-bootstrap` playbook (K080). All normative content moves into governance and standards documents; the playbook keeps only the procedure.

**Safe to merge?** Yes for the shared concepts. The merge first requires decisions CF-01 (priority), CF-03 (status lifecycle), CF-07 (skill schema), CF-08 (docs layout) and CF-12 (greenfield scope).

**Human decision required:** yes, for those five conflicts.

### DUP-02 — Read-only project audit: D03 and D12

**Similarity:** both perform a read-only, evidence-based audit of an existing project across architecture, security, database, performance, testing and DevOps, followed by a prioritized remediation plan.

- **Section level:** 6 of the 7 review areas match. Only D12's "Functionality and Business Logic" area has no D03 counterpart.
- **Concept level:** 28 shared concepts out of a union of 73 (38%). Most of the difference is detail: D03 has finer security sub-lists, and D12 has a richer evidence vocabulary.

**Section alignment:**

| Topic | D03 CQA | D12 UPA |
|---|---|---|
| Rules | §1 Critical Rules (12) | §2 + §7 |
| Discovery | §2 Phase 1 | §2 |
| Security | §3 Phase 2 (5 sub-areas: application, API, database, secrets, infra) | §3B |
| Architecture / quality | §4 Phase 3 | §3A |
| Functionality / business logic | — | §3D |
| DB & data integrity | inside §3 + §5 | §3C |
| Performance / reliability | §5 Phase 4 | §3E |
| Testing | §6 Phase 5 | §3F |
| DevEx / automation | §7 Phase 6 (tools table) | §3G (infra) |
| Evidence model | §8 (Confirmed / Likely / Unverified) | §4 (8-level ladder + environment levels) |
| Finding fields | §8 (10 fields) | §5 (10 fields) |
| Remediation plan | §9 (7 groups, task fields) | §6 item 8, §7 |
| Deliverables | §10 A–H (8 docs) | §6 (10 report sections) + §8 |
| Final checks | §11 | §9 |

**Content unique to each document.**

- **D03 only:**
  - explicit AI-assisted / vibe-coding scope
  - API security sub-list incl. webhook signatures and enumeration (C161)
  - database security sub-list
  - secrets in Git history
  - Confirmed / Likely / Unverified definitions
  - tools table incl. SonarQube for IDE and database-native testing tools
  - remediation in 7 ordered groups
  - "If a check cannot be performed, specify the exact command, access or evidence needed"
- **D12 only:**
  - Functionality and Business Logic area (§3D: state transitions, duplicate submissions, calculations, FE/BE inconsistency)
  - 8-level evidence ladder (C041)
  - verification-environment distinction (C042)
  - "do not overwrite existing user changes" (C031)
  - "preserve historical findings" (C282)
  - "recommend location before creating folders" (C283)
  - 4-column table variant
  - closing principle line

**Treatment:** **MERGE** into one `engineering-audit` playbook (K071). Adopt D12's evidence model (pending CF-02), D03's API, DB and secrets sub-lists, and D12's business-logic area.

**Safe to merge?** Yes, after CF-02 (verdict / evidence vocabulary) and CF-04 (report table) are decided.

**Human decision required:** yes, for those two conflicts.

### NOT-DUP-01 — D08 vs D09 (filename false positive)

The filenames `# ROLE Senior Application Security.txt` and `…Security 2.txt` suggest that D09 is a revision of D08. **Content analysis shows otherwise:**

| Aspect | D08 SEC | D09 WST |
|---|---|---|
| Methodology | Standards-mapping audit: is the control present? | Test methodology: does it resist the test? |
| Primary reference | OWASP Top 10:2025, API Top 10, ASVS, CWE Top 25 | OWASP WSTG v4.2 (11 test categories) |
| Scoring | Critical … Informational | Critical … Informational + CVSS 4.0 |
| Dynamic testing | Listed (DAST) in Phase 7 verification | Full Phase 4 with safety rules |
| Implementation | Phase 6 included after approval | Excluded ("Do not implement fixes during this audit") |
| Output | `docs/security/` (5 files) | `security/wstg-audit/` (11 files) |
| Unique content | Top 10:2025 category list; cache isolation; "do not automatically mark as OWASP compliant" | Request-lifecycle authz reasoning; config ≠ active; existing-control verdicts; coverage denominators; client-side tests; CVSS rules; retest report |

**Treatment:** **PRESERVE** both as separate playbooks (K072, K073). Both draw their control checklists from one shared security standard set (K032–K039), so the A01–A10 and WSTG 4.x lists live in the standards and the reference map, not in the playbooks.

**Human decision required:** no. The output-location conflict is handled under CF-08.

---

## 3. Repeated engineering rules

Every row below is the same rule stated in several documents. The full source list for each concept is in `concept-register.csv`.

| ID | Rule (canonical paraphrase) | Concept | Sources (doc §heading) | Wording / context differences | Treatment | Safe merge | Human decision |
|---|---|---|---|---|---|---|---|
| RR-01 | Inspect the actual project before assuming | C001 | All 13 (e.g., D06 §3 "PHASE 1 — PROJECT DISCOVERY", D09 §1 rule 1, D13 §3 "DISCOVERY FIRST") | D06 and D12 add "rather than relying on requirements documents"; D10 adds "or previous AI-generated reports" | MERGE → GOV-PRIN | Yes | No |
| RR-02 | Do not invent facts | C002 | All 13 | Object lists vary: D11 adds pricing; D13 adds user roles; D09 adds vulnerabilities and controls | MERGE (union of objects) | Yes | No |
| RR-03 | Preserve existing functionality | C009 | 12 docs (D07 implicit) | D06 §13 enumerates "business rules, integrations, database behavior, URLs, permissions and user workflows". This is the most specific version: keep it. | MERGE | Yes | No |
| RR-04 | Discovery / audit is read-only | C010 | 12 docs | D06 §15 also forbids *installing tools*. D09 §5 *permits* dynamic testing in authorized environments during the audit. | MERGE + DECIDE | Partly | **Yes — CF-10** |
| RR-05 | Explicit approval before implementation | C011 | D05 §15C, D06 §15, D08 §5P6, D09 §10, D10 §18, D11 §14, D12 §7, D13 §11 | D01 §8 says only "After reviewing the findings, proceed". D04 forbids implementation altogether. | MERGE + DECIDE | Partly | **Yes — CF-11** |
| RR-06 | Never expose secrets or PII in outputs | C014 | D03 §1.8, D05 §2, D06 §3, D08 §2, D09 §1.9, D10 §5 & §13, D11 §13, D12 §9 | D05 lists "test fixtures"; D10 lists "logs"; D09 adds "sensitive personal information" | MERGE | Yes | No |
| RR-07 | No claims without executed evidence | C007 | D03, D05, D06, D07, D08, D09, D10, D12 | D09 adds "library exists ≠ PASS"; D06 adds "never claim fixed without retesting" | MERGE | Yes | No |
| RR-08 | Small, verifiable batches | C015 | D01 §6, D05 §14, D06 §12–13, D08 §5P6, D10 §16, D12 §7, D13 §10 | D06 §13 adds a 12-step per-batch loop; D01 §6 adds a post-batch checklist (tests, lint, build, git diff) | MERGE (keep both loops as one procedure) | Yes | No |
| RR-09 | Minimal complexity / no unnecessary deps | C016 | D01, D02, D03, D05, D06, D08, D10, D13 | D05 adds "abstractions, services"; D13 adds "replacing existing libraries" | MERGE | Yes | No |
| RR-10 | Prefer free / OSS; disclose costs | C017 | D03 §1.11, D05 §6, D06 §2.9 & §8, D08 §8, D10 §4 | D06: "No unnecessary paid services" is a principle; D05: "when it provides adequate capabilities" | MERGE | Yes | No |
| RR-11 | Measure before optimizing | C210 | D03 §5, D05 §8, D06 §9, D10 §7 & §16.13 | D05 has 8 steps; D06 has 6 record fields incl. "actual measured result" | MERGE (union record) | Yes | No |
| RR-12 | No new infra (Redis / queues / microservices) without evidence | C081 | D05 §8, D10 §2 & §7, D06 §9 ("where necessary") | Same intent | MERGE | Yes | No |
| RR-13 | Single source of truth / no duplicate docs | C021 | D05 §12, D06 §2.6 & §4, D10 §11–12, D11 §14, D12 §6 | Each document claims SSOT for *its own* artifact | MERGE + DECIDE | Partly | **Yes — CF-09** |
| RR-14 | No production changes without authorization | C012 | D03, D06, D07, D10, D11, D12 | Same | MERGE | Yes | No |
| RR-15 | N/A is not FAIL | C019 | D03 §3, D08 §7, D09 §6 | Same | MERGE | Yes | No |
| RR-16 | Retest before declaring fixed | C141 | D06 §6, D09 §8 (10-retest-report) | Same | MERGE | Yes | No |
| RR-17 | Authorization must be enforced server-side; UI restrictions are not controls | C117 | D03 §3, D07 §5, D09 §4, D10 §5, D06 §6 | D09 adds the resource + operation granularity: keep it | MERGE | Yes | No |
| RR-18 | Critical workflows get automated regression coverage | C191 | D03 §6, D05 §9, D06 §7, D10 §9 | Same | MERGE | Yes | No |
| RR-19 | No findings ≠ secure / no compliance claim | C139 | D03 §11, D08 §10, D09 §1.15 & §11 | D09 adds "or certification" | MERGE | Yes | No |

---

## 4. Repeated checklists (conceptual overlap)

### CL-01 — Discovery inventory checklist (C070)

**Sources:** D03 §2, D04 §1, D05 §3, D06 §3, D08 §5P1, D09 §2, D10 §1, D11 §1, D12 §2, D13 §3 (10 documents).

**Common core:**
- languages and versions
- frameworks and libraries
- frontend / backend architecture
- database / schema
- authentication and authorization
- APIs and integrations
- hosting and infrastructure
- CI/CD
- tests
- documentation
- logging and monitoring
- configuration and environment variables

**Items unique to one or a few sources (must survive):**

| Item | Source |
|---|---|
| Git repository configuration; secrets and sensitive configuration files | D05 |
| Existing security controls | D06 |
| Dependencies **and licenses**; development environment; business requirements | D10 |
| Serverless functions; exact file types to inspect (lockfiles, Dockerfiles, migrations, RLS policies, storage policies, middleware); trust boundaries; initial attack surface | D09 |
| Third-party providers; development tools and workflows; environments | D11 |
| Implemented / partially implemented / unused / duplicated / incomplete feature status | D12 |
| Screens, user roles, workflows; validation / loading / error states; desktop, tablet and mobile behaviour | D13 |
| Supplied review document | D04 |

**Treatment:** **MERGE** into one discovery module (K070), with a core section plus extension blocks per playbook (security, UX, review). **Safe:** yes. **Decision:** no.

### CL-02 — Application security checklist

**Sources:** D03 §3, D05 §7, D06 §6, D07 §6, D08 §3–4, D09 §3–4, D10 §5, D12 §3B (8 documents).

**Common core** (present in ≥ 5 documents):
- authentication
- authorization
- session management
- input validation / output encoding
- SQL injection
- XSS
- CSRF
- SSRF
- file uploads
- rate limiting
- secrets
- encryption
- data exposure
- dependency vulnerabilities
- security headers
- CORS
- database access / RLS
- backup security
- logging

**Unique items (must survive):**

| Item | Source |
|---|---|
| LDAP injection, SSTI, cache isolation, webhook security in background jobs, account recovery, log integrity, fail-open, resource exhaustion | D08 |
| HTTP parameter pollution, clickjacking, web messaging, client-side storage, client-side authorization assumptions, concurrent sessions, key rotation lifecycle, TOCTOU, price / quantity manipulation, approval bypass, default files and admin interfaces, backup / temp files | D09 |
| Permission inheritance; privacy and data retention | D10 |
| Webhook signature verification; password storage and reset; secrets in Git history; public vs private endpoints; API key handling | D03 |
| MFA; encryption in transit **and at rest**; audit trails; backup **and recovery** security | D07 |
| Security headers, SSRF "where applicable", backup security, infrastructure security | D05 |
| Supabase-specific block | D06 |
| Audit logs and security monitoring; TLS | D12 |

**Treatment:** **MERGE** into sub-domain standards SEC-AUTHN … SEC-CLIENT (K033–K038). Each item becomes a rule with a mapping to Top 10:2025, ASVS chapter and WSTG test ID in the reference map (K110). **Safe:** yes. **Decision:** no, except the version alignment in OUT-01 and OUT-02.

### CL-03 — Test-level taxonomy (C190)

**Sources:** D03 §6, D05 §9, D06 §7, D07 §10, D10 §9, D12 §3F.

**Union of levels:**
- unit
- integration
- API
- component (D07 only)
- functional (D06, D10)
- E2E
- regression
- security
- authorization / permission (D05, D10, D03)
- database (D05, D10, D03)
- smoke
- performance
- accessibility (D05, D10)
- build validation and deployment verification (D03)
- load, stress, scalability, availability, browser compatibility, usability, error recovery, observability (D07 §9, non-functional)

**Treatment:** **MERGE** → QA-STRAT (K045). **Safe:** yes.

### CL-04 — Performance review dimensions (C212)

**Sources:** D03 §5, D05 §8, D06 §9, D10 §7, D12 §3E.

**Unique items:**

| Item | Source |
|---|---|
| Execution plans, locking / deadlocks, cache invalidation, large-data processing, payload size, infrastructure bottlenecks | D05 |
| Third-party service latency | D06 |
| Concurrent request handling, CDN | D10 |
| Timeout handling, retry strategies, large frontend bundles | D03 |

**Treatment:** **MERGE** → K046.

### CL-05 — Database audit checklist (C170, C171)

**Sources:** D05 §8, D07 §7, D10 §6, D12 §3C, D03 §3 & §5.

**Unique items:**

| Item | Source |
|---|---|
| Soft vs permanent deletes, audit history, data isolation, "failed operations leave no partial data" | D07 |
| Redundant data, inefficient joins, unbounded result sets | D10 |
| Connection management, locking / deadlocks | D05 |
| Migration rollback strategy | D12 |

**Treatment:** **MERGE** → K041.

### CL-06 — Code-quality dimensions (C090, C095)

**Sources:** D03 §4, D06 §5, D10 §3, D12 §3A.

**Unique items:**

| Item | Source |
|---|---|
| Unreachable code, tight coupling | D03 |
| License auditing, complexity analysis | D10 |
| Identify architectural inconsistencies | D06 |
| Outdated packages | D12 |

**Treatment:** **MERGE** → K031.

### CL-07 — Security / quality tooling lists (C142, C091)

**Sources:** D03 §7 (table), D06 §5–6, D08 §8, D09 §5.

**Union:**
- Semgrep
- CodeQL
- Gitleaks
- Trivy
- Dependabot
- OWASP ZAP
- npm audit / Composer Audit
- SonarQube / SonarQube for IDE
- PHPStan, tsc, ESLint, Ruff, mypy, Prettier, PHP_CodeSniffer, EditorConfig
- GitHub Actions
- curl
- browser developer tools
- database-native testing tools

**Treatment:** **XREF**. Move to the tooling catalog (K111) as TECH-scoped reference. Standards cite capabilities ("secret detection"), not tool names. **Safe:** yes.

### CL-08 — Design system and component inventory (C183)

**Sources:** D10 §8, D13 §6.

**Unique items:**

| Item | Source |
|---|---|
| Design tokens, color palette, typography, spacing, layout rules, responsive breakpoints, interaction states | D10 |
| Selectors / autocomplete, search and filters, cards / dashboards, date-time selectors, multi-record editors, file uploads | D13 |

**Treatment:** **MERGE** → K043.

### CL-09 — Observability items (C221, C222)

**Sources:** D06 §10, D10 §13, D10 §4D, D11 §8.

**Unique items:**

| Item | Source |
|---|---|
| 6 named dashboards; uptime monitoring; Grafana stack | D06 |
| Cron monitoring, backup monitoring, incident procedures, "define operational metrics and actionable alerts" | D10 |

**Treatment:** **MERGE** → K047.

---

## 5. Repeated schemas and templates

### SC-01 — Finding record (C053): 9 variants

The table shows which field appears in which document.

| Field | D03 | D04 | D05 | D06 | D08 | D09 | D10 | D12 | D13 |
|---|---|---|---|---|---|---|---|---|---|
| ID | ✓ | ✓ | – | ✓ | (#) | ✓ | ✓ | ✓ | ✓ |
| Category / area / module | ✓ | (category) | – | – | – | – | – | ✓ | ✓ |
| Title / description | ✓ | ✓ | – | – | ✓ | ✓ | – | ✓ | ✓ (problem) |
| Severity | ✓ | (reported) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | – (priority) |
| Confidence | ✓ | – | – | (discovery) | – | – | – | – | – |
| Status | – | (validation) | – | – | – | ✓ | ✓ | ✓ | – |
| File + line location | ✓ | ✓ | (component) | ✓ | ✓ | ✓ | (component) | ✓ | (code refs) |
| Evidence | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | (supported) |
| Exploitability / attack scenario | – | – | ✓ | ✓ | ✓ | ✓ | ✓ | – | – |
| Impact | ✓ | ✓ | ✓ | ✓ (business) | ✓ | ✓ (CIA) | ✓ (business) | ✓ | ✓ (user) |
| Root cause | – | ✓ | – | – | – | ✓ | – | – | – |
| Remediation | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Alternatives | – | ✓ | – | – | – | – | – | – | – |
| Verification method | ✓ | (tests) | ✓ | ✓ | (tests) | ✓ (regression tests) | ✓ | ✓ | (AC) |
| Standard ref (CWE / OWASP / WSTG) | – | – | – | ✓ | – | ✓ | – | – | – |
| CVSS | – | – | – | – | – | ✓ | – | – | – |
| Complexity / dependencies / risks | – | ✓ | – | – | – | – | – | ✓ (deps) | ✓ |
| Current behavior / expected benefit | – | – | – | – | – | – | – | – | ✓ |

**Treatment:** **PARAM**. Define one base finding schema (K090) with domain extensions:
- `security`: standard_refs, cvss, attack_scenario, cia_impact
- `ux`: current_behavior, user_impact, expected_benefit
- `review-validation`: validation_status, original_finding_id
- `dead-code`: disposition, intended_purpose

**Safe:** yes. **Decision:** only on the vocabulary fields (CF-01, CF-02).

### SC-02 — Task record (C054): 8 variants

**Sources:** D01 §5E, D02 §5, D03 §9, D04 §7, D05 §14, D06 §11, D08 §5P5, D09 §10.

Every variant has: ID, priority, description, files, dependencies, tests, acceptance criteria.

**Unique fields:**

| Field | Source |
|---|---|
| Objective, deliverables, owner, status | D02 |
| Root cause, finding ID | D04 |
| Validation command, evidence, expected outcome | D05 |
| Implementation approach, verification evidence, category | D06 |
| Regression risk, implementation order | D03 |
| Regression risks | D09 |
| Risks | D01 |

**Treatment:** **PARAM** → K091. **Decision:** CF-01 (priority), CF-03 (status), CF-05 (complexity).

### SC-03 — Control-assessment table (C055): 3 variants

| Source | Columns |
|---|---|
| D06 §14 | `# \| Engineering Control \| Verdict \| Evidence \| Description` |
| D08 §7 | `# \| Security Control \| Verdict \| Evidence \| Description` |
| D12 §6 | `# \| Control / Finding \| Verdict and Evidence \| Description` (4 columns) |

**Treatment:** **PARAM** → K095. **Decision:** **CF-04**.

### SC-04 — Traceability chain (C058): 6 variants

| Source | Chain |
|---|---|
| D05 §9 | Requirement → Component → Implementation → Test → Evidence → Status |
| D06 §7 | Requirements → Components → Tests → Results |
| D07 §2 | 14 fields per requirement |
| D10 §11 | Feature → business requirement, frontend, backend, DB, permissions, security requirements, tests, evidence |
| D04 §8 | Original finding → validation result → task |
| D02 §10 | Task → requirement → milestone |

**Treatment:** **MERGE** into one traceability model (K016) with typed links:
- requirement ↔ component
- component ↔ test
- test ↔ evidence
- finding ↔ task
- task ↔ requirement
- task ↔ milestone

**Safe:** yes. These are complementary projections of one graph.

### SC-05 — Skill definition (C060): 2 variants

| Source | Fields |
|---|---|
| D05 §10 | Purpose, Required context, Inspection procedure, Required evidence, Applicable standards, **Allowed actions, Prohibited actions**, Expected report format, Acceptance criteria |
| D10 §10 | Purpose, **When to use**, Required project context, Inspection procedure, Applicable standards, **Execution steps, Validation requirements**, Expected deliverables, Acceptance criteria |

**Treatment:** **MERGE** (union, 12 fields) → K096. **Decision:** **CF-07** (minor).

### SC-06 — Documentation directory layouts (C280): 7 variants

See **CF-08**.

### SC-07 — Executive / final summary sections

**Sources:** D03 §11, D07 FINAL REPORT, D08 §9, D09 §9, D10 §18 A–J, D12 §6, D04 §8, D01 §8.

All follow the same pattern: totals by severity, confirmed vs unverified, top risks, gaps, next actions, items needing access.

**Treatment:** **PARAM** → one report template family (K099).

---

## 6. Repeated examples

| ID | Example | Sources | Treatment |
|---|---|---|---|
| EX-01 | Example table rows ("Authentication enforcement", "Authorization enforcement", "Example control") | D08 §7, D12 §6 | XREF. Keep one worked example in K095. |
| EX-02 | P0–P3 definitions restated with different examples | D01, D02, D04, D05, D09, D13 | See CF-01. One canonical definition plus domain-specific *examples* of each level, preserving D13's UX examples and D01's dead-code examples. |
| EX-03 | Workstream / profile / doc-tree example lists explicitly marked "examples" | D02 §3, D05 §5, D11 §11 | PRESERVE as INFO-level examples in the respective playbooks. |

---

## 7. Complementary information (overlap that adds, not duplicates)

| ID | Sources | Relationship | Treatment |
|---|---|---|---|
| CO-01 | D08 vs D09 | Standards-mapping vs test methodology (see NOT-DUP-01) | PRESERVE both; shared standards |
| CO-02 | D07 §6 security tests vs D08 / D09 | D07 turns security controls into *test cases* for a QA plan | XREF: D07 test plan cites SEC rule IDs |
| CO-03 | D11 §8 security architecture vs D08 / D09 discovery | D11 is the *design-time* view (trust boundaries diagram); D08 / D09 are the *audit-time* view | XREF → threat-modeling standard (K039) |
| CO-04 | D13 vs D10 §8 | D13 is a deep UX audit; D10 adds design-system tokens and frontend performance | MERGE into K043 / K079 |
| CO-05 | D04 vs D09 §6 | Both validate *claims* (external review vs documented controls) | Shared independent-verification standard (K025) |
| CO-06 | D01 vs D03 §4 / D10 §3 dead-code bullets | D03 / D10 list "functions with no identifiable callers" as a finding; D01 forbids calling them dead without tracing | XREF: CQ standard defers to D01 method (precedence rule, see CF-13) |
| CO-07 | D02 vs D04 §7 vs D05 §14 roadmaps | Planning (D02) is generic; D04 and D05 produce roadmaps from findings | MERGE task schema; PRESERVE distinct playbooks |
| CO-08 | D06 §12 AI rules vs D02 §6 delegation vs D04 §7 ("detailed enough for another AI coding agent") | Conduct + orchestration + handoff completeness | MERGE into AI-CONDUCT (K053) and AI-ORCH sections |
