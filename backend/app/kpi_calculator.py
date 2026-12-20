from dataclasses import dataclass


@dataclass(frozen=True)
class KpiChange:
    current_value: float
    comparison_value: float
    absolute_change: float
    percentage_change: float | None


def calculate_change(current: float, comparison: float) -> KpiChange:
    absolute_change = current - comparison
    percentage_change = (
        None if comparison == 0 else round((absolute_change / comparison) * 100, 4)
    )
    return KpiChange(
        current_value=current,
        comparison_value=comparison,
        absolute_change=absolute_change,
        percentage_change=percentage_change,
    )


def calculate_profit_margin(profit: float, revenue: float) -> float | None:
    if revenue == 0:
        return None
    return round((profit / revenue) * 100, 4)
