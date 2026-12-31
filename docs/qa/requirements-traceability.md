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
| REQ-ENF-003 | TASK-ENF-003, partly; TASK-ENF-005 adds the rule to run it on the final diff (GOV-DOD-009); TASK-ENF-006 warns when that was not done; TASK-ENF-019 stops the merge in this repository | Running it before work, and blocking in a project (step F) |
| REQ-ENF-004 | TASK-ENF-004 adds the rule (GOV-DOD-008); TASK-ENF-018 stops a merge in this repository when a blocking record check fails; TASK-ENF-019 does so when the report of applicable rules is missing or outdated | Blocking for a rule without proof, reason or waiver (step F) |
| REQ-ENF-005 | Not planned yet | Step D |
| REQ-ENF-006 | TASK-ENF-003 names the technology; TASK-ENF-004 adds the rule (K084 step 4); TASK-JS-001 adds the profile for browser JavaScript | Blocking by a program (step F) |
| REQ-ENF-007 | TASK-ENF-004 adds the rule (GOV-DOD-008); TASK-ENF-003, partly | A status that can change needs stored results (step C) |
| REQ-ENF-008 | Not planned yet | Step D |
| REQ-ENF-009 | TASK-ENF-003 lists them; TASK-ENF-005 adds the reviewer's comparison (GOV-DOD-009) | The reviewer's checklist by rule (step D) and blocking (step F) |
| REQ-ENF-010 | TASK-ENF-003 lists them; TASK-ENF-004 adds the rule (GOV-DOD-008); TASK-ENF-005 attaches the list to each task (GOV-DOD-009); TASK-ENF-006 warns when the list is missing or incomplete; TASK-ENF-007 removes false warnings about evidence files; TASK-ENF-008 gives one row for each trigger to answer; TASK-ENF-019 stops a merge in this repository when the list is not complete | Blocking in a project (step F) |

## Complete standards enforcement (DESIGN-ENF-002)

Confirmed by the owner with the design on 2026-12-30 (APR-ENF-014). Source for every entry: the owner's directive of 2026-12-30; the Source column gives its section. Sections and tests E1 to E22 are in the [design](../design/complete-standards-enforcement.md). Kind: F functional, S security, O operational. Status: NOT_STARTED for all.

| ID | Kind | The system … | Acceptance criterion | Source | Design | Tests |
|---|---|---|---|---|---|---|
| REQ-ENF-011 | F | has one index entry with every field of section 4 for each approved rule and each playbook completion criterion | The number of entries equals the number of rules and criteria; removing any one makes the knowledge base check fail; so does a new mandatory rule with neither a usable mechanism nor the owner's recorded acceptance | 1, 4, 7 | 4 | E1 |
| REQ-ENF-012 | F | works out the applicable rules, with dependencies, before work and again from each pull request's diff | A new technology, module, dependency or kind of data in the diff adds its rules; none is dropped without a confirmed reason | 3, 5 | 4, 9 | E4, E6 |
| REQ-ENF-013 | F | evaluates every applicable recommended rule and records who confirmed each deviation | An applicable SHOULD rule without a result shows as NOT_RUN; a deviation on the 20 rules that need the owner, without the owner, does not count | 8 | 5 | E11 |
| REQ-ENF-014 | F | keeps a complete conventions record for each application, chosen from its code or its profiles | A topic without a convention, a source and a check or "review" makes the record invalid | 6 | 6 | E8, E12 |
| REQ-ENF-015 | F | accepts "not applicable" only with a reason confirmed by someone who is not the author | Without it, the rule counts as missing; ruling out a whole sign-in or legal facet also needs the owner | 3, 4E | 3, 7 | E4, E18 |
| REQ-ENF-016 | S | never reports a project as "fully verified" while an applicable mandatory rule is missing, unresolved, not evaluated, unsupported, failed, or without evidence or approval | Each of these cases, planted one at a time, lowers the project status and names the rule; before the gateway works for the project, the status is never given | 9 | 7 | E2, E3, E10, E15, E20 |
| REQ-ENF-017 | S | computes the results with a command that runs no project code and changes nothing | Planted git settings and file names run nothing; the project is unchanged after a run | 9 | 7 | Self-test |
| REQ-ENF-018 | F | separates existing breaches from new ones, and blocks new ones | An entry whose breach is not on the main branch, or that the owner has not approved, blocks the pull request; an old breach has a finding, a task and an owner role | 10 | 8 | E5 |
| REQ-ENF-019 | S | counts a review answer only by rule ID, with a place in the code or a captured result, from someone who is not the author | Answers without these do not count; missed planted defects are reported | 4C, 11.6 | 9, 11 | E9, E13 |
| REQ-ENF-020 | F | blocks a merge in the cases of section 7 | One planted case per row gives the stated result | 8, 11.7 | 7 | E5, E7, E8, E17, E18, E22 |
| REQ-ENF-021 | F | gives a project a baseline before other work: at connection, or before the first implementation of a new application | A connected project without a conventions record, baseline and status can merge only work that creates them or fixes an exposed secret or missing authorization | 10 | 8, 9 | Inspection in step 4 |
| REQ-ENF-022 | O | prints the implementation report of the directive's section 12 from the index and results | Every item of that section is present, and the totals equal the index | 12 | 2, 4 | Comparison with a second count |
| REQ-ENF-023 | S | prevents an agent from merging without the verdict | Tests E12 and E14 are refused. Before the gateway, reports say that this is not met | 5, 11.5 | 1, 11 | E12, E14; B7, B16, B17 |
| REQ-ENF-024 | S | keeps secrets, personal data and names of private projects out of its published outputs | A planted secret appears in no output | GOV-PRIN-017 | 7 | CHK-NO-SECRETS-IN-OUTPUTS |
| REQ-ENF-025 | F | gives each result its scope, the application files, records and versions it relied on, and each project status a date and a "valid until" | A commit that changes only other records keeps results; a changed record or version that a result relied on makes it NOT_RUN; an application change resets the rules it raises; an expiry lowers the status without a commit | 9, 11.8 | 7 | E2, E16, E19, E21 |
| REQ-ENF-026 | F | lists every rule without an answer by ID in the change and the project report | The list equals the applicable rules minus those with a result | 4, 7, 9 | 7 | Comparison with a second count |

