---
id: K114
title: Distributed Design Pattern Reference
layer: reference
domains: [ARC, PERF, BE]
scope: universal
modes: [greenfield, brownfield-feature]
status: draft
version: 0.1.0
owner: kb-maintainer
last_reviewed: 2026-12-22
depends_on: []
related: [K030, K046, K055, K083]
sources: [decision-log D-85, discovery/system-design-patterns-pack.md]
supersedes: []
---

# Distributed Design Pattern Reference

## Purpose

This document lists the standard options for decisions that recur when a system is spread over several machines or stores, so that a design under K083 starts from known options and its ADR can name the options it rejected. It has no rules of its own.

## Usage

- An entry informs an ADR (ARC-ADR-001). It never justifies new infrastructure on its own: ARC-DES-003 still needs evidence, and PERF-ENG-008 says when an estimate can count as that evidence.
- K083 step 2 says how an ADR cites an entry.
- A finding may cite an entry as supporting evidence, but never as the rule a design breaks (GOV-PRIN-018).
- When a cited entry is `needs-review`, the ADR or finding says so.
- Entries are written in the KB's own words from primary sources: papers, standards and the builders' own documentation. The KB copies no text or diagrams from books or course notes; those may only point to a primary source (D-85).
- New entries come from a harness note and a reviewed KB change.

## Entry format

Each entry is a level-3 heading with its ID (`category/pattern-name`), followed by these fields in this order. CHK-KB-DPREF (K100) checks them.

| Field | Content |
|---|---|
| Pattern | Plain name |
| Decision it answers | The design question, in one sentence |
| Options | The standard choices |
| Trade-offs | What each option gains and costs |
| When to use | Conditions that favour the usual choice |
| When not to use | Conditions that make it a poor fit |
| Failure modes | What goes wrong in practice |
| Related KB rules | Rule IDs that apply when the decision is made |
| Evidence type | `published-primary`, `published-secondary` or `inspected`, as in K112 |
| Status | `verified`: every claim traced to a cited source on the review date. `needs-review`: not yet traced, or a source changed |
| Last reviewed | YYYY-MM-DD. Entries older than 12 months are reported for review |
| Sources | One line per URL, with the claim it supports |
| Evidence and caveats | What was and was not verified |

Text that no cited source states is marked *(guidance)*; `verified` applies to the rest.

## Index

| Category | Entries |
|---|---|
| consistency | `consistency/distributed-transactions` |
| data | `data/event-sourcing-and-cqrs` |
| feeds | `feeds/fan-out-write-vs-read` |
| ids | `ids/distributed-id-generation` |
| messaging | `messaging/delivery-semantics` |
| partitioning | `partitioning/consistent-hashing`, `partitioning/range-vs-hash` |
| replication | `replication/quorum` |
| traffic | `traffic/rate-limit-algorithms` |

## Entries

### consistency/distributed-transactions

- **Pattern:** Distributed transactions: two-phase commit, try-confirm/cancel, saga
- **Decision it answers:** How a write that must change several stores or services stays consistent.
- **Options:** A single local transaction, by keeping the data together; two-phase commit through a coordinator; try-confirm/cancel (reserve, then confirm or release); a saga of local transactions, each with a compensating transaction that undoes it.
- **Trade-offs:** A local transaction is simplest and strongest. Two-phase commit gives atomicity but blocks participants while the coordinator is unavailable. Try-confirm/cancel and sagas avoid long locks, but other readers see intermediate states and every step needs a compensation. *(guidance)*
- **When to use:** Prefer a local transaction whenever the data can live in one store; choose a saga for long-running, multi-service workflows. *(guidance)*
- **When not to use:** A saga where an intermediate state would be harmful to show or act on, unless that state is hidden or locked. *(guidance)*
- **Failure modes:** A compensation that itself fails; a coordinator that crashes mid-way; a step retried without idempotency (BE-ENG-004). *(guidance)*
- **Related KB rules:** ARC-DES-012, BE-ENG-003, BE-ENG-004, BE-MONEY-003
- **Evidence type:** `published-primary`
- **Status:** `needs-review`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://www.cs.cornell.edu/andru/cs711/2002fa/reading/sagas.pdf: Garcia-Molina and Salem, "Sagas", SIGMOD 1987 (reachable; a scan with no text layer, not read)
- **Evidence and caveats:** The Sagas paper was reachable on 2026-12-22 but could not be read as text in the review environment; no claim here is traced yet.

### data/event-sourcing-and-cqrs

