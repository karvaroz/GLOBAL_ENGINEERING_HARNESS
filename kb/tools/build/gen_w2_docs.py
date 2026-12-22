"""One-time generator for W2 documents: K032-K038, K045, K025, K062, K110."""
import csv, json, os, sys; sys.exit("Frozen (D-NEXT): kb/ is the source of truth. See kb/tools/build/README.md.")
root, wstg_path = sys.argv[1], sys.argv[2]
kb = os.path.join(root, 'kb')
reg = {r['concept_id']: r for r in csv.DictReader(open(os.path.join(root, 'discovery', 'concept-register.csv'), encoding='utf-8'))}
ALL_RULES = []

def R(rid, level, statement, concepts=(), extra=(), origin='source', verification='review', enf='E-JUDG', checks=(), note=None, drop=()):
    srcs, seen = [], set()
    dk = {d.replace(' ', '') for d in drop}
    def add(x):
        k = x.replace(' ', '')
        if x and k not in seen and k not in dk:
            seen.add(k); srcs.append(x)
    for c in concepts:
        for x in reg[c]['sources'].split(';'):
            add(x.strip())
    for e in extra:
        add(e)
    if not srcs: srcs = ['none (new in W2)']
    ALL_RULES.append(rid)
    out = [f"### {rid} · {level}", "", statement.strip(), "",
           f"- **Concepts:** {', '.join(concepts) if concepts else '—'}",
           f"- **Sources:** {'; '.join(srcs)}",
           f"- **Origin:** {origin}", "- **Status:** draft",
           f"- **Verification:** {verification}", f"- **Enforceability:** {enf}",
           f"- **Checks:** {', '.join(checks) if checks else '—'}"]
    if note: out.append(f"- **Note:** {note}")
    return "\n".join(out) + "\n"

def FM(**kw):
    lines = ["---"] + [f"{k}: [{', '.join(v)}]" if isinstance(v, list) else f"{k}: {v}" for k, v in kw.items()] + ["---"]
    return "\n".join(lines) + "\n"

# Every file this script writes was approved by a human (decision-log D-33). kb/ is now
# their source of truth; regenerating must not overwrite them. Edit them in kb/ directly.
FROZEN_ALL = True

