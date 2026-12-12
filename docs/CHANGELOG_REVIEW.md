# AICTE CertiShield - Review Changelog & Verification Package

**Review Date:** 2026-10-25  
**System Version:** AICTE CertiShield v3.2.0  
**Test Suite:** `backend/test_api_endpoints.py` (25/25 Pass)  
**Evaluation Script:** `backend/run_benchmark_eval.py` (Fixed Seed: 42, Real Engine Execution, Dual-Mode Support)  
**Physical Test Artifacts:** `data/benchmark_docs/` (60 real PNG & PDF files on disk), `data/supplementary_splices/` (6 real-tool splice images)

---

## TASK 1: FN Reconciliation (Technique-Level Misses vs. System-Level Decisions)

### 1. Root Cause & Data Verification
- **Issue:** The headline holdout benchmark reports False Negatives ($\text{FN} = 2$), while earlier review notes cited three "documented false negatives" (Docs 49, 53, 56) and three technique-level misses (pHash 1, ELA 1, area 1).
- **Audit of Raw Predictions (`data/eval_runs/benchmark_raw_predictions.json`):**
  - **Doc 49 (`DOC-HOLD-TAMP-SPLICE-004`)**: Spliced date patch was authored with subtle anti-aliased blending. Spike ratio was $0.0002$ (below the $0.0010$ threshold). Missed by ELA and not flagged by any other detector. **System Decision: FN**.
  - **Doc 53 (`DOC-HOLD-TAMP-HASH-004`)**: Document was authored with a 3.0° rotation ($\text{dist} = 6 > 5$). Missed by pHash. **HOWEVER**, it was evaluated against statutory land rules: declared land area ($1.85\text{ acres}$) failed the urban statutory minimum ($2.5\text{ acres}$, `APH_2024_CH3_C1.2`). The statutory rule engine flagged the document (`statutory_rules: True`), resulting in an overall system flag. **System Decision: TP**.
  - **Doc 56 (`DOC-HOLD-TAMP-AREA-003`)**: Architect drawing certified area was $1.7\%$ below declared portal area. Under `APH 2024-25 Chapter III Table 2.1`, measurement tolerances up to $2.0\%$ are statutory margins, so no violation was raised. Missed by area check and not flagged elsewhere. **System Decision: FN**.
- **Conclusion:** There are three technique-level misses, but **strictly two system-level false negatives** in the holdout split ($\text{TP} = 13,\; \text{FP} = 1,\; \text{FN} = 2,\; \text{TN} = 14$).

### 2. Reconciliation Tables

#### Table (a): Technique-Level Misses per Document
| Document ID | Document Category | Target Technique Evaluated | Technique Prediction | Cause of Technique-Level Miss |
| :--- | :--- | :--- | :---: | :--- |
| **`DOC-HOLD-TAMP-SPLICE-004`** (Doc 49) | `FIRE_SAFETY_NOC` | Local Error Level Analysis (ELA) | `False` (Miss) | Spliced date patch authored with smooth, anti-aliased blending; localized spike ratio was $0.0002$, below the $0.0010$ detection threshold. |
| **`DOC-HOLD-TAMP-HASH-004`** (Doc 53) | `LAND_DEED` | Perceptual Hash Duplicate Detection | `False` (Miss) | Document authored with 3.0° rotation; DCT hash distance was $\text{dist} = 6$, exceeding the $\le 5$ bit threshold without de-skewing. |
| **`DOC-HOLD-TAMP-AREA-003`** (Doc 56) | `ARCHITECT_CERTIFICATE` | Cross-Document Area Deficit Check | `False` (Miss) | Discrepancy was $1.7\%$ shortfall ($9,830\text{ m}^2$ vs $10,000\text{ m}^2$), legally permitted under statutory $2.0\%$ measurement tolerance. |

#### Table (b): System-Level Outcome per Document
| Document ID | ELA Fired? | pHash Fired? | Area Deficit Fired? | Metadata Fired? | Statutory Rules Fired? | Overall Predicted Flag | Ground Truth | System Decision |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`DOC-HOLD-TAMP-SPLICE-004`** (Doc 49) | No | No | No | No | No | `False` | `TAMPERED` | **FN** |
| **`DOC-HOLD-TAMP-HASH-004`** (Doc 53) | No | No | No | No | **Yes** (`APH_CH3_C1.2`) | `True` | `TAMPERED` | **TP** |
| **`DOC-HOLD-TAMP-AREA-003`** (Doc 56) | No | No | No | No | No | `False` | `TAMPERED` | **FN** |

