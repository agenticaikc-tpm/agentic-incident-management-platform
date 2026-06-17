"""Meeting Service — War room meeting management."""
from connectors.meetings.teams_connector import TeamsConnector


class MeetingService:
    def __init__(self):
        self.teams = TeamsConnector()

    def schedule_war_room(self, incident_id: str, title: str, attendees: list) -> dict:
        return self.teams.schedule_meeting(title=f"War Room: {title}", attendees=attendees, duration_minutes=120)

    def list_meetings(self) -> list:
        return self.teams.list_meetings()
