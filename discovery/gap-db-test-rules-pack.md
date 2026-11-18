# GAP-DB and GAP-TEST Rules — Approval Pack

**Prepared:** 2026-11-18 · **Input:** D-56 (Part B of `licence-policy-and-gaps-pack.md`: GAP-DB option a, GAP-TEST option b) · **Decision ID if approved:** D-58 · **Approver:** Karina Vargas Rios · **Outcome:** approved as recommended on 2026-11-18 (decision-log D-58) and applied

Two small rules. Neither has source text that prescribes it, so both are `origin: new`. Neither invents a value: the project sets its own conventions and deadlines.

## R1 — DB-ENG-005 · MUST (K041, database engineering)

> Record the project's database design conventions in its owner artifact (K017): naming, key strategy, constraint policy, and what triggers an index review. Every schema change follows them, or records why it deviates. A project without a database marks this rule NOT_APPLICABLE.

- **Concepts:** —
- **Sources:** D10§6; D12§3C; D07§7; D05§8; missing-coverage.md GAP-DB; decision-log D-56
- **Origin:** new
- **Verification:** The conventions exist in the owner artifact, or a NOT_APPLICABLE justification is recorded; schema-change reviews cite them.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Mirrors API-ENG-001 (the project's own API standard). The sources name the topics (indexes, constraints, foreign keys) but prescribe no convention. Technology profiles may add defaults (for example K060).

**Choice made for you:** MUST, like API-ENG-001, so a database review always has conventions to check against. K041 moves from 1.0.0 to **2.0.0** (a new MUST, D-53). The GAP-DB row moves from "partly open" to "closed: K041 DB-ENG-005 (conventions are project-set)".

**Decision:** ☑ Approve ☐ Approve as SHOULD (K041 1.1.0) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-58).

## R2 — QA-STRAT-010 · MUST (K045, testing and quality assurance)

> A flaky test is one that passes and fails on the same code. Take it out of the blocking suite only with a waiver ID on the skip or quarantine marker (GOV-EXC-002) and an expiry date, and record it in the debt register (CQ-DEBT-001). Fix it or remove it before the waiver expires. Never retry a failing test until it passes to make a gate green (GOV-PRIN-010).

- **Concepts:** C024
- **Sources:** GOV-EXC-002; GOV-PRIN-010; CQ-DEBT-001; missing-coverage.md GAP-TEST; decision-log D-56
- **Origin:** new
- **Verification:** Every skip or quarantine marker cites a live waiver (CHK-SUPPRESSION-WAIVER); the debt register lists each quarantined test; CI configuration has no retry-until-pass.
- **Enforceability:** E-DET
- **Checks:** CHK-SUPPRESSION-WAIVER
- **Note:** CHK-SUPPRESSION-WAIVER already counts skipped and focused tests as suppressions, so this rule needs no new check.

**Choice made for you:** MUST, because it applies existing MUST rules (GOV-EXC-002, GOV-PRIN-010) to a common case. A retry used to *diagnose* flakiness (for example a CI re-run that is recorded and still reported as a failure) is allowed; a retry that turns a failure into a pass is not. K045 moves from 1.0.0 to **2.0.0**. K045's "Known gaps" list drops "a flaky-test policy"; "coverage expectations" is replaced by "coverage numbers are project-set (D-26, D-56)".

**Decision:** ☑ Approve ☐ Approve as SHOULD (K045 1.1.0) ☐ Reject — *Notes:* Approved by Karina Vargas Rios on 2026-11-18 (D-58).

## Other changes, made when approved

| Change | Where |
|---|---|
| GAP-DB: partly open → closed (K041 DB-ENG-005) | `discovery/gap-register.md` |
| GAP-TEST: stays partly open for test data and test environments; flaky tests closed (QA-STRAT-010) | `discovery/gap-register.md` |
| Adapters regenerated if the rule index changes | `dist/adapters/` |
