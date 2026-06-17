"""Tests for Historical RCA Agent."""
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.historical_rca_agent.agent import HistoricalRCAAgent


class TestHistoricalRCAAgent:
    def setup_method(self):
        self.agent = HistoricalRCAAgent()

    def test_run_returns_similar_incidents(self):
        state = {
            "application_id": "cloudshop",
            "incident_input": {"title": "Payment timeout", "description": "Payment service timing out"},
        }
        result = self.agent.run(state)
        assert len(result["similar_incidents"]) > 0

    def test_similarity_scores_are_valid(self):
        state = {
            "application_id": "finbank",
            "incident_input": {"title": "Database lag", "description": "Replication lag"},
        }
        result = self.agent.run(state)
        for inc in result["similar_incidents"]:
            assert 0 <= inc["similarity_score"] <= 1.0

    def test_boosts_same_application(self):
        state = {
            "application_id": "cloudshop",
            "incident_input": {"title": "test", "description": "test"},
        }
        result = self.agent.run(state)
        # Top result should be from cloudshop (boosted)
        top = result["similar_incidents"][0]
        assert top["application"] == "cloudshop"

    def test_returns_pattern_analysis(self):
        state = {
            "application_id": "finbank",
            "incident_input": {"title": "test", "description": "test"},
        }
        result = self.agent.run(state)
        assert "pattern_analysis" in result
        assert len(result["pattern_analysis"]) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
