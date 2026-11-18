# GAP-SECREQ — Security Requirements and ASVS Level — Approval Pack

**Prepared:** 2026-11-18 · **Applies to:** `main` at `52d2242` (KB release 1.0.0) · **Decision ID if approved:** D-60 · **Approver:** Karina Vargas Rios · **Input:** D-56 (prepare this pack); `licence-policy-and-gaps-pack.md` §B.1 GAP-SECREQ (option a recommended, effort M) · **Outcome:** approved as recommended on 2026-11-18 (decision-log D-60) and applied 

**Renumbered after preparation (2026-11-18):** REQ-ENG-009 was taken by the use-case rule (D-59), so this pack's rule is **REQ-ENG-010**; D-57 is reserved for the Vercel profile pack, so this pack is **D-60**; K020 is now 1.1.0.

The KB turns threats into requirements (K039 SEC-TM-005) and has assessment rules for security (K032–K038), but it gives no way to (1) choose an OWASP ASVS 5.0.0 level for a project or (2) write positive per-feature security requirements ("The system MUST …") that implementers build to (`gap-register.md`, `missing-coverage.md` GAP-SECREQ). The corpus names ASVS only as a reference and states **no level and no requirement text**, so every rule below is `origin: new` and stays `draft` until approved.

Nothing in `kb/` has been changed. This pack proposes; the change is made only after a decision.

---

## 1. Verified ASVS 5.0.0 facts (checked 2026-11-18, official OWASP sources only)

| Fact | Verified value | Source |
|---|---|---|
| Current stable version | **5.0.0**; the site names no 5.0.1, 5.1 or other newer version | asvs.owasp.org ("Stable release"); github.com/OWASP/ASVS tags (newest release tag `v5.0.0_release`) |
| Release date | **30 May 2025** ("Published 30 May 2025"; GitHub release published 2025-05-30T09:35:31Z; document header "Version 5.0.0, May 2025") | asvs.owasp.org; GitHub release `v5.0.0_release`; `5.0/en/0x01-Frontispiece.md` |
| Licence | **CC BY-SA 4.0** ("This document is released under the Creative Commons Attribution-ShareAlike 4.0 International License … For any reuse or distribution, you must clearly communicate the license terms of this work to others.") | `5.0/en/0x01-Frontispiece.md`; badge on asvs.owasp.org |
| Size | **345 requirements in 17 chapters** (the text says "around 350"); 70 at L1, 183 at L2, 92 at L3 | counted in the release CSV and flat JSON (see below) |
| ID format | Each requirement is `<chapter>.<section>.<requirement>`, for example `1.2.5`. For other documents, reports and tools ASVS prefers **`v<version>-<chapter>.<section>.<requirement>`**, for example `v5.0.0-1.2.5`; "the `v` preceding the version number in the format should always be lowercase". IDs without the version prefix "should be assumed to refer to the latest" ASVS | `5.0/en/0x03-What-is-the-ASVS.md` "How to Reference ASVS Requirements" |
| ID form in the data files | The CSV and JSON use `V1.1.1` (capital V, no version) in `req_id`, with `chapter_id`, `section_id`, `section_name`, `req_description` and `L` (the level, `1`–`3`). All 345 IDs match `V<n>.<n>.<n>` | release assets `…_5.0.0_en.csv`, `…_5.0.0_en.flat.json` |
| Structure | Chapters divide into sections. "Documentation requirements are always in the first section of a chapter (although not every chapter has them) and always have a related implementation requirement" | `0x03-What-is-the-ASVS.md` "Documented security decisions" |
| Normative form | "The ASVS only contains requirements (must) and does not contain recommendations (should)". Each requirement text starts "Verify that …" | `0x03`; every `req_description` |
| Versioning | Major: "almost everything may have changed, including requirement numbers"; minor: requirements added or removed, "overall numbering will stay the same"; patch: requirements removed or made less stringent only | `0x03` "Release strategy" |

**Level definitions** (paraphrased from `0x03` "Application Security Verification Levels"; quoted phrases in quotation marks):

