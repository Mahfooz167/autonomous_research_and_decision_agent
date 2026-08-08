"""
Conflict Detection Agent
Detects conflicting evidence from different sources.
"""

from typing import List, Dict


class ConflictDetectionAgent:
    """
    Detects conflicts between evidence.
    """

    def detect(self, evidence: List[Dict]) -> List[Dict]:
        conflicts = []

        seen = {}

        for item in evidence:
            claim = item.get("claim", "").strip()

            if claim in seen:
                continue

            seen[claim] = item

        if len(evidence) != len(seen):
            conflicts.append(
                {
                    "type": "Duplicate or conflicting information",
                    "count": len(evidence) - len(seen)
                }
            )

        return conflicts