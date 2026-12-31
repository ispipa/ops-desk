"""Database access functions for incidents, tasks and comments."""

from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models, schemas


def create_incident(db: Session, incident: schemas.IncidentCreate) -> models.Incident:
    """Persist a new incident in the database."""
    db_incident = models.Incident(
        title=incident.title,
        description=incident.description,
        priority=incident.priority,
        category=incident.category,
        status="open",
    )
    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)
    return db_incident


def get_incident(db: Session, incident_id: int) -> Optional[models.Incident]:
    """Fetch a single incident by its primary key."""
    return db.get(models.Incident, incident_id)


def list_incidents(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
) -> list[models.Incident]:
    """Paginate and filter the incident list."""
    query = select(models.Incident)
    if status:
        query = query.where(models.Incident.status == status)
    if priority:
        query = query.where(models.Incident.priority == priority)
    if category:
        query = query.where(models.Incident.category == category)
    query = query.order_by(models.Incident.id.desc()).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def update_incident(
    db: Session,
    incident_id: int,
    incident: schemas.IncidentUpdate,
) -> Optional[models.Incident]:
    """Partially update an existing incident."""
    db_incident = db.get(models.Incident, incident_id)
    if not db_incident:
        return None
    update_data = incident.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_incident, field, value)
    db.commit()
    db.refresh(db_incident)
    return db_incident


def delete_incident(db: Session, incident_id: int) -> bool:
    """Remove an incident from the database."""
    db_incident = db.get(models.Incident, incident_id)
    if not db_incident:
        return False
    db.delete(db_incident)
    db.commit()
    return True


# --- Tasks CRUD ---

def create_task(db: Session, task: schemas.TaskCreate) -> Optional[models.Task]:
    """Persist a new task linked to an incident."""
    incident = db.get(models.Incident, task.incident_id)
    if not incident:
        return None
    db_task = models.Task(
        incident_id=task.incident_id,
        title=task.title,
        status=task.status,
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def list_tasks(
    db: Session,
    incident_id: int,
    skip: int = 0,
    limit: int = 100,
) -> list[models.Task]:
    """List tasks for an incident."""
    query = (
        select(models.Task)
        .where(models.Task.incident_id == incident_id)
        .order_by(models.Task.id.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(query).all())


# --- Comments CRUD ---

def create_comment(db: Session, comment: schemas.CommentCreate) -> Optional[models.Comment]:
    """Persist a new comment linked to an incident."""
    incident = db.get(models.Incident, comment.incident_id)
    if not incident:
        return None
    db_comment = models.Comment(
        incident_id=comment.incident_id,
        author=comment.author,
        body=comment.body,
    )
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def list_comments(
    db: Session,
    incident_id: int,
    skip: int = 0,
    limit: int = 100,
) -> list[models.Comment]:
    """List comments for an incident."""
    query = (
        select(models.Comment)
        .where(models.Comment.incident_id == incident_id)
        .order_by(models.Comment.id.desc())
        .offset(skip)
        .limit(limit)
    )
    return list(db.scalars(query).all())


def get_task(db: Session, task_id: int) -> Optional[models.Task]:
    """Fetch a single task by its primary key."""
    return db.get(models.Task, task_id)


def update_task(
    db: Session,
    task_id: int,
    task: schemas.TaskUpdate,
) -> Optional[models.Task]:
    """Partially update an existing task."""
    db_task = db.get(models.Task, task_id)
    if not db_task:
        return None
    update_data = task.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    db.commit()
    db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: int) -> bool:
    """Remove a task from the database."""
    db_task = db.get(models.Task, task_id)
    if not db_task:
        return False
    db.delete(db_task)
    db.commit()
    return True


def get_comment(db: Session, comment_id: int) -> Optional[models.Comment]:
    """Fetch a single comment by its primary key."""
    return db.get(models.Comment, comment_id)


def update_comment(
    db: Session,
    comment_id: int,
    comment: schemas.CommentCreate,
) -> Optional[models.Comment]:
    """Partially update an existing comment."""
    db_comment = db.get(models.Comment, comment_id)
    if not db_comment:
        return None
    update_data = comment.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_comment, field, value)
    db.commit()
    db.refresh(db_comment)
    return db_comment


