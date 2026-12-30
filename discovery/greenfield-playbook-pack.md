# Greenfield Product Engineering (Approval Pack)

**Prepared:** 2026-12-30 · **Applies to:** `main` at 0303f51 · **Input:** an outside review of the harness supplied by the owner, checked against the knowledge base, and the owner's choice of a separate playbook over extending the existing ones · **Decision ID if approved:** `D-NEXT` · **Approver:** the KB maintainer · **Outcome:** G1 to G6 approved on 2026-12-30 ("Approve all six") as `DESIGN-GPE-001`, until 2027-01-31 (APR-GPE-001); applied by TASK-GPE-001. Merge approved the same day, single use (APR-GPE-003). The attached playbook got its decision number at the merge; the text with the approved SHA-256 is the one at commit `9ad9b15`

**Exact texts:**

- [greenfield-product-engineering.md](greenfield-playbook-edits/greenfield-product-engineering.md): the full playbook, K119. SHA-256 `9e1913da16d4cdac5f424a46e26724e8c3d70db98257a542b421ffbb80c82ad3`
- [other-files.patch](greenfield-playbook-edits/other-files.patch): the edits to the files that exist. SHA-256 `41542e5a9c1e2f5b2b3fcb486653cdb1070169e16fa18e34227bdfc27f03987d`

They were made and tested in throwaway clones. Nothing in `kb/` has changed.

**Evidence basis (AI-INSTR-004): `reported`.** No product has been built this way, so the benefit is unproven until the pilot (G6).

## 1. What you will be able to do

Hand over a folder of ideas, notes, sketches and documents and say "build this". The agent then works through eight stages and stops five times for you:

| Stage | What happens | Where you decide |
|---|---|---|
| 1 Intake | Every document is registered and kept unchanged; every statement in it gets an ID | - |
| 2 Product definition | Contradictions and gaps are listed; the product and its first release are defined | **Scope** |
| 3 Foundations | Requirements, domain model and architecture, then the standards that apply to the chosen stack | - |
| 4 System design | Data, contracts, security, interface | **Design** |
| 5 Plan | Test plan, milestones, tasks | **Tasks** |
| 6 Build | Foundation, then one feature slice at a time, each verified by another session | **Each slice** |
| 7 Assess the whole | A full audit, and each promised workflow followed in the running product | - |
| 8 Release | Every release gate with its evidence, rollback plan, handover | **Deployment** |

You can stop after any stage, for example after stage 4 for a specification without a build.

Four of the five decisions exist today. Only the scope decision is new.

## 2. Decisions

| # | Decision | Recommended |
|---|---|---|
| G1 | Add playbook K119. Stages 1, 2 and 8 are its own work; stages 3 to 7 run K070, K083, K080, K076, K077, K082 and K071 in a fixed order, without repeating their steps | Approve |
| G2 | Add the scope decision before design. It costs you one more answer, and avoids designing the wrong product | Approve |
| G3 | Add one mandatory rule, REQ-ENG-011: every statement in the supplied material ends with one recorded outcome, and only you may defer or reject one | Approve; G1 needs it |
| G4 | Settle the order for a new product: the architecture is proposed first (K083 steps 0 to 2), then K080 selects profiles and a starter to fit it | Approve; G1 needs it |
| G5 | Let stage 8 run alone, for a release of an existing product. Today no playbook covers that | Approve |
| G6 | Pilot K119 on one real idea before adding to it. Until then the index says that no pilot has run | Approve |

If G2 or G5 is rejected, its text comes out and the rest stands. If G3 or G4 is rejected, G1 comes back as a new draft.

## 3. The review's proposal, and what this pack does with it

| Proposed | Here | Reason |
|---|---|---|
| Input ingestion | Stage 1 | - |
| Requirements synthesis | Stage 2, then K083 step 0 | K083 already writes requirements |
| Standards applicability, with five new results per rule | K080 stage B and the report of applicable rules | Results already exist in K013 and K117, including "failed", which the five lack |
| Design completeness | K083 step 7 (ARC-DES-011), plus a check that no statement was lost | Already exists |
| Delivery orchestration | Stages 5 to 8 | Stage 8 is the missing part |
| Trace from `idea.md` to the test run | Source register at the start, coverage chain at the end | Today the trace starts at the requirement |
| `docs/input/` | Added to the default layout | - |
| `standards-applicability.md`, `system-architecture.md`, `compliance/`, `qa/` and others | Existing homes kept (DOC-ENG-001) | One home per type of information |
| "Release-ready application" as the promise | Release readiness with evidence per gate, and a deployment you authorize | Stages that ran do not prove that a product is ready (GOV-EVID-010) |

## 4. What changes

| Group | Files | Change |
|---|---|---|
| Playbook | K119 1.0.0 (new) | Eight stages, 9 completion criteria |
| Rule | K020 1.2.0 → 2.0.0 | REQ-ENG-011, MUST |
| Values and IDs | K013 → 3.6.0, `vocabularies.json`, `common.defs.schema.json`, K016 → 3.1.0 | Six outcomes of a statement; `SRC-` IDs |
| Templates | K099 → 1.8.0 | T13 source register, T14 product definition and delivery record, T15 release readiness |
| Routing and order | K084 → 10.0.0, K080 → 6.0.0, K083 → 5.1.0 | New product goes to K119; a release request goes to stage 8; order of K083 and K080 |
| Homes | K017, K051 (each MINOR) | `docs/input/`, source register, project overview |
| Rule map | `rule-proof-map.csv`, `rule-mechanisms.csv`, `playbook-criteria.csv` | One rule, one review question, nine criteria |
| Counts and index | `catalog.json`, K000, `README.md`; generated: `rule-index.json`, `dist/adapters/` | 531 rules: 468 MUST, 63 SHOULD; 96 artifacts |

