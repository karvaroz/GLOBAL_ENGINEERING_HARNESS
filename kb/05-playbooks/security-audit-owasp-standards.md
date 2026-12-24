---
id: K072
title: Security Audit — OWASP Standards Mapping
layer: playbook
domains: [SEC]
scope: universal
modes: [brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K070, K032, K033, K034, K035, K036, K037, K038, K062, K110, K090, K091, K095]
related: [K073, K071, K025, K050]
sources: [D08, duplicate-analysis NOT-DUP-01, decision-log D-81, decision-log D-NEXT]
supersedes: []
---

# Security Audit — OWASP Standards Mapping

## Purpose

Assess an existing application against the security standards pinned in K110 under SEC-BASE-001 (Top 10, API Security Top 10, ASVS, and CWE identifiers on findings), plus the stack-specific practices, and produce a defensible security audit and remediation plan. This is the standards-mapping method; for the test-methodology method, use K073.

## When to use

When the user needs a security posture assessment or an OWASP compliance matrix for an existing project.

**Modes:** brownfield-audit

## Parameters

| Name | Required | Description |
|---|---|---|
| `repo_path` | yes | Project root |
| `authorized_environments` | no | Environments where dynamic tests are permitted (GOV-AUTH-003) |

## Required context

Load these KB documents, plus their `depends_on` closure: K070, K032, K033, K034, K035, K036, K037, K038, K062, K110.

## Conditional context

| Condition | Documents or sections |
|---|---|
| The project holds personal or other sensitive data | K050 |
| The project has an LLM or agent feature | K054 Part B |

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
| GOV-AUTH-004 | approval before implementation |
| GOV-PRIN-007 | adapt to stack |
| GOV-PRIN-021 | disclose costs |
| SEC-BASE-015 | information gathering |
| SEC-BASE-016 | security design |
| SEC-BASE-001 | pinned standards |
| SEC-BASE-006 | finding fields |
| SEC-BASE-008 | vulnerability vs hardening |
| SEC-BASE-009 | beyond scanners |
| SEC-BASE-010 | verification techniques |
| SEC-BASE-011 | end-to-end tracing |
| SEC-BASE-012 | actual architecture |
| GOV-EVID-009 | not from tool output |
| GOV-EVID-010 | no compliance claim |
| GOV-AUTH-003 | authorized dynamic tests |

## Allowed actions

- Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)
- Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)

## Prohibited actions

- Forbidden-tier actions from GOV-AUTH-002
- Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004
- Printing or copying secrets or personal data (GOV-PRIN-017)

## Procedure

1. **Discovery.** Run K070 with the `security` extension. Identify the security-sensitive files and workflows. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001).
2. **Security analysis.** For each OWASP Top 10:2025 category, assess the standard rules that K110 maps to it, including security design (SEC-BASE-016) for A06. For APIs, also map findings to the API Security Top 10 2023 (K110). Then assess the additional technical checks in K032–K038. Trace critical data flows and evaluate attack paths. Assess privacy and sensitive-data protection against K050, and LLM and agent features against K054 Part B.
   2a. **Code-level hunt (optional, D-81).** Where the owner agrees to the disclosed cost (GOV-PRIN-021), run the unit review of the code-level hunt skill pinned in K111 over the scope. Run it in a disposable container or VM, with at most the agents per fan-out set in the owner's config (AI-SPEND-004), and write its output only to a scratch area (GOV-AUTH-001). Its dependency check sends package names to an outside service: run it only after the owner agrees. Treat every result as an external finding and validate it under K075 (AI-VERIFY-002, AI-VERIFY-003) before it enters the findings register (K090); K075 maps the tool's verdicts. Its questions for the owners go to the audit's limitations and open questions. A clean run does not show the absence of vulnerabilities (GOV-EVID-010).
3. **Validation.** For each potential issue, record:
   - the affected file and exact location;
   - an explanation of the issue;
   - a realistic attack scenario;
   - whether it is exploitable;
   - its impact and supporting evidence;
   - any missing evidence.
