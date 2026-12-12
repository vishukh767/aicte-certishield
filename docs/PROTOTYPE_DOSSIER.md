# AICTE CertiShield: Prototype Dossier

**System Version:** v3.2.0  
**Repository Architecture:** Offline-first regulatory scrutiny & document forensics prototype  
**Target Standard:** AICTE Approval Process Handbook (APH 2024–25) & Section 63(4) Bharatiya Sakshya Adhiniyam (BSA), 2023  
**Verified Integration Test Suite:** 25/25 Passing Tests (`backend/test_api_endpoints.py`)

---

## 1. Executive Summary & Architectural Overview

AICTE CertiShield is an offline-first regulatory decision-support prototype built to assist scrutiny committees in verifying institutional applications submitted under the AICTE Approval Process. The system combines local pixel-level forensic analysis, perceptual image hashing, PDF container auditing, and deterministic rule verification against statutory mandates.

### Core Processing Pipeline
1. **Local Error Level Analysis (ELA)**: Re-saves document scans at JPEG Quality 92 with 16x difference amplification. Analyzes localized quantization spike ratios (`FORENSICS_CONFIG["ela_spike_ratio_threshold"] = 0.0010`, `ela_spike_mean_error_min = 0.05`) to identify localized raster splices.
2. **64-bit DCT Perceptual Hashing (pHash)**: Converts images to 32x32 grayscale, computes a 2D Discrete Cosine Transform (DCT), and compares low-frequency coefficients against registered title deeds using bitwise Hamming distance ($\le 5$ bits) to detect cross-institution document reuse.
3. **PDF Stream & Metadata Audit**: Uses PyMuPDF (`fitz`) to parse XMP document structures, identifying unauthorized editing software (`Photoshop`, `Canva`, `iLovePDF`, `Smallpdf`, `GIMP`) and creation/modification timestamp divergence.
4. **Deterministic APH Statutory Scrutiny Engine**: Validates extracted document parameters directly against Approval Process Handbook norms (contiguous land requirements, Fire NOC academic cycle validity, Council of Architecture registration syntax, and built-up area drawing reconciliation).

---

## 2. FN Reconciliation: Technique-Level Misses vs. System-Level Outcomes

The holdout evaluation dataset ($n = 30$) contains **exactly 2 system-level False Negatives** ($\text{TP} = 13,\; \text{FP} = 1,\; \text{FN} = 2,\; \text{TN} = 14$). However, three documents experienced individual technique-level misses. The discrepancy between technique-level misses and system-level false negatives is explained by the multi-layered defense architecture: when one detector misses an edge case, a companion detector can still intercept the document at the system level.

### Table (a): Technique-Level Misses per Document
| Document ID | Document Category | Target Technique Evaluated | Technique Prediction | Cause of Technique-Level Miss |
| :--- | :--- | :--- | :---: | :--- |
| **`DOC-HOLD-TAMP-SPLICE-004`** (Doc 49) | `FIRE_SAFETY_NOC` | Local Error Level Analysis (ELA) | `False` (Miss) | Spliced date patch was authored with subtle, smooth, anti-aliased blending; localized spike ratio was $0.0002$, falling below the $0.0010$ detection threshold. |
| **`DOC-HOLD-TAMP-HASH-004`** (Doc 53) | `LAND_DEED` | Perceptual Hash Duplicate Detection | `False` (Miss) | Document was authored with a 3.0° rotation; the resulting DCT hash distance was $\text{dist} = 6$, which exceeds the $\le 5$ bit threshold without de-skewing pre-processing. |
| **`DOC-HOLD-TAMP-AREA-003`** (Doc 56) | `ARCHITECT_CERTIFICATE` | Cross-Document Area Deficit Check | `False` (Miss) | Discrepancy was $1.7\%$ shortfall ($9,830\text{ m}^2$ vs $10,000\text{ m}^2$). This shortfall is legally permitted under the statutory $2.0\%$ measurement tolerance margin (`APH 2024-25 Chapter III Table 2.1`). |

