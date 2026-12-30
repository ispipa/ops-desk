"""Comment management endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/comments", tags=["comments"])


@router.post("/", response_model=schemas.CommentRead, status_code=201, summary="Create a comment")
def create_comment_endpoint(comment: schemas.CommentCreate, db=Depends(get_db)) -> schemas.CommentRead:
    """Create a new comment on an incident."""
    created = crud.create_comment(db, comment)
    if not created:
        raise HTTPException(status_code=404, detail="Incident not found")
    return schemas.CommentRead.model_validate(created)


@router.get("/", response_model=list[schemas.CommentRead], summary="List comments (filter by incident_id)")
def list_comments_endpoint(
    incident_id: int | None = None,
    skip: int = 0,
    limit: int = 100,
    db=Depends(get_db),
) -> list[schemas.CommentRead]:
    """Return a paginated list of comments, optionally filtered by incident_id."""
    if incident_id is not None and incident_id <= 0:
        raise HTTPException(status_code=422, detail="incident_id must be a positive integer")
    comments = (
        crud.list_comments(db, incident_id, skip, limit)
        if incident_id is not None
        else crud.list_comments(db, -1, skip, limit)
    )
    return [schemas.CommentRead.model_validate(c) for c in comments]


@router.get("/{comment_id}", response_model=schemas.CommentRead, summary="Retrieve a comment by ID")
def get_comment_endpoint(comment_id: int, db=Depends(get_db)) -> schemas.CommentRead:
    """Return a single comment."""
    comment = crud.get_comment(db, comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    return schemas.CommentRead.model_validate(comment)


@router.put("/{comment_id}", response_model=schemas.CommentRead, summary="Update a comment")
def update_comment_endpoint(comment_id: int, comment: schemas.CommentCreate, db=Depends(get_db)) -> schemas.CommentRead:
    """Partially update a comment."""
    updated = crud.update_comment(db, comment_id, comment)
    if not updated:
        raise HTTPException(status_code=404, detail="Comment not found")
    return schemas.CommentRead.model_validate(updated)


@router.delete("/{comment_id}", status_code=204, summary="Delete a comment")
def delete_comment_endpoint(comment_id: int, db=Depends(get_db)) -> None:
    """Remove a comment."""
    ok = crud.delete_comment(db, comment_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Comment not found")