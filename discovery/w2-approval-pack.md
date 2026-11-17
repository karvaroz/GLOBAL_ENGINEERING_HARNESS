# W2 Approval Pack — Security, Testing and CI Standards

**Prepared:** 2026-11-17 · **Applies to:** commit `ea1e780` on `main` · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-17, Q1–Q3 verified and applied (decision-log D-33)

This pack lists everything in wave W2 that needs a human decision before its rules can move from `draft` to `approved`. Rule text is copied verbatim from `kb/` by script, so what you approve here is exactly what is in the KB. It follows the same format as the [W1 pack](w1-approval-pack.md), approved as D-32.

## Summary

| Part | What | Count | Effort |
|---|---|---|---|
| A | **New content** — not in your 13 source prompts; requires a named approver | 1 rule + 1 mechanism note + the K110 mapping (3 open questions) | Read each carefully; answer the 3 questions |
| B | **Decision rules** — wording derived from your decisions | 8 | Check each matches what you decided |
| C | **Source rules** — restated from the source prompts | 75 | Skim; approve in bulk, list exceptions |
| | **Total W2 rules** | **84** | |

W2 rules by document:

| K-ID | Document | Rules |
|---|---|---|
| K032 | [Security Baseline](../kb/03-standards/security/security-baseline.md) | 16 |
| K033 | [Authentication and Sessions](../kb/03-standards/security/authentication-and-sessions.md) | 6 |
| K034 | [Authorization and Access Control](../kb/03-standards/security/authorization-and-access-control.md) | 6 |
| K035 | [Input Handling and Injection](../kb/03-standards/security/input-handling-and-injection.md) | 5 |
| K036 | [Secrets, Cryptography and Environments](../kb/03-standards/security/secrets-cryptography-and-environments.md) | 6 |
| K037 | [Supply-Chain Security](../kb/03-standards/security/supply-chain-security.md) | 4 |
| K038 | [Logging, Errors and Abuse Resistance](../kb/03-standards/security/logging-errors-and-abuse-resistance.md) | 7 |
| K045 | [Testing and Quality Assurance](../kb/03-standards/testing-and-quality-assurance.md) | 20 |
| K025 | [Independent Verification](../kb/02-lifecycle/independent-verification.md) | 6 |
| K062 | [GitHub Actions Profile](../kb/04-profiles/github-actions.md) | 8 |
| K110 | [External Standards Map](../kb/08-references/external-standards-map.md) | — (reference; mapping in Part A) |

Levels: 80 MUST, 4 SHOULD. Every rule is currently `Status: draft`.

**Reading note.** Many W2 rules are worded "Assess …" or "Verify …". That is deliberate (D-25): where a source only listed something to *consider* or *inspect*, the rule obliges the agent to assess it, not to require it of the project. Approving such a rule does not make the checked property mandatory.

**Not in this pack:** the pinned standard versions in K110 (already decided in D-17 / D-29, verified 2026-11-12); the WSTG v4.2 test-ID list and other K110 tables (copied verbatim from OWASP); the documents' own front-matter status; OUT-10 (Secure SDLC framework); W3 playbooks.

## How to fill this in

1. Tick one box per item. For **Approve with change** or **Reject**, write the change or reason in *Notes*.
2. Answer the three K110 questions (A3) by ticking one option each.
3. Part C can be approved in one tick; list any rule IDs you want to pull out.
4. Or reply in chat — e.g. "approve everything, take the recommendations" — and Claude fills this in for you.

### How approvals are applied

- Approved rules get `- **Status:** approved` **in `kb/` directly**; approved `origin: new` items also name the approver in their Note (checked by CHK-KB-PROVENANCE).
- The approved W2 files are then frozen in `gen_w2_docs.py`, as was done for W1 (D-32), so a rebuild cannot overwrite them.
- K110 answers are applied to the mapping table and its "needs human review" status line is replaced with the approval reference.
- The approval is logged in `discovery/decision-log.md` as D-33 and `kb_check.py` is re-run.

---

## Part A — New content (needs a named approver)

### A1 — CICD-GHA-004 · MUST — [K062 GitHub Actions Profile](../kb/04-profiles/github-actions.md)

> Provide secrets through GitHub encrypted secrets or environments, scoped to the jobs that need them (logging: SEC-LOG-001). Declare least-privilege `permissions` for the workflow token in every workflow.

- **Why it is new:** Least-privilege token permissions are new in W2 (derived from SEC-AUTHZ-003). Needs approver.
- **Based on:** D03§3; D06§6; D08§3A03; D11§5; D12§3B; decision-log D-14 (secret scoping)
- **Enforced by:** Workflow review. (E-DET)

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### A2 — Mechanism example in CICD-GHA-002 — [K062 GitHub Actions Profile](../kb/04-profiles/github-actions.md)

The rule itself comes from your sources (D06 §8, D-14) and is in Part C. Its **Note** adds a concrete mechanism that is new:

> No workflow deploys to production automatically. A production deployment job requires a manual human approval step.

