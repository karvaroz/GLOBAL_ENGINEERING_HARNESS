# System design: capacity estimates, distributed-patterns reference, money and multi-store consistency, Approval Pack

**Prepared:** 2026-12-22 · **Applies to:** `main` at 77c2109 · **Decision ID if approved:** D-78, renumbered D-85 at merge (D-78 to D-84 were taken on `main`) · **Approver:** the KB maintainer · **Outcome:** ☑ approved 2026-12-22 as D-78, now D-85 ("Approve as recommended": P1–P4; U1 all, U2 (a) K055 section, U3 yes, U4 card data out of scope), expires 2026-12-22 23:59 local ("End of today", set by the approver when asked). Transcribed in session under GOV-AUTH-014; granted_at is the system clock (2026-12-22T15:01-05:00), the message time was not available

The owner asked (2026-12-22) how to bring what the repository `liquidslr/system-design-notes` offers into the
harness, and then to draft the proposal. This pack proposes changes; you decide them. Nothing in `kb/` has been
changed.

**What the repository is (checked 2026-12-22 via the GitHub API, read-only):** chapter notes on *System Design
Interview — An Insider's Guide*, volumes 1 and 2 (A. Xu, S. Lam). 28 chapters: three on method (scaling, rough
capacity estimates, a 4-step interview framework) and 25 worked designs (rate limiter, consistent hashing,
key-value store, unique IDs, message queue, metrics, payments, digital wallet, stock exchange and others), plus a
reading list of primary papers. Last push 2026-08-12. **No licence** (`license: null`), and the content summarises
a copyrighted book.

**Consequence for this pack:** the KB copies no text or diagrams from the repository or the book. The repository
is used only as a discovery index that pointed to topics and to primary sources. Every rule below is written in
the KB's own words; every reference entry (P3) cites primary sources (papers, vendor or author documentation),
which are verified before they are written (V1–V9).

**How this was checked (2026-12-22):** read K083 1.0.0 (procedure steps 1–8, governing rules), K030 (ARC-DES-001…011,
in particular ARC-DES-003), K046 (PERF-ENG-001…007), K055 (BE-ENG-001…005), K112 (reference entry format),
`kb-conventions.md` §2.1 and §3, the API-ENG rules on idempotency and rate limits, SEC-ABUSE-001's place in the
API table, and the harness inbox. One inbox note was recorded in this session for P1 (gap, PERF-ENG-005).
Searched `kb/03-standards` and `kb/02-lifecycle` for "ledger", "reconcil", "double-entry", "money": no hits.

## Already covered (no change)

| Topic in the repository | Covered by |
|---|---|
| 4-step design framework (scope, high-level design, deep dive, wrap-up) | K083 procedure (stricter: domain, ADRs, data, API, security, UI, cross-check, approval) |
| Timeouts, retry with backoff, idempotency keys on retried calls | BE-ENG-003, API-ENG (idempotency of retried writes), QA-API-001 |
| Idempotent consumers, dead-letter queues | BE-ENG-004 |
| Cache invalidation | BE-ENG-005 |
| Rate limiting as abuse prevention | SEC-ABUSE-001 |
| Add a cache, queue or CDN only with evidence | ARC-DES-003, PERF-ENG-006 |
| Metrics, monitoring, alerting | K047 |
| The 20-odd product designs (video, maps, chat, crawler, …) | Not imported: interview material, not engineering rules (AI-SKILL-003) |

## Gaps

- **G1 — design-time capacity.** K083 step 2 asks for "the performance and scale assumptions the requirements set"
  but no rule says how to produce them. PERF-ENG-005 forbids substituting an estimate for a measurement, which
  leaves greenfield design (where nothing can be measured yet) without a lawful way to size anything.
  ARC-DES-003 accepts "a requirement" as evidence for new infrastructure, but nothing turns a requirement into a
  number an ADR can cite.
- **G2 — pattern choices.** K083 records decisions as ADRs but gives no shared list of the standard options for
  recurring distributed-systems decisions (partitioning, ID generation, delivery semantics, multi-store
  consistency). Each design re-derives them, and ADRs omit the options they rejected.
- **G3 — money and multi-store writes.** The KB has no rule for systems that move or store monetary value
  (ledger, reconciliation, end-to-end idempotency) and none that requires a write spanning several stores or
  services to name its consistency mechanism.

