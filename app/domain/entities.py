from datetime import datetime
from dataclasses import dataclass
from .enums import IncidentStatus, IncidentSource

@dataclass
class Incident:
    description: str
    source: IncidentSource
    status: IncidentStatus = IncidentStatus.OPEN
    id: int | None = None
    created_at: datetime | None = None