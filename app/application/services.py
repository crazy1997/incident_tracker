from typing import List, Optional
from app.domain.entities import Incident
from app.domain.enums import IncidentStatus
from app.infrastructure.repositories import IncidentRepository
from app.core.exceptions import IncidentNotFound

class IncidentService:
    def __init__(self, repository: IncidentRepository):
        self.repo = repository

    async def create(self, description: str, source: str) -> Incident:
        return await self.repo.create(description, source)

    async def get_all(self, status: Optional[str] = None) -> List[Incident]:
        return await self.repo.find_by_status(status) if status else await self.repo.find_all()

    async def update_status(self, incident_id: int, status: str) -> Incident:
        incident = await self.repo.find_by_id(incident_id)
        if not incident:
            raise IncidentNotFound(incident_id)
        incident.status = status
        return await self.repo.update(incident)