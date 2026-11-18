# Next.js Profile — Approval Pack

**Prepared:** 2026-11-18 · **Input:** `starter-kit-pack.md` item 12 (scope, D-65); gap register profile backlog row 1; official Next.js pages checked 2026-11-18 · **Draft:** §3, to become `kb/04-profiles/nextjs.md` (K065) · **Decision ID if approved:** D-66 · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-18 (decision-log D-66) and applied

This is the fifth technology profile. D-65 approved its scope and reserved K065; this pack changes nothing under `kb/`. Your prompts ask for coding conventions per stack (D06 §5) and recorded frontend architecture decisions (D10 §2), and pilot 3's Next.js stack had no profile (pilot-3-report.md §5 item 8). None of them says how to do this in Next.js, so all 15 rules are `origin: new` and `draft`. Each rule names the universal rules it implements and does not repeat them (CHK-KB-NO-RESTATE); none relaxes one (GOV-PROF-003). In Sources, "E*n*" stands for the official URL in §2 and is written out in full when the rules move to K065.

## 1. Scope

**In:** Next.js 16 (Active LTS), App Router, TypeScript, any host: server/client boundary, Route Handlers and Server Actions, `NEXT_PUBLIC_` variables, `proxy.ts`, caching, headers and CSP, raw HTML, images and redirects, supported versions, source maps, `tsc` and ESLint (GAP-CODE for TypeScript), testing.

**Out:**
- **Hosting:** K064. K065 says where Next.js puts a value; K064 says how Vercel stores it, gates production and serves headers.
- **Data:** K060. SEC-SUPA-007 stays the home of which Supabase key may reach the browser.
- **CI:** K062. **Design artifacts** (the API contract listing every handler and action): K083 and API-ENG-001…005.
- **Pages Router:** not covered (O1). **Deno:** its own backlog profile.

## 2. Evidence (every row checked 2026-11-18)

