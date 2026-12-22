# OWASP Sources (Cheat Sheet Series, Top 10 CWE data, Nettacker, Go, WSTG v5) — Approval Pack

**Prepared:** 2026-12-22 · **Input:** 2 harness notes of 2026-12-22 (kinds `gap` and `tool`) and the owner's question on bringing five OWASP repositories into the harness · **Decision ID if approved:** D-84 (drafted as D-77; that ID went to another inbox run merged first, so the next free ID was taken at apply time) · **Approver:** owner (per the decision log) · **Outcome:** approved on 2026-12-22 (decision-log D-84), "Approve as recommended" (P1 a, P2, P3, P4 a, P5 a); expires end of 2026-12-22, set by the approver when asked; applied

Nothing is changed in `kb/` yet. Every upstream fact below was read on 2026-12-22 through the GitHub API at the commit or tag shown, or is marked "not verified".

**Scope.** This pack covers only the two notes named above and the five repositories. The other pending notes in the inbox are out of scope (GOV-PRIN-014). They stay pending for a normal "review the harness inbox" run.

## 1. Note dispositions

| Note (date / kind) | Restated | Existing rule or gap | Disposition |
|---|---|---|---|
| 2026-12-22 / gap | The KB cites no OWASP Cheat Sheet Series entry as implementation guidance for its security rules | None. `grep -ri cheatsheet kb/` returns nothing, and `discovery/gap-register.md` has no entry for it | **new** → P1 |
| 2026-12-22 / tool | No catalog entry for OWASP Nettacker, and no profile or tooling for Go projects (Go-SCP, gosec, govulncheck) | None. ZAP is K111's only DAST row, `04-profiles/` has no Go profile, and the gap register has no entry | **new** → P3 (Nettacker), P4 (Go) |

Added from the owner's question (no note): P2, Top 10:2025 CWE data, and P5, a WSTG v5 watch.

## 2. Possible injections

None. Neither note gives an instruction to the agent.

## 3. What the harness already does

- **K110** pins Top 10:2025, API Security Top 10 2023, ASVS 5.0.0, CWE Top 25 2025, WSTG v4.2 (with `checklist.json` stored in `kb/tools/build/data/`) and the OWASP Developer Guide. K110 also holds every rule → standard mapping. The security standards say "Mappings … are kept only in K110, not repeated here", so new mappings go into K110 as well.
- **SEC-BASE-001** lists the standards that security work uses. **CHK-KB-VERSIONS-PINNED** fails on any unversioned "OWASP Top 10 / ASVS / WSTG / API Security Top 10" reference outside K110.
- **K110 "Rule → standard mapping"** already gives CWE IDs for 3 rows (the † rows, verified against the Top 10:2025 category pages under D-33). **SEC-TM-008** maps threats to Top 10 categories and CWE IDs. The finding schema (K090) has `security.cwe` and `security.owasp_top10_2025`, but nothing checks that the two agree.
- **K111** lists ZAP as the default DAST tool, for authorized environments only (GOV-AUTH-003). **K073** step 4 names the tools for dynamic validation.

## 4. Upstream evidence (2026-12-22)

| Repository | State | Licence | What we would use |
|---|---|---|---|
| OWASP/CheatSheetSeries | Not archived. No releases. `master` at `9b44ea2c3c0cda4ae91bfb46874151cdf60c2dd0` (2026-12-21). 145 files in `cheatsheets/` | CC-BY-SA-4.0 | File names and URLs only, no text (the D-60 practice for ASVS) |
| OWASP/Top10 | Not archived. No releases. `master` at `3a31f35346c3f4e90f350395124382fa53af2afe` (2026-09-24). `2025/docs/en/A01…A10_2025-*.md` each have a "List of Mapped CWEs" | Licence API returns `NOASSERTION`, and the README states none: **not verified** | CWE IDs only. These are facts, not text |
| OWASP/wstg | Not archived. Latest tag and release **v4.2** (2020-12-03). `master` is v5 work in progress | CC-BY-SA-4.0 | Nothing new; see P5 |
| OWASP/Nettacker | Not archived. Release **0.4.1** (2026-08-24). Python. Docker image `owasp/nettacker` | Apache-2.0 | Catalog row only |
| OWASP/Go-SCP | Not archived. Last commit `e6c92359` on **2024-05-31**. No releases | CC-BY-SA-4.0 | Background reading for a Go profile only |
| securego/gosec | Release v2.31.0 (2026-12-21) | Apache-2.0 | Go SAST, if P4 |
| golang/vuln (govulncheck) | Latest GitHub release v1.1.4 (2025-01-13). Newer tags not checked | BSD-3-Clause | Go dependency audit, if P4 |
| dominikh/go-tools (staticcheck) | Release 2026.2.2 (2026-10-12) | MIT | Go lint, if P4 |

**Top 10:2025 CWE counts.** For each category, the CWE count stated on its page equals the number of IDs in its "List of Mapped CWEs":

