"""Database access functions for incidents."""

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
