"""Pydantic schemas (request/response contracts) for the API."""

from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

IncidentStatus = Literal["open", "in_progress", "resolved", "closed"]
IncidentPriority = Literal["low", "medium", "high", "critical"]


class IncidentCreate(BaseModel):
    """Payload to create a new incident."""

    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    priority: IncidentPriority = "medium"
    category: Optional[str] = Field(None, max_length=100)


class IncidentUpdate(BaseModel):
    """Payload to partially update an incident."""

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    status: Optional[IncidentStatus] = None
    priority: Optional[IncidentPriority] = None
    category: Optional[str] = Field(None, max_length=100)


class IncidentRead(BaseModel):
    """Incident representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    status: IncidentStatus
    priority: IncidentPriority
    category: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None


TaskStatus = Literal["pending", "in_progress", "done"]


class TaskCreate(BaseModel):
    """Payload to create a new task."""

    incident_id: int = Field(..., gt=0)
    title: str = Field(..., min_length=1, max_length=200)
    status: TaskStatus = "pending"


class TaskUpdate(BaseModel):
    """Payload to partially update a task."""

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    status: Optional[TaskStatus] = None


class TaskRead(BaseModel):
    """Task representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    incident_id: int
    title: str
    status: TaskStatus
    created_at: datetime
    updated_at: Optional[datetime] = None


class CommentCreate(BaseModel):
    """Payload to create a new comment."""

    incident_id: int = Field(..., gt=0)
    author: str = Field(..., min_length=1, max_length=100)
    body: str = Field(..., min_length=1)


class CommentRead(BaseModel):
    """Comment representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    incident_id: int
    author: str
    body: str
    created_at: datetime


class Token(BaseModel):
    """Payload for JWT token response."""

    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    """Payload decoded from JWT token."""

    sub: str  # username/email
    exp: datetime  # expiration
    iat: datetime  # issued at
    jti: str | None = None  # JWT ID for revocation


class UserCreate(BaseModel):
    """Payload to create a new user."""

    username: str = Field(..., min_length=1, max_length=100)
    email: Optional[str] = Field(None, max_length=200)
    password: str = Field(..., min_length=6, max_length=200)


class UserRead(BaseModel):
    """User representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: Optional[str] = None
    is_active: bool = True
    created_at: datetime
    updated_at: Optional[datetime] = None


class PasswordChange(BaseModel):
    """Payload for password change request."""

    old_password: str = Field(..., min_length=6, max_length=200)
    new_password: str = Field(..., min_length=6, max_length=200)


class StateCreate(BaseModel):
    """Payload to create a state."""

    name: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = Field(None, max_length=200)
    color: Optional[str] = Field(None, max_length=20)


class StateRead(BaseModel):
    """State representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: Optional[str] = None
    color: Optional[str] = None


class PriorityCreate(BaseModel):
    """Payload to create a priority."""

    name: str = Field(..., min_length=1, max_length=50)
    description: Optional[str] = Field(None, max_length=200)
    color: Optional[str] = Field(None, max_length=20)


class PriorityRead(BaseModel):
    """Priority representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: Optional[str] = None
    color: Optional[str] = None


class AssigneeCreate(BaseModel):
    """Payload to create an assignee."""

    name: str = Field(..., min_length=1, max_length=100)
    email: Optional[str] = Field(None, max_length=200)
    role: Optional[str] = Field(None, max_length=100)


class AssigneeRead(BaseModel):
    """Assignee representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: Optional[str] = None
    role: Optional[str] = None


# --- Operations ---

OperationStatus = Literal["open", "in_progress", "resolved", "closed"]
OperationPriority = Literal["low", "medium", "high", "critical"]


class OperationCreate(BaseModel):
    """Payload to create a new operation."""

    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    priority: OperationPriority = "medium"
    category: Optional[str] = Field(None, max_length=100)
    state_id: Optional[int] = Field(None, gt=0)
    priority_id: Optional[int] = Field(None, gt=0)
    assignee_id: Optional[int] = Field(None, gt=0)


class OperationUpdate(BaseModel):
    """Payload to partially update an operation."""

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    status: Optional[OperationStatus] = None
    priority: Optional[OperationPriority] = None
    category: Optional[str] = Field(None, max_length=100)
    state_id: Optional[int] = Field(None, gt=0)
    priority_id: Optional[int] = Field(None, gt=0)
    assignee_id: Optional[int] = Field(None, gt=0)


class OperationRead(BaseModel):
    """Operation representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    status: OperationStatus
    priority: OperationPriority
    category: Optional[str] = None
    state_id: Optional[int] = None
    priority_id: Optional[int] = None
    assignee_id: Optional[int] = None
    created_at: datetime
    updated_at: Optional[datetime] = None


class OperationsStats(BaseModel):
    """Operations statistics summary."""

    model_config = ConfigDict(from_attributes=True)

    total: int
    by_status: dict[str, int]
    by_priority: dict[str, int]
