"""Authentication endpoints for Ops Desk backend.

Provides JWT-based login/register/logout with token validation.
Endpoints under /api/v1/auth.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy import select

from ..base import get_db
from ..models import User
from ..schemas import PasswordChange, Token, TokenPayload, UserCreate, UserRead
from ..security import create_access_token, decode_access_token, hash_password, verify_password

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=UserRead, summary="Create a new user account", status_code=201)
def register(user: UserCreate, db=Depends(get_db)):
    """Register a new user with hashed password."""
    # Check if username or email already exists
    stmt = select(User).where((User.username == user.username) | (User.email == user.email))
    existing = db.scalar(stmt)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username or email already registered",
        )

    db_user = User(
        username=user.username,
        email=user.email,
        password_hash=hash_password(user.password),
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


@router.post("/login", response_model=Token, summary="Obtain JWT access token", status_code=200)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db=Depends(get_db)):
    """Login with username/password and receive a JWT access token."""
    # Find user by username
    stmt = select(User).where(User.username == form_data.username)
    user = db.scalar(stmt)
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(subject=user.username)
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/refresh", response_model=Token, summary="Refresh JWT access token", status_code=200)
def refresh_token(token: str = Depends(oauth2_scheme), db=Depends(get_db)):
    """Refresh an access token using a valid token."""
    payload = decode_access_token(token)
    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )
    # The token is valid; we issue a new one with the same subject
    new_access_token = create_access_token(subject=payload["sub"])
    return {"access_token": new_access_token, "token_type": "bearer"}


@router.post("/change-password", response_model=dict, summary="Change user password", status_code=200)
def change_password(
    payload: PasswordChange,
    current_token: str = Depends(oauth2_scheme),
    db=Depends(get_db),
):
    """Change the password of the authenticated user."""
    # Decode the current token to get the username
    payload_data = decode_access_token(current_token)
    if payload_data is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )

    username = payload_data["sub"]
    stmt = select(User).where(User.username == username)
    user = db.scalar(stmt)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Verify old password
    if not verify_password(payload.old_password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Old password is incorrect",
        )

    # Hash and set new password
    user.password_hash = hash_password(payload.new_password)
    db.commit()

    return {"detail": "Password changed successfully"}


@router.get("/me", response_model=UserRead, summary="Get current user info", status_code=200)
def me(current_token: str = Depends(oauth2_scheme), db=Depends(get_db)):
    """Return the userinfo for the authenticated JWT token."""
    payload_data = decode_access_token(current_token)
    if payload_data is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
        )

    username = payload_data["sub"]
    stmt = select(User).where(User.username == username)
    user = db.scalar(stmt)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    return user
