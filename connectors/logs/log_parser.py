"""Log parser — parses common log formats."""
import re
from datetime import datetime
from typing import Optional


class LogParser:
    # Common log patterns
    PATTERNS = {
        "json": r'^\{.*\}$',
        "apache": r'^(\S+) - - \[(.+?)\] "(.+?)" (\d+) (\d+)',
        "syslog": r'^(\w{3}\s+\d+\s+[\d:]+)\s+(\S+)\s+(\S+):\s+(.*)',
        "custom": r'^(\d{4}-\d{2}-\d{2}[\sT][\d:.]+)\s+\[(\w+)\]\s+\[(\S+)\]\s+(.*)',
    }

    def parse_line(self, line: str) -> dict:
        line = line.strip()
        if not line:
            return {}

        # Try custom app log format first
        match = re.match(self.PATTERNS["custom"], line)
        if match:
            return {
                "timestamp": match.group(1),
                "level": match.group(2),
                "source": match.group(3),
                "message": match.group(4),
                "raw": line,
            }

        return {"message": line, "raw": line, "level": self._detect_level(line)}

    def _detect_level(self, line: str) -> str:
        line_upper = line.upper()
        if "ERROR" in line_upper or "FATAL" in line_upper:
            return "ERROR"
        if "WARN" in line_upper:
            return "WARN"
        if "DEBUG" in line_upper:
            return "DEBUG"
        return "INFO"

    def parse_lines(self, lines: list) -> list:
        return [self.parse_line(line) for line in lines if line.strip()]

    def filter_errors(self, parsed_lines: list) -> list:
        return [l for l in parsed_lines if l.get("level") in ("ERROR", "FATAL")]