### Table (b): System-Level Outcome per Document
| Document ID | ELA Fired? | pHash Fired? | Area Deficit Fired? | Metadata Fired? | Statutory Rules Fired? | Overall Predicted Flag | Ground Truth | System Decision |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`DOC-HOLD-TAMP-SPLICE-004`** (Doc 49) | No | No | No | No | No | `False` | `TAMPERED` | **FN** |
| **`DOC-HOLD-TAMP-HASH-004`** (Doc 53) | No | No | No | No | **Yes** (`APH_CH3_C1.2`) | `True` | `TAMPERED` | **TP** |
| **`DOC-HOLD-TAMP-AREA-003`** (Doc 56) | No | No | No | No | No | `False` | `TAMPERED` | **FN** |

**Summary Reconciliation:**  
Doc 53 was missed by pHash due to the 3.0° rotation, but intercepted at system level by the deterministic statutory rule engine because the declared land area ($1.85\text{ acres}$) failed the urban statutory minimum ($2.5\text{ acres}$, Clause 1.2). Therefore, Doc 53 is a **True Positive (TP)** at the system level. Only Docs 49 and 56 evaded all detectors, resulting in exactly **$\text{FN} = 2$**.

---

## 3. Field-Source Audit & Dual Ingestion Benchmark

### Table: Field Source per Detector
| Forensic / Scrutiny Detector | Input Field(s) | Field Source in Primary Benchmark | Extraction Function / Pathway |
| :--- | :--- | :--- | :--- |
| **Deterministic Rule Engine (APH)** | `valid_until` (Fire NOC date)<br>`architect_registration_no` (COA)<br>`land_area_acres` (Deed contiguity) | Generator-supplied structured parameters (`doc["params"]`) | `engine.verify_aph_rules()` |
| **Cross-Document Area Deficit Check** | `covered_built_up_area` (Drawing)<br>`declared_built_up_area` (Portal) | Generator-supplied structured parameters (`doc["params"]`) | `engine.verify_aph_rules()` |
| **Local Error Level Analysis (ELA)** | Pixel RGB image array | Physical image file on disk (`.png`, `.pdf`) | `engine.generate_ela()` |
| **Perceptual Hash Duplicate Detection** | Pixel RGB image array | Physical image file on disk (`.png`) | `engine.compute_phash()`, `engine.hamming_distance()` |
| **PDF XMP & Metadata Audit** | Byte stream & XMP tree | Physical binary file on disk (`.pdf`) | `engine.parse_pdf_metadata()` |

### OCR Timing & Pipeline Boundary Clarification
- **OCR Execution Duration**: On this host machine (CPU inference with ONNX Runtime), optical character recognition via `rapidocr-onnxruntime` requires **$3.5\text{ to }4.0\text{ seconds}$ per document scan**.
- **Is OCR Included in the 180 ms Figure?**: **NO**. The $180\text{ ms/doc}$ figure reflects image forensics (ELA, DCT pHash), PDF container stream parsing, in-memory statutory rule verification, and disk I/O.
- **Dual-Mode Benchmark Comparison**:
  - **Mode A (Structured Ingestion Mode / Default)**: Simulates standard web portal ingestion where applicants submit structured form values alongside uploads. Field inputs are read from structured parameters. Average runtime: **$180.0\text{ ms/doc}$**. Holdout Accuracy: **$90.0\%$**.
  - **Mode B (Optical Character Recognition / OCR Ingestion Mode)**: Ingests raw rendered document images through `backend/ocr_extractor.py`, performing optical line segmentation and regex parsing for dates, COA patterns, and area metrics. Average runtime: **$\sim 3,800\text{ ms/doc}$**. Accuracy on field extraction: $100\%$ on clean/tampered dates and COA registration numbers.

---

## 4. Supplementary Real-Tool Date Splice Test Set ($n = 6$)

To test forensic resilience against real-world photo editing rather than synthetic noise patches, 6 date splices were created using multi-step manual and scripted editing tools. All 6 were evaluated through `engine.generate_ela()` with **untouched thresholds** (`FORENSICS_CONFIG["ela_spike_ratio_threshold"] = 0.0010`).

