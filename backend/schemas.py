"""Pydantic schemas (request/response contracts) for the API."""

from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field

IncidentStatus = Literal["open", "in_progress", "resolved", "closed"]
IncidentPriority = Literal["low", "medium", "high", "critical"]


class IncidentCreate(BaseModel):
    """Payload to create a new incident."""

    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    priority: IncidentPriority = "medium"
    category: Optional[str] = Field(None, max_length=100)


class IncidentUpdate(BaseModel):
    """Payload to partially update an incident."""

    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=2000)
    status: Optional[IncidentStatus] = None
    priority: Optional[IncidentPriority] = None
    category: Optional[str] = Field(None, max_length=100)


class IncidentRead(BaseModel):
    """Incident representation returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str] = None
    status: IncidentStatus
    priority: IncidentPriority
    category: Optional[str] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
