from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.dialects.postgresql import ENUM
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from app.domain.enums import IncidentStatus, IncidentSource

Base = declarative_base()

class IncidentORM(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String(1000), nullable=False)
    status = Column(
        ENUM(IncidentStatus, name="incident_status"),
        nullable=False,
        default=IncidentStatus.OPEN 
    )
    source = Column(ENUM(IncidentSource, name="incident_source"), nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow, nullable=False)