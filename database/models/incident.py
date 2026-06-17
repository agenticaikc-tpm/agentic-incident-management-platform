"""Incident database model."""
import json
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Text, Enum as SQLEnum
from sqlalchemy.types import TypeDecorator, TEXT
from database.db import Base
import enum


class JSONType(TypeDecorator):
    """Custom type for storing JSON data in SQLite."""
    impl = TEXT
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is not None:
            return json.dumps(value)
        return None

    def process_result_value(self, value, dialect):
        if value is not None:
            return json.loads(value)
        return None


class SeverityLevel(str, enum.Enum):
    P1 = "P1"
    P2 = "P2"
    P3 = "P3"
    P4 = "P4"


class IncidentStatus(str, enum.Enum):
    DETECTED = "detected"
    INVESTIGATING = "investigating"
    MITIGATING = "mitigating"
    RESOLVED = "resolved"
    CLOSED = "closed"


class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, autoincrement=True)
    incident_id = Column(String(50), unique=True, nullable=False, index=True)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=True)
    severity = Column(SQLEnum(SeverityLevel), default=SeverityLevel.P3)
    status = Column(SQLEnum(IncidentStatus), default=IncidentStatus.DETECTED)
    application_id = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)
    root_cause = Column(Text, nullable=True)
    resolution_summary = Column(Text, nullable=True)
    timeline = Column(JSONType, default=list)
    agent_findings = Column(JSONType, default=dict)
    correlation_data = Column(JSONType, default=dict)
    notifications = Column(JSONType, default=dict)

    def to_dict(self):
        return {
            "id": self.id,
            "incident_id": self.incident_id,
            "title": self.title,
            "description": self.description,
            "severity": self.severity.value if self.severity else None,
            "status": self.status.value if self.status else None,
            "application_id": self.application_id,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "resolved_at": self.resolved_at.isoformat() if self.resolved_at else None,
            "root_cause": self.root_cause,
            "resolution_summary": self.resolution_summary,
            "timeline": self.timeline or [],
            "agent_findings": self.agent_findings or {},
            "correlation_data": self.correlation_data or {},
            "notifications": self.notifications or {},
        }
