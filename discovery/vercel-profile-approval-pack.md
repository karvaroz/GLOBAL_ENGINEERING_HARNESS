# Vercel Profile — Approval Pack

**Prepared:** 2026-11-18 · **Draft:** `discovery/vercel-profile-draft.md` (K064, to become `kb/04-profiles/vercel.md`) · **Decision ID if approved:** D-57 · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-18 (decision-log D-57) and applied 

This is the fourth technology profile. D-56 put the hosting provider first in the profile backlog, ahead of Next.js and Deno. Pilot 3's only High finding was a production deployment that ran automatically from the main branch through the hosting provider's Git integration, with no required gate. Your prompts ask for a hosting-environment profile (D05 §5: "Hosting environment."), monitoring adapted to it (D06 §10: "Adapt monitoring to the actual hosting environment." "Do not assume root access, Docker, agents, or server-level monitoring capabilities are available."), and no automatic production deploys (D06 §8: "Do not automatically deploy to production."). D08 asks the auditor to identify "hosting, infrastructure, and deployment architecture" (§2) and to check "Security headers.", "Environment configuration." and "Cloud and hosting security." (§3 A02). The prompts say what to achieve, not how to do it on Vercel, so all 13 rules are `origin: new` and `draft` until you approve them.

K064 is free in `kb/00-meta/catalog.json`, which has K060–K063 and no K064, checked 2026-11-18.

