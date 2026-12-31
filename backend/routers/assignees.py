"""Assignee management endpoints for Ops Desk backend.

Endpoints under /api/v1/assignees.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/assignees", tags=["assignees"])


@router.post("/", response_model=schemas.AssigneeRead, summary="Create an assignee", status_code=201)
def create_assignee_endpoint(
    assignee: schemas.AssigneeCreate, db: Session = Depends(get_db)
) -> schemas.AssigneeRead:
    """Create a new assignee."""
    db_assignee = crud.create_assignee(db, assignee)
    return schemas.AssigneeRead.model_validate(db_assignee)


@router.get("/", response_model=list[schemas.AssigneeRead], summary="List all assignees")
def list_assignees_endpoint(
    skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
) -> list[schemas.AssigneeRead]:
    """Return a paginated list of assignees."""
    assignees = crud.list_assignees(db, skip, limit)
    return [schemas.AssigneeRead.model_validate(a) for a in assignees]


@router.get("/{assignee_id}", response_model=schemas.AssigneeRead, summary="Retrieve an assignee by ID")
def get_assignee_endpoint(assignee_id: int, db: Session = Depends(get_db)) -> schemas.AssigneeRead:
    """Return a single assignee."""
    assignee = crud.get_assignee(db, assignee_id)
    if not assignee:
        raise HTTPException(status_code=404, detail="Assignee not found")
    return schemas.AssigneeRead.model_validate(assignee)


@router.delete("/{assignee_id}", status_code=204, summary="Delete an assignee")
def delete_assignee_endpoint(assignee_id: int, db: Session = Depends(get_db)) -> None:
    """Remove an assignee."""
    ok = crud.delete_assignee(db, assignee_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Assignee not found")