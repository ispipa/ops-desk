"""Incident management endpoints for the Ops Desk backend."""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..database import get_db

router = APIRouter(prefix="/incidents", tags=["incidents"])


@router.post("/", response_model=schemas.IncidentRead, summary="Create a new incident", status_code=201)
def create_incident_endpoint(incident: schemas.IncidentCreate, db=Depends(get_db)) -> schemas.IncidentRead:
    """Create a new incident."""
    created = crud.create_incident(db, incident)
    return schemas.IncidentRead.model_validate(created)


@router.get("/", response_model=list[schemas.IncidentRead], summary="List all incidents")
def list_incidents_endpoint(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db=Depends(get_db),
) -> list[schemas.IncidentRead]:
    """Return a paginated, optionally filtered list of incidents."""
    incidents = crud.list_incidents(db, skip, limit, status, priority, category)
    return [schemas.IncidentRead.model_validate(i) for i in incidents]


@router.get("/{incident_id}", response_model=schemas.IncidentRead, summary="Retrieve an incident by ID")
def get_incident_endpoint(incident_id: int, db=Depends(get_db)) -> schemas.IncidentRead:
    """Return a single incident."""
    incident = crud.get_incident(db, incident_id)
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    return schemas.IncidentRead.model_validate(incident)


@router.put("/{incident_id}", response_model=schemas.IncidentRead, summary="Update an incident")
def update_incident_endpoint(incident_id: int, incident: schemas.IncidentUpdate, db=Depends(get_db)) -> schemas.IncidentRead:
    """Partially update an incident."""
    updated = crud.update_incident(db, incident_id, incident)
    if not updated:
        raise HTTPException(status_code=404, detail="Incident not found")
    return schemas.IncidentRead.model_validate(updated)


@router.delete("/{incident_id}", status_code=204, summary="Delete an incident")
def delete_incident_endpoint(incident_id: int, db=Depends(get_db)) -> None:
    """Remove an incident."""
    ok = crud.delete_incident(db, incident_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Incident not found")