**Verified on 2026-11-18** (official Vercel pages only; each rule's Sources names its page):

- **Default production behaviour:** "By default, pushing or merging changes into your production branch (commonly `main`) triggers a production deployment", and "Vercel updates your production domains to point to the new deployment" (docs/deployments/environments). The production branch defaults to `main`, else `master`, else the repository's default branch (docs/git). The first deployment of a new project is always a production deployment.
- **Ways to stop or gate it:**
  - **`git.deploymentEnabled`** in `vercel.json` or `vercel.ts`: `false` stops all automatic Git deployments, and `{ "main": false }` stops them for one branch. Branch patterns use minimatch, and "if a branch matches multiple rules and at least one rule is `true`, a deployment will occur" (docs/project-configuration/git-configuration).
  - **Staged production:** turn off "Auto-assign Custom Production Domains" (Environments, Production, Branch Tracking). Deployments then "wait for manual promotion", and promotion "doesn't require a rebuild" (since 19 Dec 2023). From the CLI: `vercel --prod --skip-domain`, then `vercel promote`.
  - **Deployment Checks:** "Vercel will hold each production deployment until all required checks pass before assigning it to your custom production domains." Checks can come from Vercel itself (lint and typecheck, all teams, 28 Apr 2026), from GitHub Actions results (9 Oct 2025) or from integrations. They can be bypassed with **Force Promote**. GitHub checks require production auto-aliasing to be on.
  - **Ignored Build Step** (`ignoreCommand`): exit 0 cancels the build, exit 1 builds. It skips builds; it is not an approval.
  - **Promote a preview:** "Promote to Production" rebuilds the preview with Production variables.
  - **Rolling Releases:** generally available since 25 Jun 2025, on Pro (one project) and Enterprise. A rolling release starts on every promotion, including an automatic one.
  - **Deploy Hooks:** anyone holding the URL can deploy its branch, and a hook needs no other authentication.
- **Instant Rollback:** it reassigns domains to an earlier build without rebuilding, so environment variables are not updated. On Hobby only the previous deployment is eligible; on Pro and Enterprise any deployment that was aliased to production. After a rollback, auto-assignment is turned **off**; undoing the rollback by promoting a deployment turns it back **on**.
- **Environments:** Local, Preview and Production on every plan. Custom environments are Pro and Enterprise only (1 and 12 included per project; packs of five at $50 per month). Preview deployments use Preview variables; staged production deployments and the first deployment use Production variables.
- **Environment variables:** **Config** (readable) and **Secret** (write-only) types replaced the Sensitive toggle on **24 Aug 2026**. The "Enforce Sensitive Environment Variables" policy is deprecated. It is replaced by the owner-only policy "Separate Production Secret Values", which requires different Production values. Secrets are now allowed in Development. Frameworks expose prefixed variables to the browser: the docs name `NEXT_PUBLIC_` and `PUBLIC_`, and list `VITE_`, `REACT_APP_`, `NUXT_ENV_`, `GATSBY_`, `VUE_APP_`, `REDWOOD_ENV_` and `SANITY_STUDIO_` forms.
- **Deployment Protection:**
  - New projects default to Standard Protection (everything except production domains) with Vercel Authentication.
  - Since **9 Sep 2026**, protecting all deployments with Vercel Authentication costs nothing extra on every plan.
  - Password Protection costs $20 per month per project on Pro and is not available on Hobby. Trusted IPs and Passport are Enterprise only.
  - Protection Bypass for Automation is available on every plan. A project can have several secrets, sent in the `x-vercel-protection-bypass` header or query parameter. A token also skips Firewall system mitigations and bot protection.
- **Logs and observability:**
  - Runtime-log retention: Hobby 1 hour, Pro 1 day, Enterprise 3 days, 30 days with Observability Plus.
  - Log limits: 256 lines and 1 MB per request, 256 KB per line.
  - Drains (logs, OpenTelemetry traces and more) are Pro and Enterprise only. Audit Log Drains are Enterprise only. Drains are signed with `x-vercel-signature` (HMAC-SHA1).
- **Function max duration** (Fluid compute, default on): Hobby 300 s; Pro and Enterprise default 300 s, maximum 800 s, and 1800 s in **beta** for some Node.js, Bun and Python runtimes.
- **What lives where:**
  - **In the repository:** `vercel.json` (or `vercel.ts`, since 19 Dec 2025; "Use only one configuration file"; `vercel.ts` "executes at build time") holds `git.deploymentEnabled`, `ignoreCommand`, `headers`, `functions`, `crons`, `regions` and others. Some of these, such as `ignoreCommand` and `buildCommand`, "override" the project settings.
  - **Hosted only:** auto-assign domains, production branch, Deployment Protection, Deployment Checks, Rolling Releases, environment variables, Deploy Hooks, Drains, roles and team policies.
- **Platform default headers:** `strict-transport-security: max-age=63072000`, and `x-robots-tag: noindex` on previews. No other security header is listed as a default.
- **Licence:** Vercel CLI (npm `vercel`) is Apache-2.0 (github.com/vercel/vercel LICENSE and `packages/cli/package.json`).

**Not verifiable from official pages:**

- whether `git.deploymentEnabled` also stops Deploy Hooks (the docs say only that `github.enabled = false` does);
- whether undoing a rollback restores an auto-assign setting that was off before it;
- whether `vercel promote` of a deployment with failing checks counts as Force Promote, and who may Force Promote;
- the plan availability of "Separate Production Secret Values";
- whether Vercel tokens can be limited to one project;
- the unit of the Drains price ($0.50, presumably per GB);
- that Vercel Functions offer no host agents (the docs are silent);
- the licence of `vercel/repository-dispatch`.

M3 below combines documented features but was not tested. The rules are written so that none depends on these points.

No profile rule relaxes a universal rule (GOV-PROF-003); each names the rules it implements.

## Rules

| # | Rule | Says | Implements | Choice made for you |
|---|---|---|---|---|
| 1 | REL-VERCEL-001 · MUST | No new production deployment reaches the production domains without a recorded human authorization. Accepted: **M1** staged production (auto-assign off, a human promotes); **M2** `git.deploymentEnabled` false for the production branch, with production deployed only by a pipeline job behind human approval; **M3** a required Deployment Check fed by a job behind human approval, with Force Promote treated as a production change. Deploy Hooks, preview promotion, workstation `--prod` and API promote are covered too. Without M2 evidence the audit reports a finding; claimed M1 or M3 without a dated record is UNVERIFIABLE, never PASS | GOV-AUTH-006; REL-DEPLOY-001; CICD-PIPE-008 | **Three mechanisms, not one.** M2 is the only one a repository audit can verify. **Not enough on their own:** automated-only Deployment Checks, Ignored Build Step, `github.autoAlias`, branch protection. **The default counts as a finding:** with no evidence, the result is a finding, not "unverifiable", because Vercel's documented default promotes automatically (as in pilot 3) |
| 2 | REL-VERCEL-002 · MUST | The rollback plan names Instant Rollback or promotion of an earlier deployment, with its limits: old build and environment variables, crons restored, database not rolled back, plan eligibility, one job at a time, who may do it. Under M1, auto-assign is checked after every rollback and undo | REL-DEPLOY-004; REL-DEPLOY-005 | Re-check after every undo, because the docs say undoing "re-enables" auto-assignment |
| 3 | REL-VERCEL-003 · MUST | Where Rolling Releases are used, starting one is the gated production deployment. The record holds stages, advance and abort criteria and who advances; Skew Protection is on or its absence explained; pipelines use `rolling-release start` / `complete`; a 0% stage is not private | GOV-AUTH-006; REL-DEPLOY-006 | **Automatic stage advance is allowed** once a human has authorized the start, if the release record says so |
| 4 | SEC-VERCEL-001 · MUST | Secrets stored as the Secret type; browser-prefixed variables are never secrets and are stored as Config; Production secret values differ from all other environments (the policy, or a record); no production credentials in Preview or Development; `.env*.local` ignored | SEC-SECRETS-001, -002, -003; SEC-ENV-001 | **Separate production values are a MUST.** Framework-specific exposure stays with the future Next.js profile |
| 5 | SEC-VERCEL-002 · MUST | Standard Protection or All Deployments with a method; None or a legacy scope needs a reason; exceptions and shareable links listed; branch-domain previews inventoried | SEC-ENV-001, -002 | **Production domains need not be protected** (most sites are public); previews must be |
| 6 | SEC-VERCEL-003 · MUST | Bypass secrets, Deploy Hook URLs, Vercel tokens and drain secrets are secrets: kept in a secret store, one bypass secret per tool, revoked when leaked or unused; header form, not query parameter, unless a third party cannot send headers (reason recorded); Git Fork Protection on | SEC-SECRETS-001; SEC-SUPPLY-003 | — |
| 7 | SEC-VERCEL-004 · MUST | Security headers defined in repository config (`vercel.json` / `vercel.ts` / framework / middleware), never only in a hosted setting; set under SEC-BASE-003; the platform HSTS default counts only if accepted on record; verified on a deployed response | SEC-BASE-003 | **"Define in the repository"** is stricter than SEC-BASE-003's "assess". The profile names headers as examples, not values |
| 8 | SEC-VERCEL-005 · MUST | Pipelines pin the Vercel CLI to an exact version, never `vercel@latest` (Vercel's own examples use it); the token has least privilege and comes from the secret store | SEC-SUPPLY-005; SEC-AUTHZ-003 | Pinning overrides Vercel's examples |
| 9 | OBS-VERCEL-001 · MUST | Monitoring uses documented Vercel mechanisms (Runtime Logs, Observability, Drains, external uptime checks) and no host agents; records plan retention and log limits; logs needed beyond retention go to a Drain or exporter, or the gap is recorded | D06 §10; OBS-MON-001, -002, -003; SEC-LOG-002; PRIV-DATA-003 | **No retention number:** the project's owners set it |
| 10 | OBS-VERCEL-002 · MUST | Drain receivers verify `x-vercel-signature` (HMAC-SHA1, constant-time) and accept HTTPS only; drained data follows SEC-LOG-001 and the personal-data inventory; IP Address Visibility decided | SEC-INTEG-001; SEC-LOG-001; PRIV-DATA-002 | NOT_APPLICABLE without a project-operated drain receiver |
| 11 | INF-VERCEL-001 · MUST | Dated record of the hosted settings (plan, production branch and auto-assign, checks, rolling releases, protection, bypass names, hooks, environment-variable names and types, policies, fork protection, ignored build step, default duration, drains, production-capable members); otherwise UNVERIFIABLE, never PASS; updated after changes and rollbacks | SEC-ENV-002; INF-ENV-001; REL-DEPLOY-003; CICD-PIPE-008 | Same pattern as SEC-SUPA-012 (K060), from pilot 3's unverifiable hosted settings |
| 12 | INF-VERCEL-002 · MUST | Platform limits the design relies on (plan, per-function max duration, Fluid compute, regions, beta features) recorded with source and date; exceeding the plan is a finding; no assumed limits | INF-ENV-002; INF-COST-001, -002 | GAP-BE (D-56) allows a profile to record documented limits; **no project values are set** |
| 13 | INF-VERCEL-003 · MUST | Environment record lists Production, Preview, local, custom environments and branch-domain previews with branch tracking, domains and variable sources; staging that must not reach production uses its own credentials; a staged production deployment is never "staging" | INF-ENV-001; SEC-ENV-001 | — |

**Decision:** ☑ Approve all ☐ Approve with changes (list rule numbers) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-57).

## Other changes, made when the rules are approved

None of these is made yet. The draft lives in `discovery/` and nothing in `kb/` has changed.

| # | Change | Where |
|---|---|---|
| O1 | Move the draft to `kb/04-profiles/vercel.md`: rule Status `approved`, Note "Approved by … (D-57, Vercel profile approval pack)", front matter `status: approved`, `version: 1.0.0` (D-53 criteria). Add the catalog entry `{"id": "K064", "layer": "profile", "layer_order": 4, "path": "04-profiles/vercel.md", "title": "Vercel profile", "status": "written"}`. Concepts used: C012, C124, C125, C127, C146, C222, C223, C234, C241, C242, all already mapped elsewhere, so no concept disposition changes | `kb/00-meta/catalog.json`, `kb/04-profiles/vercel.md` |
| O2 | K061 Purpose: "the fourth is K064 (Vercel, D-57)"; `related` adds K064 | `kb/04-profiles/_profile-template.md` |
| O3 | K100: **CHK-NO-PROD-AUTODEPLOY** gains REL-VERCEL-001 as an enforced rule, with the Vercel definition: M2 evidence in the repository passes; a Vercel Git connection without M2 evidence is a finding; M1 or M3 needs the dated record, otherwise the hosted part is UNVERIFIABLE. New report-only **CHK-VERCEL-CONFIG**: a static read of `vercel.json` that checks `git.deploymentEnabled` for the production branch, `headers` present, `functions.maxDuration` against the recorded plan, deprecated `github.enabled` / `github.silent`, and an unpinned `vercel@latest` in pipeline files. `vercel.ts` is reported UNCLEAR unless the values are literals. New report-only **CHK-VERCEL-PUBLIC-ENV**: browser-prefixed names that look like secrets, in tracked env example files, source and the settings record (reuses the CHK-SERVICE-KEY-CLIENT approach). CHK-SEC-HEADERS row cites SEC-VERCEL-004. Each check stays report-only until two runs on real repositories have every result triaged | `kb/07-checks/check-catalog.md`, `consolidation-plan.md` §6.1, `kb/tools/check_project.py` (implementation is a separate task) |
| O4 | K111: Vercel CLI (Apache-2.0, free, verified 2026-11-18) as "Researched (K064)"; `vercel/repository-dispatch` (licence not verified); Vercel Observability and Drains as plan-priced platform features | `kb/08-references/tooling-catalog.md` |
| O5 | K026 "Rules that apply here" table: add REL-VERCEL-001 next to CICD-GHA-002; `related` adds K064. K047 and K049 `related` add K064 | `kb/02-lifecycle/release-deployment-and-rollback.md`, `kb/03-standards/observability-and-monitoring.md`, `kb/03-standards/environments-and-infrastructure.md` |
| O6 | Gap register profile backlog: item 1 "Hosting provider" moves to **Done (D-57)**: K064 took monitoring for the hosting environment (OBS-VERCEL-001), production deploy gates (REL-VERCEL-001), platform limits (INF-VERCEL-002) and hosted settings (INF-VERCEL-001). Next.js and Deno stay | `discovery/gap-register.md` |
| O7 | Decision log entry D-57; K000 lists K064 | `discovery/decision-log.md`, `kb/00-meta/` index |
| O8 | Playbooks K071–K073 already load matching profiles (D-47 A8), so no playbook change is needed: a Vercel project now gets K064 | — |

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-57).

## Not in this profile

- **CI pipelines:** they stay in K062 (GitHub Actions). REL-VERCEL-001 M2 and M3 rely on CICD-GHA-002 for the approval step.
- **Next.js and Deno:** separate profiles in the backlog (D-56). Framework rules on browser-exposed variables, CSP in framework config, server actions and middleware go there.
- **Vercel Firewall, WAF, Bot Protection, BotID, Attack Mode, Secure Compute, Static IPs, OIDC federation, Protected Git Scopes (Enterprise), Passport and Trusted IPs (Enterprise):** not in the sources or the pilots.
- **Storage and data products** (Blob, Edge Config, Marketplace databases), **cron jobs** (including `CRON_SECRET`), **Queues, Workflows, AI Gateway, Speed Insights, Web Analytics:** not researched. Cron jobs are the most likely to need a rule later.
- **Domains, DNS and certificates:** not researched.
- **Cost analysis:** K052 governs it. The prices quoted here are only those an official page states, and must be checked again before a cost analysis (INF-COST-002).
- **Your project's findings:** this profile gives the next audit something to check them against; it does not change them.
