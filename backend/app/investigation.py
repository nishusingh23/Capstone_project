import json
from datetime import date

from .errors import ApiError
from .kpi_calculator import calculate_change
from .llm import LLMClient
from .schemas import InvestigationResponse
from .sql_guard import validate_sql


def _month_key(value: object) -> str:
    if isinstance(value, date):
        return value.isoformat()
    return str(value)


async def investigate(
    question: str,
    llm: LLMClient,
    database,
) -> InvestigationResponse:
    context = (
        "Approved table: monthly_kpis. Approved columns: month_start, region, "
        "product_category, sales_channel, revenue, operating_cost, total_orders, "
        "customer_count, units_sold, profit."
    )
    try:
        generated = await llm.generate(question, context)
        payload = json.loads(generated)
        sql = payload["sql"]
    except (json.JSONDecodeError, KeyError, TypeError) as exc:
        raise ApiError(
            code="VALIDATION_ERROR",
            message="The model returned invalid structured output.",
            status=502,
        ) from exc

    validation = validate_sql(sql)
    if not validation.allowed:
        raise ApiError(
            code="SQL_REJECTED",
            message=validation.reason,
            status=422,
        )

    rows = database.fetch_all(sql)
    if not rows:
        raise ApiError(
            code="DATA_UNAVAILABLE",
            message="The approved query returned no supporting rows.",
            status=404,
        )

    if "operating_cost" in sql.lower():
        march_cost = sum(
            float(row["operating_cost"])
            for row in rows
            if _month_key(row["month_start"]).startswith("2026-03")
        )
        february_cost = sum(
            float(row["operating_cost"])
            for row in rows
            if _month_key(row["month_start"]).startswith("2026-02")
        )
        change = calculate_change(current=march_cost, comparison=february_cost)
        return InvestigationResponse(
            business_question=question,
            executive_summary=(
                f"Operating cost changed by {change.absolute_change:,.0f} "
                f"({change.percentage_change:.1f}%) from February to March."
                if change.percentage_change is not None
                else f"Operating cost changed by {change.absolute_change:,.0f} "
                "from February to March."
            ),
            generated_sql=sql,
            current_value=change.current_value,
            comparison_value=change.comparison_value,
            absolute_change=change.absolute_change,
            percentage_change=change.percentage_change,
            verified_observations=[
                f"March operating cost was {march_cost:,.0f}; "
                f"February operating cost was {february_cost:,.0f}."
            ],
            hypotheses=[
                "Hypothesis: cost allocation or category mix may explain the change; "
                "verify category-level costs."
            ],
            supporting_results=rows,
            suggested_follow_up_questions=[
                "Which category contributed most to operating cost?",
                "Did operating costs increase while revenue declined?",
            ],
        )

    if "product_category" in sql.lower():
        category_margins = []
        for row in rows:
            revenue = float(row["revenue"])
            profit = float(row["profit"])
            margin = (profit / revenue * 100) if revenue else None
            if margin is not None:
                category_margins.append((str(row["product_category"]), margin))
        category_margins.sort(key=lambda item: item[1], reverse=True)
        highest_category, highest_margin = category_margins[0]
        return InvestigationResponse(
            business_question=question,
            executive_summary=(
                f"{highest_category} had the highest profit margin at {highest_margin:.1f}%."
            ),
            generated_sql=sql,
            current_value=highest_margin,
            comparison_value=None,
            absolute_change=None,
            percentage_change=None,
            verified_observations=[
                f"{category} had a {margin:.1f}% profit margin."
                for category, margin in category_margins
            ],
            hypotheses=[
                "Hypothesis: product mix or pricing may explain the category margin difference."
            ],
            supporting_results=rows,
            suggested_follow_up_questions=[
                "How did revenue and profit vary by category in March?",
                "Which category generated the most profit?",
            ],
        )

    march_values = [
        float(row["revenue"])
        for row in rows
        if _month_key(row["month_start"]).startswith("2026-03")
    ]
    february_values = [
        float(row["revenue"])
        for row in rows
        if _month_key(row["month_start"]).startswith("2026-02")
    ]
    current = sum(march_values)
    comparison = sum(february_values)
    change = calculate_change(current=current, comparison=comparison)

    regional: dict[str, dict[str, float]] = {}
    for row in rows:
        region = str(row["region"])
        month = _month_key(row["month_start"])
        regional.setdefault(region, {"2026-02": 0.0, "2026-03": 0.0})
        if month.startswith("2026-02"):
            regional[region]["2026-02"] += float(row["revenue"])
        elif month.startswith("2026-03"):
            regional[region]["2026-03"] += float(row["revenue"])

    observations = [
        f"{region} changed by {values['2026-03'] - values['2026-02']:,.0f} from February to March."
        for region, values in sorted(
            regional.items(),
            key=lambda item: item[1]["2026-03"] - item[1]["2026-02"],
        )
    ]
    leading = next(
        (
            region
            for region, values in sorted(
                regional.items(),
                key=lambda item: item[1]["2026-03"] - item[1]["2026-02"],
            )
            if values["2026-03"] - values["2026-02"] < 0
        ),
        None,
    )

    return InvestigationResponse(
        business_question=question,
        executive_summary=(
            f"Revenue changed by {change.absolute_change:,.0f} "
            f"({change.percentage_change:.1f}%) from February to March."
            if change.percentage_change is not None
            else f"Revenue changed by {change.absolute_change:,.0f} from February to March."
        ),
        generated_sql=sql,
        current_value=change.current_value,
        comparison_value=change.comparison_value,
        absolute_change=change.absolute_change,
        percentage_change=change.percentage_change,
        verified_observations=[
            f"March revenue was {current:,.0f}; February revenue was {comparison:,.0f}.",
            *observations,
        ],
        hypotheses=(
            [
                f"Hypothesis: {leading} may have contributed most to the March decline; "
                "investigate category and channel mix."
            ]
            if leading
            else ["Hypothesis: the regional contribution is unclear from the available rows."]
        ),
        supporting_results=rows,
        suggested_follow_up_questions=[
            "Which product category contributed most to the decline?",
            "Did operating costs change in the same period?",
        ],
    )
