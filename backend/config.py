"""
AICTE CertiShield - Centralized Regulatory & Forensics Configuration
--------------------------------------------------------------------
Single source of truth for all forensic parameters, statutory thresholds, 
and Approval Process Handbook (APH 2024-25) rule citations.
"""

# =============================================================================
# 1. FORENSICS ENGINE CONFIGURATION
# =============================================================================
FORENSICS_CONFIG = {
    # Error Level Analysis (ELA) parameters
    "ela_jpeg_quality": 92,
    "ela_scale_factor": 16,  # 1.6x amplification relative to 10.0 base
    "ela_mean_error_tamper_threshold": 18.0,
    "ela_spike_ratio_threshold": 0.0010,  # 0.10% localized quantization spike threshold
    "ela_spike_mean_error_min": 0.05,     # Minimum global mean error to qualify localized spike
    
    # 64-bit DCT Perceptual Hashing (pHash) parameters
    "phash_duplicate_hamming_threshold": 5,  # <= 5 bits difference triggers duplicate detection
    
    # PDF Metadata parsing
    "unauthorized_tools": [
        "photoshop", "canva", "gimp", "ilovepdf", "pdfescape", 
        "inkscape", "paint.net", "coreldraw", "illustrator", "smallpdf"
    ]
}

# =============================================================================
# 2. STATUTORY SCRUTINY & APH 2024-25 THRESHOLDS
# =============================================================================
STATUTORY_CONFIG = {
    # Overall institutional clearance threshold (Score out of 100)
    "clearance_threshold": 80.0,
    "conditional_scrutiny_threshold": 60.0,
    
    # Faculty norms
    "student_teacher_ratio_max_ug_eng": 20.0,  # 1:20 for Under Graduate Engineering
    "student_teacher_ratio_max_pg_eng": 15.0,  # 1:15 for Post Graduate Engineering
    "cadre_ratio": {"professor": 1, "associate": 2, "assistant": 6},
    "max_unqualified_faculty_pct_tolerance": 10.0,
    
    # Infrastructure norms
    "land_acres_urban": 2.5,
    "land_acres_rural": 4.0,
    "land_acres_metro": 1.5,
    "built_up_area_tolerance_pct": 2.0,  # Maximum permitted shortfall before violation
    
    "library_carpet_min_sqm_under_300": 100.0,
    "library_carpet_min_sqm_301_to_600": 200.0,
    
    "bandwidth_min_mbps_per_300_cohort": 50.0,
    "bandwidth_min_mbps_base": 100.0,
    
    # Deductions schedule (starting from 100)
    "deductions": {
        "ter_payment_default": 15.0,
        "pending_deficiency": 10.0,
        "land_deficit": 20.0,
        "built_up_deficit": 10.0,
        "library_deficit": 10.0,
        "bandwidth_deficit": 10.0,
        "str_exceeded": 15.0,
        "cadre_deficit": 10.0,
        "faculty_qualification_deficit": 10.0
    }
}

