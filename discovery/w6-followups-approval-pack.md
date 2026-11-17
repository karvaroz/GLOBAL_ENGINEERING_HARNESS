# W6 Follow-ups Approval Pack (P1–P11)

**Prepared:** 2026-11-17 · **Source:** `w6-pilot-report.md` §7 · **Decision ID if approved:** D-39 · **Approver:** Karina Vargas Rios · **Outcome:** approved in full on 2026-11-17 (decision-log D-39)

The pilot proposed 11 KB changes. Ten are drafted in the working tree, and `kb_check.py` passes with them (14 pass, 0 fail). One change to approved rules, **A1** below, is written here only. Those rules are embedded verbatim in the generated `AGENTS.md`, and the generator refuses unapproved rules, so A1 is applied only after you approve it.

## Summary

| # | Change | Fixes | Where | State |
|---|---|---|---|---|
| A1 | Amend GOV-AUTH-001 and GOV-AUTH-002 (rule text) | F2, F7 (P1, P6) | K011 | **Applied after approval** |
| P1 | Playbooks write to the project's owner register when one exists | F2 | all 11 playbooks | Drafted |
| P2 | New rule DOC-ENG-007: default register format | F1 | K051 | Drafted (origin new) |
| P3 | K075 records validations in the reviewed records, in place | F3 | K075 | Drafted |
| P4 | K075 reuses an existing discovery report for the same revision | F4 | K075 | Drafted |
| P5 | New check CHK-KB-PLAYBOOK-CONSISTENCY, plus the fixes it forced | F5, F6 | `kb_check.py`; K072, K073, K075, K078, K080 | Drafted |
| P6 | Allow the project's own check tooling in read-only phases | F7 | see A1 | In A1 |
| P7 | K071: add ASVS / WSTG references to security findings | F8 | K071 | Drafted |
| P8 | Scope notes on AI-ORCH-001 and AI-LLMSEC-008 | F9 | K053, K054 | Drafted (Notes only) |
| P9 | K075: re-check only control rows tied to findings | F10 | K075 | Drafted |
| P10 | Redesign CHK-MIGRATION-REVERSIBLE in the check catalogue | check result | consolidation-plan §6.1 | Drafted |
| P11 | K080: greenfield mode is now runnable | W5 finding | K080 | Drafted |

---

## A1 — Amend GOV-AUTH-001 and GOV-AUTH-002 (applied after approval)

**Why:** the pilot exposed two gaps in the read-only rules:
- **Output location.** Declared outputs are only allowed "under `docs/`", but a project's own register can live elsewhere (F2).
- **Tooling.** "Analysers that are already installed locally" excluded the project's own Docker wrapper, so the audit skipped SAST and the dependency audit (F7).

**GOV-AUTH-001, bullets 3 and 5. Before:**
> - run existing test suites and analysers that are already installed locally, writing their output only to a scratch area;
> - create or update **only the output files the playbook declares**, under `docs/` including `docs/registers/` (D-21).

**After:**
> - run existing test suites and analysers that the project already defines, including through its own wrapper scripts or container images, writing their output only to a scratch area or the tools' ignored caches;
> - create or update **only the output files the playbook declares**: by default under `docs/` including `docs/registers/` (D-21), or in the project's existing owner artifact for that information type (GOV-SSOT-002).

**GOV-AUTH-002, bullet 1. Before:**
> - install packages or tools;

**After:**
> - install packages or tools, other than running the project's own defined tooling as GOV-AUTH-001 allows;

**Effect:** no new obligations. Two permissions are widened, and only for tooling and registers the project already owns. Both rules stay MUST, origin decision.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---

## P1 — Owner registers first (all 11 playbooks)

Every playbook's Outputs section now starts with:

> Default locations apply only where the project has no owner artifact for that information type. Where one exists, write to it instead (GOV-SSOT-002, DOC-ENG-001); it is then this playbook's declared output (GOV-AUTH-001).

The column header changes from "Default location (D-08)" to "Default location (DOC-ENG-001)", the layout's rule home since D-36. This depends on A1. Without it, writing outside `docs/` still conflicts with GOV-AUTH-001.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## P2 — DOC-ENG-007 (new rule, MUST)