- **Note under review:** Mechanism example (origin new, needs approval): a GitHub environment with required reviewers.

Approving this accepts "GitHub environment with required reviewers" as the recommended way to meet the rule. It stays an example, not the only allowed mechanism.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### A3 — K110 rule → standard mapping — [External Standards Map](../kb/08-references/external-standards-map.md)

The analyst mapped each W2 security rule to OWASP Top 10:2025 categories, ASVS 5.0.0 chapters and WSTG v4.2 test IDs. The mapping is new (none of the sources contains it) and is used when findings are reported against standards. It is at category / chapter level only; ASVS requirement-level IDs are not mapped yet.

<details><summary>Full mapping table (30 rows)</summary>

| Rule(s) | OWASP Top 10:2025 | ASVS 5.0.0 chapter | WSTG v4.2 |
|---|---|---|---|
| SEC-BASE-002 | A02 | V13 | WSTG-CONF-01…05, CONF-08…11 |
| SEC-BASE-003 | A02, A04 | V12, V3 | WSTG-CONF-07, CRYP-01, CLNT-07 (CORS) |
| SEC-BASE-004 | A02 | V14 | — (CONF-04 belongs to SEC-BASE-002) |
| SEC-BASE-005 | A02 | V14 | WSTG-ATHN-06 (browser cache) |
| SEC-BASE-013 | A02 | V13 | WSTG-CONF-01, CONF-05 |
| SEC-BASE-014 | A01, A05; API1–API10:2023 | V4 | WSTG-APIT-01 (GraphQL only) |
| SEC-BASE-015 | A02 | V13 | WSTG-INFO-01…10, CONF-06 |
| SEC-BASE-016 | A06 | V15 | — |
| SEC-AUTHN-001 | A07 | V6 | WSTG-ATHN-04 |
| SEC-AUTHN-002 | A07 | V6 | WSTG-ATHN-03 |
| SEC-AUTHN-003 | A07, A04 | V6, V11 | WSTG-ATHN-01…10 |
| SEC-AUTHN-004 | A07 | V6 | WSTG-IDNT-01…05 |
| SEC-SESS-001 | A07 | V7, V9 | WSTG-SESS-01…04, SESS-06…09 |
| SEC-SESS-002 | A01 | V3 | WSTG-SESS-05 |
| SEC-AUTHZ-001…005 | A01; API1, API3, API5:2023 | V8 | WSTG-ATHZ-02…04, IDNT-01 |
| SEC-AUTHZ-006 | A01 | V8 | — |
| SEC-INPUT-001…002 | A05, A08 (deserialization) | V1, V2 | WSTG-INPV-01…18, CLNT-01, ATHZ-01 (path traversal) |
| SEC-INPUT-003 | A01; API7:2023 | V1 | WSTG-INPV-19 |
| SEC-INPUT-004 | A05, A08 (review: A06?) | V5 | WSTG-BUSL-08, BUSL-09 |
| SEC-CLIENT-001 | A05 (review: A02/A06 for clickjacking) | V3 | WSTG-CLNT-01…06, CLNT-08…13 |
| SEC-SECRETS-001…002 | A04, A02 (review: D08 files secrets in repos under A03) | V13, V11 | — |
| SEC-ENV-001…002 | A02 | V13 | WSTG-CONF-02 |
| SEC-CRYPTO-001 | A04 | V11, V12, V14 | WSTG-CRYP-01…04, ATHN-01 |
| SEC-SUPPLY-001…003 | A03, A08 | V15 | — |
| SEC-SUPPLY-004 | — (licence compliance is not a Top 10 category) | — | — |
| SEC-LOG-001…002 | A09 | V16 | — |
| SEC-ERR-001 | A10 | V16 | WSTG-ERRH-01, ERRH-02 |
| SEC-ABUSE-001 | A06; API4:2023 | V2 | WSTG-ATHN-03, BUSL-05, BUSL-07 |
| SEC-BIZ-001 | A06; API6:2023 | V2 | WSTG-BUSL-01…07 |
| SEC-INTEG-001…002 | A08 | V4, V15 | WSTG-BUSL-03 |

</details>

**Three rows were left open by the analyst** (marked "review:" in the table). Top 10:2025 categories: A01 Broken Access Control · A02 Security Misconfiguration · A03 Software Supply Chain Failures · A04 Cryptographic Failures · A05 Injection · A06 Insecure Design · A07 Authentication Failures · A08 Software or Data Integrity Failures.

The suggestions below are based on how OWASP mapped the same CWEs in Top 10:2021 (unrestricted upload CWE-434 and clickjacking CWE-1021 under Insecure Design; hard-coded credentials CWE-798 under authentication failures). **They have not been checked against the 2025 CWE lists**; tick "verify first" if you want that done before deciding.

