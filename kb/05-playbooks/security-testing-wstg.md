---
id: K073
title: Security Testing — OWASP WSTG v4.2
layer: playbook
domains: [SEC, SEC-TEST]
scope: universal
modes: [brownfield-audit]
status: approved
version: 1.0.4
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K070, K032, K033, K034, K035, K036, K037, K038, K025, K110, K090, K091, K095]
related: [K072, K025]
sources: [D09, duplicate-analysis NOT-DUP-01, decision-log D-81, decision-log D-84, decision-log D-89, decision-log D-NEXT]
supersedes: []
---

# Security Testing — OWASP WSTG v4.2

## Purpose

Run an evidence-based security assessment of the current repository, using OWASP WSTG v4.2 (K110) as the testing methodology. This is a security assessment, not a general code-quality review.

## When to use

When the user needs test-level security assurance, or a WSTG test matrix with an explicit coverage percentage.

**Modes:** brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `authorized_environments` | no | Local or staging environments approved for dynamic testing |
| `wstg_version` | no | Defaults to v4.2. If a newer version is used, record its version and maturity. |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K032, K033, K034, K035, K036, K037, K038, K025, K110.

## Governing rules

This playbook applies the rules below. Their text lives only in the referenced standards.

| Rule | Topic |
|---|---|
| GOV-PRIN-001 | inspect first |
| GOV-PRIN-002 | never invent |
| GOV-AUTH-001 | read-only tier |
| GOV-AUTH-002 | forbidden in read-only |
| GOV-EVID-001 | evidence for every claim |
| GOV-EVID-002 | facts vs assumptions |
| GOV-PRIN-017 | no secrets in outputs |
| GOV-PRIN-020 | report limitations |
| GOV-EVID-003 | code is not proof |
| GOV-EVID-004 | docs are not implementation |
| GOV-EVID-005 | config is not active config |
| GOV-EVID-009 | trace, not keywords |
| GOV-EVID-010 | no compliance claim |
| GOV-EVID-012 | four assessment fields |
| GOV-PRIN-008 | no duplicate controls |
| GOV-AUTH-004 | approval before implementation |
| GOV-AUTH-007 | no destructive operations |
| SEC-BASE-006 | security finding fields |
| SEC-BASE-008 | vulnerability vs hardening |
| SEC-BASE-011 | end-to-end tracing |
| SEC-BASE-012 | actual architecture |
| SEC-AUTHZ-005 | request-lifecycle tracing |
| SEC-BASE-007 | CVSS without invention |
| SEC-BASE-009 | beyond scanners |
| GOV-AUTH-003 | authorized dynamic tests |
| GOV-EVID-011 | coverage denominators |
| AI-VERIFY-005 | existing controls |
| AI-VERIFY-006 | unit test is not proof |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)
- Production penetration tests or data modification (GOV-AUTH-003, GOV-AUTH-007)
- Denial-of-service or load-flooding tests outside the conditions of GOV-AUTH-003 (D-31)

## Procedure

1. **Repository discovery.** Run K070 with the `security` extension. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001). Record the confirmed architecture, entry points, trust boundaries, external dependencies, authentication and authorization flows, initial attack surface, and limitations.
2. **Test matrix.** For every WSTG v4.2 test ID in K110, record:
   - applicability;
   - application or component;
   - testing method;
   - evidence;
   - result (K013 verdict);
   - limitations.

   Keep tests that are hard to automate in the matrix. Also assess every SEC rule that K110 maps to each category, so that items with no v4.2 test ID are not missed (for example concurrent sessions, JWT validation, race conditions, and client-side authorization assumptions).

   **Checkpoint:** report the confirmed architecture, the available evidence and the limitations after discovery and the matrix. Then proceed through the audit in manageable groups.
3. **Static audit, in this priority order** (D09 §4):
   1. authentication bypass;
   2. authorization bypass;
   3. IDOR;
   4. privilege escalation;
   5. SQL injection;
   6. XSS;
   7. CSRF;
   8. SSRF;
   9. file upload and download;
   10. sensitive information exposure;
   11. broken access controls;
   12. insecure cryptography;
   13. insecure session handling;
   14. missing rate limiting;
   15. business logic;
   16. insecure API endpoints;
   17. database permission weaknesses;
   18. secrets exposure;
   19. insecure third-party integrations;
   20. inadequate security logging.

   For each potential issue, trace the execution path, identify the security boundary, check existing protections, examine bypasses, inspect related tests, and determine exploitability.

   Optional source of candidates: the code-level hunt of K072 step 2a, under the same conditions; its results are validated under K075 before they enter the matrix. Its six-phase mode runs target code and counts as a dynamic test (GOV-AUTH-003) (D-81).
