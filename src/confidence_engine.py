"""
Confidence Engine
Calculates an overall confidence score for the collected evidence.
"""

from typing import List, Dict


class ConfidenceEngine:
    """
    Computes an overall confidence score.
    """

    def calculate(self, evidence: List[Dict], conflicts: List[Dict]) -> float:
        if not evidence:
            return 0.0

        score = 1.0

        if conflicts:
            score -= 0.2 * len(conflicts)

        score = max(0.0, min(score, 1.0))

        return round(score, 2)