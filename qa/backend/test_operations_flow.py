"""Integration tests for Ops Desk operations (states, priorities, assignees, comments)
against the live backend (PostgreSQL).

Run with:
    docker compose up -d
    python -m pytest qa/backend/test_operations_flow.py -m integration
"""

import pytest
import httpx
import os

pytestmark = pytest.mark.integration

BASE_URL = os.getenv("OPS_DESK_API_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"


@pytest.fixture(scope="module")
def client():
    """HTTP client against the running backend service."""
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as c:
        health = c.get("/health")
        assert health.status_code == 200, (
            f"Backend not reachable at {BASE_URL}. Run: docker compose up -d"
        )
        yield c


# ─── States CRUD ──────────────────────────────────────────────────────────────

class TestStatesCRUD:
    def test_create_list_get_delete(self, client):
        """Create, list, get by id, and delete a state."""
        resp = client.post(f"{API}/states/", json={"name": "open", "description": "Initial state", "color": "blue"})
        assert resp.status_code == 201, resp.text
        state_id = resp.json()["id"]

        resp = client.get(f"{API}/states/")
        assert resp.status_code == 200, resp.text
        assert isinstance(resp.json(), list)

        resp = client.get(f"{API}/states/{state_id}")
        assert resp.status_code == 200, resp.text

        resp = client.delete(f"{API}/states/{state_id}")
        assert resp.status_code == 204, resp.text

        resp = client.get(f"{API}/states/{state_id}")
        assert resp.status_code == 404, resp.text

    def test_get_state_not_found(self, client):
        resp = client.get(f"{API}/states/999999")
        assert resp.status_code == 404, resp.text


# ─── Priorities CRUD ───────────────────────────────────────────────────────────

class TestPrioritiesCRUD:
    def test_create_list_get_delete(self, client):
        """Create, list, get by id, and delete a priority."""
        resp = client.post(f"{API}/priorities/", json={"name": "high", "description": "High", "color": "red"})
        assert resp.status_code == 201, resp.text
        priority_id = resp.json()["id"]

        resp = client.get(f"{API}/priorities/")
        assert resp.status_code == 200, resp.text

        resp = client.get(f"{API}/priorities/{priority_id}")
        assert resp.status_code == 200, resp.text

        resp = client.delete(f"{API}/priorities/{priority_id}")
        assert resp.status_code == 204, resp.text

    def test_get_priority_not_found(self, client):
        resp = client.get(f"{API}/priorities/999999")
        assert resp.status_code == 404, resp.text


# ─── Assignees CRUD ───────────────────────────────────────────────────────────

class TestAssigneesCRUD:
    def test_create_list_get_delete(self, client):
        """Create, list, get by id, and delete an assignee."""
        resp = client.post(f"{API}/assignees/", json={"name": "Alice", "email": "alice@example.com", "role": "lead"})
        assert resp.status_code == 201, resp.text
        assignee_id = resp.json()["id"]

        resp = client.get(f"{API}/assignees/")
        assert resp.status_code == 200, resp.text

        resp = client.get(f"{API}/assignees/{assignee_id}")
        assert resp.status_code == 200, resp.text

        resp = client.delete(f"{API}/assignees/{assignee_id}")
        assert resp.status_code == 204, resp.text

    def test_get_assignee_not_found(self, client):
        resp = client.get(f"{API}/assignees/999999")
        assert resp.status_code == 404, resp.text


# ─── Comments CRUD ────────────────────────────────────────────────────────────

class TestCommentsCRUD:
    def test_create_comment_for_incident(self, client):
        """Create an incident, then a comment on it."""
        incident_resp = client.post(
            f"{API}/incidents/",
            json={"title": "Integration incident for comments", "priority": "medium"},
        )
        assert incident_resp.status_code == 201, incident_resp.text
        incident_id = incident_resp.json()["id"]

        comment_resp = client.post(
            f"{API}/comments/",
            json={"incident_id": incident_id, "author": "alice", "body": "First comment"},
        )
        assert comment_resp.status_code == 201, comment_resp.text
        assert comment_resp.json()["incident_id"] == incident_id

        # List comments for that incident
        list_resp = client.get(f"{API}/comments/", params={"incident_id": incident_id})
        assert list_resp.status_code == 200, list_resp.text
        assert len(list_resp.json()) >= 1

    def test_create_comment_nonexistent_incident_returns_404(self, client):
        resp = client.post(
            f"{API}/comments/",
            json={"incident_id": 999999, "author": "alice", "body": "Ghost"},
        )
        assert resp.status_code == 404, resp.text

    def test_list_comments_missing_incident_returns_422(self, client):
        resp = client.get(f"{API}/comments/")
        assert resp.status_code == 422, resp.text

    def test_get_comment_404(self, client):
        resp = client.get(f"{API}/comments/999999")
        assert resp.status_code == 404, resp.text