| # | Rule | Current | Options |
|---|---|---|---|
| Q1 | SEC-INPUT-004 (file upload/download) | A05, A08 (review: A06?) | ☐ Keep A05, A08 · ☑ **A05, A06, A08** *(suggested)* · ☑ Verify first → confirmed: CWE-434 is mapped to A06 |
| Q2 | SEC-CLIENT-001 (client-side, incl. clickjacking) | A05 (review: A02/A06 for clickjacking) | ☐ Keep A05 · ☑ **A05; A06 for clickjacking** *(suggested)* · ☐ A05; A02 for clickjacking · ☑ Verify first → confirmed: CWE-1021 is mapped to A06 |
| Q3 | SEC-SECRETS-001…002 (secrets in code/config) | A04, A02 (review: D08 files repo secrets under A03) | ☐ Keep A04, A02 · ☐ A04, A02, A03 (follow D08) · ☑ **Verify first** → result: **A07, A04, A02; A03 related** (CWE-798/259 → A07, CWE-321 → A04, CWE-260/547 → A02; A03 maps no secrets CWE) |

**Mapping as a whole:** ☑ Approve (with the answers above) ☐ Approve with change ☐ Reject — *Notes:* 

---

## Part B — Rules derived from your decisions

Check that each statement says what you decided. Where a decision changed the MUST/SHOULD grade, that is called out.

### K032 — [Security Baseline](../kb/03-standards/security/security-baseline.md)

#### SEC-BASE-001 · MUST

> Security work uses the external standards pinned in K110, at the versions recorded there:
>
> - OWASP Top 10:2025
> - OWASP API Security Top 10 2023
> - OWASP ASVS 5.0.0
> - CWE Top 25 2025
> - OWASP WSTG v4.2
> - OWASP Developer Guide, pinned by access date 2026-11-12 (D-29; replaces the archived Secure Coding Practices)
>
> Do not cite an unversioned standard.

- **Implements:** D-17 — Pin the latest editions, after online validation; D-29 — The OWASP Developer Guide is pinned by access date (2026-11-12)

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K038 — [Logging, Errors and Abuse Resistance](../kb/03-standards/security/logging-errors-and-abuse-resistance.md)

#### SEC-LOG-001 · MUST

> Logs never contain passwords, tokens, secrets or personal data. This is the single home for this rule.

- **Implements:** D-27 — Logs never contain passwords, tokens, secrets or personal data
- **Grade:** Grade **upgraded to MUST** by this decision (source D10 said "Avoid").

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K045 — [Testing and Quality Assurance](../kb/03-standards/testing-and-quality-assurance.md)

#### QA-STRAT-007 · MUST

> Every bug fix includes a regression test that fails before the fix and passes after it. An exception requires a waiver (K015).

- **Implements:** D-16 — Every bug fix MUST include a regression test
- **Grade:** Grade **upgraded to MUST** by this decision (source D10 §9 said SHOULD, "when practical"); exceptions need a waiver.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K025 — [Independent Verification](../kb/02-lifecycle/independent-verification.md)

#### AI-VERIFY-001 · MUST

> A code change is verified by an agent session or person other than its author. This extends GOV-AUTH-011 (review) to verification.

- **Implements:** D-03c — "In review" is mandatory for every code change

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

### K062 — [GitHub Actions Profile](../kb/04-profiles/github-actions.md)

#### CICD-GHA-003 · MUST

> Pin every third-party action to a full commit SHA.

- **Implements:** D-14 — The first profile to build is GitHub Actions

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### CICD-GHA-005 · SHOULD

> Use the free default toolchain (D-15 revised). Existing equivalent tooling satisfies this rule (D-28):
>
> - Gitleaks for secrets (organization accounts need a free licence key for gitleaks-action);
> - Semgrep CE for SAST (rules licensed for internal, non-SaaS use);
> - Dependabot plus the stack's native audit for dependencies;
> - CodeQL optionally, on public repositories only.

- **Implements:** D-15 — Code-quality tooling: free tools only (revised); D-28 — The K062 toolchain is SHOULD
- **Grade:** Grade **set to SHOULD** by this decision; existing equivalent tooling satisfies it.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### CICD-GHA-006 · MUST

> Protect the default branch: merging requires the CICD-GHA-001 checks to pass as required status checks.

- **Implements:** D-14 — The first profile to build is GitHub Actions

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

#### CICD-GHA-008 · MUST

> Quality gates block a merge when any of these is true:
>
> - a new lint, format or type violation compared with the default branch;
> - a new SAST finding at blocking severity;
> - a suppression added without a waiver;
> - a new critical dependency vulnerability;
> - an exposed secret;
> - a failing critical test;
> - a failing build.
>
> Existing violations are baselined, not hidden (GOV-PRIN-010).

- **Implements:** D-15 — Code-quality tooling: free tools only (revised)

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---

## Part C — Rules restated from the source prompts

These carry the grade their source wording implies (D-30). The **Sources** column points to the prompt sections (D01–D13, see `discovery/document-catalog.md`). CICD-GHA-002 appears here; only its Note is in Part A.

**Bulk decision:** ☑ Approve all Part C rules except those listed here: *none*

