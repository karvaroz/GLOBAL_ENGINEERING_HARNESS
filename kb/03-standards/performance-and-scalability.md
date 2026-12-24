---
id: K046
title: Performance and Scalability
layer: standard
domains: [PERF]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 5.0.0
owner: kb-maintainer
last_reviewed: 2026-12-24
depends_on: [K010, K012]
related: [K030, K041, K042, K045, K047, K055, K083, K111, K114, K049, K052]
sources: [C210, C211, C212, C213, D03 §5, D05 §8, D06 §9, D10 §7, D10 §16, decision-log D-85, decision-log D-NEXT]
supersedes: []
---

# Performance and Scalability

## Purpose

This standard covers how performance is measured, where bottlenecks are looked for, and how an optimization is justified and recorded. It consolidates D03 §5, D05 §8, D06 §9 and D10 §7.

Its core is "measure before optimizing": no optimization without a baseline, and no metric that was not measured.

**Load target (D-NEXT).** An approved requirement that sets a number for throughput, concurrency, data volume, or latency under a stated load. Rules that depend on a load target are NOT_APPLICABLE to a project without one (GOV-PRIN-007).

Rules that apply here without being repeated:

| Rule | Topic |
|---|---|
| GOV-EVID-007 | Never fabricate metrics or measurements |
| QA-NFR-001 | Non-functional tests use documented thresholds only; a missing target is recorded, never invented |
| GOV-PRIN-005 | No caches, queues, microservices or other infrastructure without demonstrated need |
| GOV-PRIN-004 | After each batch, compare behaviour against the baseline |
| GOV-PRIN-012 | Never weaken a security control for performance |

Neighbouring standards hold the detail for their own layer: database query performance (indexes, N+1 queries, execution plans, pagination) in K041; frontend rendering and assets in K042; timeouts, retries and failure recovery in K055; runtime performance monitoring in K047.

## Rules

### PERF-ENG-001 · MUST

Measure before optimizing. Establish a performance baseline for the application as a whole, not only for individual functions, before proposing or making any optimization.

- **Concepts:** C210
- **Sources:** D06§9; D10§7; D10§16; D05§8
- **Origin:** source
- **Status:** approved
- **Verification:** A baseline measurement with its method and environment exists before the optimization task starts.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PERF-ENG-002 · MUST

Assess performance on these dimensions, for the components that exist:

- API response times and payload sizes;
- unnecessary or excessive network requests;
- database latency and query efficiency (detailed in K041);
- frontend loading time, rendering performance, bundle and asset sizes, and image optimization;
- CPU and memory consumption;
- caching opportunities;
- background processing and queue requirements;
- latency of external and third-party services;
- concurrent request handling, concurrency and race conditions;
- scalability bottlenecks, including infrastructure bottlenecks.

- **Concepts:** C212
- **Sources:** D03§5; D05§8; D06§9; D10§7
- **Origin:** source
- **Status:** approved
- **Verification:** Performance assessment records each applicable dimension, or why it does not apply.
- **Enforceability:** E-JUDG
- **Checks:** —

### PERF-ENG-003 · MUST

Identify the actual bottleneck and prioritize improvements by their measurable impact.

- **Concepts:** C210
- **Sources:** D10§7; D05§8; D03§5
- **Origin:** source
- **Status:** approved
- **Verification:** Each optimization task names a measured bottleneck.
- **Enforceability:** E-JUDG
- **Checks:** —

### PERF-ENG-004 · MUST

For each proposed optimization, keep an optimization record with:

- the baseline measurement;
- the actual bottleneck and its root cause;
- the proposed change;
- the expected benefit;
- the implementation complexity;
- the security and data-consistency implications;
- whether implementation is justified;
- how the improvement will be measured;
- the actual measured result, after the change;
- the regression risk.

- **Concepts:** C211
- **Sources:** D05§8; D06§9
- **Origin:** source
- **Status:** approved
- **Verification:** Optimization record review; the actual result is filled in before the task reaches VERIFIED.
- **Enforceability:** E-STRUCT
- **Checks:** —

### PERF-ENG-005 · MUST

When a measurement is not available, state that it is missing and recommend how to obtain it: the tool, the environment and the data needed. Do not substitute an estimate for a measurement.

- **Concepts:** C213
- **Sources:** D03§5
- **Origin:** source
- **Status:** approved
- **Verification:** Performance reports label missing measurements and give an acquisition method.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** This rule covers assessments of a running system. A design-time capacity estimate under PERF-ENG-008 is not a measurement and is labelled `ESTIMATE` (D-85).

