"""Slack API — Mock Slack channel management."""
from fastapi import APIRouter
from connectors.slack.slack_connector import SlackConnector

router = APIRouter()
slack = SlackConnector()


@router.get("/channels")
async def list_channels():
    return slack.list_channels()


@router.get("/channels/{channel}/messages")
async def get_messages(channel: str):
    return slack.get_messages(channel)
