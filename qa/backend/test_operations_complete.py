"""Integration tests for Ops Desk Operations CRUD and stats
against the live backend (PostgreSQL).

Run with:
    docker compose up -d
    python -m pytest qa/backend/test_operations_complete.py -m integration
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


# ─── Operations CRUD ──────────────────────────────────────────────────────────

class TestOperationsCRUD:
    """CRUD operations for the new /api/v1/operations endpoint."""

    def test_create_operation(self, client):
        """Create a new operation."""
        resp = client.post(
            f"{API}/operations/",
            json={
                "title": "Fix login bug",
                "description": "Login fails with expired tokens",
                "priority": "high",
                "category": "bug",
            },
        )
        assert resp.status_code == 201, resp.text
        data = resp.json()
        assert data["title"] == "Fix login bug"
        assert data["status"] == "open"
        assert data["priority"] == "high"
        assert data["category"] == "bug"
        assert data["id"] > 0

    def test_create_operation_validation_error(self, client):
        """Missing required title returns 422."""
        resp = client.post(f"{API}/operations/", json={"priority": "high"})
        assert resp.status_code == 422, resp.text

    def test_list_operations(self, client):
        """List operations returns a list."""
        resp = client.get(f"{API}/operations/")
        assert resp.status_code == 200, resp.text
        assert isinstance(resp.json(), list)

    def test_get_operation_by_id(self, client):
        """Get a single operation by its id."""
        # First create one
        create = client.post(
            f"{API}/operations/",
            json={"title": "Review docs", "priority": "medium", "category": "docs"},
        )
        assert create.status_code == 201
        op_id = create.json()["id"]

        resp = client.get(f"{API}/operations/{op_id}")
        assert resp.status_code == 200, resp.text
        assert resp.json()["id"] == op_id

    def test_get_operation_not_found(self, client):
        resp = client.get(f"{API}/operations/999999")
        assert resp.status_code == 404, resp.text

    def test_update_operation(self, client):
        """Partially update an operation."""
        create = client.post(
            f"{API}/operations/",
            json={"title": "Update me", "priority": "low"},
        )
        assert create.status_code == 201
        op_id = create.json()["id"]

        resp = client.put(
            f"{API}/operations/{op_id}",
            json={"status": "in_progress", "priority": "high"},
        )
        assert resp.status_code == 200, resp.text
        assert resp.json()["status"] == "in_progress"
        assert resp.json()["priority"] == "high"
        assert resp.json()["title"] == "Update me"

    def test_update_operation_not_found(self, client):
        resp = client.put(f"{API}/operations/999999", json={"title": "x"})
        assert resp.status_code == 404, resp.text

    def test_delete_operation(self, client):
        """Delete an operation."""
        create = client.post(
            f"{API}/operations/", json={"title": "To delete", "priority": "low"}
        )
        assert create.status_code == 201
        op_id = create.json()["id"]

        resp = client.delete(f"{API}/operations/{op_id}")
        assert resp.status_code == 204, resp.text

        resp = client.get(f"{API}/operations/{op_id}")
        assert resp.status_code == 404, resp.text

    def test_delete_operation_not_found(self, client):
        resp = client.delete(f"{API}/operations/999999")
        assert resp.status_code == 404, resp.text


# ─── Operations Filtering ─────────────────────────────────────────────────────

class TestOperationsFiltering:
    """Filtering operations by status and priority."""

    def test_filter_by_status(self, client):
        """Filter operations by status query parameter."""
        # Create operations with different statuses
        client.post(
            f"{API}/operations/",
            json={"title": "Op open", "status": "open", "priority": "medium"},
        )
        client.post(
            f"{API}/operations/",
            json={"title": "Op closed", "status": "closed", "priority": "medium"},
        )

        resp = client.get(f"{API}/operations/?status=open")
        assert resp.status_code == 200, resp.text
        results = resp.json()
        assert len(results) >= 1
        assert all(op["status"] == "open" for op in results)

    def test_filter_by_priority(self, client):
        """Filter operations by priority query parameter."""
        client.post(
            f"{API}/operations/",
            json={"title": "Op high", "status": "open", "priority": "high"},
        )
        client.post(
            f"{API}/operations/",
            json={"title": "Op low", "status": "open", "priority": "low"},
        )

        resp = client.get(f"{API}/operations/?priority=high")
        assert resp.status_code == 200, resp.text
        results = resp.json()
        assert len(results) >= 1
        assert all(op["priority"] == "high" for op in results)


# ─── Operations Stats ─────────────────────────────────────────────────────────

class TestOperationsStats:
    """Stats endpoint for operations."""

    def test_get_operations_stats(self, client):
        """Stats returns total, by_status and by_priority."""
        resp = client.get(f"{API}/operations/stats")
        assert resp.status_code == 200, resp.text
        data = resp.json()
        assert "total" in data
        assert "by_status" in data
        assert "by_priority" in data
        assert isinstance(data["total"], int)
        assert isinstance(data["by_status"], dict)
        assert isinstance(data["by_priority"], dict)

    def test_stats_structure(self, client):
        """Verify stats fields are well-formed."""
        resp = client.get(f"{API}/operations/stats")
        assert resp.status_code == 200
        data = resp.json()
        assert "total" in data
        assert data["total"] >= 0
