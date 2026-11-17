# Taxonomy

**Phase:** 2, Content Classification
**Status:** Proposed. Requires your approval before it is used for consolidation.

This taxonomy is **multi-dimensional**. Every document, section and concept (see `concept-register.csv`) gets a value on each dimension below. A document can carry several Domain values. A concept carries one primary Domain value and may carry secondary ones.

The taxonomy is designed to serve two purposes at once:

1. A knowledge base that humans can navigate.
2. A machine-readable rule registry that an orchestrator can query. An example query is "give me every MUST rule in domain SEC-AUTHZ that is deterministic and applies at lifecycle stage VERIFY".

---

## Dimension 1 — Domain

There are 20 top-level domains: the 16 required by the brief plus 4 that the corpus needs. Codes are stable and should be used in rule IDs, for example `SEC-AUTHZ-004`.

| Code | Domain | Sub-domains (code) | In brief? | Corpus coverage* |
|---|---|---|---|---|
| GOV | Engineering principles & governance | GOV-PRIN principles, GOV-AUTH authority/approvals, GOV-EVID evidence & verification model, GOV-VOC vocabularies, GOV-EXC exceptions, GOV-DOD definition of done | Yes ("Engineering principles") | Strong |
| REQ | Requirements engineering | REQ-ELIC elicitation, REQ-SPEC specification, REQ-AC acceptance criteria, REQ-EDGE edge-case discovery, REQ-TRACE traceability | Added (brief Phase 4) | Partial |
| ARC | Architecture & system design | ARC-EVAL evaluation, ARC-ADR decisions, ARC-DIAG diagrams, ARC-DATA data flow, ARC-INT integration | Yes | Moderate |
| SEC | Security & threat modeling | SEC-AUTHN, SEC-AUTHZ, SEC-SESS, SEC-INPUT (injection/XSS/SSRF/upload), SEC-CRYPTO, SEC-SECRETS, SEC-SUPPLY, SEC-LOG, SEC-ERR, SEC-BIZ (business logic), SEC-CLIENT, SEC-CONFIG (headers/CORS/TLS), SEC-TM (threat modeling), SEC-TEST (security testing methodology) | Yes | Strong (audit-oriented) |
| BE | Backend engineering | BE-ERR error handling, BE-JOBS jobs/queues, BE-CACHE caching, BE-INT integrations/webhooks | Yes | Weak (scattered) |
| FE | Frontend engineering | FE-ARCH, FE-STATE, FE-PERF, FE-CLIENTSEC | Yes | Weak |
| API | API engineering | API-DESIGN, API-CONTRACT, API-SEC, API-TEST | Yes | Weak (test-side only) |
| DB | Database engineering | DB-DESIGN, DB-MIGR migrations, DB-PERF, DB-INTEG integrity, DB-SEC access/RLS, DB-BACKUP | Yes | Moderate (audit-side) |
| UX | UX/UI & design systems | UX-HEUR heuristics, UX-DS design system, UX-A11Y accessibility, UX-RESP responsive | Yes | Moderate (D13 only) |
| QA | Testing & quality assurance | QA-STRAT strategy, QA-CASE test cases, QA-RTM traceability, QA-PERM permission testing, QA-NFR, QA-AUTO automation, QA-REL release readiness | Yes | Strong |
| CICD | DevOps & CI/CD | CICD-GATE gates, CICD-STAGE stage placement, CICD-ENF enforcement, CICD-SDLC flow | Yes | Moderate |
| INF | Infrastructure & environments | INF-ENV environments/isolation, INF-HOST hosting, INF-SECRETS secrets management, INF-COST providers & cost | Yes | Moderate (D11 only) |
| REL | Release, deployment & rollback | REL-REC release record, REL-DEPLOY, REL-RB rollback | Added (brief Phase 4) | Partial |
| PERF | Performance & scalability | PERF-BASE baseline/measure, PERF-DB, PERF-FE, PERF-SCALE | Yes | Moderate |
| OBS | Observability, monitoring & incident response | OBS-LOG, OBS-MET metrics/dashboards, OBS-ALERT, OBS-IR incident response | Yes | Weak |
| DOC | Documentation & knowledge management | DOC-STRUCT, DOC-SYNC (docs ↔ implementation), DOC-REG registers/templates | Yes | Moderate |
| AI | AI engineering & agent orchestration | AI-CONDUCT agent rules, AI-INSTR instruction files, AI-SKILL skills, AI-ORCH delegation/orchestration, AI-VERIFY independent verification, AI-LLMSEC LLM/agent security | Yes | Moderate (conduct) / Missing (LLM security) |
| PRIV | Compliance & privacy | PRIV-DATA data classification/handling, PRIV-RET retention, PRIV-TESTDATA, PRIV-REG regulatory | Yes | Weak |
| PLAN | Planning & delivery management | PLAN-WBS work breakdown, PLAN-PRIO prioritization, PLAN-RISK, PLAN-DEP dependencies, PLAN-MS milestones | Added (corpus has it) | Strong (D02) |
| CQ | Code quality & maintainability | CQ-STATIC static analysis, CQ-STYLE, CQ-DEAD dead code/wiring, CQ-DEBT technical debt, CQ-REFACT | Added (split from ARC) | Moderate |

\*Coverage is assessed in `topic-classification.md` §3 and `missing-coverage.md`.

**Assignment rule:** a concept gets the domain whose *owner* would be accountable for enforcing it. For example, "authorization must be server-side" → SEC-AUTHZ, even when it appears inside a QA document.

---

## Dimension 2 — Knowledge type