- **Pattern:** Event sourcing and CQRS
- **Decision it answers:** Whether to store the current state, or the sequence of changes, as the source of truth, and whether reads and writes share one model.
- **Options:** Store current state (the default); event sourcing, where every change to state is captured as an event object; CQRS, a different model for updates than for reads; the two combined.
- **Trade-offs:** Event sourcing keeps the full history of changes, and CQRS lets reads and writes be shaped separately *(guidance)*. Fowler warns that for most systems CQRS adds risky complexity.
- **When to use:** History and audit of every change are requirements, or read and write needs differ sharply. *(guidance)*
- **When not to use:** Fowler: for most systems CQRS adds risky complexity. Limit it to the parts of a system that need it. *(guidance)*
- **Failure modes:** Read models that lag the event log; event schemas that change without a migration plan. *(guidance)*
- **Related KB rules:** ARC-ADR-001, ARC-DES-003, BE-MONEY-002
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://martinfowler.com/eaaDev/EventSourcing.html: captures all changes to application state as a sequence of events (2005, marked by the author as no longer updated)
  - https://martinfowler.com/bliki/CQRS.html: uses a different model to update information than to read it; warns that for most systems it adds risky complexity (2011)
- **Evidence and caveats:** Both pages fetched 2026-12-22 and their core definitions confirmed. The Event Sourcing page is draft material the author no longer updates.

### feeds/fan-out-write-vs-read

