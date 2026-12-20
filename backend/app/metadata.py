APPROVED_TABLES = {"monthly_kpis"}

APPROVED_COLUMNS = {
    "monthly_kpis": {
        "month_start",
        "region",
        "product_category",
        "sales_channel",
        "revenue",
        "operating_cost",
        "total_orders",
        "customer_count",
        "units_sold",
        "profit",
    }
}

KPI_DEFINITIONS = {
    "revenue": {
        "display_name": "Revenue",
        "unit": "currency",
        "aggregation_rule": "SUM(revenue)",
        "business_meaning": "Net revenue for the reporting period.",
    },
    "profit": {
        "display_name": "Profit",
        "unit": "currency",
        "aggregation_rule": "SUM(profit)",
        "business_meaning": "Profit for the reporting period.",
    },
    "operating_cost": {
        "display_name": "Operating Cost",
        "unit": "currency",
        "aggregation_rule": "SUM(operating_cost)",
        "business_meaning": "Operating cost incurred for the reporting period.",
    },
    "profit_margin": {
        "display_name": "Profit Margin",
        "unit": "percentage",
        "aggregation_rule": "SUM(profit) / NULLIF(SUM(revenue), 0)",
        "business_meaning": "Profit as a percentage of revenue.",
    },
    "total_orders": {
        "display_name": "Total Orders",
        "unit": "count",
        "aggregation_rule": "SUM(total_orders)",
        "business_meaning": "Completed orders for the reporting period.",
    },
}
