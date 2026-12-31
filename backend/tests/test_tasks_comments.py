"""Pytest suite for /api/v1/tasks and /api/v1/comments endpoints.

Tests exercise the public HTTP interface against an isolated in-memory SQLite
database, mirroring the pattern used by backend/tests/test_incidents.py.
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from backend.database import Base, get_db
from backend.main import app

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Yield a session bound to the in-memory test database."""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(autouse=True)
def reset_database():
    """Guarantee a clean schema for every test."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    """FastAPI TestClient with the test database injected."""
    app.dependency_overrides[get_db] = override_get_db
    test_client = TestClient(app)
    yield test_client
    app.dependency_overrides.clear()


class TestTasksAPI:
    """End-to-end tests for the /api/v1/tasks endpoints."""

    def _seed_incident(self, client):
        """Create a helper incident and return its id."""
        response = client.post(
            "/api/v1/incidents/", json={"title": "Incident for tasks", "priority": "medium"}
        )
        assert response.status_code == 201
        return response.json()["id"]

    def test_create_task_for_incident_returns_201(self, client):
        incident_id = self._seed_incident(client)
        payload = {"incident_id": incident_id, "title": "Fix login bug", "status": "pending"}
        response = client.post("/api/v1/tasks/", json=payload)
        assert response.status_code == 201, response.text
        data = response.json()
        assert data["title"] == "Fix login bug"
        assert data["status"] == "pending"
        assert data["incident_id"] == incident_id
        assert isinstance(data["id"], int)
        assert data["created_at"] is not None

    def test_create_task_missing_incident_returns_422(self, client):
        payload = {"title": "No incident"}
        response = client.post("/api/v1/tasks/", json=payload)
        assert response.status_code == 422

    def test_create_task_nonexistent_incident_returns_404(self, client):
        payload = {"incident_id": 9999, "title": "Ghost task"}
        response = client.post("/api/v1/tasks/", json=payload)
        assert response.status_code == 404

    def test_list_tasks_for_incident(self, client):
        incident_id = self._seed_incident(client)
        client.post("/api/v1/tasks/", json={"incident_id": incident_id, "title": "Task A"})
        client.post("/api/v1/tasks/", json={"incident_id": incident_id, "title": "Task B"})

        response = client.get("/api/v1/tasks/", params={"incident_id": incident_id})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert all(t["incident_id"] == incident_id for t in data)

    def test_list_tasks_empty_initially(self, client):
        self._seed_incident(client)
        response = client.get("/api/v1/tasks/", params={"incident_id": 1})
        assert response.status_code == 200
        assert response.json() == []


class TestCommentsAPI:
    """End-to-end tests for the /api/v1/comments endpoints."""

    def _seed_incident(self, client):
        response = client.post(
            "/api/v1/incidents/", json={"title": "Incident for comments", "priority": "medium"}
        )
        assert response.status_code == 201
        return response.json()["id"]

    def test_create_comment_for_incident_returns_201(self, client):
        incident_id = self._seed_incident(client)
        payload = {"incident_id": incident_id, "author": "alice", "body": "Looks good"}
        response = client.post("/api/v1/comments/", json=payload)
        assert response.status_code == 201, response.text
        data = response.json()
        assert data["author"] == "alice"
        assert data["body"] == "Looks good"
        assert data["incident_id"] == incident_id
        assert isinstance(data["id"], int)
        assert data["created_at"] is not None

    def test_create_comment_missing_incident_returns_422(self, client):
        payload = {"author": "alice"}
        response = client.post("/api/v1/comments/", json=payload)
        assert response.status_code == 422

    def test_create_comment_nonexistent_incident_returns_404(self, client):
        payload = {"incident_id": 9999, "author": "alice", "body": "Ghost comment"}
        response = client.post("/api/v1/comments/", json=payload)
        assert response.status_code == 404

    def test_list_comments_for_incident(self, client):
        incident_id = self._seed_incident(client)
        client.post("/api/v1/comments/", json={"incident_id": incident_id, "author": "alice", "body": "C1"})
        client.post("/api/v1/comments/", json={"incident_id": incident_id, "author": "bob", "body": "C2"})

        response = client.get("/api/v1/comments/", params={"incident_id": incident_id})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        assert all(c["incident_id"] == incident_id for c in data)
