from app.sql_guard import validate_sql


def test_allow_approved_select() -> None:
    result = validate_sql(
        "SELECT month_start, revenue FROM monthly_kpis WHERE month_start >= '2026-02-01'",
    )

    assert result.allowed is True


def test_allow_march_revenue_regional_query() -> None:
    result = validate_sql(
        "SELECT month_start, region, SUM(revenue) AS revenue "
        "FROM monthly_kpis "
        "WHERE month_start IN ('2026-02-01', '2026-03-01') "
        "GROUP BY month_start, region "
        "ORDER BY month_start, region",
    )

    assert result.allowed is True


def test_reject_write_multiple_ddl_and_unknown_table() -> None:
    for sql in (
        "UPDATE monthly_kpis SET revenue = 1",
        "DROP TABLE monthly_kpis",
        "SELECT 1; SELECT 2",
        "CALL monthly_procedure()",
        "SELECT secret FROM unknown_table",
        "SELECT unknown_column FROM monthly_kpis",
    ):
        result = validate_sql(sql)
        assert result.allowed is False