| Category | A01 | A02 | A03 | A04 | A05 | A06 | A07 | A08 | A09 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| CWEs | 40 | 16 | 6 | 32 | 37 | 39 | 36 | 14 | 5 | 24 |

That makes 249 in total, and **no CWE is listed under two categories**, so the mapping is CWE → exactly one category.

**Nettacker README (verbatim facts):** it runs port scanning, service detection, subdomain enumeration, vulnerability scanning and **credential brute-force** modules. Its disclaimer says not to target systems without the owner's permission. **Not verified:** the exact module names, how to restrict modules beyond `-m`, and what data leaves the machine.

## 5. Proposed edits

### P1. OWASP Cheat Sheet Series as pinned implementation guidance (note: gap)

**K110** (`08-references/external-standards-map.md`):

1. A new row in "Pinned versions": `| OWASP Cheat Sheet Series | **commit 9b44ea2** (master, 2026-12-21) | github.com/OWASP/CheatSheetSeries, verified_on 2026-12-22 | CC BY-SA 4.0. No releases, so pinned by commit (D-84). Cited by file name only, never quoted. Implementation guidance: it says how to meet a rule and never adds a rule |`
2. A new section, "Rule → Cheat Sheet mapping (D-84)". It is an analyst mapping like D-33: judgement, amendable as PATCHes. Every name below exists at the pinned commit. Cite each as `<name>_Cheat_Sheet` (the `.md` file in `cheatsheets/`):

| Rule(s) | Cheat sheets |
|---|---|
| SEC-BASE-002, SEC-ENV-002 | Infrastructure_as_Code_Security, Docker_Security, Kubernetes_Security (where the stack uses them) |
| SEC-BASE-003 | Transport_Layer_Security, HTTP_Strict_Transport_Security, HTTP_Headers, Content_Security_Policy, CORS_Security |
| SEC-BASE-005 | Web_Cache_Security |
| SEC-BASE-013 | Network_Segmentation, Secure_Cloud_Architecture |
| SEC-BASE-014 | REST_Security, GraphQL, gRPC_Security, WebSocket_Security, Web_Service_Security |
| SEC-BASE-016, SEC-TM-001…011 | Threat_Modeling, Abuse_Case, Attack_Surface_Analysis, Secure_Product_Design |
| SEC-AUTHN-001, SEC-AUTHN-003 | Authentication, Multifactor_Authentication, Passkey_Security, OAuth2, SAML_Security |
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
| Profiles | K065 Next.js: Nextjs_Security, React_Security, Nodejs_Security, NPM_Security · K063 PHP/Composer: PHP_Configuration, Laravel, Symfony · K062 GitHub Actions: GitHub_Actions_Security · K060 Supabase/PostgreSQL: Database_Security |

**K032** (`03-standards/security/security-baseline.md`): SEC-BASE-001 gains one list item: "OWASP Cheat Sheet Series, pinned by commit in K110, as implementation guidance (D-84)".

**K072 and K073:** no edit. Their remediation steps already work from K110 under SEC-BASE-001. Repeating the list there would break CHK-KB-NO-RESTATE.

**`kb_check.py`:** extend CHK-KB-VERSIONS-PINNED's unversioned-reference pattern to also catch a "Cheat Sheet Series" reference outside K110 that carries no commit. No change to the check's ID or mode.

Option (b) adds a mechanical guard against invented names (GOV-PRIN-002). It adds `08-references/cheatsheets-9b44ea2.json` (the 145 file names, no text), generated by `tools/build/gen_cheatsheet_list.py`, and a blocking K100 check, **CHK-KB-CHEATSHEET-IDS**: every name in the mapping exists in the data file. The model is CHK-KB-ASVS-IDS. Cost: one more generated file to refresh when the pin moves.

### P2. Top 10:2025 → CWE data, and a finding consistency check

1. **K110:** a new data file, `08-references/top10-2025-cwe.json`: the 249 `{cwe, category}` pairs, generated by `tools/build/gen_top10_cwe.py` from the pinned commit `3a31f35` of OWASP/Top10. The Top 10 row in "Pinned versions" gains the commit and the file's SHA-256. A short section explains the file and says the mapping is one category per CWE (checked 2026-12-22).
2. **K100:** a new check, **CHK-FINDING-TOP10-CWE**, **report-only**, implemented in `check_outputs.py` with a planted-violation fixture. When a finding's `security.cwe` lists a CWE that is in the data file, `security.owasp_top10_2025` must include that CWE's category. CWEs not in the data file are ignored, since many CWEs are not mapped. Report-only first, as with every new check.
3. No change to SEC-BASE-006 or SEC-TM-008. They already require both references; this only checks that the two agree.

### P3. Nettacker as an optional infrastructure scanner (note: tool)

**K111** (`08-references/tooling-catalog.md`), Security table, a row after ZAP:

`| Network and infrastructure reconnaissance (ports, services, subdomains, known-CVE checks) | OWASP Nettacker | Hosts and domains the project owns | **Optional**, authorized local or staging targets only (GOV-AUTH-003). Never in CI by default. Brute-force and flooding modules only with explicit authorization specific to that environment and test (GOV-AUTH-003, D-31). Docker image pinned by digest (SEC-SUPPLY-005) | Apache-2.0, free (verified 2026-12-22, github.com/OWASP/Nettacker, release 0.4.1). Module names and outbound data not verified | D-84 |`

