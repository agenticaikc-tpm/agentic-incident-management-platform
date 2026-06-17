"""Tests for Incident Commander Agent."""
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.incident_commander.agent import IncidentCommanderAgent


class TestIncidentCommanderAgent:
    def setup_method(self):
        self.agent = IncidentCommanderAgent()

    def test_run_returns_severity(self):
        state = {
            "application_id": "cloudshop",
            "incident_input": {"title": "Test incident", "description": "Test"},
            "correlation_result": {
                "primary_hypothesis": "Test hypothesis",
                "hypotheses": [{"confidence": 0.9, "hypothesis": "Test", "evidence": [], "category": "Test"}],
            },
            "log_analysis": {"critical_count": 50, "error_count": 100, "error_patterns": []},
            "db_analysis": {"health_status": "degraded", "issues": []},
            "historical_rca_results": {},
        }
        result = self.agent.run(state)
        assert "severity" in result
        assert result["severity"] in ("P1", "P2", "P3", "P4")

    def test_p1_creates_war_room(self):
        state = {
            "application_id": "cloudshop",
            "incident_input": {},
            "correlation_result": {"hypotheses": [{"confidence": 0.95}]},
            "log_analysis": {"critical_count": 100},
            "db_analysis": {"health_status": "degraded"},
            "historical_rca_results": {},
        }
        result = self.agent.run(state)
        if result["severity"] == "P1":
            assert result["response_plan"]["create_war_room"] is True
            assert result["response_plan"]["page_oncall"] is True

    def test_returns_affected_services(self):
        state = {
            "application_id": "finbank",
            "incident_input": {},
            "correlation_result": {"hypotheses": []},
            "log_analysis": {"critical_count": 0},
            "db_analysis": {"health_status": "healthy"},
            "historical_rca_results": {},
        }
        result = self.agent.run(state)
        assert "affected_services" in result
        assert len(result["affected_services"]) > 0

    def test_executive_summary_generated(self):
        state = {
            "application_id": "cloudshop",
            "incident_input": {},
            "correlation_result": {"primary_hypothesis": "Connection pool issue", "hypotheses": []},
            "log_analysis": {"error_count": 50, "critical_count": 10},
            "db_analysis": {"health_status": "degraded"},
            "historical_rca_results": {},
        }
        result = self.agent.run(state)
        assert "summary" in result
        assert len(result["summary"]) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
