"""
Audit Trail
Tracks every important action performed during the workflow.
"""

from datetime import datetime
from typing import List


class AuditTrail:
    """
    Records workflow execution history.
    """

    def __init__(self):
        self.logs: List[str] = []

    def log(self, message: str):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.logs.append(f"[{timestamp}] {message}")

    def get_logs(self) -> List[str]:
        return self.logs