import pytest

from app.llm import LLMClient, NotConfiguredClient


@pytest.mark.asyncio
async def test_not_configured_client_returns_stable_error() -> None:
    client = NotConfiguredClient()

    with pytest.raises(Exception) as exc:
        await client.generate("Why did revenue drop?")

    assert exc.value.code == "LLM_NOT_CONFIGURED"
