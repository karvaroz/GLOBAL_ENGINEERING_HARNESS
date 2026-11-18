---
id: K110
title: External Standards Map
layer: reference
domains: [SEC, UX-A11Y, GOV]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.1
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: []
related: [K032, K044, K072, K073]
sources: [decision-log D-17, outdated-content.md §6, wstg v4.2 checklist/checklist.json]
supersedes: []
---

# External Standards Map

## Purpose

This is the single place where external standards are pinned and mapped (D-17). Standards and playbooks cite these versions and never restate them. Reference layer: a leaf with no dependencies.

## Pinned versions (`verified_on: 2026-11-12`)

| Standard | Pinned version | Verified source | Notes |
|---|---|---|---|
| OWASP Top 10 | **2025** | top10.owasp.org/2025 | Category names below |
| OWASP API Security Top 10 | **2023** | api-security.owasp.org | Categories below |
| OWASP ASVS | **5.0.0** (30 May 2025) | asvs.owasp.org; github.com/OWASP/ASVS tag v5.0.0 | Chapters below |
| OWASP WSTG | **v4.2** | wstg.owasp.org/v4.2; github.com/OWASP/wstg tag v4.2 `checklist/checklist.json` | v5.0 in development; `master` already uses different IDs (e.g. WSTG-INJT instead of WSTG-INPV). Do not mix the two. |
| CWE Top 25 | **2025** | cwe.mitre.org/top25 | — |
| CVSS | **4.0** | first.org/cvss | — |
| WCAG | **2.2**, level AA | w3.org/WAI/standards-guidelines/wcag; https://www.w3.org/TR/WCAG22/ (verified_on 2026-11-18) | WCAG 3 is a draft and is not used. Recommendation of 12 December 2024 (first published 5 October 2023); 4.1.1 removed. K044 holds the A/AA checklist (D-59) |
| OWASP Developer Guide | **accessed 2026-11-12** | owasp.org | Has no version numbers. Pinned by access date (D-29), an explicit exception to D-17. Replaces the archived Secure Coding Practices (OUT-09). |
| OWASP Top 10 for Agentic Applications | **2026** (published 9 Dec 2025) | genai.owasp.org (publication date); entry titles verified 2026-11-18 against the official document ("Version 2026, December 2025", genai.owasp.org resource download) | Used by K054. Entries below. |
| OWASP Top 10 for LLM Applications | **2026** (published 4 Aug 2026) | github.com/GenAI-Security-Project/GenAI-LLM-Top10, verified 2026-11-17 | Used by K054. Entries below. Resolves OUT-17a: the genai.owasp.org list page still showed 2025 entries; the project repository is authoritative. Do not mix 2025 and 2026 IDs. |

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

## ASVS 5.0.0 chapters (from the chapter file names in tag v5.0.0)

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

D06 §2 names a "Secure SDLC" without a framework (OUT-10). No external SDLC framework (for example NIST SSDF or OWASP SAMM) is adopted or pinned (D-44). The KB's own lifecycle layer is the secure development lifecycle: requirements and acceptance criteria (K020, K021), architecture decisions (K023), code review (K024), independent verification (K025), release and rollback (K026) and incident response (K027), with threat modelling (K039) and the security standards (K032–K038) applied throughout.

## Rule → standard mapping

**Status: analyst mapping (origin new). Approved by Karina Vargas Rios on 2026-11-17 (D-33).** The three rows marked † were verified that day against the CWE lists on the official Top 10:2025 category pages (top10.owasp.org/2025).

- Top 10 and ASVS mappings are at **category / chapter level** only. ASVS requirement-level IDs are not mapped yet.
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