### K032 — [Security Baseline](../kb/03-standards/security/security-baseline.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| SEC-BASE-002 | MUST | Assess the security configuration:<br><br>- server and application configuration; - debug mode; - default credentials; - default files and administrative interfaces; - publicly exposed resources; - backup and temporary files; - environment configuration; - cloud and hosting configuration. | D03§3; D05§7; D06§6; D07§6; D08§3A02; D09§3(4.2); D10§5; D12§3B; D09 §3 4.2 | ☐ |
| SEC-BASE-003 | MUST | Assess transport and browser-facing configuration: HTTPS enforcement, TLS configuration, HTTP security headers, and the CORS policy. This rule is the single home for CORS. | D03§3; D05§7; D06§6; D07§6; D08§3A02; D09§3(4.2); D10§5; D12§3B; D09 §3 4.2 | ☐ |
| SEC-BASE-004 | MUST | Assess backup and recovery security: backup access, backup exposure, and the ability to restore. | D03§3; D05§7; D07§6; D08§4; D10§5; D12§3G | ☐ |
| SEC-BASE-005 | MUST | Assess cache isolation and whether sensitive data is cached (server, CDN or browser, including browser cache weaknesses). This rule is the single home for caching. | D08§4 | ☐ |
| SEC-BASE-006 | MUST | Every security finding records the following, using the `security` extension of K090:<br><br>- applicable references (CWE, OWASP Top 10:2025 category, ASVS 5.0.0 requirement, WSTG v4.2 test ID); - a realistic attack scenario; - exploitability and business impact; - impact on confidentiality, integrity and availability; - root cause; - remediation; - the regression tests required to prevent recurrence. | D06§6; D08§5P3; D09§7; D05 §7; D10 §5 | ☐ |
| SEC-BASE-007 | MUST | Use CVSS 4.0 only where a meaningful score can be established. Record the vector and the scoring assumptions. Never invent a score. | D09§7 | ☐ |
| SEC-BASE-008 | MUST | Keep three kinds of result separate: confirmed vulnerabilities, potential risks or code-quality weaknesses, and hardening recommendations. | D02§1; D03§1.9; D04§10; D07§14; D08§2; D09§1.6; D11§1; D12§4; D13§7; D09 §7; D03 §1 | ☐ |
| SEC-BASE-009 | MUST | Do not stop after automated scanners. Assess every applicable control even when it is hard to automate. | D09§5; D09§11; D09 §3 | ☐ |
| SEC-BASE-010 | MUST | Verify security with the techniques that apply:<br><br>- SAST; - software composition analysis; - secret scanning; - DAST, in authorized environments only (GOV-AUTH-003); - unit, integration, security and regression tests; - build and deployment checks. | D08§5P7; D08 §5 PHASE 7 | ☐ |
| SEC-BASE-011 | MUST | Assess security-sensitive operations end to end: trace each one from the frontend through the backend to the database. Identify entry points, trust boundaries, attack surfaces and the most important attack paths. | D08§9; D09§2; D11§8; D08§5P1; D08 §2 | ☐ |
| SEC-BASE-012 | MUST | Base security assessments on the actual architecture and code. A generic OWASP checklist without investigating the repository is not an assessment. | D03§3; D05§2.3; D05§4; D06§2; D08§4; D12§3; D08 §10; D09 §11 | ☐ |
| SEC-BASE-013 | MUST | Assess infrastructure and network exposure: publicly exposed services, server permissions, hosting configuration and HTTPS/TLS termination. | D03§3; D05§7; D06§6; D07§6; D08§3A02; D09§3(4.2); D10§5; D12§3B; D03 §3 Infrastructure and deployment; D08 §4 | ☐ |
| SEC-BASE-014 | MUST | Assess API security:<br><br>- authentication on protected endpoints; - authorization at resource and operation level; - request validation; - rate limits; - sensitive data exposure; - API key handling; - public versus private endpoints; - abuse and enumeration protection.<br><br>Map findings to the OWASP API Security Top 10 2023 (K110). The API engineering standard (K040) will reference this rule. | D03§3; D03 §3 API security; D08 §4; D08 §1 (API Security Top 10) | ☐ |
| SEC-BASE-015 | MUST | Assess information-gathering exposure:<br><br>- fingerprinting and technology identification (servers, frameworks, applications); - application entry points and execution paths; - architecture and infrastructure discovery; - exposed files, metafiles and metadata; - information leakage, including through search engines and page content; - HTTP methods allowed. | D08§5P1; D09§2; D11§8; D09 §3 4.1; D09 §3 4.2; WSTG v4.2 (K110) | ☐ |
| SEC-BASE-016 | MUST | Assess security design: missing security controls, abuse cases, sensitive workflows, insecure architectural decisions, and trust boundaries. The structured threat-modeling method will live in K039 (gap); until then, record these items as an assessment. | D08§9; D09§2; D11§8; D08 §3 A06 | ☐ |

