"""Tests for CloudWatch Agent."""
import pytest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.cloudwatch_agent.agent import CloudWatchAgent


class TestCloudWatchAgent:
    def setup_method(self):
        self.agent = CloudWatchAgent()

    def test_run_cloudshop(self):
        state = {"application_id": "cloudshop", "application_config": {"log_source": "applications/cloudshop/logs"}}
        result = self.agent.run(state)
        assert result["error_count"] > 0
        assert len(result["error_patterns"]) > 0

    def test_run_finbank(self):
        state = {"application_id": "finbank", "application_config": {}}
        result = self.agent.run(state)
        assert result["error_count"] > 0

    def test_returns_anomaly_timeline(self):
        state = {"application_id": "cloudshop", "application_config": {}}
        result = self.agent.run(state)
        assert len(result["anomaly_timeline"]) > 0

    def test_returns_root_causes(self):
        state = {"application_id": "cloudshop", "application_config": {}}
        result = self.agent.run(state)
        assert len(result["root_causes"]) > 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