| # | Fact | Source |
|---|---|---|
| E1 | Next.js 16 released 21 Oct 2025; latest stable 16.4.6, MIT, `node >=20.9.0`; TypeScript ≥ 5.1 | nextjs.org/blog/next-16; registry.npmjs.org/next |
| E2 | 16.x Active LTS; 15.x Maintenance LTS with security releases through 31 Jan 2027 | nextjs.org/support-policy |
| E3 | Cache Components will be the default in Next.js 17; `create-next-app` enables them since 16.4 (6 Oct 2026) | nextjs.org/blog/next-16-4 |
| E4 | `proxy.ts` replaces the deprecated `middleware.ts`; Node.js runtime by default. Server Functions are POSTs to their route, so an excluded matcher path skips them: "Always verify authentication and authorization inside each Server Function rather than relying on Proxy alone" | nextjs.org/docs/app/api-reference/file-conventions/proxy |
| E5 | CVE-2025-29927 (GHSA-f82v-jwr5-mffw), middleware authorization bypass, Critical 9.1, 21 Mar 2025; fixed in 12.3.5, 13.5.9, 14.2.25, 15.2.3; workaround: block external `x-middleware-subrequest` | github.com/vercel/next.js/security/advisories/GHSA-f82v-jwr5-mffw |
| E6 | CVE-2025-66478 (upstream CVE-2025-55182), CVSS 10.0 RCE in App Router 15.x and 16.x; fixed in 15.0.5 … 15.5.7 and 16.0.7; no workaround; rotate secrets if unpatched and online on 4 Dec 2025 | nextjs.org/blog/CVE-2025-66478 |
| E7 | Monthly security releases since July 2026. 3 Nov 2026 (16.4.5 / 15.5.29): three cross-user or cross-tenant `use cache` disclosures (GHSA-mfr8-8qww-v76h High; GHSA-vc7v-qv4w-wrv8; GHSA-rhh4-g77r-r9qj), an SVG bypass in Image Optimization, cookie exposure in Edge routes | nextjs.org/blog/security; nextjs.org/blog/november-2026-security-release |
| E8 | Server Components by default; `"use client"` "at the top of the file, above your imports" pulls all imports into the client bundle; unprefixed variables become empty strings on the client; `server-only` gives a build-time error in client code; `client-only` is its counterpart | nextjs.org/docs/app/getting-started/server-and-client-components |
| E9 | Data Access Layer recommended for new projects (server-only, authorizes, minimal DTOs; only it reads `process.env`); a Server Action "is reachable via a direct POST request"; a page check "does not extend to the Server Actions defined within it"; return values go to the client; closure encryption is not to be relied on alone; `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` for multi-instance self-hosting | nextjs.org/docs/app/guides/data-security |
| E10 | Server Actions: POST only, `Origin` compared with `x-forwarded-host`/`host`; "Requests without an `Origin` header bypass this comparison"; `allowedOrigins` (experimental) supports `*` and `**`; `bodySizeLimit` 1 MB | nextjs.org/docs/app/api-reference/config/next-config-js/serverActions |
| E11 | Route Handlers: seven methods, not cached by default, `GET` prerendered under Cache Components when it reads no runtime data; no built-in origin or CSRF check is documented | nextjs.org/docs/app/getting-started/route-handlers |
| E12 | `NEXT_PUBLIC_` values are inlined at build time and frozen for that build; dynamic lookups are not inlined; `.env` files "you almost never want to commit"; `register` runs at server startup; no built-in validation | nextjs.org/docs/app/guides/environment-variables |
| E13 | `use cache` cannot read `cookies()`, `headers()`, `searchParams`; arguments and closures form the key; default handler in-memory, persistent when self-hosted; `remote` is shared; `private` is not stored in a server cache across production requests | nextjs.org/docs/app/api-reference/directives/use-cache; …/use-cache-private |
| E14 | CSP nonces from Proxy need dynamic rendering and are incompatible with PPR; no-nonce CSP in `next.config` `headers()`; `'unsafe-eval'` only in development; SRI is experimental | nextjs.org/docs/app/guides/content-security-policy |
| E15 | "Only use `dangerouslySetInnerHTML` with trusted and sanitized data"; `react/no-danger` exists, not in the recommended set | react.dev/reference/react-dom/components/common; github.com/jsx-eslint/eslint-plugin-react |
| E16 | `remotePatterns` with an omitted field implies `**` ("not recommended"); redirects from allowed sources are not re-validated; `images.domains` deprecated; `dangerouslyAllowSVG` and `dangerouslyAllowLocalIP` off by default; `maximumRedirects` 3 since 16 | nextjs.org/docs/app/api-reference/components/image; nextjs.org/blog/next-16 |
| E17 | `redirect()` "accepts absolute URLs"; the page says nothing about open redirects | nextjs.org/docs/app/api-reference/functions/redirect |
| E18 | `productionBrowserSourceMaps` off by default "to prevent you leaking your source"; when on, the maps are served | nextjs.org/docs/app/api-reference/config/next-config-js/productionBrowserSourceMaps |
| E19 | `next build` fails on type errors unless `ignoreBuildErrors`; `next typegen && tsc --noEmit` for CI; `next-env.d.ts` in `.gitignore`; `create-next-app` TypeScript templates set `"strict": true` | nextjs.org/docs/app/api-reference/config/typescript; nextjs.org/docs/app/api-reference/cli/next; github.com/vercel/next.js `packages/create-next-app/templates/app/ts/tsconfig.json` |
| E20 | `next lint` removed in 16; `next build` no longer lints; `eslint-config-next` (MIT, 16.4.6) flat configs `core-web-vitals` and `typescript`, ESLint 9 and 10; TypeScript 7 needs the TypeScript 6 API aliased for linting | nextjs.org/docs/app/api-reference/config/eslint |
| E21 | Vitest does not support async Server Components (use E2E); Playwright against the production build is recommended | nextjs.org/docs/app/guides/testing/vitest; …/testing/playwright |
| E22 | Telemetry off with `next telemetry disable` or `NEXT_TELEMETRY_DISABLED=1` | nextjs.org/telemetry |
| E23 | Licences: `server-only`, `client-only`, Vitest, ESLint, Prettier MIT; Playwright, TypeScript, `eslint-plugin-security` Apache-2.0 | registry.npmjs.org |

**Not verified** (no MUST depends on them): that browsers default cookies to `SameSite=Lax`; whether Vercel deployments were exposed to CVE-2025-29927 or keep `use cache` output at runtime; the Next.js 17 release date; the December 2025 follow-up RSC advisories.

## 3. Draft rules

### FE-NEXT-001 · MUST

