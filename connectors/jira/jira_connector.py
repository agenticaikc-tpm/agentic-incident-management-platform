"""Mock Jira connector — stores tickets in memory."""
from datetime import datetime


class JiraConnector:
    _tickets = []

    def __init__(self, base_url="https://jira.mock.local", api_token="mock-token"):
        self.base_url = base_url

    def create_ticket(self, project: str, summary: str, description: str, priority: str = "Medium", labels: list = None) -> dict:
        ticket_key = f"{project}-{len(self._tickets) + 1001}"
        ticket = {
            "key": ticket_key, "project": project, "summary": summary,
            "description": description, "priority": priority, "status": "Open",
            "labels": labels or [], "created_at": datetime.utcnow().isoformat(),
        }
        self._tickets.append(ticket)
        return ticket

    def update_ticket(self, ticket_key: str, **fields) -> dict:
        for t in self._tickets:
            if t["key"] == ticket_key:
                t.update(fields)
                return t
        return {"error": "Ticket not found"}

    def get_ticket(self, ticket_key: str) -> dict:
        for t in self._tickets:
            if t["key"] == ticket_key:
                return t
        return {"error": "Ticket not found"}

    def list_tickets(self, project: str = None) -> list:
        if project:
            return [t for t in self._tickets if t["project"] == project]
        return self._tickets