# =============================================================================
# 3. STATUTORY RULEBOOK (CITATIONS & VERIFICATION STATUS)
# =============================================================================
# Rules are marked "VERIFIED" only if official APH text supporting them exists in the repo.
# In the prototype repository, full APH gazette text is not committed; citations are
# referenced from external AICTE APH 2024-25 gazette and are marked "PROVISIONAL".
STATUTORY_RULES = [
    {
        "code": "APH_CH2_4.3B",
        "title": "Fire Safety Certificate Validity",
        "clause": "Chapter II, Clause 4.3(b)",
        "source": "AICTE Approval Process Handbook (APH 2024-25), Chapter II",
        "repo_reference": "backend/config.py lines 75-84; external APH gazette text not committed in repo",
        "mandate": "Valid Fire Safety NOC issued by competent municipal authority covering the academic session ending June 30.",
        "tolerance": "0 days",
        "status": "PROVISIONAL"
    },
    {
        "code": "APH_APP4_T4.1",
        "title": "Contiguous Land Area Norm",
        "clause": "Appendix 4, Table 4.1",
        "source": "AICTE Approval Process Handbook (APH 2024-25), Appendix 4, Table 4.1",
        "repo_reference": "backend/config.py lines 85-94; external APH gazette text not committed in repo",
        "mandate": "Engineering Degree Institutions: Minimum 2.5 Acres (Urban), 1.5 Acres (Metro), 4.0 Acres (Rural) in a single contiguous piece.",
        "tolerance": "0.0 acres",
        "status": "PROVISIONAL"
    },
    {
        "code": "APH_APP4_T4.3",
        "title": "Library Minimum Carpet Area",
        "clause": "Appendix 4, Table 4.3",
        "source": "AICTE Approval Process Handbook (APH 2024-25), Appendix 4, Table 4.3",
        "repo_reference": "backend/config.py lines 95-104; external APH gazette text not committed in repo",
        "mandate": "Minimum 100 m² for intake up to 300 students; minimum 200 m² for intake 301 to 600 students.",
        "tolerance": "0 m²",
        "status": "PROVISIONAL"
    },
    {
        "code": "APH_CH7_7.3",
        "title": "Dedicated Internet Bandwidth",
        "clause": "Chapter VII, Clause 7.3 & Appendix 5",
        "source": "AICTE Approval Process Handbook (APH 2024-25), Chapter VII, Clause 7.3",
        "repo_reference": "backend/config.py lines 105-114; external APH gazette text not committed in repo",
        "mandate": "Minimum 100 Mbps dedicated broadband connectivity with 50 Mbps per 300 student cohort.",
        "tolerance": "0 Mbps",
        "status": "PROVISIONAL"
    },
    {
        "code": "APH_APP7_T7.1_STR",
        "title": "Student-to-Teacher Ratio (UG Engineering)",
        "clause": "Appendix 7, Table 7.1",
        "source": "AICTE Approval Process Handbook (APH 2024-25), Appendix 7, Table 7.1",
        "repo_reference": "backend/config.py lines 115-124; external APH gazette text not committed in repo",
        "mandate": "Mandatory Student-to-Teacher Ratio for Under Graduate Engineering programmes must not exceed 1:20.",
        "tolerance": "0.0",
        "status": "PROVISIONAL"
    },
    {
        "code": "APH_APP7_T7.1_CADRE",
        "title": "Faculty Cadre Proportion",
        "clause": "Appendix 7, Table 7.1",
        "source": "AICTE Approval Process Handbook (APH 2024-25), Appendix 7, Table 7.1",
        "repo_reference": "backend/config.py lines 125-134; external APH gazette text not committed in repo",
        "mandate": "Faculty Cadre distribution proportion shall be Professor : Associate Professor : Assistant Professor = 1 : 2 : 6.",
        "tolerance": "10% unqualified tolerance",
        "status": "PROVISIONAL"
    },
    {
        "code": "APH_ANNEX4_COA",
        "title": "Architect Council Registration Seal",
        "clause": "Annexure 4 (Architect Affidavits)",
        "source": "AICTE APH 2024-25 Annexure 4 Format Check",
        "repo_reference": "backend/config.py lines 135-144; external APH gazette text not committed in repo",
        "mandate": "All building and structural blueprints must bear the active registration seal of an architect certified by Council of Architecture (CA/YYYY/XXXXX).",
        "tolerance": "Regex match",
        "status": "PROVISIONAL"
    }
]

# =============================================================================
# 4. HISTORICAL PARAMETER DISAGREEMENT REGISTER (FOR REVIEW AUDIT)
# =============================================================================
PARAMETER_DISAGREEMENTS_AUDIT = [
    {
        "parameter": "ELA JPEG Quality & Amplification",
        "previous_values": ["90% quality, 10x amplification", "92% quality, 16x amplification"],
        "unified_value": "92% quality, 16x amplification (scale factor 16 on 10.0 base)",
        "source_of_truth": "FORENSICS_CONFIG['ela_jpeg_quality'] & ['ela_scale_factor']"
    },
    {
        "parameter": "Statutory Clearance Threshold",
        "previous_values": ["85 / 100 in compliance_scorer.py", "80 / 100 in dossier & TRD"],
        "unified_value": "80.0 / 100",
        "source_of_truth": "STATUTORY_CONFIG['clearance_threshold']"
    },
    {
        "parameter": "Student-Teacher Ratio (STR)",
        "previous_values": ["1:15 in compliance_scorer.py line 93", "1:20 in dataset_loader & APH Table 7.1"],
        "unified_value": "1:20 for UG Engineering (1:15 for PG Engineering)",
        "source_of_truth": "STATUTORY_CONFIG['student_teacher_ratio_max_ug_eng']"
    },
    {
        "parameter": "Perceptual Hash Duplicate Hamming Threshold",
        "previous_values": ["5 bits in engine.py", "0 bits implied in Preset 2 demo text"],
        "unified_value": "<= 5 bits (0 for identical, 1-4 for recompressed/cropped)",
        "source_of_truth": "FORENSICS_CONFIG['phash_duplicate_hamming_threshold']"
    }
]
