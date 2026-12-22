"""Write schema sample fixtures: kb/tools/fixtures/<schema-stem>/{valid,invalid}-<name>.json.
Each invalid fixture targets one rule; its name says which."""
import json, os, sys; sys.exit("Frozen (D-NEXT): kb/ is the source of truth. See kb/tools/build/README.md.")
base = os.path.join(sys.argv[1], 'tools', 'fixtures')
def W(schema, name, obj):
    d = os.path.join(base, schema); os.makedirs(d, exist_ok=True)
    json.dump(obj, open(os.path.join(d, name + '.json'), 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)

ev = [{"kind": "code", "ref": "src/api/orders.ts:42", "environment": "source", "description": "handler reads order by id without owner check"}]
finding = {"id": "FND-001", "title": "Order endpoint lacks ownership check", "description": "GET /orders/:id returns any order.",
           "domain": "SEC-AUTHZ", "severity": "High", "confidence": "CONFIRMED", "locations": [{"file": "src/api/orders.ts", "line_start": 42}],
           "evidence": ev, "impact": "Any authenticated user can read other users' orders.", "remediation": "Enforce owner check server-side.",
           "verification_method": "Permission test TC-014 with two users.", "task_ids": ["TASK-010"], "rule_ids": ["GOV-EVID-001"],
           "security": {"cwe": ["CWE-639"], "owasp_top10_2025": ["A01:2025"], "wstg_4_2": ["WSTG-ATHZ-04"],
                        "cvss_4_0": {"vector": "CVSS:4.0/AV:N/AC:L/AT:N/PR:L/UI:N/VC:H/VI:N/VA:N/SC:N/SI:N/SA:N", "assumptions": "Any logged-in user; order IDs enumerable."}}}
W('finding', 'valid-security', finding)
W('finding', 'valid-dead-code-no-task', {"id": "FND-002", "title": "exportLegacy() has no caller", "description": "Function never invoked.", "domain": "CQ-DEAD",
    "severity": "Low", "confidence": "LIKELY", "evidence": [], "impact": "Maintenance cost.", "remediation": "Trace per K074 before any removal.",
    "verification_method": "Forward/reverse trace.", "disposition_note": "Awaiting D01 tracing; no task yet.",
    "dead_code": {"disposition": "UNCLEAR", "disposition_confidence": "LOW"}})
W('finding', 'invalid-confirmed-without-evidence', {**finding, "evidence": []})
W('finding', 'invalid-unknown-severity', {**finding, "severity": "Severe"})
W('finding', 'invalid-no-task-no-disposition', {k: v for k, v in finding.items() if k != 'task_ids'})
W('finding', 'invalid-cvss-without-assumptions', {**finding, "security": {"cvss_4_0": {"vector": "CVSS:4.0/AV:N"}}})

task = {"id": "TASK-010", "title": "Add ownership check to GET /orders/:id", "objective": "Close FND-001", "type": "SECURITY_FIX", "domain": "SEC-AUTHZ",
        "priority": "P0", "complexity": "LOW", "effort": "S", "work_status": "VERIFIED", "finding_ids": ["FND-001"],
        "affected_files": ["src/api/orders.ts", "tests/api/orders.test.ts"], "proposed_solution": "Filter by owner_id from session.",
        "acceptance_criteria": ["Non-owner receives 404", "Owner receives order"], "tests": ["TC-014"], "approval_id": "APR-001",
        "author": "agent:impl-1", "reviewer": "agent:review-2", "evidence_level": "VERIFIED_LOCAL",
        "evidence": [{"kind": "test_run", "ref": "RUN-2026-11-12-03", "environment": "local"}]}
W('task', 'valid-security-fix-verified', task)
W('task', 'valid-not-started', {"id": "TASK-011", "title": "Plan", "objective": "x", "type": "FEATURE", "priority": "P2", "complexity": "MEDIUM", "effort": "M",
    "work_status": "NOT_STARTED", "proposed_solution": "y", "acceptance_criteria": ["z"], "affected_files": [], "requirement_ids": ["REQ-007"]})
W('task', 'valid-audit-in-progress-no-approval', {"id": "TASK-020", "title": "Run engineering audit", "objective": "Audit", "type": "AUDIT", "priority": "P1", "complexity": "MEDIUM", "effort": "M",
    "work_status": "IN_PROGRESS", "proposed_solution": "K071", "acceptance_criteria": ["Report delivered"], "affected_files": [], "requirement_ids": ["REQ-001"]})
W('task', 'valid-removal-not-started-no-approval', {"id": "TASK-021", "title": "Remove exportLegacy()", "objective": "Remove dead code", "type": "REMOVAL", "priority": "P3", "complexity": "LOW", "effort": "S",
    "work_status": "NOT_STARTED", "proposed_solution": "Delete after approval", "acceptance_criteria": ["Build passes"], "affected_files": ["src/export.ts"], "finding_ids": ["FND-002"],
    "deletions": [{"kind": "function", "ref": "src/export.ts:exportLegacy"}]})
W('task', 'valid-design-approval', {**task, "design_approval_id": "APR-006"})
W('task', 'valid-done', {**task, "work_status": "DONE", "accepted_by": "human:approver-1"})
W('task', 'valid-dod-status-and-lists', {**task, "authors": ["session-a", "session-c"], "reviewers": ["session-b"], "review_outcome": "APPROVE", "verification_outcome": "VERIFIED", "waiver_ids": ["WVR-001"],
    "dod": [{"item": "U1 tests pass", "status": "MET"}, {"item": "U5 build passes", "status": "WAIVED", "waiver_id": "WVR-001"}, {"item": "U8 migration", "status": "NOT_APPLICABLE", "justification": "No schema change"}]})
W('task', 'invalid-dod-waived-without-waiver', {**task, "dod": [{"item": "U5 build passes", "status": "WAIVED"}]})
W('task', 'valid-dod-legacy-boolean', {**task, "dod": [{"item": "U1 tests pass", "met": True}]})
W('task', 'invalid-dod-no-status', {**task, "dod": [{"item": "U1 tests pass"}]})
W('task', 'invalid-bugfix-no-test-no-waiver', {**{k: v for k, v in task.items() if k != 'tests'}, "type": "BUGFIX"})
W('task', 'invalid-removal-without-deletions', {**task, "type": "REMOVAL"})
W('task', 'invalid-in-progress-without-approval', {**{k: v for k, v in task.items() if k not in ('approval_id',)}, "work_status": "IN_PROGRESS"})
W('task', 'invalid-verified-without-reviewer', {k: v for k, v in task.items() if k != 'reviewer'})
W('task', 'invalid-effort-time-unit', {**task, "effort": "3 days"})
W('task', 'invalid-blocked-without-blocker', {**task, "work_status": "BLOCKED"})
W('task', 'invalid-no-requirement-or-finding-link', {k: v for k, v in task.items() if k != 'finding_ids'})
W('task', 'invalid-verified-code-only-evidence', {**task, "evidence": [{"kind": "code", "ref": "src/api/orders.ts:42", "environment": "source"}]})
W('task', 'invalid-done-without-accepted-by', {**task, "work_status": "DONE"})
W('task', 'invalid-na-without-justification', {**task, "work_status": "NOT_APPLICABLE"})
W('task', 'invalid-production-level-with-test-evidence', {**task, "evidence_level": "VERIFIED_PRODUCTION"})
W('task', 'invalid-evidence-without-environment', {**task, "evidence": [{"kind": "test_run", "ref": "RUN-1"}]})

tc = {"id": "TC-014", "requirement_ids": ["REQ-007"], "scenario": "Non-owner reads order", "steps": ["Login as B", "GET /orders/{A's id}"],
      "expected_result": "404", "priority": "P0", "type": "NEGATIVE", "automation": "AUTOMATED", "level": "authorization", "role": "customer",
      "result": "PASSED", "run_id": "RUN-2026-11-12-03", "evidence": [{"kind": "test_run", "ref": "RUN-2026-11-12-03", "environment": "local"}]}
W('test-case', 'valid-passed', tc)
W('test-case', 'invalid-passed-without-evidence', {k: v for k, v in tc.items() if k not in ('evidence', 'run_id')})
W('test-case', 'invalid-no-requirement-link', {k: v for k, v in tc.items() if k != 'requirement_ids'})
W('test-case', 'valid-finding-link', {**{k: v for k, v in tc.items() if k != 'requirement_ids'}, 'finding_ids': ['FND-0007']})
W('test-case', 'valid-passed-test-run-without-run-id', {k: v for k, v in tc.items() if k != 'run_id'})
W('test-case', 'invalid-passed-document-only', {**{k: v for k, v in tc.items() if k != 'run_id'}, 'evidence': [{'kind': 'document', 'ref': 'docs/qa/plan.md', 'environment': 'documentation'}]})
W('test-case', 'invalid-bad-run-id', {**tc, 'run_id': 'run 3'})
W('test-case', 'valid-blocked', {**{k: v for k, v in tc.items() if k not in ('evidence', 'run_id')}, "result": "BLOCKED", "blocker": "No staging environment"})
W('test-case', 'invalid-blocked-without-blocker', {**{k: v for k, v in tc.items() if k not in ('evidence', 'run_id')}, "result": "BLOCKED"})

req = {"id": "REQ-007", "source_ref": "SRS-4.2", "name": "Users see only their orders", "description": "x", "priority": "P0", "work_status": "VERIFIED",
       "evidence_level": "VERIFIED_LOCAL", "test_case_ids": ["TC-014"], "acceptance_criteria": [{"id": "AC-007-1", "text": "Non-owner gets 404"}],
       "evidence": [{"kind": "test_run", "ref": "RUN-2026-11-12-03", "environment": "local"}]}
W('requirement', 'valid', req)
W('requirement', 'valid-blocked', {**{k: v for k, v in req.items() if k != 'test_case_ids'}, "blocker": "Awaiting role matrix from product"})
W('requirement', 'invalid-no-test-no-blocker', {k: v for k, v in req.items() if k != 'test_case_ids'})
W('requirement', 'invalid-critical-priority-label', {**req, "priority": "Critical"})
W('requirement', 'invalid-verified-level-without-evidence', {k: v for k, v in req.items() if k != 'evidence'})
W('requirement', 'valid-approved-criteria-and-history', {**req,
    "acceptance_criteria": [{"id": "AC-001", "text": "Owner can read own order", "status": "approved", "approved_by": "product owner"},
                            {"id": "AC-002", "text": "Non-owner gets 404", "status": "proposed"}],
    "change_history": [{"date": "2026-11-17", "change": "Added AC-002", "reason": "Security review", "approved_by": "product owner"}]})
W('requirement', 'invalid-approved-criterion-without-approver', {**req,
    "acceptance_criteria": [{"id": "AC-001", "text": "Owner can read own order", "status": "approved"}]})
W('requirement', 'invalid-change-without-approver', {**req,
    "change_history": [{"date": "2026-11-17", "change": "Added AC-002", "reason": "Security review"}]})
W('requirement', 'valid-production-attested', {**req, "evidence_level": "VERIFIED_PRODUCTION", "evidence": [{"kind": "human_attestation", "ref": "ATT-1", "environment": "production", "attested_by": "human:ops-lead", "attested_at": "2026-11-12T10:00:00Z"}]})
W('requirement', 'invalid-attestation-without-attester', {**req, "evidence_level": "VERIFIED_PRODUCTION", "evidence": [{"kind": "human_attestation", "ref": "ATT-1", "environment": "production"}]})
uc = {"roles": ["customer"], "preconditions": ["The customer is signed in", "The customer has at least one order"],
      "goal": "See the status of my own orders",
      "main_flow": [{"step": "Open the orders page", "expected_outcome": "Only the customer's own orders are listed"},
                    {"step": "Open one order", "expected_outcome": "The order details and status are shown"}],
      "alternate_flows": [{"condition": "The customer has no orders",
                           "steps": [{"step": "Open the orders page", "expected_outcome": "An empty state says there are no orders"}]}],
      "abuse_cases": ["Change the order ID in the URL to read another customer's order"],
      "journey_refs": ["JRN-ORDERS-01"]}
W('requirement', 'valid-use-case', {**req, **uc})
W('requirement', 'valid-security-asvs', {**req, "kind": "security", "asvs_5_0": ["v5.0.0-8.2.2"]})
W('requirement', 'invalid-asvs-id-format', {**req, "kind": "security", "asvs_5_0": ["V8.2.2"]})
W('requirement', 'invalid-alternate-flow-without-main-flow', {**req, **{k: v for k, v in uc.items() if k != 'main_flow'}})

W('trace-link', 'valid', {"from": "TC-014", "to": "REQ-007", "type": "VERIFIES"})
W('trace-link', 'invalid-type', {"from": "TC-014", "to": "REQ-007", "type": "TESTS"})

row = {"n": 1, "rule_id": "GOV-EVID-001", "control": "Authorization on /orders/:id", "verdict": "PASS", "evidence_level": "VERIFIED_LOCAL",
       "evidence": [{"kind": "test_run", "ref": "RUN-2026-11-12-03", "environment": "local"}], "description": "Owner check verified by TC-014."}
W('control-assessment', 'valid', {"assessment_id": "CA-001", "scope": "orders API", "rows": [row,
    {"n": 2, "rule_id": "GOV-AUTH-006", "control": "No auto prod deploy", "verdict": "NOT_APPLICABLE", "evidence_level": "DOCUMENTED", "evidence": [],
     "description": "No CI/CD exists.", "justification": "Project has no pipeline yet."}]})
W('control-assessment', 'invalid-pass-on-documented', {"assessment_id": "CA-002", "scope": "x", "rows": [{**row, "evidence_level": "DOCUMENTED"}]})
W('control-assessment', 'invalid-pass-without-evidence', {"assessment_id": "CA-003", "scope": "x", "rows": [{**row, "evidence": []}]})
W('control-assessment', 'invalid-na-without-justification', {"assessment_id": "CA-004", "scope": "x", "rows": [{**row, "verdict": "NOT_APPLICABLE"}]})
W('control-assessment', 'invalid-pass-code-only-evidence', {"assessment_id": "CA-006", "scope": "x", "rows": [{**row, "evidence_level": "IMPLEMENTED_IN_CODE", "evidence": [{"kind": "code", "ref": "src/x.ts:1", "environment": "source"}]}]})
W('control-assessment', 'valid-pass-code-plus-test', {"assessment_id": "CA-007", "scope": "x", "rows": [{**row, "evidence_level": "IMPLEMENTED_IN_CODE", "evidence": [{"kind": "code", "ref": "src/x.ts:1", "environment": "source"}, {"kind": "test_run", "ref": "RUN-9", "environment": "local"}]}]})
W('control-assessment', 'invalid-fail-verified-level-no-evidence', {"assessment_id": "CA-008", "scope": "x", "rows": [{**row, "verdict": "FAIL", "evidence_level": "VERIFIED_TEST", "evidence": []}]})
W('control-assessment', 'invalid-security-row-without-severity', {"assessment_id": "CA-009", "scope": "x", "rows": [{**row, "security": True}]})
W('control-assessment', 'invalid-merged-verdict-evidence', {"assessment_id": "CA-005", "scope": "x", "rows": [{**{k: v for k, v in row.items() if k != 'verdict'}, "verdict_and_evidence": "PASS — src/x.ts:1"}]})

skill = {"id": "SK-review-validation", "name": "Review validation", "purpose": "Validate an external review.", "when_to_use": "A review document is supplied.",
         "modes": ["brownfield-audit"], "required_context": ["K010", "K011", "K012", "K013", "K025"], "inspection_procedure": ["Read review", "Trace each finding"],
         "required_evidence": ["file:line per finding"], "applicable_standards": ["GOV-EVID-015"], "allowed_actions": ["read files", "run existing tests"],
         "prohibited_actions": ["modify code"], "execution_steps": ["..."], "validation_requirements": ["every finding has validation_status"],
         "expected_report_format": "report-templates.md T2 + T5", "acceptance_criteria": ["100% findings dispositioned"],
         "inputs": [{"name": "review_path", "description": "Path to review", "required": True}], "outputs": ["finding.schema.json", "task.schema.json"], "depends_on": ["K025"]}
W('skill', 'valid', skill)
W('skill', 'invalid-missing-prohibited-actions', {k: v for k, v in skill.items() if k != 'prohibited_actions'})
W('approval', 'valid', {"id": "APR-001", "approver": "human:approver-1", "scope": ["TASK-010"], "granted_at": "2026-11-12T10:00:00Z", "expires_at": "2026-11-19T10:00:00Z"})
W('approval', 'valid-design-scope', {"id": "APR-006", "approver": "human:approver-1", "scope": ["DESIGN-001"], "granted_at": "2026-11-18T10:00:00Z", "expires_at": "2026-11-25T10:00:00Z"})
W('approval', 'invalid-wildcard-scope', {"id": "APR-002", "approver": "human:approver-1", "scope": ["*"], "granted_at": "2026-11-12T10:00:00Z", "expires_at": "2026-11-19T10:00:00Z"})
W('approval', 'invalid-no-expiry', {"id": "APR-003", "approver": "human:approver-1", "scope": ["TASK-010"], "granted_at": "2026-11-12T10:00:00Z"})
W('approval', 'valid-amends', {"id": "APR-004", "approver": "human:approver-1", "scope": ["TASK-010"], "granted_at": "2026-11-13T10:00:00Z", "expires_at": "2026-11-19T10:00:00Z", "amends": "APR-001"})
W('approval', 'invalid-amends-bad-id', {"id": "APR-005", "approver": "human:approver-1", "scope": ["TASK-010"], "granted_at": "2026-11-13T10:00:00Z", "expires_at": "2026-11-19T10:00:00Z", "amends": "approval one"})
dep = {"id": "DEP-001", "package": "zod", "ecosystem": "npm", "manifest": "package.json", "version": "3.23.8", "dependency_type": "runtime",
       "need": "Validate API request bodies at the trust boundary (SEC-INPUT-001).",
       "alternatives": ["Hand-written validators: more code to maintain and test", "Existing dependency: none validates schemas"],
       "licence": "MIT", "maintenance": {"last_release": "2026-10-02", "maintainers": 3},
       "vulnerabilities": {"checked_at": "2026-11-18", "tool": "npm audit", "known": []}, "recorded_at": "2026-11-18", "task_ids": ["TASK-012"]}
W('dependency-record', 'valid', dep)
W('dependency-record', 'invalid-no-alternatives', {**dep, "alternatives": []})
W('dependency-record', 'invalid-maintenance-without-maintainers', {**dep, "maintenance": {"last_release": "2026-10-02"}})
W('dependency-record', 'valid-with-licence-review', {**dep, "package": "axe-core", "licence": "MPL-2.0",
    "licence_review": {"list": "review", "condition": "Used unmodified; licence notice shipped", "reviewer": "kb-maintainer", "reviewed_at": "2026-11-18"}})
W('dependency-record', 'invalid-licence-review-without-condition', {**dep, "licence": "MPL-2.0",
    "licence_review": {"list": "review", "reviewer": "kb-maintainer", "reviewed_at": "2026-11-18"}})
W('dependency-record', 'invalid-vulnerabilities-not-checked', {k: v for k, v in dep.items() if k != "vulnerabilities"})
kbdoc = {"front_matter": {"id": "K010", "title": "Operating Principles", "layer": "governance", "domains": ["GOV"], "scope": "universal",
                          "modes": ["greenfield"], "status": "approved", "version": "1.0.0", "owner": "kb-maintainer", "last_reviewed": "2026-11-18",
                          "depends_on": ["K001"], "related": [], "sources": ["D05 §2"], "supersedes": []},
         "rules": [{"id": "GOV-PRIN-001", "level": "MUST", "statement": "Inspect before changing.", "concepts": ["C001"], "sources": ["D05§2"],
                    "origin": "source", "status": "approved", "verification": "Review.", "enforceability": "E-JUDG", "checks": []}]}
W('kb-document-and-rule', 'valid', kbdoc)
W('kb-document-and-rule', 'invalid-rule-level-info', {**kbdoc, "rules": [{**kbdoc["rules"][0], "level": "INFO"}]})
W('kb-document-and-rule', 'invalid-front-matter-no-owner', {**kbdoc, "front_matter": {k: v for k, v in kbdoc["front_matter"].items() if k != "owner"}})
W('waiver', 'valid', {"id": "WVR-001", "rule_ids": ["QA-STRAT-007"], "scope": ["TASK-031"], "justification": "Legacy module has no test harness yet", "risk_accepted": "Regression undetected until TASK-040",
    "approver": "human:approver-1", "granted_at": "2026-11-12", "expires_at": "2027-02-12", "review_at": "2027-01-12"})
W('waiver', 'invalid-no-expiry', {"id": "WVR-002", "rule_ids": ["QA-STRAT-007"], "scope": ["TASK-031"], "justification": "x", "risk_accepted": "y", "approver": "z", "granted_at": "2026-11-12", "review_at": "2027-01-12"})
print('ok')
