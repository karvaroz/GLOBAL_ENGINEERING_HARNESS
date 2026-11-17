# Outdated, Version-Sensitive and Incomplete Content

**Phase:** 3, Duplicate and Overlap Analysis (outdated recommendations)

## Method and limitations

- **No document carries a date, version or author.** All 13 files show a modification time of 2026-11-12 between 10:45 and 11:10. That reflects when the files were saved, not when they were written. Document age therefore cannot be established from evidence.
- **No web lookups were made.** This audit is read-only and offline, and the two URLs in D09 were not fetched.
- The "Reviewer knowledge" column records what I know as of my training data. It is **an assumption, not evidence**. Every row marked **VALIDATE** must be checked against the official source before the canonical KB pins the version.
- I found **no recommendation that is clearly obsolete or harmful.** The corpus is recent in style: it references OWASP Top 10:2025, CVSS 4.0, WCAG 2.2, Grafana Alloy and "SonarQube for IDE". The real risk is **unversioned references** that resolve differently across playbooks.

---

## 1. Version-sensitive external standards

| ID | Reference | Where (doc §heading) | As written | Reviewer knowledge (assumption) | Risk | Action |
|---|---|---|---|---|---|---|
| OUT-01 | OWASP Top 10 | D08 §1 PRIMARY OBJECTIVE, §3 SECURITY AUDIT SCOPE | "OWASP Top 10:2025" with A01 Broken Access Control … A10 Mishandling of Exceptional Conditions | The category list matches my understanding of the published 2025 edition | Low | **VALIDATE** names and order against owasp.org/Top10, then pin in K110 |
| OUT-02 | OWASP WSTG | D09 preamble | "Stable testing baseline: WSTG v4.2. Consult newer WSTG guidance where relevant" | v4.2 is the last numbered stable release I know of. A "latest" development branch exists. | Medium: test IDs (`WSTG-xxxx-NN`) may change between versions | **VALIDATE** current stable version; keep D09's own "identify version and maturity" rule |
| OUT-03 | OWASP Top 10, unversioned | D03 §3, D06 §2, D07 §6, D10 §5, D12 §3B | "OWASP Top 10", "OWASP guidance" | Could be read as 2021, where category numbers differ (e.g., Injection is A03 in 2021 and A05 in 2025) | **High** for cross-playbook finding aggregation | Pin to one version (see CF-17) |
| OUT-04 | OWASP ASVS, unversioned | D03 §3, D06 §2, D08 §1 | "OWASP ASVS" | ASVS 5.0 (2025) restructured chapters relative to 4.0.3 | Medium: requirement IDs differ between 4.x and 5.x | **VALIDATE** and pin; map rules to ASVS IDs in K110 |
| OUT-05 | OWASP API Security Top 10, unversioned | D03 §3, D08 §1 | "OWASP API Security Top 10" | Latest edition I know of is 2023 | Low to medium | **VALIDATE** and pin |
| OUT-06 | CWE Top 25, unversioned | D08 §1 | "CWE Top 25" | Republished yearly | Low | Pin the year |
| OUT-07 | CVSS | D09 §7 | "CVSS 4.0" | Current major version | Low | Pin; keep "do not invent scores" |
| OUT-08 | WCAG | D13 §4 | "WCAG 2.2 AA" | Current W3C Recommendation; WCAG 3 is still a draft | Low | Pin |
| OUT-09 | OWASP Secure Coding Practices | D06 §2, D08 §1 | Named as a reference | The original quick-reference guide is old. Its content is partly folded into other OWASP projects. | Medium (staleness) | **VALIDATE** whether it is still maintained; consider citing ASVS instead |
| OUT-10 | "Secure SDLC" | D06 §2 | Named as a principle, with no framework | Ambiguous. Could refer to NIST SSDF, OWASP SAMM, Microsoft SDL, etc. | Medium (ambiguity) | **DECIDE** which framework, if any |

## 2. Tool names and product status