### K033 — [Authentication and Sessions](../kb/03-standards/security/authentication-and-sessions.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| SEC-AUTHN-001 | MUST | Assess whether every protected endpoint and operation requires authentication. | D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D06 §6 Application security; D03 §3 API security | ☐ |
| SEC-AUTHN-002 | MUST | Assess the protection of authentication against brute force. | D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D05§7; D08§3A06; D09§3(4.10); D10§5; D12§3B; D06 §6 Application security; D09 §3 4.4 | ☐ |
| SEC-AUTHN-003 | MUST | Assess the authentication mechanisms:<br><br>- credential transport over encrypted channels; - default credentials; - password policy; - password storage (hashing); - MFA, where applicable; - password change, reset and account recovery workflows; - authentication bypass; - alternative authentication channels; - remember-password functions.<br><br>Browser cache weaknesses are assessed under SEC-BASE-005. | D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D05§7; D08§3A04; D09§3(4.9); D09 §3 4.4; WSTG v4.2 (K110) | ☐ |
| SEC-AUTHN-004 | MUST | Assess identity management:<br><br>- role definitions; - user registration; - account provisioning; - account lifecycle, including deactivation and reactivation; - identity verification; - account enumeration and guessable accounts (single home for enumeration); - username policy. | D03§3; D06§6; D07§6; D08§3A07; D09§3(4.3,4.4); D09 §3 4.3; D07 §4; WSTG v4.2 (K110) | ☐ |
| SEC-SESS-001 | MUST | Assess session and token management:<br><br>- token properties; - cookie security attributes; - session fixation; - exposed session variables; - logout and invalidation; - session timeout and expiration; - concurrent sessions; - session puzzling and hijacking; - JWT and token validation and expiration. | D05§7; D07§6; D08§3A07; D09§3(4.6); D09 §3 4.6; WSTG v4.2 (K110) | ☐ |
| SEC-SESS-002 | MUST | Assess CSRF protection on state-changing requests wherever the authentication mechanism is vulnerable to it (for example cookie-based sessions). | D05§7; D07§6; D08§3A07; D09§3(4.6); D06 §6 Application security ("CSRF protection where applicable"); D09 §3 4.6 | ☐ |

### K034 — [Authorization and Access Control](../kb/03-standards/security/authorization-and-access-control.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| SEC-AUTHZ-001 | MUST | Verify that authorization is enforced server-side on every sensitive operation, at both resource level and operation level. Being authenticated does not authorize access to a particular resource or operation. | D03§3; D07§5; D09§4; D10§5; D06§6; D06 §6 Application security | ☐ |
| SEC-AUTHZ-002 | MUST | Verify that the backend enforces every restriction the frontend shows. Frontend restrictions (hidden buttons, disabled routes, client-side checks) alone are not access controls. | D03§3; D07§5; D09§4; D10§5; D06§6; D09 §3 4.11 | ☐ |
| SEC-AUTHZ-003 | MUST | Grant least-privilege permissions to users, roles, service accounts, API keys and database roles. | D03§3; D07§5; D08§3A01; D09§3(4.5); D10§5; D06 §2; D06 §6 Application security | ☐ |
| SEC-AUTHZ-004 | MUST | Assess access control:<br><br>- role-based and attribute-based access control; - permission inheritance; - horizontal and vertical privilege escalation; - IDOR / BOLA and direct object access; - tenant isolation and cross-user / cross-organization data access; - protection of administrative functionality; - database-level access restrictions; - access after role changes and after account deactivation.<br><br>Directory traversal and file include are assessed under SEC-INPUT-002. | D03§3; D07§5; D08§3A01; D09§3(4.5); D10§5; D09 §3 4.5 | ☐ |
| SEC-AUTHZ-005 | MUST | For each protected operation, trace the request lifecycle. Determine the actual security boundary, the existing protections, any bypass possibilities and the related tests. Establish whether the caller is authorized for that specific resource and operation, not only whether the caller is authenticated. | D03§3; D07§5; D09§4; D10§5; D06§6 | ☐ |
| SEC-AUTHZ-006 | MUST | Assess database access controls:<br><br>- grants and privileges; - row-level security on every relevant exposed table where the database supports it; - policies and role boundaries; - privileged functions (for example PostgreSQL SECURITY DEFINER); - privilege escalation through the database; - database credentials and connection security. | D03§3; D06§6; D07§6; D08§4; D09§2; D12§3B; D03 §3 Database security | ☐ |

