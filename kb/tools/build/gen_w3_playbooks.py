"""One-time generator for W3 playbooks K070-K081, plus K082 (D-48). Playbooks cite rule IDs; they never restate rule text."""
import json, os, sys; sys.exit("Frozen (D-NEXT): kb/ is the source of truth. See kb/tools/build/README.md.")
root = sys.argv[1]; kb = os.path.join(root, 'kb')
ALL = ['greenfield', 'brownfield-feature', 'brownfield-audit']
AUD = ['brownfield-audit']

def FM(**kw):
    return "---\n" + "\n".join(f"{k}: [{', '.join(v)}]" if isinstance(v, list) else f"{k}: {v}" for k, v in kw.items()) + "\n---\n"

def rules_list(pairs):
    return "\n".join(f"| {r} | {t} |" for r, t in pairs)

# Playbooks edited directly in kb/ (decision-log D-37). kb/ is their source of truth now.
FROZEN = {'engineering-audit.md', 'project-planning.md', 'architecture-blueprint.md', 'ux-audit.md', 'implementation-and-verification.md', 'framework-bootstrap.md'}  # K082 frozen D-61; K080 frozen D-65

def PB(kid, fname, title, domains, modes, depends, related, sources, purpose, when, params, context, governing, allowed, prohibited, procedure, outputs, completion, report, skill_extra):
    body = f"# {title}\n\n## Purpose\n\n{purpose.strip()}\n\n## When to use\n\n{when.strip()}\n\n**Modes:** {', '.join(modes)}\n\n"
    body += "## Parameters\n\n| Name | Required | Description |\n|---|---|---|\n" + "\n".join(f"| `{n}` | {'yes' if req else 'no'} | {d} |" for n, req, d in params) + "\n\n"
    body += "## Required context\n\nLoad these KB documents, plus their `depends_on` closure: " + ", ".join(context) + ".\n\n"
    body += "## Governing rules\n\nThis playbook applies the rules below. Their text lives only in the referenced standards.\n\n| Rule | Topic |\n|---|---|\n" + rules_list(governing) + "\n\n"
    body += "## Allowed actions\n\n" + "\n".join(f"- {a}" for a in allowed) + "\n\n## Prohibited actions\n\n" + "\n".join(f"- {a}" for a in prohibited) + "\n\n"
    body += "## Procedure\n\n" + procedure.strip() + "\n\n"
    body += "## Outputs\n\nDefault locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).\n\n| Output | Format / schema | Default location (DOC-ENG-001) |\n|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} |" for a, b, c in outputs) + "\n\n"
    body += "## Completion criteria\n\n" + "\n".join(f"- [ ] {c}" for c in completion) + "\n\n"
    body += "## Final report\n\n" + report.strip() + "\n\n"
    skill = {"id": "SK-" + fname.replace('.md', ''), "name": title, "purpose": " ".join(purpose.split()),
             "when_to_use": " ".join(when.split()), "modes": modes, "required_context": context,
             "inspection_procedure": skill_extra['inspection'], "required_evidence": skill_extra['evidence'],
             "applicable_standards": [r for r, _ in governing], "allowed_actions": allowed, "prohibited_actions": prohibited,
             "execution_steps": skill_extra['steps'], "validation_requirements": completion,
             "expected_report_format": skill_extra['report_format'], "acceptance_criteria": skill_extra['acceptance'],
             "inputs": [{"name": n, "description": d, "required": req} for n, req, d in params],
             "outputs": skill_extra['schemas'], "depends_on": depends}
    body += "## Skill definition (machine-readable, K096)\n\n```json skill\n" + json.dumps(skill, indent=2, ensure_ascii=False) + "\n```\n"
    fm = FM(id=kid, title=title, layer='playbook', domains=domains, scope='universal', modes=modes, status='approved', version='1.0.0',
            owner='kb-maintainer', last_reviewed='2026-11-18', depends_on=depends, related=related, sources=sources, supersedes=[])
    p = os.path.join(kb, '05-playbooks', fname); os.makedirs(os.path.dirname(p), exist_ok=True)
    if fname in FROZEN and os.path.exists(p):
        print(f"skip 05-playbooks/{fname}: edited in kb/ under D-37, edit it there"); return
    open(p, 'w', encoding='utf-8', newline='\n').write(fm + "\n" + body)

READONLY_ALLOWED = ["Read-only tier actions from GOV-AUTH-001, including writing this playbook's declared outputs (D-21)", "Dynamic tests only in local or staging environments the user authorized (GOV-AUTH-003)"]
READONLY_PROHIBITED = ["Forbidden-tier actions from GOV-AUTH-002", "Implementing fixes: implementation is a separate harness stage gated by GOV-AUTH-004",
                       "Printing or copying secrets or personal data (GOV-PRIN-017)"]
GOV_CORE = [("GOV-PRIN-001", "inspect first"), ("GOV-PRIN-002", "never invent"), ("GOV-AUTH-001", "read-only tier"), ("GOV-AUTH-002", "forbidden in read-only"),
            ("GOV-EVID-001", "evidence for every claim"), ("GOV-EVID-002", "facts vs assumptions"), ("GOV-PRIN-017", "no secrets in outputs"), ("GOV-PRIN-020", "report limitations")]

# ---------------- K081 skeleton ----------------
sk = FM(id='K081', title='Playbook Skeleton', layer='playbook', domains=['GOV', 'AI-SKILL'], scope='template', modes=ALL, status='approved', version='1.0.0', owner='kb-maintainer',
        last_reviewed='2026-11-18', depends_on=['K001', 'K010', 'K011', 'K012', 'K013'], related=['K096'], sources=['document-catalog.md Q5 (shared structure of all 13 sources)', 'decision-log D-07'], supersedes=[])
open(os.path.join(kb, '05-playbooks', '_playbook-skeleton.md'), 'w', encoding='utf-8', newline='\n').write(sk + """
# Playbook Skeleton

Every playbook in `05-playbooks/` uses this structure. It replaces the ROLE → discovery → checklists → schema → deliverables → rules pattern that all 13 source prompts repeat (`discovery/document-catalog.md` Q5). The front matter supplies the skill's `id`, `name` (from `title`) and `depends_on` (KB document IDs).

| Section | Content | Maps to K096 field |
|---|---|---|
| Purpose | What the playbook achieves | purpose |
| When to use + Modes | Trigger conditions and supported modes (D-12) | when_to_use, modes |
| Parameters | Inputs the harness must supply | inputs |
| Required context | KB IDs to load (plus their `depends_on` closure) | required_context |
| Governing rules | Table of rule IDs, each with a topic label of five words or fewer. **Never** the rule text. | applicable_standards |
| Allowed / Prohibited actions | Usually by reference to the GOV-AUTH tiers | allowed_actions, prohibited_actions |
| Procedure | The playbook's own procedure: only content that is not already a rule elsewhere, including the evidence each step requires | inspection_procedure, execution_steps, required_evidence |
| Outputs | Artifacts, their schemas and default locations | outputs, expected_report_format |
| Completion criteria | Checkable conditions | validation_requirements, acceptance_criteria |
| Final report | Report template (K099) and the playbook-specific summary items | expected_report_format |
| Skill definition | A fenced JSON block tagged `json skill` that validates against `skill.schema.json` | (all) |

## Rules for playbook authors

- Cite rules by ID. `CHK-KB-NO-RESTATE` fails a playbook that copies rule text. Rule rows go only in the Governing rules table, which lists exactly the skill's `applicable_standards`; `CHK-KB-PLAYBOOK-TABLES` enforces both (D-44).
- A playbook never authorizes implementation (GOV-AUTH-004). Its job ends with tasks and a request for approval.
- Source content marked as an example stays labelled **INFO** (consolidation rule 5).
""")

