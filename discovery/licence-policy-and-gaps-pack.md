# Licence Policy and Open Gaps — Decision Pack

**Prepared:** 2026-11-18 · **Decision ID if approved:** D-54 (licence policy, Part A); Part B items get their own decision IDs when you pick them up · **Approver:** Karina Vargas Rios · **Outcome:** pending. Nothing in this pack is approved or written into `kb/`.

This pack has two parts:

- **Part A** proposes a licence policy, so CHK-LICENSE (rule SEC-SUPPLY-004, K037) can run. K100 lists it as "Not run · Report-only · Needs a licence policy", and pilots 2 and 3 skipped it for that reason.
- **Part B** lists the 11 gaps that `gap-register.md` still has as "Partly open" or "Open". For each it gives options and a recommended next step. A short section scopes the three technology profiles that pilot 3's stack lacked.

**Not legal advice.** This pack describes engineering policy options. Anyone who ships software under these licences should confirm the policy with a qualified lawyer.

**Effort scale used in Part B:** **S** is one rule or one table, about one session. **M** is a document section with 3–8 rules, an approval pack and possibly a schema change, about 1–3 sessions. **L** is a new document such as a profile, with its own research and approval pack, about 3 or more sessions.

---

# Part A — Licence policy

## A.1 What your prompts and the KB say now

**Your prompts (all wording you wrote):**

| Source | Section | Says |
|---|---|---|
| D10 `# UNIVERSAL ENGINEERING EXCELLENCE.txt` | §1 Project discovery | Inventory "Dependencies and licenses." |
| D10 | §3 Code quality and engineering standards | Introduce tools such as "License auditing." |
| D06 `# MASTER PROMPT — GLOBAL ENGINEERIN.txt` | §8 Phase 6 CI/CD | "Use free/open-source solutions wherever practical." |
| D08 `# ROLE Senior Application Security.txt` | §8 Automated security tooling | "Prefer free and open-source solutions where practical." |

**No source names a licence, a licence category, an allow-list or a deny-list.** So any policy below is `origin: new` and needs your approval (consolidation rule 9; K001 §3). The source grade for licence auditing is SHOULD (SEC-SUPPLY-004, from D10 §1 and §3; concept C074).

**The KB now:**

| Where | What |
|---|---|
| K037 SEC-SUPPLY-004 · SHOULD | "Inventory and audit dependency licences." Verification: licence report. Check: CHK-LICENSE |
| K037 SEC-SUPPLY-006 · MUST | A new dependency's record includes its licence (checked against "the licence policy", which does not exist yet) |
| K087 dependency-record schema (D-51) | `licence` is a required string: "SPDX identifier or licence name". It is free text today |
| K100 | CHK-LICENSE · Not run · Report-only · "Needs a licence policy" |
| K111 | Licence-auditing candidates: Trivy (Apache-2.0), ScanCode Toolkit (Apache-2.0 code, CC-BY-4.0 data) and ORT (Apache-2.0), verified 2026-11-17. The **Security** table still lists Trivy as "not verified (OUT-14d)", which contradicts the D-44 row. K111 also warns that k6 is AGPL-3.0 |
| K015 GOV-EXC-001 / -007 | A waiver is needed only to depart from a **MUST** rule. Departing from a SHOULD rule needs only a recorded justification |
| K015 GOV-EXC-002 · MUST | A suppression added to scanner configuration, including ignore-file entries, must cite a valid waiver ID |

**Consequence for the waiver question.** SEC-SUPPLY-004 is a SHOULD rule, so a per-package licence exception would not need a waiver. Two things change that:

- To make waivers meaningful, the policy needs a **MUST** rule of its own. All three options below propose one, `SEC-SUPPLY-010` (the next free number in K037).
- Any ignore entry added to the licence scanner falls under GOV-EXC-002 in any case.

## A.2 Facts verified on 2026-11-18 (official pages only)

