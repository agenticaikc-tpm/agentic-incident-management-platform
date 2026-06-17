"""Mock SQL Server connector."""
from datetime import datetime


class SQLServerConnector:
    def __init__(self, host="localhost", port=1433, database="app_db", user="sa", password=""):
        self.host = host
        self.port = port
        self.database = database
        self.connected = False

    def connect(self) -> dict:
        self.connected = True
        return {"status": "connected", "host": self.host}

    def disconnect(self):
        self.connected = False

    def health_check(self) -> dict:
        return {"status": "healthy", "version": "SQL Server 2022", "timestamp": datetime.utcnow().isoformat()}

    def execute_query(self, query: str) -> dict:
        return {"query": query, "rows_affected": 0, "status": "success"}
