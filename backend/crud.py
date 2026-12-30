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
