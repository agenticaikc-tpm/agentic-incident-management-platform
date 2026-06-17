"""Jira API — Mock Jira ticket management."""
from fastapi import APIRouter
from connectors.jira.jira_connector import JiraConnector

router = APIRouter()
jira = JiraConnector()


@router.get("/tickets")
async def list_tickets():
    return jira.list_tickets()


@router.get("/tickets/{ticket_key}")
async def get_ticket(ticket_key: str):
    return jira.get_ticket(ticket_key)