# ---------------- K070 discovery ----------------
PB('K070', 'project-discovery.md', 'Project Discovery', ['GOV', 'ARC'], ALL,
   ['K010', 'K011', 'K012', 'K013', 'K099'], ['K071', 'K072', 'K073', 'K074', 'K075', 'K076', 'K077', 'K078', 'K079', 'K080'],
   ['D01 §2', 'D02 §1', 'D03 §2', 'D04 §1', 'D05 §3', 'D06 §3', 'D07 §1', 'D08 §5 PHASE 1', 'D09 §2', 'D10 §1', 'D11 §1', 'D12 §2', 'D13 §3', 'duplicate-analysis CL-01'],
   "Establish an evidence-based inventory of the actual project before any assessment, plan or change. This is a shared module: every other playbook runs it first, together with its own extension block.",
   "At the start of every engagement. In greenfield mode, it inventories the requirements, constraints and any existing assets instead of code.",
   [("repo_path", True, "Repository or project root"), ("extension", False, "Extension block(s) to add: security, ux, review, architecture, framework, audit, planning"),
    ("supplied_documents", False, "Requirements, previous reports, or the review document (D04)")],
   ['K010', 'K011', 'K012', 'K013', 'K099'],
   GOV_CORE + [("GOV-EVID-004", "docs are not implementation"), ("GOV-EVID-005", "config is not active config"), ("GOV-SSOT-002", "existing owners stay owners")],
   READONLY_ALLOWED, READONLY_PROHIBITED,
   """
### Core inventory (all playbooks)

Record each item with an evidence reference, or mark it **UNKNOWN**:

1. Programming languages and versions.
2. Frameworks and libraries; package managers; dependencies.
3. Frontend and backend architecture; modules, services and applications.
4. Database engines and versions, schemas, relationships, indexes and migrations.
5. Authentication, authorization and permissions mechanisms, and the main data flows.
6. API endpoints and integrations; external services and third-party providers.
7. File storage and upload functionality.
8. Background jobs, queues, scheduled tasks and serverless functions.
9. Caching systems.
10. Configuration and environment variables. Record names only, never values.
11. Hosting, infrastructure and deployment process.
12. CI/CD pipelines.
13. Existing tests and test coverage.
14. Existing documentation and engineering conventions.
15. Logging, monitoring and error handling.
16. Data protection and privacy: what personal or sensitive data is processed and where it is stored.

Also record where the documentation and the implementation disagree.

### Extension blocks

| Extension | Additional items | Source |
|---|---|---|
| `security` | Application entry points; trust boundaries; initial attack surface; authentication and authorization flows; existing security controls. **Files to inspect:** `package.json` and lockfiles; Composer files and PHP configuration; Dockerfiles and deployment manifests; environment-variable references; authentication and authorization middleware; API routes and server actions; database migrations; RLS policies and database functions; storage policies; CI/CD workflows; existing security documentation and tests. | D09 §2, D08 §5 PHASE 1, D06 §3 |
| `ux` | Modules, screens, user roles and workflows; relevant business rules and functional requirements; UI components and design patterns; design system and styling conventions; reusable and duplicated components; validation, loading, success and error states; desktop, tablet and mobile behaviour; how the frontend calls the backend; existing accessibility practices | D13 §3 |
| `review` | Locate the supplied review document and understand its full contents | D04 §1 |
| `architecture` | Third-party providers and services; development tools and workflows; environments (local, development, test, staging, production, CI, preview); security and monitoring tools; AI models and services | D11 §1–2 |
| `framework` | Git repository configuration; secrets and sensitive configuration files (identify only); dependency licences; development environment; business requirements and functional capabilities | D05 §3, D10 §1 |
| `audit` | For each feature: implemented, partially implemented, unused, duplicated or incomplete | D12 §2 |
| `planning` | Existing issues, bugs and unfinished work; previous decisions and constraints; current implementation status; business, functional and non-functional requirements; external services and infrastructure dependencies | D02 §1 |

### Steps

1. Run the core inventory, then each requested extension block.
2. For every item, classify its provenance: CONFIRMED, INFERRED, PROPOSED or UNKNOWN (K013).
3. List anything outdated, unused, duplicated, disconnected or potentially dangerous as a **candidate** for the relevant playbook. Do not classify it at this stage (GOV-EVID-009). Existence is not use: do not treat a dependency, feature or endpoint as used just because it exists (GOV-EVID-003, CQ-DEAD-001).
4. List the missing information and the access needed to obtain it.
""",
   [("Discovery report", "K099 T1", "`docs/engineering/discovery-report.md`"), ("Inventory facts", "Report tables with provenance", "same file")],
   ["Every core item has evidence or is marked UNKNOWN", "Every requested extension block is completed", "No secret values appear in the output", "Limitations section lists missing access"],
   "Use report template **T1**. Start the report with a provenance summary: the count of CONFIRMED, INFERRED and UNKNOWN items. A row that carries more than one label (for example code CONFIRMED, production UNKNOWN) counts once for each label.\n\nThe project inventory (D05 §3 `project-inventory.md`, D-08 \"inventory\") is the set of inventory tables inside this report. It is not a separate file.",
   {"inspection": ["Repository tree", "Manifests and lockfiles", "Configuration (names only)", "Schemas and migrations", "Routes and middleware", "CI workflows", "Tests", "Documentation"],
    "evidence": ["file:line or config path per inventory item"], "steps": ["Core inventory", "Extension blocks", "Provenance classification", "Candidate list", "Limitations"],
    "report_format": "report-templates.md T1", "acceptance": ["Discovery report complete per completion criteria"], "schemas": ["report-templates.md#T1"]})

# ---------------- K071 engineering audit ----------------
PB('K071', 'engineering-audit.md', 'Engineering Audit', ['GOV', 'SEC', 'CQ', 'QA', 'PERF'], AUD,
   ['K070', 'K012', 'K013', 'K030', 'K031', 'K032', 'K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K041', 'K045', 'K046', 'K048', 'K049', 'K062', 'K090', 'K091', 'K095', 'K099'], ['K072', 'K073', 'K074'],
   ['D03', 'D12', 'duplicate-analysis DUP-02'],
   "Run an independent, read-only engineering assessment of an existing project. It covers architecture and code quality, security, data integrity, functionality, performance, testing and DevOps, and ends in a prioritized remediation plan. It applies to any stack, including projects built with AI assistance ('vibe coding', D03).",
   "When the user asks for a general audit or health check of an existing project. For deep security work, follow up with K072 or K073. For dead code, follow up with K074.",
   [("repo_path", True, "Project root"), ("focus_areas", False, "Subset of areas A–G"), ("exclusions", False, "Areas not to investigate (GOV-PRIN-014)")],
   ['K070', 'K012', 'K013', 'K030', 'K031', 'K032', 'K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K041', 'K045', 'K046', 'K048', 'K049', 'K062', 'K099'],
   GOV_CORE + [("GOV-EVID-008", "N/A is not FAIL"), ("GOV-EVID-010", "no-findings is not secure"), ("GOV-PRIN-018", "no exaggerated severity"),
               ("GOV-PRIN-003", "preserve functionality"), ("GOV-PRIN-005", "justified dependencies"), ("GOV-PRIN-016", "no stylistic rewrites"), ("GOV-PRIN-019", "preserve historical findings"), ("GOV-PRIN-021", "disclose costs"), ("GOV-EVID-007", "no invented metrics"),
               ("SEC-BASE-002", "configuration"), ("SEC-BASE-014", "API security"), ("SEC-AUTHZ-006", "database access"), ("SEC-SECRETS-001", "no committed secrets"),
               ("SEC-ENV-002", "configuration risks"), ("QA-STRAT-003", "critical workflows covered"), ("GOV-TRC-002", "finding disposition")],
   READONLY_ALLOWED, READONLY_PROHIBITED + ["Installing or configuring tools during the audit (GOV-AUTH-002)"],
   """
1. Run **K070** with the `audit` extension.
2. Assess each area, recording controls with K095 and problems with K090.

| Area | What to assess | Standards |
|---|---|---|
| A. Architecture and code quality | Consistency; separation of responsibilities; modularity; reusability; duplication; dead or unreachable code; functions with no identifiable callers (**candidates only**: K074); unused dependencies; missing error handling; tight coupling; excessive complexity; naming and conventions; type safety; dependency management and outdated packages; configuration management; technical debt; missing documentation. Do not recommend rewrites for stylistic reasons. | K030, K031 |
| B. Security | Application, API, database, secrets and configuration, infrastructure and deployment | K032–K038 |
| C. Database and data integrity | Schema, constraints, indexes, validation, consistency, access, migration safety and rollback, transactions and concurrency, backup and recovery, retention | K041, K034 |
| D. Functionality and business logic (D12 only) | Actual workflows; incomplete or broken functionality; authorization at every operation; invalid state transitions; duplicate submissions and race conditions; calculations and critical rules; frontend/backend inconsistencies; disconnected features | K038 SEC-BIZ-001, K045 |
| E. Performance and reliability | Query efficiency, N+1, missing indexes, pagination, caching, API response times, unnecessary network requests, large frontend bundles, images, memory and CPU, background processing and queue requirements, concurrency and race conditions, timeouts, retries, failure recovery, scalability bottlenecks. Identify measurable improvements; if measurements are unavailable, recommend how to obtain them. | K046 |
| F. Testing and QA | Existing coverage; missing scenarios; code that exists but was never tested or executed; critical workflows without automated verification; CI validation. Recommend tests based on the actual architecture. | K045 |
| G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency | K048, K049, K037 |

3. Evaluate only the components that exist. Mark everything else NOT_APPLICABLE with a justification.
4. **Automation recommendations** (D03 §7). Recommend a setup for local development, the IDE, terminal commands, Git pre-commit checks, CI (K062), dependency and security scanning, test execution and build validation. Disclose costs (GOV-PRIN-021) and install nothing.

   Until K111 exists, the D03 tool table is the candidate list (**INFO**): Semgrep (SAST), Gitleaks (secrets), SonarQube for IDE (code quality), npm audit or equivalent (dependencies), ZAP (web scanning), GitHub Actions (CI), and database-native testing tools.
5. **Remediation plan.** Create a task (K091) for every actionable finding. Each task created here must also fill `depends_on`, `regression_risk` and `tests` (D03 §9). Group the tasks into the D03 §9 categories:
   1. critical security;
   2. high security and reliability;
   3. functional and data integrity;
   4. code quality and architecture;
   5. performance;
   6. testing and automation;
   7. long-term improvements.

   Order the tasks by dependency, following D-18. Keep immediate fixes separate from optional improvements.
6. If a check cannot be performed, state the exact command, access or evidence needed.
7. **Re-runs.** Update existing register entries in place and preserve historical findings (GOV-PRIN-019).
""",
   [("Audit report", "K099 T2", "`docs/reviews/engineering-audit.md`"), ("Findings", "K090", "`docs/registers/findings`"), ("Control assessment", "K095", "inside the audit report"),
    ("Remediation tasks", "K091", "`docs/registers/tasks`"), ("Files reviewed", "list", "audit report appendix")],
   ["All in-scope areas A–G are assessed or justified as N/A", "Every finding has evidence, severity and confidence", "No duplicate findings", "Severity levels are reasonable", "All recommendations are actionable", "Unverified items are explicitly identified", "Every actionable finding has a task or a disposition", "Testing claims are backed by run artifacts", "Production and staging results are distinguished", "No secrets appear in the report"],
   """
Use **T2** with a **T4** executive summary. Add:
- totals by severity;
- confirmed vs likely vs unverified;
- the most important security, functional and performance risks;
- testing gaps;
- immediate actions;
- items needing access;
- estimated remediation complexity.

Closing principle (D12, verbatim): *Understand before changing. Evidence over assumptions.*
""",
   {"inspection": ["K070 audit extension", "Areas A–G"], "evidence": ["file:line per finding", "command output or test-run IDs for verification claims"],
    "steps": ["Discovery", "Assess A–G", "Automation recommendations", "Remediation tasks", "Report"], "report_format": "report-templates.md T2 + T4",
    "acceptance": ["Completion criteria met"], "schemas": ["finding.schema.json", "task.schema.json", "control-assessment.schema.json", "report-templates.md#T2", "report-templates.md#T4"]})