4. **Dynamic validation.** Run only in authorized environments. Tools may include ZAP, Nettacker (infrastructure tests such as WSTG-CONF-01, CONF-05, CONF-10, INFO-02), Semgrep, CodeQL (public repositories), dependency and secret scanners, browser developer tools, curl, application test suites, and database policy checks. Record the exact test conditions. If no runtime environment exists, mark the affected tests as requiring dynamic validation.
5. **Existing-controls validation.** Apply AI-VERIFY-005 to every documented control.
6. **Classification.** Record findings to K090 per SEC-BASE-006, SEC-BASE-007 and SEC-BASE-008, adding the WSTG v4.2 ID. For every false positive, explain why it is not exploitable, with the evidence K013 requires for FALSE_POSITIVE: the control, its location and that it runs on every path that can reach the issue (GOV-EVID-018).
7. **Remediation planning.** Write P0–P3 tasks (K091) with finding reference, affected files, dependencies, tests, acceptance criteria and regression risks. D09's S/M/L estimate maps to `effort` (D-05). Wait for approval.

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| README.md | Markdown | `docs/security/wstg/README.md` |
| 01-repository-discovery.md | Markdown | `docs/security/wstg/01-repository-discovery.md` |
| 02-wstg-test-matrix.md | Markdown | `docs/security/wstg/02-wstg-test-matrix.md` |
| 03-static-analysis.md | Markdown | `docs/security/wstg/03-static-analysis.md` |
| 04-dynamic-testing.md | Markdown | `docs/security/wstg/04-dynamic-testing.md` |
| 05-security-findings.md | Markdown + K090 findings + K099 T11 candidate log | `docs/security/wstg/05-security-findings.md` |
| 06-existing-controls-validation.md | Markdown + K095 control assessment | `docs/security/wstg/06-existing-controls-validation.md` |
| 07-coverage-gaps.md | Markdown | `docs/security/wstg/07-coverage-gaps.md` |
| 08-risk-assessment.md | Markdown | `docs/security/wstg/08-risk-assessment.md` |
| 09-remediation-plan.md | Markdown + K091 tasks | `docs/security/wstg/09-remediation-plan.md` |
| 10-retest-report.md | Markdown | `docs/security/wstg/10-retest-report.md` |

## Completion criteria

- [ ] Matrix covers every applicable WSTG v4.2 test
- [ ] Only files supported by actual work are created; if dynamic testing was not done, its report is marked pending
- [ ] Every finding has a WSTG ID, location and evidence
- [ ] Coverage percentage states its denominator

## Final report

Use a **T4** executive summary covering:
- total applicable tests, and how many passed, failed, were inconclusive, were not performed, and were not applicable;
- confirmed vulnerabilities by severity;
- potential vulnerabilities;
- existing controls validated;
- security coverage percentage, with its denominator;
- major architectural weaknesses;
- highest-priority remediation actions.

Never count untested scenarios as passed (GOV-EVID-011).

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-security-testing-wstg",
  "name": "Security Testing — OWASP WSTG v4.2",
  "purpose": "Run an evidence-based security assessment of the current repository, using OWASP WSTG v4.2 (K110) as the testing methodology. This is a security assessment, not a general code-quality review.",
  "when_to_use": "When the user needs test-level security assurance, or a WSTG test matrix with an explicit coverage percentage.",
  "modes": [
    "brownfield-audit"
  ],
  "required_context": [
    "K070",
    "K032",
    "K033",
    "K034",
    "K035",
    "K036",
    "K037",
    "K038",
    "K025",
    "K110"
  ],
  "inspection_procedure": [
    "Discovery (security)",
    "WSTG v4.2 matrix",
    "Static audit in priority order",
    "Dynamic validation where authorized",
    "Existing controls"
  ],
  "required_evidence": [
    "file:line",
    "WSTG ID",
    "dynamic test conditions"
  ],
  "applicable_standards": [
    "GOV-PRIN-001",
    "GOV-PRIN-002",
    "GOV-AUTH-001",
    "GOV-AUTH-002",
    "GOV-EVID-001",
    "GOV-EVID-002",
    "GOV-PRIN-017",
    "GOV-PRIN-020",
    "GOV-EVID-003",
    "GOV-EVID-004",
    "GOV-EVID-005",
    "GOV-EVID-009",
    "GOV-EVID-010",
    "GOV-EVID-012",
    "GOV-PRIN-008",
    "GOV-AUTH-004",
    "GOV-AUTH-007",
    "SEC-BASE-006",
    "SEC-BASE-008",
    "SEC-BASE-011",
    "SEC-BASE-012",
    "SEC-AUTHZ-005",
    "SEC-BASE-007",
    "SEC-BASE-009",
    "GOV-AUTH-003",
    "GOV-EVID-011",
    "AI-VERIFY-005",
    "AI-VERIFY-006",
    "GOV-EVID-018"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)",
    "Production penetration tests or data modification (GOV-AUTH-003, GOV-AUTH-007)",
    "Denial-of-service or load-flooding tests outside the conditions of GOV-AUTH-003 (D-31)"
  ],
  "execution_steps": [
    "Discovery",
    "Matrix",
    "Static",
    "Dynamic",
    "Controls",
    "Classify",
    "Remediation plan"
  ],
  "validation_requirements": [
    "Matrix covers every applicable WSTG v4.2 test",
    "Only files supported by actual work are created; if dynamic testing was not done, its report is marked pending",
    "Every finding has a WSTG ID, location and evidence",
    "Coverage percentage states its denominator"
  ],
  "expected_report_format": "docs/security/wstg/ 01-10 + T4",
  "acceptance_criteria": [
    "Completion criteria met"
  ],
  "inputs": [
    {
      "name": "repo_path",
      "description": "Project root",
      "required": true
    },
    {
      "name": "authorized_environments",
      "description": "Local or staging environments approved for dynamic testing",
      "required": false
    },
    {
      "name": "wstg_version",
      "description": "Defaults to v4.2. If a newer version is used, record its version and maturity.",
      "required": false
    }
  ],
  "outputs": [
    "finding.schema.json",
    "task.schema.json",
    "control-assessment.schema.json"
  ],
  "depends_on": [
    "K070",
    "K032",
    "K033",
    "K034",
    "K035",
    "K036",
    "K037",
    "K038",
    "K025",
    "K110",
    "K090",
    "K091",
    "K095"
  ]
}
```
