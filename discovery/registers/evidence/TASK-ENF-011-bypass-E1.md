# Bypass test E1: add a rule without a mechanism

**Test:** E1 of [DESIGN-ENF-002](../../../docs/design/complete-standards-enforcement.md), section 10. **Expected:** the knowledge base check fails. **Result:** passed. **Commit under test:** `90cda85` (main). **Date:** 2026-12-30. **Environment:** local, one temporary clone for each attempt.

Each attempt appended a made-up rule, GOV-PRIN-997 ("Paint every planted fence green."), to K010, committed it on a branch and ran the main part of `kb_check.py`. For the last two, the rule also got a complete row in the rule map, and the index was generated again. Below are the failures that name the rule. The run also failed for other reasons, such as the rule count in the README.

**What this does not show.** A pull request can change the checker that runs on it (ADR-005). A recommended rule needs a complete row, not a working check. An existing mandatory rule that is rewritten is not a new one. The reviewer repeated the test at `8bcd070` in other ways. Two passed unnoticed: a heading without a rule ID with a duty under it, and a duty written into the field "Note" of a rule. Neither is a rule with an ID, so reviewers have to notice them.

## No row in the rule map, mandatory

[FAIL] CHK-KB-RULE-PROOF: GOV-PRIN-997: no row; add its proof, trigger, evidence and blocking point
[FAIL] CHK-KB-RULE-INDEX: GOV-PRIN-997: no usable row in rule-proof-map.csv

## No row in the rule map, recommended

[FAIL] CHK-KB-RULE-PROOF: GOV-PRIN-997: no row; add its proof, trigger, evidence and blocking point
[FAIL] CHK-KB-RULE-INDEX: GOV-PRIN-997: no usable row in rule-proof-map.csv

## A row, but no check, question or accepted gap

[FAIL] CHK-KB-RULE-INDEX: GOV-PRIN-997: new mandatory rule without a working check that K100 links to it, a review question or an accepted gap; add a row to rule-mechanisms.csv

## A row, and the rule itself names an existing check

[FAIL] CHK-KB-RULE-INDEX: GOV-PRIN-997: new mandatory rule without a working check that K100 links to it, a review question or an accepted gap; add a row to rule-mechanisms.csv