### K035 — [Input Handling and Injection](../kb/03-standards/security/input-handling-and-injection.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| SEC-INPUT-001 | MUST | Assess input validation at trust boundaries and output encoding for the context in which output is used. | D03§3; D06§6; D08§3A05; D09§3(4.7); D06 §6 Application security; D05 §7 | ☐ |
| SEC-INPUT-002 | MUST | Assess injection:<br><br>- SQL injection and unsafe queries; - NoSQL injection; - command injection; - LDAP injection; - server-side template injection; - reflected, stored and DOM-based XSS; - insecure deserialization; - path traversal and file include (single home); - HTTP parameter pollution. | D03§3; D06§6; D08§3A05; D09§3(4.7); D09 §3 4.7 | ☐ |
| SEC-INPUT-003 | MUST | Where the system makes outbound requests influenced by input, assess server-side request forgery (SSRF). | D03§3; D05§7; D07§6; D08§4; D09§3; D10§5; D12§3B | ☐ |
| SEC-INPUT-004 | MUST | Assess file upload and download security: validation, type and content checks, storage location, path handling, integrity, and malicious or unexpected files. | D03§3; D05§7; D06§6; D07§6; D08§4; D09§3; D10§5; D12§3B; D06 §6 Application security ("File upload validation"); D08 §3 A08 | ☐ |
| SEC-CLIENT-001 | MUST | Assess client-side security:<br><br>- DOM-based vulnerabilities; - JavaScript execution; - client-side storage; - clickjacking; - web messaging; - browser-side information disclosure; - client-side authorization assumptions.<br><br>CORS is assessed under SEC-BASE-003. | D09§3(4.11); D09 §3 4.11 | ☐ |

### K036 — [Secrets, Cryptography and Environments](../kb/03-standards/security/secrets-cryptography-and-environments.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| SEC-SECRETS-001 | MUST | Never commit secrets or credentials to source control, including history, and never hardcode them. For logs, see SEC-LOG-001. | D03§3; D06§6; D08§3A03; D11§5; D12§3B; D06 §2 principle 11; D03 §3 Secrets and configuration | ☐ |
| SEC-SECRETS-002 | MUST | Assess whether privileged keys (service-role, admin or server API keys) are exposed to clients or public configuration. Assess the handling of API keys, database credentials, private keys, tokens, environment secrets and deployment secrets. | D03§3; D06§6; D08§3A03; D11§5; D12§3B; D06 §6 Secret scanning; D06 §6 Supabase (service-role key exposure) | ☐ |
| SEC-SECRETS-003 | SHOULD | Manage secrets with a secrets manager that supports per-environment scoping, CI/CD authentication, rotation, access control and auditability. The product (for example Doppler, named in D11) is a profile decision. | D11§5; decision-log D-14 | ☐ |
| SEC-ENV-001 | MUST | Isolate environments:<br><br>- development never uses production credentials; - staging uses independent staging resources wherever possible; - access to production credentials is restricted. | D11§5 | ☐ |
| SEC-ENV-002 | MUST | Assess configuration risks: unsafe environment configurations, differences between production and development configuration, and overly permissive permissions. | D03§3; D06§6; D08§3A03; D11§5; D12§3B; D03 §3 Secrets and configuration | ☐ |
| SEC-CRYPTO-001 | MUST | Assess cryptography:<br><br>- encryption in transit and at rest; - password hashing; - weak algorithms; - insecure random number generation; - hardcoded keys; - key management, rotation and lifecycle; - TLS configuration; - insecure storage of credentials and tokens; - sensitive information exposure. | D05§7; D08§3A04; D09§3(4.9); D09 §3 4.9; D07 §6 | ☐ |

### K037 — [Supply-Chain Security](../kb/03-standards/security/supply-chain-security.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| SEC-SUPPLY-001 | MUST | Assess dependencies: known vulnerable packages, outdated dependencies, unmaintained libraries, dependency versions and lockfiles, package integrity, third-party scripts, and supply-chain risks. | D06§6; D08§3A03; D08§3A08; D06 §6 Dependency auditing | ☐ |
| SEC-SUPPLY-002 | MUST | Before merging, review dependency vulnerabilities. A change must not introduce a new critical security vulnerability unless a waiver covers it (K015). | D06§6; D08§3A03; D08§3A08; D05§6; D06§8; D10§4; D06 §8 quality gates | ☐ |
| SEC-SUPPLY-003 | MUST | Assess CI/CD pipeline security and build and deployment integrity, including untrusted updates. | D06§6; D08§3A03; D08§3A08 | ☐ |
| SEC-SUPPLY-004 | SHOULD | Inventory and audit dependency licences. | D10§1; D10§3 | ☐ |

