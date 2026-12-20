---
name: generate-kpi-test-cases
description: Generate offline KPI test cases grounded in the synthetic data dictionary.
agent: ask
---
Read `data/data_dictionary.md` and `specs/001-insightiq-kpis/spec.md`. Generate
pytest or Vitest cases only for documented metrics and synthetic scenarios. Do not
invent expected values or call a live model or database.
