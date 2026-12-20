from app.kpi_calculator import calculate_change


def test_calculate_change_negative_decline() -> None:
    result = calculate_change(current=80, comparison=100)

    assert result.absolute_change == -20
    assert result.percentage_change == -20


def test_calculate_change_zero_comparison_returns_none() -> None:
    result = calculate_change(current=25, comparison=0)

    assert result.absolute_change == 25
    assert result.percentage_change is None