# ---------------- K072 security audit (standards mapping) ----------------
PB('K072', 'security-audit-owasp-standards.md', 'Security Audit — OWASP Standards Mapping', ['SEC'], AUD,
   ['K070', 'K032', 'K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K062', 'K110', 'K090', 'K091', 'K095'], ['K073', 'K071', 'K025', 'K050'], ['D08', 'duplicate-analysis NOT-DUP-01'],
   "Assess an existing application against the security standards pinned in K110 under SEC-BASE-001 (Top 10, API Security Top 10, ASVS, and CWE identifiers on findings), plus the stack-specific practices, and produce a defensible security audit and remediation plan. This is the standards-mapping method; for the test-methodology method, use K073.",
   "When the user needs a security posture assessment or an OWASP compliance matrix for an existing project.",
   [("repo_path", True, "Project root"), ("authorized_environments", False, "Environments where dynamic tests are permitted (GOV-AUTH-003)")],
   ['K070', 'K032', 'K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K062', 'K110'],
   GOV_CORE + [("GOV-AUTH-004", "approval before implementation"), ("GOV-PRIN-007", "adapt to stack"), ("GOV-PRIN-021", "disclose costs"), ("SEC-BASE-015", "information gathering"), ("SEC-BASE-016", "security design"), ("SEC-BASE-001", "pinned standards"), ("SEC-BASE-006", "finding fields"), ("SEC-BASE-008", "vulnerability vs hardening"), ("SEC-BASE-009", "beyond scanners"),
               ("SEC-BASE-010", "verification techniques"), ("SEC-BASE-011", "end-to-end tracing"), ("SEC-BASE-012", "actual architecture"), ("GOV-EVID-009", "not from tool output"),
               ("GOV-EVID-010", "no compliance claim"), ("GOV-AUTH-003", "authorized dynamic tests")],
   READONLY_ALLOWED, READONLY_PROHIBITED,
   """
1. **Discovery.** Run K070 with the `security` extension. Identify the security-sensitive files and workflows. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001).
2. **Security analysis.** For each OWASP Top 10:2025 category, assess the standard rules that K110 maps to it, including security design (SEC-BASE-016) for A06. For APIs, also map findings to the API Security Top 10 2023 (K110). Then assess the additional technical checks in K032–K038. Trace critical data flows and evaluate attack paths. Assess privacy and sensitive-data protection against K050.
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
""",
   [("Security audit", "K099 T2", "`docs/security/security-audit.md`"), ("OWASP mapping and compliance matrix", "K095 grouped by Top 10:2025 category", "`docs/security/owasp-mapping.md`"),
    ("Remediation plan", "K091 tasks", "`docs/security/remediation-plan.md`"), ("Security test plan", "K092 cases", "`docs/security/security-test-plan.md`"),
    ("Security controls inventory", "K095 (implemented / missing / partial / unverified)", "`docs/security/security-controls.md`"),
    ("Findings", "K090 with `security` extension", "`docs/registers/findings`")],
   ["Every Top 10:2025 category assessed or justified as N/A", "Every finding validated with location and evidence", "Confirmed vs unverified counts reported", "Every remediation task has the tests required to verify it"],
   """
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
""",
   {"inspection": ["K070 security extension", "Top 10:2025 categories via K110 mapping", "K032-K038 assessments"], "evidence": ["file:line", "attack scenario", "test or tool output reference"],
    "steps": ["Discovery", "Analysis", "Validation", "Risk", "Remediation plan", "Approval request"], "report_format": "report-templates.md T2 + T4",
    "acceptance": ["Completion criteria met"], "schemas": ["finding.schema.json", "task.schema.json", "control-assessment.schema.json", "test-case.schema.json"]})

# ---------------- K073 WSTG ----------------
PB('K073', 'security-testing-wstg.md', 'Security Testing — OWASP WSTG v4.2', ['SEC', 'SEC-TEST'], AUD,
   ['K070', 'K032', 'K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K025', 'K110', 'K090', 'K091', 'K095'], ['K072', 'K025'], ['D09', 'duplicate-analysis NOT-DUP-01'],
   "Run an evidence-based security assessment of the current repository, using OWASP WSTG v4.2 (K110) as the testing methodology. This is a security assessment, not a general code-quality review.",
   "When the user needs test-level security assurance, or a WSTG test matrix with an explicit coverage percentage.",
   [("repo_path", True, "Project root"), ("authorized_environments", False, "Local or staging environments approved for dynamic testing"),
    ("wstg_version", False, "Defaults to v4.2. If a newer version is used, record its version and maturity.")],
   ['K070', 'K032', 'K033', 'K034', 'K035', 'K036', 'K037', 'K038', 'K025', 'K110'],
   GOV_CORE + [("GOV-EVID-003", "code is not proof"), ("GOV-EVID-004", "docs are not implementation"), ("GOV-EVID-005", "config is not active config"), ("GOV-EVID-009", "trace, not keywords"), ("GOV-EVID-010", "no compliance claim"), ("GOV-EVID-012", "four assessment fields"),
               ("GOV-PRIN-008", "no duplicate controls"), ("GOV-AUTH-004", "approval before implementation"), ("GOV-AUTH-007", "no destructive operations"), ("SEC-BASE-006", "security finding fields"), ("SEC-BASE-008", "vulnerability vs hardening"), ("SEC-BASE-011", "end-to-end tracing"), ("SEC-BASE-012", "actual architecture"), ("SEC-AUTHZ-005", "request-lifecycle tracing"), ("SEC-BASE-007", "CVSS without invention"), ("SEC-BASE-009", "beyond scanners"), ("GOV-AUTH-003", "authorized dynamic tests"),
               ("GOV-EVID-011", "coverage denominators"), ("AI-VERIFY-005", "existing controls"), ("AI-VERIFY-006", "unit test is not proof")],
   READONLY_ALLOWED, READONLY_PROHIBITED + ["Production penetration tests or data modification (GOV-AUTH-003, GOV-AUTH-007)", "Denial-of-service or load-flooding tests outside the conditions of GOV-AUTH-003 (D-31)"],
   """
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
4. **Dynamic validation.** Run only in authorized environments. Tools may include ZAP, Semgrep, CodeQL (public repositories), dependency and secret scanners, browser developer tools, curl, application test suites, and database policy checks. Record the exact test conditions. If no runtime environment exists, mark the affected tests as requiring dynamic validation.
5. **Existing-controls validation.** Apply AI-VERIFY-005 to every documented control.
6. **Classification.** Record findings to K090 per SEC-BASE-006, SEC-BASE-007 and SEC-BASE-008, adding the WSTG v4.2 ID. For every false positive, explain why it is not exploitable.
7. **Remediation planning.** Write P0–P3 tasks (K091) with finding reference, affected files, dependencies, tests, acceptance criteria and regression risks. D09's S/M/L estimate maps to `effort` (D-05). Wait for approval.
""",
   [(f"{n}", {"05-security-findings.md": "Markdown + K090 findings", "06-existing-controls-validation.md": "Markdown + K095 control assessment", "09-remediation-plan.md": "Markdown + K091 tasks"}.get(n, "Markdown"), f"`docs/security/wstg/{n}`") for n in ["README.md", "01-repository-discovery.md", "02-wstg-test-matrix.md", "03-static-analysis.md", "04-dynamic-testing.md", "05-security-findings.md",
     "06-existing-controls-validation.md", "07-coverage-gaps.md", "08-risk-assessment.md", "09-remediation-plan.md", "10-retest-report.md"]],
   ["Matrix covers every applicable WSTG v4.2 test", "Only files supported by actual work are created; if dynamic testing was not done, its report is marked pending", "Every finding has a WSTG ID, location and evidence", "Coverage percentage states its denominator"],
   """
Use a **T4** executive summary covering:
- total applicable tests, and how many passed, failed, were inconclusive, were not performed, and were not applicable;
- confirmed vulnerabilities by severity;
- potential vulnerabilities;
- existing controls validated;
- security coverage percentage, with its denominator;
- major architectural weaknesses;
- highest-priority remediation actions.

Never count untested scenarios as passed (GOV-EVID-011).
""",
   {"inspection": ["Discovery (security)", "WSTG v4.2 matrix", "Static audit in priority order", "Dynamic validation where authorized", "Existing controls"], "evidence": ["file:line", "WSTG ID", "dynamic test conditions"],
    "steps": ["Discovery", "Matrix", "Static", "Dynamic", "Controls", "Classify", "Remediation plan"], "report_format": "docs/security/wstg/ 01-10 + T4",
    "acceptance": ["Completion criteria met"], "schemas": ["finding.schema.json", "task.schema.json", "control-assessment.schema.json"]})

