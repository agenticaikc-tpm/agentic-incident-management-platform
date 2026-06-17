"""Mock MySQL connector — simulates database operations."""
from datetime import datetime


class MySQLConnector:
    """Simulated MySQL database connector."""

    def __init__(self, host="localhost", port=3306, database="app_db", user="admin", password=""):
        self.host = host
        self.port = port
        self.database = database
        self.connected = False

    def connect(self) -> dict:
        self.connected = True
        return {"status": "connected", "host": self.host, "database": self.database}

    def disconnect(self):
        self.connected = False

    def health_check(self) -> dict:
        return {
            "status": "healthy",
            "version": "MySQL 8.0.35",
            "uptime": "30 days",
            "active_connections": 85,
            "max_connections": 200,
            "replication_lag_seconds": 32.5,
            "timestamp": datetime.utcnow().isoformat(),
        }

    def execute_query(self, query: str) -> dict:
        return {"query": query, "rows_affected": 0, "execution_time_ms": 95, "status": "success"}

    def get_slow_queries(self, threshold_ms=5000) -> list:
        return [
            {"query": "SELECT * FROM transactions FOR UPDATE", "avg_time_ms": 7200, "calls": 890},
            {"query": "INSERT INTO audit_log SELECT * FROM temp_audit", "avg_time_ms": 15000, "calls": 50},
        ]
