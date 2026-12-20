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


def get_llm_client(settings: Settings) -> LLMClient:
    if not settings.github_models_api_key:
        return NotConfiguredClient()

    from .providers.github_models import GitHubModelsClient

    return GitHubModelsClient(
        api_key=settings.github_models_api_key,
        model=settings.model,
        max_tokens=settings.llm_max_tokens,
    )
