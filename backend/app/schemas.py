from pydantic import BaseModel, ConfigDict, Field, field_validator


class InvestigationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    question: str = Field(min_length=1, max_length=1000)
    session_id: str | None = None
    follow_up_approved: bool = False

    @field_validator("question")
    @classmethod
    def reject_blank_question(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            raise ValueError("question must not be blank")
        return stripped


class SQLValidationResult(BaseModel):
    allowed: bool
    reason: str
    statement_count: int = Field(ge=0)
    statement_type: str
    tables: list[str]
    columns: list[str]


class InvestigationResponse(BaseModel):
    business_question: str
    executive_summary: str
    generated_sql: str
    current_value: float | None = None
    comparison_value: float | None = None
    absolute_change: float | None = None
    percentage_change: float | None = None
    verified_observations: list[str]
    hypotheses: list[str]
    supporting_results: list[dict]
    suggested_follow_up_questions: list[str]