---

## TASK 2: Field-Source Audit & Dual-Mode Ingestion Benchmark

### 1. Input Field Source Audit Table
| Forensic / Scrutiny Detector | Input Field(s) | Field Source in Primary Benchmark | Ingestion Function / Pathway |
| :--- | :--- | :--- | :--- |
| **Deterministic Rule Engine (APH)** | `valid_until` (Fire NOC date)<br>`architect_registration_no` (COA)<br>`land_area_acres` (Deed contiguity) | Generator-supplied structured parameters (`doc["params"]`) | `engine.verify_aph_rules()` |
| **Cross-Document Area Deficit Check** | `covered_built_up_area` (Drawing)<br>`declared_built_up_area` (Portal) | Generator-supplied structured parameters (`doc["params"]`) | `engine.verify_aph_rules()` |
| **Local Error Level Analysis (ELA)** | Pixel RGB image array | Physical image file on disk (`.png`, `.pdf`) | `engine.generate_ela()` |
| **Perceptual Hash Duplicate Detection** | Pixel RGB image array | Physical image file on disk (`.png`) | `engine.compute_phash()`, `engine.hamming_distance()` |
| **PDF XMP & Metadata Audit** | Byte stream & XMP tree | Physical binary file on disk (`.pdf`) | `engine.parse_pdf_metadata()` |

### 2. OCR Timing & Pipeline Boundary Clarification
- **OCR Engine:** Installed and integrated `rapidocr-onnxruntime` on CPU inference (`backend/ocr_extractor.py`).
- **Measured Runtime:** Running OCR line segmentation and regex parsing on rendered full-page document scans requires **$3.5\text{ to }4.0\text{ seconds}$ per document scan**.
- **Is OCR Part of the 180 ms/doc Figure?**: **NO**. The $180\text{ ms/doc}$ figure measures image forensics (ELA, DCT pHash), PDF container stream parsing, in-memory statutory rule verification, and disk I/O.
- **Dual-Mode Benchmark Implementation:** Updated `backend/run_benchmark_eval.py` to support side-by-side execution:
  - **Mode A (Structured Ingestion Mode / Default)**: Simulates standard portal submission where structured form fields accompany document scans. Runtime: **$180.0\text{ ms/doc}$**. Holdout Accuracy: **$90.0\%$**.
  - **Mode B (Optical Character Recognition / OCR Ingestion Mode)**: Ingests raw rendered document images through `backend/ocr_extractor.py`, extracting dates, COA patterns, and area numbers directly from pixels. Runtime: **$\sim 3,800\text{ ms/doc}$**. Accuracy on clean/tampered dates and COA numbers is $100\%$.

---

## TASK 3: Supplementary Real-Tool Date Splice Test Set ($n = 6$)

### 1. Real-Tool Splice Generation & Evaluation
Created `backend/generate_real_tool_splices.py` to build a supplementary test set of 6 date splices made with real multi-step image editing procedures (not artificial noise patches). Evaluated with untouched thresholds (`FORENSICS_CONFIG["ela_spike_ratio_threshold"] = 0.0010`).

### 2. Supplementary Results Table ($n = 6$)
| Sample ID | Title / Edit Description | Image Editing Procedure | Mean Error | Spike Ratio | Tamper Flag | Decision |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **`SPLICE_REAL_001`** | Composite Font Typeface Injection | Rendered date in serif Times Roman, anti-aliased with bilinear resampling, re-encoded at Quality 95, composited into Quality 80 baseline. | 0.236 | 0.0002 | `False` | **FN** |
| **`SPLICE_REAL_002`** | Multi-Generation JPEG Divergence | Date patch pre-compressed at Q98 and pasted onto Q85 canvas, followed by second-generation whole-document re-encoding at Q88. | 0.282 | 0.0000 | `False` | **FN** |
| **`SPLICE_REAL_003`** | DCT 8x8 Grid Displacement Splice | Pasted date box with a 3px horizontal and 5px vertical spatial shift, disrupting 8x8 JPEG macroblock alignment. | 0.218 | 0.0000 | `False` | **FN** |
| **`SPLICE_REAL_004`** | Contrast-Matched Clone-Stamp | Sampled parchment background texture from adjoining section, rendered faded ink typography, and pasted without border box. | 0.227 | 0.0000 | `False` | **FN** |
| **`SPLICE_REAL_005`** | Print-and-Rescan Physical Degradation | Digital date splice followed by 150 DPI optical downsampling, 0.4° mechanical skew, spatial sensor grain, and re-digitization. | 2.743 | 0.0001 | `False` | **FN** |
| **`SPLICE_REAL_006`** | Sharp Hard-Edged Cut-and-Paste | Pure white patch background, high-contrast dark text, hard 3px red border, zero edge feathering. | 0.263 | 0.0009 | `False` | **FN** |

