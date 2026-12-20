from pathlib import Path


def test_docker_compose_defines_mysql_backend_and_frontend() -> None:
    compose = Path(__file__).resolve().parents[2] / "docker-compose.yml"

    assert compose.exists()
    content = compose.read_text(encoding="utf-8")
    for service in ("mysql:", "backend:", "frontend:"):
        assert service in content
