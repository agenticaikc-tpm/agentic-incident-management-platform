"""Meeting database model."""
import json
from datetime import datetime
from sqlalchemy import Column, String, Integer, DateTime, Text
from sqlalchemy.types import TypeDecorator, TEXT
from database.db import Base


class JSONType(TypeDecorator):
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


class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    meeting_id = Column(String(50), unique=True, nullable=False, index=True)
    incident_id = Column(String(50), nullable=False)
    title = Column(String(500), nullable=False)
    attendees = Column(JSONType, default=list)
    start_time = Column(DateTime, default=datetime.utcnow)
    end_time = Column(DateTime, nullable=True)
    minutes_text = Column(Text, nullable=True)
    action_items = Column(JSONType, default=list)
    status = Column(String(50), default="scheduled")

    def to_dict(self):
        return {
            "id": self.id,
            "meeting_id": self.meeting_id,
            "incident_id": self.incident_id,
            "title": self.title,
            "attendees": self.attendees or [],
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "end_time": self.end_time.isoformat() if self.end_time else None,
            "minutes_text": self.minutes_text,
            "action_items": self.action_items or [],
            "status": self.status,
        }
