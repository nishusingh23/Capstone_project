from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from .errors import ApiError
from .synthetic_data import generate_synthetic_rows


class ReadOnlyDatabase:
    def __init__(
        self,
        database_url: str,
        timeout_seconds: int,
        max_result_rows: int,
    ) -> None:
        self.timeout_seconds = timeout_seconds
        self.max_result_rows = max_result_rows
        self.engine: Engine = create_engine(
            database_url,
            pool_pre_ping=True,
            connect_args={"connect_timeout": timeout_seconds},
        )

    def fetch_all(self, sql: str) -> list[dict]:
        if not sql.lstrip().upper().startswith("SELECT"):
            raise ApiError(
                code="SQL_REJECTED",
                message="Only SELECT queries may be executed.",
                status=422,
            )

        try:
            with self.engine.connect() as connection:
                result = connection.execute(
                    text(sql),
                    execution_options={"timeout": self.timeout_seconds},
                )
                rows = result.mappings().fetchmany(self.max_result_rows)
                if len(rows) == self.max_result_rows:
                    return [dict(row) for row in rows]
                return [dict(row) for row in rows]
        except ApiError:
            raise
        except Exception as exc:
            raise ApiError(
                code="DATABASE_ERROR",
                message="The database could not execute the approved query.",
                status=503,
            ) from exc


class SyntheticDatabase:
    def __init__(self) -> None:
        self.rows = generate_synthetic_rows()

    def fetch_all(self, sql: str) -> list[dict]:
        sql_lower = sql.lower()
        selected_months = {"2026-02-01", "2026-03-01"}
        filtered = [row for row in self.rows if row["month_start"] in selected_months]

        if "group by month_start, region" in sql_lower:
            grouped: dict[tuple[str, str], dict] = {}
            for row in filtered:
                key = (row["month_start"], row["region"])
                grouped.setdefault(
                    key,
                    {
                        "month_start": row["month_start"],
                        "region": row["region"],
                        "revenue": 0.0,
                    },
                )
                grouped[key]["revenue"] += float(row["revenue"])
            return [dict(row) for row in grouped.values()]

        if "group by product_category" in sql_lower:
            grouped_categories: dict[str, dict] = {}
            for row in filtered:
                category = row["product_category"]
                grouped_categories.setdefault(
                    category,
                    {
                        "product_category": category,
                        "revenue": 0.0,
                        "profit": 0.0,
                    },
                )
                grouped_categories[category]["revenue"] += float(row["revenue"])
                grouped_categories[category]["profit"] += float(row["profit"])
            return [dict(row) for row in grouped_categories.values()]

        if "group by month_start" in sql_lower:
            grouped_months: dict[str, dict] = {}
            for row in filtered:
                month = row["month_start"]
                grouped_months.setdefault(
                    month,
                    {
                        "month_start": month,
                        "revenue": 0.0,
                        "operating_cost": 0.0,
                    },
                )
                grouped_months[month]["revenue"] += float(row["revenue"])
                grouped_months[month]["operating_cost"] += float(row["operating_cost"])
            return [dict(row) for row in grouped_months.values()]

        return [dict(row) for row in filtered[:500]]
