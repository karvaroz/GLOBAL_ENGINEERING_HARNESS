---
id: K111
title: Tooling Catalog
layer: reference
domains: [CQ, SEC, CICD, OBS]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.10.2
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: []
related: [K031, K032, K037, K047, K048, K060, K062, K063, K064, K066, K110]
sources: [C091, C092, C142, C220, D03 §7, D06 §5, D06 §6, D06 §10, D08 §8, D09 §5, D10 §3, discovery/duplicate-analysis.md CL-07, decision-log D-15 (revised), decision-log D-28, decision-log D-81, discovery/outdated-content.md §6.2, decision-log D-84, decision-log D-112, decision-log D-115]
supersedes: []
---

# Tooling Catalog

## Purpose

Standards and playbooks name **capabilities** ("secret detection"), not tools. This catalog maps each capability to candidate tools, so tool names, licences and costs are kept in one place and can change without touching any rule (CL-07).

This is a reference. It contains no rules. Choosing and adding a tool is governed by:
- GOV-PRIN-005: no dependency or tool without demonstrated need and a record;
- GOV-PRIN-006: prefer free and open-source tools;
- GOV-PRIN-021: disclose the cost class of any paid service first;
- CICD-GHA-005: the free default toolchain (D-15 revised, D-28);
- GOV-PRIN-007: adapt to the actual stack.

## How to read the status columns

| Column | Meaning |
|---|---|
| Default | **Yes**: in the D-15 (revised) default toolchain. **Optional**: may be used, never part of a gate. **Candidate**: named in the sources; choose per stack. **Researched**: not named in the sources; found by the D-44 research task or by a profile's research (K063, K060); choose per stack. |
| Licence / cost | Only what was verified in `outdated-content.md` §6.2 (2026-11-12) in the D-44 research (2026-11-17), or in a profile's research (K063 2026-11-17, K060 2026-11-18), each from the project's repository licence record. Anything else says **not verified**: check before adoption (GOV-PRIN-021). No prices are stated unless verified. |

## Code quality

| Capability | Tool | Stack | Default | Licence / cost | Source |
|---|---|---|---|---|---|
| Type checking | TypeScript compiler (`tsc`) | TypeScript | Candidate; strict for Next.js (K065 FE-NEXT-003) | Apache-2.0, free (verified 2026-11-18, npm registry) | D06 §5; K065 |
| Lint | ESLint | JavaScript, TypeScript | Candidate; default for browser JavaScript, with `@eslint/js` (K066 CQ-JS-001) | MIT, free (verified 2026-12-30, npm registry) | D06 §5; K065; K066 |
| Lint: names that browsers define | `globals` | Browser JavaScript | Researched (K066) | MIT, free (verified 2026-12-30, npm registry) | K066 |
| Lint: HTML written from data | `eslint-plugin-no-unsanitized` | Browser JavaScript | Researched, optional (K066) | MPL-2.0, free (verified 2026-12-30, npm registry) | K066 |
| HTML sanitizer | DOMPurify | Browser JavaScript | Researched (K066 SEC-JS-001); only where users' HTML is shown | MPL-2.0 or Apache-2.0, free (verified 2026-12-30, npm registry) | K066 |
| Lint (Next.js) | `eslint-config-next` (`core-web-vitals` and `typescript` flat configs) plus `react/no-danger` | Next.js | Default for Next.js (K065 FE-NEXT-003, SEC-NEXT-008; D-66 O3: no `eslint-plugin-security`) | MIT, free (verified 2026-11-18, npm registry; 16.4.6) | K065 |
| Server/client boundary | `server-only`, `client-only` | Next.js | Default for Next.js (K065 FE-NEXT-001) | MIT, free (verified 2026-11-18, npm registry) | K065 |
| Static analysis | PHPStan | PHP | Candidate (K063) | MIT, free (verified 2026-11-17) | D06 §5 |
| Lint and format | Ruff | Python | Candidate | not verified | D06 §5 |
| Type checking | mypy | Python | Candidate | not verified | D06 §5 |
| Format | Prettier | JavaScript, TypeScript, others | Candidate; guidance only for Next.js (D-66 O7) | MIT, free (verified 2026-11-18, npm registry) | D06 §5; K065 |
| Coding standard | PHP_CodeSniffer (maintained at PHPCSStandards) | PHP | Candidate (K063) | BSD-3-Clause, free (verified 2026-11-17) | D06 §5 |
| Editor consistency | EditorConfig | Any | Candidate | not verified | D06 §5 |
| Static analysis | Psalm | PHP | Researched (K063) | MIT, free (verified 2026-11-17) | K063 |
| Code style | PHP-CS-Fixer | PHP | Researched (K063) | MIT, free (verified 2026-11-17) | K063 |
| Unit and integration tests | PHPUnit | PHP | Researched (K063) | BSD-3-Clause, free (verified 2026-11-17) | K063 |
| Unit and integration tests | Pest | PHP | Researched (K063) | MIT, free (verified 2026-11-17) | K063 |
| Coverage driver | PCOV | PHP | Researched (K063) | PHP License 3.01, free (verified 2026-11-17) | K063 |
| Coverage driver and debugger | Xdebug | PHP | Researched (K063) | Xdebug License 1.03, free (verified 2026-11-17) | K063 |
| Lint, format, type-check (any other stack) | The stack's own linter, formatter and type checker | Per profile | **Yes** (D-15 revised) | Per tool, not verified | D06 §5, D10 §3 |
| Quality platform | SonarQube Community Build | Any | **Optional**: main-branch analysis only, never a gate | Free, open source. Branch and PR analysis, and PR quality-gate status, are listed only under the paid Developer edition (OUT-16). | D06 §5, D-15 revised |
| Quality platform | SonarQube Cloud | Any | **Optional**, off by default; opt-in per repository with its cost recorded, because it receives the code (D-65) | "Free for your private projects up to 50k LOC"; PR analysis on the free plan **not stated**. Team "starts at $34 monthly" up to 100k LOC (verified 2026-11-18, D-65 vetting, sonarsource.com/plans-and-pricing) | D06 §5 |
| Quality platform | SonarQube Server Developer, Enterprise, Data Center | Any | Not default | Paid, per instance per year by LOC; no figures verified (OUT-16) | D06 §5 |
| In-editor issue detection | SonarQube for IDE (formerly SonarLint) | Any | **Optional** | not verified (OUT-12, not re-checked) | D03 §7 |