# ---------------- K074 dead code ----------------
PB('K074', 'dead-code-and-wiring-audit.md', 'Dead Code and Wiring Audit', ['CQ-DEAD'], AUD,
   ['K070', 'K031', 'K012', 'K013', 'K011', 'K090', 'K091', 'K099'], ['K071', 'K075'], ['D01', 'D04 §3', 'decision-log D-11 D-13'],
   "Find dead code, unused functionality, disconnected components, incomplete implementations, missing interfaces and broken integrations, and understand **why** something is unused before deciding what to do with it. The aim is that everything retained has a justified purpose and every intended workflow is connected.",
   "When the user suspects dead or unwired code, or when another audit reports candidates with no callers.",
   [("repo_path", True, "Project root"), ("candidates", False, "Candidate list from tools or other audits (candidates only, D-13)")],
   ['K070', 'K031', 'K012', 'K013', 'K011', 'K099'],
   GOV_CORE + [("GOV-EVID-003", "compiling is not operational"), ("GOV-EVID-009", "trace, don't keyword-match"), ("GOV-AUTH-005", "named approval for deletion"), ("GOV-TRC-002", "finding disposition"),
               ("GOV-PRIN-003", "preserve functionality"), ("GOV-PRIN-008", "connect before rebuilding")],
   READONLY_ALLOWED, READONLY_PROHIBITED + ["Deleting anything (GOV-AUTH-005)", "Creating interfaces without an identified user or business need"],
   """
### Scope

Inspect the whole repository:
- frontend pages, screens, components, hooks and routes;
- backend APIs, endpoints, services, controllers and functions;
- database tables, views, functions, procedures, triggers and permissions;
- RPCs and server-side operations;
- workers, queues, scheduled jobs and cron;
- external APIs, webhooks and integrations;
- authentication, authorization and security mechanisms;
- feature flags and configuration;
- utilities, helpers, libraries and shared modules;
- scripts, CLI tools and automation;
- tests, CI/CD and performance monitoring;
- documentation, runbooks and operational procedures.

Include dynamically invoked, generated and externally invoked code.

### A. Identify candidates

Look for components that:
- have no identifiable callers;
- have no readers or consumers;
- are defined but never executed;
- are implemented but have no UI;
- have a UI but no working backend;
- have a backend but no integration with the intended workflow;
- are partially implemented;
- are duplicated or superseded;
- are referenced only by obsolete code;
- have a feature flag but no functionality, or functionality without the intended flag;
- are documented but not implemented;
- are implemented but not documented.

### B. Trace in both directions

- **Forward, from each candidate:** direct and indirect callers, consumers, dynamic references, event-driven execution, database dependencies, scheduled execution, external integrations, expected outputs and side effects.
- **Reverse, from each major business workflow:** entry point, frontend, backend, database, integrations, expected results, and any missing or disconnected steps.

### C. Investigate the intended purpose

For each finding, answer the 10 questions from D01 §3C:
1. What was it designed to do?
2. Which requirement does it support?
3. Is that requirement still relevant?
4. Is the functionality available elsewhere?
5. Should an existing interface use it?
6. Is a new interface justified?
7. Is a background process or integration missing?
8. Is it intentionally manual or internal?
9. Was it started but never finished?
10. Is it obsolete or genuinely unnecessary?

Use repository evidence, commit history, documentation, migrations and tests.

### D. Classify

Assign a `disposition` and a `disposition_confidence` (K013, D01 §4). **Do not aim for 100% code utilization.** Components may legitimately exist for internal, administrative, security, external-integration or operational purposes.

### E. Backlog and hand-off

- Write tasks P0–P3 (K091). Every task created here fills `depends_on`, `acceptance_criteria`, `tests` and `risks` (D01 §5E). Removals use `type: REMOVAL` with a named `deletions` list; approval comes later, before implementation (GOV-AUTH-005).
- Prefer connecting existing functionality over rebuilding it.
- Document functionality that is intentionally kept for manual or external use.
""",
   [("Investigation report", "K099 T2 + master table", "`docs/reviews/dead-code-investigation.md`"), ("Findings", "K090 with `dead_code` extension", "`docs/registers/findings`"), ("Backlog", "K091", "`docs/registers/tasks`")],
   ["100% disposition coverage: every candidate is investigated", "Every retained component has a justified purpose", "Every required workflow has a verified connection or a tracked task", "Missing interfaces and integrations are identified", "Manual operations are documented", "Unresolved items have an explanation and an owner"],
   """
**Executive summary:** components investigated, confirmed working, missing interfaces, missing integrations and callers, incomplete workflows, manual operations, duplicates and obsolete items, confirmed dead code, unresolved findings.

**Master table:**

| # | Component | Intended purpose | Current usage | Missing connection / root cause | Classification | Confidence | Recommended action |
|---|---|---|---|---|---|---|---|

Then list:

- **missing functionality**: missing screens or interfaces, backend connections, integrations, background processes, incomplete workflows, missing automation, and missing monitoring or operational procedures, each with why it matters;
- **redundancy and removal opportunities**: duplicate implementations, unnecessary abstractions, obsolete functions, unused dependencies, dead files, and unnecessary database objects, each with its dependencies, compatibility risks and removal requirements.

**Closing summary** (D01 §8): what was found, why components were unused or disconnected, what functionality was missing, what was retained intentionally, what remains unresolved, and the verification evidence.
""",
   {"inspection": ["Scope inventory", "Candidate identification", "Forward and reverse tracing", "Purpose questions"], "evidence": ["caller/consumer trace per candidate"],
    "steps": ["Identify", "Trace", "Purpose", "Classify", "Backlog"], "report_format": "report-templates.md T2 + D01 master table",
    "acceptance": ["100% disposition coverage"], "schemas": ["finding.schema.json", "task.schema.json"]})

# ---------------- K075 review validation ----------------
PB('K075', 'review-validation.md', 'Review Validation', ['GOV', 'AI-VERIFY'], AUD,
   ['K070', 'K025', 'K012', 'K013', 'K016', 'K090', 'K091', 'K094'], ['K071', 'K072', 'K073'], ['D04'],
   "Independently validate an external code review, audit, security assessment or recommendation list against the actual codebase. Find what it missed, determine root causes, and produce an implementation plan. This is analysis and planning only.",
   "When a review document arrives from outside the harness or from another agent.",
   [("review_path", True, "Path to the review document"), ("focus_areas", False, "Areas to investigate; defaults to all relevant code"),
    ("exclusions", False, "Areas that must not be investigated or modified"), ("constraints", False, "Additional project-specific requirements")],
   ['K070', 'K025', 'K012', 'K013', 'K016'],
   GOV_CORE + [("GOV-PRIN-003", "preserve functionality"), ("GOV-PRIN-005", "justified dependencies"), ("GOV-PRIN-016", "no stylistic rewrites"), ("GOV-PRIN-018", "no exaggerated severity"), ("GOV-EVID-009", "trace, not keywords"), ("AI-VERIFY-002", "eight validation questions"), ("AI-VERIFY-003", "status for every finding"), ("AI-VERIFY-004", "find missing issues"), ("GOV-EVID-015", "never trust reports"),
               ("GOV-PRIN-014", "respect exclusions"), ("GOV-TRC-002", "finding disposition")],
   READONLY_ALLOWED + ["Add the `review` extension items inline to an existing discovery report that is being reused (step 1)"], READONLY_PROHIBITED + ["Any artifact other than the validation report, its registers and the inline discovery additions (in-place updates of the reviewed findings and tasks are part of the registers)"],
   """
1. **Discovery.** If a discovery report for the same revision already exists, reuse it and re-verify the facts you rely on, even if it was made with another extension: add the `review` extension items inline. Otherwise run K070 with the `review` extension. Load the technology profiles (K061) that match the discovered stack, and apply their rules with the standards (GOV-PROF-001). Assess only the `focus_areas`; list anything that is in neither `focus_areas` nor `exclusions` as not assessed (OUT_OF_SCOPE, with that reason).
2. **Analyse the review document.** Extract every finding with its ID, description, affected components, reported severity, evidence and proposed solution. Group the findings into categories. None of them is a fact yet.
3. **Validate.** Apply AI-VERIFY-002 and AI-VERIFY-003 to each in-scope finding. Inspect execution paths, dependencies, callers, integrations and tests. Where the reviewed finding is already a register record, record the validation in that record's `review_validation` block (status, the eight answers, corrections and `validator`) and update its tasks in place (GOV-PRIN-019); create a new record only for a finding that has none. Where an owner register holds the finding (DOC-ENG-007), leave its text authoritative and add a pointer to the corrections in the sidecar. Re-check control-assessment rows that relate to a finding; list the other rows as not re-validated in the report's limitations.
4. **Find what is missing.** Apply AI-VERIFY-004. Look for bugs, missing functionality, security and authentication/authorization weaknesses, integration problems, performance, error handling, validation, duplication, dead code, missing tests, and maintainability. Record these as NEW findings.
5. **Root cause and solution.** For each confirmed, partially confirmed or new finding, record: problem, root cause, files, evidence, impact, solution, alternatives, dependencies, risks, tests, and complexity. Prefer solutions consistent with the existing architecture.
6. **Prioritize** P0–P3 (K013). Explain each priority in `priority_rationale` and record the dependencies between tasks.
7. **Roadmap.** Group tasks (K091) into phases by priority, dependencies, implementation order, regression risk, parallelization and testing. Each task must be implementable by another agent without rediscovery.
""",
   [("Validation report and plan", "D04 §8 sections (Final report below) + K099 T5", "`docs/reviews/code-review-validation-and-implementation-plan.md`; a second run on the same branch writes `docs/reviews/code-review-validation-<YYYY-MM-DD>-<subject>.md`"), ("Findings", "K090 with `review_validation` extension", "`docs/registers/findings`"), ("Trace links", "K094", "rows of the T5 matrix in the validation report"), ("Tasks", "K091", "`docs/registers/tasks`")],
   ["Every in-scope original finding assessed", "Every classification has evidence", "False positives and existing fixes documented", "Additional issues investigated", "Root causes and solutions clearly explained", "Dependencies and priorities established", "Every actionable finding has a task with tests and acceptance criteria", "Traceability matrix complete", "Report complete and internally consistent", "No source code or configuration modified"],
   """
Report sections, following D04 §8:
1. Executive summary
2. Architecture and relevant components
3. Scope and exclusions
4. Original review analysis
5. Finding-by-finding validation
6. False positives and already-fixed issues
7. New findings
8. Root-cause analysis
9. Recommended solutions
10. Prioritized roadmap
11. Dependencies and order
12. Testing strategy and acceptance criteria
13. Risks and regression
14. Unverifiable findings and open questions
15. Final recommendations

Add the **T5** traceability matrix.

**The report must answer:**
- What is actually wrong?
- What did the review miss?
- Which recommendations are incorrect or unnecessary?
- What should be improved?
- How is each issue fixed?
- In what order?
- How is each fix verified?
""",
   {"inspection": ["Review document", "Code paths per finding", "Independent review of focus areas"], "evidence": ["file:line per validation", "reproduction or test reference"],
    "steps": ["Discovery", "Review analysis", "Validation", "Missing issues", "Root cause", "Prioritization", "Roadmap"], "report_format": "D04 §8 15 sections + T5",
    "acceptance": ["Completion criteria met"], "schemas": ["finding.schema.json", "task.schema.json"]})

