import os
import io
import re
import json
import base64
import hashlib
from datetime import datetime
from PIL import Image, ImageChops, ImageEnhance, ImageDraw, ImageFont
import numpy as np

try:
    from backend.config import FORENSICS_CONFIG
except ImportError:
    from config import FORENSICS_CONFIG

try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        fitz = None

class DocumentForensicsEngine:
    """
    Core forensic analysis engine for AICTE CertiShield.
    Implements:
    - Error Level Analysis (ELA) for JPEG/PDF pixel compression divergence
    - PDF Metadata & XMP Header Tampering parser
    - Perceptual Image Hashing (pHash) for cross-college duplicate detection
    - Deterministic APH 2024-25 statutory rule verification
    """

    def __init__(self):
        self.academic_cycle_end = datetime(2025, 6, 30)
        self.registered_hashes = {
            "INST_MOCK_9901": "e4f88102a39c0182", # Mock existing registered land deed
        }

    def generate_ela(self, image: Image.Image, quality: int = None, scale: int = None) -> tuple[Image.Image, float, dict]:
        """
        Computes Error Level Analysis (ELA).
        Re-compresses the image at a known quality and amplifies pixel differences.
        Returns: (ELA_PIL_Image, mean_error, anomaly_metadata)
        """
        quality = quality if quality is not None else FORENSICS_CONFIG["ela_jpeg_quality"]
        scale = scale if scale is not None else FORENSICS_CONFIG["ela_scale_factor"]
        orig = image.convert('RGB')
        
        # Save to buffer at fixed quality
        buf = io.BytesIO()
        orig.save(buf, 'JPEG', quality=quality)
        buf.seek(0)
        resaved = Image.open(buf)
        
        # Calculate pixel-wise absolute difference
        diff = ImageChops.difference(orig, resaved)
        
        # Determine maximum difference and amplify
        extrema = diff.getextrema()
        max_diff = max([ex[1] for ex in extrema]) or 1
        scale_factor = 255.0 / max_diff * (scale / 10.0)
        ela_img = ImageEnhance.Brightness(diff).enhance(scale_factor)
        
        # Convert to numpy to compute regional statistical anomalies
        diff_arr = np.array(diff, dtype=np.float32)
        mean_err = float(np.mean(diff_arr))
        std_err = float(np.std(diff_arr))
        
        # Detect localized high-error clusters (quantization spikes)
        threshold = max(FORENSICS_CONFIG["ela_mean_error_tamper_threshold"], mean_err + 3.0 * std_err)
        spike_mask = diff_arr > threshold
        spike_ratio = float(np.sum(spike_mask) / diff_arr.size)
        
        is_tampered = bool(
            (spike_ratio > FORENSICS_CONFIG["ela_spike_ratio_threshold"] and mean_err > FORENSICS_CONFIG["ela_spike_mean_error_min"])
            or bool(mean_err > FORENSICS_CONFIG["ela_mean_error_tamper_threshold"])
        )
        
        anomaly = {
            "mean_error": round(mean_err, 3),
            "std_deviation": round(std_err, 3),
            "quantization_spikes": bool(spike_ratio > FORENSICS_CONFIG["ela_spike_ratio_threshold"]),
            "spike_ratio": round(spike_ratio, 4),
            "tamper_detected": is_tampered
        }
        
        return ela_img, mean_err, anomaly

    def parse_pdf_metadata(self, file_bytes: bytes) -> dict:
        """
        Inspects PDF XMP trees, producer tags, and creation vs modification dates.
        """
        result = {
            "is_pdf": False,
            "page_count": 1,
            "producer": "Unknown",
            "creator": "Unknown",
            "creation_date": None,
            "mod_date": None,
            "tamper_software_detected": False,
            "software_name": "None",
            "metadata_inconsistency": False,
            "warnings": []
        }
        
        if not fitz:
            result["warnings"].append("PyMuPDF not installed, skipping advanced PDF stream scan.")
            return result
            
        try:
            doc = fitz.open(stream=file_bytes, filetype="pdf")
            result["is_pdf"] = True
            result["page_count"] = len(doc)
            meta = doc.metadata or {}
            
            result["producer"] = meta.get("producer", "Not Specified")
            result["creator"] = meta.get("creator", "Not Specified")
            result["creation_date"] = meta.get("creationDate")
            result["mod_date"] = meta.get("modDate")
            
            # Check for suspicious editing software
            suspicious_tools = [
                "photoshop", "canva", "gimp", "ilovepdf", "pdfescape", 
                "inkscape", "paint.net", "coreldraw", "illustrator", "smallpdf"
            ]
            
            combined_meta = f"{result['producer']} {result['creator']}".lower()
            for tool in suspicious_tools:
                if tool in combined_meta:
                    result["tamper_software_detected"] = True
                    result["software_name"] = tool.capitalize()
                    result["warnings"].append(
                        f"Document was exported or modified via unauthorized editing software: {tool.capitalize()}"
                    )
                    break
                    
            # Check modification date mismatch
            if result["creation_date"] and result["mod_date"]:
                if result["creation_date"] != result["mod_date"]:
                    result["metadata_inconsistency"] = True
                    result["warnings"].append("Modification timestamp diverges from initial generation timestamp.")
                    
            doc.close()
        except Exception as e:
            result["warnings"].append(f"PDF stream parsing notice: {str(e)}")
            
        return result

    def compute_phash(self, image: Image.Image) -> str:
        """
        Computes 64-bit DCT perceptual hash for document duplicate detection.
        """
        img = image.convert('L').resize((32, 32), Image.Resampling.LANCZOS)
        pixels = np.array(img, dtype=np.float32)
        
        # Compute simplified 2D Discrete Cosine Transform (DCT)
        # Using numpy cosine transform approximation
        N = 32
        dct = np.zeros((N, N), dtype=np.float32)
        for u in range(8):
            for v in range(8):
                sum_val = 0.0
                for x in range(N):
                    for y in range(N):
                        sum_val += pixels[x, y] * np.cos((2 * x + 1) * u * np.pi / (2 * N)) * np.cos((2 * y + 1) * v * np.pi / (2 * N))
                dct[u, v] = sum_val
                
        # Top 8x8 low-frequency block (excluding DC component at [0,0])
        low_freq = dct[:8, :8].flatten()[1:]
        median_val = np.median(low_freq)
        
        # 64-bit binary hash
        bits = "".join(['1' if val > median_val else '0' for val in dct[:8, :8].flatten()])
        hex_hash = f"{int(bits, 2):016x}"
        return hex_hash

    def hamming_distance(self, h1: str, h2: str) -> int:
        """Calculates bitwise Hamming distance between two hex hashes."""
        try:
            n1 = int(h1, 16)
            n2 = int(h2, 16)
            return bin(n1 ^ n2).count('1')
        except ValueError:
            return 64

    def verify_aph_rules(self, doc_type: str, extracted: dict, form_data: dict) -> list[dict]:
        """
        Evaluates extracted document parameters against AICTE Approval Process Handbook (APH 2024-25).
        Returns a list of statutory violations / verification items.
        """
        violations = []
        
        # Rule 1: Fire Safety NOC Validity (APH Chapter II Clause 4.3(b))
        if doc_type in ["FIRE_SAFETY_NOC", "FIRE_NOC"]:
            expiry_str = extracted.get("valid_until") or extracted.get("expiry_date")
            tampered_fields = extracted.get("tampered_fields", [])
            
            # If the expiry date was explicitly tampered or flagged
            if "valid_until" in tampered_fields:
                violations.append({
                    "code": "APH_2024_CH2_C4.3B_TAMPER",
                    "clause": "APH 2024-25 Chapter II, Clause 4.3(b)",
                    "severity": "CRITICAL",
                    "title": "Altered Expiry Date (Forensic Tampering Confirmed)",
                    "message": f"Fire Safety Certificate date was digitally modified to '{expiry_str}'. Original baseline expired on 15-Mar-2023. Violates mandatory valid coverage for complete 2024-25 session.",
                    "remedy": "Submit genuine, renewed NOC with verifiable seal from Municipal Fire Department."
                })
            elif expiry_str:
                try:
                    expiry_date = None
                    for fmt in ["%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%d-%b-%Y", "%d %b %Y"]:
                        try:
                            expiry_date = datetime.strptime(expiry_str.strip(), fmt)
                            break
                        except ValueError:
                            continue
                        
                    if expiry_date and expiry_date < self.academic_cycle_end:
                        violations.append({
                            "code": "APH_2024_CH2_C4.3B",
                            "clause": "APH 2024-25 Chapter II, Clause 4.3(b)",
                            "severity": "CRITICAL",
                            "title": "Fire NOC Expired for Active Academic Session",
                            "message": f"Fire Safety Certificate expires on {expiry_date.strftime('%d-%b-%Y')}. APH mandates validity throughout the complete academic session ending 30-Jun-2025.",
                            "remedy": "Submit renewed NOC or bank-verified interim extension letter from Municipal Fire Department."
                        })
                except Exception:
                    pass

        # Rule 2: Built-up Area Cadre Ratio & Area Deficit (APH Chapter III / Annexure 4 Table 2.1)
        if doc_type in ["ARCHITECT_CERTIFICATE", "BUILDING_PLAN", "STABILITY_CERT"]:
            doc_area = extracted.get("covered_built_up_area") or extracted.get("total_built_up_area")
            form_area = form_data.get("declared_built_up_area")
            
            if doc_area and form_area:
                try:
                    doc_area = float(doc_area)
                    form_area = float(form_area)
                    deficit = form_area - doc_area
                    tolerance = 0.02 * form_area # 2% measurement tolerance
                    
                    if deficit > tolerance:
                        violations.append({
                            "code": "APH_2024_CH3_T2.1",
                            "clause": "APH 2024-25 Chapter III & Annexure 4, Table 2.1",
                            "severity": "HIGH",
                            "title": "Built-up Area Discrepancy (Physical Deficit)",
                            "message": f"Certified built-up area in architect drawing ({doc_area:,.1f} sq.m) is lower than web-form declared area ({form_area:,.1f} sq.m). Shortfall: {deficit:,.1f} sq.m.",
                            "remedy": "Revise sanctioned student intake division or submit certified completion certificate for missing wings."
                        })
                except (ValueError, TypeError):
                    pass

            # Rule 2b: Council of Architecture (COA) Registration Check
            coa_reg = extracted.get("architect_registration_no")
            if coa_reg:
                coa_pattern = r"^CA/\d{4}/\d{4,6}$"
                if not re.match(coa_pattern, coa_reg.strip()):
                    violations.append({
                        "code": "APH_2024_ANNEX4_COA",
                        "clause": "APH 2024-25 Annexure 4 (Architect Affidavits)",
                        "severity": "HIGH",
                        "title": "Invalid Council of Architecture (COA) Registration",
                        "message": f"Architect registration '{coa_reg}' does not conform to Council of Architecture statutory format (CA/YYYY/XXXXX).",
                        "remedy": "Submit structural certificate endorsed by a licensed, active COA registered architect."
                    })

        # Rule 3: Contiguous Land Allotment Check (APH Chapter III Clause 1.2)
        if doc_type in ["LAND_DEED", "LAND_CONVERSION", "REVENUE_RECORD"]:
            land_acres = extracted.get("land_area_acres")
            location_type = form_data.get("location_type", "URBAN").upper() # URBAN, RURAL, MEGA
            
            mandated_min = {
                "MEGA": 1.5,
                "URBAN": 2.5,
                "RURAL": 5.0
            }.get(location_type, 2.5)
            
            if land_acres:
                try:
                    land_acres = float(land_acres)
                    if land_acres < mandated_min:
                        violations.append({
                            "code": "APH_2024_CH3_C1.2",
                            "clause": "APH 2024-25 Chapter III, Clause 1.2 (Land Norms)",
                            "severity": "CRITICAL",
                            "title": "Sub-Mandatory Contiguous Land Area",
                            "message": f"Allotted land area ({land_acres} acres) is less than statutory minimum for {location_type} region ({mandated_min} acres).",
                            "remedy": "Procure adjoining land parcels and submit single contiguous revenue mutation certificate."
                        })
                except (ValueError, TypeError):
                    pass
                    
        return violations

    def compute_integrity_score(self, ela_anomaly: dict, pdf_meta: dict, violations: list[dict], is_duplicate: bool) -> tuple[float, str]:
        """
        Calculates composite Document Integrity Score (0 to 100).
        """
        score = 100.0
        
        # ELA Tampering Penalty
        if ela_anomaly.get("tamper_detected"):
            score -= 35.0
        elif ela_anomaly.get("mean_error", 0) > 12.0:
            score -= 15.0
            
        # PDF Software Tampering Penalty
        if pdf_meta.get("tamper_software_detected"):
            score -= 30.0
            
        if pdf_meta.get("metadata_inconsistency"):
            score -= 10.0
            
        # Duplicate Land Deed Penalty
        if is_duplicate:
            score -= 50.0
            
        # Regulatory Violation Penalties
        for v in violations:
            if v["severity"] == "CRITICAL":
                score -= 25.0
            elif v["severity"] == "HIGH":
                score -= 15.0
            elif v["severity"] == "MEDIUM":
                score -= 10.0
                
        final_score = max(5.0, min(100.0, score))
        
        if final_score >= 85.0:
            status = "VERIFIED_COMPLIANT"
        elif final_score >= 60.0:
            status = "NEEDS_MANUAL_SCRUTINY"
        else:
            status = "FLAGGED"
            
        return round(final_score, 1), status
