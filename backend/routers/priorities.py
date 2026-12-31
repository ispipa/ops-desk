"""Priority management endpoints for Ops Desk backend.

Endpoints under /api/v1/priorities.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/priorities", tags=["priorities"])


@router.post("/", response_model=schemas.PriorityRead, summary="Create a priority", status_code=201)
def create_priority_endpoint(
    priority: schemas.PriorityCreate, db: Session = Depends(get_db)
) -> schemas.PriorityRead:
    """Create a new priority."""
    db_priority = crud.create_priority(db, priority)
    return schemas.PriorityRead.model_validate(db_priority)


@router.get("/", response_model=list[schemas.PriorityRead], summary="List all priorities")
def list_priorities_endpoint(
    skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
) -> list[schemas.PriorityRead]:
    """Return a paginated list of priorities."""
    priorities = crud.list_priorities(db, skip, limit)
    return [schemas.PriorityRead.model_validate(p) for p in priorities]


@router.get("/{priority_id}", response_model=schemas.PriorityRead, summary="Retrieve a priority by ID")
def get_priority_endpoint(priority_id: int, db: Session = Depends(get_db)) -> schemas.PriorityRead:
    """Return a single priority."""
    priority = crud.get_priority(db, priority_id)
    if not priority:
        raise HTTPException(status_code=404, detail="Priority not found")
    return schemas.PriorityRead.model_validate(priority)


@router.delete("/{priority_id}", status_code=204, summary="Delete a priority")
def delete_priority_endpoint(priority_id: int, db: Session = Depends(get_db)) -> None:
    """Remove a priority."""
    ok = crud.delete_priority(db, priority_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Priority not found")