## Security

| Capability | Tool | Stack | Default | Licence / cost | Source |
|---|---|---|---|---|---|
| SAST | Semgrep CE | Many languages | **Yes** | Engine under LGPL 2.1. Semgrep-maintained rules are under the **Semgrep Rules License v1.0**, which restricts use to internal, non-competing, non-SaaS contexts; internal CI use is fine. Cross-file taint analysis reportedly needs the paid platform (secondary sources). (OUT-14a) | D03 §7, D06 §6, D08 §8, D09 §5 |
| SAST / code security | GitHub CodeQL | Many languages | **Optional, public repositories only** (D-28); report-only, so it never duplicates Semgrep failures (D-65) | Free on public repositories. Private repositories need GitHub Code Security, $30 per active committer per month (verified 2026-11-18, D-65 vetting, github.com/security/plans) | D08 §8, D09 §5 |
| Code-level vulnerability hunt (agent skill) | Cloudflare `security-audit` skill, commit `ff8913ca900023b4b50b7d0db54fb9c321d7d29f` (2026-12-17); dependency record `discovery/registers/dependencies/DEP-H001.json` | Any; needs an agent harness with subagents, Node.js 18+, git | **Optional** (D-81). Read-only audit aid for K072 step 2a and K073, and input to the CQ-REVIEW-004 security pass; never a merge gate (D-65). Run in a disposable container or VM, with the target mounted read-only, one writable output directory, no home-directory mount, and network limited to the model provider and agreed calls; start the agent outside the target repository; at most the agents per fan-out of the owner's config (AI-SPEND-004; the runner's `--parallel` defaults to 4); top model tier (AI-SPEND-001). The six-phase mode runs target code: only under GOV-AUTH-003. Install by copying the pinned skill directory, with links resolved, into the user skills directory (AI-LLMSEC-005). Findings are model claims from reading code (vendor: about half of medium and low findings were noise or overstated): validate under K075. Whether its runner logs each tool call (AI-LLMSEC-008) is not verified | Skill under MIT, free. Model usage is **paid, recurring per run**: vendor-measured USD 17-51 and 1-2.5 h per medium repository at effort `medium`, not verified by the harness (GOV-PRIN-021). The dependency check sends public package names and versions to OSV only after the owner agrees | Harness note 2026-12-22; upstream README at the pinned commit |
| Secret detection | Gitleaks | Any | **Yes** | CLI under MIT. `gitleaks-action` needs a free licence key for organization accounts (OUT-14c). | D03 §7, D06 §6, D08 §8 |
| Dependency, container and configuration scanning | Trivy | Any | Candidate. One job per tool (D-65): licence scanning (feeds CHK-LICENSE) and container images where a project ships one; never npm vulnerability gating, which npm audit owns | Apache-2.0, free (verified 2026-11-18, github.com/aquasecurity/trivy). **See the compromise note below the table** | D08 §8 |
| Dependency vulnerability monitoring | Dependabot | GitHub | **Yes** | not verified (OUT-14d) | D08 §8 |
| Dependency audit | npm audit | Node.js | **Yes** (stack-native audit) | not verified (OUT-14d) | D03 §7, D08 §8 |
| Dependency audit | Composer Audit (`composer audit`) | PHP | **Yes** (stack-native audit) | Composer is MIT, free (verified 2026-11-17) | D08 §8 |
| Dependency audit, second source | OSV-Scanner | Any with a lockfile (Node.js, PHP, Java, .NET) | **Optional**; report-only second source beside `npm audit` / `composer audit`, which stay the blocking gate; never gates a merge (D-65) | Apache-2.0, free (verified 2026-11-18, github.com/google/osv-scanner). Data sent to OSV.dev not verified | D08 §8 |
| Dependency audit, SCA | OWASP Dependency-Check | Java (Maven, Gradle), .NET; Node.js and PHP only as a second source | **Optional**; primary where no stack-native audit exists; report-only for Node.js and PHP. Composer analyzer is experimental; Node Audit repeats `npm audit` | Apache-2.0, free (verified 2026-11-18, github.com/dependency-check/DependencyCheck). NVD API key strongly recommended | D08 §8 |
| DAST | ZAP (formerly "OWASP ZAP"; now "ZAP by Checkmarx", still an independent open-source project) | Web | **Yes**, authorized environments only (GOV-AUTH-003) | Open source (OUT-11). Latest stable seen: 2.17.0. | D03 §7, D08 §8, D09 §5 |
| Agentic DAST and pentest (AI agents probe a running application and try to prove each issue with a proof of concept; optional source-aware mode) | Strix (`strix-agent`) | Web applications and APIs (OpenAPI, Postman); Python 3.12+ CLI with a Docker sandbox | **Optional**, researched (D-83); authorized local or staging environments only (GOV-AUTH-003); report-only, never gates a merge; conditions below | Apache-2.0, free (verified 2026-12-22, LICENSE at commit 60da59c). **Usage-limited**: every run spends LLM tokens on the project's own provider key (GOV-PRIN-021). A hosted service (Strix Cloud, Enterprise) exists; not needed, and the CLI's `strix cloud` commands upload source, so they are not used without separate approval | github.com/usestrix/strix (README, `docs/` and code) |
| Network and infrastructure reconnaissance (ports, services, subdomains, known-CVE checks) | OWASP Nettacker | Hosts and domains the project owns | **Optional**, authorized local or staging targets only (GOV-AUTH-003). Never in CI by default. Brute-force and flooding modules only with explicit authorization specific to that environment and test (GOV-AUTH-003, D-31). Docker image pinned by digest (SEC-SUPPLY-005) | Apache-2.0, free (verified 2026-12-22, github.com/OWASP/Nettacker, release 0.4.1). Module names and outbound data not verified | D-84 |
| Manual request testing | curl | Any | Candidate | not verified | D09 §5 |
| Manual client-side inspection | Browser developer tools | Web | Candidate | not verified | D09 §5 |
| Database and permission testing | Database-native testing tools (for example policy and permission checks of the database itself) | Per database | Candidate | Per tool, not verified | D03 §7, D09 §5 |
| Local stack, migrations, database tests, security advisors | Supabase CLI (`supabase db advisors`, `supabase test db`) | Supabase | Researched (K060) | MIT, free (verified 2026-11-18) | K060 |
| Database security and performance lints | Splinter (the Supabase advisors' lint set) | Supabase / PostgreSQL | Researched (K060) | PostgreSQL License, free (verified 2026-11-18) | K060 |
| Database unit tests (policy and permission checks) | pgTAP | PostgreSQL | Researched (K060) | PostgreSQL License, free (verified 2026-11-18) | D03 §7, D09 §5, K060 |
| RLS test helpers | basejump `supabase_test_helpers` | Supabase | Researched (K060) | MIT, free (verified 2026-11-18); last updated May 2024 | K060 |

**Trivy supply-chain compromise (CVE-2026-33634, GHSA-69fq-xp46-6x23, critical; verified 2026-11-18 on github.com/advisories):** on 19–23 March 2026 attackers published a malicious Trivy v0.69.4 release and v0.69.5 / v0.69.6 Docker Hub images, force-pushed most `aquasecurity/trivy-action` tags and replaced all `aquasecurity/setup-trivy` tags with credential-stealing code. The advisory names Trivy v0.69.2 or v0.69.3, `trivy-action` v0.35.0 and `setup-trivy` v0.2.6 as safe. A project that uses Trivy pins the binary or image to a verified version or digest and its actions to full commit SHAs (SEC-SUPPLY-005, CICD-GHA-003), and rotates any secret a pipeline exposed during that window. For CHK-LICENSE, `trivy fs --scanners license` excludes dev dependencies by default (npm, Yarn, pnpm, Bun, Composer), which is the shipped set; `--include-dev-deps` adds them (verified 2026-11-18 in Trivy's language coverage docs).

**Strix conditions (D-83; verified 2026-12-22 at commit 60da59c, v1.8.1, in README, `docs/` and code):**
- **Install:** pin the package (`strix-agent==<version>` through pipx or uv) and install its dependencies with hashes or from a lock file (SEC-SUPPLY-005). Do not use the `curl | bash` installer or `strix --update`; run headless (`-n`) or decline the update prompt of interactive runs. Set `STRIX_IMAGE` explicitly to `ghcr.io/usestrix/strix-sandbox@sha256:<digest>` (default tag 1.4.2 in the docs; an empty setting falls back to `:latest` in the TUI). Adoption needs a dependency record (GOV-PRIN-005).
- **Data leaving the machine:** telemetry is on by default and goes to PostHog and Scarf, plus a remote OTEL endpoint when one is configured; set `STRIX_TELEMETRY=0`. Source code, requests and responses go to the configured LLM provider, so a source-aware run needs the project's acceptance of sending its code to that provider. The web-search tool calls Perplexity or Exa when their keys are set; leave those keys unset. Do not use the `strix cloud` commands without separate approval: they upload source.
- **Source-aware runs:** the local target directory is copied whole into the sandbox, and no exclusion of secret files was found. Run on a clean export with no secret files (a fresh clone or `git archive`), never on a working copy holding `.env*` or key files (GOV-PRIN-017, AI-LLMSEC-003). Treat `strix_runs/` (it holds run telemetry, reports and proofs of concept with request and response data) as sensitive and keep it out of version control.
- **Network:** the sandbox runs with NET_ADMIN and NET_RAW, and `host.docker.internal` maps to the host gateway, so services listening on the developer's host are reachable by default. Targets and "out of scope" instructions are prompt text, the proxy scope is managed by the agent, and no enforced target allowlist was found in the code reviewed (wider enforcement not verified). Its recon skills (subdomain, port and network scanning) can reach third-party hosts. Enforce the egress limit outside the sandbox (a dedicated Docker network or a host firewall), never by rules inside the container, and block host services other than the target (GOV-AUTH-003).
- **Target:** a disposable or resettable environment with snapshot or synthetic data, not a shared staging environment. Its scan-mode skills tell agents to pivot to privileged actions, so prompt text cannot prevent destructive operations. Enforce a request-rate limit at the network or target level; a run that may be destructive or high-rate needs authorization specific to that environment and test (GOV-AUTH-003, D-31). Record the run conditions for reproducibility: Strix version, image digest, model, flags and instructions.
- **Credentials:** test accounts and synthetic data only. Never put real credentials in `--instruction` or `--instruction-file`, because that text goes into the model prompt (GOV-PRIN-017).
- **Run limits:** set `--max-budget` on every run; it is the only whole-run limit, since `--max-turns` applies per agent and the number of agents is not capped. The default scan mode is `deep`; start with an explicit `--scan-mode quick` (AI-LLMSEC-009, AI-SPEND-001).
- **Extensions:** it loads every MCP server in `~/.strix/mcp-servers.json` when that file exists (`--mcp-config` names another), and `--skills-dir` / `STRIX_SKILLS_DIR` add or replace skills. Use no MCP configuration or a reviewed one, and no extra skill directories. Do not install its agent skills with `npx skills add usestrix/strix`; that installs unpinned, unreviewed skills (AI-LLMSEC-005).
- **Output:** its reports and proofs of concept are another agent's claims. They are validated through K075 before they become findings (AI-LLMSEC-007, GOV-EVID-009, GOV-EVID-018). Its generated patches go through K082 with an approval and an independent review; they are never applied or merged directly.
- A run with no findings proves nothing on its own (GOV-EVID-010).

These tools do not cover the whole WSTG v4.2 methodology (D09 §5). Passing them proves nothing on its own (GOV-EVID-010).

## CI/CD

| Capability | Tool | Stack | Default | Licence / cost | Source |
|---|---|---|---|---|---|
| CI platform | GitHub Actions | GitHub | First profile (D-14, K062) | not verified | D03 §7 |
| Pre-commit checks | Git pre-commit hooks running the local check scripts; for JavaScript and TypeScript, Husky with lint-staged (D-65) | Any | Candidate. A convenience only: CI is authoritative | Husky and lint-staged: MIT (verified 2026-11-18, D-65 vetting, npm registry) | D03 §7 |
| AI pull-request review comments | CodeRabbit | Any | **Optional**, off by default; opt-in per repository with its cost recorded, because it receives the code. Never counts as the required review (GOV-AUTH-011, AI-VERIFY-001) (D-65) | Proprietary service. "Free reviews forever for public repositories"; no free plan for private repositories (14-day trial); Essentials $24 per user per month annual, $30 monthly (verified 2026-11-18, D-65 vetting, coderabbit.ai/pricing) | D-65 |
| Hosting deploys, promotion, rollback | Vercel CLI (`vercel deploy`, `promote`, `rollback`, `rolling-release`) | Vercel | Researched (K064) | Apache-2.0, free (verified 2026-11-18). Pin an exact version in pipelines, never `vercel@latest` (SEC-VERCEL-005) | K064 |
| Running CI jobs locally (CQ-REVIEW-010) | The workflow's own commands, run by hand or by a project script | Any | When the CI platform cannot run (D-77) | free | Match the workflow's tool versions (an unpinned major version can resolve differently); run each job from the workflow's working directory; secret scanning in a git worktree needs the common git directory, or it scans no commits; list steps that cannot run locally as NOT_RUN |
| CI-to-deploy trigger | `vercel/repository-dispatch` | Vercel + GitHub | Researched (K064) | not verified | K064 |
| Logs and metrics, log export | Vercel Observability; Vercel Drains | Vercel | Researched (K064) | Plan-priced platform features; Drains on Pro and Enterprise only (verified 2026-11-18) | K064 |

## Observability

Monitoring choices depend on the actual hosting. Do not assume root access, Docker, agents or server-level monitoring are available (D06 §10). The standard for this area is K047.

| Capability | Tool | Default | Licence / cost | Source |
|---|---|---|---|---|
| Dashboards | Grafana | Candidate | not verified | D06 §10 |
| Metrics | Prometheus | Candidate | not verified | D06 §10 |
| Telemetry collection | Grafana Alloy (successor to Grafana Agent) | Candidate | not verified (OUT-13, not re-checked) | D06 §10 |
| Telemetry standard | OpenTelemetry | Candidate | not verified | D06 §10 |
| Uptime monitoring | — | Gap | No tool named in the sources | D06 §10 |
| Error tracking | Sentry (`@sentry/nextjs` for Next.js) | Researched. **Optional**, off by default; opt-in per repository with its cost recorded, because it receives user data (PRIV-DATA-002 inventory) (D-65) | SDK MIT. Developer plan free: 1 user, 5k errors (period not stated on the page); Team $29 per month monthly, $26 annual (verified 2026-11-18, D-65 vetting, sentry.io/pricing) | D-65 |

## Testing and code-analysis candidates (D-44 research)

The rules require these capabilities to be evaluated; the sources name no tool for them. Candidates below were found by the D-44 research task and approved by Karina Vargas Rios on 2026-11-17 (D-45). **Verified 2026-11-17:** licence from the project's repository licence record, activity (last commit in November 2026), and, where noted, that a paid hosted service exists. No prices are stated. None is part of the default toolchain or a gate; choose per stack (GOV-PRIN-005, GOV-PRIN-007).

| Capability | Rule | Tool | Stack | Default | Licence / cost (verified 2026-11-17) | Source |
|---|---|---|---|---|---|---|
| End-to-end testing | QA-STRAT-002 | Playwright | Web; JS/TS, Python, Java, .NET | Researched | Apache-2.0, free | github.com/microsoft/playwright |
| Unit testing | QA-STRAT-001 | Vitest | JS/TS | Researched (K065, 2026-11-18); does not support async Server Components (K065 QA-NEXT-001) | MIT, free (verified 2026-11-18, npm registry) | K065; nextjs.org/docs/app/guides/testing/vitest |
| End-to-end testing | QA-STRAT-002 | Cypress | Web; JS/TS | Researched | MIT, free. Paid hosted service (Cypress Cloud) exists; not needed | github.com/cypress-io/cypress; cypress.io/pricing |
| End-to-end testing | QA-STRAT-002 | Selenium | Web; many languages | Researched | Apache-2.0, free | github.com/SeleniumHQ/selenium |
| Performance and load testing | QA-NFR-001 | Grafana k6 | Any HTTP service; JS test scripts | Researched | **AGPL-3.0**, free to run. Paid hosted service (Grafana Cloud k6) exists; not needed | github.com/grafana/k6; grafana.com/products/cloud/k6 |
| Performance and load testing | QA-NFR-001 | Apache JMeter | Any; Java runtime | Researched | Apache-2.0, free | github.com/apache/jmeter |
| Performance and load testing | QA-NFR-001 | Locust | Any; Python test scripts | Researched | MIT, free | github.com/locustio/locust |
| Accessibility testing (automated subset of WCAG) | UX-A11Y-001 | axe-core | Web | Researched | MPL-2.0, free. Paid products (axe DevTools) exist; not needed | github.com/dequelabs/axe-core; deque.com/axe/devtools |
| Accessibility testing in Playwright | UX-A11Y-001 | `@axe-core/playwright` | Web; Node 22.12+ | Researched (K066 QA-JS-001) | MPL-2.0, free (verified 2026-12-30, npm registry) | K066; playwright.dev/docs/accessibility-testing |
| Accessibility testing (automated subset of WCAG) | UX-A11Y-001 | Pa11y | Web; Node.js | Researched | LGPL-3.0, free | github.com/pa11y/pa11y |
| Accessibility testing (automated subset of WCAG) | UX-A11Y-001 | Lighthouse | Web; Chrome | Researched | Apache-2.0, free | github.com/GoogleChrome/lighthouse |
| Licence auditing | SEC-SUPPLY-004 | Trivy (licence scanner) | Any | Candidate (already listed under Security) | Apache-2.0, free; licence scanning documented | github.com/aquasecurity/trivy; trivy.dev docs "License" |
| Licence auditing | SEC-SUPPLY-004 | ScanCode Toolkit | Any | Researched | Apache-2.0 (software) and CC-BY-4.0 (licence data), free | github.com/aboutcode-org/scancode-toolkit (NOTICE) |
| Licence auditing | SEC-SUPPLY-004 | OSS Review Toolkit (ORT) | Any; heavier setup | Researched | Apache-2.0, free | github.com/oss-review-toolkit/ort |
| Duplication metrics | CQ-QUAL-003 | jscpd | Many languages | Researched | MIT, free | github.com/kucherenko/jscpd |
| Duplication metrics | CQ-QUAL-003 | PMD CPD | Many languages; Java runtime | Researched | BSD-style (PMD licence), free | github.com/pmd/pmd (LICENSE) |
| Dead-code candidates (JavaScript, TypeScript) | CQ-DEAD-002 | Knip | JS/TS | Researched (D-65); report-only, never blocking (CHK-DEAD-CANDIDATES) | ISC, free (verified 2026-11-18, npm registry) | github.com/webpro-nl/knip |
| SBOM generation | SEC-SUPPLY-007 | `npm sbom --sbom-format cyclonedx --omit dev` (npm built-in) | Node.js | Researched (D-65); run at release, kept with the release record | npm licence not verified | docs.npmjs.com |
| Performance budgets in CI | QA-NFR-001 | Lighthouse CI (`@lhci/cli`) | Web | Researched (D-65); only when the requirements set targets | Apache-2.0, free (verified 2026-11-18, npm registry) | github.com/GoogleChrome/lighthouse-ci |
| Module boundaries and dependency cycles | ARC-DES-013 | dependency-cruiser | JS/TS | Researched (D-112); report-only (CHK-DEP-BOUNDARIES) | MIT, free (verified 2026-12-24, npm registry, 18.9.1); activity not checked | github.com/sverweij/dependency-cruiser |
| Module boundaries and dependency cycles | ARC-DES-013 | import-linter | Python | Researched (D-112); report-only (CHK-DEP-BOUNDARIES) | BSD-2-Clause, free (verified 2026-12-24, PyPI, 2.18); activity not checked | github.com/import-linter/import-linter |
| Module boundaries and dependency cycles | ARC-DES-013 | Deptrac | PHP 8.2 or newer | Researched (D-112); report-only (CHK-DEP-BOUNDARIES) | MIT, free (verified 2026-12-24, Packagist, 4.7.3); activity not checked | github.com/deptrac/deptrac |
| Complexity metrics | CQ-QUAL-003 | Lizard | Many languages; Python | Researched | MIT licence text, with exceptions for some parts documented in LICENSE.txt; free | github.com/terryyin/lizard (LICENSE.txt) |

Automated accessibility tools cover only part of WCAG 2.2 (CHK-A11Y-AUTO stays report-only, K100). k6 is under AGPL-3.0, a strong copyleft licence; check it against the project's licence policy before adopting it (SEC-SUPPLY-004).

**No stack-neutral candidate, by design** (choose in the technology profile, K061):

| Capability | Rule | Where it is chosen |
|---|---|---|
| Unit and integration test frameworks | QA-STRAT-002 | The stack's own test framework, per profile |
| Code coverage | QA-STRAT-004 | The coverage tool of that test framework, per profile; coverage is never a pass criterion |
| Build validation | CICD-PIPE-003 | The project's own build tool, run in CI (K062) |

## Browser inspection for agents (D-72)

Tools an agent uses to see the rendered interface (UX-UI-011): open pages at fixed sizes, take screenshots and accessibility snapshots, and interact with workflows. Approved by Karina Vargas Rios on 2026-12-18 (D-72). None is a gate. Pin the version of any MCP server (AI-LLMSEC-005).

| Need | Rule | Tool | Fits | Status | Licence and cost | Source |
|---|---|---|---|---|---|---|
| Browser inspection for agents | UX-UI-011 | Playwright MCP (`@playwright/mcp`, version pinned; `--browser chromium`, so that Playwright's own build is used instead of an installed Google Chrome; `--headless --isolated` so no browser profile is read or written) | Any web UI; Node 20+, and the Chromium build of the Playwright version it depends on (0.0.88 depends on `playwright` 1.67.0-alpha-2026-12-17, verified 2026-12-18, npm registry). Without `--browser chromium` it looks for Google Chrome. It needs the exact browser build of its own Playwright version; another installed build is not used. When the build is missing, use the library in 'Responsive capture at small viewports'. Installing the missing build is a tool installation (GOV-AUTH-002) (observed 2026-12-24, 0.0.88) | Researched (connected 2026-12-18; not yet piloted) | Apache-2.0, free (licence not re-verified for the MCP package; Playwright verified 2026-11-17, row above) | github.com/microsoft/playwright-mcp |
| Browser inspection for agents | UX-UI-011 | Claude in Chrome | Chrome extension used from Claude apps (product and plan availability not verified). Drives the user's own Chrome profile with real cookies, so it is a fallback only: third-party pages read-only (K079 step 5), or the project's own screens in local or staging environments the user authorized with a test account (GOV-AUTH-003); never production or customer data (GOV-PRIN-017, AI-LLMSEC-014) | Researched | Not verified | claude.com |
| Responsive capture at small viewports | UX-UI-003, UX-UI-011 | A browser automation library (for example Playwright) driving its own installed browser engine, with an explicit viewport per size | Any web UI | Guidance (D-77) | as the library's row | A browser-extension window may not shrink below its minimum width, so it is not used for small viewports; an automation server can expect a browser build that is not installed (observed 2026-12-18); when no route works, the size is recorded NOT_RUN |
| Design-file access (optional) | UX-DS-001 | Figma MCP (official Figma plugin) | Projects whose design lives in Figma | Researched | Needs a Figma account; cost depends on the Figma plan (not verified) | help.figma.com (Figma MCP server) |

## Design quality gates (D-73)

Tools for scored verification (UX-UI-013), visual regression (UX-UI-009) and the token source (UX-DS-003). Approved by Karina Vargas Rios on 2026-12-18 (D-73). Verified 2026-12-18 from the npm and PyPI registries, the projects' READMEs and official docs (`discovery/ux-design-gates-pack.md` §F). None is a gate by default; pin every version used (AI-LLMSEC-005).

| Need | Rule | Tool | Status | Licence and cost | Note |
|---|---|---|---|---|---|
| Visual regression | UX-UI-009 | Playwright Test `expect(page).toHaveScreenshot()` (`@playwright/test` 1.66.1) | Researched | Apache-2.0, free | Default. Baselines differ by OS: create and compare them in the same environment; mask dynamic areas |
| Token lint and drift | UX-DS-003 | `@google/design.md` CLI 0.5.0 (`lint`, `diff`, `export`) | Researched | Apache-2.0 per GitHub (npm licence field empty), free | Format `alpha` |
| Generic-pattern detector | UX-UI-013 (advisory) | Impeccable `npx impeccable detect` (4.13.16) | Researched | Apache-2.0, free | Advisory only. 63 deterministic rules, no model; reads DESIGN.md. Downloads its engine once to `~/.impeccable/bin/` (whether that engine is pinned with the npm version is not verified); running it installs at run time, so not in a read-only phase (GOV-AUTH-002). Use `detect`, not the skill, which fetches from impeccable.style and has opt-out telemetry |
| Accessibility score assertion | UX-A11Y-001 | Lighthouse CI `@lhci/cli` 0.18.0 | Researched | Apache-2.0, free | Upload target `filesystem` only; `temporary-public-storage` makes reports public. Same partial coverage as CHK-A11Y-AUTO: a score is not WCAG conformance |
| Accessibility via MCP | UX-A11Y-001 | `mcp-accessibility-scanner` 6.1.3 | Candidate | MIT, free | axe-core plus Playwright; same partial coverage as CHK-A11Y-AUTO |
| Hosted visual and accessibility review | UX-UI-009 | Chromatic MCP (Beta, hosted) | Candidate, only for projects already on Chromatic | Paid SaaS, free tier: 5,000 snapshots per month, then $179 or $399 per month | Needs an account; data on Chromatic's servers |
| Responsive and hover QA | UX-UI-003 | Argus (`argusqa-os` 10.0.0; not the npm `argus-mcp`) | Candidate | MIT; optional paid cloud | Single maintainer; needs Chrome on a debug port |
| Mobile device QA | UX-UI-003 | `watchr-mcp` 0.40.0 (PyPI) | Candidate, mobile apps only | MIT | No source repository listed; telemetry policy not found |
| — | — | `axe-devtools-mcp` | Rejected | MIT | Not from Deque despite its name; no source repository. Deque's own axe MCP Server is a separate proprietary product needing an account |
| — | — | `frontend-design-loop-mcp` 1.0.0 (PyPI) | Rejected | MIT | One release; its documented result fields have since changed |

## Starters (D-65)

Vetted repository templates that K080 can start a greenfield project from (its `starter` parameter). A starter lives in its own private template repository with its own CI. This catalog holds only its manifest row, the one home for it.

| Starter | Stack | Repository | Vetted commit | Vetted on | Tools | Decision |
|---|---|---|---|---|---|---|
| `nextjs-supabase-starter` | Next.js + Supabase + Vercel + GitHub Actions, npm, Node 26; profiles K060, K062, K064, K065 (D-66) | Separate private template repository; local, no remote yet | — (filled when its first commit passes its own workflows) | — | The tool matrix in `discovery/starter-kit-pack.md` §8 | D-65 |

Defaults in this starter (D-65):
- Secrets (Gitleaks), new Semgrep findings at ERROR and npm audit `critical` block a merge from the first commit; `high` is reported.
- Production deploys from Git are off (`vercel.json`); production deploys run through a manual workflow behind a required reviewer (REL-VERCEL-001 option M2).
- SonarQube Cloud, CodeRabbit and Sentry are off; each is an opt-in overlay per repository with its cost recorded.
- No Commitlint and no devcontainer. A container overlay (Dockerfile, image scan, app services only, never a second Postgres) is added only for projects that ship a container.

## Maintenance

- Re-check each "not verified" entry before a project adopts that tool, and record the result here with the date and source URL.
- When a tool changes licence or pricing, update this catalog only. Rules cite capabilities, so they do not change.
