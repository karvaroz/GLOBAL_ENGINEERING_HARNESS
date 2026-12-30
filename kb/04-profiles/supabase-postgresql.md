---
id: K060
title: Supabase / PostgreSQL Profile
layer: profile
domains: [SEC, DB, QA, INF]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K061, K032, K033, K034, K035, K036, K037, K041, K045, K055]
related: [K062, K063, K111, K026, K046, K065]
sources: [C135, D06 §6, D09 §2, D08 §4, discovery/pilot-3-report.md, supabase.com/docs, postgresql.org/docs, postgresql.org/support/versioning, decision-log D-127]
supersedes: []
---

# Supabase / PostgreSQL Profile

## Purpose

This profile applies when a project uses Supabase: its Postgres database is reachable through the Supabase Data API (REST, GraphQL and RPC), and it may use Supabase Auth, Storage and Edge Functions. It implements the universal security baseline (K032), authentication (K033), authorization (K034), input-handling (K035), secrets (K036), supply-chain (K037), database (K041), backend (K055) and testing (K045) standards for that platform, following the profile template (K061). Rules about plain PostgreSQL (views, SECURITY DEFINER functions, locking, supported versions) also apply to a Postgres database used without Supabase; rules that name a Supabase feature apply only where that feature is used.

A profile may only make rules stricter. It never relaxes a universal MUST (GOV-PROF-003).

The sources ask only to evaluate seven Supabase items: row-level security on every relevant exposed table, RLS policies and role boundaries, database functions and SECURITY DEFINER, Edge Function authentication, storage bucket policies, service-role key exposure, and database grants (D06 §6; D09 §2 "RLS policies and database functions", "storage policies"). SEC-AUTHZ-006 and SEC-SECRETS-002 already require assessing them. Pilot 3 added two needs: concurrency and idempotency guards on RPC functions, and row-level security probes. Everything else here is `origin: new`. Facts about Supabase and PostgreSQL were verified on 2026-11-18 against supabase.com/docs, the Supabase GitHub discussions and repositories, and postgresql.org.

## Implements

