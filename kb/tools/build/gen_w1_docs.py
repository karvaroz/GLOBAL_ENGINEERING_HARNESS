"""One-time generator for W1 governance Markdown documents.
Rule provenance (sources) is pulled from discovery/concept-register.csv so it matches the audit exactly."""
import csv, os, sys; sys.exit("Frozen (D-NEXT): kb/ is the source of truth. See kb/tools/build/README.md.")
root = sys.argv[1]
kb = os.path.join(root, 'kb')
reg = {r['concept_id']: r for r in csv.DictReader(open(os.path.join(root, 'discovery', 'concept-register.csv'), encoding='utf-8'))}
used_concepts = set()

def R(rid, level, statement, concepts=(), extra=(), origin='source', verification='review', enf='E-JUDG', checks=(), note=None, drop=()):
    srcs, seen = [], set()
    def add(x):
        k = x.replace(' ', '')
        if x and k not in seen and k not in {d.replace(' ', '') for d in drop}:
            seen.add(k); srcs.append(x)
    for c in concepts:
        used_concepts.add(c)
        for x in reg[c]['sources'].split(';'):
            add(x.strip())
    for e in extra:
        add(e)
    if origin == 'new' and not srcs:
        srcs = ['none (new in W1)']
    out = [f"### {rid} · {level}", "", statement.strip(), "",
           f"- **Concepts:** {', '.join(concepts) if concepts else '—'}",
           f"- **Sources:** {'; '.join(srcs) if srcs else '—'}",
           f"- **Origin:** {origin}",
           "- **Status:** draft",
           f"- **Verification:** {verification}",
           f"- **Enforceability:** {enf}",
           f"- **Checks:** {', '.join(checks) if checks else '—'}"]
    if note:
        out.append(f"- **Note:** {note}")
    return "\n".join(out) + "\n"

def FM(**kw):
    lines = ["---"]
    for k, v in kw.items():
        if isinstance(v, list):
            lines.append(f"{k}: [{', '.join(v)}]")
        else:
            lines.append(f"{k}: {v}")
    lines.append("---")
    return "\n".join(lines) + "\n"

# Files approved by a human (decision-log D-32). kb/ is now their source of truth;
# regenerating must not overwrite them. Edit them in kb/ directly.
FROZEN = {'00-meta/README.md', '01-governance/operating-principles.md', '01-governance/authority-and-approval-gates.md',
          '01-governance/evidence-and-verification-model.md', '01-governance/classification-vocabularies.md',
          '01-governance/exceptions-and-waivers.md', '01-governance/traceability-model.md', '01-governance/ssot-registry.md',
          '00-meta/kb-conventions.md',  # K001 frozen for its D-53 section (edit kb/ directly)
          '06-schemas/report-templates.md'}  # K099 frozen for its D-55 T3 verification variant