| Fact | Source (visited 2026-11-18) |
|---|---|
| SPDX License List **3.29.0**, released 2026-09-16. Every SPDX ID used below is on it. OSI-approved per the list: 0BSD, MIT, MIT-0, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, Zlib, BSL-1.0, Unlicense, BlueOak-1.0.0, Python-2.0, PostgreSQL, Unicode-3.0, MPL-2.0, EPL-2.0, CDDL-1.0, LGPL-2.1/3.0 (-only / -or-later), GPL-2.0/3.0, AGPL-3.0, OSL-3.0, EUPL-1.2. **Not** marked OSI-approved: CC0-1.0, PSF-2.0, SSPL-1.0, BUSL-1.1, Elastic-2.0, CC-BY-4.0, CC-BY-SA-4.0, CC-BY-NC-4.0, WTFPL | https://spdx.org/licenses/ |
| The SPDX exceptions list (3.29.0) includes Classpath-exception-2.0, LLVM-exception, GCC-exception-3.1 and Autoconf-exception-3.0. Exceptions are used with `WITH` in a licence expression | https://spdx.org/licenses/exceptions-index.html |
| The OSI list does **not** include SSPL, the Business Source License or the Elastic License | https://opensource.org/licenses |
| AGPL-3.0 §13: a modified version must "prominently offer all users interacting with it remotely through a computer network" its Corresponding Source | https://opensource.org/license/agpl-v3 |
| LGPL-3.0 §4: a Combined Work may use its own terms if they "effectively do not restrict modification" of the library. It needs notices, licence copies, and either relinkable object code or "a suitable shared library mechanism" | https://opensource.org/license/lgpl-3-0 |
| MPL-2.0 §3.2 and §3.3: Covered Software distributed in executable form must also be available in source form. A Larger Work may be distributed "under terms of Your choice" | https://opensource.org/license/mpl-2-0 |
| **Trivy**: the repository is Apache-2.0. Latest release **v0.76.2**, 5 Nov 2026 | https://github.com/aquasecurity/trivy (LICENSE, releases/latest) |
| **Trivy licence scanning**: `--scanners license`. Licences are mapped to Google licence-classifier categories with severities: forbidden CRITICAL, restricted HIGH, reciprocal MEDIUM, notice / permissive / unencumbered LOW, and unrecognised **UNKNOWN** ("it is recommended to check those unknown licenses as well"). Custom lists go in `trivy.yaml` under `license:` (`forbidden`, `restricted`, `reciprocal`, `notice`, `permissive`, `unencumbered`). `--ignored-licenses` drops licences from the results. `--license-full` also scans source and LICENSE files ("expensive"). Default confidence is 0.9 | https://github.com/aquasecurity/trivy/blob/main/docs/guide/scanner/license.md |
| **Trivy package coverage**: npm reads licences from `package-lock.json` v2 and later, and needs `node_modules` only as a fallback. Yarn, pnpm and Bun need installed packages. Composer reads them from `composer.lock`. **Dev dependencies are excluded by default** (npm, Yarn, pnpm, Bun, Composer) and are included with `--include-dev-deps`. There is no Deno page among the language coverage docs | https://github.com/aquasecurity/trivy/blob/main/docs/guide/coverage/language/nodejs.md; …/php.md; …/tree/main/docs/guide/coverage/language |
| **Trivy supply-chain compromise**: GHSA-69fq-xp46-6x23 (CVE-2026-33634, Critical, 21 Mar 2026). What was malicious: v0.69.4 binaries and images; v0.69.5 and v0.69.6 Docker Hub images; 76 of 77 `trivy-action` tags; all `setup-trivy` tags. Safe versions: v0.69.2 or v0.69.3; trivy-action v0.35.0; setup-trivy v0.2.6. Images referenced by digest were not affected. Advice: pin to commit SHAs or digests and verify with cosign | https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23 |
| **ScanCode Toolkit**: Apache-2.0, with CC-BY-4.0 for its reference data. It writes JSON, YAML, HTML, CycloneDX or SPDX. The repository page mentions no built-in policy feature | https://github.com/aboutcode-org/scancode-toolkit |

**Not verified:**

- Whether `deno.lock` carries licence data, and whether any free tool reports licences for Deno (`jsr:` / `npm:` / URL) dependencies.
- Whether `package-lock.json` always has a `license` field per package. Trivy's docs imply it does for v2 and later; the npm docs were not checked.
- ORT's current release; it was not re-checked.
- Legal interpretation in general, including whether browser-delivered JavaScript counts as "distribution". See the disclaimer above.

## A.3 Terms used in the options

| Term | Meaning here |
|---|---|
| **Shipped** | A runtime dependency that is in a release artifact: a server bundle or image, a client bundle sent to browsers, a mobile app, or a published library |
| **Network-served** | Shipped code that users reach over a network (SaaS). AGPL-3.0 §13 and SSPL apply here |
| **Dev-only** | Only in the build or test toolchain (lockfile dev section or `--include-dev-deps` delta) and verified absent from build output |
| **Tool** | A program run in CI or locally that is not a package dependency, for example a scanner from K111 |
| **Expression** | An SPDX licence expression. `A OR B` passes if any branch is allowed, and the record names the branch chosen. `A AND B` passes only if every part passes. `X WITH exception` is judged as its own entry |

## A.4 Options

### Option 1 — Permissive-only allow-list

| Field | Content |
|---|---|
| **Allow** | 0BSD, MIT, MIT-0, ISC, BSD-2-Clause, BSD-3-Clause, Apache-2.0, Apache-2.0 WITH LLVM-exception, Zlib, BSL-1.0, Unlicense, CC0-1.0, BlueOak-1.0.0, Python-2.0, PSF-2.0, PostgreSQL, Unicode-3.0 |
| **Review** | None. Everything not on the allow-list is denied unless a waiver covers it |
| **Deny** | Everything else, including MPL-2.0, LGPL-*, EPL-2.0 and CDDL-1.0 |
| **Unknown or missing** (no licence, `NOASSERTION`, Trivy UNKNOWN, free text) | Deny until a person identifies the SPDX ID and records it in the K087 record |
| **Dev-only** | Same lists. A dev-only package outside the allow-list needs a waiver |
| **Tools** | Out of scope. The tool's licence is recorded in K111, nothing more |
| **Waiver (K015)** | Every non-allowed package is a waiver against SEC-SUPPLY-010, scoped to `package@version`, with an expiry |
| **Pros / cons** | Simplest to apply. But common web dependencies such as MPL-2.0 or LGPL packages (axe-core is MPL-2.0, Pa11y LGPL-3.0 per K111) become waivers, so the waiver register fills with routine cases |

