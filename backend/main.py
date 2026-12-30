"""FastAPI application entry point for the Ops Desk backend."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from . import database
from .routers import incidents


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create DB tables on startup (SQLite for local dev; Docker/PostgreSQL later)."""
    database.Base.metadata.create_all(bind=database.engine)
    yield


def create_app() -> FastAPI:
    """Construct and return the FastAPI application."""
    app = FastAPI(
        title="Ops Desk API",
        version="0.1.0",
        description="REST API for the Ops Desk platform (modular monolith).",
        lifespan=lifespan,
    )

    app.include_router(incidents.router, prefix="/api/v1")

    @app.get("/", include_in_schema=False, tags=["root"])
    def root() -> dict[str, str]:
        return {"message": "Ops Desk API is running", "docs": "/docs"}

    @app.get("/health", tags=["health"], summary="Health check endpoint")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()
