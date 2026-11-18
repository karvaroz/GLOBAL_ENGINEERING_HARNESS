---
id: K040
title: API Engineering
layer: standard
domains: [API]
scope: universal
modes: [greenfield, brownfield-feature, brownfield-audit]
status: approved
version: 2.0.0
owner: kb-maintainer
last_reviewed: 2026-11-18
depends_on: [K011, K032, K034]
related: [K030, K033, K035, K042, K045, K046, K047, K055]
sources: [C162, D05 §4, D10 §10, D07 §8, D03 §3, discovery/missing-coverage.md GAP-API, decision-log D-64]
supersedes: []
---

# API Engineering

## Purpose

D05 §4 lists "API design" among the standards a project must have, and D10 §10 names an API design skill, but neither says what the standard contains (C162). The rest of the corpus covers APIs from the testing and security side only. This standard fills the design side lightly and points to the existing homes for everything else.

Rules that apply here and are not repeated:

| Rule | Topic |
|---|---|
| QA-API-001 | Document every endpoint and integration (method, auth, schemas, validation, rate limits, timeout, retry, idempotency, logging) and test its failure cases |
| SEC-BASE-014 | API security assessment, mapped to the OWASP API Security Top 10 2023 |
| SEC-INTEG-001 | Webhook authentication and signature verification |
| SEC-ABUSE-001 | Rate limiting and abuse prevention |
| SEC-AUTHZ-001 … 005 | Authorization at resource and operation level |
| GOV-AUTH-008 | Changing a backend contract needs approval that names the change |

API performance (response times, payload size) belongs to K046, API monitoring to K047, and timeouts, retries and idempotency on the server side to K055.

## Rules

### API-ENG-001 · MUST

When a project exposes or consumes APIs, it has a project-specific API design standard, kept in its owner artifact (K017). A project without APIs marks this standard NOT_APPLICABLE.

- **Concepts:** C162
- **Sources:** D05§4; D10§10
- **Origin:** source
- **Status:** approved
- **Verification:** The project's API design standard exists, or a NOT_APPLICABLE justification is recorded.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** D05 §4 item 8, "API design"; D05 §4 also says not to apply standards that are irrelevant to the project. Default owner artifact for a new design: `docs/design/api-contract.md` (DOC-ENG-001, K083; D-64).

### API-ENG-002 · MUST

The project's API design standard records the conventions the project actually uses, found by inspecting the existing APIs, for: resource naming and URL structure; versioning and deprecation; the error response format; pagination, filtering and sorting of collections; idempotency of retried writes; and authentication. Where the existing APIs are inconsistent, record the inconsistency as a finding instead of choosing a convention silently.

- **Concepts:** C162
- **Sources:** missing-coverage.md GAP-API; D05§4
- **Origin:** new
- **Status:** approved
- **Verification:** Review of the project's API design standard against this list.
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** The topics come from the API design gap (versioning, errors, pagination, contract-first). The rule asks the project to record its own conventions; it does not prescribe any. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### API-ENG-003 · MUST

Do not make a breaking change to an API that has consumers outside the change (removing or renaming a field or endpoint, changing a type or meaning, tightening validation) without either a new version or a recorded deprecation period. The approval itself follows GOV-AUTH-008.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-API
- **Origin:** new
- **Status:** approved
- **Verification:** Contract diff review in code review (K024).
- **Enforceability:** E-JUDG
- **Checks:** —
- **Note:** Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### API-ENG-004 · SHOULD

Where the stack supports it, keep a machine-readable contract for each API (for example an OpenAPI document or a GraphQL schema) and check in CI that the implementation matches it.

- **Concepts:** —
- **Sources:** missing-coverage.md GAP-API
- **Origin:** new
- **Status:** approved
- **Verification:** Contract file exists; a CI check compares it with the implementation.
- **Enforceability:** E-TOOL
- **Checks:** —
- **Note:** Contract-first is listed in the API design gap. Approved by Karina Vargas Rios on 2026-11-17 (D-36, W4 batch 2 approval pack).

### API-ENG-005 · MUST

Each data and API contract has one source of truth: the database schema, a schema-validation definition, or a machine-readable API contract. Types that other layers use (server, client, tests) are generated from it or checked against it in CI; they are never written twice by hand.

- **Concepts:** —
- **Sources:** owner's proposal "Global Software Engineering Lifecycle" (2026-11-18); discovery/design-first-lifecycle-pack.md P5; decision-log D-64
- **Origin:** decision
- **Status:** approved
- **Verification:** The design record names the source of truth for each contract; generated types or a CI drift check exist for each derived layer.
- **Enforceability:** E-STRUCT
- **Checks:** —
- **Note:** API-ENG-004 (a machine-readable contract) stays SHOULD for existing APIs. Technology profiles add the how, for example K060 for generated database types. Approved by Karina Vargas Rios on 2026-11-18 (D-64, "approve all").

## Open gaps (GAP-API)

The sources do not define a preferred error format, pagination style, versioning scheme or naming convention. This standard deliberately does not choose one; a project's own standard (API-ENG-001) or a technology profile does.