### Option 2 — Allow-list plus weak copyleft with conditions (recommended)

| Field | Content |
|---|---|
| **Allow** | Option 1's allow-list, plus GPL-2.0-only WITH Classpath-exception-2.0, GPL-3.0-only WITH GCC-exception-3.1 (runtime-library exceptions), and CC-BY-4.0 for **non-code** assets only (fonts, data, documentation) with attribution |
| **Review** (allowed after one recorded review per package) | MPL-2.0, EPL-2.0, CDDL-1.0, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LGPL-3.0-or-later, WTFPL, plus any OSI-approved licence not listed elsewhere. The conditions are listed after this table |
| **Deny for shipped code** | GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, AGPL-3.0-only, AGPL-3.0-or-later, OSL-3.0, EUPL-1.2, CC-BY-SA-4.0 (as code). **Not open source** (not OSI-approved per A.2): SSPL-1.0, BUSL-1.1, Elastic-2.0, CC-BY-NC-4.0 and any non-commercial or field-of-use clause |
| **Unknown or missing** | Never PASS. WARN while report-only. Once blocking, FAIL for shipped code until a person records the identified SPDX ID in the K087 record, after which the normal lists apply |
| **Dev-only** | Allow and Review lists apply as for shipped code. Strong copyleft (GPL-*, AGPL-*) is **allowed** when unmodified and not network-served to others. Non-open-source licences stay in Review (their use terms, not only distribution terms, can restrict you). Dev-only status must be shown, not assumed: the scan without `--include-dev-deps` is the shipped set |
| **Tools** | The same Review / Deny reading as dev-only, recorded in K111 when adopted (k6 AGPL-3.0: allowed as an unmodified internal tool) |
| **Waiver (K015)** | Only a **Deny** or an unresolved Unknown in shipped code needs a waiver against SEC-SUPPLY-010: `package@version`, justification, risk accepted, approver, expiry and review date (GOV-EXC-001, -006). A Trivy ignore entry must cite the waiver ID (GOV-EXC-002). An expired waiver makes the check fail again (GOV-EXC-003). A Review item needs no waiver; it needs the K087 record |
| **Pros / cons** | Matches how common web stacks look and keeps waivers for real risk. It needs one human review per weak-copyleft package, and a judgment of "unmodified" and "separable" |

**Conditions for the Review list:**

- **MPL-2.0, EPL-2.0, CDDL-1.0 (file-level copyleft):** the package is used unmodified, or its modified files are published. Licence notices ship with the artifact.
- **LGPL-*:** the library stays a separate, replaceable unit (dynamic linking or a separate module), with notices and licence copies. If it is bundled or minified into a client bundle, record how the relinking requirement is met, or treat it as Deny.
- **WTFPL and any other OSI-approved licence not listed elsewhere:** a person records the reading.

### Option 3 — Deny-list only, by distribution model

| Field | Content |
|---|---|
| **Allow** | Everything not denied |
| **Review** | None |
| **Deny** | Per the project's recorded distribution model. **Not distributed** (internal use only): SSPL-1.0, BUSL-1.1, Elastic-2.0, CC-BY-NC-4.0. **Network-served:** those four plus AGPL-3.0-*. **Distributed** (binaries, apps, client bundles, published libraries): those plus GPL-* and EUPL-1.2 |
| **Unknown or missing** | WARN only |
| **Dev-only** | Only the non-open-source licences are denied |
| **Waiver (K015)** | Only for a deny-list hit |
| **Pros / cons** | Least friction, and it reflects real exposure. But unknown and unusual licences pass silently, which conflicts with the evidence model (an unknown is labelled unknown, GOV-EVID-002; K060 SEC-SUPA-012 treats what cannot be read as UNVERIFIABLE, never PASS). It also depends on a distribution model that projects rarely write down |

### Recommendation

**Option 2.** Permissive licences pass; weak copyleft passes after one recorded review per package; strong, network and non-open-source licences are denied in shipped code unless a waiver covers them; and an unknown licence is never a PASS.

Option 2 also borrows one part of Option 3: the project records its **distribution model** (not distributed / network-served / distributed) in its licence-policy record. A project with no distribution and no network service may move GPL-* from Deny to Review **by recording that choice**. That record is a justification under GOV-EXC-007, not a waiver.

## A.5 How CHK-LICENSE would work under Option 2

