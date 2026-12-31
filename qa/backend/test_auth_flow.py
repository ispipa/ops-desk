"""Integration tests for the auth flow against the live backend (PostgreSQL).

Exercise the real /api/v1/auth endpoints with both happy-path and
adversarial cases (tampered tokens, wrong secrets, expired tokens,
missing credentials). Test users are tagged with a unique run marker
and removed directly from the database on teardown.

Run with:
    docker compose up -d
    python -m pytest qa/backend/test_auth_flow.py -m integration
"""

import os
import time
import uuid

import httpx
import jwt
import pytest

pytestmark = pytest.mark.integration

BASE_URL = os.getenv("OPS_DESK_API_URL", "http://localhost:8000")
API = f"{BASE_URL}/api/v1"
RUN_MARKER = f"authint-{uuid.uuid4().hex[:8]}"

# Matches backend/security.py development default. The live service must
# run with this same secret for the "wrong secret" adversarial case to be
# meaningful; production deployments override JWT_SECRET.
SERVICE_JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")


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
def cleanup():
    """Delete every user created by this run, directly in PostgreSQL."""
    yield
    import psycopg

    url = os.getenv(
        "DATABASE_URL", "postgresql://opsdesk:opsdesk@localhost:5432/opsdesk"
    )
    with psycopg.connect(url) as conn:
        conn.execute(
            "DELETE FROM users WHERE username LIKE %s",
            (f"{RUN_MARKER}%",),
        )
        conn.commit()


def _register(client, cleanup, suffix="1", password="secret123", email=None):
    """Register a user tagged for this run and register cleanup."""
    username = f"{RUN_MARKER}-{suffix}"
    payload = {
        "username": username,
        "email": email or f"{username}@integration.test",
        "password": password,
    }
    response = client.post(f"{API}/auth/register", json=payload)
    assert response.status_code == 201, response.text
    return response.json()


def _login(client, username, password):
    """Log in and return the raw response."""
    return client.post(
        f"{API}/auth/login",
        data={"username": username, "password": password},
    )


def _make_token(payload, secret=SERVICE_JWT_SECRET, algorithm="HS256"):
    """Forge a JWT locally to feed adversarial cases."""
    return jwt.encode(payload, secret, algorithm=algorithm)


class TestRegisterIntegration:
    """Happy-path and validation cases for /auth/register."""

    def test_register_returns_public_user_without_secret_fields(self, client, cleanup):
        created = _register(client, cleanup)
        assert created["username"].startswith(RUN_MARKER)
        assert "password_hash" not in created
        assert "password" not in created

    def test_register_duplicate_username_returns_400(self, client, cleanup):
        _register(client, cleanup, suffix="dup")
        response = client.post(
            f"{API}/auth/register",
            json={
                "username": f"{RUN_MARKER}-dup",
                "email": f"other-{RUN_MARKER}@integration.test",
                "password": "secret123",
            },
        )
        assert response.status_code == 400

    def test_register_duplicate_email_returns_400(self, client, cleanup):
        _register(client, cleanup, suffix="mail")
        response = client.post(
            f"{API}/auth/register",
            json={
                "username": f"{RUN_MARKER}-mail2",
                "email": f"{RUN_MARKER}-mail@integration.test",
                "password": "secret123",
            },
        )
        assert response.status_code == 400

    def test_register_short_password_returns_422(self, client, cleanup):
        response = client.post(
            f"{API}/auth/register",
            json={
                "username": f"{RUN_MARKER}-short",
                "email": f"{RUN_MARKER}-short@integration.test",
                "password": "123",
            },
        )
        assert response.status_code == 422


class TestLoginIntegration:
    """Happy-path and break-in attempts for /auth/login."""

    def test_login_returns_bearer_token(self, client, cleanup):
        user = _register(client, cleanup, suffix="login")
        response = _login(client, user["username"], "secret123")
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["token_type"] == "bearer"
        assert body["access_token"]

    def test_login_wrong_password_returns_401(self, client, cleanup):
        user = _register(client, cleanup, suffix="badpw")
        response = _login(client, user["username"], "totally-wrong")
        assert response.status_code == 401

    def test_login_unknown_user_returns_401(self, client, cleanup):
        response = _login(client, f"{RUN_MARKER}-ghost", "whatever123")
        assert response.status_code == 401

    def test_login_response_is_uniform_for_wrong_user_and_wrong_password(
        self, client, cleanup
    ):
        """No user enumeration: both failures return the same detail."""
        user = _register(client, cleanup, suffix="enum")
        wrong_pw = _login(client, user["username"], "wrong-password")
        wrong_user = _login(client, f"{RUN_MARKER}-nope", "wrong-password")
        assert wrong_pw.status_code == wrong_user.status_code == 401
        assert wrong_pw.json() == wrong_user.json()


