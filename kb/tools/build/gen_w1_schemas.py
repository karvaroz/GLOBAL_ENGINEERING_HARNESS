"""Generator for W1 JSON Schemas K087-K097 (post-review version). Output is canonical afterwards."""
import json, os, sys; sys.exit("Frozen (D-NEXT): kb/ is the source of truth. See kb/tools/build/README.md.")
d = os.path.join(sys.argv[1], '06-schemas')
C = 'common.defs.schema.json#/$defs/'
def ref(n): return {"$ref": C + n}
def S(id_, kid, title, desc, sources, props, required, extra=None):
    s = {"$schema": "https://json-schema.org/draft/2020-12/schema", "$id": id_, "title": f"{title} ({kid})",
         "description": desc, "x-kb-id": kid, "x-sources": sources,
         "type": "object", "additionalProperties": False, "required": required, "properties": props}
    if extra: s.update(extra)
    json.dump(s, open(os.path.join(d, id_), 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
str_ = {"type": "string", "minLength": 1}
arr = lambda it, mn=0: {"type": "array", "items": it, "minItems": mn}
ids = lambda prefix: {"type": "array", "items": {"type": "string", "pattern": f"^{prefix}-[A-Za-z0-9-]+$"}}
ev = arr(ref("evidence_ref"))
VERIFIED_LEVELS = ["VERIFIED_LOCAL", "VERIFIED_TEST", "VERIFIED_STAGING", "VERIFIED_PRODUCTION"]
PASS_LEVELS = ["IMPLEMENTED_IN_CODE"] + VERIFIED_LEVELS
def when(field, cond, then):
    return {"if": {"properties": {field: cond}, "required": [field]}, "then": then}
need_ev = {"required": ["evidence"], "properties": {"evidence": {"minItems": 1}}}
owner_ref = {"type": "string", "minLength": 1, "description": "Owner-register entry this record mirrors, as path#entry-id (GOV-SSOT-002 owner, DOC-ENG-007 sidecar; D-47)"}
dod_item = {"type": "object", "additionalProperties": False, "required": ["item"],
            "properties": {"item": str_, "status": {"enum": ["MET", "NOT_MET", "WAIVED", "NOT_APPLICABLE"]},
                           "waiver_id": {"type": "string", "pattern": "^WVR-[A-Za-z0-9-]+$"}, "justification": {"type": "string"}, "note": {"type": "string"},
                           "met": {"type": "boolean", "description": "Deprecated (D-49): use status. Accepted so records written before D-49 stay valid"}},
            "anyOf": [{"required": ["status"]}, {"required": ["met"]}],
            "allOf": [{"if": {"properties": {"status": {"const": "WAIVED"}}, "required": ["status"]}, "then": {"required": ["waiver_id"]}},
                      {"if": {"properties": {"status": {"const": "NOT_APPLICABLE"}}, "required": ["status"]}, "then": {"required": ["justification"], "properties": {"justification": {"minLength": 1}}}}]}  # D-49 A3
ident_list = {"type": "array", "items": {"type": "string", "minLength": 1}, "minItems": 1}
need_verif_ev = {"required": ["evidence"], "properties": {"evidence": {"minItems": 1, "contains": ref("verification_evidence")}}}
need_prod_ev = {"required": ["evidence"], "properties": {"evidence": {"minItems": 1, "contains": ref("production_evidence")}}}

# K088 approval
S("approval.schema.json", "K088", "Approval",
  "Harness-owned approval object (GOV-AUTH-004, D-11). Playbooks may request but never create one.",
  ["decision-log D-11", "D05 §15 Stage C", "D06 §15"],
  {"id": {"type": "string", "pattern": "^APR-[A-Za-z0-9-]+$"}, "approver": str_,
   "scope": arr({"type": "string", "pattern": "^(TASK|DESIGN)-[A-Za-z0-9-]+$",
                 "description": "Explicit task IDs, or DESIGN- entries naming an approved design set (GOV-AUTH-012, D-64); no wildcards"}, 1),
   "granted_at": {"type": "string", "format": "date-time"}, "expires_at": {"type": "string", "format": "date-time"},
   "conditions": {"type": "string"}, "amends": {"type": "string", "pattern": "^APR-[A-Za-z0-9-]+$", "description": "The approval this one amends (D-49)"}},
  ["id", "approver", "scope", "granted_at", "expires_at"])

# K089 waiver
S("waiver.schema.json", "K089", "Waiver",
  "Exception to a MUST rule (GOV-EXC-001, GOV-EXC-006, D-24). approver/expires_at/review_at are from D05 §13; rule_ids/scope/justification/risk_accepted are origin new (GOV-EXC-006).",
  ["D05 §4", "D05 §13", "decision-log D-24"],
  {"id": {"type": "string", "pattern": "^WVR-[A-Za-z0-9-]+$"}, "rule_ids": arr(ref("rule_id"), 1),
   "scope": arr(str_, 1), "justification": str_, "risk_accepted": str_, "approver": str_,
   "granted_at": {"type": "string", "format": "date"}, "expires_at": {"type": "string", "format": "date"}, "review_at": {"type": "string", "format": "date"}},
  ["id", "rule_ids", "scope", "justification", "risk_accepted", "approver", "granted_at", "expires_at", "review_at"])

# K087 dependency record (D-51)
S("dependency-record.schema.json", "K087", "Dependency record",
  "Justification for a new dependency (GOV-PRIN-005), with the fields SEC-SUPPLY-006 requires: need, alternatives considered, licence, maintenance status and known vulnerabilities. Code review checks it (CQ-REVIEW-003). Stored as docs/registers/dependencies/DEP-<id>.json (DOC-ENG-001, DOC-ENG-007).",
  ["SEC-SUPPLY-006", "GOV-PRIN-005", "decision-log D-51"],
  {"id": {"type": "string", "pattern": "^DEP-[A-Za-z0-9-]+$"},
   "package": {**str_, "description": "Name exactly as declared in the manifest"},
   "ecosystem": {**str_, "description": "Package ecosystem, for example npm, composer, pypi"},
   "manifest": {"type": "string", "description": "Manifest file that declares it"}, "version": {"type": "string"},
   "dependency_type": {"enum": ["runtime", "development", "optional", "peer"]},
   "need": {**str_, "description": "Why it is needed (GOV-PRIN-005)"},
   "alternatives": {**arr(str_, 1), "description": "Alternatives considered and why each was not chosen, including writing it in-house or using an existing dependency (GOV-PRIN-008)"},
   "licence": {**str_, "description": "SPDX licence expression, judged against the project's licence policy (SEC-SUPPLY-010, D-54)"},
   "licence_review": {"type": "object", "additionalProperties": False, "required": ["list", "condition", "reviewer", "reviewed_at"],
                      "description": "The recorded review a review-list licence needs, or the identification of an unknown one (SEC-SUPPLY-010, D-54)",
                      "properties": {"list": {"enum": ["allow", "review", "deny"]}, "branch": {"type": "string", "description": "For an OR expression: the branch chosen"},
                                     "condition": str_, "reviewer": str_, "reviewed_at": {"type": "string", "format": "date"}}},
   "maintenance": {"type": "object", "additionalProperties": False, "required": ["last_release", "maintainers"],
                   "properties": {"last_release": {"type": "string", "format": "date"}, "maintainers": {"type": "integer", "minimum": 0},
                                  "note": {"type": "string"}}},
   "vulnerabilities": {"type": "object", "additionalProperties": False, "required": ["checked_at", "tool", "known"],
                       "properties": {"checked_at": {"type": "string", "format": "date"}, "tool": str_,
                                      "known": {**arr(str_), "description": "Advisory IDs open for the chosen version; empty when none (SEC-SUPPLY-002)"},
                                      "note": {"type": "string"}}},
   "recorded_at": {"type": "string", "format": "date"}, "recorded_by": {"type": "string"}, "reviewer": {"type": "string"},
   "task_ids": ids("TASK"), "owner_ref": owner_ref, "evidence": ev},
  ["id", "package", "ecosystem", "need", "alternatives", "licence", "maintenance", "vulnerabilities", "recorded_at"])

# K090 finding
S("finding.schema.json", "K090", "Finding",
  "Base finding record with typed domain extensions. Findings carry severity, never priority (GOV-VOC-002); priority lives on the linked task. Decisions D-01a, D-02, D-13.",
  ["D03 §8", "D04 §5", "D05 §7", "D06 §6", "D08 §5", "D09 §7", "D10 §5", "D12 §5", "D13 §7", "D01 §5B"],
  {"id": {"type": "string", "pattern": "^FND-[A-Za-z0-9-]+$"},
   "title": str_, "description": str_, "domain": ref("domain"),
   "severity": ref("severity"), "confidence": ref("confidence"),
   "locations": arr(ref("location")), "evidence": ev, "owner_ref": owner_ref,
   "impact": str_, "business_impact": {"type": "string"}, "exploitability": {"type": "string"},
   "root_cause": {"type": "string"}, "remediation": str_, "alternatives": arr({"type": "string"}),
   "verification_method": str_, "regression_tests": arr({"type": "string"}),
   "rule_ids": arr(ref("rule_id")), "task_ids": ids("TASK"),
   "disposition_note": {"type": "string", "description": "Required when no task is linked (GOV-TRC-002)."},
   "security": {"type": "object", "additionalProperties": False, "properties": {
       "cwe": arr({"type": "string", "pattern": "^CWE-[0-9]+$"}),
       "owasp_top10_2025": arr({"type": "string", "pattern": "^A(0[1-9]|10):2025$"}),
       "owasp_api_2023": arr({"type": "string", "pattern": "^API([1-9]|10):2023$"}),
       "asvs_5_0": arr({"type": "string"}),
       "wstg_4_2": arr({"type": "string", "pattern": "^WSTG-[A-Z]{4}-[0-9]{2}$"}),
       "cvss_4_0": {"type": "object", "required": ["vector", "assumptions"], "additionalProperties": False, "properties": {
           "score": {"type": "number", "minimum": 0, "maximum": 10}, "vector": {"type": "string", "pattern": "^CVSS:4\\.0/"}, "assumptions": str_}},
       "attack_scenario": {"type": "string"},
       "cia_impact": {"type": "object", "additionalProperties": False, "properties": {"confidentiality": {"type": "string"}, "integrity": {"type": "string"}, "availability": {"type": "string"}}}}},
   "ux": {"type": "object", "additionalProperties": False, "properties": {
       "module_screen": {"type": "string"}, "component": {"type": "string"}, "current_behavior": {"type": "string"},
       "user_impact": {"type": "string"}, "expected_benefit": {"type": "string"}, "acceptance_criteria": arr({"type": "string"})}},
   "review_validation": {"type": "object", "required": ["original_finding_id", "validation_status"], "additionalProperties": False, "properties": {
       "original_finding_id": str_, "validation_status": ref("validation_status"), "reported_severity": {"type": "string"},
       "answers": {"type": "object", "additionalProperties": False, "description": "The eight AI-VERIFY-002 answers (D-49 A7)",
                   "properties": {k: {"type": "string"} for k in ("exists", "description_accurate", "root_cause", "actual_impact", "reproducible", "existing_fix", "related_problems", "evidence")}},
       "corrections": arr({"type": "string", "minLength": 1}), "validator": {"type": "string", "minLength": 1},
       "unverifiable_part": {"type": "string", "description": "For PARTIALLY_CONFIRMED: the part that could not be verified, for example hosted settings"}}},
   "dead_code": {"type": "object", "required": ["disposition", "disposition_confidence"], "additionalProperties": False, "properties": {
       "intended_purpose": {"type": "string"}, "current_usage": {"type": "string"}, "missing_connection": {"type": "string"},
       "disposition": ref("disposition"), "disposition_confidence": ref("disposition_confidence")}}},
  ["id", "title", "description", "domain", "severity", "confidence", "evidence", "impact", "remediation", "verification_method"],
  {"allOf": [
      when("confidence", {"const": "CONFIRMED"}, need_ev),
      {"if": {"anyOf": [{"not": {"required": ["task_ids"]}}, {"properties": {"task_ids": {"maxItems": 0}}}]}, "then": {"required": ["disposition_note"]}}]})

# K091 task
S("task.schema.json", "K091", "Task",
  "Implementation/remediation task. Decisions D-01b, D-03, D-05, D-11, D-16, D-22, D-23.",
  ["D01 §5E", "D02 §5", "D03 §9", "D04 §7", "D05 §14", "D06 §11", "D08 §5", "D09 §10", "D11 §12", "D13 §7"],
  {"id": {"type": "string", "pattern": "^TASK-[A-Za-z0-9-]+$"},
   "title": str_, "objective": str_, "description": str_,
   "type": ref("task_type"), "domain": ref("domain"),
   "priority": ref("priority"), "priority_rationale": {"type": "string", "description": "Factors, expected benefit and cost implications (D02 §4, D11 §12, D13 §8)."},
   "complexity": ref("complexity"), "effort": ref("effort"),
   "work_status": ref("work_status"), "blocker": {"type": "string"}, "justification": {"type": "string"},
   "evidence_level": ref("evidence_level"),
   "requirement_ids": ids("REQ"), "finding_ids": ids("FND"), "milestone_id": {"type": "string"},
   "depends_on": ids("TASK"), "affected_files": arr({"type": "string"}),
   "root_cause": {"type": "string"}, "proposed_solution": str_, "deliverables": arr({"type": "string"}),
   "acceptance_criteria": arr(str_, 1), "tests": arr(str_), "validation_command": {"type": "string"},
   "risks": arr({"type": "string"}), "regression_risk": {"type": "string"},
   "owner": {"type": "string", "description": "Role or agent"},
   "author": {"type": "string"}, "reviewer": {"type": "string"}, "accepted_by": {"type": "string"},
   "dod": arr(dod_item), "owner_ref": owner_ref,
   "authors": ident_list, "reviewers": ident_list,
   "review_outcome": {"enum": ["APPROVE", "CHANGES_REQUESTED"]}, "verification_outcome": {"enum": ["VERIFIED", "BLOCKED", "CHANGES_REQUESTED"]},
   "approval_id": {"type": "string", "pattern": "^APR-[A-Za-z0-9-]+$"},
   "design_approval_id": {"type": "string", "pattern": "^APR-[A-Za-z0-9-]+$", "description": "The approval of the design set this task builds on (GOV-AUTH-012, D-64)"},
   "waiver_ids": ids("WVR"),
   "deletions": arr({"type": "object", "required": ["kind", "ref"], "additionalProperties": False, "properties": {
       "kind": {"enum": ["file", "function", "endpoint", "db_object", "permission", "config", "dependency", "other"]}, "ref": str_}}),
   "evidence": ev},
  ["id", "title", "objective", "type", "priority", "complexity", "effort", "work_status", "proposed_solution", "acceptance_criteria", "affected_files"],
  {"allOf": [
      when("type", {"enum": ["BUGFIX", "SECURITY_FIX"]}, {"anyOf": [{"properties": {"tests": {"minItems": 1}}, "required": ["tests"]}, {"properties": {"waiver_ids": {"minItems": 1}}, "required": ["waiver_ids"]}]}),
      when("type", {"const": "REMOVAL"}, {"required": ["deletions"], "properties": {"deletions": {"minItems": 1}}}),
      when("work_status", {"const": "BLOCKED"}, {"required": ["blocker"]}),
      when("work_status", {"const": "NOT_APPLICABLE"}, {"required": ["justification"]}),
      {"if": {"properties": {"work_status": {"enum": ["IN_PROGRESS", "IN_REVIEW", "IMPLEMENTED_UNVERIFIED", "VERIFIED", "DONE"]}, "type": {"not": {"const": "AUDIT"}}}, "required": ["work_status", "type"]},
       "then": {"required": ["approval_id"]}},
      when("work_status", {"enum": ["VERIFIED", "DONE"]}, {"required": ["evidence", "evidence_level"], "properties": {"evidence": {"minItems": 1, "contains": {"$ref": C + "verification_evidence"}}, "evidence_level": {"enum": VERIFIED_LEVELS}}}),
      {"if": {"properties": {"work_status": {"enum": ["VERIFIED", "DONE"]}, "type": {"not": {"enum": ["AUDIT", "DOCS"]}}}, "required": ["work_status", "type"]},
       "then": {"required": ["reviewer", "author"]}},
      when("work_status", {"const": "DONE"}, {"required": ["accepted_by"]}),
      when("evidence_level", {"enum": VERIFIED_LEVELS}, need_ev),
      when("evidence_level", {"const": "VERIFIED_PRODUCTION"}, need_prod_ev),
      {"anyOf": [{"properties": {"requirement_ids": {"minItems": 1}}, "required": ["requirement_ids"]}, {"properties": {"finding_ids": {"minItems": 1}}, "required": ["finding_ids"]}]}]})

# K092 test case
S("test-case.schema.json", "K092", "Test case",
  "Functional / security / permission test case (D07 §3 fields).",
  ["D07 §3", "D07 §5", "D07 §6"],
  {"id": {"type": "string", "pattern": "^TC-[A-Za-z0-9-]+$"},
   "requirement_ids": ids("REQ"), "acceptance_criterion_ids": ids("AC"), "finding_ids": ids("FND"), "owner_ref": owner_ref,
   "scenario": str_, "preconditions": arr({"type": "string"}), "test_data": {"type": "string"},
   "steps": arr(str_, 1), "expected_result": str_,
   "priority": ref("priority"), "type": ref("test_type"), "automation": ref("automation_status"),
   "level": {"enum": ["unit", "integration", "api", "component", "functional", "e2e", "regression", "security", "authorization", "database", "smoke", "performance", "accessibility", "non_functional"]},
   "role": {"type": "string", "description": "User role exercised (permission matrix)"},
   "security": {"type": "object", "additionalProperties": False, "properties": {"attack_scenario": {"type": "string"}, "execution_method": {"type": "string"}, "expected_secure_behavior": {"type": "string"}, "severity": ref("severity"), "evidence_required": {"type": "string"}, "rule_ids": arr(ref("rule_id"))}},
   "result": ref("test_result"), "run_id": {"type": "string", "pattern": "^RUN-[A-Za-z0-9-]+$"}, "blocker": {"type": "string"}, "evidence": ev},
  ["id", "scenario", "steps", "expected_result", "priority", "type", "automation", "result"],
  {"allOf": [when("result", {"enum": ["PASSED", "FAILED", "INCONCLUSIVE"]}, {"required": ["evidence"], "properties": {"evidence": {"minItems": 1}},
                  "anyOf": [{"required": ["run_id"]}, {"properties": {"evidence": {"contains": {"required": ["kind"], "properties": {"kind": {"enum": ["test_run", "command_output"]}}}}}}]}),
             when("result", {"const": "BLOCKED"}, {"required": ["blocker"]}),
             {"anyOf": [{"properties": {"requirement_ids": {"minItems": 1}}, "required": ["requirement_ids"]}, {"properties": {"acceptance_criterion_ids": {"minItems": 1}}, "required": ["acceptance_criterion_ids"]}, {"properties": {"finding_ids": {"minItems": 1}}, "required": ["finding_ids"]}]}]})

# K093 requirement
flow_step = {"type": "object", "additionalProperties": False, "required": ["step"],
             "description": "One step of a use-case flow; D07 §4: expected outcomes at every important step",
             "properties": {"step": str_, "expected_outcome": {"type": "string", "minLength": 1}}}
S("requirement.schema.json", "K093", "Requirement",
  "Requirement record (union of D02 §2 and D07 §2), with optional use-case fields (D07 §4, D08 §3 A06; REQ-ENG-009). Priority per D-01c.",
  ["D02 §2", "D07 §2", "D07 §4", "D08 §3 A06"],
  {"id": {"type": "string", "pattern": "^REQ-[A-Za-z0-9-]+$"},
   "source_ref": {"type": "string", "description": "Original requirement ID and document (GOV-TRC-004)"},
   "name": str_, "description": str_, "business_objective": {"type": "string"},
   "kind": {"enum": ["functional", "non_functional", "security", "privacy", "accessibility", "operational", "constraint"]},
   "module": {"type": "string"}, "roles": arr({"type": "string"}),
   "expected_behavior": {"type": "string"}, "preconditions": arr({"type": "string"}),
   "acceptance_criteria": arr({"type": "object", "required": ["id", "text"], "additionalProperties": False,
                               "properties": {"id": {"type": "string", "pattern": "^AC-[A-Za-z0-9-]+$"}, "text": str_,
                                              "status": {"enum": ["proposed", "approved"], "description": "REQ-AC-005: proposed until a human approves"},
                                              "approved_by": {"type": "string", "minLength": 1}},
                               "allOf": [{"if": {"properties": {"status": {"const": "approved"}}, "required": ["status"]}, "then": {"required": ["approved_by"]}}]}),
   "security_implications": {"type": "string"}, "testing_requirements": {"type": "string"}, "evidence_required": {"type": "string"},
   "priority": ref("priority"), "work_status": ref("work_status"), "evidence_level": ref("evidence_level"), "evidence": ev,
   "justification": {"type": "string"}, "accepted_by": {"type": "string"},
   "dependencies": arr({"type": "string"}), "technical_considerations": {"type": "string"},
   "effort": ref("effort"), "outstanding_questions": arr({"type": "string"}),
   "quality_issues": arr({"enum": ["missing", "ambiguous", "duplicate", "conflicting", "insufficient_detail", "external_dependency", "infeasible_or_risky"]}),
   "test_case_ids": ids("TC"), "blocker": {"type": "string"},
   "change_history": arr({"type": "object", "required": ["date", "change", "reason", "approved_by"], "additionalProperties": False,
                          "description": "REQ-ENG-008: changes after acceptance",
                          "properties": {"date": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"}, "change": str_, "reason": str_,
                                         "approved_by": {"type": "string", "minLength": 1}}}),
   "goal": {"type": "string", "minLength": 1,
            "description": "Use case (REQ-ENG-009): what the user role wants to achieve. The roles are in `roles`; the business reason is in `business_objective`"},
   "main_flow": {**arr(flow_step, 1),
                 "description": "Use case (REQ-ENG-009): the normal steps from start to end (D07 §4)"},
   "alternate_flows": {**arr({"type": "object", "additionalProperties": False, "required": ["condition", "steps"],
                              "properties": {"condition": str_, "steps": arr(flow_step, 1)}}),
                       "description": "Use case (REQ-ENG-009): other paths, including error and recovery (D07 §4); each starts from a condition"},
   "abuse_cases": {**arr(str_),
                   "description": "Use case (REQ-ENG-009): how the flow could be misused (D08 §3 A06); feeds SEC-TM-003, SEC-BIZ-001 and REQ-AC-006"},
   "asvs_5_0": {"type": "array", "uniqueItems": True, "minItems": 0,
                "description": "SEC-TM-010: ASVS 5.0.0 requirement IDs this requirement implements, in the official v<version>-<chapter>.<section>.<requirement> form (K110)",
                "items": {"type": "string", "pattern": "^v5\\.0\\.0-([1-9]|1[0-7])\\.[0-9]+\\.[0-9]+$"}},
   "journey_refs": {**arr(str_),
                    "description": "Use case (REQ-ENG-009): IDs of journeys in the project's journey catalogue that cover this flow (QA-JRN-001)"}},
  ["id", "name", "description", "priority", "work_status"],
  {"dependentRequired": {"alternate_flows": ["main_flow"]},
   "allOf": [{"anyOf": [{"properties": {"test_case_ids": {"minItems": 1}}, "required": ["test_case_ids"]}, {"required": ["blocker"]}]},
             when("evidence_level", {"enum": VERIFIED_LEVELS}, need_ev),
             when("evidence_level", {"const": "VERIFIED_PRODUCTION"}, need_prod_ev),
             when("work_status", {"const": "NOT_APPLICABLE"}, {"required": ["justification"]}),
             when("work_status", {"const": "DONE"}, {"required": ["accepted_by"]})]})

# K094 trace link
S("trace-link.schema.json", "K094", "Trace link",
  "Typed edge of the traceability graph (K016).", ["D04 §8", "D05 §9", "D06 §7", "D07 §2", "D10 §11", "D02 §10"],
  {"from": str_, "to": str_, "type": ref("trace_link_type"), "note": {"type": "string"}},
  ["from", "to", "type"])

# K095 control assessment
row = {"type": "object", "additionalProperties": False,
       "required": ["n", "rule_id", "control", "verdict", "evidence_level", "evidence", "description"],
       "properties": {"n": {"type": "integer", "minimum": 1}, "rule_id": ref("rule_id"), "control": str_,
                      "applicability": ref("applicability"), "verdict": ref("verdict"), "evidence_level": ref("evidence_level"),
                      "evidence": ev, "description": str_, "justification": {"type": "string"},
                      "security": {"type": "boolean", "description": "True for security controls (D06 §14)."},
                      "severity": ref("severity"), "remediation_status": ref("work_status"),
                      "standard_refs": arr({"type": "string"})},
       "allOf": [
           when("verdict", {"const": "PASS"}, {"properties": {"evidence_level": {"enum": PASS_LEVELS}, "evidence": {"minItems": 1, "contains": {"$ref": C + "verification_evidence"}}}}),
           when("evidence_level", {"enum": VERIFIED_LEVELS}, {"properties": {"evidence": {"minItems": 1}}}),
           when("evidence_level", {"const": "VERIFIED_PRODUCTION"}, {"properties": {"evidence": {"minItems": 1, "contains": {"$ref": C + "production_evidence"}}}}),
           when("verdict", {"const": "NOT_APPLICABLE"}, {"required": ["justification"], "properties": {"justification": {"minLength": 1}}}),
           when("security", {"const": True}, {"required": ["severity", "remediation_status"]})]}
S("control-assessment.schema.json", "K095", "Control assessment",
  "Control-assessment table, 7 columns: # | Rule ID | Control | Verdict | Evidence level | Evidence | Description (D-04). PASS per D-23.",
  ["D06 §14", "D08 §7", "D12 §6", "decision-log D-04 D-23"],
  {"assessment_id": str_, "scope": str_, "assessed_at": {"type": "string", "format": "date-time"}, "rows": arr(row, 1)},
  ["assessment_id", "scope", "rows"])

# K096 skill
S("skill.schema.json", "K096", "Skill / playbook definition",
  "15-field skill schema: union of D05 §10 and D10 §10 plus inputs, outputs, depends_on (D-07). outputs lists schema files and/or report-template references (report-templates.md#Tn).",
  ["D05 §10", "D10 §10"],
  {"id": str_, "name": str_,
   "purpose": str_, "when_to_use": str_, "modes": arr(ref("mode"), 1),
   "required_context": arr(ref("kb_id"), 1), "inspection_procedure": arr(str_, 1),
   "required_evidence": arr(str_), "applicable_standards": arr(ref("rule_id")),
   "allowed_actions": arr(str_, 1), "prohibited_actions": arr(str_, 1),
   "execution_steps": arr(str_, 1), "validation_requirements": arr(str_, 1),
   "expected_report_format": str_, "acceptance_criteria": arr(str_, 1),
   "inputs": arr({"type": "object", "required": ["name", "description"], "additionalProperties": False, "properties": {"name": str_, "description": str_, "required": {"type": "boolean"}}}),
   "outputs": arr({"type": "string", "pattern": "^([a-z0-9-]+\\.schema\\.json|report-templates\\.md#T[0-9]+)$"}),
   "depends_on": arr(ref("kb_id"))},
  ["id", "name", "purpose", "when_to_use", "modes", "required_context", "inspection_procedure", "required_evidence", "applicable_standards",
   "allowed_actions", "prohibited_actions", "execution_steps", "validation_requirements", "expected_report_format", "acceptance_criteria", "inputs", "outputs", "depends_on"])

# K097 KB doc + rule
S("kb-document-and-rule.schema.json", "K097", "KB document front-matter and rule",
  "Structure of KB Markdown front-matter and of each rule (kb-conventions.md). kb_check.py parses Markdown into this shape.",
  ["knowledge-architecture.md §3", "D05 §4 (standard schema)"],
  {"front_matter": {"type": "object", "additionalProperties": False,
      "required": ["id", "title", "layer", "domains", "scope", "modes", "status", "version", "owner", "last_reviewed", "depends_on", "related", "sources", "supersedes"],
      "properties": {"id": ref("kb_id"), "title": str_, "layer": ref("layer"), "domains": arr(ref("domain"), 1), "scope": ref("scope"),
                     "modes": arr(ref("mode"), 1), "status": ref("doc_status"), "version": {"type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$"},
                     "owner": str_, "last_reviewed": {"type": "string", "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"},
                     "depends_on": arr(ref("kb_id")), "related": arr(ref("kb_id")), "sources": arr(str_), "supersedes": arr(ref("kb_id"))}},
   "rules": arr({"type": "object", "additionalProperties": False,
      "required": ["id", "level", "statement", "concepts", "sources", "origin", "status", "verification", "enforceability", "checks"],
      "properties": {"id": ref("rule_id"), "level": {"enum": ["MUST", "SHOULD", "MAY"]}, "statement": str_,
                     "concepts": arr({"type": "string", "pattern": "^C[0-9]{3}$"}), "sources": arr(str_, 1),
                     "origin": ref("rule_origin"), "status": ref("rule_status"), "verification": str_,
                     "enforceability": ref("enforceability"), "checks": arr({"type": "string", "pattern": "^CHK-[A-Z0-9-]+$"}),
                     "note": {"type": "string"}}})},
  ["front_matter", "rules"])
print("ok")