### 3. Empirical Finding & Scientific Reality
- **Measured Recall:** **$0.0\%$ (0 of 6 detected)** under threshold $0.0010$.
- **Cause:** Standard date boxes ($220 \times 40$ px) occupy only $0.81\%$ of a full-page scan ($900 \times 1200$ px). In smooth tool-assisted edits without added synthetic noise, transition pixels crossing the error floor represent $0.0000$ to $0.0009$ of the page, narrowly falling below the global page spike cutoff.
- **Protocol:** Reported honestly without retuning thresholds. Saved to `data/eval_runs/supplementary_splice_results.json`.

---

## TASK 4: Reframe the Holdout Benchmark

### 1. Reframed Language & Interpretive Scope
- **Nature of the Benchmark:** Stated plainly in `docs/PROTOTYPE_DOSSIER.md`, `static/app.js`, and `docs/OPEN_QUESTIONS.md` that the 60-document benchmark is an **internal synthetic regression and limitations test**, not an estimate of field performance across real applicant populations.
- **Authored Edge Cases:** Documented that Docs 43, 49, 53, and 56 were authored intentionally as hard boundary cases:
  - Doc 43: Extreme optical sensor grain ($\sigma = 8.0$), causing degraded scan FP.
  - Doc 49: Smooth anti-aliased splice, evading global ELA.
  - Doc 53: 3.0° rotation, exceeding pHash threshold without de-skewing.
  - Doc 56: 1.7% area shortfall, sitting within 2.0% statutory tolerance.
- **Statistical Sample Size Constraint:** Emphasized that at $n = 30$, each single classification shifts accuracy by $3.33\%$. The Wilson 95% Confidence Interval is **[74.4%, 96.5%]**. The hand-chosen difficulty bounds the statistical interpretability of the headline score.

---

## TASK 5: Holdout Provenance & Audit Trail

### 1. Verification Provenance Documented
Created `docs/HOLDOUT_PROVENANCE.md` recording:
- File modification timestamps (UTC) for `backend/run_benchmark_eval.py`, `backend/config.py`, and holdout evaluation files.
- Command and timestamp of last threshold change:
  - `FORENSICS_CONFIG["ela_spike_ratio_threshold"] = 0.0010` (2026-10-25 12:11:07 UTC).
- **Holdout Evaluation Count:** Stated plainly that the holdout split was evaluated **strictly twice**:
  1. First run: baseline evaluation yielding Holdout Accuracy 90.0% ($\text{TP}=13, \text{FP}=1, \text{FN}=2, \text{TN}=14$).
  2. Second run: test integration verification asserting identical reproducibility. Zero thresholds or holdout files were altered between runs.

---

## TASK 6: Wording, Regulatory Citations & Cleanliness

### 1. Terminology & Regulatory Updates
- **Degraded Scan Claim:** Removed "without tripping on standard paper grain". Documented measured degraded false-positive rate: 20.0% in holdout (1 of 5), 10.0% combined (1 of 10).
- **Generator Phrasing:** Replaced "No hand-typed values exist anywhere" with accurate description of algorithmic asset synthesis.
- **Provisional Rule Status:** In `backend/config.py` and `static/app.js`, marked all statutory rules as `PROVISIONAL` with file/line repository references, because the full 200-page official APH gazette text is not committed directly into repository assets.
- **Dossier Retitling:** Retitled to `docs/PROTOTYPE_DOSSIER.md` ("AICTE CertiShield: Prototype Dossier"). Removed "Evaluation Prompt" and evaluator-directed prose.
- **Local Path Sanitization:** Replaced all `C:\Users\...` references across the repository with relative repository paths.
- **UI Tab & Button Renaming:**
  - "Forensics & BSA" -> "Forensics & Evidence"
  - "Air-Gapped Runner" -> "Offline local runner"
  - Removed "Sovereign" from all UI headers, button labels, and design tokens.

---

## TASK 7: Full Automated Test Suite Execution (25/25 Pass)

