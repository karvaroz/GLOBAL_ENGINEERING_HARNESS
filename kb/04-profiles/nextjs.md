---
id: K065
title: Next.js Profile
layer: profile
domains: [FE, SEC, QA]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-31
depends_on: [K061, K042, K040, K031, K032, K033, K034, K035, K036, K037, K045]
related: [K064, K060, K083, K062, K111, K100]
sources: [C132, C125, C116, C117, C118, C133, D06 §5, D10 §2, discovery/pilot-3-report.md, nextjs.org/docs, nextjs.org/blog, github.com/vercel/next.js/security/advisories, decision-log D-127, decision-log D-147]
supersedes: []
---

# Next.js Profile

## Purpose

This profile applies when a project uses Next.js 16 with the App Router, on any host. It implements, for that framework, the universal rules on frontend architecture (FE-ENG-002, K042), API endpoints and contracts (K040), code quality (CQ-QUAL-002, K031), the security baseline, authentication, authorization, input handling and secrets (K032 to K036), supply chain (K037) and testing (K045), following the profile template (K061). Hosting stays in K064 (Vercel): K065 says where Next.js puts a value, K064 says how Vercel stores it, gates production and serves headers. Data stays in K060 (Supabase / PostgreSQL); SEC-SUPA-007 remains the home of which Supabase key may reach the browser. CI stays in K062. Design artifacts, including the API contract that lists every Route Handler and Server Action, follow K083 and API-ENG-001 to API-ENG-005.

A profile may only make rules stricter. It never relaxes a universal MUST (GOV-PROF-003).

The sources ask for coding conventions per stack (D06 §5) and for recorded frontend architecture decisions (D10 §2), and pilot 3's Next.js stack had no profile (discovery/pilot-3-report.md §5 item 8). None of them says how to do this in Next.js, so every rule here is `origin: new`.

**Not covered:** the Pages Router (D-66 O1: a Pages Router project records "no profile coverage" as a gap; SEC-NEXT-003, SEC-NEXT-009, SEC-NEXT-010 and SEC-NEXT-011 apply to both routers anyway). Deno has its own backlog profile.

Facts about Next.js were verified on 2026-11-18 against nextjs.org, github.com/vercel/next.js, react.dev and registry.npmjs.org only (discovery/nextjs-profile-approval-pack.md §2). Each rule's Sources names its pages. What could not be verified carries no MUST: that browsers default cookies to `SameSite=Lax`; whether Vercel deployments were exposed to CVE-2025-29927 or keep `use cache` output at runtime; the Next.js 17 release date; the December 2025 follow-up React Server Components advisories.

## Implements

| Universal rule | Implemented or tightened by |
|---|---|
| FE-ENG-002 (frontend architecture decisions are recorded) | FE-NEXT-001, FE-NEXT-002, SEC-NEXT-007, SEC-NEXT-011 |
| CQ-QUAL-002, CQ-QUAL-005 (lint, format and type checks; brought in gradually) | FE-NEXT-003 |
| SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-005 (authenticate and authorize every request; server-side checks) | SEC-NEXT-001, SEC-NEXT-005 |
| SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003 (validate input; output encoding; redirects and URLs) | SEC-NEXT-001, SEC-NEXT-008, SEC-NEXT-009 |
| API-ENG-005 (one contract, derived types) | SEC-NEXT-001 |
| SEC-SESS-002, SEC-ABUSE-001 (session and CSRF protection; abuse resistance) | SEC-NEXT-002 |
| SEC-SECRETS-001, SEC-SECRETS-002, SEC-ENV-001, SEC-ENV-002 (no secrets in source; privileged keys never public; environment isolation and configuration) | FE-NEXT-001, SEC-NEXT-003, SEC-NEXT-004 |
| SEC-BASE-003, SEC-BASE-005, SEC-BASE-015 (headers; data exposure; information disclosure) | SEC-NEXT-006, SEC-NEXT-007, SEC-NEXT-011 |
| SEC-SUPPLY-001, SEC-SUPPLY-005, SEC-SUPPLY-009 (known vulnerabilities; pinned dependencies; update deadlines) | SEC-NEXT-010 |
| QA-STRAT-001, QA-STRAT-005, QA-STRAT-006, QA-SEC-001, QA-JRN-001 (test strategy, real checks, environments, security and journey tests) | QA-NEXT-001 |

