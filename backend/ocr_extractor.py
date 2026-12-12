"""
AICTE CertiShield - Optical Character Recognition (OCR) Field Extractor
------------------------------------------------------------------------
Extracts structured regulatory attributes from rendered document scans:
- valid_until / expiry_date (Fire Safety NOC)
- architect_registration_no (Architect Affidavits & Blueprints)
- covered_built_up_area (Structural Drawing Appraisal)
- land_area_acres (Revenue Mutation Orders)

Uses rapidocr-onnxruntime for local, offline OCR inference on CPU.
"""

import re
import time
from typing import Optional, Dict, Any
from PIL import Image

try:
    from rapidocr_onnxruntime import RapidOCR
    _OCR_ENGINE = RapidOCR()
except Exception:
    _OCR_ENGINE = None

def extract_document_fields_ocr(image_path: str, doc_type: str = "UNKNOWN") -> tuple[Dict[str, Any], float]:
    """
    Performs OCR on the provided document image and extracts structured statutory fields via regex.
    Returns: (extracted_fields_dict, ocr_runtime_sec)
    """
    t_start = time.perf_counter()
    extracted = {
        "valid_until": None,
        "architect_registration_no": None,
        "covered_built_up_area": None,
        "land_area_acres": None,
        "ocr_available": False,
        "raw_text_snippet": ""
    }

    if not _OCR_ENGINE:
        return extracted, 0.0

    try:
        results, _ = _OCR_ENGINE(image_path)
        if not results:
            return extracted, round(time.perf_counter() - t_start, 4)

        extracted["ocr_available"] = True
        full_text = " ".join([r[1] for r in results])
        extracted["raw_text_snippet"] = full_text[:200]

        # 1. Fire Safety NOC: extract validity date
        # Search specifically for validity phrasing: "effect until:", "valid until:", or general dates
        valid_match = re.search(
            r'(?:effect until|valid until|validity status|in effect until)[:\s]*([0-9]{2}[-/][0-9]{2}[-/][0-9]{4}|[0-9]{2}-[A-Za-z]{3}-[0-9]{4})',
            full_text,
            re.IGNORECASE
        )
        if valid_match:
            extracted["valid_until"] = valid_match.group(1).strip()
        else:
            # Fallback: look for all dates and take the latest (typically expiry is after issue)
            all_dates = re.findall(r'([0-9]{2}[-/][0-9]{2}[-/][0-9]{4}|[0-9]{2}-[A-Za-z]{3}-[0-9]{4})', full_text)
            if all_dates:
                extracted["valid_until"] = all_dates[-1].strip()

        # 2. Architect Registration Number (CA/YYYY/XXXXX)
        coa_match = re.search(r'CA/[0-9]{4}/[A-Za-z0-9_]+', full_text)
        if coa_match:
            extracted["architect_registration_no"] = coa_match.group(0).strip()

        # 3. Built-up Area (Total certified built-up area)
        area_match = re.search(
            r'(?:TOTAL PHYSICAL BUILT-UP AREA CERTIFIED|TOTAL BUILT-UP AREA|BUILT-UP AREA)[:\s]*([0-9,]+(?:\.[0-9]+)?)\s*(?:sq\.?\s*m|Square Meters)?',
            full_text,
            re.IGNORECASE
        )
        if not area_match:
            # Check adjacent line after header in results
            for idx, r in enumerate(results[:-1]):
                if "TOTAL" in r[1].upper() and "CERTIFIED" in r[1].upper():
                    next_text = results[idx + 1][1]
                    m_next = re.search(r'([0-9,]+(?:\.[0-9]+)?)\s*(?:sq\.?\s*m)?', next_text)
                    if m_next:
                        area_match = m_next
                        break

        if area_match:
            cleaned_num = area_match.group(1).replace(",", "")
            try:
                extracted["covered_built_up_area"] = float(cleaned_num)
            except ValueError:
                pass

        # 4. Land Area (Acres)
        land_match = re.search(
            r'(?:Total Certified Land Area|Certified Land Area|admeasuring)[:\s]*([0-9]+(?:\.[0-9]+)?)\s*ACRES',
            full_text,
            re.IGNORECASE
        )
        if land_match:
            try:
                extracted["land_area_acres"] = float(land_match.group(1))
            except ValueError:
                pass

    except Exception as e:
        extracted["ocr_error"] = str(e)

    ocr_runtime = round(time.perf_counter() - t_start, 4)
    return extracted, ocr_runtime
