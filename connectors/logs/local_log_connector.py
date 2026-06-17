"""Local log file connector — reads log files from the filesystem."""
import os
from typing import Optional


class LocalLogConnector:
    def __init__(self, base_path: str = "applications"):
        self.base_path = base_path

    def read_log(self, app_id: str, log_file: str, tail_lines: int = 100) -> list:
        log_path = os.path.join(self.base_path, app_id, "logs", log_file)
        if not os.path.exists(log_path):
            return [f"Log file not found: {log_path}"]
        try:
            with open(log_path, "r") as f:
                lines = f.readlines()
            return lines[-tail_lines:]
        except Exception as e:
            return [f"Error reading log: {str(e)}"]

    def search_log(self, app_id: str, log_file: str, pattern: str) -> list:
        lines = self.read_log(app_id, log_file, tail_lines=1000)
        return [line for line in lines if pattern.lower() in line.lower()]

    def list_log_files(self, app_id: str) -> list:
        log_dir = os.path.join(self.base_path, app_id, "logs")
        if not os.path.exists(log_dir):
            return []
        return [f for f in os.listdir(log_dir) if f.endswith(".log")]
