---
id: K064
title: Vercel Profile
layer: profile
domains: [REL, SEC, OBS, INF]
scope: tech
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.2.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K061, K011, K026, K032, K036, K037, K038, K047, K049, K052]
related: [K062, K060, K111, K100, K048, K015, K016, K013, K065]
sources: [C234, C012, C222, C223, C124, C125, C146, D06 §8, D06 §10, D05 §5, D08 §2, D08 §3, D08 §4, discovery/pilot-3-report.md, vercel.com/docs, vercel.com/changelog, github.com/vercel/vercel, decision-log D-127]
supersedes: []
---

# Vercel Profile

## Purpose

This profile applies when a project deploys to Vercel: through Vercel's Git integration, through the Vercel CLI or REST API from a pipeline, or both. It implements, for that hosting provider, the universal rules on production authorization (GOV-AUTH-006, K011), release and rollback (K026), secrets and environment isolation (K036), transport and browser-facing configuration (SEC-BASE-003, K032), logging (K038), observability (K047), environments and infrastructure (K049) and provider facts (K052), following the profile template (K061). CI rules stay in the CI platform's profile (K062 for GitHub Actions); this profile covers what Vercel itself does when code reaches it.

A profile may only make rules stricter. It never relaxes a universal MUST (GOV-PROF-003).

The sources name the hosting environment as a profile candidate (D05 §5: "Create dedicated profiles based on the technologies discovered." … "Hosting environment." … "Build and deployment tools.") and ask that monitoring fit it (D06 §10: "Adapt monitoring to the actual hosting environment." "Do not assume root access, Docker, agents, or server-level monitoring capabilities are available."). They forbid automatic production deployment (D06 §8: "Do not automatically deploy to production."; D06 §2 item 12: "No production changes without explicit authorization.") and ask the auditor to identify the hosting and deployment architecture and to assess "Security headers.", "Environment configuration.", "Cloud and hosting security." and "Build and deployment integrity." (D08 §2; D08 §3 A02, A03; D08 §4). None of them says how to do this on Vercel, so every rule here is `origin: new`.

Pilot 3's only High finding was this case: production deployed automatically from the main branch through the hosting provider's Git integration, with no required gate (discovery/pilot-3-report.md §3.1, §3.2, anonymized). Vercel's documented default is exactly that: "By default, pushing or merging changes into your production branch (commonly `main`) triggers a production deployment", and "When a production deployment succeeds, Vercel updates your production domains to point to the new deployment". REL-VERCEL-001 is the profile's answer.

Facts about Vercel were verified on 2026-11-18 against vercel.com/docs, vercel.com/changelog and github.com/vercel only. Each rule's Sources names its pages. Plan-dependent facts say which plan; facts from 2025–2026 carry their date.

## Implements

| Universal rule | Implemented or tightened by |
|---|---|
| GOV-AUTH-006 (no production deployment without explicit human authorization; no automatic production deploy) | REL-VERCEL-001, REL-VERCEL-003 |
| REL-DEPLOY-001 (never deploy unverified changes) | REL-VERCEL-001 |
| REL-DEPLOY-004 (rollback plan; post-deployment validation) | REL-VERCEL-002 |
| REL-DEPLOY-006 (deployment strategy) | REL-VERCEL-003 |
| REL-DEPLOY-003, CICD-PIPE-007, CICD-PIPE-008 (assess the deployment process; document how code moves; deployment triggers and approval gates) | REL-VERCEL-001, INF-VERCEL-001 |
| SEC-SECRETS-001, SEC-SECRETS-002, SEC-SECRETS-003 (no secrets in source; privileged keys never public; secrets manager per environment) | SEC-VERCEL-001, SEC-VERCEL-003 |
| SEC-ENV-001, SEC-ENV-002 (environment isolation; configuration risks) | SEC-VERCEL-001, SEC-VERCEL-002, INF-VERCEL-001 |
| SEC-BASE-003 (HTTPS, HTTP security headers, CORS) | SEC-VERCEL-004 |
| SEC-SUPPLY-003, SEC-SUPPLY-005 (pipeline and deployment integrity; pin what the build uses) | SEC-VERCEL-003, SEC-VERCEL-005 |
| SEC-INTEG-001 (webhook authentication and signature verification) | OBS-VERCEL-002 |
| SEC-LOG-001, SEC-LOG-002, PRIV-DATA-002 (no secrets or personal data in logs; security logging; personal-data inventory) | OBS-VERCEL-001, OBS-VERCEL-002 |
| OBS-MON-001, OBS-MON-002, OBS-MON-003 (monitoring for the components that exist; tools that suit the host; adapt to the actual hosting environment) | OBS-VERCEL-001 |
| INF-ENV-001, INF-ENV-002 (record environments; confirm provider capabilities from documentation) | INF-VERCEL-001, INF-VERCEL-002, INF-VERCEL-003 |
| INF-COST-001, INF-COST-002 (provider inventory; never invent a plan, price or capability) | INF-VERCEL-002 |

