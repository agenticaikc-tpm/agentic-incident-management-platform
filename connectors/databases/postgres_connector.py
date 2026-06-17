"""Mock PostgreSQL connector — simulates database operations."""
from datetime import datetime


class PostgresConnector:
    """Simulated PostgreSQL database connector."""

    def __init__(self, host="localhost", port=5432, database="app_db", user="admin", password=""):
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
            "version": "PostgreSQL 15.4",
            "uptime": "45 days",
            "active_connections": 148,
            "max_connections": 150,
            "disk_usage_percent": 78,
            "timestamp": datetime.utcnow().isoformat(),
        }

    def execute_query(self, query: str) -> dict:
        return {
            "query": query,
            "rows_affected": 0,
            "execution_time_ms": 125,
            "result": [{"mock": "data"}],
            "status": "success",
        }

    def get_slow_queries(self, threshold_ms=5000) -> list:
        return [
            {"query": "SELECT * FROM orders WHERE status='pending'", "avg_time_ms": 8500, "calls": 1200},
            {"query": "UPDATE payments SET status='failed'", "avg_time_ms": 6200, "calls": 450},
        ]
