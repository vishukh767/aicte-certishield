# AICTE CertiShield - Open Questions, Technical Assumptions & Limitations

**Document Version:** 2.0.0  
**Context:** AICTE CertiShield Scrutiny Engine Prototype (Problem Statement #5 - Statutory Scrutiny & Document Forensics)  
**Regulatory Standard:** AICTE Approval Process Handbook (APH 2024-25 to 2024-27)

---

## 1. APH Statutory Citations & Rule Verification Status

### 1.1 All APH Rules Tagged as PROVISIONAL
- **Status:** **PROVISIONAL**
- **Observed Reality:** While the Approval Process Handbook clauses cited (`Chapter II Clause 4.3(b)`, `Appendix 4 Table 4.1`, `Appendix 4 Table 4.3`, `Chapter VII Clause 7.3`, `Appendix 7 Table 7.1`, `Annexure 4`) are official statutory citations from the published AICTE APH 2024-25, the verbatim, full-text 200-page official gazette PDF is not committed directly within this prototype repository.
- **Protocol:** In accordance with audit standards, all regulatory rules in `backend/config.py` are designated `PROVISIONAL` with line references to `backend/config.py` until the authoritative gazette text is formally checked into the repository assets.

### 1.2 Council of Architecture (COA) Real-Time Verification
- **Status:** **PROVISIONAL**
- **Uncertainty:** Architectural affidavits are validated via regular expression syntax verification (`^CA/[0-9]{4}/[0-9]{4,6}$`). There is no public, federated API connecting AICTE to the Council of Architecture database to verify live license standing, disciplinary suspensions, or active renewal status.

---

## 2. Forensic Engine Boundaries & Measured Limitations

### 2.1 Error Level Analysis (ELA) on Real-Tool Photo Edits
- **Status:** **EMPIRICALLY MEASURED LIMITATION**
- **Observed Behavior:** On the supplementary real-tool test set ($n = 6$) authored using realistic multi-step edits (font injection, multi-generation JPEG encoding, grid displacement, clone-stamp blend, and print-scan simulation), global ELA recall was **0.0% (0 of 6 detected)** under threshold $0.0010$.
- **Physical Cause:** A $220 \times 40$ px date box represents only $0.81\%$ of a $900 \times 1200$ px scan. Smooth, anti-aliased desktop edits produce error boundary pixels covering only $0.0000$ to $0.0009$ of the total page pixels, which sit below the global page spike threshold.
- **Required Production Enhancement:** Global whole-page ELA must be superseded by localized Region-of-Interest (RoI) ELA windowed specifically around the coordinate bounding box of the date field.

### 2.2 Error Level Analysis on Degraded Scans
- **Status:** **MEASURED OPTICAL FALSE-POSITIVE RATE**
- **Observed Behavior:** On scans degraded with heavy optical scanner grain ($\sigma = 8.0$, Doc 43), optical noise trips the ELA quantization spike threshold, resulting in a **20.0% false-positive rate** (1 of 5 degraded scans in the holdout split).
- **Protocol:** ELA must strictly function as a soft advisory triage indicator; automated hard rejection based on ELA alone is unsuitable for degraded historical scans.

### 2.3 Perceptual Hashing (pHash) Invariance
- **Status:** **MEASURED AFFINE BOUNDARY**
- **Observed Behavior:**
  - Identical duplicate: $\text{dist} = 0$ (Detected, $\le 5$).
  - JPEG Compression (Quality 70): $\text{dist} = 2$ (Detected, $\le 5$).
  - 1.0 Degree Rotation: $\text{dist} = 4$ (Detected, $\le 5$).
  - 3.0 Degrees Rotation: $\text{dist} = 6$ (Missed by pHash, $> 5$).
  - 5% Margin Crop: $\text{dist} = 8$ (Missed by pHash, $> 5$).
  - Mild Perspective Warp: $\text{dist} = 14$ (Missed by pHash, $> 5$).
- **Assumption:** Standard 64-bit 2D DCT perceptual hashing operates on low-frequency global grid blocks and is not invariant to rotations $> 1^\circ$ or margin crops $> 1\%$. Production pipelines require an automated Radon/Hough transform de-skewing and keypoint-based affine rectification pre-processor prior to hashing.

---

## 3. Dataset Scope, Field Performance & Provenance

### 3.1 Reframing the Holdout Benchmark
- **Nature of the Benchmark:** The 60-document benchmark is an **internal synthetic regression and limitations test**, created to stress algorithm boundaries and verify pipeline functionality. It is **NOT an estimate of field performance** across real applicant populations.
- **Authored Edge Cases:** Docs 43, 49, 53, and 56 were deliberately authored as borderline or hard cases.
- **Statistical Sample Size Constraint:** At $n = 30$, each single document misclassification shifts the accuracy metric by $3.33\%$. The Wilson 95% Confidence Interval is **[74.4%, 96.5%]**. The hand-chosen difficulty of the authored edge cases bounds the statistical interpretability of the score.

### 3.2 Field Extraction Pathway (Structured vs. OCR)
- **Status:** **DOCUMENTED PIPELINE DISTINCTION**
- **Observed Reality:** The primary benchmark evaluates document images using structured input parameters (`Mode A`, runtime $\sim 180\text{ ms/doc}$) simulating portal form submissions. In `Mode B` (Optical Character Recognition via RapidOCR), optical text segmentation and regex extraction require $\sim 3.8\text{ seconds/doc}$ on CPU. Multi-line drawing schedules require coordinate-aware table extractors to avoid field conflation.
