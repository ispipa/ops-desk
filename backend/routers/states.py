"""State management endpoints for Ops Desk backend.

Endpoints under /api/v1/states.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/states", tags=["states"])


@router.post("/", response_model=schemas.StateRead, summary="Create a state", status_code=201)
def create_state_endpoint(
    state: schemas.StateCreate, db: Session = Depends(get_db)
) -> schemas.StateRead:
    """Create a new state."""
    db_state = crud.create_state(db, state)
    return schemas.StateRead.model_validate(db_state)


@router.get("/", response_model=list[schemas.StateRead], summary="List all states")
def list_states_endpoint(
    skip: int = 0, limit: int = 100, db: Session = Depends(get_db)
) -> list[schemas.StateRead]:
    """Return a paginated list of states."""
    states = crud.list_states(db, skip, limit)
    return [schemas.StateRead.model_validate(s) for s in states]


@router.get("/{state_id}", response_model=schemas.StateRead, summary="Retrieve a state by ID")
def get_state_endpoint(state_id: int, db: Session = Depends(get_db)) -> schemas.StateRead:
    """Return a single state."""
    state = crud.get_state(db, state_id)
    if not state:
        raise HTTPException(status_code=404, detail="State not found")
    return schemas.StateRead.model_validate(state)


@router.delete("/{state_id}", status_code=204, summary="Delete a state")
def delete_state_endpoint(state_id: int, db: Session = Depends(get_db)) -> None:
    """Remove a state."""
    ok = crud.delete_state(db, state_id)
    if not ok:
        raise HTTPException(status_code=404, detail="State not found")
