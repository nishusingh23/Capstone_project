from app.metadata import APPROVED_COLUMNS, APPROVED_TABLES, KPI_DEFINITIONS


def test_metadata_allowlists_monthly_kpi_shape() -> None:
    assert APPROVED_TABLES == {"monthly_kpis"}
    assert "month_start" in APPROVED_COLUMNS["monthly_kpis"]
    assert "revenue" in APPROVED_COLUMNS["monthly_kpis"]
    assert "profit_margin" in KPI_DEFINITIONS
