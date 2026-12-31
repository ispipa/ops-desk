"""Task management endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/tasks", tags=["tasks"])


@router.post("/", response_model=schemas.TaskRead, status_code=201, summary="Create a task")
def create_task_endpoint(task: schemas.TaskCreate, db=Depends(get_db)) -> schemas.TaskRead:
    """Create a new task on an incident."""
    created = crud.create_task(db, task)
    if not created:
        raise HTTPException(status_code=404, detail="Incident not found")
    return schemas.TaskRead.model_validate(created)


@router.get("/", response_model=list[schemas.TaskRead], summary="List tasks (filter by incident_id)")
def list_tasks_endpoint(
    incident_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
    db=Depends(get_db),
) -> list[schemas.TaskRead]:
    """Return a paginated list of tasks, optionally filtered by incident_id."""
    if incident_id is not None and incident_id <= 0:
        raise HTTPException(status_code=422, detail="incident_id must be a positive integer")
    tasks = (
        crud.list_tasks(db, incident_id, skip, limit)
        if incident_id is not None
        else crud.list_tasks(db, -1, skip, limit)
    )
    return [schemas.TaskRead.model_validate(t) for t in tasks]


@router.get("/{task_id}", response_model=schemas.TaskRead, summary="Retrieve a task by ID")
def get_task_endpoint(task_id: int, db=Depends(get_db)) -> schemas.TaskRead:
    """Return a single task."""
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return schemas.TaskRead.model_validate(task)


@router.put("/{task_id}", response_model=schemas.TaskRead, summary="Update a task")
def update_task_endpoint(task_id: int, task: schemas.TaskUpdate, db=Depends(get_db)) -> schemas.TaskRead:
    """Partially update a task."""
    updated = crud.update_task(db, task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return schemas.TaskRead.model_validate(updated)


@router.delete("/{task_id}", status_code=204, summary="Delete a task")
def delete_task_endpoint(task_id: int, db=Depends(get_db)) -> None:
    """Remove a task."""
    ok = crud.delete_task(db, task_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Task not found")
