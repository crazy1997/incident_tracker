from typing import List, Optional
from sqlalchemy.future import select
from sqlalchemy import update
from app.domain.entities import Incident
from app.infrastructure.models import IncidentORM
from sqlalchemy.ext.asyncio import AsyncSession

class IncidentRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, description: str, source: str) -> Incident:
        obj = IncidentORM(description=description, source=source)
        self.session.add(obj)
        await self.session.commit()
        await self.session.refresh(obj)
        return Incident(
            id=obj.id,
            description=obj.description,
            source=obj.source,
            status=obj.status,
            created_at=obj.created_at
        )

    async def find_by_id(self, incident_id: int) -> Optional[Incident]:
        obj = await self.session.get(IncidentORM, incident_id)
        if not obj:
            return None
        return Incident(
            id=obj.id,
            description=obj.description,
            source=obj.source,
            status=obj.status,
            created_at=obj.created_at
        )

    async def find_all(self) -> List[Incident]:
        result = await self.session.execute(select(IncidentORM))
        return self._to_entities(result.scalars().all())

    async def find_by_status(self, status: str) -> List[Incident]:
        result = await self.session.execute(select(IncidentORM).where(IncidentORM.status == status))
        return self._to_entities(result.scalars().all())

    async def update(self, incident: Incident) -> Incident:
        await self.session.execute(
            update(IncidentORM)
            .where(IncidentORM.id == incident.id)
            .values(status=incident.status)
        )
        await self.session.commit()
        updated = await self.session.get(IncidentORM, incident.id)
        return Incident(
            id=updated.id,
            description=updated.description,
            source=updated.source,
            status=updated.status,
            created_at=updated.created_at
        )

    def _to_entities(self, orm_list) -> List[Incident]:
        return [
            Incident(
                id=obj.id,
                description=obj.description,
                source=obj.source,
                status=obj.status,
                created_at=obj.created_at
            )
            for obj in orm_list
        ]