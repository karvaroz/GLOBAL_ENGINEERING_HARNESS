# Supabase / PostgreSQL Profile — Approval Pack

**Prepared:** 2026-11-18 · **Draft:** `kb/04-profiles/supabase-postgresql.md` (K060) · **Decision ID if approved:** D-50 · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-18 (decision-log D-50)

The third technology profile. D-49 (A9) moved it from deferred to next, because pilot 3's stack had no profile apart from K062. Your prompts name seven Supabase items to evaluate (D06 §6; D09 §2): RLS on every relevant exposed table, policies and role boundaries, SECURITY DEFINER functions, Edge Function authentication, storage bucket policies, service-role key exposure, and grants. They say what to assess, not how to build it, so all 17 rules are `origin: new` (they were `draft` until approval). Pilot 3 added two needs: RPC concurrency and idempotency guards, and RLS probes.

**Verified on 2026-11-18** (official pages only; each rule's Sources names its page):
- **PostgreSQL support (postgresql.org):** 15 until 11 Nov 2027; 16 until 9 Nov 2028; 17 until 8 Nov 2029; 18 until 14 Nov 2030. **14 reached end of life on 12 Nov 2026**, six days ago.
- **Supabase runs Postgres 17** (self-hosted default since 17 Jun 2026). It publishes no end date for its Postgres 15 projects.
- **New `public` tables are no longer exposed automatically** (Supabase discussion 45329): opt-in from 28 Apr 2026, the default for new projects from 30 May, applied to existing projects on 30 Oct 2026. Existing tables kept their grants.
- **API keys:** publishable (`sb_publishable_…`) and secret (`sb_secret_…`) keys replace the legacy `anon` and `service_role` keys, which are deprecated "by the end of 2026" (no exact date). Supabase returns 401 to a secret key sent from a browser.
- **Edge Functions:** `verify_jwt` (on by default) "doesn't authenticate a caller that sends only an API key"; the docs now recommend `@supabase/server` and in-code checks.
- **Backups:** "Database backups do not include objects you store via the Storage API."
- **Advisors:** 21 security lints (for example 0013 RLS disabled, 0028 / 0029 SECURITY DEFINER callable, 0031 / 0032 dynamic SQL from input), runnable with `supabase db advisors`.
- **Licences:** Supabase CLI MIT; Splinter and pgTAP PostgreSQL License; basejump test helpers MIT.

**Not verifiable from official pages:** the exact date legacy keys stop working; whether new projects default to asymmetric JWT signing keys; the hosted default for email confirmation. None of the rules depends on these.

No profile rule relaxes a universal rule (GOV-PROF-003); each names the rules it implements.

## Rules

| # | Rule | Says | Implements | Choice made for you |
|---|---|---|---|---|
| 1 | SEC-SUPA-001 · MUST | RLS on every table in every exposed schema; RLS with no policy is fine when intended and recorded; a missing grant is never the only protection | SEC-AUTHZ-006 | RLS even where grants are absent (the 30 Oct change made "no grant" common) |
| 2 | SEC-SUPA-002 · MUST | Policies name their role, have `WITH CHECK` on writes, never use `user_metadata`; `true` on a write needs a reason; MFA-style requirements in restrictive policies | SEC-AUTHZ-001, -004, -006 | — |
| 3 | SEC-SUPA-003 · MUST | Explicit least-privilege grants in migrations; expose only needed schemas; revoke default privileges or turn off auto-exposure in older projects; revoke PUBLIC EXECUTE where not intended | SEC-AUTHZ-003, -006 | — |
| 4 | SEC-SUPA-004 · MUST | Views in exposed schemas use `security_invoker = true`; no materialized views or foreign tables exposed without a reason; never expose `auth.users` | SEC-AUTHZ-006 | — |
| 5 | SEC-SUPA-005 · MUST | Invoker by default; each SECURITY DEFINER function in an inventory with a reason, fixed `search_path`, non-exposed schema unless it is an RPC, EXECUTE revoked in the same migration, caller checked in the body | SEC-AUTHZ-003, -006 | — |
| 6 | SEC-SUPA-006 · MUST | Every callable function in an exposed schema is a public endpoint: authorize the caller, validate input, no concatenated dynamic SQL | SEC-AUTHZ-001, -005; SEC-INPUT-002 | — |
| 7 | SEC-SUPA-007 · MUST | Only the publishable key client-side; secret / service-role keys never in browsers, apps, public env vars or source; rotate on leak; legacy-key migration in the debt register | SEC-SECRETS-001, -002; SEC-AUTHZ-003; CQ-DEBT-001 | Debt entry until the move to new keys is done |
| 8 | SEC-SUPA-008 · MUST | Admin (secret-key) clients only where needed, after authorizing the caller in code, scoped to the caller | SEC-AUTHZ-001, -005 | — |
| 9 | SEC-SUPA-009 · MUST | Each Edge Function states its auth mode and verifies the caller in code; `verify_jwt` alone is not enough; secrets from the environment; CORS from a listed set of origins | SEC-AUTHN-001; SEC-AUTHZ-001; SEC-SECRETS-001; SEC-BASE-003 | — |
| 10 | SEC-SUPA-010 · MUST | Private buckets unless public by design; `storage.objects` policies scoped to owner or path; no listing on public buckets; size and MIME limits; signed URLs for private content | SEC-INPUT-004; SEC-AUTHZ-006 | — |
| 11 | SEC-SUPA-011 · MUST | Security advisor on every database change and before audits; ERROR lints block merge unless fixed or waived; WARN triaged | SEC-AUTHZ-006; CQ-QUAL-006 | **ERROR blocks merge.** This is a rule for the project, separate from the KB's own check modes; say if you want SHOULD instead |
| 12 | SEC-SUPA-012 · MUST | Hosted security settings (SSL enforcement, network restrictions, exposed schemas, Auth rate limits, email confirmation, MFA, leaked-password protection, password length) recorded in `config.toml` or a dated record; otherwise UNVERIFIABLE, never PASS | SEC-ENV-002; SEC-AUTHN-002, -003; SEC-BASE-003 | From pilot 3: no hosted setting could be read |
| 13 | SEC-SUPA-013 · MUST | Storage objects backed up separately; backup plan names every bucket; restore test covers objects | SEC-BASE-004 | From pilot 3's confirmed finding (anonymized) |
| 14 | DB-SUPA-001 · MUST | State-changing functions that can run concurrently or be retried use locks, unique constraints with `ON CONFLICT`, version checks or transaction advisory locks; retriable ones take an idempotency key; exemptions listed | DB-ENG-002; BE-ENG-003 | From pilot 3's Medium finding (anonymized) |
| 15 | DB-SUPA-002 · MUST | Schema, grants, policies, functions and storage policies only through versioned migrations; drift diff empty or explained; expand and contract | REL-DEPLOY-005; DB-ENG-004 | — |
| 16 | QA-SUPA-001 · MUST | pgTAP tests in CI for each non-public exposed table and callable RPC: `anon`, owner, non-owner, and each distinguished role or claim; allowed and denied cases for reads and writes | QA-SEC-001; QA-STRAT-003; SEC-AUTHZ-004 | **MUST, not SHOULD**, and only for non-public data. Outside CI these tests start services, so they are dynamic tests (GOV-AUTH-001) |
| 17 | INF-SUPA-001 · MUST | Production on a PostgreSQL major still supported upstream; local stack on the same major; end-of-life date in the debt register; upgrade as a release with backup and rollback | SEC-SUPPLY-001; CQ-DEBT-001 | Upstream (postgresql.org) dates, because Supabase publishes none. No lead time set, as in K063 |

**Decision:** ☑ Approve all ☐ Approve with changes (list rule numbers) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all and commit").

## Other changes, made when the rules are approved

The catalog entry (K060 → written) and the concept disposition (C135 now mapped to rules, no longer deferred) are already in the draft, because the KB checks require them once the file exists.

| # | Change | Where |
|---|---|---|
| O1 | K100: CHK-RLS-ENABLED, CHK-SECDEF-INVENTORY and CHK-SERVICE-KEY-CLIENT move from deferred to report-only, to be implemented; new report-only **CHK-SUPA-ADVISORS** (runs `supabase db advisors --type security`, ERROR lints = findings). CHK-KB-CONCEPT-COVERAGE: its "once K060 is built and no concept is deferred" condition is now met, so it can become blocking | `kb/07-checks/check-catalog.md`, `consolidation-plan.md` §6.1 |
| O2 | K111: Supabase CLI, Splinter, pgTAP and basejump test helpers, with verified licences, as "Researched (K060)" | `kb/08-references/tooling-catalog.md` |
| O3 | Remove "K060 deferred" wording: K061, K041 (database engineering), K032 (security baseline), K034 SEC-AUTHZ-006 verification line, gap register profile backlog (moved to "done"), knowledge architecture, retention-check labels | those files |
| O4 | K071, K072, K073 already load matching profiles (D-47 A8), so no playbook change is needed: a Supabase project now gets K060 | — |

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 ("approve all and commit").

## Not in this profile

- **Next.js, Deno and the hosting provider** (the rest of pilot 3's stack): separate profiles, not scheduled.
- **Realtime, Queues, Vault, GraphQL-specific rules and branching:** not in the sources or the pilots. Lints 0019, 0026 and 0027 still run under SEC-SUPA-011.
- **Plan-specific features** (point-in-time recovery, leaked-password protection): rules ask for them to be recorded; a setting the plan lacks is NOT_APPLICABLE with that reason.
- **Your project's findings:** this profile gives the next audit something to check them against; it does not change them.