| Aspect | Specification |
|---|---|
| **Rule** | New **SEC-SUPPLY-010 · MUST** (`origin: new`): "Every shipped dependency's licence is on the project's licence policy's allow-list, or reviewed under its conditions, or covered by a waiver. Unknown licences are resolved before release." SEC-SUPPLY-004 stays SHOULD and unchanged. |
| **Policy record** | One project file in `docs/registers/` (JSON, standard-library readable): `version`, `distribution_model`, `allow`, `review` (with conditions), `deny`, `dev_only` handling, and `approved_by` / `approved_at`. The KB ships Option 2 as the default content. A project may tighten it, but loosening it needs its own approval (GOV-PROF-003 spirit) |
| **Inputs** | (1) Saved scanner output: a Trivy JSON report for the shipped set (`--scanners license`, default without dev dependencies) and, optionally, a second report with `--include-dev-deps`. (2) As a standard-library fallback, the licence fields that `package-lock.json` v2+ and `composer.lock` carry. (3) The policy record. (4) K087 dependency records, where reviewed items record the condition met. (5) The waiver register (K089) |
| **Implementation** | In `kb/tools/check_project.py`, following the CHK-SUPA-ADVISORS pattern: the harness **triages saved output** and does not install or run Trivy itself (GOV-PRIN-005). Expressions are evaluated as in A.3. Trivy's `trivy.yaml` `license:` categories can mirror the policy (deny → `forbidden`, review → `restricted` / `reciprocal`, allow → `notice` / `permissive` / `unencumbered`) so a project's own CI gives the same answer |
| **Tools** | Trivy (K111, Apache-2.0, verified above) as the default scanner. ScanCode Toolkit (K111) for file-level detection where package metadata is missing, including vendored code. ORT stays an option for heavy setups. **Trivy use must follow SEC-SUPPLY-005 / CICD-GHA-003:** pin the binary or image by digest, or the action by commit SHA, and verify with cosign, because of the March 2026 compromise |
| **FAIL** | A shipped dependency on Deny with no valid waiver. A waiver that is expired or names another version. *(Once blocking:)* an Unknown in shipped code with no K087 identification |
| **WARN** | A Review-list licence with no K087 record of the condition. Unknown, missing or `NOASSERTION`. A licence-file / metadata mismatch found by `--license-full` or ScanCode. A dev-only package on Deny that is not shown to be absent from build output |
| **UNVERIFIABLE** | The package manager gives no licence data without installed packages (Yarn, pnpm, Bun without `node_modules`), or the ecosystem has no verified tool (Deno, A.2). Never reported as PASS |
| **NOT_APPLICABLE** | No package manifest or lockfile in the repository |
| **PASS** | Every shipped package is allowed, reviewed with a record, or waived |
| **Mode** | **Report-only first** (CICD-PIPE-005, K100). Condition for blocking: two runs on real repositories, with every WARN and FAIL triaged and the false-positive count recorded, as for the other project checks. FAIL then blocks merge; WARN never does |
| **Output** | A licence inventory: package, version, SPDX expression, list, shipped or dev, evidence source. This is the "licence report" SEC-SUPPLY-004 asks for and can be attached to the release record with the SBOM (SEC-SUPPLY-007) |

## A.6 Decisions

| # | Proposed | Choice made for you | Decision |
|---|---|---|---|
| L1 | Adopt a licence policy | **Option 2**, with the recorded distribution model | ☐ Option 1 ☑ Option 2 ☐ Option 3 ☐ Reject — *Notes:* Approved 2026-11-18 (D-54) |
| L2 | New rule SEC-SUPPLY-010 · MUST (A.5) | **MUST**, so waivers apply. SEC-SUPPLY-004 unchanged | ☑ Approve ☐ Approve as SHOULD ☐ Reject — *Notes:* Approved 2026-11-18 (D-54) |
| L3 | Unknown licences are never PASS: WARN while report-only, FAIL for shipped code once blocking | Stricter than Trivy's default (Trivy only reports UNKNOWN) | ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-11-18 (D-54) |
| L4 | Dev-only strong copyleft allowed if unmodified and not network-served | Non-open-source licences stay in Review even for dev-only | ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-11-18 (D-54) |
| L5 | CHK-LICENSE as specified in A.5, report-only, in `check_project.py`, triaging saved Trivy output plus a lockfile fallback | The harness does not run Trivy itself | ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved 2026-11-18 (D-54) |

**Other changes, made when L1–L5 are approved:**

| # | Change | Where |
|---|---|---|
| O1 | K100 CHK-LICENSE: "Not run · Report-only · Needs a licence policy" becomes "Report-only · implement first", with A.5's condition for blocking | `kb/07-checks/check-catalog.md` |
| O2 | K111: fix the contradictory "Trivy · not verified (OUT-14d)" row in the Security table. Add the GHSA-69fq-xp46-6x23 note (pin by digest or SHA, cosign, safe versions) and the dev-dependency default | `kb/08-references/tooling-catalog.md` |
| O3 | K087 `licence`: from "SPDX identifier or licence name" to an SPDX expression, with an optional `licence_review` object (list, condition met, reviewer). Fixtures added | `kb/06-schemas/dependency-record.schema.json` |
| O4 | K037: SEC-SUPPLY-010 and a policy-record section; SEC-SUPPLY-004 note points to it | `kb/03-standards/security/supply-chain-security.md` |
| O5 | CHK-SUPPRESSION-WAIVER: add Trivy's ignore and `--ignored-licenses` entries to the suppressions it inventories | `kb/tools/check_project.py` |