4. **Risk assessment.** Assign severity (K013), weighing exploitability, business impact, data sensitivity, exposure and affected users.
5. **Remediation planning.** Write tasks (K091) covering priority, affected files, solution, dependencies, complexity, required tests and acceptance criteria.
6. **Tooling recommendation** (D08 §8). Recommend an automated security pipeline for the actual stack from Semgrep, CodeQL (public repositories), Gitleaks, Trivy, Dependabot, ZAP, and npm audit, Composer Audit or equivalent. Take candidates from the tooling catalog (K111) and the CI rules from K062, and disclose costs (GOV-PRIN-021).
7. **Hand-off.** Request approval for the tasks (GOV-AUTH-004). Implementation and verification happen in separate stages (K025).

Do not mark the application as OWASP compliant because tools report nothing (GOV-EVID-010).

## Outputs

Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

| Output | Format / schema | Default location (DOC-ENG-001) |
|---|---|---|
| Security audit | K099 T2 | `docs/security/security-audit.md` |
| OWASP mapping and compliance matrix | K095 grouped by Top 10:2025 category | `docs/security/owasp-mapping.md` |
| Remediation plan | K091 tasks | `docs/security/remediation-plan.md` |
| Security test plan | K092 cases | `docs/security/security-test-plan.md` |
| Security controls inventory | K095 (implemented / missing / partial / unverified) | `docs/security/security-controls.md` |
| Findings | K090 with `security` extension | `docs/registers/findings` |

## Completion criteria

- [ ] Every Top 10:2025 category assessed or justified as N/A
- [ ] Every finding validated with location and evidence
- [ ] Confirmed vs unverified counts reported
- [ ] Every remediation task has the tests required to verify it

## Final report

Use **T2** + **T4**. Include all of D08 §9:
1. overall assessment;
2. Top 10:2025 compliance matrix;
3. counts by severity;
4. confirmed vs unverified;
5. the most important attack paths;
6. missing controls;
7. remediation roadmap;
8. recommended automated security pipeline (K111);
9. exact files to create or modify;
10. tests per remediation.

## Skill definition (machine-readable, K096)

```json skill
{
  "id": "SK-security-audit-owasp-standards",
  "name": "Security Audit — OWASP Standards Mapping",
  "purpose": "Assess an existing application against the security standards pinned in K110 under SEC-BASE-001 (Top 10, API Security Top 10, ASVS, and CWE identifiers on findings), plus the stack-specific practices, and produce a defensible security audit and remediation plan. This is the standards-mapping method; for the test-methodology method, use K073.",
  "when_to_use": "When the user needs a security posture assessment or an OWASP compliance matrix for an existing project.",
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
    "K062",
    "K110"
  ],
  "inspection_procedure": [
    "K070 security extension",
    "Top 10:2025 categories via K110 mapping",
    "K032-K038 assessments"
  ],
  "required_evidence": [
    "file:line",
    "attack scenario",
    "test or tool output reference"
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
    "GOV-AUTH-004",
    "GOV-PRIN-007",
    "GOV-PRIN-021",
    "SEC-BASE-015",
    "SEC-BASE-016",
    "SEC-BASE-001",
    "SEC-BASE-006",
    "SEC-BASE-008",
    "SEC-BASE-009",
    "SEC-BASE-010",
    "SEC-BASE-011",
    "SEC-BASE-012",
    "GOV-EVID-009",
    "GOV-EVID-010",
    "GOV-AUTH-003"
  ],
  "allowed_actions": [
    "Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)",
    "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"
  ],
  "prohibited_actions": [
    "Forbidden-tier actions from GOV-AUTH-002",
    "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
    "Printing or copying secrets or personal data (GOV-PRIN-017)"
  ],
  "execution_steps": [
    "Discovery",
    "Analysis",
    "Validation",
    "Risk",
    "Remediation plan",
    "Approval request"
  ],
  "validation_requirements": [
    "Every Top 10:2025 category assessed or justified as N/A",
    "Every finding validated with location and evidence",
    "Confirmed vs unverified counts reported",
    "Every remediation task has the tests required to verify it"
  ],
  "expected_report_format": "report-templates.md T2 + T4",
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
      "description": "Environments where dynamic tests are permitted (GOV-AUTH-003)",
      "required": false
    }
  ],
  "outputs": [
    "finding.schema.json",
    "task.schema.json",
    "control-assessment.schema.json",
    "test-case.schema.json"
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
    "K062",
    "K110",
    "K090",
    "K091",
    "K095"
  ]
}
```
