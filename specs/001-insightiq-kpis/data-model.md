# Data Model: InsightIQ

## Monthly KPI Record

The synthetic fact table represents a monthly combination of dimensions and measures.

| Field | Type | Purpose |
|---|---|---|
| month_start | date | First day of the reporting month |
| region | string | Regional dimension |
| product_category | string | Product category dimension |
| sales_channel | string | Sales channel dimension |
| revenue | decimal | Net revenue for the period and dimension |
| operating_cost | decimal | Operating cost for the period and dimension |
| total_orders | integer | Count of completed orders |
| customer_count | integer | Distinct customer count |
| units_sold | integer | Units sold |
| profit | decimal | Revenue minus operating cost for the synthetic grain |

## KPI Definition

| Field | Purpose |
|---|---|
| name | Stable identifier, for example revenue or profit_margin |
| display_name | Business-friendly label |
| unit | Currency, count or percentage |
| aggregation_rule | Sum, weighted calculation or distinct count rule |
| business_meaning | Short explanation for analysts |
| formula | Deterministic expression used in evidence code |

## Investigation Request

| Field | Validation |
|---|---|
| question | Required text, bounded length |
| session_id | Optional stable local session identifier |
| requested_follow_up | Optional approved follow-up identifier |

## Investigation Response

| Field | Purpose |
|---|---|
| business_question | Echoed normalized question |
| executive_summary | Evidence-grounded summary |
| generated_sql | SQL proposed and validated for the investigation |
| current_value | Deterministically calculated current KPI |
| comparison_value | Deterministically calculated comparison KPI |
| absolute_change | Current minus comparison |
| percentage_change | Change divided by comparison, with zero-divisor handling |
| verified_observations | Facts supported by query evidence |
| hypotheses | Clearly labelled possible explanations |
| supporting_results | Query result rows and relevant dimensions |
| suggested_follow_up_questions | Human-readable next investigations |

## SQL Validation Result

| Field | Rule |
|---|---|
| allowed | True only after all independent checks pass |
| reason | Safe user-facing explanation on rejection |
| statement_count | Must equal one |
| statement_type | Must be a read-only select |
| tables | Every table must be allowlisted |
| columns | Every referenced column must be allowlisted |

## Synthetic Scenario

| Field | Purpose |
|---|---|
| name | Stable scenario identifier |
| months | At least February and March for the primary demo |
| dimensions | Regions/categories/channels affected |
| expected_values | Deterministic documented result values |
| test_coverage | Linked pytest/Vitest cases |
