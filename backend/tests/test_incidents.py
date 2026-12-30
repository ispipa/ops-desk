"""Pytest suite for the incidents API.

All tests exercise the public HTTP interface of the /api/v1/incidents
endpoints against an isolated in-memory SQLite database.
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


class TestIncidentCRUD:
    """End-to-end tests for the /api/v1/incidents endpoints."""

    def test_create_incident_returns_created_incident(self, client):
        payload = {
            "title": "Login error",
            "description": "Admin user cannot sign in",
            "priority": "high",
            "category": "software",
        }
        response = client.post("/api/v1/incidents/", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Login error"
        assert data["priority"] == "high"
        assert data["status"] == "open"
        assert data["category"] == "software"
        assert isinstance(data["id"], int)
        assert data["created_at"] is not None

    def test_create_incident_missing_title_returns_422(self, client):
        payload = {"priority": "medium"}
        response = client.post("/api/v1/incidents/", json=payload)
        assert response.status_code == 422

    def test_create_incident_invalid_priority_returns_422(self, client):
        payload = {"title": "Test incident", "priority": "urgent"}
        response = client.post("/api/v1/incidents/", json=payload)
        assert response.status_code == 422

    def test_get_incident_by_id_returns_200(self, client):
        created = client.post(
            "/api/v1/incidents/",
            json={"title": "Test incident", "priority": "medium"},
        ).json()
        response = client.get(f"/api/v1/incidents/{created['id']}")
        assert response.status_code == 200
        assert response.json()["title"] == "Test incident"

    def test_get_incident_not_found_returns_404(self, client):
        response = client.get("/api/v1/incidents/9999")
        assert response.status_code == 404

    def test_list_incidents_returns_empty_list_initially(self, client):
        response = client.get("/api/v1/incidents/")
        assert response.status_code == 200
        assert response.json() == []

    def test_list_incidents_filters_by_status(self, client):
        client.post(
            "/api/v1/incidents/", json={"title": "Open one", "priority": "medium"}
        )
        client.post(
            "/api/v1/incidents/",
            json={"title": "Resolved one", "priority": "medium"},
        )
        all_incidents = client.get("/api/v1/incidents/").json()
        assert len(all_incidents) == 2
        resolved = next(i for i in all_incidents if i["title"] == "Resolved one")
        update_response = client.put(
            f"/api/v1/incidents/{resolved['id']}", json={"status": "resolved"}
        )
        assert update_response.status_code == 200
        assert update_response.json()["status"] == "resolved"

        response = client.get("/api/v1/incidents/", params={"status": "resolved"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["status"] == "resolved"

    def test_list_incidents_filters_by_priority(self, client):
        client.post(
            "/api/v1/incidents/",
            json={"title": "High priority one", "priority": "high"},
        )
        response = client.get("/api/v1/incidents/", params={"priority": "high"})
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["priority"] == "high"

    def test_update_incident_partial(self, client):
        created = client.post(
            "/api/v1/incidents/",
            json={"title": "Original", "priority": "medium"},
        ).json()

        response = client.put(
            f"/api/v1/incidents/{created['id']}", json={"status": "resolved"}
        )
        assert response.status_code == 200
        assert response.json()["status"] == "resolved"

    def test_update_incident_not_found_returns_404(self, client):
        response = client.put(
            "/api/v1/incidents/9999", json={"status": "resolved"}
        )
        assert response.status_code == 404

    def test_delete_incident_removes_record(self, client):
        created = client.post(
            "/api/v1/incidents/",
            json={"title": "To delete", "priority": "low"},
        ).json()
        delete_id = created["id"]
        response = client.delete(f"/api/v1/incidents/{delete_id}")
        assert response.status_code == 204
        get_response = client.get(f"/api/v1/incidents/{delete_id}")
        assert get_response.status_code == 404

    def test_delete_incident_not_found_returns_404(self, client):
        response = client.delete("/api/v1/incidents/9999")
        assert response.status_code == 404
