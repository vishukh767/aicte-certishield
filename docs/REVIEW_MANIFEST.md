# AICTE CertiShield - Review Manifest

This manifest identifies all files the reviewer should inspect to verify the fixes implemented for AICTE CertiShield v3.2.0.

---

## 1. Benchmark Execution & Physical Evaluation Data
- **`backend/run_benchmark_eval.py`**
  - *Reason:* The sole source of truth for benchmark metrics; generates 60 physical documents on disk and evaluates them using `DocumentForensicsEngine`. Supports dual-mode ingestion (Mode A structured parameters and Mode B Optical Character Recognition via RapidOCR).
  - *Key Sections:* `generate_fire_noc_image()`, `generate_land_deed_image()`, `generate_architect_cert_image()`, `generate_pdf_document()`, `build_benchmark_catalog()`, `execute_benchmark_pipeline()`, `compute_per_technique_metrics()`.
- **`backend/ocr_extractor.py`**
  - *Reason:* Optical character recognition extractor using `rapidocr-onnxruntime` for Mode B benchmark field extraction on rendered document scans.
- **`backend/generate_real_tool_splices.py`**
  - *Reason:* Generator and evaluator for the supplementary real-tool date splice test set ($n = 6$).
- **`data/benchmark_docs/`**
  - *Reason:* Contains the 60 physical test files (PNG and PDF) created on disk and analyzed by the real forensics engine.
- **`data/supplementary_splices/`**
  - *Reason:* Contains the 6 physical images created with real multi-step image editing procedures.
- **`data/eval_runs/benchmark_results.json`**
  - *Reason:* Audited output containing the headline holdout metric, dev split, combined split, and per-technique TP/FP/FN/TN telemetry.
- **`data/eval_runs/benchmark_raw_predictions.json`**
  - *Reason:* Contains the 60 document-level prediction records with real measured runtimes (`runtime_sec > 0`) used to recompute benchmark metrics in automated tests.
- **`data/eval_runs/supplementary_splice_results.json`**
  - *Reason:* Evaluation output of the supplementary real-tool date splice test set ($n = 6$).

---

## 2. Technical Documentation & Dossier
- **`docs/PROTOTYPE_DOSSIER.md`**
  - *Reason:* Comprehensive technical dossier detailing executive architecture, FN reconciliation (Tables a & b), field-source audit, supplementary real-tool splice results ($n = 6$, 0.0% recall), reframed holdout limitations, and statutory citations.
- **`docs/HOLDOUT_PROVENANCE.md`**
  - *Reason:* Full calibration history, file modification timestamps (UTC), last threshold change command, and explicit count of holdout evaluations (evaluated exactly twice).
- **`docs/OPEN_QUESTIONS.md`**
  - *Reason:* Detailed analysis of technical assumptions, boundaries, optical degradation false-positive rates, and provisional rule designations.
- **`docs/CHANGELOG_REVIEW.md`**
  - *Reason:* Chronological task-by-task engineering log with raw terminal command outputs.

---

## 3. Forensics Engine
- **`backend/engine.py`**
  - *Reason:* Core forensics pipeline implementing ELA, DCT perceptual hashing, PDF XMP inspection, and deterministic statutory rule evaluation.
  - *Key Sections:* `generate_ela()`, `compute_phash()`, `hamming_distance()`, `verify_aph_rules()`, `compute_integrity_score()`.

---

## 4. Rules & Centralized Thresholds
- **`backend/config.py`**
  - *Reason:* Centralized configuration file declaring all forensic parameters, statutory thresholds, and verified APH citations (all tagged PROVISIONAL with repo references).
  - *Key Sections:* `FORENSICS_CONFIG`, `STATUTORY_CONFIG`, `STATUTORY_RULES`, `PARAMETER_DISAGREEMENTS_AUDIT`.
- **`backend/compliance_scorer.py`**
  - *Reason:* Deterministic regulatory compliance engine evaluating institutional applications against APH deduction rules.

---

## 5. API & Decision Logic
- **`backend/main.py`**
  - *Reason:* FastAPI backend routing, statutory rules endpoint, simulated hold notice dispatch, and decision override audit rails.

---

## 6. UI Strings & Legal Wording
- **`static/app.js`**
  - *Reason:* Client controller rendering the headline holdout metric, reframed regression test notes, per-technique metrics table, and forensic evidence report modal.
- **`static/index.html`**
  - *Reason:* UI cockpit shell with renamed decision buttons ("Accept document"), simulated hold notices, "Forensics & Evidence", and removed buzzwords.

---

## 7. Integration Tests (25/25 Pass)
- **`backend/test_api_endpoints.py`**
  - *Reason:* Complete 25-test verification suite covering all 16 endpoints, content assertions, raw predictions recomputation, pHash transformations, benchmark engine integration, FN reconciliation, dossier metrics consistency, and file hygiene assertions.
  - *Key Tests:*
    - Test 20: Raw predictions recomputation test (100% agreement with stored benchmark)
    - Test 21: pHash transformation robustness across rotations, crops, and compression
    - Test 22: Benchmark engine integration & 60 physical files verification
    - Test 23: FN reconciliation assertions (Holdout FN = 2, Doc 53 caught by rules -> TP)
    - Test 24: Dossier quoted metrics consistency (asserts all dossier numbers equal results JSON)
    - Test 25: Cleanliness assertions (asserts 0 occurrences of username paths or legacy terms)
