"""
Slack Agent — Sends mock Slack notifications and creates incident channels.
"""
from datetime import datetime


class SlackAgent:
    """Mock Slack integration — logs messages instead of sending to real Slack."""

    # In-memory message store
    _messages = []
    _channels = []

    def run(self, state: dict) -> dict:
        """Send Slack notifications (simulated)."""
        app_id = state.get("application_id", "")
        incident_id = state.get("incident_id", "UNKNOWN")
        decision = state.get("coordinator_decision", {})
        severity = decision.get("severity", "P3")
        summary = decision.get("summary", "Incident detected")

        # Create incident channel
        channel_name = f"inc-{incident_id.lower()}-{app_id}"
        self._channels.append({
            "channel": channel_name,
            "created_at": datetime.utcnow().isoformat(),
        })

        # Post incident message
        message = {
            "channel": channel_name,
            "text": f"🚨 *{severity} Incident — {incident_id}*\n\n{summary}",
            "timestamp": datetime.utcnow().isoformat(),
            "blocks": [
                {"type": "header", "text": f"🚨 {severity} Incident — {incident_id}"},
                {"type": "section", "text": summary},
                {"type": "section", "text": f"*Application:* {app_id}"},
                {"type": "section", "text": f"*Status:* Investigating"},
                {"type": "actions", "elements": ["Acknowledge", "Escalate", "Mute"]},
            ],
        }
        self._messages.append(message)

        # Notify team channel
        team_notification = {
            "channel": f"#{app_id}-alerts",
            "text": f"⚠️ New {severity} incident: {incident_id} — {summary[:100]}",
            "timestamp": datetime.utcnow().isoformat(),
        }
        self._messages.append(team_notification)

        return {
            "status": "sent",
            "channel_created": channel_name,
            "messages_sent": 2,
            "notifications": [
                {"target": channel_name, "type": "incident_channel", "status": "created"},
                {"target": f"#{app_id}-alerts", "type": "team_alert", "status": "sent"},
            ],
            "timestamp": datetime.utcnow().isoformat(),
        }