## Profile sections (K061)

| Section | Content |
|---|---|
| Recommended architecture | Server Components by default; `"use client"` only at the leaves that need state, effects or browser APIs (FE-NEXT-001). In a new project, a `server-only` data access layer that authorizes and returns minimal DTOs (FE-NEXT-002). Route Handlers and Server Actions are listed in the API contract (K083) and each checks access itself (SEC-NEXT-001). `proxy.ts` is a convenience layer, never the only check (SEC-NEXT-005). |
| Layout and conventions | The table "Layout and conventions" below: defaults for new projects. An existing project keeps its own (CQ-CONV-001). |
| Coding standards | TypeScript strict, `next typegen` then `tsc --noEmit`, ESLint CLI with `eslint-config-next` (`core-web-vitals` and `typescript` flat configs) plus `react/no-danger` (FE-NEXT-003, SEC-NEXT-008; D-66 O3: no `eslint-plugin-security`, since Semgrep covers SAST). Prettier is guidance, not a rule (D-66 O7). Node.js ≥ 20.9.0 (Node 26, 24 and 22 on Vercel, D-65); TypeScript ≥ 5.1, and TypeScript 7 with the TypeScript 6 API aliased for linting. |
| Security requirements | SEC-NEXT-001 … SEC-NEXT-011. |
| Testing strategy | QA-NEXT-001: unit tests for the data access layer, Server Actions and Route Handlers with a real session supplied by the test; Playwright against `next build` and `next start` for async Server Components and journeys; a two-user test for caching (SEC-NEXT-006). Parallel local dev servers (D-77, G10d): cookies are not isolated by port, so servers on different `localhost` ports share auth sessions; give each session its own host name (for example `NAME.localhost`) and allow it as a dev origin in local configuration only. |
| Performance considerations | Guidance, not rules: measure before optimizing (K046). Cache Components and `use cache` are performance features; SEC-NEXT-006 limits what they may hold. Values for budgets stay project-set. |
| Recommended tooling | The table below; licences verified 2026-11-18, mirrored in K111. `NEXT_TELEMETRY_DISABLED=1` in CI (nextjs.org/telemetry). |
| Automated checks | Existing: CHK-BUILD, CHK-LINT-FORMAT-TYPES, CHK-SUPPRESSION-WAIVER, CHK-VERCEL-PUBLIC-ENV and CHK-SERVICE-KEY-CLIENT (SEC-NEXT-003; D-66 O2: no new `NEXT_PUBLIC_` check), CHK-SEC-HEADERS, CHK-DEPS-VULN, CHK-LOCKFILE, CHK-SAST-NEW, CHK-TESTS-CRITICAL. Proposed: CHK-NEXT-SERVER-BOUNDARY, CHK-NEXT-CONFIG, CHK-NEXT-ENDPOINTS. All report-only (K100, CICD-PIPE-005). |
| Compatibility requirements | Next.js 16.x (Active LTS) and 15.x (Maintenance LTS with security releases until 31 Jan 2027), per nextjs.org/support-policy on 2026-11-18 (SEC-NEXT-010). Cache Components become the default in Next.js 17; `create-next-app` enables them since 16.4. |

### Layout and conventions

Labels: **Fixed** = the technology requires it. **Official** = its documentation recommends it. **Proposed** = our choice; the documentation leaves it open. Sources were read on 2026-12-30.

