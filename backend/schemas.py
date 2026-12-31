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


# ======================
# Integration Schemas
# ======================

class IntegrationBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Human-readable name of the integration")
    base_url: HttpUrl = Field(..., description="Base URL for the external service")
    api_key: str = Field(..., description="API key for authentication (stored securely)")
    webhook_secret: Optional[str] = Field(None, description="HMAC secret for webhook validation")
    enabled: bool = Field(True, description="Whether this integration is active")


class IntegrationCreate(IntegrationBase):
    pass  # All fields required except auto-generated timestamps


class IntegrationUpdate(IntegrationBase):
    pass  # All fields optional (partial update)


class IntegrationRead(IntegrationBase):
    id: int = Field(..., description="Database ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")

    model_config = ConfigDict(from_attributes=True)  # For ORM compatibility


# ======================
# WebhookDelivery Schemas
# ======================

class WebhookDeliveryBase(BaseModel):
    integration_id: int = Field(..., description="Reference to the Integration")
    webhook_name: str = Field(..., min_length=1, max_length=100, description="Name of the webhook endpoint")
    payload_hash: str = Field(..., description="SHA256 hash of the payload for idempotency")
    status: str = Field(..., description="Current status", pattern="^(pending|success|failed|dead)$")
    attempt_count: int = Field(..., ge=1, description="Number of delivery attempts")
    last_attempt_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None
    payload_size_bytes: Optional[int] = None
    payload_hash_algorithm: str = Field("sha256", description="Hashing algorithm used")


class WebhookDeliveryCreate(WebhookDeliveryBase):
    pass  # All fields required except auto-generated timestamps


class WebhookDeliveryUpdate(WebhookDeliveryBase):
    pass  # All fields optional (partial update)


class WebhookDeliveryRead(WebhookDeliveryBase):
    id: int = Field(..., description="Database ID")
    created_at: datetime = Field(..., description="Creation timestamp")
    completed_at: Optional[datetime] = Field(None, description="Completion timestamp")

    model_config = ConfigDict(from_attributes=True)


# ======================
# IdempotencyKey Schema
# ======================

class IdempotencyKeyBase(BaseModel):
    key: str = Field(..., min_length=36, max_length=64, description="UUID or UUIDv4 string")
    operation_type: str = Field(..., min_length=1, max_length=50, description="Type of operation (e.g., 'create_operation')")
    resource_id: int | None = Field(None, description="ID of the resource being operated on")
    created_at: datetime = Field(..., description="Creation timestamp")
    expires_at: Optional[datetime] = Field(None, description="Expiration timestamp (TTL)")


class IdempotencyKeyCreate(IdempotencyKeyBase):
    pass  # All fields required except auto-generated timestamps


class IdempotencyKeyUpdate(IdempotencyKeyBase):
    pass  # All fields optional (partial update)


class IdempotencyKeyRead(IdempotencyKeyBase):
    id: int = Field(..., description="Database ID")
    created_at: datetime = Field(..., description="Creation timestamp")

    model_config = ConfigDict(from_attributes=True)


# ======================
# AuditEvent Schema
# ======================

class AuditEventBase(BaseModel):
    actor_id: int | None = Field(None, description="User or system actor ID")
    actor_type: str = Field(..., min_length=1, max_length=50, description="Actor type (user, system, integration)")
    entity_type: str = Field(..., min_length=1, max_length=50, description="Entity type (operation, task, integration)")
    entity_id: int = Field(..., description="ID of the entity affected")
    operation: str = Field(..., min_length=1, max_length=50, description="Operation type (create, update, delete, webhook_received)")
    payload_json: str = Field(..., description="Full JSON payload for context")
    ip_address: str | None = Field(None, description="Client IP address")
    user_agent: str | None = Field(None, description="User-Agent header")
    created_at: datetime = Field(..., description="Creation timestamp")


class AuditEventCreate(AuditEventBase):
    pass  # All fields required except auto-generated timestamps


class AuditEventUpdate(AuditEventBase):
    pass  # All fields optional (partial update)


class AuditEventRead(AuditEventBase):
    id: int = Field(..., description="Database ID")
    created_at: datetime = Field(..., description="Creation timestamp")

    model_config = ConfigDict(from_attributes=True)


# ======================
# JobExecution Schema
# ======================

class JobExecutionBase(BaseModel):
    job_name: str = Field(..., min_length=1, max_length=100, description="Name of the automation job")
    status: str = Field(..., description="Current status", pattern="^(pending|running|success|failed|cancelled)$")
    started_at: datetime = Field(..., description="Start timestamp")
    finished_at: Optional[datetime] = Field(None, description="Completion timestamp")
    error_message: Optional[str] = None
    retries: int = Field(..., ge=0, description="Number of retry attempts")
    succeeded: bool = Field(..., description="Whether the job succeeded")


class JobExecutionCreate(BaseModel):
    job_name: str = Field(..., description="Name of the automation job")
    status: str = Field(..., description="Initial status (pending, running, etc.)")
    started_at: datetime = Field(..., description="Start timestamp")


class JobExecutionUpdate(BaseModel):
    pass  # All fields optional (partial update)


class JobExecutionRead(JobExecutionBase):
    id: int = Field(..., description="Database ID")
    succeeded: bool = Field(..., description="Whether the job succeeded")
    retries: int = Field(..., description="Number of retry attempts")

    model_config = ConfigDict(from_attributes=True)
