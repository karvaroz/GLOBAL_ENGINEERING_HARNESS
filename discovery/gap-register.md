# Gap Register

**As of:** 2026-11-18 (D-66) · **Source list:** `missing-coverage.md`: 27 headings covering 29 gap IDs (GAP-OBS/GAP-IR and GAP-BE/GAP-FE share a heading) · **Status:** assessment accepted (D-40); GAP-DEBT, GAP-SUPPLY and GAP-DEPS closed in D-41; the 4 open gaps were accepted as open by Karina Vargas Rios on 2026-11-17 (D-42)

| Status | Count |
|---|---|
| Closed: the KB now covers it | 22 |
| Closed by design (D-56) | 4 |
| Partly open: covered, with explicitly marked open parts | 2 |
| Open: no KB content yet | 2 |

## Closed

| Gap | Home |
|---|---|
| GAP-REQ Requirements engineering | K020 |
| GAP-AC Acceptance criteria | K021 |
| GAP-EDGE Edge-case discovery | K021 (REQ-AC-006) |
| GAP-ADR Architecture decisions | K023, K098 |
| GAP-TM Threat modeling | K039 |
| GAP-CR Code review | K024 |
| GAP-IV Independent verification | K025 (AI-VERIFY-001), CQ-REVIEW-007 |
| GAP-CICD CI/CD | K048, K062 |
| GAP-REL Deployment and rollback | K026 |
| GAP-IR Incident response | K027 (W7, D-40) |
| GAP-AISEC AI / LLM / agent security | K054 |
| GAP-ORCH Agent orchestration | K053 |
| GAP-DOD Definition of Done | K014 |
| GAP-DOCSTD Documentation standard | K051 |
| GAP-OBS Monitoring | K047 (SLOs, log format and alert ownership as lean rules) |
| GAP-DEBT Technical debt | K031 CQ-DEBT-001…004 (W7 batch 2, D-41) |
| GAP-SUPPLY Supply chain | K037 SEC-SUPPLY-005…008, AI-LLMSEC-005 (W7 batch 2, D-41) |
| GAP-DEPS Dependency updates | K037 SEC-SUPPLY-009, K026 REL-DEPLOY-007 (W7 batch 2, D-41) |
| GAP-DB Database design | K041 DB-ENG-005: the project records its own conventions (D-58) |
| GAP-SECREQ Security requirements | K039 SEC-TM-009…011 (ASVS 5.0.0 level, per-feature security requirements, coverage list), K020 REQ-ENG-010, K110 requirement-level mapping (D-60) |
| GAP-STORY User stories and use cases | K093 use-case fields and K020 REQ-ENG-009 (D-59). No separate story sentence format by design; splitting by REQ-ENG-006, sizing by K093 `effort` |
| GAP-FE Frontend architecture | K042 FE-ENG-002: decisions are project-set and recorded as ADRs (D-59). Framework specifics per profile |

## Closed by design (D-56)

| Gap | Why it is closed, and where it goes |
|---|---|
| GAP-API API contracts | The project records its own conventions (API-ENG-001, K040); a framework profile may prescribe defaults |
| GAP-PRIV Privacy | Impact assessments are regime-specific; K050's regulatory mapping routes them to the project. Consent, data-subject requests and transfers were reopened and are covered by PRIV-DATA-007 to -010 (D-116) |
| GAP-BE Backend | The sources forbid inventing timeout, retry and cache values (D07 §9); they are project-set, informed by K046, and a profile may record a platform's documented limits |
| GAP-CODE Coding conventions | Per technology profile (D-14, K061): K062, K063, K060, K064, K065 and K066 exist; TypeScript conventions for Next.js are in K065 FE-NEXT-003 (D-66); Deno stays in the profile backlog |

## Partly open

| Gap | Covered by | Still open |
|---|---|---|
| GAP-UXSPEC UX/UI specifications | K043, K044 (WCAG 2.2 A/AA checklist, D-59); UX-UI-010 and the K099 T9 interface-specification template (D-64) | Microcopy and error-message standard, token specification (naming and tiers; a single machine-readable source is UX-DS-003, D-73), component acceptance checklist, usability-testing method; accessibility testing method (manual procedure and assistive technologies) |
| GAP-TEST Test strategy | K045 (flaky tests: QA-STRAT-010, D-58) | Test-data management and test-environment strategy; coverage numbers stay project-set by design (D-26, D-56) |

## Open

| Gap | Note |
|---|---|
| GAP-I18N Internationalisation | Not covered. Left open by design until a project serves more than one locale or time zone (D-56): no source content, and no pilot needed it |
| GAP-LEGALREF Legal references | K115 covers Colombia only and lists four points it could not establish; other countries get a reference when a project needs one (D-116) |
| GAP-OPSREVIEW Production operations review | No playbook for a read-only review of live runtime behaviour (call or chat transcripts, logs): handling of real user data read into agent context (PRIV-DATA rules) and mapping findings to deployed versions. K070 and K071 assess a codebase, not runtime behaviour. Opened from two harness notes (2026-11-30, 2026-12-03), D-71 |

## Profile backlog

Source content that waits for a technology profile that is deferred or not yet scheduled (D-14, D-44 follow-up B8). It is not lost: it lives in the archived source and is listed here until a profile takes it.

| Profile | Waiting content | Source |
|---|---|---|
| 1. Deno | Edge-function runtime (auth stays in K060 SEC-SUPA-009); `deno lint` / `fmt` / `check`; permission flags; tooling gap for dependency and licence checks | D06 §6; D09 §2; licence-policy-and-gaps-pack.md B.3 |
| 2. AWS agent toolkit | Global skills and an MCP server installed by the toolkit's setup; its `@latest` pin conflicts with AI-LLMSEC-005; the setup writes rules into instruction files that AI-INSTR-001 says are generated | Harness note 2026-12-01; D-71 |
| 3. Power BI | Power BI Desktop, semantic models and the Power BI authoring MCP server: no KB content | Harness note 2026-12-02; D-71 |
| 4. Go | Deferred until a Go project is in scope (GOV-PRIN-007). Candidates, verified 2026-12-22: `govulncheck` as the stack-native dependency audit (BSD-3-Clause), gosec as SAST beside Semgrep (Apache-2.0), staticcheck as lint (MIT); OWASP Go-SCP (CC BY-SA 4.0, last commit `e6c92359`, 2024-05-31) as background only, since it is too old to pin as a standard and the OWASP Developer Guide stays the general reference (D-29) | Harness note 2026-12-22; D-84 |

**Done (D-66):** K065 Next.js took its waiting content: `tsc` and ESLint conventions (FE-NEXT-003, GAP-CODE for TypeScript), frontend architecture specifics (FE-NEXT-001, FE-NEXT-002), Route Handlers and Server Actions as endpoints (SEC-NEXT-001, SEC-NEXT-002) and client-exposed variables (SEC-NEXT-003).

**Done (D-57):** K064 Vercel took the hosting-provider content: monitoring for the hosting environment (OBS-VERCEL-001), production deploy gates (REL-VERCEL-001), platform limits (INF-VERCEL-002) and hosted settings (INF-VERCEL-001).

**Done (D-50):** K060 Supabase / PostgreSQL took its waiting content: Edge Function authentication (SEC-SUPA-009), storage bucket policies (SEC-SUPA-010), database grants (SEC-SUPA-003), RPC concurrency and idempotency guards (DB-SUPA-001) and row-level security probes (QA-SUPA-001). Doppler content was restored to K078 as an INFO example (D-44, B1), so no Doppler profile is waiting.
