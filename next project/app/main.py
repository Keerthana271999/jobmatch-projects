from contextlib import asynccontextmanager
import logging
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from app.api.routes import health, recommendations
from app.core.config import settings
from app.db.init_db import initialize_database

logger = logging.getLogger(__name__)
FRONTEND_DIR = Path(__file__).resolve().parents[1] / "frontend"


@asynccontextmanager
async def lifespan(_: FastAPI):
    initialize_database()
    yield


def create_app() -> FastAPI:
    application = FastAPI(
        title="Resume-Based Project Recommendation System",
        description="Get explainable project recommendations based only on skills found in your resume.",
        version="1.0.0",
        lifespan=lifespan,
    )
    if settings.cors_origins:
        application.add_middleware(
            CORSMiddleware,
            allow_origins=list(settings.cors_origins),
            allow_credentials=False,
            allow_methods=["GET", "POST"],
            allow_headers=["Content-Type"],
        )

    application.include_router(health.router, prefix="/api/v1")
    application.include_router(recommendations.router, prefix="/api/v1")
    application.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

    @application.get("/", include_in_schema=False)
    async def upload_page() -> FileResponse:
        return FileResponse(FRONTEND_DIR / "index.html")

    @application.get("/results", include_in_schema=False)
    async def results_page() -> FileResponse:
        return FileResponse(FRONTEND_DIR / "results.html")

    @application.exception_handler(Exception)
    async def unexpected_error_handler(request: Request, exc: Exception) -> JSONResponse:
        logger.exception("Unexpected application error on %s.", request.url.path)
        return JSONResponse(
            status_code=500,
            content={
                "detail": {
                    "code": "INTERNAL_SERVER_ERROR",
                    "message": "Something went wrong. Please try again.",
                }
            },
        )

    return application


app = create_app()
