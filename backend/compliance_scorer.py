"""
AICTE CertiShield — Statutory Compliance Scoring Engine
Evaluates EoA institutional compliance according to AICTE APH 2024-25 regulations.
"""

from typing import Dict, Any, List

try:
    from backend.config import STATUTORY_CONFIG
except ImportError:
    from config import STATUTORY_CONFIG

class StatutoryComplianceScorer:
    """
    Deterministic Legal Scrutiny Scorer.
    Implements statutory deductions derived directly from the AICTE Approval Process Handbook (APH 2024-25).
    """

    @staticmethod
    def calculate_compliance(app: Dict[str, Any], infra: Dict[str, Any] = None, faculty_list: List[Dict[str, Any]] = None) -> Dict[str, Any]:
        score = 100.0
        deductions = []

        # 1. TER Payment Status (Clause 1.4: Mandatory Scrutiny Fee)
        ter_paid = app.get("ter_payment_status", True)
        if not ter_paid:
            score -= 15.0
            deductions.append({
                "rule": "TER_PAYMENT_DEFAULT",
                "deduction": 15.0,
                "clause": "APH 2024-25 Chapter I, Clause 1.4",
                "reason": "Processing / Technical Education Regulatory (TER) fee not deposited or unpaid."
            })

        # 2. Prior Pending Deficiency (Clause 2.1: Carry-Forward Sanctions)
        has_pending = app.get("has_pending_deficiency", False)
        if has_pending:
            score -= 10.0
            deductions.append({
                "rule": "PENDING_DEFICIENCY_EXISTING",
                "deduction": 10.0,
                "clause": "APH 2024-25 Chapter II, Clause 2.1",
                "reason": app.get("deficiency_details") or "Unresolved prior academic year statutory deficiency."
            })

        # 3. Infrastructure Norms (Clause Chapter III & Chapter VII)
        if infra:
            # Land Norm: 2.5 Acres Urban (10,117 sqm) / 5.0 Acres Rural
            meets_land = infra.get("meets_land_norm", True)
            if not meets_land:
                score -= 20.0
                deductions.append({
                    "rule": "LAND_DEFICIT",
                    "deduction": 20.0,
                    "clause": "APH 2024-25 Chapter III, Clause 1.2",
                    "reason": f"Declared land area ({infra.get('total_land_acres', 0)} acres) below 2.5 acre urban statutory threshold."
                })

            # Library Area Norm: >= 200 sqm
            meets_lib = infra.get("meets_lib_area_norm", True)
            if not meets_lib:
                score -= 10.0
                deductions.append({
                    "rule": "LIBRARY_AREA_DEFICIT",
                    "deduction": 10.0,
                    "clause": "APH 2024-25 Chapter VII & Annexure 4",
                    "reason": f"Library area ({infra.get('library_area_sqm', 0)} m²) fails the minimum 200 m² norm."
                })

            # Bandwidth Norm: >= 50 Mbps per 300 students
            meets_bw = infra.get("meets_bw_norm", True)
            if not meets_bw:
                score -= 10.0
                deductions.append({
                    "rule": "BANDWIDTH_DEFICIT",
                    "deduction": 10.0,
                    "clause": "APH 2024-25 Chapter VII, Clause 7.3",
                    "reason": f"Dedicated bandwidth ({infra.get('internet_bandwidth_mbps', 0)} Mbps) below student population requirements."
                })

            # Built-up Area
            meets_built = infra.get("meets_built_up_norm", True)
            if not meets_built:
                score -= 10.0
                deductions.append({
                    "rule": "BUILT_UP_DEFICIT",
                    "deduction": 10.0,
                    "clause": "APH 2024-25 Chapter III, Clause 2.1",
                    "reason": f"Built-up area ({infra.get('built_up_area_sqm', 0)} m²) below sanctioned division multiplier."
                })

        # 4. Faculty Cadre & Student-Teacher Ratio (STR <= 20:1 UG Eng norm)
        if faculty_list:
            total_intake = app.get("total_approved_intake", 300)
            faculty_count = len(faculty_list)
            str_ratio = round(total_intake / max(1, faculty_count), 1)
            max_str = STATUTORY_CONFIG["student_teacher_ratio_max_ug_eng"]

            if str_ratio > max_str:
                score -= STATUTORY_CONFIG["deductions"]["str_exceeded"]
                deductions.append({
                    "rule": "STR_EXCEEDED",
                    "deduction": STATUTORY_CONFIG["deductions"]["str_exceeded"],
                    "clause": "APH 2024-25 Appendix 7 Table 7.1",
                    "reason": f"Student-to-Teacher Ratio is 1:{str_ratio} (Mandatory norm: 1:{int(max_str)} or lower)."
                })

            unqualified = [f for f in faculty_list if not f.get("qualification_meets_aicte_norms", True)]
            if len(unqualified) > 0:
                pct_unqualified = round((len(unqualified) / max(1, faculty_count)) * 100, 1)
                if pct_unqualified > STATUTORY_CONFIG["max_unqualified_faculty_pct_tolerance"]:
                    score -= STATUTORY_CONFIG["deductions"]["faculty_qualification_deficit"]
                    deductions.append({
                        "rule": "FACULTY_QUALIFICATION_DEFICIT",
                        "deduction": STATUTORY_CONFIG["deductions"]["faculty_qualification_deficit"],
                        "clause": "AICTE Pay Scale & Qualifications Regulations 2019",
                        "reason": f"{len(unqualified)} faculty ({pct_unqualified}%) do not satisfy AICTE cadre qualifications."
                    })

        final_score = max(0.0, min(100.0, round(score, 1)))

        if final_score >= STATUTORY_CONFIG["clearance_threshold"]:
            status = "VERIFIED_COMPLIANT"
            badge_class = "bg-status-verified/15 text-status-verified border-status-verified/30"
            summary = "Fully satisfied all statutory APH 2024-25 requirements."
        elif final_score >= STATUTORY_CONFIG["conditional_scrutiny_threshold"]:
            status = "NEEDS_SCRUTINY"
            badge_class = "bg-severity-medium/15 text-severity-medium border-severity-medium/30"
            summary = "Conditional compliance with actionable deficiencies requiring Standing Hearing Committee review."
        else:
            status = "FLAGGED_NON_COMPLIANT"
            badge_class = "bg-severity-critical/15 text-severity-critical border-severity-critical/30"
            summary = "Critical statutory violations detected. Recommended for Approval Freeze."

        return {
            "compliance_score": final_score,
            "status": status,
            "badge_class": badge_class,
            "summary": summary,
            "deductions_count": len(deductions),
            "deductions": deductions
        }
