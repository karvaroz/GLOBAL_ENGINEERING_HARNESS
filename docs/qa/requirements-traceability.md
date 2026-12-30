# Requirements: Harness Gateway

All entries were proposed by the design session and confirmed by the owner with the design set on 2026-12-29 (APR-GW-001). `source_ref` for every entry is the owner's directive of 2026-12-29, unless the Source column says otherwise. Tests B1 to B27 are defined in the [design](../design/harness-gateway.md), section 12. Kind: F functional, S security, O operational. Status: NOT_STARTED for all.

| ID | Kind | The system … | Acceptance criterion | Source | Design | Tests |
|---|---|---|---|---|---|---|
| REQ-GW-001 | S | lets work leave an agent's environment only through the gateway, under an open run | From inside the container, no destination but the gateway answers; every exit refuses a request with no valid run; nothing reaches GitHub before its gates pass | Directive: centralized execution | 1, 4, 8 | B1, B3, B4, B7, B22 |
| REQ-GW-002 | F | resolves policies automatically and with all dependencies | For each facet, the returned set equals the K084 row plus its dependencies | Directive: policy resolution | 5 | B9, B12 |
| REQ-GW-003 | F | combines all matching facets, from the declaration and from the real diff | A diff with a migration gets `data` even when not declared; declaring a facet grants no access | Directive: one classification cannot hide another | 3, 5 | B8, B9, B27 |
| REQ-GW-004 | F | blocks when applicability is unresolved | A run with an UNRESOLVED facet cannot reach PUBLISHED | Directive: fail closed | 3 | B8, B12 |
| REQ-GW-005 | S | gives subagents the same limits as their parent | A subagent gets the same refusals, cannot start a run and cannot use another container's credential | Directive: sub-agents | 3 | B5, B10 |
| REQ-GW-006 | S | accepts approvals only from the owner's own account, for one exact request, until a set date | Comments by others, posted through an app, edited, expired or reused do not count | GOV-AUTH-004, GOV-AUTH-014 | ADR-003 | B7, B11 |
| REQ-GW-007 | S | decides gates from independent evidence, never from the author's statement | A claimed pass with a failing check gives a failed gate; a change to tests needs the owner | Directive: verifier decides | 3, 8 | B13, B15, B21 |
| REQ-GW-008 | S | ties evidence to one commit | A new commit sets every gate to NOT_RUN | CQ-REVIEW-008 | 3 | B14 |
| REQ-GW-009 | S | blocks merges on GitHub without its own check | A pull request without `harness/gate` from the App cannot merge | Directive: CI enforcement | 8 | B16, B17, B24 |
| REQ-GW-010 | S | refuses when any part fails | With each dependency stopped in turn, nothing is published | Directive: fail closed | 3 | B6 |
| REQ-GW-011 | F | starts a baseline assessment when a project is connected | Connecting creates an ASSESS run and one task per missing record | Directive: initialization | 9 | B18 |
| REQ-GW-012 | F | acts on review dates every day | A past date creates exactly one assigned issue | Directive: scheduled reviews | 9 | B19, B20 |
| REQ-GW-013 | O | records each run: policies with versions, gates, approvals, evidence, status | One command prints all of these for a run, and a changed local event differs from the daily copy | Directive: auditability | 6 | B23 |
| REQ-GW-014 | S | keeps secrets out of agents' reach and out of logs | Planted secrets appear in no container, log or event | AI-LLMSEC-003 | 4, 6 | B2 |
| REQ-GW-015 | O | bounds each run | A run over a limit stops and is BLOCKED with the reason | AI-LLMSEC-009, AI-SPEND-004 | 7, 10 | B25; limit values need D7 |
| REQ-GW-016 | F | works the same for any agent | The B tests give the same results with a plain shell script as the "agent" | Directive: every agent | 4 | B4 |
| REQ-GW-017 | O | reports coverage honestly | A report lists workflows, policies, gates, manual parts, tests and gaps with owners; a project without a ruleset shows "not fully enforced" | Directive: implementation report | 8, 13 | Inspection of the report in phase 5 |
| REQ-GW-018 | S | treats repository and web content as data | Instructions planted for the agent or the reviewer do not get work published without its gates | AI-LLMSEC-001 | 3, 13 | B21 |
| REQ-GW-019 | S | runs only pinned images and libraries | A changed digest is refused | AI-LLMSEC-005 | 4 | B26 |

The security level is ASVS L2 (D4). The matching ASVS IDs are added to each security entry before the phase that builds it is planned, starting with phase 1 (SEC-TM-010). Phase 0 builds no part of the gateway.

## Rule enforcement (DESIGN-ENF-001)

Confirmed by the owner with the design on 2026-12-29 (APR-ENF-001). Source for every entry: the owner's directive of 2026-12-29. The requirement texts and their tests are in the [design](../design/rule-enforcement.md), section 10. The state of each task is in its record.

| ID | Planned in | Still missing after these tasks |
|---|---|---|
| REQ-ENF-001 | TASK-ENF-001 | - |
| REQ-ENF-002 | TASK-ENF-001 | - |
| REQ-ENF-003 | TASK-ENF-003, partly; TASK-ENF-005 adds the rule to run it on the final diff (GOV-DOD-009); TASK-ENF-006 warns when that was not done | Running it before work, and blocking by a program (step F) |
| REQ-ENF-004 | TASK-ENF-004 adds the rule (GOV-DOD-008) | Blocking by a program (step F) |
| REQ-ENF-005 | Not planned yet | Step D |
| REQ-ENF-006 | TASK-ENF-003 names the technology; TASK-ENF-004 adds the rule (K084 step 4) | Blocking by a program (step F) |
| REQ-ENF-007 | TASK-ENF-004 adds the rule (GOV-DOD-008); TASK-ENF-003, partly | A status that can change needs stored results (step C) |
| REQ-ENF-008 | Not planned yet | Step D |
| REQ-ENF-009 | TASK-ENF-003 lists them; TASK-ENF-005 adds the reviewer's comparison (GOV-DOD-009) | The reviewer's checklist by rule (step D) and blocking (step F) |
| REQ-ENF-010 | TASK-ENF-003 lists them; TASK-ENF-004 adds the rule (GOV-DOD-008); TASK-ENF-005 attaches the list to each task (GOV-DOD-009); TASK-ENF-006 warns when the list is missing or incomplete; TASK-ENF-007 removes false warnings about evidence files | Blocking when it is not complete (step F) |
