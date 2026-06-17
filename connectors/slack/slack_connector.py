"""Mock Slack connector."""
from datetime import datetime


class SlackConnector:
    _messages = []
    _channels = []

    def __init__(self, token="mock-slack-token"):
        self.token = token

    def create_channel(self, name: str) -> dict:
        ch = {"name": name, "id": f"C{len(self._channels)+1:04d}", "created": datetime.utcnow().isoformat()}
        self._channels.append(ch)
        return ch

    def post_message(self, channel: str, text: str, blocks: list = None) -> dict:
        msg = {"channel": channel, "text": text, "blocks": blocks, "ts": datetime.utcnow().isoformat()}
        self._messages.append(msg)
        return {"ok": True, "ts": msg["ts"]}

    def list_channels(self) -> list:
        return self._channels

    def get_messages(self, channel: str) -> list:
        return [m for m in self._messages if m["channel"] == channel]
