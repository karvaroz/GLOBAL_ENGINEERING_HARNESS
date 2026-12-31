# Public Endpoint with a Fixed Answer: Rule Text (Approval Pack)

**Prepared:** 2026-12-31 · **Approval to draft:** APR-ENF-031, answer 3 · **Applies to:** SEC-NEXT-001 in K065 (`kb/04-profiles/nextjs.md`) at `1442777` · **Approver:** the KB maintainer · **Outcome:** H1 approved on 2026-12-31 (APR-ENF-039), applied by TASK-ENF-041 (D-147)

This document changed no rule. TASK-ENF-041 applied the quoted text word for word.

## In short

A hosting service asks an address such as `/health` whether the application runs. It cannot sign in. SEC-NEXT-001 asks every handler to check who is calling and has no exception, so the health check of the starter breaks the rule, although it gives nothing away. OBS-MON-001 asks for health checks. This text lets both rules hold.

## Proposed text

Added to SEC-NEXT-001 after "Each appears in the API contract (K083).":

> A Route Handler may skip the authentication, the authorization and the input schema only when all of this holds: it exports only `GET`; it reads nothing from the request; it calls no data store and no other service; its answer is a constant written in the code and contains no version, configuration, personal data or other internal information; and its entry in the API contract says that it is public and why. A test shows the exact answer without a session.

## What changes

| | Today | With the text |
|---|---|---|
| `/health` that returns a fixed word | Breach, no exception possible | Allowed, once it is in the API contract with the reason and has its test |
| `/health` that also asks the database, or returns the uptime or the content of a file | Breach | Still a breach |
| Any other handler or Server Action | Must check the caller | The same |

The starter would need its list of endpoints (FND-011, TASK-START-011) and a test of the exact answer before the rule is met.

## Decision

| # | Decision | Recommended |
|---|---|---|
| H1 | Add the text to SEC-NEXT-001 | Approve |

## Not covered

- Sign-in, sign-up and incoming webhooks also answer callers without a session. The rule text does not mention them either. They need more thought, because they read input; a harness note records it.
- The rule stays E-JUDG, its checks stay report-only, and the number of rules does not change.

**Evidence basis (AI-INSTR-004):** `observed`: the assessment of the starter (TASK-ENF-039) found the conflict, and two reviewers could not settle it. No trial ran.
