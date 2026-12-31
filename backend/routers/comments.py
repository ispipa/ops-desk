"""Comment CRUD endpoints for Ops Desk backend.

Endpoints under /api/v1/comments.
"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/comments", tags=["comments"])


@router.post("/", response_model=schemas.CommentRead, summary="Create a comment", status_code=201)
def create_comment_endpoint(
    comment: schemas.CommentCreate, db: Session = Depends(get_db)
) -> schemas.CommentRead:
    """Create a new comment linked to an incident."""
    db_comment = crud.create_comment(db, comment)
    if not db_comment:
        raise HTTPException(status_code=404, detail="Incident not found")
    return schemas.CommentRead.model_validate(db_comment)


@router.get("/", response_model=list[schemas.CommentRead], summary="List comments for an incident")
def list_comments_endpoint(
    incident_id: int = Query(..., description="Filter comments by incident"),
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
) -> list[schemas.CommentRead]:
    """Return a paginated list of comments for an incident."""
    comments = crud.list_comments(db, incident_id, skip, limit)
    return [schemas.CommentRead.model_validate(c) for c in comments]


@router.get("/{comment_id}", response_model=schemas.CommentRead, summary="Retrieve a comment by ID")
def get_comment_endpoint(comment_id: int, db: Session = Depends(get_db)) -> schemas.CommentRead:
    """Return a single comment."""
    comment = crud.get_comment(db, comment_id)
    if not comment:
        raise HTTPException(status_code=404, detail="Comment not found")
    return schemas.CommentRead.model_validate(comment)


@router.delete("/{comment_id}", status_code=204, summary="Delete a comment")
def delete_comment_endpoint(comment_id: int, db: Session = Depends(get_db)) -> None:
    """Remove a comment."""
    ok = crud.delete_comment(db, comment_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Comment not found")