| Level | What ASVS says |
|---|---|
| **L1** | "the minimum requirements to consider when securing an application", "around 20%" of requirements (verified: 70 of 345 = 20%); critical or basic first-layer defences against common attacks with no preconditions; some password requirements matter most here because MFA takes over at higher levels. Not necessarily testable black-box |
| **L2** | "Most applications should be striving to achieve this level"; around 50% of requirements are L2 (verified: 183 = 53%), so complying with L2 means implementing all L1 and L2 requirements (about 70%; verified: 253 = 73%). Less common attacks or more complicated protections |
| **L3** | "the goal for applications looking to demonstrate the highest levels of security"; the final ~30% (verified: 92 = 27%); defence in depth and hard-to-implement controls |
| **Cumulative** | "Each ASVS level indicates the security requirements that are required to achieve from that level, with the higher remaining level requirements as recommendations." The `L` value is the lowest level at which a requirement applies |
| **Choosing** | ASVS does not prescribe a level: "an organization should analyze its risks and decide what level it believes it should be at, depending on the sensitivity of the application and … the expectations of the application's users". Irrelevant chapters may be dropped (for example V3 for a machine-to-machine API; V10 and V17 when OAuth or WebRTC is not used) |
| **Verification scope** | A verification report should state the level attempted, which requirements were included, and note non-applicable ones (`0x04-Assessment_and_Certification.md`) |

**Files checked** (release `v5.0.0_release`, commit `5cf9b03`; SHA-256 of the downloaded assets):

| Asset | SHA-256 |
|---|---|
| `OWASP_Application_Security_Verification_Standard_5.0.0_en.csv` | `6124dba176dc563f66363a11ae0c47f9b86b8a4a84c66a793670bd196ed86cd5` |
| `OWASP_Application_Security_Verification_Standard_5.0.0_en.flat.json` | `8201b20eec2908c3380ac600c91c8ba746346fbb808859366abb232027532311` |
| `OWASP_Application_Security_Verification_Standard_5.0.0_en.json` | `bcdbec214d70abcfad9284a31d4f9e5134305831d628aad3aa85d7e26626cb35` |

The CSV that asvs.owasp.org links to (`github.com/OWASP/ASVS/raw/v5.0.0/5.0/docs_en/…_en.csv`) differs in bytes but has the same 345 IDs, levels and texts as the release asset (compared row by row).

**Correction found in K110 (PATCH):** K110 cites "github.com/OWASP/ASVS tag v5.0.0". In the repository `v5.0.0` is a **branch**; the release **tag** is `v5.0.0_release`. Chapter names in K110 are correct (match the `chapter_name` values). Proposed fix in §3.

**Not verified:** whether OWASP plans a 5.0.1 or 5.1 (nothing on the official pages); the exact meaning OWASP attaches to the GitHub release named `latest` "(Bleeding Edge)", updated 2026-11-17, beyond that it is not the 5.0.0 release. Neither affects the proposals: K110 pins 5.0.0.

---

## 2. ASVS 5.0.0 inventory (verified counts)

K110's current mapping uses **15 of the 17 chapters**: V1–V9 and V11–V16. V10 (OAuth and OIDC) and V17 (WebRTC) have no KB rule mapped to them. The 15 chapters hold **297 requirements** (L1 65, L2 152, L3 80).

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

Section names are as published (including their capitalisation). These counts are facts from the release files; the table is proposed for K110 as it stands.

---

## 3. Proposed K110 extension

**Document:** `kb/08-references/external-standards-map.md` (K110). K110 is frozen in `gen_w2_docs.py` (D-33), so the change is made in `kb/` directly. K110 has no rules; a new section is **MINOR: 1.0.0 → 1.1.0**, with the tag correction folded in.

| # | Change | Verified? |
|---|---|---|
| X1 | **Pinned versions row:** source becomes "asvs.owasp.org; github.com/OWASP/ASVS release tag `v5.0.0_release` (commit `5cf9b03`), CSV SHA-256 `6124dba1…6ed86cd5`"; `verified_on` 2026-11-18; note "CC BY-SA 4.0" | Yes |
| X2 | **New section "ASVS 5.0.0 requirement inventory":** the §2 table (17 chapters, sections, counts per level), the ID format rule (`v5.0.0-<chapter>.<section>.<requirement>`, lowercase `v`), and the cumulative-level rule | Yes |
| X3 | **New data file `kb/08-references/asvs-5.0.0-requirements.json`** (D3): 345 entries `{ "id": "v5.0.0-8.2.2", "chapter": "V8", "section": "8.2", "level": 1 }` generated from the release CSV, with its SHA-256 recorded; **no requirement text** (D4). It lets the checks in §6 confirm that a cited ID exists and read its level | IDs and levels yes; file not yet written |
| X4 | **New section "Rule → ASVS 5.0.0 requirement mapping"** for the 15 mapped chapters (297 requirements): replaces the sentence "ASVS requirement-level IDs are not mapped yet". Analyst mapping, `origin new`, like the D-33 chapter mapping | IDs and levels yes; **the rule-to-requirement judgement is not a verifiable fact** |

