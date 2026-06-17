"""Notification Service — Unified notifications via Slack, Email, Jira."""
from connectors.slack.slack_connector import SlackConnector
from connectors.email.smtp_connector import SMTPConnector
from connectors.jira.jira_connector import JiraConnector


class NotificationService:
    def __init__(self):
        self.slack = SlackConnector()
        self.email = SMTPConnector()
        self.jira = JiraConnector()

    def notify_incident(self, incident_id: str, severity: str, summary: str, channel: str = None):
        self.slack.post_message(channel or "#incidents", f"🚨 [{severity}] {incident_id}: {summary}")
        if severity in ("P1", "P2"):
            self.email.send_email("oncall@company.com", f"{severity} Incident: {incident_id}", summary)
        return {"slack": "sent", "email": "sent" if severity in ("P1", "P2") else "skipped"}
