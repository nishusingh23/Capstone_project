from app.kpi_calculator import calculate_change, calculate_profit_margin


def test_calculate_change_negative_decline() -> None:
    result = calculate_change(current=80, comparison=100)

    assert result.absolute_change == -20
    assert result.percentage_change == -20


def test_calculate_change_zero_comparison_returns_none() -> None:
    result = calculate_change(current=25, comparison=0)

    assert result.absolute_change == 25
    assert result.percentage_change is None


def test_calculate_profit_margin_handles_zero_revenue() -> None:
    assert calculate_profit_margin(profit=25, revenue=100) == 25
    assert calculate_profit_margin(profit=25, revenue=0) is None