### K038 — [Logging, Errors and Abuse Resistance](../kb/03-standards/security/logging-errors-and-abuse-resistance.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| SEC-LOG-002 | MUST | Assess security logging and alerting:<br><br>- authentication events; - authorization failures; - administrative actions; - suspicious activity; - auditing of sensitive operations; - audit trails; - log integrity; - alerting and monitoring. | D06§6; D08§3A09; D09§4; D10§13; D10 §5; D07 §6; D12 §3B | ☐ |
| SEC-ERR-001 | MUST | Assess how exceptional conditions are handled:<br><br>- unhandled exceptions; - fail-open behaviour; - improper error handling; - transaction failures; - resource exhaustion; - unexpected application states; - information disclosure through errors (stack traces, database errors, inconsistent error responses). | D08§3A10; D09§3(4.8); D09 §3 4.8 | ☐ |
| SEC-ABUSE-001 | MUST | Assess rate limiting and abuse prevention on exposed endpoints, including bypass of rate limits. | D03§3; D05§7; D06§6; D07§6; D08§3A06; D09§3(4.10); D10§5; D12§3B; D08 §4 | ☐ |
| SEC-BIZ-001 | MUST | Assess business-logic abuse:<br><br>- business-rule bypass; - workflow manipulation and invalid state transitions; - race conditions and time-of-check/time-of-use; - transaction abuse; - duplicate operations and submissions; - price, quantity and financial manipulation; - approval bypass.<br><br>Account enumeration is assessed under SEC-AUTHN-004. | D08§3A06; D09§3(4.10); D12§3D; D09 §3 4.10 | ☐ |
| SEC-INTEG-001 | MUST | Assess webhook authentication and signature verification. | D03§3; D08§3A08; D08§4; D03 §3 API security | ☐ |
| SEC-INTEG-002 | MUST | Assess data integrity and integration security: data tampering, third-party integrations, background jobs and queues, and external service integrations. | D03§3; D08§3A08; D08§4 | ☐ |

### K045 — [Testing and Quality Assurance](../kb/03-standards/testing-and-quality-assurance.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| QA-STRAT-001 | MUST | Design the testing strategy for the project's actual architecture. Inspect the existing testing tools and conventions before recommending new ones. | D03§6; D05§9; D06§7; D07§10; D10§9; D12§3F; D01§6; D06§3; D07§14; D13§6; D13§10 | ☐ |
| QA-STRAT-002 | MUST | Consider every applicable test level and record the reason for any level that is excluded:<br><br>- unit, integration, API, component, functional, end-to-end; - regression, security, authorization/permission, database, smoke; - performance, accessibility; - build validation and deployment verification. | D03§6; D05§9; D06§7; D07§10; D10§9; D12§3F | ☐ |
| QA-STRAT-003 | MUST | Identify critical business workflows and security-sensitive components, and cover them first with automated regression tests. Identify code that exists but has never been tested or executed. | D03§6; D05§9; D06§7; D10§9; D12 §3F | ☐ |
| QA-STRAT-004 | MUST | Measure coverage, but never treat a coverage percentage as proof of correctness. | D06§7 | ☐ |
| QA-STRAT-005 | MUST | Never replace working functionality with mocks just to make tests pass. | D06§7 | ☐ |
| QA-STRAT-006 | MUST | Tests never modify production data. Dynamic tests also follow GOV-AUTH-003. | D06§7; D07§14 | ☐ |
| QA-STRAT-008 | SHOULD | Every new feature has documented acceptance criteria and the appropriate automated tests. | D10§9 | ☐ |
| QA-STRAT-009 | MUST | Track whether each test is implemented (exists) separately from its result. Record results with the test_result vocabulary (K013): D10's "not executed" is NOT_RUN and "blocked by missing infrastructure" is BLOCKED. | D10§9; D07§3 | ☐ |
| QA-CASE-001 | MUST | Write test cases to K092: unique ID, requirement link, scenario, preconditions, test data, exact steps, verifiable expected result, priority, type (positive / negative / edge case), automation status, and result. | D07§3 | ☐ |
| QA-CASE-002 | MUST | Functional test design covers:<br><br>- core functionality; - business rules and validations; - forms and input validation; - CRUD operations; - API endpoints; - database operations; - calculations and workflows; - notifications and integrations; - file uploads and downloads; - search, filters, sorting and pagination; - error handling; - edge cases; - invalid, missing, duplicated and unexpected data; - concurrent operations; - state transitions; - data consistency. | D07§3 | ☐ |
| QA-PERM-001 | MUST | Build a role-permission matrix from the documented roles. For each role, record what it may view, create, edit, delete, approve, export and manage, and which records it may access (scoped by organization, ownership, assignment or other documented rules).<br><br>Test every permission positively and negatively, including:<br><br>- unauthorized attempts; - privilege escalation, horizontal and vertical; - direct URL access; - API access without permission; - access after a role change; - access after account deactivation; - cross-user and cross-organization access. | D07§5 | ☐ |
| QA-JRN-001 | MUST | For every user type, test complete end-to-end journeys with an expected outcome at each important step. Cover where applicable:<br><br>- first-time use; - registration and onboarding; - authentication and logout; - main workflows; - profile management; - data creation and updates; - approvals; - notifications; - documents; - financial transactions; - administration; - error and recovery; - account deactivation and reactivation. | D07§4 | ☐ |
| QA-SEC-001 | MUST | Each security test case states the attack scenario, execution method, expected secure behaviour, severity and evidence required. Together, the security tests cover the assessments in K032–K038. | D07§6; D09§5 | ☐ |
| QA-DATA-001 | MUST | Test data integrity:<br><br>- constraints and required fields; - foreign keys, unique constraints and relationships; - referential integrity; - transactions and rollbacks; - duplicate prevention; - concurrent updates; - data consistency; - soft and permanent deletes; - audit history; - data isolation; - migration compatibility; - backup and restoration.<br><br>Verify that a failed operation never leaves partial or inconsistent data. | D07§7 | ☐ |
| QA-API-001 | MUST | For every API endpoint and external integration, document:<br><br>- method; - authentication and permissions; - request and response schemas; - validation rules; - success and failure scenarios; - rate limits; - timeout, retry and idempotency behaviour; - logging and monitoring.<br><br>Test invalid tokens, missing permissions, malformed payloads, unexpected responses, service failures and integration outages. | D07§8 | ☐ |
| QA-NFR-001 | MUST | Define measurable non-functional tests where applicable: performance, load, stress, scalability, availability, reliability, accessibility, browser compatibility, mobile responsiveness, usability, error recovery and observability.<br><br>Use only documented thresholds. Record any missing target as requiring clarification, and never invent one. | D07§9; D03§5 | ☐ |
| QA-AUTO-001 | MUST | The automation strategy states:<br><br>- which tests belong at which level; - existing and missing coverage; - recommended tools (reusing existing ones first); - test data and environment requirements; - CI/CD integration; - execution frequency; - reporting and evidence storage.<br><br>Prioritize automation by business risk and regression impact. | D03§6; D05§9; D06§7; D07§10; D10§9; D12§3F | ☐ |
| QA-DEF-001 | MUST | Keep a defect and gap register covering:<br><br>- missing, ambiguous and untestable requirements; - missing acceptance criteria; - unimplemented functionality; - incorrect behaviour; - security and permission gaps; - missing tests; - integration risks; - technical dependencies; - environment blockers.<br><br>Each entry records severity, impact, the related requirement, the recommended action and the responsible area. | D07§11 | ☐ |
| QA-REL-001 | MUST | Before a release is called ready, evaluate at least these gates:<br><br>- critical requirements validated; - critical and high-priority tests passed; - no unresolved critical vulnerabilities; - role and permission tests passed; - data integrity validated; - critical journeys passed; - regression testing completed; - integration testing completed; - backup and recovery requirements validated; - known limitations documented; - required evidence available.<br><br>Never mark a release ready on assumptions or incomplete evidence. | D07§12; D06§8; D10§14 | ☐ |