## P1. Capacity estimate at design time (closes G1)

### K046: new PERF-ENG-008 · MUST *(proposed, Origin: new)* — MAJOR 1.x → 2.0.0 (new MUST)

When a design under K083 sets performance or scale assumptions, record a capacity estimate in the design record:

- the inputs (users, actions per user per day, payload and object sizes, retention period, read/write ratio,
  peak-to-average factor), each traced to a requirement ID or labelled `ASSUMPTION` (GOV-EVID-002);
- the derived figures: average and peak requests per second, storage at the end of the retention period,
  bandwidth, and the number of concurrent connections where relevant;
- the arithmetic, so a reviewer can redo it.

Every derived figure is labelled `ESTIMATE`. An estimate whose inputs all trace to approved requirements may serve
as the requirement evidence ARC-DES-003 asks for; one that rests on `ASSUMPTION` inputs may not, until the
assumptions are confirmed. Once the system runs, the estimate is replaced by a measurement (PERF-ENG-001), and an
estimate is never cited as a measurement.

- **Verification:** the design record has a capacity section with traced inputs, labelled outputs and the
  arithmetic; an ADR that cites it for new infrastructure cites only requirement-traced figures.
- **Enforceability:** E-STRUCT · **Checks:** — (candidate: a K099 T6/T7 template section, then a structural check)

### K046: PERF-ENG-005 note (PATCH, no new obligation)

Add: "This rule covers assessments of a running system. A design-time capacity estimate under PERF-ENG-008 is not
a measurement and is labelled `ESTIMATE`."

### K083: step 2 wording (PATCH)

Step 2 gains: "Record the capacity estimate (PERF-ENG-008) before the ADRs that depend on it." PERF-ENG-008 is added
to the governing-rules table. K046 is already in `depends_on`.

## P2. Multi-store consistency (part of G3; applies beyond money)

### K030: new ARC-DES-012 · MUST *(proposed, Origin: new)* — MAJOR (new MUST)

A write that must change more than one data store or service consistently states its consistency mechanism in an
ADR: a single local transaction (preferred where the data can live together), two-phase commit, try-confirm/cancel,
or a saga with compensating actions. For each step, the ADR names its compensation (or why none is needed), what
happens when the coordinator fails mid-way, and the state a user sees in the meantime. "Eventually consistent"
without a named mechanism is not a mechanism.

- **Verification:** ADR review (ARC-ADR-001); ARC-DES-011 cross-check finds the cross-store write in the data model
  and the ADR.
- **Enforceability:** E-JUDG · **Checks:** —

## P3. New reference K114 `kb/08-references/distributed-design-patterns.md` (closes G2)

A reference document with no rules, like K112. It lists the standard options for recurring decisions so that a
K083 step-2 ADR can name the entry and the options it rejected. Entries are written in the KB's own words from
primary sources only.

**Entry format** (adapted from K112): ID (`category/pattern-name`), Decision it answers, Options, Trade-offs, When
to use, When not to use, Failure modes, Related KB rules, Sources (one line per URL with the claim it supports),
Status (`verified` / `needs-review`), Last reviewed.

**Usage rules** (same stance as K112): an entry informs an ADR, it never justifies new infrastructure on its own
(ARC-DES-003 still needs evidence) and it is never cited as a rule a design breaks (GOV-PRIN-018). New entries
come from a harness note and a reviewed KB change.

**Initial entries** (source to verify in brackets):

| ID | Decision it answers | Primary sources |
|---|---|---|
| `partitioning/consistent-hashing` | How keys map to nodes so that adding a node moves few keys | Karger et al. 1997 (V1); Dynamo paper (V2) |
| `partitioning/range-vs-hash` | Range partitioning (ordered scans, hotspot risk) or hash (even spread, no range scans) | Bigtable paper (V3); Dynamo (V2) |
| `replication/quorum` | N, W, R choice and what it guarantees; sloppy quorum and hinted handoff | Dynamo (V2) |
| `ids/distributed-id-generation` | Database sequence, UUID (v4 / v7), or time-ordered (Snowflake-style) IDs | RFC 9562 (V4); Twitter Snowflake announcement (V5) |
| `traffic/rate-limit-algorithms` | Token bucket, leaky bucket, fixed window, sliding window; where to enforce | IETF draft on RateLimit headers (V6); provider docs as needed |
| `messaging/delivery-semantics` | At-most-once, at-least-once with idempotent consumer, effectively-once | Kafka documentation on delivery semantics (V7); links BE-ENG-004 |
| `feeds/fan-out-write-vs-read` | Precompute per-reader timelines or assemble on read; hybrid for high-fan-out producers | to be sourced (V8); stays `needs-review` until a primary source is found |
| `consistency/distributed-transactions` | 2PC, try-confirm/cancel, saga | Garcia-Molina & Salem 1987, "Sagas" (V9); links ARC-DES-012 |
| `data/event-sourcing-and-cqrs` | Store events as the source of truth; separate read models | M. Fowler, bliki "EventSourcing" and "CQRS" (V9) |

