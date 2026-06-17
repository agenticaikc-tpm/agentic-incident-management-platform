"""Application database model."""
import json
from sqlalchemy import Column, String, Integer, Text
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


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, autoincrement=True)
    app_id = Column(String(100), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), default="healthy")
    db_type = Column(String(50), nullable=True)
    log_source = Column(String(100), nullable=True)
    config = Column(JSONType, default=dict)
    team = Column(String(200), nullable=True)
    oncall_email = Column(String(200), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "app_id": self.app_id,
            "name": self.name,
            "description": self.description,
            "status": self.status,
            "db_type": self.db_type,
            "log_source": self.log_source,
            "config": self.config or {},
            "team": self.team,
            "oncall_email": self.oncall_email,
        }
