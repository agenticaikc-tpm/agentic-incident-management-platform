"""
MoM Agent — Generates meeting minutes from war room discussions.
"""
from datetime import datetime


class MoMAgent:
    """Mock meeting minutes generator."""

    def run(self, state: dict) -> dict:
        """Generate meeting minutes (simulated)."""
        incident_id = state.get("incident_id", "UNKNOWN")
        app_id = state.get("application_id", "")
        decision = state.get("coordinator_decision", {})
        correlation = state.get("correlation_result", {})
        resolution = state.get("resolution", {})
        war_room = state.get("war_room", {})

        attendees = war_room.get("participants", ["SRE Team", "Incident Manager"])
        severity = decision.get("severity", "P3")

        return {
            "incident_id": incident_id,
            "title": f"Meeting Minutes — {severity} Incident {incident_id}",
            "date": datetime.utcnow().strftime("%Y-%m-%d"),
            "attendees": attendees,
            "duration": "45 minutes",
            "summary": (
                f"War room convened for {severity} incident affecting {app_id}. "
                f"Root cause identified as: {correlation.get('primary_hypothesis', 'Under investigation')}. "
                f"Resolution plan agreed upon and action items assigned."
            ),
            "discussion_points": [
                "Reviewed incident timeline and impact assessment",
                "Analyzed root cause findings from all agents",
                "Discussed similar historical incidents and their resolutions",
                "Agreed on remediation steps and assigned owners",
                "Defined follow-up actions and post-incident review date",
            ],
            "action_items": [
                {
                    "action": "Implement immediate fix for root cause",
                    "owner": attendees[0] if attendees else "TBD",
                    "deadline": "Immediate",
                    "status": "in_progress",
                },
                {
                    "action": "Monitor recovery metrics for 4 hours post-fix",
                    "owner": "SRE Team",
                    "deadline": "Today",
                    "status": "pending",
                },
                {
                    "action": "Write post-incident report",
                    "owner": "Incident Manager",
                    "deadline": "Within 48 hours",
                    "status": "pending",
                },
                {
                    "action": "Schedule post-incident review meeting",
                    "owner": "Incident Manager",
                    "deadline": "Within 1 week",
                    "status": "pending",
                },
            ],
            "next_steps": "Continue monitoring. Reconvene if recovery stalls.",
            "timestamp": datetime.utcnow().isoformat(),
        }