### K025 — [Independent Verification](../kb/02-lifecycle/independent-verification.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| AI-VERIFY-002 | MUST | For every in-scope finding from an external review or audit, answer all of these with evidence:<br><br>1. Does the issue exist? 2. Is the original description accurate? 3. What is the root cause? 4. What is the actual impact? 5. Can it be reproduced or demonstrated? 6. Is there already a partial or complete fix? 7. Are there related problems that were not identified? 8. What evidence supports the conclusion? | D04§3 | ☐ |
| AI-VERIFY-003 | MUST | Give every external finding a validation_status (K013) with supporting evidence. Never ignore a finding silently, including false positives and already-fixed items. | D04§3; D04 §10 | ☐ |
| AI-VERIFY-004 | MUST | Do not limit verification to the supplied document. Review the relevant code independently, and record additional problems as new findings, each with concrete evidence. | D04§ROLE; D09§6; D04 §4 | ☐ |
| AI-VERIFY-005 | MUST | For every documented control:<br><br>- locate the implementation; - verify that it is active; - identify the applications and endpoints it covers; - inspect how it is enforced; - check for bypasses; - inspect the related tests; - record any gap between the documentation and the implementation.<br><br>Record the result as control_claim_status (K013). | D09§6; D07§1; D08§2; D09§1.3; D10§1; D12§4 | ☐ |
| AI-VERIFY-006 | MUST | A passing unit test does not by itself establish that a control is secure in production. Record the environment in which each verification happened (GOV-EVID-013). | D06§7; D09§6 | ☐ |

### K062 — [GitHub Actions Profile](../kb/04-profiles/github-actions.md)

| Rule | Level | Statement | Sources | Pull out? |
|---|---|---|---|---|
| CICD-GHA-001 | MUST | Run workflows on pull requests and relevant branches covering:<br><br>1. code quality; 2. security scanning; 3. dependency auditing; 4. automated tests; 5. build validation; 6. secret detection. | D05§6; D06§8; D10§4 | ☐ |
| CICD-GHA-002 | MUST | No workflow deploys to production automatically. A production deployment job requires a manual human approval step. | D06§8; decision-log D-14 | ☐ |
| CICD-GHA-007 | MUST | CI workflows run the same checks as the project's local check scripts, with clear output and meaningful exit codes. | D05§6; decision-log D-14 | ☐ |

---

## Sign-off

| | |
|---|---|
| Approver (name) | Karina Vargas Rios |
| Date | 2026-11-17 |
| Part A decisions and K110 answers recorded above | ☑ |
| Part B decisions recorded above | ☑ |
| Part C bulk decision recorded above | ☑ |

Once signed, ask Claude to "apply the W2 approval pack".