| ID | Tool as written | Where | Reviewer knowledge (assumption) | Action |
|---|---|---|---|---|
| OUT-11 | "OWASP ZAP" | D03 §7, D08 §8, D09 §5 | ZAP left the OWASP organisation in 2023. It is now branded "ZAP" under a different sponsor. Functionally the same tool. | **VALIDATE**; rename to "ZAP" in the tooling catalog |
| OUT-12 | "SonarQube for IDE" | D03 §7 | Current name (formerly SonarLint) | None |
| OUT-13 | "Grafana Alloy" | D06 §10 | Current successor to Grafana Agent | None |
| OUT-14 | Semgrep, CodeQL, Gitleaks, Trivy, Dependabot, npm audit, Composer Audit, PHPStan, Ruff, mypy, ESLint, Prettier, PHP_CodeSniffer, EditorConfig | D03, D06, D08, D09 | All current as far as I know. Licensing and editions of some (e.g., Semgrep rule licensing, CodeQL use on private repositories) have changed over time. | **VALIDATE** licence and cost status when building the tooling catalog (C017 requires distinguishing free from paid) |
| OUT-15 | Doppler | D11 §5 | Active product. D11 itself requires live pricing research with dates (C251). | No staleness. Treat as a TECH profile (CF-14). |
| OUT-16 | SonarQube "Quality gates" | D06 §5 | Server editions and licensing have changed over time | **VALIDATE** if retained (CF-15) |

## 3. Practices the corpus does not reflect

These are omissions measured against what I believe current practice to be. They are **not outdated statements**: the corpus does not say anything wrong about them. They are listed here because the brief asks for "knowledge that requires validation against current best practices". Full detail is in `missing-coverage.md`.

| ID | Practice | Closest corpus content | Gap ref |
|---|---|---|---|
| OUT-17 | Security for LLM applications and AI agents (e.g., OWASP Top 10 for LLM Applications, prompt injection, tool-permission scoping, agent output validation) | None, even though the corpus targets an AI agent harness | GAP-AISEC |
| OUT-18 | Software supply-chain provenance (SBOM, artifact signing, build provenance levels, pinned CI actions) | D08 A03 / A08 bullets: "Package integrity", "CI/CD integrity", "Build and deployment integrity" | GAP-SUPPLY |
| OUT-19 | Service-level objectives and error budgets | D10 §13 "Define operational metrics and actionable alerts" | GAP-OBS |
| OUT-20 | Progressive delivery (feature flags, canary, blue-green) and expand/contract migrations | D10 §14 "Rollback procedures"; D01 mentions feature flags only as an audit object | GAP-REL |
| OUT-21 | Structured threat modeling (e.g., STRIDE, data-flow-diagram based) | D11 §8 "Identify trust boundaries…"; D08 A06 "Trust boundaries. Abuse cases." | GAP-TM |
| OUT-22 | Privacy regulation mapping (e.g., GDPR, CCPA) and data classification | Scattered "privacy", "data retention" bullets | GAP-PRIV |

## 4. Incomplete documents and sections

No document is truncated or empty. Every file ends with a complete final section, and all 13 were read in full. Incompleteness exists at **section level**:

| ID | Document | Location | Incompleteness | Impact |
|---|---|---|---|---|
| INC-01 | D05 | §4 PHASE 2 (22 standards), §11 | Lists 22 standards to *create* (incl. "Coding conventions", "API design", "Caching and data consistency", "Queues and asynchronous processing", "Error handling and reliability", "Code review", "Technical debt management", "Definition of Done") with **no content**. "Definition of Done" is named twice and never defined. | High: these are named obligations without substance |
| INC-02 | D06 | §4 PHASE 2 | Names 9 standards files (`CODING-STANDARDS.md`, `MONITORING-STANDARDS.md`, `AI-DEVELOPMENT-STANDARDS.md`, …) without content | High (same as INC-01) |
| INC-03 | D04 | §9 SCOPE AND EXCLUSIONS | 4 unfilled placeholders | Expected for a template. The harness must parameterize them. |
| INC-04 | D10 | §11 | "Define testing standards and coverage expectations" with no expectations given | Medium |
| INC-05 | D10 | §13 | "Incident procedures" is a single bullet | High (see GAP-IR) |
| INC-06 | D11 | §2, §10 | Diagram conventions described ("different visual styles") without a legend specification | Low |
| INC-07 | D13 | lines 265–267 | Unbalanced bold markup across a paragraph break | Cosmetic |
| INC-08 | D02 | §10 | Status "Done" listed with no definition, while "Verified" also exists | Medium (CF-03) |
| INC-09 | D09 | §9 | "Security coverage percentage" requires "clearly defined denominators" but does not define them | Medium |
| INC-10 | D07 | §9 | Non-functional tests deliberately carry no targets ("Do not invent performance targets") | By design. The KB needs a place for project-supplied targets. |