**Decision (O1–O5):** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-54). O2's contradiction and compromise note were already applied in D-53 step 2; only the dev-dependency default was added.

---

# Part B — Gaps

The source list is `gap-register.md` (as of 2026-11-17): 7 partly open and 4 open. Source citations use the D-ID and the archived file name in `archive/sources/`. Each gap ends with a decision line.

## B.1 Partly open

### GAP-SECREQ — Security requirements

| Field | Content |
|---|---|
| **KB has** | K039 turns threats into requirements. K032–K038 are mostly "Assess …" rules. K110 maps ASVS 5.0.0 at chapter level only ("ASVS requirement-level IDs are not mapped yet") |
| **Missing** | Choosing an ASVS level per project. Positive per-feature requirements ("the system MUST …") that implementers build to |
| **Source content** | ASVS is named as a reference only: D06 `# MASTER PROMPT — GLOBAL ENGINEERIN.txt` §2 Non-negotiable principles; D08 `# ROLE Senior Application Security.txt` §1 Primary objective; D03 `UNIVERSAL CODE QUALITY, SECURITY & ENGINEERING AUDIT.txt` "Infrastructure and deployment" ("Use applicable … OWASP ASVS controls as references"). "Security requirements" is listed as a topic in D05 `# MASTER PROMPT — BUILD A PROJECT-S.txt` §5 and D10 §11. **No level and no requirement text** |
| **Option a** | One new rule: each project records its chosen ASVS 5.0.0 level, with a reason, in its requirement register. Each feature that touches authentication, authorization, input, data or secrets gets security requirements as K093 requirement records citing ASVS requirement IDs and K039 threats. No default level is set for the project |
| **Option b** | Option a, plus a default level (for example L1 everywhere, L2 where personal or payment data is processed). This adds an invented threshold |
| **Leave open** | Keep "assess, then audit". Implementers keep having no positive specification (the harness impact named in `missing-coverage.md`) |
| **Recommended** | **Option a.** First verify ASVS 5.0.0 requirement IDs on the OWASP page and extend K110 to requirement level for the chapters used. **Effort M** |

**Decision:** ☑ a ☐ b ☐ Leave open — *Notes:* Approved 2026-11-18 (D-56)

### GAP-UXSPEC — UX/UI specifications

| Field | Content |
|---|---|
| **KB has** | K043 (UX/UI and design system) and K044 (accessibility), with the WCAG 2.2 AA areas from D13 |
| **Missing** | A UX spec format (screens, states, microcopy, error messages). A design-token specification. A component acceptance checklist. A usability-testing method. A WCAG 2.2 A/AA success-criteria checklist and a test method |
| **Source content** | D13 `# UNIVERSAL UXUI & USER EXPERIENCE.txt` §4 "Accessibility": "Evaluate applicable WCAG 2.2 AA requirements, including keyboard navigation, focus states, semantic markup, contrast, screen readers, form labels, and accessible feedback". §6 is the component and design-system review. D13 also has a usability heuristics section and a "simple wireframes or text-based examples" instruction (§9). D10 §8 lists design-system contents, including "Design tokens". **Usable for the checklist scope (AA, the named areas); nothing on spec formats or test methods** |
| **Option a** | Split the gap. (1) A WCAG 2.2 A/AA checklist as an INFO reference table in K044, built from the W3C Recommendation (verifiable, not invented), with an automated / manual column. (2) Leave spec format, tokens, component checklist and usability testing open and recorded |
| **Option b** | Option a, plus a minimal screen-spec template in `06-schemas/report-templates.md` (states, empty / error / loading, microcopy) |
| **Recommended** | **Option a (1).** It turns an existing MUST-level area into checkable items with little invention. **Effort S–M** (the table is long; it must be verified against w3.org) |

**Decision:** ☑ a ☐ b ☐ Leave open — *Notes:* Approved 2026-11-18 (D-56)

### GAP-API — API contracts

