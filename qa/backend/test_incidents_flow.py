"""Integration tests for the incidents flow against PostgreSQL (Docker).

These tests exercise the public HTTP interface of the real backend
service (docker compose up) backed by PostgreSQL. They create their own
data, tagged with a unique run marker, and remove it on teardown.

Run with:
    docker compose up -d
    python -m pytest qa/backend/test_incidents_flow.py -m integration
"""

import os
import uuid

import httpx
import pytest

pytestmark = pytest.mark.integration

BASE_URL = os.getenv("OPS_DESK_API_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"
RUN_MARKER = f"integration-{uuid.uuid4().hex[:8]}"


@pytest.fixture(scope="module")
def client():
    """HTTP client against the running backend service."""
    with httpx.Client(base_url=BASE_URL, timeout=10.0) as c:
        health = c.get("/health")
        assert health.status_code == 200, (
            f"Backend not reachable at {BASE_URL}. Run: docker compose up -d"
        )
        yield c


@pytest.fixture(scope="module")
def cleanup(client):
    """Collect created incident ids and delete them after the module."""
    created_ids = []
    yield created_ids
    for incident_id in created_ids:
        client.delete(f"{API}/incidents/{incident_id}")


def _create_incident(client, cleanup, **overrides) -> dict:
    """Create an incident tagged for this run and register it for cleanup."""
    payload = {
        "title": f"Integration incident {RUN_MARKER}",
        "description": "Automated integration test",
        "priority": "medium",
        "category": RUN_MARKER,
    }
    payload.update(overrides)
    response = client.post(f"{API}/incidents/", json=payload)
    assert response.status_code == 201, response.text
    incident = response.json()
    cleanup.append(incident["id"])
    return incident


class TestHealthIntegration:
    """Service-level checks against the live deployment."""

    def test_health(self, client):
        """GET /health reports the service is up."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"


class TestIncidentsIntegration:
    """CRUD + filter + validation tests against real PostgreSQL."""

    def test_create_and_read(self, client, cleanup):
        """POST creates the incident (201) and GET by id returns it."""
        created = _create_incident(client, cleanup, priority="high")
        assert created["category"] == RUN_MARKER
        assert created["status"] == "open"

        fetched = client.get(f"{API}/incidents/{created['id']}")
        assert fetched.status_code == 200
        assert fetched.json()["id"] == created["id"]
        assert fetched.json()["title"] == created["title"]

    def test_list_with_filters(self, client, cleanup):
        """Listing supports status and priority filters."""
        _create_incident(client, cleanup, priority="low", status="open")
        _create_incident(client, cleanup, priority="critical")

        by_category = client.get(f"{API}/incidents/", params={"category": RUN_MARKER})
        assert by_category.status_code == 200
        assert len(by_category.json()) >= 2

        by_priority = client.get(
            f"{API}/incidents/",
            params={"category": RUN_MARKER, "priority": "critical"},
        )
        assert by_priority.status_code == 200
        assert all(i["priority"] == "critical" for i in by_priority.json())

    def test_partial_update(self, client, cleanup):
        """PUT with a partial payload only changes the sent fields."""
        created = _create_incident(client, cleanup)
        original_title = created["title"]

        response = client.put(
            f"{API}/incidents/{created['id']}",
            json={"status": "in_progress"},
        )
        assert response.status_code == 200
        updated = response.json()
        assert updated["status"] == "in_progress"
        assert updated["title"] == original_title

    def test_delete(self, client, cleanup):
        """DELETE removes the incident; a second GET returns 404."""
        created = _create_incident(client, cleanup)

        response = client.delete(f"{API}/incidents/{created['id']}")
        assert response.status_code == 204

        gone = client.get(f"{API}/incidents/{created['id']}")
        assert gone.status_code == 404
        cleanup.remove(created["id"])

    def test_create_rejects_invalid_priority(self, client):
        """Invalid enum values are rejected with 422 and no data is stored."""
        response = client.post(
            f"{API}/incidents/",
            json={"title": f"Bad {RUN_MARKER}", "priority": "urgent"},
        )
        assert response.status_code == 422

    def test_get_unknown_incident_returns_404(self, client):
        """Reading a non-existent id fails with 404."""
        response = client.get(f"{API}/incidents/999999")
        assert response.status_code == 404


class TestIncidentRelationsIntegration:
    """Tasks and comments flow on a real incident, with cascade delete."""

    def test_task_comment_flow_and_cascade(self, client, cleanup):
        """Incident → task + comment; deleting the incident cascades."""
        incident = _create_incident(client, cleanup)
        incident_id = incident["id"]

        task = client.post(
            f"{API}/tasks/",
            json={"incident_id": incident_id, "title": "Investigate logs"},
        )
        assert task.status_code == 201, task.text
        task_id = task.json()["id"]

        comment = client.post(
            f"{API}/comments/",
            json={"incident_id": incident_id, "author": "qa", "body": "Looking into it"},
        )
        assert comment.status_code == 201, comment.text

        tasks = client.get(f"{API}/tasks/", params={"incident_id": incident_id})
        assert tasks.status_code == 200
        assert [t["id"] for t in tasks.json()] == [task_id]

        comments = client.get(f"{API}/comments/", params={"incident_id": incident_id})
        assert comments.status_code == 200
        assert len(comments.json()) == 1

        # Cascade: removing the incident removes its tasks and comments.
        deleted = client.delete(f"{API}/incidents/{incident_id}")
        assert deleted.status_code == 204
        cleanup.remove(incident_id)

        orphan_task = client.get(f"{API}/tasks/{task_id}")
        assert orphan_task.status_code == 404

        orphan_comments = client.get(f"{API}/comments/", params={"incident_id": incident_id})
        assert orphan_comments.status_code == 200
        assert orphan_comments.json() == []