| Universal rule | Implemented or tightened by |
|---|---|
| SEC-AUTHZ-006 (database access controls: grants, RLS, policies, privileged functions) | SEC-SUPA-001 … SEC-SUPA-006, SEC-SUPA-011 |
| SEC-AUTHZ-001, SEC-AUTHZ-005 (server-side authorization per resource and operation; trace the real boundary) | SEC-SUPA-002, SEC-SUPA-006, SEC-SUPA-008, SEC-SUPA-009 |
| SEC-AUTHZ-003 (least privilege, including database roles and API keys) | SEC-SUPA-003, SEC-SUPA-005, SEC-SUPA-007 |
| SEC-SECRETS-001, SEC-SECRETS-002 (no secrets in source; privileged keys never reach clients) | SEC-SUPA-007, SEC-SUPA-009 |
| SEC-AUTHN-001 (every protected operation requires authentication) | SEC-SUPA-009 |
| SEC-INPUT-002 (injection) | SEC-SUPA-006 |
| SEC-INPUT-004 (file upload and download security) | SEC-SUPA-010 |
| SEC-BASE-003 (TLS, CORS) | SEC-SUPA-009, SEC-SUPA-012 |
| SEC-BASE-004 (backup and restore) | SEC-SUPA-013 |
| SEC-ENV-002, SEC-AUTHN-002, SEC-AUTHN-003 (configuration risks; brute force; authentication mechanisms) | SEC-SUPA-012 |
| DB-ENG-002, BE-ENG-003 (race conditions; retry only what is idempotent) | DB-SUPA-001 |
| REL-DEPLOY-005, DB-ENG-004 (compatible migrations; migrations through the project's tool) | DB-SUPA-002 |
| QA-SEC-001, QA-STRAT-003, SEC-AUTHZ-004 (security test cases; critical paths first; privilege escalation) | QA-SUPA-001 |
| SEC-SUPPLY-001, CQ-DEBT-001 (unmaintained components; debt register) | INF-SUPA-001, SEC-SUPA-007 |

## Profile sections (K061)

| Section | Content |
|---|---|
| Recommended architecture | Keep tables that clients must not reach in a schema that is not exposed through the Data API. Put privileged functions in a non-exposed schema too. Route operations that need the secret key through server code or an Edge Function, never through the client. Keep the schema, grants, policies and storage policies in migration files (DB-SUPA-002). |
| Layout and conventions | The table "Layout and conventions" below: defaults for new projects. An existing project keeps its own (CQ-CONV-001). |
| Coding standards | SQL in migrations schema-qualifies object names in privileged functions (SEC-SUPA-005). Application-language rules come from that language's profile. For API-ENG-005 (D-64), the migrations are the source of truth for the database contract: generate the application's database types with `supabase gen types` and add a CI step that regenerates them and fails on a difference (guidance, not a rule of this profile). |
| Security requirements | SEC-SUPA-001 … SEC-SUPA-013. |
| Testing strategy | QA-SUPA-001. Database tests run with `supabase test db` (pgTAP) against the local stack started by `supabase start`; they need the Supabase CLI and a container runtime, so they are dynamic tests in the sense of GOV-AUTH-001 and run only where approved. |
| Performance considerations | Guidance, not rules: in policies, call `auth.uid()` and `auth.jwt()` as `(select auth.uid())` so the value is computed once per statement; always name the role with `TO`; index the columns that policies filter on; avoid several permissive policies for the same role and action (advisor lints 0003 and 0006). Through the transaction pooler (Supavisor, port 6543) prepared statements, session settings, session advisory locks and LISTEN/NOTIFY do not work; use the session pooler or a direct connection for those. Measure before optimizing (K046). |
| Recommended tooling | The table below; licences verified 2026-11-18 and mirrored in K111. |
| Automated checks | CHK-RLS-ENABLED (SEC-SUPA-001), CHK-SECDEF-INVENTORY (SEC-SUPA-005), CHK-SERVICE-KEY-CLIENT (SEC-SUPA-007) and CHK-SUPA-ADVISORS (SEC-SUPA-011) run with `python -I kb/tools/check_supabase.py --root REPO [--advisors-json FILE] [--build-dir DIR]`; it reads the repository only. CHK-MIGRATION-REVERSIBLE (DB-SUPA-002, review item), CHK-TESTS-CRITICAL (QA-SUPA-001). All report-only (K100). |
| Compatibility requirements | INF-SUPA-001. PostgreSQL majors supported on 2026-11-18 (postgresql.org): 15 until 11 Nov 2027, 16 until 9 Nov 2028, 17 until 8 Nov 2029, 18 until 14 Nov 2030; 14 reached end of life on 12 Nov 2026. Supabase's hosted platform runs Postgres 17 (self-hosted default since 17 Jun 2026); it publishes no end date for its Postgres 15 projects. Legacy `anon` and `service_role` keys are being deprecated "by the end of 2026" (no exact date published). |

### Layout and conventions

Labels: **Fixed** = the technology requires it. **Official** = its documentation recommends it. **Proposed** = our choice; the documentation leaves it open. Sources were read on 2026-12-30.

The Supabase pages show no version or date.

| Topic | Default | Label |
|---|---|---|
| 1 Folders and files | `supabase/migrations/<timestamp>_<name>.sql`, created with `supabase migration new` ([migrations](https://supabase.com/docs/guides/deployment/database-migrations)); `supabase/functions/<name>/index.ts` ([functions](https://supabase.com/docs/guides/functions/quickstart)); `supabase/seed.sql` | Fixed by the tool |
| | Migration names in snake_case that say what changes, for example `add_orders_status` | Proposed; the examples in the documentation do this |
| 2 Naming | Table names in lower case with underscores ([tables](https://supabase.com/docs/guides/database/tables)) | Official |
| | Columns in the same style; tables in the plural; `<table>_<columns>_idx` for indexes. The project's own list is the DB-ENG-005 record | Proposed |
| 5 Layer boundaries | The schema, grants and policies change only through migrations; never directly in the remote database (same migrations page) | Official; DB-SUPA-002 |
| 10 Type safety | Database types are generated into one file, which nobody edits | Proposed; follows this profile's guidance for API-ENG-005 |
| 11 Tests | Database tests in `supabase/tests/database/`, as `name.test.sql`, run with `supabase test db` ([testing](https://supabase.com/docs/guides/database/testing)) | Official folder; the file name is Proposed |

Topics that a profile does not list get: "No default: the owner decides, or another profile covers it."

### Recommended tooling

| Capability | Tool | Licence (verified 2026-11-18) | Note |
|---|---|---|---|
| Local stack, migrations, tests, advisors | Supabase CLI | MIT | Latest release seen: v3.2.0. `supabase db advisors --type security` runs the security lints; `supabase db lint` is a different command (it runs `plpgsql_check` on function bodies). `--linked`, `--local` and `--db-url` are deprecated in v3 in favour of `--remote` |
| Security and performance lints | Splinter (the Supabase advisors' lint set) | PostgreSQL License | Also reachable through the dashboard advisors, the Management API and the Supabase MCP server (`get_advisors`) |
| Database unit tests | pgTAP | PostgreSQL License | Run with `supabase test db` from `supabase/tests/database/` |
| Test helpers for RLS | basejump `supabase_test_helpers` | MIT | Creates test users and switches the authenticated user (`tests.authenticate_as`). Last updated May 2024: check it still installs before relying on it |

All are free. The hosted settings in SEC-SUPA-012 and SEC-SUPA-013 depend on the Supabase plan (for example leaked-password protection and point-in-time recovery need a paid plan); a setting the plan does not offer is NOT_APPLICABLE with that reason (GOV-EVID-008).

## Rules

### SEC-SUPA-001 · MUST

Enable row-level security on every table in every schema exposed through the Data API, including tables added later. A table with RLS enabled and no policy denies all access through the Data API; that is acceptable when it is intended, and the intent is recorded. Never rely on a missing grant alone to protect a table in an exposed schema: grants change more easily than RLS is noticed missing.

- **Concepts:** C135
- **Sources:** D06§6; SEC-AUTHZ-006; supabase.com/docs/guides/database/postgres/row-level-security (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Catalog query (`pg_class.relrowsecurity`) for every table in the exposed schemas; advisor lints 0013 and 0007 report none; intended no-policy tables listed.
- **Enforceability:** E-DET
- **Checks:** CHK-RLS-ENABLED
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-002 · MUST

Write RLS policies that name their role (`TO authenticated`, `TO anon`), check the caller and the row on every action, and give INSERT and UPDATE policies a `WITH CHECK` expression. Never base an authorization decision on `user_metadata` (`raw_user_meta_data`), which users can edit; use `app_metadata` or a table the user cannot write. A policy whose expression is `true` for `anon` or `authenticated` on a write action needs a recorded reason. Requirements that apply to every row, such as multi-factor authentication (`(select auth.jwt()->>'aal') = 'aal2'`), go in a restrictive policy, because permissive policies combine with OR.

- **Concepts:** C135
- **Sources:** D06§6; SEC-AUTHZ-001; SEC-AUTHZ-004; SEC-AUTHZ-006; supabase.com/docs/guides/database/postgres/row-level-security; supabase.com/docs/guides/auth/auth-mfa; postgresql.org/docs/current/sql-createpolicy.html (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Policy review per exposed table (`pg_policies`); advisor lints 0015 and 0024 report none or each is triaged; QA-SUPA-001 tests.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SUPA-ADVISORS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-003 · MUST

Grant table, view, sequence and function privileges to `anon` and `authenticated` explicitly and only as far as the feature needs, in migrations. Expose only the schemas clients need. In a project that still grants privileges on new objects by default, revoke those default privileges (`alter default privileges … revoke`) or switch off automatic exposure of new tables, and record which one applies. Functions are executable by PUBLIC by default in PostgreSQL: revoke that where it is not intended.

- **Concepts:** C134, C135
- **Sources:** D06§6; SEC-AUTHZ-003; SEC-AUTHZ-006; supabase.com/docs/guides/api/securing-your-api; github.com/orgs/supabase/discussions/45329; postgresql.org/docs/current/sql-createfunction.html (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Grants per role from the catalog (`information_schema.role_table_grants`, `routine_privileges`) compared with the migrations; default privileges (`pg_default_acl`); exposed-schema list.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SUPA-ADVISORS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack). Supabase stopped exposing new `public` tables automatically: opt-in from 28 Apr 2026, default for new projects from 30 May 2026, applied to existing projects on 30 Oct 2026. Existing tables kept their grants, so older projects still need the review.

### SEC-SUPA-004 · MUST

A view in an exposed schema is created with `security_invoker = true` (PostgreSQL 15 and later), so the caller's RLS applies, or it is moved out of the exposed schemas. Materialized views and foreign tables cannot enforce RLS: keep them out of exposed schemas, or document why their contents are public. Never expose `auth.users` through a view.

- **Concepts:** C135
- **Sources:** D06§6; SEC-AUTHZ-006; postgresql.org/docs/current/sql-createview.html; supabase.com/docs/guides/database/database-advisors (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Advisor lints 0002, 0010, 0016 and 0017 report none or each is triaged; catalog query of view options.
- **Enforceability:** E-DET
- **Checks:** CHK-SUPA-ADVISORS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-005 · MUST

Use SECURITY INVOKER functions by default. A SECURITY DEFINER function needs a reason recorded in the function inventory, and it:
- sets `search_path` (to `''`, with every object schema-qualified, or to trusted schemas only with `pg_temp` last);
- lives in a schema that is not exposed through the Data API, unless it is meant to be called as RPC;
- has EXECUTE revoked from PUBLIC and `anon` (and from `authenticated` when users need not call it) in the same migration that creates it;
- checks the caller's identity and rights inside its body, because it runs with its owner's privileges and bypasses RLS.

- **Concepts:** C134, C135
- **Sources:** D06§6; SEC-AUTHZ-003; SEC-AUTHZ-006; postgresql.org/docs/current/sql-createfunction.html (Writing SECURITY DEFINER Functions Safely); supabase.com/docs/guides/database/functions (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Inventory of `pg_proc` where `prosecdef`, each with its reason, `proconfig` search_path, schema and EXECUTE grants; advisor lints 0011, 0028 and 0029.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SECDEF-INVENTORY, CHK-SUPA-ADVISORS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-006 · MUST

Treat every function that `anon` or `authenticated` can execute in an exposed schema as a public API endpoint (RPC). It authorizes the caller for the specific resource and operation, as an endpoint would (SEC-AUTHZ-001), and validates its inputs. It never builds SQL from its input with string concatenation; dynamic SQL uses `format()` with `%I` and `%L` or bound parameters (`EXECUTE … USING`), and identifiers come from an allow-list.

- **Concepts:** C135
- **Sources:** D09§2; SEC-AUTHZ-001; SEC-AUTHZ-005; SEC-INPUT-002; supabase.com/docs/guides/database/database-advisors (lints 0031, 0032) (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** RPC inventory (executable functions in exposed schemas) with the authorization check each performs; advisor lints 0031 and 0032; QA-SUPA-001 tests.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SUPA-ADVISORS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-007 · MUST

Only the publishable key (`sb_publishable_…`, or the legacy `anon` key) may appear in client code, mobile apps or public environment variables (for example names prefixed `NEXT_PUBLIC_` or `VITE_`). The secret key (`sb_secret_…`) and the legacy `service_role` key stay in server-side secret storage, never in a browser (even on localhost), a shipped app or source control. Rotate a key that leaked. Record the move from the legacy JWT-based keys to publishable and secret keys in the debt register until it is done.

- **Concepts:** C125, C135
- **Sources:** D06§6; SEC-SECRETS-001; SEC-SECRETS-002; SEC-AUTHZ-003; CQ-DEBT-001; supabase.com/docs/guides/api/api-keys (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Search of client source, build output and public env-var names for secret and service-role keys; secret scanning (CHK-SECRETS-TREE, CHK-SECRETS-HISTORY); debt-register entry.
- **Enforceability:** E-DET
- **Checks:** CHK-SERVICE-KEY-CLIENT
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack). Supabase rejects a secret key sent with a browser User-Agent (HTTP 401), which limits but does not remove the risk.

### SEC-SUPA-008 · MUST

Server code that uses the secret key (an admin client) bypasses RLS. Use it only for an operation that needs it, authenticate and authorize the caller in code before using it, and scope each query to the caller (for example by the caller's user ID). Use a client carrying the user's access token for everything else, so that RLS applies.

- **Concepts:** C135
- **Sources:** D06§6; SEC-AUTHZ-001; SEC-AUTHZ-005; supabase.com/docs/guides/api/api-keys; supabase.com/docs/guides/functions/auth (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Inventory of server code paths that create a secret-key client, each with its authorization check and caller scoping.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-009 · MUST

Each Edge Function states how it authenticates its caller: a user's access token, the secret key, a webhook signature, or none (public, with a recorded reason). The platform's `verify_jwt` check is not enough on its own: it does not authenticate a caller that sends only a publishable or secret key. So the function verifies the caller in code (for example with `@supabase/server` or by verifying the token's claims), and a function set to `verify_jwt = false` must do so. Read secrets from the function's environment (`supabase secrets set`), never from its source. Allow cross-origin requests only from the origins listed in the function's CORS configuration (SEC-BASE-003).

- **Concepts:** C135
- **Sources:** D06§6; SEC-AUTHN-001; SEC-AUTHZ-001; SEC-SECRETS-001; SEC-BASE-003; supabase.com/docs/guides/functions/auth; supabase.com/docs/guides/functions/function-configuration; supabase.com/docs/guides/api/api-keys (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Per-function table: auth mode, `verify_jwt` setting in `config.toml`, the in-code check, CORS origins, secrets read from the environment.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-010 · MUST

Storage buckets are private unless their content is public by design, and the reason is recorded. Access to objects is controlled by RLS policies on `storage.objects` that scope each action to the bucket and to the owner or path (for example with `storage.foldername()`); uploads need an INSERT policy, upserts also SELECT and UPDATE. A public bucket does not allow listing. Each bucket sets a file size limit and an allow-list of MIME types. Private content is shared through signed URLs with an expiry suited to the use.

- **Concepts:** C135
- **Sources:** D06§6; D09§2; SEC-INPUT-004; SEC-AUTHZ-006; supabase.com/docs/guides/storage/buckets/fundamentals; supabase.com/docs/guides/storage/security/access-control; supabase.com/docs/guides/storage/uploads/file-limits (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Bucket inventory (public flag, size limit, MIME types) from migrations or the Storage API; `storage.objects` policies; advisor lint 0025.
- **Enforceability:** E-TOOL
- **Checks:** CHK-SUPA-ADVISORS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-011 · MUST

Run the security advisor (`supabase db advisors --type security`, or the same lints through the dashboard, Management API or MCP server) for every change to the database schema, grants, policies or functions, against the local stack or a non-production branch, and before an audit. An ERROR-level lint blocks the merge unless it is fixed or waived (K015). WARN-level lints are triaged and recorded.

- **Concepts:** C135
- **Sources:** D06§6; SEC-AUTHZ-006; CQ-QUAL-006; supabase.com/docs/guides/database/database-advisors (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Advisor output stored as a run (K016) per change and per audit; triage of each WARN.
- **Enforceability:** E-DET
- **Checks:** CHK-SUPA-ADVISORS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### SEC-SUPA-012 · MUST

Record the hosted security settings in the repository: in `supabase/config.toml` where the CLI manages them, otherwise in a dated settings record taken from the dashboard or the Management API. They are: SSL enforcement for database connections (on), network restrictions, the exposed schemas, Auth rate limits, email confirmation, multi-factor authentication for privileged operations, leaked-password protection and minimum password length. An assessment that cannot read a setting from the repository or a dated record marks it UNVERIFIABLE (K013), never PASS.

- **Concepts:** C135
- **Sources:** SEC-ENV-002; SEC-AUTHN-002; SEC-AUTHN-003; SEC-BASE-003; discovery/pilot-3-report.md; supabase.com/docs/guides/platform/ssl-enforcement; supabase.com/docs/guides/platform/network-restrictions; supabase.com/docs/guides/auth/rate-limits; supabase.com/docs/guides/auth/password-security (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** `config.toml` and the dated settings record cover each listed setting; assessment entries for hosted settings without evidence are UNVERIFIABLE.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack). Pilot 3 could not read any hosted setting, so every hosted claim was likely or unverifiable.

### SEC-SUPA-013 · MUST

Back up Storage objects separately from the database: Supabase database backups do not include files stored through the Storage API, only their metadata. The backup plan names each bucket and its backup method, or records why a bucket needs none, and the restore test (SEC-BASE-004) covers both the database and the objects.

- **Concepts:** —
- **Sources:** SEC-BASE-004; discovery/pilot-3-report.md; supabase.com/docs/guides/platform/backups (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Backup plan lists every bucket; restore-test record covers objects.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack). Pilot 3 found storage buckets missing from a project's backups (anonymized).

### DB-SUPA-001 · MUST

A database function that changes state and can be called concurrently or retried protects its invariants inside the transaction: with row locks (`SELECT … FOR UPDATE`), a unique constraint used with `INSERT … ON CONFLICT`, an expected-version check, or a transaction-level advisory lock (`pg_advisory_xact_lock`). A function a client may retry takes an idempotency key that a unique constraint enforces. Under the default READ COMMITTED isolation, a read followed by a separate write is not safe on its own. A function exempted from the project's guard convention is listed with its reason.

- **Concepts:** —
- **Sources:** DB-ENG-002; BE-ENG-003; discovery/pilot-3-report.md; postgresql.org/docs/current/explicit-locking.html; postgresql.org/docs/current/transaction-iso.html; postgresql.org/docs/current/sql-insert.html (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** RPC inventory marks each state-changing function's guard or exemption; concurrency tests where the project has them.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack). Pilot 3 found RPCs exempted from a project's idempotency and expected-version convention (anonymized).

### DB-SUPA-002 · MUST

Change the schema, grants, RLS policies, functions and storage policies only through migration files under version control (`supabase/migrations`), applied by the CLI or CI; never by editing a production database by hand. Check for drift: a schema diff of the deployed database against the migrations is empty, or each difference is explained. Migrations follow expand and contract (REL-DEPLOY-005).

- **Concepts:** —
- **Sources:** REL-DEPLOY-005; DB-ENG-004; SEC-AUTHZ-006; supabase.com/docs/guides/deployment/database-migrations (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Migration history (`supabase migration list`); drift diff output stored as a run; review of each migration.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-MIGRATION-REVERSIBLE
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).

### QA-SUPA-001 · MUST

Test row-level security and RPC authorization with database tests (pgTAP through `supabase test db`), run in CI. For each exposed table holding non-public data, and each RPC callable by `anon` or `authenticated`, cover at least: `anon`; an authenticated user who owns the row; an authenticated user who does not; and each role or claim the policies distinguish (for example `aal2`). Assert both the allowed and the denied cases, for reads and for each write action.

- **Concepts:** C135
- **Sources:** QA-SEC-001; QA-STRAT-003; SEC-AUTHZ-004; discovery/pilot-3-report.md; supabase.com/docs/guides/database/testing; supabase.com/docs/guides/local-development/testing/pgtap-extended (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Test files under `supabase/tests/database/`; CI step; a coverage list of tables and RPCs against the exposed inventory.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-TESTS-CRITICAL
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack). These tests start the local stack, so outside CI they are dynamic tests (GOV-AUTH-001).

### INF-SUPA-001 · MUST

Run production on a PostgreSQL major version that the PostgreSQL project still supports (postgresql.org versioning policy), and keep the local stack on the same major (`major_version` in `supabase/config.toml`). Record the version's end-of-life date in the debt register (CQ-DEBT-001) with an upgrade task; the project sets the lead time. An upgrade is planned as a release with a backup and a rollback path (K026).

- **Concepts:** —
- **Sources:** SEC-SUPPLY-001; CQ-DEBT-001; postgresql.org/support/versioning; supabase.com/docs/guides/platform/upgrading (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Production version (`select version()` or the dashboard) and `config.toml`; debt-register entry.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-50, Supabase profile approval pack).