Every module that reads an unprefixed variable, holds a credential, creates a database or admin client, or belongs to the data access layer starts with `import 'server-only'`; no `"use client"` file imports it, directly or indirectly. `"use client"` stands at the top of the file that needs state, effects or browser APIs, no higher. Props from Server to Client Components carry only rendered fields, never a raw record or session object.

- **Concepts:** C132, C125 · **Sources:** FE-ENG-002; SEC-SECRETS-002; SEC-CLIENT-001; D10§2; decision-log D-65; E8; E9 · **Origin:** new · **Status:** draft
- **Verification:** List of `server-only` modules; client import graph reaches none; review of Client Component prop types.
- **Enforceability:** E-TOOL · **Checks:** CHK-BUILD, CHK-NEXT-SERVER-BOUNDARY

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### FE-NEXT-002 · SHOULD

Use one data-fetching approach and record it under FE-ENG-002: in a new project a `server-only` data access layer that authorizes, returns minimal DTOs and alone reads secret variables; in an existing one, the approach found. The same decisions record whether Cache Components is on and the CSP strategy (SEC-NEXT-007).

- **Concepts:** C023 · **Sources:** FE-ENG-002; ARC-ADR-001; E3; E9 · **Origin:** new · **Status:** draft
- **Verification:** Decisions index entries for data fetching, Cache Components and CSP.
- **Enforceability:** E-STRUCT · **Checks:** —

☑ Approve ☐ Approve as MUST ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### FE-NEXT-003 · MUST

For CQ-QUAL-002: `tsconfig.json` keeps `"strict": true`; `typescript.ignoreBuildErrors` is never `true`; CI runs `next typegen` then `tsc --noEmit`, and the ESLint CLI with `eslint-config-next/core-web-vitals` and `eslint-config-next/typescript` (flat config), because `next build` no longer lints; `next-env.d.ts` is untracked. Relaxing a strict option or recommended rule, and each `any`, `@ts-ignore` or lint disable, follows GOV-EXC-002.

- **Concepts:** C091, C093 · **Sources:** D06§5; CQ-QUAL-002; CQ-QUAL-005; GOV-EXC-002; missing-coverage.md GAP-CODE; E19; E20 · **Origin:** new · **Status:** draft
- **Verification:** `tsconfig.json`, `next.config.*`, `eslint.config.*`, CI workflow; suppression inventory.
- **Enforceability:** E-DET · **Checks:** CHK-LINT-FORMAT-TYPES, CHK-SUPPRESSION-WAIVER, CHK-NEXT-CONFIG
- **Note:** Brought into an existing project gradually (CQ-QUAL-005). Prettier stays guidance (O7).

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-001 · MUST

Every exported Route Handler method and every exported `"use server"` function is a public endpoint. Each one, in its body or through a data-access call it makes first, authenticates the caller, authorizes the specific resource and operation, parses its input with the schema from the API-ENG-005 source of truth, and returns only what the client needs. A check in a page, layout or `proxy.ts` does not count. Each appears in the API contract (K083).

- **Concepts:** C116, C117, C120, C161 · **Sources:** SEC-AUTHN-001; SEC-AUTHZ-001; SEC-AUTHZ-002; SEC-AUTHZ-005; SEC-INPUT-001; API-ENG-005; E4; E9 · **Origin:** new · **Status:** draft
- **Verification:** Handler and action inventory against the API contract; per entry the auth call, authorization check and schema parse; QA-NEXT-001 tests.
- **Enforceability:** E-JUDG · **Checks:** CHK-NEXT-ENDPOINTS, CHK-TESTS-CRITICAL

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-002 · MUST

Server Actions reject a mismatched `Origin`, but a request with no `Origin` skips the check, so session cookies set `SameSite` explicitly. `allowedOrigins` lists only hosts the project controls, each with a reason; `**` needs a recorded reason. Route Handlers have no built-in check: a state-changing handler that relies on cookies verifies `Origin` or a CSRF token (SEC-SESS-002). No GET handler or render changes state. `bodySizeLimit` is raised only with a reason. A multi-instance `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` is a secret.

