"""Integration management endpoints for Ops Desk backend.

Endpoints under /api/v1/integrations.
"""

from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Path, Query
from sqlalchemy.orm import Session

from .. import crud, schemas
from ..base import get_db

router = APIRouter(prefix="/integrations", tags=["integrations"])


@router.post(
    "/", response_model=schemas.IntegrationRead, summary="Create a new integration", status_code=201
)
def create_integration_endpoint(
    integration: schemas.IntegrationCreate, db: Session = Depends(get_db)
) -> schemas.IntegrationRead:
    """Create a new external integration."""
    created = crud.create_integration(db, integration)
    return schemas.IntegrationRead.model_validate(created)


@router.get(
    "/", response_model=list[schemas.IntegrationRead], summary="List all integrations"
)
def list_integrations_endpoint(
    name: Optional[str] = None,
    enabled: Optional[bool] = None,
    skip: int = Query(0, ge=0, description="Skip offset"),
    limit: int = Query(100, ge=1, le=1000, description="Max items to return"),
    db: Session = Depends(get_db),
) -> list[schemas.IntegrationRead]:
    """Return a paginated, optionally filtered list of integrations."""
    integrations = crud.list_integrations(db, skip, limit, name, enabled)
    return [schemas.IntegrationRead.model_validate(i) for i in integrations]


@router.get(
    "/{integration_id}", response_model=schemas.IntegrationRead, summary="Retrieve an integration by ID"
)
def get_integration_endpoint(
    integration_id: int = Path(..., description="ID of the integration to retrieve"),
    db: Session = Depends(get_db),
) -> schemas.IntegrationRead:
    """Return a single integration."""
    integration = crud.get_integration(db, integration_id)
    if not integration:
        raise HTTPException(status_code=404, detail="Integration not found")
    return schemas.IntegrationRead.model_validate(integration)


@router.put(
    "/{integration_id}", response_model=schemas.IntegrationRead, summary="Update an integration"
)
def update_integration_endpoint(
    integration_id: int = Path(..., description="ID of the integration to update"),
    data: schemas.IntegrationUpdate = ...,
    db: Session = Depends(get_db),
) -> schemas.IntegrationRead:
    """Partially update an integration."""
    update_data = data.model_dump(exclude_unset=True)
    updated = crud.update_integration(db, integration_id, update_data)
    if not updated:
        raise HTTPException(status_code=404, detail="Integration not found")
    return schemas.IntegrationRead.model_validate(updated)


@router.delete(
    "/{integration_id}", status_code=204, summary="Delete an integration"
)
def delete_integration_endpoint(
    integration_id: int = Path(..., description="ID of the integration to delete"),
    db: Session = Depends(get_db),
) -> None:
    """Remove an integration."""
    ok = crud.delete_integration(db, integration_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Integration not found")
