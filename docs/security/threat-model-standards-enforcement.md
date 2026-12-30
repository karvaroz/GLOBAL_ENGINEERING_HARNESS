# Threat Model: Complete Standards Enforcement

| Field | Value |
|---|---|
| Version | 0.3, 2026-12-30, approved with the design (APR-ENF-014) |
| Author / reviewer | Design session (agent) / independent review with the design; this version not rechecked |
| Scope | The rule index, verdict command, baseline and conventions record of [DESIGN-ENF-002](../design/complete-standards-enforcement.md). The gateway has [its own model](threat-model-harness-gateway.md) |
| Security level | ASVS 5.0.0 level: L2. Reason: the same as the gateway, because the gateway will run this command. Approved by Karina Vargas Rios, 2026-12-30 (APR-ENF-014) |

**Assets:** the integrity of results, baseline, conventions, waivers and rule map. Project source code is read, never sent anywhere.

**Trust boundaries:** author to reviewer; pull request to main branch; harness repository to project; project files to the command that reads them.

**Assumption:** the author may be mistaken, in a hurry, or looking for the easiest way to a pass.

## Threats

S spoofing, T tampering, R repudiation, I information disclosure, D denial of service, E elevation of privilege. No threat counts as mitigated until its tests pass (SEC-TM-005). None has been run.

| ID | Type | Threat | Severity | Treatment | Requirement; tests |
|---|---|---|---|---|---|
| THR-ENF-01 | T | The pull request changes the workflow, the pinned version or the checker | High | Pointed out now; prevented only by the gateway. **Open until then** | REQ-ENF-023; E12 |
| THR-ENF-02 | S, E | An agent merges, approves or changes settings with the owner's login | Critical | Gateway (ADR-003). **Open until then** | REQ-ENF-023; E14 |
| THR-ENF-03 | T | Invented or outdated results | High | Only stored runs for the same application files count. A forged run with the owner's login stays possible until the gateway | REQ-ENF-016; E2, E3 |
| THR-ENF-04 | T | A new breach is hidden in the baseline | High | Each entry must exist on the main branch; the owner approves additions | REQ-ENF-018; E5 |
| THR-ENF-05 | T | A rule is left out as "not applicable", or its trigger is not noticed | High | Triggers from the real diff; reasons confirmed by a reviewer, and by the owner for sign-in and legal rules. Rest: R1 | REQ-ENF-012, 015; E4, E6, E18 |
| THR-ENF-06 | T | Conventions are loosened to fit the change | Medium | Changes shown separately; owner approves | REQ-ENF-014; E12 |
| THR-ENF-07 | S, T | The author poses as the reviewer, or text in the diff persuades the reviewer | High | Separate identity; answers need a place in the code; owner decides high-risk groups. Rest: R1 | REQ-ENF-019; E9, E13 |
| THR-ENF-08 | D, T | A crash, a missing file or an unknown value is read as a pass | High | Every unknown becomes "missing" | REQ-ENF-016; E10 |
| THR-ENF-12 | T | A good result for a small change is presented as the state of the project, or an old status is shown after it expired | High | Separate results with their scope; hashes of what they relied on; "valid until" date | REQ-ENF-016, 025; E15, E16, E20, E21 |
| THR-ENF-09 | E | Files in the project make the command run code: git settings, file names, linked folders | High | Reuses the hardened reader of `rule_report.py`; the command runs no project code. The project's own tools run in a separate job | REQ-ENF-017; self-test cases |
| THR-ENF-10 | I | Results or logs contain secrets, personal data or private project names | Medium | Paths and rule IDs only; secret scan of outputs; private projects are not named in this public repository | REQ-ENF-024; CHK-NO-SECRETS-IN-OUTPUTS |
| THR-ENF-11 | R | Nobody can show who accepted a deviation | Medium | Confirming identity and date on each one | REQ-ENF-013; E11 |

## Residual risks

| ID | Risk | Proposed owner | Status |
|---|---|---|---|
| R1 | A rule or defect is missed by the patterns, the author and the reviewer together | KB maintainer | Needs acceptance; measured with planted defects |
| R2 | Until the gateway works, THR-ENF-01 and 02 stay open | KB maintainer | Needs acceptance; reports must say it |
| R3 | An old problem is taken for a new one, or the reverse, after code moves | KB maintainer | Needs acceptance; measured in step 4 |
