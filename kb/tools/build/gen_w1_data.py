"""One-time generator for W1 data files: catalog.json, vocabularies.json, common.defs.schema.json.
After generation these files are canonical and hand-maintained; kb_check.py verifies consistency."""
import json, os, sys; sys.exit("Frozen (D-NEXT): kb/ is the source of truth. See kb/tools/build/README.md.")
kb = sys.argv[1]

L = {0:'meta',1:'governance',2:'lifecycle',3:'standard',4:'profile',5:'playbook',6:'schema',7:'check',8:'reference'}
cat = [
 ("K000",0,"00-meta/README.md","KB index","written"),
 ("K001",0,"00-meta/kb-conventions.md","KB authoring conventions","written"),
 ("K010",1,"01-governance/operating-principles.md","Operating principles","written"),
 ("K011",1,"01-governance/authority-and-approval-gates.md","Authority and approval gates","written"),
 ("K012",1,"01-governance/evidence-and-verification-model.md","Evidence and verification model","written"),
 ("K013",1,"01-governance/classification-vocabularies.md","Classification vocabularies","written"),
 ("K014",1,"01-governance/definition-of-done.md","Definition of Done","written"),
 ("K015",1,"01-governance/exceptions-and-waivers.md","Exceptions and waivers","written"),
 ("K016",1,"01-governance/traceability-model.md","Traceability model","written"),
 ("K017",1,"01-governance/ssot-registry.md","SSOT registry","written"),
 ("K020",2,"02-lifecycle/requirements-engineering.md","Requirements engineering","written"),
 ("K021",2,"02-lifecycle/acceptance-criteria-and-edge-cases.md","Acceptance criteria and edge cases","written"),
 ("K022",2,"02-lifecycle/planning-and-work-breakdown.md","Planning and work breakdown","written"),
 ("K023",2,"02-lifecycle/architecture-decision-records.md","Architecture decision records","written"),
 ("K024",2,"02-lifecycle/code-review.md","Code review","written"),
 ("K025",2,"02-lifecycle/independent-verification.md","Independent verification","planned"),
 ("K026",2,"02-lifecycle/release-deployment-and-rollback.md","Release, deployment and rollback","written"),
 ("K027",2,"02-lifecycle/incident-response.md","Incident response","written"),
 ("K030",3,"03-standards/architecture-and-system-design.md","Architecture and system design","written"),
 ("K031",3,"03-standards/code-quality-and-maintainability.md","Code quality and maintainability","written"),
 ("K032",3,"03-standards/security/security-baseline.md","Security baseline","planned"),
 ("K033",3,"03-standards/security/authentication-and-sessions.md","Authentication and sessions","planned"),
 ("K034",3,"03-standards/security/authorization-and-access-control.md","Authorization and access control","planned"),
 ("K035",3,"03-standards/security/input-handling-and-injection.md","Input handling and injection","planned"),
 ("K036",3,"03-standards/security/secrets-cryptography-and-environments.md","Secrets, cryptography and environments","planned"),
 ("K037",3,"03-standards/security/supply-chain-security.md","Supply-chain security","planned"),
 ("K038",3,"03-standards/security/logging-errors-and-abuse-resistance.md","Logging, errors and abuse resistance","planned"),
 ("K039",3,"03-standards/security/threat-modeling.md","Threat modeling","written"),
 ("K040",3,"03-standards/api-engineering.md","API engineering","written"),
 ("K041",3,"03-standards/database-engineering.md","Database engineering","written"),
 ("K042",3,"03-standards/frontend-engineering.md","Frontend engineering","written"),
 ("K043",3,"03-standards/ux-ui-and-design-system.md","UX/UI and design system","written"),
 ("K044",3,"03-standards/accessibility.md","Accessibility","written"),
 ("K045",3,"03-standards/testing-and-quality-assurance.md","Testing and QA","planned"),
 ("K046",3,"03-standards/performance-and-scalability.md","Performance and scalability","written"),
 ("K047",3,"03-standards/observability-and-monitoring.md","Observability and monitoring","written"),
 ("K048",3,"03-standards/ci-cd-and-automation.md","CI/CD and automation","written"),
 ("K049",3,"03-standards/environments-and-infrastructure.md","Environments and infrastructure","written"),
 ("K050",3,"03-standards/privacy-and-data-protection.md","Privacy and data protection","written"),
 ("K051",3,"03-standards/documentation.md","Documentation","written"),
 ("K052",3,"03-standards/cost-and-provider-management.md","Cost and provider management","written"),
 ("K053",3,"03-standards/ai-agent-conduct-and-orchestration.md","AI agent conduct and orchestration","written"),
 ("K054",3,"03-standards/ai-llm-and-agent-security.md","AI/LLM and agent security","written"),
 ("K055",3,"03-standards/backend-engineering.md","Backend engineering","written"),
 ("K060",4,"04-profiles/supabase-postgresql.md","Supabase/PostgreSQL profile","written"),
 ("K061",4,"04-profiles/_profile-template.md","Profile template","written"),
 ("K062",4,"04-profiles/github-actions.md","GitHub Actions profile","planned"),
 ("K063",4,"04-profiles/php-composer.md","PHP / Composer profile","written"),
 ("K064",4,"04-profiles/vercel.md","Vercel profile","written"),
 ("K065",4,"04-profiles/nextjs.md","Next.js profile","written"),
 ("K070",5,"05-playbooks/project-discovery.md","Project discovery","planned"),
 ("K071",5,"05-playbooks/engineering-audit.md","Engineering audit","planned"),
 ("K072",5,"05-playbooks/security-audit-owasp-standards.md","Security audit (OWASP standards)","planned"),
 ("K073",5,"05-playbooks/security-testing-wstg.md","Security testing (WSTG)","planned"),
 ("K074",5,"05-playbooks/dead-code-and-wiring-audit.md","Dead code and wiring audit","planned"),
 ("K075",5,"05-playbooks/review-validation.md","Review validation","planned"),
 ("K076",5,"05-playbooks/requirements-to-qa-plan.md","Requirements to QA plan","planned"),
 ("K077",5,"05-playbooks/project-planning.md","Project planning","planned"),
 ("K078",5,"05-playbooks/architecture-blueprint.md","Architecture blueprint","planned"),
 ("K079",5,"05-playbooks/ux-audit.md","UX audit","planned"),
 ("K080",5,"05-playbooks/framework-bootstrap.md","Framework bootstrap","planned"),
 ("K081",5,"05-playbooks/_playbook-skeleton.md","Playbook skeleton","planned"),
 ("K082",5,"05-playbooks/implementation-and-verification.md","Implementation and verification","planned"),
 ("K083",5,"05-playbooks/system-design.md","System design","planned"),
 ("K087",6,"06-schemas/dependency-record.schema.json","Dependency record schema","written"),
 ("K088",6,"06-schemas/approval.schema.json","Approval schema","written"),
 ("K089",6,"06-schemas/waiver.schema.json","Waiver schema","written"),
 ("K090",6,"06-schemas/finding.schema.json","Finding schema","written"),
 ("K091",6,"06-schemas/task.schema.json","Task schema","written"),
 ("K092",6,"06-schemas/test-case.schema.json","Test-case schema","written"),
 ("K093",6,"06-schemas/requirement.schema.json","Requirement schema","written"),
 ("K094",6,"06-schemas/trace-link.schema.json","Trace-link schema","written"),
 ("K095",6,"06-schemas/control-assessment.schema.json","Control-assessment schema","written"),
 ("K096",6,"06-schemas/skill.schema.json","Skill schema","written"),
 ("K097",6,"06-schemas/kb-document-and-rule.schema.json","KB document and rule schema","written"),
 ("K098",6,"06-schemas/adr.template.md","ADR template","written"),
 ("K099",6,"06-schemas/report-templates.md","Report templates","written"),
 ("K100",7,"07-checks/check-catalog.md","Check catalog","written"),
 ("K110",8,"08-references/external-standards-map.md","External standards map","planned"),
 ("K111",8,"08-references/tooling-catalog.md","Tooling catalog","written"),
]
catalog = {"schema_version":1,"description":"Machine-readable catalog of all canonical KB artifacts (knowledge-architecture.md + decision-log.md). Status: written | planned | planned-gap | deferred.",
  "layers":{str(k):v for k,v in L.items()},
  "documents":[{"id":i,"layer":L[l],"layer_order":l,"path":p,"title":t,"status":s} for i,l,p,t,s in cat]}