def write(rel, fm, body, rules=None):
    if rel in FROZEN and os.path.exists(os.path.join(kb, rel)):
        print(f"skip {rel}: approved, edit kb/ directly (D-32)")
        return
    p = os.path.join(kb, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    txt = fm + "\n" + body.strip() + "\n"
    if rules:
        txt += "\n## Rules\n\n" + "\n".join(rules)
    open(p, 'w', encoding='utf-8', newline='\n').write(txt)

COMMON = dict(scope='universal', modes=['greenfield', 'brownfield-feature', 'brownfield-audit'], status='draft', version='0.1.0', owner='unassigned', last_reviewed='2026-11-12')

# ---------------- K000 README ----------------
write('00-meta/README.md', FM(id='K000', title='Engineering Knowledge Base — Index', layer='meta', domains=['GOV'], **COMMON, depends_on=[], related=['K001', 'K010', 'K013'], sources=['discovery/knowledge-architecture.md'], supersedes=[]), """
# Engineering Knowledge Base

This knowledge base is the canonical, agent-agnostic source for the Global Engineering Harness. It was consolidated from 13 source prompts (D01–D13); `discovery/` holds the audit trail.

## Status

| Wave | Content | Status |
|---|---|---|
| W1 | Governance layer, vocabularies, schemas, KB checks | Written, draft. Independent-review fixes applied. |
| W2 | Security standards K032–K038, testing K045, independent verification K025, GitHub Actions profile K062, standards map K110 | Written, draft. Independent-review fixes applied. |
| W3 | Playbook skeleton K081, discovery module K070, playbooks K071–K080 | Written, draft. Independent-review fixes applied. |
| W4–W8 | Remaining standards, harness checks, pilot, archive | Planned (`discovery/consolidation-plan.md` §7) |

`00-meta/catalog.json` lists all 74 canonical artifacts with their path, layer and status (`written`, `planned`, `planned-gap`, `deferred`).

## Layers

Each layer may depend only on layers above it:

| # | Layer | Folder |
|---|---|---|
| 0 | Meta | `00-meta/` |
| 1 | Governance | `01-governance/` |
| 2 | Lifecycle | `02-lifecycle/` |
| 3 | Domain standards | `03-standards/` |
| 4 | Technology profiles | `04-profiles/` |
| 5 | Playbooks | `05-playbooks/` |
| 6 | Schemas | `06-schemas/` (may depend on 0–1 only) |
| 7 | Checks | `07-checks/` |
| 8 | References | `08-references/` |

## How agents load context

1. Always load K010 (principles), K011 (authority), K012 (evidence) and K013 (vocabularies).
2. Load the playbook for the current stage and mode, then the transitive `depends_on` closure of that playbook.
3. Validate every output against the schemas in `06-schemas/`.

## Integrity

Run the full KB checks, including schema validation against fixtures, with:

```bash
.venv/Scripts/python -I kb/tools/kb_check.py
```

`.venv` is a project-local environment. Its pinned dev-only dependencies are listed in `kb/tools/requirements-dev.txt`. The same command run with plain `python` runs every other check and reports schema validation as N/A.

## Written in W1

| ID | Document |
|---|---|
| K001 | `00-meta/kb-conventions.md` |
| K010 | `01-governance/operating-principles.md` |
| K011 | `01-governance/authority-and-approval-gates.md` |
| K012 | `01-governance/evidence-and-verification-model.md` |
| K013 | `01-governance/classification-vocabularies.md` + `vocabularies.json` |
| K015 | `01-governance/exceptions-and-waivers.md` |
| K016 | `01-governance/traceability-model.md` |
| K017 | `01-governance/ssot-registry.md` |
| K088–K097 | `06-schemas/*.schema.json` (+ `common.defs.schema.json`) |
| K099 | `06-schemas/report-templates.md` |
""")

# ---------------- K001 conventions ----------------
write('00-meta/kb-conventions.md', FM(id='K001', title='KB Authoring Conventions', layer='meta', domains=['GOV', 'DOC'], **COMMON, depends_on=[], related=['K097', 'K013'], sources=['discovery/taxonomy.md', 'discovery/knowledge-architecture.md §3'], supersedes=[]), """
# KB Authoring Conventions

These conventions apply to every file under `kb/`. The machine-checkable parts are enforced by `kb/tools/kb_check.py`.

## 1. File format

- **Markdown documents** start with a front-matter block between `---` lines.
- **Data files** are JSON:
  - `catalog.json`
  - `vocabularies.json`
  - `*.schema.json` (JSON Schema draft 2020-12)

### Deviation from `knowledge-architecture.md`

`knowledge-architecture.md` planned `vocabularies.yaml` and YAML rule blocks. W1 uses **JSON data files** and a **restricted front-matter syntax** instead. The reason is that the environment has no YAML or JSON-Schema library, and the operating principles forbid adding unjustified dependencies (GOV-PRIN-005). JSON needs no dependency, and the core KB checker uses only the Python standard library.

Schema validation against fixtures uses `jsonschema` 4.23.0, a dev-only dependency approved on 2026-11-12. It is pinned in `kb/tools/requirements-dev.txt` and installed in the project-local `.venv`.

## 2. Front-matter (restricted YAML subset)

- One `key: value` pair per line.
- Lists use the flow form, for example `[a, b]`.
- No nesting.
- No commas inside list items.

| Key | Required | Values |
|---|---|---|
| id | yes | `K###` |
| title | yes | text |
| layer | yes | `vocabularies.json` → layer |
| domains | yes | list of domain codes |
| scope | yes | `vocabularies.json` → scope |
| modes | yes | list from `vocabularies.json` → mode |
| status | yes | `vocabularies.json` → doc_status |
| version | yes | semver |
| owner | yes | role, or `unassigned` |
| last_reviewed | yes | `YYYY-MM-DD` |
| depends_on | yes | list of K-IDs, which must respect layer order |
| related | yes | list of K-IDs |
| sources | yes | list of provenance references |
| supersedes | yes | list of K-IDs |

## 3. Rule format

Every normative statement is a rule in the document's `## Rules` section, written in exactly this shape:

```
### <RULE-ID> · <MUST|SHOULD|MAY>

<statement: one or more paragraphs>

- **Concepts:** C###, ...            (discovery/concept-register.csv)
- **Sources:** D## §..; ...           (original corpus sections, or decision-log D-xx)
- **Origin:** source | decision | new
- **Status:** draft | approved | deprecated
- **Verification:** <how compliance is checked>
- **Enforceability:** E-DET | E-TOOL | E-STRUCT | E-JUDG
- **Checks:** CHK-... | —
- **Note:** optional
```

**Rule ID format:** `<DOMAIN>[-<SUB>]-<NNN>`, for example `GOV-EVID-004`. IDs are unique across the KB and are never reused.

**Origin:**
- `source`: stated in the corpus.
- `decision`: from `discovery/decision-log.md`.
- `new`: neither of the above. It must be approved by a named human before its status becomes `approved`.

## 4. Normative language

`MUST`, `SHOULD` and `MAY` follow RFC 2119.

**Grading source wording (D-30):**

| Source wording | Grade |
|---|---|
| Plain, unqualified imperative ("Do X", "Never Y") | MUST |
| "should", "prefer", "where practical", "when practical", "consider" | SHOULD |
| "may", "optional" | MAY |

**Further rules:**
- A source grade is never changed silently. Upgrading or downgrading it needs a recorded decision (consolidation rule 4).
- **Requirement vs assessment (D-25):** a rule is a requirement only where a source states it as a property or principle. Items that appear only in "Consider / Evaluate / Inspect" lists are written as "Assess …" or "Verify …" rules.
- `INFO` labels non-normative example content. It is never a rule level.

## 5. One rule, one home

A rule is stated in exactly one document. Other documents cite it by ID and do not restate its text.

## 6. Naming

- Files and folders use lower-kebab case.
- The only exception is `README.md`.
""")

# ---------------- K010 operating principles ----------------
k010_rules = [
 R('GOV-PRIN-001', 'MUST', "Inspect the actual project before making assumptions, recommendations or changes. That means the source code, configuration, schemas, infrastructure definitions, tests and documentation. Do not rely only on README files, requirements documents or earlier AI-generated reports.", ['C001'], verification='Evidence references in outputs show what was inspected (GOV-EVID-001).'),
 R('GOV-PRIN-002', 'MUST', "Never invent files, functions, endpoints, dependencies, database objects, configuration, infrastructure, requirements, business rules, user roles, vulnerabilities, security controls, prices, metrics or results. When information is missing, record it as unknown. Do not fill the gap with an assumption.", ['C002'], verification='Reviewer spot-checks referenced artifacts exist; evidence references must resolve.', enf='E-TOOL', checks=['CHK-EVIDENCE-REQUIRED']),
 R('GOV-PRIN-003', 'MUST', "Preserve existing functionality. This includes business rules, integrations, database behaviour, URLs, permissions and user workflows. When a change could affect existing functionality, stop and explain the risk before implementing it.", ['C009'], verification='Regression tests and baseline comparison per batch (GOV-PRIN-004).', enf='E-TOOL', checks=['CHK-TESTS-CRITICAL']),
 R('GOV-PRIN-004', 'MUST', "Implement changes in small, independently verifiable batches. After each batch:\n\n- run the relevant tests;\n- run linting, type checks and builds where they exist;\n- review the diff;\n- compare behaviour against the baseline;\n- update the tracking records.\n\nStart the next batch only when the current one is verified or explicitly recorded as blocked.", ['C015'], extra=['D01 §6', 'D06 §13'], verification='Task records show verification evidence per batch.', enf='E-STRUCT', checks=['CHK-DIFF-IN-SCOPE', 'CHK-TASK-COMPLETE']),
 R('GOV-PRIN-005', 'MUST', "Do not introduce dependencies, frameworks, services, infrastructure or abstractions without demonstrated need. Every new dependency must have a recorded justification.", ['C016'], verification='Dependency manifest diff + justification entry.', enf='E-STRUCT', checks=['CHK-NEW-DEP-JUSTIFIED']),
 R('GOV-PRIN-006', 'SHOULD', "Prefer free and open-source tools when they meet the requirement. The default code-quality toolchain uses free tools only.", ['C017'], extra=['decision-log D-15 (revised)'], verification='Tooling catalog (K111) records cost class per tool.'),
 R('GOV-PRIN-007', 'MUST', "Adapt standards, checks and tools to the project's actual stack and architecture. Do not impose controls that do not apply. Mark them NOT_APPLICABLE with a justification (GOV-EVID-008).", ['C018'], verification='Control assessments carry applicability.'),
 R('GOV-PRIN-008', 'MUST', "Before creating something new, search for an existing implementation, convention, tool or component and reuse it. Do not duplicate business logic.", ['C022'], extra=['D06 §12'], verification='Code review (K024).'),
 R('GOV-PRIN-009', 'MUST', "Record significant architecture and engineering decisions as decision records. The ADR format is defined in K023 and K098.", ['C023'], verification='Decision register exists; reviewers check significant changes reference a decision.', enf='E-STRUCT'),
 R('GOV-PRIN-010', 'MUST', "Never hide failures, suppress findings, weaken tests or lower thresholds to obtain a passing result. How a lawful exception is recorded is defined in GOV-EXC-002.", ['C024'], verification='Suppression diff check.', enf='E-DET', checks=['CHK-SUPPRESSION-WAIVER']),
 R('GOV-PRIN-011', 'MUST', "Design and operate systems to be secure by default and to fail securely.", ['C029'], verification='Security standards K032–K039.'),
 R('GOV-PRIN-012', 'MUST', "Never weaken authentication, authorization, privacy, data protection or any other security control for convenience, performance or simplicity.", ['C030'], verification='Code review and security review of diffs touching security controls.'),
 R('GOV-PRIN-013', 'MUST', "Do not overwrite or discard existing user changes.", ['C031'], verification='Diff review before writing.', enf='E-TOOL'),
 R('GOV-PRIN-014', 'MUST', "Respect the declared scope and exclusions of a task. If an in-scope problem depends on an excluded area, document the dependency. Do not extend the investigation into that area.", ['C032'], verification='Output scope section matches task parameters.', enf='E-STRUCT'),
 R('GOV-PRIN-015', 'MUST', "Ask only questions that cannot be answered by inspecting the project. While information is missing, keep working on whatever it does not block.", ['C027'], extra=['decision-log D-30'], origin='decision', verification='Review of question lists.'),
 R('GOV-PRIN-016', 'SHOULD', "Apply SOLID, DRY, KISS, YAGNI, separation of concerns, least privilege and defense in depth where they fit the actual stack. Do not use them to justify rewrites made for stylistic reasons.", ['C028', 'C082'], verification='Code review (K024).'),
 R('GOV-PRIN-017', 'MUST', "Never expose secrets, credentials, access tokens, private keys or personal data in reports, logs, test fixtures, generated documentation or prompts.", ['C014'], verification='Secret scanning of generated outputs.', enf='E-DET', checks=['CHK-NO-SECRETS-IN-OUTPUTS', 'CHK-SECRETS-TREE']),
 R('GOV-PRIN-018', 'MUST', "Do not exaggerate severity, invent findings to produce output, or present a personal preference as a defect.", ['C020', 'C186'], verification='Independent verification (K025).'),
 R('GOV-PRIN-019', 'MUST', "Preserve existing documentation and historical findings. Update registers in place: never delete valid information and never create duplicate entries. Ownership of each information type is defined in GOV-SSOT-001.", ['C282'], extra=['D12 §6'], verification='Register diff review: no deleted valid entries, no duplicates.', enf='E-STRUCT'),
 R('GOV-PRIN-020', 'MUST', "Report limitations explicitly. This covers missing access, unverifiable items, checks that could not be performed, and the exact command, access or evidence needed to complete them.", ['C026'], verification='Report template section "Limitations" is present and non-empty when any verdict is NOT_VERIFIED or UNVERIFIABLE.', enf='E-STRUCT'),
 R('GOV-PRIN-021', 'MUST', "Before introducing any paid service or tool, identify its cost class (free, usage-limited, paid, recurring), explain the benefit, and present the alternatives. Record paid tools and recurring costs separately from free ones.", ['C017'], extra=['D06 §8', 'D08 §8', 'D03 §1.11', 'D10 §4'], verification='Tooling and cost records (K111, K052).', enf='E-STRUCT'),
]
write('01-governance/operating-principles.md', FM(id='K010', title='Operating Principles', layer='governance', domains=['GOV'], **COMMON, depends_on=['K001'], related=['K011', 'K012', 'K017', 'K053'], sources=['C001–C032 (all 13 source documents)'], supersedes=[]), """
# Operating Principles

## Purpose

These are the universal rules for every agent and human working in the harness, in every mode and at every lifecycle stage. They consolidate the governance rules that all 13 source documents restate (`discovery/duplicate-analysis.md` RR-01 … RR-19).

## Scope

All work. Authority-related principles (read-only phases, approvals, production) live in **K011**. Evidence principles live in **K012**.

## Summary (closing principle of D12, kept verbatim)

> Understand before changing. Evidence over assumptions. Security and reliability over appearance. Preserve existing functionality. Improve incrementally. Never overstate what has been verified.
""", k010_rules)

# ---------------- K011 authority ----------------
k011_rules = [
 R('GOV-AUTH-001', 'MUST', "Discovery, audit and planning phases are **read-only**. In a read-only phase an agent may only:\n\n- read files;\n- run non-mutating commands;\n- run existing test suites and analysers that are already installed locally, writing their output only to a scratch area;\n- run dynamic tests under GOV-AUTH-003;\n- create or update **only the output files the playbook declares**, under `docs/` including `docs/registers/` (D-21).", ['C010'], extra=['decision-log D-10', 'decision-log D-21'], origin='decision', verification='Post-phase diff: only declared outputs changed.', enf='E-DET', checks=['CHK-READONLY-NO-WRITES']),
 R('GOV-AUTH-002', 'MUST', "In a read-only phase, an agent must not:\n\n- install packages or tools;\n- modify tracked files or configuration, other than the declared outputs allowed by GOV-AUTH-001;\n- alter database schemas;\n- write to any shared or production system.", ['C010'], extra=['decision-log D-10', 'D06 §15', 'D03 §7', 'D10 §18'], origin='decision', verification='Post-phase diff.', enf='E-DET', checks=['CHK-READONLY-NO-WRITES']),
 R('GOV-AUTH-003', 'MUST', "Run dynamic tests (for example DAST or request probing) only against **local or staging** environments that the user has explicitly authorized. All of the following apply:\n\n- use test accounts and synthetic data;\n- never use real customer data;\n- no uncontrolled request flooding;\n- no destructive operations;\n- run denial-of-service or load-flooding tests only with explicit authorization specific to that environment and test (D-31);\n- document the exact test conditions so the evidence is reproducible.", ['C140', 'C151'], extra=['decision-log D-10', 'decision-log D-31', 'D09 §1'], origin='decision', verification='Each dynamic test record references an environment authorization.', enf='E-STRUCT'),
 R('GOV-AUTH-004', 'MUST', "Playbooks never authorize themselves. Implementation may consume only tasks listed in an active, unexpired approval object (K088) that a human approver granted. Tasks of type AUDIT are read-only and need no approval (D-22).", ['C011', 'C025'], extra=['decision-log D-11', 'decision-log D-22'], origin='decision', verification='Every implementation change references an approval ID that covers its task ID.', enf='E-DET', checks=['CHK-APPROVAL-REF']),
 R('GOV-AUTH-005', 'MUST', "Deleting or removing existing functionality requires task-level approval that names each item: files, functions, endpoints, database objects, permissions. Approval of a broader scope does not authorize deletion.", ['C105', 'C262'], extra=['decision-log D-11', 'D06 §12'], origin='decision', verification='Removed symbols/files must appear in the approved task deletions list.', enf='E-DET', checks=['CHK-DELETION-NAMED-APPROVAL']),
 R('GOV-AUTH-006', 'MUST', "No production change and no deployment to production without explicit human authorization. CI/CD must not deploy to production automatically.", ['C012', 'C234'], drop=['D03 §1.7'], verification='CI configuration inspection.', enf='E-DET', checks=['CHK-NO-PROD-AUTODEPLOY']),
 R('GOV-AUTH-007', 'MUST', "No destructive or irreversible operation without explicit approval. This includes data deletion, destructive migrations, production writes and history rewrites.", ['C013'], verification='Approval reference on the task.', enf='E-STRUCT', checks=['CHK-APPROVAL-REF']),
 R('GOV-AUTH-008', 'MUST', "Changes to database schemas, backend contracts, permissions or business rules require explicit approval that names the change. This also applies when the change is a side effect of other work, for example UX work.", ['C188', 'C262', 'C172'], extra=['D06 §12'], verification='Approved task lists the schema/contract/permission change.', enf='E-STRUCT'),
 R('GOV-AUTH-009', 'MUST', "VERIFIED_PRODUCTION evidence may come only from read-only telemetry or health checks that the harness is explicitly authorized to query, or from attestation by an authorized human (recorded with identity and timestamp). Agents never write to, deploy to or reconfigure production in order to obtain evidence.", [], extra=['decision-log D-19', 'D10 §11', 'D12 §4'], origin='decision', verification='Evidence references of kind telemetry or human_attestation.', enf='E-DET', checks=['CHK-PROD-EVIDENCE-SOURCE']),
 R('GOV-AUTH-010', 'MUST', "Work follows staged authority. Stages are not skipped:\n\n1. discovery (read-only)\n2. design and plan\n3. human approval\n4. implementation in batches\n5. verification\n6. progressive enforcement\n7. continuous improvement", ['C025'], verification='Task work_status transitions.', enf='E-STRUCT'),
 R('GOV-AUTH-011', 'MUST', "Every code change passes the IN_REVIEW status, with a reviewer who is not its author, before it can reach VERIFIED.", [], extra=['decision-log D-03c'], origin='decision', verification='Reviewer identity differs from author identity.', enf='E-DET', checks=['CHK-REVIEWER-NOT-AUTHOR']),
]
write('01-governance/authority-and-approval-gates.md', FM(id='K011', title='Authority and Approval Gates', layer='governance', domains=['GOV'], **COMMON, depends_on=['K010', 'K013'], related=['K012', 'K015', 'K024', 'K025', 'K053'], sources=['C010–C013', 'C025', 'decision-log D-10 D-11 D-19 D-03c'], supersedes=[]), """
# Authority and Approval Gates

## Purpose

This document defines what an agent may do, in which phase, and under whose authority. It resolves conflicts CF-10, CF-11 and CF-19.

## Read-only tiers (D-10)

| Tier | Actions | Condition |
|---|---|---|
| Allowed | Read files. Run non-mutating commands. Run existing tests and already-installed analysers, with output to a scratch area only. Write only the playbook's declared outputs (D-21). | Always, in read-only phases |
| Needs environment authorization | Dynamic tests against local or staging environments. DoS or load-flooding tests need explicit authorization for that specific test (D-31). | The user has authorized that specific environment |
| Forbidden | Installing packages or tools. Modifying tracked files or configuration. Any write to shared or production systems. | Never in read-only phases |

## Approval object (D-11)

The harness owns the approval object, defined in `06-schemas/approval.schema.json` (K088). Playbooks may *request* approval but can never create one.

```json
{
  "id": "APR-001",
  "approver": "<human identity>",
  "scope": ["TASK-012", "TASK-013"],
  "granted_at": "2026-11-12T10:00:00Z",
  "expires_at": "2026-11-19T10:00:00Z",
  "conditions": "optional free text"
}
```

- `scope` is an explicit list of task IDs. Wildcards are not allowed.
- An expired approval authorizes nothing.
- Deleting functionality also requires the task's `deletions` list (K091) to name every removed item.
""", k011_rules)

# ---------------- K012 evidence ----------------
k012_rules = [
 R('GOV-EVID-001', 'MUST', "Support every finding, verdict and status claim with concrete evidence. Each evidence reference must resolve to one of:\n\n- a file and line;\n- a configuration entry;\n- command output;\n- a test-run artifact;\n- runtime or telemetry data;\n- a human attestation.", ['C003'], verification='Schemas require evidence for verdict PASS, confidence CONFIRMED, evidence_level VERIFIED_*, and work_status VERIFIED/DONE.', enf='E-DET', checks=['CHK-EVIDENCE-REQUIRED', 'CHK-SCHEMA-VALID']),
 R('GOV-EVID-002', 'MUST', "Label every statement as one of: a confirmed fact, an assumption, a recommendation, or an unknown. Never present an assumption or a recommendation as a fact.", ['C004'], verification='Report template sections separate facts, assumptions and recommendations.', enf='E-STRUCT'),
 R('GOV-EVID-003', 'MUST', "The existence of code does not prove that functionality works. Code that compiles or builds is not operational until its behaviour has been verified.", ['C005'], verification='Status VERIFIED requires evidence_level ≥ VERIFIED_LOCAL.', enf='E-DET', checks=['CHK-EVIDENCE-REQUIRED']),
 R('GOV-EVID-004', 'MUST', "Documentation does not prove implementation. For every documented control or feature, locate the implementation, confirm it is active, and record any drift between the documentation and the implementation.", ['C006', 'C072'], verification='Control assessments reference implementation evidence, not documents alone (evidence_level DOCUMENTED is not PASS).', enf='E-DET'),
 R('GOV-EVID-005', 'MUST', "A configuration file being present does not mean the configuration is active. Verify that it is actually applied before treating it as evidence above CONFIGURED.", ['C071'], verification='evidence_level CONFIGURED cannot support verdict PASS.', enf='E-DET'),
 R('GOV-EVID-006', 'MUST', "Never claim that tests passed, a control is verified, or a defect is fixed unless the check was actually executed. Retest before declaring a vulnerability or defect fixed.", ['C007', 'C141'], verification='Every PASSED test result or fixed claim references a test-run artifact.', enf='E-DET', checks=['CHK-TEST-CLAIM-BACKED']),
 R('GOV-EVID-007', 'MUST', "Never fabricate evidence. This includes screenshots, logs, test results, CVSS scores, prices, metrics, measurements and file paths.", ['C008', 'C213'], verification='Independent verification (K025).'),
 R('GOV-EVID-008', 'MUST', "Mark a control that does not apply as NOT_APPLICABLE and give a justification. Never record an inapplicable control as FAIL.", ['C019'], verification='NOT_APPLICABLE rows require a justification field.', enf='E-DET', checks=['CHK-NA-JUSTIFIED']),
 R('GOV-EVID-009', 'MUST', "Never report a vulnerability, defect or dead code based only on a keyword match or automated tool output. Tool output is a candidate. Classification requires tracing the execution path, including indirect references, dynamic execution, routing, events, RPCs and integrations.", ['C137', 'C102', 'C100'], extra=['decision-log D-13'], verification='Findings with confidence CONFIRMED reference trace evidence, not only tool output.', enf='E-JUDG', checks=['CHK-DEAD-CANDIDATES']),
 R('GOV-EVID-010', 'MUST', "Never conclude that something is secure, compliant or certified because no findings were reported or because automated tools passed.", ['C139'], verification='Report wording review.'),
 R('GOV-EVID-011', 'MUST', "Coverage percentages state their numerator and denominator explicitly. Untested items are never counted as passed.", ['C064'], verification='Report template T4 requires numerator and denominator for any percentage; reviewer checks.', enf='E-JUDG'),
 R('GOV-EVID-012', 'MUST', "Record assessment outcomes in four separate fields, using the values in K013:\n\n- `verdict` for controls;\n- `evidence_level` for how far something has been verified;\n- `confidence` for findings;\n- the applicable domain enumeration.\n\nNever merge them into a single status.", ['C040', 'C041', 'C043'], extra=['decision-log D-02a'], origin='decision', verification='Schema validation.', enf='E-DET', checks=['CHK-VOCAB-VALID', 'CHK-SCHEMA-VALID']),
 R('GOV-EVID-013', 'MUST', "verdict PASS, confidence CONFIRMED, and any evidence_level of VERIFIED_LOCAL or higher each require at least one evidence reference. Each reference must state the environment in which the verification happened: source, local, test, staging, production or documentation.", ['C042'], extra=['decision-log D-02'], origin='decision', verification='Schema conditional requirements.', enf='E-DET', checks=['CHK-EVIDENCE-REQUIRED']),
 R('GOV-EVID-014', 'MUST', "Track implementation progress (work_status) separately from verification (evidence_level and test results).", ['C292'], extra=['decision-log D-03a'], verification='Schema separates fields.', enf='E-DET', checks=['CHK-SCHEMA-VALID']),
 R('GOV-EVID-016', 'MUST', "verdict PASS requires evidence_level IMPLEMENTED_IN_CODE or higher **and** at least one verification evidence reference: test_run, command_output, runtime, telemetry or human_attestation. A library, function or configuration that merely exists never supports PASS.", ['C005', 'C040'], extra=['decision-log D-23', 'D08 §7', 'D09 §1'], origin='decision', verification='control-assessment.schema.json PASS condition.', enf='E-DET', checks=['CHK-SCHEMA-VALID', 'CHK-EVIDENCE-REQUIRED']),
 R('GOV-EVID-015', 'MUST', "Never accept an earlier review, audit, report or document as fact. Independently re-verify every claim you rely on before acting on it. The independent verification procedure is defined in K025.", ['C266'], verification='Review-validation records (validation_status).'),
]
write('01-governance/evidence-and-verification-model.md', FM(id='K012', title='Evidence and Verification Model', layer='governance', domains=['GOV'], **COMMON, depends_on=['K010', 'K013'], related=['K025', 'K045', 'K090', 'K095'], sources=['C003–C008', 'C019', 'C040–C046', 'C064', 'C071', 'C137–C139', 'decision-log D-02 D-03 D-13'], supersedes=[]), """
# Evidence and Verification Model

## Purpose

This document defines what counts as evidence and how verification is recorded. It is the main trust mechanism of the harness. It resolves CF-02 and part of CF-03.

## The four assessment fields (D-02)

| Field | Question it answers | Applies to | Values |
|---|---|---|---|
| `verdict` | Does the control pass? | Controls | PASS, FAIL, PARTIAL, NOT_VERIFIED, UNVERIFIABLE, NOT_APPLICABLE |
| `evidence_level` | How far has it been verified, and where? | Controls, requirements, features | DOCUMENTED < CONFIGURED < IMPLEMENTED_IN_CODE < VERIFIED_LOCAL < VERIFIED_TEST < VERIFIED_STAGING < VERIFIED_PRODUCTION |
| `confidence` | How sure is the assessor that a finding is real? | Findings | CONFIRMED, LIKELY, UNVERIFIED, INCONCLUSIVE |
| Domain enumeration | Domain-specific outcome | Specific playbooks | validation_status (D04), disposition (D01), provenance (D11), control_claim_status (D09) |

Definitions for every value are in K013.

## Verdict definitions (from D08 §7)

| Verdict | Definition |
|---|---|
| PASS | The control exists **and** has been verified |
| FAIL | A confirmed weakness, or a required control that is missing |
| PARTIAL | The control exists but its coverage is incomplete |
| NOT_VERIFIED | There is not yet enough evidence to establish whether the control is effective |
| UNVERIFIABLE | It cannot be verified with the available access or evidence. This triggers an access request or escalation. (D-02c) |
| NOT_APPLICABLE | The control does not apply. A justification is required. |

## Minimum evidence by claim

| Claim | Minimum evidence |
|---|---|
| verdict PASS | evidence_level ≥ IMPLEMENTED_IN_CODE **and** a verification evidence kind: test_run, command_output, runtime, telemetry or human_attestation (GOV-EVID-016, D-23). Code-only evidence never supports PASS. |
| work_status VERIFIED | evidence_level ≥ VERIFIED_LOCAL with a test-run or command-output reference, after IN_REVIEW by a non-author (GOV-AUTH-011) |
| work_status DONE | VERIFIED plus `accepted_by` (the approver) |
| VERIFIED_PRODUCTION | A telemetry or human-attestation reference only (GOV-AUTH-009) |
| confidence CONFIRMED | A trace or reproduction reference. Tool output alone is not enough (GOV-EVID-009). |
""", k012_rules)

# ---------------- K013 vocabularies ----------------
k013_rules = [
 R('GOV-VOC-001', 'MUST', "Every enumerated field in a harness artifact (finding, task, requirement, test case, control assessment, report, KB document) uses only the values defined in `vocabularies.json`. Legacy terms are converted with the synonym map before they are stored.", ['C040', 'C048', 'C049', 'C050', 'C051', 'C052'], extra=['decision-log D-01 D-02 D-03 D-05'], origin='decision', verification='Schema enum validation.', enf='E-DET', checks=['CHK-VOCAB-VALID', 'CHK-KB-VOCAB-SYNC']),
 R('GOV-VOC-002', 'MUST', "Severity applies to findings, and priority applies to tasks and requirements. Never use a severity value as a priority, or a priority value as a severity.", ['C048', 'C049'], extra=['decision-log D-01'], origin='decision', verification='Schema: finding has severity, task has priority.', enf='E-DET', checks=['CHK-SCHEMA-VALID']),
 R('GOV-VOC-003', 'MUST', "Assign priority by judgment, informed by severity, dependencies (critical path) and business value. It is not computed mechanically from severity.", ['C274'], extra=['decision-log D-01b'], origin='decision', verification='Review.'),
 R('GOV-VOC-004', 'MUST', "Record complexity (risk and difficulty) and effort (size) as separate fields. Effort never uses time units.", ['C052', 'C277'], extra=['decision-log D-05'], origin='decision', verification='Schema.', enf='E-DET', checks=['CHK-SCHEMA-VALID']),
 R('GOV-VOC-005', 'MUST', "Work status follows this lifecycle:\n\nNOT_STARTED → READY → IN_PROGRESS → IN_REVIEW → IMPLEMENTED_UNVERIFIED → VERIFIED → DONE\n\nBLOCKED and NOT_APPLICABLE may be entered from any state.\n\n- READY requires the dependencies to be met and the acceptance criteria to be defined.\n- BLOCKED requires the blocker to be named.\n- NOT_APPLICABLE requires a justification.\n- DONE requires VERIFIED **and** acceptance by the approver (`accepted_by`).", ['C050'], extra=['decision-log D-03b'], origin='decision', verification='Status transition validation.', enf='E-DET'),
]
sev_rows = """
The sources name the five levels (D03 §8, D08 §5, D09 §7, D12 §5) but never define them. The definitions below are **origin new and need approval**.

| Severity | Definition |
|---|---|
| Critical | Exploitable or already-occurring issue with severe impact: unauthorized data exposure, authentication or authorization bypass, data loss or corruption, exposed secrets, or system-wide failure |
| High | Significant security, functional or reliability impact that is likely to be exploited or encountered |
| Medium | Real defect with limited impact, or one that needs uncommon conditions to occur |
| Low | Minor impact |
| Informational | No direct impact: a hardening note or observation |

**Factors to weigh** (sources: D08 §5 PHASE 4 "exploitability, business impact, data sensitivity, exposure, and affected users"; D12 §5 "actual risk, business impact, exploitability, and dependencies"):
- exploitability;
- business impact;
- data sensitivity;
- exposure;
- affected users;
- dependencies.
"""
pri_rows = """
| Priority | Universal definition (origin: decision D-01b; wording is new and needs approval) | Domain examples (verbatim, kept per D-01b) |
|---|---|---|
| P0 | Must be resolved before anything else ships. Covers active critical exposure, data-integrity or data-loss risk, exposed secrets, or a blocker that prevents all other work. | Defects D04: "Critical security, data exposure, or system failure." · Security D09: "Critical security exposure." · Dead code D01: "Critical security, data integrity, or business functionality." · Planning D02: "Security vulnerabilities, critical failures, and essential blockers." · UX D13: "Prevents task completion or creates severe usability/accessibility problems." · Roadmap D05: "Critical security, data loss, exposed secrets, or severe reliability risks." |
| P1 | Required for core functionality, or a foundation that unblocks significant later work. High-severity issues. | D04: "Significant functional, security, or reliability problems." · D09: "High-risk vulnerabilities." · D01: "Broken or incomplete core workflows." · D02: "Core functionality and foundational dependencies." · D13: "Significant friction, confusion, or inefficient workflows." · D05: "Essential quality, security, and testing foundations." |
| P2 | Important improvements and medium-severity issues, scheduled after P0 and P1 | D04: "Important defects, performance, or maintainability improvements." · D09: "Medium-risk vulnerabilities." · D01: "Missing interfaces and integrations." · D02: "Important functionality and improvements." · D13: "Inconsistent behavior, unnecessary steps, or discoverability issues." · D05: "Architecture, automation, performance, and maintainability." |
| P3 | Opportunistic enhancements, optimization and cleanup | D04: "Minor improvements and technical debt." · D09: "Low-risk weaknesses and hardening." · D01: "Optimization, redundancy, and cleanup." · D02: "Enhancements and optimizations." · D13: "Visual polish and minor convenience improvements." · D05: "Optimization and continuous improvement." |
"""
write('01-governance/classification-vocabularies.md', FM(id='K013', title='Classification Vocabularies', layer='governance', domains=['GOV'], **COMMON, depends_on=['K001'], related=['K012', 'K090', 'K091', 'K093', 'K095'], sources=['C040–C052', 'C061', 'decision-log D-01 D-02 D-03 D-05'], supersedes=[]), f"""
# Classification Vocabularies

## Purpose

This document defines one canonical set of values for every classification field. It resolves CF-01, CF-02, CF-03 and CF-05.

**Machine-readable source:** `vocabularies.json`. That file holds the values and the synonym map. This document gives their meanings. `06-schemas/common.defs.schema.json` mirrors the enums, and `kb_check.py` verifies that the two stay in sync.

## Severity (findings) — D-01a

{sev_rows}
## Priority (tasks and requirements) — D-01b, D-01c

{pri_rows}
D07's requirement priorities map one-to-one onto P0–P3: Critical = P0, High = P1, Medium = P2, Low = P3.

## Verdict, evidence level and confidence — D-02

See K012 for the definitions and the minimum evidence each claim needs.

| Confidence | Meaning (sources: D03 §8, D09 §7) |
|---|---|
| CONFIRMED | Direct evidence demonstrates the issue |
| LIKELY | Evidence shows a credible risk, but more validation is needed |
| UNVERIFIED | No test or check has been run yet (D-02b). If the issue *cannot* be verified with the available access, use verdict UNVERIFIABLE on the control instead (D-02c). |
| INCONCLUSIVE | Tested, but the result is ambiguous (D-02b) |

## Work status — D-03b

| Value | Meaning |
|---|---|
| NOT_STARTED | No work begun |
| READY | Dependencies are met and acceptance criteria are defined |
| IN_PROGRESS | Being implemented |
| IN_REVIEW | Under review by a reviewer who is not the author (GOV-AUTH-011) |
| IMPLEMENTED_UNVERIFIED | Review passed; verification still pending |
| VERIFIED | Acceptance criteria met, with evidence (GOV-EVID-013) |
| DONE | VERIFIED and accepted by the approver, recorded in `accepted_by` |
| BLOCKED | Waiting on a decision, access or dependency. The blocker must be named. |
| NOT_APPLICABLE | Not applicable. The `justification` field is required. |

## Test result — D-03a

NOT_RUN, PASSED, FAILED, BLOCKED, INCONCLUSIVE.

## Complexity and effort — D-05

- **complexity:** LOW, MEDIUM, HIGH. Measures risk and difficulty.
- **effort:** S, M, L, XL. Measures size. No time units.

## Domain enumerations (kept verbatim from their sources)

| Field | Source | Values |
|---|---|---|
| validation_status | D04 §3 | CONFIRMED, PARTIALLY_CONFIRMED, FALSE_POSITIVE, ALREADY_FIXED, UNVERIFIABLE, OUT_OF_SCOPE |
| disposition | D01 §4 | See the table below |
| disposition_confidence | D01 §4 | HIGH, MEDIUM, LOW |
| provenance | D11 §1 | CONFIRMED, INFERRED, PROPOSED, UNKNOWN |
| control_claim_status | D09 §6 | CONFIRMED, PARTIALLY_CONFIRMED, NOT_CONFIRMED, NOT_TESTED, NOT_APPLICABLE |
| applicability | D05 §13 | MANDATORY, RECOMMENDED, OPTIONAL, NOT_APPLICABLE |
| test_type | D07 §3 | POSITIVE, NEGATIVE, EDGE_CASE |

## Disposition meanings (D01 §4, verbatim)

| Value | Meaning |
|---|---|
| CONNECTED | Functionality is implemented and properly connected. |
| MISSING_UI | Backend exists but a justified user interface is missing. |
| MISSING_CALLER | Required application or integration caller is missing. |
| MISSING_WORKER | Background processing or scheduled execution is missing. |
| INCOMPLETE | Implementation or workflow is unfinished. |
| MANUAL | Intentionally operated manually. |
| DUPLICATE | Redundant implementation exists. |
| OBSOLETE | Superseded or no longer required. |
| DEAD | Confirmed unnecessary functionality. |
| UNCLEAR | Insufficient evidence to determine its purpose. |

## New in W1 (needs approval)

**task_type:** FEATURE, BUGFIX, SECURITY_FIX, REFACTOR, REMOVAL, DOCS, AUDIT, CHORE.

This field is needed to apply three decisions:
- D-16: every bug fix has a regression test.
- D-11: removals need named approval.
- D-22: AUDIT tasks need no approval.

`task.schema.json` already requires the field so these decisions can be enforced. The values themselves are still **pending your approval**.
""", k013_rules)

# ---------------- K015 exceptions ----------------
k015_rules = [
 R('GOV-EXC-001', 'MUST', "Every exception to a **MUST** rule is a recorded waiver that has an approver, an expiry date, and a periodic review.", ['C062'], extra=['decision-log D-24'], verification='waiver.schema.json (K089).', enf='E-DET', checks=['CHK-SCHEMA-VALID']),
 R('GOV-EXC-006', 'MUST', "A waiver record also states the rule ID(s) it applies to, its scope (files, components, task IDs), the justification, and the risk accepted.", [], extra=['decision-log D-24'], origin='new', verification='waiver.schema.json (K089).', enf='E-DET', checks=['CHK-SCHEMA-VALID'], note='These fields are not in the sources (D-24). Needs approver.'),
 R('GOV-EXC-007', 'SHOULD', "A deviation from a **SHOULD** rule records a justification in the affected task or report. It does not need a waiver.", ['C062'], extra=['decision-log D-24'], origin='decision', verification='Review.', enf='E-STRUCT'),
 R('GOV-EXC-002', 'MUST', "Any suppression added to lint, static-analysis, security-scanner or test configuration references a valid, unexpired waiver ID.", ['C024'], extra=['D05 §13'], origin='new', verification='Diff check on suppression annotations and config.', enf='E-DET', checks=['CHK-SUPPRESSION-WAIVER'], note='The sources forbid suppressing findings to pass (D06 §12) and require exception approval (D05 §13). Tying suppressions to waiver IDs is an extension. Needs approver.'),
 R('GOV-EXC-003', 'MUST', "An expired waiver no longer exempts anything. The affected check fails until the waiver is renewed or the issue is fixed.", ['C062'], verification='Check runner compares expiry with run date.', enf='E-DET'),
 R('GOV-EXC-004', 'MUST', "Review each waiver no later than its review date. List open waivers, with their review and expiry dates, in the waiver register.", ['C062'], verification='Waiver register report.', enf='E-STRUCT'),
 R('GOV-EXC-005', 'MUST', "A waiver never covers exposing secrets or skipping authorization enforcement. Those problems must be fixed.", ['C030', 'C014'], origin='new', verification='Waiver validation rejects these rule IDs.', enf='E-DET', note='New in W1: derived from GOV-PRIN-012 and GOV-PRIN-017. Needs approver.'),
]
write('01-governance/exceptions-and-waivers.md', FM(id='K015', title='Exceptions and Waivers', layer='governance', domains=['GOV'], **COMMON, depends_on=['K010', 'K011', 'K013'], related=['K048', 'K100'], sources=['C062', 'C024', 'D05 §4', 'D05 §13'], supersedes=[]), """
# Exceptions and Waivers

## Purpose

This document defines how a rule may be lawfully departed from. It is based on D05 §4 ("Exceptions and approval process") and D05 §13 ("Exception approval. Exception expiration. Periodic review.").

## Waiver record

Waivers are stored in `docs/registers/waivers.md`, or the project's equivalent, as allowed by D-08. The record format is `06-schemas/waiver.schema.json` (K089).

```json
{
  "id": "WVR-001",
  "rule_ids": ["<RULE-ID>"],
  "scope": ["TASK-031"],
  "justification": "...",
  "risk_accepted": "...",
  "approver": "<human identity>",
  "granted_at": "2026-11-12",
  "expires_at": "2027-02-12",
  "review_at": "2027-01-12"
}
```

## Typical uses

| Situation | Decision |
|---|---|
| A bug fix without a regression test | D-16 (QA-STRAT-007 is MUST) |
| A rule that is temporarily infeasible during a report-only to blocking transition | C233 |
| An inherited lint violation that cannot be fixed safely yet | C093 |
""", k015_rules)

# ---------------- K016 traceability ----------------
k016_rules = [
 R('GOV-TRC-001', 'MUST', "Every requirement is linked to at least one test case (VERIFIES) or to an explicit, named blocker.", ['C202'], verification='Graph completeness check.', enf='E-STRUCT', checks=['CHK-RTM-COMPLETE']),
 R('GOV-TRC-002', 'MUST', "Every finding with confidence CONFIRMED or LIKELY is linked to a task (ADDRESSES) or carries an explicit disposition. Dispositions include FALSE_POSITIVE, ALREADY_FIXED, OUT_OF_SCOPE, an accepted waiver, or NOT_APPLICABLE.", ['C058'], extra=['D04 §8', 'D01 §7'], verification='Graph completeness check.', enf='E-STRUCT', checks=['CHK-FINDING-DISPOSITION']),
 R('GOV-TRC-003', 'MUST', "Every task is linked to at least one requirement (SATISFIES) or finding (ADDRESSES), and to the milestone it belongs to (PART_OF) when milestones exist.", ['C058', 'C265'], extra=['D02 §10'], verification='task.schema.json linkage condition; graph check.', enf='E-DET', checks=['CHK-TASK-COMPLETE', 'CHK-SCHEMA-VALID']),
 R('GOV-TRC-004', 'MUST', "Preserve original requirement IDs and source references. Record an imported item's original identifier in `source_ref`.", ['C271', 'C272'], extra=['D07 §1', 'D02 §2'], verification='Requirement records carry source_ref.', enf='E-STRUCT'),
 R('GOV-TRC-005', 'MUST', "Every PASSED, FAILED or INCONCLUSIVE test result is linked to an evidence artifact (EVIDENCES). A BLOCKED result names its blocker.", ['C007', 'C058'], verification='test-case.schema.json conditions; graph check.', enf='E-DET', checks=['CHK-TEST-CLAIM-BACKED', 'CHK-SCHEMA-VALID']),
 R('GOV-TRC-006', 'SHOULD', "Trace each feature to its business requirement, frontend implementation, backend implementation, database dependencies, permissions, security requirements, automated tests and verification evidence.", ['C058'], extra=['D10 §11'], verification='Feature trace report.', enf='E-STRUCT'),
]
write('01-governance/traceability-model.md', FM(id='K016', title='Traceability Model', layer='governance', domains=['GOV', 'REQ', 'QA'], **COMMON, depends_on=['K013'], related=['K020', 'K022', 'K045', 'K094'], sources=['C058', 'C202', 'C292', 'D04 §8', 'D05 §9', 'D06 §7', 'D07 §2', 'D10 §11', 'D02 §10'], supersedes=[]), """
# Traceability Model

## Purpose

This document defines one traceability graph. It unifies six source chains (`discovery/duplicate-analysis.md` SC-04):

| Source | Chain |
|---|---|
| D05 | Requirement → Component → Implementation → Test → Evidence → Status |
| D06 | Requirements → Components → Tests → Results |
| D07 | 14-field requirements traceability matrix |
| D10 | Feature → frontend, backend, database, permissions, security, tests, evidence |
| D04 | Finding → validation → task |
| D02 | Task → requirement → milestone |

## Nodes

Each node is identified by its ID prefix:

| Node | ID prefix |
|---|---|
| Requirement | `REQ-` |
| Acceptance criterion | `AC-` |
| Component | `CMP-` |
| Task | `TASK-` |
| Test case | `TC-` |
| Test run / evidence | `RUN-`, `EVD-` |
| Finding | `FND-` |
| Decision | `ADR-` |
| Milestone | `MS-` |
| Release | `REL-` |
| Waiver | `WVR-` |
| Approval | `APR-` |

## Link types

Values come from `vocabularies.json` → `trace_link_type`.

| Link | From → To |
|---|---|
| SATISFIES | task → requirement |
| IMPLEMENTS | component → requirement |
| VERIFIES | test case → requirement or acceptance criterion |
| EVIDENCES | test run or evidence → test case, control or task |
| ADDRESSES | task → finding |
| DEPENDS_ON / BLOCKS | task ↔ task |
| DERIVED_FROM | requirement or test → source document or threat |
| SUPERSEDES | any → same type |
| PART_OF | task → milestone; acceptance criterion → requirement |
| RELEASED_IN | task → release |

Links are stored as records that follow `06-schemas/trace-link.schema.json` (K094).
""", k016_rules)

# ---------------- K017 SSOT ----------------
k017_rules = [
 R('GOV-SSOT-001', 'MUST', "Each information type in the registry has exactly one owner artifact. Other artifacts reference the owner by path or ID and never copy its normative content.", ['C021'], extra=['decision-log D-09'], origin='decision', verification='Registry review; duplicate-content check for KB (CHK-KB-NO-RESTATE).', enf='E-STRUCT'),
 R('GOV-SSOT-002', 'MUST', "When a project already has an owner artifact for an information type, that artifact stays the owner. Its location overrides the default layout.", ['C022', 'C280'], extra=['decision-log D-08'], origin='decision', verification='Discovery report records existing owners.'),
 R('GOV-SSOT-003', 'MUST', "Documentation describes the actual implementation. Update it in the same change that alters architecture, workflows, APIs or operational procedures.", ['C281'], verification='Code review (K024).'),
 R('GOV-SSOT-004', 'MUST', "Before creating a new folder or document type in a project, check for an existing location and recommend one first.", ['C283'], extra=['decision-log D-30'], origin='decision', verification='Review.'),
]
write('01-governance/ssot-registry.md', FM(id='K017', title='Single-Source-of-Truth Registry', layer='governance', domains=['GOV', 'DOC'], **COMMON, depends_on=['K010'], related=['K051'], sources=['C021', 'decision-log D-08 D-09'], supersedes=[]), """
# Single-Source-of-Truth Registry

## Purpose

This document resolves CF-09. The sources make four competing SSOT claims: D05 §1, D06 §2, D10 §11 and D11 §14. Each is reduced to ownership of a single row below.

## Registry

| Information type | Owner artifact (default, D-08) | Claim it replaces |
|---|---|---|
| Reusable standards, rules, vocabularies, schemas, playbooks | `kb/` (this knowledge base) | D06 §2 "single source of truth for engineering standards"; D05 §1 |
| Project architecture, diagrams, ADRs | `docs/architecture/` (ADRs in `docs/architecture/decisions/`) | D11 §14 blueprint as "SINGLE SOURCE OF TRUTH" |
| Work status and tasks | `docs/registers/` task register / backlog | D10 §11 "single source of truth for engineering progress" |
| Findings (all domains) | `docs/registers/` findings register | — |
| Requirements and traceability | `docs/qa/` traceability and requirement records | D07 §13 |
| Risks, dependencies, technical debt, decision index | `docs/registers/` | D02 §11 |
| Waivers | `docs/registers/waivers.md` | D05 §13 |
| Defects and gaps (QA) | `docs/registers/defects-and-gaps.md` | D07 §11 |
| Feature inventory, release history, deployment records | `docs/registers/features.md`, `docs/registers/releases.md` | D10 §11 |
| Approvals | Harness approval objects (K011) | — |
| Project discovery facts | `docs/engineering/` discovery report | D06 §3, D05 §3 |
| Security audit outputs | `docs/security/` | D08 §6, D09 §8 |

If a project already has its own conventions, they override these defaults (GOV-SSOT-002).
""", k017_rules)

# ---------------- K099 report templates ----------------
write('06-schemas/report-templates.md', FM(id='K099', title='Report Templates', layer='schema', domains=['GOV', 'DOC'], **COMMON, depends_on=['K012', 'K013'], related=['K095', 'K070', 'K071'], sources=['C056', 'C075', 'D06 §3', 'D06 §14', 'D12 §6', 'D03 §10', 'D03 §11', 'D04 §8'], supersedes=[]), """
# Report Templates

## Purpose

These are the canonical section structures for reports produced by playbooks. They consolidate `discovery/duplicate-analysis.md` SC-07. Every report:
- uses the vocabularies in K013;
- separates facts, assumptions and recommendations (GOV-EVID-002);
- includes a Limitations section (GOV-PRIN-020).

## T1 — Discovery report (from D06 §3, 15 sections, plus 4 added in D-47)

1. Project overview
2. Actual technology stack
3. Architecture and component inventory
4. Database architecture
5. API inventory
6. Authentication and authorization model
7. Security controls already implemented
8. Existing testing infrastructure
9. Deployment and hosting architecture
10. Code-quality baseline
11. Performance considerations
12. Technical debt
13. Missing engineering capabilities
14. Infrastructure limitations
15. Risks and recommendations
16. Other core inventory items (K070 items not covered above: file storage, background jobs, caching, configuration names, logging and monitoring, personal data)
17. Extension blocks requested (K070)
18. Candidates for other playbooks (K070 step 3: listed, not classified)
19. Limitations and missing access

Every item has evidence or is marked UNKNOWN, with its provenance (K013). Discovery does not classify: severity and confidence belong to the playbooks that assess the candidates (D-47).

## T2 — Audit report (union of D12 §6 and D03 §10)

1. Executive summary
2. Project architecture and technology stack
3. Scope, methodology and exclusions
4. Detailed results: control assessment table (K095)
5. Findings, by domain (K090)
6. Outstanding risks
7. Recommended improvements
8. Prioritized remediation plan (tasks, K091)
9. Testing and verification results, with environment per D-02
10. Automation recommendations: local, IDE, pre-commit and CI; free vs paid (D03 §7, GOV-PRIN-021)
11. Limitations, missing access and dependencies
12. Files reviewed (D12 §8)

## T3 — Implementation report (from D06 §14)

1. Executive summary
2. Files created
3. Files modified
4. Configuration changes
5. Commands executed
6. Tests performed
7. Results and evidence (evidence references), including a control-assessment table (K095) for verified controls (D06 §14)
8. Outstanding risks
9. Remaining tasks
10. Recommended next steps

## T4 — Executive summary block (union of D03 §11, D08 §9, D09 §9, D07 FINAL REPORT)

- Totals by severity
- Confirmed vs likely vs unverified
- Coverage, stated with numerator and denominator (GOV-EVID-011)
- Most important risks or attack paths
- Gaps and missing controls
- Items requiring access or decisions
- Recommended immediate actions

## T5 — Traceability appendix (from D04 §8)

A matrix that maps each original or source item to its validation result and to the corresponding task, or to its disposition (GOV-TRC-002).
""")

print('concepts used', len(used_concepts))
open(os.path.join(root, 'kb', '00-meta', '.w1-concepts-used.txt'), 'w').write("\n".join(sorted(used_concepts)))
