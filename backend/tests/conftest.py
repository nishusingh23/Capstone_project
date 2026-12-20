import pytest


class FakeLLMClient:
    def __init__(self) -> None:
        self.reply = "FAKE OUTPUT"
        self.calls: list[tuple[str, str]] = []

    async def generate(self, user_text: str, context: str = "") -> str:
        self.calls.append((user_text, context))
        return self.reply


class FakeDatabase:
    def __init__(self) -> None:
        self.rows: list[dict] = []
        self.calls: list[str] = []

    def fetch_all(self, sql: str) -> list[dict]:
        self.calls.append(sql)
        return self.rows


@pytest.fixture
def fake_llm() -> FakeLLMClient:
    return FakeLLMClient()


@pytest.fixture
def fake_database() -> FakeDatabase:
    return FakeDatabase()
