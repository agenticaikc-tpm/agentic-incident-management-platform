"""Tests for DB Agent."""
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.db_agent.agent import DBAgent


class TestDBAgent:
    def setup_method(self):
        self.agent = DBAgent()

    def test_run_cloudshop(self):
        state = {"application_id": "cloudshop", "application_config": {}}
        result = self.agent.run(state)
        assert result["db_type"] == "PostgreSQL 15.4"
        assert result["health_status"] == "degraded"
        assert len(result["issues"]) > 0

    def test_run_finbank(self):
        state = {"application_id": "finbank", "application_config": {}}
        result = self.agent.run(state)
        assert result["db_type"] == "MySQL 8.0.35"
        assert result["health_status"] == "degraded"

    def test_returns_slow_queries(self):
        state = {"application_id": "cloudshop", "application_config": {}}
        result = self.agent.run(state)
        assert len(result["slow_queries"]) > 0
        assert "avg_time_ms" in result["slow_queries"][0]

    def test_returns_recommendations(self):
        state = {"application_id": "finbank", "application_config": {}}
        result = self.agent.run(state)
        assert len(result["recommendations"]) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
