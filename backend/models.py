"""SQLAlchemy ORM models."""

from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Index, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from .base import Base


class Incident(Base):
    """An operational incident tracked by the Operations module."""

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(20), nullable=False, default="open", index=True)
    priority = Column(String(20), nullable=False, default="medium", index=True)
    category = Column(String(100), nullable=True)
    state_id = Column(Integer, ForeignKey("states.id", ondelete="SET NULL"), nullable=True, index=True)
    priority_id = Column(Integer, ForeignKey("priorities.id", ondelete="SET NULL"), nullable=True, index=True)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    tasks = relationship(
        "Task", back_populates="incident", cascade="all, delete-orphan"
    )
    comments = relationship(
        "Comment", back_populates="incident", cascade="all, delete-orphan"
    )
    history = relationship(
        "IncidentHistory", back_populates="incident", cascade="all, delete-orphan"
    )

    state_obj = relationship("State", back_populates="incidents")
    priority_obj = relationship("Priority", back_populates="incidents")

    __table_args__ = (
        Index("ix_incidents_status_priority", "status", "priority"),
    )


class Task(Base):
    """A task attached to an incident."""

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    incident_id = Column(
        Integer, ForeignKey("incidents.id", ondelete="CASCADE"), nullable=False, index=True
    )
    assignee_id = Column(Integer, ForeignKey("assignees.id", ondelete="SET NULL"), nullable=True, index=True)
    title = Column(String(200), nullable=False)
    status = Column(String(20), nullable=False, default="pending", index=True)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    incident = relationship("Incident", back_populates="tasks")
    assignee_obj = relationship("Assignee", back_populates="tasks")

    __table_args__ = (
        Index("ix_tasks_incident_status", "incident_id", "status"),
    )


class Comment(Base):
    """A user comment on an incident."""

    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    incident_id = Column(
        Integer, ForeignKey("incidents.id", ondelete="CASCADE"), nullable=False, index=True
    )
    author = Column(String(100), nullable=False)
    body = Column(Text, nullable=False)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )

    incident = relationship("Incident", back_populates="comments")

    __table_args__ = (
        Index("ix_comments_incident_created", "incident_id", "created_at"),
    )


class IncidentHistory(Base):
    """Immutable audit-log entry for incident state changes."""

    __tablename__ = "incident_history"

    id = Column(Integer, primary_key=True, index=True)
    incident_id = Column(
        Integer, ForeignKey("incidents.id", ondelete="CASCADE"), nullable=False, index=True
    )
    field = Column(String(50), nullable=False)
    old_value = Column(String(200), nullable=True)
    new_value = Column(String(200), nullable=True)
    changed_by = Column(String(100), nullable=True)
    changed_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )

    incident = relationship("Incident", back_populates="history")

    __table_args__ = (
        Index("ix_history_incident_changed", "incident_id", "changed_at"),
    )


class User(Base):
    """User account with hashed password."""

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(200), unique=True, nullable=True, index=True)
    password_hash = Column(String(255), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    __table_args__ = (
        Index("ix_users_username_email", "username", "email"),
    )


class State(Base):
    """Operational state for incidents/tasks (e.g. open, in_progress, resolved)."""

    __tablename__ = "states"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    color = Column(String(20), nullable=True)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    incidents = relationship("Incident", back_populates="state_obj")
    operations = relationship("Operation", back_populates="state_obj")




class Priority(Base):
    """Priority level for incidents/tasks (e.g. low, medium, high, critical)."""

    __tablename__ = "priorities"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False, index=True)
    description = Column(Text, nullable=True)
    color = Column(String(20), nullable=True)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    incidents = relationship("Incident", back_populates="priority_obj")
    operations = relationship("Operation", back_populates="priority_obj")




class Assignee(Base):
    """Person or role assigned to tasks."""

    __tablename__ = "assignees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False, index=True)
    email = Column(String(200), unique=True, nullable=True, index=True)
    role = Column(String(100), nullable=True)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    tasks = relationship("Task", back_populates="assignee_obj")
    operations = relationship("Operation", back_populates="assignee_obj")