## Profile sections (K061)

| Section | Content |
|---|---|
| Recommended architecture | Keep everything a repository audit must see in the repository: `vercel.json` (or `vercel.ts`) for Git deployment switches, headers, function settings and crons. Keep the rest in a dated hosted-settings record (INF-VERCEL-001). Use one gated route to production (REL-VERCEL-001). For staging with separate credentials use a custom environment (Pro and Enterprise) or a preview branch with its own domain and branch-scoped variables (all plans); a staged production deployment is not a staging environment, because it builds with Production variables (INF-VERCEL-003). |
| Layout and conventions | NOT_APPLICABLE: a hosting profile; the layout comes from the framework's profile. |
| Coding standards | NOT_APPLICABLE for application code (that belongs to the framework's profile). Configuration as code: use only one configuration file, `vercel.json` or `vercel.ts` (Vercel: "Use only one configuration file"); prefer `vercel.json`, or keep the security-relevant properties of `vercel.ts` as literals, because `vercel.ts` "executes at build time" and a static review cannot always read its result. Include `"$schema": "https://openapi.vercel.sh/vercel.json"`. Do not use deprecated `github.enabled` or `github.silent`; use `git.deploymentEnabled`. |
| Security requirements | SEC-VERCEL-001 … SEC-VERCEL-005; the production gate in REL-VERCEL-001. Deploying from a clean copy (D-77, G10c, observed in one CLI version, not verified against vendor docs): the project link step can write a production environment file into the linked folder without asking; delete `.env*` files after linking, unread, or copy the project link file instead of linking. |
| Testing strategy | Post-deployment validation (REL-DEPLOY-004) runs against the deployment's generated URL before promotion where the project stages production (REL-VERCEL-001 M1, M3). Protected deployments are reached with a Protection Bypass for Automation secret in the `x-vercel-protection-bypass` header (SEC-VERCEL-003). Requests to a deployed environment are dynamic tests (GOV-AUTH-003): only against deployments the user has authorized, never a production domain without explicit authorization. |
| Performance considerations | Guidance, not rules: function duration limits are platform facts recorded per INF-VERCEL-002; values for timeouts and budgets stay project-set (D07 §9, GAP-BE closed by design, D-56). Measure before optimizing (K046). Rolling Releases compare Speed Insights between canary and current deployment (REL-VERCEL-003). |
| Recommended tooling | The table below; licences verified 2026-11-18, to be mirrored in K111. |
| Automated checks | CHK-NO-PROD-AUTODEPLOY (REL-VERCEL-001), proposed CHK-VERCEL-CONFIG (REL-VERCEL-001, SEC-VERCEL-004, INF-VERCEL-002, static read of `vercel.json`), proposed CHK-VERCEL-PUBLIC-ENV (SEC-VERCEL-001), CHK-SEC-HEADERS (SEC-VERCEL-004, needs an authorized environment), CHK-SECRETS-TREE and CHK-SECRETS-HISTORY (SEC-VERCEL-003). All report-only (K100, CICD-PIPE-005). |
| Compatibility requirements | Plan-dependent features are listed in each rule and in INF-VERCEL-002. Git providers with a native integration (per vercel.com/docs/git, 2026-11-18): GitHub, GitLab, Bitbucket, Origin (public beta) and Azure Pipelines; any other provider deploys through the CLI. A setting the project's plan does not offer is NOT_APPLICABLE with that reason (GOV-EVID-008), never FAIL. |

### Recommended tooling

| Capability | Tool | Licence (verified 2026-11-18) | Note |
|---|---|---|---|
| Deploy, promote, roll back, rolling releases, environment variables, logs, inspect | Vercel CLI (npm package `vercel`) | Apache-2.0 | Repository github.com/vercel/vercel (LICENSE and `packages/cli/package.json` `license` field). Free; the platform it drives is plan-priced. Pin the version in pipelines (SEC-VERCEL-005). `vercel inspect <url> --json` shows each function's `timeout` (max duration) |
| Report a GitHub Actions result to Deployment Checks for `repository_dispatch` workflows | `vercel/repository-dispatch/actions/status@v1` | not verified | Named in vercel.com/docs/deployment-checks. Pin to a commit SHA (CICD-GHA-003), not `@v1` |
| Logs, traces and metrics on the platform | Vercel Observability, Runtime Logs | — (platform feature) | All plans; Observability Plus on Pro and Enterprise. Retention depends on plan (OBS-VERCEL-001) |
| Forward logs and traces | Vercel Drains | — (platform feature) | Pro and Enterprise only; billed by volume ("Drains Volume", $0.50 on Pro, 2026-11-18) |

Pricing above is stated only where the official page states it (INF-COST-002); check it again before a cost analysis.

## Rules

### REL-VERCEL-001 · MUST

Vercel never assigns production domains to a new production deployment without a recorded human authorization. Pushing or merging to the production branch must not, on its own, serve a new deployment on the production domains. The project uses one of these mechanisms and records which:

- **M1 Staged production.** In the Production environment's Branch Tracking, **Auto-assign Custom Production Domains** is off, so deployments from the production branch wait as Staged. A named human with authority promotes the staged deployment (dashboard **Promote**, `vercel promote`, or the start of a rolling release), and the release record names the deployment, the person and the time. The setting is a hosted setting: it is evidenced only by a dated settings record (INF-VERCEL-001).
- **M2 Git production deploys disabled, pipeline gated.** `git.deploymentEnabled` sets the production branch to `false`, as a literal in `vercel.json` (or `vercel.ts`). Production deployments are created only by a pipeline job that requires a human approval before it runs (CICD-GHA-002 on GitHub Actions), for example `vercel deploy --prebuilt --prod`, optionally with `--skip-domain` and a later `vercel promote`.
- **M3 Required human-approval check.** Auto-assign stays on, and a required Deployment Check holds every production deployment until a pipeline job that requires a human approval reports success (on GitHub, a GitHub Actions job in an environment with required reviewers). Using **Force Promote** to bypass the checks is a production change that needs the same authorization and a record.

None of these satisfies the rule on its own: Deployment Checks that run only automated jobs (lint, typecheck, tests), the Ignored Build Step, `github.autoAlias: false`, or branch protection on the production branch. They are useful gates (CICD-GHA-008), but no human authorizes the release. Every other route to production is covered too: a Deploy Hook on the production branch, **Promote to Production** of a preview deployment, `vercel --prod` from a workstation, and the REST API promote endpoint. Each one is disabled or behind the same authorization. Rolling back (REL-VERCEL-002) is an incident action under the project's incident procedure, not a new release.

An assessment that finds a Vercel Git connection and no repository evidence of M2 reports a finding, because Vercel's documented default promotes automatically. Where M1 or M3 is claimed and no dated settings record exists, the hosted part is UNVERIFIABLE (K013). It is never PASS.

- **Concepts:** C234, C012, C242
- **Sources:** D06§8; D06§2; GOV-AUTH-006; REL-DEPLOY-001; CICD-PIPE-008; discovery/pilot-3-report.md; vercel.com/docs/deployments/environments; vercel.com/docs/deployments/promoting-a-deployment; vercel.com/docs/project-configuration/git-configuration; vercel.com/docs/deployment-checks; vercel.com/docs/cli/deploying-from-cli; vercel.com/docs/cli/promote; vercel.com/docs/deploy-hooks; vercel.com/docs/project-configuration/project-settings (Ignored Build Step) (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** M2: `vercel.json` sets the production branch (from the settings record or the default `main`) to `false` under `git.deploymentEnabled`, and the pipeline's production job has a human approval gate. M1: dated settings record shows Auto-assign Custom Production Domains off, and the release record names each promotion's approver. M3: settings record lists the required Deployment Checks, and the pipeline job behind one of them has a human approval gate; Force Promote events recorded. In every case: inventory of Deploy Hooks, people holding Full Production Deployment, and other production routes.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-NO-PROD-AUTODEPLOY, CHK-VERCEL-CONFIG
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Staged production deployments became available on 19 Dec 2023; Deployment Checks fed by GitHub Actions on 9 Oct 2025; native lint and typecheck Deployment Checks on 28 Apr 2026. M3 combines documented features; it was not tested. Vercel's docs say GitHub Deployment Checks need production auto-aliasing turned on, so M1 and GitHub Deployment Checks do not combine.

### REL-VERCEL-002 · MUST

The rollback plan (REL-DEPLOY-004) names Vercel's procedure, Instant Rollback or the promotion of an earlier deployment, and states its limits:

- the rolled-back deployment keeps its own build, so environment variables changed since then are not applied, and its cron job definitions are restored;
- database schema and data, and external services, are not rolled back (REL-DEPLOY-005 keeps them compatible);
- on Hobby only the immediately previous deployment is eligible; on Pro and Enterprise any deployment that was aliased to a production domain;
- only one rollback or promotion runs per project at a time;
- who may roll back (team role, Project Administrator, or Full Production Deployment).

After a rollback, Vercel turns off auto-assignment of production domains, and undoing it by promoting a deployment turns auto-assignment back on. A project that uses M1 (REL-VERCEL-001) checks the setting after every rollback and every undo, turns auto-assignment off again where needed, and updates the settings record.

- **Concepts:** C241
- **Sources:** REL-DEPLOY-004; REL-DEPLOY-005; vercel.com/docs/instant-rollback; vercel.com/docs/deployments/promoting-a-deployment; vercel.com/docs/rbac/access-roles/extended-permissions (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Rollback section of the release record or runbook names the procedure, the limits above and the people allowed; after a rollback, a settings-record entry shows the auto-assign state.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). The docs do not say whether undoing a rollback restores an auto-assign setting that was off before the rollback; they say it "re-enables auto-assignment of production domains". Hence the check after every undo.

### REL-VERCEL-003 · MUST

Where the project uses Rolling Releases, starting a rolling release counts as the production deployment under REL-VERCEL-001: it is authorized and recorded in the same way. The release record states the stages, what decides advancing or aborting (metrics, time), and who advances. If a stage advances automatically after a configured time, the record says so. Enable Skew Protection with Rolling Releases, or record why not. Pipelines control the rollout with `vercel rolling-release start` and `complete` (or the matching REST endpoints), not with `vercel promote`. A 0% stage is not private: anyone can reach it with the `vcrrForceCanary=true` query parameter.

- **Concepts:** C241
- **Sources:** GOV-AUTH-006; REL-DEPLOY-006; vercel.com/docs/rolling-releases; vercel.com/changelog/rolling-releases-are-now-generally-available (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Settings record shows Rolling Releases and Skew Protection state; release record per rollout with stages, criteria and approver.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Generally available since 25 Jun 2025; Pro teams can use it on one project, Enterprise limits are custom. Where the plan does not offer it, the rule is NOT_APPLICABLE.

### SEC-VERCEL-001 · MUST

Store every secret in Vercel as the **Secret** type, which is write-only after saving; use **Config** only for values that may be read back. A variable whose name carries a framework's browser prefix (for example `NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`, `REACT_APP_`, `NUXT_ENV_`, `GATSBY_`, `VUE_APP_`) is public by design: it never holds a secret or a privileged key, and it is stored as Config. Production secrets have values different from those in Preview, Development and custom environments. Use the team policy **Separate Production Secret Values** where the team can enable it; otherwise record that the values differ. Preview and Development deployments never receive production credentials (SEC-ENV-001). Two exceptions build with Production variables and are planned for: the first deployment of a new project, and staged production deployments. Files written by `vercel env pull` (`.env.local` by default) are ignored by version control.

- **Concepts:** C125, C146
- **Sources:** SEC-SECRETS-001; SEC-SECRETS-002; SEC-SECRETS-003; SEC-ENV-001; vercel.com/docs/environment-variables/sensitive-environment-variables; vercel.com/docs/environment-variables/framework-environment-variables; vercel.com/docs/deployments/environments; vercel.com/changelog/environment-variables-now-use-config-and-secret-types (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Environment-variable inventory from the settings record (names, type, targets, never values); no public-prefixed name looks like a secret; separate-values policy state or a record per production secret; `.gitignore` covers `.env*.local`; secret scanning of the tree and history.
- **Enforceability:** E-TOOL
- **Checks:** CHK-VERCEL-PUBLIC-ENV, CHK-SECRETS-TREE, CHK-SECRETS-HISTORY
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Config and Secret types replaced the Sensitive toggle on 24 Aug 2026. The Enforce Sensitive Environment Variables policy is deprecated, existing Sensitive variables are treated as Secret, and Secrets are now allowed in Development. Only owners can enable Separate Production Secret Values; its plan availability is not stated. Build logs redact Secret values of 32 characters or more. Framework-specific exposure rules belong in the framework's profile (Next.js profile, backlog).

### SEC-VERCEL-002 · MUST

Protect every non-production deployment URL. The project's Deployment Protection scope is **Standard Protection** (all deployments except production domains, all plans) or **All Deployments**, with a protection method (Vercel Authentication is available on every plan). The scope None, or a legacy scope, needs a recorded reason. Every Deployment Protection Exception and every Shareable Link is listed with its reason and owner. A preview served from a custom domain assigned to a branch (for example a staging domain) is in the inventory, because Vercel does not add `x-robots-tag: noindex` there.

- **Concepts:** C146
- **Sources:** SEC-ENV-001; SEC-ENV-002; D08§3; vercel.com/docs/deployment-protection; vercel.com/docs/deployments/environments; vercel.com/docs/headers/response-headers; vercel.com/changelog/protect-production-deployments-for-free-on-every-plan (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Settings record: protection scope, method, exceptions and shareable links; spot check (authorized, GOV-AUTH-003) that a preview URL without a bypass token requires authentication.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). New projects start with Standard Protection and Vercel Authentication unless the team default differs. Since 9 Sep 2026, protecting all deployments, including production, with Vercel Authentication costs nothing extra on every plan, and Deployment Protection Exceptions are free. Password Protection costs $20 per month per project on Pro and is not available on Hobby; Trusted IPs and Passport are Enterprise only. This rule does not require protecting production domains.

### SEC-VERCEL-003 · MUST

Treat these as secrets (SEC-SECRETS-001): Protection Bypass for Automation secrets, Deploy Hook URLs, Vercel access tokens (`VERCEL_TOKEN`) and Drain signature secrets. Store them in the pipeline's or tool's secret store, never in source, and keep them out of logs. Create one bypass secret per tool, named for it. Revoke a secret that leaked or is no longer used; redeploy after rotating a bypass secret, because deployments carry its value. Send the bypass secret in the `x-vercel-protection-bypass` header. Use the query-parameter form only for a third party that cannot send headers, and record the reason, because the secret then lives in a URL. Keep Git Fork Protection on, so a pull request from a fork needs a team member's authorization before it deploys.

- **Concepts:** C125
- **Sources:** SEC-SECRETS-001; SEC-SUPPLY-003; D08§3; vercel.com/docs/deployment-protection/methods-to-bypass-deployment-protection/protection-bypass-automation; vercel.com/docs/deploy-hooks; vercel.com/docs/project-configuration/security-settings; vercel.com/docs/cli/deploying-from-cli (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Inventory of bypass secrets (names, the tool using each), Deploy Hooks (name, branch), tokens used by pipelines; secret scanning finds none in the tree or history; Git Fork Protection on in the settings record.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-SECRETS-TREE, CHK-SECRETS-HISTORY
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). A bypass token skips Deployment Protection and also lets through requests that Vercel Firewall system mitigations and Bot Protection would block; it does not override active DDoS mitigations. Anyone with a Deploy Hook URL can deploy its branch.

### SEC-VERCEL-004 · MUST

Define the project's HTTP security headers in the repository: in `vercel.json` or `vercel.ts` `headers`, in the framework's configuration, or in the framework's request proxy (Next.js `proxy.ts`, K065), never only in a hosted setting. Choose the header set and values under SEC-BASE-003, for example Content-Security-Policy, frame protection, `X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy` and `Strict-Transport-Security`. The platform's default HSTS header (`max-age=63072000`, two years) does not count as the project's policy unless the project records that it accepts that value. Verify the headers on a deployed response, not only in configuration.

- **Concepts:** C124
- **Sources:** SEC-BASE-003; D08§3; D08§4; vercel.com/docs/headers/response-headers; vercel.com/docs/project-configuration/vercel-json (headers) (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Header configuration in the repository; response headers of an authorized deployment (GOV-AUTH-003) match it.
- **Enforceability:** E-TOOL
- **Checks:** CHK-VERCEL-CONFIG, CHK-SEC-HEADERS
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). The response-headers page lists `strict-transport-security` with that default value and no other security header added by default. It names no `includeSubDomains` or `preload`.

### SEC-VERCEL-005 · MUST

A pipeline that installs the Vercel CLI pins an exact version (for example `vercel@<x.y.z>`, or the version in the project's lockfile). It never installs `vercel@latest`, although Vercel's own pipeline examples do. The token it uses belongs to an account or team member that holds only the rights the job needs (SEC-AUTHZ-003), and is held in the CI secret store.

- **Concepts:** —
- **Sources:** SEC-SUPPLY-005; SEC-AUTHZ-003; vercel.com/docs/cli/deploying-from-cli (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Pipeline files: install step pins a version; token comes from the secret store.
- **Enforceability:** E-DET
- **Checks:** CHK-VERCEL-CONFIG
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Whether Vercel tokens can be limited to one project was not researched; the rule asks only for least privilege of the owning account.

### OBS-VERCEL-001 · MUST

The monitoring design (OBS-MON-003) uses mechanisms Vercel documents: Runtime Logs, Observability, Drains (logs and OpenTelemetry traces), and checks from outside the platform such as uptime monitoring. It does not assume host agents, root access or server-level metrics on Vercel Functions. It records the plan's runtime-log retention and the per-request log limits. Where the project needs logs for longer than that retention (incident investigation, the audit trails of SEC-LOG-002), it forwards them with a Drain or an application-level exporter to a store with a recorded retention, or records the gap as open. The retention period itself comes from the project's owners (PRIV-DATA-003), never from this profile.

- **Concepts:** C222, C223
- **Sources:** D06§10; OBS-MON-001; OBS-MON-002; OBS-MON-003; SEC-LOG-002; PRIV-DATA-003; vercel.com/docs/logs/runtime; vercel.com/docs/observability; vercel.com/docs/drains (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Monitoring design names the Vercel mechanisms, the plan and its retention, and either a drain or exporter with its destination retention, or an open gap.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Runtime-log retention on 2026-11-18: Hobby 1 hour, Pro 1 day, Enterprise 3 days, 30 days with Observability Plus (Pro or Enterprise). Limits: 256 log lines per request, 256 KB per line, 1 MB per request. Drains are Pro and Enterprise only; Audit Log Drains are Enterprise only. The docs do not state whether Vercel Functions allow host agents; the rule follows D06 §10 and does not assume them.

### OBS-VERCEL-002 · MUST

An endpoint that receives a Vercel Drain verifies the `x-vercel-signature` header: an HMAC-SHA1 of the raw request body with the Drain's signature secret, compared in constant time. It rejects a request that fails, and accepts HTTPS only. Drained data is log data: SEC-LOG-001 applies to it, and the personal-data inventory (PRIV-DATA-002) lists the drain's destination. The team's IP Address Visibility setting for Drains is decided and recorded.

- **Concepts:** C127
- **Sources:** SEC-INTEG-001; SEC-LOG-001; PRIV-DATA-002; D08§3; vercel.com/docs/drains/security (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Code review of the receiving endpoint; personal-data inventory entry; settings record shows IP Address Visibility.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). NOT_APPLICABLE where the project uses no Drain, or only a native integration whose receiving side the project does not operate. Managing IP Address Visibility needs Pro or Enterprise and the owner or admin role.

### INF-VERCEL-001 · MUST

Record the hosted Vercel settings that the repository cannot show in a dated settings record, taken from the dashboard, the CLI or the REST API, with who took it. The record follows the project's convention for records (GOV-SSOT-002) and holds:

- plan;
- production branch (Branch Tracking) and the Auto-assign Custom Production Domains state;
- Deployment Checks and which are required;
- Rolling Releases and Skew Protection;
- Deployment Protection scope, method, exceptions and shareable links;
- names of Protection Bypass for Automation secrets;
- Deploy Hooks (names and branches);
- environment variables (names, type and targets, never values);
- the Separate Production Secret Values policy;
- Git Fork Protection;
- Ignored Build Step, when it is not in `vercel.json`;
- the default function max duration;
- Drains and IP Address Visibility;
- members with production rights (Owner, Member, Project Administrator, Full Production Deployment).

An assessment that cannot read a setting from the repository or from a dated record marks it UNVERIFIABLE (K013), never PASS. Update the record after a change to any listed setting and after a rollback (REL-VERCEL-002).

- **Concepts:** C241
- **Sources:** SEC-ENV-002; INF-ENV-001; REL-DEPLOY-003; CICD-PIPE-008; D08§2; discovery/pilot-3-report.md; vercel.com/docs/project-configuration/project-settings; vercel.com/docs/project-configuration/vercel-json; vercel.com/docs/project-configuration/git-configuration; vercel.com/docs/rbac/access-roles/extended-permissions (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** The record exists, is dated, covers each listed item or marks it NOT_APPLICABLE with the plan as reason; assessment entries for hosted settings without evidence are UNVERIFIABLE.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Same pattern as SEC-SUPA-012 (K060). Pilot 3 could not read any hosted setting, so the hosted part of its High finding stayed unverifiable.

### INF-VERCEL-002 · MUST

Record Vercel's platform limits that the design relies on as project facts, each with its source page and check date (INF-COST-002): the plan; each function's max duration, as set in code, in `vercel.json` `functions`, or as the project default; Fluid compute on or off; regions; and any beta feature in use. A design that needs more than the plan allows (for example a request longer than the plan's maximum duration) is a finding until it is redesigned, for example with a background job or a workflow, or until the plan changes. Never assume a limit that is not on Vercel's documentation for the plan in use.

- **Concepts:** —
- **Sources:** INF-ENV-002; INF-COST-001; INF-COST-002; vercel.com/docs/functions/configuring-functions/duration; vercel.com/docs/cli/deploying-from-cli (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Limits table in the project's infrastructure record; `vercel inspect <deployment-url> --json` (`timeout` per function) matches it; `vercel.json` `functions.maxDuration` values within the plan's maximum.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-VERCEL-CONFIG
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Duration limits with Fluid compute (enabled by default), 2026-11-18: Hobby default and maximum 300 s; Pro and Enterprise default 300 s, maximum 800 s, and an extended maximum of 1800 s in beta, set per function, for `nodejs22.x`, `nodejs24.x`, `nodejs26.x`, Bun 1.x and `python3.12`–`python3.14`. These values change: re-check on each assessment.

### INF-VERCEL-003 · MUST

The environment record (INF-ENV-001) lists the Vercel environments the project uses: Production; Preview; local development (`vercel env pull`); each custom environment (Pro and Enterprise) and each preview branch with its own domain. For each it records the branch tracking, the domains, and where its variables come from. A staging environment that must not reach production services uses a custom environment or a preview branch with its own credentials. A staged production deployment (REL-VERCEL-001 M1) uses Production variables and is never recorded as staging.

- **Concepts:** C146
- **Sources:** INF-ENV-001; SEC-ENV-001; vercel.com/docs/deployments/environments; vercel.com/docs/git (2026-11-18)
- **Origin:** new
- **Status:** approved
- **Verification:** Environment record against the settings record (INF-VERCEL-001) and the project's Git branches.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-18 (D-57, Vercel profile approval pack). Custom environments: Pro includes 1 per project, Enterprise 12; more are sold in packs of five at $50 per month (2026-11-18). By default the production branch is `main`, else `master`, else (Bitbucket) the repository's production-branch setting, else the default branch.
