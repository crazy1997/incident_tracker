from fastapi import Depends
from app.infrastructure.database import get_session
from app.infrastructure.repositories import IncidentRepository
from app.application.services import IncidentService

def get_incident_service(session=Depends(get_session)):
    repo = IncidentRepository(session)
    return IncidentService(repo)