| Code | Type | Definition | Example |
|---|---|---|---|
| PRIN | Principle | A value statement that guides judgment. It cannot be verified on its own. | "Unused ≠ unnecessary" (C100) |
| RULE | Rule | An imperative that is verifiable at least in principle. | "Never claim tests passed without executing them" (C007) |
| CHK | Checklist | A list of things to inspect or evaluate. | OWASP A01 sub-items (C110) |
| SCH | Schema | A required structure for a record or report. | Finding fields (C053) |
| VOC | Vocabulary | A closed set of allowed values. | Verdicts PASS/FAIL/… (C040) |
| PROC | Process | An ordered procedure. | Bidirectional tracing (C101) |
| DLV | Deliverable | A named output artifact. | `docs/qa/role-permission-matrix.md` |
| REF | Reference | A pointer to an external standard or tool. | WCAG 2.2 AA, Semgrep |
| EX | Example | Illustrative and non-normative. | D13 §5 replacement patterns |

---

## Dimension 3 — Normativity

This follows RFC 2119 / RFC 8174 language, which the canonical KB should adopt.

| Code | Meaning | Source signals |
|---|---|---|
| MUST | Mandatory requirement. A violation is a defect. | "must", "never", "do not", "non-negotiable", "mandatory", "required", "critical rule" |
| SHOULD | Recommended. A deviation requires justification. | "should", "prefer", "recommended", "where practical", "when practical" |
| MAY | Optional. | "consider", "evaluate whether", "where applicable", "optional" |
| INFO | Example or reference. Non-normative. | "examples include", "such as", "these are examples, not mandatory solutions" |

**Caveat:** most source documents are prompts that use imperative mood throughout ("Evaluate:", "Inspect:"). An imperative inside a checklist ("Evaluate CORS") is classified as **MUST-assess**: the control must be *assessed*, not necessarily *implemented*. The canonical KB must keep two things separate:

- **assessment obligations** ("you must check X"), and
- **implementation requirements** ("X must be true of the system").

The corpus almost never states the second kind. See `missing-coverage.md` GAP-SECREQ.

---

## Dimension 4 — Scope (applicability)

| Code | Scope | Definition | Corpus examples |
|---|---|---|---|
| UNI | Universal | Applies to any project regardless of stack. | Evidence rules, approval gates, authorization server-side |
| TECH | Technology-specific | Applies only when a given technology is present. | Supabase RLS / service-role key (D06), PHPStan, Doppler (D11), Grafana stack (D06) |
| PROJ | Project-specific | Facts or decisions about one particular project. | **None found.** The corpus is fully generic. |
| PARAM | Template parameter | A slot the harness must fill. | D04 §9 review path / focus / exclusions |

**Assignment rule:** a concept that names a vendor or tool is TECH, even when it sits inside a "universal" document. Such concepts move into `04-profiles/` or `08-references/tooling-catalog.md`.

---

## Dimension 5 — Lifecycle stage

These are the stages where the knowledge is applied. They map directly onto the orchestrator's pipeline.

| Code | Stage | Corpus sources |
|---|---|---|
| S0-DISC | Discovery / baseline | All 13 |
| S1-REQ | Requirements & acceptance criteria | D02, D07 |
| S2-DES | Architecture & design (incl. threat model, UX spec, API contract, DB design) | D10, D11, D13 (thin) |
| S3-PLAN | Implementation planning & delegation | D02, D04, D05 |
| S4-IMPL | Implementation | D01 §6, D06 §12–13, D08 §5P6, D13 §10 |
| S5-REV | Code review | (gap) |
| S6-VER | Verification (tests, scans, independent verification) | D04, D07, D09, D06 |
| S7-REL | Release & deployment | D10 §14, D11 §4, D07 §12 |
| S8-OPS | Operate, monitor, respond | D06 §10, D10 §13 |
| S9-IMPROVE | Continuous improvement / governance | D05 §13–15 |

---

## Dimension 6 — Consumer role

This is the agent or human role that needs the knowledge, and it drives the context-loading strategy.

| Code | Role |
|---|---|
| R-DISC | Discoverer / inventory agent |
| R-AUD | Auditor (quality, security, UX) |
| R-PLAN | Planner / coordinator |
| R-IMPL | Implementer |
| R-VER | Independent verifier / checker |
| R-REV | Code reviewer |
| R-OPS | Release / operations |
| R-HUMAN | Human approver |

---

## Dimension 7 — Enforceability

This dimension tells us which rules can become deterministic checks.

| Code | Level | Definition | Example |
|---|---|---|---|
| E-DET | Deterministic | A machine can decide pass/fail without judgment. | No secrets in repo (Gitleaks). Every finding has a non-empty `evidence` field. Verdict ∈ allowed vocabulary. |
| E-TOOL | Tool-assisted | A tool produces candidates and a human or agent judges them. | SAST results (C137 forbids reporting from the scanner alone), dead-code candidates (C102). |
| E-STRUCT | Structural | Checkable as presence or shape of artifacts, not correctness. | RTM row exists for every requirement (C202). A release record has a rollback section (C240). |
| E-JUDG | Judgment-only | Requires expert reasoning. | "Is this abstraction necessary?" (C016). UX preference vs problem (C186). |

---

## Cross-dimension rules

1. **Severity ≠ Priority.** Severity is a property of a *finding* (impact × exploitability). Priority is a property of a *task* (severity × dependency × effort × business value). The corpus conflates them. See `conflict-analysis.md` CF-01.
2. **Verdict ≠ Evidence state ≠ Confidence.** These are three orthogonal fields:
   - **Verdict**: does the control pass?
   - **Evidence state**: how far has it been verified?
   - **Confidence**: how sure is the assessor?

   The corpus mixes them across 8 vocabularies. See CF-02.
3. **Assessment obligation ≠ Implementation requirement.** See Dimension 3 caveat.
4. **Playbook ≠ Standard.** A playbook (procedure) references standards by rule ID and does not restate them. This is the main de-duplication mechanism.