assert len(cat)==80  # K083 added (D-64); K065 added (D-66)
os.makedirs(os.path.join(kb,'00-meta'),exist_ok=True)
json.dump(catalog,open(os.path.join(kb,'00-meta','catalog.json'),'w',encoding='utf-8',newline='\n'),indent=2,ensure_ascii=False)

def E(values, **kw):
    d={"values":values}; d.update(kw); return d
V = {
 "severity": E(["Critical","High","Medium","Low","Informational"], applies_to="finding", decision="D-01a"),
 "priority": E(["P0","P1","P2","P3"], applies_to="task, requirement", decision="D-01b, D-01c"),
 "adr_status": E(["PROPOSED","ACCEPTED","REJECTED","SUPERSEDED","DEPRECATED"], applies_to="ADR", decision="ARC-ADR-003; W7 (D-40)"),
 "verdict": E(["PASS","FAIL","PARTIAL","NOT_VERIFIED","UNVERIFIABLE","NOT_APPLICABLE"], applies_to="control assessment", decision="D-02a, D-02c"),
 "evidence_level": E(["DOCUMENTED","CONFIGURED","IMPLEMENTED_IN_CODE","VERIFIED_LOCAL","VERIFIED_TEST","VERIFIED_STAGING","VERIFIED_PRODUCTION"], ordered=True, applies_to="control, requirement, feature", decision="D-02d"),
 "confidence": E(["CONFIRMED","LIKELY","UNVERIFIED","INCONCLUSIVE"], applies_to="finding", decision="D-02a, D-02b"),
 "work_status": E(["NOT_STARTED","READY","IN_PROGRESS","IN_REVIEW","IMPLEMENTED_UNVERIFIED","VERIFIED","DONE","BLOCKED","NOT_APPLICABLE"], applies_to="task, requirement", decision="D-03b"),
 "test_result": E(["NOT_RUN","PASSED","FAILED","BLOCKED","INCONCLUSIVE"], applies_to="test case run", decision="D-03a"),
 "complexity": E(["LOW","MEDIUM","HIGH"], applies_to="task", decision="D-05"),
 "effort": E(["S","M","L","XL"], applies_to="task", decision="D-05"),
 "applicability": E(["MANDATORY","RECOMMENDED","OPTIONAL","NOT_APPLICABLE"], applies_to="control", source="D05 §13"),
 "test_type": E(["POSITIVE","NEGATIVE","EDGE_CASE"], applies_to="test case", source="D07 §3"),
 "automation_status": E(["MANUAL","AUTOMATED","CANDIDATE"], applies_to="test case", source="D07 §3"),
 "validation_status": E(["CONFIRMED","PARTIALLY_CONFIRMED","FALSE_POSITIVE","ALREADY_FIXED","UNVERIFIABLE","OUT_OF_SCOPE"], applies_to="external finding (review validation)", source="D04 §3"),
 "disposition": E(["CONNECTED","MISSING_UI","MISSING_CALLER","MISSING_WORKER","INCOMPLETE","MANUAL","DUPLICATE","OBSOLETE","DEAD","UNCLEAR"], applies_to="dead-code finding", source="D01 §4"),
 "disposition_confidence": E(["HIGH","MEDIUM","LOW"], applies_to="dead-code finding", source="D01 §4"),
 "provenance": E(["CONFIRMED","INFERRED","PROPOSED","UNKNOWN"], applies_to="architecture fact", source="D11 §1"),
 "control_claim_status": E(["CONFIRMED","PARTIALLY_CONFIRMED","NOT_CONFIRMED","NOT_TESTED","NOT_APPLICABLE"], applies_to="documented security control", source="D09 §6"),
 "task_type": E(["FEATURE","BUGFIX","SECURITY_FIX","REFACTOR","REMOVAL","DOCS","AUDIT","CHORE"], applies_to="task", origin="new (W1), pending approval", note="Required by task.schema.json so D-16, D-11 and D-22 can be enforced; the values themselves still need human approval."),
 "mode": E(["greenfield","brownfield-feature","brownfield-audit"], applies_to="playbook, KB document", decision="D-12"),
 "normativity": E(["MUST","SHOULD","MAY","INFO"], applies_to="content labelling", source="taxonomy.md dim. 3 (RFC 2119)", note="Rules use MUST, SHOULD or MAY only. INFO labels non-normative example content in documents and is never a rule level (K001 §4)."),
 "enforceability": E(["E-DET","E-TOOL","E-STRUCT","E-JUDG"], applies_to="rule", source="taxonomy.md dim. 7"),
 "layer": E(list(L.values()), applies_to="KB document", source="knowledge-architecture.md §1.2"),
 "doc_status": E(["draft","approved","gap","deprecated"], applies_to="KB document", source="knowledge-architecture.md §3.1"),
 "scope": E(["universal","tech","template"], applies_to="KB document", source="taxonomy.md dim. 4"),
 "rule_status": E(["draft","approved","deprecated"], applies_to="rule"),
 "rule_origin": E(["source","decision","new"], applies_to="rule", note="source = stated in corpus; decision = decision-log entry; new = not in corpus, needs approver"),
 "trace_link_type": E(["SATISFIES","IMPLEMENTS","VERIFIES","EVIDENCES","ADDRESSES","DEPENDS_ON","BLOCKS","DERIVED_FROM","SUPERSEDES","PART_OF","RELEASED_IN"], applies_to="trace link", source="K016"),
 "domain": E(["GOV","REQ","ARC","SEC","BE","FE","API","DB","UX","QA","CICD","INF","REL","PERF","OBS","DOC","AI","PRIV","PLAN","CQ"], applies_to="finding, task, KB document", source="taxonomy.md dim. 1", note="Sub-domain codes (e.g. SEC-AUTHZ) are allowed as '<DOMAIN>-<SUB>'."),
}
synonyms = {
 "verdict": {"UNVERIFIED":"NOT_VERIFIED","NOT VERIFIED":"NOT_VERIFIED","NOT TESTED":"NOT_VERIFIED","N/A":"NOT_APPLICABLE","NOT APPLICABLE":"NOT_APPLICABLE","INCONCLUSIVE (D09 test result)":"NOT_VERIFIED on control rows; confidence=INCONCLUSIVE applies to findings only","UNVERIFIABLE (D04)":"UNVERIFIABLE","PARTIALLY CONFIRMED (D12)":"PARTIAL","FAILED (D12)":"FAIL","CONFIRMED (D12, about a control)":"PASS, with evidence_level set from the verification environment (D-23)","CONFIRMED (D09 §6 documented control)":"control_claim_status=CONFIRMED"},
 "confidence": {"Confirmed":"CONFIRMED","Likely":"LIKELY","Unverified":"UNVERIFIED","Potential (D09)":"LIKELY","Inconclusive (D09)":"INCONCLUSIVE"},
 "evidence_level": {"IMPLEMENTED IN CODE (D12)":"IMPLEMENTED_IN_CODE","CONFIGURED (D12)":"CONFIGURED","DOCUMENTED (D12)":"DOCUMENTED","Tested locally":"VERIFIED_LOCAL","Tested in staging":"VERIFIED_STAGING","Production verified":"VERIFIED_PRODUCTION"},
 "priority": {"Critical (requirement, D07)":"P0","High (requirement, D07)":"P1","Medium (requirement, D07)":"P2","Low (requirement, D07)":"P3","Critical (D13 §7 priority)":"P0","High (D13 §7 priority)":"P1","Medium (D13 §7 priority)":"P2","Low (D13 §7 priority)":"P3","P1 now / P2 next / P3 later (project scales without P0)":"map per project and record the mapping once in its owner artifact; P0 stays reserved for K013's definition (D-47)"},
 "severity": {"Critical/High/Medium/Low (D06 §11 'priority')":"same severity value","Info (project registers)":"Informational (D-47)"},
 "work_status": {"Not Started":"NOT_STARTED","In Progress":"IN_PROGRESS","Implemented — Unverified":"IMPLEMENTED_UNVERIFIED","Implemented, unverified":"IMPLEMENTED_UNVERIFIED","Implemented (D10)":"IN_PROGRESS or IN_REVIEW (D10 'Implemented' does not imply review passed)","Tested locally":"evidence_level=VERIFIED_LOCAL; work_status follows review and acceptance criteria (VERIFIED only after IN_REVIEW passed and AC met)","Tested in staging":"evidence_level=VERIFIED_STAGING; work_status as for 'Tested locally'","Production verified":"evidence_level=VERIFIED_PRODUCTION (evidence per GOV-AUTH-009); work_status as for 'Tested locally'","In review":"IN_REVIEW","Partially implemented (D05, D12)":"IN_PROGRESS for tasks; the PARTIAL verdict for controls (D-44)","Fixed (project registers)":"IMPLEMENTED_UNVERIFIED, VERIFIED or DONE, by the evidence and acceptance actually recorded (D-47)","Done":"DONE (requires accepted_by)"},
 "test_result": {"Not run":"NOT_RUN","Pass":"PASSED","Fail":"FAILED","not executed (D10)":"NOT_RUN","blocked by missing infrastructure (D10)":"BLOCKED","implemented (D10)":"not a result: the test exists; record its result separately","executed (D10)":"not a result: use PASSED / FAILED / INCONCLUSIVE"},
 "effort": {"Small":"S","Medium":"M","Large":"L","S/M/L defined in days (project registers)":"S/M/L by relative size only; drop the day values (GOV-VOC-004, D-47)"},
 "complexity": {"Low":"LOW","Medium":"MEDIUM","High":"HIGH"},
}
vocab = {"schema_version":1,"description":"Canonical closed vocabularies (K013). Single source of truth for every enum used by schemas and agent outputs. See classification-vocabularies.md for definitions.","last_reviewed":"2026-11-12","vocabularies":V,"synonyms":synonyms}
os.makedirs(os.path.join(kb,'01-governance'),exist_ok=True)
json.dump(vocab,open(os.path.join(kb,'01-governance','vocabularies.json'),'w',encoding='utf-8',newline='\n'),indent=2,ensure_ascii=False)

