---
id: K110
title: External Standards Map
layer: reference
domains: [SEC, UX-A11Y, GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.3.1
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: []
related: [K032, K044, K057, K072, K073, K085, K086]
sources: [decision-log D-17, outdated-content.md §6, wstg v4.2 checklist/checklist.json, decision-log D-82, decision-log D-84, OWASP/Top10 commit 3a31f35, OWASP/CheatSheetSeries commit 9b44ea2, decision-log D-117]
supersedes: []
---

# External Standards Map

## Purpose

This is the single place where external standards are pinned and mapped (D-17). Standards and playbooks cite these versions and never restate them. Reference layer: a leaf with no dependencies.

## Pinned versions (`verified_on: 2026-11-12`)

| Standard | Pinned version | Verified source | Notes |
|---|---|---|---|
| OWASP Top 10 | **2025** | top10.owasp.org/2025; github.com/OWASP/Top10 commit `3a31f35` (2026-09-24), category pages `2025/docs/en/A01…A10_2025-*.md` (verified_on 2026-12-22) | Category names below. CWE → category data file below (D-84) |
| OWASP API Security Top 10 | **2023** | api-security.owasp.org | Categories below |
| OWASP ASVS | **5.0.0** (30 May 2025) | asvs.owasp.org; github.com/OWASP/ASVS release tag `v5.0.0_release` (commit `5cf9b03`), CSV SHA-256 `6124dba176dc563f66363a11ae0c47f9b86b8a4a84c66a793670bd196ed86cd5` (verified_on 2026-11-18) | CC BY-SA 4.0. Chapters, inventory and requirement mapping below (D-60) |
| OWASP WSTG | **v4.2** | wstg.owasp.org/v4.2; github.com/OWASP/wstg tag v4.2 `checklist/checklist.json` | v5.0 in development; `master` already uses different IDs (e.g. WSTG-INJT instead of WSTG-INPV). Do not mix the two. v5 not released as of 2026-12-22 (latest tag v4.2): re-check the tags of OWASP/wstg whenever K110 is reviewed. Moving to v5 needs its own decision, because the IDs change K073, the K090 field `wstg_4_2` and every mapping row (D-84). |
| CWE Top 25 | **2025** | cwe.mitre.org/top25 | — |
| CVSS | **4.0** | first.org/cvss | — |
| WCAG | **2.2**, level AA | w3.org/WAI/standards-guidelines/wcag; https://www.w3.org/TR/WCAG22/ (verified_on 2026-11-18) | WCAG 3 is a draft and is not used. Recommendation of 12 December 2024 (first published 5 October 2023); 4.1.1 removed. K044 holds the A/AA checklist (D-59) |
| OWASP Developer Guide | **accessed 2026-11-12** | owasp.org | Has no version numbers. Pinned by access date (D-29), an explicit exception to D-17. Replaces the archived Secure Coding Practices (OUT-09). |
| OWASP Cheat Sheet Series | **commit `9b44ea2`** (master, 2026-12-21) | github.com/OWASP/CheatSheetSeries, commit 9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0, licence CC-BY-SA-4.0 (GitHub API, verified 2026-12-22) | Implementation guidance for security rules. Cited by sheet name and link only; no text copied (CC BY-SA). Pinned under D-82. Per-rule citations: "Rule → Cheat Sheet mapping" below (D-84, which supersedes D-82's deferral) |
| OWASP Top 10 for Agentic Applications | **2026** (published 9 Dec 2025) | genai.owasp.org (publication date); entry titles verified 2026-11-18 against the official document ("Version 2026, December 2025", genai.owasp.org resource download) | Used by K054. Entries below. |
| OWASP Top 10 for LLM Applications | **2026** (published 4 Aug 2026) | github.com/GenAI-Security-Project/GenAI-LLM-Top10, verified 2026-11-17 | Used by K054. Entries below. Resolves OUT-17a: the genai.owasp.org list page still showed 2025 entries; the project repository is authoritative. Do not mix 2025 and 2026 IDs. |

## Compliance catalog (D-117)

The standards and frameworks that K085 decides on for a project (GOV-COMP-001). It holds numbers, titles, editions and the harness's own conditions, never the text of a licensed standard (GOV-COMP-004). The conditions are the harness's proposals. Laws are not listed here: they belong to the project's obligations register (LEGAL-OBL-001) and to jurisdiction references such as K115.

- **Use:** CHECK entries are assessed when their condition holds. SELECT entries are assessed only when the owner or a contract asks. REFERENCE entries hold vocabulary or concepts and never produce a result.
- **Status:** `confirmed` when a person has checked the edition on the official page, or when the "Pinned versions" table above already holds it; "Verified on" gives the date. Otherwise `unconfirmed`. An unconfirmed entry still gets a decision and is reported with that label, but no result is presented as a result against it. "As pinned" in the last column means the source is in that table; the edition must be the same in both.
- **No rule yet:** the entry can apply, but the harness has no rule to assess it. The report says so.
- **Mapping:** to documents or rules as a whole. Clause numbers are added only after a person with a licensed copy confirms them.

| ID | Entry | Type | Edition | Status | Verified on | Use | Applies when | Assessed by | Official page |
|---|---|---|---|---|---|---|---|---|---|
| owasp-top10 | OWASP Top 10 | framework | 2025 | confirmed | 2026-12-22 | CHECK | A web application or API | K072 | As pinned |
| owasp-api | OWASP API Security Top 10 | framework | 2023 | confirmed | 2026-11-12 | CHECK | An API | K072 | As pinned |
| owasp-asvs | OWASP ASVS | framework | 5.0.0 | confirmed | 2026-11-18 | CHECK | A web application or API | K072 | As pinned |
| owasp-wstg | OWASP WSTG | framework | 4.2 | confirmed | 2026-11-12 | CHECK | A web application with an authorized test environment | K073 | As pinned |
| owasp-llm | OWASP Top 10 for LLM Applications | framework | 2026 | confirmed | 2026-11-17 | CHECK | An LLM feature | K054 Part B | As pinned |
| owasp-agentic | OWASP Top 10 for Agentic Applications | framework | 2026 | confirmed | 2026-11-18 | CHECK | An agent feature | K054 Part B | As pinned |
| wcag | WCAG, level AA | standard | 2.2 | confirmed | 2026-11-18 | CHECK | A user interface | K044 | As pinned |
| iso-27001 | ISO/IEC 27001, security management requirements | standard | 2022 with Amd 1:2024 | unconfirmed | — | CHECK | Always, for its technical part | K032 to K039, K027, K047, K049 | iso.org/standard/27001 |
| iso-27002 | ISO/IEC 27002, security controls | standard | To confirm: 2022 | unconfirmed | — | CHECK | With iso-27001 | K032 to K039, K027, K047, K049 | iso.org/standard/75652.html |
| iso-27017 | ISO/IEC 27017, cloud security controls | standard | 2026 | unconfirmed | — | CHECK | Cloud hosting | K034, K036, K049 | iso.org/standard/27017 |
| iso-27018 | ISO/IEC 27018, personal data in public clouds | standard | 2025 | unconfirmed | — | CHECK | The project processes personal data in the cloud on behalf of others | K036, K050 | iso.org |
| iso-27701 | ISO/IEC 27701, privacy management | standard | 2025 | unconfirmed | — | CHECK | Personal data | K050, LEGAL-OBL-001 to LEGAL-OBL-003 | iso.org/standard/27701 |
| iso-27090 | ISO/IEC 27090, security threats to AI systems (guidance) | standard | 2026 | unconfirmed | — | CHECK | An AI feature | K054 Part B | iso.org/standard/27090 |
| iso-42001 | ISO/IEC 42001, AI management systems | standard | To confirm: 2023 | unconfirmed | — | CHECK | An AI feature, for its technical part | AI-GOV-001 to AI-GOV-003, K054 Part B | iso.org/standard/42001 |
| iso-23894 | ISO/IEC 23894, AI risk management | standard | To confirm: 2023 | unconfirmed | — | CHECK | An AI feature, for its technical part | AI-GOV-001 to AI-GOV-003, K054 Part B | iso.org/standard/77304.html |
| iso-25010 | ISO/IEC 25010, product quality model | standard | To confirm: 2023 | unconfirmed | — | CHECK | Always; groups results from other audits | K031, K044 to K046 | iso.org/standard/25010 |
| nist-800-218 | NIST SP 800-218, Secure Software Development Framework | framework | 1.1 | unconfirmed | — | CHECK | Always | K020 to K027, K037, K048 | csrc.nist.gov/pubs/sp/800/218/final |
| iso-29500-1 | ISO/IEC 29500-1, Office Open XML | standard | To confirm: 2016 or 2026 | unconfirmed | — | CHECK | The project creates or reads DOCX, XLSX or PPTX files | No rule yet | iso.org/standard/85626.html |
| iso-14496-22 | ISO/IEC 14496-22, Open Font Format | standard | 2026 | unconfirmed | — | CHECK | The project processes or distributes fonts | No rule yet | iso.org/standard/14496-22 |
| iso-27034-1 | ISO/IEC 27034-1, application security | standard | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org |
| iso-27035-1 | ISO/IEC 27035-1, incident management | standard | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org |
| iso-5338 | ISO/IEC 5338, AI system life cycle | standard | To confirm: 2023 | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org/standard/81118.html |
| iso-12207 | ISO/IEC/IEEE 12207, software life cycle processes | standard | 2026 | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org/standard/90219.html |
| iso-5055 | ISO/IEC 5055, automated source code quality | standard | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org |
| iso-29119-1 | ISO/IEC/IEEE 29119-1, software testing | standard | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org |
| iso-42010 | ISO/IEC/IEEE 42010, architecture description | standard | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org |
| iso-20000-1 | ISO/IEC 20000-1, service management | standard | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org |
| iso-22301 | ISO 22301, business continuity | standard | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | iso.org |
| nist-csf | NIST Cybersecurity Framework | framework | 2.0 | unconfirmed | — | SELECT | Requested | Mapped when first requested | nist.gov/cyberframework |
| nist-ai-rmf | NIST AI Risk Management Framework | framework | 1.0 | unconfirmed | — | SELECT | Requested | Mapped when first requested | nist.gov/itl/ai-risk-management-framework |
| cis-controls | CIS Controls. Use in client services may need a CIS membership: check its terms first | framework | 8.1 | unconfirmed | — | SELECT | Requested | Mapped when first requested | cisecurity.org/controls |
| owasp-samm | OWASP SAMM | framework | 2 | unconfirmed | — | SELECT | Requested | Mapped when first requested | owaspsamm.org |
| mitre-atlas | MITRE ATLAS, threats to AI systems | framework | To confirm | unconfirmed | — | SELECT | Requested | Mapped when first requested | atlas.mitre.org |
| iso-27000 | ISO/IEC 27000, overview of the 27000 family | standard | 2026 | unconfirmed | — | REFERENCE | Never assessed | None | iso.org/standard/27000 |
| iso-22989 | ISO/IEC 22989, AI concepts and terminology | standard | 2022 | unconfirmed | — | REFERENCE | Never assessed | None | iso.org |
| iso-29100 | ISO/IEC 29100, privacy framework | standard | To confirm | unconfirmed | — | REFERENCE | Never assessed | None | iso.org |
| iso-7498-1 | ISO/IEC 7498-1, OSI reference model | standard | 1994 | unconfirmed | — | REFERENCE | Never assessed | None | iso.org |

## OWASP Top 10:2025

| ID | Category |
|---|---|
| A01 | Broken Access Control |
| A02 | Security Misconfiguration |
| A03 | Software Supply Chain Failures |
| A04 | Cryptographic Failures |
| A05 | Injection |
| A06 | Insecure Design |
| A07 | Authentication Failures |
| A08 | Software or Data Integrity Failures |
| A09 | Security Logging and Alerting Failures |
| A10 | Mishandling of Exceptional Conditions |

## OWASP Top 10:2025 → CWE data (D-84)

**Data file:** `08-references/top10-2025-cwe.json` (SHA-256 `f1f6a2e192c0b87d1d217c2937c53e7b3c46cc5e09b57dd6130b5536d4506f34`), generated by `kb/tools/build/gen_top10_cwe.py` from the "List of Mapped CWEs" of each category page at commit `3a31f35`, each page checked against its SHA-256. It maps **249 CWEs**, and each CWE belongs to exactly one category (verified 2026-12-22). For each category the number listed equals the "CWEs Mapped" figure on its page: A01 40, A02 16, A03 6, A04 32, A05 37, A06 39, A07 36, A08 14, A09 5, A10 24. It holds IDs only; the licence of the Top 10 text is not verified.

CHK-FINDING-TOP10-CWE (K100) uses it: a finding whose `security.cwe` lists a mapped CWE also lists that CWE's category in `security.owasp_top10_2025`. A CWE missing from the file maps to no category, which is not an error.

## OWASP API Security Top 10 2023 (verified at api-security.owasp.org/editions/2023)

| ID | Category |
|---|---|
| API1:2023 | Broken Object Level Authorization |
| API2:2023 | Broken Authentication |
| API3:2023 | Broken Object Property Level Authorization |
| API4:2023 | Unrestricted Resource Consumption |
| API5:2023 | Broken Function Level Authorization |
| API6:2023 | Unrestricted Access to Sensitive Business Flows |
| API7:2023 | Server Side Request Forgery |
| API8:2023 | Security Misconfiguration |
| API9:2023 | Improper Inventory Management |
| API10:2023 | Unsafe Consumption of APIs |

## CWE Top 25

The 2025 edition is used to tag findings with CWE identifiers (`security.cwe` in K090). The list itself is not reproduced here; see cwe.mitre.org/top25.

## ASVS 5.0.0 chapters (from the chapter file names of the 5.0.0 release; corrected D-60: `v5.0.0` is a branch, the release tag is `v5.0.0_release`)

| Chapter | Topic |
|---|---|
| V1 | Encoding and Sanitization |
| V2 | Validation and Business Logic |
| V3 | Web Frontend Security |
| V4 | API and Web Service |
| V5 | File Handling |
| V6 | Authentication |
| V7 | Session Management |
| V8 | Authorization |
| V9 | Self-contained Tokens |
| V10 | OAuth and OIDC |
| V11 | Cryptography |
| V12 | Secure Communication |
| V13 | Configuration |
| V14 | Data Protection |
| V15 | Secure Coding and Architecture |
| V16 | Security Logging and Error Handling |
| V17 | WebRTC |

## ASVS 5.0.0 requirement inventory (D-60)

Counted in the official release CSV (verified 2026-11-18): **345 requirements in 17 chapters**, 70 at L1, 183 at L2, 92 at L3. Levels are cumulative: a requirement's level is the lowest at which it applies, so L2 means every L1 and L2 requirement. ASVS leaves the choice of level to the organisation's risk analysis; the project records its level under SEC-TM-009.

**ID format:** `v5.0.0-<chapter>.<section>.<requirement>`, for example `v5.0.0-8.2.2`, with a lowercase `v`. An ID without the version means "the latest ASVS", so the KB always uses the versioned form.

**Data file:** `08-references/asvs-5.0.0-requirements.json` (SHA-256 `d4ac6128347e11abafa547380d6160afbdfc672003defa3592ffbd75fd40c859`), generated from the release CSV by `kb/tools/build/gen_asvs_data.py`: each requirement's ID, chapter, section and level, with chapter and section names. It holds **no requirement text**: ASVS is CC BY-SA 4.0 (OWASP Foundation), and the KB keeps IDs only (D-60). Read the text in the official release.

| Chapter | Name | Mapped in K110 | Reqs | L1 / L2 / L3 | Sections (number of requirements) |
|---|---|---|---|---|---|
| V1 | Encoding and Sanitization | yes | 30 | 8 / 19 / 3 | 1.1 Encoding and Sanitization Architecture (2); 1.2 Injection Prevention (10); 1.3 Sanitization (12); 1.4 Memory, String, and Unmanaged Code (3); 1.5 Safe Deserialization (3) |
| V2 | Validation and Business Logic | yes | 13 | 4 / 7 / 2 | 2.1 Validation and Business Logic Documentation (3); 2.2 Input Validation (3); 2.3 Business Logic Security (5); 2.4 Anti-automation (2) |
| V3 | Web Frontend Security | yes | 31 | 8 / 11 / 12 | 3.1 Web Frontend Security Documentation (1); 3.2 Unintended Content Interpretation (3); 3.3 Cookie Setup (5); 3.4 Browser Security Mechanism Headers (8); 3.5 Browser Origin Separation (8); 3.6 External Resource Integrity (1); 3.7 Other Browser Security Considerations (5) |
| V4 | API and Web Service | yes | 16 | 2 / 8 / 6 | 4.1 Generic Web Service Security (5); 4.2 HTTP Message Structure Validation (5); 4.3 GraphQL (2); 4.4 WebSocket (4) |
| V5 | File Handling | yes | 13 | 4 / 5 / 4 | 5.1 File Handling Documentation (1); 5.2 File Upload and Content (6); 5.3 File Storage (3); 5.4 File Download (3) |
| V6 | Authentication | yes | 47 | 13 / 22 / 12 | 6.1 Authentication Documentation (3); 6.2 Password Security (12); 6.3 General Authentication Security (8); 6.4 Authentication Factor Lifecycle and Recovery (6); 6.5 General Multi-factor authentication requirements (8); 6.6 Out-of-Band authentication mechanisms (4); 6.7 Cryptographic authentication mechanism (2); 6.8 Authentication with an Identity Provider (4) |
| V7 | Session Management | yes | 19 | 6 / 12 / 1 | 7.1 Session Management Documentation (3); 7.2 Fundamental Session Management Security (4); 7.3 Session Timeout (2); 7.4 Session Termination (5); 7.5 Defenses Against Session Abuse (3); 7.6 Federated Re-authentication (2) |
| V8 | Authorization | yes | 13 | 4 / 3 / 6 | 8.1 Authorization Documentation (4); 8.2 General Authorization Design (4); 8.3 Operation Level Authorization (3); 8.4 Other Authorization Considerations (2) |
| V9 | Self-contained Tokens | yes | 7 | 4 / 3 / 0 | 9.1 Token source and integrity (3); 9.2 Token content (4) |
| V10 | OAuth and OIDC | no | 36 | 5 / 24 / 7 | 10.1 Generic OAuth and OIDC Security (2); 10.2 OAuth Client (3); 10.3 OAuth Resource Server (5); 10.4 OAuth Authorization Server (16); 10.5 OIDC Client (5); 10.6 OpenID Provider (2); 10.7 Consent Management (3) |
| V11 | Cryptography | yes | 24 | 3 / 11 / 10 | 11.1 Cryptographic Inventory and Documentation (4); 11.2 Secure Cryptography Implementation (5); 11.3 Encryption Algorithms (5); 11.4 Hashing and Hash-based Functions (4); 11.5 Random Values (2); 11.6 Public Key Cryptography (2); 11.7 In-Use Data Cryptography (2) |
| V12 | Secure Communication | yes | 12 | 3 / 6 / 3 | 12.1 General TLS Security Guidance (5); 12.2 HTTPS Communication with External Facing Services (2); 12.3 General Service to Service Communication Security (5) |
| V13 | Configuration | yes | 21 | 1 / 12 / 8 | 13.1 Configuration Documentation (4); 13.2 Backend Communication Configuration (6); 13.3 Secret Management (4); 13.4 Unintended Information Leakage (7) |
| V14 | Data Protection | yes | 13 | 2 / 7 / 4 | 14.1 Data Protection Documentation (2); 14.2 General Data Protection (8); 14.3 Client-side Data Protection (3) |
| V15 | Secure Coding and Architecture | yes | 21 | 3 / 10 / 8 | 15.1 Secure Coding and Architecture Documentation (5); 15.2 Security Architecture and Dependencies (5); 15.3 Defensive Coding (7); 15.4 Safe Concurrency (4) |
| V16 | Security Logging and Error Handling | yes | 17 | 0 / 16 / 1 | 16.1 Security Logging Documentation (1); 16.2 General Logging (5); 16.3 Security Events (4); 16.4 Log Protection (3); 16.5 Error Handling (4) |
| V17 | WebRTC | no | 12 | 0 / 7 / 5 | 17.1 TURN Server (2); 17.2 Media (8); 17.3 Signaling (2) |

## WSTG v4.2 test IDs (from tag v4.2 `checklist/checklist.json`)

The upstream file lists WSTG-INPV-13 twice (Buffer Overflow and Format String Injection). Both entries are kept as published.

| Code | Category | Tests |
|---|---|---|
| WSTG-INFO | Information Gathering | WSTG-INFO-01 Conduct Search Engine Discovery Reconnaissance for Information Leakage; WSTG-INFO-02 Fingerprint Web Server; WSTG-INFO-03 Review Webserver Metafiles for Information Leakage; WSTG-INFO-04 Enumerate Applications on Webserver; WSTG-INFO-05 Review Webpage Content for Information Leakage; WSTG-INFO-06 Identify Application Entry Points; WSTG-INFO-07 Map Execution Paths Through Application; WSTG-INFO-08 Fingerprint Web Application Framework; WSTG-INFO-09 Fingerprint Web Application; WSTG-INFO-10 Map Application Architecture |
| WSTG-CONF | Configuration and Deployment Management Testing | WSTG-CONF-01 Test Network Infrastructure Configuration; WSTG-CONF-02 Test Application Platform Configuration; WSTG-CONF-03 Test File Extensions Handling for Sensitive Information; WSTG-CONF-04 Review Old Backup and Unreferenced Files for Sensitive Information; WSTG-CONF-05 Enumerate Infrastructure and Application Admin Interfaces; WSTG-CONF-06 Test HTTP Methods; WSTG-CONF-07 Test HTTP Strict Transport Security; WSTG-CONF-08 Test RIA Cross Domain Policy; WSTG-CONF-09 Test File Permission; WSTG-CONF-10 Test for Subdomain Takeover; WSTG-CONF-11 Test Cloud Storage |
| WSTG-IDNT | Identity Management Testing | WSTG-IDNT-01 Test Role Definitions; WSTG-IDNT-02 Test User Registration Process; WSTG-IDNT-03 Test Account Provisioning Process; WSTG-IDNT-04 Testing for Account Enumeration and Guessable User Account; WSTG-IDNT-05 Testing for Weak or Unenforced Username Policy |
| WSTG-ATHN | Authentication Testing | WSTG-ATHN-01 Testing for Credentials Transported over an Encrypted Channel; WSTG-ATHN-02 Testing for Default Credentials; WSTG-ATHN-03 Testing for Weak Lock Out Mechanism; WSTG-ATHN-04 Testing for Bypassing Authentication Schema; WSTG-ATHN-05 Testing for Vulnerable Remember Password; WSTG-ATHN-06 Testing for Browser Cache Weaknesses; WSTG-ATHN-07 Testing for Weak Password Policy; WSTG-ATHN-08 Testing for Weak Security Question Answer; WSTG-ATHN-09 Testing for Weak Password Change or Reset Functionalities; WSTG-ATHN-10 Testing for Weaker Authentication in Alternative Channel |
| WSTG-ATHZ | Authorization Testing | WSTG-ATHZ-01 Testing Directory Traversal File Include; WSTG-ATHZ-02 Testing for Bypassing Authorization Schema; WSTG-ATHZ-03 Testing for Privilege Escalation; WSTG-ATHZ-04 Testing for Insecure Direct Object References |
| WSTG-SESS | Session Management Testing | WSTG-SESS-01 Testing for Session Management Schema; WSTG-SESS-02 Testing for Cookies Attributes; WSTG-SESS-03 Testing for Session Fixation; WSTG-SESS-04 Testing for Exposed Session Variables; WSTG-SESS-05 Testing for Cross Site Request Forgery; WSTG-SESS-06 Testing for Logout Functionality; WSTG-SESS-07 Testing Session Timeout; WSTG-SESS-08 Testing for Session Puzzling; WSTG-SESS-09 Testing for Session Hijacking |
| WSTG-INPV | Input Validation Testing | WSTG-INPV-01 Testing for Reflected Cross Site Scripting; WSTG-INPV-02 Testing for Stored Cross Site Scripting; WSTG-INPV-03 Testing for HTTP Verb Tampering; WSTG-INPV-04 Testing for HTTP Parameter Pollution; WSTG-INPV-05 Testing for SQL Injection; WSTG-INPV-06 Testing for LDAP Injection; WSTG-INPV-07 Testing for XML Injection; WSTG-INPV-08 Testing for SSI Injection; WSTG-INPV-09 Testing for XPath Injection; WSTG-INPV-10 Testing for IMAP SMTP Injection; WSTG-INPV-11 Testing for Code Injection; WSTG-INPV-12 Testing for Command Injection; WSTG-INPV-13 Testing for Buffer Overflow; WSTG-INPV-13 Testing for Format String Injection; WSTG-INPV-14 Testing for Incubated Vulnerability; WSTG-INPV-15 Testing for HTTP Splitting Smuggling; WSTG-INPV-16 Testing for HTTP Incoming Requests; WSTG-INPV-17 Testing for Host Header Injection; WSTG-INPV-18 Testing for Server-side Template Injection; WSTG-INPV-19 Testing for Server-Side Request Forgery |
| WSTG-ERRH | Testing for Error Handling | WSTG-ERRH-01 Testing for Improper Error Handling; WSTG-ERRH-02 Testing for Stack Traces |
| WSTG-CRYP | Testing for Weak Cryptography | WSTG-CRYP-01 Testing for Weak Transport Layer Security; WSTG-CRYP-02 Testing for Padding Oracle; WSTG-CRYP-03 Testing for Sensitive Information Sent via Unencrypted Channels; WSTG-CRYP-04 Testing for Weak Encryption |
| WSTG-BUSL | Business Logic Testing | WSTG-BUSL-01 Test Business Logic Data Validation; WSTG-BUSL-02 Test Ability to Forge Requests; WSTG-BUSL-03 Test Integrity Checks; WSTG-BUSL-04 Test for Process Timing; WSTG-BUSL-05 Test Number of Times a Function Can Be Used Limits; WSTG-BUSL-06 Testing for the Circumvention of Work Flows; WSTG-BUSL-07 Test Defenses Against Application Misuse; WSTG-BUSL-08 Test Upload of Unexpected File Types; WSTG-BUSL-09 Test Upload of Malicious Files |
| WSTG-CLNT | Client-side Testing | WSTG-CLNT-01 Testing for DOM-Based Cross Site Scripting; WSTG-CLNT-02 Testing for JavaScript Execution; WSTG-CLNT-03 Testing for HTML Injection; WSTG-CLNT-04 Testing for Client-side URL Redirect; WSTG-CLNT-05 Testing for CSS Injection; WSTG-CLNT-06 Testing for Client-side Resource Manipulation; WSTG-CLNT-07 Testing Cross Origin Resource Sharing; WSTG-CLNT-08 Testing for Cross Site Flashing; WSTG-CLNT-09 Testing for Clickjacking; WSTG-CLNT-10 Testing WebSockets; WSTG-CLNT-11 Testing Web Messaging; WSTG-CLNT-12 Testing Browser Storage; WSTG-CLNT-13 Testing for Cross Site Script Inclusion |
| WSTG-APIT | API Testing | WSTG-APIT-01 Testing GraphQL |

## OWASP Top 10 for LLM Applications 2026 (from the project repository, verified 2026-11-17; pin approved D-34)

| ID | Entry |
|---|---|
| LLM01:2026 | Prompt Injection |
| LLM02:2026 | Sensitive Information Disclosure |
| LLM03:2026 | Excessive Agency |
| LLM04:2026 | Supply Chain |
| LLM05:2026 | Data and Model Poisoning |
| LLM06:2026 | Unbounded Consumption |
| LLM07:2026 | Misinformation |
| LLM08:2026 | Hidden Context Exposure |
| LLM09:2026 | Vector and Embedding Weaknesses |
| LLM10:2026 | Improper Output Handling |

## OWASP Top 10 for Agentic Applications 2026 (titles verified against the official document 2026-11-18, D-53 step 3; pin approved D-34)

| ID | Entry |
|---|---|
| ASI01 | Agent Goal Hijack |
| ASI02 | Tool Misuse and Exploitation |
| ASI03 | Identity and Privilege Abuse |
| ASI04 | Agentic Supply Chain Vulnerabilities |
| ASI05 | Unexpected Code Execution (RCE) |
| ASI06 | Memory & Context Poisoning |
| ASI07 | Insecure Inter-Agent Communication |
| ASI08 | Cascading Failures |
| ASI09 | Human-Agent Trust Exploitation |
| ASI10 | Rogue Agents |

## Secure development lifecycle

D06 §2 names a "Secure SDLC" without a framework (OUT-10). No external SDLC framework is adopted in place of the KB's own rules (D-44). D-117 adds NIST SP 800-218 and OWASP SAMM to the compliance catalog, to compare a project against them. The KB's own lifecycle layer is the secure development lifecycle: requirements and acceptance criteria (K020, K021), architecture decisions (K023), code review (K024), independent verification (K025), release and rollback (K026) and incident response (K027), with threat modelling (K039) and the security standards (K032–K038) applied throughout.

## Rule → standard mapping

**Status: analyst mapping (origin new). Approved by Karina Vargas Rios on 2026-11-17 (D-33).** The three rows marked † were verified that day against the CWE lists on the official Top 10:2025 category pages (top10.owasp.org/2025).

- Top 10 mappings are at **category** level. ASVS is also mapped at **requirement level**, in "Rule → ASVS 5.0.0 requirement mapping" below (D-60).
- WSTG IDs are taken from the verified v4.2 list above.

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
| SEC-INPUT-004 † | A05, A06 (CWE-434), A08 | V5 | WSTG-BUSL-08, BUSL-09 |
| SEC-CLIENT-001 † | A05; A06 for clickjacking (CWE-1021) | V3 | WSTG-CLNT-01…06, CLNT-08…13 |
| SEC-SECRETS-001…002 † | A07 (CWE-798, CWE-259), A04 (CWE-321), A02 (CWE-260, CWE-547). A03 lists no secrets CWE; its prevention guidance ("not checking in secrets") makes it related, as D08 files it. | V13, V11 | — |
| SEC-ENV-001…002 | A02 | V13 | WSTG-CONF-02 |
| SEC-CRYPTO-001 | A04 | V11, V12, V14 | WSTG-CRYP-01…04, ATHN-01 |
| SEC-SUPPLY-001…003 | A03, A08 | V15 | — |
| SEC-SUPPLY-004 | — (licence compliance is not a Top 10 category) | — | — |
| SEC-LOG-001…002 | A09 | V16 | — |
| SEC-ERR-001 | A10 | V16 | WSTG-ERRH-01, ERRH-02 |
| SEC-ABUSE-001 | A06; API4:2023 | V2 | WSTG-ATHN-03, BUSL-05, BUSL-07 |
| SEC-BIZ-001 | A06; API6:2023 | V2 | WSTG-BUSL-01…07 |
| SEC-INTEG-001…002 | A08 | V4, V15 | WSTG-BUSL-03 |

## Rule → ASVS 5.0.0 requirement mapping (D-60)

**Status: analyst mapping (origin new), approved by Karina Vargas Rios on 2026-11-18 (D-60).** Every requirement of the 15 mapped chapters (V1–V9, V11–V16: 297 requirements) is listed once, with the KB rules that assess its subject. **full**: the rule assesses everything the requirement asks; **partial**: part of it; **none**: no KB rule does. A "none" is not a KB gap: those requirements are the pool that per-feature security requirements draw from (SEC-TM-010), and documentation requirements (section x.1) usually land there. V10 (OAuth and OIDC) and V17 (WebRTC) have no KB rule and are not mapped.

- **Totals:** 40 full, 212 partial, 45 none.
- **Checked:** IDs and levels against the data file, and every cited rule against the KB (CHK-KB-ASVS-IDS). One chapter (V5) reviewed by hand against the requirement text: 13 of 13 agree (5.3.3 is rated full because SEC-INPUT-004 names path handling).
- **Not reproduced:** requirement text (CC BY-SA 4.0). Read it in the release CSV.

#### V1 Encoding and Sanitization

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-1.1.1 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-1.1.2 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-1.2.1 | 1 | SEC-INPUT-001; SEC-INPUT-002 | full |
| v5.0.0-1.2.2 | 1 | SEC-INPUT-001 | partial |
| v5.0.0-1.2.3 | 1 | SEC-INPUT-001; SEC-INPUT-002 | partial |
| v5.0.0-1.2.4 | 1 | SEC-INPUT-002 | full |
| v5.0.0-1.2.5 | 1 | SEC-INPUT-002 | full |
| v5.0.0-1.2.6 | 2 | SEC-INPUT-002 | full |
| v5.0.0-1.2.7 | 2 | SEC-INPUT-001; SEC-INPUT-002 | partial |
| v5.0.0-1.2.8 | 2 | — | none |
| v5.0.0-1.2.9 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-1.2.10 | 3 | SEC-INPUT-001 | partial |
| v5.0.0-1.3.1 | 1 | SEC-INPUT-002 | partial |
| v5.0.0-1.3.2 | 1 | SEC-INPUT-002; SEC-CLIENT-001 | partial |
| v5.0.0-1.3.3 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-1.3.4 | 2 | SEC-INPUT-002; SEC-INPUT-004 | partial |
| v5.0.0-1.3.5 | 2 | SEC-INPUT-002 | partial |
| v5.0.0-1.3.6 | 2 | SEC-INPUT-003 | full |
| v5.0.0-1.3.7 | 2 | SEC-INPUT-002 | full |
| v5.0.0-1.3.8 | 2 | SEC-INPUT-001; SEC-INPUT-002 | partial |
| v5.0.0-1.3.9 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-1.3.10 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-1.3.11 | 2 | SEC-INPUT-001; SEC-INPUT-002 | partial |
| v5.0.0-1.3.12 | 3 | SEC-INPUT-001; SEC-ERR-001 | partial |
| v5.0.0-1.4.1 | 2 | — | none |
| v5.0.0-1.4.2 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-1.4.3 | 2 | — | none |
| v5.0.0-1.5.1 | 1 | SEC-INPUT-002 | partial |
| v5.0.0-1.5.2 | 2 | SEC-INPUT-002 | full |
| v5.0.0-1.5.3 | 3 | — | none |

#### V2 Validation and Business Logic

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-2.1.1 | 1 | — | none |
| v5.0.0-2.1.2 | 2 | — | none |
| v5.0.0-2.1.3 | 2 | — | none |
| v5.0.0-2.2.1 | 1 | SEC-INPUT-001 | partial |
| v5.0.0-2.2.2 | 1 | SEC-INPUT-001; SEC-AUTHZ-002 | partial |
| v5.0.0-2.2.3 | 2 | SEC-INPUT-001; SEC-BIZ-001 | partial |
| v5.0.0-2.3.1 | 1 | SEC-BIZ-001 | full |
| v5.0.0-2.3.2 | 2 | SEC-BIZ-001 | partial |
| v5.0.0-2.3.3 | 2 | SEC-BIZ-001; SEC-ERR-001 | partial |
| v5.0.0-2.3.4 | 2 | SEC-BIZ-001 | full |
| v5.0.0-2.3.5 | 3 | SEC-BIZ-001 | partial |
| v5.0.0-2.4.1 | 2 | SEC-ABUSE-001 | full |
| v5.0.0-2.4.2 | 3 | SEC-ABUSE-001; SEC-BIZ-001 | partial |

#### V3 Web Frontend Security

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-3.1.1 | 3 | — | none |
| v5.0.0-3.2.1 | 1 | SEC-BASE-003; SEC-INPUT-004 | partial |
| v5.0.0-3.2.2 | 1 | SEC-INPUT-002; SEC-CLIENT-001 | partial |
| v5.0.0-3.2.3 | 3 | SEC-CLIENT-001 | partial |
| v5.0.0-3.3.1 | 1 | SEC-SESS-001 | partial |
| v5.0.0-3.3.2 | 2 | SEC-SESS-001; SEC-SESS-002 | partial |
| v5.0.0-3.3.3 | 2 | SEC-SESS-001 | partial |
| v5.0.0-3.3.4 | 2 | SEC-SESS-001 | partial |
| v5.0.0-3.3.5 | 3 | — | none |
| v5.0.0-3.4.1 | 1 | SEC-BASE-003 | partial |
| v5.0.0-3.4.2 | 1 | SEC-BASE-003 | full |
| v5.0.0-3.4.3 | 2 | SEC-BASE-003 | partial |
| v5.0.0-3.4.4 | 2 | SEC-BASE-003 | partial |
| v5.0.0-3.4.5 | 2 | SEC-BASE-003; SEC-CLIENT-001 | partial |
| v5.0.0-3.4.6 | 2 | SEC-BASE-003; SEC-CLIENT-001 | partial |
| v5.0.0-3.4.7 | 3 | SEC-BASE-003 | partial |
| v5.0.0-3.4.8 | 3 | SEC-BASE-003 | partial |
| v5.0.0-3.5.1 | 1 | SEC-SESS-002 | partial |
| v5.0.0-3.5.2 | 1 | SEC-SESS-002; SEC-BASE-003 | partial |
| v5.0.0-3.5.3 | 1 | SEC-SESS-002 | partial |
| v5.0.0-3.5.4 | 2 | — | none |
| v5.0.0-3.5.5 | 2 | SEC-CLIENT-001 | full |
| v5.0.0-3.5.6 | 3 | SEC-CLIENT-001 | partial |
| v5.0.0-3.5.7 | 3 | SEC-CLIENT-001 | partial |
| v5.0.0-3.5.8 | 3 | SEC-CLIENT-001 | partial |
| v5.0.0-3.6.1 | 3 | SEC-SUPPLY-001 | partial |
| v5.0.0-3.7.1 | 2 | SEC-SUPPLY-001; SEC-SUPPLY-009 | partial |
| v5.0.0-3.7.2 | 2 | SEC-CLIENT-001 | partial |
| v5.0.0-3.7.3 | 3 | — | none |
| v5.0.0-3.7.4 | 3 | SEC-BASE-003 | partial |
| v5.0.0-3.7.5 | 3 | — | none |

#### V4 API and Web Service

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-4.1.1 | 1 | SEC-BASE-003 | partial |
| v5.0.0-4.1.2 | 2 | SEC-BASE-003 | partial |
| v5.0.0-4.1.3 | 2 | — | none |
| v5.0.0-4.1.4 | 3 | SEC-BASE-015 | partial |
| v5.0.0-4.1.5 | 3 | SEC-INTEG-001; SEC-INTEG-002 | partial |
| v5.0.0-4.2.1 | 2 | — | none |
| v5.0.0-4.2.2 | 3 | — | none |
| v5.0.0-4.2.3 | 3 | — | none |
| v5.0.0-4.2.4 | 3 | — | none |
| v5.0.0-4.2.5 | 3 | SEC-INPUT-003 | partial |
| v5.0.0-4.3.1 | 2 | SEC-BASE-014; SEC-ERR-001 | partial |
| v5.0.0-4.3.2 | 2 | SEC-BASE-014; SEC-BASE-015 | partial |
| v5.0.0-4.4.1 | 1 | SEC-BASE-003 | partial |
| v5.0.0-4.4.2 | 2 | SEC-CLIENT-001 | partial |
| v5.0.0-4.4.3 | 2 | SEC-SESS-001 | partial |
| v5.0.0-4.4.4 | 2 | SEC-SESS-001; SEC-AUTHN-001 | partial |

#### V5 File Handling

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-5.1.1 | 2 | — | none |
| v5.0.0-5.2.1 | 1 | SEC-INPUT-004; SEC-ERR-001 | partial |
| v5.0.0-5.2.2 | 1 | SEC-INPUT-004 | full |
| v5.0.0-5.2.3 | 2 | SEC-INPUT-004 | partial |
| v5.0.0-5.2.4 | 3 | SEC-INPUT-004; SEC-ABUSE-001 | partial |
| v5.0.0-5.2.5 | 3 | SEC-INPUT-004 | partial |
| v5.0.0-5.2.6 | 3 | SEC-INPUT-004 | partial |
| v5.0.0-5.3.1 | 1 | SEC-INPUT-004 | partial |
| v5.0.0-5.3.2 | 1 | SEC-INPUT-002; SEC-INPUT-004 | full |
| v5.0.0-5.3.3 | 3 | SEC-INPUT-002; SEC-INPUT-004 | full |
| v5.0.0-5.4.1 | 2 | SEC-INPUT-004 | partial |
| v5.0.0-5.4.2 | 2 | SEC-INPUT-001; SEC-INPUT-004 | partial |
| v5.0.0-5.4.3 | 2 | SEC-INPUT-004 | partial |

#### V6 Authentication

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-6.1.1 | 1 | — | none |
| v5.0.0-6.1.2 | 2 | — | none |
| v5.0.0-6.1.3 | 2 | — | none |
| v5.0.0-6.2.1 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.2 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.3 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.4 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.5 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.6 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.7 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.8 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.9 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.10 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.11 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.2.12 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.3.1 | 1 | SEC-AUTHN-002; SEC-ABUSE-001 | partial |
| v5.0.0-6.3.2 | 1 | SEC-AUTHN-003; SEC-BASE-002 | partial |
| v5.0.0-6.3.3 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.3.4 | 2 | SEC-AUTHN-001; SEC-AUTHN-003 | partial |
| v5.0.0-6.3.5 | 3 | SEC-LOG-002 | partial |
| v5.0.0-6.3.6 | 3 | SEC-AUTHN-003 | partial |
| v5.0.0-6.3.7 | 3 | SEC-AUTHN-003 | partial |
| v5.0.0-6.3.8 | 3 | SEC-AUTHN-004 | full |
| v5.0.0-6.4.1 | 1 | SEC-AUTHN-003; SEC-AUTHN-004; SEC-CRYPTO-001 | partial |
| v5.0.0-6.4.2 | 1 | SEC-AUTHN-003 | partial |
| v5.0.0-6.4.3 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.4.4 | 2 | SEC-AUTHN-003; SEC-AUTHN-004 | partial |
| v5.0.0-6.4.5 | 3 | — | none |
| v5.0.0-6.4.6 | 3 | SEC-AUTHN-003 | partial |
| v5.0.0-6.5.1 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.5.2 | 2 | SEC-AUTHN-003; SEC-CRYPTO-001 | partial |
| v5.0.0-6.5.3 | 2 | SEC-AUTHN-003; SEC-CRYPTO-001 | partial |
| v5.0.0-6.5.4 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.5.5 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.5.6 | 3 | SEC-AUTHN-003 | partial |
| v5.0.0-6.5.7 | 3 | SEC-AUTHN-003 | partial |
| v5.0.0-6.5.8 | 3 | SEC-AUTHN-003 | partial |
| v5.0.0-6.6.1 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.6.2 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-6.6.3 | 2 | SEC-AUTHN-002; SEC-ABUSE-001 | full |
| v5.0.0-6.6.4 | 3 | SEC-AUTHN-002; SEC-ABUSE-001 | partial |
| v5.0.0-6.7.1 | 3 | SEC-CRYPTO-001 | partial |
| v5.0.0-6.7.2 | 3 | SEC-CRYPTO-001 | partial |
| v5.0.0-6.8.1 | 2 | SEC-AUTHN-003; SEC-AUTHN-004 | partial |
| v5.0.0-6.8.2 | 2 | SEC-SESS-001 | partial |
| v5.0.0-6.8.3 | 2 | SEC-SESS-001 | partial |
| v5.0.0-6.8.4 | 2 | SEC-AUTHN-003; SEC-SESS-001 | partial |

#### V7 Session Management

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-7.1.1 | 2 | — | none |
| v5.0.0-7.1.2 | 2 | — | none |
| v5.0.0-7.1.3 | 2 | — | none |
| v5.0.0-7.2.1 | 1 | SEC-SESS-001 | partial |
| v5.0.0-7.2.2 | 1 | SEC-SESS-001 | partial |
| v5.0.0-7.2.3 | 1 | SEC-SESS-001; SEC-CRYPTO-001 | partial |
| v5.0.0-7.2.4 | 1 | SEC-SESS-001 | full |
| v5.0.0-7.3.1 | 2 | SEC-SESS-001 | partial |
| v5.0.0-7.3.2 | 2 | SEC-SESS-001 | partial |
| v5.0.0-7.4.1 | 1 | SEC-SESS-001 | full |
| v5.0.0-7.4.2 | 1 | SEC-SESS-001; SEC-AUTHN-004; SEC-AUTHZ-004 | full |
| v5.0.0-7.4.3 | 2 | SEC-SESS-001 | partial |
| v5.0.0-7.4.4 | 2 | SEC-SESS-001 | partial |
| v5.0.0-7.4.5 | 2 | SEC-SESS-001 | partial |
| v5.0.0-7.5.1 | 2 | SEC-AUTHN-003 | partial |
| v5.0.0-7.5.2 | 2 | SEC-SESS-001 | partial |
| v5.0.0-7.5.3 | 3 | SEC-AUTHN-003 | partial |
| v5.0.0-7.6.1 | 2 | SEC-SESS-001 | partial |
| v5.0.0-7.6.2 | 2 | — | none |

#### V8 Authorization

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-8.1.1 | 1 | — | none |
| v5.0.0-8.1.2 | 2 | — | none |
| v5.0.0-8.1.3 | 3 | — | none |
| v5.0.0-8.1.4 | 3 | — | none |
| v5.0.0-8.2.1 | 1 | SEC-AUTHZ-001; SEC-AUTHZ-003; SEC-AUTHZ-004 | partial |
| v5.0.0-8.2.2 | 1 | SEC-AUTHZ-001; SEC-AUTHZ-004 | full |
| v5.0.0-8.2.3 | 2 | SEC-AUTHZ-001 | partial |
| v5.0.0-8.2.4 | 3 | — | none |
| v5.0.0-8.3.1 | 1 | SEC-AUTHZ-001; SEC-AUTHZ-002 | full |
| v5.0.0-8.3.2 | 3 | SEC-AUTHZ-004 | partial |
| v5.0.0-8.3.3 | 3 | SEC-AUTHZ-005 | partial |
| v5.0.0-8.4.1 | 2 | SEC-AUTHZ-004 | full |
| v5.0.0-8.4.2 | 3 | SEC-AUTHZ-004 | partial |

#### V9 Self-contained Tokens

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-9.1.1 | 1 | SEC-SESS-001 | full |
| v5.0.0-9.1.2 | 1 | SEC-SESS-001; SEC-CRYPTO-001 | partial |
| v5.0.0-9.1.3 | 1 | SEC-SESS-001; SEC-CRYPTO-001 | partial |
| v5.0.0-9.2.1 | 1 | SEC-SESS-001 | full |
| v5.0.0-9.2.2 | 2 | SEC-SESS-001 | partial |
| v5.0.0-9.2.3 | 2 | SEC-SESS-001 | partial |
| v5.0.0-9.2.4 | 2 | SEC-SESS-001 | partial |

#### V11 Cryptography

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-11.1.1 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.1.2 | 2 | — | none |
| v5.0.0-11.1.3 | 3 | — | none |
| v5.0.0-11.1.4 | 3 | — | none |
| v5.0.0-11.2.1 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.2.2 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.2.3 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.2.4 | 3 | — | none |
| v5.0.0-11.2.5 | 3 | SEC-CRYPTO-001; SEC-ERR-001 | partial |
| v5.0.0-11.3.1 | 1 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.3.2 | 1 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.3.3 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.3.4 | 3 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.3.5 | 3 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.4.1 | 1 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.4.2 | 2 | SEC-AUTHN-003; SEC-CRYPTO-001 | full |
| v5.0.0-11.4.3 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.4.4 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.5.1 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.5.2 | 3 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.6.1 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.6.2 | 3 | SEC-CRYPTO-001 | partial |
| v5.0.0-11.7.1 | 3 | — | none |
| v5.0.0-11.7.2 | 3 | — | none |

#### V12 Secure Communication

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-12.1.1 | 1 | SEC-BASE-003; SEC-CRYPTO-001 | partial |
| v5.0.0-12.1.2 | 2 | SEC-BASE-003; SEC-CRYPTO-001 | partial |
| v5.0.0-12.1.3 | 2 | SEC-AUTHN-003; SEC-CRYPTO-001 | partial |
| v5.0.0-12.1.4 | 3 | SEC-BASE-003 | partial |
| v5.0.0-12.1.5 | 3 | SEC-BASE-003 | partial |
| v5.0.0-12.2.1 | 1 | SEC-BASE-003; SEC-BASE-013 | full |
| v5.0.0-12.2.2 | 1 | SEC-BASE-003; SEC-BASE-013 | partial |
| v5.0.0-12.3.1 | 2 | SEC-CRYPTO-001; SEC-AUTHZ-006; SEC-BASE-013 | partial |
| v5.0.0-12.3.2 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-12.3.3 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-12.3.4 | 2 | SEC-CRYPTO-001 | partial |
| v5.0.0-12.3.5 | 3 | SEC-INTEG-002; SEC-AUTHN-001 | partial |

#### V13 Configuration

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-13.1.1 | 2 | SEC-TM-002 | partial |
| v5.0.0-13.1.2 | 3 | — | none |
| v5.0.0-13.1.3 | 3 | — | none |
| v5.0.0-13.1.4 | 3 | SEC-SECRETS-003 | partial |
| v5.0.0-13.2.1 | 2 | SEC-INTEG-002; SEC-AUTHZ-006 | partial |
| v5.0.0-13.2.2 | 2 | SEC-AUTHZ-003; SEC-AUTHZ-006 | full |
| v5.0.0-13.2.3 | 2 | SEC-BASE-002; SEC-AUTHN-003 | full |
| v5.0.0-13.2.4 | 2 | SEC-INPUT-003 | partial |
| v5.0.0-13.2.5 | 2 | SEC-INPUT-003; SEC-BASE-013 | partial |
| v5.0.0-13.2.6 | 3 | DB-ENG-001 | partial |
| v5.0.0-13.3.1 | 2 | SEC-SECRETS-003 | partial |
| v5.0.0-13.3.2 | 2 | SEC-SECRETS-003; SEC-ENV-001; SEC-AUTHZ-003 | partial |
| v5.0.0-13.3.3 | 3 | SEC-CRYPTO-001 | partial |
| v5.0.0-13.3.4 | 3 | SEC-SECRETS-003; SEC-CRYPTO-001 | partial |
| v5.0.0-13.4.1 | 1 | SEC-BASE-015; SEC-BASE-002 | partial |
| v5.0.0-13.4.2 | 2 | SEC-BASE-002 | full |
| v5.0.0-13.4.3 | 2 | SEC-BASE-002; SEC-BASE-015 | partial |
| v5.0.0-13.4.4 | 2 | SEC-BASE-015 | full |
| v5.0.0-13.4.5 | 2 | SEC-BASE-002; SEC-BASE-014 | partial |
| v5.0.0-13.4.6 | 3 | SEC-BASE-015 | full |
| v5.0.0-13.4.7 | 3 | SEC-BASE-002; SEC-BASE-015 | partial |

#### V14 Data Protection

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-14.1.1 | 2 | PRIV-DATA-004 | partial |
| v5.0.0-14.1.2 | 2 | PRIV-DATA-004 | partial |
| v5.0.0-14.2.1 | 1 | SEC-SESS-001; SEC-BASE-014 | partial |
| v5.0.0-14.2.2 | 2 | SEC-BASE-005 | full |
| v5.0.0-14.2.3 | 2 | PRIV-DATA-002; PRIV-DATA-001 | partial |
| v5.0.0-14.2.4 | 2 | PRIV-DATA-004; PRIV-DATA-001; SEC-CRYPTO-001; SEC-LOG-001 | partial |
| v5.0.0-14.2.5 | 3 | SEC-BASE-005 | partial |
| v5.0.0-14.2.6 | 3 | SEC-BASE-014; PRIV-DATA-001; PRIV-DATA-005 | partial |
| v5.0.0-14.2.7 | 3 | PRIV-DATA-003 | partial |
| v5.0.0-14.2.8 | 3 | SEC-INPUT-004 | partial |
| v5.0.0-14.3.1 | 1 | SEC-SESS-001; SEC-CLIENT-001 | partial |
| v5.0.0-14.3.2 | 2 | SEC-BASE-005 | full |
| v5.0.0-14.3.3 | 2 | SEC-CLIENT-001; SEC-CRYPTO-001 | partial |

#### V15 Secure Coding and Architecture

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-15.1.1 | 1 | SEC-SUPPLY-009 | full |
| v5.0.0-15.1.2 | 2 | SEC-SUPPLY-007; SEC-SUPPLY-001 | partial |
| v5.0.0-15.1.3 | 2 | — | none |
| v5.0.0-15.1.4 | 3 | SEC-SUPPLY-006 | partial |
| v5.0.0-15.1.5 | 3 | — | none |
| v5.0.0-15.2.1 | 1 | SEC-SUPPLY-009; SEC-SUPPLY-001; SEC-SUPPLY-002 | full |
| v5.0.0-15.2.2 | 2 | SEC-ABUSE-001; SEC-ERR-001 | partial |
| v5.0.0-15.2.3 | 2 | SEC-BASE-002; SEC-ENV-002 | partial |
| v5.0.0-15.2.4 | 3 | SEC-SUPPLY-001; SEC-SUPPLY-005 | partial |
| v5.0.0-15.2.5 | 3 | SEC-BASE-016 | partial |
| v5.0.0-15.3.1 | 1 | SEC-BASE-014; PRIV-DATA-001 | partial |
| v5.0.0-15.3.2 | 2 | SEC-INPUT-003 | partial |
| v5.0.0-15.3.3 | 2 | SEC-BASE-014; SEC-INPUT-001 | partial |
| v5.0.0-15.3.4 | 2 | SEC-ABUSE-001 | partial |
| v5.0.0-15.3.5 | 2 | SEC-INPUT-001 | partial |
| v5.0.0-15.3.6 | 2 | — | none |
| v5.0.0-15.3.7 | 2 | SEC-INPUT-002 | full |
| v5.0.0-15.4.1 | 3 | SEC-BIZ-001; DB-ENG-002 | partial |
| v5.0.0-15.4.2 | 3 | SEC-BIZ-001 | partial |
| v5.0.0-15.4.3 | 3 | DB-ENG-001 | partial |
| v5.0.0-15.4.4 | 3 | — | none |

#### V16 Security Logging and Error Handling

| ASVS ID | L | KB rule(s) | Coverage |
|---|---|---|---|
| v5.0.0-16.1.1 | 2 | — | none |
| v5.0.0-16.2.1 | 2 | OBS-MON-008; SEC-LOG-002 | partial |
| v5.0.0-16.2.2 | 2 | OBS-MON-008 | partial |
| v5.0.0-16.2.3 | 2 | — | none |
| v5.0.0-16.2.4 | 2 | OBS-MON-008 | full |
| v5.0.0-16.2.5 | 2 | SEC-LOG-001; PRIV-DATA-004 | partial |
| v5.0.0-16.3.1 | 2 | SEC-LOG-002 | partial |
| v5.0.0-16.3.2 | 2 | SEC-LOG-002 | partial |
| v5.0.0-16.3.3 | 2 | SEC-LOG-002 | partial |
| v5.0.0-16.3.4 | 2 | SEC-LOG-002; SEC-ERR-001; OBS-MON-001 | partial |
| v5.0.0-16.4.1 | 2 | SEC-INPUT-001; SEC-LOG-002 | partial |
| v5.0.0-16.4.2 | 2 | SEC-LOG-002 | partial |
| v5.0.0-16.4.3 | 2 | SEC-LOG-002; OBS-MON-001 | partial |
| v5.0.0-16.5.1 | 2 | SEC-ERR-001 | full |
| v5.0.0-16.5.2 | 2 | SEC-ERR-001; SEC-INTEG-002 | partial |
| v5.0.0-16.5.3 | 2 | SEC-ERR-001 | full |
| v5.0.0-16.5.4 | 3 | SEC-ERR-001 | partial |

## Rule → Cheat Sheet mapping (D-84)

**Status: analyst mapping (origin new). Approved by Karina Vargas Rios on 2026-12-22 (D-84).** It is judgement, not a verified fact; disputed rows can be amended as PATCHes. Every name exists at the pinned commit `9b44ea2` (checked 2026-12-22). A name `X` is the file `cheatsheets/X_Cheat_Sheet.md`, published at cheatsheetseries.owasp.org/cheatsheets/X_Cheat_Sheet.html. A cheat sheet tells how to meet a rule; the rule decides what is required, and a cheat sheet never adds a requirement. Profiles cite their own stack's cheat sheets through this table.

| Rule(s) | Cheat sheets |
|---|---|
| SEC-BASE-002, SEC-ENV-002 | Infrastructure_as_Code_Security, Docker_Security, Kubernetes_Security (where the stack uses them) |
| SEC-BASE-003 | Transport_Layer_Security, HTTP_Strict_Transport_Security, HTTP_Headers, Content_Security_Policy, CORS_Security |
| SEC-BASE-005 | Web_Cache_Security |
| SEC-BASE-013 | Network_Segmentation, Secure_Cloud_Architecture |
| SEC-BASE-014 | REST_Security, GraphQL, gRPC_Security, WebSocket_Security, Web_Service_Security |
| SEC-BASE-016, SEC-TM-001…011 | Threat_Modeling, Abuse_Case, Attack_Surface_Analysis, Secure_Product_Design |
| SEC-AUTHN-001 | Authentication, Access_Control |
| SEC-AUTHN-003 | Authentication, Multifactor_Authentication, Passkey_Security, OAuth2, SAML_Security |
| SEC-AUTHN-002 | Credential_Stuffing_Prevention |
| SEC-AUTHN-004 | Forgot_Password, Choosing_and_Using_Security_Questions |
| SEC-SESS-001 | Session_Management, JSON_Web_Token, Cookie_Theft_Mitigation |
| SEC-SESS-002 | Cross-Site_Request_Forgery_Prevention |
| SEC-AUTHZ-001…005 | Authorization, Access_Control, Insecure_Direct_Object_Reference_Prevention, Mass_Assignment, Multi_Tenant_Security |
| SEC-AUTHZ-006 | Database_Security |
| SEC-INPUT-001 | Input_Validation, Cross_Site_Scripting_Prevention |
| SEC-INPUT-002 | Injection_Prevention, SQL_Injection_Prevention, Query_Parameterization, OS_Command_Injection_Defense, LDAP_Injection_Prevention, XML_External_Entity_Prevention, Server_Side_Template_Injection_Prevention, Deserialization, NoSQL_Security, Path_Traversal_Prevention |
| SEC-INPUT-003 | Server_Side_Request_Forgery_Prevention |
| SEC-INPUT-004 | File_Upload |
| SEC-CLIENT-001 | DOM_based_XSS_Prevention, Clickjacking_Defense, HTML5_Security, Third_Party_Javascript_Management, Unvalidated_Redirects_and_Forwards, Prototype_Pollution_Prevention, XS_Leaks |
| SEC-LOG-001…002 | Logging, Logging_Vocabulary |
| SEC-ERR-001 | Error_Handling |
| SEC-ABUSE-001 | Denial_of_Service, Bot_Management_and_Anti-Automation |
| SEC-BIZ-001 | Business_Logic_Security, Transaction_Authorization |
| SEC-INTEG-001 | Webhook_Security |
| SEC-INTEG-002 | Third_Party_Payment_Gateway_Integration (where payments exist) |
| SEC-SECRETS-001…003 | Secrets_Management, Cloud_Secrets_Management |
| SEC-CRYPTO-001 | Cryptographic_Storage, Key_Management, Password_Storage |
| SEC-SUPPLY-001, -002, -009 | Vulnerable_Dependency_Management |
| SEC-SUPPLY-003, -008 | CI_CD_Security |
| SEC-SUPPLY-005 | Software_Supply_Chain_Security |
| SEC-SUPPLY-007 | Dependency_Graph_SBOM |
| AI-LLMSEC-001…010 (K054) | AI_Agent_Security, LLM_Prompt_Injection_Prevention, MCP_Security, Secure_Coding_with_AI |
| Profiles | K065 Next.js: Nextjs_Security, React_Security, Nodejs_Security, NPM_Security · K066 browser JavaScript: DOM_based_XSS_Prevention, Cross_Site_Scripting_Prevention, Content_Security_Policy, Cross-Site_Request_Forgery_Prevention, HTML5_Security, Session_Management, Third_Party_Javascript_Management, Unvalidated_Redirects_and_Forwards · K063 PHP/Composer: PHP_Configuration, Laravel, Symfony · K062 GitHub Actions: GitHub_Actions_Security · K060 Supabase/PostgreSQL: Database_Security |