### Mapping method (X4)

1. For each row of the existing "Rule → standard mapping" table, take the ASVS chapters already assigned to it (D-33).
2. Read every requirement of those chapters in the release CSV and list, per KB rule, the requirement IDs whose subject the rule assesses. Mark each as **full** (the rule assesses everything the requirement asks for) or **partial**.
3. List the requirements of the 15 chapters that **no KB rule covers**, per section. These are not gaps in the KB: they are the pool that per-feature requirements draw from (SEC-TM-010). Documentation requirements (section `x.1`) usually land here.
4. Cite IDs only in the `v5.0.0-` form, grouped by level, never with requirement text.
5. A second person checks a sample (at least one chapter) against the CSV before approval, as in D-53 step 3.

**Table shape:**

| Rule(s) | ASVS 5.0.0 requirements: L1 | L2 | L3 | Coverage |
|---|---|---|---|---|

### Worked example: V8 Authorization (all 13 requirements)

IDs and levels are verified against the release CSV; the topic column is a short paraphrase of the ASVS text (CC BY-SA 4.0, OWASP Foundation); **the rule assignment is the analyst's proposal**, to be confirmed under D2.

| ASVS ID | L | Topic (paraphrase) | Proposed KB rule | Coverage |
|---|---|---|---|---|
| v5.0.0-8.1.1 | 1 | Documented rules for function-level and data-specific access | — (documentation requirement) | none |
| v5.0.0-8.1.2 | 2 | Documented field-level read and write rules | — (documentation requirement) | none |
| v5.0.0-8.1.3 | 3 | Documented environmental and contextual attributes used in security decisions | — | none |
| v5.0.0-8.1.4 | 3 | Documented use of those factors in decisions (thresholds, actions) | — | none |
| v5.0.0-8.2.1 | 1 | Function-level access only with explicit permissions | SEC-AUTHZ-001; SEC-AUTHZ-003 | partial |
| v5.0.0-8.2.2 | 1 | Data-specific access only with explicit permissions (IDOR / BOLA) | SEC-AUTHZ-001; SEC-AUTHZ-004 | full |
| v5.0.0-8.2.3 | 2 | Field-level access only with explicit permissions (BOPLA) | SEC-AUTHZ-001 | partial (field level not named in the rule) |
| v5.0.0-8.2.4 | 3 | Adaptive controls based on contextual attributes | — | none |
| v5.0.0-8.3.1 | 1 | Authorization enforced at a trusted service layer, not client-side | SEC-AUTHZ-001; SEC-AUTHZ-002 | full |
| v5.0.0-8.3.2 | 3 | Changes to authorization attributes applied immediately, or mitigated | SEC-AUTHZ-004 ("access after role changes") | partial |
| v5.0.0-8.3.3 | 3 | Access based on the originating subject's permissions, not an intermediary's | SEC-AUTHZ-005 | partial |
| v5.0.0-8.4.1 | 2 | Cross-tenant controls in multi-tenant applications | SEC-AUTHZ-004 ("tenant isolation") | full |
| v5.0.0-8.4.2 | 3 | Multiple layers of security for administrative interfaces | SEC-AUTHZ-004 ("administrative functionality") | partial |

SEC-AUTHZ-006 (database access controls) has no V8 requirement; whether V13.2 covers it is decided during the full mapping, not here.

**Full table rows for the other 14 chapters are not included.** The IDs and levels are verified, but the rule assignment must be done requirement by requirement from the CSV, and putting 284 unreviewed judgements into an approval pack would make them look verified. They are written when D2 is approved, then reviewed under X4 step 5.

---

## 4. Draft rules

All four are `origin: new`, `status: draft`. IDs continue the existing families (SEC-TM-001…008 in K039; REQ-ENG-001…008 in K020); none of the new IDs is used anywhere in `kb/` or `discovery/`.

