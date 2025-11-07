from fastapi import APIRouter, Depends, Query
from typing import List, Optional
from app.application.dtos import (
    CreateIncidentRequest,
    UpdateIncidentStatusRequest,
    IncidentResponse
)
from app.application.services import IncidentService
from app.interface.api.deps import get_incident_service

router = APIRouter()

@router.post("/", response_model=IncidentResponse, status_code=201)
async def create_incident(
    data: CreateIncidentRequest,
    service: IncidentService = Depends(get_incident_service)
):
    return await service.create(data.description, data.source)

@router.get("/", response_model=List[IncidentResponse])
async def list_incidents(
    status: Optional[str] = Query(None),
    service: IncidentService = Depends(get_incident_service)
):
    return await service.get_all(status)

@router.patch("/{incident_id}", response_model=IncidentResponse)
async def update_incident(
    incident_id: int,
    data: UpdateIncidentStatusRequest,
    service: IncidentService = Depends(get_incident_service)
):
    return await service.update_status(incident_id, data.status)