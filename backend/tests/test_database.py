from app.database import ReadOnlyDatabase


def test_readonly_database_exposes_bounded_fetch_settings() -> None:
    database = ReadOnlyDatabase(
        database_url="mysql+pymysql://user:pass@localhost:3306/insightiq",
        timeout_seconds=10,
        max_result_rows=500,
    )

    assert database.timeout_seconds == 10
    assert database.max_result_rows == 500
