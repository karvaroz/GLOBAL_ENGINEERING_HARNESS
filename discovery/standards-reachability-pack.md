# Standards Reachability — Approval Pack

**Prepared:** 2026-12-24 · **Input:** recommendation R1 of `discovery/control-coverage-assessment.md`; owner request in session ("Draft the pack") · **Decision ID if approved:** assigned at merge (D-87 G4) · **Approver:** owner (per the approval register) · **Outcome:** approved on 2026-12-24, G1 to G5 with G5 blocking

Nothing was changed in `kb/` before the decision.

**Evidence basis (AI-INSTR-004):** `reported`, confirmed by reading the files. The edits were applied to a scratch copy to test the checker; no base-versus-candidate trial with agent sessions ran, so this pack does not claim that agents will behave better.

## 1. The problem

Four approved standards are loaded by no playbook, through `depends_on` or a Conditional context row:

| Standard | What an agent following a playbook misses |
|---|---|
| K027 Incident response | OBS-IR-001 to -006 |
| K047 Observability | OBS-MON-001 to -008 |
| K055 Backend engineering | BE-ENG-001 to -005, BE-MONEY-001 to -004 |
| K054 Part B | AI-LLMSEC-011 to -013, for AI features in the target application. Part A already reaches agents through `AGENTS.md` |

Three more are reachable but missing where they are needed: K026 (release) from K071 and K082; K040 (API) from K071 and K082; K050 (privacy) from K071, K072 and K082. K072 step 2 already tells the agent to assess against K050 without listing it as context.

No KB check detects this, so it can happen again with the next standard.

## 2. Proposed edits

All use the existing Conditional context mechanism (K001 §5.1). No `depends_on` changes, so a run loads the extra documents only when the condition holds. No rule is added or changed.

| Group | Document | Edit |
|---|---|---|
| G1 | K071 Engineering audit | New Conditional context table (5 rows: K055; K040; K050; K026, K027 and K047; K054 Part B). Areas B, E and G in step 2 name the same standards and gain privacy, AI features, release and rollback, and the incident procedure |
| G2 | K072 Security audit | New Conditional context table (K050; K054 Part B). Step 2 also assesses AI features against K054 Part B |
| G3 | K082 Implementation | Seven new rows in the existing table: K055, K040, K026, K047, K050, K054 Part B, and K027 with K026 for incident work |
| G4 | K083 System design | Two new rows in the existing table: K055, K054 Part B |
| G5 | `kb_check.py`, K100 | New check CHK-KB-REACHABLE: fails when an approved lifecycle document or standard is loaded by no playbook. Has a self-test. Technology profiles are excluded, since the detected stack selects them (GOV-PROF-001) |

G5 needs G1 to G4, or at least enough of them to reach all four standards; alone it fails. G1 on its own reaches all four. The exact text is in the appendix.

**G5 starts blocking.** K100 normally starts a check report-only. This one is deterministic, runs only on this KB, and passes once the edits are in, like the other structural KB checks. If you prefer the usual path, approve it as report-only.

## 3. Scratch-copy result

| State | CHK-KB-REACHABLE | `kb_check.py` |
|---|---|---|
| G5 only | FAIL: K027, K047, K054, K055 | 26 pass, 1 fail, 1 warn |
| G1 to G5 | PASS | 27 pass, 0 fail, 1 warn (the known K114 warning) |

## 4. Costs and limits

- **More context.** The seven standards total about 7,600 words. A K071 audit that meets every condition loads all of them, on top of its present 36 documents.
- **More audit work.** G1 and G2 make audits assess areas they skip today, so expect more findings on the first run.
- **Conditions rely on judgment.** An agent can misread a condition. The check proves that a route exists, not that it was taken.
- **Named documents only.** For conditional rows the check counts the named documents, not their dependencies.
- **Left out:** K073, whose scope is the WSTG v4.2 test list; a release playbook, a readiness gate and recovery rules (R3, R4), which need their own packs.

## 5. Version effect

| Document | Change | Why (K001 §2.1) |
|---|---|---|
| K071 | 1.0.1 → **2.0.0 (MAJOR)** | Step 2 is widened (D-88) |
| K072 | 1.1.0 → **2.0.0 (MAJOR)** | Step 2 is widened (D-88) |
| K082 | 2.0.0 → **2.1.0 (MINOR)** | Context rows only; no step changes |
| K083 | 1.2.0 → **1.3.0 (MINOR)** | Context rows only; no step changes |
| K100 | 2.12.0 → **2.13.0 (MINOR)** | New check |