- **Concepts:** C119 · **Sources:** SEC-SESS-002; SEC-ABUSE-001; SEC-SECRETS-001; E9; E10; E11 · **Origin:** new · **Status:** draft
- **Verification:** `next.config.*`; cookie attributes; origin or token check in state-changing handlers; cross-origin test.
- **Enforceability:** E-STRUCT · **Checks:** CHK-NEXT-CONFIG

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-003 · MUST

A `NEXT_PUBLIC_` value is inlined into the browser bundle at `next build` and fixed for that build. It never holds a secret, a privileged key or a value that must differ between environments served by one build. No secret is written into a tracked `.env`, `.env.development`, `.env.production` or `.env.test`. This adds the build-time rule to SEC-VERCEL-001 and SEC-SUPA-007 without changing them.

- **Concepts:** C125, C146 · **Sources:** SEC-SECRETS-001; SEC-SECRETS-002; SEC-ENV-001; SEC-VERCEL-001; SEC-SUPA-007; E12 · **Origin:** new · **Status:** draft
- **Verification:** `NEXT_PUBLIC_` names with purpose; tracked env files hold no secrets; each environment builds with its own public values.
- **Enforceability:** E-TOOL · **Checks:** CHK-VERCEL-PUBLIC-ENV, CHK-SERVICE-KEY-CLIENT, CHK-SECRETS-TREE, CHK-SECRETS-HISTORY

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-004 · SHOULD

A `server-only` module validates every required server variable against a schema at startup (for example from `register` in `instrumentation.ts`) and fails on a missing or malformed one, naming the variable, never its value (SEC-LOG-001). Public variables are validated at build.

- **Concepts:** C146 · **Sources:** SEC-ENV-002; SEC-LOG-001; E12 · **Origin:** new · **Status:** draft
- **Verification:** The module and its call site; a start with a missing variable fails.
- **Enforceability:** E-STRUCT · **Checks:** —

☑ Approve ☐ Approve as MUST ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-005 · MUST

`proxy.ts` (`middleware.ts` before 16) is never the only authentication or authorization layer: SEC-NEXT-001 still applies, and pages check access where they load data. A matcher change is reviewed for what it stops covering, Server Functions included. A remaining `middleware.ts` (Edge runtime) is recorded as debt.

- **Concepts:** C117, C118 · **Sources:** SEC-AUTHZ-001; SEC-AUTHZ-005; CQ-DEBT-001; E4; E5 · **Origin:** new · **Status:** draft
- **Verification:** For each protected route, the check that still denies access with `proxy.ts` removed.
- **Enforceability:** E-JUDG · **Checks:** CHK-NEXT-ENDPOINTS
- **Note:** CVE-2025-29927 let a crafted header skip middleware on 11.1.4–15.2.2 (E5).

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-006 · MUST

No shared cache (`use cache`, `use cache: remote`, `unstable_cache`, the `fetch` cache, static or prerendered Route Handlers, CDN `Cache-Control`) holds data or UI that depends on the user, session, tenant or authorization outcome. Such data renders at request time or uses `use cache: private`. Every `use cache` scope sets `cacheLife`. An exception needs a waiver (K015) naming the key and showing authorization runs outside the cached function.

- **Concepts:** C133, C118 · **Sources:** SEC-BASE-005; SEC-AUTHZ-004; E7; E13 · **Origin:** new · **Status:** draft
- **Verification:** Cache-scope inventory with contents; a two-user test (QA-NEXT-001).
- **Enforceability:** E-JUDG · **Checks:** —
- **Note:** Stricter than the docs, which pass a session ID into `use cache`; the 3 Nov 2026 release fixed three disclosures in that pattern (O5).

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-007 · MUST

