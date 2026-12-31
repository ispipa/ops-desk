"""Seed minimal incidents for QA/backend integration tests.

Run with:
    python -m qa.fixtures.seed_incidents

This module creates a minimal dataset of incidents that can be used
by integration tests (qa/backend) and e2e tests (qa/e2e).
"""

import os
from datetime import datetime, timezone

from backend.base import Base, engine, SessionLocal
from backend.models import Incident

def seed():
    """Create minimal incidents."""
    db = SessionLocal()
    try:
        # Create 2 incidents for basic flow testing
        incidents = [
            Incident(
                title="Login error",
                description="Admin user cannot sign in",
                priority="high",
                status="open",
                category="software",
            ),
            Incident(
                title="API timeout",
                description="Service unavailable during peak hours",
                priority="medium",
                status="open",
                category="performance",
            ),
        ]
        for inc in incidents:
            db.add(inc)
        db.commit()
        print(f"Seeded {len(incidents)} incidents")
    finally:
        db.close()

if __name__ == "__main__":
    seed()