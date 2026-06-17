"""Mock SMTP email connector."""
from datetime import datetime


class SMTPConnector:
    _sent_emails = []

    def __init__(self, host="smtp.mock.local", port=587):
        self.host = host

    def send_email(self, to: str, subject: str, body: str, cc: list = None) -> dict:
        email = {"to": to, "cc": cc, "subject": subject, "body": body, "sent_at": datetime.utcnow().isoformat()}
        self._sent_emails.append(email)
        return {"status": "sent", "message_id": f"MSG-{len(self._sent_emails):04d}"}

    def list_sent(self) -> list:
        return self._sent_emails
