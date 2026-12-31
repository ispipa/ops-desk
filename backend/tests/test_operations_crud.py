"""Pytest suite for State, Priority and Assignee CRUD endpoints.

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


class TestStates:
    """POST /api/v1/states, GET /api/v1/states, GET /{id}, DELETE /{id}"""

    def test_create_state(self, client):
        response = client.post(
            "/api/v1/states", json={"name": "in_progress", "description": "d", "color": "orange"}
        )
        assert response.status_code == 201, response.text
        assert response.json()["name"] == "in_progress"

    def test_list_states(self, client):
        client.post("/api/v1/states", json={"name": "open"})
        client.post("/api/v1/states", json={"name": "resolved"})
        response = client.get("/api/v1/states")
        assert response.status_code == 200
        assert len(response.json()) == 2

    def test_get_state_404(self, client):
        response = client.get("/api/v1/states/999")
        assert response.status_code == 404

    def test_delete_state_204(self, client):
        response = client.post("/api/v1/states", json={"name": "closed"})
        state_id = response.json()["id"]
        delete_response = client.delete(f"/api/v1/states/{state_id}")
        assert delete_response.status_code == 204
        get_response = client.get(f"/api/v1/states/{state_id}")
        assert get_response.status_code == 404


class TestPriorities:
    """POST /api/v1/priorities, GET /api/v1/priorities, GET /{id}, DELETE /{id}"""

    def test_create_priority(self, client):
        response = client.post(
            "/api/v1/priorities", json={"name": "high", "description": "d", "color": "red"}
        )
        assert response.status_code == 201, response.text
        assert response.json()["name"] == "high"

    def test_list_priorities(self, client):
        client.post("/api/v1/priorities", json={"name": "low"})
        client.post("/api/v1/priorities", json={"name": "critical"})
        response = client.get("/api/v1/priorities")
        assert response.status_code == 200
        assert len(response.json()) == 2

    def test_get_priority_404(self, client):
        response = client.get("/api/v1/priorities/999")
        assert response.status_code == 404

    def test_delete_priority_204(self, client):
        response = client.post("/api/v1/priorities", json={"name": "low"})
        priority_id = response.json()["id"]
        delete_response = client.delete(f"/api/v1/priorities/{priority_id}")
        assert delete_response.status_code == 204


class TestAssignees:
    """POST /api/v1/assignees, GET /api/v1/assignees, GET /{id}, DELETE /{id}"""

    def test_create_assignee(self, client):
        response = client.post(
            "/api/v1/assignees", json={"name": "Alice", "email": "alice@example.com", "role": "lead"}
        )
        assert response.status_code == 201, response.text
        assert response.json()["name"] == "Alice"

    def test_list_assignees(self, client):
        client.post("/api/v1/assignees", json={"name": "Bob"})
        client.post("/api/v1/assignees", json={"name": "Carol"})
        response = client.get("/api/v1/assignees")
        assert response.status_code == 200
        assert len(response.json()) == 2

    def test_get_assignee_404(self, client):
        response = client.get("/api/v1/assignees/999")
        assert response.status_code == 404

    def test_delete_assignee_204(self, client):
        response = client.post("/api/v1/assignees", json={"name": "Dave"})
        assignee_id = response.json()["id"]
        delete_response = client.delete(f"/api/v1/assignees/{assignee_id}")
        assert delete_response.status_code == 204
