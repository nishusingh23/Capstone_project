from app.config import Settings


def test_settings_enforce_limits_and_provider_free_default(monkeypatch) -> None:
    monkeypatch.delenv("GITHUB_MODELS_API_KEY", raising=False)
    settings = Settings(_env_file=None)

    assert settings.github_models_api_key is None
    assert settings.llm_max_tokens > 0
    assert settings.llm_session_request_limit > 0
    assert settings.sql_query_timeout_seconds > 0
    assert settings.sql_max_result_rows > 0
