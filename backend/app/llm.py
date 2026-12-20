import json
from typing import Protocol

from .config import Settings
from .errors import ApiError


class LLMClient(Protocol):
    async def generate(self, user_text: str, context: str = "") -> str: ...


class NotConfiguredClient:
    async def generate(self, user_text: str, context: str = "") -> str:
        raise ApiError(
            code="LLM_NOT_CONFIGURED",
            message="No model key is configured.",
            status=503,
        )


class SyntheticLLMClient:
    async def generate(self, user_text: str, context: str = "") -> str:
        question = user_text.lower()

        if "revenue" in question and "march" in question:
            sql = (
                "SELECT month_start, region, SUM(revenue) AS revenue "
                "FROM monthly_kpis "
                "WHERE month_start IN ('2026-02-01', '2026-03-01') "
                "GROUP BY month_start, region "
                "ORDER BY month_start, region"
            )
            return json.dumps({"sql": sql})

        if "region" in question and "contribut" in question:
            sql = (
                "SELECT month_start, region, SUM(revenue) AS revenue "
                "FROM monthly_kpis "
                "WHERE month_start IN ('2026-02-01', '2026-03-01') "
                "GROUP BY month_start, region "
                "ORDER BY month_start, region"
            )
            return json.dumps({"sql": sql})

        if "profit margin" in question or "product category" in question:
            sql = (
                "SELECT product_category, SUM(revenue) AS revenue, "
                "SUM(profit) AS profit FROM monthly_kpis "
                "WHERE month_start IN ('2026-02-01', '2026-03-01') "
                "GROUP BY product_category"
            )
            return json.dumps({"sql": sql})

        if "operating cost" in question or "cost" in question:
            sql = (
                "SELECT month_start, SUM(revenue) AS revenue, "
                "SUM(operating_cost) AS operating_cost FROM monthly_kpis "
                "WHERE month_start IN ('2026-02-01', '2026-03-01') "
                "GROUP BY month_start"
            )
            return json.dumps({"sql": sql})

        raise ApiError(
            code="DATA_UNAVAILABLE",
            message=(
                "This demo supports revenue decline, regional contribution, "
                "profit margin and operating cost questions."
            ),
            status=404,
        )


def get_llm_client(settings: Settings) -> LLMClient:
    if not settings.github_models_api_key:
        return NotConfiguredClient()

    from .providers.github_models import GitHubModelsClient

    return GitHubModelsClient(
        api_key=settings.github_models_api_key,
        model=settings.model,
        max_tokens=settings.llm_max_tokens,
    )
