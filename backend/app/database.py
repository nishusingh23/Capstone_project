from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from .errors import ApiError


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