### PERF-ENG-006 · MUST

Evaluate caching, queues, asynchronous processing and CDN options only where the evidence ARC-DES-003 requires justifies them: a measurement, an incident or a requirement. A capacity estimate counts as a requirement only on the terms of PERF-ENG-008. Introducing any of them is governed by GOV-PRIN-005.

- **Concepts:** C212
- **Sources:** D10§7; D05§8
- **Origin:** source
- **Status:** approved
- **Verification:** Each caching, queue, async or CDN recommendation links to its ARC-DES-003 evidence: a PERF-ENG-004 record, an incident, a requirement ID, or a PERF-ENG-008 estimate that meets that rule's terms.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Statement widened from "a measured bottleneck" to the ARC-DES-003 evidence on 2026-12-22 (D-88, "Approve as recommended"), G2: a new design has nothing to measure yet. Reworded on 2026-12-22 (D-90, "Approve all"), G1, to cite ARC-DES-003 and PERF-ENG-008 instead of restating them: a direct requirement counts, and an `ASSUMPTION`-based estimate counts on PERF-ENG-008's terms.

### PERF-ENG-007 · SHOULD

Avoid premature optimization: do not optimize code that measurements have not shown to be a bottleneck.

- **Concepts:** C210
- **Sources:** D06§9
- **Origin:** source
- **Status:** approved
- **Verification:** Code review (K024): optimizations cite a measured bottleneck.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Graded SHOULD because the source says "Avoid"; D-27 needed an explicit decision to treat a D10 "Avoid" as MUST.

### PERF-ENG-008 · MUST

When a design under K083 sets performance or scale assumptions, record a capacity estimate in the design record:

- the inputs (users, actions per user per day, payload and object sizes, retention period, read/write ratio, peak-to-average factor, expected growth and the date it is estimated for, and known bursts), each traced to a requirement ID or labelled `ASSUMPTION` (GOV-EVID-002);
- the derived figures: average and peak requests per second, database queries per second, storage at the end of the retention period, bandwidth, and concurrent connections where they matter;
- for each component on the main request path, its known limit with the source of that limit, or "unknown", and the component expected to run out first;
- the arithmetic, so that a reviewer can redo it.

Label every derived figure `ESTIMATE`. An estimate whose inputs all trace to approved requirements may serve as the requirement evidence that ARC-DES-003 asks for; one that rests on an `ASSUMPTION` input may not, until that assumption becomes an approved requirement or the approver confirms it in the design approval (GOV-AUTH-012). Once the system runs, replace the estimate with a measurement (PERF-ENG-001). Never cite an estimate as a measurement (PERF-ENG-005).

- **Concepts:** —
- **Sources:** decision-log D-85; discovery/system-design-patterns-pack.md P1
- **Origin:** new
- **Status:** approved
- **Verification:** The design record has a capacity section with traced inputs, labelled outputs, the arithmetic, the component limits and the component expected to run out first; an ADR that cites it as evidence for new infrastructure cites only requirement-traced figures.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve as recommended"). Growth, bursts, database queries, component limits and the first bottleneck added on 2026-12-24 (D-NEXT, "Approve all").

### PERF-ENG-009 · MUST

State that a system supports a given load only with a load-test record, or production telemetry obtained under GOV-AUTH-009, that covers that load. The record states:

- the workload: request mix, arrival pattern, concurrent users or connections, and duration;
- the environment, its size and how it differs from production, and the dataset's size and distribution;
- the results: throughput, latency at P50, P95 and P99, and error and timeout rates;
- the use of each resource that can run out (for example CPU, memory, database connections, queue depth);
- the first bottleneck observed, or that none was reached;
- the highest load sustained while the targets were still met.

Report capacity as that highest sustained load, in that environment. Do not extrapolate it to a larger load or a different environment; a figure obtained that way is an `ESTIMATE` (PERF-ENG-008). Where a project has a load target, choose the load-related test types (QA-NFR-001: performance, load, stress, scalability) from its targets and risks, and give a reason for each type left out.

- **Concepts:** —
- **Sources:** decision-log D-NEXT; discovery/scalability-pack.md
- **Origin:** new
- **Status:** approved
- **Verification:** Each capacity claim cites a record with the six items; the claimed load does not exceed the sustained load in it.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Load tests need the environment-specific authorization of GOV-AUTH-003; this rule does not grant it. Approved by the KB maintainer on 2026-12-24 (D-NEXT, "Approve all").
