---
name: kpi-investigation
description: Investigate InsightIQ KPI questions using approved metadata, read-only SQL and evidence-grounded findings.
---

# KPI Investigation

Use this Skill for recurring InsightIQ KPI diagnosis.

1. Understand the business question and identify current/comparison periods.
2. Identify the KPI definition and relevant dimensions from `backend/app/metadata.py`.
3. Inspect approved database metadata and synthetic data.
4. Generate exactly one MySQL SELECT diagnostic query.
5. Validate it with SQLGlot and the table/column allowlists.
6. Execute it only through the read-only database account.
7. Calculate values and changes deterministically in `backend/app/kpi_calculator.py`.
8. Separate verified observations from labelled hypotheses.
9. Identify missing information and proposed follow-ups.
10. Verify every displayed number against actual query results.
