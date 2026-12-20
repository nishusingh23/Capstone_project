from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .config import Settings
from .errors import ApiError, error_envelope
from .logging import RequestIdMiddleware, configure_logging
from .routers.investigation import router as investigation_router


def create_app() -> FastAPI:
    settings = Settings()
    configure_logging(settings.log_level)

    app = FastAPI(title="InsightIQ", version="0.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type", "X-Request-ID"],
    )
    app.add_middleware(RequestIdMiddleware)
    app.include_router(investigation_router)

    @app.exception_handler(ApiError)
    async def api_error_handler(request: Request, error: ApiError) -> JSONResponse:
        error.request_id = getattr(request.state, "request_id", "unknown")
        return JSONResponse(
            status_code=error.status,
            content=error_envelope(error),
            headers={"X-Request-ID": error.request_id},
        )

    @app.get("/api/health")
    async def health() -> dict:
        return {
            "status": "ok",
            "llm_configured": bool(settings.github_models_api_key),
            "model": settings.model,
        }

    return app


app = create_app()
