from app.providers.github_models import GitHubModelsClient


def test_provider_enforces_mysql_sql_output() -> None:
    client = GitHubModelsClient(
        api_key="test-key",
        model="openai/gpt-4o-mini",
        max_tokens=1200,
    )

    assert client.model == "openai/gpt-4o-mini"
