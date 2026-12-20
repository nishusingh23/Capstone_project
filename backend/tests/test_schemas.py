import pytest
from pydantic import ValidationError

from app.schemas import InvestigationRequest, SQLValidationResult


def test_investigation_request_requires_nonempty_question() -> None:
    with pytest.raises(ValidationError):
        InvestigationRequest(question=" ")


def test_sql_validation_result_rejects_unknown_table_flag() -> None:
    result = SQLValidationResult(
        allowed=False,
        reason="Unknown table",
        statement_count=1,
        statement_type="SELECT",
        tables=["unknown"],
        columns=[],
    )

    assert result.allowed is False
    assert result.reason == "Unknown table"