# ---------------- K076 requirements to QA ----------------
PB('K076', 'requirements-to-qa-plan.md', 'Requirements to QA and Test Plan', ['QA', 'REQ'], ALL,
   ['K070', 'K020', 'K045', 'K016', 'K032', 'K034', 'K092', 'K093', 'K094'], ['K077', 'K072'], ['D07'],
   "Turn the requirements documentation into a complete, traceable, risk-based QA and test plan. Every requirement becomes verifiable through test cases, user journeys, security checks, permission tests and measurable acceptance criteria.",
   "When requirements exist and the team needs a test plan or release gates. In greenfield mode, run it once the requirements have been approved.",
   [("requirements_paths", True, "Requirements documents (.md, .txt, .pdf, .docx, …)"), ("repo_path", False, "Project root, for brownfield modes")],
   ['K070', 'K020', 'K045', 'K016', 'K032', 'K034'],
   GOV_CORE + [("GOV-TRC-001", "requirement has test or blocker"), ("GOV-TRC-004", "preserve original IDs"), ("GOV-EVID-003", "code is not proof"), ("GOV-EVID-006", "no pass without execution"), ("GOV-EVID-004", "docs are not implementation"),
               ("QA-CASE-001", "test-case fields"), ("QA-CASE-002", "functional coverage"), ("QA-PERM-001", "role-permission matrix"), ("QA-JRN-001", "user journeys"), ("QA-SEC-001", "security tests"),
               ("QA-DATA-001", "data integrity"), ("QA-API-001", "API and integration"), ("QA-NFR-001", "no invented targets"), ("QA-AUTO-001", "automation strategy"), ("QA-DEF-001", "defect register"), ("QA-REL-001", "release gates")],
   READONLY_ALLOWED, READONLY_PROHIBITED + ["Changing the database schema or running migrations", "Claiming a test passed without execution evidence (GOV-EVID-006)"],
   """
1. **Discover and analyse the source.** Read every relevant requirements document. Identify the primary source of truth. Inspect the project (K070) for its architecture, schema, APIs, integrations, authentication and authorization, and existing tests. Extract every requirement, business rule, constraint, dependency, assumption and acceptance criterion. Flag requirements that are duplicated, conflicting, incomplete, ambiguous or undocumented.
2. **Traceability matrix.** Create a requirement record (K093) for each requirement and link it to test cases (K094), following GOV-TRC-001.
3. **Design** functional test cases, user journeys, the permission matrix, security tests, data-integrity tests, API and integration tests, and non-functional tests, following the QA rules listed above.
4. **Automation strategy.** Apply QA-AUTO-001.
5. **Defect and gap register.** Apply QA-DEF-001.
6. **Release readiness.** Define measurable gates (QA-REL-001).
7. **Prioritize risks** by business impact and exploitability. Adapt the deliverables to existing conventions, but do not omit any relevant testing area.

**Final quality review (D07 §15):**
- every source requirement is accounted for;
- every requirement maps to a test or a blocker;
- all roles have been evaluated;
- every permission has positive and negative tests;
- security scenarios match the actual architecture;
- critical journeys have end-to-end coverage;
- acceptance criteria are measurable;
- no assumptions are presented as facts;
- the deliverables are consistent with one another;
- developers and QA can act on the result.
""",
   [("QA strategy and navigation", "Markdown", "`docs/qa/README.md`"), ("Requirements traceability", "K093 + K094", "`docs/qa/requirements-traceability.md`"),
    ("Functional test cases", "K092", "`docs/qa/functional-test-cases.md`"), ("User journeys", "K092", "`docs/qa/user-journeys.md`"),
    ("Role-permission matrix", "K092 with role", "`docs/qa/role-permission-matrix.md`"), ("Security test plan", "K092 security", "`docs/security/security-test-plan.md` (single home, D-08)"),
    ("Database / data-integrity tests", "K092", "`docs/qa/database-data-integrity-tests.md`"), ("API and integration tests", "K092", "`docs/qa/api-integration-tests.md`"),
    ("Non-functional test plan", "K092", "`docs/qa/non-functional-test-plan.md`"), ("Automation strategy", "Markdown", "`docs/qa/automation-strategy.md`"),
    ("Defect and gap register", "Register", "`docs/registers/defects-and-gaps.md`"), ("Release readiness checklist", "Markdown", "`docs/qa/release-readiness-checklist.md`")],
   ["Final quality review passes all 10 items", "Unique, traceable IDs for every test case", "Links kept between requirements, tests, defects and release gates"],
   """
Include:
- requirements analysed and the total identified;
- total test cases;
- coverage by functional area and by role;
- security coverage;
- automation opportunities;
- critical risks and gaps;
- missing information;
- recommended priorities;
- files created;
- items that could not be verified.
""",
   {"inspection": ["Requirements documents", "Project structure (K070)"], "evidence": ["source_ref per requirement"], "steps": ["Source analysis", "RTM", "Test design", "Automation", "Gap register", "Release gates"],
    "report_format": "D07 FINAL REPORT", "acceptance": ["Final quality review passes"], "schemas": ["requirement.schema.json", "test-case.schema.json", "trace-link.schema.json"]})

# ---------------- K077 planning ----------------
PB('K077', 'project-planning.md', 'Project Planning and Execution Strategy', ['PLAN', 'AI-ORCH'], ALL,
   ['K070', 'K020', 'K022', 'K053', 'K013', 'K016', 'K091', 'K093'], ['K076', 'K080'], ['D02'],
   "Understand what the project must accomplish, identify everything required, and produce a realistic, prioritized and executable plan. The plan states what to do, why, how, who does it, what is needed, and how completion is verified.",
   "At project start, at a major scope change, or before delegating work to several agents.",
   [("project_paths", True, "Documentation, requirements and repository"), ("team_capacity", False, "Needed before any dates are given")],
   ['K070', 'K020', 'K022', 'K053', 'K013', 'K016'],
   GOV_CORE + [("GOV-PRIN-003", "preserve functionality"), ("GOV-PRIN-005", "justified dependencies"), ("GOV-PRIN-006", "prefer free tools"), ("GOV-PRIN-008", "reuse existing"), ("GOV-PRIN-015", "ask only what's needed"), ("GOV-VOC-003", "priority by judgment"), ("GOV-VOC-004", "effort without time"), ("GOV-TRC-003", "task traceability"), ("GOV-TRC-004", "preserve IDs")],
   READONLY_ALLOWED, READONLY_PROHIBITED,
   """
1. **Understand the project.** Run K070 with the `planning` extension, then answer these questions:
   1. What is the project trying to accomplish?
   2. What problem does it solve?
   3. Who are its users?
   4. What functionality is required?
   5. What already exists?
   6. What is missing?
   7. What needs improvement?
   8. What decisions or information are still needed?
2. **Analyse the requirements** (K093). Flag requirements that are missing, ambiguous, duplicated, conflicting, under-detailed, dependent on external decisions, or infeasible. Existing code is not a completed requirement (GOV-EVID-003). Keep business requirements separate from technical implementation decisions.
3. **Workstreams and epics.** Examples include core logic, frontend/UX, backend/APIs, data, authentication and authorization, security and privacy, integrations, automation/AI, performance, testing, observability and documentation (**INFO**: adapt them to the project). For each, record objective, scope, deliverables, related requirements, dependencies, risks and completion criteria.
4. **Priorities.** Weigh business impact, user value, risk, dependencies, complexity, cost, urgency and cross-stream impact. Assign P0–P3 (K013) with a rationale. Identify the critical path and the tasks that unblock the most work.
5. **Task breakdown** (K091). Avoid vague tasks such as "Improve backend".
6. **Delegation.** Classify each task as parallel, sequential, shared or blocked. For each delegation, record: role or agent, task IDs, responsibilities, scope boundaries, required context, deliverables, dependencies, files or modules touched, acceptance criteria, and reporting. Never let two delegations modify the same shared files, schemas, APIs or components at the same time. If subagents are available, prepare bounded assignments; otherwise, produce instructions suitable for separate development sessions.
7. **Dependency and readiness register.** For each need (information, decision, credential or access, integration, infrastructure, environment, test data, approval, stakeholder, cost), record why it is needed, what it blocks, who provides it, any alternative, and whether work can continue without it.
8. **Risk register.** Evaluate technical, security and privacy, data-integrity, integration, performance, scalability, maintenance, cost and delivery risks. For each, record description, likelihood, impact, affected streams, mitigation and contingency.
9. **Milestones.** Record objective, streams, task IDs, dependencies, deliverables, acceptance criteria, verification, effort and Definition of Done. Give no dates without capacity data. Identify the minimum viable sequence. Order by critical path, with the D-18 tie-break: security P0 → test baseline → CI gates → everything else.
10. **Tracking.** Use existing project-management tools and documentation where possible. Use the work_status lifecycle (K013). Record progress, blockers, decisions and scope changes.

The outputs below are **suggested**, not mandatory. Reuse existing documentation and avoid duplication (GOV-SSOT-002).
""",
   [("Project overview", "Markdown", "`docs/engineering/project-overview.md`"), ("Requirements inventory", "K093", "`docs/qa/requirements-traceability.md`"),
    ("Implementation plan", "Markdown", "`docs/engineering/implementation-plan.md`"), ("Task board", "K091", "`docs/registers/tasks`"),
    ("Dependencies and blockers", "Register", "`docs/registers/dependencies.md`"), ("Risk register", "Register", "`docs/registers/risks.md`"),
    ("Milestones", "Markdown", "`docs/engineering/milestones.md`"), ("Decisions", "Index + ADRs", "`docs/registers/decisions-log.md`")],
   ["Every task is specific, verifiable and traceable", "Critical path identified", "Delegations have no conflicting file scopes", "Every blocker has an owner and an alternative or wait condition"],
   """
Report sections A–K (D02 §12):

| Section | Content |
|---|---|
| A | Project understanding |
| B | Current state |
| C | Requirements analysis |
| D | Workstreams and priorities |
| E | Task breakdown |
| F | Delegation strategy |
| G | Dependencies and blockers |
| H | Risks |
| I | Execution roadmap |
| J | The first 5–10 tasks, in order |
| K | Questions and decisions required |
""",
   {"inspection": ["Docs", "Requirements", "Code", "Open issues"], "evidence": ["source reference per requirement and fact"], "steps": ["Understand", "Requirements", "Workstreams", "Priorities", "Tasks", "Delegation", "Readiness", "Risks", "Milestones", "Tracking"],
    "report_format": "D02 §12 A-K", "acceptance": ["Completion criteria met"], "schemas": ["task.schema.json", "requirement.schema.json"]})

