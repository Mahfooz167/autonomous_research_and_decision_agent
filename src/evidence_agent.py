"""
Evidence Comparison Agent
Compares evidence collected from multiple sources.
"""

from typing import List, Dict


class EvidenceComparisonAgent:
    """
    Compares research evidence from different sources.
    """

    def compare(self, search_results: List[Dict]) -> List[Dict]:
        comparisons = []

        for result in search_results:
            comparisons.append(
                {
                    "source": result.get("url", ""),
                    "claim": result.get("snippet", ""),
                    "status": "Collected"
                }
            )

        return comparisons