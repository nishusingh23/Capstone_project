# InsightIQ KPI Data Dictionary

| Metric | Unit | Aggregation | Business Meaning |
|---|---|---|---|
| month_start | date | Dimension | First day of the reporting month |
| region | text | Dimension | North, South, East or West |
| product_category | text | Dimension | Hardware, Software or Services |
| sales_channel | text | Dimension | Direct or Partner |
| revenue | currency | SUM(revenue) | Net revenue for the reporting slice |
| operating_cost | currency | SUM(operating_cost) | Operating cost for the reporting slice |
| total_orders | count | SUM(total_orders) | Completed orders |
| customer_count | count | SUM(customer_count) | Customers represented in the reporting slice |
| units_sold | count | SUM(units_sold) | Units sold |
| profit | currency | SUM(profit) | Revenue less operating cost |
| profit_margin | percentage | SUM(profit) / NULLIF(SUM(revenue), 0) | Profit as a share of revenue |

The synthetic generator covers 24 months from April 2024 through March 2026. March 2026 has a
deterministic month-over-month revenue decline and North is planted as the leading regional contributor.