Next.js "is unopinionated about how you organize and colocate your project files" and asks to "be consistent across the project" ([project structure](https://nextjs.org/docs/app/getting-started/project-structure), page of 2026-07-21). The proposed layout is the one that the harness starter already uses.

| Topic | Default | Label |
|---|---|---|
| 1 Folders and files | Code in `src/`; `public/`, configuration files and `.env*` stay at the root ([src folder](https://nextjs.org/docs/app/api-reference/file-conventions/src-folder), 2025-10-17) | Proposed; what stays at the root is Fixed |
| | `src/app/`: routes and the files Next.js names (`page`, `layout`, `route`, `error` and so on) | Fixed |
| | `src/server/`: code that must never reach the browser. `src/lib/`: code that both sides may use. `src/components/`: shared components. `src/types/`: generated types | Proposed |
| | File names in lower-kebab case, except names that Next.js fixes | Proposed |
| 2 Naming | Components and types in PascalCase; functions and variables in camelCase | Proposed |
| 4 Component organization | A component used by one route stays beside it, in a private folder such as `_components`. It moves to `src/components/` when a second route uses it | Proposed; private folders are a Next.js feature |
| 5 Layer boundaries | `src/server/` files import `server-only`. Client files never import from `src/server/` | FE-NEXT-001, FE-NEXT-002 |
| 6 Imports | Alias `@/*` for `src/*` across folders; relative paths within a folder. Checked with `import/no-restricted-paths` and `import/no-cycle`, or dependency-cruiser (K111) | Proposed; `@/*` is the default alias of `create-next-app` ([installation](https://nextjs.org/docs/app/getting-started/installation), 2026-12-04) |
| 9 Configuration | Two modules read and check the environment: a `server-only` one for server variables (for example `src/server/env.ts`), and one for `NEXT_PUBLIC_` variables (`src/lib/env.ts`). No other file reads `process.env` for application settings | Proposed; keeps FE-NEXT-001 and tightens SEC-NEXT-004 |
| 10 Type safety | Same as FE-NEXT-003, plus `noUncheckedIndexedAccess` | Proposed |
| 11 Tests | Unit tests beside the file, as `name.test.ts`; end-to-end tests in `tests/e2e/`, as `name.spec.ts` | Proposed |

Topics that a profile does not list get: "No default: the owner decides, or another profile covers it."

### Recommended tooling

| Capability | Tool | Licence (verified 2026-11-18) | Note |
|---|---|---|---|
| Framework | `next` 16 | MIT | registry.npmjs.org/next; latest stable 16.4.6 on 2026-11-18 |
| Server/client boundary | `server-only`, `client-only` | MIT | Build-time error when a client file imports a `server-only` module (FE-NEXT-001) |
| Lint | `eslint-config-next` with ESLint 9 or 10 | MIT | `next lint` was removed in 16 and `next build` no longer lints (FE-NEXT-003) |
| Types | TypeScript | Apache-2.0 | `strict: true` (FE-NEXT-003) |
| Unit tests | Vitest | MIT | Does not support async Server Components (QA-NEXT-001) |
| End-to-end tests | Playwright | Apache-2.0 | Against the production build (QA-NEXT-001) |
| Formatting | Prettier | MIT | Guidance only (D-66 O7) |

## Rules

### FE-NEXT-001 · MUST

Every module that reads an unprefixed variable, holds a credential, creates a database or admin client, or belongs to the data access layer starts with `import 'server-only'`; no `"use client"` file imports it, directly or indirectly. `"use client"` stands at the top of the file that needs state, effects or browser APIs, no higher. Props from Server to Client Components carry only rendered fields, never a raw record or session object.

- **Concepts:** C132, C125
- **Sources:** FE-ENG-002; SEC-SECRETS-002; SEC-CLIENT-001; D10§2; decision-log D-65; nextjs.org/docs/app/getting-started/server-and-client-components; nextjs.org/docs/app/guides/data-security (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** List of `server-only` modules; client import graph reaches none; review of Client Component prop types.
- **Enforceability:** E-TOOL
- **Checks:** CHK-BUILD, CHK-NEXT-SERVER-BOUNDARY
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### FE-NEXT-002 · SHOULD

Use one data-fetching approach and record it under FE-ENG-002: in a new project a `server-only` data access layer that authorizes, returns minimal DTOs and alone reads secret variables; in an existing one, the approach found. The same decisions record whether Cache Components is on and the CSP strategy (SEC-NEXT-007).

- **Concepts:** C023
- **Sources:** FE-ENG-002; ARC-ADR-001; nextjs.org/blog/next-16-4; nextjs.org/docs/app/guides/data-security (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Decisions index entries for data fetching, Cache Components and CSP.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### FE-NEXT-003 · MUST

For CQ-QUAL-002: `tsconfig.json` keeps `"strict": true`; `typescript.ignoreBuildErrors` is never `true`; CI runs `next typegen` then `tsc --noEmit`, and the ESLint CLI with `eslint-config-next/core-web-vitals` and `eslint-config-next/typescript` (flat config), because `next build` no longer lints; `next-env.d.ts` is untracked. Relaxing a strict option or recommended rule, and each `any`, `@ts-ignore` or lint disable, follows GOV-EXC-002.

- **Concepts:** C091, C093
- **Sources:** D06§5; CQ-QUAL-002; CQ-QUAL-005; GOV-EXC-002; missing-coverage.md GAP-CODE; nextjs.org/docs/app/api-reference/config/typescript; nextjs.org/docs/app/api-reference/cli/next; github.com/vercel/next.js (packages/create-next-app/templates/app/ts/tsconfig.json); nextjs.org/docs/app/api-reference/config/eslint (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** `tsconfig.json`, `next.config.*`, `eslint.config.*`, CI workflow; suppression inventory.
- **Enforceability:** E-DET
- **Checks:** CHK-LINT-FORMAT-TYPES, CHK-SUPPRESSION-WAIVER, CHK-NEXT-CONFIG
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack). Brought into an existing project gradually (CQ-QUAL-005). Prettier stays guidance (D-66 O7).

### SEC-NEXT-001 · MUST

Every exported Route Handler method and every exported `"use server"` function is a public endpoint. Each one, in its body or through a data-access call it makes first, authenticates the caller, authorizes the specific resource and operation, parses its input with the schema from the API-ENG-005 source of truth, and returns only what the client needs. A check in a page, layout or `proxy.ts` does not count. Each appears in the API contract (K083). A Route Handler may skip the authentication, the authorization and the input schema only when all of this holds: it exports only `GET`; it reads nothing from the request; it calls no data store and no other service; its answer is a constant written in the code and contains no version, configuration, personal data or other internal information; and its entry in the API contract says that it is public and why. A test shows the exact answer without a session.

- **Concepts:** C116, C117, C120, C161
- **Sources:** SEC-AUTHN-001; SEC-AUTHZ-001; SEC-AUTHZ-002; SEC-AUTHZ-005; SEC-INPUT-001; API-ENG-005; nextjs.org/docs/app/api-reference/file-conventions/proxy; nextjs.org/docs/app/guides/data-security (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Handler and action inventory against the API contract; per entry the auth call, authorization check and schema parse; QA-NEXT-001 tests.
- **Enforceability:** E-JUDG
- **Checks:** CHK-NEXT-ENDPOINTS, CHK-TESTS-CRITICAL
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack). The exception for a fixed answer was approved on 2026-12-31 (D-147, APR-ENF-039).

### SEC-NEXT-002 · MUST

Server Actions reject a mismatched `Origin`, but a request with no `Origin` skips the check, so session cookies set `SameSite` explicitly. `allowedOrigins` lists only hosts the project controls, each with a reason; `**` needs a recorded reason. Route Handlers have no built-in check: a state-changing handler that relies on cookies verifies `Origin` or a CSRF token (SEC-SESS-002). No GET handler or render changes state. `bodySizeLimit` is raised only with a reason. A multi-instance `NEXT_SERVER_ACTIONS_ENCRYPTION_KEY` is a secret.

- **Concepts:** C119
- **Sources:** SEC-SESS-002; SEC-ABUSE-001; SEC-SECRETS-001; nextjs.org/docs/app/guides/data-security; nextjs.org/docs/app/api-reference/config/next-config-js/serverActions; nextjs.org/docs/app/getting-started/route-handlers (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** `next.config.*`; cookie attributes; origin or token check in state-changing handlers; cross-origin test.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-NEXT-CONFIG
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### SEC-NEXT-003 · MUST

A `NEXT_PUBLIC_` value is inlined into the browser bundle at `next build` and fixed for that build. It never holds a secret, a privileged key or a value that must differ between environments served by one build. No secret is written into a tracked `.env`, `.env.development`, `.env.production` or `.env.test`. This adds the build-time rule to SEC-VERCEL-001 and SEC-SUPA-007 without changing them.

- **Concepts:** C125, C146
- **Sources:** SEC-SECRETS-001; SEC-SECRETS-002; SEC-ENV-001; SEC-VERCEL-001; SEC-SUPA-007; nextjs.org/docs/app/guides/environment-variables (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** `NEXT_PUBLIC_` names with purpose; tracked env files hold no secrets; each environment builds with its own public values.
- **Enforceability:** E-TOOL
- **Checks:** CHK-VERCEL-PUBLIC-ENV, CHK-SERVICE-KEY-CLIENT, CHK-SECRETS-TREE, CHK-SECRETS-HISTORY
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### SEC-NEXT-004 · SHOULD

A `server-only` module validates every required server variable against a schema at startup (for example from `register` in `instrumentation.ts`) and fails on a missing or malformed one, naming the variable, never its value (SEC-LOG-001). Public variables are validated at build.

- **Concepts:** C146
- **Sources:** SEC-ENV-002; SEC-LOG-001; nextjs.org/docs/app/guides/environment-variables (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** The module and its call site; a start with a missing variable fails.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### SEC-NEXT-005 · MUST

`proxy.ts` (`middleware.ts` before 16) is never the only authentication or authorization layer: SEC-NEXT-001 still applies, and pages check access where they load data. A matcher change is reviewed for what it stops covering, Server Functions included. A remaining `middleware.ts` (Edge runtime) is recorded as debt.

- **Concepts:** C117, C118
- **Sources:** SEC-AUTHZ-001; SEC-AUTHZ-005; CQ-DEBT-001; nextjs.org/docs/app/api-reference/file-conventions/proxy; github.com/vercel/next.js/security/advisories/GHSA-f82v-jwr5-mffw (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** For each protected route, the check that still denies access with `proxy.ts` removed.
- **Enforceability:** E-JUDG
- **Checks:** CHK-NEXT-ENDPOINTS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack). CVE-2025-29927 let a crafted header skip middleware on 11.1.4–15.2.2 (github.com/vercel/next.js/security/advisories/GHSA-f82v-jwr5-mffw; fixed in 12.3.5, 13.5.9, 14.2.25 and 15.2.3).

### SEC-NEXT-006 · MUST

No shared cache (`use cache`, `use cache: remote`, `unstable_cache`, the `fetch` cache, static or prerendered Route Handlers, CDN `Cache-Control`) holds data or UI that depends on the user, session, tenant or authorization outcome. Such data renders at request time or uses `use cache: private`. Every `use cache` scope sets `cacheLife`. An exception needs a waiver (K015) naming the key and showing authorization runs outside the cached function.

- **Concepts:** C133, C118
- **Sources:** SEC-BASE-005; SEC-AUTHZ-004; nextjs.org/blog/security; nextjs.org/blog/november-2026-security-release; nextjs.org/docs/app/api-reference/directives/use-cache; nextjs.org/docs/app/api-reference/directives/use-cache-private (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Cache-scope inventory with contents; a two-user test (QA-NEXT-001).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack). Stricter than the docs, which pass a session ID into `use cache`; the 3 Nov 2026 release fixed three disclosures in that pattern (D-66 O5).

### SEC-NEXT-007 · MUST

Headers are set in `next.config` `headers()` or `proxy.ts` (this is SEC-VERCEL-004's "framework's configuration") and include a Content-Security-Policy. The FE-ENG-002 decisions record its strategy: nonces from `proxy.ts` (dynamic rendering, no PPR), no nonces with `'unsafe-inline'` accepted on record, or SRI marked experimental. `'unsafe-eval'` only in development.

- **Concepts:** C124
- **Sources:** SEC-BASE-003; SEC-VERCEL-004; nextjs.org/docs/app/guides/content-security-policy (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Header configuration; response headers of an authorized deployment (GOV-AUTH-003).
- **Enforceability:** E-TOOL
- **Checks:** CHK-SEC-HEADERS, CHK-NEXT-CONFIG
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### SEC-NEXT-008 · MUST

`dangerouslySetInnerHTML` receives only constant markup or markup passed through a maintained sanitizer at the point of use. ESLint sets `react/no-danger` to error; each allowed use carries a disable under GOV-EXC-002 naming the sanitizer or source.

- **Concepts:** C120, C132
- **Sources:** SEC-INPUT-001; SEC-INPUT-002; SEC-CLIENT-001; react.dev/reference/react-dom/components/common; github.com/jsx-eslint/eslint-plugin-react (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Lint result and suppression list.
- **Enforceability:** E-DET
- **Checks:** CHK-LINT-FORMAT-TYPES, CHK-SUPPRESSION-WAIVER
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### SEC-NEXT-009 · MUST

Each `images.remotePatterns` entry states `protocol`, `hostname` and `pathname` (and `search` where fixed); `images.domains` is not used; `dangerouslyAllowSVG`, `dangerouslyAllowLocalIP` and a raised `maximumRedirects` need a recorded reason. A redirect target taken from input (`redirect()`, `NextResponse.redirect`, `returnTo`-style parameters) is a relative path or a listed host, or falls back to a fixed path.

- **Concepts:** C121, C120
- **Sources:** SEC-INPUT-001; SEC-INPUT-003; nextjs.org/docs/app/api-reference/components/image; nextjs.org/blog/next-16; nextjs.org/docs/app/api-reference/functions/redirect (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Images section of `next.config.*`; each redirect call that takes input.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-NEXT-CONFIG, CHK-SAST-NEW
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### SEC-NEXT-010 · MUST

The installed Next.js major is in Active or Maintenance LTS (on 2026-11-18: 16.x; 15.x until 31 Jan 2027). Next.js security releases are applied within the SEC-SUPPLY-009 deadlines; when an advisory says to rotate secrets, they are rotated after the patched deploy. `next`, `react` and `react-dom` are locked (SEC-SUPPLY-005).

- **Concepts:** C131
- **Sources:** SEC-SUPPLY-001; SEC-SUPPLY-005; SEC-SUPPLY-009; nextjs.org/support-policy; nextjs.org/blog/CVE-2025-66478; nextjs.org/blog/security; nextjs.org/blog/november-2026-security-release (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Installed version against the support policy and advisories; update record.
- **Enforceability:** E-TOOL
- **Checks:** CHK-DEPS-VULN, CHK-LOCKFILE
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### SEC-NEXT-011 · MUST

`productionBrowserSourceMaps` stays off, since Next.js would serve the maps publicly; turning it on is a recorded FE-ENG-002 decision. Maps for an error tracker are uploaded at build and not served.

- **Concepts:** C073
- **Sources:** SEC-BASE-015; decision-log D-65; nextjs.org/docs/app/api-reference/config/next-config-js/productionBrowserSourceMaps (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** `next.config.*`; no `.map` served by an authorized deployment.
- **Enforceability:** E-DET
- **Checks:** CHK-NEXT-CONFIG
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).

### QA-NEXT-001 · MUST

Unit tests (Vitest, or the existing runner per QA-STRAT-001) cover the data access layer and each Server Action and Route Handler, calling actions as functions and handlers with a `Request`, with the session supplied by the test rather than the check mocked away (QA-STRAT-005). Per action and handler: no session, another user's resource, invalid input, and for state-changing handlers a cross-origin request. Async Server Components and journeys run in Playwright against `next build` and `next start`, never production (QA-STRAT-006). SEC-NEXT-006 gets a two-user test.

- **Concepts:** C190, C200
- **Sources:** QA-STRAT-001; QA-STRAT-003; QA-STRAT-005; QA-STRAT-006; QA-SEC-001; QA-JRN-001; nextjs.org/docs/app/guides/testing/vitest; nextjs.org/docs/app/guides/testing/playwright (checked 2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** K092 test cases per action and handler; E2E config starts the production build.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-TESTS-CRITICAL, CHK-TEST-CLAIM-BACKED
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-66, Next.js profile approval pack).
