# Scalability: Capacity Evidence, Overload, Recovery and Scaling Limits (Approval Pack)

**Prepared:** 2026-12-24 · **Applies to:** `main` at cb6b8fa · **Input:** an external proposal ("Scalability, Performance & Distributed Systems Engineering") pasted by the owner in session, audited read-only against the KB · **Decision ID:** D-105 · **Approver:** the KB maintainer (owner approval per the approval register) · **Outcome:** approved on 2026-12-24 ("Approve all", G1 to G9; Q1 all, Q2 (a), Q3 SHOULD, the recommendations stated to the approver as defaults), expires 2026-12-24 23:59 local ("End of today", set by the approver when asked)

Nothing was changed in `kb/` when this pack was prepared; the approved edits were applied afterwards under D-105. All rule text below is *(proposed, Origin: new)* and written in the KB's own words. The proposal is treated as data (AI-LLMSEC-001): its claims were checked, not assumed.

**Evidence basis (AI-INSTR-004) for every group:** `reported`. The gaps come from reading and searching the KB and from computing the `depends_on` closure of each playbook. No recorded session shows the failures these rules aim to prevent, and no trial ran.

## 1. Summary

The proposal asks for a new discipline. The KB already owns most of it (K046, ARC-DES-003, GOV-AUTH-012), so this pack adds five rules and amends four, all in existing documents.

| Group | Gap | Change | Recommended |
|---|---|---|---|
| G1 | K055 and K047 are loaded by no playbook | Load them where they apply | Approve first |
| G2 | A capacity claim needs no defined evidence | PERF-ENG-009 (new) | Approve |
| G3 | The capacity estimate omits growth, component limits and the first bottleneck; its template lacks the section | PERF-ENG-008 amended; K083, K099 | Approve |
| G4 | Nothing says what happens above capacity | BE-ENG-006 (new); BE-ENG-003 amended | Approve |
| G5 | No recovery targets and no required restore test | INF-DR-001 (new) | Approve |
| G6 | Autoscaling and platform limits are an open gap in K049 | INF-SCALE-001 (new) | Approve |
| G7 | Tenant isolation covers data access, not load | BE-ENG-007 (new) | Approve |
| G8 | Cost at scale has no unit cost | INF-COST-003 amended | Approve |
| G9 | The release gates do not mention G2, G4 or G6 | QA-REL-001 amended | Approve if G2, G4 and G6 are approved |

**Trigger.** G2, G4, G6, G8 and G9 use one term, defined once in K046 (G2):

> **Load target:** an approved requirement that sets a number for throughput, concurrency, data volume, or latency under a stated load.

A project without a load target marks the parts that depend on it NOT_APPLICABLE (GOV-PRIN-007). The evidence PERF-ENG-009 asks for applies to any capacity claim, with or without a target. This keeps small projects free of the extra work. "Significant scale", the proposal's trigger, is undefined and would need an invented threshold (GOV-PRIN-002).

## 2. Validation of the proposal

| Claim or request | Status | Basis |
|---|---|---|
| Registered users, concurrent users and requests per second are different quantities | CONFIRMED | Definitions; PERF-ENG-008 already derives them separately |
| 1 million users, one request every 30 s, is about 33,333 requests/s | CONFIRMED | 1,000,000 / 30 = 33,333 |
| The harness needs an entirely separate scalability discipline | FALSE_POSITIVE | K046 is the existing owner; PERF-ENG-008 is applied by K083 step 2 before the ADRs, and GOV-AUTH-012 puts the design record in front of implementation |
| Scalability must be assessed at design time | ALREADY_FIXED | PERF-ENG-008 (D-85), GOV-AUTH-012 (D-64) |
| Theoretical, tested and observed capacity must be told apart | PARTIALLY_CONFIRMED | `ESTIMATE` (PERF-ENG-008) and the K012 evidence levels already do this; the content of a test record is missing (G2) |
| Overload protection is needed as well as scaling | CONFIRMED | No KB text on overload, load shedding or degradation (G4) |
| Adding instances does not fix a database bottleneck | CONFIRMED | S3 |
| AWS recommends testing at production scale | UNVERIFIABLE | Not found on the pages that could be read (section 5); no rule here relies on it |

## 3. Proposed edits

### G1. Load the backend and observability standards

