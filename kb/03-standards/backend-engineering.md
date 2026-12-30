---
id: K055
title: Backend Engineering
layer: standard
domains: [BE]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 4.0.0
owner: kb-maintainer
last_reviewed: 2026-12-30
depends_on: [K010, K038, K040]
related: [K030, K041, K046, K047, K114, K034, K049]
sources: [D05 §4, D05 §8, D03 §5, D12 §3D, D12 §3E, discovery/missing-coverage.md GAP-BE, decision-log D-85, decision-log D-105, decision-log D-127]
supersedes: []
---

# Backend Engineering

## Purpose

D05 §4 names backend engineering, caching and data consistency, queues and asynchronous processing, and error handling and reliability as standards a project must have. The corpus only lists them as things to evaluate (D05 §8, D03 §5, D12 §3D–E); it has no positive rules for them (GAP-BE). This standard keeps that assessment and adds four lean rules for the four items the gap names: error-handling strategy, timeouts and retries, job idempotency, and cache invalidation. BE-ENG-006 and BE-ENG-007 add overload behaviour and fairness between tenants (D-105).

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

**Monetary value (D-85).** BE-MONEY-001 to 004 apply only where a project moves or stores monetary value (payments, balances, credits, payouts); elsewhere they are NOT_APPLICABLE (GOV-PRIN-007). They assume card details go only to a provider-hosted page or SDK. Handling card data (PCI DSS) is out of scope here and needs its own security review. A write that spans several stores or services follows ARC-DES-012.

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

### BE-ENG-002 · MUST

Define one error-handling strategy for the backend: how errors are classified (for example invalid input, failed dependency, internal fault), what each class returns to the caller, and what is logged. New and changed code follows it. An existing backend starts from what most of its code does; older code known to differ is listed as technical debt (CQ-DEBT-001). The conventions record links to the strategy, which exists from the same moment (CQ-CONV-001). A project without a backend marks this rule NOT_APPLICABLE.

- **Concepts:** —
- **Sources:** D05§4; missing-coverage.md GAP-BE
- **Origin:** new
- **Status:** approved
- **Verification:** Code review (K024) against the documented strategy.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** D05 §4 names "Error handling and reliability" as a standard without content. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack). Mandatory since 2026-12-30 (D-127, conventions pack).

### BE-ENG-003 · MUST

Give every call to an external dependency (another service, a third-party API, a remote database) an explicit timeout. Retry only operations that are safe to repeat, because they are idempotent or carry an idempotency key, and retry with exponential backoff, random jitter and a maximum number of attempts. Where calls pass through several layers, retry at one layer only, or cap the total retries, so that retries do not multiply the load on a failing dependency.

- **Concepts:** —
- **Sources:** D03§5; D05§4; missing-coverage.md GAP-BE
- **Origin:** new
- **Status:** approved
- **Verification:** Code review (K024); tests of timeout and retry behaviour (QA-API-001).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** D03 §5 inspects "timeout handling" and "retry strategies"; the positive rule is new (GAP-BE). Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack). Exponential backoff, jitter and the limit on multiplied retries added on 2026-12-24 (D-105, "Approve all").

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

### BE-ENG-006 · MUST

Where the project has a load target for throughput, concurrency or latency (K046), the design states what the system does when demand exceeds capacity:

- which operations are protected, and which are delayed, degraded or refused first;
- where the excess is stopped (for example a rate limit, a bounded queue or a concurrency limit), so that no queue, connection pool or worker pool grows without a bound;
- what a refused caller receives, and when it may retry;
- how the system returns to normal once demand falls.

Test this behaviour above the peak load target, in an environment authorized under GOV-AUTH-003.

- **Concepts:** —
- **Sources:** decision-log D-105; discovery/scalability-pack.md
- **Origin:** new
- **Status:** approved
- **Verification:** The design record has the four items; a test record shows the protected operations still working above peak load, and recovery afterwards.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by the KB maintainer on 2026-12-24 (D-105, "Approve all").

### BE-ENG-007 · SHOULD

Where several customer organizations share the same resources, limit what one tenant can consume of each shared resource that can run out, and measure use per tenant, so that one tenant's load does not degrade the others. Record how a tenant that outgrows the shared limits is handled. A single-tenant project marks this NOT_APPLICABLE.

- **Concepts:** —
- **Sources:** decision-log D-105; discovery/scalability-pack.md
- **Origin:** new
- **Status:** approved
- **Verification:** Limits and per-tenant measurements exist for each shared resource named in the design; a test shows a second tenant's operations still meet their targets while one tenant is at its limit.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Data isolation between tenants is assessed under SEC-AUTHZ (K034). Approved by the KB maintainer on 2026-12-24 (D-105, "Approve all").

### BE-MONEY-001 · MUST

Where the project moves or stores monetary value, store and compute amounts as integers in the currency's minor unit, or as a fixed-precision decimal type, always together with an ISO 4217 currency code. Never use binary floating point for money. State the rounding rule wherever an amount is divided or converted.

- **Concepts:** —
- **Sources:** decision-log D-85; discovery/system-design-patterns-pack.md P4
- **Origin:** new
- **Status:** approved
- **Verification:** Data-model review (DB-ENG-006); code review (K024).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Candidate E-TOOL: a per-stack lint or schema check for floating-point money columns. Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve as recommended").

### BE-MONEY-002 · MUST

Where the project moves or stores monetary value, record every movement of value in an append-only, double-entry ledger: the entries of each transaction sum to zero per currency. Correct a mistake with a reversing entry, never by updating or deleting an entry. Balances are derived from the ledger, or cached from it and checkable against it.

- **Concepts:** —
- **Sources:** decision-log D-85; discovery/system-design-patterns-pack.md P4
- **Origin:** new
- **Status:** approved
- **Verification:** Data-model review (DB-ENG-006); a test that a transaction with unbalanced entries is rejected; database permissions that deny UPDATE and DELETE on ledger tables.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve as recommended").

### BE-MONEY-003 · MUST

Every request that moves money carries an idempotency key from the point where the user acts through to the payment provider. The key is stored under a uniqueness constraint; a repeated key returns the original result and moves nothing. When a provider call times out, the payment enters an `unknown` state and is resolved by querying the provider, never by sending a new request without the same key. This extends BE-ENG-003 for money.

- **Concepts:** —
- **Sources:** decision-log D-85; discovery/system-design-patterns-pack.md P4
- **Origin:** new
- **Status:** approved
- **Verification:** A test that sends the same request twice and a test of the timeout path; code review.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve as recommended").

### BE-MONEY-004 · MUST

Reconcile the ledger against the external records (provider settlement reports, bank statements) on a stated schedule. Each mismatch becomes a visible record with an owner role and a resolution; it is never adjusted silently. The schedule and the owner role are recorded in the project's owner artifact.

- **Concepts:** —
- **Sources:** decision-log D-85; discovery/system-design-patterns-pack.md P4
- **Origin:** new
- **Status:** approved
- **Verification:** The reconciliation job exists and runs on its schedule, with an alert on failure (K047); its mismatch records are reviewed.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-12-22 (D-85, "Approve as recommended").

## Open gaps (GAP-BE)

The sources set no concrete values (timeouts, retry counts, backoff intervals, cache lifetimes), and this standard does not invent them. Projects set them in their own documentation, informed by measurement (K046).
