from pydantic import BaseModel
from datetime import datetime
from app.domain.enums import IncidentStatus, IncidentSource

class CreateIncidentRequest(BaseModel):
    description: str
    source: IncidentSource

class UpdateIncidentStatusRequest(BaseModel):
    status: IncidentStatus

class IncidentResponse(BaseModel):
    id: int
    description: str
    status: IncidentStatus
    source: IncidentSource
    created_at: datetime