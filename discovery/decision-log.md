# Decision Log

This log records human decisions on the conflicts in `conflict-analysis.md`. Each entry is the input for K013 (classification vocabularies) and the related schemas.

**All 19 conflicts decided on 2026-11-12.**

| CF | Status | Decided | Decided by |
|---|---|---|---|
| CF-01 | **DECIDED** | 2026-11-12 | User |
| CF-02 | **DECIDED** | 2026-11-12 | User |
| CF-03 | **DECIDED** | 2026-11-12 | User |
| CF-04 | **DECIDED** | 2026-11-12 | User |
| CF-05 | **DECIDED** | 2026-11-12 | User |
| CF-06 | **DECIDED** | 2026-11-12 | User |
| CF-07 | **DECIDED** | 2026-11-12 | User |
| CF-08 | **DECIDED** | 2026-11-12 | User |
| CF-09 | **DECIDED** | 2026-11-12 | User |
| CF-10 | **DECIDED** | 2026-11-12 | User |
| CF-11 | **DECIDED** | 2026-11-12 | User |
| CF-12 | **DECIDED** | 2026-11-12 | User |
| CF-13 | **DECIDED** | 2026-11-12 | User |
| CF-14 | **DECIDED** | 2026-11-12 | User |
| CF-15 | **DECIDED** | 2026-11-12 | User |
| CF-16 | **DECIDED** | 2026-11-12 | User |
| CF-17 | **DECIDED** | 2026-11-12 | User |
| CF-18 | **DECIDED** | 2026-11-12 | User |
| CF-19 | **DECIDED** | 2026-11-12 | User |

---

## CF-01 — Priority and severity scales

**D-01a. Severity applies to findings.** It uses 5 levels:
- Critical
- High
- Medium
- Low
- Informational

Use **Informational** for hardening notes and observations that are not defects.

**D-01b. Priority applies to tasks.** It uses **P0–P3** with one universal definition based on urgency and blocking effect. P0 means "must be resolved before anything else ships"; P3 means "opportunistic". The domain-specific P0–P3 wording from the sources is preserved as **examples** of each level:

| Source | Domain of examples |
|---|---|
| D04 | Defects |
| D05 | Framework roadmap |
| D09 | Security |
| D01 | Dead code / wiring |
| D02 | Planning |
| D13 | UX |

**D-01c. Requirements use P0–P3,** the same scale as tasks. D07's Critical / High / Medium / Low maps 1:1:

| D07 label | Canonical |
|---|---|
| Critical | P0 |
| High | P1 |
| Medium | P2 |
| Low | P3 |

**Consequences:**
- D06 §11 "Prioritize findings using Critical … Low" is reinterpreted as a **severity** scale.
- D13 §7's "Priority: Critical … Low" column becomes P0–P3.
- Priority is assigned by judgment, informed by severity. It is not computed mechanically from severity.

**Affects:** K013, K090, K091, K093; CHK-VOCAB-VALID.

---

## CF-02 — Verdict, evidence and confidence vocabularies

**D-02a. Four orthogonal fields.** No single merged status.

| Field | Applies to | Values |
|---|---|---|
| `verdict` | Controls | PASS, FAIL, PARTIAL, NOT_VERIFIED, UNVERIFIABLE, NOT_APPLICABLE |
| `evidence_level` | Controls, requirements, features | Ordered ladder (D-02d) |
| `confidence` | Findings | CONFIRMED, LIKELY, UNVERIFIED, INCONCLUSIVE |
| Domain enums | Specific playbooks | `validation_status` (D04), `disposition` (D01), `provenance` (D11), `control_claim_status` (D09 §6) |

A synonym map normalises legacy terms to these values. Examples:
- UNVERIFIED (D08) → NOT_VERIFIED
- NOT TESTED (D09) → NOT_VERIFIED
- N/A → NOT_APPLICABLE

**D-02b. INCONCLUSIVE stays separate** from UNVERIFIED.
- INCONCLUSIVE: a test ran, but the result is ambiguous.
- UNVERIFIED: no test has run yet.

INCONCLUSIVE appears in `confidence` and in the test-result enum.

**D-02c. UNVERIFIABLE stays separate** from NOT_VERIFIED.
- UNVERIFIABLE: cannot be verified with the available access or evidence. This triggers an access or escalation request.
- NOT_VERIFIED: verification is still pending work.

UNVERIFIABLE appears in `verdict`, and D04's `validation_status` keeps it as well.

**D-02d. The evidence level is a strictly ordered ladder:**

```
DOCUMENTED < CONFIGURED < IMPLEMENTED_IN_CODE < VERIFIED_LOCAL < VERIFIED_TEST < VERIFIED_STAGING < VERIFIED_PRODUCTION
```

Gates can express minimum levels, for example "requires ≥ VERIFIED_TEST".

**Open dependency:** CF-19 still has to decide who may attest VERIFIED_PRODUCTION.

**Consequences:**
- CHK-EVIDENCE-REQUIRED applies to `verdict = PASS` and `confidence = CONFIRMED`.
- An evidence level of VERIFIED_* or higher requires a referenced evidence artefact.

**Affects:** K012, K013, K090, K095; CHK-VOCAB-VALID, CHK-EVIDENCE-REQUIRED, CHK-NA-JUSTIFIED.

---

## CF-03 — Status lifecycles

**D-03a. Three separate state machines.**

| State machine | Tracks | Values |
|---|---|---|
| Work status | Progress only | See D-03b |
| `evidence_level` | How far something has been verified | Decided in D-02d |
| Test result | Outcome of one test run | Not run, Passed, Failed, Blocked, Inconclusive |

This implements the D06 §11 rule (C292). Coverage views from D05 §9 and D11 §12 ("implemented and tested", "partially implemented" and similar) are *derived* from these fields. They are not stored.

**D-03b. Work status uses 9 values,** taken from D02 §10 plus Not applicable from D06:

```
Not started → Ready → In progress → In review → Implemented-unverified → Verified → Done
Blocked (any time) · Not applicable
```

- **Ready:** the dependencies are met and the acceptance criteria are defined.
- **Done:** the item is Verified **and** accepted by the approver.

**D-03c. "In review" is mandatory for every code change.** A separate reviewer, never the author, must review the change before it can reach Verified. This enforces maker/checker separation (C266, GAP-IV).

**Consequences:**
- **K024 (code review) moves from a W2b gap to a hard prerequisite for implementation.** Without a review standard, this gate cannot be applied.
- A new check is added, **CHK-REVIEWER-NOT-AUTHOR** (E-DET): the reviewer session or identity must differ from the author's.

**Affects:** K013, K014 (Definition of Done), K022, K024, K091; CHK-VOCAB-VALID, CHK-VERIFIER-INDEPENDENT.

---

## CF-05 — Complexity and effort

**D-05. Two separate fields:**

| Field | Values | Meaning |
|---|---|---|
| `complexity` | Low, Medium, High | Risk and difficulty |
| `effort` | S, M, L, XL | Size |

There are **no time units**, in line with D02 §9 "do not invent deadlines".

Legacy mapping:
- D09 S / M / L and D03 Small / Medium / Large → `effort`.
- D04 and D13 Low / Medium / High → `complexity`.

**Affects:** K013, K091.

---

## CF-04 — Control-assessment table

**D-04. The table has 7 columns:**

```
| # | Rule ID | Control | Verdict | Evidence level | Evidence | Description |
```

- `Verdict` uses the D-02a values.
- `Evidence level` uses the D-02d ladder.
- D12's merged "Verdict and Evidence" cell is split into two columns.
- D06 and D08 tables convert by adding Rule ID and Evidence level.

**Affects:** K095, K099.

---

## CF-06 — Agent instruction files

**D-06. The harness generates two first-class files from the KB:**
- `AGENTS.md`: canonical and tool-neutral.
- `CLAUDE.md`: thin adapter derived from `AGENTS.md`.

Both are generated and never hand-edited.

`.github/copilot-instructions.md` and `.cursor/rules/` are **not** generated for now. Adding one later only needs a new adapter template, with no change to KB content.

**Affects:** K053, K000; W5 roadmap item ("generated agent adapters") is now scoped to these two files.

---

## CF-07 — Skill definition schema

**D-07. The skill schema has 15 fields:** the union of the D05 and D10 schemas, plus three fields for inputs, outputs and dependencies.

| # | Field | Origin |
|---|---|---|
| 1 | Purpose | D05 + D10 |
| 2 | When to use | D10 |
| 3 | Required context | D05 + D10 |
| 4 | Inspection procedure | D05 + D10 |
| 5 | Required evidence | D05 |
| 6 | Applicable standards | D05 + D10 |
| 7 | Allowed actions | D05 |
| 8 | Prohibited actions | D05 |
| 9 | Execution steps | D10 |
| 10 | Validation requirements | D10 |
| 11 | Expected report format / deliverables | D05 + D10 |
| 12 | Acceptance criteria | D05 + D10 |
| 13 | `inputs` | New |
| 14 | `outputs` (schema IDs) | New |
| 15 | `depends_on` (rule IDs) | New |

**Affects:** K096, K081 (the playbook skeleton aligns with this schema).

---

## CF-08 — Default output layout for target projects

**D-08.** Playbooks write under `docs/`, using lower-kebab file names and one home per artifact type. **An existing repository's conventions always override this default.**

```
docs/
  engineering/   discovery report, inventory, standards adoption record, implementation plan
  architecture/  blueprint, diagrams/, decisions/ (ADRs)
  security/      audit, owasp-mapping, controls, remediation-plan, wstg/ (matrix + numbered reports)
  qa/            strategy, traceability, test cases, permission matrix, journeys, release-readiness
  reviews/       review-validation, dead-code investigation, ux-audit
  registers/     findings, tasks, risks, dependencies, tech-debt, decisions-log
```

**Single homes for artifacts that were previously duplicated:**

| Artifact | Canonical home | Replaces |
|---|---|---|
| Security test plan | `docs/security/security-test-plan.md` | D07's `docs/qa/` copy, which now links here; D09 matrix → `docs/security/wstg/` |
| Implementation plan | `docs/engineering/implementation-plan.md` | D06, D02 and D11 variants |
| Remediation plan | `docs/security/remediation-plan.md` | D08 and D09 variants |
| Decisions | `docs/architecture/decisions/` | Individual ADRs |
| Decisions index | `docs/registers/decisions-log.md` | Index only |

**Path changes:**
- D09's root-level `security/wstg-audit/` moves under `docs/security/wstg/`.
- UPPER-KEBAB and UPPER_SNAKE file names are retired in favour of lower-kebab.

**Affects:** K051, K017, all playbooks K070–K080.

---

## CF-09 — Single-source-of-truth ownership

**D-09. K017 holds an SSOT registry.** Each type of information has exactly one owner artifact. Every other artifact links to the owner instead of restating its content.

| Information type | Owner |
|---|---|
| Reusable engineering standards, rules, vocabularies, schemas | KB (`kb/`) |
| Project architecture, diagrams, ADRs | `docs/architecture/` (D-08) |
| Work status, tasks | Task register / backlog (`docs/registers/`) |
| Findings | Findings register (`docs/registers/`) |
| Requirements and traceability | `docs/qa/` traceability + requirement records |
| Approvals | Harness approval-gate objects (D-11) |

The SSOT claims in D05 §1, D06 §2, D10 §11 and D11 §14 each become ownership of **one** row in this table, not of everything.

**Affects:** K017, K051.

---

## CF-10 — What read-only phases permit

**D-10. Read-only phases follow a three-tier model.**

| Tier | Actions | Condition |
|---|---|---|
| **Allowed** | Read files; run non-mutating commands; run existing test suites and analysers that are already installed locally. Output goes only to a scratch area. | Always, in read-only phases |
| **Needs environment authorization** | Dynamic tests (e.g. DAST, curl probes) against local or staging environments. Follows D09 §5: test accounts, synthetic data, no flooding, reproducible evidence. | The user has explicitly authorized that specific environment |
| **Forbidden** | Installing packages or tools; modifying tracked files or configuration; any write to shared or production systems | Never in read-only phases |

**Consequences:**
- D03 §7, D06 §15 and D10 §18 ("do not install tools") are fully preserved.
- D12's "executed tests" evidence is permitted.
- D09 §5 dynamic testing is permitted only in the authorized tier.

**Affects:** K011, K073, K070; new check **CHK-READONLY-NO-WRITES** (E-DET): no tracked-file diff and no package-manifest change after a read-only phase.

---

## CF-11 — Approval gate

**D-11. The harness owns the approval gate.**

- **No playbook self-authorizes.** That includes D01, D08 Phase 6 and D13 Phase 7.
- **There is one approval object** with these fields:

```yaml
approval:
  id: APR-NNN
  approver: <human identity>
  scope: [TASK-IDs]          # explicit list; no wildcards
  granted_at: <timestamp>
  expires_at: <timestamp>
  conditions: <optional>
```

- Implementation is a separate harness stage. It consumes only tasks inside an active, unexpired approval.
- **Deleting or removing functionality always requires task-level approval that names the specific items** (files, functions, endpoints, DB objects). Approval of a broader scope does not cover deletion. This replaces the D01 §8 wording "After reviewing the findings, proceed".
- D04 and D09 stay as analysis-only playbooks and never request implementation.

**Affects:** K011, K091, K074, K080; checks CHK-APPROVAL-REF (now also checks expiry) and new **CHK-DELETION-NAMED-APPROVAL** (E-DET): removed symbols or files must be listed in an approved task.

---

## CF-12 — Supported modes

**D-12. The harness supports three modes:**

| Mode | Meaning |
|---|---|
| `brownfield-audit` | Assess an existing system; no implementation |
| `brownfield-feature` | Add or change features in an existing system |
| `greenfield` | Build a new system from requirements |

Every playbook declares its supported modes in front-matter (`modes:`). D06 §1's "existing project only" becomes a mode restriction on K080. It is no longer a global rule.

**Consequence: greenfield depends on documents that are currently gaps.** These gap documents move up in priority:

| ID | Topic |
|---|---|
| K020 | Requirements |
| K021 | Acceptance criteria and edge cases |
| K023 | ADRs |
| K039 | Threat modeling |
| K040 | API contracts |
| GAP-STORY | User stories (to be housed in K020) |

Greenfield mode is **not runnable** until these documents are approved.

**Affects:** K001 / K097 (front-matter `modes`), all playbooks, roadmap W2b and W4 ordering.

---

## CF-13 — When code may be called dead

**D-13. Precedence rule confirmed.**
- Dead-code tooling output produces **candidates only**. It never blocks a pipeline (CHK-DEAD-CANDIDATES).
- A disposition (DEAD, OBSOLETE, MISSING_UI, and so on) requires the D01 §3 forward/reverse tracing method and the D04 §3 indirect-reference checks.
- The dead-code bullets in D03 §4, D06 §5 and D10 §3 defer to K074.

**Affects:** K031, K074.

---

## CF-14 — Technology profiles

**D-14. The first profile to build is GitHub Actions** (CI platform: workflow hardening, required checks, secret scoping, no automatic production deploy).

**Deferred, but source content preserved:**

| Item | Status |
|---|---|
| Supabase / PostgreSQL profile (K060) | Content from D06 §6 and D09 §2 is kept verbatim in the consolidation backlog, but K060 is **not built in W2**. |
| CHK-RLS-ENABLED, CHK-SECDEF-INVENTORY, CHK-SERVICE-KEY-CLIENT | Deferred with K060 |
| Node/TS, PHP/Composer, Doppler and Grafana profiles | Not scheduled |

Universal standards name only capabilities. Tool and vendor names live in profiles and K111.

**Affects:**
- New profile K062 `github-actions.md`.
- K060 moves from W2 to "deferred".
- K048, K111.
- Checks gated on the GitHub Actions profile: CHK-NO-PROD-AUTODEPLOY, CHK-CI-LOCAL-PARITY, and a new **CHK-GHA-PINNED-ACTIONS** (actions pinned to a commit SHA).

---

## CF-15 — Code-quality tooling default

**D-15. A SonarQube server (self-hosted) or SonarQube Cloud, with quality gates, is part of the default setup** (D06 §5). SonarQube for IDE (D03 §7) stays optional for developers.

**Tension recorded, not overridden.** This choice departs from two source rules:
- D05 §2.6, minimal infrastructure;
- C017, prefer free tools and disclose cost.

To stay consistent with C017, K111 must state the edition, licence and cost of the chosen SonarQube option (verified online, OUT-16) before adoption. Linters, type checks and SAST in CI remain required alongside it.

**Affects:** K031, K048, K111; new check **CHK-SONAR-GATE** (E-DET: the quality gate passes on new code).

---

## CF-16 — Regression-test obligation

**D-16. Every bug fix MUST include a regression test** that fails before the fix and passes after it.

- Exceptions only via a recorded waiver (K015) with justification and expiry.
- This upgrades D10 §9 from SHOULD ("when practical") to MUST. The upgrade is an explicit decision, as consolidation rule 4 requires.

**Affects:** K045, K014 (Definition of Done), K091; new check **CHK-FIX-HAS-REGRESSION-TEST** (E-STRUCT: tasks of type bugfix reference a new or changed test, or a waiver ID).

---

## CF-17 — External standard versions

**D-17. Pin the latest editions, after online validation.**

| Standard | Target version | Validation still required |
|---|---|---|
| OWASP Top 10 | 2025 | Category names and order (OUT-01) |
| OWASP ASVS | 5.0 | Chapter and requirement IDs (OUT-04) |
| OWASP API Security Top 10 | 2023 | Confirm still latest (OUT-05) |
| OWASP WSTG | Current stable release | Confirm whether v4.2 is still the latest stable (OUT-02) |
| CVSS | 4.0 | — |
| WCAG | 2.2 AA | — |
| CWE Top 25 | Latest published year | Year (OUT-06) |

Every entry in K110 carries a `verified_on` date. **No playbook may cite an unversioned standard** (CHK-KB-VERSIONS-PINNED).

**Affects:** K110, K032–K038, K044, K072, K073.

---

## CF-18 — Default sequencing

**D-18. Sequencing is dependency-driven.**
- Roadmaps are ordered by critical path (D02 §4).
- Ties are broken in this order: **security P0 → test baseline → CI gates → everything else.** This follows D05 principle 9, "Test before refactoring".
- D10 §15's 12-phase list becomes an INFO example, not a mandated order.

**Affects:** K022, K080.

---

## CF-19 — Who may produce production evidence

**D-19. VERIFIED_PRODUCTION evidence may come from exactly two sources:**
1. **Read-only telemetry or health checks** that the harness is explicitly authorized to query: monitoring APIs, health endpoints, logs.
2. **Attestation by an authorized human**, recorded with identity and timestamp.

Agents never write to, deploy to, or reconfigure production to obtain evidence.

**Affects:** K011, K012, K026; new check **CHK-PROD-EVIDENCE-SOURCE** (E-DET: a VERIFIED_PRODUCTION entry must reference a telemetry query ID or a human attestation ID).

---

## Net changes from decisions

| Change | Count / items |
|---|---|
| New checks | 9: CHK-REVIEWER-NOT-AUTHOR, CHK-READONLY-NO-WRITES, CHK-DELETION-NAMED-APPROVAL, CHK-GHA-PINNED-ACTIONS, CHK-SONAR-GATE, CHK-FIX-HAS-REGRESSION-TEST, CHK-PROD-EVIDENCE-SOURCE, plus CHK-APPROVAL-REF extended for expiry |
| Check catalog total | 43 + 7 new − 3 deferred (Supabase) = 47; after revised D-15 removed CHK-SONAR-GATE, **46 active candidates** |
| New canonical artifact | K062 `04-profiles/github-actions.md` → **72 artifacts** |
| Deferred artifact | K060 Supabase / PostgreSQL profile |
| Priority changes | K024 code review becomes an implementation prerequisite (D-03c); greenfield gap docs rise in priority (D-12) |

---

## P5 — KB location

**D-P5. The canonical KB lives in `kb/` at the root of `GLOBAL_ENGINEERING_HARNESS`,** next to the source files and `discovery/`. It uses the tree from `knowledge-architecture.md` §2.

The original 13 source files stay where they are until W8, when they move unchanged to `archive/sources/`.

---

## Validation results applied to decisions (2026-11-12)

Full detail: `outdated-content.md` §6.

**D-17 pinned versions.** Every entry below has `verified_on: 2026-11-12`.

| Standard | Pinned version |
|---|---|
| OWASP Top 10 | 2025 |
| OWASP ASVS | 5.0.0 |
| OWASP API Security Top 10 | 2023 |
| OWASP WSTG | v4.2 (v5.0 still in development) |
| CVSS | 4.0 |
| WCAG | 2.2 AA |
| CWE Top 25 | 2025 |

Additional reference changes:
- **OWASP Secure Coding Practices is archived.** Replace it with the **OWASP Developer Guide**.
- **Rename "OWASP ZAP" to "ZAP"** everywhere.
- **AI security sources for K054:** OWASP Top 10 for Agentic Applications 2026, OWASP Top 10 for LLM Applications (2026 edition announced; official pages conflict), and the Agent Control Standard.

**Impact on D-15 (SonarQube default). This needs your attention.** PR-level quality gates are confirmed only in paid editions:
- SonarQube Server Developer edition or higher;
- SonarQube Cloud Team, from $34/month.

The free Community Build does not list branch or PR analysis. So CHK-SONAR-GATE ("quality gate passes on new code" in PRs) carries a **recurring cost**, unless the SonarQube Cloud Free tier turns out to include PR analysis (not confirmed). Under C017, this cost must be accepted explicitly.

**Still open:** OUT-10 (choice of Secure SDLC framework).

---

## D-15 (revised 2026-11-12) — Code-quality tooling: free tools only

**This supersedes the original D-15.** The SonarQube server default is withdrawn, because PR-level quality gates need a paid edition (OUT-16) and C017 says to prefer free tools.

**Default toolchain** (free / open source):

| Capability | Default tool | Notes |
|---|---|---|
| Lint, format, type-check | Language linters, formatters and type checkers from the stack profile | Run in CI and locally (C232) |
| SAST | Semgrep CE | Record the Semgrep Rules License restriction (internal, non-competing, non-SaaS) in K111. Use is fine for internal CI. |
| Secrets | Gitleaks | gitleaks-action needs a free licence key for organisation accounts |
| Dependencies | Dependabot plus the stack's native audit (npm audit, Composer Audit, …) | — |
| DAST | ZAP | Authorized environments only (D-10) |
| CodeQL | **Public repositories only** | Private repositories need paid GitHub Code Security, so it is not a default there |

**How the quality gate works without SonarQube.** The gate is enforced through baseline-diff checks: no *new* violations versus the main branch. It uses these existing checks:
- CHK-LINT-FORMAT-TYPES
- CHK-SAST-NEW
- CHK-SUPPRESSION-WAIVER
- CHK-DEPS-VULN
- CHK-SECRETS-TREE

**Optional, not part of any gate:**
- SonarQube Community Build (main branch only)
- SonarQube for IDE

Duplication and complexity metrics are a gap in this toolchain. Covering them with free tools is left to the stack profiles.

**Check catalog:** CHK-SONAR-GATE is **removed**. There are now **46 active candidate checks.**

**Affects:** K031, K048, K111, K062.

---

## Review decisions R1–R12 (accepted 2026-11-12)

Source: `discovery/w1-w3-independent-review.md` §2. The user accepted all recommendations.

| ID | From | Decision |
|---|---|---|
| D-20 | R1 | Framework bootstrap (K080) ends at Stage C: K091 tasks plus an approval request. Stages D–H become guidance for the harness implementation stage, which runs them under an approval. |
| D-21 | R2 | Output-artifact exemption. During read-only phases, a playbook may create or update **only the output files it declares** (under `docs/`, including `docs/registers/`). Every other read-only restriction still applies. |
| D-22 | R3 | Tasks of type AUDIT are read-only and need no `approval_id`. |
| D-23 | R4 | verdict PASS requires evidence_level ≥ IMPLEMENTED_IN_CODE **and** at least one verification evidence kind: test_run, command_output, runtime, telemetry or human_attestation. Code-only evidence never supports PASS. |
| D-24 | R5 | Waivers apply to MUST rules only. Deviating from a SHOULD rule needs a recorded justification, not a waiver. The waiver fields not found in the sources (scope, justification, risk accepted, review date) are origin `new`. |
| D-25 | R6 | A rule is a **requirement** only where a source states it as a property or principle. Items that appear only in "Consider / Evaluate / Inspect" lists are **assessments** ("Assess …" / "Verify …"). Promoting a specific item to a requirement needs a later decision. Candidates are recorded in K032. |
| D-26 | R7 | Coverage is never proof of correctness (D06 §7). No rule forbids coverage as a pass criterion. Coverage expectations remain an open gap (D10 §9). |
| D-27 | R8 | Logs **never** contain passwords, tokens, secrets or personal data. This is MUST by decision, upgraded from D10's "Avoid". Its only home is SEC-LOG-001; other rules cite it. |
| D-28 | R9 | The K062 toolchain is SHOULD. Existing equivalent tooling satisfies it. CodeQL is optional and available only on public repositories. |
| D-29 | R10 | The OWASP Developer Guide is pinned by access date (2026-11-12). This is an explicit exception to D-17, because the guide has no version numbers. |
| D-30 | R11 | A plain, unqualified imperative in a source is MUST. Wording such as "should", "prefer", "where practical", "consider" or "when practical" marks a SHOULD. GOV-PRIN-015 and GOV-SSOT-004 become MUST. |
| D-31 | R12 | Denial-of-service and load-flooding tests are allowed only with explicit authorization specific to that environment and test (D09 §1.8). This is a conditional ban, not an absolute one. |

---

## D-32 — W1 governance approval (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w1-approval-pack.md` · **Decision:** approve everything in the pack, with no changes and no exceptions.

| Item | Result |
|---|---|
| All 70 W1 rules in K010, K011, K012, K013, K015, K016, K017 (47 source, 20 decision, 3 new) | `Status: approved` |
| GOV-EXC-002, GOV-EXC-005, GOV-EXC-006 (origin new) | Approved; the approver is named in each rule's Note |
| K013 severity definitions (Critical … Informational) | Approved as worded |
| K013 universal P0–P3 priority wording | Approved as worded |
| `task_type` values: FEATURE, BUGFIX, SECURITY_FIX, REFACTOR, REMOVAL, DOCS, AUDIT, CHORE | Approved |

**Not covered:** the W1 documents' own front-matter status stays `draft` (only their rules and the listed wording were reviewed); the W1 schemas K088–K099; CICD-GHA-004 and the K110 mapping (W2); OUT-10.

**Consequence:** the seven `kb/01-governance/*.md` files and `kb/00-meta/README.md` are now the source of truth. `gen_w1_docs.py` no longer overwrites them (`FROZEN`, see `kb/tools/build/README.md`).

---

## D-33 — W2 standards approval (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w2-approval-pack.md` · **Decision:** approve everything in the pack; verify the three open K110 rows (Q1–Q3) and apply the verified answers.

| Item | Result |
|---|---|
| All 84 W2 rules in K025, K032–K038, K045, K062 (75 source, 8 decision, 1 new) | `Status: approved` |
| CICD-GHA-004 (origin new: least-privilege workflow token permissions) | Approved; approver named in its Note |
| CICD-GHA-002 mechanism example (GitHub environment with required reviewers) | Approved as an example, not the only allowed mechanism |
| K110 rule → standard mapping | Approved, with Q1–Q3 resolved as below |

**Q1–Q3 verification.** Checked on 2026-11-17 against the "List of Mapped CWEs" on the official Top 10:2025 pages (top10.owasp.org/2025: A02, A03, A04, A06, A07).

| Q | Rule | Was | Now | Evidence |
|---|---|---|---|---|
| Q1 | SEC-INPUT-004 | A05, A08 (review: A06?) | A05, A06, A08 | CWE-434 Unrestricted Upload is mapped to A06 Insecure Design |
| Q2 | SEC-CLIENT-001 | A05 (review: A02/A06 for clickjacking) | A05; A06 for clickjacking | CWE-1021 is mapped to A06, not A02 |
| Q3 | SEC-SECRETS-001…002 | A04, A02 (review: A03?) | A07, A04, A02; A03 related | CWE-798 and CWE-259 → A07; CWE-321 → A04; CWE-260 and CWE-547 → A02. A03 maps no secrets CWE; its prevention guidance says "not checking in secrets". |

**Not covered:** document front-matter status (stays `draft`); OUT-10; W3 playbooks.

**Consequence:** every file `gen_w2_docs.py` writes is now frozen (`FROZEN_ALL`, see `kb/tools/build/README.md`).

---

## D-34 — W2b gap documents approval (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w2b-approval-pack.md` · **Decision:** approve everything in the pack, with no changes and no exceptions.

| Item | Result |
|---|---|
| K014 Definition of Done: GOV-DOD-001 … 006 | Approved |
| K024 Code review: CQ-REVIEW-001 … 008 | Approved, including the 400-line default (CQ-REVIEW-005) and separate-session agent reviewers (CQ-REVIEW-007) |
| K039 Threat modeling: SEC-TM-001 … 008 | Approved, including "mitigated only after a passing test" (SEC-TM-005) and the default path `docs/security/threat-model.md` |
| K054 AI/LLM and agent security: AI-LLMSEC-001 … 013 | Approved, including default denial of secret files (AI-LLMSEC-003) and mandatory run limits (AI-LLMSEC-009) |
| X1: K110 pins OWASP Top 10 for LLM Applications **2026** and lists Agentic Applications 2026 | Approved. Resolves OUT-17a. The agentic entry titles stay flagged for re-check against the official PDF. |
| X2: K032 index row for K039 | Approved |

All 35 rules are `origin: new`; each names the approver in its Note.

**Not covered:** document front-matter status (stays `draft`); the open items in the W2b execution log (task.schema `dod` field, K017 entry for the threat model, K053 handoff schema).

---

## D-35 — W4 batch 1 approval (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w4-batch1-approval-pack.md` · **Decision:** approve everything in the pack, with no changes and no exceptions.

| Item | Result |
|---|---|
| K053 Agent conduct and orchestration: AI-CONDUCT-001…003, AI-INSTR-001…002, AI-SKILL-001…003, AI-ORCH-001…007 | Approved. AI-ORCH-001 keeps origin *source*. |
| K022 Planning and work breakdown: PLAN-001…011 | Approved; PLAN-003 is the rule home for D-18 |
| K031 Code quality: CQ-QUAL-001…006, CQ-DEAD-001…005 | Approved |
| K048 CI/CD and automation: CICD-PIPE-001…009 | Approved, including the D-30 MUST grades of CICD-PIPE-003, -007, -009 |
| K026 Release, deployment and rollback: REL-DEPLOY-001…006 | Approved; the release record (REL-DEPLOY-002) stays SHOULD |
| K111 Tooling catalog (reference, no rules) | Approved as written; unverified licences stay marked "not verified" |

Eight rules are `origin: new` (AI-ORCH-003…006, CICD-PIPE-006, REL-DEPLOY-004…006); each names the approver in its Note. 41 are source, 3 decision.

**Not covered:** document front-matter status (stays `draft`); the five follow-up edits to approved documents listed in the pack (K062, K077, K054, K000, K071), which need their own decision.

---

## D-36 — W4 batch 2 approval (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w4-batch2-approval-pack.md` · **Decision:** approve everything in the pack, with no changes and no exceptions.

| Item | Result |
|---|---|
| K020 REQ-ENG-001…008, K021 REQ-AC-001…006, K023 ARC-ADR-001…005 | Approved |
| K030 ARC-DES-001…010, K049 INF-ENV-001…003, K052 INF-COST-001…004 | Approved |
| K040 API-ENG-001…004, K055 BE-ENG-001…005, K041 DB-ENG-001…003 | Approved |
| K043 UX-UI-001…009 and UX-DS-001…002, K044 UX-A11Y-001…003, K042 FE-ENG-001 | Approved |
| K046 PERF-ENG-001…007, K047 OBS-MON-001…008, K050 PRIV-DATA-001…006 | Approved |
| K051 DOC-ENG-001…006, K061 GOV-PROF-001…004 | Approved, including GOV-PROF-004 as reworded in review (vendor names allowed only as non-binding examples) |
| `discovery/concept-dispositions.csv` (10 concepts to non-rule homes, 2 deferred) | Approved |

94 rules in total: 62 source, 3 decision, 29 new. Each origin-new rule names the approver in its Note.

**Consequence:** all 335 KB rules are approved. All 207 source concepts are accounted for: 197 in rules, 10 dispositioned. **W4 exit criterion met.**

**Not covered:** document front-matter status (stays `draft`); the follow-up edits to approved documents listed in the W4 batch 1 and batch 2 packs (11 in total), which need their own decision.

---

## D-37 — Follow-up edits to approved documents (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** the follow-up lists in `w4-batch1-approval-pack.md` and `w4-batch2-approval-pack.md` · **Decision:** apply them.

| # | Edit | Result |
|---|---|---|
| 1 | K054 AI-LLMSEC-007 Note | Points to AI-ORCH-001 (K053) instead of "K053 (planned)" |
| 2 | K000 context loading | Step 2 also loads the assignment record (AI-ORCH-005) |
| 3 | K071 engineering-audit | Tool list replaced by a pointer to the tooling catalog (K111) |
| 4 | K032 index row for K050 | "planned" → written, gaps in K050 |
| 5 | SEC-BASE-014 | "K040 will reference this rule" → "references". No change in obligation. |
| 6 | K062 GitHub Actions profile | Purpose updated (K048 written, follows K061); new **Implements** table mapping each CICD-GHA rule to the universal rule it implements; K061 section table (architecture, coding and performance NOT_APPLICABLE; compatibility open) |
| 7 | K077 project-planning playbook | Steps 1–10 cite PLAN-001…011, REQ-ENG-001…004 and AI-ORCH-001/002/007 instead of paraphrasing D02; 19 rules added to its governing table and skill block |
| 8 | K078 architecture-blueprint playbook | Steps 2–9 cite ARC-DES, CICD-PIPE, REL-DEPLOY, INF-ENV, INF-COST and SEC-TM-001; 18 rules added |
| 9 | K079 ux-audit playbook | Accessibility, responsive, component and findings steps cite UX-A11Y-001, UX-UI-003/005/007, UX-DS-002; question lists stay (UX-UI-002 places them here); 14 rules added |
| 10 | requirement.schema.json (K093) | Optional acceptance-criterion `status` (proposed/approved) with `approved_by` required when approved (REQ-AC-005), and `change_history` entries with date, change, reason, approver (REQ-ENG-008). Three new fixtures. |
| 11 | K013 `adr_status` vocabulary | **Deferred** as proposed: added together with K098 (ADR template) in W7 |

**Consequences:** the four edited playbooks are frozen in `gen_w3_playbooks.py` (see `kb/tools/build/README.md`). The schema and fixture changes were made in the generators, so a full rebuild reproduces `kb/` exactly. Fixture validation (CHK-KB-SCHEMA-SAMPLES) was not run: `jsonschema` is not installed in this environment.

---

## D-38 — W5 agent adapter design (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** W5 part 1 in `consolidation-plan.md` · **Decision:** approve the adapter design as built.

| Item | Result |
|---|---|
| `AGENTS.md` content (`kb/tools/adapters/manifest.json`) | Approved: K000 loading steps, playbook index, and the approved rules of K010, K011, K053 **and K054 Part A (AI-LLMSEC-001…010)**. The K054 addition extends knowledge-architecture §7, which named only K010, K011 and K053. |
| `CLAUDE.md` | Approved as a thin adapter that imports `AGENTS.md` (`@AGENTS.md`), per D-06 |
| Merge rule | Approved: generated content lives between BEGIN/END markers; content outside them is never changed; a file without markers gets the block appended. Settles the open Note of AI-INSTR-002. |
| CHK-KB-ADAPTERS | Approved as a blocking check |

**Not covered:** K080's stale greenfield statement (needs its own decision); the §6.2 harness-output checks.

---

## D-39 — W6 pilot follow-ups (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w6-followups-approval-pack.md` (from `w6-pilot-report.md` §7) · **Decision:** approve everything, with no changes.

| # | Change | Result |
|---|---|---|
| A1 | GOV-AUTH-001: read-only phases may run the project's own defined tooling (wrapper scripts, container images) and write declared outputs to the project's owner artifact; GOV-AUTH-002: installing tools excludes that tooling | Applied; both rules stay approved, with an amendment Note |
| P1 | All 11 playbooks write to the project's owner register when one exists | Applied |
| P2 | DOC-ENG-007 (origin new): one JSON file per record, named by ID, for harness-created registers | Approved |
| P3, P4, P9 | K075: in-place validation of reviewed records; reuse of a same-revision discovery report; only control rows tied to findings re-checked | Applied |
| P5 | CHK-KB-PLAYBOOK-CONSISTENCY (blocking), plus the fixes it forced in K072, K073, K075, K078, K080 | Applied |
| P6 | Covered by A1 | — |
| P7 | K071: ASVS and WSTG references for security findings, from K110 | Applied |
| P8 | Scope Notes on AI-ORCH-001 and AI-LLMSEC-008 (rule text unchanged) | Applied |
| P10 | CHK-MIGRATION-REVERSIBLE accepts a central rollback record, excludes non-migrations, report-only until re-piloted | Applied |
| P11 | K080: greenfield mode is runnable | Applied: **greenfield mode is now enabled** |

**Consequence:** `dist/adapters` regenerated (GOV-AUTH-001/002 and K080's "when to use" appear in AGENTS.md). Playbook edits live in `gen_w3_playbooks.py` for unfrozen playbooks and in `kb/` for the four frozen ones; a full rebuild reproduces `kb/`.

---

## D-40 — W7 batch 1 (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w7-batch1-approval-pack.md` · **Decision:** approve everything proposed.

| Item | Result |
|---|---|
| K027 Incident response: OBS-IR-001…006 (origin new) | Approved; approver named in each Note. C224 is now mapped to rules. |
| K098 ADR template; `adr_status` vocabulary (PROPOSED, ACCEPTED, REJECTED, SUPERSEDED, DEPRECATED) | Approved; generated into `vocabularies.json` and `common.defs`, documented in K013 |
| K100 Check catalog | Approved |
| Modes | **Blocking:** CHK-SCHEMA-VALID, CHK-VOCAB-VALID, CHK-EVIDENCE-REQUIRED, CHK-NA-JUSTIFIED, CHK-TASK-COMPLETE, CHK-FINDING-DISPOSITION, CHK-NO-SECRETS-IN-OUTPUTS (`check_outputs.py --strict`). **Follow the project's CI:** CHK-LINT-FORMAT-TYPES, CHK-BUILD, CHK-TESTS-CRITICAL. All other checks stay report-only with the conditions in K100. CHK-KB-SCHEMA-SAMPLES was already blocking where jsonschema is installed (K100 corrected). |
| WVR-001 | Granted: Gitleaks false positive at `kb/tools/build/gen_w3_playbooks.py:generic-api-key:634`; expires 2027-05-17, review 2027-02-17. Suppression in `.gitleaksignore` references it. **First use of the exceptions process (W7 exit criterion met).** |
| GOV-EXC-005 | Clarifying Note: a verified false positive is not an exposure; suppressing it needs a waiver under GOV-EXC-002 |
| Gap register | Assessment accepted (15 closed, 9 partly open, 5 open). **Which gaps to fill next: not yet chosen.** |

---

## D-41 — W7 batch 2: technical debt, supply chain, dependency updates (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `w7-batch2-approval-pack.md` · **Decision:** fill GAP-DEBT, GAP-SUPPLY and GAP-DEPS (chosen after D-40) and approve all 10 rules, with no changes.

| Rules | Gap | Result |
|---|---|---|
| CQ-DEBT-001…004 (K031) | GAP-DEBT | Approved |
| SEC-SUPPLY-005…008 (K037) | GAP-SUPPLY | Approved |
| SEC-SUPPLY-009 (K037), REL-DEPLOY-007 (K026) | GAP-DEPS | Approved |

All 10 are `origin: new` and name the approver. The KB sets no deadlines, cadences or intervals; projects set them. Gap register: 18 closed, 7 partly open, 4 open (GAP-STORY, GAP-FE, GAP-I18N, GAP-CODE). **No decision yet** on whether to fill or accept the 4 open gaps.

---

## D-42 — Open gaps accepted; W8 archive (2026-11-17)

**Decided by:** Karina Vargas Rios · **Decision:** accept the 4 remaining open gaps as open, and start W8.

| Item | Result |
|---|---|
| GAP-STORY, GAP-FE, GAP-I18N, GAP-CODE | Accepted as open. They stay marked as gaps in K020, K042 and the gap register; GAP-CODE waits for stack profiles (K061). |
| W8 archive | The 13 source prompts moved unchanged to `archive/sources/` (git renames). All 13 match their SHA-256 in `source-map.yaml`, which now also records each `archived_path`. |
| New blocking KB checks | CHK-KB-ARCHIVE-HASHES (archived originals match their hashes) and CHK-KB-RETENTION (sampled unique content still present; it caught 3 items whose patterns no longer matched after D-37, all verified as retained in PLAN-001, PLAN-008 and INF-COST-003, and the patterns updated). |

---

## D-43 — Playbook review against sources signed off (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `playbook-review-pack.md` · **Decision:** the human review of the 12 playbooks against their source prompts (consolidation-plan §8 item 6) is done and signed off.

| Result | Count |
|---|---|
| Source sections reviewed | 205 |
| Kept | 186 |
| Changed | 19 |
| Lost | 0 |
| Playbooks: Accept / Accept with follow-ups / Needs rework | 5 / 7 / 0 |

Defects found during the review: governing-rule rows placed in the wrong table in K071, K077, K078 and K079 (D-37, D-39); stale "planned" and "until … exists" references in K051, K072, K080 and K111. The Changed rows and these defects are in `playbook-review-followups-approval-pack.md`, decided in D-44.

---

## D-44 — Playbook review follow-ups (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `playbook-review-followups-approval-pack.md` · **Decision:** approve every recommended option ("approve all recommended").

| Item | Result |
|---|---|
| A1 Misplaced rule rows | Moved into the Governing rules tables: K071 1, K077 19, K078 18, K079 14 rows. New blocking check **CHK-KB-PLAYBOOK-TABLES** (rule rows only in Governing rules; every table has a separator; table = skill `applicable_standards`). It fails on the pre-fix files and passes now. K081 author rule added. |
| A2 Stale references | DOC-ENG-005 table (K098, K046), K111 (K047), K072 steps 2 and 6 (K050, K111), K080 stage D (`gen_adapters.py`; rules from K010, K011, K053, K054) |
| A3 Skeleton mapping | `required_evidence` → Procedure; `acceptance_criteria` → Completion criteria; `id`, `name`, `depends_on` → front matter. **Clarifies D-07:** `skill.schema.json` has 18 required fields (D-07's 15 plus `id`, `name`, `modes`), and skill `depends_on` lists KB document IDs, not rule IDs as D-07 states. The pack proposed mapping `depends_on` to Governing rules; the skill blocks and CHK-KB-PLAYBOOK-CONSISTENCY use front-matter `depends_on`, so the mapping follows them. |
| B1 Doppler | Option a: D11 §5 checklist restored in K078 step 5 as an INFO example |
| B2 Roadmap order | D11 §12 order restored in K078 step 10 as an INFO example; D-18 stays the rule |
| B3 D01 rules | GOV-PRIN-004 amended ("Before each batch, state what it will change and why"); new **DB-ENG-004 · SHOULD** (migrations only when needed, using existing tool and conventions), `origin: new`. 353 rules, all approved. `dist/adapters` regenerated. |
| B4 Existence is not use | Sentence added to K070 step 3 |
| B5 Finding status | Option a: K016 explains how to read a finding's status and prerequisites from its disposition and tasks; no schema change |
| B6 Partially implemented | `vocabularies.json` synonym: IN_PROGRESS for tasks, PARTIAL for controls |
| B7 Tooling gaps | Research task approved; K111 lists the 8 categories as gaps until candidates are verified |
| B8 Supabase leftovers | Gap register "Profile backlog": K060 waits for Edge Function auth, storage bucket policies, database grants |
| B9 Secure SDLC | Option a: OUT-10 decided, no external framework; K110 states the KB lifecycle layer is the secure SDLC |
| B10 Test before refactoring | Option a: accepted as is (CICD-PIPE rules; REFACTOR Definition of Done) |
| C1–C5 | Confirmed as they are; no KB change |

Full rebuild reproduces `kb/`; `kb_check.py` 18 pass, 0 fail; `check_outputs.py` self-test passes; gitleaks reports no leaks in the tree (the WVR-001 false positive stays at its waived line).

---

## D-45 — K111 tool research results (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** D-44 follow-up B7 research, drafted in `kb/08-references/tooling-catalog.md` · **Decision:** approve the new candidates.

| Category | Candidates (status "Researched", licence verified 2026-11-17) |
|---|---|
| End-to-end testing | Playwright, Cypress, Selenium |
| Performance and load testing | Grafana k6 (AGPL-3.0), Apache JMeter, Locust |
| Accessibility testing | axe-core, Pa11y, Lighthouse |
| Licence auditing | Trivy (licence scanner), ScanCode Toolkit, OSS Review Toolkit |
| Duplication and complexity | jscpd, PMD CPD, Lizard |

Unit and integration test frameworks, code coverage and build validation have no stack-neutral candidate by design; they are chosen in technology profiles (K061) or by the project's build. No tool joins the default toolchain or a gate. B7 is complete.

---

## D-46 — PHP / Composer profile (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `php-profile-approval-pack.md` · **Decision:** approve the K063 profile and all 14 rules, with no changes.

| Item | Result |
|---|---|
| K063 PHP / Composer profile | Written; second technology profile after K062 |
| CQ-PHP-001…002, SEC-PHP-001…010, QA-PHP-001, INF-PHP-001 | Approved, all `origin: new` (367 rules, all approved) |
| K111 | PHP tool licences verified 2026-11-17; Psalm, PHP-CS-Fixer, PHPUnit, Pest, PCOV, Xdebug added |
| Catalog | 75 documents |

Facts verified 2026-11-17: PHP supported branches 8.2–8.5 (php.net), Composer 2.11.2 and `composer audit`, PER Coding Style 3.1 replacing PSR-12, and the PHP manual pages each rule cites. Next useful step: a second pilot on a PHP repository, which can exercise K063 and the report-only checks.

---

## D-47 — Pilot 2 follow-ups (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `pilot-2-report.md`, `pilot-2-followups-approval-pack.md` · **Decision:** approve every recommended option ("approve all recommended").

| Item | Decision |
|---|---|
| A1 | Write a draft implementation-and-verification playbook (K082) for review; its text needs a later approval |
| A2 | Option a: JSON sidecar records under `docs/registers/` that point to the owner-register entry they mirror (`owner_ref`) |
| A3–A11 | Approved as proposed |

Pilot 2 outcome recorded: K071 precision 15 of 16, 0 false positives; 2 of 2 approved tasks reached DONE through independent verification and the user's acceptance; Q2 and Q4 still open. **Implemented 2026-11-17:**

| Item | Done |
|---|---|
| A1 | Draft `discovery/k082-implementation-playbook-draft.md` with 4 open questions; not in `kb/` until its text is approved |
| A2 | DOC-ENG-007 amended (JSON sidecars with `owner_ref`); GOV-SSOT-002 note; `owner_ref` in the finding, task and test-case schemas; new report-only CHK-OWNER-REF with good and bad fixtures |
| A3 | Test cases may link to findings; `run_id` follows `RUN-<date>-<nn>` (K016) and is optional when a `test_run` or `command_output` reference is present; tasks get a `dod` checklist; vocabulary mappings for common project scales |
| A4 | `check_outputs.py` and `kb_check.py` resolve schema `$ref`s without `referencing`; a schema step that cannot run reports FAIL; self-test requires PASS on good fixtures when `jsonschema` is installed. **Side effect found:** two good fixtures had never been schema-valid (the step had never run); fixed |
| A5 | GOV-AUTH-001 amended: suites that start services are dynamic tests; restoring tracked state changed by the project's own tooling is allowed and recorded |
| A6 | GOV-VOC-005 amended: who sets each review status; changes-requested transition |
| A7 | K075: report format, second-run file name, items in neither focus nor exclusions, discovery reuse across extensions; K013 validation-status meanings |
| A8 | K071, K072, K073, K075 load matching profiles (K061); K071 context adds K090, K091, K095, K022; K099 T1 gains 4 sections and drops the contradictory line; GOV-SSOT-004 note; K070 mixed-row provenance count |
| A9 | Adapter manifest adds K024 and K025; `dist/adapters` regenerated |
| A10 | K063 SEC-PHP-001 and INF-PHP-001 amended; SEC-PHP-008 note (waiver route) |
| A11 | K100 conditions updated; CHK-MIGRATION-REVERSIBLE is E-JUDG, report-only permanently; CHK-RTM-COMPLETE covers finding-driven fixes |

Full rebuild reproduces `kb/`; `kb_check.py` 19 pass, 0 n/a with `jsonschema` installed; `check_outputs.py --self-test` passes with and without `jsonschema`; gitleaks: no leaks.

---

## D-48 — K082 Implementation and Verification playbook (2026-11-17)

**Decided by:** Karina Vargas Rios · **Input:** `k082-implementation-playbook-draft.md` (D-47 A1) · **Decision:** answer the draft's four open questions as recommended, approve its text, and add it to the KB.

| Question | Decision |
|---|---|
| Evidence location | `docs/test-runs/` by default; a project's existing evidence location owns it instead (GOV-SSOT-002) |
| Commit test with fix; leave others' uncommitted register edits | Playbook guidance, not rules |
| One session for review and verification | Allowed (GOV-VOC-005, D-47) |
| Session identity | Planned harness work: the runner records session ID and start time in each record; manual labels until then. CHK-VERIFIER-INDEPENDENT stays report-only until it exists |

K082 is generated by `gen_w3_playbooks.py` with its skill block; the catalog has 76 documents; `dist/adapters` lists it in the playbook index. No rule text changed. Full rebuild reproduces `kb/`; `kb_check.py` 19 pass.

---

## D-49 — Pilot 3 follow-ups (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `pilot-3-report.md`, `pilot-3-followups-approval-pack.md` · **Decision:** approve every recommended option ("approve all recommended"); A8 option a.

Pilot 3 outcome recorded: 6 of 6 real CLI sessions loaded the KB unprompted (Q1 closed); K071 precision 44 of 46, 0 false positives; one approved task reached DONE through K082 (with an amended approval and one waiver), and the five implementation-stage checks passed on the records as kept (12 pass, 0 fail); Q2 still open. **Implemented 2026-11-18:**

| Item | Done |
|---|---|
| A1 | GOV-VOC-005 amended (leaving BLOCKED); K082: BLOCKED outcomes for implementer and verifier, a step for problems found outside the task, completion criteria by role |
| A2 | GOV-AUTH-004 note and a K082 approver checklist for SECURITY_FIX / BUGFIX approvals |
| A3 | Task schema: `authors`, `reviewers`, `review_outcome`, `verification_outcome`; `dod` items carry `status` (MET, NOT_MET, WAIVED with `waiver_id`, NOT_APPLICABLE with a justification); the old boolean `met` stays accepted (deprecated) so earlier records stay valid. Approval `amends`. Evidence kind `commit`. K014 text corrected. New fixtures |
| A4 | `check_outputs.py`: project secret-scanner config; default outputs are the harness paths and the docs files records reference; identity lists in CHK-VERIFIER-INDEPENDENT; BLOCKED tasks covered by CHK-APPROVAL-REF and CHK-RTM-COMPLETE; CHK-DIFF-IN-SCOPE compares committed changes only. CHK-SECRETS-TREE redefined for git mode |
| A5 | `gen_adapters.py` wraps the generated `AGENTS.md` block in Prettier ignore markers; confirmed with the pilot repository's own Prettier |
| A6 | New `kb/tools/run_session.py` (session ID, clock times, cost, turns, denials, final report from the transcript); tested dry and live; AI-LLMSEC-008 note |
| A7 | K071 context adds K110 and K022 in `depends_on`; CHK-KB-PLAYBOOK-CONSISTENCY now requires Required context, its skill block and `depends_on` to agree; K075 skill outputs, inline discovery additions as an allowed action, corrections in the sidecar; `review_validation` gains the eight answers, corrections, validator and `unverifiable_part`; K013 guidance |
| A8 | Option a: GOV-AUTH-001 allows one dated entry in a project's required running-state file; project quality gates only when an approval names them |
| A9 | K060 Supabase / PostgreSQL moved from deferred to planned (next profile); profile backlog updated |
| A10 | K100 conditions updated; CHK-NO-PROD-AUTODEPLOY definition covers hosting-provider Git deploys |

Full rebuild reproduces `kb/`; `kb_check.py` 19 pass; `check_outputs.py --self-test` passes with and without `jsonschema`; pilot 3's real records: 12 pass, 0 fail; adapters regenerated; gitleaks: no leaks.

---

## D-50 — Supabase / PostgreSQL profile (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `supabase-profile-approval-pack.md` · **Decision:** approve the K060 profile, all 17 rules and changes O1–O4, with no changes ("approve all and commit").

| Item | Result |
|---|---|
| K060 Supabase / PostgreSQL profile | Written; third technology profile after K062 and K063 |
| SEC-SUPA-001…013, DB-SUPA-001…002, QA-SUPA-001, INF-SUPA-001 | Approved, all `origin: new` (384 rules, all approved) |
| Concept C135 | Mapped to rules; no longer deferred. 0 concepts deferred or open |
| O1 | K100: CHK-RLS-ENABLED, CHK-SECDEF-INVENTORY, CHK-SERVICE-KEY-CLIENT report-only (implement first); new report-only CHK-SUPA-ADVISORS; CHK-KB-CONCEPT-COVERAGE now blocking (its condition is met); consolidation-plan §6.1 row added |
| O2 | K111: Supabase CLI, Splinter, pgTAP and basejump test helpers, licences verified 2026-11-18 |
| O3 | "K060 deferred" wording removed from K061, K041, K032, K034, the gap register, the knowledge architecture and the retention check |
| O4 | No playbook change: K071, K072 and K073 already load matching profiles |
| Catalog | 76 documents; K060 written |

Facts verified 2026-11-18 (official pages, named in each rule's Sources): PostgreSQL support dates (14 end of life on 12 Nov 2026), Supabase on Postgres 17, the end of automatic exposure of new `public` tables (applied to existing projects 30 Oct 2026), publishable and secret API keys with legacy keys deprecated by the end of 2026, `verify_jwt` not authenticating API-key-only callers, database backups excluding Storage objects, the 21 security advisor lints, and the tool licences. Next useful step: implement the four Supabase checks and exercise K060 on a Supabase project.

**Implemented 2026-11-18 (O1 follow-up):** the four Supabase checks in `kb/tools/check_supabase.py` (standard library, reads the repository only): CHK-RLS-ENABLED and CHK-SECDEF-INVENTORY replay the migrations (tables, RLS, functions, grants, revokes and default privileges, including PostgreSQL's rule that a per-schema revoke from PUBLIC has no effect); CHK-SERVICE-KEY-CLIENT scans tracked files, public env-var names, client files and optional built output, never printing values; CHK-SUPA-ADVISORS triages saved advisor output. Its self-test builds a good and a bad repository at run time (so no key-shaped fixture is committed) and runs in `kb_check.py` as CHK-KB-PROJECT-CHECKS. First run, on the pilot 3 worktree (260 migrations, 1,927 tracked files; read-only, results kept outside the repository): RLS 0 exposed tables (correct: the tables live in non-exposed schemas); 596 SECURITY DEFINER functions inventoried, 0 problems, 203 RPCs callable by signed-in users to confirm, one checked by hand against the SQL; key exposure 0; advisors not run (needs the local stack). All four stay report-only (K100).

---

## D-51 — Dependency record schema (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** request "add a dependency record schema" · **Decision:** add a record schema for the justification GOV-PRIN-005 and SEC-SUPPLY-006 require, so CHK-NEW-DEP-JUSTIFIED can check fields instead of keywords.

| Item | Result |
|---|---|
| K087 `dependency-record.schema.json` | Required: `id` (`DEP-…`), `package`, `ecosystem`, `need`, `alternatives` (at least one), `licence`, `maintenance` (`last_release`, `maintainers`), `vulnerabilities` (`checked_at`, `tool`, `known`, which may be empty), `recorded_at`. Optional: manifest, version, dependency type, recorder, reviewer, tasks, `owner_ref`, evidence. The required fields are exactly SEC-SUPPLY-006's list |
| Fixtures | 1 valid, 3 invalid (no alternatives; maintenance without maintainers; vulnerabilities not checked); a valid record in the `check_outputs.py` good output fixture |
| `check_outputs.py` | Reads `docs/registers/dependencies/` and validates K087 records (CHK-SCHEMA-VALID) |
| `check_project.py` | CHK-NEW-DEP-JUSTIFIED checks a K087 record's required fields; a project-owned text register keeps the keyword fallback (GOV-SSOT-002) |
| DOC-ENG-007 | Schema list amended to include K087; SEC-SUPPLY-006 note names the format |
| Catalog | 77 documents |

---

## D-52 — Historical secret-scan finding (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `housekeeping-pack.md` item 1 · **Decision:** option (a): suppress the history-mode fingerprint of the WVR-001 placeholder and widen WVR-001's scope.

| Item | Result |
|---|---|
| Finding | History scans reported the WVR-001 line at its first-committed position (`cbde57a`, line 628). It is byte-for-byte the current line 634, with no credential |
| `.gitleaksignore` | One fingerprint for that commit added under a `# WVR-001` comment; line 634 of `gen_w3_playbooks.py` unchanged |
| WVR-001 | Second scope entry; justification and accepted risk extended; dates unchanged (renewal at expiry covers both entries) |
| Verification | `gitleaks git --redact` and `gitleaks dir --redact`: 0 findings; WVR-001 valid against K089 |

---

## D-53 — Version 1.0 plan for KB documents (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `housekeeping-pack.md` item 2 · **Decision:** approve the criteria, version scheme and order as proposed; owner `kb-maintainer` for all documents (held by Karina Vargas Rios); schemas covered by the KB release and a schema review decision, with no per-file status.

| Item | Decision |
|---|---|
| Criteria (draft → approved) | Every rule approved; text approved by a recorded decision; no unresolved re-check flag; everything in `depends_on` approved; front matter set in the same change (`status: approved`, `version: 1.0.0`, `owner: kb-maintainer`, `last_reviewed`) |
| Version scheme | Each document `0.1.0` → `1.0.0` on approval; then MAJOR for an obligation change, MINOR for a new SHOULD/MAY rule or section, PATCH for wording; KB release `1.0.0` when all 66 documents are approved and the schema review is done |
| Order | 1: K001 section and approval, K000 corrected · 2: 47 documents whose dependencies are met · 3: K110 re-check, then K042, K044, K054 · 4: schema and K099 review, then the playbooks · 5: KB release 1.0.0 |
| Step 1 | Started: K000 corrected; K001 section drafted for approval |
| K001 approved | Approved by Karina Vargas Rios on 2026-11-18 ("approve K001"): full text including §2.1, with one sentence added to §1 on running the schema checks without the Windows `.venv`. Front matter: `approved`, `1.0.0`, `kb-maintainer`. First document at 1.0.0. K000 is corrected but still awaits its own approval |
| K000 approved | Approved by Karina Vargas Rios on 2026-11-18 ("approve K000"): the corrected index. Front matter: `approved`, `1.0.0`, `kb-maintainer`. **Step 1 done** |
| Step 2 | Done 2026-11-18 ("start step 2"): 47 documents set to `approved`, `1.0.0`, `kb-maintainer` after a check of the D-53 criteria (all rules approved; every `depends_on` approved): K010–K017, K020–K027, K030–K041, K043, K045–K053, K055, K060–K063, K081, K098, K100, K111. K081 is set in `gen_w3_playbooks.py` (line count unchanged). **K111 corrected first** (Karina Vargas Rios chose this over holding 4 documents): Trivy's licence verified as Apache-2.0, removing the "not verified" contradiction, and a note on the March 2026 Trivy compromise (CVE-2026-33634) with the advisory's safe versions and SHA pinning. 49 of 66 documents now approved |
| Step 3 | Done 2026-11-18 ("start step 3"): K110's OWASP Top 10 for Agentic Applications 2026 titles checked against the official document (genai.owasp.org resource download, "Version 2026, December 2025", SHA-256 a2db94cd…fcb5c): all 10 ASI01–ASI10 titles match its section headings exactly, so the D-34 X1 re-check flag is cleared with no title change. K110, K042, K044 and K054 then met the criteria and were set to `approved`, `1.0.0`, `kb-maintainer`. 53 of 66 documents approved |

---

## D-55 — Schema and report-template review; KB release 1.0.0 (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `schema-and-templates-review-pack.md` (D-53 step 4) · **Decision:** R1 approve, R2 option a, R3 with the T3 verification variant, R4 approve.

| Item | Done |
|---|---|
| R1 | Schemas K087–K097 and `common.defs` approved as they stand, covered by the KB release version. Kept on purpose: `date-time` approval dates vs `date` waiver dates; the deprecated `dod[].met` stays accepted until a later MAJOR version |
| R2 | CHK-KB-FRONTMATTER also validates every document's parsed front matter and rules against K097 where `jsonschema` is installed (66 documents, 384 rules valid); K097 fixtures added (1 valid, 2 invalid) |
| R3 | K099 T1–T5 approved; T3 gains a verification variant (verdict, independence, claims checked, runs, concerns, records changed). K099 frozen in `gen_w1_docs.py` |
| R4 | New blocking CHK-KB-DOC-STATUS (D-53 criteria) with an inline self-test; schemas count as approved only through `SCHEMAS_REVIEWED` (K087–K097, this decision) |
| Step 4 | K099 and the 12 playbooks (K070–K080, K082) set to `approved`, `1.0.0`, `kb-maintainer`: K070, K072–K076, K080, K082 through the shared front matter in `gen_w3_playbooks.py` (line count unchanged); K071, K077–K079 and K099 in `kb/` |
| **Step 5: KB release 1.0.0** | All 66 documents approved and the schemas reviewed, so the KB is at release **1.0.0** (D-53). Recorded in K000. A Git tag `v1.0.0` is optional and the owner's to create |

`kb_check.py`: 23 pass, 0 fail (with and without `-I`); full rebuild reproduces `kb/`; gitleaks tree and history: 0.

---

## D-54 — Licence policy (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `licence-policy-and-gaps-pack.md` Part A · **Decision:** L1 option 2; L2–L5 approved; O1–O5 approved. Part B (gaps) is decided separately.

| Item | Done |
|---|---|
| L1, L3, L4 | K037 "Licence policy" section: allow, review (with conditions) and deny lists by SPDX ID; unknown licences never pass; dev-only strong copyleft allowed when unmodified and not network-served; the distribution model, and GPL to review only for a `not-distributed` project that records it. K037 version 2.0.0 (a new MUST) |
| L2 | New SEC-SUPPLY-010 · MUST (`origin: new`, approved); SEC-SUPPLY-004 stays SHOULD, with a note pointing to it |
| L5, O1 | CHK-LICENSE in `check_project.py`, report-only: saved Trivy report (`--trivy-json`) or `package-lock.json` / `composer.lock`; SPDX expressions (OR best branch, AND worst part); waivers against SEC-SUPPLY-010; K087 `licence_review` for review-list items; UNVERIFIABLE notes for lockfiles without licence data. The harness never runs Trivy. Self-test cases added. K100 row updated |
| O2 | K111: dev dependencies are excluded from `trivy fs` by default (the contradiction and the compromise note were already fixed in D-53 step 2) |
| O3 | K087: `licence` is an SPDX expression; optional `licence_review` (list, branch, condition, reviewer, date); 1 valid and 1 invalid fixture |
| O5 | CHK-SUPPRESSION-WAIVER counts `.trivyignore.yaml` entries and `--ignored-licenses` |
| First runs | Two real lockfiles, read-only: 62 of 62 Composer packages allowed; 505 npm packages: 488 allow, 16 review (LGPL native image libraries and MPL dev tools), 1 unknown (no licence field), 0 deny. No false positive found; the review items wait for the project's records |

---

## D-56 — Gap decisions and profile order (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `licence-policy-and-gaps-pack.md` Part B · **Decision:** accept the 6 small items as recommended; prepare packs for GAP-SECREQ, GAP-UXSPEC, GAP-STORY and GAP-FE; record GAP-CODE as closed per profile; profiles in the order hosting provider, Next.js, Deno.

| Item | Result |
|---|---|
| GAP-API, GAP-PRIV, GAP-BE, GAP-CODE | Closed by design in the gap register (project-set conventions; regime-specific privacy; no invented backend values; coding conventions per profile) |
| GAP-I18N | Left open by design until a project serves more than one locale or time zone |
| GAP-DB, GAP-TEST | Rules drafted for approval: `gap-db-test-rules-pack.md` (DB-ENG-005 conventions; QA-STRAT-010 flaky tests). Coverage numbers stay project-set |
| GAP-SECREQ, GAP-UXSPEC, GAP-STORY, GAP-FE | Approval packs being prepared (`gap-secreq-approval-pack.md`, `gap-uxspec-wcag-checklist-pack.md`, `gap-story-fe-approval-pack.md`) |
| Profiles | Backlog order recorded: hosting provider (Vercel, next), Next.js, Deno. Vercel profile draft and pack being prepared (`vercel-profile-draft.md`, `vercel-profile-approval-pack.md`, proposed D-57) |

---

## D-58 — GAP-DB and GAP-TEST rules (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `gap-db-test-rules-pack.md` · **Decision:** approve both rules as MUST ("approve the GAP-DB and GAP-TEST rules"). D-57 stays reserved for the Vercel profile pack.

| Item | Result |
|---|---|
| DB-ENG-005 · MUST | K041: the project records its database design conventions (naming, keys, constraints, index-review trigger) and schema changes follow them. K041 2.0.0. GAP-DB closed |
| QA-STRAT-010 · MUST | K045: flaky tests leave the blocking suite only with a waiver ID and expiry, are recorded as debt, and are never retried until green. K045 2.0.0. GAP-TEST stays partly open for test data and test environments |

---

## D-59 — GAP-STORY, GAP-FE and the WCAG 2.2 checklist (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `gap-story-fe-approval-pack.md`, `gap-uxspec-wcag-checklist-pack.md` · **Decision:** approve both packs as recommended (every first option). D-57 stays reserved for the Vercel profile pack.

| Item | Result |
|---|---|
| K093 use-case fields | Optional `goal`, `main_flow`, `alternate_flows` (needs `main_flow`), `abuse_cases`, `journey_refs`; 1 valid and 1 invalid fixture; existing records stay valid |
| REQ-ENG-009 · SHOULD | K020: record a use case when a requirement describes a user interaction; no invented roles or steps. K020 1.1.0. GAP-STORY closed |
| FE-ENG-002 · MUST | K042: frontend architecture decisions (rendering, state, routing, data fetching, budgets) recorded as ADRs; budgets need a sourced target. K042 2.0.0 (`depends_on` adds K023). GAP-FE closed |
| WCAG 2.2 checklist | K044 INFO section: 55 A/AA criteria (31 A, 24 AA), 17 automated (partial) with axe-core 4.14.1, 38 manual. K044 1.1.0. GAP-UXSPEC stays partly open (testing method, spec formats) |
| K100, K110 | CHK-A11Y-AUTO condition extended (WCAG 2.2 rules off by default; incomplete is not a pass); K110 WCAG row records the 12 Dec 2024 edition |
| Version catch-up | K000, K100, K110 and K111 had changed since their 1.0.0 approval without a bump; all four are now 1.0.1 (PATCH: no obligation changed) |
| Concepts (O3) | Mapped through the rules' Concepts fields: REQ-ENG-009 (C271, C200, C129), FE-ENG-002 (C023); CHK-KB-CONCEPT-COVERAGE reads those |

---

## D-57 — Vercel profile K064 (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `vercel-profile-approval-pack.md`, draft (moved to `kb/04-profiles/vercel.md` on approval) · **Decision:** approve all 13 rules and changes O1–O8 as recommended.

| Item | Result |
|---|---|
| K064 Vercel profile | Written at `kb/04-profiles/vercel.md`, approved, 1.0.0; fourth technology profile; catalog 78 documents |
| REL-VERCEL-001…003, SEC-VERCEL-001…005, OBS-VERCEL-001…002, INF-VERCEL-001…003 | Approved, all MUST, `origin: new`. Core: production domains never assigned without a recorded human authorization (M1 staged production, M2 `git.deploymentEnabled` off plus a gated job, M3 a required check behind an approval job) |
| O2 | K061 names K064 (1.0.1) |
| O3 | K100: CHK-NO-PROD-AUTODEPLOY gains the Vercel definition; new report-only CHK-VERCEL-CONFIG and CHK-VERCEL-PUBLIC-ENV (implement first); CHK-SEC-HEADERS cites SEC-VERCEL-004; consolidation-plan §6.1 rows (K100 1.0.2) |
| O4 | K111: Vercel CLI (Apache-2.0), `vercel/repository-dispatch` (licence not verified), Observability and Drains (1.0.2) |
| O5 | K026 lists REL-VERCEL-001; K026, K047 and K049 relate to K064 (each 1.0.1) |
| O6 | Gap register: hosting-provider backlog item done; Next.js is next, then Deno |
| O7 | K000 lists K064 and 78 artifacts (1.0.2) |
| O8 | No playbook change: K071–K073 load matching profiles |

Facts verified 2026-11-18 on official Vercel pages, including `git.deploymentEnabled` (per branch, minimatch patterns, `false` turns off all automatic deployments), re-checked in this session. Not verified (listed in the pack): whether `git.deploymentEnabled` also blocks Deploy Hooks, who may Force Promote, and others.

---

## D-60 — Security requirements and the ASVS 5.0.0 level (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `gap-secreq-approval-pack.md` · **Decision:** D1 a (each project records its level; no KB default); D2 all four rules; D3 a (full mapping); D4 a (no ASVS text in the KB); D5 a (official `v5.0.0-` IDs; K093 field; K090 unchanged); D6 approve the four checks.

| Item | Result |
|---|---|
| Rules | K039 2.0.0: SEC-TM-009 MUST (record the level with reason, exclusions, approver, date), SEC-TM-010 MUST (per-feature security requirements as K093 records with ASVS IDs), SEC-TM-011 SHOULD (coverage list). K020 1.2.0: REQ-ENG-010 SHOULD (positive form, own words, cite by ID) |
| K093 | Optional `asvs_5_0` with the official ID pattern; 1 valid and 1 invalid fixture |
| K110 1.1.0 | Release tag corrected (`v5.0.0_release`; `v5.0.0` is a branch); CSV SHA-256 recorded; inventory (345 requirements, 17 chapters); data file `asvs-5.0.0-requirements.json` (IDs, chapters, sections, levels; no text) from `gen_asvs_data.py`, which hash-checks the CSV; requirement-level mapping of the 15 chapters (297 requirements: 40 full, 212 partial, 45 none) |
| Mapping review | Drafted by three analysts (agents) from the release CSV; mechanically checked (every ID once, levels, rule IDs, no 6-word run of ASVS text); V5 reviewed by hand against the text, 13 of 13 agree. The mapping is judgement, not a verified fact; disputed rows can be amended as PATCHes |
| Checks | Blocking CHK-KB-ASVS-IDS (inline self-test); report-only CHK-ASVS-LEVEL-RECORDED, CHK-SECREQ-ASVS-REF, CHK-SECREQ-COVERAGE in `check_outputs.py`, with good and bad fixtures and planted cases. K100 1.1.0 |
| Gap register | GAP-SECREQ closed |

---

## Pilot 4 record (2026-11-18)

Not a decision: the record of the pilot run under `pilot-4-plan.md` (O1–O10). Candidate A, 7 runner-recorded sessions (~74 min, USD 31.10). Stage-B task approved by Karina Vargas Rios (APR-PILOT4-001, amended by APR-PILOT4-002 after a BLOCKED detour), VERIFIED by an independent verifier, and **accepted as DONE by Karina Vargas Rios**. 2 detours, both harness-caused, so Q5 stays open. Report: `pilot-4-report.md`; proposed changes: `pilot-4-followups-approval-pack.md` (D-61, pending). Committed during the pilot: `run_session.py --settings` (`2f20341`).

---

## D-61 — Pilot 4 follow-ups (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `pilot-4-report.md`, `pilot-4-followups-approval-pack.md` · **Decision:** approve every recommended option ("approve all recommended").

| Item | Done |
|---|---|
| B1 | K082 1.1.0 (frozen in `gen_w3_playbooks.py`, line count unchanged): the approver names the test-case records, the run files and the verifier's throwaway location and commands; the verifier's "fails before" method (throwaway worktree outside the project, dependencies available, a load failure is not a "fails before") |
| B2 | `run_session.py`: `--permission-mode default` by default; `--scratch-dir` (created empty, passed with `--add-dir`, what was left recorded); `--offline-note`. Allowlist templates `kb/tools/allowlists/k082-implementer.txt` and `k082-verifier.txt` with a README; K082 "Both roles" guidance points to them and to `--settings` |
| B3 | CHK-VERIFIER-INDEPENDENT warns when a singular `author` / `reviewer` is not in its list; planted case in the self-test |
| B4 | K071 1.0.1: security findings cite ASVS as `v5.0.0-` requirement IDs from K110, never a bare chapter |
| B5 | K100 1.1.1: pilot 4 counts recorded; no mode changes |
| B6 | Planned: one more K082 run on the same repository with B1–B2 in place, to close Q5; needs a task approval at the time |


---

## D-62 — Pilot 4 stage C triage and the B6 task (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** the private stage C triage notes (anonymized here) · **Decision:** every recommended verdict; B6 runs on the same repository with the task the user picked.

| Item | Verdict / done |
|---|---|
| CHK-DEPS-VULN | 2 TP (one chain of an unused shipped dependency) |
| CHK-LICENSE | 1 TP (a non-commercial licence) |
| CHK-SAST-NEW | 1 TP (low-impact ReDoS from remote input), 3 FP; 0 UNCLEAR |
| CHK-LOG-SENSITIVE | 4 TP (OS username in home-directory paths of stage-B run files) |
| CHK-NO-PROD-AUTODEPLOY | 0, true negative |
| Other | A personal name in tracked config is real, not a placeholder; it stays a project task |
| Records | `pilot-4-report.md` Q2 answered for this repository; K100 1.1.2 counts. No check changes mode: each needs a second repository or a lower FP rate |
| B6 | Task approved by the user: a Low/P3 BUGFIX from the pilot's task register, run under K082 1.1.0 with the allowlist templates, `--scratch-dir` and `--offline-note` |

---

## D-63 — K082 output checks to blocking (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `k082-checks-blocking-pack.md`, `pilot-4-report.md` §7 · **Decision:** approve every recommended option ("approve all recommended").

| Item | Done |
|---|---|
| M1 | CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF and CHK-OWNER-REF are blocking: added to `BLOCKING` in `check_outputs.py`. K100 2.0.0, because a project's `--strict` gate can now fail where it passed |
| M2 | CHK-VERIFIER-INDEPENDENT is blocking. Recorded limit: it compares the labels in the records, not the runner's session records |
| M3 | K082 1.2.0: the verifier updates only the records the approval names and proposes other record changes in its report; the approver, or the session that records DONE, applies them |

---

## D-64 — Design-first lifecycle (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** the owner's proposal "Global Software Engineering Lifecycle" (12 phases, design order, design documents, 7 principles, 3 gates); `design-first-lifecycle-pack.md` · **Decision:** "approve all" (P1–P8, every first option).

| Item | Done |
|---|---|
| P1 | GOV-AUTH-012 · MUST (Gate 1, design approval) in K011 2.0.0. `approval.schema.json`: `scope` also accepts `DESIGN-` entries (no wildcards); `task.schema.json`: optional `design_approval_id`; fixtures `approval/valid-design-scope`, `task/valid-design-approval`. CHK-APPROVAL-REF WARNs, report-only, on a cited design approval that is missing, expired or has no `DESIGN-` entry; self-test cases for all three. The check cannot tell which tasks need Gate 1 (recorded in K011 and K100) |
| P2 | New playbook K083 System Design (greenfield, brownfield-feature): domain model → architecture and ADRs → data model → API contract → security design → interface spec → cross-check → approval request; registered in the catalog (79 artifacts) |
| P3 | DOC-ENG-001 layout adds `docs/design/` (K051 1.0.1). K099 1.1.0 adds T6 domain model, T7 data model, T8 API contract, T9 interface specification. DB-ENG-005 and API-ENG-001 Notes name the default owner artifact in `docs/design/` |
| P4 | ARC-DES-011 · MUST (design cross-check) in K030 2.0.0. CHK-DESIGN-CONSISTENT added to K100 as planned, report-only, after one pilot |
| P5 | API-ENG-005 · MUST (one contract, derived types) in K040 2.0.0. K060 1.0.1: generated database types and a CI drift step, as guidance |
| P6 | DB-ENG-006 · SHOULD (data model content, K041 2.1.0); UX-UI-010 · SHOULD (interface specification, K043 1.1.0) |
| P7 | Feature-slice guidance in K077 1.0.1 (step 5) and K082 1.2.1 |
| P8 | QA-REL-001 gains "performance targets met, where the requirements set them" (K045 3.0.0: MAJOR, because D-53 makes any changed obligation MAJOR and this adds a gate to a MUST). K010 1.1.0: summary table of the seven principles, pointing to existing rules |
| Index | K000 1.0.3, K100 2.1.0; gap register: GAP-UXSPEC partly covered by UX-UI-010 and T9 |

**Deviations:**
- The new rules cite only the owner's proposal, the pack and D-64 as sources, because no source prompt prescribes them. The only exception is DB-ENG-006, which reuses DB-ENG-005's topic sources (D10§6, D12§3C).
- K083 refers to GOV-AUTH-012 for when it applies rather than repeating the rule's wording (CHK-KB-NO-RESTATE).

---

## D-65 — Next.js + Supabase starter kit (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `starter-kit-pack.md` (vetting of the owner's downloaded starter plus the owner's v2 tooling proposal) · **Decision:** approve every item and every recommended option ("approve all recommended").

| Item | Done |
|---|---|
| 1–5 Vetting | Recorded in the pack: the download is a design input, not a template (no lockfile, an undeclared import, unpinned actions, no production gate, coverage as a gate, docs restating the KB). Gitleaks: no leaks |
| 6 v2 tools vs K111 | K111 1.1.0: SonarQube Cloud re-dated and opt-in; CodeQL priced ($30 per active committer per month for private repositories); Trivy limited to licence and image scanning; Husky and lint-staged named; CodeRabbit added (optional, never the required review); Sentry replaces the error-tracking gap (optional); Knip, `npm sbom`, Lighthouse CI added. Prices verified 2026-11-18 on the vendors' pages during the vetting |
| 7–9 Contents, tool matrix, notes | Recorded in the pack (§7–§9); the starter repository implements them |
| 10 / decision 20 Location | B: a separate private template repository, `nextjs-supabase-starter`; the KB holds only its manifest row (K111, "Starters") |
| 11 K080 | K080 1.1.0: optional `starter` parameter and a per-stage table (B–F). K080 frozen in `gen_w3_playbooks.py` |
| 12 Next.js profile | Scope approved; K065 reserved; the profile itself needs its own approval pack (pack item 12). Gap register: scheduled |
| 13 Follow-ups | K111 rows above; K100 2.2.0 adds CHK-GHA-PINNED-ACTIONS (report-only, not implemented), named by K062 since D-14 |
| 14 Pilot | The first greenfield project created from the starter |
| 15 Gate modes | a: a starter-created project blocks secrets, Semgrep ERROR and npm audit `critical` from its first commit (CICD-GHA-008; empty baseline); K100 note |
| 16 Commitlint | a: dropped |
| 17 Node, devcontainer | Node 26: "26.x (default)", 24.x and 22.x available on Vercel (vercel.com/docs/functions/runtimes/node-js/node-js-versions, checked 2026-11-18). No devcontainer |
| 18 Cloud tools | a: SonarQube Cloud, CodeRabbit and Sentry off by default; opt-in per repository with the cost recorded |
| 19 Production gate | a: M2, `vercel.json` disables Git production deploys plus a manual `deploy.yml` behind a required reviewer |

**Deviations:**
- The Next.js profile is not written in this decision. Pack item 12 says it needs its own approval pack with every fact verified and dated, so D-65 approves its scope and reserves K065.
- The starter's manifest row has no vetted commit yet; it is filled when the starter's first commit passes its own workflows.

---

## D-66 — Next.js profile K065 (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `nextjs-profile-approval-pack.md` · **Decision:** approve every draft rule at its drafted level and every recommended option ("approve all recommended").

| Item | Done |
|---|---|
| K065 | `kb/04-profiles/nextjs.md`, approved 1.0.0: 15 rules, 13 MUST (FE-NEXT-001, FE-NEXT-003, SEC-NEXT-001…003, SEC-NEXT-005…011, QA-NEXT-001) and 2 SHOULD (FE-NEXT-002, SEC-NEXT-004), all `origin: new`; evidence rows E1…E23 written out as official URLs in each rule's Sources (checked 2026-11-18) |
| O1 | App Router only; a Pages Router project records "no profile coverage" as a gap |
| O2 | No new `NEXT_PUBLIC_` check: CHK-VERCEL-PUBLIC-ENV and CHK-SERVICE-KEY-CLIENT cite SEC-NEXT-003; CHK-NEXT-SERVER-BOUNDARY covers client reads of unprefixed variables |
| O3 | `eslint-config-next` (`core-web-vitals` + `typescript`) plus `react/no-danger`; no `eslint-plugin-security` |
| O4 | Startup env validation stays SHOULD (SEC-NEXT-004) |
| O5 | No per-user data in shared caches; exception by waiver only (SEC-NEXT-006) |
| O6 | CSP is a MUST with a recorded strategy (SEC-NEXT-007) |
| O7 | Prettier is guidance, not a rule |
| K042 2.0.1, K064 1.0.1 | FE-ENG-002 Note names K065; SEC-VERCEL-004 "middleware" → "the framework's request proxy (Next.js `proxy.ts`, K065)"; `related` adds K065 |
| K060 1.0.2, K061 1.0.2, K000 1.0.4 | `related` adds K065; K061 names the fifth profile; K000 lists K065 and 80 catalog artifacts |
| K100 2.3.0 | CHK-NEXT-SERVER-BOUNDARY, CHK-NEXT-CONFIG, CHK-NEXT-ENDPOINTS listed, report-only, not implemented; CHK-VERCEL-PUBLIC-ENV, CHK-SERVICE-KEY-CLIENT and CHK-SEC-HEADERS cite SEC-NEXT rules |
| K111 1.2.0 | TypeScript, ESLint, Prettier licences verified; rows for `eslint-config-next`, `server-only`/`client-only` and Vitest; starter manifest names its profiles K060, K062, K064, K065 |
| Catalog | K065 added to `gen_w1_data.py` (80 artifacts) |
| Gap register | Profile backlog Next.js row done (D-66); GAP-CODE TypeScript done for Next.js; Deno stays open |

**Deviations:** none in substance. The pack's shorthand evidence references in two Notes (E5, O5, O7) are written out (the advisory URL and fixed versions; "D-66 O5", "D-66 O7").

---

## D-67 — Second SCA source: OSV-Scanner default, Dependency-Check optional (2026-11-18)

**Decided by:** Karina Vargas Rios · **Input:** `dependency-check-pack.md` · **Decision:** "approve all, run pilot".

| Item | Done |
|---|---|
| K111 rows | OSV-Scanner (optional, report-only second source for any stack with a lockfile) and OWASP Dependency-Check (optional; primary for Java and .NET, second source for Node.js and PHP) added after Composer Audit. K111 1.2.0 → 1.3.0 |
| CHK-DEPS-VULN | No new check and no mode change; the second source feeds the same check, deduplicated by advisory ID against `npm audit` / `composer audit`. K100 2.3.0 → 2.3.1 |
| Gates | Unchanged: `npm audit` and `composer audit` stay the blocking gate for `critical` |
| Pilot | Go-ahead given 2026-11-18: a one-off read-only OSV-Scanner run over the owner's current repositories' lockfiles, compared with the stack-native audits. Results are recorded later as anonymised counts only (new findings, duplicates, false positives); project details stay in private notes |

## D-67 pilot record (2026-11-18)

Not a decision: the result of the pilot D-67 approved. OSV-Scanner v2.7.1 (release checksum verified) ran **offline** (offline databases, inside a namespace with no network) over 14 lockfiles in 6 of the owner's current repositories: 10 npm/Composer lockfiles compared with `npm audit --package-lock-only` and `composer audit --locked`, plus 2 `uv.lock` (OSV only; the harness has no Python audit) and 2 `deno.lock` (not scannable: no OSV extractor and no native Deno audit). Repository and package details stay in private notes outside this repository.

| Measure | Result |
|---|---|
| Advisory rows found by both sources | 29 (20 distinct advisories, matched by GHSA/CVE alias) |
| Found only by OSV-Scanner | 0 |
| Found only by the native audit | 0 |
| Triage | 29 TP, 0 FP (4 dev-only, 4 direct), owner verdict 2026-11-18 |
| Runtime | OSV 163 s for 14 lockfiles (mostly loading the npm database) plus about 1 min database download; `npm audit` 1–7 s per lockfile |
| Tool notes | OSV reads a repository's own `osv-scanner.toml` even for single lockfiles, hiding suppressed advisories; run with an empty `--config` for comparisons. `composer audit` ran in the repository's tools image on read-only copies of the two Composer files, because the repository's wrapper runs `composer install` |

**Reading:** on these repositories the second source adds no findings for npm and Composer, so the native audits stay the gate and OSV-Scanner stays optional. It is useful where the harness has no native audit (Python here). Deno lockfiles remain uncovered; this is a Deno profile gap (gap register, profile backlog).

---

## D-68 — Harness learning loop, approach A (2026-11-19)

**Decided by:** Karina Vargas Rios · **Input:** `docs/superpowers/specs/2026-11-19-harness-learning-loop-design.md` · **Decision:** "Approve design"; approach A (capture and draft automatically; the owner approves in batches) picked the same day. Alternative B (a self-applying "learned" layer) and alternative C (the KB edits itself) rejected; C conflicts with AI-LLMSEC-005.

| Item | Done |
|---|---|
| Capture tool | `kb/tools/harness_note.py` (commits 4854e3a, fdf9d9b). Self-test wired into CHK-KB-PROJECT-CHECKS in `kb/tools/kb_check.py`; catalog row in `kb/07-checks/check-catalog.md` |
| Review skill | `.claude/skills/harness-review/SKILL.md` (commit 8531546): turns the inbox into an approval pack for the owner |
| User-level wiring (not in git) | A "Harness notes" section in `~/.claude/CLAUDE.md`; a guarded `harness_note.py status` call appended to the existing SessionStart hook in `~/.claude/settings.json` (settings backed up in `~/.claude/backups/`) |
| Inbox | Lives outside git at `~/.claude/engineering-harness/inbox/`; handled notes move to `processed/`; packs are anonymized |
| Reminder thresholds | 5 or more pending notes, or the oldest more than 14 days old |
| Safety | Notes are refused if any field matches `project_common.SECRET_PATTERNS`; `status` always exits 0 |
| Provenance | The harness components are self-authored, in this repository, and pinned by commit (AI-LLMSEC-005) |
| README | Status row "Learning loop" added to `kb/00-meta/README.md`. K000 1.0.4 → 1.0.5 |
| K100 2.3.1 → 2.3.2 | CHK-KB-PROJECT-CHECKS row now names the `harness_note.py` self-test (PATCH: no obligation or mode changed) |
| Final review | Fixes after the whole-branch review: duplicate handling and the branch and pack-name suffix rules in the review skill; the owner decision is written into the pack before phase 2; control characters refused in notes and neutralised in `list`; inbox mode 0700, note files 0600, written atomically |

**Deviations:** the review skill, the note-file permissions and the control-character checks were tightened after the whole-branch review (see "Final review" above); the approved design is otherwise unchanged. The reminder and capture command use the main checkout, so they take effect in other projects only after this branch is merged into `main`.

---

## D-69 — Harness inbox 2026-11-19: LLM API key patterns, one pattern list, repository skill validation (2026-11-19)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-11-19-pack.md` (2 harness notes, the first run of the D-68 learning loop) · **Decision:** "Approve all".

| Item | Done |
|---|---|
| N1: LLM provider key patterns | `kb/tools/project_common.py` `SECRET_PATTERNS` gains "Anthropic API key" (`sk-ant-` + 20 or more) and "OpenAI API key" (`sk-`, optional `proj-` or `svcacct-`, + 20 or more; `sk-ant-` excluded so each key is reported once). Formats not verified against vendor documentation. Planted cases added to the `check_project.py` (CHK-LOG-SENSITIVE: each key reported once, value never printed) and `harness_note.py` self-tests |
| N1 option: one pattern list | `kb/tools/check_outputs.py` drops its own 4-pattern copy and imports `project_common.SECRET_PATTERNS` for its no-Gitleaks fallback (GOV-SSOT-001). The fallback therefore also gains the Supabase, JWT, bearer and password-assignment patterns |
| N2: repository skills | CHK-KB-SKILL-BLOCKS in `kb/tools/kb_check.py` also checks every `.claude/skills/*/SKILL.md` that has a skill block: schema validation when `jsonschema` is installed (otherwise the required fields), and cited rules and KB ids must resolve. A planted skill without `prohibited_actions` (`kb/tools/fixtures/skill/invalid-missing-prohibited-actions.json`) must be caught. Current result: 13 playbook and 1 repository skill blocks valid |
| K100 2.3.2 → 2.3.3 | CHK-KB-SKILL-BLOCKS and CHK-LOG-SENSITIVE row descriptions widened (PATCH: no check added, no mode changed) |
| Notes | Both notes moved to `processed/` in the inbox |

**Review:** independent reviewer subagent (CQ-REVIEW-003, security pass CQ-REVIEW-004): approve, no blocking comments. It also ran the required-fields fallback of the skill check with `jsonschema` blocked (PASS, probe still caught) and found no linear-time or literal-key problems.

**Deviations:** none. Known limit: the OpenAI pattern also flags a hyphenated slug of 20 or more characters after `sk-`; report-only in CHK-LOG-SENSITIVE, rare in practice, left as is because the real key formats are not verified. Not verified: whether Gitleaks' default rules (CHK-SECRETS-TREE, CHK-SECRETS-HISTORY) already cover these key formats.

## D-70 — Project adapter blocks: wording scoped to the block, one H1 (2026-11-19)

**Decided by:** Karina Vargas Rios · **Input:** independent review of FUNDACION PR #100 (two blocking comments) and harness notes of 2026-11-19 · **Decision:** "fix gen_adapters.py so #100 can merge".

| Item | Done |
|---|---|
| Header wording | `kb/tools/gen_adapters.py`: the generated header says "This block is generated…", KB precedence covers the block only, and a new sentence says "generated" and "never edited by hand" (AI-INSTR-001) apply to the block only; text outside the markers belongs to the project. AI-INSTR-001 itself is unchanged (still quoted verbatim) |
| One H1 | `merge()` demotes the block's headings one level (skipping ``` fences) when the file has content of its own, so a project file keeps its single title; a standalone or block-only file keeps the H1 |
| Outputs | `dist/adapters/` regenerated; FUNDACION `AGENTS.md` regenerated (PR #100, merged as 84a4ecd) |

**Review:** independent reviewer subagent: approve (generator and PR). It ran `merge()` on 8 input shapes (none, empty, whitespace, block only, project content, CRLF, content after the block, fence): idempotent in all, one H1 in all. `kb_check` 24 pass.

**Deviations:** none. Known limits (non-blocking): CRLF project files are rewritten as LF by `--out`; a project file with no H1 of its own ends with none; `~~~` and indented fences are not detected (the block has none). Not addressed: KB-only duties (load K010–K013, K088 approvals, T3 reports, tool-call logging) have no NOT_APPLICABLE note for collaborators without the KB; `--check` still reports a project out of date when it keeps only the AGENTS.md block (harness notes of 2026-11-19).

## D-71 — Harness inbox 2026-12-10: approvals in practice, roles not people, unique IDs, merge discipline, two new checks (2026-12-10)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-10-pack.md` (56 harness notes, 2026-11-19 to 2026-12-09) · **Decision:** "Approve all groups". G1a taken without the optional `owner_ref` schema field; section 5 (single-identity setup) left deferred, as no option was chosen.

| Item | Done |
|---|---|
| G1 approvals (K011 2.0.0 → 2.1.0) | GOV-AUTH-013 (a project's own approval register counts, cited in the K088 record's `conditions`); GOV-AUTH-014 (transcribing an approval given in a session; only the approver sets `expires_at`; `granted_at` from the message time or the system clock, never estimated). K017 1.0.0 → 1.0.1: Approvals row names the project register. K082 1.2.1 → 1.3.0: "When to use" and the governing-rules table cite GOV-AUTH-013 and -014 |
| G2 roles (K011) | GOV-AUTH-015 SHOULD: rules and gates name roles and procedures; one roles file; people only in dated records |
| G3 IDs (K016 1.0.0 → 1.1.0) | GOV-TRC-007: allocated IDs unique on the merge target; later branch renumbers; CI reruns on the current base. Check CHK-ID-UNIQUE (report-only) in `check_outputs.py` |
| G4 merge (K024 1.0.0 → 1.1.0) | CQ-REVIEW-009: all head checks finished and passed, review recorded, auto-merge only where checks are required, no pushes to a merged PR |
| G5 diff hygiene | CHK-DIFF-HYGIENE (report-only, WARN) in `check_project.py`: mode changes and CRLF added in committed changes |
| G6, G7 tests (K045 3.0.0 → 3.1.0) | QA-STRAT-011 (simulations and new test modes target non-production, or every write path is shown stubbed); QA-STRAT-012 (temporary git repositories ignore the hook's `GIT_*` variables) |
| G8 evidence (K012 1.0.0 → 1.1.0) | GOV-EVID-017: no edits to a running script; such a run is not evidence |
| G9 secrets (K054 1.0.0 → 1.1.0) | AI-LLMSEC-014: indirect reads (repository-wide search, provider pages showing a secret) are covered by the secret-file deny |
| G10 open redirect (K035 1.0.0 → 1.1.0) | SEC-CLIENT-001 list gains redirect targets: compare the resolved origin with an allowlist |
| G11 deploy (K026 1.0.1 → 1.1.0) | REL-DEPLOY-008: a deploy that bypasses a CI gate needs a waiver, a fail-fast procedure and a recorded rollback plan (REL-DEPLOY-004); skipped checks run afterwards |
| G12 clarifications | Notes on GOV-AUTH-001 (a suite using an already-running local service is a dynamic test) and CQ-REVIEW-007 (a reviewer told to fix becomes an author); K082 step 6 status mapping onto an owner register's list; `common.defs.schema.json` `evidence_ref.kind` description (reviews are not evidence kinds) |
| G13 tooling | `gen_adapters.py`: a CLAUDE.md without the block that points to AGENTS.md is left as it is by `--out` and not reported by `--check`; the block gains the NOT_APPLICABLE sentence for collaborators without the KB. `check_outputs.py`: CHK-ASVS-LEVEL-RECORDED also checks `docs/**/threat-model*.md`, and the level parser accepts a rule reference in parentheses ("level (SEC-TM-009) \| **L2**") |
| G14 gap register | GAP-OPSREVIEW opened; profile backlog gains the AWS agent toolkit and Power BI |
| G15 preferences | Three preferences added under `## Preferences` in `~/.claude/CLAUDE.md` (not in git) |
| K100 2.3.3 → 2.4.0 | Rows for CHK-ID-UNIQUE and CHK-DIFF-HYGIENE (MINOR: checks added); CHK-ASVS-LEVEL-RECORDED row widened |
| Self-tests | `check_outputs.py` and `check_project.py` self-tests drop inherited `GIT_*` variables (QA-STRAT-012) and plant: a duplicate record ID, a duplicate migration version, a threat model at a declared location, a table-form level, a mode change and a CRLF file. Both pass with a bogus `GIT_DIR` set |
| Notes | All 56 notes moved to `processed/` in the inbox |
| Version correction (D-82) | MINOR bumps for new MUST rules in this entry are superseded by D-82 (K001 §2.1); current versions are in the D-82 entry |

**Review:** independent reviewer subagent (CQ-REVIEW-003, security pass CQ-REVIEW-004): request changes, 1 blocking comment, fixed (CHK-ID-UNIQUE reported `.up`/`.down` migration pairs as duplicates; a pair now counts once, with a self-test case). Non-blocking comments taken: template, example and sample threat-model files are skipped (a planted template is in the self-test); ADR numbers are compared among `.md` files only; the pack's "nothing is changed" line marked as the pre-approval state. Left as recorded deviations below.

**Deviations:** CHK-DIFF-HYGIENE compares committed blobs of modified files only; the pack's work-tree comparison (`git ls-files --eol`) was not built, so CRLF is caught after commit and before merge, not before commit, and added or renamed files are not checked. The NOT_APPLICABLE sentence also says the rules in the block still apply. `project_owned_claude` in `gen_adapters.py` has no self-test (tried by hand on three CLAUDE.md shapes and the real project); a CLAUDE.md that only mentions AGENTS.md is also treated as pointing to it. `gen_adapters.py --out` also leaves a pointing CLAUDE.md as it is (the pack named only `--check`), so that `--out` and `--check` agree. The `check_project.py` self-test repository sets `core.autocrlf=false`, because a user-level `autocrlf=input` would strip the planted CRLF. Real-project trial (read-only): CHK-ID-UNIQUE PASS on 306 IDs; the declared-location threat model is now found and reports WARN "no reason recorded" (the parser looks for the word "reason"); CHK-DIFF-HYGIENE PASS on 108 modified files.

**Not done here:** project AGENTS.md blocks that were generated before D-71 are now out of date (`gen_adapters.py --check` reports AGENTS.md) and need regenerating in each project. Deferred: single-identity setup (N29, N52, N53), a duplicate-code detector in the default toolchain (N16), the output-shrinking hook (N51).

## D-72 — UX design workflow folded into K079 instead of a separate design harness (2026-12-18)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/ux-design-workflow-pack.md` · **Decision:** "Approve all" (P1–P5); UX-UI-011 graded "MUST (proposed)"; plugin repository: "Delete it"; approval expires "End of today" (2026-12-18 23:59 local). Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-18T14:06-05:00), the message time was not available.

| Item | Done |
|---|---|
| K079 1.0.0 → 1.1.0 | "When to use" covers comparing with other products and choosing components; new steps Capture (rendered UI at each supported size, safeguards per GOV-AUTH-003, GOV-PRIN-017, AI-LLMSEC-001, AI-LLMSEC-003, AI-LLMSEC-014) and Reference research; component selection order; 1–3 directions in proposals; INFO section "Roles (optional delegation)" with code review and a separate verifier after K082; governing-rules table and skill block updated |
| K043 1.1.0 → 2.0.0 | UX-UI-011 MUST (findings from the rendered interface); UX-UI-012 MUST (adapt principles, never another product's identity; record and report only references actually accessed). Origin: new |
| K111 1.3.0 → 1.4.0 | Group "Browser inspection for agents": Playwright MCP (pinned), Claude in Chrome (limited fallback), Figma MCP (optional) |
| Plugin | `ux-ui-design-harness` plugin and its local marketplace uninstalled; Playwright MCP kept at user scope, pinned to 0.0.88; plugin repository deleted (owner's choice). Its independent review ("request changes": no code-review stage, non-schema outputs, no written approval record, Chrome session use, missing injection and secret lines) was folded into K079 and K111 |
| Adapters | Regenerated: the K079 "When to use" text is in the playbook index |
| P5 follow-ons | K000 catalog: not applicable (it has no version fields). GAP-UXSPEC unchanged. Harness note 20261218-140353 (Claude Code plugin profile) to be closed as not needed at the next inbox review. `kb_check.py`: 24 pass, 0 fail |
| AI-LLMSEC-005 record | The pack (source, pinned version, flags, licence) and this entry are the adoption record for Playwright MCP 0.0.88 at user scope |
| Review | Independent read-only review: "request changes" (2 blocking). Fixed in the same change: the project's own screens only in authorized local or staging environments, third-party pages read-only in step 5 (GOV-AUTH-003); declared output `docs/reviews/ux-audit/` for screenshots and snapshots (GOV-AUTH-001); AI-LLMSEC-014 cited; evidence wording aligned with UX-UI-011 ("or"); K111 claims marked verified or not; K111 in `related` of K079 and K043 |

**Deviations from the pack:** P1 item 8 said "public pages"; narrowed to third-party pages in step 5, because GOV-AUTH-003 allows dynamic tests of the project only in authorized local or staging environments. P1 item 3 said "a screenshot and an accessibility snapshot"; implemented as "or", matching UX-UI-011. P1 item 9 said "Outputs unchanged"; an evidence output row was added, as GOV-AUTH-001 requires. Additions not in the pack: step 1 forbids opening `.env*` and credential files (AI-LLMSEC-003, AI-LLMSEC-014); step 5 is read-only on third-party sites (no sign-in, forms or accounts), says a visually striking marketing site is not a reference for a data-heavy tool, and asks to note what would not fit; the governing-rules table also lists GOV-AUTH-003 and AI-LLMSEC-003, which the procedure cites. The installed `~/.claude/engineering-harness/AGENTS.md` K079 row was updated in place; the generator cannot reproduce that copy (harness note 20261218-140844).

## D-73 — UX design gates: scored verification, visual regression, machine-readable tokens (2026-12-18)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/ux-design-gates-pack.md` · **Decision:** "Approve D-73 as proposed" (so UX-UI-013 MUST and the 1–5 rubric with pass at 3); approval expires "End of today" (2026-12-18 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-18T14:14-05:00), the message time was not available.

| Item | Done |
|---|---|
| K043 2.0.0 → 3.0.0 | UX-UI-013 MUST (the verifier scores against design criteria with thresholds and evidence; below threshold returns the task; taste criteria advisory). UX-DS-003 SHOULD (one machine-readable token source; DESIGN.md where the project has none; Checks CHK-DESIGN-TOKENS). Origin: new. Gaps list narrowed |
| K079 1.1.0 → 1.2.0 | Discovery reads the token source and design criteria; Roles: the verifier applies UX-UI-013 and attaches the two new checks; INFO section "Design criteria (default rubric)" (nine criteria, 1–5, pass at 3; accessibility failures always fail; distinctiveness and generic-pattern detection advisory); governing-rules table and skill block |
| K111 1.4.0 → 1.5.0 | Group "Design quality gates": Playwright `toHaveScreenshot`, `@google/design.md`, Impeccable (advisory), Lighthouse CI (no public upload); candidates `mcp-accessibility-scanner`, Chromatic MCP, Argus, `watchr-mcp`; rejected `axe-devtools-mcp`, `frontend-design-loop-mcp` |
| K100 2.4.0 → 2.5.0 | CHK-UI-VISUAL-REGRESSION and CHK-DESIGN-TOKENS, both report-only, new in D-73; no checker code |
| Gap register | GAP-UXSPEC: token item narrowed (single source now UX-DS-003) |
| Not adopted | Plugin packaging (D-72 kept the workflow in the KB; AI-INSTR-001), originality as a hard gate (GOV-PRIN-018), unpinned installs (AI-LLMSEC-005), a file-write visual-regression hook |
| Review | Independent read-only review: "request changes" (3 blocking), fixed in the same change: rubric scale anchored at 1, 2, 3, 4 and 5 (UX-UI-013 needs a written scale); K111 claims kept to the pack's §F (Lighthouse CI `filesystem` only; no unverified version or "proprietary" wording); K100 "Before D-40" column "— (new, D-73)". Non-blocking points also fixed: CHK-UI-VISUAL-REGRESSION needs an authorized environment and forbids `--update-snapshots` by the verifier; the accessibility row cites UX-UI-013 instead of UX-A11Y-002; colour-and-token criterion NOT_APPLICABLE without a token source; Lighthouse partial-coverage caveat; Impeccable engine pinning marked not verified. Open: a K082 verifier does not load K043, K044 or the K079 rubric (proposed in D-74). `kb_check.py`: 24 pass, 0 fail |

**Deviations from the pack:** the rubric scale anchors (1–5 wording) and the NOT_APPLICABLE note were added to meet UX-UI-013 and GOV-PRIN-007; the CHK-UI-VISUAL-REGRESSION condition gained the GOV-AUTH-003 and `--update-snapshots` sentences; the Impeccable row notes that it installs at run time.

## D-74 — UX design operations: round outcomes, baselines, scope and budget, fixtures, K082 loads UX rules (2026-12-18)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/ux-design-operations-pack.md` · **Decision:** "Approve D-74, option a" (P1, P2, P3, P3b, P4; no Claude Code plugin); approval expires "End of today" (2026-12-18 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-18T14:20-05:00), the message time was not available.

| Item | Done |
|---|---|
| K043 3.0.0 → 4.0.0 | UX-UI-014 MUST: a visual-regression baseline changes only in an approved task that names the screens and why; the verifier never updates one; an unexplained baseline diff is a regression. Origin: new |
| K079 1.2.0 → 1.3.0 | Step 2 fixture safeguard (test account without destructive permissions, seeded synthetic data, flag states; no destructive action, GOV-AUTH-003); step 3 questions on themes, localization (expansion, truncation, right-to-left) and Core Web Vitals (no KB rule names them; thresholds only where documented, QA-NFR-001); Roles gains round outcome (K013 PASSED, FAILED, BLOCKED, NOT_RUN, INCONCLUSIVE, mapped to `verification_outcome`; functional tests decide whether journeys work), Scope and budget (INFO), and token changes; governing-rules table and skill block gain UX-UI-014 and QA-NFR-001 |
| K100 2.5.0 → 2.5.1 | CHK-UI-VISUAL-REGRESSION condition: a changed baseline file is reported unless an approved task names it |
| K082 1.3.0 → 1.4.0 | P3b (from the D-73 review): for a UI task, required context adds K043, K044 and the K079 Roles and rubric sections; verification step 4 applies UX-UI-009, UX-A11Y-002 and UX-UI-013, records the round outcome and never updates a baseline (UX-UI-014); governing-rules table, skill block and `related` updated |
| P4 pilot | Approved, not run: the repository is chosen by the owner at run time, and this approval expires today. A later run needs a new approval naming the repository and expiry |
| U1 | Option a: no Claude Code plugin; AGENTS.md routing to K079 stays. Generated-adapter option (b) not pursued |
| Review | Independent read-only review (CQ-REVIEW-007): request changes, 2 blocking, 9 non-blocking. Fixed: K082 loads the K079 Roles section and records the round outcome (B1); FAILED narrowed to a failed required check or a criterion below threshold, review items and advisory criteria never fail a round (B2); unaffected criteria NOT_APPLICABLE instead of skipped scoring (N1); a reached limit stops and escalates (N2); round results mapped to `verification_outcome`, NOT_RUN named, GOV-EVID-001 and GOV-PRIN-010 cited (N3); K082 cites UX-UI-014 (N4); K100 says "screenshot mismatch" (N6); drift defined as a value bypassing the token source (N7); PERF-ENG-005 cited (N8). N5 (conditional context load has no convention and is invisible to skill blocks) recorded as a harness note, not changed. Re-review per CQ-REVIEW-008: approve. Its optional points applied: the Done rows updated, INCONCLUSIVE mapped like BLOCKED (re-checked in the D-75 review) |
| Deviations from the pack | Round outcome defines FAILED and the mapping to `verification_outcome` (the pack defined only PASSED and BLOCKED); "Baselines follow UX-UI-014" added to Token changes; the budget limit escalates instead of "reported, not fixed"; K082 also loads the K079 Roles section |

## D-75 — UX reference library K112: researched interface patterns with provenance (2026-12-18)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/ux-reference-library-pack.md` · **Decision:** "Approve, seed ~12 (Recommended)" (P1–P4, U1 option a); approval expires "End of tomorrow" (2026-12-19 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-18T14:26-05:00), the message time was not available.

| Item | Done |
|---|---|
| K112 1.0.0 (new) | `kb/08-references/ui-pattern-library.md`: usage, entry format (fields, evidence types, `verified` and `needs-review`, *(guidance)* marker for unsourced text), Index, 13 entries; no rules; catalog entry added |
| Seed entries | 13 entries, every one `verified` from public sources read 2026-12-18 (research session read-only; author spot-checked 19 quotes against live pages; Carbon cited at pinned commit 5e9cd1d of its website source): dashboards 2, onboarding 1 (`published-secondary`), forms 3, data tables 3, navigation 1, mobile apps 2, component patterns 1. Dropped as unsourced: Linear settings replacing the sidebar and "tabs not routes"; "3–5 tabs"; the Notion "three zones" framing (reframed as private, shared and utility sections); a hero layout for landing pages |
| K079 1.3.0 → 1.4.0 | Step 5 reads K112 first, cites entry IDs (the entry's sources and `last_reviewed` are its UX-UI-012 record), proposes new entries through a harness note; `depends_on`, Required context and skill block gain K112 |
| K100 2.5.1 → 2.6.0 | CHK-KB-UXREF, report-only (WARN), implemented in `kb_check.py` with a self-test |
| Prompt injection seen (AI-LLMSEC-001) | linear.app pages carry a "For agents" block asking agents to connect to the Linear MCP server; the research session also reported an agent setup block on a Stripe docs page, which the author could not confirm. Not followed; recorded in the entries |
| Deviations from the pack | K112 goes into K079 `depends_on` and Required context, not the governing-rules table (rules only) or `related`; 13 entries, not about 12, and landing pages has none although U1 (a) said at least one per category (no source found, GOV-PRIN-002); K112 approved at 1.0.0 directly; Index has one row per category; coverage note folded into Usage; the check also validates IDs, values, dates, uniqueness and the Index; a failing self-test FAILs the run (a broken checker is not report-only) |
| Review | Independent read-only review (CQ-REVIEW-007): request changes, 2 blocking. Fixed: Carbon cited per file at a pinned commit (B1); Linear icon and separator claims moved to the URL that states them (B2). Non-blocking applied: UX-UI-012 record sentence in step 5; check catches empty fields, future dates, "http" without a URL, duplicate IDs, entries missing from the Index, zero entries, and its self-test checks each message; Reforge credited for the onboarding stages; PatternFly, Stripe, Apple and modal-dialog citation fixes; K112 cites UX-UI-012 instead of paraphrasing it; D-74 round outcome says "blocker or reason". Re-review per CQ-REVIEW-008: approve, all findings resolved; its nits applied (guidance marker placement, Stripe wording here, the check also reports Index IDs with no entry) |
| Status | Done 2026-12-18; nothing committed |

## D-76 — Agent spend governance: model tiers, session hygiene, fan-out limits, spend review (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/agent-spend-governance-pack.md` · **Decision:** "Approve as recommended" (P1–P5; U1 option a with (b) as follow-up, U2 manual `ccusage`, U3 keep "Auto"); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:29-05:00), the message time was not available.

| Item | Done |
|---|---|
| K053 1.0.0 → 1.1.0 | New section "Agent spend": AI-SPEND-001…005 (Origin: new, domain AI-SPEND); AI-ORCH-001 field list gains model tier and run limits |
| K054 1.1.0 → 1.1.1 | AI-LLMSEC-009 note: task limits in the assignment record, session-wide limits in the owner's config |
| K113 1.0.0 (new) | `kb/04-profiles/claude-code.md`: Claude Code profile, AI-CLAUDE-001…004, facts verified 2026-12-22 against code.claude.com docs and support article 12429409; catalog entry added |
| P4 | Spend section added by hand to the WSL and Windows user `CLAUDE.md` files (owner said "Save it", then asked for Windows too) |
| P5 / U1–U3 | No helper script (U2); monthly cap only, the proxy's daily-budget ability unknown (V6, U1 b follow-up); "Auto" model option kept (U3) |
| Deviations from the pack | AI-SPEND-001 says "owner's config", not "project's owner artifact"; AI-SPEND-005 drops "fixed" and the Windows/WSL example; AI-ORCH-001 says "run limits" for "budget"; P3 became four normative profile rules, and AI-CLAUDE-001 (MUST on user settings) overlaps P4; K113 approved at 1.0.0 directly; AI-CLAUDE-002 scoped for forks after review |
| Review | Independent read-only review (CQ-REVIEW-007): request changes, 1 blocking, 7 non-blocking. Fixed: forks cannot set a model, so AI-CLAUDE-002 limits forks to when the parent tier is right (B1); verbatim costs.md quote (N1); `ccusage` cost class "not verified" (N2); AI-SPEND-004 row in Implements (N3); `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` cited in AI-CLAUDE-002 (N4); "for example K113" in K053 (N5); deviations recorded (N6); AI-CLAUDE domain (N7) |
| Re-review | Per CQ-REVIEW-008: approve, all findings resolved; its nit applied (FORCE exceptions are those sub-agents.md lists, forks included) |
| Version correction (D-82) | MINOR bumps for new MUST rules in this entry are superseded by D-82 (K001 §2.1); current versions are in the D-82 entry |
| Status | Done 2026-12-22; nothing committed. Installed `~/.claude/engineering-harness/AGENTS.md` refreshed from the worktree KB before merge, at the owner's request |

## D-77 — Harness inbox 2026-12-22: CI outages, reviewer independence, gate enforcement, repository rules, tooling (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-pack.md` (54 harness notes, 2026-12-10 to 2026-12-22) · **Decision:** "Approve as recommended" (G1–G3, G4a, G4c, G6–G12 approved; G4b option (a), no change; G5 rejected; dispositions agreed); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:46-05:00), the message time was not available.

| Item | Done |
|---|---|
| K024 1.1.0 → 1.2.0 | CQ-REVIEW-010 (new MUST): local CI run from the workflow when the platform cannot run, merge on a green platform run or the owner's waiver (G1); CQ-REVIEW-002 note: no approval conditional on a re-run (G1); CQ-REVIEW-007 note widened to a reviewer-started fix session, override recorded with the owner's words (G2); CQ-REVIEW-009: host enforcement checked, approvals read back, failed commands reported (G3) |
| K053 1.1.0 → 1.2.0 | AI-INSTR-003 (new MUST): instruction files of the repository acted in, from its default branch; stricter rule where a worktree copy differs (G4a); AI-ORCH-001 file item gains a writable location checked before handoff; AI-ORCH-003: refused file tools are not bypassed through other tools (G6) |
| K011 2.1.0 → 2.2.0 | GOV-AUTH-014: "single use" expiry, end of local day, consumed when the operation runs (G4c) |
| K082 1.4.0 → 1.5.0 | Green step runs the whole service-free merge gate per batch (G7); verifier step 2 cites CQ-REVIEW-010; UI-task context moved into a "Conditional context" table (G12b) |
| K045 3.1.0 → 3.2.0 | QA-STRAT-013 (new SHOULD): no absolute wall-clock bounds in tests (G8) |
| K100 2.6.0 → 2.7.0, `check_project.py` | CHK-SRC-INVISIBLE, report-only, with self-test (G9) |
| K113 1.0.0 → 1.1.0 | "Plugins and hooks" section: pin by `sha`, `claude plugin validate`, where installs are recorded; facts checked 2026-12-22 against code.claude.com/docs/en/plugins/ (G10a) |
| K111 1.5.0 → 1.6.0 | Rows "Running CI jobs locally" (G1) and "Responsive capture at small viewports" (G10b) |
| K064 1.0.1 → 1.1.0, K065 1.0.0 → 1.1.0 | Vercel: env file written by the link step, observed, not verified against docs (G10c); Next.js: dev servers on one host share cookies across ports (G10d) |
| K043 4.0.0 → 4.0.1, K001 1.0.0 → 1.1.0, `gen_adapters.py`, `kb_check.py` | UX-UI-012 note (G12c); K001 §5.1 conditional context convention and its check (G12b); `gen_adapters.py --global` writes the installed global AGENTS.md exactly (G12a) |
| G11 | Section "Desktop app and WSL repositories" (items 1–4, pack text) added to the WSL user `CLAUDE.md` |
| Not done | G4b option (a): no change; G5 rejected; N07 and N36 stay deferred |
| Deviations from the pack | G2: owner-directed reviewer fixes were already in the CQ-REVIEW-007 note (D-71, G12b), so G2 widens that note instead of adding a sentence to the rule; the note is not exported to the adapters. G4c: consumption recorded in `conditions` and the executing task or run record, since the approval schema has no field for it. CQ-REVIEW-002's statement gains a cross-reference to CQ-REVIEW-010. MINOR bumps for new MUST rules follow the D-71 and D-76 practice, which differs from K001 (harness note recorded) |
| Review | Independent read-only review (CQ-REVIEW-007): approve, no blocking comments, 8 non-blocking. Applied: check message cites GOV-PRIN-011 and the docstring lists the check (N1); where "single use" consumption is recorded (N2); CQ-REVIEW-002 cross-reference, and CQ-REVIEW-010 in K082's governing rules and skill block (N5); D-77 in K024 and K011 sources (N6); approval sentence removed from the G4b option text (N7). Recorded, not changed: N3 and N4 as harness notes; N8 (installed copy's two leading blank lines) goes away when the installed copy is regenerated with `--global` |
| Notes | 54 handled notes moved to `processed/`; 10 notes that arrived during phase 2 and the 2 new notes from this review stay in the inbox for the next review |
| Version correction (D-82) | MINOR bumps for new MUST rules in this entry are superseded by D-82 (K001 §2.1); current versions are in the D-82 entry |
| Status | Done 2026-12-22 |

## D-78 — Grilling skill: interview the owner to settle decisions before commitment (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/grilling-skill-pack.md` · **Decision:** "Approve as recommended" (P1–P3, drafted as D-77; renumbered D-78 at merge because D-77 was taken by the harness inbox decision merged meanwhile; U1 option a symlink, U2 no `/grill-me` alias, U3 no K070 change); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:50-05:00), the message time was not available.

| Item | Done |
|---|---|
| P1 `.claude/skills/grilling/` (new) | `SKILL.md` with a K096 skill block (SKILL-GRILLING) and `LICENSE-upstream`; adapted from `skills/productivity/grilling/SKILL.md` in github.com/mattpocock/skills at commit 6634aff3416b6cd9cc6ac825ab68349096ff35eb, MIT, Copyright (c) 2026 Matt Pocock; licence text kept verbatim. Not a K087 dependency: nothing installed, the harness owns the adapted text |
| P3 K083 1.0.0 → 1.1.0 | Step 8: clear open owner decisions with the grilling skill in record mode and cite its record; Outputs: optional grilling record row |
| Checks | `kb_check.py`: 25 pass, 0 fail; CHK-KB-SKILL-BLOCKS counts 2 repository skill blocks. Adapters regenerated |
| P2 | Symlink `~/.claude/skills/grilling` → main checkout `.claude/skills/grilling`, after merge |
| Inbox | Gap note of 2026-12-22 (REQ-ENG-003) answered by this decision; moved to `processed/` at the last step |
| Deviations from the pack | Record mode is opt-in: default chat-only; record only when the active playbook declares the record (K083) or the owner asks in their own message (pack said "default record inside a project"). Description and when_to_use narrowed to an explicit owner request or K083 step 8 (pack also listed "interview me", "poke holes"). Fact-finding subagents need an assignment record, run limits (default 20 tool calls, 10 minutes), a read-only agent type or tool list, and non-mutating commands only. K083 step 8 says "may" and where the skill lives. ADR drafts use K013 `adr_status` PROPOSED |
| Review | Independent read-only review (CQ-REVIEW-007): request changes, 1 blocking (record mode wrote outputs no playbook declared, GOV-AUTH-001/002), 6 non-blocking; all fixed. Re-review (CQ-REVIEW-008): approve, 2 non-blocking nits, both applied |
| Security review | Separate CQ-REVIEW-004 pass: request changes, 1 blocking (unbounded fact-finding subagents, AI-ORCH-001, AI-LLMSEC-002/009), 3 non-blocking; all fixed. Re-review: approve, 2 non-blocking, both applied; second re-review: approve, none open |
| Status | Done 2026-12-22 at the owner's go-ahead ("Commit, merge, link"): merged to `main` (908c3cc), kb_check 25 pass, 0 fail on `main`; P2 symlink `~/.claude/skills/grilling` → main checkout `.claude/skills/grilling` created; gap note moved to `processed/`. Not pushed |

## D-79 — Harness trials: evidence basis for harness changes, edit effect vocabulary, optional base-versus-candidate trial (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/harness-trials-pack.md` (1 harness note of 2026-12-22, kind `gap`; read of an external research project, Harness², Apache-2.0) · **Decision:** "Approve as recommended" (P1–P4 approved; U1 option a, U2 option a, U3 a synthetic repository named at the first trial); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:53-05:00), the message time was not available.

| Item | Done |
|---|---|
| K013 1.0.0 → 1.1.0 | New vocabulary `edit_effect` (HELPED, HURT, NO_OBSERVED_EFFECT, CONFOUNDED) in `vocabularies.json`, `classification-vocabularies.md` and `common.defs.schema.json` (P1) |
| K053 1.2.0 → 1.3.0 | AI-INSTR-004 (new MUST): a proposed harness change states its evidence basis (reported, observed, trial); trial rows carry an `edit_effect`; CONFOUNDED-only support is presented as unproven; a trial never approves or applies a change (P2) |
| `harness-review` skill | Optional Trial section (two `run_session.py` runs, blind read-only comparison, record, budget), only when the owner asks and names the test repository (P3); Evidence basis column in pack section 3 (P4); skill block gains AI-INSTR-004, AI-SPEND-001, AI-SPEND-004, K053 and two prohibited actions |
| Adapters | `dist/adapters` regenerated; `kb_check.py` 25 pass, 0 fail |
| Not done | No trial run: none was requested and no test repository is named (U3) |
| Deviations from the pack | D-77 and then another D-78 landed on `main` while this change was drafted and applied: renumbered D-77 → D-79, AI-INSTR-003 → AI-INSTR-004, K053 bump 1.2.0 → 1.3.0, content unchanged. `edit_effect` also added to `common.defs.schema.json` (CHK-KB-VOCAB-SYNC). AI-INSTR-004 says "a base-versus-candidate trial ran" instead of "the procedure in P3 ran" |
| Review | Independent read-only review (CQ-REVIEW-007, top tier): approve, no blocking comments, 6 non-blocking. Applied: wording deviation recorded (N4); this entry and the note move in the same commit (N5); K053 added to the skill's `required_context` and `depends_on` (N6a). Recorded as harness notes, not changed because they go beyond the approved text: N1 (a single pair of runs is always CONFOUNDED under the approved default, `wrong-rule`), N2 (trial runs also load the installed global adapter, `gap`), N3 (`run_session.py` has no model option, `tool`). N6b (comparison on the standard tier) kept as approved |
| Notes | The 2026-12-22 `gap` note moved to `processed/`; the three review notes stay in the inbox |
| Version correction (D-82) | MINOR bumps for new MUST rules in this entry are superseded by D-82 (K001 §2.1); current versions are in the D-82 entry |

## D-80 — Run cleanup and resource reconciliation: run manifest, safe removal, cleanup report, run_cleanup.py (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/run-cleanup-pack.md` · **Decision:** "Approve with P5 now" (the pack was prepared as D-76; renumbered D-80 at merge because D-76 to D-79 were taken on `main` by other branches the same day) (P1–P4 as proposed, and P5 `kb/tools/run_cleanup.py` built in this change); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:39-05:00), the message time was not available.

| Item | Done |
|---|---|
| K053 1.3.0 → 2.0.0 | AI-ORCH-008 MUST (run ID and resource manifest from the first created resource), AI-ORCH-009 MUST (reconcile at the end of every run; remove only manifest-listed temporary resources that pass four checks, with non-forcing commands; never unscoped cleanup; manifest entries are covered by the run's approval, anything else needs GOV-AUTH-005 and GOV-AUTH-007), AI-ORCH-010 MUST (T10 cleanup report before the run ends). Origin: new |
| K082 1.5.0 → 1.6.0 | Finalize step for implementer (step 8) and verifier (step 7); manifest recording in "Both roles"; verifier's throwaway worktree recorded; Approver names target branch, deliverable branch and persistent resources; outputs gain T10 and the manifest; completion criterion and skill block; K053 in `depends_on` and Required context |
| K099 1.1.0 → 1.2.0 | T10 — Cleanup report (header, resource table, removed, kept on purpose, could not identify or remove, manual steps, limitations) |
| K100 2.7.0 → 2.8.0 | CHK-RUN-CLEANUP, report-only, new in D-80; T10 written by `run_cleanup.py` meets two of its conditions by construction |
| P5 `kb/tools/run_cleanup.py` | New, standard library only: `init`, `record`, `reconcile` (dry run unless `--apply`), T10 writer, self-test wired into `kb_check.py` (CHK-KB-PROJECT-CHECKS). `run_session.py` creates the run ID and manifest, names both in the prompt, and writes a dry-run T10 after the session ends for any reason. Allowlist templates allow `run_cleanup.py` |
| Evidence | Self-test: git worktrees and branches in a temporary repository (clean, dirty, unrecorded ignored files, unmerged, deliverable, main, tag with a branch's name), scratch paths, a live process, Docker against a fake binary; each review fix mutation-tested (removing it fails the self-test, except two where a second safeguard still keeps the resource). Live Docker 29.10.1 run on a throwaway Compose project named from the run ID: container, network, declared volume (removed by `down -p` without the Compose file) and a labelled volume removed; nothing else touched. `run_session.py` run end to end with a stand-in `claude` command, including a corrupted manifest. `kb_check.py`: 25 pass, 0 fail |
| Review | Independent read-only review (CQ-REVIEW-007): request changes, 3 blocking. Fixed: a missing docker binary was reported "already removed" (now kept, "docker unavailable"); a Compose project recorded by mistake could be brought down (now kept unless named from the run ID); a reconcile error in `run_session.py` lost the session record (now caught, error note written). Non-blocking fixed: no repository-wide `git worktree prune`; process identity adds start time; deliverable worktree kept; merge check uses `refs/heads/`; "Already gone" separate; one-line refusal messages; scratch directory and nested `.git` guards; clear exits in `run_session.py`. Re-review per CQ-REVIEW-008: approve; its nits applied (self-test message, case-insensitive "not found", scratch check before the manifest is created) |
| Deviations from the pack | AI-ORCH-010 no longer runs `git worktree prune` (the pack's text): the review showed it is repository-wide and drops the records of worktrees the run does not own, such as ones Windows git created; the run instead confirms with `git worktree list` that its removed worktrees are gone. Compose projects are named `<run-id>` or `<run-id>-<suffix>`, not `h-<run-id>` (run IDs from `init` already start with `h-`). `reconcile` removes nothing without `--apply` (the pack said "supports `--dry-run`"). T10 gains an "Already gone" column. Process cleanup signals only the recorded PID, never its children or SIGKILL |
| Merge | Rebased onto `main` after D-76 (agent spend) and D-77 (harness inbox 2026-12-22): K053 keeps AI-ORCH-008…010 after AI-ORCH-007 and before the "Agent spend" section; K082 keeps D-77's verifier step 2 and adds the manifest sentence to step 3; versions continue from `main`. D-77's "never run `git worktree prune`" in the owner's CLAUDE.md agrees with AI-ORCH-010. Rebased again after D-78 (grilling skill) and D-79 (harness trials): D-79 also changed K053 (1.3.0, AI-INSTR-004), so K053 goes 1.3.0 → 2.0.0 and keeps its sources and related entries. Evidence basis (AI-INSTR-004): `observed` (self-test with mutation checks, two live Docker runs, a `run_session.py` run with a stand-in CLI, two independent reviews); no trial ran. Re-review of the rebase per CQ-REVIEW-008: approve, 0 blocking; its notes applied (pack note, Status row, K082 report format names T10) |
| Not done | The installed `~/.claude/engineering-harness/AGENTS.md` is regenerated after merge (`gen_adapters.py --global`, D-77) |
| Status | Done 2026-12-22 |

## D-81 — Security audit skill adoption (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-2-pack.md` (1 harness note, 2026-12-22, scoped by the owner to this item) · **Decision:** "Approve all" (G1–G5); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:53-05:00), the message time was not available.

| Item | Done |
|---|---|
| K111 1.6.0 → 1.7.0 | Security row "Code-level vulnerability hunt (agent skill)": Cloudflare `security-audit` skill pinned to commit `ff8913c`, optional, never a merge gate, container, AI-SPEND-004 concurrency, top tier, paid model usage disclosed (G1) |
| `discovery/registers/dependencies/DEP-H001.json` | Dependency record for the skill (AI-LLMSEC-005, K087); passes CHK-SCHEMA-VALID (G1) |
| K072 1.0.0 → 1.1.0 | Procedure step 2a: optional code-level hunt, output to scratch, OSV only with the owner's agreement, results validated under K075 (G2) |
| K073 1.0.0 → 1.0.1 | Step 3 pointer to K072 step 2a; six-phase mode is a dynamic test (G2) |
| K075 1.0.0 → 1.0.1 | Mapping of the skill's verdicts to validation input, no new K013 values (G2) |
| K024 1.2.0 → 1.2.1 | CQ-REVIEW-004 note: the skill's diff review may supply evidence; no CI job before a pilot (G3) |
| K039 2.0.0 → 2.1.0 | SEC-TM-012 (new SHOULD): review guidance in the threat model (G4) |
| G5 | Pilot approved to run when asked; it needs the repository named at run time and an approval in force then |
| Deviations from the pack | `main` gained D-77 after drafting: K111 started at 1.6.0 (pack said 1.5.0) and K024 at 1.2.0 (pack said 1.1.0); same bump kinds applied. The pack's "SEC-TM-0nn" is SEC-TM-012. Wording: K072 step 2a sends the tool's questions for the owners to "limitations and open questions" (pack: "open questions") and adds "K075 maps the tool's verdicts"; the K111 row says "with links resolved" (pack: "no symlink") and "the agents per fan-out of the owner's config" (pack: "at most 5 agents", the value AI-SPEND-004 sets) |
| Not verified | Whether the skill's runner logs each tool call (AI-LLMSEC-008); stated in the K111 row. The pinned scripts (`*.cjs`, `*.py`) were not reviewed as code, only the documentation read as data: AI-LLMSEC-005 review of the scripts is due before the first install |
| Review | Independent read-only review (CQ-REVIEW-007, opus subagent): request changes, 1 blocking, 6 non-blocking. B1 confirmed against upstream `UNIT-REVIEW.md` (second-check verdicts `confirmed`, `primitive`, `refuted`, `not-security`, `unclear`) and `diff-review/gate.cjs`. Owner approved corrections C1–C3 in session on 2026-12-22 ("Approve C1–C3"): C1 replaces the K075 verdict table per mode, maps `primitive` and `refuted`, and moves it out of the numbered list (B1, N2); C2 adds to SEC-TM-012 that an accepted kind is recorded against its residual risk, not dropped (N5); C3 adds container mount and network limits to the K111 row (N6). Applied as author with no change of meaning: deviations listed (N3), SEC-TM-012 Sources cite D-81 (N4), script review recorded as not done (N7). The pack keeps its original table with a correction note (GOV-PRIN-019) |
| Re-review | Per CQ-REVIEW-008, same reviewer, `0500dca..8098836`: approve, no blocking comments; B1 and N2–N7 resolved. Two new non-blocking label errors in the K075 table, confirmed against upstream and fixed at the owner's request ("Fix labels, then merge"), with a re-review of that commit before merge: `not-security` is unit review only (the diff-review gate emits `confirmed`, `refuted`, `unclear`); `holds_if` is also carried by the diff review (`diff-review/gate.cjs:376`). Treatment is unaffected |
| Renumbering | Approved and reviewed as D-78; D-78 to D-80 landed on `main` before the merge, so renumbered D-78 → D-81 in every file of this change; content unchanged |
| Evidence basis (AI-INSTR-004, added by D-79 after this pack was approved) | Observed: upstream files read at the pinned commit (licence, verdict names, runner default, OSV prompt) and confirmed by the independent review and its re-reviews of `8098836` and `e5bd9f7`. Reported: cost, time and accuracy figures are the vendor's own measurements. No trial ran |
| Notes | 1 handled note moved to `processed/` |
| Script review and install | Owner request in session on 2026-12-22 ("review the skill scripts and install it"). The 20 non-test scripts (about 11,100 lines) were reviewed for process starts, network, file writes, home-directory reads and dynamic code, and the process-starting files were read in full (`safe-git.cjs`, the launch and probe parts of `delegate/run-agents.cjs`, the fetch and unpack parts of `deps/scan-deps.cjs`). Result: no blocking issue. Node built-ins only; no `eval` or dynamic code. Git on the target runs only through `safe-git.cjs`, which turns off hooks, fsmonitor, external diff, filter and merge drivers and every transport through command-scope config. Network is only in `deps/scan-deps.cjs` (OSV and public registries), refused without `--yes`, and private packages are never sent. Claude Code reviewers start with Read, Grep and Glob only, `dontAsk`, Bash and web tools denied, and an empty strict MCP config. Writes go to the named output, reply and packet directories; home is read only for the MCP server names of opencode and Copilot configs. Each agent's raw event stream, including its tool calls, is kept beside its reply (`rawFile`); the runner adds no task ID (AI-LLMSEC-008 partly met). Non-blocking: (1) reviewer processes start `claude -p` without isolating user settings, so the user's hooks, plugins and global instruction files also load into each reviewer; a container without the home directory avoids it, as the K111 row requires; (2) source archives are downloaded whole into memory with no size limit or check against lockfile hashes; (3) reviewers inherit the full environment (read-only tools limit the exposure). The skill's 19 test files pass under Node v24.22.3; they were run in the scratch clone after this review. Installed with `cp -rL` to `~/.claude/skills/security-audit`: `diff -r` against the pinned clone shows no difference, no links; content hash (sha256 of the sorted per-file sha256 list) `e8777c157a17adda4d8e3552ea6242091212db52138bb3ef8866bb43da0e01ab` |
| Status | Done 2026-12-22 |

## D-82 — Harness inbox 2026-12-22 (fourth): pitfalls register, change notes, permissions, file roots, OWASP cheat sheets, obligations in statements, version numbers (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-4-pack.md` (12 harness notes, 2026-12-22; drafted as D-78) · **Decision:** "Approve as recommended" (G1–G8 approved, G9 option (a)), then "Do non-overlapping groups": this entry applies G3–G9 only. Approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:57-05:00), the message time was not available.

| Item | Done |
|---|---|
| Parallel work | While this pack was applied, other sessions took D-78 (grilling skill, this pack's G2, merged), D-79 (harness trials, this pack's G1, merged), D-80 (run cleanup, merged) and D-81 (security audit skill, this pack's N03, merged). Branch `harness-inbox-2026-12-22-5` holds another D-79 and renumbers when it merges (GOV-TRC-007). This pack was drafted as D-78, renamed `inbox-2026-12-22-4-pack.md`, and renumbered D-82 |
| K053 2.0.0 → 2.1.0 | AI-CONDUCT-004 (new SHOULD): project pitfalls register read before the first change (G3). D-80 had already taken K053 to 2.0.0 for its new MUST rules, which also covers the MUST rules added since 1.0.0 (G9) |
| K026 1.1.0 → 1.2.0 | REL-DEPLOY-002: change summary names user-relied behaviour changes with what, why and how to change it back; per-change note files where a release gathers many changes (G4) |
| K113 1.1.0 → 1.2.0 | "Permissions" section: rule order, scopes that cannot lift a higher deny, file-tool deny rules do not cover every shell command, non-interactive prompt handling; quotes checked 2026-12-22 against code.claude.com docs (G5) |
| K054 1.1.1 → 2.0.0 | AI-LLMSEC-015 (new MUST): adopted MCP servers and tools with file access are limited to explicit roots (G6). Not exported to the adapters: `kb/tools/adapters/manifest.json` lists AI-LLMSEC-001…010 only |
| K110 1.1.0 → 1.1.1 | OWASP Cheat Sheet Series pinned at commit 9b44ea2 (CC-BY-SA-4.0, GitHub API, 2026-12-22); cited by name and link only (G7) |
| K024 1.2.1 → 2.0.0 (after D-81's PATCH), K001 1.1.0 → 1.1.1 | CQ-REVIEW-007 owner-directed and reviewer-started fix sentences moved from the Note into the statement, wording unchanged (G8); K001 §3: a Note never adds an obligation (G8); K024 MAJOR per G9 |
| K011 2.2.0 → 3.0.0 | Corrective MAJOR per G9 (GOV-AUTH-014 obligations added in D-71 and D-77) |
| Version corrections (G9) | D-71, D-76, D-77 and D-79 bumped MINOR for new MUST rules; K001 §2.1 calls for MAJOR. Corrected here for K024 and K011 (the approved list) and K054; K053 reached 2.0.0 through D-80. Other documents with MINOR bumps for new MUST rules in those entries keep their versions; a harness note of 2026-12-22 (kind `wrong-rule`, in the harness inbox) records them |
| Deviations from the pack | AI-CONDUCT-004 and AI-LLMSEC-015 reworded slightly ("Extends" became "applies"), meaning unchanged; G1 and G2 not applied here (parallel sessions, owner: "Do non-overlapping groups") |
| Review | Independent read-only review (CQ-REVIEW-007): request changes, 3 blocking: ID taken on `main` (fixed: D-82), stale parallel-work row (rewritten), G9 corrections unrecorded (row above). Non-blocking applied: pack header and duplicate approval sentences, rows for G3–G9, wording deviations listed. Recorded, not changed: K001 §3 sentence wording |
| Re-review | Per CQ-REVIEW-008: request changes, 1 blocking (`main` moved to D-80 during the fix). Fixed: merged `main` at 01f13d6; K053 2.0.0 → 2.1.0 on top of D-80; parallel-work row says D-80 merged; harness note location named; pack says G1 and G2 were applied as D-79 and D-78. Staged tree differs from `main` only in the 12 D-82 files; kb_check 25 pass, 0 fail |
| Notes | 9 notes moved to `processed/`; N01, N02 and N03 had already been moved by the sessions that handled them. 6 newer notes stay in the inbox |
| Status | Done 2026-12-22 |

## D-83 — Harness inbox 2026-12-22 (5): candidate closure, severity calibration, agentic DAST tool (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-5-pack.md` (2 harness notes of 2026-12-22, from a review of the open-source agentic pentest tool Strix at commit 60da59c) · **Decision:** "Approve both" (G1 and G2); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:59-05:00), the message time was not available.

| Item | Done |
|---|---|
| K012 1.1.0 → 2.0.0 | GOV-EVID-018 (new MUST): every candidate an agent raises ends as a finding (CONFIRMED, or LIKELY / INCONCLUSIVE / UNVERIFIED with the missing evidence), as ruled out with a named control, its location and path evidence, or as not assessed here (out of scope, or handed to a named playbook); GOV-EVID-019 (new MUST): severity rates the demonstrated weakness, and an unproven finding records the severity it would have if its missing step were proven (G1, as applied after review) |
| K025 1.0.0 → 1.0.1 | GOV-EVID-018 row in "Governance rules that apply here" (G1) |
| K111 1.7.0 → 1.8.0 | Security row "Agentic DAST and pentest" (Strix, optional, report-only, authorized environments only) and its conditions note: pinning, telemetry off, data to the LLM provider, egress limits, credentials, run limits, output through K075 and K082, no `npx skills add` (G2) |
| Not done | No Strix profile (GOV-PROF-001: no project uses it yet); fix verification already covered (GOV-EVID-006, QA-STRAT-007, SEC-BASE-006); K073 wiring and a K100 check wait for a first report-only pilot |
| Deviations from the pack | Renumbered D-78 → D-79 → D-83 and the pack renamed from `inbox-2026-12-22-2-pack.md` to `-5-pack.md`: each was taken on `main` while this work was pending. Both rules cite the pack in Sources and carry an approval Note (K001 convention). After review: GOV-EVID-018 also allows UNVERIFIED findings and a "not assessed here" outcome (out of scope, or handed to a named playbook), lets one-root-cause candidates share an outcome, and aligns K075 FALSE_POSITIVE with the ruled-out bar; GOV-EVID-019 no longer waits on reachability, covers failure paths, and records the severity a finding would have if its missing step were proven; the K111 conditions add egress enforced outside the sandbox and host services blocked, a disposable target with rate limits or D-31 authorization and recorded run conditions, clean-export source runs, `strix_runs/` as sensitive, `--instruction-file`, image digest via `STRIX_IMAGE`, dependency hashes, headless runs, whole-run budget, MCP and skill-directory limits, and no `strix cloud` without approval |
| Review | Independent read-only review (CQ-REVIEW-007, top tier): general and security pass (CQ-REVIEW-004) both request changes, 5 blocking (GOV-EVID-018 had no outcome for untested or out-of-scope candidates; GOV-EVID-019 conflicted with LIKELY findings needing a severity; sandbox egress and host access, destructive or high-rate runs, and secret files in source runs understated, GOV-AUTH-003, GOV-PRIN-017, AI-LLMSEC-010), 12 non-blocking; fixed in 9159f15. Re-review (CQ-REVIEW-008): approve both, 4 non-blocking; applied: FALSE_POSITIVE sentence made a requirement, would-be severity goes in the finding's description, `strix_runs/` wording no longer claims unverified content. The owner's confirmation of the revised wording is recorded in the Owner confirmation row. Second re-review of the merge commit a99ba4f (CQ-REVIEW-008, renumbering, versions, conflict resolution): approve, no blocking, 4 non-blocking; applied: Item row describes the applied rules, this row's stale "Open" removed, evidence basis added to the pack's correction note; recorded, not changed: the pack keeps the approved wording and version table |
| Versions | The pack proposed K012 1.2.0 (MINOR) and K111 1.7.0. At merge, D-82 (G9) had applied K001 §2.1, so K012 is 2.0.0 (MAJOR, two new MUST rules); D-81 had taken K111 1.7.0, so K111 is 1.8.0 |
| Evidence basis (AI-INSTR-004, added on `main` after drafting) | `reported`: two harness notes of 2026-12-22 from a read-only review of the upstream repository (README, `docs/` and code at commit 60da59c); no trial ran |
| Notes | 2 handled notes moved to `processed/`; the other pending notes stay in the inbox |
| Owner confirmation | The rule and K111 wording changed after approval (review fixes). The owner confirmed the revised wording in session on 2026-12-22 ("Confirm and merge"), within the approval's expiry; granted_at is the system clock (2026-12-22T15:10-05:00), the message time was not available |
| Status | Done 2026-12-22: merged to `main`. Not pushed |

## D-84 — OWASP sources: Cheat Sheet Series pin and mapping, Top 10:2025 CWE data, Nettacker, Go deferred, WSTG v5 watch (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/owasp-sources-pack.md` (2 harness notes of 2026-12-22, kinds `gap` and `tool`, and the owner's question on five OWASP repositories) · **Decision:** "Approve as recommended" (P1 option a, P2, P3, P4 option a, P5 option a); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T14:53-05:00), the message time was not available. **ID:** the pack was drafted as D-77, which another inbox run took first. At apply time D-78 to D-83 were merged by other sessions first, so this change was renumbered D-84 after the independent review (B1). D-82 (fourth inbox run) handled the same two notes: it pinned the Cheat Sheet Series in K110 with per-rule citations deferred, and rejected the Nettacker and Go note for now. Asked how to reconcile, the owner chose "D-84 supersedes": D-82's pin row stays, its deferral note points to the mapping below, and the Nettacker row is added.

| Item | Done |
|---|---|
| K110 1.1.1 → 1.2.0 | Cheat Sheet Series pin row from D-82 kept (same commit `9b44ea2`); its "per-rule citations later" clause now points to the mapping below (owner: D-84 supersedes D-82's deferral); Top 10 row gains commit `3a31f35` of OWASP/Top10; WSTG row gains the v5 watch note (P5 a); new section "OWASP Top 10:2025 → CWE data"; new section "Rule → Cheat Sheet mapping (D-84)", analyst mapping, 86 unique names, each checked to exist at the pinned commit |
| Data file (new) | `kb/08-references/top10-2025-cwe.json`: 249 CWEs, one category each, from the ten category pages, each checked against its SHA-256 by `kb/tools/build/gen_top10_cwe.py` (new); the counts per category equal the "CWEs Mapped" figures on the pages; the data agrees with the seven CWEs verified by hand under D-33 |
| K032 1.0.0 → 2.0.0 | SEC-BASE-001 list gains "OWASP Cheat Sheet Series, pinned by commit in K110, as implementation guidance" |
| K111 1.8.0 → 1.9.0 | Optional row: OWASP Nettacker (owner: D-84 supersedes D-82's "rejected for now"), authorized local or staging targets only, never in CI by default, brute-force and flooding modules only under GOV-AUTH-003 and D-31, image pinned by digest |
| K073 1.0.1 → 1.0.2 | Step 4 tool list names Nettacker for infrastructure tests |
| K100 2.8.0 → 2.9.0 | CHK-FINDING-TOP10-CWE (new, report-only), implemented in `check_outputs.py` with self-test cases for PASS, FAIL and N/A |
| `kb_check.py` | CHK-KB-VERSIONS-PINNED also fails on a "Cheat Sheet Series" reference without its commit pin outside K110 |
| P4 a | Gap register, profile backlog item 4: Go deferred until a Go project is in scope; candidate tools and Go-SCP recorded |
| Deviations from the pack | K032 goes to 2.0.0, not 1.1.0: D-53 makes any changed obligation MAJOR, as for K045 3.0.0; the owner chose 2.0.0 when asked (review B2). Applied versions follow main after D-77 to D-83 (K110 1.1.1 → 1.2.0, K111 1.8.0 → 1.9.0, K073 1.0.1 → 1.0.2, K100 2.8.0 → 2.9.0; the pack said 1.1.0 → 1.2.0, 1.5.0 → 1.6.0, 1.0.0 → 1.0.1 and 2.6.0 → 2.7.0); pack renamed from `inbox-2026-12-22-pack.md`, which the other run used, to `owasp-sources-pack.md`; the P4 a gap entry also lists the candidate Go tools and the Go-SCP commit, facts checked 2026-12-22, so a later profile does not repeat the research (option a said only "deferred"); the cheat-sheet pin pattern in `kb_check.py` is case-insensitive and also matches "Cheat Sheets" and "CheatSheetSeries" (review N7); SEC-AUTHN-001 got its own mapping row (review N8) |
| Review | Independent read-only review (CQ-REVIEW-007): request changes, 2 blocking, 7 non-blocking. Fixed: renumbered D-84 after D-78 to D-83 merged first (B1); K032 2.0.0 (B2, owner's choice); deviations recorded (N3); name count 86 (N4); K073 sources (N5); notes moved (N6); case-insensitive pin pattern (N7); SEC-AUTHN-001 row split (N8); self-test file handle closed (N9) |
| Re-review | Per CQ-REVIEW-008 on the rebased commit: approve, both blocking findings resolved, no main content lost. Its nits: the range in this row corrected; the pin pattern now catches any "cheat sheet" outside K110, so narrow it to "OWASP" or "Series" if an unrelated use appears; approval IDs added to the commit message |
| Harness notes | The two notes of 2026-12-22 (`gap`, `tool`) moved to `processed/` |
| Status | Applied 2026-12-22 on branch `harness-inbox-2026-12-22-3`, rebased onto main after D-83; kb_check 25 pass, 0 fail; check_outputs self-test PASS |

## D-85 — System design: capacity estimates, multi-store consistency, money handling, distributed pattern reference (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/system-design-patterns-pack.md` (prompted by the unlicensed notes repository `liquidslr/system-design-notes`, used only as a pointer to topics and primary sources) · **Renumbered:** drafted and approved as D-78; renumbered at merge to D-84 and then D-85 because `main` had taken D-78 to D-84 (GOV-TRC-007) · **Decision:** "Approve as recommended" (P1–P4; U1 all, U2 (a) K055 section, U3 add the check, U4 card data out of scope). The approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014. granted_at is the system clock (2026-12-22T15:01-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K046 1.0.0 → 2.0.0 | PERF-ENG-008 (new MUST): design-time capacity estimate. Inputs are traced to requirements or labelled `ASSUMPTION`, outputs are labelled `ESTIMATE`, and the arithmetic is shown. Only requirement-traced figures count as ARC-DES-003 evidence. PERF-ENG-005 note added |
| K030 2.0.0 → 3.0.0 | ARC-DES-012 (new MUST): a write that spans several stores or services names its consistency mechanism in an ADR |
| K055 1.0.0 → 2.0.0 | BE-MONEY-001…004 (new MUSTs, apply only where money is handled): minor units or fixed decimal; double-entry, append-only ledger; end-to-end idempotency key and an `unknown` state on timeout; scheduled reconciliation. Card data (PCI DSS) is out of scope |
| K083 1.0.0 → 1.1.0 | Step 2 records the capacity estimate in `docs/design/domain-model.md` and cites K114 entries in ADRs. Governing rules and skill block gain ARC-DES-012 and PERF-ENG-008. Conditional context row loads K114 |
| K114 0.1.0 (new, draft) | `kb/08-references/distributed-design-patterns.md`: 9 entries. 2 are `verified` (Kafka delivery semantics, Fowler on event sourcing and CQRS) and 7 are `needs-review`, because their sources were unreachable or the PDFs could not be read as text. Catalog entry added |
| K100 2.7.0 → 2.8.0, `kb_check.py` | CHK-KB-DPREF, report-only, with a self-test. It reuses the CHK-KB-UXREF logic with K114's field list |
| Deviations from the pack | K114 stays draft rather than approved (kb-conventions §2.1 item 3; accepting a gap is the approver's decision, not given). K114 is loaded through Conditional context, not depends_on. K083 bump is MINOR. PERF-ENG-008 names who confirms an assumption. See the pack's addendum |
| Review | Independent read-only review (CQ-REVIEW-007, top tier): request changes, 4 blocking findings and 11 non-blocking. Fixed: D-85 entry added (B1); K114 set to draft (B2); untraced claims in the CQRS entry marked *(guidance)* (B3); K083 Conditional context row (B4); who confirms an assumption (N2); where the estimate goes (N3); SEC-ABUSE-001 wording (N5); feeds evidence note (N6); Kafka trace added to the pack's V7 result (N7); BE-MONEY Verification and E-TOOL note (N8); docstring (N10); single home for the ADR sentence, plus pack addendum (N11). Recorded as a harness note rather than fixed: the PERF-ENG-006 tension (N1). Not done: N4 (`ESTIMATE` / `ASSUMPTION` not added to K013), N9 (erasure versus append-only ledger, since the KB has no erasure rule), and N10's clean fixture |
| Re-review | CQ-REVIEW-008: approve, all blocking findings resolved. Its nit applied: the Conditional context row says K114 is draft. The N1 harness note is confirmed in the inbox (`20261222-150949-26593769`). Left open: where the capacity estimate lives (better as a future K099 template section) |
| Status | Done 2026-12-22. Merged `main` at 83e5983 (D-78 to D-83) and then at 76bfcd9 (D-84, OWASP sources) into the branch: K083 1.1.0 (D-78 grilling) → 1.2.0, K100 2.9.0 (D-84) → 2.10.0; then merged into `main` |

## D-86 — Harness inbox 2026-12-22 (seventh): capacity estimate (superseded by D-85), trial procedure, decision IDs across branches, version corrections (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-7-pack.md` (6 harness notes, 2026-12-22) · **Decision:** "Approve all" (G1–G5); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. G5 timing: "Apply G1–G4 now", given while branch `harness-inbox-2026-12-22-4` was unmerged. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:08-05:00), the message time was not available.

| Item | Done |
|---|---|
| ID | D-86. Applied as D-85; while it waited for merge, `main` gained D-83 (branch `harness-inbox-2026-12-22-5`), D-84 (branch `-3`) and then another D-85 (system design patterns). Renumbered D-85 → D-86 under GOV-TRC-007 (this branch merged later), checked against `main` at d82575c |
| K046, K083 (G1) | Not applied: `main`'s D-85 had already added PERF-ENG-008 as a MUST rule that covers G1 in full (traced inputs, labelled `ESTIMATE`, arithmetic, replaced by measurement under PERF-ENG-005) and the K083 step 2 pointer. The approved G1 text (a SHOULD with the same ID) would have duplicated the ID and weakened it, so `main`'s text was kept |
| K013 1.1.0 → 2.0.0 | `edit_effect`: CONFOUNDED no longer includes "a single pair of runs is all the evidence"; run count goes into `confidence` (one pair at most LIKELY; a single pair with no difference is NO_OBSERVED_EFFECT at LIKELY or lower) (G2). `vocabularies.json` and `common.defs.schema.json` hold values only, unchanged |
| harness-review skill | Trial step 2: same model passed with `--model`; each run loads exactly one version of the harness rules, confirmed from the session records, otherwise CONFOUNDED (G3). Phase 1 header and Phase 2 step 3: decision ID free on `main` and every unmerged `harness-inbox-*` branch, re-checked before merge (G4) |
| `kb/tools/run_session.py` | `--model` option passed to the CLI and recorded in the session record (G3). Flag checked against the installed CLI's `--help` on 2026-12-22 |
| Version corrections (G5) | K016 1.1.0 → 2.0.0 (GOV-TRC-007), K026 1.2.0 → 2.0.0 (REL-DEPLOY-008), K045 3.2.0 → 4.0.0 (QA-STRAT-011, -012), K035 1.1.0 → 2.0.0 (SEC-CLIENT-001 widened); versions and `last_reviewed` only |
| Deviations from the pack | Branch `-4` (D-82) merged into `main` during the session, which met the pack's condition for G5, so G5 was applied with G1–G4 instead of being left BLOCKED. K012 was left out because branch `-5` also changed it (AI-ORCH-002); that branch merged as D-83 with K012 at 2.0.0, which covers GOV-EVID-017. K026 started at 1.2.0 (D-82), not the pack's 1.1.0. G3 wording: "the same model (passed with `--model`)" instead of the pack's "same model, passed with `run_session.py --model`", meaning unchanged |
| Evidence basis (AI-INSTR-004) | G1–G3 reported (harness notes; the D-79 independent review for G2 and G3). G4 and G5 observed (decision log renumberings; git history of the D-71, D-76, D-77 and D-79 commits). No trial ran |
| Not verified | A method that isolates trial runs from the installed global adapter (G3 requires it to be confirmed per trial; none is named) |
| Notes | All 6 notes moved to `processed/`. The review found one more candidate (K082 below); a new harness note records it |
| Not applied | K082 step 4 gained "every check of the project's merge gate that needs no running services" under a MINOR bump in D-77 (1.4.0 → 1.5.0). The pack's search listed new MUST headings only and missed it. Whether a playbook procedure step is an obligation under K001 §2.1 is the owner's decision; recorded as a harness note (kind `wrong-rule`) for the next inbox review |
| Review | Independent read-only review (CQ-REVIEW-007, opus subagent) of 4442d34: request changes, 1 blocking. B1: `main` moved (D-83, then D-84), so the ID, Deviations and Notes rows were out of date. Fixed: merged `main` at 76bfcd9 and rewrote those rows. Non-blocking: N1, the G5 search could miss widened obligations (K082, recorded above as not applied); N2, K013 guidance sits outside rule format, matches the approved text, no change; N3, G3 wording difference, now listed under Deviations. kb_check 25 pass, 0 fail |
| Re-review | Per CQ-REVIEW-008, same reviewer, 6056347: approve, no blocking comments; diff scope is the 11 D-86 files, D-86 free on `main` at 76bfcd9, kb_check 25 pass, 0 fail |
| Re-review after renumbering | Per CQ-REVIEW-008, same reviewer, c1eac9d: approve, no blocking comments; diff is the 9 inbox-7 files, K046 and K083 identical to `main`, D-86 free on `main` at d82575c, kb_check 25 pass, 0 fail, 1 report-only WARN (CHK-KB-DPREF, also on `main`) |
| Status | Done 2026-12-22; merged into `main` on the owner's instruction ("Merge it") |
## D-87 — Harness inbox 2026-12-22 (sixth): trial isolation, decision IDs assigned at merge (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-6-pack.md` (15 harness notes; 9 decided in D-82, 6 proposed here) · **Decision:** "Approve all, end of today" (G1–G5; G4 option a); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:07-05:00), the message time was not available. The ID is assigned at merge (this decision's own G4).

| Item | Done |
|---|---|
| G1 (K046, K083) | Not applied: D-85, merged on `main` while this pack was being applied, already adds PERF-ENG-008 as a MUST that covers G1 (capacity estimate with traced inputs, labelled `ESTIMATE`, replaced by measurements) and cites it in K083 step 2. Its stricter text was kept; G1's SHOULD text was dropped at merge |
| `run_session.py`, `harness-review` skill (superseded, see Second merge) | `--model` and `--instructions FILE` (safe mode plus the appended adapter); Trial step 2 uses both and starts with a dry run of safe mode (G2). Not verified: how `--safe-mode` combines with `--append-system-prompt-file`; the dry run checks it before the first trial |
| K013 1.1.0 → 1.1.1 (superseded, see Second merge) | CONFOUNDED no longer covers a single clean pair of runs; confidence carries it (G3) |
| Decision IDs at merge (G4) | Skill: packs and entries use `D-NEXT`; Phase 2 step 10 assigns the ID at merge with `kb_check.py --assign-decision-id D-nn` (refuses an ID already in the log; leaves placeholders in backticks). `kb_check.py` CHK-KB-DECISION-PLACEHOLDER (WARN on a branch, FAIL on `main`, with self-test); K100 2.10.0 → 2.11.0 (after D-84 and D-85); GOV-TRC-007 Note points to the procedure |
| G5 version corrections (superseded, see Second merge) | K012: D-83 had already taken it 1.1.0 → 2.0.0 for its own new MUST, which also covers GOV-EVID-017 (no further bump). K016 1.1.0 → 2.0.0 (also carries the G4 Note), K026 1.2.0 → 2.0.0, K045 3.2.0 → 4.0.0: new MUST rules added in D-71 under MINOR bumps (K001 §2.1, D-82 G9 a) |
| Evidence basis (AI-INSTR-004) | G2, G3, G4, G5 `observed` (see the pack) |
| Notes | All 15 notes were already in `processed/` when this pack was applied (moved by other sessions, not by this one); nothing to move. Three notes that arrived after the pack (15:09–15:14) stay pending for the next review |
| Review | Independent read-only review (CQ-REVIEW-007, top tier): approve, no blocking findings. Non-blocking, all applied: K100 row added to the pack's version table; CLI claim corrected (`--append-system-prompt-file` appears only inside the `--bare` help text); Trial step 2 names the `AGENTS.md` adapter; `kb_check.py` comments no longer carry the placeholder; the pack header placeholder is bare so it gets the real ID; assignment refuses when nothing is left and when the ID is not the next free one; K100 notes that a detached HEAD gets WARN, not FAIL; Usage docstring names the writing option; K083 step 2 marks the estimate SHOULD and conditional (superseded at merge with G1) |
| Re-review | Per CQ-REVIEW-008, of the fixes: approve, no findings |
| Deviation | G4 gained `kb_check.py --assign-decision-id` to do the merge-time replacement, in place of a hand-written command; the reviewer judged it within G4 item 2 |
| Merge | `main` merged into the branch at d82575c (D-83 to D-85). Conflicts in K046, K083, K012, K100 and this log resolved as recorded above; the decision ID was assigned at merge with `kb_check.py --assign-decision-id` (G4, first use) |
| Merge re-review | Per CQ-REVIEW-008, of the merge resolution and ID assignment: approve, no blocking findings; two wording notes applied |
| Second merge | Before merging, `main` gained D-86 (seventh inbox pack), which another session applied from the same six notes under a separate owner approval. On the owner's instruction ("Add only what's new"), everything D-86 already did was dropped from this branch: the K013 CONFOUNDED fix (D-86 released it as 2.0.0), the K016, K026 and K045 corrections, and `run_session.py --model`. What this decision still adds: `run_session.py --instructions` (safe mode plus the appended adapter) in the Trial step, which D-86 lists as not verified; and the decision-ID placeholder procedure with CHK-KB-DECISION-PLACEHOLDER and `--assign-decision-id`. In the skill, this procedure replaces D-86's rule (ID free on `main` and every unmerged inbox branch, checked again at merge), since the owner chose it later. The K016 G4 Note is now a PATCH (2.0.0 → 2.0.1); K100 2.10.0 → 2.11.0. The rows above that describe K013, G5 and `--model` record what was applied before this merge and no longer hold on `main`. Renumbered D-86 → D-87 by hand: the branch's own ID was already assigned, so `--assign-decision-id` no longer applied |
| Merge re-review | Per CQ-REVIEW-008, of the second merge (4699e35): approve, no blocking findings; two wording notes applied |
| Status | Done 2026-12-22; merged into `main` on the owner's instruction ("Merge now", then "Add only what's new") |

## D-88 — Harness inbox 2026-12-22 (eighth): headless child sessions, PERF-ENG-006 aligned with ARC-DES-003, playbook steps in versioning, notes claimed at phase 1 (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-8-pack.md` (4 harness notes, 2026-12-22) · **Decision:** "Approve as recommended" (G1, G2, G3 option (a), G4, R1 reconcile); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:21-05:00), the message time was not available.

| Item | Done |
|---|---|
| ID | D-88, assigned at merge with `kb_check.py --assign-decision-id` (D-87 procedure, GOV-TRC-007). First written as D-88 on the branch; `main` took D-87 (branch `harness-inbox-2026-12-22-6`) while this was applied, and D-87 replaced the ID procedure, so the entry was converted to the placeholder when `main` was merged |
| K113 1.2.0 → 1.3.0 | Section "Headless child sessions": `--bare`, `--setting-sources`, `--strict-mcp-config`, `--safe-mode` from `claude --help` of 2.1.334, with `--bare`'s API-key sign-in and billing; AI-CLAUDE-005 (new SHOULD): runners state and limit what user-level items each headless child loads (G1) |
| K046 2.0.0 → 3.0.0 | PERF-ENG-006 statement: the ARC-DES-003 evidence (measured bottleneck, incident, requirement-traced PERF-ENG-008 estimate; not an `ASSUMPTION`-based estimate) instead of "a measured bottleneck" only (G2) |
| K001 1.1.1 → 1.1.2, K082 1.6.0 → 2.0.0 | K001 §2.1: a mandatory playbook step added or widened is MAJOR; K082 corrective MAJOR for the D-77 step 4 merge-gate obligation (G3 option a) |
| harness-review skill | Phase 1 step 11: notes the pack covers move to `<inbox>/claimed/<pack>/`; Phase 2 step 8 moves them from there to `processed/`, or back if the pack is rejected or abandoned; skill block's steps and allowed actions follow (G4) |
| R1 | Already done before this decision: the session that owns branch `harness-inbox-2026-12-22-6` had merged `main`, kept only what was new on the owner's instruction, and merged it as D-87. The request sent under R1 needed no action; this decision changed nothing on that branch |
| Deviations from the pack | PERF-ENG-006 Verification widened to match the statement (PERF-ENG-004 record, incident or requirement-traced estimate) and a dated Note added; the pack named the statement only. K113 section also names `--safe-mode` (from `claude --help` 2.1.334; sign-in unchanged, used by D-87's `--instructions`) and third-party providers' credentials under `--bare` (review N1). Skill: G4 re-applied on D-87's text (claim step is Phase 1 step 11 after D-87's step 10; Phase 2 step 8 also moves notes still at the top level, review N4); Decisions line cites this decision (review N5) |
| Evidence basis (AI-INSTR-004) | G1 reported (harness note) and observed (CLI help); G2 reported; G3 observed (D-77 commit diff of K082); G4 observed (two packs for the same six notes, both approved 2026-12-22). No trial ran |
| Not verified | Whether `--setting-sources` without `user` also stops the user-level CLAUDE.md from loading, and whether `--safe-mode` stops every user-level instruction file in a real run (both stated in K113) |
| Notes | 4 handled notes moved to `processed/` (this pack predates the G4 claim step). Review N2, N3 and the stale-note reminder part of N4 recorded as harness notes |
| Review | Independent read-only review (CQ-REVIEW-007, opus subagent) of b09f14d: request changes, 1 blocking. B1: branch out of date with `main` (D-87), conflicts in the skill and this log, stale ID and R1 rows. Fixed: merged `main` at a4f3e02, G4 re-applied on D-87's skill text, rows rewritten, entry converted to D-88. Non-blocking: N1 and N5 applied; N4 fallback applied, reminder part noted; N2, N3 noted; N6 informational (the log records the K082 bump) |
| Re-review | Per CQ-REVIEW-008, same reviewer, d2a3198: approve, no blocking comments; diff is this change's 7 files, D-87's skill text intact, a dry run of `--assign-decision-id D-88` in a scratch copy passed CHK-KB-DECISION-PLACEHOLDER (26 pass, 0 fail). Non-blocking N7 and N8 applied to this entry |
| Status | Done 2026-12-22; merge pending the owner |

## D-89 — Candidate log and unproven-step fields for GOV-EVID-018/019 (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/candidate-log-fields-pack.md` (owner request in session, following D-83 review comments) · **Decision:** "Approve, end of today" (G1–G4); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:25-05:00), the message time was not available.

| Item | Done |
|---|---|
| K013 2.0.0 → 2.1.0, `vocabularies.json`, `common.defs.schema.json` | Vocabulary `candidate_outcome`: FINDING, RULED_OUT, OUT_OF_SCOPE, HANDED_OFF, each with the reference a log row gives (G1) |
| K090 `finding.schema.json` | Optional `unproven_step` and `severity_if_proven`, each requiring the other; neither allowed on a CONFIRMED finding; fixtures `valid-likely-unproven-step.json`, `invalid-severity-if-proven-without-step.json`, `invalid-confirmed-with-unproven-step.json` (G2) |
| K099 1.2.0 → 1.3.0, K073 1.0.2 → 1.0.3 | T11 candidate log; T2 item 13; K073 `05-security-findings.md` carries the T11 log (G3) |
| K012 2.0.0 → 2.0.1 | GOV-EVID-018 Verification names the T11 log and `candidate_outcome`; GOV-EVID-019 records the unproven step and would-be severity in the new fields instead of the description, obligation unchanged (G4) |
| Evidence basis (AI-INSTR-004) | `reported`: D-83 independent review comment 5 and re-review comment 3; no trial ran |
| Not done | No JSON schema for the log; K075 and K013 FALSE_POSITIVE alignment left as a separate change |
| Versions | K012 is PATCH, as the pack proposed and the owner approved: GOV-EVID-019 still requires the same two facts, only where they are recorded moved from the description to named fields, and the description wording was hours old with no findings relying on it. K073 stays PATCH under K001 as amended by D-88 (MAJOR for a mandatory playbook step added or widened): it adds no procedure step, only names the T11 log in an output whose duty GOV-EVID-018 already sets (K012 2.0.0) |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of e8fc99c: approve, no blocking, 7 non-blocking. Applied with no change of meaning: the CONFIRMED constraint names the offending field (`properties: false` instead of `not`/`anyOf`, same accepted set), `source: GOV-EVID-018` added to the vocabulary entry, this Versions row. Left for a later decision: `candidate_outcome` OUT_OF_SCOPE covers only declared exclusions while K075's `validation_status` OUT_OF_SCOPE also covers items outside the focus areas; K074 already keeps a candidate register with its own disposition values, so its T11 log needs a mapping; a check that `severity_if_proven` is not below `severity`. Recheck versions and the ID on `main` at merge |
| Re-review | CQ-REVIEW-008 of b482258: approve, no comments; the CONFIRMED constraint accepts and rejects the same set (20 probe findings, both versions) |
| Merge | `main` merged into the branch (D-88 added); decision-log conflict resolved, main's entries first; versions unchanged on `main`, so the bumps stand; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Re-review and merge"): merged to `main`. Not pushed |

## D-90 — Harness inbox 2026-12-22 (ninth): PERF-ENG-006 cites ARC-DES-003 and PERF-ENG-008, claimed notes listed and reminded (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-9-pack.md` (3 harness notes, 2026-12-22, from the D-88 independent review) · **Decision:** "Approve all" (G1, G2); approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:31-05:00), the message time was not available.

| Item | Done |
|---|---|
| ID | D-90, assigned at merge with `kb_check.py --assign-decision-id` (D-87 procedure). Local `main` took D-89 (candidate log fields) while this was applied, unpushed at the time; merged into this branch before review |
| K046 3.0.0 → 4.0.0 | PERF-ENG-006 statement and Verification cite ARC-DES-003 (a measurement, an incident or a requirement) and PERF-ENG-008's terms for capacity estimates instead of restating them; a direct requirement now counts, and an `ASSUMPTION`-based estimate counts once approved or confirmed; dated Note extended (G1) |
| `kb/tools/harness_note.py` | `list` also shows notes claimed by packs, grouped by pack folder with the claim date (folder modification time); `status` adds one line when a pack folder was claimed over 14 days ago; three self-test cases plus a `list` case (G2) |
| harness-review skill | Phase 1 step 1: `list` shows claimed notes too; the pack says if another pack still holds notes; Decisions line cites this decision (G2) |
| Deviations from the pack | None in content. The tool's docstring does not cite this decision: the merge-time ID assignment scans only `.md` and `.json` files, recorded as a harness note (kind `check`). Known limitation: the claim date is the pack folder's modification time, so adding or removing a file in that folder (a partial move to `processed/`, a stray file) restarts the 14-day clock |
| Evidence basis (AI-INSTR-004) | G1 and G2 reported (D-88 independent review). G2 also observed: `harness_note.py --self-test` passes, and `status --today 2027-01-10` on the live inbox printed the claimed-notes line for this pack. No trial ran |
| Notes | 3 notes moved from `claimed/inbox-2026-12-22-9-pack/` to `processed/` |
| Review | Independent read-only review (CQ-REVIEW-007, opus subagent) of 3baedfb: request changes, 1 blocking. B1: local `main` held D-89, unpushed, conflicting in this log. Fixed: merged local `main` at 013e3da. Non-blocking applied: N1 skill step 11 wording; N2 pack naming sentence; N4 `list` self-test asserts each claimed summary; N5 self-test for a symlinked pack folder (mutation check: removing the symlink guard now fails it); N6 singular "note". N3 recorded as a known limitation; N7 accepted (`status` stays silent on failure) |
| Re-review | Per CQ-REVIEW-008, same reviewer, 0c7705a: approve, no blocking comments; D-89 entry intact, symlink mutation caught, dry run of `--assign-decision-id D-90` passed (26 pass, 0 fail) |
| Status | Done 2026-12-22; merge pending the owner |

## D-91 — K074 master table as its candidate log (GOV-EVID-018) (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/k074-candidate-log-mapping-pack.md` (owner request in session, following D-89 review comment 3) · **Decision:** "Approve, end of today" (G1 and G2); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:40-05:00), the message time was not available.

| Item | Done |
|---|---|
| K074 1.0.0 → 2.0.0 | "Candidate log" subsection at the end of step D: the master table is the T11 log, with a `disposition` → `candidate_outcome` mapping (CONNECTED and MANUAL → RULED_OUT; the missing, incomplete, duplicate, obsolete and dead values → FINDING; UNCLEAR → FINDING not CONFIRMED); master table gains `Outcome reference`; Outputs row names the master table as the candidate log (G1) |
| K099 1.3.0 → 1.3.1 | T11: a playbook with its own complete candidate register uses it, states its mapping and writes no second list (G2) |
| Versions | K074 2.0.0 (MAJOR), the option pack §3 provides when the reviewer reads step D as widened (D-88): every row now needs an outcome reference, and excluded candidates need rows. K099 PATCH as approved |
| Evidence basis (AI-INSTR-004) | `reported`: D-89 independent review comment 3; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 1f69997: request changes, 2 blocking, 4 non-blocking. Fixed: excluded candidates record OUT_OF_SCOPE or HANDED_OFF in `Classification`, and the coverage criterion (completion criteria, skill block) reads "every candidate has an outcome; every candidate in scope has a disposition" (B1); MANUAL is ruled out by step C evidence, not by the step E documentation the audit writes (B2, GOV-EVID-018); CONNECTED and MANUAL are not raised as findings and the dead-code control is named (N3); the `Confidence` column is `disposition_confidence`, and UNCLEAR findings are INCONCLUSIVE or UNVERIFIED (N4); MAJOR version (N5); skill-block report format (N6). Deviations from the pack: heading and T11 sentence carry a D-91 tag. Left open: how `disposition_confidence` LOW limits a finding's confidence |
| Re-review | CQ-REVIEW-008 of 5ab362c: approve, no comments; both blocking items resolved, N3–N6 applied |
| Merge | Branch already contained `main` (D-90); versions unchanged on `main`, so the bumps stand; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-92 — Harness inbox 2026-12-22 (tenth): decision placeholder scan covers harness tool code (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-10-pack.md` (1 harness note, 2026-12-22, kind `check`, recorded during the D-90 merge) · **Decision:** "Approve G1"; approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:44-05:00), the message time was not available.

| Item | Done |
|---|---|
| ID | D-92, assigned at merge with `kb_check.py --assign-decision-id` (D-87 procedure). Local `main` took D-91 (K074 candidate log) while this was reviewed, unpushed at the time; merged into this branch, log entries in order, no other file overlapped |
| `kb/tools/kb_check.py` | `PLACEHOLDER_DIRS` scans `.py` under `kb/` as well; `placeholder_files` skips the checker's own file (resolved path), whose pattern and self-test hold the placeholder on purpose; new self-test: in a temporary tree a placeholder in `kb/tools/x.py` is found and `assign_decision_id` rewrites it, and the scan of this repository never reports the checker's own file (G1) |
| K100 2.11.0 → 2.12.0 | CHK-KB-DECISION-PLACEHOLDER row: scope includes the harness tools' Python code except the checker itself; self-test sentence extended (G1). MINOR as proposed: an existing check's scope widened, no rule added or regraded (D-87 added the check itself as MINOR) |
| Deviations from the pack | The pack's self-test wording "a copy of the checker's own file is not reported" cannot hold: a copy at another path is a different file and is reported. The test instead checks that the live scan never reports the checker's own file, which is what the skip protects. The pack also said the row's Sources would add this decision; the K100 table has no Sources column, so the decision is cited in the check's text instead |
| Evidence basis (AI-INSTR-004) | `reported` (harness note from the D-90 merge). Also observed: mutation checks, each restored afterwards: removing the self-skip makes the check FAIL ("the checker reported its own file"); dropping `.py` makes it FAIL ("tool code scan gave []"). No trial ran |
| Notes | 1 note moved from `claimed/inbox-2026-12-22-10-pack/` to `processed/` |
| Review | Independent read-only review (CQ-REVIEW-007, opus subagent) of ef7f0aa: approve, no blocking comments. Dry run of `--assign-decision-id D-91` in a scratch copy rewrote only the 3 intended files, left `kb_check.py` byte-identical, and the check then passed (26 pass, 0 fail). Non-blocking applied: N1 pack count corrected (17, not 16); N2 Sources wording recorded as a deviation. N3 (`assign_decision_id` reads strict UTF-8 and can stop partway on a non-UTF-8 file; predates this change) recorded as a harness note. N4 (two repository walks) and N5 (an unwritable temporary directory stops the run instead of failing this check) accepted as is |
| Re-review | Per CQ-REVIEW-008, same reviewer, 57d0e37: approve, no blocking comments; the count of 17 confirmed with a whole-word search, check 0 FAIL. Non-blocking wording comment on the pack's evidence sentence (two parentheticals in a row) left as is |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge and push"): merged to `main` and pushed, together with D-91 |

## D-93 — `candidate_outcome` OUT_OF_SCOPE aligned with K075 (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/out-of-scope-alignment-pack.md` (owner request in session, open item after D-89 and D-91) · **Decision:** "Approve, end of today" (G1); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:49-05:00), the message time was not available.

| Item | Done |
|---|---|
| K013 2.1.0 → 2.1.1 | `candidate_outcome` OUT_OF_SCOPE: not assessed, excluded by the declared scope or outside the declared focus (K075 `focus_areas`), same meaning as `validation_status` OUT_OF_SCOPE; reference is the exclusion or the declared focus (G1) |
| Versions | PATCH as approved: the value set is unchanged, and the meaning matches what K075 step 1 already applies |
| Evidence basis (AI-INSTR-004) | `reported`: the two definitions read side by side in session; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of a758431: approve, no blocking comments. Non-blocking, left open: K099 T11's Reference column still names only the scope exclusion for OUT_OF_SCOPE (N1, needs its own PATCH pack); no tool checks that the reference lies outside the declared focus, so review is the guard (N2); merge before the approval expires (N3) |
| Merge | `main` (D-92) merged into the branch, decision-log conflict resolved by keeping `main`'s entries first; K013 unchanged on `main`, so 2.1.1 stands; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-94 — K099 T11 Reference column aligned with K013 OUT_OF_SCOPE (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/t11-out-of-scope-reference-pack.md` (owner request in session, following D-93 review comment N1) · **Decision:** "Approve, end of today" (G1); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:54-05:00), the message time was not available.

| Item | Done |
|---|---|
| K099 1.3.1 → 1.3.2 | T11 Reference column: "scope exclusion" becomes "scope exclusion or declared focus", matching K013 `candidate_outcome` OUT_OF_SCOPE (D-93) (G1) |
| Versions | PATCH as approved: wording only, no obligation changed |
| Evidence basis (AI-INSTR-004) | `reported`: D-93 independent review comment N1; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of bc9911d: approve, no blocking comments. Non-blocking, left open: GOV-EVID-018's Verification line (K012) still names only the scope exclusion for a not-assessed entry (N1, needs its own PATCH pack); merge before the approval expires (N2) |
| Merge | Branch already contained `main` (D-93); K099 unchanged on `main`, so 1.3.2 stands; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-95 — GOV-EVID-018 Verification line aligned with K013 OUT_OF_SCOPE (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/k012-verification-focus-pack.md` (owner request in session, following D-94 review comment N1) · **Decision:** "Approve, end of today" (G1); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:57-05:00), the message time was not available.

| Item | Done |
|---|---|
| K012 2.0.1 → 2.0.2 | GOV-EVID-018 Verification line: a not-assessed entry names the scope exclusion, the declared focus it falls outside, or the receiving playbook, matching K013 (D-93) and K099 T11 (D-94) (G1) |
| Versions | PATCH as approved: Verification-line correction, no obligation changed |
| Evidence basis (AI-INSTR-004) | `reported`: D-94 independent review comment N1; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 6f4326a: approve, no blocking comments. Non-blocking: K074 (dead-code-and-wiring-audit.md:145) still names only the exclusion, which is correct there because K074 declares no focus; align it if one is ever added. A search found no other narrow wording in `kb/` |
| Merge | Branch already contained `main` (D-94); K012 unchanged on `main`, so 2.0.2 stands; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-96 — Harness inbox 2026-12-22 (eleventh): decision ID assignment reads every file before writing any (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-22-11-pack.md` (1 harness note, 2026-12-22, kind `check`, from the D-92 independent review) · **Decision:** "Approve G1"; approval expires "End of today" (2026-12-22 23:59 local), set by the approver when asked. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:53-05:00), the message time was not available.

| Item | Done |
|---|---|
| ID | D-96, assigned at merge with `kb_check.py --assign-decision-id` (D-87 procedure); first assigned D-95, renumbered when another branch merged D-95 (GOV-EVID-018 Verification line) into `main` first, per GOV-TRC-007. The branch started from local `main` with D-93; local `main` then took D-94 (K099 T11 Reference column), merged into this branch before assignment. Neither was pushed at the time, and neither touches a file this change does except this log |
| `kb/tools/kb_check.py` | `assign_decision_id` reads every file that holds a placeholder before writing any; a file that is not valid UTF-8 raises `ValueError` naming it, and nothing is written. New self-test case: a valid and a non-UTF-8 file, each with a placeholder; the assignment fails naming the bad file and the valid file keeps its placeholder (G1) |
| KB documents | None changed; no version effect |
| Deviations from the pack | Self-test file placement: the bad file is `kb/tools/z.py`, scanned after the valid `kb/tools/y.py` (review B1). Pack wording corrected: the command line printed a one-line error that did not name the file, not a traceback (review N1) |
| Evidence basis (AI-INSTR-004) | `observed`: before the change, a scratch tree reproduced the partial rewrite (`UnicodeDecodeError` after the valid file was rewritten). Mutation check, restored afterwards: writing each file during the read pass makes the self-test FAIL ("a readable file was rewritten although the assignment failed"). No trial ran |
| Notes | 1 note moved from `claimed/inbox-2026-12-22-11-pack/` to `processed/` |
| Review | Independent read-only review (CQ-REVIEW-007, opus subagent) of 56af919: request changes, 1 blocking. B1: the self-test's bad file was scanned before the valid one, so a version that writes as it goes and stops with a named error at the bad file passed. Fixed: the bad file now follows the valid one; that mutant and the original one-pass loop both make the self-test FAIL (each restored afterwards). Non-blocking: N1 pack wording corrected; N2 (a permission or directory error still gives a traceback, and a failure during the write pass can still leave a partial rewrite) accepted, the second already in the pack's section 5; N3 approval expiry noted |
| Re-review | Per CQ-REVIEW-008, same reviewer, f22c4f1: approve, no blocking comments; the fail-fast mutant now fails the self-test, check 0 FAIL, dry run of `--assign-decision-id D-94` passed (26 pass, 0 fail) |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge and push"): merged to `main` and pushed, together with D-93, D-94 and D-95 |

## D-97 — K090: `severity_if_proven` never below `severity` (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/severity-if-proven-check-pack.md` (owner request in session, open item since D-89) · **Decision:** "Approve, end of today" (G1); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T16:00-05:00), the message time was not available.

| Item | Done |
|---|---|
| K090 `finding.schema.json` | Four `allOf` items (severity Critical, High, Medium, Low): when both fields are present, `severity_if_proven` is that severity or higher; equal values allowed; `severity_if_proven` description notes the order; fixture `invalid-severity-if-proven-below-severity.json` (G1) |
| Versions | The schema has no version field; no KB document text changed, so no document version is bumped (as D-89 G2) |
| Evidence basis (AI-INSTR-004) | `reported`: the D-89 schema read in session; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 9e86aa3: approve, no blocking comments. All 25 severity pairs behave as intended; findings without `severity_if_proven` and the D-89 items are unaffected; the new fixture fails only on the new rule. Non-blocking, left as is: the schema description writes `severity` without backticks (N1); the rewrite added a trailing newline to the schema file (N2) |
| Merge | `main` (D-96) merged into the branch, decision-log conflict resolved by keeping `main`'s entries first; `main` had not changed the finding schema or its fixtures; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-98 — K074: `disposition_confidence` limits a finding's confidence (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/disposition-confidence-limit-pack.md` (owner request in session, left open by the D-91 review) · **Decision:** "Approve A, end of today" (Option A, G1 and G2); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T16:05-05:00), the message time was not available.

| Item | Done |
|---|---|
| K074 2.0.0 → 3.0.0 | Step D: a finding is CONFIRMED only when its `disposition_confidence` is HIGH; with MEDIUM or LOW it is LIKELY, INCONCLUSIVE or UNVERIFIED and names what would raise the classification to HIGH (G1) |
| K090 `finding.schema.json` | One `allOf` item: a `dead_code` finding with `disposition_confidence` MEDIUM or LOW is not CONFIRMED; fixture `invalid-confirmed-with-low-disposition-confidence.json` (G2) |
| Versions | K074 MAJOR: a constraint added to the mandatory step D (D-88). The schema has no version field (as D-89, D-97) |
| Evidence basis (AI-INSTR-004) | `reported`: left open by the D-91 review; K074, K013 and K090 read in session; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of fe95850: approve, no blocking comments. All 12 `disposition_confidence` × `confidence` pairs behave as intended; findings without `dead_code` and the D-89 and D-97 items are unaffected; the new fixture fails only on the new item (its added evidence entry is within the pack's "whatever CONFIRMED already requires"). Non-blocking, left open: the UNCLEAR mapping row (INCONCLUSIVE or UNVERIFIED) is not enforced and `valid-dead-code-no-task.json` is UNCLEAR at LIKELY, which predates this change (N1, needs its own pack); the new sentence names no field for what would raise the classification (N2); K074 `sources:` front matter does not cite this decision (N3) |
| Merge | Branch already contained `main` (D-97); K074 and the finding schema unchanged on `main`; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-99 — K074: UNCLEAR findings never LIKELY or CONFIRMED (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/unclear-confidence-pack.md` (owner request in session, following D-98 review comments N1 and N3) · **Decision:** "Approve, end of today" (G1, G2 and G3); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T16:10-05:00), the message time was not available.

| Item | Done |
|---|---|
| Fixture `valid-dead-code-no-task.json` | `confidence` LIKELY → UNVERIFIED, matching K074's UNCLEAR row (D-91) (G1) |
| K090 `finding.schema.json` | One `allOf` item: a `dead_code` finding with disposition UNCLEAR is INCONCLUSIVE or UNVERIFIED; fixture `invalid-unclear-likely.json` (the old fixture) (G2) |
| K074 3.0.0 → 3.0.1 | `sources:` cites D-98 and this decision (G3) |
| Versions | K074 PATCH: references only; the obligation exists since D-91. The schema has no version field (as D-89, D-97, D-98) |
| Evidence basis (AI-INSTR-004) | `reported`: D-98 review N1 and N3, confirmed by reading the files in session; no trial ran |
| Left open | `kb/tools/build/gen_fixtures.py` still writes the old fixture; the generators already trail D-89, D-97 and D-98. D-98 review N2 (which field holds what would raise the classification) |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of c4d74d5: approve, no blocking comments, no deviations from the pack. UNCLEAR passes only at INCONCLUSIVE or UNVERIFIED at every `disposition_confidence`; DEAD and findings without `dead_code` unchanged; all 3 valid fixtures pass and each of the 9 invalid fixtures fails only on its own rule. Non-blocking: the new fixture ends with a newline (N1, cosmetic); `gen_fixtures.py` still writes the old fixture (N3, already left open) |
| Merge | Branch already contained `main` (D-98); K074, the finding schema and its fixtures unchanged on `main`; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-100 — KB generators frozen; `kb/` is the source of truth (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/generators-drift-pack.md` (owner request in session, left open in D-99) · **Decision:** "Approve, end of today" (G1 and G2); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T16:16-05:00), the message time was not available.

| Item | Done |
|---|---|
| Six KB generators | `gen_w1_data.py`, `gen_w1_docs.py`, `gen_w1_schemas.py`, `gen_w2_docs.py`, `gen_w3_playbooks.py`, `gen_fixtures.py`: the existing `import … sys` line now ends with `sys.exit(...)`, so each exits before writing; no line added, so Gitleaks suppression WVR-001 (`gen_w3_playbooks.py` line 634) still matches (G1) |
| `kb/tools/build/README.md` | "Rebuild order" replaced by "Frozen": `kb/` is the source of truth; the byte-for-byte claim removed; `gen_asvs_data.py` (D-60) and `gen_top10_cwe.py` (D-84) stay runnable (G2) |
| Versions | No KB document changed; tooling only |
| Evidence basis (AI-INSTR-004) | `observed`: a scratch run of the six generators on `main` at 515c492 overwrote 10 files (catalog K112–K114, vocabularies D-79 and D-89, finding schema D-89 to D-99, K072–K075, the D-99 fixture) |
| Regression proof | After G1, each of the six generators, run on a scratch copy of the branch, exited with code 1 and the freeze message, and changed no file |
| Not checked | `gen_asvs_data.py` and `gen_top10_cwe.py` were not run (they need the external release files) |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 7390be0: request changes, 1 blocking. Fixed: README line 3 still said the scripts are kept so the KB can be regenerated (B1, GOV-SSOT-003); line 11 still said schemas and fixtures regenerate (N1); this entry now records the regression proof (N2). Confirmed: each generator exits 1 and writes nothing; WVR-001 line 634 unchanged; the two Gitleaks findings (`gen_top10_cwe.py:15`, `top10-2025-cwe.json:6`) already exist on `main` (N3, harness note recorded) |
| Re-review | CQ-REVIEW-008 of 4037d8f: approve; B1 and N1 resolved, README consistent with the code, nothing else changed. Non-blocking: line 11 lost the historical note on D-37 requirement fields (cosmetic) |
| Merge | Branch already contained `main` (D-99); `kb/tools/build/` unchanged on `main`; decision ID assigned at merge with `kb_check.py --assign-decision-id` (also replaces the placeholder in the six scripts and the README) |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-101 — Waiver WVR-002: Gitleaks false positives in the Top 10:2025 CWE data (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/gitleaks-top10-pack.md` (owner request in session; harness note 20261222-161718-4c3ab8c6) · **Decision:** "Approve, 6 and 3 months" (G1 and G2; waiver expires 2027-06-22, review 2027-03-22), then "End of today" for the approval itself; approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T16:23-05:00), the message time was not available.

| Item | Done |
|---|---|
| `discovery/registers/waivers/WVR-002.json` | Waiver for SEC-SECRETS-001, scope the two working-tree fingerprints (`gen_top10_cwe.py:15`, `top10-2025-cwe.json:6`) and the same two at commit 9aed1ed; approver the owner; expires 2027-06-22, review 2027-03-22 (G1) |
| `.gitleaksignore` | The four fingerprints under `# WVR-002`, as WVR-001 (G2) |
| Versions | No KB document changed |
| Evidence basis (AI-INSTR-004) | `observed`: Gitleaks working-tree and history scans of `main` at 938a0eb |
| Proof | After G1 and G2: Gitleaks reports 0 findings outside `.claude/` in working-tree mode and in history mode; WVR-001 and WVR-002 validate against `waiver.schema.json`; kb_check 0 FAIL. Harness note 20261222-161718-4c3ab8c6 moved to `processed/` |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of b4bd201 with a separate security pass (CQ-REVIEW-004): approve, no blocking comments. Security pass: the matched value equals the SHA-256 of the public page fetched at the pinned commit 3a31f35, so it is not a credential; each fingerprint is one file, one rule, one line; the history entries name the only commit that touched the files; a scan without `.gitleaksignore` reports exactly these two plus the WVR-001 line, so nothing else is hidden. Gitleaks 0 findings in both modes (141 commits). Non-blocking: `granted_at` is a date only, as in WVR-001 |
| Merge | Branch already contained `main` (D-100); `.gitleaksignore`, the waiver register and the two files unchanged on `main`; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-102 — FALSE_POSITIVE meets the ruled-out bar (K013, K075) (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/false-positive-bar-pack.md` (owner request in session; D-83 aligned only the tool-report case, in GOV-EVID-018) · **Decision:** "A, end of today" (Option A, G1 and G2); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T16:27-05:00), the message time was not available.

| Item | Done |
|---|---|
| K013 2.1.1 → 3.0.0 | `validation_status` FALSE_POSITIVE: the evidence names the control, its location and shows it runs on every path that can reach the issue (GOV-EVID-018); library trust, a missing alert or one failed probe is not enough (G1) |
| K075 1.0.1 → 2.0.0 | Step 3: a finding is FALSE_POSITIVE only with that evidence, whoever raised it (G2) |
| Versions | MAJOR for both, as the pack set for Option A: the bar now applies to every FALSE_POSITIVE, not only tool candidates (D-88) |
| Evidence basis (AI-INSTR-004) | `reported`: K012, K013 and K075 read side by side in session; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of e633dfe: approve, no blocking comments. Matches Option A apart from the added decision tag, rewritten at merge. Nothing contradicts the change; GOV-EVID-018's K075 sentence becomes a special case; the bar is workable for findings from a human review and for register entries. Non-blocking, left open: the tag in K013 sits next to GOV-EVID-018 and could read as that rule's decision; K073 step 6 still says only "not exploitable"; K075's `applicable_standards` does not list GOV-EVID-018. Corrected in this entry: the input no longer calls this an open item since D-83 |
| Merge | Branch already contained `main` (D-101); K013 and K075 unchanged on `main`; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-103 — D-102 review follow-ups (K013, K073, K075) (2026-12-22)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/d102-followups-pack.md` (owner request in session, three non-blocking comments from the D-102 review) · **Decision:** "Approve, end of today" (G1, G2 and G3); approval expires 2026-12-22 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T16:40-05:00), the message time was not available.

| Item | Done |
|---|---|
| K013 3.0.0 → 3.0.1 | FALSE_POSITIVE meaning: the D-102 tag moved to the end of the sentence, so it no longer reads as GOV-EVID-018's decision (G1) |
| K073 1.0.3 → 1.0.4 | Step 6: a false positive's explanation carries the evidence K013 requires for FALSE_POSITIVE (GOV-EVID-018); `applicable_standards` and the Governing rules table list GOV-EVID-018; `sources:` cites this decision (G2). Deviations from the pack, required by kb_check: the pack's wording repeated GOV-EVID-018, so step 6 cites the bar instead (CHK-KB-NO-RESTATE; K075's short form "the control, its location and its path evidence" would also have passed), and the Governing rules table gains the GOV-EVID-018 row the skill block needs (CHK-KB-PLAYBOOK-TABLES) |
| K075 2.0.0 → 2.0.1 | `applicable_standards` and the Governing rules table list GOV-EVID-018; `sources:` cites D-102 and this decision (G3). Deviation forced by kb_check: the table row (CHK-KB-PLAYBOOK-TABLES) |
| Versions | PATCH for all three as the pack set: the obligation exists since D-83 and D-102; step 6 now points to it |
| Evidence basis (AI-INSTR-004) | `reported`: D-102 review comments, confirmed by reading the files in session; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 7b8a42c and 01a9b7d together: approve, no blocking comments. G1 and G3 match the pack; the G2 deviations are justified and minimal; PATCH correct for all three (step 6 points to an existing obligation). Non-blocking: K073 records candidates as RULED_OUT, so step 6 reaches the bar through K013's FALSE_POSITIVE row, indirect but accurate. The first commit carried 2 kb_check FAILs, fixed in the second before review |
| Merge | Branch already contained `main` (D-102); K013, K073 and K075 unchanged on `main`; decision ID assigned at merge with `kb_check.py --assign-decision-id` |
| Status | Done 2026-12-22 at the owner's go-ahead ("Merge it"): merged to `main`. Not pushed |

## D-104 — Every approved standard is loaded by a playbook (K071, K072, K082, K083, K100) (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/standards-reachability-pack.md` (recommendation R1 of `discovery/control-coverage-assessment.md`) · **Decision:** "Approve, single use" (G1 to G5, G5 blocking); approval expires 2026-12-24 23:59 local. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T09:33-05:00), the message time was not available. Single use: consumed by this change.

| Item | Done |
|---|---|
| K071 1.0.1 → 2.0.0 | Conditional context table (K055; K040; K050; K026, K027 and K047; K054 Part B); areas B, E and G of step 2 name the same standards (G1) |
| K072 1.1.0 → 2.0.0 | Conditional context table (K050; K054 Part B); step 2 assesses LLM and agent features against K054 Part B (G2) |
| K082 2.0.0 → 2.1.0 | Seven Conditional context rows (G3) |
| K083 1.2.0 → 1.3.0 | Two Conditional context rows (G4) |
| K100 2.12.0 → 2.13.0, `kb_check.py` | CHK-KB-REACHABLE, blocking, with a self-test (G5) |
| README | Expected KB check summary: 27 pass |
| Evidence basis (AI-INSTR-004) | `reported`: the coverage assessment, confirmed by reading the files in session; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 1118c9e: approve, no blocking comments; version bumps confirmed. Non-blocking, left as follow-ups: the self-test does not cover a K-ID in the Condition column; a negated K-ID, or a standard reachable only through K080, passes the check; K071 area G lists K026, K027 and K047 without their condition; K047 calls K027 a planned gap. Correction to the pack's section 1: AI-LLMSEC-014 (Part A) is not in `AGENTS.md`, and AI-LLMSEC-015 sits under the Part B heading. After the review only this entry and the assessment's wording changed; `kb/` did not |
| Merge | Branch already contained `main`; decision ID assigned with `kb_check.py --assign-decision-id` after the review, which changed only the placeholders, the README snapshot line and this entry |
| Status | Done 2026-12-24 at the owner's go-ahead ("Assign ID and merge"): merged to `main` through pull request 2 |

## D-105 — Scalability: capacity evidence, overload, recovery, and scaling limits (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/scalability-pack.md` (an external proposal pasted by the owner in session, audited read-only) · **Decision:** "Approve all" (G1 to G9). Q1 all, Q2 (a) and Q3 SHOULD follow the recommendations, which the approver was told would apply unless they said otherwise. Approval expires "End of today" (2026-12-24 23:59 local), set by the approver when asked; it covers the KB edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this record was written (2026-12-24T09:35-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K076 1.0.0 → 1.1.0, K078 1.0.0 → 1.1.0, K082 2.1.0 → 2.2.0, K083 (G1, G10) | `## Conditional context` rows load K046, K049, K052 and K055 where a load target, stored data, a load test or a scaling change makes them apply. The general K055 and K047 rows, and all K071 edits, gave way to D-104, which covers them (see Collision) |
| K046 4.0.0 → 5.0.0 (G2, G3) | Load target defined; PERF-ENG-008 gains growth, bursts, database queries, component limits and the first bottleneck; new PERF-ENG-009 (evidence for a capacity claim) |
| K083 1.3.0 → 2.0.0, K099 1.3.2 → 1.3.3 (G3) | Step 2 records missing load information as an outstanding question; completion criterion and T6 line for the capacity estimate; REQ-ENG-007 listed |
| K055 2.0.0 → 3.0.0 (G4, G7) | New BE-ENG-006 (behaviour above capacity) and BE-ENG-007 (tenant fairness, SHOULD); BE-ENG-003 gains exponential backoff, jitter and a limit on multiplied retries |
| K049 1.0.1 → 2.0.0 (G5, G6) | New INF-DR-001 (recovery targets, restore test; a human restores real data) and INF-SCALE-001 (scaling limits); the capacity-planning gap is closed |
| K052 1.0.0 → 2.0.0 (G8) | INF-COST-003 gains average-load, peak-load and unit costs |
| K045 4.0.0 → 5.0.0 (G9) | QA-REL-001 gains the load-target gate |
| Deviations from the pack | INF-DR-001 states who restores real data in its statement, not only in the pack, because Q2 (a) is an obligation (D-82). INF-COST-003's Verification names the new figures. Trace Notes added to the amended rules |
| Evidence basis (AI-INSTR-004) | `reported`: KB read and searched, playbook closures computed; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 76e08e6: request changes, 1 blocking (K076, K078 and K082 did not load rules they apply) and 9 non-blocking. The applied text matched the approved groups |
| Review fixes (G10 to G12) | Second approval in session: "Approve, end of today" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T09:40-05:00). G10: K049 added to K076's row, K046 and K049 to K082, K046 to K078 (1.0.0 → 1.1.0). G11: wording of PERF-ENG-008 (Verification), PERF-ENG-009, BE-ENG-006, QA-REL-001 and K083 step 2; K049 and K055 Purpose. G12: README counts, K071 version |
| Re-review | Same reviewer, read-only (CQ-REVIEW-008), of 1b1af98: approve, no blocking findings. Non-blocking, fixed under G13: QA-REL-001's load-target gate does not accept production telemetry (GOV-AUTH-009), which PERF-ENG-009 does; K083 step 2 asks for behaviour above capacity for any load target, BE-ENG-006 only for throughput, concurrency or latency; the load-target rows of K082 and K083 do not load K055; K099 T6 does not mention behaviour above capacity |
| Last fixes (G13) | Third approval in session: "Fix, then merge", which the approver was told approves exactly these four edits and expires at the end of the day (2026-12-24 23:59 local), and a merge to local `main` if the re-review passes; no push. Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T09:42-05:00). QA-REL-001 also accepts production telemetry; K083 step 2 cites BE-ENG-006's own condition; K055 added to the load-target rows of K082 and K083; K099 T6 names behaviour above capacity |
| Final re-review | Same reviewer, read-only, of 7a046a9 (G13): approve, no findings |
| Not done | No check for capacity claims until PERF-ENG-009 has been piloted; no new K114 entries |
| Collision | Assigned D-104 and merged to local `main` (14d204e, not pushed) after `origin/main` had taken D-104 through pull request 2; the drift check in the merge script did not stop on failure. Renumbered to D-105 (GOV-TRC-007). `origin/main` at a2d36f0 merged into the branch: K071 taken from D-104; in K082 and K083 the D-104 rows kept, this entry's duplicate backend row dropped and its load-target row kept. Approved in session: "Resolve it", which the approver was told approves these edits until 2026-12-24 23:59 local; granted_at is the system clock when this row was written (2026-12-24T09:45-05:00) (GOV-AUTH-014) |
| Resolution review | Same reviewer, read-only, of 28d3f4f: approve, no blocking findings. Non-blocking: K082's backend row (D-104) may not load K055 for a task that changes per-tenant limits in a project without a load target (BE-ENG-007), left open; this entry's title named the K047 loading that D-104 now owns, corrected |
| Status | Done 2026-12-24 at the owner's go-ahead ("Resolve it"): merged to local `main`, then to `main` on GitHub through pull request 3 (20ff997) |

## D-106 — K082 loads the backend standard for tenant-limit tasks (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/tenant-limit-loading-pack.md` (follow-up left open by the D-105 resolution review) · **Decision:** "Apply now, today" (G1 and G2, applied before the workflow-routing branch merges); approval expires 2026-12-24 23:59 local and covers the edits, a review and a pull request, not its merge. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T09:57-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K082 2.2.0 → 2.3.0 (G1) | The K055 row also covers a task that changes the limits or usage measurement of a resource that several tenants share, so BE-ENG-007 is loaded without a load target |
| D-105 entry (G2) | Status names pull request 3 |
| Evidence basis (AI-INSTR-004) | `reported`: the rows of K071, K076, K082 and K083 read and compared; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 40cc0fc: approve, no blocking findings. Non-blocking, fixed: the pack overstated how much the `backend` facet of `workflow-routing-p0` covers |
| Follow-up | `workflow-routing-p0` (read at 9782e85) edits the same K082 table. When it merges, keep this condition and the D-105 load-target row, or carry both into its facets (pack section 5) |
| Merge | Branch already contained `main` on GitHub (D-105); decision ID assigned with `kb_check.py --assign-decision-id` after the review, which changed only the placeholders, the README snapshot line and this entry |
| Status | Done 2026-12-24 at the owner's go-ahead ("Assign and merge"): merged to `main` through pull request 4 |

## D-107 — Comprehensive audit: K071 runs the specialist audits, with audit depth and a coverage table (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/comprehensive-audit-pack.md` (an external proposal pasted by the owner in session, audited read-only) · **Decision:** "Approve, end of today", in answer to "Do you approve G1 to G4 with comprehensive as the default depth?" (G1 to G4, Q1 (a)); G5, the trial, not decided. Approval expires 2026-12-24 23:59 local, set by the approver; it covers the KB edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this record was written (2026-12-24T09:57-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K071 2.0.0 → 3.0.0 (G1, G2, G4) | Entry point for any general audit; `audit_depth` (`quick`, `comprehensive` by default, `deep`); runs K072, K073, K074 and K079 by depth; areas H (frontend), I (UX and accessibility) and J (documentation); one consolidation step and one remediation plan |
| K080 1.1.0 → 2.0.0 (G1) | Step A2 no longer starts K072 and K079 beside K071, which now runs them |
| K013 3.0.1 → 3.1.0, `vocabularies.json`, `common.defs.schema.json` (G3) | New vocabulary `coverage_status`: ASSESSED, PARTIAL, NOT_ASSESSED, NOT_APPLICABLE |
| K099 1.3.3 → 1.4.0 (G3) | T2 item 14, the coverage table |
| `README.md`, `dist/adapters/` | Two README rows; adapters regenerated |
| Deviations from the pack | Order: applied before `workflow-routing-p0` merges, because that branch's trial missed its threshold and its merge waits for the owner. The K084 row (G1) is therefore not applied |
| Evidence basis (AI-INSTR-004) | `reported`: the KB was read and playbook closures computed; no trial ran, so the effect on agent behaviour is unproven |
| Not done | K084 row; G5 trial. The installed global `AGENTS.md` is regenerated after the merge |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 2ea6c06, by a separate agent session (Claude Opus 5.6) started without the author's conversation: request changes, 1 blocking (K080 A2 ran a brownfield-only audit in greenfield mode) and 10 non-blocking. The applied text matched the approved text. Corrections proposed as G6 and G7 in the pack |
| Review fixes (G6, G7) | Second approval in session: "Approve, end of today", in answer to "Do you approve corrections G6 and G7?" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:02-05:00). G6: K080 A2 audits existing applications only and uses K071 `deep` instead of a separate K073. G7: limits in the assignment record, exclusions, single subjects, K072 and K073 split, draft IDs (K071); PARTIAL when depth left parts out (K013) |
| Re-review | Same reviewer session, read-only (CQ-REVIEW-008), of 2d259b8: approve, no blocking findings, 3 non-blocking. R2 (pack still described the replaced K080 text) and R3 (reviewer not identified) fixed in the records; R1 (K073 must run after K072) changed KB text and was proposed as G8 |
| Last fix (G8) | Third approval in session: "Fix, then merge", which the approver was told approves G8 until 2026-12-24 23:59 local, keeping both decision-log entries, and the merge to local `main` after the reviewer checks the sentence; no push. Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:05-05:00). The trial (G5) is to run after the merge and before the installed global `AGENTS.md` is regenerated |
| Final re-review | Same reviewer session, read-only, of cf6978d (G8 and the merge of `main` at 440e8ab): approve, no findings |
| Merge | Branch already contained `main` and `origin/main` (D-106); decision ID assigned with `kb_check.py --assign-decision-id` after the review, which changed only the placeholders, the regenerated adapters and this entry |
| Status | Done 2026-12-24 at the owner's go-ahead ("Fix, then merge"): merged to local `main`. Not pushed |
| Trial (G5), after the merge | Approved in session: "Run it, $40, Sonnet" (2026-12-24). 3 of 3 runs recorded, $2.31 spent. **Not passed:** the session with D-107 ran none of the specialist audits, and the blind comparison preferred the audit made with the previous K071. The coverage table worked (HELPED, LIKELY); running the specialists: NO_OBSERVED_EFFECT, LIKELY; audit quality: HURT, INCONCLUSIVE. The prompt named a run limit, which may have shortened both audits. Correction (G9) and a second trial (G10) are proposed in the pack, Addendum 2 (decided later, see the rows below) |
| Second trial (G10) | Approved in session: "Run it, $34" (2026-12-24, Sonnet). 3 of 3 runs recorded, $5.85 spent. D-107 again started none of the three specialist audits, with no limit in the prompt. With the correction G9, all three started and one finished; background permission refusals stopped the other two, and one of those was not tried again. The blind comparison preferred the audit with G9. Starting the specialists: HELPED, LIKELY. The criterion that all three run was not met. G9 is recommended (pack, Addendum 3; decided later, see the next row) |
| Correction (G9) | K071 4.0.0 → 5.0.0 (the pack proposed 3.1.0, see the next row): the specialist audits start first, only four listed reasons allow leaving one out, a missing one is run before consolidation, and the completion criteria are checked before the audit ends. Approved in session: "Approve, end of today", in answer to "Approve the K071 fix (G9) until 23:59 today, to apply on this branch and have reviewed?" (expires 2026-12-24 23:59 local); it does not cover merging or pushing. Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:36:22-05:00), because the message time was not available. Evidence basis: `trial` (G10, one pair of runs): starting the specialists HELPED, LIKELY; an audit in which all three finish has not been seen |
| Review of G9 | Independent read-only review (CQ-REVIEW-007, top tier) of 81ed781, by a separate agent session (Claude Opus 5.6) started without the author's conversation: request changes, 1 blocking, 7 non-blocking. B1: an added or widened mandatory step is MAJOR (K001 §2.1, D-88), so 3.1.0 was wrong; `main` at 0e308aa (D-110, D-111) was merged in, D-111 had taken 4.0.0, and K071 becomes 5.0.0 with the approved procedure text unchanged. N5 to N7 corrected in the records. N1 to N4 change KB text and are proposed as G11 (pack, Addendum 4) |
| Wording fixes (G11) | K071 5.0.0, not merged before, so no further version change: K073 after K072 in `deep`, depth set by the user or the calling playbook, escalation of failed or limited sub-assessments, machine-readable steps in the order of the text. Approved in session: "Fix, then merge", in answer to "Approve wording fixes G11 until 23:59, then merge to local main if the re-review passes?" (expires 2026-12-24 23:59 local); no push. Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:41:48-05:00), because the message time was not available. No trial covers this wording |
| Re-review of G9 and G11 | Same reviewer session, read-only (CQ-REVIEW-008), of a3e23ef: approve, no blocking findings, 1 non-blocking: K071 step 2 (D-111 text) does not say who captures the screens when the user names a running app after K079 has started. Not changed here, because it is new KB text; it was already left as a harness note in D-111 |
| Second merge | Merged to local `main` at the owner's go-ahead ("Fix, then merge"), after the re-review; only this row and the one above were added after it. Not pushed. Open: in the first real audit, check that the K072, K074 and K079 reports all exist |

## D-108 — Harness inbox 2026-12-24: stale text, CI, waiver and ID checks, agent-security rules (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-24-pack.md` (19 harness notes) · **Decision:** "Approve all, today" (G1 to G8); approval expires 2026-12-24 23:59 local, set by the approver. It covers the edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T10:04-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K000 1.0.5 → 1.0.6, K032 2.0.0 → 2.0.1, K045 5.0.0 → 5.0.1, K047 1.0.1 → 1.0.2, K071 3.0.0 → 3.0.1, gap register, README (G1) | Stale text corrected; K071 states that a conditional standard is loaded only when its condition holds |
| `kb_check.py`, harness-review skill (G2) | `--assign-decision-id` also reads the decision logs of local `main` and `origin/main` as last fetched, and refuses an ID taken on either or not one above the highest; the merge step fetches first and stops on any failure |
| K054 2.0.0 → 2.0.1, adapter manifest (G3) | AI-LLMSEC-015 moved to Part A, text unchanged; AI-LLMSEC-014 and AI-LLMSEC-015 added to the generated `AGENTS.md` |
| `.github/workflows/kb-check.yml`, DEP-H002 (G4) | `kb_check.py` on pull requests and pushes to `main`: read-only token, one action pinned to a commit. Python comes from the runner, so no second action is needed |
| K080 2.0.0 → 3.0.0 (G5) | Stage E runs `check_outputs.py` in a target's CI and records where each check runs, its mode and how it can be bypassed; stage G blocks through `--strict` |
| `check_outputs.py`, K100 2.13.0 → 2.14.0, K015 1.0.0 → 1.0.1 (G6) | CHK-WAIVER-DUE, report-only |
| `kb_check.py`, K100 (G7) | CHK-KB-REACHABLE: K080 is no route, wider self-test. CHK-KB-README-COUNTS, blocking |
| K079 1.4.0 → 1.4.1 (G8) | Step 2 says not to install dependencies to start an app |
| Deviations from the pack | Order: applied before `workflow-routing-p0` and `claude/nervous-bassi-a547ff` merged, because the approval ends today. DEP-H002 is not named in the pack; GOV-PRIN-005 requires it |
| Open (G5) | How a target's CI gets the scripts from a private repository. The pack recommends a copy at the pinned commit; it must hold `kb/tools/`, `06-schemas/` and `08-references/` in the same layout, because `check_outputs.py` reads them; K080 only says "from a pinned KB commit" |
| Covered by other decisions | The notes the pack marked "covered once merged" are covered: D-106 (tenant limits) and D-107 (K071 coverage; a skill that claims general audits) |
| Evidence basis (AI-INSTR-004) | `reported`, except G2: `observed` (D-105, row Collision). No trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier), general and security passes, of ddb2cec: approve, no blocking findings. Non-blocking, fixed: the self-test did not cover reading the logs of `main` from git (G2); the wording on what a target must copy (G5); the list of files that will conflict. Left as designed: on a pull request an unassigned decision ID only warns, and fails once on `main`, so the merging session assigns it (harness-review skill, step 10) |
| Re-review | Same reviewer, read-only (CQ-REVIEW-008), of 3649011: approve, no findings |
| Reconciliation | `main` at 3b14f3c (D-107) merged into the branch on 2026-12-24, at the owner's request ("reconcile the inbox branch"). Conflicts: K071 and K080 take the D-107 text with G1 and G5 re-applied; both decision-log entries kept; `dist/adapters` regenerated. `workflow-routing-p0` is not merged and still changes; whichever of the two branches merges second must reconcile K000, the README, this log and the adapters. Its K082 and K083 already conflict with `main` in either order |
| Reconciliation review | Same reviewer, read-only (CQ-REVIEW-008), of dd27d2a: approve, no blocking findings. Non-blocking: the Reconciliation row was imprecise about K082 and K083, fixed; K071 does not say that its plan names a missing running interface, so a delegated K079 may never reach the owner, left as a harness note |
| Merge | Branch already contained `main` (D-107) and `origin/main`; decision ID assigned with `kb_check.py --assign-decision-id` after the review, which changed only the placeholders, the regenerated adapters and this entry |
| Status | Done 2026-12-24 at the owner's go-ahead ("Merge, don't push"): merged to local `main`. Not pushed |

## D-109 — Workflow routing P0: K084, AI-ORCH-011, facets, requirements step, scoped discovery, request_ref (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/workflow-routing-p0-pack.md` (owner's request for a workflow audit and redesign) · **Decision:** "Approve G1–G5, today" (G1 to G5); later the same day "Run trial first" (G6); approval expires 2026-12-24 23:59 local, set by the approver. Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-24T09:39-05:00), the message time was not available.

| Item | Done |
|---|---|
| K084 Work Routing 1.0.0 (new) | Tracks, facets, ASSESS table and the LIGHT procedure (G1); registered in `catalog.json` |
| K053 2.1.0 → 3.0.0 | AI-ORCH-011 MUST: route every request before acting (G1) |
| K000 1.0.6 → 2.0.0 | "How agents load context" holds the intake steps; artifact count dropped, as D-108 did; status row (G1) |
| `gen_adapters.py`, `dist/adapters/`, root `README.md` | Sentence above the playbook index names K084; adapters regenerated; README counts, playbook table and typical paths (G1) |
| K082 2.3.0 → 3.0.0 | Facet documents and the matching profile load for both roles; feature tests come from the acceptance criteria; the result is checked against the original request (G2) |
| K083 2.0.0 → 3.0.0, K077 1.0.1 → 1.0.2 | Step 0 writes missing requirements, approved at Gate 1; facet documents load; K077 uses those requirements (G3) |
| K070 1.0.0 → 2.0.0 | `depth` parameter, report reuse, reuse findings (G4) |
| K016 2.0.1 → 3.0.0, K014 1.0.0 → 1.0.1, `task.schema.json` | A DOCS or CHORE task may quote its request in `request_ref` instead of linking a requirement or finding; two fixtures (G5) |
| Evidence basis (AI-INSTR-004) | `reported` for the gaps; `trial` for the adapter text: 26 sessions, $1.74. **Threshold not met**: blind score 10 of 12 (current version 5 of 12, 11 required), and one Gate 1 missed where the current version found it. K084's body and the playbook edits were not exercised. Result and limits in the pack, G6 |
| After the trial | The owner decided "Fix and retest" (2026-12-24). K000 and K084: choose DESIGN_FIRST at once when a design trigger is probable, and step down only when discovery shows none is needed. Second trial rules fixed in the pack before it ran. **Second trial: threshold not met** (40 sessions; $6.61 for both trials): 10 of 12 original instructions (11 required; current version 7), 6 of 6 new ones (current version 3), no Gate 1 missed, one instruction worse than the current version (6: the audit was not limited to its subject). The K077, K082 and K083 edits remain barely tested. Result and limits in the pack, G6. The owner decided "Fix and retest" again: K084 now limits an assessment to its subject and asks for a failing regression test in a defect's task; third trial rules fixed in the pack before it ran. **Third trial: threshold not met** (56 sessions; $13.82 for the three trials): 11 of 12 original instructions (current version 10), 7 of 7 new ones (current version 6), no Gate 1 missed; but instruction 6 is still worse (3 of 4 runs, current version 4 of 4), and 9 of 12 playbook runs passed (10 required), with S3 failing twice |
| Reviews of the fix and second trial (CQ-REVIEW-006) | Independent session: df23977 request changes (1 blocking, 7 non-blocking; all addressed in 8d83c9b); 6d3b4f3 request changes (2 blocking, 3 non-blocking; all applied in eef8fb9); eef8fb9 approve, before the third trial ran; ab4398d approve (4 non-blocking: three corrections to the record applied; one wording comment on K084 step 2 applied with the next fix). The approval covers the text and the record, not the merge |
| Not done | The installed global `AGENTS.md` is regenerated after the merge |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of afdfea7: request changes, 2 blocking, 6 non-blocking; all applied. K084: STANDARD records the finding or requirement and the task before the approval, and Outputs declares them (B1); in LIGHT the approver is named as reviewer and verifier, with the task fields, `dod` and a short T3 (B2); a facet counts only when the change affects its subject, and `stack` does not exclude LIGHT (N1); ASSESS rows for reviewing a change and for any other investigation (N2); the Proposed ADR declared (N3). K070: trigger follows K084 (N4); a report is updated in place, by section and revision (N5). `gen_adapters.py`: collaborators without the KB route from the track list (N6) |
| Deviations from the pack | The review fixes above; the pack's appendices keep the text as approved. N1 **widens** the LIGHT condition: the approved text allowed only the `ui` facet, and it now also allows `stack` and judges a facet by the subject changed, so a word on the sign-in page qualifies. DESIGN_FIRST also applies when a design trigger is only probable, which the approved text did not say. Both confirmed by the owner with the merge instruction, see Exception |
| Re-review | Same reviewer (CQ-REVIEW-008) of 9dbf585: approve, no blocking comments, 6 non-blocking, all applied: record for a refactor or removal (R1); `dod` completed after the approver answers (R2); `ai` facet covers agent instructions, skills and tool permissions, so they are never LIGHT (R3); this row's wording on N1 (R4); change review needs no K070 and declares its record (R5); K090 and K093 in `depends_on` (R6) |
| Third review | Same reviewer of 9782e85: approve, no comments |
| Exception | The owner decided "Merge as exception" (2026-12-24) after three trials that missed the threshold. The approver was told that this accepts the missed threshold, N1, and the K084 and K000 wording added since the approval (DESIGN_FIRST when probably needed, assessment scope, failing test), and that an independent review, a pull request, the merge and the update of the installed global rules follow. Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:21-05:00), the message time was not available; the approval expires 2026-12-24 23:59 local |
| Merge with `main` | D-104, D-105 and D-106 landed after this branch started. `origin/main` at aeafc53 merged into the branch; in K082 and K083 every row, step and criterion of both sides is kept, including D-106's tenant-limit condition and D-105's load-target row, as D-106 asked. K083 becomes 3.0.0, because both sides had used 2.0.0. Then `origin/main` at b5bd7b0 (D-107, D-108) merged as well: this entry, first assigned D-107, is renumbered D-109 (GOV-TRC-007); `dist/adapters` regenerated. The trials ran before both merges, so the combined text was not tested |
| K084 changes at the merge | The ASSESS row for K071 takes the text D-107 approved for it (G1 of `discovery/comprehensive-audit-pack.md`, approved until 2026-12-24 23:59 local). The scope rule also names NOT_ASSESSED, the status K071's coverage table uses since D-107; without it K084 and K071 disagreed. A new ASSESS row sends a single-subject audit without its own row to K071, limited with `focus_areas` |
| Approval of the merge edits | In session, the owner chose "Approve both, merge" for the scope wording and the new row, both quoted in the question, until 23:59 on 2026-12-24; the question also gave that expiry for the merge exception. Asked when to regenerate the installed global `AGENTS.md`, the owner chose "Right after this merge", which the question said waives D-107's order (its G5 trial first). Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:26-05:00) |
| Final review | Same reviewer (CQ-REVIEW-008) of a1b9e7d: approve, 5 non-blocking comments (X1 to X5), all addressed: the single-subject row, the owner's confirmation, the order against D-107, the expiry, and corrections to this record |
| Status | Approved for merge through a pull request, at the owner's go-ahead ("Merge as exception", then "Approve both, merge") |

## D-110 — Routing follow-ups: session-start message, single-subject audits, when installed rules change (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/routing-followups-pack.md` · **Decision:** "Approve all, today", in answer to "Do you approve G1 to G3, until 23:59 today?" (G1 to G3); approval expires 2026-12-24 23:59 local. It covers the edits, not pushing or merging. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T10:31-05:00), because the message time was not available.

| Item | Done |
|---|---|
| Session-start message (G1) | Outside the repository: `~/.claude/engineering-harness-session.md`, steps 2 and 3 route with K084 first and state the route line. Applied 2026-12-24T10:34-05:00; backup in `~/.claude/backups/engineering-harness-session.md.2026-12-24`; compared with the pack: only steps 2 and 3 differ from the backup |
| K084 1.0.0 → 1.0.1 (G2) | The ASSESS row for single-subject audits also names functionality or business logic (K071 area D) |
| Correction to D-107 and D-109 (G3) | Both treat regenerating the installed global `AGENTS.md` as a separate step after the merge. A `SessionStart` hook in the owner's user settings regenerates it from the main checkout whenever a session starts, so it changes at the first session start after that checkout is updated, if the generator succeeds. An order such as 'trial first, then regenerate' therefore does not hold; a trial that must come first has to run before the merge. |
| Evidence basis (AI-INSTR-004) | `reported`: the files read in session, and the hook's output reproduced and found identical to the installed `AGENTS.md`; no trial ran |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of 8156996: approve, 3 non-blocking comments, all applied: the full path in the session-start message (Z1), when the installed rules change (Z2), when G1 was applied (Z3) |
| Approval of the rewording and the merge | In session, the owner chose "Approve both" for Z1 and Z2, both quoted in the question, until 23:59 on 2026-12-24, and "Push and merge". Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:34-05:00) |
| Status | Approved for merge through a pull request, at the owner's go-ahead ("Push and merge") |

## D-111 — Harness inbox 2026-12-24 (2): K071 asks for a running app, run limits outside trial prompts (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-24-2-pack.md` (2 harness notes) · **Decision:** "Approve both, today" (G1 and G2); approval expires 2026-12-24 23:59 local, set by the approver. It covers the edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T10:32-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K071 3.0.1 → 4.0.0 (G1) | Step 2 asks for a running instance with the plan, without waiting, and the coverage row of area I records the answer; K079's assignment names the instance or says none is authorized yet |
| `run_session.py`, README (G2) | Option `--max-budget-usd`: passed to the CLI, recorded as `max_budget_usd`, not mentioned in the prompt |
| harness-review skill (G2) | Trial steps 2 and 5: same budget for both runs, no limit in the prompt, a capped run is NOT_RUN |
| Evidence basis (AI-INSTR-004) | `reported` for G1; `observed` for G2 (D-107 trial, one run). No trial ran, so the effect on agent behaviour is unproven |
| Other pending packs | `comprehensive-audit-pack.md` (G9) and `codebase-health-pack.md` (G4) also edit K071; whichever merges later takes the next version and re-applies its text |
| Cap test (G2) | One run on Haiku with a cap of $0.001 (Claude Code 2.1.334): the CLI stopped with `subtype` `error_max_budget_usd`; the runner recorded `is_error` true and exit code 1. Estimated spend was $0.0108, past the cap. The cause is in `<identity>.raw.json`, not in the session record. 0, -1, `nan` and text are refused; the added option does not appear in the prompt |
| Review | Independent read-only review (CQ-REVIEW-007, top tier), general and security passes, of abe330d: approve, no blocking findings, 4 non-blocking. The records on the other packs were out of date: corrected in the next row. Left as harness notes, because they change approved text or go beyond it: K071 does not say who captures the screens when an instance is named late; the trial procedure does not say that a capped run's cause is in `<identity>.raw.json`, and `run_session.py` has no self-test |
| Correction (2026-12-24, after the review) | The pack (section 4) and the row "Other pending packs" were out of date when committed. `codebase-health-pack.md` is approved and committed (d77accd) and also takes K071 to 4.0.0, so the branch that merges second must renumber and re-apply its text. The second trial (G10 of `comprehensive-audit-pack.md`) was approved and has run (f005182); G9 is still undecided. That trial's prompt named no limit, and the D-107 run again gave its budget as a reason for a short audit. So the limit in the prompt does not explain that behaviour (one run), and G2 stands as trial hygiene, not as a fix for that behaviour |
| Merge with `main` and re-review | `origin/main` at e0a1a5b (D-110) merged into the branch; only this log conflicted, both entries kept. Same reviewer, read-only (CQ-REVIEW-008), of 3e23f0c: approve, no blocking findings, 1 non-blocking (wording of the Correction row), applied |
| Merge | Decision ID assigned with `kb_check.py --assign-decision-id` after the re-review, which changed only the placeholders, the regenerated adapters, that wording and these last rows |
| Status | Done 2026-12-24 at the owner's go-ahead ("Merge, don't push"): merged to local `main`. Not pushed |

## D-112 — Codebase health: judging structure, module boundaries, setup documentation, standards enforcement table (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/codebase-health-pack.md` (an external proposal pasted by the owner in session, audited read-only) · **Decision:** "Approve, end of today", in answer to "Do you approve KB edits G1 to G5, expiring at the end of today?" (G1 to G5); approval expires 2026-12-24 23:59 local, set by the approver. It covers the edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T10:32-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K031 1.0.0 → 2.0.0 (G1) | CQ-QUAL-007 MUST: a structural finding names its maintenance cost; CQ-QUAL-003 names the two new checks |
| K030 3.0.0 → 3.1.0 (G2) | ARC-DES-013 SHOULD: record the modules, their owner roles and allowed dependencies, without cycles |
| K051 1.0.1 → 2.0.0 (G3) | DOC-ENG-008 MUST: setup documentation reachable from the README |
| K071 5.0.0 → 6.0.0 (G4) | Standards enforcement table in area A; re-runs compare it with the previous audit |
| K100 2.14.0 → 2.15.0, K111 1.9.0 → 1.10.0 (G5) | CHK-DUPLICATION, CHK-COMPLEXITY and CHK-DEP-BOUNDARIES, report-only and not implemented by the harness; dependency-cruiser, import-linter and Deptrac as researched candidates |
| `README.md` | Rule counts: 478 rules, 418 MUST and 60 SHOULD |
| Evidence basis (AI-INSTR-004) | `reported`: the KB was read; no trial ran, so the effect on audits is unproven |
| Deviations from the pack | None: Appendix A applied as approved, on `main` at de646a6. K071 took 4.0.0 there and 5.0.0 after D-111 (approved with G8), then 6.0.0 after D-107 G9 and G11 took 5.0.0 |
| Review | Independent read-only review (CQ-REVIEW-007, top tier) of d77accd, by a separate agent session (Claude Opus 5.6) without the author's conversation: request changes, 1 blocking (CQ-QUAL-007 leaves structural candidates without a permitted outcome under GOV-EVID-018) and 6 non-blocking. The applied text matched the approved text. Corrections proposed as G6 and G7 in the pack |
| Review fixes (G6, G7) | Second approval in session: "Approve, end of today", in answer to "Do you approve corrections G6 and G7, expiring at the end of today?" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:38-05:00), because the message time was not available. G6: K031 lists structural candidates without a shown cost apart from the findings; K071 table columns, rows and baseline; K030 concept and source. G7: K074 3.0.1 → 4.0.0, DUPLICATE only for copies that should be merged. Applied as approved |
| Re-review | Same reviewer, read-only (CQ-REVIEW-008), of 606dfa4: approve, no blocking findings, 4 non-blocking. R4 (status row) applied; R1 to R3 change KB text and are proposed as G8 in the pack |
| Last fix and merge approval (G8) | Third approval in session: "Approve both, no push", in answer to "Approve G8 and the merge to local main, without pushing, until the end of today?" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:41-05:00), because the message time was not available. K031: a candidate that points to a security problem or wrong behaviour stays under GOV-EVID-018. K071: where the duplication figure and the list of candidates without a shown cost go. K099 1.4.0 → 1.4.1: pointer in T11 |
| Merge with `main` | `main` at 0e308aa (D-110, D-111) merged into the branch. Conflicts: the `sources` line of K071 (both decisions kept) and the end of this log (both sides kept, this entry last) |
| Final review | Same reviewer, read-only (CQ-REVIEW-008), of 5256871 (G8 and the merge of `main` at 0e308aa): approve, no blocking findings, 1 non-blocking (old K071 version in the pack), applied |
| Decision ID | Assigned with `kb_check.py --assign-decision-id` after the final review, which changed only the placeholders, that pack row and these last rows |
| Interrupted merge | Another session merged D-107 G9 and G11 (3e28167) between the check of `main` and the merge, so the merge conflicted in the main checkout. It was undone with `git merge --abort`; the checkout was clean before it and equal to `main` after it, and `kb_check.py` passed there |
| Second merge with `main` | `main` at 3e28167 merged into the branch. K071 conflicts: step 9 keeps this decision's text and step 10 is D-107's; the sub-assessment criterion is D-107's and the enforcement-table criterion stays, in the body and the skill block |
| Second merge review | Same reviewer, read-only (CQ-REVIEW-008), of dc0b0c5: approve, no blocking findings, 2 non-blocking: when the duplication row is completed (left as a harness note) and this entry's status (applied) |
| Agreement to K071 6.0.0 | Fourth approval in session: "Merge, don't push", in answer to "Merge to local main with K071 as 6.0.0, without pushing, until the end of today?" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:45-05:00), because the message time was not available |
| Status | Done 2026-12-24 at the owner's go-ahead ("Merge, don't push"): merged to local `main`. Not pushed by this session |

## D-113 — Harness inbox 2026-12-24 (3): why a run stopped, late screens, the duplication row (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-24-3-pack.md` (3 harness notes) · **Decision:** "Approve all, today", in answer to "Approve G1, G2 and G3 until the end of today?"; approval expires 2026-12-24 23:59 local, set by the approver. It covers the edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T10:51-05:00), because the message time was not available.

| Item | Done |
|---|---|
| `run_session.py`, `kb_check.py`, README (G1) | The session record holds `result_subtype`; new `--self-test`, run by CHK-KB-PROJECT-CHECKS |
| harness-review skill (G1) | Trial step 5 names the field that shows a run stopped by its cap |
| K100 2.15.0 → 2.15.1 (G1) | The CHK-KB-PROJECT-CHECKS row names all five scripts |
| K071 6.0.0 → 7.0.0 (G2, G3) | Step 2: K079 captures late screens and checks its findings again. Steps 3 and 5: the duplication row is completed in step 5 |
| Evidence basis (AI-INSTR-004) | G1: `observed` for `result_subtype` and the skill (cap test of D-111) and for the self-test, K100 and README edits (the files were read), `reported` for the `kb_check.py` wiring; `reported` for G2 and G3. No trial ran, so the effect on agent behaviour is unproven |
| Review | Independent read-only review (CQ-REVIEW-007, top tier), general and security passes, of 35f7258: request changes, 1 blocking (B1: K071 step 2 gives the capture to K079 also in `quick`, where K079 does not run) and 6 non-blocking. The applied text matched the approved text. N4 (evidence basis in this entry) applied; B1 and N1 to N3 change KB text and are proposed as G4 in the pack; N5 and S1 left as a harness note |
| Review fix (G4) | Second approval in session: "Approve G4, today", in answer to "Approve G4, the correction to K071, until the end of today?" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:55-05:00), because the message time was not available. K071 steps 2 and 5: who captures late screens where K079 does not run or there are no subagents; the duplication row is completed only when K074 ran. Applied as approved; K071 stays at 7.0.0 |
| Re-review | Same reviewer, read-only (CQ-REVIEW-008), of 35f7258..197b841: approve, no blocking findings, 1 non-blocking (R1: late screens when K079 failed or reached a run limit), left as a harness note |
| Merge | Third approval in session: "Merge and push", in answer to "Merge harness-inbox-2026-12-24-3 into local main as D-113 today?", transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T10:56-05:00), because the message time was not available. Decision ID assigned with `kb_check.py --assign-decision-id` after the re-review, which changed only the placeholders and these last rows |
| Status | Approved for merge to local `main` and push, at the owner's go-ahead ("Merge and push") |

## D-114 — UX design quality: design before code, research and mock-ups, verification against the approved design (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/ux-design-quality-pack.md` (the owner's request of 2026-12-24, audited read-only) · **Decision:** "Approve all, today", in answer to "Which groups of the UX design pack do you approve, and until when?" (G1 to G5); approval expires 2026-12-24 23:59 local, set by the approver. It covers the edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T11:37-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K043 4.0.1 → 7.0.1 (G1, G2, G3, G5) | UX-UI-010 SHOULD → MUST, with the definition of substantial interface work; new MUST rules UX-UI-015 (research, directions, mock-ups) and UX-UI-016 (the author renders and compares); UX-UI-013 compares with the approved design |
| K083 3.0.0 → 5.0.0 (G1, G2) | Interface path; step 6 in detail |
| K084 1.0.1 → 3.0.0, K077 1.0.2 → 2.0.0 (G1, G5) | New and redesigned screens are DESIGN_FIRST; tasks set `interface_change` |
| K079 1.4.1 → 3.0.0 (G2, G3) | Research required when the user asked for a better interface; rubric of 13 criteria with anchors for 2, 3 and 5. Nested boxes that hide the structure are scored, which changes one point of D-73 |
| K082 3.0.0 → 5.0.0 (G3, G5) | UI steps for implementer, verifier and approver; escalation after the third failed round |
| K099 1.4.1 → 1.6.0, K051 2.0.0 → 2.1.0 (G2, G3) | T9 and T3 sections; `docs/design/mockups/` |
| K112 1.0.0 → 1.1.0 (G4) | 14 entries (27 in all) and starting templates |
| K091 schema, `check_outputs.py`, K100 2.15.1 → 2.16.0 (G5) | `interface_change`, `ui_round`; CHK-UI-DESIGN-RECORD and CHK-UI-ROUND, report-only |
| K000 2.0.0 → 3.0.0, `README.md`, `dist/adapters/` | Routing text; 480 rules, 421 MUST and 59 SHOULD; adapters regenerated |
| Evidence basis (AI-INSTR-004) | Problem: `observed` for hierarchy, density, missing alternatives and scores for unseen items, otherwise `reported`. No trial ran, so the effect on interfaces is unproven |
| Deviations from the pack | None: the five patches applied to `main` at 59dca53, with the approval date filled in; then G6 as approved |
| Review before approval | Independent read-only review of the pack, three rounds: 7 blocking findings, then 1, then approve |
| Review | Independent read-only review (CQ-REVIEW-007, top tier), general and security passes, of 675108f, by a session that wrote none of it and had not seen its author's conversation: request changes, 2 blocking (two claims in K112 that their sources do not support or that leave out a warning) and 8 non-blocking; the security pass has no blocking finding. The applied text matched the approved text. All 10 change approved text and are proposed as G6 in the pack, which the same reviewer checked before the decision |
| Review fixes (G6) and merge approval | Second approval in session: "Approve, merge, push", in answer to "Approve G6 and then merge the UX change into local main and push, until the end of today?" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T11:54-05:00), because the message time was not available. G6: K112 corrections, K083 captures when `file://` is refused, K084 place of the text mock-up, `check_outputs.py` and K100 robustness. No version change, because G1 to G5 were not merged |
| Review of G6 | Same reviewer, read-only (CQ-REVIEW-008), of `g6.patch` before it was applied: approve, 3 non-blocking remarks included, then approve on the final patch. One note left open: a capture stored under a `registers/` folder is not accepted as evidence |
| Decision ID | Assigned with `kb_check.py --assign-decision-id` after the review, which changed only the placeholders and these last rows |
| Status | Approved for merge to local `main` and push, at the owner's go-ahead ("Approve, merge, push") |

## D-115 — Harness inbox 2026-12-24 (4): shared git settings, runner self-test, late screens, browser options (2026-12-24)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/inbox-2026-12-24-4-pack.md` (4 harness notes) · **Decision:** "Approve all, today", in answer to "Approve all four harness changes (G1–G4), valid until the end of today?"; approval expires 2026-12-24 23:59 local, set by the approver. It covers the edits on a branch, not merging or pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-24T16:33-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K053 3.0.0 → 4.0.0 (G1) | AI-ORCH-012 MUST: an agent does not write git configuration that outlives its work or that other worktrees share |
| `run_session.py --self-test` (G2) | Runs `main` once against a stand-in CLI and reads the saved session record; checks that the permission mode and the allowed tools reach the command exactly as given. The four faults named in the pack were planted again and each is now reported |
| K071 7.0.0 → 8.0.0 (G3) | Step 2: the audit session captures late screens when K079 failed for good or reached a run limit; area I is then at most PARTIAL |
| K111 1.10.0 → 1.10.1 (G4) | "Browser inspection for agents": `--browser chromium`, the exact build it needs, and the fallback |
| `README.md`, `dist/adapters/` | 481 rules, 422 MUST and 59 SHOULD; adapters regenerated. The README counts are not named in the pack; they follow from G1 and CHK-KB-README-COUNTS requires them |
| Evidence basis (AI-INSTR-004) | `observed` for G1, G2 and G4; `reported` for G3. No trial ran, so the effect on agent behaviour is unproven |
| Review | Independent read-only review (CQ-REVIEW-007, top tier), general and security passes, of 2a46a31: approve, 0 blocking and 5 non-blocking (R1 to R5); the security pass has no finding that weakens a control. The applied text matched the approved text. R1, R2, R4 and R5 change approved text and R3 changes the self-test; all five are proposed as G5 in the pack |
| Review fixes (G5) and merge approval | Second approval in session: "Approve, merge, push", in answer to "Approve G5, then merge and push the harness changes, valid until the end of today?" (expires 2026-12-24 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-24T16:38-05:00), because the message time was not available. R1 to R5 applied as approved. No version change, because G1, G3 and G4 were not merged |
| Re-review | Same reviewer, read-only (CQ-REVIEW-008), of 2a46a31..d14aeee: approve, no findings |
| Decision ID | Assigned with `kb_check.py --assign-decision-id` after the re-review, which changed only the placeholders and these last rows |
| Status | Approved for merge to local `main` and push, at the owner's go-ahead ("Approve, merge, push") |

## D-116 — Legal, privacy and regulatory compliance (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/legal-compliance-pack.md` · **Decision:** "Approve G1 to G5. Apply all five on this branch and get an independent review; no merge or push", in answer to "Which groups do you approve, valid until the end of today?"; approval expires 2026-12-29 23:59 local. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-29T10:22-05:00), because the message time was not available.

| Item | Done |
|---|---|
| Reopens D-56 for GAP-PRIV | Consent, data-subject requests and transfers are now covered as system capabilities; impact assessments stay closed by design |
| K050 1.0.0 → 2.0.0 (G1) | PRIV-DATA-007 to -009 MUST, PRIV-DATA-010 SHOULD |
| K027 1.0.0 → 2.0.0 (G1) | OBS-IR-004: detection time and reporting deadline |
| K056 1.0.0, new (G2) | LEGAL-OBL-001 to -003, LEGAL-DOC-001, LEGAL-IP-001, LEGAL-SALE-001, LEGAL-MKT-001 MUST; LEGAL-DOC-002 SHOULD |
| Domain code `LEGAL` (G2) | `vocabularies.json`, `common.defs.schema.json`, K013 3.1.0 → 3.2.0 |
| K017 1.0.1 → 1.1.0, K051 2.1.0 → 2.2.0 (G2) | Home of the obligations register |
| K115 1.0.0, new (G3) | Colombia reference: dated facts and four points not established |
| K071 8.0.0 → 9.0.0, K084 3.0.0 → 4.0.0, K070 2.0.0 → 3.0.0 (G4, version corrected by G6) | Area K, `legal` facet and ASSESS row, discovery item 16 |
| K045 5.0.1 → 6.0.0 (G5) | Legal condition in QA-REL-001 |
| K000 3.0.0 → 3.1.0, `README.md`, gap register | 493 rules, 432 MUST and 61 SHOULD. `dist/adapters/` checked: a fresh generation is identical, so it did not change |
| `kb/tools/kb_check.py` | Amendment: the file was missing from the pack. "Yes, add LEGAL (Recommended)", in answer to a question naming lines 18 and 19, valid until the end of 2026-12-29; transcribed at 2026-12-29T10:24-05:00 (system clock). `LEGAL` added to the domain and rule-reference patterns |
| Evidence basis (AI-INSTR-004) | `reported`. No trial ran, so the effect is unproven |
| Deviations from the pack | Text the pack did not quote, added when it was applied: K056 Purpose, related-rules table and "Not covered"; the K013 domain-code section; the K050 Purpose and Gaps edits; the Verification and Enforceability lines of the 12 rules; the K071 governing-rule rows and completion criterion. Only the K071 criterion adds an obligation (B2) |
| Review | Independent read-only review (CQ-REVIEW-007, top tier), general and security passes, of 3db8898: request changes, 5 blocking (B1 to B5) and 10 non-blocking (N1 to N10). The 12 rules and the K115 table match the approved text; `kb_check.py` 27 pass, 0 fail, 2 warn. The security pass found no control removed, and two points that weaken protection in practice (B5, N2). N1 is the row above; the rest are proposed as G6 in the pack |
| Not verified | Andean Decision 351 was not re-read by the reviewer (the address tried returned 404); Law 23 of 1982 was read only through Law 1450 |
| Review fixes (G6) | Second approval in session: "Approve G6. Apply all 14 fixes here and have the same reviewer recheck; no merge or push", in answer to "What should I do with the G6 corrections, valid until the end of today?" (expires 2026-12-29 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-29T10:32-05:00), because the message time was not available. B1 to B5 and N2 to N10 applied as approved. Only K070 changes version, because G1 to G5 were not merged |
| Re-review of G6 | Same reviewer, read-only (CQ-REVIEW-008), of 3db8898..303c061: approve, 0 blocking and 2 non-blocking (C1, C2); all 15 findings resolved; the security and privacy pass found no control weakened; `kb_check.py` 27 pass, 0 fail, 2 warn. C1 and C2 change approved text and are proposed as G7 in the pack |
| Clarifications (G7) and merge approval | Third approval in session: "Approve G7, merge. Apply both clarifications, get them rechecked, merge to local main; no push", in answer to "How should I finish this change, valid until the end of today?" (expires 2026-12-29 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-29T10:39-05:00), because the message time was not available. C1 and C2 applied as approved; no version change, because the change was not merged |
| Re-review of G7 | Same reviewer, read-only (CQ-REVIEW-008), of 303c061..6157cda: approve, no comments; the security and privacy pass found no control weakened; `kb_check.py` 27 pass, 0 fail, 2 warn |
| ID | D-116, assigned at merge with `kb_check.py --assign-decision-id` (GOV-TRC-007) |
| Status | Done 2026-12-29; merged into local `main` from branch `claude/nervous-gould-e52aaa` under the G7 approval; pushed 2026-12-29, KB check passed |

## D-117 — Standards compliance: catalog, applicability decisions, assessment playbook, AI governance (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/standards-compliance-pack.md` (design `DESIGN-COMP-001`), `discovery/standards-compliance-edits-pack.md` (exact edits) · **Decision:** "Approve and apply. Apply and commit on this branch; no merge or push. Valid until 31 Dec 2026", in answer to "Apply the standards edits on this branch, valid until 31 Dec 2026?"; approval expires 2026-12-31 23:59 local. It covers the patch with SHA-256 `577da1ebeffb040f03f29662e71d95a70a9e8f60400d46849d42cddfb328463b`, committing on the branch, and neither merging to `main` nor pushing. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-29T11:13-05:00), because the message time was not available.

| Item | Done |
|---|---|
| Design approval | `DESIGN-COMP-001`, phases 1 to 3, approved the same day and recorded in the design pack |
| Reopens D-44 in part | NIST SP 800-218 (CHECK) and OWASP SAMM (SELECT) enter the catalog. No external framework replaces the KB's rules |
| K110 1.2.0 → 1.3.0 | Compliance catalog: 37 entries, 30 of them `unconfirmed` |
| K057 1.0.0, new | GOV-COMP-001 to -005, AI-GOV-001 and -002 MUST; AI-GOV-003 SHOULD |
| K085 1.0.0 and K086, new | Assessment playbook and compliance entry schema |
| K013 3.2.0 → 3.3.0, K095, `vocabularies.json`, `common.defs.schema.json` | Decision, obligation, method and review values |
| K099 1.6.0 → 1.7.0 | Report template T12 |
| K084 4.0.0 → 4.1.0, K051 2.2.0 → 2.3.0, K017 1.1.0 → 1.2.0, K000 3.1.0 → 3.2.0 | Routing row, folders, ownership row, index |
| Checks, K100 2.16.0 → 2.17.0 | CHK-COMP-COVERAGE and CHK-COMP-EDITION, report-only; CHK-KB-VERSIONS-PINNED also covers the catalog |
| `README.md`, `dist/adapters/` | 501 rules, 439 MUST and 62 SHOULD; adapters regenerated |
| Scope change | D-116 was merged while this was drafted. The design's legal and privacy rules and its Colombian laws were dropped in favour of D-116, and the new standard became K057 |
| Not covered by D-116 or this decision | Ley 527 of 1999, SIC External Circular 002 of 2024, Ley 1266 of 2008, and a check that users can reach a required legal text |
| Evidence basis (AI-INSTR-004) | `reported`. No trial ran, so the effect is unproven until phase 3 |
| Review before approval | Independent read-only review (CQ-REVIEW-007, top tier) of the draft in a throwaway clone; outcomes in section 4 of the edit pack. One sentence in K085 step 6 was added after the last of them |
| Review of the commit | Same reviewer, read-only, general and security passes, of cba492e: approve, 0 blocking and 4 non-blocking; no control weakened; the new K085 sentence is covered. Three points corrected the packs and this entry. The fourth changes `kb/` and is proposed as G2 in the edit pack |
| G2 and merge approval | Second approval in session: "Approve G2, merge. Apply the one-row fix, recheck, assign the ID, merge to local main; no push", in answer to "How should I finish this change, valid until 31 Dec 2026?" (expires 2026-12-31 23:59 local), transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-29T11:18-05:00), because the message time was not available. G2 applied as approved; no version change, because K085 was not merged |
| Re-review of G2 | Same reviewer, read-only (CQ-REVIEW-008), of cba492e..d99acf1: approve, no findings |
| ID | D-117, assigned at merge with `kb_check.py --assign-decision-id` (GOV-TRC-007) |
| Status | Done 2026-12-29; merged into local `main` from branch `claude/musing-wilson-15e8f0` under the G2 approval; not pushed. Next: phase 3, a trial on a project the owner names |

## D-118 — Wiring gaps of the legal rules: routing, setup, discovery and a register check (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/legal-wiring-pack.md` · **Decision:** "Approve all, merge. Apply, get it reviewed, then merge to local main if approved; no push", in answer to "Which groups do you approve, valid until the end of today?"; approval expires 2026-12-29 23:59 local and covers G1 to G3 and the merge to local `main` after an approving review. Transcribed in session under GOV-AUTH-014; granted_at is the system clock when this entry was written (2026-12-29T10:57-05:00), because the message time was not available.

| Item | Done |
|---|---|
| K084 4.1.0 → 5.0.0, K080 3.0.0 → 4.0.0 (G1) | The `personal-data` facet also loads K056, and K115 for Colombia; setup maps every document in `kb/03-standards/` instead of K030–K055 |
| K070 3.0.0 → 4.0.0 (G2) | Step 5: report a missing obligations register or an overdue review, and propose one task |
| K056 1.0.0 → 1.1.0 (G3) | Section "Register layout"; LEGAL-OBL-001 names its check, its text is unchanged |
| K100 2.17.0 → 2.18.0, `kb/tools/check_outputs.py`, `README.md` (G3) | CHK-LEGAL-REGISTER, report-only, with `--legal-register` |
| D-116 status row | Corrected from "not pushed" to pushed on 2026-12-29 with the KB check passed |
| Deviations from the pack | Added when it was applied: the good output fixture has a register (`kb/tools/output-fixtures/good/docs/registers/legal-obligations.md`), which the self-test needs; K070 lists LEGAL-OBL-001 and -003 among its governing rules; front matter sources and related documents; the LEGAL-OBL-001 Note names the check |
| Evidence basis (AI-INSTR-004) | `observed` for the gaps (read in the KB), `reported` for the harm. No trial ran, so the effect is unproven |
| Review | Independent read-only review (CQ-REVIEW-007, top tier), general and security passes, of b91453a: request changes, 1 blocking (B1) and 9 non-blocking (N1 to N9). G1, G2 and the K056 text match the pack, and all listed deviations are acceptable. B1: CHK-LEGAL-REGISTER passed registers whose later entries it had skipped, for example after a blank line. The security pass found no control weakened |
| Review fixes | In `check_outputs.py`, within G3, because they make the check give the results its approved table states: a table's rows are read past blank lines, comments and subheadings, and a part that looks like an entry but cannot be read gives the approved "could not be read, review by hand" WARN instead of a PASS (B1); linear parsing and the shared size limit (N1); an unreadable file gives a WARN (N2); more placeholders, and a decision date in the future is not valid (N3); more self-test cases (N5); "and N more" (N6); fences, bold text, trailing sentences (N9); IDs are cleaned before printing (security pass). The WARN when the "No obligation applies" line stands beside entries that apply or are undecided is a new row, based on the K056 text "in place of the table". The K100 row states the limits (part of N4) |
| Proposed as G4 | The rest of N4, N7 and N8 change approved text or a file outside the pack: group G4 in the pack |
| Re-review 1 | Same reviewer, read-only (CQ-REVIEW-008), of b91453a..2c0ff03: request changes, 1 blocking (R1) and 3 non-blocking (R2 to R4). B1 and the other findings are resolved; the fixes, including the extra WARN row, are within G3 and need no separate approval; the security pass found an improvement. R1: a name or source written as underscores counted as filled. R1 to R4 fixed in `check_outputs.py` with a test for each |
| Second approval (G4 and merge) | "Approve G4, apply it, recheck, then merge", with the expiry "Single use" in answer to "Until when is your approval of G4 (...), its recheck and the merge to local main valid?": expires 2026-12-29 23:59 local, single use, consumed by this application and merge; the option chosen says no push. Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-29T11:21-05:00), because the message time was not available |
| G4 applied | N4: CHK-LEGAL-REGISTER warns when the Facts section is missing or empty and when an entry that applies has no control or evidence, and its PASS message claims less; the K100 row follows. N7: K070 step 5 says when to read K056. N8: K099 1.7.0 → 1.7.1, T1 item 16 names the state of the register (PATCH: the duty is already in K070) |
| Re-review 2 | Same reviewer, read-only (CQ-REVIEW-008), of 2c0ff03..bd688c2: request changes, 3 blocking (B2 to B4) and 6 non-blocking (C1 to C6). R1 to R4 are resolved, no plausible false PASS was found and no control is weakened. B2: a Facts section with subheadings was reported as missing. B3: links in brackets counted as empty cells. B4: `main` had gained D-117, which conflicts with this branch. B2, B3, C1, C2 and C6 fixed with a test for each; C3 to C5 left as they are (acceptable by the layout, or a stricter result) |
| Merge of `main` | While this was under review, `main` gained D-117 (4b4c9f8), which adds to the same places. `main` was merged into the branch: both sets of additions are kept, and K084, K099 and K100 are renumbered from D-117's versions. The D-116 status row keeps "pushed" |
| Re-review 3 | Same reviewer, read-only (CQ-REVIEW-008), of bd688c2..52fbaa1, including the merge of `main`: approve, 0 blocking and 3 non-blocking (D1 to D3); nothing from D-117 or this change was lost, no contradiction between them, no control weakened; `kb_check.py` 27 pass, 0 fail, 2 warn. Left open: an unfilled facts form can still count as content (D1, D3), and C1 is fixed except for a name followed by "(pending)" (D2) |
| ID | D-118, assigned at merge with `kb_check.py --assign-decision-id` (GOV-TRC-007) |
| Status | Done 2026-12-29; merged into local `main` from branch `legal-wiring` under the second approval, which is now consumed; not pushed |

## D-119 — Harness gateway: design approved, phase 0 planned (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `docs/design/harness-gateway.md` revision 3 and the documents it lists · **Decision:** "Approve the design. Until 31 Jan 2027, level L2, harness repo first. I plan phase 0, build nothing", recorded as APR-GW-001 under GOV-AUTH-014.

| Item | Done |
|---|---|
| Direction | Agents work in containers and their results leave only through a gateway that runs the checks (ADR-001, ADR-004 accepted) |
| Decided | D3: this repository first. D4: ASVS L2 |
| Still open | D1, D2 and D5 to D10 in the design; ADR-002 and ADR-003 stay proposed |
| Review | Two independent read-only reviews (CQ-REVIEW-007, top tier) of revisions 1 and 2: request changes both times. Revision 3 applies the fixes and was not rechecked; the approver was told |
| Phase 0 | TASK-GW-001 to TASK-GW-004 in `discovery/registers/tasks/`, approved on 2026-12-29 with "All four tasks", recorded as APR-GW-002. Their state is in the task records |
| Evidence basis (AI-INSTR-004) | `observed` for the gaps (documentation and repository settings read), `reported` for the effect. No trial ran |
| Not changed | `kb/`, GitHub settings, credentials |
| Machine and account details | Left out of the published files by TASK-GW-001; no decision, rule or test changed by that |
| Status | Published by pull request under APR-GW-002 |

## D-120 — Every rule has a proof: design approved, steps A and B planned (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `docs/design/rule-enforcement.md` revision 3, `docs/design/rule-proof-map.csv`, `docs/design/rule-triggers.csv` · **Decision:** "Approve all four. Until 31 Jan 2027: accept E1–E4, open the pull request, plan steps A and B only", recorded as APR-ENF-001 under GOV-AUTH-014.

| Item | Done |
|---|---|
| Direction | Each of the 439 mandatory rules gets a proof, a trigger and a point where it blocks |
| E1 | When building or changing an app, the result of 43 rules worded as assessments must pass. Takes effect only when the rule text changes (MAJOR) |
| E2 | Rules without a working proof are listed openly and never shown as passed; enforcement is switched on area by area |
| E3 | A technology without a profile stops work before it starts, and the owner decides |
| E4 | The map in the knowledge base first, then a report per project |
| Finding | No harness check that can block inspects an application's code; 302 of the 439 rules have no linked check |
| Review | Independent read-only reviews (CQ-REVIEW-007, top tier) of revisions 1 and 2: request changes both times. Revision 3 applies the fixes; the approver was told that the reviewer had not seen them |
| Review of the commit | Same reviewer, read-only, of 19913d1: general pass request changes, 2 blocking (completion checklists of phase 0; TASK-ENF-003 not buildable as written) and 8 non-blocking; it confirmed that the fixes in revision 3 are applied. Security pass approve. Re-review of a957fb4: request changes, 2 blocking, both in the phase 0 checklists; fixed. The phase 0 review session checked the two open points of TASK-GW-004: VERIFIED |
| Planned | TASK-ENF-001 to TASK-ENF-003 in `discovery/registers/tasks/`. None is approved for building |
| Gateway phase 0 | TASK-GW-002 to TASK-GW-004 verified. TASK-GW-001 is merged but BLOCKED: criterion 2 is not met, the owner accepted that, and the waiver needs an expiry and a review date. Records published with this entry |
| Evidence basis (AI-INSTR-004) | `observed` for the counts (read in the KB and K100), `reported` for the effect. No trial ran |
| Not changed | `kb/`, check modes, GitHub settings, projects |
| Review before merge | Same reviewer, read-only, of b95bec1: approve, general and security passes, no blocking comment |
| Merge approval | "Merge it", with the line "Today only: assign the decision number, recheck, then squash-merge. Build nothing", in answer to "What should I do with pull request 11?". Expires 2026-12-29 23:59 local, consumed by this merge. Transcribed under GOV-AUTH-014; granted_at is the system clock when this row was written (2026-12-29T14:28:11-05:00), because the message time was not available |
| ID | D-120, assigned before merge with `kb_check.py --assign-decision-id` (GOV-TRC-007) |
| Status | Published by pull request 11 |

## D-121 — The rule map is in the knowledge base, with a check that keeps it complete (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `TASK-ENF-001`, `docs/design/rule-enforcement.md` step A · **Decision:** "Both", with the line "Both tasks until 31 Jan 2027, in two separate pull requests; ask before merging", recorded as APR-ENF-002 under GOV-AUTH-014.

| Item | Done |
|---|---|
| `kb/policy/` | `rule-proof-map.csv` and `rule-triggers.csv` moved from `docs/design/`, content unchanged |
| `kb/tools/kb_check.py` | CHK-KB-RULE-PROOF: fails when a mandatory rule has no row or more than one, or when a row has an unknown value, a wrong document or a state that differs from K100. Its self-test plants 44 problems |
| K100 2.18.0 → 2.19.0 | The new check, and a State column that marks the 11 checks K100 already described as not implemented. No mode changed |
| `README.md` | Layout, the check, and what adding a mandatory rule or a check now needs |
| Blocking from the start | A structural check of the knowledge base, like the others in group A; its first run on the real map had no error. It stops pull requests in this repository only |
| Found by the check | Six rules name five checks that K100 does not have (proposal in TASK-ENF-002). 77 rules name other checks than K100 links to them; listed as a warning, not corrected here |
| Accepted by the approver | Criterion 3 of the task is met for the map only: trigger definitions stay as short prose. Merging pull request 12 is approved in APR-ENF-003 |
| Limits | Trigger definitions are short prose: the check finds rule text copied into them, but not any other text. It is not a secret scanner. It shows that every rule has a classification, not that the classification is right, and it enforces no rule in any project |
| Evidence basis (AI-INSTR-004) | `observed` for the gap (rules could be added without a proof). No trial ran |

## D-122 — Results must pass, missing proofs are shown, unknown technology needs a choice (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/rule-enforcement-pack.md` (G1 to G4), `TASK-ENF-004` · **Decision:** "Accept all eight", with the line "Approve G1 to G4 with my recommendations until 31 Jan 2027. I apply them; ask before merging", recorded as APR-ENF-005 under GOV-AUTH-014.

| Item | Done |
|---|---|
| G1 | GOV-DOD-007: when an application is built or changed, 41 "assess" rules must pass, and 22 analyses must be complete. New K058 holds the pass conditions |
| G2 | GOV-DOD-008, and the K013 values `rule_result` and `area_state`: a rule without a proof is listed by ID and never counted as passed. Every area starts as REPORTING |
| G3 | K084 step 4: work stops for the owner's choice when a technology has no profile |
| G4 | Three wrong check names corrected; two checks added to K100 as not built. An unknown check name in the rule map now always fails |
| Answers to the eight questions | As recommended: (1) what the change touches or can affect, the whole app when new; (2) SEC-BASE-011 and SEC-BASE-016 move to the analysis group; (3) all mandatory rules are listed once TASK-ENF-003 is in use; (4) one answer per technology and project; (5) tasks already approved are exempt; (6) one area state for all projects; (7) the technologies listed in K084; (8) scripts, jobs, workflows and configuration count as applications |
| Versions | K014 2.0.0, K082 6.0.0, K084 6.0.0 (MAJOR); K001 1.2.0, K013 3.4.0, K100 2.20.0 (MINOR); K011 3.0.1, K032 2.0.2, K045 6.0.1, K099 1.7.2 (PATCH); K058 1.0.0 (new) |
| Added after the review | One sentence in K014 on when its rules were approved, outside the pack; approved with the merge of pull request 14 in APR-ENF-006 |
| Start | Tasks approved after this change is merged. Earlier tasks finish under the old text |
| Limits | These are written rules: no program blocks on them yet, and nothing checks at release the proofs that are due then. No agent has used the wording, and no condition was tried on a real app. Agents that see only `AGENTS.md` do not see the two new rules |
| Evidence basis (AI-INSTR-004) | As in section 7 of the pack: `observed` for the wording and the missing proofs, `reported` for the harm. No trial ran |

## D-123 — Report of the mandatory rules that apply to a project (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** `TASK-ENF-003`, `docs/design/rule-enforcement.md` section 9, step B · **Decision:** "Update and build report", with the line "Update your main folder, then build TASK-ENF-003 until 31 Jan 2027; ask before merging", recorded as APR-ENF-007 under GOV-AUTH-014.

| Item | Done |
|---|---|
| Technology without a profile (K084 step 4) | **Python, in this repository: continue with the general rules only.** Answered by the approver on 2026-12-29, before the work started. It holds until the approver changes it. Reports on this repository say "partly enforced" |
| Command | `kb/tools/rule_report.py`: lists the mandatory rules that apply to a project or a change, with the state of each linked check. It names technologies without a profile, triggers not raised and paths no pattern explains. It does not change the project, and blocks nothing |
| Patterns | `kb/policy/trigger-patterns.json`, one entry for each trigger. An independent reviewer read the first version before the command was finished (9 blocking and 8 non-blocking comments), and the corrected one (3 blocking, 4 non-blocking), and approved the third. Its two last suggestions, more patterns and a table with each changed file and its triggers, are applied too, and a fourth look approved them. The main comment: a file explained only by its type, or by a lint comment, was not shown for checking. All blocking comments are applied |
| First review of the command | Request changes, general (6 blocking) and security (5 blocking). Main cause: the command let git compare files, and git then runs programs the project configures, rewrites its index and can hide edits. The command now compares files itself and uses git only to list files and read stored versions |
| Second review of the command | Request changes, 3 blocking: the time limit did not stop a waiting git; a grafts file gave git a false history that hid committed work; an index made by hand led to a file outside the project. All three are corrected, each with a self-test case. A stored commit graph could give a false history in the same way; found while correcting, and corrected too |
| Third review of the command | Security: approve. General: request changes, 1 blocking: with a tag named like the base branch, git compared with the tag and the report showed no changes. The smaller suggestions of both reviewers are applied: stored versions are checked against their ID, and the table shows every changed file with everything it raised |
| Fourth review of the command | Security: approve. General: request changes, 1 blocking: the same tag still worked in a clone without the local branch, because git then sees only the tag |
| Fifth review of the command | Security: approve. General: request changes, 1 blocking: tags named like a full branch name, or with `@` in them, got round the correction. Cause of all three: git guesses what a name means. The command no longer asks git to guess. It looks up exactly that branch, `HEAD` or commit ID; a tag must be written in full. The report shows the full name it used |
| Sixth review of the command | At `0b9cab1`: approve, general and security. All rule results confirmed |
| Merge | Pull request 15, approved in APR-ENF-008 (single use). The owner also confirmed that the change adds no sign-in or legal work |
| Checks | CHK-RULE-REPORT added as report-only. Its self-test runs in CHK-KB-PROJECT-CHECKS, which blocks |
| Versions | K100 2.21.0 (MINOR) |
| Limits | Patterns are judgement and can miss a trigger. They are wide: on two real projects, a change of 46 and one of 59 files matched about 320 to 330 of the 441 rules. The command reads no results. Nothing makes an agent run it yet. A whole project of 2,000 files takes about half a minute. Not seen: files that git ignores, work inside a submodule, and a file mode or line endings changed but not staged. A file that git stores in another form, for example with Git LFS, is reported as changed although it may not be. A base branch that exists only on the origin, and whose name could be a short commit ID (only 0-9 and a-f), can be taken for that commit; the report then shows a commit ID and not a branch name. A tag named `HEAD`, or like the full ID of the base commit, makes the report stop as incomplete |
| Open | From when each task lists all mandatory rules, and not only the assessment rules (K100, "Rules that get a `rule_result` today"). The owner decides |

## D-124 — Attach the report of applicable rules to each application change (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** the open question of D-123, `TASK-ENF-005` · **Decision:** "Attach report first", then "Approve it", with the line "Until 31 Jan 2027: I apply these edits in a new pull request and ask before merging", recorded as APR-ENF-009 under GOV-AUTH-014.

| Item | Done |
|---|---|
| Rule | GOV-DOD-009 in K014, with checklist item U13. Results stay limited to the 63 marked rules (GOV-DOD-007). The other mandatory rules are shown in the attached report and get no result yet |
| Steps | K082: the author attaches the report, and the verifier runs it again and compares. K084: the same for LIGHT. K099: T3 links it |
| Added while applying | K084 says who runs the report again in LIGHT, where the approver is the reviewer: the approver, or a read-only session that is not the author's. It also says that the approver's answer confirms the open points |
| README | It said that the Definition of Done has 11 universal items. It has 13: U12 was missed in D-122, and U13 is new |
| Review | First review at `f09016f`: changes requested (the README count, two triggers not declared, one open point without an answer). Second review at `1632651`: approve, general and security |
| Merge | "Merge as it is", APR-ENF-010, single use. It also confirms the rule text, the LIGHT sentences and that `auth` does not apply |
| Wording offered | The reviewer found four places where the rule could be clearer, and the owner kept the approved text. (1) Run: uncommitted and new files are counted too, so the report can count its own output. (2) Run: a later commit that changes the application needs a new report; the text implies it. (3) Run: after a squash merge, the pull request leads to the commit of the report. (4) Not finished: it does not say who answers the open points when the reviewer's report is used |
| Not changed | K024 names neither the rule results nor the report, so a review routed to K024 alone does not show these duties. A pointer was offered and declined with the wording |
| Versions | K014 3.0.0, K082 7.0.0, K084 7.0.0 (MAJOR: new obligation, wider steps); K099 1.7.3, K100 2.21.1 (PATCH) |
| Start | Tasks approved after this change is merged |
| Limits | An instruction: the reviewer can find a missing report, but no program checks for one. Agents that see only `AGENTS.md` do not see this rule, because K014 is not in the adapters |
| Evidence basis (AI-INSTR-004) | `observed`: the command exists and nothing asks an agent to run it (D-123, Limits). That attached reports change behaviour is unproven. No trial ran |

## D-125 — Warn when a change to an application has no report of applicable rules (2026-12-29)

**Decided by:** Karina Vargas Rios · **Input:** the limit of D-124 (no program checks for a report), a draft of the check and a trial on the last 16 merges, `TASK-ENF-006` · **Decision:** "Build with GitHub", with the line "Until 31 Jan 2027: build all six parts in a new pull request; ask before merging", recorded as APR-ENF-011 under GOV-AUTH-014.

| Item | Done |
|---|---|
| Check | CHK-REPORT-ATTACHED in `check_outputs.py`, report-only. K100 lists what it warns about and its limits |
| Name | The approved draft called it CHK-RULE-REPORT. K100 already uses that name for the report command (D-123), so the check has another one |
| Where it runs | A step of the `KB check` workflow, on each pull request, as an annotation. An agent that must remember to run a check can skip it too |
| Steps | K082: the verifier explains each result |
| Added while building | Each changed application file is judged on its own: it needs a task whose record is in the same pull request, with a report made for that file. The evidence names the commit of the report in the words "made at <commit>", and the file may not have changed since. One task with a current report is enough for a file. When only a task from before D-124 covers the file, the warning says that no report was checked. A report that was cut or edited does not count. A rule raised only by documents or records is not compared, because they often come after the report |
| Trial before building | A rough version on the last 16 merges, most of them older than the rule: no warning on 4, one report recognised (D-124), a warning on 11. One of the 11 was false: two data files of a design document |
| Tests | 101 cases. 85 faults planted in copies, all caught; the list is in `TASK-ENF-006-planted-faults.json`. On its own pull request, before the report was attached, the check showed "no report of applicable rules in its evidence" |
| Review | First review at `3bf57d6`: changes requested. The report of an earlier task passed as the report of a new change, because only rule lists were compared. A path with square brackets gave a false warning. Fourteen of 36 faults that the reviewer planted were not caught. All are corrected |
| Second review | At `f4969b2`: changes requested. An old report passed when its evidence also named a later commit, and a corrected record from before the rule hid a changed file. Corrected |
| Third review | At `df6605f`: changes requested. Correcting the record of a finished task in the same pull request gave a false warning, because every task needed a current report for a shared file. A report edited by hand to list no rules passed. Corrected |
| Fourth review | At `05f7b99`: approve, general and security. All eight criteria met |
| Merge | "Merge it", APR-ENF-012, single use, 2026-12-30. It also confirms the stricter demand on each changed file, the name of the check, and that `auth` does not apply |
| Left open by the review | None delays the merge. (1) Beside an exempt task, an outdated report is listed as "not compared with a change", although it was compared; the wording should say "not current, or not compared". (2) Seven faults planted by the reviewer were not caught; the code is right, only tests are missing. The most useful one: an exempt task and an outdated task that cover different files |
| Versions | K100 2.22.0 (MINOR); K014 3.0.1 (PATCH, only the Checks field); K082 8.0.0 (MAJOR: a verifier step widened) |
| Limits | It only warns. K100 lists what it cannot see. Other projects need the same step in their own workflow. Some records with a field of the wrong type stop the whole checker, as before; the workflow then says "not checked" |
| Correction | The record of TASK-ENF-005 said that four wordings were offered and declined. Three were, with the pointer in K024. The fourth, on squash merges, was mentioned but not recommended |
| Evidence basis (AI-INSTR-004) | `trial`: the rough version on past merges. That warnings change what agents do is unproven |

## D-126 — Complete standards enforcement: design approved, steps 1 to 3 planned (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** the owner's directive of 2026-12-30, `docs/design/complete-standards-enforcement.md` revision 3 · **Decision:** "Approve all five", with the line "Until 31 Jan 2027: accept S1 to S5 and ASVS L2; plan steps 1 to 3 only, build nothing", recorded as APR-ENF-014 under GOV-AUTH-014.

| Item | Done |
|---|---|
| S1 | New breaches of any rule block a merge, and so do missing answers for the 63 marked rules. Other rules are listed and join area by area. Softer than the directive's text; the approver was told |
| S2 | A deviation from a recommended rule is confirmed by the reviewer, and also by the owner for 20 higher-risk rules |
| S3 | A mandatory conventions record; ARC-DES-013 and BE-ENG-002 become MUST for applications. Takes effect only when the exact texts are approved |
| S4 | First application: the Next.js and Supabase starter |
| S5 | The gateway's phase 1 starts beside step 1. Not planned here: it needs decisions D1, D9 and D10 |
| Findings | 319 of 442 mandatory rules have no working check; the 62 recommended rules were not mapped; no area is enforced; no rule covers folder structure or internationalization |
| Limit | Agents can bypass every check until the gateway works, because they use the owner's login and a pull request can change its own workflow (ADR-005) |
| Review | Independent read-only reviews (CQ-REVIEW-007, top tier) of revisions 1 and 2: request changes both times, 26 and 11 findings. Revision 3 applies them and was not rechecked; the approver was told |
| Planned | TASK-ENF-009 to TASK-ENF-017 in `discovery/registers/tasks/`. None is approved for building |
| Evidence basis (AI-INSTR-004) | `observed` for the counts (read in the knowledge base at 072346c), `reported` for the effect. No trial ran |
| Not changed | `kb/`, check modes, GitHub settings, projects |

## D-127 — Project conventions and internationalization: texts approved, not applied (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/conventions-pack.md` at ad305bb · **Decision:** "Approve all seven", with the line "Record approval of the texts until 31 Jan 2027; apply and merge nothing", recorded as APR-ENF-016 under GOV-AUTH-014.

| Item | Done |
|---|---|
| C1, C7 | Each application repository keeps a conventions record with 13 topics, and new and changed code follows it: CQ-CONV-001 and CQ-CONV-002, with a format, one report-only check and playbook steps |
| C2, C3 | ARC-DES-013 and BE-ENG-002 become MUST for applications |
| C4, C5 | Profiles get a "Layout and conventions" section, with defaults for Next.js, Supabase and PHP that are guidance for new projects |
| C6 | New standard K059, with UX-I18N-001 to 005 |
| Effect when applied | 504 rules become 511: 449 MUST and 62 SHOULD |
| Review | Independent read-only session (CQ-REVIEW-007, top tier): request changes, then approve. Seven small changes made afterwards were not rechecked; the approver was told |
| Evidence basis (AI-INSTR-004) | `observed` for the missing rules and the starter's layout, `reported` for the effect. No trial ran |
| Not changed | `kb/`, projects. TASK-ENF-014 applies the texts after its own approval, and after TASK-ENF-009 and 010 |

## D-128 — Fewer false warnings about reports, and a line for outdated project instructions (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** read-only trials of D-123 to D-125 on 24 past changes of two projects, `report-fixes-pack.md`, `TASK-ENF-007` · **Decision:** "Approve all three", with the line "Both rule texts and the added command; two pull requests, and I ask before each merge", recorded as APR-ENF-013 under GOV-AUTH-014. This entry covers fixes 1 and 3. Fix 2 gets its own entry (TASK-ENF-008).

| Item | Done |
|---|---|
| Evidence files | Pictures, video, `.pdf`, `.txt`, `.log`, `.csv`, `.tsv` and `.har` under the top-level `docs/` folder count as documents, for the check and for the report. The list is in one place, `project_common.py`. `requirements*.txt`, `constraints*.txt` and `CMakeLists.txt` stay application files, because programs are built from them |
| Records | The report reads data files in `docs/registers/` as records. Their words raise only the triggers that read text documents |
| Outdated instructions | `gen_adapters.py --stale DIR` compares the rules in a project's `AGENTS.md` with the current ones and tests the harness files it names. It prints one line or nothing, never text of the project, and writes nothing |
| Session start | One command added to the owner's user-level settings after this merge. It is outside this repository |
| Left open by D-125 | The message says "not current, or not compared with a change". The missing tests are added |
| Added while building | In a linked worktree, relative paths are judged from the main folder, and not at all when git cannot read the worktree. Without this, every worktree gave a false line. A file that is not a regular text file of at most 2 million characters, or any error, gives a line that says the rules were not compared |
| First review | At `a5b3ca2`: changes requested, general and security. (1) `docs/requirements.txt` and `docs/CMakeLists.txt` counted as documents, beyond the stated limit. (2) The results named a test for an unreadable file that did not exist. (3) `--stale` read a device without end and stopped on a control character in a path. All corrected, with tests |
| Second review | At `7a4a453`: approve, general and security |
| Third review | At `f176ab5`, after merging D-126 and D-127: approve, general and security |
| Merge | "Merge it", APR-ENF-018, single use, 2026-12-30. It also confirms that `auth` does not apply |
| Left open by the review | None delays the merge. (1) `docs/dev-requirements.txt` and `docs/requirements/base.txt` still count as documents; the limit in K100 covers them. (2) The help text of `--stale` does not name the lines it prints when it cannot compare. (3) Three missing tests: the error line shows only the type of the error, the read itself is limited, and the start of the names of build files. The code is right |
| Trial after building | The 24 changes, run again in temporary copies: the rule lists equal those of the proposal. Three differ from D-125, most in a deployment change (30 to 17 marked rules). On the project with task records, "no task covers" stays on the 6 changes with a real gap |
| Tests | Self-tests of the three programs. 153 faults planted in copies, all caught: 73 new, 80 from D-125; five of the old list no longer fit the code and have a new form. The list is in `TASK-ENF-007-planted-faults.json` |
| Versions | K100 2.23.0 (MINOR) |
| Known false warning | CHK-REPORT-ATTACHED warns that TASK-ENF-008 has no report. That task is only planned in this change (READY); its files overlap with the changed ones. The check does not tell a planned task from a submitted one. Not changed here, because it is not in the approved fixes |
| Limits | A picture or text file under `docs/` that a website publishes or a program reads is missed. `--stale` compares rules and paths, not the other text of a block, and only sessions on the owner's machine show the line |
| Evidence basis (AI-INSTR-004) | `trial`: the 24 past changes. That fewer warnings make people read them is unproven |

## D-129 — Browser JavaScript profile, K066 (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** «Write a profile first», the answer of 2026-12-30 when TASK-VSES-03 of the volunteer application met a technology without a profile; [approval pack](browser-javascript-profile-pack.md), `TASK-JS-001` · **Decision:** approved in full, "Until 31 Jan 2027", recorded as APR-JS-001 under GOV-AUTH-014.

| Item | Done |
|---|---|
| Profile | K066 with 15 rules, 14 of them mandatory, all `origin: new`: CQ-JS-001, FE-JS-001 to -004, SEC-JS-001 to -007, UX-JS-001 and -002, QA-JS-001 |
| Scope | JavaScript that browsers run as written. TypeScript, Node.js and frameworks are left out |
| Trigger | `stack:browser-js`, raised by script tags. "JavaScript or TypeScript outside Next.js" is now two entries, so that TypeScript keeps being reported as without a profile |
| Report command | A technology can name more than one covering profile |
| Checks | No new ones. The rules use checks that K100 already has |
| Versions | K066 1.0.0; K061 1.0.3, K084 7.0.1, K111 1.10.2 and K110 1.3.1 (PATCH) |
| Review | First review at `0d9c170`: security approved, changes requested. FE-JS-003 could not be met on a page with a copied library, and the trigger missed pages with inline modules and some PHP templates. Followed literally, CQ-JS-001 gave false errors, confirmed by a run of ESLint. Four planted faults were not caught. All corrected: "Apply corrections", APR-JS-002 |
| Second review | At `5610468`: security approved, all six findings resolved, 17 planted faults caught. Changes requested for one limit that the pack did not name: component files of Vue, Svelte and Astro can raise the trigger. Named now, with other missed pages. No rule or pattern changed |
| Third review | At `73f1099`: approve, general and security. All six criteria met |
| Fourth review | At `ec5d25d`, after D-126 to D-128 were brought in: approve, general and security |
| `auth` and `legal` | Ruled out by the owner on 2026-12-30: "They don't apply". The report raises them by words only |
| Limits | Section 6 of the pack |
| Evidence basis (AI-INSTR-004) | `observed`: a task stopped at the missing profile. That the profile improves the code agents write is unproven |

## D-130 — One row for each trigger to answer, and results listed once (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** read-only trials of D-123 to D-125 on 24 past changes of two projects, `report-fixes-pack.md`, `TASK-ENF-008` · **Decision:** "Approve all three", with the line "Both rule texts and the added command; two pull requests, and I ask before each merge", recorded as APR-ENF-013 under GOV-AUTH-014. This entry covers fix 2; D-128 covers fixes 1 and 3.

| Item | Done |
|---|---|
| Report | New section "Marked rules": one row for each raised trigger with its marked rules, the place that raised it, and whether that place is within 3 lines of changed text. The marked rules whose trigger was not raised are listed with that reason |
| What counts as changed | New, deleted and moved files, a new file mode, a match by file name or package, text with letters that cannot be read exactly, and everything else that cannot be compared. A changed file that was not fully read is named, because a "no" does not cover it |
| GOV-DOD-007 | The approved text, word for word. Rules of one trigger may share one reason. Only the owner rules out `auth` or `legal` when declared or touched by the diff; the reviewer confirms every other facet |
| GOV-DOD-008 | The approved text, word for word. One results file lists every result other than PASSED with its reason. The task and the pull request link it and list only the open rules and the number of NOT_APPLICABLE |
| Texts that follow | U12, the Verification lines of both rules, K082 (verifier step and checklist), K099 (T3, point 8) |
| Trial | The 24 changes, run again in temporary copies: the rule lists are the same as before, so no rule was lost. 10.9 and 9.5 rows on average, against 43 and 38 marked rules. `auth` was raised in 21 changes, in 6 of them only by untouched text |
| Difference from the proposal | It said 22 and 7 for `auth`. One change no longer raises it, because D-128 reads its records as documents |
| From D-128 | The three missing tests and the help text of `--stale` are done. Two imprecise sentences in the record of TASK-ENF-007 are corrected |
| Tests | Self-tests of the three programs. 48 faults planted in copies, all caught; the list is in `TASK-ENF-008-planted-faults.json` |
| First review | At `d0318e2`: changes requested, general and security. In a file that is not UTF-8, a changed sign-in line could look unchanged, so the row said "no". Also corrected: a new file mode with an edit elsewhere, slow comparison of many equal lines, two missing tests |
| Second review | At `8beea41`: approve, general and security. Its four missing tests were added, and one sentence of K100 corrected, when D-129 was brought in |
| Third review | At `1de58dc`, the combined version: approve, general and security |
| Merge | "Merge it", APR-ENF-019, single use, 2026-12-30. It also confirms that `auth` and `legal` do not apply |
| Older wording | `docs/design/rule-enforcement.md` and `docs/design/harness-gateway.md` still say that only the owner rules out a facet. They are approved designs and record what was decided then; GOV-DOD-007 decides now |
| Versions | K014 4.0.0 and K082 9.0.0 (MAJOR: who may rule out a facet, and what the verifier checks, changed); K099 1.7.4 (PATCH); K100 2.24.0 (MINOR) |
| Limits | A shared reason can hide a rule that does apply; the reviewer looks for that. A change can affect code far from its own lines; the rule text and the report say that the row then counts as touched. Lines are compared, so code that moves past an unchanged sign-in line gives "no"; the reviewer looks for that |
| Evidence basis (AI-INSTR-004) | `trial`: the 24 past changes. That authors answer better by row is unproven |

## D-131 — Recommended rules in the rule map, with evidence and exceptions for every rule (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** DESIGN-ENF-002 section 5 (APR-ENF-014), `TASK-ENF-009` · **Decision:** building approved as APR-ENF-020 ("All 8 tasks, to 31 Jan 2027"; "Merge when approved").

| Item | Done |
|---|---|
| Rule map | 519 rows: 456 mandatory and 63 recommended rules. 62 rows come from the draft of the design; FE-JS-002 (D-129) is newer and got its row here. The draft file is gone, and the design points to the map |
| New columns | `level`, equal to the rule text. `evidence`: what the proofs of the rule leave behind. `exception`: who may allow a departure |
| `evidence` | Follows from the proof: automatic check and gateway control leave a tool run, an executed test a test run, a validated record a record, a review an answer, the owner an approval. The check fails when it differs |
| `exception` (Judgement) | 37 mandatory rules: `none`, because a breach is itself an exposed secret or missing authorization (GOV-EXC-005). 58: `owner only`, because the owner's approval is part of the proof or of the rule it carries out (CICD-GHA-002), or because the rule applies through `auth` or `legal` and its proof includes a review (as in GOV-DOD-007). 361: `waiver`. Recommended rules: 42 reviewer, 20 reviewer and owner, and QA-STRAT-008 needs a waiver on a FEATURE task |
| CHK-KB-RULE-PROOF | One row for each approved rule of both levels. 61 planted problems, 17 more than before |
| Report | `rule_report.py` lists recommended rules in their own section. The mandatory lists and numbers of this repository did not change |
| TASK-ENF-012 | Its record still said IN_REVIEW, although the owner approved the texts (APR-ENF-016). A second independent reviewer checked the later edits; it is VERIFIED now. DONE needs the owner's acceptance of the task (GOV-VOC-005), which nobody recorded |
| Sign-in and legal rules | The owner ruled them out for the pull requests of the eight tasks (APR-ENF-021) |
| First review | At `22fa648`: changes requested. SEC-AUTHN-001, SEC-SUPA-005 and SEC-BASE-014 could be waived and now have no exception; this entry claimed a correction of TASK-ENF-012 that was not in the change. Also corrected: three rows (CICD-GHA-002, CQ-REVIEW-005, GOV-DOD-005) and two gaps in the check |
| Second review | At `1d96745`: approve. The reviewer accepted one limit: the check does not notice when a rule that nobody may waive is set back to `waiver`, so a reviewer must compare that column with the rule text |
| Versions | K100 2.25.0 (MINOR) |
| Limits | GOV-DOD-005 is raised by project setup and planning; a change to a project's Definition of Done at another time is not noticed. A valid row is not a correct one: triggers and exceptions are judgement. **Nothing new is enforced on an application** |

## D-132 — One generated index entry for every rule and every completion criterion (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** DESIGN-ENF-002 section 4 (APR-ENF-014), `TASK-ENF-010` · **Decision:** building approved as APR-ENF-020 ("All 8 tasks, to 31 Jan 2027"; "Merge when approved").

| Item | Done |
|---|---|
| Index | `kb/policy/rule-index.json`: 519 rules (456 mandatory, 63 recommended) and 95 completion criteria, one line each, without rule text. `gen_rule_index.py` writes it from the documents, the rule map, K100 and K084 |
| Versions of a rule | Rules have no version of their own, so an entry has a hash of the text and the version of its document. A new line break does not change the hash; a changed word does |
| Completion criteria | `kb/policy/playbook-criteria.csv` names the rules or checks that prove each one (Judgement). 84 have one, and for 31 of these the file says which part stays open. 11 are gaps: K070-2, K070-4, K071-2 to 4, K071-9, K072-3, K073-1, K075-9, K080-2 and K084-5 |
| New mandatory rules | `kb/policy/rule-mechanisms.csv` holds the review question or the accepted gap of a new mandatory rule. It is empty now. The file was not in the task's list and was added to it: the map has no column for this, and 456 rules would have an empty one |
| CHK-KB-RULE-INDEX | New blocking check of this knowledge base, green on its first run. It fails when the index is old, when a rule or criterion has no row, when a criterion changed, and when a new mandatory rule has no working check that K100 links to it, no review question and no accepted gap. Without git history it says NOT_RUN and fails |
| First review | At `85ddfa5`: changes requested, general and security. A new mandatory rule got in by naming any existing check itself; now only a check that K100 links to it counts. Rules due before a report is accepted pointed to discovery (K070) instead of the playbook that writes the report. Also corrected: an accepted gap needs an approval that names the rule and lasts as long; a ticked criterion and plain text after a rule's last field are no longer overlooked; four rows of the criteria; and the self-test, which did not notice 10 of 12 planted faults in the program |
| Second review | At `c0117a5`: approve, general and security. It named the further limits below |
| Order of work | After a rule, version, map row, K100 row, K084 track or criterion changes, the generator is run again (K001 section 3.2) |
| Versions | K001 1.3.0, K100 2.26.0 (MINOR) |
| Limits | An entry shows how a rule is meant to be proved, not that it is met. The check cannot tell a good review question from a poor one, or whether the owner gave the approval that a gap names: reviewers read those rows. An existing mandatory rule that is rewritten under its old ID needs no new mechanism, only a new index. Text between two fields of a rule, a made-up field, and an indented criterion after an empty line are not seen. "Failure" says what the rules ask for; `check_state` says whether a program can stop anything. **Nothing new is enforced on an application** |

## D-133 — An enforcement report from the index (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** DESIGN-ENF-002 (APR-ENF-014), `TASK-ENF-011` · **Decision:** building approved as APR-ENF-020 ("All 8 tasks, to 31 Jan 2027"; "Merge when approved").

| Item | Done |
|---|---|
| Report | `gen_rule_index.py --report` prints the ten items of the directive's section 12: totals, the four classes with the state of their checks, rules without a working check by ID, gaps, waivers, coverage by domain and the bypass tests. Applicable rules and technical debt are marked "per project" |
| Domains | `kb/policy/domains.csv` gives each document with rules one of the 24 domains of the design. With the rule map of 072346c it gives the same table as the design, all 24 rows and 9 columns. K066 is newer and is in Frontend. A document without a domain fails CHK-KB-RULE-INDEX |
| First report | 519 rules: 456 mandatory, 63 recommended. 0 of 52 areas are enforced. 325 mandatory rules have no working check. Stored as `discovery/registers/evidence/TASK-ENF-011-coverage-report.md` |
| Bypass tests | `discovery/registers/evidence/bypass-test-runs.csv` records each run with its date, commit, result and evidence. E1 was run on main at 90cda85 and passed; the other 21 have not been run |
| From the review of TASK-ENF-010 | Text between the fields of a rule, a made-up field, and a criterion in any other form than "- [ ] " at the start of the line now fail CHK-KB-RULE-INDEX. D-132 listed them as limits |
| First review | At `8bcd070`: changes requested in the general pass; the security pass approved. The report said 69 rules where 65 is right, because it counted four checks that report permanently; and the results file misread REQ-ENF-026. Also corrected: the self-test now counts the numbers in sections 3 to 7 and 9 a second time, after the reviewer planted nine faults that it missed; unknown domain names and dates without dashes are refused; text from a record cannot leave its table cell |
| Second review | At `bf4e062`: approved, general and security pass. The reviewer planted 24 faults, 9 of them new; the self-test noticed 19, including 4 of the 9 new ones. This record corrects the sentence about the second count |
| Files added to the task | `rule-index.json`, K100, `bypass-test-runs.csv` and the evidence of E1 |
| Versions | K100 2.27.0 (MINOR) |
| Limits | The report counts rules and checks; it does not show that a project meets a rule. For 65 mandatory rules, only the rule itself names the working check and K100 links none. A made-up heading without a rule ID, and a duty written into the field "Note", are still not noticed. The row of a bypass test is written by hand: the program checks that its evidence exists, not what it says. The self-test does not count again the totals of rules, documents and mandatory rules in section 1, the "52" of the areas, or the recommended IDs in section 7. The second count reads the same index, so it finds slips in the code, not a wrong definition. A run dated as a week (`2026-W01-1`) is accepted and sorts wrongly; a later task corrects it. **Nothing new is enforced on an application** |

## D-134 — Verdict, baseline and deviations: texts approved, not applied (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/verdict-pack.md` at 392ec1d (DESIGN-VERDICT-001), `TASK-ENF-013` · **Decision:** each of the six texts "Approve (Recommended)", valid until "31 Jan 2027 (Recommended)", recorded as APR-ENF-023 under GOV-AUTH-014.

| Item | Approved |
|---|---|
| V1 | GOV-DOD-010: for a project connected to the harness, which result of a rule lets a change merge, and who decides. A deviation needs a confirming record of someone else |
| V2 | GOV-DOD-011: from when to when a result counts, and what makes it NOT_RUN |
| V3 | GOV-DOD-012: one of three project statuses, worked out by the command, with a "valid until" date. "Fully verified" needs the gateway |
| V4 | GOV-EXC-007: a reviewer who is not the author confirms each deviation from a recommended rule, and for 20 rules the owner too; in all projects, for deviations recorded after TASK-ENF-015 is merged |
| V5 | GOV-EXC-008: one baseline of old breaches; a new breach stops a change |
| V6 | The two formats, the playbook steps and the rule map rows |
| Also approved | The line that K066 needs in its new section "Layout and conventions" (APR-ENF-024, scope TASK-ENF-014). K066 is newer than the conventions pack |
| Effect | TASK-ENF-015, 016 and 017 may start under APR-ENF-020 |
| Review | Independent read-only session (CQ-REVIEW-007, top tier), general and security: request changes twice, then approve twice, the last time at 392ec1d. The review of the pull request, at a359c28, asked to correct the lines V3 and V4 of this table |
| Evidence basis (AI-INSTR-004) | `observed` for the differences between the design and K014 4.0.0, `reported` for the effect. No trial ran |
| Not changed | `kb/`, projects, blocking modes. Until the gateway works, an agent with the owner's login can fake a record (ADR-005) |

## D-135 — Failing record checks stop a merge in this repository (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/blocking-merges-pack.md`, DESIGN-ENF-001 step C, `TASK-ENF-018` · **Decision:** "Build both steps", with the line "Until 31 Jan 2027, B1 to B4: two pull requests, step 1 first; I ask before each merge" (APR-ENF-022).

| Item | Done |
|---|---|
| GitHub | The required job `kb-check` runs `check_outputs.py --strict` on each pull request. K100 already called these checks blocking; GitHub only showed the report check, as a warning. No GitHub setting changed |
| Defect fixed first | CHK-APPROVAL-REF compared every approval with today. From 2027-02-01 it would have refused every pull request, because of tasks that were merged long before. With `--diff-base`, an expired approval now fails only for a task whose record is in the change; for others it warns. A missing approval, or one that does not name the task, still fails for every task |
| Measured | The last nine merges and pull request 24: the record checks would have stopped none |
| Not changed | CHK-REPORT-ATTACHED still only warns. TASK-ENF-019 changes that, after at least three real pull requests with this step and the owner's acceptance of the new counts |
| Correction | TASK-ENF-008, item U4, now names the commits at which its reviewer ran the planted faults |
| First review | At `a24ee55`: changes requested; the security pass approved. The evidence for 2027-02-01 was not true on this branch, whose own records are in the change. Also corrected: a record that is not committed yet counts as in the change; git settings and variables no longer turn a failure into a warning; a list that is cut says so, and old approvals come last in it; five planted faults that the self-test had missed are now caught; and one sentence in section 1 of the proposal said that GitHub showed all record checks as a warning, which it did not |
| Second review | At `afc50e2`: approved, general and security pass. Left for TASK-ENF-019: records that git ignores, and four planted faults that the self-test misses |
| Versions | K100 2.28.0 (MINOR) |
| Limits | A pull request can change the check or the workflow that judges it, and the owner's login can change the ruleset (ADR-005): this stops mistakes, not a determined bypass. Work whose task record is left out of the change gets only a warning. Correcting the record of an old task needs an approval that is still valid. **Nothing new is enforced on an application** |

## D-136 — Project conventions and internationalization: texts applied, with a check of the record (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/conventions-pack.md` at ad305bb (APR-ENF-016), the K066 line (APR-ENF-024), `TASK-ENF-014` · **Decision:** building approved as APR-ENF-020 ("All 8 tasks, to 31 Jan 2027"; "Merge when approved").

| Item | Done |
|---|---|
| Texts | C1 to C7 applied word for word; a program compared all 58 text parts of the pack with the knowledge base. New rules: CQ-CONV-001 and 002, UX-I18N-001 to 005. ARC-DES-013 and BE-ENG-002 are now MUST |
| Effect | 519 rules become 526: 463 MUST and 63 SHOULD. D-127 counted 511, before the profile K066 with its 15 rules |
| Format | `conventions.schema.json` (K116), with 25 samples that the schema and the check must judge alike |
| Check | CHK-CONVENTIONS-RECORD in `check_outputs.py`, report-only. It runs no command of the project. Where the project has no `package.json`, `composer.json`, `Makefile` or `justfile`, it warns that it could not look up the commands |
| Rule map | Rows as in section 10 of the pack. CQ-CONV-001 and UX-I18N-001 have the exception "owner only", because the owner's approval is part of their proof. The five review questions are in `rule-mechanisms.csv` |
| Trigger | `several-languages`, from the record or from folders and files of translations |
| Trial | A record for the starter, in a temporary copy: `discovery/registers/evidence/TASK-ENF-014-trial-record.md`. 15 of its 18 conventions are marked for a reviewer, because the starter has no command for them |
| Two tools adjusted | A review question may end with "Name the file" after its question mark, as the approved questions do. For K084, CHK-KB-REACHABLE reads the facets instead of a Conditional context section, because the approved text loads K059 there. Both have their own test cases |
| One pull request | The pack planned two, texts first and then the check, if the review limit is passed. Those two cannot be merged one after the other: CHK-KB-RULE-INDEX refuses a new mandatory rule without its check. A split by decision was not tried; the reviewer accepted one pull request |
| Files added to the task | K066, `domains.csv`, `rule-mechanisms.csv`, `kb_check.py`, `gen_rule_index.py`, `kb/tools/fixtures/conventions/`, the gap register and the evidence |
| K111 | Not changed: Packagist shows that Deptrac 4.7.3 (2026-12-02) needs PHP 8.2 or newer, as K111 says |
| First review | At `bbb6fec`: changes requested, general and security pass; the applied texts were confirmed as equal. One value in a record stopped the whole program, and a long line or link kept it busy for minutes. Both are corrected, with tests. Also corrected: targets and recipes that were wrongly reported as undefined, a key given twice is now FAIL, valid time zone names and language codes that were refused, more forms of translation files for the trigger, and three results that were called PASSED too early: two because of the crash and the run time, one without the static analysis that K058 asks for. The list of 48 planted faults is stored with the evidence; the self-test notices all |
| Second review | At `1319fa7`: approved, general and security pass. Left for later: whether a time zone name such as `Japan` is known depends on the list of the machine; private-use language codes are refused; some rare forms of a `Makefile` or `justfile` are read wrongly; and the self-test missed 11 of 18 further faults, for example in the time zone value `user` |
| Versions | MAJOR: K030 4.0.0, K031 3.0.0, K055 4.0.0, K061 2.0.0, K080 5.0.0, K082 10.0.0, K084 8.0.0. MINOR: K017, K051, K060, K062 to K066, K100, K113. New: K059, K116 |
| What follows for this repository | It has no conventions record, and the check now warns about that. By K082 step 1, the next task of the type FEATURE or REFACTOR that changes an application stops until the owner has approved a record. TASK-ENF-015, 016, 017 and 019 are FEATURE tasks. TASK-ENF-015 mainly applies texts and formats that the owner approved; its reviewer says whether the rule applies to it |
| Limits | The check sees whether the record is complete, not whether it is true or whether the code follows it. CHK-DEP-BOUNDARIES is not built. **Nothing new is enforced on an application** |

## D-137 — Verdict, baseline and deviations: texts and formats applied (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/verdict-pack.md` (APR-ENF-023, D-134), `TASK-ENF-015` · **Decision:** building approved as APR-ENF-020 ("All 8 tasks, to 31 Jan 2027"; "Merge when approved").

| Item | Done |
|---|---|
| Texts | V1 to V6 applied word for word, except the K080 step, which TASK-ENF-017 applies. New rules: GOV-DOD-010, 011 and 012, GOV-EXC-008. GOV-EXC-007 is stricter **in every project**: from today, somebody other than the author confirms each deviation from a recommended rule, and for 20 rules the owner too |
| Effect | 526 rules become 530: 467 MUST and 63 SHOULD; 95 completion criteria become 96 |
| Formats | `rule-result.schema.json` (K117) and `baseline.schema.json` (K118), with 103 samples; `verdict` is an optional field of a task (K091) |
| How far the samples go | 162 constraints of the two formats were loosened one at a time: the samples notice 114. The other 48 are listed in `TASK-ENF-015-loosened-constraints.json` with the evidence |
| Left to the command | A format cannot see everything. TASK-ENF-016 and 017 have to refuse what it lets through: a confirmation of a record that was changed afterwards; an answer from a source that cannot give that proof; versions or used records that are missing or wrong; `ends` with FAILED or without evidence; a deviation stated by a check; a reviewer's PROOF_NOT_AVAILABLE without a place; outside data without an end date; a day or time that does not exist; a baseline entry without the "not exposed" answers it needs; a double ID; and a first status that does not fit its entries. That a stated identity is true can only be ensured by the gateway |
| Open point of the design | GOV-DOD-011 says that the command lists every breach that ended as wrong. The format has no field for "fixed" or "wrong". TASK-ENF-016 therefore lists every breach that somebody's answer ended |
| Changed criterion | The task said "A deviation without the person who confirmed it is invalid". The approved V1 says that a deviation counts only with a confirming record of someone else. An author's proposal is therefore a valid record that does not count |
| Tool adjusted | `gen_rule_index.py` finds the table of area states by its first two headers, because K100 has a second table that starts with "Area" |
| Versions | MAJOR: K014, K015, K082, K084. MINOR: K013, K100. Changed without a new version: K091, K099. New: K117, K118 |
| Review | At `f0ee07d`: approved, general and security pass. At `c2f3e06`: security approved; the general pass asked for the link to the results file in the pull request text. It found that this entry gave versions to K091 and K099, and that limits of the formats were missing here; both are corrected |
| Limits | No project is connected, and no program reads these records yet. **Nothing new is enforced** |

## D-138 — A missing or outdated report of applicable rules stops a merge in this repository (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/blocking-merges-pack.md`, DESIGN-ENF-001 step C, `TASK-ENF-019` · **Decision:** "Build both steps", with the line "Until 31 Jan 2027, B1 to B4: two pull requests, step 1 first; I ask before each merge" (APR-ENF-022). Work began with the owner's words "GO AHEAD WITH STEP 2", on top of D-136.

| Item | Done |
|---|---|
| GitHub | The required job `kb-check` asks for CHK-REPORT-ATTACHED by name with `--strict`, without `continue-on-error`. A failure, a crash or the time limit fails the job. No GitHub setting changed |
| What fails | A changed application file without a started task in the change; a report that is missing, incomplete, cut, outdated or without its commit; a rule that applies but is not in the report; a finished task without its answered open points; a comparison that is not possible |
| What only warns | The same faults in a finished task whose record is not in the change, and files covered only by tasks from before D-124 |
| Planned tasks | A task that has not started needs no report and covers no file. This was the cause of the one false alarm in the proposal |
| Other projects | `--strict` alone never fails for this check. K100 keeps it report-only for them, so the rule map keeps its state. Two things they can see: the result is FAIL where it was WARN, so `--strict-all` exits with 1; and with `--strict --diff-base`, an expired approval now fails when git ignores the task record or it is outside the repository, where it only warned |
| First review | At `e6ccd4e`: changes requested in the general pass, for one sentence in K100 that this change had made false; the security pass approved. 33 faults of the reviewer's own: the self-test caught 31, one of the others changes nothing, and the last now has a case |
| Second review | At `06bd605`: approved, general and security pass. The condition below was still open then |
| Third review | At `01d0e22`, for the parts that D-137 changed: approved, general and security pass. It also answered the conventions of the approved record for this change: followed, except that the opening text of the program did not name `--annotate` (corrected), and that the record asks for lower-case names of documents while evidence files begin with the task ID, as they did before (for the owner to clarify) |
| Left from TASK-ENF-018 | A task record that git ignores, or that is outside the repository, now counts as in the change. The four planted faults that its self-test had missed (new files listed as folders only, only GIT_DIR dropped, renames in the list of uncommitted files, a changed record that is a link) are caught, or can no longer occur. Two sentences in its records are corrected |
| Measured | The last 15 merges to main, each with the rules it had: 0 refused, 13 pass, 2 warn for tasks from before D-124 |
| Condition | The switch is merged only after three real pull requests with step 1 and the owner's acceptance of these counts |
| Condition met | "Accept and merge", 2026-12-30 (APR-ENF-022): the owner accepted the counts, and pull requests 28, 29 and 30 as the three real ones |
| Conventions record | CQ-CONV-001 asks for this repository's record before this FEATURE task (D-136). The owner approved its content as APR-ENF-025 before the work began, but for TASK-ENF-016, and the file was not on main. The author and both reviews missed this; it was found when D-137 was brought in. By the owner's word it is added here, `docs/engineering/conventions.json`, as approved and unchanged. TASK-ENF-016 has the same file on its branch |
| Versions | K100 2.31.0 (MINOR) |
| Limits | It does not see FAILED, NOT_RUN or unanswered rules (TASK-ENF-015 and 016), and it does not judge an answer. A new application file that is added to a started task approved before D-124 gets only a warning, because GOV-DOD-009 does not cover those tasks. When the base branch of a pull request is changed, GitHub does not run the job again by itself (as before; not tested). A pull request can change the check or the workflow that judges it, and the owner's login can change the ruleset (ADR-005). When main gains a rule that applies to an open pull request, that pull request must make its report again. **Nothing new is enforced on an application** |

## D-139 — Greenfield Product Engineering: a playbook from raw material to release (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/greenfield-playbook-pack.md` (DESIGN-GPE-001), `TASK-GPE-001` · **Decision:** "Approve all six", G1 to G6, until 2027-01-31 (APR-GPE-001). The owner ruled out the sign-in rules for this change and approved one merge on 2026-12-30: "Rule out and merge" (APR-GPE-003).

| Item | Done |
|---|---|
| G1 Playbook | K119, eight stages. Stages 1, 2 and 8 are its own; the others run K070, K083, K080, K076, K077, K082 and K071 in a fixed order |
| G2 Scope decision | The owner confirms the product definition before system design begins. Its completion criterion is mapped to REQ-ENG-005, which does not cover the scope confirmation itself. The criterion recorded as a gap is the one about technology profiles |
| G3 Rule | REQ-ENG-011 (MUST): every statement in supplied material has one outcome. Six values in K013, `SRC-` IDs in K016. Its proof is a review question; no program checks it |
| G4 Order | For a new product: K083 steps 0 to 2, then K080 stages A to B, then K083 steps 3 to 8 |
| G5 Release | Stage 8 of K119 also runs alone, for a release of an existing product |
| G6 Pilot | On one real idea, before anything is added to K119. Not done |
| Effect | 530 rules become 531: 468 MUST and 63 SHOULD; 96 completion criteria become 105; 96 artifacts |
| First review | At `c480871`: texts applied word for word; changes requested in the wording, security pass approved with comments. Blocking: stage 8 could ask to deploy with release gates unmet and no waiver |
| G7 Corrections | "Approve G7", until 2027-01-31 (APR-GPE-002): F1 to F8 of section 9 of the pack, applied word for word |
| Second review | At `1e585ef`: general and security pass approved, all ten findings resolved. Three low points are left for the pilot: the check at the start of a session does not say that the scope decision has no approval ID, nor what to do with an approval that expired after its stage; K119 does not say how to write a release approval (K088 scope takes only tasks and designs); K083 does not list K119 among its documents |
| Evidence basis (AI-INSTR-004) | `reported`. No trial ran, so the benefit is unproven |
| Not taken from the outside review | Its five results per rule (K013 and K117 have more exact ones), its count of 519 rules (it was 530), and its folder names where a home exists |
| Versions | MAJOR: K020 2.0.0, K080 6.0.0, K083 6.0.0, K084 10.0.0. MINOR: K013, K016, K017, K051, K099. New: K119 |
| Limits | The planned starter has no vetted commit. **Nothing new is enforced by a program** |

## D-140 — A command says whether a change may be merged, and the status of a project (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** DESIGN-ENF-002, the approved verdict texts (D-134, D-137), `TASK-ENF-016` · **Decision:** building approved as APR-ENF-020 ("All 8 tasks, to 31 Jan 2027"; "Merge when approved").

| Item | Done |
|---|---|
| Command | `kb/tools/rule_verdict.py`: for each rule that applies, one result for each proof and changed file; MAY_MERGE or STOPPED with every reason; the project status with its date and "valid until"; and every other rule without an answer, by ID. It reads the commit, never uncommitted files |
| What counts | A check that ran in the command's own run, or a record of a check, reviewer or owner that still fits: the same files, rule texts, map rows, patterns, check version and used records, and no end date passed. An author's result is only a proposal. A breach stays until a later record of someone else ends it, or a waiver lifts it for a time |
| Refused as D-137 asked | A confirmation or an end without the hash of the record it names; a kind of source that cannot give the proof; missing or other versions; a check that says "not applicable", "deviation" or "no proof available"; an answer without a place in a file or a stored result; days that do not exist; an ID used twice. The first status and "not exposed" follow with TASK-ENF-017 |
| Catalog | CHK-RULE-VERDICT, report-only, for GOV-DOD-010, 011 and 012. Their map rows go from "no check" to "reports only" |
| Tests | 46 groups of cases on a small connected project that may be merged until one thing is broken: E2, E3, E4, E6, E7, E9, E10, E11, E15, E16, E18 to E22, and each row of the merge table without the two baseline rows. `kb_check.py` runs them |
| Reviews | Three rounds: two with changes requested, and one that approved the general and the security pass at `1033bbb`. The first found eleven ways to a wrong result, among them: an author who answers under another task, a breach that an unrelated answer ends, an unreadable record that improves the status, a stored run that was rewritten later, and text of a record in the output. The second found that the first of these was only half fixed, and that the fix for the output lost open findings of a file that is renamed or deleted. Each has a case now. The third found the limits in the row "Known gaps" |
| Known gaps | **Two ways to a wrong "may merge" are left** when `--task` is not given: an author who answers under another task, and adds their own task record without an author, or deletes it. Without `--base`, an end that names one of two files of a breach of the whole change gives a status that is too good. A new file at the top level can match an old finding in a file with the same name in a folder, and stops the change without need; a place written as `src/x.txt-1` is not recognised. All have to be closed before anything relies on the command |
| How far the tests go | 180 faults planted one at a time: the self-test notices 177, and the other 3 change no outcome. The number says less than it seems: when the reviewer planted faults of their own, the self-test missed 18 of 24 in the first review 16 of 35 in the second, and 11 of 20 in the third. The first two lists have cases now, except where no outcome changed; cases for the third are planned with TASK-ENF-017. A further list would probably find more |
| Trial | Four merged changes (D-128, D-129, D-130, D-136), as if connected: `discovery/registers/evidence/TASK-ENF-016-example-verdict.md`. All are STOPPED, because their records are older than the format. Of the 49 to 56 rules that would stop each change, 37 to 43 were wrong in substance: the reviewer had confirmed that they do not apply. They are listed there |
| Open point of the design | GOV-DOD-011 asks for a list of every breach that "ended as wrong". A record has no field for "fixed" or "wrong", so the command lists every breach that a record ended |
| Choices that the rules leave open | An owner's answer counts only when the conditions of the approval it names hold the ID of that answer. An approval by an author of the change does not count. Both can be changed by the owner |
| Stricter than the rules | The owner's one answer for a LIGHT change is not also the review. A task approved before the connection does not finish under GOV-DOD-008 alone. A secret found on the main branch keeps stopping other work after a check passes, until a reviewer ends it. A rule with several checks needs all of them or a reviewer's answer. The authors of every task whose record a change adds or alters count as authors of that change. A result or task record that was broken in an earlier commit needs a reviewer who compared it, or a clean branch. A baseline file that was added and withdrawn on a side branch, and then merged, gives no verdict until the owner restores one. Who once proposed a result for a rule can never review that rule again, also not in a later change |
| This repository | It is not connected, so GOV-DOD-008 still decides here. The command says so and shows what the verdict would be |
| Versions | K100 2.32.0, K014 5.1.0 (MINOR) |
| Limits | It trusts the records in the project: a made-up reviewer, a made-up stored run, a commit that does not exist or a changed command gives a false "may merge" until the gateway works (ADR-005). For that reason it never says FULLY_VERIFIED. It does not know the baseline yet: every recorded breach counts as open (TASK-ENF-017). **Nothing requires it, and nothing new is enforced on an application** |

## D-141 — A connected project can list its old breaches without letting new ones through (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** DESIGN-ENF-002 §8, the approved baseline text (D-134, D-137), `TASK-ENF-017` · **Decision:** building approved as APR-ENF-020 ("All 8 tasks, to 31 Jan 2027"; "Merge when approved").

| Item | Done |
|---|---|
| Baseline | `rule_verdict.py` reads the baseline (K118) of the main branch and of the change. An entry lifts only its own breach, and only while its code is as it was. Two results of a record are two breaches when they differ in anything but the proof, also only in the reason. Without a finding or a place that tells them apart, no entry can lift one of them; each then needs a record of its own. A lifted breach is no answer for the rest: a changed file still needs a result of its own |
| Added entries | They count only with a result that shows the breach, at that place, in a commit of the main branch; the owner's approval; a task; a day that exists and has not passed; and one approval for the whole batch. An entry that was altered needs an approval that was given later than the one it had |
| Never in a baseline | For a rule without any exception, an entry is refused unless a reviewer and the owner have both recorded why no secret is exposed and no authorization is missing. An answer that the command rejects does not help; one that the main branch has stays good when only time or a new rule version has passed over it. While such a breach is open, only the work that GOV-EXC-008 names may go first |
| First status | It counts only when the stored output of the command says the same, for the same commit and number of entries, the baseline is approved, and it is not better than the open breaches allow. A change cannot alter or remove that output |
| Proposal | `--propose-baseline` prints entries for the known breaches of the main branch, to standard output only. Task, role, date and approval are left empty, and the format refuses an empty value |
| How an approval names entries | An approval's `scope` can hold only tasks. So it names the tasks of the entries there, and the entry IDs in its `conditions`, for example "BSL-1 to BSL-40". A sentence with a word such as "not" or "except" approves nothing, and neither does anything after "not covered". This is said in the command and the README, not in a rule |
| K080 | The approved "Connect" step, word for word |
| Gaps of D-140 | **Closed:** the authors of every task whose record a change adds, alters or removes count as authors of the change, also when the record is gone, and a touched task that names no author stops the change. A place written as `src/x.txt-1` is found. **Still open:** without `--base` the commit is taken for the main branch, so an end that names some files of a breach of the whole change ends it in the project status; a new file at the top level can stop a change without need, because of an old finding in a file with the same name in a folder; who once proposed a result for a rule cannot review that rule again |
| Tests | E5, E17 and E22, and cases for each criterion of the task, with cases for the nine faults that the last review of TASK-ENF-016 found and the self-test missed. 167 faults planted one at a time: the self-test notices 165, and the other 2 change no outcome. At first it missed 38 of the author's first 91, 16 of the author's last 64, and 5 of the reviewer's own 24 in each of the first two reviews. Another list would probably find more |
| Third review | Both passes approved at 47479af. Of the reviewer's 10 faults the self-test missed 3; one of them could change an outcome, when a change alters the files that a whole record covers |
| First two reviews | Both asked for changes. Two ways to a wrong "may be merged": answers that the command itself rejected cleared an exposure when the main branch already had the entry, and one entry could hide a second breach in the same record. The first fix of the second one was too narrow: two breaches with the same evidence and another reason still counted as one. Both are fixed now, with cases, and so are most of the smaller findings; the others are under Limits |
| Moves and edits | 30 planted in two files of a temporary copy of the starter. **An old breach that was not touched was taken for new in 4 of 18**: an edit within three lines of it, or new indentation. **A changed, copied or worsened breach was not noticed in 6 of 12**: the same mistake written in other words, or made worse from another place in the file. In those six the changed file still needs its independent review, and only that review can find them. List: `discovery/registers/evidence/TASK-ENF-017-moves-and-edits.json` |
| Trial | The temporary copy of the starter was connected: proposal, approval, first status (NOT_COMPLIANT, 2 entries), then changes. The first status and the reviews were made up for the trial. The starter itself was not changed and is not connected |
| Versions | K080 7.0.0 (MAJOR), K015 2.1.0 and K100 2.33.0 (MINOR) |
| Limits | It trusts the records in the project until the gateway works (ADR-005). A breach that a blocking record check finds cannot be in the baseline; it has to be fixed. A place given as "project" protects the breach until a reviewer says that the change is about it. An approval names entries, not what they say: an entry that is altered after the approval and before the merge is not noticed. Code added directly above the first line of a file, or below its last, does not end an entry there. A place counts only when it is written as file and line: of "a.py:15 and line 25" only line 15 is read. **What an approval excludes is found by a list of words, and no list is complete:** an exclusion in words that are not in it is read as approval, a harmless sentence with such a word ("only BSL-1 to BSL-9") is refused, any approval of the task that says "baseline" approves the first one, and the owner's answers are found by their ID alone. **Each excluded entry is written with its full ID:** of "Not covered: BSL-3, 4 and 5" only BSL-3 is read. An answer on the main branch that was never valid can look like one that is only out of date; that needs an entry that was merged against this verdict. Two stops that no rule asks for: whoever corrects a FAILED result in a later commit of the same change is stopped as if the breach had been changed, and needs a clean branch; and who found a breach cannot change the date of its entry, somebody else has to. **No project is connected, and nothing new is enforced on an application** |

## D-142 — Check runs, session limits and production assurance: design approved, packages 1 to 4 planned (2026-12-30)

**Decided by:** Karina Vargas Rios · **Input:** the owner's request of 2026-12-30 with a proposal of six milestones, `docs/design/check-runs-and-production-assurance.md` revision 3 · **Decision:** "Approve the design", with the line "Accept P1–P7 as recommended and risks R4–R6, until 31 Jan 2027; plan only, no building", recorded as APR-ENF-027 under GOV-AUTH-014.

| Item | Done |
|---|---|
| P1 | The approved designs are extended; there is no second programme and no second matrix |
| P2 | First project: the Next.js and Supabase starter, as S4 says. The application proposed as the pilot comes second, on staging |
| P3 | Checks of the running system wait for their own approval. Production stays read-only, and a rollback is only recommended |
| P4 | The starter becomes a public repository if nothing in it is private. TASK-ENF-030 looks first; publishing needs its own word from the owner |
| P5 | `bubblewrap` and `socat` may be used. The owner installs them |
| P6 | First area to become ENFORCED: dependencies and supply chain (K037) |
| P7 | A passed check or test counts only from the same workflow run. Accepted in principle; the texts of GOV-DOD-010 and 011 needed their own approval (TASK-ENF-025, APR-ENF-029) |
| Findings | Of the six milestones, only the runner, the shared workflow, limits before the gateway and production assurance had no approved design. The proposal's test journeys in production and automatic rollback are against GOV-AUTH-003, GOV-AUTH-009 and OBS-IR-003 |
| Limit | Agents can bypass every check until the gateway works (ADR-005), and code of a pull request can forge the outcomes of its own test job (R4) |
| Review | Independent read-only reviews (CQ-REVIEW-007, top tier) of revisions 1 and 2: request changes both times, 12 and 4 new blocking findings. Revision 3 applies them and was not rechecked; the approver was told |
| Review of the pull request | Independent, read-only, at 8b81b3e, general and security: request changes, 5 blocking and 6 other findings. Corrected: the task records 027 to 029, 031, 032, 034, 035 and 037, F27, and notes on what changed since the approval. The recheck at 237a589 approved both passes, with three small corrections, applied. The review found that the approved text T4 and section 7 of the design contradicted each other on how a release shows that its files were judged |
| Release files | "Merge with the fix", with the line "Record my release recommendation, number it D-141, squash-merge once checks pass" (2026-12-30), a decision on the design that APR-ENF-027 covers; the end date of that approval is unchanged. The number is D-142, because pull request 34 already uses D-141. T4 stays as it is. The files of a release count as judged only when the run folder for the release commit is given and its verdict is not STOPPED; the command works out their hash itself and reads no results file. Section 7 of the design and TASK-ENF-034 say so |
| Planned | TASK-ENF-021 to TASK-ENF-038 in `discovery/registers/tasks/`. None is approved for building |
| First two tasks | "Start both tasks" (APR-ENF-028). TASK-ENF-025: the rule texts are drafted in `discovery/same-run-results-pack.md`, with one decision that the design lacks (S3, which files a passed test covers). "Approve S1 to S5", with the line "Until 31 Jan 2027, S3 as option A; record it only, apply no text yet" (APR-ENF-029); no rule changed. TASK-ENF-030: nothing private found in the starter; it has no licence; publishing is not decided |
| Evidence basis (AI-INSTR-004) | `observed` for the counts (read at 0303f51), `reported` for the effect. No trial ran |
| Not changed | `kb/`, check modes, GitHub settings, projects |

## D-143 — Step 4 starts with an assessment of the starter; connecting it comes later (2026-12-31)

| Item | Decision |
|---|---|
| Approval | "Approve part A", in answer to "Approve part A of the step 4 plan (TASK-ENF-039) until 31 January 2027?" (APR-ENF-030) |
| What it allows | Records in the starter on one branch, and a trial on a temporary copy, as part A of `discovery/step-4-starter-plan.md` says. Merging the plan (pull request 36) after an independent review |
| Corrected after the review of the plan | Part A assesses more than the approved plan said: a K071 audit, the checks that only report, and 27 more rules without exceptions (GOV-EXC-008). It ends with an unmerged branch and a preview of the status, because merging the baseline file connects the starter. TASK-ENF-031 depends on TASK-ENF-039 and does the connection |
| Still the owner's | The starter's conventions record, the entries of its baseline, any fix of its code, and the connection with its date |
| Not approved | Publishing the starter, TASK-ENF-031 and TASK-ENF-032 |
| Evidence basis (AI-INSTR-004) | `observed` for the counts in the plan (starter commit a73a6d3, harness commit 68b3b57). No trial ran |
| Not changed | `kb/`, check modes, GitHub settings, the starter |

## D-144 — A passed check or test counts only from the same run: texts applied (2026-12-31)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/same-run-results-pack.md` (DESIGN-SAMERUN-001, APR-ENF-029), `TASK-ENF-026` · **Decision:** "Approve TASK-ENF-026", with the line "Until 31 Jan 2027: apply the approved rule texts, once pull request 34 is merged", recorded as APR-ENF-032. Pull request 34 was merged first (D-141).

| Item | Done |
|---|---|
| Rules | GOV-DOD-010 and 011 have the approved texts T1 to T8, word for word. The review question of GOV-DOD-011 has T9. No rule is added |
| Comparison | A program put the nine approved texts into the version before the change; the result equals the changed files, apart from version, date and source |
| Who is affected | Connected projects only, and there is none. This repository stays under GOV-DOD-008 |
| Command | Not changed. Until TASK-ENF-028 it is more lenient than the rules, because it still counts a stored PASSED. K100 says so, and nothing requires the command |
| Left for later | The "Connect" step of K080 does not name the workflow, the check plan and the checks that have to exist before the connection date. The plan has it as a condition of TASK-ENF-031 |
| Open for the owner | GOV-DOD-011 now says "A results file is never an input of the command", but the command reads the stored output of the first project status to compare it with the baseline (D-141). Proposed by the reviewer, not approved: "One exception: the command compares the stored output of the first project status with the baseline file (GOV-EXC-008); it takes no result from it." To settle before TASK-ENF-028 |
| Review | Independent, read-only, at 02f35f4: general and security pass approved, five smaller points. Three are corrected, one is the open point above, and the number of this decision comes at the merge |
| Evidence basis (AI-INSTR-004) | `observed` for the problem (D-140: a made-up stored run gives a false "may merge"). No trial ran |
| Versions | K014 6.0.0 (MAJOR), K100 2.33.1 (PATCH) |

## D-145 — Connecting a project: workflow and check plan first, and one stored file may be compared (2026-12-31)

**Decided by:** Karina Vargas Rios · **Input:** `discovery/connect-order-pack.md`, `TASK-ENF-040` · **Decision:** "Approve all texts", with the line "Until 31 Jan 2027: C1, C2, C2a, C3; apply as TASK-ENF-040, open a pull request, no merge", recorded as APR-ENF-035.

| Item | Decision |
|---|---|
| C1, GOV-DOD-011 | The command may read the stored output that the baseline file names as the first project status, only to compare it. It takes no result of a rule from it. This settles the row "Open for the owner" of D-144 |
| C2, "Connect" in K080 | Five steps in a fixed order. The workflow and the check plan are on the main branch, and have run there, before the project is connected. This settles the row "Left for later" of D-144 |
| C2a, GOV-EXC-008 | More lenient in one point: a new application may add its workflow and check plan before its baseline |
| C3 | TASK-ENF-031 and `discovery/step-4-starter-plan.md` follow the same order. This replaces the order that D-143 describes: the starter is connected by merging its baseline file, after the workflow has run |
| Who is affected | Connected projects, and projects that will be connected. There is none today |
| Command | Not changed. TASK-ENF-028 has to refuse a preview as the first status |
| Still open for the owner | Whether copying a starter into a new repository is already the "first implementation" of GOV-EXC-008. Publishing the starter now comes before its connection |
| Limit | Until the gateway works (ADR-005), someone who can write to the project can make up a first status that fits. A reviewer compares it with the run |
| Evidence basis (AI-INSTR-004) | `observed`: both conflicts were found by reading the rules against the command. No trial ran |
| Versions | K014 7.0.0, K015 3.0.0 and K080 8.0.0 (all MAJOR) |

## D-146 — The starter is assessed; two defects fixed, known problems listed, not connected (2026-12-31)

| Item | Decision |
|---|---|
| Approvals | APR-ENF-031, four answers: "Fix both", "Approve both", "Draft a rule change", "Each project". APR-ENF-034: "Write a short one", valid until "31 January 2027". The records of the starter are APR-START-001 to 003 there |
| Fixes in the starter | Session cookies in responses that a cache may store (FND-001) and new database functions open to everyone (FND-002). On its branch `enf-039-assessment`, reviewed, not merged |
| Known problems | BSL-1 to BSL-15 and the conventions record are approved. BSL-6 is gone, because the tests of the first fix solve it; 14 entries are left |
| Threat model | Each project built from the starter chooses its security level and writes its own design record. SEC-TM-003 allows no exception for a template, so the starter also has a short model of what it ships |
| Rule text | The text for a public address with a fixed answer is approved (`discovery/public-endpoint-rule-pack.md`, H1, APR-ENF-039). TASK-ENF-041 applies it in a pull request of its own |
| Sign-in rules | The owner decided that they apply to this change (APR-ENF-038). Each of the 18 has an answer: 4 passed, 2 do not apply, 9 not run, 2 blocked, 1 failed (`discovery/registers/evidence/TASK-ENF-039-rule-results.md`) |
| Trial | Five small changes: 50 of 117 stops had no good reason (43 %); the review found both planted breaches (`discovery/registers/evidence/TASK-ENF-039-trial.md`). TASK-ENF-032 waits until gaps 1 to 3 of that report are settled, and TASK-ENF-031 also until gaps 6 and 7 are, besides the conditions in the plan |
| Still the owner's | Merging the starter's branch; connecting it, which needs the file `docs/registers/baseline.json` and an approval of its own (TASK-ENF-031) |
| Evidence basis (AI-INSTR-004) | `trial` for the counts, with one author and one reviewing agent; `observed` for the conflict in SEC-NEXT-001 |
| Not changed | `kb/`, check modes, GitHub settings, the main branch of the starter |

## D-147 — A Next.js address with a fixed answer may be public (2026-12-31)

**Input:** `discovery/public-endpoint-rule-pack.md` (H1), `TASK-ENF-041` · **Decision:** "Approve the text", valid until 31 January 2027, recorded as APR-ENF-039.

| Item | Decision |
|---|---|
| Rule | SEC-NEXT-001 has the approved text, word for word. A Route Handler with a constant answer may skip sign-in, permission check and input schema when every condition holds and a test shows the exact answer. No other rule text changes |
| Who is affected | Next.js projects. No project is connected today. The `/health` address of the starter still needs its entry in the API contract (TASK-START-011) and the test |
| Not covered | Sign-in, sign-up and incoming webhooks, which read input |
| Left for later | QA-NEXT-001, the verification of SEC-NEXT-001 and the architecture row of K065 do not mention the exception; a harness note records it |
| Evidence basis (AI-INSTR-004) | `observed`: the assessment of the starter found the conflict with OBS-MON-001 (D-146). No trial ran |
| Version | K065 2.0.0 (MAJOR: an obligation changes) |

## D-148 — Known problems that a check cannot show, and "does not apply" as an answer (2026-12-31)

**Input:** `discovery/connect-gaps-pack.md`, `TASK-ENF-042` · **Decision:** "Approve all three", in answer to "Approve the texts G1, G2 and G3, valid until 31 January 2027?", recorded as APR-ENF-042.

| Item | Decision |
|---|---|
| G1, GOV-EXC-008 | A reviewer's answer may prove a known problem although a check exists for the rule: it names each check and says why it cannot show the problem, and the check has finished on the whole main branch without reporting it, or no run of it can count and the owner has accepted that for this entry |
| G2, GOV-DOD-010 | Three possible answers to a finding of a check: a breach, none, or the rule does not apply. The third is given for each linked rule that applies, and by the owner too for sign-in and legal rules. The worst remaining answer counts |
| G3 | TASK-ENF-028 builds both. Building it is not approved yet |
| Command | Not changed, so it does not follow the new texts yet. It still refuses such entries, does not count "does not apply", and accepts an entry that is recorded only as a review, which the rule forbids |
| Who is affected | Connected projects. There is none today |
| The starter | Of its 14 entries, nine stay as they are, three can count with a reason (two of them also need the owner's acceptance), and two wait for a run of CHK-DEPS-VULN |
| Evidence basis (AI-INSTR-004) | `trial`: a changed copy of the command on a copy of the starter. The last additions to the texts were reviewed, not tried; section 5 of the proposal lists what is untested |
| Versions | K014 8.0.0 and K015 4.0.0 (both MAJOR) |

## D-149 — An answer for each rule behind a finding, and a reason when no run can count (2026-12-31)

**Input:** `discovery/connect-wording-pack.md`, `TASK-ENF-043` · **Decision:** "Approve all three", in answer to "Approve W1 to W3 until 31 January 2027, including a pull request without merging?", recorded as APR-ENF-045.

| Item | Decision |
|---|---|
| W1, GOV-DOD-010 | "No breach" cites its evidence and is never the answer when a rule does not apply. Each linked rule that the report raises gets its own answer; when it raises none, the rule closest to what the check reports gets one. This also corrects D-148: a check with several rules, of which only some apply, had no valid answer |
| W2, GOV-EXC-008 | The reviewer says why no run of a check can count, and the owner's record names that reason. A run that is missing, did not finish or was never set up is no reason |
| W3 | One acceptance criterion of TASK-ENF-028 is corrected and one is added. Building it is not approved yet |
| Not chosen | The owner also confirms every "no breach" on a sign-in or legal rule. That would close the gap completely, but many small questions make each answer less careful. A wrong answer is still possible; its evidence shows it |
| Command | Not changed. It follows neither D-148 nor these texts until TASK-ENF-028 |
| Who is affected | Connected projects. There is none today. The planned answers of the starter stay the same |
| Evidence basis (AI-INSTR-004) | `observed`: reviewers found the points in the merged texts and in the draft. Nothing was tried |
| Versions | K014 9.0.0 and K015 5.0.0 (both MAJOR) |

## D-150 — Check plan and runner: a project's own tests are run by a program, report-only (2026-12-31)

**Decided by:** Karina Vargas Rios · **Input:** `docs/design/check-runs-and-production-assurance.md` section 4 (DESIGN-ENF-003), `TASK-ENF-027` · **Decision:** "Approve TASK-ENF-027", with the line "Until 31 Jan 2027: build check plan and runner, open a pull request, no merge", recorded as APR-ENF-041.

| Item | Done |
|---|---|
| Format | K120: the check plan of a project, and in its `$defs/run` the format of a run folder, also for a job that runs harness checks |
| Program | `run_checks.py`: decides which plan counts, runs its entries without a shell, and stores the outcome of each named test case outside the project. K100 row CHK-PLAN-RUN, report-only. No rule text changes |
| Chosen while building | The run refuses a repository with files that are not committed. An entry whose report is there before its command starts is not started, because the times of a file do not show who wrote it. A test case may also name the `classname`; without it, any test of that name counts. An element in the report that the program does not know makes a pass INCONCLUSIVE. A command that changes a file of the commit, or of a submodule that is checked out, makes its own passes and all later ones INCONCLUSIVE. Variables and arguments whose name looks like a credential are refused in the plan, and values that look like one stop the entry. For a plan on the main branch, only the records of the main branch say who its authors are, so a later change cannot take its approval away. That its approver must not be one of these authors is stricter than GOV-DOD-011, which says it only for a plan that the change alters; DESIGN-ENF-003 asks for it |
| For TASK-ENF-028 and 029 | Exit code 1 means that the run is complete and something did not pass. The workflow of TASK-ENF-029 has to treat 1 as a finished job, or a failed test would make every other result of the job missing. A run without `--base` judges the commit as one on the main branch and stores no `base`: TASK-ENF-028 has to refuse such a run for a change |
| Limits | Nothing reads the folder until TASK-ENF-028, so no rule gets a result yet. Code of the project can fake every outcome of its job (R4). Until the gateway works, the approval of a plan can be made up (R5). A test that failed and passed when it was repeated is FAILED only when the report says so; Playwright 1.65.1 and Vitest 5.1.1 report only the last try (tried by the reviewer). A command that copies an old report from a cache is believed. A credential in a plan is found by usual names and known patterns only, so the owner reads the plan. Only known kinds of secrets are hidden in stored output. Changed file modes and line endings are not noticed, nor a submodule whose `.git` a command removes, nor a file that a command marks skip-worktree in a submodule and deletes. A repository whose files git stores through a filter, as git-lfs does, cannot be run: the message says that files are not committed. A process that leaves its process group is not stopped. Linux only |
| Trial | On a temporary copy of the starter at a73a6d3, with its real test, lint and type commands: passed, tested file missing, test skipped, wrong test name, and plan without approval each gave the expected result. The starter itself is not changed |
| Evidence basis (AI-INSTR-004) | `observed` for the program (self-test, planted faults, trial above). The effect on real pull requests is not measured |
| Requirement defects found (REQ-ENG-003) | REQ-ENF-027, conflicting: who may approve a plan that the change leaves as it is (see "Chosen while building"). REQ-ENF-036, technically not feasible in full: a program cannot recognize every credential, so "refuses an entry with a credential" holds for usual names and known patterns, and the owner reads the plan. Both are in the requirements table |
| Versions | K120 new, K100 2.34.0 (MINOR) |
| Review | One independent AI reviewer in a separate read-only session, general and security (CQ-REVIEW-004, 007), three rounds. At 75354dd changes requested: an old report could count, credentials in arguments were accepted, and a claim about repeated tests was wrong. At 832243c changes requested: the first fix let `--env=TOKEN=...` through. At 85137c2 approved, both passes; the later records and merges of main confirmed up to 6f6239a |
| Merge | "Merge once green", with the line "Until 31 Jan 2027: sign-in rules don't apply; number it, squash-merge when all checks pass", recorded as APR-ENF-047. GitGuardian stayed red because of one false alarm, names of variables in the self-test. Then "Merge with a waiver", with the line "Until 31 Jan 2027: accept this one false alarm for pull request 43; merge if kb-check is green", recorded as APR-ENF-048 and WVR-003 |

## D-151 — The verdict reads the results of the same run, report-only (2026-12-31)

**Decided by:** Karina Vargas Rios · **Input:** `docs/design/check-runs-and-production-assurance.md` section 4 (DESIGN-ENF-003), the texts of `discovery/same-run-results-pack.md`, `TASK-ENF-028` · **Decision:** "Approve TASK-ENF-028", with the line "Until 31 Jan 2027: build the verdict from the same run, open a pull request, no merge", recorded as APR-ENF-049.

| Item | Done |
|---|---|
| Program | `rule_verdict.py --run FOLDER --run-name NAME` reads what other jobs of the same workflow run handed over. A stored PASSED of a check or test then counts for nothing. A test counts only from the check plan that counts (K120), and only for files where a reviewer has confirmed that it shows the rule. A stored FAILED counts until it is ended. No rule text changes |
| Without the folder | The output is called a preview. It still counts stored runs, and is refused as the first status of a project |
| Result records (K117) | Four new answers: `test` (a reviewer confirms that a named test shows a rule in named files), `watched` (a reviewer has looked at a changed test, configuration, script, plan or workflow), `cannot_show` (why a check that exists cannot show a breach) and `stands_in` (the owner accepts that no run of it can count). Records that follow the old format stay valid |
| Run folder (K120) | A check that failed may name its places, so that its finding keeps its answer in the next run |
| Findings | Each linked rule that applies needs its own answer (D-148, D-149). Before, one answer was enough. This holds without the folder too |
| Chosen while building | The workflow gives the job its folder (`project/` or `checks/`); what the job wrote never says which one it is. The command works out which plan counts itself and compares the hash. A FAILED in a folder that cannot be used still counts, when it is for this commit. A test that failed counts for its rule without a confirmation. A run counts for the shortest time that K100 gives for a check, 7 days today. A waiver for an outage must name the task and a commit after which only waivers, approvals and results came. A check that reads only a change never ends a breach that is older than the change. For a baseline entry the command runs its own checks again on the whole commit of the answer. Stricter than GOV-EXC-008: for the checks that read the whole project (for example CHK-SECRETS-TREE and CHK-LICENSE), the owner's acceptance that no run can count is not taken, also where the check has nothing to read; a waiver is the way out |
| Gaps of D-140 and D-141 | Closed: an end that names some files of a breach of the whole change, also when the record of the breach was written anew, moved, or came in a commit of its own, or when the end is on the main branch already; a new file at the top level with the name of an old one. Each gap has a case. Still so: who once proposed a result for a rule cannot review that rule again |
| Known limits | Code of the project can fake every outcome in `project/`, also of a test that failed; the self-test holds this as F17 (R4). Until the gateway works, records and approvals can be made up (R5). The watched files are found by usual names, and by what the check plan or a `package.json` names: files, and everything in a folder. What only another file names can be missing, and so can the project when a command names it as `.`. Because a command such as `eslint src` names a folder of the application, more files need this answer than strictly have to. A pattern without a folder, such as `**/*.check.js`, is not followed. For a breach of a whole change that came to the main branch as several commits, as a rebase makes them, only the files of the commits with its records are known; where that is none, an end has to cover all files. In a history of more than 5,000 commits with result records, every such end has to. Older than this change: without `--base`, an end stops counting when one of its files is edited later, so the status can be worse than it is. A workflow must leave out a check that does not apply (TASK-ENF-029): one that it lists as NOT_RUN counts as NOT_RUN, also against a reviewer's NOT_APPLICABLE. An exposed secret whose record covers the whole project: a fix confirmed for "all files" alone is stopped as other work; an end that lists the files is the way out. A long history in a large project costs time and memory (600 commits with results and 4,000 files: 29 s and 811 MB); beyond the time limit there is no verdict, never a pass. Whether a folder comes from the same workflow run is for the workflow to guarantee; the command only prints the name it is given. No workflow does that until TASK-ENF-029 and 031. The word "plan" in the path of the check plan raises the money rules; a harness note is recorded |
| Evidence basis (AI-INSTR-004) | `observed` for the program (self-test with the real runner in one case, planted faults). The effect on real pull requests is not measured |
| Versions | K100 2.35.0 (MINOR) |
| Review | One independent AI reviewer in a separate read-only session, general and security (CQ-REVIEW-004, 007), three rounds. At 61aeeb0 changes requested, with three ways to a wrong "may be merged": changed test setup files that nobody was asked about, a check of which one part did not run, and an end that names some files of a breach. At cef0b1d changes requested: the last of these was still possible when the breach record came in a commit of its own. At 6f523b9 approved, both passes |
| Merge | "Merge once green", with the line "Until 31 Jan 2027: sign-in rules don't apply; number it, squash-merge when all checks pass", recorded as APR-ENF-050 |

## D-NEXT — A reusable workflow hands over the run folder, report-only (2026-12-31)

**Decided by:** Karina Vargas Rios · **Input:** `docs/design/check-runs-and-production-assurance.md` section 5 (DESIGN-ENF-003), ADR-006, `TASK-ENF-029` · **Decision:** "Approve TASK-ENF-029", with the line "Until 31 Jan 2027: build the workflow that hands over the run folder, open a PR, no merge", recorded as APR-ENF-051.

| Item | Done |
|---|---|
| Workflow | `.github/workflows/harness-gate.yml`, which a project calls with a few lines, pinned to a full commit hash. Three jobs: `records` (harness checks, no code of the project), `project-checks` (the approved check plan, no secret) and `verdict` (always runs). Each may only read the repository. No rule text changes |
| Program | `harness_gate.py`, the steps of these jobs: Gitleaks, Semgrep, `npm audit`, `composer audit`, a lockfile check and the checks that the harness has already |
| Not required | The job `verdict` is red when a change is stopped. No project calls the workflow, and no setting requires it (TASK-ENF-031, 032) |
| Chosen while building | Each job gives the hash of its folder as an output, because all jobs share one store and code of the project could replace the folder of `records`. The commit of the pull request is judged, not GitHub's trial merge, because the records name it. The pull request names its tasks in the title or in a line `Task:`; without one the change is stopped. A warning of a check counts as FAILED, which here means "needs an answer". Settings, ignore files and comments of the project do not switch a scanner off. Only pull requests to the default branch are judged. The scanners run without network, rights or a place to write. A tool of the harness that stops makes only its own checks INCONCLUSIVE |
| More files than the task named | The program, its self-test, the list of self-tests in `kb_check.py` three dependency records (DEP-H005 to H007), and three new threats in the threat model (THR-RUN-17: code of the project replaces the folder of another job; THR-RUN-18: a pull request to another branch; THR-RUN-19: an old base). The task named only the workflow; a program can be tested on its own, and shell text in a workflow hardly |
| Runs on GitHub | F18 to F20 ran on 2026-12-31 in a private test repository that the owner approved, and each gave the expected result. They showed four defects, all fixed: shell and HTML files made every change INCONCLUSIVE; the stored verdict of an incomplete run could say MAY_MERGE; a pull request could be judged against an old commit of the default branch; Semgrep did not really read `.mts`, `.cts` and `.vue` files |
| **Open: marked rules without a check** | K062, "Harness gate", lists 12 marked rules that have a part that no check in the workflow can show, with a proposed answer for each. The owner accepts or changes each one |
| Known limits | In K062, "Harness gate", "Limits" |
| Evidence basis (AI-INSTR-004) | `observed` for the program (self-test, planted faults, runs with the real scanners, runs on GitHub with a made-up project). The effect on a real project is not measured |
| Versions | K062 1.2.0 (MINOR), K100 2.36.0 (MINOR) |
| Review | One independent AI reviewer in a separate read-only session, general and security (CQ-REVIEW-004, 007). At 6c28600 changes requested in both passes: a green verdict through a pull request to another branch, secrets hidden in the settings files of Gitleaks, a second lockfile that hides what npm installs, and packages that were left out without a word. At 55ec0a6 changes requested: the fix for the settings files had taken away names that some rules of Gitleaks need. That is fixed too, and four smaller points (more names of Python files, a forged address in npm's lockfile, a slow pattern, a missing case). At 2b3312b approved, both passes. At df665a6, after the runs on GitHub, changes requested: the old base, and files that Semgrep does not read. At a4d09d8 changes requested: one script of a `.vue` file could hide the next, and a case of the self-test had become too weak. At ccd35c5 changes requested: an end tag that Vue does not take as one. All are fixed |
| Merge | Not approved |
