"""FastAPI application entry point for the Ops Desk backend."""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import Response

from .base import Base, engine
from .routers import assignees, auth, comments, incidents, integrations, operations, priorities, states, tasks

SECURITY_HEADERS = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'; base-uri 'self'; form-action 'self'",
    "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
}


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create DB tables on startup (SQLite for local dev; Docker/PostgreSQL later)."""
    Base.metadata.create_all(bind=engine)
    yield


def create_app() -> FastAPI:
    """Construct and return the FastAPI application."""
    app = FastAPI(
        title="Ops Desk API",
        version="0.1.0",
        description="REST API for the Ops Desk platform (modular monolith).",
        lifespan=lifespan,
    )

    @app.middleware("http")
    async def add_security_headers(request: Request, call_next):
        response: Response = await call_next(request)
        for k, v in SECURITY_HEADERS.items():
            response.headers[k] = v
        # Remove server header to reduce info disclosure
        if "server" in response.headers:
            del response.headers["server"]
        return response

    app.include_router(incidents.router, prefix="/api/v1")
    app.include_router(tasks.router, prefix="/api/v1")
    app.include_router(comments.router, prefix="/api/v1")
    app.include_router(auth.router, prefix="/api/v1")
    app.include_router(states.router, prefix="/api/v1")
    app.include_router(priorities.router, prefix="/api/v1")
    app.include_router(assignees.router, prefix="/api/v1")
    app.include_router(operations.router, prefix="/api/v1")
    app.include_router(integrations.router, prefix="/api/v1")

    @app.get("/", include_in_schema=False, tags=["root"])
    def root() -> dict[str, str]:
        return {"message": "Ops Desk API is running", "docs": "/docs"}

    @app.get("/health", tags=["health"], summary="Health check endpoint")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    return app


app = create_app()