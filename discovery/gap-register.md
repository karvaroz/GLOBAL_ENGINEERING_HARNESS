# Gap Register

**As of:** 2026-11-17 (W7) · **Source list:** `missing-coverage.md`: 27 headings covering 29 gap IDs (GAP-OBS/GAP-IR and GAP-BE/GAP-FE share a heading) · **Status:** assessment accepted (D-40); GAP-DEBT, GAP-SUPPLY and GAP-DEPS closed in D-41; the 4 open gaps were accepted as open by Karina Vargas Rios on 2026-11-17 (D-42)

| Status | Count |
|---|---|
| Closed: the KB now covers it | 18 |
| Partly open: covered, with explicitly marked open parts | 7 |
| Open: no KB content yet | 4 |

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
| GAP-IR Incident response | K027 (W7, pending approval) |
| GAP-AISEC AI / LLM / agent security | K054 |
| GAP-ORCH Agent orchestration | K053 |
| GAP-DOD Definition of Done | K014 |
| GAP-DOCSTD Documentation standard | K051 |
| GAP-OBS Monitoring | K047 (SLOs, log format and alert ownership as lean rules) |
| GAP-DEBT Technical debt | K031 CQ-DEBT-001…004 (W7 batch 2, D-41) |
| GAP-SUPPLY Supply chain | K037 SEC-SUPPLY-005…008, AI-LLMSEC-005 (W7 batch 2, D-41) |
| GAP-DEPS Dependency updates | K037 SEC-SUPPLY-009, K026 REL-DEPLOY-007 (W7 batch 2, D-41) |

## Partly open

| Gap | Covered by | Still open |
|---|---|---|
| GAP-SECREQ Security requirements | K039 (threats → requirements), K032–K038 | Selecting an ASVS 5.0.0 level per project; positive "the system MUST" security requirements per feature |
| GAP-UXSPEC UX/UI specifications | K043, K044 | UX spec format, token specification, component acceptance checklist, usability-testing method; WCAG 2.2 success-criteria checklist |
| GAP-API API contracts | K040 | Prescribed design conventions (versioning, error format, pagination): K040 records the project's own instead |
| GAP-DB Database design | K041 | Design rules (normalization, naming, key strategy) |
| GAP-TEST Test strategy | K045 | Coverage expectations (D-26 leaves them open) |
| GAP-PRIV Privacy | K050 | Consent, privacy impact assessments, cross-border transfers |
| GAP-BE Backend | K055 | Concrete values for timeouts, retries, cache lifetimes (deliberately project-set) |

## Open

| Gap | Note |
|---|---|
| GAP-STORY User stories and use cases | Marked as a gap in K020 |
| GAP-FE Frontend architecture | K042 states it remains open (architecture, state management, performance budgets) |
| GAP-I18N Internationalisation | Not covered |
| GAP-CODE Coding conventions | Belongs in technology profiles (K061). Three profiles exist: K062 GitHub Actions, K063 PHP / Composer (CQ-PHP-001, CQ-PHP-002) and K060 Supabase / PostgreSQL (SQL in privileged functions only). Other stacks have none yet |

GAP-CODE is open in the KB on purpose: coding conventions are stack-specific and belong in technology profiles (D-14, K061).

## Profile backlog

Source content that waits for a technology profile that is deferred or not yet scheduled (D-14, D-44 follow-up B8). It is not lost: it lives in the archived source and is listed here until a profile takes it.

| Profile | Waiting content | Source |
|---|---|---|
| *(none waiting)* | — | — |

**Done (D-50):** K060 Supabase / PostgreSQL took its waiting content: Edge Function authentication (SEC-SUPA-009), storage bucket policies (SEC-SUPA-010), database grants (SEC-SUPA-003), RPC concurrency and idempotency guards (DB-SUPA-001) and row-level security probes (QA-SUPA-001). Doppler content was restored to K078 as an INFO example (D-44, B1), so no Doppler profile is waiting.