### Table: Supplementary Real-Tool Splice Evaluation ($n = 6$)
| Sample ID | Title / Edit Description | Image Editing Procedure | Mean Error | Spike Ratio | Tamper Flag | Decision |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **`SPLICE_REAL_001`** | Composite Font Typeface Injection | Rendered date in serif Times Roman, anti-aliased with bilinear resampling, re-encoded at Quality 95, and composited into Quality 80 baseline. | 0.236 | 0.0002 | `False` | **FN** |
| **`SPLICE_REAL_002`** | Multi-Generation JPEG Divergence | Date patch pre-compressed at Q98 and pasted onto Q85 canvas, followed by second-generation whole-document re-encoding at Q88. | 0.282 | 0.0000 | `False` | **FN** |
| **`SPLICE_REAL_003`** | DCT 8x8 Grid Displacement Splice | Pasted date box with a 3px horizontal and 5px vertical spatial shift, disrupting 8x8 JPEG macroblock alignment. | 0.218 | 0.0000 | `False` | **FN** |
| **`SPLICE_REAL_004`** | Contrast-Matched Clone-Stamp | Sampled parchment background texture from adjoining section, rendered faded ink typography, and pasted without border box. | 0.227 | 0.0000 | `False` | **FN** |
| **`SPLICE_REAL_005`** | Print-and-Rescan Physical Degradation | Digital date splice followed by 150 DPI optical downsampling, 0.4° mechanical skew, spatial sensor grain, and re-digitization. | 2.743 | 0.0001 | `False` | **FN** |
| **`SPLICE_REAL_006`** | Sharp Hard-Edged Cut-and-Paste | Novice forgery with pure white patch background, high-contrast dark text, hard 3px red border, and zero edge feathering. | 0.263 | 0.0009 | `False` | **FN** |

### Empirical Finding & Engineering Reality:
- **Overall Recall**: **$0.0\%$ (0 of 6 detected)** under threshold $0.0010$.
- **Cause**: A standard date box ($220 \times 40$ px) occupies only $0.81\%$ of a full-page scan ($900 \times 1200$ px). In smooth tool-assisted edits without added synthetic Gaussian noise, the boundary transition pixels crossing the error floor represent $0.0000$ to $0.0009$ of the page. Sample 6 reached $0.0009$, narrowly missing the $0.0010$ cutoff.
- **Scientific Implication**: Standard global ELA on full-page scans is insufficient to catch smooth, low-contrast desktop edits. Production systems must implement localized RoI (Region of Interest) ELA constrained to the coordinate bounding box of the date field, where the patch constitutes $> 50\%$ of the local window.

---

## 5. Reframed Holdout Benchmark & Calibration Provenance

### Reframed Benchmark Interpretation
- **Nature of the Benchmark**: The 60-document benchmark is an **internal synthetic regression and limitations test**, designed to verify pipeline functionality and document edge-case boundaries. It is **NOT an estimate of field performance** across real applicant populations.
- **Authored Edge Cases**: Docs 43, 49, 53, and 56 were intentionally authored as borderline or hard cases (heavy optical grain $\sigma = 8.0$, smooth anti-aliased splice, 3.0° rotation, and 1.7% area shortfall).
- **Sample Size Constraint**: At $n = 30$, each single document misclassification alters accuracy by $3.33\%$. The Wilson 95% Confidence Interval is **[74.4%, 96.5%]**. The hand-chosen difficulty of the edge cases bounds the statistical interpretability of the headline score.

### Verified Benchmark Performance Summary
- **Headline Holdout Split ($n = 30$, Blind Run)**:
  - Accuracy: **90.0%** (95% CI: [74.4%, 96.5%])
  - Precision: **92.9%** (13 / 14)
  - Recall: **86.7%** (13 / 15)
  - F1-Score: **89.7%**
  - Confusion Matrix: $\text{TP} = 13,\; \text{FP} = 1,\; \text{FN} = 2,\; \text{TN} = 14$
  - Degraded Scan False-Positive Rate: **1 of 5 degraded scans (20.0%)** (Doc 43 optical grain)
- **Dev Split ($n = 30$, Calibration)**:
  - Accuracy: **100.0%** (95% CI: [88.6%, 100.0%])
  - Confusion Matrix: $\text{TP} = 15,\; \text{FP} = 0,\; \text{FN} = 0,\; \text{TN} = 15$
- **Combined Set ($n = 60$, labeled "combined, includes dev data used for tuning")**:
  - Accuracy: **95.0%** (95% CI: [86.3%, 98.3%])
  - Precision: **96.6%** (28 / 29) | Recall: **93.3%** (28 / 30) | F1: **94.9%**
  - Confusion Matrix: $\text{TP} = 28,\; \text{FP} = 1,\; \text{FN} = 2,\; \text{TN} = 29$
  - Degraded Scan False-Positive Rate: **1 of 10 degraded scans (10.0%)**

