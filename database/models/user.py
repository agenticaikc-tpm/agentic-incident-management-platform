"""User database model."""
from sqlalchemy import Column, String, Integer
from database.db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String(50), unique=True, nullable=False, index=True)
    name = Column(String(200), nullable=False)
    email = Column(String(200), nullable=False, unique=True)
    role = Column(String(50), default="engineer")  # admin, engineer, oncall
    slack_id = Column(String(100), nullable=True)
    phone = Column(String(50), nullable=True)
    team = Column(String(200), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "name": self.name,
            "email": self.email,
            "role": self.role,
            "slack_id": self.slack_id,
            "phone": self.phone,
            "team": self.team,
        }
