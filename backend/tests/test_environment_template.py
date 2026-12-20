from pathlib import Path


def test_environment_template_contains_required_secrets_and_limits() -> None:
    env_template = Path(__file__).resolve().parents[2] / ".env.example"

    assert env_template.exists()
    content = env_template.read_text(encoding="utf-8")
    for key in (
        "GITHUB_MODELS_API_KEY",
        "DATABASE_URL",
        "DATABASE_READONLY_USER",
        "DATABASE_READONLY_PASSWORD",
        "LLM_MAX_TOKENS",
        "LLM_SESSION_REQUEST_LIMIT",
        "SQL_QUERY_TIMEOUT_SECONDS",
        "SQL_MAX_RESULT_ROWS",
    ):
        assert f"{key}=" in content
