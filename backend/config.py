"""Application configuration.

Reads settings from environment variables with sensible development defaults.
SQLite is used locally until Docker/PostgreSQL are available.
"""

import os


class Settings:
    """Settings container for the Ops Desk backend."""

    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./ops_desk.db")


settings = Settings()
