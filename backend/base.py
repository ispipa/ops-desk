"""Shared base for the Ops Desk backend.

This module centralizes the imports and configuration that are common to all
backend modules (models, routers, crud, alembic migrations) so that each
FASE 1 task (T1 Alembic/migration, T2 model extensions, T3 API contracts)
can rely on a single, stable surface.

Subagent tasks are scoped to the files below and are forbidden from editing
modules that already provide the shared pieces.
"""

from .config import settings
from .database import Base, SessionLocal, engine, get_db

__all__ = ["settings", "Base", "engine", "SessionLocal", "get_db"]
