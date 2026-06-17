"""Mock Teams connector for meetings."""
import uuid
from datetime import datetime, timedelta


class TeamsConnector:
    _meetings = []

    def schedule_meeting(self, title: str, attendees: list, duration_minutes: int = 60) -> dict:
        now = datetime.utcnow()
        meeting = {
            "id": f"MTG-{uuid.uuid4().hex[:8]}",
            "title": title, "attendees": attendees,
            "start": now.isoformat(), "end": (now + timedelta(minutes=duration_minutes)).isoformat(),
            "join_url": f"https://teams.mock.local/{uuid.uuid4().hex[:8]}",
            "status": "scheduled",
        }
        self._meetings.append(meeting)
        return meeting

    def list_meetings(self) -> list:
        return self._meetings