Headers are set in `next.config` `headers()` or `proxy.ts` (this is SEC-VERCEL-004's "framework's configuration") and include a Content-Security-Policy. The FE-ENG-002 decisions record its strategy: nonces from `proxy.ts` (dynamic rendering, no PPR), no nonces with `'unsafe-inline'` accepted on record, or SRI marked experimental. `'unsafe-eval'` only in development.

- **Concepts:** C124 · **Sources:** SEC-BASE-003; SEC-VERCEL-004; E14 · **Origin:** new · **Status:** draft
- **Verification:** Header configuration; response headers of an authorized deployment (GOV-AUTH-003).
- **Enforceability:** E-TOOL · **Checks:** CHK-SEC-HEADERS, CHK-NEXT-CONFIG

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-008 · MUST

`dangerouslySetInnerHTML` receives only constant markup or markup passed through a maintained sanitizer at the point of use. ESLint sets `react/no-danger` to error; each allowed use carries a disable under GOV-EXC-002 naming the sanitizer or source.

- **Concepts:** C120, C132 · **Sources:** SEC-INPUT-001; SEC-INPUT-002; SEC-CLIENT-001; E15 · **Origin:** new · **Status:** draft
- **Verification:** Lint result and suppression list.
- **Enforceability:** E-DET · **Checks:** CHK-LINT-FORMAT-TYPES, CHK-SUPPRESSION-WAIVER

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-009 · MUST

Each `images.remotePatterns` entry states `protocol`, `hostname` and `pathname` (and `search` where fixed); `images.domains` is not used; `dangerouslyAllowSVG`, `dangerouslyAllowLocalIP` and a raised `maximumRedirects` need a recorded reason. A redirect target taken from input (`redirect()`, `NextResponse.redirect`, `returnTo`-style parameters) is a relative path or a listed host, or falls back to a fixed path.

- **Concepts:** C121, C120 · **Sources:** SEC-INPUT-001; SEC-INPUT-003; E16; E17 · **Origin:** new · **Status:** draft
- **Verification:** Images section of `next.config.*`; each redirect call that takes input.
- **Enforceability:** E-STRUCT · **Checks:** CHK-NEXT-CONFIG, CHK-SAST-NEW

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-010 · MUST

The installed Next.js major is in Active or Maintenance LTS (on 2026-11-18: 16.x; 15.x until 31 Jan 2027). Next.js security releases are applied within the SEC-SUPPLY-009 deadlines; when an advisory says to rotate secrets, they are rotated after the patched deploy. `next`, `react` and `react-dom` are locked (SEC-SUPPLY-005).

- **Concepts:** C131 · **Sources:** SEC-SUPPLY-001; SEC-SUPPLY-005; SEC-SUPPLY-009; E2; E6; E7 · **Origin:** new · **Status:** draft
- **Verification:** Installed version against the support policy and advisories; update record.
- **Enforceability:** E-TOOL · **Checks:** CHK-DEPS-VULN, CHK-LOCKFILE

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### SEC-NEXT-011 · MUST

`productionBrowserSourceMaps` stays off, since Next.js would serve the maps publicly; turning it on is a recorded FE-ENG-002 decision. Maps for an error tracker are uploaded at build and not served.

- **Concepts:** C073 · **Sources:** SEC-BASE-015; decision-log D-65; E18 · **Origin:** new · **Status:** draft
- **Verification:** `next.config.*`; no `.map` served by an authorized deployment.
- **Enforceability:** E-DET · **Checks:** CHK-NEXT-CONFIG

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

### QA-NEXT-001 · MUST

Unit tests (Vitest, or the existing runner per QA-STRAT-001) cover the data access layer and each Server Action and Route Handler, calling actions as functions and handlers with a `Request`, with the session supplied by the test rather than the check mocked away (QA-STRAT-005). Per action and handler: no session, another user's resource, invalid input, and for state-changing handlers a cross-origin request. Async Server Components and journeys run in Playwright against `next build` and `next start`, never production (QA-STRAT-006). SEC-NEXT-006 gets a two-user test.

- **Concepts:** C190, C200 · **Sources:** QA-STRAT-001; QA-STRAT-003; QA-STRAT-005; QA-STRAT-006; QA-SEC-001; QA-JRN-001; E21 · **Origin:** new · **Status:** draft
- **Verification:** K092 test cases per action and handler; E2E config starts the production build.
- **Enforceability:** E-STRUCT · **Checks:** CHK-TESTS-CRITICAL, CHK-TEST-CLAIM-BACKED

☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

**Totals:** 15 rules, 13 MUST and 2 SHOULD. **Profile sections that are not rules:** Node.js ≥ 20.9.0 (Node 26, 24 and 22 on Vercel, D-65); TypeScript ≥ 5.1, TypeScript 7 with the TypeScript 6 alias for linting; `NEXT_TELEMETRY_DISABLED=1` in CI (E22); performance guidance under K046; tool licences from E23 for K111.

## 4. Options for the owner

| # | Question | Options | Recommendation |
|---|---|---|---|
| O1 | Pages Router | a: App Router only; a Pages Router project records "no profile coverage" as a gap. b: add rules now | **a.** No pilot or starter uses it; SEC-NEXT-003, -009, -010, -011 apply to both routers anyway |
| O2 | Check for secrets in `NEXT_PUBLIC_` | a: no new check; CHK-VERCEL-PUBLIC-ENV and CHK-SERVICE-KEY-CLIENT cite SEC-NEXT-003, CHK-NEXT-SERVER-BOUNDARY covers client reads of unprefixed variables. b: new CHK-NEXT-PUBLIC-ENV | **a.** The Vercel check already scans `NEXT_PUBLIC_` names |
| O3 | ESLint plugins | a: `eslint-config-next` (`core-web-vitals` + `typescript`) plus `react/no-danger`. b: also `eslint-plugin-security` | **a.** Semgrep covers SAST (CHK-SAST-NEW); less overlap |
| O4 | Startup env validation | a: SHOULD. b: MUST | **a.** No source asks for it; Next.js has no built-in mechanism |
| O5 | Per-user data in shared caches | a: never, waiver only. b: allowed with the user ID in the key, as the docs show | **a.** Three advisories on 3 Nov 2026 broke b's guarantee |
| O6 | CSP | a: MUST with recorded strategy. b: SHOULD | **a.** Turns SEC-BASE-003's "assess" into a decision without fixing values |
| O7 | Prettier | a: guidance. b: rule | **a.** It changes no outcome; CHK-LINT-FORMAT-TYPES runs whatever formatter exists |

**Decision:** ☑ Approve all recommendations ☐ Approve with changes (list) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-66, "approve all recommended").

