"""Operations management endpoints for Ops Desk backend.

Endpoints under /api/v1/operations.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/operations", tags=["operations"])


@router.post(
    "/", response_model=schemas.OperationRead, summary="Create a new operation", status_code=201
)
def create_operation_endpoint(
    operation: schemas.OperationCreate, db: Session = Depends(get_db)
) -> schemas.OperationRead:
    """Create a new operation linked to state, priority and assignee."""
    created = crud.create_operation(db, operation)
    return schemas.OperationRead.model_validate(created)


@router.get(
    "/", response_model=list[schemas.OperationRead], summary="List all operations"
)
def list_operations_endpoint(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
    state_id: Optional[int] = None,
    assignee_id: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
) -> list[schemas.OperationRead]:
    """Return a paginated, optionally filtered list of operations."""
    operations = crud.list_operations(
        db, skip, limit, status, priority, category, state_id, assignee_id
    )
    return [schemas.OperationRead.model_validate(o) for o in operations]


@router.get(
    "/stats", response_model=schemas.OperationsStats, summary="Operations statistics"
)
def get_operations_stats_endpoint(db: Session = Depends(get_db)) -> schemas.OperationsStats:
    """Return statistics: total, by status, by priority."""
    stats = crud.get_operations_stats(db)
    return schemas.OperationsStats.model_validate(stats)


@router.get(
    "/{operation_id}", response_model=schemas.OperationRead, summary="Retrieve an operation by ID"
)
def get_operation_endpoint(operation_id: int, db: Session = Depends(get_db)) -> schemas.OperationRead:
    """Return a single operation."""
    operation = crud.get_operation(db, operation_id)
    if not operation:
        raise HTTPException(status_code=404, detail="Operation not found")
    return schemas.OperationRead.model_validate(operation)


@router.put(
    "/{operation_id}", response_model=schemas.OperationRead, summary="Update an operation"
)
def update_operation_endpoint(
    operation_id: int,
    operation: schemas.OperationUpdate,
    db: Session = Depends(get_db),
) -> schemas.OperationRead:
    """Partially update an operation."""
    updated = crud.update_operation(db, operation_id, operation)
    if not updated:
        raise HTTPException(status_code=404, detail="Operation not found")
    return schemas.OperationRead.model_validate(updated)


@router.delete(
    "/{operation_id}", status_code=204, summary="Delete an operation"
)
def delete_operation_endpoint(operation_id: int, db: Session = Depends(get_db)) -> None:
    """Remove an operation."""
    ok = crud.delete_operation(db, operation_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Operation not found")
