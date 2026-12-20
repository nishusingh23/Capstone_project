from fastapi.testclient import TestClient

from app.main import create_app


def test_health_endpoint_reports_service_without_model_key() -> None:
    client = TestClient(create_app())
    response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert "llm_configured" in response.json()