class TestProtectedAccessIntegration:
    """Break-in attempts against Bearer-protected endpoints."""

    def _headers(self, client, cleanup):
        user = _register(client, cleanup, suffix=f"me-{uuid.uuid4().hex[:6]}")
        token = _login(client, user["username"], "secret123").json()["access_token"]
        return user, {"Authorization": f"Bearer {token}"}

    def test_me_with_valid_token(self, client, cleanup):
        user, headers = self._headers(client, cleanup)
        response = client.get(f"{API}/auth/me", headers=headers)
        assert response.status_code == 200
        assert response.json()["username"] == user["username"]

    def test_me_without_token_returns_401(self, client, cleanup):
        response = client.get(f"{API}/auth/me")
        assert response.status_code == 401

    def test_me_with_garbage_token_returns_401(self, client, cleanup):
        response = client.get(
            f"{API}/auth/me", headers={"Authorization": "Bearer not.a.jwt"}
        )
        assert response.status_code == 401

    def test_me_with_token_signed_by_wrong_secret_returns_401(self, client, cleanup):
        """A token forged with another secret must be rejected."""
        token = _make_token(
            {"sub": f"{RUN_MARKER}-forged", "exp": int(time.time()) + 600},
            secret="attacker-controlled-secret",
        )
        response = client.get(
            f"{API}/auth/me", headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 401

    def test_me_with_expired_token_returns_401(self, client, cleanup):
        token = _make_token(
            {"sub": f"{RUN_MARKER}-expired", "exp": int(time.time()) - 3600}
        )
        response = client.get(
            f"{API}/auth/me", headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 401

    def test_me_with_tampered_payload_returns_401(self, client, cleanup):
        """Changing the payload invalidates the signature."""
        user, headers = self._headers(client, cleanup)
        token = _login(client, user["username"], "secret123").json()["access_token"]
        tampered = token.split(".")
        tampered[1] = tampered[1][:-2] + b"AA" if isinstance(tampered[1], bytes) else tampered[1][:-2] + "AA"
        forged = ".".join(tampered)
        response = client.get(
            f"{API}/auth/me", headers={"Authorization": f"Bearer {forged}"}
        )
        assert response.status_code == 401

    def test_me_with_alg_none_token_returns_401(self, client, cleanup):
        """A header claiming alg=none (unsigned token) must be rejected."""
        import base64
        import json

        header = base64.urlsafe_b64encode(
            json.dumps({"alg": "none", "typ": "JWT"}).encode()
        ).rstrip(b"=")
        payload = base64.urlsafe_b64encode(
            json.dumps({"sub": f"{RUN_MARKER}-none", "exp": int(time.time()) + 600}).encode()
        ).rstrip(b"=")
        unsigned = f"{header.decode()}.{payload.decode()}."
        response = client.get(
            f"{API}/auth/me", headers={"Authorization": f"Bearer {unsigned}"}
        )
        assert response.status_code == 401


class TestRefreshAndPasswordChangeIntegration:
    """Refresh and change-password flows against the live service."""

    def test_refresh_returns_new_valid_token(self, client, cleanup):
        user = _register(client, cleanup, suffix="refresh")
        token = _login(client, user["username"], "secret123").json()["access_token"]
        response = client.post(
            f"{API}/auth/refresh", headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 200, response.text
        assert response.json()["access_token"] != token

    def test_refresh_with_expired_token_returns_401(self, client, cleanup):
        token = _make_token(
            {"sub": f"{RUN_MARKER}-rexp", "exp": int(time.time()) - 60}
        )
        response = client.post(
            f"{API}/auth/refresh", headers={"Authorization": f"Bearer {token}"}
        )
        assert response.status_code == 401

    def test_change_password_roundtrip(self, client, cleanup):
        user = _register(client, cleanup, suffix="change")
        token = _login(client, user["username"], "secret123").json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        response = client.post(
            f"{API}/auth/change-password",
            json={"old_password": "secret123", "new_password": "brand-new-456"},
            headers=headers,
        )
        assert response.status_code == 200, response.text

        assert _login(client, user["username"], "secret123").status_code == 401
        assert _login(client, user["username"], "brand-new-456").status_code == 200

    def test_change_password_wrong_old_returns_400(self, client, cleanup):
        user = _register(client, cleanup, suffix="wrongold")
        token = _login(client, user["username"], "secret123").json()["access_token"]
        response = client.post(
            f"{API}/auth/change-password",
            json={"old_password": "not-my-password", "new_password": "brand-new-456"},
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 400

    def test_change_password_requires_auth(self, client, cleanup):
        response = client.post(
            f"{API}/auth/change-password",
            json={"old_password": "secret123", "new_password": "brand-new-456"},
        )
        assert response.status_code == 401