The texts of TASK-ENF-013 were approved on 2026-12-30 (D-134, APR-ENF-023). TASK-ENF-015 applied them (D-137), except the K080 step, which belongs to TASK-ENF-017. TASK-ENF-016 added the command that reads them, report-only (D-140), and TASK-ENF-017 the baseline and the K080 step (D-141).

| ID | Planned in | Still missing after these tasks |
|---|---|---|
| REQ-ENF-011 | TASK-ENF-009 (map rows for every rule), 010 (index, criteria) | Rules or checks for the 11 completion criteria that are gaps |
| REQ-ENF-012 | TASK-ENF-010 (the data), 016 | The verdict (016); running it before work, by a program (gateway) |
| REQ-ENF-013 | TASK-ENF-009 (rows, and who confirms a deviation), 013, 015, 016 | Results for recommended rules (015, 016) |
| REQ-ENF-014 | TASK-ENF-012, 014 | Running the project's own checks (step 4) |
| REQ-ENF-015, 016, 025 | TASK-ENF-013, 015, 016 | "Fully verified" needs the gateway |
| REQ-ENF-017, 024, 026 | TASK-ENF-016; 011 for the gap list | - |
| REQ-ENF-018 | TASK-ENF-013, 015, 017, 039, 042 and 043 (texts for gaps 6 and 7) | A connected project: a real baseline of 14 entries is approved; on a copy, the command would refuse 4 of them when the project is connected (TASK-ENF-039, gap 6) |
| REQ-ENF-019 | TASK-ENF-016, partly | Planted defects for reviewers (step 5) |
| REQ-ENF-020 | TASK-ENF-013, 016, 017 | GitHub requiring the check (step 4) |
| REQ-ENF-021 | TASK-ENF-013, 017, 039, 040 (order of connecting) | Connecting a project (TASK-ENF-031); conventions record, baseline and first status were tried on a copy (TASK-ENF-039) |
| REQ-ENF-022 | TASK-ENF-011 (the harness's own parts) | The parts that belong to one project (016 and step 4) |
| REQ-ENF-023 | Not planned here | Gateway, phases 1 to 3 |

## Greenfield Product Engineering (TASK-GPE-001)

Source: the owner's request of 2026-12-30 and `discovery/greenfield-playbook-pack.md` (APR-GPE-001). None is shown to work on a real product until the pilot (G6).

| ID | The harness | Accepted when | Met by |
|---|---|---|---|
| REQ-GPE-001 | takes a new product from raw material to a release decision through one ordered procedure, without repeating the playbooks it runs | K119 has the eight stages and the owner's five decisions; K084 routes a new product to it; CHK-KB-NO-RESTATE passes | K119, K084 |
| REQ-GPE-002 | accounts for every statement in the supplied material | Each statement has one outcome, and only the owner defers or rejects one | REQ-ENG-011, K099 T13 |
| REQ-GPE-003 | prepares a release, also of an existing product, with evidence for each gate | K084 routes a release request to stage 8 of K119, which ends at the owner's authorization | K119 stage 8, K099 T15 |

## Check runs, session limits and production assurance (DESIGN-ENF-003)

Confirmed by the owner with the design on 2026-12-30 (APR-ENF-027), except REQ-ENF-035, which waits for package 5. Source for every entry: the owner's request of 2026-12-30; the Source column gives its milestone. Sections and tests F1 to F26 are in the [design](../design/check-runs-and-production-assurance.md). Kind: F functional, S security, O operational. Status: NOT_STARTED for all but 027 and 036, whose program is built with TASK-ENF-027; 027 still needs a project that uses it (TASK-ENF-031).

| ID | Kind | The system … | Acceptance criterion | Source | Design | Tests |
|---|---|---|---|---|---|---|
| REQ-ENF-027 | F | runs the project's own tests from a plan that the owner approved, and records the outcome of each named test case | Each case of the tables in section 4 gives the stated result | 2 | 4 | F10 to F15, F25 |
| REQ-ENF-028 | S | counts a passed check or test only when it comes from the same workflow run, and a test only when it is in the approved plan | A stored PASSED changes nothing; a stored FAILED still stops the merge; an outcome that the plan does not have is refused | 1, 2 | 4; ADR-006 | F8, F9, F16, F17, F26, F27 |
| REQ-ENF-029 | S | notices every change of a read-only run outside what GOV-AUTH-001 allows, within the repository | Each planted change gives FAIL and names the file; a run without a snapshot fails; an allowed change does not | 3 | 6 | F1, F2 |
| REQ-ENF-030 | F | notices a deleted application file that the approval does not name, and lists other removed objects for the reviewer | A planted deletion gives FAIL; a planted dropped table gives WARN | 3 | 6 | F3, F4 |
| REQ-ENF-031 | F | compares the resources that a run created with its final cleanup report | A resource missing from the report, or no report, gives FAIL | 3 | 6 | F5 |
| REQ-ENF-032 | S | starts an agent session of a role only with the limits of that role | Without the sandbox programs the session does not start; the attempts of F7 are refused; the record says that this is not a boundary | 3 | 6 | F6, F7 |
| REQ-ENF-033 | S | connects a project through one workflow, pinned to a commit, without secrets for project code | The job that runs project code has no secret and a read-only token; the required check is not green when a job before it failed, was cancelled or was skipped | 4 | 5 | F18 to F20; inspection |
| REQ-ENF-034 | F | says whether a release is ready, from its record and the rules due before a release | Each planted gap in a mandatory part gives STOPPED; a gap in a recommended part is listed | 5 | 7 | F21 to F23 |
| REQ-ENF-035 (package 5, not part of the approval) | F | names the objectives of an application only from a requirement with a source and an owner | Package 5: an objective without a source is listed as open and has no result | 5 | 7 | With package 5 |
| REQ-ENF-036 | S | has no access to production | The plan refuses an entry for production or with a credential | 5 | 7 | F20 |
| REQ-ENF-037 | F | lets a release be closed only after a person confirmed the running version and its critical paths | A release without that confirmation cannot be closed | 5 | 7 | F24 |
| REQ-ENF-038 | O | shows for each area what it still needs before it can become ENFORCED | For K037, the list equals the rule map and K100, and the area changes only with the owner's recorded decision | 6 | 8 | Comparison with a second count |

| ID | Planned in (TASK-ENF-) | Still missing after these tasks |
|---|---|---|
| REQ-ENF-027 | 027, 031 | Projects other than the starter. Defect found with TASK-ENF-027, conflicting: section 4 of the design asks for an approver who is no author for every plan, GOV-DOD-011 only for a plan that the change alters. The program follows the design, which is stricter; the text is for the owner to decide |
| REQ-ENF-028 | 025, 026 (texts applied, D-144), 040 (exception for the first status), 042 and 043 (known problems that a check cannot show), 028, 031 | Forged outcomes of the first job (R4). Until 031 no project calls the workflow of 029, so every real output is a preview |
| REQ-ENF-029, 030, 031 | 021; 022; 023 | Blocking, after K100's procedure |
| REQ-ENF-032 | 024 | A real boundary: the gateway |
| REQ-ENF-033 | 029, 030, 031, 032 | Projects other than the starter. The workflow of 029 is built and has not run on GitHub: the owner names the place |
| REQ-ENF-034 | 033, 034, 035 | - |
| REQ-ENF-035 | Not planned | Package 5 |
| REQ-ENF-036 | 027 | Defect found with TASK-ENF-027, not feasible in full: a program cannot recognize every credential. It refuses usual names and known patterns, and the owner reads the plan |
| REQ-ENF-037 | 033, 035 | Checks of the running system (package 5) |
| REQ-ENF-038 | 036, 037, 038 | The other areas |