def delete_comment(db: Session, comment_id: int) -> bool:
    """Remove a comment from the database."""
    db_comment = db.get(models.Comment, comment_id)
    if not db_comment:
        return False
    db.delete(db_comment)
    db.commit()
    return True


# --- States CRUD ---

def create_state(db: Session, state: schemas.StateCreate) -> models.State:
    """Persist a new state."""
    db_state = models.State(
        name=state.name,
        description=state.description,
        color=state.color,
    )
    db.add(db_state)
    db.commit()
    db.refresh(db_state)
    return db_state


def get_state(db: Session, state_id: int) -> Optional[models.State]:
    """Fetch a single state by its primary key."""
    return db.get(models.State, state_id)


def list_states(db: Session, skip: int = 0, limit: int = 100) -> list[models.State]:
    """List states with pagination."""
    from sqlalchemy import select
    query = select(models.State).order_by(models.State.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def delete_state(db: Session, state_id: int) -> bool:
    """Remove a state from the database."""
    db_state = db.get(models.State, state_id)
    if not db_state:
        return False
    db.delete(db_state)
    db.commit()
    return True


# --- Priorities CRUD ---

def create_priority(db: Session, priority: schemas.PriorityCreate) -> models.Priority:
    """Persist a new priority."""
    db_priority = models.Priority(
        name=priority.name,
        description=priority.description,
        color=priority.color,
    )
    db.add(db_priority)
    db.commit()
    db.refresh(db_priority)
    return db_priority


def get_priority(db: Session, priority_id: int) -> Optional[models.Priority]:
    """Fetch a single priority by its primary key."""
    return db.get(models.Priority, priority_id)


def list_priorities(db: Session, skip: int = 0, limit: int = 100) -> list[models.Priority]:
    """List priorities with pagination."""
    from sqlalchemy import select
    query = select(models.Priority).order_by(models.Priority.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def delete_priority(db: Session, priority_id: int) -> bool:
    """Remove a priority from the database."""
    db_priority = db.get(models.Priority, priority_id)
    if not db_priority:
        return False
    db.delete(db_priority)
    db.commit()
    return True


# --- Assignees CRUD ---

def create_assignee(db: Session, assignee: schemas.AssigneeCreate) -> models.Assignee:
    """Persist a new assignee."""
    db_assignee = models.Assignee(
        name=assignee.name,
        email=assignee.email,
        role=assignee.role,
    )
    db.add(db_assignee)
    db.commit()
    db.refresh(db_assignee)
    return db_assignee


def get_assignee(db: Session, assignee_id: int) -> Optional[models.Assignee]:
    """Fetch a single assignee by its primary key."""
    return db.get(models.Assignee, assignee_id)


def list_assignees(db: Session, skip: int = 0, limit: int = 100) -> list[models.Assignee]:
    """List assignees with pagination."""
    from sqlalchemy import select
    query = select(models.Assignee).order_by(models.Assignee.id).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def delete_assignee(db: Session, assignee_id: int) -> bool:
    """Remove an assignee from the database."""
    db_assignee = db.get(models.Assignee, assignee_id)
    if not db_assignee:
        return False
    db.delete(db_assignee)
    db.commit()
    return True


# --- Operations CRUD ---

def create_operation(db: Session, operation: schemas.OperationCreate) -> Optional[models.Operation]:
    """Persist a new operation linked to state, priority and assignee."""
    db_operation = models.Operation(
        title=operation.title,
        description=operation.description,
        priority=operation.priority,
        category=operation.category,
        state_id=operation.state_id,
        priority_id=operation.priority_id,
        assignee_id=operation.assignee_id,
        status="open",
    )
    db.add(db_operation)
    db.commit()
    db.refresh(db_operation)
    return db_operation


def get_operation(db: Session, operation_id: int) -> Optional[models.Operation]:
    """Fetch a single operation by its primary key."""
    return db.get(models.Operation, operation_id)


def list_operations(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
    state_id: Optional[int] = None,
    assignee_id: Optional[int] = None,
) -> list[models.Operation]:
    """Paginate and filter the operations list."""
    query = select(models.Operation)
    if status:
        query = query.where(models.Operation.status == status)
    if priority:
        query = query.where(models.Operation.priority == priority)
    if category:
        query = query.where(models.Operation.category == category)
    if state_id is not None:
        query = query.where(models.Operation.state_id == state_id)
    if assignee_id is not None:
        query = query.where(models.Operation.assignee_id == assignee_id)
    query = query.order_by(models.Operation.id.desc()).offset(skip).limit(limit)
    return list(db.scalars(query).all())


def update_operation(
    db: Session,
    operation_id: int,
    operation: schemas.OperationUpdate,
) -> Optional[models.Operation]:
    """Partially update an existing operation."""
    db_operation = db.get(models.Operation, operation_id)
    if not db_operation:
        return None
    update_data = operation.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_operation, field, value)
    db.commit()
    db.refresh(db_operation)
    return db_operation


def delete_operation(db: Session, operation_id: int) -> bool:
    """Remove an operation from the database."""
    db_operation = db.get(models.Operation, operation_id)
    if not db_operation:
        return False
    db.delete(db_operation)
    db.commit()
    return True


def get_operations_stats(db: Session) -> dict:
    """Return statistics about operations: total, by status, by priority."""
    from sqlalchemy import func

    total = db.scalar(select(func.count()).select_from(models.Operation)) or 0

    by_status = (
        db.query(models.Operation.status, func.count(models.Operation.id))
        .group_by(models.Operation.status)
        .all()
    )
    by_status_dict = {status: count for status, count in by_status}

    by_priority = (
        db.query(models.Operation.priority, func.count(models.Operation.id))
        .group_by(models.Operation.priority)
        .all()
    )
    by_priority_dict = {priority: count for priority, count in by_priority}

    return {
        "total": total,
        "by_status": by_status_dict,
        "by_priority": by_priority_dict,
    }



def create_integration(db: Session, integration: schemas.IntegrationCreate) -> models.Integration:
    """Persist a new integration in the database."""
    db_integration = models.Integration(
        name=integration.name,
        base_url=str(integration.base_url),
        api_key=integration.api_key,
        webhook_secret=integration.webhook_secret,
        enabled=integration.enabled,
    )
    db.add(db_integration)
    db.commit()
    db.refresh(db_integration)
    return db_integration


def get_integration(db: Session, integration_id: int) -> Optional[models.Integration]:
    """Fetch a single integration by its primary key."""
    return db.get(models.Integration, integration_id)


def list_integrations(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    name: Optional[str] = None,
    enabled: Optional[bool] = None,
) -> list[models.Integration]:
    """Paginate and filter the integration list."""
    query = select(models.Integration)
    if name is not None:
        query = query.where(models.Integration.name == name)
    if enabled is not None:
        query = query.where(models.Integration.enabled == enabled)
    return query.offset(skip).limit(limit).all()


def update_integration(
    db: Session,
    integration_id: int,
    data: dict,
) -> Optional[models.Integration]:
    """Apply a partial update to an integration."""
    db_integration = db.get(models.Integration, integration_id)
    if db_integration is None:
        return None
    for field, value in data.items():
        setattr(db_integration, field, value)
    db.commit()
    db.refresh(db_integration)
    return db_integration


def delete_integration(db: Session, integration_id: int) -> bool:
    """Delete an integration by its primary key."""
    db_integration = db.get(models.Integration, integration_id)
    if db_integration is None:
        return False
    db.delete(db_integration)
    db.commit()
    return True