| Field | Content |
|---|---|
| **KB has** | K040: API-ENG-001 makes a project record its own conventions (versioning, errors, pagination). Contract-first is a rule |
| **Missing** | Prescribed conventions: a versioning scheme, an error format and a pagination style |
| **Source content** | Topics only. "Pagination" in D05 §8, D06 §9, D10 §6–7, D12 §E and D03 §5. "Inconsistent error responses" as a finding in D09 `# ROLE Senior Application Security 2.txt`. Test-side fields in D07 `# MASTER PROMPT — REQUIREMENTS TO C.txt` §8 (timeout, retry behaviour). **No preferred convention** |
| **Option a** | Close deliberately: change the register status to "closed by design: the project's own conventions (API-ENG-001)", with an INFO example (for example an RFC 9457 problem-details error format) that is not a requirement (GOV-PROF-004) |
| **Option b** | Prescribe defaults in a framework profile (for example the Next.js profile's route handlers) instead of the universal standard |
| **Recommended** | **Option a** now; b when a framework profile is written. **Effort S** |

**Decision:** ☑ a ☐ b ☐ Leave as is — *Notes:* Approved 2026-11-18 (D-56)

### GAP-DB — Database design

| Field | Content |
|---|---|
| **KB has** | K041 (audit-side rules, migrations through REL-DEPLOY-005). K060 adds PostgreSQL / Supabase rules (grants, RLS, DB-SUPA-001 concurrency, DB-SUPA-002 migrations) |
| **Missing** | Positive design rules: naming, keys, normalization, constraint policy and index review |
| **Source content** | Audit topics only. D10 §6: "Indexes", "Missing indexes". D12 `# UNIVERSAL PROJECT AUDIT & ENGINEE.txt` §C: "Constraints, indexes, and query performance". D07 §7: "Foreign keys". D05 §8: "Indexes". **Nothing prescriptive** |
| **Option a** | One rule in K041: "Record the project's database design conventions (naming, key strategy, constraint policy, index review trigger) in its owner artifact", like API-ENG-001. Values stay project-set |
| **Option b** | Leave universal design rules open. Put PostgreSQL defaults (for example constraints declared in the schema, foreign-key indexes reviewed) into K060 as a later amendment |
| **Recommended** | **Option a.** It mirrors the accepted API approach. **Effort S** |

**Decision:** ☑ a ☐ b ☐ Leave open — *Notes:* Approved 2026-11-18 (D-56)

### GAP-TEST — Test strategy

| Field | Content |
|---|---|
| **KB has** | K045, the strongest domain. D-26: coverage is never proof and is never a pass criterion (QA-STRAT-004) |
| **Missing** | Coverage expectations. Also a test-data standard, a flaky-test policy and a test-environment strategy (K045 "Known gaps") |
| **Source content** | D10 §9: "Define testing standards and coverage expectations" (asks, gives no number). D06 §7: "Measure coverage, but do not treat coverage percentage as proof of correctness". D07 §15 Final quality review: "Critical user journeys have end-to-end coverage". D09: "Calculate coverage using clearly defined denominators" (already GOV-EVID-011). **Usable for a qualitative expectation only** |
| **Option a** | A qualitative rule: each critical requirement (risk-ranked in the RTM) has at least one automated test at a stated level. Coverage percentage is reported, never gated. A project may set a number in its own documentation |
| **Option b** | Leave coverage numbers open for good (D-26), and add a flaky-test rule (quarantine with a waiver ID and an expiry) as the more useful small step |
| **Recommended** | **Option b.** Option a largely restates QA-STRAT-003, and flaky tests are a practical gap that GOV-EXC-002 can already support. **Effort S** |

**Decision:** ☐ a ☑ b ☐ Leave open — *Notes:* Approved 2026-11-18 (D-56)

### GAP-PRIV — Privacy

| Field | Content |
|---|---|
| **KB has** | K050: personal-data inventory, retention and deletion, classification, minimization, regulatory mapping and data-subject rights (D-36) |
| **Missing** | Consent management, privacy impact assessments and cross-border transfers |
| **Source content** | Names only. D05 §4 #16 "Privacy and data protection", D10 §5 "Privacy and data retention" and "Privacy auditing", D05 §10 "Privacy review", D08 privacy and sensitive data protection. "Cookie security" in D09 is a security item, not consent. **Nothing on consent, PIAs or transfers** |
| **Option a** | One "Assess …" rule in K050: when the regulatory mapping names a regime that requires consent, impact assessments or transfer safeguards, the project records how each is met. No regulation is interpreted in the KB |
| **Option b** | Leave open by design. These are legal and regime-specific, and the existing regulatory-mapping rule already routes them to the project |
| **Recommended** | **Option b**, recorded in the register as "closed by design: regime-specific, routed through K050 regulatory mapping". **Effort S** (register text only) |

**Decision:** ☐ a ☑ b — *Notes:* Approved 2026-11-18 (D-56)

### GAP-BE — Backend

| Field | Content |
|---|---|
| **KB has** | K055 rules for error handling, retries, idempotency and caching. It states that values are project-set |
| **Missing** | Concrete timeouts, retry counts, backoff and cache lifetimes |
| **Source content** | D03 §5 Phase 4: "Timeout handling", "Retry strategies". D07 §8: timeout and retry behaviour as test fields. D05 §8: "Cache invalidation". D07 §9: "Do not invent performance targets." **The sources forbid inventing the values** |
| **Option a** | Close deliberately: register status "closed by design (D07 §9)". Values belong in project documentation, informed by K046 measurement |
| **Option b** | Profiles may set platform defaults where the platform documents its own limits (for example a hosting provider's function timeout) |
| **Recommended** | **Option a**, with b applied naturally in the hosting-provider profile. **Effort S** |

**Decision:** ☑ a ☐ b — *Notes:* Approved 2026-11-18 (D-56)

## B.2 Open

### GAP-STORY — User stories and use cases

| Field | Content |
|---|---|
| **KB has** | K020 marks the gap. Requirements use the K093 record, and flows are journeys (QA-JRN-001, from D07 §4) |
| **Missing** | A story or use-case format, quality criteria and splitting |
| **Source content** | D07 §4 "User journey and end-to-end testing" (journeys per user type). D13 §3 Discovery first: "Identify application modules, screens, user roles, and workflows". D08 §A06 "Insecure design": "Abuse cases". D13 also warns "Do not invent application functionality, business rules, user roles". **Journeys and abuse cases are usable; there is no story format** |
| **Option a** | Optional fields on K093: `actor`, `goal`, `preconditions`, `main_flow`, `alternate_flows`, `abuse_cases`, and a link to a journey ID. This gives a use-case shape without a new artifact type |
| **Option b** | Leave open. Journeys plus K021 acceptance criteria already carry the information |
| **Recommended** | **Option a.** It fills the requirements-to-planning hand-off named in `missing-coverage.md` and reuses D07 and D08 wording. **Effort S–M** (schema, fixtures, K020 text) |

**Decision:** ☑ a ☐ b — *Notes:* Approved 2026-11-18 (D-56)

### GAP-FE — Frontend architecture

| Field | Content |
|---|---|
| **KB has** | K042: assessment rules. It states that architecture, state management and performance budgets are open |
| **Missing** | Application structure and routing, module boundaries, state management and performance budgets |
| **Source content** | D10 §2: "Frontend architecture", "State management" (things to review). D03 §5: "Large frontend bundles". D07 §9: "Do not invent performance targets. Extract documented thresholds … mark missing targets as requiring clarification". **Topics only; budgets explicitly may not be invented** |
| **Option a** | Close through a framework profile. The Next.js profile (B.3) states structure, server/client boundaries, data fetching and caching. Budgets stay project-set (QA-NFR-001) |
| **Option b** | One universal rule in K042: the project records its frontend architecture decisions (state ownership, routing, server/client split, budgets or "needs clarification") as ADRs (K023) |
| **Recommended** | **Both**, in order: b now (**S**), a with the Next.js profile (**L**, counted there) |

**Decision:** ☐ a ☐ b ☑ both ☐ Leave open — *Notes:* Approved 2026-11-18 (D-56)

### GAP-I18N — Internationalisation

| Field | Content |
|---|---|
| **KB has** | Nothing. No KB file mentions i18n, locales or localisation |
| **Missing** | Everything: externalised strings, locale formats, time zones, plural rules, right-to-left layout, Unicode handling |
| **Source content** | **None.** The only near item is D11 `# UNIVERSAL MASTER PROMPT — SYSTEM.txt` §7 "Use USD as the primary currency", which is about cost reporting, not product i18n |
| **Option a** | One "Assess …" rule in K042 or K043, applied only when the project serves more than one locale or time zone: strings externalised, locale-aware formatting, times stored in UTC, layout tested with long and right-to-left text. Otherwise NOT_APPLICABLE (GOV-PRIN-007) |
| **Option b** | Leave open by design until a pilot or project actually needs it (GOV-PROF-001 spirit: no guidance for a need not seen) |
| **Recommended** | **Option b.** No pilot needed it, and everything would be `origin: new`. Revisit when a multi-locale project appears. **Effort S** (register note) |

**Decision:** ☐ a ☑ b — *Notes:* Approved 2026-11-18 (D-56)

### GAP-CODE — Coding conventions

| Field | Content |
|---|---|
| **KB has** | Universal CQ rules (K031). Profiles: K062 GitHub Actions, K063 PHP (CQ-PHP-001, -002), K060 Supabase (SQL in privileged functions) |
| **Missing** | Conventions for every other stack, including TypeScript / JavaScript, which pilot 3 used |
| **Source content** | D05 §5 Phase 3 lists "Coding standards" per profile. D06 §4 names `docs/engineering/CODING-STANDARDS.md`. D06 §5 Phase 3 names "TypeScript compiler for TypeScript" and "ESLint for JavaScript/TypeScript". D10 §3: "Naming conventions", "Type safety". D12 §A: "Naming conventions and project organization". **TypeScript tooling is named directly** |
| **Option a** | Keep the gap closed per profile (D-14). Write TypeScript conventions in the Next.js and Deno profiles, or in a shared Node / TypeScript profile (listed as a candidate in the knowledge architecture) that both cite |
| **Option b** | Mark GAP-CODE "closed by design: per profile" in the register. Track missing stacks as a profile backlog instead of a gap |
| **Recommended** | **b now (S)**, plus **a** through B.3. A shared TypeScript profile avoids repeating `tsc` and ESLint rules in two profiles |

**Decision:** ☐ a ☑ b ☐ both — *Notes:* Approved 2026-11-18 (D-56)

## B.3 Unwritten profiles for pilot 3's stack (scope only)

Pilot 3 (`pilot-3-report.md` §5 item 8) found no profile for four parts of its stack. K060 is now written; these three remain. Each would follow K061: Purpose, Implements, and the eight GOV-PROF-002 sections, with NOT_APPLICABLE where justified. Nothing below is verified vendor fact: each profile needs its own research pass on official pages, as K060 and K063 had.

**Suggested IDs:** K064–K066 (free in the catalog's profile range today; confirm when writing).

| | Next.js | Deno | Hosting provider |
|---|---|---|---|
| **Applies when** | The project uses Next.js (GOV-PROF-001) | Deno runs project code, including edge functions | The project deploys through that provider; the profile is named after the actual provider when written |
| **Boundary** | TypeScript conventions in a shared Node / TypeScript profile or here (GAP-CODE). React-only guidance stays in K042 | Supabase-specific Edge Function auth stays in K060 SEC-SUPA-009; this covers the runtime | CI stays in K062; release gates in K026 |
| **Architecture** | Server/client component boundary; route handlers and server actions as public endpoints; caching of personalised data; middleware is not the only authorization | Module layout, import maps, `npm:` / `jsr:` / URL specifiers | Environments (preview vs production), regions, function and edge runtimes |
| **Coding standards** | `tsc` strict and ESLint (named in D06 §5), formatter | `deno lint`, `deno fmt`, `deno check` | NOT_APPLICABLE (configuration, not code), except config-as-code files |
| **Security** | Client-exposed env var prefixes never carry secrets (SEC-SECRETS-001); CSP and headers (SEC-BASE-003); XSS escape hatches (SEC-INPUT-001); server-action authorization (SEC-AUTHZ-001) | Least-privilege permission flags; lockfile and integrity; remote-import trust (SEC-SUPPLY-005) | Preview deployments protected and given no production secrets; env var scoping; Git-integrated production deploys gated (GOV-AUTH-006, CHK-NO-PROD-AUTODEPLOY); hosted settings recorded or UNVERIFIABLE (as K060 SEC-SUPA-012) |
| **Testing** | Unit, component and end-to-end per K045, with K111 candidates | `deno test`; edge-function tests are dynamic (GOV-AUTH-001) | Smoke test after deploy; rollback tested (K026) |
| **Performance** | Bundle size and rendering mode; budgets project-set (D07 §9) | Cold start, if measured | Platform limits recorded as project facts |
| **Tooling and checks** | CHK-LINT-FORMAT-TYPES, CHK-DEPS-VULN (npm audit), CHK-LICENSE (Trivy covers npm) | **Tooling gap:** Trivy has no Deno coverage page (A.2). Dependency-vulnerability and licence checks may be UNVERIFIABLE | CHK-NO-PROD-AUTODEPLOY (1 true positive in pilot 3); cost class under GOV-PRIN-021 (D11 §7) |
| **Compatibility** | Supported framework and runtime versions; end of life in the debt register (SEC-SUPPLY-009) | Supported Deno versions; the version the platform runs | Runtime versions the provider supports |
| **Pilot evidence** | The installed framework version had a known vulnerability that stopped the build (§3.4, waived for the task) | Edge-function tests needed tools that were not installed (§3.2) | High finding: no required gate before production (§3.2); 2 hosted settings unverifiable (§3.1) |
| **Source content** | D06 §5 (`tsc`, ESLint); D10 §2 frontend architecture | D06 §6 "Edge Function authentication"; D09 §2 "Serverless functions" | D06 §10 "Adapt monitoring to the actual hosting environment"; D05 §5 "Hosting environment"; D08 §A02 "Cloud and hosting security"; D11 §7 provider pricing |
| **Effort** | **L** | **M** (smaller surface; overlaps K060) | **M–L** (much of it is hosted settings to record) |
| **Expected origin** | Mostly `new`; tooling names `source` (D06 §5) | `new` | `new` |

**Suggested order:**

1. **Hosting provider first.** It holds the only High finding from pilot 3, and CHK-NO-PROD-AUTODEPLOY already exists.
2. **Next.js second.** It also closes most of GAP-FE and GAP-CODE for this stack.
3. **Deno third**, or folded into the Next.js / TypeScript work, after checking whether a licence and vulnerability tool exists for it.

**Decision:** ☑ Approve this order ☐ Different order: ___ ☐ Defer all — *Notes:* Approved 2026-11-18 (D-56)

## B.4 Summary of recommendations

| Gap | Recommended | Effort |
|---|---|---|
| GAP-SECREQ | Record the ASVS level, plus per-feature security requirements as K093 records (after K110 is extended to requirement level) | M |
| GAP-UXSPEC | WCAG 2.2 A/AA checklist, verified against W3C; leave the rest open | S–M |
| GAP-API | Close by design (project conventions) | S |
| GAP-DB | One "record your conventions" rule | S |
| GAP-TEST | Leave coverage numbers open; add a flaky-test rule | S |
| GAP-PRIV | Close by design (regime-specific) | S |
| GAP-BE | Close by design (D07 §9) | S |
| GAP-STORY | Optional use-case fields on K093 | S–M |
| GAP-FE | ADR rule now; Next.js profile later | S (+ L) |
| GAP-I18N | Leave open until needed | S |
| GAP-CODE | "Closed per profile" in the register; TypeScript through profiles | S (+ L) |
| Profiles | Hosting provider, then Next.js, then Deno | M–L, L, M |