- **Pattern:** Fan-out on write vs fan-out on read
- **Decision it answers:** Whether a reader's feed is precomputed when content is written, or assembled when it is read.
- **Options:** Fan-out on write (push each item to every follower's feed); fan-out on read (merge followed sources at read time); a hybrid that pulls on read for producers with very many followers.
- **Trade-offs:** Write-time fan-out makes reads fast but multiplies writes for popular producers; read-time fan-out keeps writes cheap but makes reads slower. *(guidance)*
- **When to use:** Decide from the capacity estimate (PERF-ENG-008): the read/write ratio and the follower distribution. *(guidance)*
- **When not to use:** Do not build either before the requirements show a feed at a scale that needs it (ARC-DES-003). *(guidance)*
- **Failure modes:** Write storms from high-follower producers; stale feeds after unfollow or deletion. *(guidance)*
- **Related KB rules:** PERF-ENG-008, ARC-DES-003, BE-ENG-005
- **Evidence type:** `published-primary`
- **Status:** `needs-review`
- **Last reviewed:** 2026-12-22
- **Sources:**
- **Evidence and caveats:** No primary source found on 2026-12-22: the evidence type names the kind of source required, not one held. The entry stays `needs-review` until one is cited.

### ids/distributed-id-generation

- **Pattern:** Distributed ID generation
- **Decision it answers:** How unique IDs are generated when several nodes create records.
- **Options:** A database sequence; random UUIDs (version 4); time-ordered UUIDs (version 7, based on Unix epoch time); a dedicated ID service such as Twitter's Snowflake.
- **Trade-offs:** A sequence is simple but ties ID creation to one database. Random UUIDs need no coordination but index poorly. Time-ordered IDs sort by creation time. *(guidance)*
- **When to use:** Prefer the database's own mechanism until several writers need IDs independently. *(guidance)*
- **When not to use:** Do not expose sequential IDs where guessing the next one is a risk (GOV-PRIN-011). *(guidance)*
- **Failure modes:** Clock skew in time-based schemes; collisions from a badly seeded generator. *(guidance)*
- **Related KB rules:** DB-ENG-006, ARC-ADR-001
- **Evidence type:** `published-primary`
- **Status:** `needs-review`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://www.rfc-editor.org/info/rfc9562: RFC 9562, Proposed Standard (May 2024), obsoletes RFC 4122, defines UUID version 7 as Unix epoch time-based
  - https://github.com/twitter-archive/snowflake: "a network service for generating unique ID numbers at high scale", first released 2010, archived 2021
- **Evidence and caveats:** RFC 9562's status and version 7 confirmed on 2026-12-22. Version 4 being random, and Snowflake's ID layout, were not traced; the entry stays `needs-review` until they are.

### messaging/delivery-semantics

- **Pattern:** Message delivery semantics
- **Decision it answers:** What a producer and consumer guarantee when a message or an acknowledgement is lost.
- **Options:** At most once (messages may be lost but are never redelivered); at least once (never lost, may be redelivered); exactly once (each message processed once). Kafka's producer offers an idempotent delivery option, where the broker deduplicates by producer ID and sequence number.
- **Trade-offs:** At most once can lose data; at least once needs consumers that tolerate duplicates; exactly once depends on support across producer, broker and consumer. *(guidance)*
- **When to use:** At least once with an idempotent consumer is the usual default (BE-ENG-004). *(guidance)*
- **When not to use:** Do not claim exactly-once across a boundary the broker does not control, such as an external API call. *(guidance)*
- **Failure modes:** Duplicate side effects from a non-idempotent consumer; silent loss under at-most-once. *(guidance)*
- **Related KB rules:** BE-ENG-004, BE-MONEY-003
- **Evidence type:** `published-primary`
- **Status:** `verified`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://kafka.apache.org/44/design/design/#message-delivery-semantics: defines at most once, at least once and exactly once; idempotent producer since 0.11.0.0, deduplicated by producer ID and sequence number
- **Evidence and caveats:** Fetched 2026-12-22 (Kafka 4.4 docs). The unversioned documentation URL is a JavaScript redirect; cite a versioned page.

### partitioning/consistent-hashing

- **Pattern:** Consistent hashing
- **Decision it answers:** How keys map to nodes so that adding or removing a node moves only a small share of keys.
- **Options:** Modulo hashing (`hash(key) mod N`); consistent hashing on a ring; consistent hashing with virtual nodes for a more even spread.
- **Trade-offs:** Modulo hashing remaps almost every key when N changes; a ring moves only the keys next to the changed node; virtual nodes even out load at the cost of more metadata. *(guidance)*
- **When to use:** Nodes join and leave while the system runs, and a remap would be costly. *(guidance)*
- **When not to use:** A managed store already partitions the data for you. *(guidance)*
- **Failure modes:** Hot keys that no hashing spreads; uneven load without virtual nodes. *(guidance)*
- **Related KB rules:** PERF-ENG-008, ARC-DES-003
- **Evidence type:** `published-primary`
- **Status:** `needs-review`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf: DeCandia et al., "Dynamo", SOSP 2007 (reachable; partitioning section not read)
- **Evidence and caveats:** No reachable copy of Karger et al. (STOC 1997) was found on 2026-12-22, and the Dynamo PDF could not be read as text there. No claim is traced yet.

### partitioning/range-vs-hash

- **Pattern:** Range partitioning vs hash partitioning
- **Decision it answers:** Whether data is split across nodes by key ranges or by a hash of the key.
- **Options:** Range partitioning (keys kept in order, split into ranges); hash partitioning (keys spread by hash).
- **Trade-offs:** Ranges allow ordered scans but risk hotspots on sequential keys; hashing spreads load evenly but loses range scans. *(guidance)*
- **When to use:** Ranges when queries scan ordered keys; hashing when access is by single key. *(guidance)*
- **When not to use:** Ranges with monotonically increasing keys, such as timestamps, unless the key is salted. *(guidance)*
- **Failure modes:** A single hot range; rebalancing that moves large amounts of data. *(guidance)*
- **Related KB rules:** DB-ENG-006, PERF-ENG-008
- **Evidence type:** `published-primary`
- **Status:** `needs-review`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://research.google/pubs/bigtable-a-distributed-storage-system-for-structured-data/: Chang et al., "Bigtable", OSDI 2006, pp. 205–218 (title and venue confirmed; tablet passage not read)
- **Evidence and caveats:** Bigtable's row ordering and tablet partitioning were not read on 2026-12-22.

### replication/quorum

- **Pattern:** Quorum replication
- **Decision it answers:** How many replicas must acknowledge a write (W), and answer a read (R), out of N.
- **Options:** Choose N, W and R; when R + W > N, read and write sets overlap. Sloppy quorum with hinted handoff keeps writes available when replicas are down.
- **Trade-offs:** Larger W or R gives stronger consistency at higher latency and lower availability; a sloppy quorum trades consistency for availability. *(guidance)*
- **When to use:** Running your own replicated store. Most projects use a managed database whose replication is already defined. *(guidance)*
- **When not to use:** When the managed store's documented guarantees already meet the requirements. *(guidance)*
- **Failure modes:** Conflicting versions after a partition; hinted writes lost with the node that held them. *(guidance)*
- **Related KB rules:** ARC-ADR-001, ARC-DES-012
- **Evidence type:** `published-primary`
- **Status:** `needs-review`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf: DeCandia et al., "Dynamo", SOSP 2007 (reachable; quorum and hinted-handoff sections not read)
- **Evidence and caveats:** The Dynamo PDF could not be read as text on 2026-12-22.

### traffic/rate-limit-algorithms

- **Pattern:** Rate-limit algorithms
- **Decision it answers:** How a service limits request rates, and how it tells clients about the limit.
- **Options:** Token bucket; leaky bucket; fixed window counter; sliding window log or counter. The IETF HTTPAPI draft defines `RateLimit-Policy` and `RateLimit` response header fields to advertise limits.
- **Trade-offs:** Token buckets allow bursts up to a size; fixed windows are simple but allow double bursts at window edges; sliding windows are smoother but cost more state. *(guidance)*
- **When to use:** Where the assessment under SEC-ABUSE-001 calls for a limit; choose the algorithm the platform or gateway already provides (GOV-PRIN-008). *(guidance)*
- **When not to use:** Do not build a custom limiter where the platform offers one. *(guidance)*
- **Failure modes:** Per-instance counters that let a cluster exceed the limit; limits keyed on spoofable values. *(guidance)*
- **Related KB rules:** SEC-ABUSE-001, QA-API-001, API-ENG-001
- **Evidence type:** `published-primary`
- **Status:** `needs-review`
- **Last reviewed:** 2026-12-22
- **Sources:**
  - https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/: draft -12 (2026-11-20), active Internet-Draft, not an RFC; defines RateLimit-Policy, RateLimit and RateLimit-Partition
- **Evidence and caveats:** The header draft was confirmed on 2026-12-22. The algorithms are not yet traced to a primary source.