### 4.1 K039 Threat Modeling (`kb/03-standards/security/threat-modeling.md`)

New MUST rules → **MAJOR: 1.0.0 → 2.0.0** (as K037 in D-54). The "Method" section gains one line: "The threat model's scope records the project's ASVS 5.0.0 level (SEC-TM-009)."

```
### SEC-TM-009 · MUST

Record the project's target OWASP ASVS level (L1, L2 or L3 of ASVS 5.0.0, as pinned in
K110) in the scope of the threat model (SEC-TM-002), with:

- the reason, based on the sensitivity of the data and functions the system handles and
  what its users expect;
- the ASVS chapters or sections that do not apply, each with a reason (for example V17
  when the system uses no WebRTC);
- the human who chose the level, and the date.

A human chooses the level. An agent may propose one, labelled as proposed
(GOV-EVID-002). Until a level is chosen, record it as an outstanding question and do not
assume one. A later change of level is recorded like a change to an accepted
requirement (REQ-ENG-008).

- **Concepts:** C112, C029
- **Sources:** missing-coverage.md GAP-SECREQ; licence-policy-and-gaps-pack.md §B.1; ASVS 5.0.0 "Which level to achieve" (asvs.owasp.org, K110)
- **Origin:** new
- **Status:** draft
- **Verification:** The threat model's scope names a level, a reason, the excluded chapters with reasons, an approver and a date.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-ASVS-LEVEL-RECORDED
- **Note:** No default level is set (D1). ASVS itself says most applications should strive for L2; that is input to the human's choice, not a KB default.
```

```
### SEC-TM-010 · MUST

Before a feature is planned (K022), write its security requirements when it adds or
changes any of: authentication, sessions or tokens; authorization; input or file
handling; an API; sensitive data; secrets or cryptography. Record each as a requirement
(K093) with `kind: security` that:

- states a property the system has (REQ-ENG-010);
- lists in `asvs_5_0` the ASVS 5.0.0 requirements it implements, from the chapters in
  scope at or below the project's level (SEC-TM-009), using the mapping in K110;
- is linked DERIVED_FROM each threat it mitigates (SEC-TM-005), where a threat model
  covers the feature;
- is linked to a test case or a named blocker (GOV-TRC-001).

A requirement may cite no ASVS ID when it comes only from a threat; it then says so in
`security_implications`.

- **Concepts:** C029, C112
- **Sources:** missing-coverage.md GAP-SECREQ; licence-policy-and-gaps-pack.md §B.1
- **Origin:** new
- **Status:** draft
- **Verification:** Requirement review; schema validation of `asvs_5_0`; trace links from threat to requirement to test.
- **Enforceability:** E-STRUCT
- **Checks:** CHK-SCHEMA-VALID; CHK-SECREQ-ASVS-REF; CHK-RTM-COMPLETE
- **Note:** The trigger list follows option a in the gaps pack (authentication, authorization, input, data, secrets), widened to sessions, files and APIs because they have their own ASVS chapters (V7, V5, V4).
```

```
### SEC-TM-011 · SHOULD

Keep an ASVS coverage list for the project: every ASVS 5.0.0 requirement at or below the
project's level in the chapters in scope, each with one disposition:

- covered: the requirement IDs (K093) that implement it;
- not applicable: the reason;
- waived: the waiver (K015).

Update it when a feature's security requirements are written (SEC-TM-010) and check it
before a release that contains such a feature and at the start of a security audit.

- **Concepts:** C112
- **Sources:** missing-coverage.md GAP-SECREQ; ASVS 5.0.0 "Assessment and Certification" (verification scope, K110)
- **Origin:** new
- **Status:** draft
- **Verification:** Coverage list against the K110 data file for the recorded level.
- **Enforceability:** E-DET
- **Checks:** CHK-SECREQ-COVERAGE
- **Note:** The list may be a K095 control assessment (rule_id SEC-TM-011, one row per ASVS ID) so no new schema is needed.
```

### 4.2 K020 Requirements Engineering (`kb/02-lifecycle/requirements-engineering.md`)

New SHOULD → **MINOR: 1.0.0 → 1.1.0** (MAJOR 2.0.0 if D2 grades it MUST).

