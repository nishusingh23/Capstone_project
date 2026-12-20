import sqlglot
from sqlglot import exp

from .metadata import APPROVED_COLUMNS, APPROVED_TABLES
from .schemas import SQLValidationResult


def validate_sql(sql: str) -> SQLValidationResult:
    try:
        expressions = sqlglot.parse(sql, read="mysql")
    except sqlglot.errors.ParseError as exc:
        return SQLValidationResult(
            allowed=False,
            reason=f"SQL syntax is invalid: {exc}",
            statement_count=0,
            statement_type="INVALID",
            tables=[],
            columns=[],
        )

    expressions = [expression for expression in expressions if expression is not None]
    if len(expressions) != 1:
        return SQLValidationResult(
            allowed=False,
            reason="Exactly one SQL statement is allowed.",
            statement_count=len(expressions),
            statement_type="MULTIPLE",
            tables=[],
            columns=[],
        )

    statement = expressions[0]
    if not isinstance(statement, exp.Select):
        return SQLValidationResult(
            allowed=False,
            reason="Only SELECT statements are allowed.",
            statement_count=1,
            statement_type=statement.key.upper(),
            tables=[],
            columns=[],
        )

    tables = sorted({table.name for table in statement.find_all(exp.Table)})
    unknown_tables = [table for table in tables if table not in APPROVED_TABLES]
    if unknown_tables:
        return SQLValidationResult(
            allowed=False,
            reason=f"Unknown or unapproved table: {unknown_tables[0]}",
            statement_count=1,
            statement_type="SELECT",
            tables=tables,
            columns=[],
        )

    columns = sorted(
        {
            column.name
            for column in statement.find_all(exp.Column)
            if column.name
        }
    )
    approved_columns = set().union(*(APPROVED_COLUMNS.values()))
    unknown_columns = [column for column in columns if column not in approved_columns]
    if unknown_columns:
        return SQLValidationResult(
            allowed=False,
            reason=f"Unknown or unapproved column: {unknown_columns[0]}",
            statement_count=1,
            statement_type="SELECT",
            tables=tables,
            columns=columns,
        )

    return SQLValidationResult(
        allowed=True,
        reason="Approved read-only SELECT.",
        statement_count=1,
        statement_type="SELECT",
        tables=tables,
        columns=columns,
    )
