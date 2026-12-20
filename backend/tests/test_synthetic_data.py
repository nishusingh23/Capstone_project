from data.generate_synthetic_kpis import generate_monthly_kpis


def test_synthetic_data_plants_march_revenue_decline() -> None:
    rows = generate_monthly_kpis()

    months = sorted({row["month_start"] for row in rows})
    assert len(months) >= 24

    february = sum(row["revenue"] for row in rows if row["month_start"] == "2026-02-01")
    march = sum(row["revenue"] for row in rows if row["month_start"] == "2026-03-01")
    assert march < february

    north_march = sum(
        row["revenue"]
        for row in rows
        if row["month_start"] == "2026-03-01" and row["region"] == "North"
    )
    north_february = sum(
        row["revenue"]
        for row in rows
        if row["month_start"] == "2026-02-01" and row["region"] == "North"
    )
    assert north_march < north_february