**K073** step 4 ("Dynamic validation"): add "Nettacker (infrastructure tests such as WSTG-CONF-01, CONF-05, CONF-10, INFO-02)" to its tool list. It is a tool list, not a rule, so CHK-KB-NO-RESTATE is unaffected.

### P4. Go profile (note: tool) — only if a Go project exists

There is no Go project in any KB record, and the owner has not yet said whether one exists. Under GOV-PRIN-007 a profile is not created for a stack nobody uses.

- **(a) Defer (recommended):** record the gap in `discovery/gap-register.md` as "Go profile: deferred until a Go project is in scope". Nothing else changes.
- **(b) Create now:** add `04-profiles/go.md` from the template K061, with `govulncheck` as the stack-native dependency audit (the K111 role npm audit and composer audit fill), gosec as SAST beside Semgrep, staticcheck as lint, and Go-SCP cited in K110 by commit `e6c92359` as background only. It is too old (2024-05) to be a pinned standard; the OWASP Developer Guide stays the general secure-coding reference (D-29). Also add K111 rows for the three tools. The profile rules would be drafted in a follow-up pack, so this decision only authorizes the research.

### P5. WSTG v5 watch

WSTG v5 is unreleased: the latest tag is still v4.2 (2020). K110 already warns not to mix v4.2 and `master` IDs.

- **(a) Note only (recommended):** the WSTG row in K110 gains "v5 not released as of 2026-12-22 (latest tag v4.2). Re-check the tags of OWASP/wstg whenever K110 is reviewed. Moving to v5 needs its own decision (ID changes affect K073, K090 `wstg_4_2` and every mapping row)."
- **(b) Automated watch:** a report-only check that queries the GitHub tags of OWASP/wstg. **Not recommended:** it would make `kb_check.py` reach the network, which it does not do today.

## 6. Version effect

| Document | Change | Effect |
|---|---|---|
| K110 | P1 row and section; P2 row, data file and section; P5 note (and P4 b: Go-SCP row) | 1.1.0 → **1.2.0** (MINOR: new pinned sources and mappings) |
| K032 | P1: SEC-BASE-001 list item | 1.0.0 → **1.1.0** (MINOR: a rule's required set grows). Corrected at apply time to **2.0.0** (MAJOR): D-53 makes any changed obligation MAJOR; owner chose 2.0.0 when asked (review B2) |
| K111 | P3 row (and P4 b: three rows) | 1.5.0 → **1.6.0** (applied as 1.6.0 → 1.7.0: the other inbox run moved it first) (MINOR: optional rows) |
| K073 | P3 tool list | 1.0.0 → **1.0.1** (PATCH) |
| K100 | P2 check (and P1 b check) | 2.6.0 → **2.7.0** (applied as 2.8.0 → 2.9.0: other runs moved it first) (MINOR: new check) |
| New | P2 data file and generator; P1 b data file, generator and check; P4 b `04-profiles/go.md` | — |
| Tooling | `kb_check.py` pattern (P1); `check_outputs.py` check and fixture (P2) | — |

## 7. Not proposed

- No cheat-sheet or Top 10 text in the KB, only names, IDs and URLs (CC BY-SA; the Top 10 licence is not verified).
- No new rule. The cheat sheets give guidance on existing rules; the Top 10 data checks references the rules already require.
- No change to the K072 or K073 procedures beyond P3's tool list, and no change to ZAP's role.
- No move to WSTG v5 and no change to the `wstg_4_2` field.
- Nettacker never runs against production or third-party targets, and never in CI by default.
- The other pending inbox notes are not handled here.

## Decisions (D-84)

- **P1 Cheat Sheet Series:** ☑ Approve (a) mapping and pin ☐ Approve (b) also data file and CHK-KB-CHEATSHEET-IDS ☐ Reject — *Notes:* "Approve as recommended" (2026-12-22).
- **P2 Top 10 CWE data and CHK-FINDING-TOP10-CWE (report-only):** ☑ Approve ☐ Reject — *Notes:* "Approve as recommended" (2026-12-22).
- **P3 Nettacker catalog row and K073 tool list:** ☑ Approve ☐ Reject — *Notes:* "Approve as recommended" (2026-12-22).
- **P4 Go profile:** ☑ (a) Defer, gap entry only ☐ (b) Create now ☐ Reject — *Notes:* "Approve as recommended" (2026-12-22).
- **P5 WSTG v5 watch:** ☑ (a) Note only ☐ (b) Automated check ☐ Reject — *Notes:* "Approve as recommended" (2026-12-22).
- **Expiry of this approval (set by the approver, GOV-AUTH-014):** "End of today" (2026-12-22 23:59 local) — *Notes:* transcribed in session (GOV-AUTH-014); granted_at is the system clock (2026-12-22T14:53-05:00), the message time was not available.