class Operation(Base):
    """An operational task/work item tracked by the Operations module."""

    __tablename__ = "operations"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    description = Column(Text, nullable=True)
    status = Column(String(20), nullable=False, default="open", index=True)
    priority = Column(String(20), nullable=False, default="medium", index=True)
    category = Column(String(100), nullable=True)
    state_id = Column(Integer, ForeignKey("states.id", ondelete="SET NULL"), nullable=True, index=True)
    priority_id = Column(Integer, ForeignKey("priorities.id", ondelete="SET NULL"), nullable=True, index=True)
    assignee_id = Column(Integer, ForeignKey("assignees.id", ondelete="SET NULL"), nullable=True, index=True)
    created_at = Column(
        DateTime(timezone=True), nullable=False, server_default=func.now()
    )
    updated_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    state_obj = relationship("State", back_populates="operations")
    priority_obj = relationship("Priority", back_populates="operations")
    assignee_obj = relationship("Assignee", back_populates="operations")

    __table_args__ = (
        Index("ix_operations_status_priority", "status", "priority"),
    )



class Integration(Base):
    """An external integration or service."""
    __tablename__ = "integrations"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True, index=True)
    base_url = Column(String(255), nullable=False, index=True)
    api_key = Column(Text, nullable=False)
    webhook_secret = Column(Text, nullable=True)
    enabled = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now())

    webhook_deliveries = relationship("WebhookDelivery", back_populates="integration")

    __table_args__ = (
        Index("ix_integration_name", "name"),
        Index("ix_integration_base_url", "base_url"),
        Index("ix_integration_enabled", "enabled"),
    )


class WebhookDelivery(Base):
    """A delivery of a webhook event."""
    __tablename__ = "webhook_deliveries"

    id = Column(Integer, primary_key=True, index=True)
    integration_id = Column(Integer, ForeignKey("integrations.id", ondelete="CASCADE"), nullable=False, index=True)
    webhook_name = Column(String(100), nullable=False, index=True)
    payload_hash = Column(String(64), nullable=False)  # SHA256 hex hash
    status = Column(String(20), nullable=False, default="pending", index=True)  # pending, success, failed, dead
    attempt_count = Column(Integer, nullable=False, default=1)
    last_attempt_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)
    error_message = Column(Text, nullable=True)
    payload_size_bytes = Column(Integer, nullable=True)
    payload_hash_algorithm = Column(String(10), nullable=True, default="sha256")

    integration = relationship("Integration", back_populates="webhook_deliveries")

    __table_args__ = (
        Index("ix_webhook_delivery_status", "status"),
        Index("ix_webhook_delivery_integration_id", "integration_id"),
        Index("ix_webhook_delivery_webhook_name", "webhook_name"),
    )


class IdempotencyKey(Base):
    """Tracks idempotency keys for safe retries."""
    __tablename__ = "idempotency_keys"

    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(64), nullable=False, unique=True, index=True)
    operation_type = Column(String(50), nullable=False, index=True)
    resource_id = Column(Integer, nullable=True, index=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    expires_at = Column(DateTime(timezone=True), nullable=True)

    __table_args__ = (
        Index("ix_idempotency_key_operation", "operation_type", "resource_id"),
    )


class AuditEvent(Base):
    """An audit log entry for security and compliance."""
    __tablename__ = "audit_events"

    id = Column(Integer, primary_key=True, index=True)
    actor_id = Column(Integer, nullable=True, index=True)
    actor_type = Column(String(50), nullable=False)
    entity_type = Column(String(50), nullable=False)
    entity_id = Column(Integer, nullable=True, index=True)
    operation = Column(String(50), nullable=False, index=True)
    payload_json = Column(String(2000), nullable=False)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    __table_args__ = (
        Index("ix_audit_entity", "entity_type", "entity_id"),
        Index("ix_audit_operation", "operation"),
        Index("ix_audit_created_at", "created_at"),
    )


class JobExecution(Base):
    """A single execution of an automation job."""
    __tablename__ = "job_executions"

    id = Column(Integer, primary_key=True, index=True)
    job_name = Column(String(100), nullable=False, index=True)
    status = Column(String(20), nullable=False, index=True)  # pending, running, success, failed, cancelled
    started_at = Column(DateTime(timezone=True), nullable=False)
    finished_at = Column(DateTime(timezone=True), nullable=True)
    error_message = Column(Text, nullable=True)
    retries = Column(Integer, nullable=False, default=0)
    succeeded = Column(Boolean, nullable=False, default=False)

    __table_args__ = (
        Index("ix_job_execution_name", "job_name"),
        Index("ix_job_execution_status", "status"),
        Index("ix_job_execution_started_at", "started_at"),
    )