defs = {"$schema":"https://json-schema.org/draft/2020-12/schema","$id":"common.defs.schema.json",
  "title":"Common definitions (generated from vocabularies.json; do not hand-edit enums)",
  "$defs":{k:{"enum":v["values"]} for k,v in V.items() if k!="domain"}}
defs["$defs"]["domain"]={"type":"string","pattern":"^(GOV|REQ|ARC|SEC|BE|FE|API|DB|UX|QA|CICD|INF|REL|PERF|OBS|DOC|AI|PRIV|PLAN|CQ)(-[A-Z0-9]+)*$"}
defs["$defs"]["rule_id"]={"type":"string","pattern":"^[A-Z]+(-[A-Z0-9]+)*-[0-9]{3}$"}
defs["$defs"]["kb_id"]={"type":"string","pattern":"^K[0-9]{3}$"}
defs["$defs"]["evidence_ref"]={"type":"object","required":["kind","ref","environment"],"additionalProperties":False,
  "allOf":[{"if":{"properties":{"kind":{"const":"human_attestation"}},"required":["kind"]},"then":{"required":["attested_by","attested_at"]}}],"properties":{
  "kind":{"enum":["code","config","command_output","test_run","runtime","document","telemetry","human_attestation","screenshot","commit"]},
  "ref":{"type":"string","minLength":1,"description":"file:line, command + output artifact path, test-run ID, telemetry query ID, attestation ID, etc."},
  "environment":{"enum":["source","local","test","staging","production","documentation"]},
  "attested_by":{"type":"string","minLength":1,"description":"Identity of the authorized human (D-19)"},
  "attested_at":{"type":"string","format":"date-time"},
  "description":{"type":"string"}}}
defs["$defs"]["verification_evidence"]={"description":"Evidence kinds that count as verification (D-23)","type":"object","required":["kind"],"properties":{"kind":{"enum":["test_run","command_output","runtime","telemetry","human_attestation"]}}}
defs["$defs"]["production_evidence"]={"description":"Evidence kinds allowed for VERIFIED_PRODUCTION (D-19)","type":"object","required":["kind"],"properties":{"kind":{"enum":["telemetry","human_attestation"]}}}
defs["$defs"]["location"]={"type":"object","required":["file"],"additionalProperties":False,"properties":{
  "file":{"type":"string","minLength":1},"line_start":{"type":"integer","minimum":1},"line_end":{"type":"integer","minimum":1},"symbol":{"type":"string"}}}
os.makedirs(os.path.join(kb,'06-schemas'),exist_ok=True)
json.dump(defs,open(os.path.join(kb,'06-schemas','common.defs.schema.json'),'w',encoding='utf-8',newline='\n'),indent=2,ensure_ascii=False)
print("ok", len(V))
