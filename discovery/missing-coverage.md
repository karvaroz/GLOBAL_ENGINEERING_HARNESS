# Missing Coverage — Knowledge Gap Analysis

**Phase:** 4, Knowledge Gap Analysis

## Coverage states

| State | Meaning |
|---|---|
| **EXISTING** | The corpus covers the topic in enough depth to consolidate it into a standard. |
| **INCOMPLETE** | The corpus touches the topic (named, a checklist, or a single bullet), but it cannot become an actionable standard without new material. |
| **MISSING** | The corpus has no meaningful content on the topic. |
| **VALIDATE** | Content exists but must be checked against current external practice before it is canonised. |

## Ground rules

- "What exists" quotes or cites only the corpus.
- "What is missing" describes the absent knowledge. It does **not** supply the standard.
- Where I name external frameworks as *candidate* sources, they are labelled **[suggestion]**. They are not corpus content and must not be presented as existing standards.

---

## Summary

| # | Lifecycle area | State | Key evidence | Gap ID |
|---|---|---|---|---|
| 1 | Requirements engineering | INCOMPLETE | D02 §2, D07 §1–2 | GAP-REQ |
| 2 | User stories & use cases | **MISSING** | — | GAP-STORY |
| 3 | Acceptance criteria | INCOMPLETE | Required field in 8 schemas; "measurable" (D07 §15) | GAP-AC |
| 4 | Edge-case discovery | INCOMPLETE | D07 §3 lists; D09 §3 4.10 | GAP-EDGE |
| 5 | Architecture decisions | INCOMPLETE | "Create ADRs" (D10 §2); `decisions.md` (D02) | GAP-ADR |
| 6 | Threat modeling | **MISSING** (method) | Trust boundaries / attack surface bullets (D08, D09, D11) | GAP-TM |
| 7 | Security requirements | INCOMPLETE | Assessment checklists only; ASVS named | GAP-SECREQ |
| 8 | UX/UI specifications | INCOMPLETE | Audit (D13); design-system list (D10 §8) | GAP-UXSPEC |
| 9 | API contracts | **MISSING** (design side) | Test-side fields (D07 §8); security (D03 §3) | GAP-API |
| 10 | Database design | INCOMPLETE | Audit checklists (D05, D07, D10, D12) | GAP-DB |
| 11 | Test strategy | **EXISTING** (+ minor gaps) | D07 entire; D05 §9; D06 §7; D10 §9 | GAP-TEST (minor) |
| 12 | Implementation planning | **EXISTING** | D02 entire; D04 §7; D05 §14 | — |
| 13 | Code review | **MISSING** (as a practice) | Named only (D05 §4 #20, §11; D11 §4) | GAP-CR |
| 14 | Independent verification | **EXISTING** (+ role-separation gap) | D04 entire; D09 §6; evidence rules | GAP-IV (minor) |
| 15 | CI/CD | INCOMPLETE | Gates (D06 §8), stages (D10 §4), enforcement (D05 §13) | GAP-CICD |
| 16 | Deployment & rollback | INCOMPLETE | Release record (D10 §14); SDLC flow (D11 §4) | GAP-REL |
| 17 | Monitoring & incident response | INCOMPLETE / **MISSING** (IR) | D06 §10; D10 §13 "Incident procedures" (1 bullet) | GAP-OBS, GAP-IR |

**Additional gaps** found outside the brief's list:

| # | Area | State | Gap ID |
|---|---|---|---|
| 18 | AI / LLM / agent security | **MISSING** | GAP-AISEC |
| 19 | Agent orchestration protocol (handoffs, state, permissions) | INCOMPLETE | GAP-ORCH |
| 20 | Privacy & compliance | INCOMPLETE | GAP-PRIV |
| 21 | Definition of Done | **MISSING** (named only) | GAP-DOD |
| 22 | Coding conventions (language-level) | **MISSING** (named only) | GAP-CODE |
| 23 | Backend engineering patterns (errors, jobs, caching, idempotency) | INCOMPLETE | GAP-BE |
| 24 | Frontend engineering (architecture, state, performance budgets) | INCOMPLETE | GAP-FE |
| 25 | Supply-chain integrity | INCOMPLETE | GAP-SUPPLY |
| 26 | Technical debt management | INCOMPLETE | GAP-DEBT |
| 27 | Documentation standard (doc types, frontmatter, review cadence) | INCOMPLETE | GAP-DOCSTD |
| 28 | Internationalisation / localisation | **MISSING** | GAP-I18N |
| 29 | Dependency update / versioning policy | INCOMPLETE | GAP-DEPS |

**Totals:**
- 17 brief areas: 1 EXISTING (implementation planning), 2 EXISTING with minor gaps (test strategy, independent verification), 10 INCOMPLETE, 4 MISSING (user stories, threat modeling method, API contracts, code review). (Area 17 is counted as INCOMPLETE; its incident-response half is missing.)
- 12 additional gaps.

---

## Detailed findings

### GAP-REQ — Requirements engineering · INCOMPLETE

**Existing knowledge:**
- Requirement record fields (C271: D02 §2; D07 §2).
- Requirement defects to detect: missing, ambiguous, duplicate, conflicting, infeasible (C272).
- Preserve original requirement IDs (D07 §1, D02 §2).
- "Do not invent requirements" (C002).
- "Keep business requirements separate from technical implementation decisions" (D02 OPERATING PRINCIPLES 5).

**Incomplete:** everything in the corpus *analyses existing requirements documents*. There is no guidance on:
- eliciting requirements,
- writing a good requirement (quality attributes),
- classifying functional vs non-functional requirements beyond D07 §9's NFR list,
- prioritising requirements (see CF-01), or
- managing requirement change and baselines.

**Missing:**
- an elicitation process,
- a requirement-statement quality standard,
- an NFR specification template (D07 explicitly refuses to invent targets, but nowhere defines where targets come from), and
- change control.

**Harness impact:** the orchestrator can validate requirements but cannot *produce* them for greenfield or new-feature work (CF-12).

**[suggestion] Candidate sources:** ISO/IEC/IEEE 29148; a requirements quality checklist.

### GAP-STORY — User stories and use cases · MISSING

**Existing knowledge:** D07 §4 builds end-to-end *user journeys* per user type (C200), and D13 asks for workflows per role. These are test-side artefacts.

**Missing:**
- a user-story format and quality criteria,
- a use-case template (actors, preconditions, main and alternate flows, postconditions), and
- story splitting and sizing.

**Harness impact:** there is no structured input format between the "requirements" and "planning" stages.

**[suggestion]:** INVEST criteria; Cockburn-style use cases.

### GAP-AC — Acceptance criteria · INCOMPLETE

**Existing knowledge:**
- Acceptance criteria are a *required field* in task, finding, UX and requirement schemas (D01, D02, D03, D04, D05, D06, D08, D09, D13).
- "Acceptance criteria are measurable" (D07 §15 item 7).
- "Every new feature should have documented acceptance criteria" (D10 §9).

**Missing:**
- a format (for example Given / When / Then),
- quality rules for testable, unambiguous, independent criteria,
- the link between acceptance criteria and test cases (D07 links *requirements* to tests, not individual criteria), and
- who approves acceptance criteria.

**Harness impact:** acceptance criteria cannot be checked deterministically for completeness or testability.

### GAP-EDGE — Edge-case discovery · INCOMPLETE

**Existing knowledge:**
- D07 §3 lists edge cases, invalid / missing / duplicated / unexpected data, concurrency, state transitions and data consistency.
- D09 §3 4.10 lists race conditions, TOCTOU, duplicate operations, approval bypass, and price / quantity manipulation.
- D12 §3D lists invalid state transitions, duplicate submissions and race conditions.
- D07 §3 types tests as positive, negative or edge (C198).

**Missing:** a *systematic technique* for discovering edge cases. Candidate techniques include boundary-value analysis, equivalence partitioning, state-transition coverage, abuse / misuse cases, and failure-mode analysis. The corpus provides lists to check, not a method to generate cases.

**Harness impact:** edge-case coverage depends on how thorough the agent happens to be.

### GAP-ADR — Architecture decisions · INCOMPLETE

**Existing knowledge:**
- "Create … Architecture Decision Records (ADRs) for important decisions" (D10 §2).
- Document significant decisions (C023, in 6 documents).
- `architecture-decisions.md` (D11 §11), `decisions.md` (D02 §11), `docs/decisions/` (D10 §12).
- "Architecture decisions" as a tracked item (D05 §11).
- ADR template listed (D05 §11).

**Missing:**
- the ADR template content,
- the status lifecycle (proposed / accepted / superseded),
- the threshold for "significant",
- who approves, and
- how ADRs bind later agent work.

**Harness impact:** agents may re-litigate settled decisions. ADRs should be machine-readable constraints.

### GAP-TM — Threat modeling · MISSING (method)

**Existing knowledge:** assessment-time fragments only.
- "Trust boundaries", "Abuse cases", "Insecure architectural decisions" (D08 A06).
- "Trust boundaries" and "Initial attack surface" (D09 §2).
- "Identify trust boundaries, sensitive data flows and potential attack surfaces" (D11 §8).
- "Most important attack paths" (D08 §9).

**Missing:**
- a design-time threat modeling method,
- the threat model as an artefact (DFD, assets, threats, mitigations, residual risk),
- when to (re)do it, and
- the link from threats to security requirements and to tests.

**Harness impact:** security is checked after the fact, never designed in, even though "Secure by design" is a stated principle (C029).

**[suggestion]:** STRIDE per element; OWASP Threat Modeling resources.

### GAP-SECREQ — Security requirements · INCOMPLETE

**Existing knowledge:** about 39 security concepts (C110–C147), almost all phrased as *things to assess*. ASVS is named (C112). It is the natural source of verifiable security requirements, but its levels (L1/L2/L3) are never selected.

**Missing:**
- *implementation* requirements ("the system MUST …"),
- ASVS level selection per project,
- security requirements derived from the threat model, and
- security acceptance criteria per feature.

**Harness impact:** the implementer agents have no positive specification to build to. They have only an audit to pass afterwards.

### GAP-UXSPEC — UX/UI specifications · INCOMPLETE

**Existing knowledge:**
- D13: audit heuristics, UX finding schema, "use simple wireframes or text-based examples" (§9).
- D10 §8: design-system contents.
- WCAG 2.2 AA (D13 §4).

**Missing:**
- a UX specification format (screen spec, interaction states, content / microcopy, error-message standard),
- design-token specification,
- component acceptance checklist,
- usability-testing method, and
- concrete accessibility *requirements* beyond the standard's name.

### GAP-API — API contracts · MISSING (design side)

**Existing knowledge:**
- Test-side fields per endpoint: method, auth, permissions, request and response schemas, validation, rate limits, timeout, retry, idempotency (C160, D07 §8).
- Security items: public vs private endpoints, API keys, webhooks, enumeration (C161, D03 §3).
- "API design" named as a standard to create (D05 §4 #8) and as a skill (D05 §10, D10 §10).

**Missing:**
- contract-first design (for example an OpenAPI / AsyncAPI requirement),
- naming and resource conventions,
- versioning and deprecation policy,
- error response format,
- pagination / filtering / sorting conventions,
- idempotency-key policy (as a design rule, not just a test), and
- backward-compatibility rules and contract testing.

**Harness impact:** frontend and backend agents cannot work in parallel against a contract (D02 §6 wants parallel delegation).

### GAP-DB — Database design · INCOMPLETE

**Existing knowledge:**
- Audit and test checklists (C170–C174).
- Migration safety and rollback (C172).
- "Failed operations must not leave partial data" (C173).
- RLS (C134, C135).

**Missing:**
- design conventions (naming, keys, normalisation guidance, constraint policy),
- a migration authoring standard (reversible, backward-compatible / expand-contract, data backfills),
- data retention implementation, and
- index review policy.

### GAP-TEST — Test strategy · EXISTING (minor gaps)

**Existing knowledge:** the strongest domain in the corpus:
- D07 entire (RTM, case schema, journeys, permission matrix, security / DB / API / NFR tests, automation strategy, release gates),
- plus C190–C205.

**Minor gaps:**
- test-data management standard (beyond "synthetic data", C151),
- flaky-test policy,
- test environment strategy,
- any stated coverage expectation (D10 §9 asks for one; none is given), and
- mutation or property testing (optional).

### GAP-CR — Code review · MISSING (as a practice)

**Existing knowledge:**
- "Code review" named as standard #20 (D05 §4).
- "Code reviews" as a template (D05 §11).
- CODE REVIEW as a stage in the SDLC flow (D11 §4).
- D04 covers validating an *external* review document. That is a different activity.

**Missing:**
- a code-review checklist,
- reviewer responsibilities,
- what can be automated vs what needs judgement,
- PR size limits,
- required approvals, and
- agent-as-reviewer rules (separation from the author agent).

**Harness impact:** a central quality gate in an autonomous harness has no specification.

### GAP-IV — Independent verification · EXISTING (minor gap)

**Existing knowledge:**
- D04 (re-verify every external finding, validation statuses).
- D09 §6 (validate documented controls).
- Evidence rules (C003–C008).
- Retest before closing (C141).

**Minor gap:** no rule that the *verifier must be a different agent or session from the implementer* (maker / checker separation), and no definition of the verifier's permissions.

### GAP-CICD — CI/CD · INCOMPLETE

**Existing knowledge:**
- Quality gates (C230).
- Stage placement (C231).
- Local / CI parity (C232).
- Report-only → blocking enforcement (C233).
- No automatic production deploy (C234).
- SDLC flow (C235).
- "CI/CD pipeline security" as an audit item (D08 A03).

**Missing:**
- branch protection and required checks,
- pipeline hardening (least-privilege tokens, pinned actions, secret scoping in CI),
- artefact provenance and signing (see GAP-SUPPLY),
- caching and reproducibility rules, and
- how exceptions or waivers appear in CI.

### GAP-REL — Deployment and rollback · INCOMPLETE

**Existing knowledge:**
- Release record including rollback instructions (C240).
- Deployment practices list (C241).
- Never deploy unverified changes (C242).
- Post-deployment validation and rollback in the SDLC flow (D11 §4).
- Release readiness gates (C204).

**Missing:**
- deployment strategy options and selection criteria,
- rollback decision criteria and time limits,
- database migration rollback / roll-forward policy,
- feature-flag lifecycle (D01 audits flags but nothing governs them),
- versioning scheme, and
- change freeze / approval matrix.

### GAP-OBS / GAP-IR — Monitoring and incident response · INCOMPLETE / MISSING

**Existing knowledge:**
- Stack evaluation (C220).
- 6 dashboards (C221).
- Logging, health and cron checks, alerts (C222).
- "Do not assume root / Docker" (C223).
- "No sensitive data in logs" (C127).

**Missing:**
- SLI / SLO definitions,
- alert design rules (actionable, owned, runbook-linked),
- a log schema,
- **the incident response process**: severity levels, roles, communication, timeline, post-incident review,
- runbook standard, and
- on-call.

Incident response appears only as "Incident procedures" (D10 §13) and "Monitoring and incident response" (D11 §8).

### GAP-AISEC — AI / LLM / agent security · MISSING

**Existing knowledge:** none. The corpus governs *agent conduct* (C261, C262), but not the security of the harness itself, nor of LLM features in the target applications.

**Missing:**
- prompt-injection defences (for example: content read from repositories, issues and web pages is data, not instructions),
- tool and permission scoping per agent role,
- secret isolation from model context,
- output validation before execution,
- the harness's own supply chain (prompts, skills, MCP servers), and
- LLM-feature risks in target apps.

**Harness impact:** **high.** The corpus is meant to power an autonomous agent harness.

**[suggestion]:** OWASP Top 10 for LLM Applications; OWASP agentic AI guidance.

### GAP-ORCH — Agent orchestration protocol · INCOMPLETE

**Existing knowledge:**
- Delegation model (C264, D02 §6).
- Tasks executable without rediscovery (C265).
- Prevent conflicting edits (D02 §6, D10 §15).
- Agent MUST / MUST NOT (C261, C262).
- Skill schemas (C060).
- Implementation report format (C056).

**Missing:**
- handoff message schema between agents,
- shared state and locking model (who owns which files),
- escalation to a human,
- retry and abandon rules,
- context-loading rules (which KB documents each role loads), and
- audit log of agent actions.

### GAP-PRIV — Privacy and compliance · INCOMPLETE

**Existing knowledge:**
- "Privacy and data protection" (D05 §4 #16).
- "Privacy and data retention" (D10 §5).
- "Data retention and sensitive information handling" (D12 §3C).
- Synthetic test data (C151).
- No personal data in reports (C014).

**Missing:**
- data classification scheme,
- personal-data inventory,
- retention and deletion rules,
- data subject rights handling,
- regulatory mapping, and
- privacy-by-design checkpoints.

### GAP-DOD — Definition of Done · MISSING

Named in D05 §4 (#22) and §11 ("Establish a clear Definition of Done"). Never defined. Related statuses conflict (CF-03).

### GAP-CODE — Coding conventions · MISSING

"Coding conventions" (D05 §4 #3) and `CODING-STANDARDS.md` (D06 §4) are named. Content is limited to "naming conventions, readability, type safety" bullets (D10 §3).

The language-specific content belongs in profiles (CF-14).

### GAP-BE / GAP-FE — Backend and frontend engineering · INCOMPLETE

**Backend:** only bullets on error handling, background jobs, queues, caching, timeouts, retries and idempotency (D03 §5, D07 §8, D05 §8). There is no standard for error-handling strategy, retry / backoff policy, job idempotency or cache invalidation rules.

**Frontend:** D10 §8 and D13 cover UX. There is no frontend *architecture*, state-management or performance-budget content. D07 §9 explicitly forbids inventing targets.

### GAP-SUPPLY — Supply-chain integrity · INCOMPLETE

**Existing knowledge:** D08 A03 / A08 bullets; dependency audit (D06 §6); licences (D10 §1, §3).

**Missing:** SBOM, provenance, signing, dependency pinning policy, and a new-dependency approval process. D06 §12 does say "Introduce dependencies without justification" is forbidden for agents.

### GAP-DEBT — Technical debt management · INCOMPLETE

A register is required (C290), and "Technical debt management" is named (D05 §4 #21). There is no classification, interest / priority model or review cadence.

### GAP-DOCSTD — Documentation standard · INCOMPLETE

Directory trees conflict (CF-08). Rules exist: docs reflect implementation (C281); preserve history (C282).

**Missing:** document types, required metadata (owner, status, last reviewed), and review cadence. **This gap also applies to the source corpus itself** (Q6 in `document-catalog.md`).

### GAP-I18N — Internationalisation · MISSING

No content.

### GAP-DEPS — Dependency update and versioning · INCOMPLETE

"Outdated dependencies", "unmaintained libraries" (D06 §6) and "Release versioning" (D10 §14) are named. There is no update cadence, semver policy or end-of-life handling.

---

## Knowledge that needs validation before canonisation

See `outdated-content.md` §1–2: OUT-01 … OUT-16 and the validation checklist. In summary: all external standard versions (OWASP Top 10, WSTG, ASVS, API Top 10, CWE Top 25), ZAP naming, and the licence and cost status of every tool.