Catalog, `depends_on: []`, `related: [K030, K046, K055, K083]`. K083 step 2 gains one sentence: "Where a decision
matches a K114 entry, the ADR names the entry and the options it rejected." A K100 field check (like
CHK-KB-UXREF) is optional; see U3.

## P4. Money handling (rest of G3) — K055 new section "Monetary value"

Scope: projects that move or store monetary value (payments, balances, credits, payouts). Elsewhere these rules are
NOT_APPLICABLE (GOV-PRIN-007). All four are *(proposed, Origin: new)*. K055 MAJOR (new MUSTs).

### BE-MONEY-001 · MUST

Store and compute monetary amounts as integers in the currency's minor unit, or as a fixed-precision decimal type,
always together with an ISO 4217 currency code. Never use binary floating point for money. State the rounding rule
where an amount is divided or converted.

- **Verification:** data-model review (DB-ENG-006); code review. · **Enforceability:** E-JUDG (candidate E-TOOL: a
  linter or schema check for float money columns, per stack)

### BE-MONEY-002 · MUST

Record every movement of value in an append-only, double-entry ledger: each transaction has entries whose amounts
sum to zero per currency. Correct a mistake with a reversing entry, never by updating or deleting an entry. Balances
are derived from the ledger, or cached from it and checkable against it.

- **Verification:** data-model review; a test that a transaction with unbalanced entries is rejected; database
  permissions that deny UPDATE and DELETE on ledger tables (DB-ENG). · **Enforceability:** E-STRUCT

### BE-MONEY-003 · MUST

Every request that moves money carries an idempotency key from the point the user acts through to the payment
provider. The key is stored under a uniqueness constraint; a repeated key returns the original result and moves
nothing. When a provider call times out, the payment enters an `unknown` state and is resolved by querying the
provider, never by sending a new request without the same key. This extends BE-ENG-003 for money.

- **Verification:** a test that sends the same request twice and a test of the timeout path; code review.
- **Enforceability:** E-JUDG

### BE-MONEY-004 · MUST

Reconcile the ledger against the external records (provider settlement reports, bank statements) on a stated
schedule. Each mismatch becomes a visible record with an owner role and a resolution; it is never adjusted silently.
The schedule and the owner role are in the project's owner artifact.

- **Verification:** the reconciliation job exists, runs on schedule (K047 alert on failure), and its mismatch
  records are reviewed. · **Enforceability:** E-STRUCT

**Not in this pack:** card-data handling (PCI DSS). The rules assume card details go only to a provider-hosted page
or SDK; a project that touches card data needs its own security review (U4).

## Facts to verify before P3 is written

| ID | Source | Verify |
|---|---|---|
| V1 | Karger et al., "Consistent Hashing and Random Trees", STOC 1997 | Citation and a stable URL |
| V2 | DeCandia et al., "Dynamo: Amazon's Highly Available Key-value Store", SOSP 2007 | URL (allthingsdistributed.com) and the sections used: partitioning, quorum, hinted handoff |
| V3 | Chang et al., "Bigtable", OSDI 2006 | URL; range partitioning into tablets |
| V4 | RFC 9562 (UUID, including v7) | Current RFC status |
| V5 | Twitter engineering post announcing Snowflake (2010) | Still reachable, or an archived copy |
| V6 | IETF HTTPAPI "RateLimit header fields" draft | Current draft number and status |
| V7 | Apache Kafka documentation, "Message Delivery Semantics" | Current URL and wording |
| V8 | Fan-out on write vs read | A primary source exists; else the entry stays `needs-review` |
| V9 | Garcia-Molina & Salem, "Sagas", SIGMOD 1987; Fowler bliki pages | URLs |

