from fastapi import APIRouter

from app.config import Settings
from app.database import ReadOnlyDatabase, SyntheticDatabase
from app.investigation import investigate
from app.llm import SyntheticLLMClient, get_llm_client
from app.schemas import InvestigationRequest, InvestigationResponse

router = APIRouter(prefix="/api", tags=["investigation"])


@router.post("/investigate", response_model=InvestigationResponse)
async def investigate_route(request: InvestigationRequest) -> InvestigationResponse:
    settings = Settings()
    if settings.github_models_api_key:
        llm = get_llm_client(settings)
        database = ReadOnlyDatabase(
            database_url=settings.database_url,
            timeout_seconds=settings.sql_query_timeout_seconds,
            max_result_rows=settings.sql_max_result_rows,
        )
    else:
        llm = SyntheticLLMClient()
        database = SyntheticDatabase()
    return await investigate(
        question=request.question,
        llm=llm,
        database=database,
    )
