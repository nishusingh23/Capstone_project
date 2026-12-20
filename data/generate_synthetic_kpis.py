from datetime import date
from itertools import product


REGIONS = ("North", "South", "East", "West")
CATEGORIES = ("Hardware", "Software", "Services")
CHANNELS = ("Direct", "Partner")


def generate_monthly_kpis() -> list[dict]:
    rows = []
    for month_index in range(24):
        year = 2024 + (month_index + 3) // 12
        month = (month_index + 3) % 12 + 1
        month_start = date(year, month, 1)
        month_key = month_start.isoformat()
        seasonal = 1.08 if month in (11, 12) else 1.05 if month in (5, 6, 7) else 1.0

        for region_index, region in enumerate(REGIONS):
            for category_index, category in enumerate(CATEGORIES):
                for channel_index, channel in enumerate(CHANNELS):
                    base = (
                        12000
                        + region_index * 1800
                        + category_index * 2600
                        + channel_index * 1400
                        + (month_index * 260)
                    )
                    revenue = round(base * seasonal, 2)
                    if month_key == "2026-03-01":
                        revenue *= 0.82
                        if region == "North":
                            revenue -= 9000
                    if month_key == "2026-02-01" and region == "North":
                        revenue *= 1.08

                    operating_cost = round(revenue * (0.68 + category_index * 0.025), 2)
                    total_orders = int(revenue // 450)
                    customer_count = int(total_orders * 0.72)
                    units_sold = int(total_orders * (1.15 + channel_index * 0.1))
                    profit = round(revenue - operating_cost, 2)
                    rows.append(
                        {
                            "month_start": month_key,
                            "region": region,
                            "product_category": category,
                            "sales_channel": channel,
                            "revenue": round(revenue, 2),
                            "operating_cost": operating_cost,
                            "total_orders": total_orders,
                            "customer_count": customer_count,
                            "units_sold": units_sold,
                            "profit": profit,
                        }
                    )
    return rows


if __name__ == "__main__":
    import csv

    rows = generate_monthly_kpis()
    with open("data/monthly_kpis.csv", "w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