**Problem.** The computed `depends_on` closure of K070 to K083 contains neither K055 nor K047. K055 is reached only through the Supabase profile (K060). A session on any other stack that follows its playbook never loads the timeout, retry, idempotency and money rules (BE-ENG, BE-MONEY), nor the monitoring rules (OBS-MON). K071 areas E and G ask about timeouts, retries and monitoring without loading the standards that own them. This is an existing defect, independent of the proposal.

| Target | Change |
|---|---|
| K071 | New `## Conditional context` table: "The project has a backend, background jobs or external integrations" → K055; "The project runs in a deployed environment" → K047. Area E cites K055 beside K046; area G cites K047 |
| K082 | Conditional row: "The task changes backend code, a background job or an external call" → K055 |
| K083 | Conditional rows: "The design has a backend, background jobs or external integrations" → K055; "The requirements set a load target, or the design stores data" → K049 and K052 |
| K076 | Conditional row: "A requirement sets a load target" → K046 and K055 |

Conditional rows (kb-conventions §5.1) are used instead of `depends_on`, so sessions that do not need these documents do not pay for them.

### G2. Evidence for a capacity claim (K046)

Add the load-target definition from section 1 to K046's Purpose, and this rule:

#### PERF-ENG-009 · MUST

State that a system supports a given load only with a load-test record, or production telemetry obtained under GOV-AUTH-009, that covers that load. The record states:

- the workload: request mix, arrival pattern, concurrent users or connections, and duration;
- the environment, its size and how it differs from production, and the dataset's size and distribution;
- the results: throughput, latency at P50, P95 and P99, and error and timeout rates;
- the use of each resource that can run out (for example CPU, memory, database connections, queue depth);
- the first bottleneck observed, or that none was reached;
- the highest load sustained while the targets were still met.

Report capacity as that highest sustained load, in that environment. Do not extrapolate it to a larger load or a different environment; a figure obtained that way is an `ESTIMATE` (PERF-ENG-008). Where a project has a load target, choose the test types (QA-NFR-001) from its targets and risks, and give a reason for each type left out.

- **Verification:** Each capacity claim cites a record with the six items; the claimed load does not exceed the sustained load in it.
- **Enforceability:** E-STRUCT · **Checks:** —

Load tests need the environment-specific authorization of GOV-AUTH-003. This rule does not grant it.

### G3. Fuller capacity estimate (K046, K083, K099)

**PERF-ENG-008, amended.** Two list items change and one is added (new text in bold):

- the inputs (users, actions per user per day, payload and object sizes, retention period, read/write ratio, peak-to-average factor, **expected growth and the date it is estimated for, and known bursts**), each traced to a requirement ID or labelled `ASSUMPTION` (GOV-EVID-002);
- the derived figures: average and peak requests per second, **database queries per second**, storage at the end of the retention period, bandwidth, and concurrent connections where they matter;
- **for each component on the main request path, its known limit with the source of that limit, or "unknown", and the component expected to run out first;**

The rest of the rule is unchanged.

**K083 step 2** gains: "Where the requirements say nothing about load, record that as an outstanding question (REQ-ENG-007) and do not assume a load."

**K083 completion criteria** gain: "The capacity estimate is recorded (PERF-ENG-008), or the design says why none is needed."

**K099 T6** gains a line: "Capacity estimate (PERF-ENG-008): inputs, derived figures, arithmetic, component limits, or NOT_APPLICABLE with a reason". K083 step 2 already stores this section in the T6 document, but the template does not list it.

### G4. Behaviour above capacity (K055)

#### BE-ENG-006 · MUST

Where the project has a load target, the design states what the system does when demand exceeds capacity:

- which operations are protected, and which are delayed, degraded or refused first;
- where the excess is stopped (for example a rate limit, a bounded queue or a concurrency limit), so that no queue, connection pool or worker pool grows without a bound;
- what a refused caller receives, and when it may retry;
- how the system returns to normal once demand falls.

Test this behaviour above the peak load target, in an environment authorized under GOV-AUTH-003.

- **Verification:** The design record has the four items; a test record shows the protected operations still working above peak load, and recovery afterwards.
- **Enforceability:** E-STRUCT · **Checks:** —

**BE-ENG-003, amended.** The last clause changes (new text in bold): "and retry with **exponential backoff, random jitter** and a maximum number of attempts. **Where calls pass through several layers, retry at one layer only, or cap the total retries, so that retries do not multiply the load on a failing dependency.**"