## 5. Validation checklist (for the human reviewer or a later online step)

- [ ] OWASP Top 10:2025 category names and order (OUT-01)
- [ ] Current stable WSTG version and test-ID scheme (OUT-02)
- [ ] ASVS target version and chapter IDs (OUT-04)
- [ ] OWASP API Security Top 10 edition (OUT-05)
- [ ] CWE Top 25 year (OUT-06)
- [ ] Status of OWASP Secure Coding Practices (OUT-09)
- [x] "Secure SDLC" reference framework, if any (OUT-10): none adopted (D-44)
- [ ] ZAP naming and ownership (OUT-11)
- [ ] Free vs paid status of each tool in the tooling catalog (OUT-14, OUT-16)
- [ ] OWASP guidance for LLM / agentic applications to adopt (OUT-17)

---

## 6. Online validation results (2026-11-12)

**Method:** official project pages were fetched directly. Where a secondary source was used, it is labelled. **Verified on: 2026-11-12.**

### 6.1 Standards

| ID | Item | Result | Status | Source |
|---|---|---|---|---|
| OUT-01 | OWASP Top 10:2025 | Released. The category names and order **match D08 exactly**: A01 Broken Access Control, A02 Security Misconfiguration, A03 Software Supply Chain Failures, A04 Cryptographic Failures, A05 Injection, A06 Insecure Design, A07 Authentication Failures, A08 Software or Data Integrity Failures, A09 Security Logging and Alerting Failures, A10 Mishandling of Exceptional Conditions. | **CONFIRMED** | top10.owasp.org/2025 |
| OUT-02 | OWASP WSTG | Latest stable is **v4.2**. v5.0 is in development and is not stable. | **CONFIRMED: pin v4.2** | owasp.org/www-project-web-security-testing-guide |
| OUT-03 | Unversioned Top 10 references | Resolved by D-17: pin 2025 | **RESOLVED** | — |
| OUT-04 | OWASP ASVS | **5.0.0**, published 30 May 2025. No newer version listed. | **CONFIRMED** | asvs.owasp.org |
| OUT-05 | OWASP API Security Top 10 | **2023** is the latest. No newer edition announced. | **CONFIRMED** | api-security.owasp.org |
| OUT-06 | CWE Top 25 | **2025** edition is current. Page last updated 29 Jan 2026. | **CONFIRMED: pin 2025** | cwe.mitre.org/top25 |
| OUT-07 | CVSS | **v4.0** (Nov 2023). No newer version announced. | **CONFIRMED** | first.org/cvss |
| OUT-08 | WCAG | **2.2** (5 Oct 2023; updated 12 Dec 2024). WCAG 3 is an early draft. | **CONFIRMED** | w3.org/WAI/standards-guidelines/wcag |
| OUT-09 | OWASP Secure Coding Practices | **Archived.** Content migrated into the **OWASP Developer Guide**. | **OUTDATED**: cite the OWASP Developer Guide (plus ASVS) instead | owasp.org/www-project-secure-coding-practices-quick-reference-guide |
| OUT-10 | "Secure SDLC" framework | Not web-validated. It is a choice of framework, not a version question. | **DECIDED** (D-44): no external framework adopted; the KB lifecycle layer is the secure SDLC (K110) | — |