def write(rel, fm, body, rules=None):
    if FROZEN_ALL and os.path.exists(os.path.join(kb, rel)):
        print(f"skip {rel}: approved, edit kb/ directly (D-33)")
        return
    p = os.path.join(kb, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    txt = fm + "\n" + body.strip() + "\n"
    if rules: txt += "\n## Rules\n\n" + "\n".join(rules)
    open(p, 'w', encoding='utf-8', newline='\n').write(txt)

C = dict(modes=['greenfield', 'brownfield-feature', 'brownfield-audit'], status='draft', version='0.1.0', owner='unassigned', last_reviewed='2026-11-12')
REQ_VER = """
## How to read the rules

Rules in this standard fall into two kinds:

- **Requirement**: a property the system must have. Written only where a source states it as a property or principle (D-25).
- **Assessment**: something an auditor must evaluate. The statement starts with "Assess" or "Verify". Items that appear only in "Consider / Evaluate" lists are assessments (D-25). A failed assessment becomes a finding (K090) with a severity (K013).

Mappings to OWASP Top 10:2025, ASVS 5.0.0 and WSTG v4.2 are kept only in K110, not repeated here.
"""

# ---------------- K032 baseline ----------------
r = [
 R('SEC-BASE-001', 'MUST', "Security work uses the external standards pinned in K110, at the versions recorded there:\n\n- OWASP Top 10:2025\n- OWASP API Security Top 10 2023\n- OWASP ASVS 5.0.0\n- CWE Top 25 2025\n- OWASP WSTG v4.2\n- OWASP Developer Guide, pinned by access date 2026-11-12 (D-29; replaces the archived Secure Coding Practices)\n\nDo not cite an unversioned standard.", ['C110', 'C111', 'C112', 'C113', 'C114', 'C115'], extra=['decision-log D-17', 'decision-log D-29', 'outdated-content.md §6'], origin='decision', verification='Findings and reports cite versioned references.', enf='E-DET', checks=['CHK-KB-VERSIONS-PINNED']),
 R('SEC-BASE-002', 'MUST', "Assess the security configuration:\n\n- server and application configuration;\n- debug mode;\n- default credentials;\n- default files and administrative interfaces;\n- publicly exposed resources;\n- backup and temporary files;\n- environment configuration;\n- cloud and hosting configuration.", ['C124'], extra=['D08 §3 A02', 'D09 §3 4.2'], verification='Control assessment (K095).', enf='E-TOOL'),
 R('SEC-BASE-003', 'MUST', "Assess transport and browser-facing configuration: HTTPS enforcement, TLS configuration, HTTP security headers, and the CORS policy. This rule is the single home for CORS.", ['C124'], extra=['D03 §3', 'D09 §3 4.2', 'D12 §3B'], verification='Configuration review; dynamic check in an authorized environment (GOV-AUTH-003).', enf='E-DET', checks=['CHK-SEC-HEADERS', 'CHK-CORS-POLICY']),
 R('SEC-BASE-004', 'MUST', "Assess backup and recovery security: backup access, backup exposure, and the ability to restore.", ['C145'], verification='Control assessment.'),
 R('SEC-BASE-005', 'MUST', "Assess cache isolation and whether sensitive data is cached (server, CDN or browser, including browser cache weaknesses). This rule is the single home for caching.", ['C133'], verification='Control assessment.'),
 R('SEC-BASE-006', 'MUST', "Every security finding records the following, using the `security` extension of K090:\n\n- applicable references (CWE, OWASP Top 10:2025 category, ASVS 5.0.0 requirement, WSTG v4.2 test ID);\n- a realistic attack scenario;\n- exploitability and business impact;\n- impact on confidentiality, integrity and availability;\n- root cause;\n- remediation;\n- the regression tests required to prevent recurrence.", ['C136'], extra=['D09 §7', 'D05 §7', 'D06 §6', 'D10 §5'], verification='Schema validation of findings (exploitability and business_impact fields).', enf='E-DET', checks=['CHK-SCHEMA-VALID']),
 R('SEC-BASE-007', 'MUST', "Use CVSS 4.0 only where a meaningful score can be established. Record the vector and the scoring assumptions. Never invent a score.", ['C065'], verification='K090 requires vector + assumptions when cvss_4_0 is present.', enf='E-DET', checks=['CHK-SCHEMA-VALID']),
 R('SEC-BASE-008', 'MUST', "Keep three kinds of result separate: confirmed vulnerabilities, potential risks or code-quality weaknesses, and hardening recommendations.", ['C004'], extra=['D09 §7', 'D08 §2', 'D03 §1'], verification='Finding confidence and severity (Informational for hardening).', enf='E-STRUCT'),
 R('SEC-BASE-009', 'MUST', "Do not stop after automated scanners. Assess every applicable control even when it is hard to automate.", ['C138'], extra=['D09 §3'], verification='Control assessment covers all applicable K110 entries.', enf='E-STRUCT'),
 R('SEC-BASE-010', 'MUST', "Verify security with the techniques that apply:\n\n- SAST;\n- software composition analysis;\n- secret scanning;\n- DAST, in authorized environments only (GOV-AUTH-003);\n- unit, integration, security and regression tests;\n- build and deployment checks.", ['C143'], extra=['D08 §5 PHASE 7'], verification='Report lists techniques executed and their evidence.', enf='E-STRUCT'),
 R('SEC-BASE-011', 'MUST', "Assess security-sensitive operations end to end: trace each one from the frontend through the backend to the database. Identify entry points, trust boundaries, attack surfaces and the most important attack paths.", ['C144', 'C073'], extra=['D08 §2'], verification='Discovery report trust-boundary section; attack paths in executive summary.', enf='E-STRUCT'),
 R('SEC-BASE-012', 'MUST', "Base security assessments on the actual architecture and code. A generic OWASP checklist without investigating the repository is not an assessment.", ['C018'], extra=['D08 §10', 'D09 §11'], verification='Every assessment row cites implementation evidence or NOT_VERIFIED.', enf='E-STRUCT'),
 R('SEC-BASE-013', 'MUST', "Assess infrastructure and network exposure: publicly exposed services, server permissions, hosting configuration and HTTPS/TLS termination.", ['C124'], extra=['D03 §3 Infrastructure and deployment', 'D08 §4'], verification='Control assessment.'),
 R('SEC-BASE-014', 'MUST', "Assess API security:\n\n- authentication on protected endpoints;\n- authorization at resource and operation level;\n- request validation;\n- rate limits;\n- sensitive data exposure;\n- API key handling;\n- public versus private endpoints;\n- abuse and enumeration protection.\n\nMap findings to the OWASP API Security Top 10 2023 (K110). The API engineering standard (K040) will reference this rule.", ['C161'], extra=['D03 §3 API security', 'D08 §4', 'D08 §1 (API Security Top 10)'], verification='Control assessment per endpoint group.', enf='E-TOOL'),
 R('SEC-BASE-015', 'MUST', "Assess information-gathering exposure:\n\n- fingerprinting and technology identification (servers, frameworks, applications);\n- application entry points and execution paths;\n- architecture and infrastructure discovery;\n- exposed files, metafiles and metadata;\n- information leakage, including through search engines and page content;\n- HTTP methods allowed.", ['C073'], extra=['D09 §3 4.1', 'D09 §3 4.2', 'WSTG v4.2 (K110)'], verification='WSTG-INFO tests; WSTG-CONF-06.', enf='E-TOOL'),
 R('SEC-BASE-016', 'MUST', "Assess security design: missing security controls, abuse cases, sensitive workflows, insecure architectural decisions, and trust boundaries. The structured threat-modeling method will live in K039 (gap); until then, record these items as an assessment.", ['C144'], extra=['D08 §3 A06', 'D11 §8'], verification='Control assessment; abuse-case review.', enf='E-JUDG'),
]
write('03-standards/security/security-baseline.md', FM(id='K032', title='Security Baseline', layer='standard', domains=['SEC', 'SEC-CONFIG'], scope='universal', **C,
      depends_on=['K010', 'K012', 'K013'], related=['K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K039', 'K050', 'K110'], sources=['D08', 'D09', 'D03 §3', 'D06 §6', 'D10 §5', 'D12 §3B', 'D05 §7', 'D07 §6'], supersedes=[]), """
# Security Baseline

## Purpose

This is the entry point for all security standards. It holds the cross-cutting security rules and points to the sub-standards:

| ID | Sub-standard |
|---|---|
| K033 | Authentication and sessions |
| K034 | Authorization and access control |
| K035 | Input handling and injection |
| K036 | Secrets, cryptography and environments |
| K037 | Supply chain |
| K038 | Logging, errors and abuse resistance |
| K039 | Threat modeling (gap; not yet written) |
| K050 | Privacy and data protection (planned). Until it exists, privacy and sensitive-data protection (D08 §4, D10 §5, D12 §3C) are open gaps (GAP-PRIV). |

The governance rules apply throughout: GOV-PRIN-011 (secure by design, fail securely), GOV-PRIN-012 (never weaken security controls), GOV-EVID-009 (no findings from tool output alone) and GOV-EVID-010 (no "secure" claim based only on an absence of findings).

## Scope

Every system in every mode. Technology-specific controls belong in profiles.

## Requirement candidates (D-25)

These items appear in the sources only as "consider / evaluate" checklist entries, so they are written as **assessments**. Promoting any of them to a requirement ("the system MUST …") needs a recorded decision:

| Candidate | Current assessment rule |
|---|---|
| Authentication on every protected endpoint | SEC-AUTHN-001 |
| Brute-force protection | SEC-AUTHN-002 |
| CSRF protection | SEC-SESS-002 |
| Server-side authorization at resource and operation level | SEC-AUTHZ-001 |
| Input validation and output encoding | SEC-INPUT-001 |
| File-upload validation | SEC-INPUT-004 |
| Webhook signature verification | SEC-INTEG-001 |
| No privileged keys exposed to clients | SEC-SECRETS-002 | The Supabase / PostgreSQL profile (K060) implements it as SEC-SUPA-007.
""" + REQ_VER, r)

# ---------------- K033 authn/session ----------------
r = [
 R('SEC-AUTHN-001', 'MUST', "Assess whether every protected endpoint and operation requires authentication.", ['C116'], extra=['D06 §6 Application security', 'D03 §3 API security'], verification='Route/handler inventory vs. authentication middleware; negative tests without credentials.', enf='E-TOOL'),
 R('SEC-AUTHN-002', 'MUST', "Assess the protection of authentication against brute force.", ['C116', 'C123'], extra=['D06 §6 Application security', 'D08 §3 A07', 'D09 §3 4.4'], verification='Lock-out / throttling test (WSTG-ATHN-03).', enf='E-TOOL'),
 R('SEC-AUTHN-003', 'MUST', "Assess the authentication mechanisms:\n\n- credential transport over encrypted channels;\n- default credentials;\n- password policy;\n- password storage (hashing);\n- MFA, where applicable;\n- password change, reset and account recovery workflows;\n- authentication bypass;\n- alternative authentication channels;\n- remember-password functions.\n\nBrowser cache weaknesses are assessed under SEC-BASE-005.", ['C116', 'C126'], extra=['D08 §3 A07', 'D09 §3 4.4', 'D03 §3', 'D07 §6', 'WSTG v4.2 (K110)'], verification='Control assessment; WSTG-ATHN tests.', enf='E-TOOL'),
 R('SEC-AUTHN-004', 'MUST', "Assess identity management:\n\n- role definitions;\n- user registration;\n- account provisioning;\n- account lifecycle, including deactivation and reactivation;\n- identity verification;\n- account enumeration and guessable accounts (single home for enumeration);\n- username policy.", ['C116'], extra=['D09 §3 4.3', 'D07 §4', 'WSTG v4.2 (K110)'], verification='WSTG-IDNT tests.', enf='E-TOOL'),
 R('SEC-SESS-001', 'MUST', "Assess session and token management:\n\n- token properties;\n- cookie security attributes;\n- session fixation;\n- exposed session variables;\n- logout and invalidation;\n- session timeout and expiration;\n- concurrent sessions;\n- session puzzling and hijacking;\n- JWT and token validation and expiration.", ['C119'], extra=['D09 §3 4.6', 'D08 §3 A07', 'D05 §7', 'WSTG v4.2 (K110)'], verification='WSTG-SESS tests.', enf='E-TOOL', note='WSTG v4.2 has no dedicated JWT test ID; JWT is assessed under WSTG-SESS-01 and ASVS 5.0.0 V9 (K110).'),
 R('SEC-SESS-002', 'MUST', "Assess CSRF protection on state-changing requests wherever the authentication mechanism is vulnerable to it (for example cookie-based sessions).", ['C119'], extra=['D06 §6 Application security ("CSRF protection where applicable")', 'D07 §6', 'D09 §3 4.6'], verification='WSTG-SESS-05; code review of state-changing routes.', enf='E-TOOL'),
]
write('03-standards/security/authentication-and-sessions.md', FM(id='K033', title='Authentication and Sessions', layer='standard', domains=['SEC-AUTHN', 'SEC-SESS'], scope='universal', **C,
      depends_on=['K032'], related=['K034', 'K036', 'K040', 'K042', 'K045'], sources=['D08 §3 A07', 'D09 §3 4.3 4.4 4.6', 'D07 §6', 'D03 §3', 'D06 §6', 'D05 §7'], supersedes=[]), """
# Authentication and Sessions

## Purpose

This standard covers proving identity and maintaining an authenticated session. Authorization is in K034. Storage of credentials and tokens is in K036.
""" + REQ_VER, r)

# ---------------- K034 authz ----------------
r = [
 R('SEC-AUTHZ-001', 'MUST', "Verify that authorization is enforced server-side on every sensitive operation, at both resource level and operation level. Being authenticated does not authorize access to a particular resource or operation.", ['C117'], extra=['D06 §6 Application security', 'D09 §4'], verification='Trace per protected operation (SEC-AUTHZ-005); permission tests (K045).', enf='E-TOOL'),
 R('SEC-AUTHZ-002', 'MUST', "Verify that the backend enforces every restriction the frontend shows. Frontend restrictions (hidden buttons, disabled routes, client-side checks) alone are not access controls.", ['C117'], extra=['D07 §5', 'D10 §5', 'D09 §3 4.11'], verification='Negative API tests bypassing the UI.', enf='E-TOOL'),
 R('SEC-AUTHZ-003', 'MUST', "Grant least-privilege permissions to users, roles, service accounts, API keys and database roles.", ['C118'], extra=['D06 §2', 'D06 §6 Application security'], verification='Role/grant inventory review.', enf='E-JUDG'),
 R('SEC-AUTHZ-004', 'MUST', "Assess access control:\n\n- role-based and attribute-based access control;\n- permission inheritance;\n- horizontal and vertical privilege escalation;\n- IDOR / BOLA and direct object access;\n- tenant isolation and cross-user / cross-organization data access;\n- protection of administrative functionality;\n- database-level access restrictions;\n- access after role changes and after account deactivation.\n\nDirectory traversal and file include are assessed under SEC-INPUT-002.", ['C118'], extra=['D08 §3 A01', 'D09 §3 4.5', 'D10 §5', 'D07 §5'], verification='WSTG-ATHZ tests; role-permission matrix (QA-PERM-001).', enf='E-TOOL'),
 R('SEC-AUTHZ-005', 'MUST', "For each protected operation, trace the request lifecycle. Determine the actual security boundary, the existing protections, any bypass possibilities and the related tests. Establish whether the caller is authorized for that specific resource and operation, not only whether the caller is authenticated.", ['C117'], extra=['D09 §4'], verification='Trace evidence attached to the control assessment.', enf='E-JUDG'),
 R('SEC-AUTHZ-006', 'MUST', "Assess database access controls:\n\n- grants and privileges;\n- row-level security on every relevant exposed table where the database supports it;\n- policies and role boundaries;\n- privileged functions (for example PostgreSQL SECURITY DEFINER);\n- privilege escalation through the database;\n- database credentials and connection security.", ['C134'], extra=['D06 §6', 'D03 §3 Database security', 'D08 §4'], verification='Catalog queries per database; Supabase specifics in K060 (SEC-SUPA-001 … -006).', enf='E-TOOL'),
]
write('03-standards/security/authorization-and-access-control.md', FM(id='K034', title='Authorization and Access Control', layer='standard', domains=['SEC-AUTHZ', 'DB-SEC', 'API-SEC'], scope='universal', **C,
      depends_on=['K032', 'K033'], related=['K040', 'K041', 'K045', 'K060'], sources=['D08 §3 A01', 'D09 §3 4.5', 'D09 §4', 'D07 §5', 'D03 §3', 'D10 §5', 'D06 §6'], supersedes=[]), """
# Authorization and Access Control

## Purpose

This standard defines who may do what to which data, and how that is enforced. API engineering (K040) and database engineering (K041) depend on it. Permission tests are specified in K045 (QA-PERM-001).
""" + REQ_VER, r)

# ---------------- K035 input ----------------
r = [
 R('SEC-INPUT-001', 'MUST', "Assess input validation at trust boundaries and output encoding for the context in which output is used.", ['C120'], extra=['D06 §6 Application security', 'D05 §7', 'D08 §3 A05'], verification='Code review; INPV/CLNT tests.', enf='E-TOOL'),
 R('SEC-INPUT-002', 'MUST', "Assess injection:\n\n- SQL injection and unsafe queries;\n- NoSQL injection;\n- command injection;\n- LDAP injection;\n- server-side template injection;\n- reflected, stored and DOM-based XSS;\n- insecure deserialization;\n- path traversal and file include (single home);\n- HTTP parameter pollution.", ['C120'], extra=['D08 §3 A05', 'D09 §3 4.7', 'D03 §3', 'D06 §6'], verification='SAST candidates + traced confirmation (GOV-EVID-009); WSTG-INPV tests.', enf='E-TOOL', checks=['CHK-SAST-NEW']),
 R('SEC-INPUT-003', 'MUST', "Where the system makes outbound requests influenced by input, assess server-side request forgery (SSRF).", ['C121'], verification='WSTG-INPV-19.', enf='E-TOOL'),
 R('SEC-INPUT-004', 'MUST', "Assess file upload and download security: validation, type and content checks, storage location, path handling, integrity, and malicious or unexpected files.", ['C122'], extra=['D06 §6 Application security ("File upload validation")', 'D08 §3 A08'], verification='WSTG-BUSL-08/09; code review.', enf='E-TOOL'),
 R('SEC-CLIENT-001', 'MUST', "Assess client-side security:\n\n- DOM-based vulnerabilities;\n- JavaScript execution;\n- client-side storage;\n- clickjacking;\n- web messaging;\n- browser-side information disclosure;\n- client-side authorization assumptions.\n\nCORS is assessed under SEC-BASE-003.", ['C132'], extra=['D09 §3 4.11'], verification='WSTG-CLNT tests.', enf='E-TOOL'),
]
write('03-standards/security/input-handling-and-injection.md', FM(id='K035', title='Input Handling and Injection', layer='standard', domains=['SEC-INPUT', 'SEC-CLIENT'], scope='universal', **C,
      depends_on=['K032'], related=['K040', 'K042', 'K045'], sources=['D08 §3 A05 A08', 'D09 §3 4.7 4.11', 'D03 §3', 'D06 §6', 'D05 §7'], supersedes=[]), """
# Input Handling and Injection

## Purpose

This standard covers untrusted input reaching interpreters, the filesystem, outbound requests and the browser.
""" + REQ_VER, r)

# ---------------- K036 secrets/crypto/env ----------------
r = [
 R('SEC-SECRETS-001', 'MUST', "Never commit secrets or credentials to source control, including history, and never hardcode them. For logs, see SEC-LOG-001.", ['C125'], extra=['D06 §2 principle 11', 'D11 §5', 'D03 §3 Secrets and configuration'], verification='Secret scanning of tree and history.', enf='E-DET', checks=['CHK-SECRETS-TREE', 'CHK-SECRETS-HISTORY']),
 R('SEC-SECRETS-002', 'MUST', "Assess whether privileged keys (service-role, admin or server API keys) are exposed to clients or public configuration. Assess the handling of API keys, database credentials, private keys, tokens, environment secrets and deployment secrets.", ['C125'], extra=['D06 §6 Secret scanning', 'D06 §6 Supabase (service-role key exposure)', 'D03 §3'], verification='Secret scanning; client bundle and public env-var review.', enf='E-DET', checks=['CHK-SECRETS-TREE']),
 R('SEC-SECRETS-003', 'SHOULD', "Manage secrets with a secrets manager that supports per-environment scoping, CI/CD authentication, rotation, access control and auditability. The product (for example Doppler, named in D11) is a profile decision.", ['C147'], extra=['decision-log D-14'], verification='Environment architecture review (K049).'),
 R('SEC-ENV-001', 'MUST', "Isolate environments:\n\n- development never uses production credentials;\n- staging uses independent staging resources wherever possible;\n- access to production credentials is restricted.", ['C146'], verification='Environment/secret mapping review.', enf='E-STRUCT'),
 R('SEC-ENV-002', 'MUST', "Assess configuration risks: unsafe environment configurations, differences between production and development configuration, and overly permissive permissions.", ['C125'], extra=['D03 §3 Secrets and configuration'], verification='Control assessment.'),
 R('SEC-CRYPTO-001', 'MUST', "Assess cryptography:\n\n- encryption in transit and at rest;\n- password hashing;\n- weak algorithms;\n- insecure random number generation;\n- hardcoded keys;\n- key management, rotation and lifecycle;\n- TLS configuration;\n- insecure storage of credentials and tokens;\n- sensitive information exposure.", ['C126'], extra=['D08 §3 A04', 'D09 §3 4.9', 'D07 §6'], verification='WSTG-CRYP tests; code and config review.', enf='E-TOOL'),
]
write('03-standards/security/secrets-cryptography-and-environments.md', FM(id='K036', title='Secrets, Cryptography and Environments', layer='standard', domains=['SEC-SECRETS', 'SEC-CRYPTO', 'INF-SECRETS'], scope='universal', **C,
      depends_on=['K032'], related=['K041', 'K048', 'K049', 'K050'], sources=['D11 §5', 'D08 §3 A04', 'D09 §3 4.9', 'D03 §3', 'D06 §6', 'D07 §6'], supersedes=[]), """
# Secrets, Cryptography and Environments

## Purpose

This standard covers protecting secrets, using cryptography correctly, and isolating environments. Product-specific secret-manager guidance, such as for Doppler, belongs in a profile (D-14).
""" + REQ_VER, r)

# ---------------- K037 supply chain ----------------
r = [
 R('SEC-SUPPLY-001', 'MUST', "Assess dependencies: known vulnerable packages, outdated dependencies, unmaintained libraries, dependency versions and lockfiles, package integrity, third-party scripts, and supply-chain risks.", ['C131'], extra=['D06 §6 Dependency auditing', 'D08 §3 A03'], verification='SCA + manual review of flagged packages.', enf='E-TOOL', checks=['CHK-DEPS-VULN', 'CHK-LOCKFILE']),
 R('SEC-SUPPLY-002', 'MUST', "Before merging, review dependency vulnerabilities. A change must not introduce a new critical security vulnerability unless a waiver covers it (K015).", ['C131', 'C230'], extra=['D06 §8 quality gates'], verification='CI dependency gate.', enf='E-DET', checks=['CHK-DEPS-VULN']),
 R('SEC-SUPPLY-003', 'MUST', "Assess CI/CD pipeline security and build and deployment integrity, including untrusted updates.", ['C131'], extra=['D08 §3 A03', 'D08 §3 A08'], verification='Pipeline review; CI profile rules (K062).', enf='E-TOOL'),
 R('SEC-SUPPLY-004', 'SHOULD', "Inventory and audit dependency licences.", ['C074'], drop=['D05 §3', 'D05§3'], verification='Licence report.', enf='E-DET', checks=['CHK-LICENSE']),
]
write('03-standards/security/supply-chain-security.md', FM(id='K037', title='Supply-Chain Security', layer='standard', domains=['SEC-SUPPLY'], scope='universal', **C,
      depends_on=['K032'], related=['K048', 'K062', 'K111'], sources=['D08 §3 A03 A08', 'D06 §6', 'D06 §8', 'D10 §1 §3'], supersedes=[]), """
# Supply-Chain Security

## Purpose

This standard covers third-party code, build integrity and the dependency lifecycle. Adding a new dependency also requires a justification under GOV-PRIN-005.

## Known gap (GAP-SUPPLY)

The corpus has no content on:
- SBOMs;
- build provenance and artifact signing;
- dependency pinning policy;
- dependency update cadence (GAP-DEPS).

These are **not** added here, because consolidation rule 9 forbids inventing standards. They need human-approved content.
""" + REQ_VER, r)

# ---------------- K038 logging/errors/abuse ----------------
r = [
 R('SEC-LOG-001', 'MUST', "Logs never contain passwords, tokens, secrets or personal data. This is the single home for this rule.", ['C127'], extra=['D10 §13', 'D06 §6 Application security', 'D11 §5', 'decision-log D-27'], drop=['D09 §4', 'D09§4'], origin='decision', verification='Log scanning in test runs; code review of logging calls.', enf='E-TOOL', checks=['CHK-LOG-SENSITIVE']),
 R('SEC-LOG-002', 'MUST', "Assess security logging and alerting:\n\n- authentication events;\n- authorization failures;\n- administrative actions;\n- suspicious activity;\n- auditing of sensitive operations;\n- audit trails;\n- log integrity;\n- alerting and monitoring.", ['C127'], extra=['D08 §3 A09', 'D10 §5', 'D07 §6', 'D12 §3B'], verification='Control assessment.'),
 R('SEC-ERR-001', 'MUST', "Assess how exceptional conditions are handled:\n\n- unhandled exceptions;\n- fail-open behaviour;\n- improper error handling;\n- transaction failures;\n- resource exhaustion;\n- unexpected application states;\n- information disclosure through errors (stack traces, database errors, inconsistent error responses).", ['C128'], extra=['D08 §3 A10', 'D09 §3 4.8'], verification='WSTG-ERRH tests; code review.', enf='E-TOOL'),
 R('SEC-ABUSE-001', 'MUST', "Assess rate limiting and abuse prevention on exposed endpoints, including bypass of rate limits.", ['C123'], extra=['D03 §3', 'D06 §6', 'D08 §4'], verification='Dynamic test in an authorized environment.', enf='E-TOOL'),
 R('SEC-BIZ-001', 'MUST', "Assess business-logic abuse:\n\n- business-rule bypass;\n- workflow manipulation and invalid state transitions;\n- race conditions and time-of-check/time-of-use;\n- transaction abuse;\n- duplicate operations and submissions;\n- price, quantity and financial manipulation;\n- approval bypass.\n\nAccount enumeration is assessed under SEC-AUTHN-004.", ['C129'], extra=['D09 §3 4.10', 'D08 §3 A06', 'D12 §3D'], verification='WSTG-BUSL tests; abuse-case review.', enf='E-JUDG'),
 R('SEC-INTEG-001', 'MUST', "Assess webhook authentication and signature verification.", ['C130'], extra=['D03 §3 API security', 'D08 §3 A08'], verification='Code review of webhook handlers; negative test with forged signature.', enf='E-TOOL'),
 R('SEC-INTEG-002', 'MUST', "Assess data integrity and integration security: data tampering, third-party integrations, background jobs and queues, and external service integrations.", ['C130'], extra=['D08 §3 A08', 'D08 §4'], verification='Control assessment.'),
]
write('03-standards/security/logging-errors-and-abuse-resistance.md', FM(id='K038', title='Logging, Errors and Abuse Resistance', layer='standard', domains=['SEC-LOG', 'SEC-ERR', 'SEC-BIZ'], scope='universal', **C,
      depends_on=['K032'], related=['K047', 'K055', 'K045'], sources=['D08 §3 A06 A08 A09 A10', 'D09 §3 4.8 4.10', 'D10 §5 §13', 'D06 §6', 'D03 §3', 'D12 §3D'], supersedes=[]), """
# Logging, Errors and Abuse Resistance

## Purpose

This standard covers security observability, failing securely, and resisting misuse of legitimate functionality. Operational monitoring is covered separately in K047.
""" + REQ_VER, r)

# ---------------- K045 testing ----------------
r = [
 R('QA-STRAT-001', 'MUST', "Design the testing strategy for the project's actual architecture. Inspect the existing testing tools and conventions before recommending new ones.", ['C190', 'C022'], extra=['D07 §10', 'D06 §7'], verification='Automation strategy section cites existing tooling.'),
 R('QA-STRAT-002', 'MUST', "Consider every applicable test level and record the reason for any level that is excluded:\n\n- unit, integration, API, component, functional, end-to-end;\n- regression, security, authorization/permission, database, smoke;\n- performance, accessibility;\n- build validation and deployment verification.", ['C190'], extra=['D03 §6', 'D05 §9', 'D06 §7', 'D07 §10', 'D10 §9', 'D12 §3F'], verification='Strategy table, one row per level.', enf='E-STRUCT'),
 R('QA-STRAT-003', 'MUST', "Identify critical business workflows and security-sensitive components, and cover them first with automated regression tests. Identify code that exists but has never been tested or executed.", ['C191'], extra=['D12 §3F'], verification='Coverage matrix of critical workflows.', enf='E-STRUCT', checks=['CHK-TESTS-CRITICAL']),
 R('QA-STRAT-004', 'MUST', "Measure coverage, but never treat a coverage percentage as proof of correctness.", ['C192'], drop=['D09 §6', 'D09§6'], verification='Coverage reports state what they measure.', enf='E-DET', checks=['CHK-COVERAGE-REPORT']),
 R('QA-STRAT-005', 'MUST', "Never replace working functionality with mocks just to make tests pass.", ['C193'], verification='Code review of test doubles.'),
 R('QA-STRAT-006', 'MUST', "Tests never modify production data. Dynamic tests also follow GOV-AUTH-003.", ['C194'], verification='Test environment configuration review.', enf='E-TOOL'),
 R('QA-STRAT-007', 'MUST', "Every bug fix includes a regression test that fails before the fix and passes after it. An exception requires a waiver (K015).", ['C195'], extra=['decision-log D-16'], origin='decision', verification='Task schema requires tests or a waiver for BUGFIX and SECURITY_FIX.', enf='E-STRUCT', checks=['CHK-FIX-HAS-REGRESSION-TEST', 'CHK-SCHEMA-VALID']),
 R('QA-STRAT-008', 'SHOULD', "Every new feature has documented acceptance criteria and the appropriate automated tests.", ['C196'], verification='Requirement and task records.', enf='E-STRUCT', checks=['CHK-TASK-COMPLETE']),
 R('QA-STRAT-009', 'MUST', "Track whether each test is implemented (exists) separately from its result. Record results with the test_result vocabulary (K013): D10's \"not executed\" is NOT_RUN and \"blocked by missing infrastructure\" is BLOCKED.", ['C205', 'C051'], verification='Schema validation.', enf='E-DET', checks=['CHK-VOCAB-VALID']),
 R('QA-CASE-001', 'MUST', "Write test cases to K092: unique ID, requirement link, scenario, preconditions, test data, exact steps, verifiable expected result, priority, type (positive / negative / edge case), automation status, and result.", ['C197', 'C198'], verification='Schema validation.', enf='E-DET', checks=['CHK-SCHEMA-VALID']),
 R('QA-CASE-002', 'MUST', "Functional test design covers:\n\n- core functionality;\n- business rules and validations;\n- forms and input validation;\n- CRUD operations;\n- API endpoints;\n- database operations;\n- calculations and workflows;\n- notifications and integrations;\n- file uploads and downloads;\n- search, filters, sorting and pagination;\n- error handling;\n- edge cases;\n- invalid, missing, duplicated and unexpected data;\n- concurrent operations;\n- state transitions;\n- data consistency.", ['C198'], extra=['D07 §3'], verification='Coverage by functional area in the QA report.', enf='E-STRUCT'),
 R('QA-PERM-001', 'MUST', "Build a role-permission matrix from the documented roles. For each role, record what it may view, create, edit, delete, approve, export and manage, and which records it may access (scoped by organization, ownership, assignment or other documented rules).\n\nTest every permission positively and negatively, including:\n\n- unauthorized attempts;\n- privilege escalation, horizontal and vertical;\n- direct URL access;\n- API access without permission;\n- access after a role change;\n- access after account deactivation;\n- cross-user and cross-organization access.", ['C199'], extra=['D07 §5'], verification='Matrix + test cases with role field.', enf='E-STRUCT'),
 R('QA-JRN-001', 'MUST', "For every user type, test complete end-to-end journeys with an expected outcome at each important step. Cover where applicable:\n\n- first-time use;\n- registration and onboarding;\n- authentication and logout;\n- main workflows;\n- profile management;\n- data creation and updates;\n- approvals;\n- notifications;\n- documents;\n- financial transactions;\n- administration;\n- error and recovery;\n- account deactivation and reactivation.", ['C200'], verification='Journey catalogue with E2E test IDs.', enf='E-STRUCT'),
 R('QA-SEC-001', 'MUST', "Each security test case states the attack scenario, execution method, expected secure behaviour, severity and evidence required. Together, the security tests cover the assessments in K032–K038.", ['C140'], extra=['D07 §6'], verification='Test-case security extension (K092).', enf='E-STRUCT'),
 R('QA-DATA-001', 'MUST', "Test data integrity:\n\n- constraints and required fields;\n- foreign keys, unique constraints and relationships;\n- referential integrity;\n- transactions and rollbacks;\n- duplicate prevention;\n- concurrent updates;\n- data consistency;\n- soft and permanent deletes;\n- audit history;\n- data isolation;\n- migration compatibility;\n- backup and restoration.\n\nVerify that a failed operation never leaves partial or inconsistent data.", ['C173', 'C174'], extra=['D07 §7'], verification='DB integrity test suite.', enf='E-STRUCT'),
 R('QA-API-001', 'MUST', "For every API endpoint and external integration, document:\n\n- method;\n- authentication and permissions;\n- request and response schemas;\n- validation rules;\n- success and failure scenarios;\n- rate limits;\n- timeout, retry and idempotency behaviour;\n- logging and monitoring.\n\nTest invalid tokens, missing permissions, malformed payloads, unexpected responses, service failures and integration outages.", ['C160'], extra=['D07 §8'], verification='API test catalogue.', enf='E-STRUCT'),
 R('QA-NFR-001', 'MUST', "Define measurable non-functional tests where applicable: performance, load, stress, scalability, availability, reliability, accessibility, browser compatibility, mobile responsiveness, usability, error recovery and observability.\n\nUse only documented thresholds. Record any missing target as requiring clarification, and never invent one.", ['C201', 'C213'], verification='NFR plan lists target source or "clarification required".', enf='E-STRUCT'),
 R('QA-AUTO-001', 'MUST', "The automation strategy states:\n\n- which tests belong at which level;\n- existing and missing coverage;\n- recommended tools (reusing existing ones first);\n- test data and environment requirements;\n- CI/CD integration;\n- execution frequency;\n- reporting and evidence storage.\n\nPrioritize automation by business risk and regression impact.", ['C190', 'C191'], extra=['D07 §10'], verification='Automation strategy document.', enf='E-STRUCT'),
 R('QA-DEF-001', 'MUST', "Keep a defect and gap register covering:\n\n- missing, ambiguous and untestable requirements;\n- missing acceptance criteria;\n- unimplemented functionality;\n- incorrect behaviour;\n- security and permission gaps;\n- missing tests;\n- integration risks;\n- technical dependencies;\n- environment blockers.\n\nEach entry records severity, impact, the related requirement, the recommended action and the responsible area.", ['C203'], extra=['D07 §11'], verification='Register at docs/registers/defects-and-gaps.md (K017).', enf='E-STRUCT'),
 R('QA-REL-001', 'MUST', "Before a release is called ready, evaluate at least these gates:\n\n- critical requirements validated;\n- critical and high-priority tests passed;\n- no unresolved critical vulnerabilities;\n- role and permission tests passed;\n- data integrity validated;\n- critical journeys passed;\n- regression testing completed;\n- integration testing completed;\n- backup and recovery requirements validated;\n- known limitations documented;\n- required evidence available.\n\nNever mark a release ready on assumptions or incomplete evidence.", ['C204'], extra=['D07 §12'], verification='Release readiness checklist with evidence per gate.', enf='E-STRUCT'),
]
write('03-standards/testing-and-quality-assurance.md', FM(id='K045', title='Testing and Quality Assurance', layer='standard', domains=['QA'], scope='universal', **C,
      depends_on=['K012', 'K013', 'K016', 'K021'], related=['K034', 'K035', 'K039', 'K040', 'K041', 'K026', 'K092', 'K093', 'K076'], sources=['D07', 'D05 §9', 'D06 §7', 'D10 §9', 'D03 §6', 'D12 §3F', 'decision-log D-16'], supersedes=[]), """
# Testing and Quality Assurance

## Purpose

This standard defines what to test, how test cases are specified, and when evidence is sufficient. It consolidates D07 in full plus the testing sections of D03, D05, D06, D10 and D12.

Governance rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-TRC-001 | Every requirement has a test or a blocker |
| GOV-EVID-006 | No "passed" claim without execution |
| GOV-EVID-011 | Coverage denominators |
| GOV-AUTH-003 | Dynamic tests only in authorized environments |

## Known gaps (`missing-coverage.md` GAP-TEST)

The corpus does not cover:
- a test-data management standard;
- a flaky-test policy;
- a test-environment strategy;
- coverage expectations (D10 §9 asks for them but gives none).

These are not invented here.

K021 (acceptance criteria) is a dependency but has not been written yet (W4).
""", r)

# ---------------- K025 independent verification ----------------
r = [
 R('AI-VERIFY-001', 'MUST', "A code change is verified by an agent session or person other than its author. This extends GOV-AUTH-011 (review) to verification.", ['C266'], extra=['decision-log D-03c', 'consolidation-plan §6.2 CHK-VERIFIER-INDEPENDENT'], origin='decision', verification='Session/identity comparison.', enf='E-DET', checks=['CHK-VERIFIER-INDEPENDENT']),
 R('AI-VERIFY-002', 'MUST', "For every in-scope finding from an external review or audit, answer all of these with evidence:\n\n1. Does the issue exist?\n2. Is the original description accurate?\n3. What is the root cause?\n4. What is the actual impact?\n5. Can it be reproduced or demonstrated?\n6. Is there already a partial or complete fix?\n7. Are there related problems that were not identified?\n8. What evidence supports the conclusion?", ['C044'], extra=['D04 §3'], verification='Review-validation extension of K090.', enf='E-STRUCT'),
 R('AI-VERIFY-003', 'MUST', "Give every external finding a validation_status (K013) with supporting evidence. Never ignore a finding silently, including false positives and already-fixed items.", ['C044'], extra=['D04 §3', 'D04 §10'], verification='Traceability appendix (report template T5).', enf='E-STRUCT', checks=['CHK-FINDING-DISPOSITION']),
 R('AI-VERIFY-004', 'MUST', "Do not limit verification to the supplied document. Review the relevant code independently, and record additional problems as new findings, each with concrete evidence.", ['C266'], extra=['D04 §4'], verification='New-findings section present.', enf='E-STRUCT'),
 R('AI-VERIFY-005', 'MUST', "For every documented control:\n\n- locate the implementation;\n- verify that it is active;\n- identify the applications and endpoints it covers;\n- inspect how it is enforced;\n- check for bypasses;\n- inspect the related tests;\n- record any gap between the documentation and the implementation.\n\nRecord the result as control_claim_status (K013).", ['C045', 'C006'], extra=['D09 §6'], verification='Existing-controls validation report.', enf='E-STRUCT'),
 R('AI-VERIFY-006', 'MUST', "A passing unit test does not by itself establish that a control is secure in production. Record the environment in which each verification happened (GOV-EVID-013).", ['C192'], extra=['D09 §6'], verification='evidence_level per control.', enf='E-DET'),
]
write('02-lifecycle/independent-verification.md', FM(id='K025', title='Independent Verification', layer='lifecycle', domains=['GOV', 'AI-VERIFY'], scope='universal', **C,
      depends_on=['K011', 'K012', 'K013'], related=['K075', 'K073', 'K024'], sources=['D04', 'D09 §6', 'C044', 'C045', 'C141', 'C266', 'decision-log D-03c'], supersedes=[]), """
# Independent Verification

## Purpose

This is the maker/checker stage of the harness: claims are re-verified independently before anyone relies on them. It covers both external review documents (D04) and claims made in documentation (D09 §6).

Governance rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-EVID-015 | Never accept prior reports as fact |
| GOV-EVID-006 | Retest before declaring something fixed |
| GOV-EVID-009 | Trace execution paths, not keywords |
| GOV-PRIN-014 | Scope and exclusions |
""", r)

# ---------------- K062 GitHub Actions profile ----------------
r = [
 R('CICD-GHA-001', 'MUST', "Run workflows on pull requests and relevant branches covering:\n\n1. code quality;\n2. security scanning;\n3. dependency auditing;\n4. automated tests;\n5. build validation;\n6. secret detection.", ['C230'], extra=['D06 §8'], verification='Workflow inventory.', enf='E-STRUCT'),
 R('CICD-GHA-002', 'MUST', "No workflow deploys to production automatically. A production deployment job requires a manual human approval step.", ['C234'], extra=['D06 §8', 'decision-log D-14'], verification='Parse workflow YAML for production deploy jobs and approval gating.', enf='E-DET', checks=['CHK-NO-PROD-AUTODEPLOY'], note='Mechanism example (origin new, needs approval): a GitHub environment with required reviewers.'),
 R('CICD-GHA-003', 'MUST', "Pin every third-party action to a full commit SHA.", [], extra=['decision-log D-14'], origin='decision', verification='Regex over uses: lines.', enf='E-DET', checks=['CHK-GHA-PINNED-ACTIONS']),
 R('CICD-GHA-004', 'MUST', "Provide secrets through GitHub encrypted secrets or environments, scoped to the jobs that need them (logging: SEC-LOG-001). Declare least-privilege `permissions` for the workflow token in every workflow.", ['C125'], extra=['decision-log D-14 (secret scoping)'], origin='new', verification='Workflow review.', enf='E-DET', note='Least-privilege token permissions are new in W2 (derived from SEC-AUTHZ-003). Needs approver.'),
 R('CICD-GHA-005', 'SHOULD', "Use the free default toolchain (D-15 revised). Existing equivalent tooling satisfies this rule (D-28):\n\n- Gitleaks for secrets (organization accounts need a free licence key for gitleaks-action);\n- Semgrep CE for SAST (rules licensed for internal, non-SaaS use);\n- Dependabot plus the stack's native audit for dependencies;\n- CodeQL optionally, on public repositories only.", ['C017', 'C142'], extra=['decision-log D-15 (revised)', 'decision-log D-28', 'outdated-content.md §6.2'], origin='decision', verification='Workflow inventory vs. tooling catalog (K111).', enf='E-STRUCT'),
 R('CICD-GHA-006', 'MUST', "Protect the default branch: merging requires the CICD-GHA-001 checks to pass as required status checks.", ['C230'], extra=['decision-log D-14 (required checks)', 'D11 §4'], origin='decision', verification='Repository branch-protection settings.', enf='E-DET'),
 R('CICD-GHA-007', 'MUST', "CI workflows run the same checks as the project's local check scripts, with clear output and meaningful exit codes.", ['C232'], extra=['D05 §6', 'decision-log D-14'], verification='Compare workflow steps with local script.', enf='E-STRUCT', checks=['CHK-CI-LOCAL-PARITY']),
 R('CICD-GHA-008', 'MUST', "Quality gates block a merge when any of these is true:\n\n- a new lint, format or type violation compared with the default branch;\n- a new SAST finding at blocking severity;\n- a suppression added without a waiver;\n- a new critical dependency vulnerability;\n- an exposed secret;\n- a failing critical test;\n- a failing build.\n\nExisting violations are baselined, not hidden (GOV-PRIN-010).", ['C230', 'C233'], extra=['D06 §8', 'decision-log D-15 (revised)'], origin='decision', verification='Workflow inspection; gate run results.', enf='E-DET', checks=['CHK-LINT-FORMAT-TYPES', 'CHK-SAST-NEW', 'CHK-SUPPRESSION-WAIVER', 'CHK-DEPS-VULN', 'CHK-SECRETS-TREE', 'CHK-TESTS-CRITICAL', 'CHK-BUILD']),
]
write('04-profiles/github-actions.md', FM(id='K062', title='GitHub Actions Profile', layer='profile', domains=['CICD'], scope='tech', **C,
      depends_on=['K048', 'K061', 'K037'], related=['K111', 'K011'], sources=['D06 §8', 'D03 §7', 'decision-log D-14 D-15'], supersedes=[]), """
# GitHub Actions Profile

## Purpose

This is the first technology profile (D-14). It applies when a project uses GitHub Actions for CI/CD. It extends the CI/CD standard (K048, not written yet) and the supply-chain standard (K037).

A profile may only make rules stricter. It never relaxes a universal MUST.
""", r)

# ---------------- K110 standards map ----------------
w = json.load(open(wstg_path, encoding='utf-8'))['categories']
wstg_lines = []
for name, c in w.items():
    wstg_lines.append(f"| {c['id']} | {name} | " + "; ".join(f"{t['id']} {t['name']}" for t in c['tests']) + " |")
mapping = [
 ("SEC-BASE-002", "A02", "V13", "WSTG-CONF-01…05, CONF-08…11"),
 ("SEC-BASE-003", "A02, A04", "V12, V3", "WSTG-CONF-07, CRYP-01, CLNT-07 (CORS)"),
 ("SEC-BASE-004", "A02", "V14", "— (CONF-04 belongs to SEC-BASE-002)"),
 ("SEC-BASE-005", "A02", "V14", "WSTG-ATHN-06 (browser cache)"),
 ("SEC-BASE-013", "A02", "V13", "WSTG-CONF-01, CONF-05"),
 ("SEC-BASE-014", "A01, A05; API1–API10:2023", "V4", "WSTG-APIT-01 (GraphQL only)"),
 ("SEC-BASE-015", "A02", "V13", "WSTG-INFO-01…10, CONF-06"),
 ("SEC-BASE-016", "A06", "V15", "—"),
 ("SEC-AUTHN-001", "A07", "V6", "WSTG-ATHN-04"),
 ("SEC-AUTHN-002", "A07", "V6", "WSTG-ATHN-03"),
 ("SEC-AUTHN-003", "A07, A04", "V6, V11", "WSTG-ATHN-01…10"),
 ("SEC-AUTHN-004", "A07", "V6", "WSTG-IDNT-01…05"),
 ("SEC-SESS-001", "A07", "V7, V9", "WSTG-SESS-01…04, SESS-06…09"),
 ("SEC-SESS-002", "A01", "V3", "WSTG-SESS-05"),
 ("SEC-AUTHZ-001…005", "A01; API1, API3, API5:2023", "V8", "WSTG-ATHZ-02…04, IDNT-01"),
 ("SEC-AUTHZ-006", "A01", "V8", "—"),
 ("SEC-INPUT-001…002", "A05, A08 (deserialization)", "V1, V2", "WSTG-INPV-01…18, CLNT-01, ATHZ-01 (path traversal)"),
 ("SEC-INPUT-003", "A01; API7:2023", "V1", "WSTG-INPV-19"),
 ("SEC-INPUT-004", "A05, A08 (review: A06?)", "V5", "WSTG-BUSL-08, BUSL-09"),
 ("SEC-CLIENT-001", "A05 (review: A02/A06 for clickjacking)", "V3", "WSTG-CLNT-01…06, CLNT-08…13"),
 ("SEC-SECRETS-001…002", "A04, A02 (review: D08 files secrets in repos under A03)", "V13, V11", "—"),
 ("SEC-ENV-001…002", "A02", "V13", "WSTG-CONF-02"),
 ("SEC-CRYPTO-001", "A04", "V11, V12, V14", "WSTG-CRYP-01…04, ATHN-01"),
 ("SEC-SUPPLY-001…003", "A03, A08", "V15", "—"),
 ("SEC-SUPPLY-004", "— (licence compliance is not a Top 10 category)", "—", "—"),
 ("SEC-LOG-001…002", "A09", "V16", "—"),
 ("SEC-ERR-001", "A10", "V16", "WSTG-ERRH-01, ERRH-02"),
 ("SEC-ABUSE-001", "A06; API4:2023", "V2", "WSTG-ATHN-03, BUSL-05, BUSL-07"),
 ("SEC-BIZ-001", "A06; API6:2023", "V2", "WSTG-BUSL-01…07"),
 ("SEC-INTEG-001…002", "A08", "V4, V15", "WSTG-BUSL-03"),
]
write('08-references/external-standards-map.md', FM(id='K110', title='External Standards Map', layer='reference', domains=['SEC', 'UX-A11Y', 'GOV'], scope='universal', **C,
      depends_on=[], related=['K032', 'K044', 'K072', 'K073'], sources=['decision-log D-17', 'outdated-content.md §6', 'wstg v4.2 checklist/checklist.json'], supersedes=[]), """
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
| WCAG | **2.2**, level AA | w3.org/WAI/standards-guidelines/wcag | WCAG 3 is a draft and is not used |
| OWASP Developer Guide | **accessed 2026-11-12** | owasp.org | Has no version numbers. Pinned by access date (D-29), an explicit exception to D-17. Replaces the archived Secure Coding Practices (OUT-09). |
| OWASP Top 10 for Agentic Applications | **2026** (Dec 2025) | genai.owasp.org | Input for K054 (gap) |
| OWASP Top 10 for LLM Applications | 2025 page / 2026 announced | genai.owasp.org | **Conflicting official pages. Re-check before pinning** (OUT-17a). |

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
""" + "\n".join(wstg_lines) + """

## Rule → standard mapping

**Status: analyst mapping (origin new, draft). Needs human review before use in compliance reporting.**

- Top 10 and ASVS mappings are at **category / chapter level** only. ASVS requirement-level IDs are not mapped yet.
- WSTG IDs are taken from the verified v4.2 list above.

| Rule(s) | OWASP Top 10:2025 | ASVS 5.0.0 chapter | WSTG v4.2 |
|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in mapping) + """
""")

# ---------------- catalog update ----------------
cp = os.path.join(kb, '00-meta', 'catalog.json')
cat = json.load(open(cp, encoding='utf-8'))
for d in cat['documents']:
    if d['id'] in ('K025', 'K032', 'K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K045', 'K062', 'K110'):
        d['status'] = 'written'
json.dump(cat, open(cp, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('rules', len(ALL_RULES))