The KB sets no retry counts or queue sizes (GAP-BE); projects set them.

### G5. Recovery targets and restore test (K049)

#### INF-DR-001 · MUST

For each production data store, record a recovery time objective (how long restoration may take) and a recovery point objective (how much recent data may be lost), each with its source (REQ-ENG-007). A missing target is an outstanding question for the owner, never an invented number. Restore a backup into a separate, non-production environment on a schedule the project records, and compare the measured time and data loss with the targets. Restored personal data keeps the protection it has in production (K050).

Use more than one region only where a recovery, latency or data-location requirement cannot be met in one (ARC-DES-003).

- **Verification:** Each production data store has both targets or an open question, and a dated restore record with measured results.
- **Enforceability:** E-STRUCT · **Checks:** —

SEC-BASE-004 keeps the security of backups (access, exposure, ability to restore). GOV-AUTH-003 forbids real customer data in dynamic tests, so an agent does not run a restore of real data: an authorized human runs it, or the agent uses synthetic data. See question Q2.

### G6. Scaling limits (K049)

#### INF-SCALE-001 · MUST

Where the project has a load target, record for each component that scales, automatically or by hand:

- the signal that triggers scaling, and the minimum and maximum size;
- how long new capacity takes to become useful, and how load is handled until then;
- the platform quotas and limits that cap it, each with its source and check date;
- the load its maximum size puts on each shared dependency (for example database connections, queue consumers or a third-party rate limit), compared with that dependency's limit;
- the cost at maximum size (INF-COST-003).

Set the maximum size so that no shared dependency exceeds its limit.

- **Verification:** Scaling record per component; for each shared dependency, maximum instances × use per instance is at or below its limit.
- **Enforceability:** E-STRUCT · **Checks:** —

K049's Gaps paragraph drops "capacity planning" and points to PERF-ENG-008 and INF-SCALE-001. Infrastructure as code and network design stay open.

### G7. Fairness between tenants (K055)

#### BE-ENG-007 · SHOULD

Where several customer organizations share the same resources, limit what one tenant can consume of each shared resource that can run out, and measure use per tenant, so that one tenant's load does not degrade the others. Record how a tenant that outgrows the shared limits is handled. A single-tenant project marks this NOT_APPLICABLE.

- **Verification:** Limits and per-tenant measurements exist for each shared resource named in the design; a test shows a second tenant's operations still meet their targets while one tenant is at its limit.
- **Enforceability:** E-JUDG · **Checks:** —

Graded SHOULD: many small multi-tenant products run safely without it. Data isolation between tenants remains a MUST under SEC-AUTHZ.

### G8. Unit cost (K052)

**INF-COST-003, amended.** Add at the end: "Where the project has a load target (K046), also give the cost at average and at peak load, and the cost per unit that matters to the business (for example per active user, request, transaction or tenant), using the volumes of the capacity estimate (PERF-ENG-008). Name the cost that grows fastest with load."

### G9. Release gate (K045)

**QA-REL-001, amended.** Add a gate after "performance targets met": "where the project has a load target (K046): peak load demonstrated (PERF-ENG-009), behaviour above peak tested (BE-ENG-006) and scaling limits recorded (INF-SCALE-001);"

The existing gate "backup and recovery requirements validated" already covers G5.

## 4. Version effect

Versions follow kb-conventions §2.1 and assume every group is approved.

| Document | From → To | Why |
|---|---|---|
| K046 | 4.0.0 → 5.0.0 | New MUST (G2); widened MUST (G3) |
| K055 | 2.0.0 → 3.0.0 | New MUST and widened MUST (G4); new SHOULD (G7) |
| K049 | 1.0.1 → 2.0.0 | Two new MUST rules (G5, G6) |
| K052 | 1.0.0 → 2.0.0 | Widened MUST (G8) |
| K045 | 4.0.0 → 5.0.0 | Widened MUST (G9) |
| K083 | 1.2.0 → 2.0.0 | Mandatory step widened (G3); conditional rows (G1) |
| K071, K076, K082 | MINOR | New conditional context section or row (G1) |
| K099 | 1.3.2 → 1.3.3 | Template line for an existing obligation (G3) |

Each playbook that names a rule in its steps also lists it in its Governing rules table and in the skill's `applicable_standards` (CHK-KB-PLAYBOOK-TABLES). `gen_adapters.py` is run afterwards.