## 5. Version effects when approved

| Artifact | Change | Version |
|---|---|---|
| K065 `kb/04-profiles/nextjs.md` | New; `domains: [FE, SEC, QA]`, `depends_on: [K061, K042, K040, K031, K032, K033, K034, K035, K036, K037, K045]`, `related: [K064, K060, K083, K062, K111, K100]`; rule Notes "Approved by … (D-66, Next.js profile approval pack)"; catalog entry (80 documents) | 1.0.0 approved |
| K042 | FE-ENG-002 Note names K065 instead of "the Next.js profile in the backlog"; `related` adds K065 | PATCH 2.0.1 |
| K064 | SEC-VERCEL-004 "or in middleware" → "or in the framework's request proxy (Next.js `proxy.ts`)"; `related` adds K065 | PATCH 1.0.1 |
| K060, K061, K000 | `related` adds K065; K061 Purpose names the fifth profile; K000 lists K065 | PATCH each |
| K100 | Three checks in §6; CHK-VERCEL-PUBLIC-ENV, CHK-SERVICE-KEY-CLIENT, CHK-SEC-HEADERS cite SEC-NEXT rules | MINOR 2.3.0 |
| K111 | Adds Vitest, `eslint-config-next`, `server-only`/`client-only`; TypeScript, ESLint, Prettier licences verified | MINOR 1.2.0 |
| Gap register | Profile backlog row 1 Done (D-66); GAP-CODE TypeScript done for Next.js, Deno open | — |

## 6. Checks proposed (report-only; implemented later)

| Check | Rules | Definition |
|---|---|---|
| CHK-NEXT-SERVER-BOUNDARY | FE-NEXT-001, SEC-NEXT-003 | Static import graph: a `"use client"` file reaching a `server-only` module, a database or admin client, or an unprefixed `process.env` read (candidate since starter-kit-pack item 12) |
| CHK-NEXT-CONFIG | FE-NEXT-003, SEC-NEXT-002, -007, -009, -011 | Static read of `next.config.*`: `ignoreBuildErrors`, `productionBrowserSourceMaps`, `images.domains`, incomplete `remotePatterns`, `dangerouslyAllow*`, `allowedOrigins` with `**`, no CSP in `headers()` or `proxy.ts`. Computed config is UNCLEAR |
| CHK-NEXT-ENDPOINTS | SEC-NEXT-001, -005 | Inventory of `route.ts` methods and `"use server"` exports; flags entries missing from the API contract or calling none of the configured auth functions. Candidates only, never PASS alone |

Each stays report-only until two runs on real repositories have every result triaged, as for K064's checks.