```
### REQ-ENG-010 · SHOULD

Write a security requirement as a property of the system, in the form "The system MUST
…", in the project's own words, and cite the ASVS requirement it implements by ID
(K110). Do not copy ASVS text into the requirement: ASVS states each item as a
verification ("Verify that …"), which is an assessment, not a requirement (D-25).
Write an ASVS documentation requirement (the first section of a chapter) as a
requirement on the project's security documentation, linked to the implementation
requirement it supports.

- **Concepts:** C272, C112
- **Sources:** missing-coverage.md GAP-SECREQ; decision-log D-25; ASVS 5.0.0 "Documented security decisions" (K110)
- **Origin:** new
- **Status:** draft
- **Verification:** Requirements review: security requirements are positive statements with ASVS IDs and no copied ASVS text.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Complements REQ-ENG-006 (statement quality). Also keeps CC BY-SA 4.0 text out of project records (D4).
```

---

## 5. Schema change: K093 `asvs_5_0`

K093 has `kind: security` and `security_implications`, but no field for ASVS IDs. K090 findings already have `security.asvs_5_0` (an unpatterned string list). Proposal: the same name on K093, with the official ID pattern. Made in `kb/tools/build/gen_w1_schemas.py` (schemas regenerate) with fixtures in `gen_fixtures.py`; the field is optional, so existing records stay valid.

```json
"asvs_5_0": {
  "type": "array",
  "description": "SEC-TM-010: ASVS 5.0.0 requirement IDs this requirement implements, in the official v<version>-<chapter>.<section>.<requirement> form (K110)",
  "items": {
    "type": "string",
    "pattern": "^v5\\.0\\.0-([1-9]|1[0-7])\\.[0-9]+\\.[0-9]+$"
  },
  "uniqueItems": true,
  "minItems": 0
}
```

**Fixtures:** valid `valid-security-asvs.json` (`kind: security`, `asvs_5_0: ["v5.0.0-8.2.2"]`, a test case); invalid `invalid-asvs-id-format.json` (`asvs_5_0: ["V8.2.2"]`, the CSV form).

**Choice made for you:** no `if kind = security then require asvs_5_0`, because a requirement from a threat alone may have no ASVS ID (SEC-TM-010 handles it by rule). No `threat_ids` field: K094 `DERIVED_FROM` (requirement → threat, K016) already carries the link.

**K090 (D5):** adding the same pattern to `finding.security.asvs_5_0` would reject finding records that use another form, which is an obligation change on accepted records. Recommended instead: leave K090 as it is and let CHK-SECREQ-ASVS-REF report non-conforming finding IDs as WARN.

---

## 6. Checks

| Check | Kind | Rule | What it does | Proposed mode |
|---|---|---|---|---|
| CHK-KB-ASVS-IDS | KB (`kb_check.py`) | K110 | Every ASVS ID in K110 exists in `asvs-5.0.0-requirements.json`, its level matches, and the file's SHA-256 and count (345) match the recorded values | Blocking (E-DET, inline self-test) |
| CHK-ASVS-LEVEL-RECORDED | Output (`check_outputs.py`) | SEC-TM-009 | The threat model names an ASVS 5.0.0 level (`L1`/`L2`/`L3`), a reason and an approver; N/A when the project has no threat model | Report-only |
| CHK-SECREQ-ASVS-REF | Output | SEC-TM-010 | Each `asvs_5_0` ID in K093 (and K090) records exists in the data file; IDs above the recorded level reported as INFO; non-`v5.0.0-` forms in K090 WARN | Report-only, blocking candidate after a pilot |
| CHK-SECREQ-COVERAGE | Output | SEC-TM-011 | Every ID at or below the level in the in-scope chapters has a disposition | Report-only (permanently, as an inventory) |
| CHK-SCHEMA-VALID, CHK-RTM-COMPLETE | Output (existing) | SEC-TM-010 | Field format; requirement → test or blocker | Unchanged (blocking) |

K100 (`kb/07-checks/check-catalog.md`) gains the four rows; `check_outputs.py` gains self-test cases for each planted violation (CHK-KB-OUTPUT-CHECKS). No check can verify the *quality* of a requirement (REQ-ENG-010 stays E-JUDG).

---

## 7. Effort and versions