> When the harness creates a register under the default layout (DOC-ENG-001), it stores one JSON file per record, named after the record's ID (for example `docs/registers/findings/FND-001.json`), and each file validates against the record's schema (K089–K095). A register that a project already owns keeps its own format (GOV-SSOT-002).

This codifies the format both pilot sessions chose on their own.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## P3, P4, P9 — K075 review validation

**Step 1, before:** "Run K070 with the `review` extension."
**After:** "If a discovery report for the same revision already exists, reuse it and re-verify the facts you rely on; otherwise run K070 with the `review` extension." (P4)

**Step 3, appended:**
> Where the reviewed finding is already a register record, record the validation in that record (its `review_validation` block and any corrected fields) and update its tasks in place (GOV-PRIN-019); create a new record only for a finding that has none. (P3)
> Re-check control-assessment rows that relate to a finding; list the other rows as not re-validated in the report's limitations. (P9)

**Prohibited actions:** the existing "Any artifact other than the validation report and its registers" now adds "(in-place updates of the reviewed findings and tasks are part of the registers)".

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## P5 — New check CHK-KB-PLAYBOOK-CONSISTENCY

For every playbook:
- Each schema in its skill-block outputs must appear in its Outputs table.
- Each `depends_on` entry must be in its Required context or be a schema its Outputs table names.

The check is blocking. When first run, it found **11 inconsistencies in 4 playbooks**, more than the pilot saw:

| Playbook | Fix |
|---|---|
| K072 OWASP audit | Outputs table now declares its findings (K090, `security` extension) |
| K073 WSTG testing | Findings, control-assessment and remediation files now name their schemas (K090, K095, K091) |
| K075 review validation | Trace links (K094) declared as rows of the T5 matrix |
| K078 architecture | Required context adds K048 and K026, which its steps cite since D-37 |
| K080 bootstrap | Assessment reports now name their K095 control assessments |

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## P7 — K071 security finding references

Step 2 appends:
> For security findings, take the ASVS 5.0.0 chapter and WSTG v4.2 IDs from the rule-to-standard mapping in K110 for the rule the finding violates (SEC-BASE-006).

SEC-BASE-006 is added to K071's governing rules.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## P8 — Scope notes (rule text unchanged)

- **AI-ORCH-001:** the assignment record is required when work is delegated to another session or agent that can change files. A read-only helper inside one session needs only a one-line brief in the run report: what it read and why.
- **AI-LLMSEC-008:** where the platform keeps no per-tool-call log, the run report lists the commands that modified files or reached the network, and states that a full log was not available (GOV-PRIN-020).

These are Notes, so they guide interpretation without changing the MUST statements. If you want them binding, they would become rule text, and that would need the same treatment as A1.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## P10 — CHK-MIGRATION-REVERSIBLE (check catalogue §6.1)

**Before:** "Each migration has a rollback, or is declared irreversible with an approval reference" · Blocking
**After:** "Each applied migration step has a rollback note, in the migration file **or a central upgrade script or migrations index**, or is declared irreversible with an approval reference. Excludes schema dumps, one-off runner scripts and documentation copies" · **Report only until re-piloted**

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

## P11 — K080 greenfield statement

**Before:** "Greenfield mode is **not runnable** until the greenfield gap documents (K020, K021, K023, K039, K040) are approved (D-12)."
**After:** "Greenfield mode is runnable since 2026-11-17, when the greenfield gap documents (K020, K021, K023, K039, K040) were approved (D-12, D-34, D-36)."

This **switches greenfield mode on** for the framework-bootstrap playbook. The text also appears in the generated `AGENTS.md`, which has been regenerated.

**Decision:** ☑ Approve ☐ Approve with change ☐ Reject — *Notes:* 

---

## How approval is applied

- **A1:** edit GOV-AUTH-001/002 in K011, then regenerate `dist/adapters`.
- **P2:** DOC-ENG-007 becomes `approved` with your name in its Note.
- **Everything else:** already in the working tree, and committed with the D-39 record.
- **Playbook edits:** made in `gen_w3_playbooks.py` for unfrozen playbooks and by hand for the four frozen ones. A full rebuild reproduces `kb/`.
- **If you reject an item:** its edit is reverted before commit.

## Sign-off

| | |
|---|---|
| Approver (name) | Karina Vargas Rios |
| Date | 2026-11-17 |
| All items decided | ☑ |
