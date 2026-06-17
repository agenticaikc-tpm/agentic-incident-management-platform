"""
Meeting Agent — Schedules war room meetings.
"""
import uuid
from datetime import datetime, timedelta


class MeetingAgent:
    """Mock meeting scheduling — simulates Teams/Zoom war room setup."""

    def run(self, state: dict) -> dict:
        """Schedule a war room meeting (simulated)."""
        app_id = state.get("application_id", "")
        incident_id = state.get("incident_id", "UNKNOWN")
        decision = state.get("coordinator_decision", {})
        severity = decision.get("severity", "P3")
        responders = decision.get("recommended_responders", [])

        meeting_id = f"MTG-{uuid.uuid4().hex[:8].upper()}"
        now = datetime.utcnow()

        attendees = [r["name"] for r in responders]
        attendees.extend(["SRE Team", "Incident Manager"])

        return {
            "meeting_id": meeting_id,
            "title": f"War Room — {severity} Incident {incident_id}",
            "platform": "Microsoft Teams",
            "join_url": f"https://teams.mock.local/war-room/{meeting_id}",
            "start_time": now.isoformat(),
            "end_time": (now + timedelta(hours=2)).isoformat(),
            "attendees": attendees,
            "agenda": [
                "Incident overview and current status",
                "Root cause analysis findings",
                "Impact assessment",
                "Remediation plan",
                "Action items and owners",
            ],
            "status": "scheduled",
            "recording_enabled": True,
            "timestamp": datetime.utcnow().isoformat(),
        }