### 6.2 Tools

| ID | Item | Result | Status | Source |
|---|---|---|---|---|
| OUT-11 | ZAP | Not an OWASP project since Aug/Sep 2023. Now branded "**ZAP by Checkmarx**", but remains an independent open-source project. The project states that "OWASP ZAP" is an outdated name. Latest stable is **2.17.0** (release date not shown on the download page). | **OUTDATED NAME**: rename to "ZAP" in D03, D08 and D09 content | zaproxy.org/download; zaproxy.org/docs/nowaspzap |
| OUT-12 | SonarQube for IDE | Not re-checked | NOT RE-CHECKED (low risk) | — |
| OUT-13 | Grafana Alloy | Not re-checked | NOT RE-CHECKED (low risk) | — |
| OUT-14a | Semgrep CE | Engine is under **LGPL 2.1**. Semgrep-maintained rules are under the **Semgrep Rules License v1.0**, which restricts use to internal, non-competing, non-SaaS contexts. Cross-file taint analysis is reported (secondary sources) to need the paid platform. | **CONSTRAINT**: K111 must record the rules-licence restriction | semgrep.dev/docs/faq/overview; semgrep.dev/blog/2024/important-updates-to-semgrep-oss |
| OUT-14b | CodeQL | Free for public repositories. Private repositories need **GitHub Code Security**, which is paid; GHAS was unbundled in April 2025. Per-committer pricing differs between sources and is **unverified**. | **COST**: paid on private repos | secondary sources (toolradar, konvu) |
| OUT-14c | Gitleaks | CLI is under the **MIT** licence. The **gitleaks-action needs a free licence key for organisation accounts.** | **CONFIRMED, with a setup note** | github.com/gitleaks/gitleaks; github.com/gitleaks/gitleaks-action |
| OUT-14d | Trivy, Dependabot, npm audit, Composer Audit, PHPStan, Ruff, mypy, ESLint, Prettier, PHPCS | Not re-checked | NOT RE-CHECKED | — |
| OUT-16 | SonarQube editions | See the table below | **CONSTRAINT**: affects D-15 | sonarsource.com/plans-and-pricing; sonarsource.com/products/sonarqube/downloads |

**OUT-16 detail: SonarQube editions**

| Edition | Cost | What the pages say |
|---|---|---|
| SonarQube Cloud **Free** | Free | Private projects up to 50k LOC. PR analysis on this tier is **not confirmed** by the page. |
| SonarQube Cloud **Team** | From **$34/month** | Up to 100k LOC; analysis "on every pull request" |
| SonarQube Server **Community Build** | Free, open source | **Branch and PR analysis, and quality-gate status on PRs, are listed only under the paid Developer edition.** |
| SonarQube Server **Developer / Enterprise / Data Center** | Paid, per instance per year by LOC | No figures shown |

### 6.3 AI / LLM / agent security standards (inputs for gap K054)

| ID | Item | Result | Status | Source |
|---|---|---|---|---|
| OUT-17a | OWASP Top 10 for LLM Applications | OWASP announced a **2026 edition** on 1–2 Sep 2026. The LLM Top 10 landing page still shows the 2025 edition. | **CONFLICTING OFFICIAL PAGES**: re-check before pinning | genai.owasp.org/llm-top-10; genai.owasp.org/2026/09/01/… |
| OUT-17b | OWASP Top 10 for Agentic Applications | **2026 edition**, released 9–10 Dec 2025. Categories ASI01–ASI10 (e.g. ASI01 Agent Goal Hijack, ASI02 Tool Misuse, ASI03 Identity & Privilege Abuse). | **CONFIRMED** (ASI10 name not captured) | genai.owasp.org/2025/12/09/… |
| OUT-17c | Agent Control Standard (ACS) | Donated to the OWASP GenAI Security Project in Sep 2026; covers runtime enforcement. Version not stated. | **NEW**: candidate source for K054 | genai.owasp.org/2026/09/01/… |