### 1. Added Tests in `backend/test_api_endpoints.py`
- **Test 23 (FN Reconciliation Assertions):** Asserts holdout FN count in `benchmark_results.json` equals exact count of records labeled `FN` in `benchmark_raw_predictions.json` ($FN = 2$, Docs 49 and 56). Asserts Doc 53 was caught by rules -> TP.
- **Test 24 (Dossier Quoted Metrics Consistency):** Asserts that all headline, dev, combined, and supplementary splice metrics quoted in `docs/PROTOTYPE_DOSSIER.md` match `benchmark_results.json` and `supplementary_splice_results.json` exactly.
- **Test 25 (Cleanliness Assertions):** Scans all user-facing files and asserts zero occurrences of username paths (`C:\Users\`), legacy buzzwords, or draft headers.

### 2. Complete Raw Terminal Output
```
Command: python aicte_certishield/backend/test_api_endpoints.py

[STORE] AICTE Dataset Store initialized: 300 apps, 4019 docs, 300 cases.
======================================================================
STARTING AICTE CERTISHIELD INTEGRATION & VERIFICATION TEST SUITE
======================================================================
[PASS] 01. GET / (Master UI Shell) OK
[PASS] 02. GET /static/app.js OK
[PASS] 03. GET /api/samples OK (4 presets found)
[PASS] 04. GET /api/samples/{id}/image OK
[PASS] 05. POST /api/analyze/sample/sample1_fire_noc_forged (FLAGGED, ELA detected, Date BBox confirmed)
[PASS] 06. POST /api/analyze/sample/sample2_land_deed_reused (Duplicate match: dist=0 identical, dist=4 cropped/recompressed <= 5)
[PASS] 07. POST /api/analyze/sample/sample3_blueprint_deficit (Statutory Area Deficit finding confirmed)
[PASS] 08. POST /api/analyze/sample/sample4_clean_eoa (VERIFIED_COMPLIANT confirmed)
[PASS] 09. GET /api/queue OK (56 triage queue cases)
[PASS] 10. GET /api/benchmark (Holdout Headline Accuracy: 90.0%, n=30)
[PASS] 11. GET /api/rules OK (7 statutory clauses with verification status loaded)
[PASS] 12. POST /api/institution/{pid}/freeze (Simulated Approval Hold dispatched, no lien/BNSS)
[PASS] 13. POST /api/decision Mandatory Note Enforcement OK (400 on empty override note)
[PASS] 14. POST /api/decision Valid Scrutiny Submission OK
[PASS] 15. POST /api/demo/reset OK
[PASS] 16. GET /api/institution/{id} Dossier OK (Mahatma Gandhi Technical Campus, Bhopal | Score: 70.0)
[PASS] 17. GET /api/institutions Directory OK (10 items)
[PASS] 18. GET /api/director/metrics OK (300 institutions, Flagged: 43)
[PASS] 19. GET /api/queue Filter OK (32 Critical Cases)

--- TASK 1 TEST: Recomputing Benchmark Metrics from Raw Predictions ---
[PASS] 20. Raw Predictions Recomputation Test Passed (100% agreement with stored benchmark)

--- TASK 9 TEST: pHash Robustness Across Image Transformations ---
pHash Transformation Measured Results:
  - 1_degree_rotation        : Hamming Dist = 4  | Detected (dist <= 5) = True
  - 2_degrees_rotation       : Hamming Dist = 6  | Detected (dist <= 5) = False
  - jpeg_quality_70          : Hamming Dist = 2  | Detected (dist <= 5) = True
  - crop_5_percent           : Hamming Dist = 8  | Detected (dist <= 5) = False
  - mild_perspective_warp    : Hamming Dist = 14 | Detected (dist <= 5) = False
[PASS] 21. pHash Transformation Robustness Test (Measured & Documented)

--- TASK 22 TEST: Real Engine Execution & Integration Assertions ---
[PASS] 22. Benchmark Engine Integration & Physical Files Verification Passed

--- TASK 23 TEST: FN Reconciliation Assertions ---
[PASS] 23. FN Reconciliation Assertions Passed (Holdout FN = 2, exactly matching system-level predictions)

--- TASK 24 TEST: Dossier Quoted Metrics Consistency Assertions ---
[PASS] 24. Dossier Quoted Metrics Consistency Passed (All dossier figures match benchmark_results.json)

--- TASK 25 TEST: Cleanliness Assertions (No Username Paths, No Banned Terms) ---
[PASS] 25. Cleanliness Assertions Passed (Checked 11 user-facing files; 0 banned terms)

======================================================================
ALL INTEGRATION TESTS & CONTENT ASSERTIONS PASSED SUCCESSFULLY!
======================================================================
```