# ---------------- K078 architecture blueprint ----------------
PB('K078', 'architecture-blueprint.md', 'Architecture Blueprint, Providers and Costs', ['ARC', 'INF', 'INF-COST'], ['brownfield-audit', 'brownfield-feature'],
   ['K070', 'K030', 'K049', 'K052', 'K036', 'K048', 'K026', 'K017'], ['K039', 'K023'], ['D11'],
   "Produce a visual and technical blueprint of the whole technology ecosystem: architecture, data flows, SDLC and CI/CD, environments and secrets, providers and verified costs, and security architecture. Existing and proposed states are kept clearly apart. The result is the architecture owner artifact (K017).",
   "When a project needs an architecture and cost baseline, before infrastructure decisions, or when onboarding stakeholders.",
   [("repo_path", True, "Project root"), ("pricing_date", True, "Date pricing is checked (all prices carry it)")],
   ['K070', 'K030', 'K049', 'K052', 'K036', 'K017'],
   GOV_CORE + [("GOV-EVID-007", "no fabricated prices"), ("GOV-PRIN-021", "cost disclosure"), ("GOV-PRIN-003", "preserve functionality"), ("GOV-PRIN-009", "record decisions"), ("GOV-PRIN-019", "preserve documentation"), ("GOV-SSOT-003", "docs match implementation"), ("GOV-AUTH-006", "no deployments"), ("SEC-ENV-001", "environment isolation"), ("SEC-SECRETS-001", "no committed secrets"),
               ("SEC-SECRETS-003", "secrets manager"), ("SEC-BASE-011", "trust boundaries")],
   READONLY_ALLOWED + ["Read official provider pricing pages"], READONLY_PROHIBITED + ["Infrastructure changes or deployments"],
   """
1. **Discover** (K070 with the `architecture` extension). Classify every fact as CONFIRMED, INFERRED, PROPOSED or UNKNOWN (`provenance`, K013).
2. **System architecture.** For each component, record: name, technology, provider, purpose, environment, inbound and outbound connections, data exchanged, dependencies and security considerations. Show every path with directional arrows.
3. **Data flows.** Cover user requests, authentication, frontend↔backend, APIs, business logic, database, external providers, webhooks, jobs, notifications, file processing, errors, and logging. Mark each flow as synchronous or asynchronous. Show where information originates, travels, is processed, stored and retrieved. Use separate diagrams for complex processes.
4. **SDLC and deployment.** Local development → IDE → local environment → version control → feature branches → pull request → automated CI checks → code review → staging → integration and E2E tests → approval → production → post-deployment validation → monitoring and rollback. Adapt the flow to the project. Identify the branching strategy, CI provider, builds, tests, scans, triggers, approval gates, migrations, rollback and release management.
5. **Environments and secrets.** Map local, development, test, staging, production, CI and preview environments to the resources and providers they use. Describe the secrets-manager design (SEC-SECRETS-003). If the project uses Doppler, cover project and environment structure, references, developer access, CI authentication, staging and production integration, rotation, access control, auditability and leak prevention. Verify integration capabilities; do not assume them.
6. **Provider inventory:** Provider | Service | Purpose | Current Plan | Recommended Plan | Dependencies. Mark each as free, paid or usage-based, and note overlaps and elimination candidates.
7. **Pricing**, from official sources only. Record: product, pricing URL, plans, recommended plan, free tier, monthly and annual price, usage pricing, quotas, limits, overages, extras, and upgrade triggers. Calculate:
   - A. minimum viable cost;
   - B. recommended production cost;
   - C. monthly operating cost;
   - D. annual operating cost;
   - E. cost at scale.

   Separate fixed, variable, one-time, optional, development-only and production costs. Use USD. Date every price and mark it as verified or estimated.
8. **Security architecture.** Cover identity, authorization, API, database, encryption, secrets, network boundaries, rate limiting, data protection, backup, logging, scanning, CI/CD security and incident response. Mark trust boundaries, sensitive data flows and attack surfaces (input to K039).
9. **Optimization review.** Look for redundant technologies, unnecessary subscriptions, overlaps, missing integrations, single points of failure, security weaknesses, bottlenecks, scalability limits, complexity, vendor lock-in, and opportunities for automation and cost reduction. For each recommendation, record: current situation, problem, proposal, justification, cost, risks and priority. Do not replace existing technologies without a clear technical or financial justification.
10. **Roadmap.** Separate items that are already implemented, partially implemented, missing, recommended, and optional future work. Turn every actionable item into a K091 task, with expected benefit and cost implications in `priority_rationale`. Default priority order is by dependency (D-18).
""",
   [(f"Diagram: {n}", "Mermaid (.mmd), editable; legend required", f"`docs/architecture/diagrams/{f}`") for n, f in [("system architecture", "system-architecture.mmd"), ("provider ecosystem", "provider-ecosystem.mmd"), ("data flow", "data-flow.mmd"), ("CI/CD pipeline", "cicd-pipeline.mmd"),
     ("environments", "environment-architecture.mmd"), ("secrets management", "secrets-management.mmd"), ("security architecture", "security-architecture.mmd"), ("deployment", "deployment-architecture.mmd")]] +
   [("Architecture docs", "Markdown", "`docs/architecture/` (README, executive-overview, system-architecture, technology-inventory, provider-inventory, provider-pricing, integrations, data-flows, infrastructure, environments, secrets-management, deployment-architecture, security-architecture)"),
    ("Roadmap tasks", "K091", "`docs/engineering/implementation-plan.md` (single home, D-08); `docs/architecture/implementation-roadmap.md` is a link stub only"),
    ("Risks and recommendations", "Register", "`docs/registers/risks.md` (K017); `docs/architecture/risks-and-recommendations.md` is a link stub only"),
    ("Decisions", "ADR (K023)", "`docs/architecture/decisions/`")],
   ["Diagrams use a legend and distinct styles for existing vs proposed components, external providers, internal services, databases, security boundaries, and development/staging/production environments", "Diagrams are not overcrowded and are readable by non-technical stakeholders", "Every price has a source URL and check date", "No fabricated plans or capabilities",
    "A reader can answer the D11 §14 questions: how the system works, which technologies are used, why each provider is needed, how everything connects, how data moves, how environments are isolated, how secrets are managed, how development becomes production, what it costs, what needs improvement, and how it can evolve"],
   "Present the work in this order: **first** discovery findings, **then** the proposed architecture and diagrams, **then** documentation and cost analysis. Wait for approval before any change.",
   {"inspection": ["K070 architecture extension", "Official pricing pages"], "evidence": ["file/config per component", "pricing URL + date"], "steps": ["Discover", "Architecture", "Data flow", "SDLC", "Environments", "Providers", "Pricing", "Security", "Optimization", "Roadmap"],
    "report_format": "docs/architecture/ set", "acceptance": ["Completion criteria met"], "schemas": []})

