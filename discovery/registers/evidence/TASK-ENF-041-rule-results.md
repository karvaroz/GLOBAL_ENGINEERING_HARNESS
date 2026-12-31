# TASK-ENF-041: open points and results of the marked rules (GOV-DOD-007 to GOV-DOD-009)

This is the results file of the task. The change puts one approved text into SEC-NEXT-001 and generates the rule index again. No program changes. The answers are the author's proposal until a reviewer confirms them.

## Report of applicable rules

[The report](TASK-ENF-041-rule-report.md) was made at commit `cae45a4`, with no uncommitted files and written outside the repository, with this command. It finished with exit code 0.

    python3 -I kb/tools/rule_report.py . --base origin/main --trigger delegation

| Open point | Answer |
|---|---|
| Python has no profile | The owner's answer of 2026-12-29 holds for this repository: general rules only (D-123). No Python file changes |
| AWS deployment has no profile | Not used. Only the pattern file contains the words |
| Triggers that files cannot show | Declared: `delegation` (reviewing agent) |
| Other triggers | `removal`: lines are replaced, nothing is removed. `several-languages`: a sample record; this repository has English only |

## What the text changes for later projects

| Rule | Does it still hold for an address that uses the exception? |
|---|---|
| SEC-AUTHN-001 | Yes. It asks for a recorded reason for each public address, and the text asks for the same |
| SEC-AUTHZ-001 | Yes. A constant answer without a data store or service is no sensitive operation |
| SEC-INPUT-001 | Yes. The handler reads nothing from the request |
| SEC-ABUSE-001 | Yes, unchanged. The address still needs a recorded limit, or a recorded reason for having none |
| SEC-BASE-015 | Yes. No version, configuration or internal information may be in the answer |

## Passed

| Rule | Evidence |
|---|---|
| SEC-SECRETS-002 | No key or credential is in the change |

## Does not apply

30 of the marked rules that the report raised, and the 32 whose trigger was not raised. A rule in several rows is left out for every one of them.

| Row | Reason | Rules left out |
|---|---|---|
| `api` | The rule text is about endpoints of other projects. No endpoint is added or changed here | SEC-AUTHN-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-LOG-002, SEC-ERR-001, SEC-ABUSE-001, SEC-BIZ-001, SEC-BASE-003, SEC-BASE-005, SEC-BASE-011, SEC-BASE-014, SEC-BASE-016, SEC-TM-003 |
| `auth` | The text says when a Next.js address may work without sign-in. That changes a requirement for later projects, but no sign-in, session or permission code or setting exists or changes here. **Only the owner can rule this out; the owner is asked before the merge** | SEC-AUTHN-001, SEC-AUTHN-002, SEC-AUTHN-003, SEC-AUTHN-004, SEC-SESS-001, SEC-SESS-002, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-AUTHZ-006, SEC-LOG-002, SEC-ABUSE-001, SEC-CRYPTO-001, SEC-BASE-005, SEC-BASE-011, SEC-BASE-016, SEC-TM-003 |
| `personal-data` | The text forbids personal data in the answer. No personal data is read or stored | LEGAL-DOC-001, PRIV-DATA-001, SEC-AUTHZ-006, SEC-LOG-002, SEC-CRYPTO-001, SEC-BASE-005, SEC-TM-003 |
| `backend` | Words in the generated index. No service, input or program changes | BE-ENG-001, SEC-AUTHN-001, SEC-AUTHZ-001, SEC-AUTHZ-002, SEC-AUTHZ-004, SEC-AUTHZ-005, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ERR-001, SEC-BIZ-001, SEC-BASE-005 |
| `ai` | Words in the index that the change leaves as they were. No language-model feature | AI-LLMSEC-011, SEC-INPUT-001, SEC-INPUT-002, SEC-INPUT-003, SEC-ABUSE-001, SEC-TM-003 |
| `significant-decision` | Raised by the decision log. No new trust boundary, and no decision that needs an ADR | SEC-TM-003 |
| `planning` | One task record changes. No new plan | PLAN-007 |
| Trigger not raised | That is the reason | The 32 rules that the report lists under "Trigger not raised" |

## Open

No rule is FAILED, NOT_RUN, BLOCKED, INCONCLUSIVE or PROOF_NOT_AVAILABLE. The row `auth` waits for the owner.
