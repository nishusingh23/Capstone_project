import httpx

from app.errors import ApiError


class GitHubModelsClient:
    def __init__(self, api_key: str, model: str, max_tokens: int) -> None:
        self.api_key = api_key
        self.model = model
        self.max_tokens = max_tokens

    async def generate(self, user_text: str, context: str = "") -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Return JSON with exactly one key named sql. "
                        "Generate one MySQL 8 SELECT only. "
                        "Use only approved table monthly_kpis and approved columns "
                        "month_start, region, product_category, sales_channel, revenue, "
                        "operating_cost, total_orders, customer_count, units_sold, profit. "
                        "Do not use CTEs, procedures, writes, DDL or multiple statements. "
                        "Never invent values or table/column names."
                    ),
                },
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion:\n{user_text}"},
            ],
            "max_tokens": self.max_tokens,
            "temperature": 0,
            "response_format": {"type": "json_object"},
        }

        try:
            async with httpx.AsyncClient(timeout=30) as client:
                response = await client.post(
                    "https://models.github.ai/inference/chat/completions",
                    headers=headers,
                    json=payload,
                )
        except httpx.RequestError as exc:
            raise ApiError(
                code="LLM_PROVIDER_ERROR",
                message="The model provider is unavailable.",
                status=503,
            ) from exc

        if response.status_code == 429:
            raise ApiError(
                code="RATE_LIMITED",
                message="The model provider is rate limited. Try again later.",
                status=429,
            )
        if response.status_code >= 400:
            raise ApiError(
                code="LLM_PROVIDER_ERROR",
                message="The model provider returned an error.",
                status=502,
            )

        data = response.json()
        try:
            return data["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise ApiError(
                code="LLM_PROVIDER_ERROR",
                message="The model provider returned an invalid response.",
                status=502,
            ) from exc