# ---------------- K079 UX audit ----------------
PB('K079', 'ux-audit.md', 'UX/UI Audit and Improvement', ['UX', 'FE'], AUD,
   ['K070', 'K043', 'K044', 'K042', 'K013', 'K090', 'K091', 'K110'], ['K071'], ['D13', 'D10 §8'],
   "Critically evaluate an existing application from its users' point of view, and propose specific improvements to usability, workflows, forms, navigation, consistency, accessibility, responsiveness and perceived performance. Core principle (D13): *technology should adapt to users; users should not have to adapt to technical complexity.*",
   "When interfaces work but are confusing, inconsistent or inefficient, or before a design-system effort.",
   [("repo_path", True, "Project root"), ("screens", False, "Subset of screens or workflows")],
   ['K070', 'K043', 'K044', 'K042', 'K013', 'K110'],
   GOV_CORE + [("GOV-PRIN-018", "preference is not defect"), ("GOV-AUTH-008", "contract/permission changes need approval"), ("GOV-PRIN-003", "preserve workflows"), ("GOV-PRIN-004", "incremental batches"), ("GOV-PRIN-005", "justified dependencies"), ("GOV-PRIN-008", "reuse components"), ("GOV-VOC-002", "severity vs priority")],
   READONLY_ALLOWED, READONLY_PROHIBITED + ["Redesigning the whole application when targeted changes would solve the problem"],
   """
1. **Discovery** (K070 with the `ux` extension).
2. **Review every relevant screen, component and workflow** with these questions:
   - **Usability:** Is the purpose clear? Is the next step obvious? Are labels intuitive? Does it require memorization? Are there unnecessary steps? Is it usable without training?
   - **Forms:** Are the input types right? Would a dropdown, autocomplete, searchable selector or visual editor work better? Can multiple records be edited easily? Is validation clear and immediate? Are the defaults sensible? Do errors appear where they occur? Is correction easy?
   - **Navigation:** Is the structure logical? Are key actions findable? Are labels clear? Does the user know where they are? Can the flow be simplified?
   - **Visual:** Is the hierarchy clear? Are spacing, typography, colour and components consistent? Is it scannable? Are actions distinct? Is anything overcrowded? Are empty states useful?
   - **Interactions:** buttons, dropdowns, tables, search, filters, tabs, dialogs, notifications, uploads, inline editing, multi-step flows, confirmations. Is each interaction appropriate for its purpose? Is feedback immediate, and is perceived performance acceptable?
   - **Accessibility:** WCAG 2.2 AA (K110): keyboard, focus, semantics, contrast, screen readers, labels, accessible feedback.
   - **Responsive:** Does the experience work naturally at each size, rather than being a shrunken desktop layout?
   - **Efficiency:** duplicated information, unnecessary steps, excessive clicks, confusing transitions; opportunities for automation, defaults and guidance.
3. **Think beyond the current implementation** (**INFO**, not mandatory solutions, D13 §5):
   - structured editors instead of comma-separated input;
   - readable labels instead of technical IDs;
   - search or autocomplete instead of manual entry;
   - guided steps instead of long forms;
   - contextual validation;
   - better data presentation than confusing tables;
   - descriptive buttons;
   - onboarding on empty screens;
   - better patterns than unnecessary confirmations;
   - reusable components instead of duplicated ones.
4. **Component review:** buttons, inputs, selectors, search and filters, tables and grids, cards and dashboards, modals, navigation, notifications, uploads, date/time pickers, multi-record editors, and empty and loading states. Identify duplicated components and inconsistent behaviours. Prefer improving shared components, and do not replace existing libraries without justification.
5. **Findings** to K090 with the `ux` extension. Each finding gets a **severity** (K013). Every UX finding gets a K091 task, which carries the P0–P3 priority (using the UX examples in K013) and the complexity. Base `priority_rationale` on user impact, frequency, severity and implementation effort (D13 §8).
6. **Proposals** for important findings: current experience, problem, proposed experience, why it is better, interaction behaviour, a wireframe or text mock-up, technical implications, acceptance criteria and regression risks.
7. **Backlog** (K091), then request approval. Every task's acceptance criteria include: existing functionality and workflows preserved; backward compatibility where applicable; automated tests added or updated; responsive and accessibility behaviour checked; no unnecessary architectural changes. Implementation and verification happen in later stages.
""",
   [("UX audit report", "K099 T2", "`docs/reviews/ux-audit.md`"), ("UX findings", "K090 `ux` extension", "`docs/registers/findings`"), ("UX backlog", "K091", "`docs/registers/tasks`")],
   ["Every finding states what is wrong, where, why it matters, and what replaces it", "No generic recommendations such as 'improve the design'", "Verified problems are separated from opportunities"],
   "Present the findings and recommendations before any code change. Cover each workflow reviewed, the findings by priority, and the proposals.",
   {"inspection": ["Screens", "Components", "Workflows", "Responsive sizes", "Accessibility"], "evidence": ["code reference, screenshot or reproducible observation"],
    "steps": ["Discovery", "Per-screen review", "Think beyond", "Components", "Findings", "Proposals", "Backlog"], "report_format": "report-templates.md T2",
    "acceptance": ["Completion criteria met"], "schemas": ["finding.schema.json", "task.schema.json"]})

# ---------------- K080 framework bootstrap ----------------
PB('K080', 'framework-bootstrap.md', 'Engineering Framework Bootstrap', ['GOV', 'AI', 'CICD'], ALL,
   ['K070', 'K010', 'K011', 'K012', 'K013', 'K015', 'K016', 'K017', 'K022', 'K045', 'K048', 'K053', 'K061', 'K062', 'K071', 'K072', 'K073', 'K079', 'K078', 'K110', 'K111'], ['K077', 'K100'],
   ['D05', 'D06', 'D10', 'duplicate-analysis DUP-01', 'decision-log D-06 D-12 D-18 D-20'],
   "Plan the adoption of this knowledge base as a project's engineering framework, adapted to its actual stack. That means: assess the project, decide which standards and profiles apply, and produce an approved plan (K091 tasks) to generate the agent instruction files, set up local and CI checks, set up tracking, and roll out enforcement progressively, all without breaking existing functionality. This playbook ends at Stage C (D-20); the harness implementation stage executes the approved tasks.",
   "When adopting the harness in a project for the first time, or when re-baselining. For existing applications, refactor progressively; for new applications, establish standards before implementation (D10 §16). Greenfield mode is runnable since 2026-11-17, when the greenfield gap documents (K020, K021, K023, K039, K040) were approved (D-12, D-34, D-36).",
   [("repo_path", True, "Project root"), ("agent_tools", False, "Defaults to AGENTS.md + CLAUDE.md (D-06)")],
   ['K070', 'K010', 'K011', 'K012', 'K013', 'K015', 'K016', 'K017', 'K022', 'K045', 'K048', 'K053', 'K061', 'K062', 'K071', 'K072', 'K073', 'K078', 'K079', 'K110', 'K111'],
   GOV_CORE + [("GOV-PRIN-003", "preserve functionality"), ("GOV-AUTH-006", "no production changes"), ("GOV-AUTH-007", "no destructive operations"), ("GOV-AUTH-008", "schema/contract changes approved"), ("GOV-AUTH-011", "reviewer is not author"), ("GOV-EVID-006", "no claim without execution"), ("GOV-EVID-014", "progress vs verification"), ("QA-STRAT-007", "regression test per fix"), ("GOV-TRC-006", "feature traceability"), ("GOV-AUTH-004", "approval before implementation"), ("GOV-AUTH-010", "staged authority"), ("GOV-PRIN-004", "small verified batches"), ("GOV-PRIN-005", "justified dependencies"),
               ("GOV-PRIN-006", "free tools default"), ("GOV-PRIN-007", "adapt to stack"), ("GOV-PRIN-010", "never hide failures"), ("GOV-EXC-001", "waivers"), ("GOV-SSOT-001", "one owner per type"),
               ("GOV-SSOT-002", "existing owners stay")],
   ["Read-only tier actions (GOV-AUTH-001), including writing this playbook's declared outputs (D-21)", "Running K071, K072, K073, K078 and K079 as sub-assessments"],
   READONLY_PROHIBITED + ["Executing stages D–H: they run in the harness implementation stage under an approval (D-20)", "Rewriting the application, or refactoring before a test baseline exists", "Duplicating standards that the project already owns (GOV-SSOT-002)", "Deploying anything", "Introducing paid services without explicit acceptance (GOV-PRIN-006)"],
   """
Stages follow D05 §15 and GOV-AUTH-010:

| Stage | Name | Work |
|---|---|---|
| A | Discovery | K070 with the `framework` extension. Record the existing standards, tools and conventions. |
| A2 | Assessment | Run the relevant assessments: K071 (engineering), K072/K073 (security), K079 (UX/UI and design system), K078 (existing architecture). The rules of K045 and the traceability model (K016) shape the testing baseline. |
| B | Design | Map the KB to the project. For each standard (K030–K055), mark it MANDATORY, RECOMMENDED, OPTIONAL or NOT_APPLICABLE (K013 `applicability`). Select profiles (K062 if GitHub Actions; others as written). Select tools from K111 (the free default, D-15). Propose the output layout (D-08), respecting existing owners. |
| C | Approval request | Present items **A–L** (below). Write K091 tasks for every stage D–H action, and request an approval scoped to those task IDs (K088). **This playbook ends here (D-20).** |
| D | Foundation *(implementation stage, after approval)* | Generate `AGENTS.md` and the `CLAUDE.md` adapter (D-06) with `kb/tools/gen_adapters.py`, which takes its rules from K010, K011, K053 and K054. Create the registers (K017). Record the standards-adoption decisions. |
| E | Automation *(implementation stage)* | Add local scripts and CI workflows that run the same checks (K048, K062), in **report-only** mode first. |
| F | Verification *(implementation stage)* | Run the checks and report the actual results (K099 T3). |
| G | Enforcement *(implementation stage)* | Switch checks to blocking one at a time, using the baseline-diff gate (CICD-GHA-008). Existing violations are baselined; any suppression must carry a waiver ID (GOV-EXC-002). |
| H | Continuous improvement *(implementation stage)* | Keep standards, findings, tests, debt and waivers under review. |

**Assessment presentation, items A–L** (D10 §18, D06 §15):

| Item | Content |
|---|---|
| A | What exists |
| B | What works and has been verified |
| C | What is missing |
| D | What needs improvement |
| E | Critical risks |
| F | Recommended architecture |
| G | Recommended tools |
| H | Prioritized roadmap |
| I | Complexity and dependencies |
| J | Expected costs |
| K | Exact files proposed for creation or modification |
| L | Available infrastructure and tool compatibility, and the proposed framework structure |

**Roadmap ordering.** Order by dependency (D-18), with the tie-break: security P0 → test baseline → CI gates → the rest. Keep infrastructure setup separate from application refactoring (D05 §14). Identify parallel workstreams without conflicting file scopes (see K077 step 6). D10's 12-phase list is an **INFO** example:

1. discovery
2. critical security and operations
3. standards
4. code-quality automation
5. testing
6. CI/CD
7. architecture
8. DB/performance
9. UX
10. AI skills
11. monitoring
12. continuous improvement
""",
   [("Discovery report", "K099 T1", "`docs/engineering/discovery-report.md`"), ("Standards adoption record", "Table: standard × applicability × rationale", "`docs/engineering/standards-adoption.md`"),
    ("Planned for the implementation stage (tasks only)", "K091", "`AGENTS.md`, `CLAUDE.md`, registers (K017), local checks + CI workflows, implementation report (T3)"),
    ("Assessment reports", "K071 / K072 / K073 / K078 / K079 outputs, including K095 control assessments", "their declared locations"), ("Approval request", "K091 tasks + K088 request", "`docs/engineering/implementation-plan.md`")],
   ["Every created or modified file has a stated purpose", "Every automated check has an exact command", "Completed work is separated from proposed work", "No success is claimed without verification",
    "Cost analysis distinguishes free tools, usage limits and paid services"],
   """
At Stage C, present the A–L assessment with the task list. The implementation stage later reports with **T3**, including a K095 control table. Together, these cover the union of the deliverables in D05 §16, D06 §15 and D10 §17:
- inventory;
- framework mapping;
- repository structure;
- adopted standards;
- agent files;
- tooling configuration;
- testing framework;
- local scripts;
- CI workflows;
- traceability;
- backlog;
- existing and proposed architecture diagrams (K078);
- UX/UI and design system assessment (K079);
- AI skills architecture (K053, K096);
- security and performance reports (via K072/K073/K071);
- roadmap;
- validation results;
- technical debt register;
- cost analysis;
- success indicators;
- remaining risks.
""",
   {"inspection": ["K070 framework extension", "Existing standards and tools"], "evidence": ["file per adoption decision", "check command outputs"], "steps": ["A Discovery", "A2 Assessment", "B Design", "C Tasks and approval request"],
    "report_format": "A–L presentation + report-templates.md T3 (implementation stage)", "acceptance": ["Completion criteria met"], "schemas": ["task.schema.json", "approval.schema.json", "control-assessment.schema.json", "report-templates.md#T1"]})

