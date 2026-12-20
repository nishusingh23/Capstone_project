import pytest

from app.llm import NotConfiguredClient, SyntheticLLMClient


@pytest.mark.asyncio
async def test_not_configured_client_returns_stable_error() -> None:
    client = NotConfiguredClient()

    with pytest.raises(Exception) as exc:
        await client.generate("Why did revenue drop?")

    assert exc.value.code == "LLM_NOT_CONFIGURED"


@pytest.mark.asyncio
async def test_synthetic_llm_generates_approved_march_revenue_sql() -> None:
    client = SyntheticLLMClient()
    reply = await client.generate("Why did revenue drop in March?")

    assert '"sql"' in reply
    assert "monthly_kpis" in reply
    assert "2026-02-01" in reply
    assert "2026-03-01" in reply
    assert "SUM(revenue)" in reply
    assert "GROUP BY month_start, region" in reply
    assert "ORDER BY month_start, region" in reply
