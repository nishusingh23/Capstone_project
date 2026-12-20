from fastapi import APIRouter

from app.config import Settings
from app.database import ReadOnlyDatabase
from app.investigation import investigate
from app.llm import get_llm_client
from app.schemas import InvestigationRequest, InvestigationResponse


router = APIRouter(prefix="/api", tags=["investigation"])


@router.post("/investigate", response_model=InvestigationResponse)
async def investigate_route(request: InvestigationRequest) -> InvestigationResponse:
    settings = Settings()
    llm = get_llm_client(settings)

    if not settings.github_models_api_key:
        await llm.generate(request.question)

    database = ReadOnlyDatabase(
        database_url=settings.database_url,
        timeout_seconds=settings.sql_query_timeout_seconds,
        max_result_rows=settings.sql_max_result_rows,
    )
    return await investigate(
        question=request.question,
        llm=llm,
        database=database,
    )