## 5. Sources checked (2026-12-24, read-only)

Fetched by a delegated standard-tier agent. Sources support the reasoning; no text is copied into the rules.

| ID | Source | Result | Used in |
|---|---|---|---|
| S1 | sre.google/sre-book/service-best-practices/ | Confirmed: load testing to establish the resource-to-capacity ratio; graceful load shedding | G2, G4 |
| S2 | sre.google/sre-book/addressing-cascading-failures/ | Confirmed: retry budget, randomized exponential backoff, testing capacity limits and the overload failure mode. Testing recovery after overload was seen only in a model summary | G4 |
| S3 | learn.microsoft.com/en-us/azure/architecture/guide/design-principles/scale-out | Confirmed: adding web servers does not help when the database is the bottleneck | G3, G6 |
| S4 | learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling | Confirmed: queues smooth spikes; scaling consumers without bounding their downstream rate moves the overload | G6 |
| S5 | docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/plan-for-disaster-recovery-dr.html | Confirmed: set RTO and RPO from business needs. AWS marks this whitepaper as historical reference | G5 |
| S6 | docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_backing_up_data_periodic_recovery_testing_data.html | Confirmed: periodically restore backups and test them. Same historical marking | G5 |
| S7 | builder.aws.com, "Fairness in multi-tenant systems" (2020) | Confirmed: quotas per tenant or workload | G7 |
| S8 | kubernetes.io, Horizontal Pod Autoscaling | Seen only in a model summary | Not used |
| S9 | AWS, "test systems at production scale" | Not found: one page returned 404, the others read do not contain it | Not used |

## 6. Not proposed

- **A separate standard, playbook or workload schema:** it would give one topic two homes (kb-conventions §5). The design record already holds the workload.
- **THEORETICAL / TESTED / OBSERVED values:** they duplicate `ESTIMATE` and `evidence_level` (K012, K013).
- **Every test type on every project:** PERF-ENG-009 asks for a choice with reasons.
- **A capacity-claim check in K100:** there is no structured record for it to read yet. Consider a report-only check after one pilot of the PERF-ENG-009 record.
- **New K114 entries** (queue load leveling, multi-region, hot keys, cache stampede): K114 is a draft with 7 of 9 entries not fully traced. Finish those first. Only queue load leveling has a source read here (S4).

## 7. Risks

- **More context per session.** G1 loads K055 into most backend work. The conditional rows limit this, and the rules have no effect while unloaded.
- **Unset targets.** Projects may leave a load target unset to avoid the rules. G3 makes a missing target a visible question in each K083 design.
- **Existing projects** gain open items under G5 and the BE-ENG-003 change. They are recorded as findings at the next audit; nothing requires immediate remediation.

## 8. Questions for the approver

- **Q1. Scope.** Approve all, or a subset? Recommended: all. If only part: G1 to G4. G1 is worth approving alone.
- **Q2. Restore tests with real data (G5).** (a) An authorized human runs them and the agent only reads the record (recommended; GOV-AUTH-003 stays unchanged). (b) Synthetic data only, which does not prove that the real backups restore.
- **Q3. G7 grade.** SHOULD (recommended) or MUST?
- **Q4. Expiry.** When does this approval expire (GOV-AUTH-014)?

## 9. Order once approved

1. Branch from `main`; record the decision in this pack and as D-105 in `decision-log.md`.
2. G1, then G2 and G3, then G4 to G8, then G9, with `kb_check.py` at 0 FAIL after each batch (GOV-PRIN-004).
3. Regenerate the adapters; independent read-only review (CQ-REVIEW-007).
4. Merge only at the owner's go-ahead; the decision ID is assigned at merge (GOV-TRC-007).
5. Pilot on one project with a real load target before adding any check.

A rejected group is left out. If G2 is rejected, the load-target definition still goes into K046 when G4, G6, G8 or G9 is approved. If G2, G4 or G6 is rejected, G9 drops the matching item.

## Decisions

**Decision G1 (load K055 and K047; K071, K076, K082, K083):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G2 (PERF-ENG-009, capacity evidence; K046):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G3 (fuller capacity estimate; K046, K083, K099):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G4 (BE-ENG-006 and BE-ENG-003, overload and retries; K055):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G5 (INF-DR-001, recovery targets and restore test; K049):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G6 (INF-SCALE-001, scaling limits; K049):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G7 (BE-ENG-007, tenant fairness; K055):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G8 (INF-COST-003, unit cost; K052):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