### The new rule

> **REQ-ENG-011 · MUST.** When a new product or module is specified from supplied material (ideas, notes, documents, sketches, spreadsheets), keep a source register. It lists each document once, with an ID `SRC-<nnn>`, its location, the date received and a hash of the original, or the reason it could not be read. It lists each statement in the material that says what the product must do, be or avoid, or that limits it, with an ID `SRC-<nnn>-S<nn>` and its place in the document. Each statement has exactly one outcome (K013 `statement_outcome`) before the design is approved. Only the owner decides that a statement is DEFERRED or REJECTED. A requirement names the statements it comes from in `source_ref`.

The six outcomes are REQUIREMENT, DESIGN_INPUT, CONTEXT, DEFERRED, REJECTED and OPEN_QUESTION.

**It also applies to a new module** of an existing product when documents were supplied for it, and to projects already using the harness from the day it is applied. No program checks it: a reviewer answers one question about it, which D-132 accepts as its proof. A check can follow when the pilot shows what goes wrong.

## 5. Choices worth a look

- **Documents with secrets or personal data are not copied** into the repository. The register records where they are.
- **Technical ideas in your material are options, not decisions.** If a document says "use MongoDB", K083 compares it. If you have already decided, say so at the scope decision and it becomes a limit.
- **Code you want to keep** as the base ends K119 after stage 2. The work continues as a brownfield project.
- **The audit in stage 7** is `deep` when the product handles personal data, money or sign-in, or is open to the internet. That is the most expensive single step.
- **One session per stage**, which start from the delivery record and not from the conversation.

## 6. Test result

| Test | Result |
|---|---|
| Patch and playbook applied to a clean clone, indexes generated again | Same files as the first draft |
| `kb_check.py` on the result | 28 pass, 0 fail, 3 warnings: seven design references still marked needs-review, check names to settle for 91 rules (REQ-ENG-011 is not one of them), and the decision ID that is assigned at merge |
| Patch on the open branch `claude/enf-016-verdict-command` | Applies. `rule-index.json` must be generated again by whichever merges second |

## 7. Not covered

- **Not piloted.** The planned starter (D-65) has no remote and no vetted commit in K111, so a pilot cannot rely on it yet.
- Nothing new is enforced by a program. The scope decision is a completion criterion without a rule behind it, and is recorded as a gap. (Corrected after the first review: it is mapped to REQ-ENG-005, with the confirmation itself marked as not covered. The recorded gap is the criterion about technology profiles.)
- REQ-ENG-011 depends on a reader deciding what counts as a statement. The reviewer samples the originals; it does not prove that the register is complete.
- The inbox gap about business analysis before design is closed only for new products.

## 8. If approved

The approval has to name G1 to G6 (or a part) and an end date. Then, in this order: a task and approval record; the texts applied word for word; the two generators; the full check; a review by a session that did not write this; a pull request; and the merge, for which you are asked separately. After the merge, the global copy that every session loads is generated again.

## 9. Corrections after the first review (G7)

**Outcome:** approved on 2026-12-30 ("Approve G7"), until 2027-01-31 (APR-GPE-002); applied by TASK-GPE-001

A reviewer who did not write the change confirmed that the approved texts were applied word for word, and asked for changes in the wording itself. **Exact text:** [review-corrections.patch](greenfield-playbook-edits/review-corrections.patch), SHA-256 `ecf4f270009461cdf5663450bad0b1a5dc25f285251cc8fcea47149f4bb06a45`, made on top of the applied texts. `kb_check.py` on the result: 28 pass, 0 fail, 3 warn, 0 info, 0 n/a.

| Finding | Today | Corrected |
|---|---|---|
| F1, blocking | Stage 8 may ask to deploy with release gates unmet | It may not ask while a gate is unmet, unless a valid waiver covers it. The answer is recorded as an approval before anyone deploys |
| F2 | "Start the rollback plan" reads as something the agent does | The agent tells the person the plan names and recommends; that person decides |
| F3 | Stage 8 alone cannot meet the completion criteria | The criteria of stages that did not run are NOT_APPLICABLE with the reason; the playbook also lists the mode of existing products |
| F4 | A row in the delivery record could pass for an approval | Each session checks the approval in the register; the owner's words alone count only for the scope decision |
| F5 | "Read every document in full" also covered files with secrets; statements could carry names | Files with secrets are not read; personal data is replaced in the statements |
| F6 | No playbook makes the source register for a new module | K083 step 0 calls stage 1 of K119. K083 becomes 6.0.0 instead of 5.1.0 |
| F7 | Two files for release gates | T15 uses the project's checklist from K076 and links to it |
| F8 | Small contradictions | Stage 6 gate named as the procedure has it; fixed technologies are asked about in stage 2; the profile check stays in K083; K084 names the deployment gate; K071 runs in its audit mode |

**Recommended:** approve G7 as one decision. Without F1, the change does not pass its review.
