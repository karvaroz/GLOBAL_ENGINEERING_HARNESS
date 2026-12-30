---
id: K001
title: KB Authoring Conventions
layer: meta
domains: [GOV, DOC]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.3.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: []
related: [K097, K013]
sources: [discovery/taxonomy.md, discovery/knowledge-architecture.md §3, decision-log D-82, decision-log D-122, decision-log D-132]
supersedes: []
---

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

Schema validation against fixtures uses `jsonschema` 4.23.0, a dev-only dependency approved on 2026-11-12. It is pinned in `kb/tools/requirements-dev.txt` and installed in the project-local `.venv`. Where that environment is not available (for example under WSL, since the `.venv` is a Windows one), the checks use whatever `jsonschema` is installed; without `referencing` they resolve `$ref`s with the older `RefResolver`, and a schema step that cannot run reports FAIL, never a silent pass (D-47 A4).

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

### 2.1 Document status, owner and version (D-53)

A document's front-matter `status` describes the document as a whole; each rule keeps its own `Status`.

- **`draft` → `approved`** when all of these hold, and the front matter is set in the same change:
  1. every rule in the document is `approved` (or it has no rules);
  2. a recorded decision approved its text: for a document with rules, the approval pack for its rules together with the D-53 confirmation; for a document without rules, a decision that names it;
  3. nothing in its text is marked for re-check or "to be verified" (gaps accepted in the gap register are allowed: `approved` does not mean complete);
  4. everything in its `depends_on` is `approved`; a schema counts once a schema review decision covers it.
- **`owner`** holds a role, not a person: `kb-maintainer` for every document. The decision log records who holds the role, so a handover is one entry there.
- **`version`** is `0.1.0` while `draft` and `1.0.0` on approval. After that, semver by obligation: **MAJOR** when an obligation changes (a new MUST, a changed grade, a rule removed or deprecated, or a mandatory step added to or widened in a playbook procedure, D-88); **MINOR** for a new SHOULD or MAY rule or a new section; **PATCH** for wording, Notes, references and corrections that change no obligation. `last_reviewed` is updated on every reviewed change.
- **Schemas** have no front matter. They carry no per-file status or version; a schema review decision and the KB release version cover them.
- **The KB release** is `1.0.0` when every document is `approved` and the schema review is done, recorded in K000 and the decision log.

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

A Note explains, traces or dates a rule; it never adds an obligation. A review that finds an obligation in a Note moves it into the statement (D-82).

**Rule ID format:** `<DOMAIN>[-<SUB>]-<NNN>`, for example `GOV-EVID-004`. IDs are unique across the KB and are never reused.

**Origin:**
- `source`: stated in the corpus.
- `decision`: from `discovery/decision-log.md`.
- `new`: neither of the above. It must be approved by a named human before its status becomes `approved`.

### 3.1 Tables that complete a rule

A rule may refer to a table that says exactly what it asks for, in its own document or in another one. The table binds only through that rule. Changing what it asks for changes the obligation: it needs the same approval as a rule change, and a MAJOR version of the document that holds the table.

### 3.2 The index, and what a new mandatory rule needs (D-132)

`kb/policy/rule-index.json` has one entry for each rule and each completion criterion of a playbook. It is generated and never edited by hand. After a change to a rule, a document version, the rule map, a check in K100, a K084 track or a completion criterion, run `python3 -I kb/tools/gen_rule_index.py`. CHK-KB-RULE-INDEX fails until then.

A new mandatory rule, or a recommended one that becomes mandatory, comes with one of these:

- a check that K100 links to the rule, that is built and that is not report-only for good (naming a check in the rule's own Checks field is not enough);
- a question in `kb/policy/rule-mechanisms.csv` that a reviewer can answer now, when its proof includes an independent review;
- the owner's recorded acceptance of the gap, in the same file, with an approval that names the rule in its scope, a task, and a date within that approval.

A new or changed completion criterion gets its row in `kb/policy/playbook-criteria.csv`: the rules or checks that prove it, or `gap`, and what they leave open.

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
- **Requirement vs assessment (D-25):** a rule is a requirement only where a source states it as a property or principle. Items that appear only in "Consider / Evaluate / Inspect" lists are written as "Assess …" or "Verify …" rules. When an application is built or changed, GOV-DOD-007 says for which of them the result must also pass.
- `INFO` labels non-normative example content. It is never a rule level.

## 5. One rule, one home

A rule is stated in exactly one document. Other documents cite it by ID and do not restate its text.

## 5.1 Conditional context (D-77)

A playbook that loads some context only for some tasks lists it in a `## Conditional context` table with two columns, `Condition` and `Documents or sections`, after its Required context. The skill block's `required_context` keeps only what every run loads. CHK-KB-PLAYBOOK-CONSISTENCY checks that each K-ID in the table exists. Added under D-77 (G12b), approved by Karina Vargas Rios on 2026-12-22 (D-77, "Approve as recommended").

## 6. Naming

- Files and folders use lower-kebab case.
- The only exception is `README.md`.