**Decision G9 (QA-REL-001, release gate; K045):** ☑ Approve ☐ Reject — *Notes:* "Approve all", 2026-12-24 (D-105)

## Addendum (2026-12-24): fixes from the independent review

**Outcome:** approved on 2026-12-24 ("Approve, end of today", G10 to G12), expires 2026-12-24 23:59 local, set by the approver; applied under D-105.

An independent read-only review (CQ-REVIEW-007, top tier) of 76e08e6 asked for changes: 1 blocking finding (three parts) and 9 non-blocking. It confirmed that the applied text matches the approved groups. The fixes below change text the approver has not seen, so they need their own decision. Evidence basis: `observed` for G10 (closures computed) and `reported` for G11 and G12.

### G10. Load the new rules where they are applied (blocking)

| Target | Conditional context row |
|---|---|
| K076 | The existing load-target row loads K046, **K049** and K055 (QA-REL-001 now needs INF-SCALE-001) |
| K082 | New: "The project has a load target (K046), or the task runs a load test, states a capacity or changes scaling" → K046, K049 |
| K078 | New section: "The project has a load target (K046)" → K046 (needed by INF-COST-003 and INF-SCALE-001). K078 1.0.0 → 1.1.0 |

### G11. Correct unclear wording

| Target | Change |
|---|---|
| K083 step 2 | "and do not assume a load" becomes "; do not invent a load target, and label any assumed input `ASSUMPTION` (PERF-ENG-008)" |
| K083 step 2, Governing rules table, skill block | Step 2 adds: "Where the project has a load target, state the behaviour above capacity (BE-ENG-006) in the same section." BE-ENG-006 is listed in the table and the skill block |
| K045 QA-REL-001 | The gate starts "where the project has a load target for throughput, concurrency or latency (K046)", and "peak load demonstrated (PERF-ENG-009)" adds "in an environment authorized under GOV-AUTH-003, with its differences from production recorded" |
| K055 BE-ENG-006 | "Where the project has a load target (K046)" becomes "Where the project has a load target for throughput, concurrency or latency (K046)", since a data-volume target has no peak load |
| K046 PERF-ENG-009 | "choose the test types (QA-NFR-001)" becomes "choose the load-related test types (QA-NFR-001: performance, load, stress, scalability)" |
| K046 PERF-ENG-008 Verification | Adds the component limits and the expected first bottleneck to what the capacity section must show |
| K055 and K049 Purpose | Name the added topics: overload behaviour and tenant fairness; recovery targets and scaling limits |

### G12. Counts and one version

| Target | Change |
|---|---|
| `README.md` | 469 → 474 rules (415 MUST, 59 SHOULD), in two places; layer 3 from 247 to 252 |
| K071 | 1.1.0 → 2.0.0 instead of MINOR: areas E and G now assess against two more standards, which widens a mandatory step (kb-conventions §2.1, D-88) |

No other version changes: the documents were already bumped on this branch and are not merged.

**Decision G10 (load rules; K076, K078, K082):** ☑ Approve ☐ Reject — *Notes:* "Approve, end of today", 2026-12-24 (D-105)

**Decision G11 (wording; K045, K046, K049, K055, K083):** ☑ Approve ☐ Reject — *Notes:* "Approve, end of today", 2026-12-24 (D-105)

**Decision G12 (README counts, K071 version):** ☑ Approve ☐ Reject — *Notes:* "Approve, end of today", 2026-12-24 (D-105)

### G13. Re-review comments

Four edits stated to the approver in session: QA-REL-001's load-target gate also accepts production telemetry (GOV-AUTH-009); K083 step 2 says "Where BE-ENG-006 applies"; the load-target rows of K082 and K083 also load K055; K099 T6 names behaviour above capacity.

**Decision G13 (K045, K082, K083, K099):** ☑ Approve ☐ Reject — *Notes:* "Fix, then merge", 2026-12-24, expires 23:59 local (D-105)

### Collision with D-104 (2026-12-24)

D-104 (`standards-reachability-pack.md`) reached `main` first and fixes the loading gap of G1 more completely. Its rows replace this pack's general K055 and K047 rows in K071, K082 and K083. The load-target rows (G1, G10, G13), the K076 and K078 rows, and every rule in G2 to G9 are unchanged. Approved in session ("Resolve it").
