from fastapi.testclient import TestClient

from app.main import create_app


def test_investigate_returns_no_key_error_and_keeps_question(monkeypatch) -> None:
    monkeypatch.delenv("GITHUB_MODELS_API_KEY", raising=False)
    client = TestClient(create_app())

    response = client.post(
        "/api/investigate",
        json={"question": "Why did revenue drop in March?"},
    )

    assert response.status_code == 503
    assert response.json()["error"]["code"] == "LLM_NOT_CONFIGURED"