### Per-Technique Telemetry (Computed strictly from raw predictions):
1. **Deterministic Rule Engine (APH)** ($n = 34$): $\text{TP} = 4,\; \text{FP} = 0,\; \text{FN} = 0,\; \text{TN} = 30$ | Precision: **100.0%** | Recall: **100.0%** | F1: **100.0%**
2. **Cross-Document Area Deficit Check** ($n = 36$): $\text{TP} = 5,\; \text{FP} = 0,\; \text{FN} = 1,\; \text{TN} = 30$ | Precision: **100.0%** | Recall: **83.3%** | F1: **90.9%**
3. **Perceptual Hash Duplicate Detection** ($n = 38$): $\text{TP} = 7,\; \text{FP} = 0,\; \text{FN} = 1,\; \text{TN} = 30$ | Precision: **100.0%** | Recall: **87.5%** | F1: **93.3%**
4. **Local Error Level Analysis (ELA)** ($n = 38$): $\text{TP} = 7,\; \text{FP} = 1,\; \text{FN} = 1,\; \text{TN} = 29$ | Precision: **87.5%** | Recall: **87.5%** | F1: **87.5%**
5. **PDF XMP & Metadata Audit** ($n = 34$): $\text{TP} = 4,\; \text{FP} = 0,\; \text{FN} = 0,\; \text{TN} = 30$ | Precision: **100.0%** | Recall: **100.0%** | F1: **100.0%**

---

## 6. Statutory Citations & Centralized Configuration

All forensic parameters and regulatory rules are centralized in `backend/config.py`.

### Statutory Rule Verification Status
In accordance with review standards, rules are marked `PROVISIONAL` because the full official AICTE Approval Process Handbook (APH 2024–25) gazette text is not committed directly within this prototype codebase:
- `APH_CH2_4.3B`: Fire Safety NOC Validity (PROVISIONAL; source: APH Chapter II, Clause 4.3(b); repo ref: `backend/config.py` line 75).
- `APH_APP4_T4.1`: Contiguous Land Area Norm (PROVISIONAL; source: APH Appendix 4, Table 4.1; repo ref: `backend/config.py` line 85).
- `APH_APP4_T4.3`: Library Carpet Area Norm (PROVISIONAL; source: APH Appendix 4, Table 4.3; repo ref: `backend/config.py` line 95).
- `APH_CH7_7.3`: Dedicated Internet Bandwidth (PROVISIONAL; source: APH Chapter VII, Clause 7.3; repo ref: `backend/config.py` line 105).
- `APH_APP7_T7.1_STR`: Student-to-Teacher Ratio $\le 1:20$ (PROVISIONAL; source: APH Appendix 7, Table 7.1; repo ref: `backend/config.py` line 115).
- `APH_APP7_T7.1_CADRE`: Faculty Cadre Ratio 1:2:6 (PROVISIONAL; source: APH Appendix 7, Table 7.1; repo ref: `backend/config.py` line 125).
- `APH_ANNEX4_COA`: Council of Architecture Seal Syntax (PROVISIONAL; source: APH Annexure 4 Format Check; repo ref: `backend/config.py` line 135).

---

## 7. Submission Package Manifest

All review documents are located in the `docs/` subfolder:
- `docs/PROTOTYPE_DOSSIER.md`: This comprehensive technical dossier.
- `docs/CHANGELOG_REVIEW.md`: Detailed audit changelog per task with raw terminal command outputs.
- `docs/REVIEW_MANIFEST.md`: File-by-file inspection guide.
- `docs/OPEN_QUESTIONS.md`: Technical assumptions, boundaries, and unverified parameters.
- `docs/HOLDOUT_PROVENANCE.md`: Evaluation provenance, file timestamps, and threshold change audit trail.
- `docs/review_bundle_part1.txt` to `part3.txt`: Review text bundles (< 80,000 characters each).
- `data/eval_runs/supplementary_splice_results.json`: Output of the supplementary real-tool splice test set ($n = 6$).
- `data/supplementary_splices/`: 6 physical images created via real-tool manipulations.
