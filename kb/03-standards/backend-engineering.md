---
id: K055
title: Backend Engineering
layer: standard
domains: [BE]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 1.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K010, K038, K040]
related: [K030, K041, K046, K047]
sources: [D05 §4, D05 §8, D03 §5, D12 §3D, D12 §3E, discovery/missing-coverage.md GAP-BE]
supersedes: []
---

# Backend Engineering

## Purpose

D05 §4 names backend engineering, caching and data consistency, queues and asynchronous processing, and error handling and reliability as standards a project must have. The corpus only lists them as things to evaluate (D05 §8, D03 §5, D12 §3D–E); it has no positive rules for them (GAP-BE). This standard keeps that assessment and adds four lean rules for the four items the gap names: error-handling strategy, timeouts and retries, job idempotency, and cache invalidation.

Rules that apply here and are not repeated:

| Rule | Topic |
|---|---|
| GOV-PRIN-005 | No queues, caches or other infrastructure without demonstrated need |
| GOV-PRIN-011 | Secure by default; fail securely |
| SEC-ERR-001 | Assessing exceptional conditions and error information disclosure |
| SEC-LOG-001 | What logs must never contain |
| SEC-BASE-005 | Cache isolation and sensitive data in caches (single home for cache *security*) |
| SEC-INTEG-002 | Security of background jobs, queues and integrations |
| SEC-BIZ-001 | Business-logic abuse, including race conditions in workflows |
| QA-API-001 | Documenting and testing timeout, retry and idempotency behaviour |
| AI-ORCH-006 | Retry rules for *agents* (this standard covers application code) |

Measuring performance belongs to K046; monitoring jobs and queues belongs to K047.

## Rules

### BE-ENG-001 · MUST

Assess backend reliability and asynchronous processing, for the parts that exist:

- caching and cache invalidation;
- queues, background processing and scheduled tasks;
- large data processing;
- concurrency, locking, race conditions and duplicate submissions;
- invalid state transitions;
- timeout handling and retry strategies;
- failure recovery and resilience.

- **Concepts:** —
- **Sources:** D05§8; D03§5; D12§3D; D12§3E
- **Origin:** source
- **Status:** approved
- **Verification:** Assessment report has a backend-reliability section covering each applicable item, or marks it NOT_APPLICABLE with a justification.
- **Enforceability:** E-JUDG
- **Checks:** —

### BE-ENG-002 · SHOULD

Define one error-handling strategy for the backend and follow it everywhere: how errors are classified (for example invalid input, failed dependency, internal fault), what each class returns to the caller, and what is logged.

- **Concepts:** —
- **Sources:** D05§4; missing-coverage.md GAP-BE
- **Origin:** new
- **Status:** approved
- **Verification:** Code review (K024) against the documented strategy.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** D05 §4 names "Error handling and reliability" as a standard without content. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### BE-ENG-003 · MUST

Give every call to an external dependency (another service, a third-party API, a remote database) an explicit timeout. Retry only operations that are safe to repeat, because they are idempotent or carry an idempotency key, and retry with backoff and a maximum number of attempts.

- **Concepts:** —
- **Sources:** D03§5; D05§4; missing-coverage.md GAP-BE
- **Origin:** new
- **Status:** approved
- **Verification:** Code review (K024); tests of timeout and retry behaviour (QA-API-001).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** D03 §5 inspects "timeout handling" and "retry strategies"; the positive rule is new (GAP-BE). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### BE-ENG-004 · MUST

Make background jobs and message consumers safe to run more than once: idempotent, or deduplicated, so that a retried or redelivered job does not repeat its effects. A job that keeps failing ends in a visible failure state (for example a dead-letter queue) instead of being dropped silently.

- **Concepts:** —
- **Sources:** D05§4; D05§8; missing-coverage.md GAP-BE
- **Origin:** new
- **Status:** approved
- **Verification:** Code review (K024); a test that runs the same job twice.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Job idempotency is named in GAP-BE. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### BE-ENG-005 · SHOULD

For each cache, record what it holds, what invalidates it (an event or an expiry time), and how stale its data may be.

- **Concepts:** —
- **Sources:** D05§4; D05§8; missing-coverage.md GAP-BE
- **Origin:** new
- **Status:** approved
- **Verification:** Review of the cache inventory in the project's documentation.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** D05 §8 evaluates "Cache invalidation"; the record is new (GAP-BE). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

## Open gaps (GAP-BE)

The sources set no concrete values (timeouts, retry counts, backoff intervals, cache lifetimes), and this standard does not invent them. Projects set them in their own documentation, informed by measurement (K046).