| Part | Effort |
|---|---|
| K110 X1–X3 (inventory, tag fix, data file from the CSV) | S |
| K110 X4 full mapping, 297 requirements against about 40 rule rows, plus the sample review | M |
| Four rules, K039 / K020 front matter and version bumps, K093 field and fixtures | S |
| Four checks with self-tests, K100 rows | M |
| **Total** | **M–L** (the gaps pack estimated M before the requirement count was known) |

**Versions after approval:** K039 2.0.0; K020 1.2.0 (2.0.0 if REQ-ENG-010 is MUST); K110 1.1.0; K100 MINOR for new rows; K093 gains an optional field (covered by the KB release version, D-53). `last_reviewed` 2026-11-18 or the change date. The catalog entries and the gap register's GAP-SECREQ row are updated in the same change.

---

## 8. Decisions

### D1 — Level selection (gaps pack option a or b)

| Option | Effect |
|---|---|
| **a (recommended)** | Each project records a level with a reason (SEC-TM-009); no KB default. Follows ASVS, which leaves the level to the organisation's risk analysis |
| b | Option a plus a KB default (for example L1 everywhere, L2 where personal or payment data is processed). The threshold is invented; ASVS states only that "most applications should be striving" for L2 |
| c | Default L2, citing that ASVS sentence. Sourced, but turns ASVS guidance into a KB obligation |

**Decision:** ☑ a ☐ b ☐ c — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-60).

### D2 — The four rules

| # | Rule | Choice made for you |
|---|---|---|
| 1 | SEC-TM-009 · MUST — record the level | In the threat model's scope, not a new register; a change of level follows REQ-ENG-008 |
| 2 | SEC-TM-010 · MUST — per-feature security requirements as K093 records | Trigger list widened to sessions, files and APIs; requirement may have no ASVS ID if it comes from a threat only |
| 3 | SEC-TM-011 · SHOULD — ASVS coverage list | SHOULD, not MUST: a full list at L2 is about 220 rows for 15 chapters |
| 4 | REQ-ENG-010 · SHOULD — positive form, own words, cite by ID | SHOULD, like REQ-ENG-006; MUST would make K020 2.0.0; SHOULD makes it 1.2.0 |

**Decision:** ☑ Approve all ☐ Approve with changes (list numbers and grades) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-60).

### D3 — K110 extension

| Option | Effect |
|---|---|
| **a (recommended)** | X1–X4: tag fix, inventory, ID-and-level data file, full mapping of the 15 chapters, sample-reviewed |
| b | X1–X3 only: inventory and data file now; mapping later. Rules work, but projects pick ASVS IDs without KB guidance |
| c | Also map V10 and V17 (48 more requirements) although no KB rule covers them |

**Decision:** ☑ a ☐ b ☐ c — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-60).

### D4 — ASVS text in the KB

| Option | Effect |
|---|---|
| **a (recommended)** | IDs, levels, chapter and section names only; text read from the official files. Keeps CC BY-SA 4.0 ShareAlike terms out of the KB |
| b | Store requirement text in the data file, with attribution and the CC BY-SA 4.0 notice; that part of the KB is then under ShareAlike terms if distributed |

**Decision:** ☑ a ☐ b — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-60).

### D5 — ID format and schemas

| Option | Effect |
|---|---|
| **a (recommended)** | Official `v5.0.0-8.2.2` form everywhere; pattern on K093 `asvs_5_0` (new field); K090 unchanged, non-conforming IDs WARN |
| b | Same, plus the pattern on K090 `security.asvs_5_0` (may invalidate existing finding records) |
| c | CSV form `V8.2.2` (matches the data files, but ASVS says IDs without a version mean "latest") |

**Decision:** ☑ a ☐ b ☐ c — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-60).

### D6 — Checks

**Proposed:** the four checks in §6, in the modes shown (one KB check blocking, three output checks report-only).

**Decision:** ☑ Approve ☐ Approve with changes ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-60).

---

## Not in this pack

- **Any project's actual level or requirements:** chosen per project under SEC-TM-009, not here.
- **OAuth/OIDC and WebRTC rules:** V10 and V17 stay unmapped unless D3 c is chosen; a project using them still cites their IDs under SEC-TM-010.
- **ASVS 5.0.0 → 4.0.3 mappings:** ASVS publishes a "For Users of 4.0" chapter; not needed, since the KB never pinned 4.x.
- **Re-grading existing "Assess …" rules in K032–K038:** they stay assessments (D-25); the new requirements sit beside them.
