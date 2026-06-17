"""
OnCall Agent — Identifies and pages on-call engineers.
"""
from datetime import datetime


class OnCallAgent:
    """Mock OnCall integration — simulates paging on-call engineers."""

    ONCALL_SCHEDULES = {
        "cloudshop": {
            "primary": {"name": "Alice Chen", "email": "alice@company.com", "phone": "+1-555-0101"},
            "secondary": {"name": "Bob Martinez", "email": "bob@company.com", "phone": "+1-555-0102"},
            "manager": {"name": "Frank Lee", "email": "frank@company.com", "phone": "+1-555-0103"},
        },
        "finbank": {
            "primary": {"name": "Carol Williams", "email": "carol@company.com", "phone": "+1-555-0201"},
            "secondary": {"name": "David Kim", "email": "david@company.com", "phone": "+1-555-0202"},
            "manager": {"name": "Grace Park", "email": "grace@company.com", "phone": "+1-555-0203"},
        },
    }

    def run(self, state: dict) -> dict:
        """Page on-call engineers (simulated)."""
        app_id = state.get("application_id", "")
        decision = state.get("coordinator_decision", {})
        severity = decision.get("severity", "P3")
        incident_id = state.get("incident_id", "UNKNOWN")

        schedule = self.ONCALL_SCHEDULES.get(app_id, self.ONCALL_SCHEDULES["cloudshop"])

        pages_sent = []

        # Always page primary
        pages_sent.append({
            "recipient": schedule["primary"]["name"],
            "method": "SMS + Phone",
            "status": "delivered",
            "message": f"🚨 {severity} Incident {incident_id} — You are primary on-call. "
                       f"Join war room immediately.",
        })

        # Page secondary for P1/P2
        if severity in ("P1", "P2"):
            pages_sent.append({
                "recipient": schedule["secondary"]["name"],
                "method": "SMS",
                "status": "delivered",
                "message": f"⚠️ {severity} Incident {incident_id} — Backup on-call notification.",
            })

        # Page manager for P1
        if severity == "P1":
            pages_sent.append({
                "recipient": schedule["manager"]["name"],
                "method": "Email + SMS",
                "status": "delivered",
                "message": f"🔴 P1 Incident {incident_id} — Management escalation.",
            })

        return {
            "status": "paged",
            "pages_sent": pages_sent,
            "oncall_schedule": schedule,
            "escalation_level": "L3" if severity == "P1" else "L2" if severity == "P2" else "L1",
            "timestamp": datetime.utcnow().isoformat(),
        }
