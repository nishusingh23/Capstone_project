import pytest

from app.errors import ApiError
from app.investigation import investigate


@pytest.mark.asyncio
async def test_march_revenue_decline_investigation(fake_llm, fake_database) -> None:
    fake_llm.reply = (
        '{"sql":"SELECT month_start, region, SUM(revenue) AS revenue '
        "FROM monthly_kpis WHERE month_start IN ('2026-02-01', '2026-03-01') "
        'GROUP BY month_start, region"}'
    )
    fake_database.rows = [
        {"month_start": "2026-02-01", "region": "North", "revenue": 600},
        {"month_start": "2026-03-01", "region": "North", "revenue": 450},
        {"month_start": "2026-02-01", "region": "South", "revenue": 400},
        {"month_start": "2026-03-01", "region": "South", "revenue": 350},
    ]

    response = await investigate(
        question="Why did revenue drop in March?",
        llm=fake_llm,
        database=fake_database,
    )

    assert response.business_question == "Why did revenue drop in March?"
    assert response.current_value == 800
    assert response.comparison_value == 1000
    assert response.absolute_change == -200
    assert response.percentage_change == -20
    assert any("North" in item for item in response.verified_observations)


@pytest.mark.asyncio
async def test_investigation_rejects_missing_evidence(fake_llm, fake_database) -> None:
    fake_llm.reply = '{"sql":"SELECT month_start, region, revenue FROM monthly_kpis"}'
    fake_database.rows = []

    with pytest.raises(ApiError) as exc:
        await investigate(
            question="Why did a KPI change?",
            llm=fake_llm,
            database=fake_database,
        )

    assert exc.value.code == "DATA_UNAVAILABLE"
