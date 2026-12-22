---
id: K046
title: Performance and Scalability
layer: standard
domains: [PERF]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.1.0
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: [K010, K012]
related: [K030, K041, K042, K045, K047, K055, K111]
sources: [C210, C211, C212, C213, D03 §5, D05 §8, D06 §9, D10 §7, D10 §16]
supersedes: []
---

# Performance and Scalability

## Purpose

This standard covers how performance is measured, where bottlenecks are looked for, and how an optimization is justified and recorded. It consolidates D03 §5, D05 §8, D06 §9 and D10 §7.

Its core is "measure before optimizing": no optimization without a baseline, and no metric that was not measured.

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

### PERF-ENG-006 · MUST

Evaluate caching, queues, asynchronous processing and CDN options only where a measured bottleneck justifies them. Introducing any of them is governed by GOV-PRIN-005.

- **Concepts:** C212
- **Sources:** D10§7; D05§8
- **Origin:** source
- **Status:** approved
- **Verification:** Each caching, queue, async or CDN recommendation links to a PERF-ENG-004 record.
- **Enforceability:** E-JUDG
- **Checks:** —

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

### PERF-ENG-008 · SHOULD

A design records the capacity assumptions its requirements imply: expected request rate, data volume and growth, bandwidth, and peak factor. Each is labelled as an estimate and gives its source (a requirement, a stakeholder, comparable usage). These estimates are design inputs, not measurements: PERF-ENG-005 applies as soon as the system or a prototype can be measured, and the estimate is then checked against the measurement.

- **Concepts:** —
- **Sources:** discovery/inbox-2026-12-22-7-pack.md; decision-log D-85
- **Origin:** new
- **Status:** approved
- **Verification:** Design record review (K083 step 2): each capacity figure is labelled as an estimate with its source; performance reports compare it with the measurement once one exists.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve all"), G1; harness note of 2026-12-22 (the System Design playbook asks for scale assumptions, but no rule said how a design-time estimate relates to PERF-ENG-005).