## Verification results (2026-12-22, read-only)

Fetched by a delegated read-only agent (standard tier); PDFs could not be read as text in this environment (no PDF
text extractor installed, none installed under this approval). Claims not confirmed in source text keep their entry
at `needs-review` (K112 convention).

| ID | Result |
|---|---|
| V1 | Not verified: no reachable copy found. Entry cites Dynamo §4.2 as well; `needs-review` |
| V2 | Reachable (allthingsdistributed.com PDF); passages not readable here; `needs-review` |
| V3 | Reachable (research.google page confirms title, authors, OSDI 2006 pp. 205–218); tablet passage not read; `needs-review` |
| V4 | Confirmed: RFC 9562, Proposed Standard, May 2024, obsoletes RFC 4122, defines UUID version 7 (Unix epoch time-based) |
| V5 | Partly: github.com/twitter-archive/snowflake (archived 2021) confirms "a network service for generating unique ID numbers at high scale", initial version 2010; the 64-bit layout is not stated there; `needs-review` |
| V6 | Confirmed: draft-ietf-httpapi-ratelimit-headers-12 (2026-11-20), active Internet-Draft, not an RFC |
| V7 | Confirmed: Kafka 4.4 design docs at https://kafka.apache.org/44/design/design/ (fetched OK; the doubled path is the site's own), "Message Delivery Semantics" (at most once, at least once, exactly once; idempotent producer since 0.11.0.0, the broker assigning a producer ID and deduplicating by sequence number). The unversioned URL is a JavaScript redirect; cite the versioned page |
| V8 | No primary source found; entry `needs-review` |
| V9 | Fowler EventSourcing (2005, no longer updated) and CQRS (2011, warns of added complexity) confirmed; Sagas PDF reachable at cs.cornell.edu but a scan with no text layer; `needs-review` for the saga part |

## Questions for the approver

- **U1 — scope.** Approve all of P1–P4, or a subset? Recommended: all; P1 and P2 are small and P3 is the main value.
  If only one: P1, since it resolves the PERF-ENG-005 tension that greenfield design hits today.
- **U2 — P4 location.** (a) New section in K055 (recommended: four rules, no new document). (b) A separate standard
  K115 "Financial transactions", if you expect it to grow (payouts, tax, multi-currency).
- **U3 — K114 check.** Add a K100 structural check for entry fields, like CHK-KB-UXREF? Recommended: yes, it is a few
  lines in `kb_check.py` and keeps the reference honest.
- **U4 — PCI DSS.** Leave card data out (recommended), or open a gap for a payment-security profile later?

## Implementation order once approved

1. V1–V9 checked read-only; results recorded in this pack.
2. P1 + P2: K046, K030, K083 edits; concept register rows if new concepts are added; catalog and adapters regenerated
   (`gen_adapters.py`); `kb_check.py` passes.
3. P4: K055 section.
4. P3: K114 from verified sources only; catalog entry; optional check (U3).
5. Independent read-only review (CQ-REVIEW-007), re-review after fixes, D-85 entry in `decision-log.md`.

## Addendum (2026-12-22, after implementation)

The KB was changed under D-85; see the D-85 entry in `decision-log.md`. Deviations from this pack:

- **K114 stays `draft` 0.1.0.** 7 of its 9 entries could not be traced to their sources (see "Verification results"), and kb-conventions §2.1 item 3 forbids `approved` while text is marked for re-check, unless the gap is accepted in the gap register. That acceptance is the approver's decision and was not given. K114 becomes `approved` when its entries are verified, or when the approver accepts the gap.
- **K083 loads K114 only through a `## Conditional context` row** (kb-conventions §5.1), not `depends_on`, so the approved K083 does not depend on a draft document.
- **K083 went from 1.0.0 to 1.1.0 (MINOR), not PATCH.** It gains rows in its Governing rules table and a procedural sentence. Step 2 names where the capacity estimate goes: a "Capacity estimate" section in `docs/design/domain-model.md`.
- **PERF-ENG-008 says who confirms an `ASSUMPTION`:** it must become an approved requirement, or the approver confirms it in the design approval.
- **The tension between PERF-ENG-006 and ARC-DES-003 / PERF-ENG-008** is outside D-85. It was recorded as a harness note.