# ---------------- K082 implementation and verification (D-48; from pilot 2, D-47 A1) ----------------
PB('K082', 'implementation-and-verification.md', 'Implementation and Verification', ['GOV', 'AI-VERIFY', 'QA', 'CQ'], ALL,
   ['K010', 'K011', 'K012', 'K013', 'K014', 'K016', 'K024', 'K025', 'K045', 'K088', 'K091', 'K092'], ['K061', 'K099', 'K100', 'K081'],
   ['discovery/pilot-2-report.md', 'discovery/pilot-3-report.md', 'discovery/k082-implementation-playbook-draft.md', 'decision-log D-47', 'decision-log D-48', 'decision-log D-49'],
   """
Carry approved tasks through implementation, review, independent verification and acceptance, leaving evidence that the harness-output checks can read. This is the stage every other playbook hands over to (GOV-AUTH-004).
""",
   """
After an approver has granted an approval record (K088) whose scope names the tasks. Never without one.
""",
   [("approval_id", True, "The approval record (K088) that authorizes the work"),
    ("task_ids", True, "Tasks in the approval's scope to carry out in this run"),
    ("role", True, "`implementer` or `verifier`. One session never takes both roles for the same task (GOV-AUTH-011, AI-VERIFY-001)"),
    ("session_id", True, "The identity this session records as `author` or `reviewer`. Recorded by hand until the harness records it (D-48)"),
    ("evidence_dir", False, "Where run outputs are stored. Default `docs/test-runs/`, unless the project already keeps test evidence elsewhere (GOV-SSOT-002)")],
   ['K010', 'K011', 'K012', 'K013', 'K014', 'K016', 'K024', 'K025', 'K045', 'K088', 'K091', 'K092'],
   [("GOV-AUTH-004", "approval before implementation"), ("GOV-AUTH-003", "dynamic tests only where authorized"),
    ("GOV-AUTH-006", "no production changes"), ("GOV-AUTH-007", "no destructive changes"), ("GOV-AUTH-011", "author is not the verifier"),
    ("GOV-PRIN-004", "stated, verified batches"), ("GOV-PRIN-003", "preserve functionality"), ("QA-STRAT-007", "regression test fails then passes"),
    ("GOV-EVID-006", "no pass claim without a run"), ("GOV-EVID-001", "evidence for every claim"), ("GOV-VOC-005", "work status and roles"),
    ("GOV-TRC-003", "task traceability"), ("GOV-TRC-005", "test traceability"), ("CQ-REVIEW-002", "checks before review"),
    ("CQ-REVIEW-004", "security review pass"), ("CQ-REVIEW-007", "read-only reviewer"), ("AI-VERIFY-001", "independent verification"),
    ("DOC-ENG-007", "sidecar records"), ("GOV-DOD-002", "Definition of Done in the task"), ("AI-LLMSEC-008", "log modifying commands")],
   ["Change only the files the approval's conditions name, on the branch it names",
    "Run the tests and dynamic tests the approval authorizes (GOV-AUTH-003)",
    "Restore tracked files the project's own tooling changed, and record it (GOV-AUTH-001)",
    "Write task, test-case and evidence records: the owner register plus sidecars (DOC-ENG-007)"],
   ["Anything outside the approval's scope, files or branch; widening scope needs a new approval",
    "Pushing, merging or deploying, unless the approval says so",
    "An implementer setting VERIFIED or DONE; a verifier changing application code",
    "Printing or copying secrets or personal data (GOV-PRIN-017)"],
   """
### Implementer

1. **Check the approval** is unexpired and names the task. Stop otherwise.
2. **Plan batches.** Before each batch, write what it changes and why (GOV-PRIN-004) in the run log under `evidence_dir`.
3. **Red.** Add the regression test (QA-STRAT-007). Run it against the unchanged code and store the failing output as a run (`RUN-<YYYY-MM-DD>-<nn>`, K016). Do not commit a failing test on its own *(guidance)*.
4. **Green.** Make the change. Rerun the test and the suites the approval names, storing each output as a run.
5. **Commit** the test with its change, citing the task ID and approval ID in the message. If register entries the task must update hold other sessions' uncommitted edits, update them in place, leave them uncommitted, and say so in the report *(guidance)*.
6. **Record**, in the owner register and its sidecar: `work_status` IN_REVIEW (GOV-VOC-005), or BLOCKED with the item and reason named if a Definition of Done item cannot be met within the approval; your `session_id` added to `authors`; `approval_id`; `tests` and the test-case records, linked by `finding_ids` or `requirement_ids`; evidence references to the stored runs; and the `dod` checklist (K014) as far as the author can tick it.
7. **Report** with K099 T3: batches, commits, the runs before and after, deviations, and what is left for the verifier.

**Both roles.** Take every time you record from the clock, or run the session through `kb/tools/run_session.py`, which records identity and times (AI-LLMSEC-008). If you find a problem outside the task, record it as a finding candidate in the report, and as a finding record where the approval allows. Never fix it within the task.

### Verifier (a different session)

1. **Check independence.** Your `session_id` is not in the task's `authors`, and you have not seen the author's context. One non-author session may do both review and verification (GOV-VOC-005).
2. **Review** the change (K024), including the security pass. When CI has not run, local runs stand in for CQ-REVIEW-002; record that *(guidance)*.
3. **Reproduce "fails before"** without changing code: run the committed test against the previous revision in a throwaway environment, such as a separate worktree or a read-only overlay of the old files. Store the output as a run.
4. **Verify** (K025): rerun the tests and suites, check every acceptance criterion, and compare the changed files with the approval.
5. **Decide**, recording `review_outcome` and `verification_outcome` and adding your `session_id` to `reviewers`:
   - **Changes requested:** set IN_PROGRESS with the reasons and stop.
   - **Blocked:** the code passes but a Definition of Done item cannot be met within the approval. Set BLOCKED and name what would unblock it (an amended approval or a waiver). When it is resolved, the task returns to the state it was in (GOV-VOC-005).
   - **Pass:** set IMPLEMENTED_UNVERIFIED, then VERIFIED, with the evidence level and the environment. A DoD item covered by a waiver is recorded as WAIVED with the waiver ID.
6. **Record** the verdicts where the author recorded theirs, with the `dod` items you confirm, and report with K099 T3.

### Approver

**Before granting the approval** (K088) for a SECURITY_FIX or BUGFIX task, name everything the Definition of Done touches: the code and test files; the owner-register entry and finding records; the project's running-state file if its own rules require it; and the build and static checks, with whether they may reach the network (GOV-AUTH-004 note). A later change of scope is a new approval that `amends` the first.

**After verification**, read both reports. Accept the task (`accepted_by`, DONE) or send it back (IN_PROGRESS with reasons). Merging and deploying are separate decisions.
""",
   [("Code and tests", "Commits on the approved branch", "the repository"),
    ("Run outputs and run log", "`RUN-` files (K016)", "`docs/test-runs/`"),
    ("Task records", "Owner register + K091 sidecars with `owner_ref`", "owner register; `docs/registers/tasks`"),
    ("Test-case records", "Owner register + K092 sidecars with `owner_ref`", "owner register; `docs/registers/test-cases`"),
    ("Implementation and verification reports", "K099 T3", "`docs/reviews/implementation-<task-id>.md`")],
   ["Implementer: every changed file is in the approval's conditions",
    "Implementer: each fix has a regression test with a stored failing run and a stored passing run",
    "Implementer: the task is IN_REVIEW, or BLOCKED with the item and reason named",
    "Verifier: no reviewer is an author, and both are recorded",
    "Verifier: check_outputs.py on the project shows CHK-TEST-CLAIM-BACKED, CHK-RTM-COMPLETE, CHK-APPROVAL-REF, CHK-VERIFIER-INDEPENDENT and CHK-OWNER-REF as PASS on the records as kept",
    "Verifier: the task is VERIFIED, BLOCKED or IN_PROGRESS, with the outcome recorded",
    "Approver: DONE only by the approver"],
   """
Use **T3** for each role's report. The implementer lists batches, commits, the before and after runs and any deviation. The verifier lists each claim checked and its result, every concern with its severity, and the resulting status. The approver's acceptance is recorded in the task (`accepted_by`).
""",
   {"inspection": ["Approval check", "Batch plan", "Red run", "Green run", "Independent reproduction", "Review", "Verification"],
    "evidence": ["stored RUN- output for every pass or fail claim", "commit hashes", "author and reviewer identities"],
    "steps": ["Check approval", "Plan batches", "Red", "Green", "Commit", "Record", "Report", "Verify", "Accept"],
    "report_format": "report-templates.md T3",
    "acceptance": ["Completion criteria met"], "schemas": ["task.schema.json", "test-case.schema.json"]})

cp = os.path.join(kb, '00-meta', 'catalog.json'); cat = json.load(open(cp, encoding='utf-8'))
for d in cat['documents']:
    if d['layer'] == 'playbook': d['status'] = 'written'
json.dump(cat, open(cp, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
