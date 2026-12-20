from fastapi.testclient import TestClient

from app.main import create_app


def test_investigate_runs_provider_free_march_demo(monkeypatch) -> None:
    monkeypatch.delenv("GITHUB_MODELS_API_KEY", raising=False)
    client = TestClient(create_app())

    response = client.post(
        "/api/investigate",
        json={"question": "Why did revenue drop in March?"},
    )

    assert response.status_code == 200
    assert response.json()["business_question"] == "Why did revenue drop in March?"
    assert response.json()["current_value"] is not None
    assert response.json()["comparison_value"] is not None


def test_cors_allows_local_frontend_origin(monkeypatch) -> None:
    monkeypatch.delenv("GITHUB_MODELS_API_KEY", raising=False)
    client = TestClient(create_app())

    response = client.options(
        "/api/investigate",
        headers={
            "Origin": "http://127.0.0.1:5173",
            "Access-Control-Request-Method": "POST",
        },
    )

    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://127.0.0.1:5173"
