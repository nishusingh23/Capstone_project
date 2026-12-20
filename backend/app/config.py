from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    github_models_api_key: str | None = None
    model: str = "openai/gpt-4o-mini"
    database_url: str = "mysql+pymysql://insightiq_ro:change-me@localhost:3306/insightiq"
    database_readonly_user: str = "insightiq_ro"
    database_readonly_password: str | None = None
    llm_max_tokens: int = Field(default=1200, gt=0)
    llm_session_request_limit: int = Field(default=20, gt=0)
    sql_query_timeout_seconds: int = Field(default=10, gt=0)
    sql_max_result_rows: int = Field(default=500, gt=0)
    log_level: str = "INFO"
    cors_origins: list[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]
