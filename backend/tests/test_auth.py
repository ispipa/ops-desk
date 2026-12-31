"""Pytest suite for auth endpoints.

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
from backend.models import User
from backend.security import create_access_token, decode_access_token, hash_password, verify_password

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


def _register(client, username="testuser", email="test@example.com", password="secret123"):
    """Register a user through the public API and return the response."""
    return client.post(
        "/api/v1/auth/register",
        json={"username": username, "email": email, "password": password},
    )


def _login(client, username="testuser", password="secret123"):
    """Log in through the public API and return the response."""
    return client.post(
        "/api/v1/auth/login",
        data={"username": username, "password": password},
    )


class TestRegister:
    """POST /api/v1/auth/register"""

    def test_register_returns_201_and_user(self, client):
        """Registering a new user returns 201 with public user data."""
        response = _register(client)
        assert response.status_code == 201, response.text
        body = response.json()
        assert body["username"] == "testuser"
        assert body["email"] == "test@example.com"
        assert "password_hash" not in body

    def test_register_duplicate_username_returns_400(self, client):
        """Registering the same username twice fails with 400."""
        first = _register(client)
        assert first.status_code == 201
        second = _register(client, email="other@example.com")
        assert second.status_code == 400
        assert "already registered" in second.json()["detail"]

    def test_register_short_password_returns_422(self, client):
        """A password shorter than 6 characters is rejected with 422."""
        response = _register(client, password="123")
        assert response.status_code == 422

    def test_register_password_is_hashed(self, client):
        """The stored password is never the plaintext password."""
        _register(client, password="secret123")
        with TestingSessionLocal() as db:
            user = db.query(User).filter(User.username == "testuser").one()
            assert user.password_hash != "secret123"
            assert verify_password("secret123", user.password_hash)


class TestLogin:
    """POST /api/v1/auth/login"""

    def test_login_returns_token(self, client):
        """Login with correct credentials returns a bearer token."""
        _register(client)
        response = _login(client)
        assert response.status_code == 200, response.text
        body = response.json()
        assert body["token_type"] == "bearer"
        assert decode_access_token(body["access_token"]) is not None
        assert decode_access_token(body["access_token"])["sub"] == "testuser"

    def test_login_wrong_password_returns_401(self, client):
        """Login with a wrong password fails with 401."""
        _register(client)
        response = _login(client, password="wrongpass")
        assert response.status_code == 401
        assert response.json()["detail"] == "Incorrect username or password"

    def test_login_unknown_user_returns_401(self, client):
        """Login for a user that does not exist fails with 401."""
        response = _login(client, username="ghost")
        assert response.status_code == 401


class TestProtectedEndpoints:
    """Endpoints guarded by the JWT bearer scheme."""

    def _auth_header(self, client):
        _register(client)
        token = _login(client).json()["access_token"]
        return {"Authorization": f"Bearer {token}"}

    def test_me_returns_current_user(self, client):
        """GET /auth/me with a valid token returns the user."""
        headers = self._auth_header(client)
        response = client.get("/api/v1/auth/me", headers=headers)
        assert response.status_code == 200, response.text
        assert response.json()["username"] == "testuser"

    def test_me_without_token_returns_401(self, client):
        """GET /auth/me without a token is rejected."""
        response = client.get("/api/v1/auth/me")
        assert response.status_code == 401

    def test_me_with_garbage_token_returns_401(self, client):
        """GET /auth/me with an invalid token is rejected."""
        response = client.get(
            "/api/v1/auth/me", headers={"Authorization": "Bearer not-a-token"}
        )
        assert response.status_code == 401

    def test_refresh_returns_new_token(self, client):
        """POST /auth/refresh with a valid token returns a fresh token."""
        headers = self._auth_header(client)
        response = client.post("/api/v1/auth/refresh", headers=headers)
        assert response.status_code == 200, response.text
        assert decode_access_token(response.json()["access_token"])["sub"] == "testuser"

    def test_change_password_roundtrip(self, client):
        """Password change invalidates the old password."""
        _register(client, password="secret123")
        headers = self._auth_header(client)
        response = client.post(
            "/api/v1/auth/change-password",
            json={"old_password": "secret123", "new_password": "newsecret456"},
            headers=headers,
        )
        assert response.status_code == 200, response.text

        # Old password no longer works, new one does.
        assert _login(client, password="secret123").status_code == 401
        assert _login(client, password="newsecret456").status_code == 200

    def test_change_password_wrong_old_returns_400(self, client):
        """Changing the password with a wrong old password fails."""
        headers = self._auth_header(client)
        response = client.post(
            "/api/v1/auth/change-password",
            json={"old_password": "wrongpass", "new_password": "newsecret456"},
            headers=headers,
        )
        assert response.status_code == 400