The implementation also adds the decision ID to each document's `sources`, updates `last_reviewed`, corrects the check count in the README, and regenerates `dist/adapters` if the KB check asks for it.

## 6. After approval

One implementation batch on a branch, then `kb_check.py`, then an independent review in a separate session (CQ-REVIEW-007) before merge. Rollback is a revert of that change; no project data is touched.

## Decision

Please give an expiry with any approval (GOV-AUTH-014), or say "single use".

| Group | Approve | Reject |
|---|---|---|
| G1 K071 | ☑ | ☐ |
| G2 K072 | ☑ | ☐ |
| G3 K082 | ☑ | ☐ |
| G4 K083 | ☑ | ☐ |
| G5 check, blocking | ☑ | ☐ |
| G5 check, report-only instead | ☐ | ☐ |

**Recommendation:** approve G1 to G5, with G5 blocking.

*Notes:* "Approve, single use", answering "Do you approve G1 to G5 with the check blocking, as a single-use approval?". Expires 2026-12-24 23:59 local.

## Appendix: exact edits

Version, `sources` and `last_reviewed` changes are not shown.

```diff
--- a/kb/05-playbooks/engineering-audit.md
+++ b/kb/05-playbooks/engineering-audit.md
@@ -41,0 +42,10 @@
+## Conditional context
+
+| Condition | Documents or sections |
+|---|---|
+| The project has a backend service, background jobs or calls to external services | K055 |
+| The project exposes or consumes APIs | K040 |
+| The project holds personal or other sensitive data | K050 |
+| The project runs in production, or a release is planned | K026, K027, K047 |
+| The project has an LLM or agent feature | K054 Part B |
+
@@ -94 +104 @@
-| B. Security | Application, API, database, secrets and configuration, infrastructure and deployment | K032–K038 |
+| B. Security | Application, API, database, secrets and configuration, infrastructure and deployment; privacy; LLM and agent features | K032–K038, K040, K050, K054 Part B |
@@ -97 +107 @@
-| E. Performance and reliability | Query efficiency, N+1, missing indexes, pagination, caching, API response times, unnecessary network requests, large frontend bundles, images, memory and CPU, background processing and queue requirements, concurrency and race conditions, timeouts, retries, failure recovery, scalability bottlenecks. Identify measurable improvements; if measurements are unavailable, recommend how to obtain them. | K046 |
+| E. Performance and reliability | Query efficiency, N+1, missing indexes, pagination, caching, API response times, unnecessary network requests, large frontend bundles, images, memory and CPU, background processing and queue requirements, concurrency and race conditions, timeouts, retries, failure recovery, scalability bottlenecks. Identify measurable improvements; if measurements are unavailable, recommend how to obtain them. | K046, K055 |
@@ -99 +109 @@
-| G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency | K048, K049, K037 |
+| G. Infrastructure and DevOps | Hosting, environment separation, deployment, CI/CD, secrets, access, monitoring, backup, dependency scanning, configuration consistency; release and rollback; incident response procedure | K048, K049, K037, K026, K027, K047 |
--- a/kb/05-playbooks/security-audit-owasp-standards.md
+++ b/kb/05-playbooks/security-audit-owasp-standards.md
@@ -40,0 +41,7 @@
+## Conditional context
+
+| Condition | Documents or sections |
+|---|---|
+| The project holds personal or other sensitive data | K050 |
+| The project has an LLM or agent feature | K054 Part B |
+
@@ -85 +92 @@
-2. **Security analysis.** For each OWASP Top 10:2025 category, assess the standard rules that K110 maps to it, including security design (SEC-BASE-016) for A06. For APIs, also map findings to the API Security Top 10 2023 (K110). Then assess the additional technical checks in K032–K038. Trace critical data flows and evaluate attack paths. Assess privacy and sensitive-data protection against K050.
+2. **Security analysis.** For each OWASP Top 10:2025 category, assess the standard rules that K110 maps to it, including security design (SEC-BASE-016) for A06. For APIs, also map findings to the API Security Top 10 2023 (K110). Then assess the additional technical checks in K032–K038. Trace critical data flows and evaluate attack paths. Assess privacy and sensitive-data protection against K050, and LLM and agent features against K054 Part B.
--- a/kb/05-playbooks/implementation-and-verification.md
+++ b/kb/05-playbooks/implementation-and-verification.md
@@ -47,0 +48,7 @@
+| The task changes backend error handling, a background job, a cache, a call to an external service, or money handling | K055 |
+| The task changes an API | K040 |
+| The task changes a database schema, or prepares a release or deployment | K026 |
+| The task changes logging, monitoring or alerts, or adds a service or scheduled job | K047 |
+| The task adds or changes the handling of personal data | K050 |
+| The task adds or changes an LLM or agent feature | K054 Part B |
+| The task contains, recovers from or follows up an incident | K027, K026 |
--- a/kb/05-playbooks/system-design.md
+++ b/kb/05-playbooks/system-design.md
@@ -45,0 +46,2 @@
+| The design has background jobs, caches, calls to external services, or money handling | K055 |
+| The design adds or changes an LLM or agent feature | K054 Part B |
--- a/kb/07-checks/check-catalog.md
+++ b/kb/07-checks/check-catalog.md
@@ -56,0 +57 @@
+| CHK-KB-REACHABLE | Every approved lifecycle document and standard (layers 2 and 3) is loaded by at least one playbook, through its `depends_on` closure or a Conditional context row; profiles are excluded (GOV-PROF-001); a self-test plants an unreachable standard | — (new) | Blocking | — |
--- a/kb/tools/kb_check.py
+++ b/kb/tools/kb_check.py
@@ -225,0 +226,23 @@
+def unreachable_standards(entries, bodies):
+    """Approved lifecycle documents and standards (layers 2 and 3) that no playbook loads, through its
+    depends_on closure or a Conditional context row. entries: {id: (path, status, scope, depends_on)}.
+    Technology profiles are selected from the detected stack (GOV-PROF-001), so they are not checked."""
+    seen = set()
+    for did, (path, _, scope, deps) in entries.items():
+        if not path.startswith('05-playbooks/') or scope == 'template':
+            continue
+        todo = list(deps)
+        while todo:
+            k = todo.pop()
+            if k not in seen:
+                seen.add(k)
+                todo += entries.get(k, ('', '', '', []))[3]
+        m = re.search(r'^## Conditional context[ \t]*\n(.*?)(?=^## |\Z)', bodies.get(path, ''), re.S | re.M)
+        for row in (m.group(1).splitlines() if m else []):
+            cells = row.strip().strip('|').split('|')
+            if row.lstrip().startswith('|') and len(cells) > 1:
+                seen |= set(re.findall(r'\bK[0-9]{3}\b', ' '.join(cells[1:])))
+    return sorted(k for k, (path, status, _, _) in entries.items()
+                  if path.startswith(('02-lifecycle/', '03-standards/')) and status == 'approved' and k not in seen)
+
+
@@ -929,0 +953,10 @@
+        _e = {'K1': ('05-playbooks/a.md', 'approved', 'universal', ['K200']), 'K200': ('03-standards/b.md', 'approved', 'universal', ['K201']),
+              'K201': ('02-lifecycle/c.md', 'approved', 'universal', []), 'K202': ('03-standards/d.md', 'approved', 'universal', []),
+              'K203': ('03-standards/e.md', 'approved', 'universal', []), 'K204': ('03-standards/f.md', 'draft', 'universal', [])}
+        _b = {'05-playbooks/a.md': '## Conditional context\n\n| Condition | Documents or sections |\n|---|---|\n| x | K202 |\n'}
+        reach = unreachable_standards({k: (d['path'], doc_fm.get(k, {}).get('status'), doc_fm.get(k, {}).get('scope'), doc_fm.get(k, {}).get('depends_on', []))
+                                       for k, d in docs.items()}, bodies)
+        if unreachable_standards(_e, _b) != ['K203']:
+            rep.add('CHK-KB-REACHABLE', 'FAIL', 'self-test: a planted unreachable standard was not the only one reported')
+        else:
+            rep.add('CHK-KB-REACHABLE', 'FAIL' if reach else 'PASS', f"no playbook loads {', '.join(reach)}" if reach else 'every approved lifecycle document and standard is loaded by a playbook')
```
