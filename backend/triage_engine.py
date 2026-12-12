"""
AICTE CertiShield — Case Priority & Triage Engine
Ranks pending EoA scrutiny applications by compound risk score and anomaly severity.
"""

from typing import List, Dict, Any, Optional

class CaseTriageEngine:
    """
    Ranks cases dynamically using:
    - Count of flagged documents
    - Count of missing mandatory documents
    - Calculated compliance score
    - SLA urgency
    """

    @staticmethod
    def compute_case_risk(case: Dict[str, Any], compliance_score: float = None) -> Dict[str, Any]:
        flagged = case.get("documents_flagged", 0)
        missing = case.get("documents_missing", 0)
        c_score = compliance_score if compliance_score is not None else case.get("compliance_score", 85.0) or 85.0

        # Risk Score Formula (0 to 100)
        # Flagged documents contribute heavily (30 pts each)
        # Missing documents contribute (15 pts each)
        # Compliance deficit contributes 40%
        base_risk = (flagged * 30.0) + (missing * 15.0) + max(0.0, (100.0 - c_score) * 0.45)
        risk_score = round(min(100.0, max(5.0, base_risk)), 1)

        if flagged >= 2 or risk_score >= 80.0:
            priority = "CRITICAL"
            verdict = "FLAGGED"
        elif flagged == 1 or missing >= 1 or risk_score >= 60.0:
            priority = "HIGH"
            verdict = "NEEDS_REVIEW"
        elif risk_score >= 35.0:
            priority = "MEDIUM"
            verdict = "NEEDS_REVIEW"
        else:
            priority = "LOW"
            verdict = "VERIFIED"

        return {
            "risk_score": risk_score,
            "priority": priority,
            "verdict": verdict
        }

    @classmethod
    def rank_cases(cls, cases_list: List[Dict[str, Any]], limit: int = 50) -> List[Dict[str, Any]]:
        ranked = []
        for c in cases_list:
            risk_info = cls.compute_case_risk(c)
            ranked.append({
                **c,
                **risk_info
            })

        # Sort descending by risk score
        ranked.sort(key=lambda x: x["risk_score"], reverse=True)
        return ranked[:limit]
