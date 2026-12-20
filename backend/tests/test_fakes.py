def test_fake_llm_records_calls(fake_llm) -> None:
    fake_llm.reply = "FAKE OUTPUT"
    assert fake_llm.reply == "FAKE OUTPUT"
    assert fake_llm.calls == []


def test_fake_database_returns_configured_rows(fake_database) -> None:
    fake_database.rows = [{"month": "2026-03-01", "revenue": 100}]
    assert fake_database.fetch_all("SELECT 1") == [{"month": "2026-03-01", "revenue": 100}]
