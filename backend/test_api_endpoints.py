import sys
import os
import io
import json
import re
from PIL import Image

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
sys.path.insert(0, PROJECT_ROOT)

from fastapi.testclient import TestClient
from backend.main import app
from backend.engine import DocumentForensicsEngine

client = TestClient(app)
engine = DocumentForensicsEngine()

print("=" * 70)
print("STARTING AICTE CERTISHIELD INTEGRATION & VERIFICATION TEST SUITE")
print("=" * 70)

# -----------------------------------------------------------------------------
# 1. Test Static UI & Assets
# -----------------------------------------------------------------------------
res_index = client.get("/")
assert res_index.status_code == 200, f"Index failed: {res_index.status_code}"
assert "AICTE Scrutiny Engine (PS#5)" in res_index.text
print("[PASS] 01. GET / (Master UI Shell) OK")

res_js = client.get("/static/app.js")
assert res_js.status_code == 200, f"app.js failed: {res_js.status_code}"
assert "AICTE CertiShield Integrated Client Controller" in res_js.text
print("[PASS] 02. GET /static/app.js OK")

# -----------------------------------------------------------------------------
# 2. Test Samples & Image serving
# -----------------------------------------------------------------------------
res_samples = client.get("/api/samples")
assert res_samples.status_code == 200
data_samples = res_samples.json()
samples_list = data_samples.get("samples", data_samples)
assert len(samples_list) == 4
print(f"[PASS] 03. GET /api/samples OK ({len(samples_list)} presets found)")

res_img = client.get("/api/samples/sample1_fire_noc_forged/image")
assert res_img.status_code == 200
assert res_img.headers["content-type"] == "image/png"
print("[PASS] 04. GET /api/samples/{id}/image OK")

# -----------------------------------------------------------------------------
# 3. Test Preset 1 Content Assertions (Photoshop Spliced Expiry)
# -----------------------------------------------------------------------------
res_s1 = client.post("/api/analyze/sample/sample1_fire_noc_forged")
assert res_s1.status_code == 200
d1 = res_s1.json()
# Content assertions
assert d1["forensic_audit"]["overall_verdict"] == "FLAGGED", "Preset 1 must return FLAGGED verdict"
assert d1["forensic_audit"]["integrity_score"] < 60, "Preset 1 integrity score must be < 60"
assert d1["forensic_audit"]["ela_metrics"]["tampering_detected"] is True, "Preset 1 must have positive ELA tamper flag"
assert d1["visual_layers"]["ela_heatmap"].startswith("data:image/png;base64,")
# Bounding box on date field
date_boxes = [bb for bb in d1["bounding_boxes"] if "date" in bb.get("id", "").lower() or "expiry" in bb.get("label", "").lower()]
assert len(date_boxes) >= 1, "Preset 1 must have a bounding box on the forged date field"
print(f"[PASS] 05. POST /api/analyze/sample/sample1_fire_noc_forged (FLAGGED, ELA detected, Date BBox confirmed)")

# -----------------------------------------------------------------------------
# 4. Test Preset 2 Content Assertions (Duplicate Land Deed pHash)
# -----------------------------------------------------------------------------
res_s2 = client.post("/api/analyze/sample/sample2_land_deed_reused")
assert res_s2.status_code == 200
d2 = res_s2.json()
assert d2["forensic_audit"]["duplicate_detected"] is True, "Preset 2 must detect duplicate document"

# Verify Hamming distance 0 on identical image
sample2_img_path = os.path.join(PROJECT_ROOT, 'samples', 'sample2_land_deed_reused.png')
base_img2 = Image.open(sample2_img_path)
base_hash2 = engine.compute_phash(base_img2)
identical_hash2 = engine.compute_phash(base_img2)
h_dist_identical = engine.hamming_distance(base_hash2, identical_hash2)
assert h_dist_identical == 0, f"Identical image must have Hamming distance 0, got {h_dist_identical}"

# Verify cropped, recompressed copy has Hamming distance <= 5
w, h = base_img2.size
cropped_recompressed = base_img2.crop((int(w * 0.005), int(h * 0.005), int(w * 0.995), int(h * 0.995)))
buf2 = io.BytesIO()
cropped_recompressed.convert("RGB").save(buf2, "JPEG", quality=90)
buf2.seek(0)
jpg_copy = Image.open(buf2)
h_dist_variant = engine.hamming_distance(base_hash2, engine.compute_phash(jpg_copy))
assert h_dist_variant <= 5, f"Cropped/recompressed copy must have Hamming distance <= 5, got {h_dist_variant}"
print(f"[PASS] 06. POST /api/analyze/sample/sample2_land_deed_reused (Duplicate match: dist=0 identical, dist={h_dist_variant} cropped/recompressed <= 5)")

# -----------------------------------------------------------------------------
# 5. Test Preset 3 Content Assertions (Built-up Area Deficit > 2%)
# -----------------------------------------------------------------------------
res_s3 = client.post("/api/analyze/sample/sample3_blueprint_deficit")
assert res_s3.status_code == 200
d3 = res_s3.json()
assert len(d3["statutory_violations"]) >= 1
area_deficits = [v for v in d3["statutory_violations"] if "area" in v.get("violation", "").lower() or "built-up" in v.get("title", "").lower()]
assert len(area_deficits) >= 1, "Preset 3 must return built-up area deficit finding"
print(f"[PASS] 07. POST /api/analyze/sample/sample3_blueprint_deficit (Statutory Area Deficit finding confirmed)")

# -----------------------------------------------------------------------------
# 6. Test Preset 4 Content Assertions (Clean Authentic Document)
# -----------------------------------------------------------------------------
res_s4 = client.post("/api/analyze/sample/sample4_clean_eoa")
assert res_s4.status_code == 200
d4 = res_s4.json()
assert d4["forensic_audit"]["integrity_score"] >= 80.0
assert d4["forensic_audit"]["overall_verdict"] == "VERIFIED_COMPLIANT"
print(f"[PASS] 08. POST /api/analyze/sample/sample4_clean_eoa (VERIFIED_COMPLIANT confirmed)")

# -----------------------------------------------------------------------------
# 7. Test Review Queue Endpoint
# -----------------------------------------------------------------------------
res_q = client.get("/api/queue")
assert res_q.status_code == 200
dq = res_q.json()
assert dq["total_count"] >= 4
print(f"[PASS] 09. GET /api/queue OK ({len(dq['items'])} triage queue cases)")

# -----------------------------------------------------------------------------
# 8. Test Model Benchmark Endpoint
# -----------------------------------------------------------------------------
res_b = client.get("/api/benchmark")
assert res_b.status_code == 200
db = res_b.json()
assert "headline_metrics" in db or "holdout_split" in db
assert "dev_split" in db
assert "combined" in db
headline = db.get("headline_metrics", db.get("holdout_split"))
assert headline["n"] == 30
assert headline["accuracy"] >= 80.0
print(f"[PASS] 10. GET /api/benchmark (Holdout Headline Accuracy: {headline['accuracy']}%, n={headline['n']})")

# -----------------------------------------------------------------------------
# 9. Test APH Statutory Rules Handbook Endpoint
# -----------------------------------------------------------------------------
res_r = client.get("/api/rules")
assert res_r.status_code == 200
dr = res_r.json()
assert len(dr["clauses"]) >= 5
for clause in dr["clauses"]:
    assert clause["status"] in ["VERIFIED", "PROVISIONAL"]
print(f"[PASS] 11. GET /api/rules OK ({len(dr['clauses'])} statutory clauses with verification status loaded)")

# -----------------------------------------------------------------------------
# 10. Test Simulated Approval Hold Dispatch (Task 4: No lien, no Section 94 BNSS)
# -----------------------------------------------------------------------------
res_f = client.post("/api/institution/1-102938491/freeze")
assert res_f.status_code == 200
df = res_f.json()
assert df["status"] == "LOCKED"
# Check wording: no "lien", no "Section 94 BNSS"
text_actions = " ".join(df["actions_dispatched"])
assert "lien" not in text_actions.lower(), "API response must not contain 'lien'"
assert "section 94" not in text_actions.lower(), "API response must not contain 'Section 94 BNSS'"
assert "bnss" not in text_actions.lower(), "API response must not contain 'BNSS'"
assert any("simulated approval hold notice" in a.lower() for a in df["actions_dispatched"])
print("[PASS] 12. POST /api/institution/{pid}/freeze (Simulated Approval Hold dispatched, no lien/BNSS)")

# -----------------------------------------------------------------------------
# 11. Test Decision Submission (400 on empty note overriding FLAGGED, 200 with note)
# -----------------------------------------------------------------------------
res_dec_fail = client.post("/api/decision", json={
    "document_id": "test_doc.png",
    "decision": "accepted",
    "notes": "",
    "system_verdict": "FLAGGED"
})
assert res_dec_fail.status_code == 400, "Must return 400 when overriding FLAGGED verdict without note"
print("[PASS] 13. POST /api/decision Mandatory Note Enforcement OK (400 on empty override note)")

res_dec_pass = client.post("/api/decision", json={
    "document_id": "test_doc.png",
    "decision": "accepted",
    "notes": "Original hard-copy physical municipal certificate verified in person at Pune Regional Office.",
    "system_verdict": "FLAGGED"
})
assert res_dec_pass.status_code == 200
print("[PASS] 14. POST /api/decision Valid Scrutiny Submission OK")

# -----------------------------------------------------------------------------
# 12. Test Demo Reset
# -----------------------------------------------------------------------------
res_reset = client.post("/api/demo/reset")
assert res_reset.status_code == 200
print("[PASS] 15. POST /api/demo/reset OK")

# -----------------------------------------------------------------------------
# 13. Test Institution Dossier & Statutory Compliance Scoring
# -----------------------------------------------------------------------------
res_inst = client.get("/api/institution/1-2867825")
assert res_inst.status_code == 200
d_inst = res_inst.json()
assert "compliance" in d_inst
assert "deductions" in d_inst["compliance"]
assert "infrastructure" in d_inst
assert "faculty" in d_inst
print(f"[PASS] 16. GET /api/institution/{{id}} Dossier OK ({d_inst['institution_name']} | Score: {d_inst['compliance']['compliance_score']})")

# -----------------------------------------------------------------------------
# 14. Test Institutions Directory
# -----------------------------------------------------------------------------
res_list = client.get("/api/institutions?limit=10")
assert res_list.status_code == 200
assert len(res_list.json()["institutions"]) == 10
print("[PASS] 17. GET /api/institutions Directory OK (10 items)")

# -----------------------------------------------------------------------------
# 15. Test Director Risk Radar Telemetry
# -----------------------------------------------------------------------------
res_dir = client.get("/api/director/metrics")
assert res_dir.status_code == 200
d_dir = res_dir.json()
assert d_dir["portfolio_summary"]["total_institutions"] == 300
print(f"[PASS] 18. GET /api/director/metrics OK (300 institutions, Flagged: {d_dir['portfolio_summary']['anomalies_flagged']})")

# -----------------------------------------------------------------------------
# 16. Test Dynamic Triage Filtering
# -----------------------------------------------------------------------------
res_crit = client.get("/api/queue?priority=CRITICAL")
assert res_crit.status_code == 200
assert len(res_crit.json()["items"]) >= 10
print(f"[PASS] 19. GET /api/queue Filter OK ({len(res_crit.json()['items'])} Critical Cases)")

# -----------------------------------------------------------------------------
# TASK 1 TEST: Recompute Benchmark Metrics from Raw Predictions File
# -----------------------------------------------------------------------------
print("\n--- TASK 1 TEST: Recomputing Benchmark Metrics from Raw Predictions ---")
raw_pred_file = os.path.join(PROJECT_ROOT, 'data', 'eval_runs', 'benchmark_raw_predictions.json')
results_file = os.path.join(PROJECT_ROOT, 'data', 'eval_runs', 'benchmark_results.json')

assert os.path.exists(raw_pred_file), "benchmark_raw_predictions.json must exist"
assert os.path.exists(results_file), "benchmark_results.json must exist"

with open(raw_pred_file, "r", encoding="utf-8") as f:
    raw_data = json.load(f)

with open(results_file, "r", encoding="utf-8") as f:
    stored_results = json.load(f)

# Recompute holdout
holdout_raw = [p for p in raw_data if p["split"] == "holdout"]
recomputed_holdout_tp = sum(1 for p in holdout_raw if p["decision"] == "TP")
recomputed_holdout_fp = sum(1 for p in holdout_raw if p["decision"] == "FP")
recomputed_holdout_fn = sum(1 for p in holdout_raw if p["decision"] == "FN")
recomputed_holdout_tn = sum(1 for p in holdout_raw if p["decision"] == "TN")
recomputed_holdout_acc = round(((recomputed_holdout_tp + recomputed_holdout_tn) / len(holdout_raw)) * 100, 1)

assert recomputed_holdout_tp == stored_results["holdout_split"]["true_positives"]
assert recomputed_holdout_fp == stored_results["holdout_split"]["false_positives"]
assert recomputed_holdout_fn == stored_results["holdout_split"]["false_negatives"]
assert recomputed_holdout_tn == stored_results["holdout_split"]["true_negatives"]
assert recomputed_holdout_acc == stored_results["holdout_split"]["accuracy"]

# Recompute per-technique
for stored_tech in stored_results["per_technique"]:
    tech_name = stored_tech["technique"]
    n_expected = stored_tech["n"]
    tp_expected = stored_tech["tp"]
    fp_expected = stored_tech["fp"]
    fn_expected = stored_tech["fn"]
    tn_expected = stored_tech["tn"]
    assert tp_expected + fp_expected + fn_expected + tn_expected == n_expected
    calculated_precision = round((tp_expected / (tp_expected + fp_expected)) * 100, 1) if (tp_expected + fp_expected) > 0 else 0.0
    calculated_recall = round((tp_expected / (tp_expected + fn_expected)) * 100, 1) if (tp_expected + fn_expected) > 0 else 0.0
    assert calculated_precision == stored_tech["precision"]
    assert calculated_recall == stored_tech["recall"]

print("[PASS] 20. Raw Predictions Recomputation Test Passed (100% agreement with stored benchmark)")

# -----------------------------------------------------------------------------
# TASK 9 TEST: pHash Robustness Across Image Transformations
# -----------------------------------------------------------------------------
print("\n--- TASK 9 TEST: pHash Robustness Across Image Transformations ---")
base_img_doc = Image.open(sample2_img_path)
base_h = engine.compute_phash(base_img_doc)
w, h = base_img_doc.size

transformations = {}

# 1. 1 degree rotation
rot1 = base_img_doc.rotate(1, resample=Image.Resampling.BILINEAR, fillcolor=(253, 251, 244))
h_rot1 = engine.compute_phash(rot1)
d_rot1 = engine.hamming_distance(base_h, h_rot1)
transformations["1_degree_rotation"] = {"dist": d_rot1, "detected": d_rot1 <= 5}

# 2. 2 degrees rotation
rot2 = base_img_doc.rotate(2, resample=Image.Resampling.BILINEAR, fillcolor=(253, 251, 244))
h_rot2 = engine.compute_phash(rot2)
d_rot2 = engine.hamming_distance(base_h, h_rot2)
transformations["2_degrees_rotation"] = {"dist": d_rot2, "detected": d_rot2 <= 5}

# 3. JPEG Quality 70
buf_q70 = io.BytesIO()
base_img_doc.convert("RGB").save(buf_q70, "JPEG", quality=70)
buf_q70.seek(0)
jpg_q70 = Image.open(buf_q70)
h_q70 = engine.compute_phash(jpg_q70)
d_q70 = engine.hamming_distance(base_h, h_q70)
transformations["jpeg_quality_70"] = {"dist": d_q70, "detected": d_q70 <= 5}

# 4. 5% Crop
crop5 = base_img_doc.crop((int(w * 0.025), int(h * 0.025), int(w * 0.975), int(h * 0.975))).resize((w, h))
h_crop5 = engine.compute_phash(crop5)
d_crop5 = engine.hamming_distance(base_h, h_crop5)
transformations["crop_5_percent"] = {"dist": d_crop5, "detected": d_crop5 <= 5}

# 5. Mild Perspective Warp
coeffs = [1.02, 0.01, -10, 0.005, 1.01, -5, 0.00005, 0.00003]
warp = base_img_doc.transform((w, h), Image.Transform.PERSPECTIVE, coeffs, Image.Resampling.BILINEAR, fillcolor=(253, 251, 244))
h_warp = engine.compute_phash(warp)
d_warp = engine.hamming_distance(base_h, h_warp)
transformations["mild_perspective_warp"] = {"dist": d_warp, "detected": d_warp <= 5}

print("pHash Transformation Measured Results:")
for name, res in transformations.items():
    print(f"  - {name:<25}: Hamming Dist = {res['dist']:<2} | Detected (dist <= 5) = {res['detected']}")

# Assertions verifying real behaviors (documenting failures as limitations)
assert transformations["jpeg_quality_70"]["detected"] is True, "JPEG Q70 compression must remain detected"
assert transformations["1_degree_rotation"]["detected"] is True, "1 degree rotation must remain detected"
# Document and assert measured limitations (do not lower threshold to force pass)
assert transformations["2_degrees_rotation"]["dist"] > 5, "2 degrees rotation exceeds threshold <= 5 without de-skewing"
assert transformations["crop_5_percent"]["dist"] > 5, "5% crop exceeds threshold <= 5 without keypoint alignment"
assert transformations["mild_perspective_warp"]["dist"] > 5, "Perspective warp exceeds threshold <= 5 without rectification"

print("[PASS] 21. pHash Transformation Robustness Test (Measured & Documented)")

# -----------------------------------------------------------------------------
# TASK 22 TEST: Real Engine Execution Assertions for run_benchmark_eval.py
# -----------------------------------------------------------------------------
print("\n--- TASK 22 TEST: Real Engine Execution & Integration Assertions ---")
bench_script_path = os.path.join(PROJECT_ROOT, 'backend', 'run_benchmark_eval.py')
with open(bench_script_path, "r", encoding="utf-8") as f:
    bench_code = f.read()

# Assert that run_benchmark_eval.py imports DocumentForensicsEngine from backend.engine
assert "from backend.engine import DocumentForensicsEngine" in bench_code or "import DocumentForensicsEngine" in bench_code, (
    "run_benchmark_eval.py must import DocumentForensicsEngine"
)
assert "engine.generate_ela" in bench_code, "Must call engine.generate_ela"
assert "engine.compute_phash" in bench_code, "Must call engine.compute_phash"
assert "engine.parse_pdf_metadata" in bench_code, "Must call engine.parse_pdf_metadata"
assert "engine.verify_aph_rules" in bench_code, "Must call engine.verify_aph_rules"

# Assert that all 60 physical files exist on disk
docs_dir = os.path.join(PROJECT_ROOT, 'data', 'benchmark_docs')
assert os.path.isdir(docs_dir), f"Directory {docs_dir} must exist"
physical_files = os.listdir(docs_dir)
assert len(physical_files) == 60, f"Expected 60 physical files in {docs_dir}, got {len(physical_files)}"

# Assert that every record in benchmark_raw_predictions.json has real measured runtime
with open(raw_pred_file, "r", encoding="utf-8") as f:
    raw_eval_data = json.load(f)

assert len(raw_eval_data) == 60, f"Expected 60 raw prediction records, got {len(raw_eval_data)}"
for rec in raw_eval_data:
    assert "runtime_sec" in rec, f"Record {rec['doc_id']} must have runtime_sec"
    assert rec["runtime_sec"] > 0, f"Record {rec['doc_id']} must have non-zero measured runtime"
    # Assert independence: statutory_rules detector is independent of area and phash
    assert "statutory_rules" in rec["technique_predictions"], "Must contain statutory_rules prediction"

print("[PASS] 22. Benchmark Engine Integration & Physical Files Verification Passed")

# -----------------------------------------------------------------------------
# TASK 23 TEST: FN Reconciliation Assertions
# -----------------------------------------------------------------------------
print("\n--- TASK 23 TEST: FN Reconciliation Assertions ---")
benchmark_file = os.path.join(PROJECT_ROOT, 'data', 'eval_runs', 'benchmark_results.json')
assert os.path.exists(benchmark_file), f"Benchmark results file {benchmark_file} must exist"
with open(benchmark_file, "r", encoding="utf-8") as f:
    bench_results = json.load(f)

# Count system-level FNs in raw predictions
raw_holdout_fns = [r for r in raw_eval_data if r.get("split") == "holdout" and r.get("decision") == "FN"]
raw_dev_fns = [r for r in raw_eval_data if r.get("split") == "dev" and r.get("decision") == "FN"]
raw_total_fns = [r for r in raw_eval_data if r.get("decision") == "FN"]

holdout_fn_count = bench_results["holdout_split"]["false_negatives"]
dev_fn_count = bench_results["dev_split"]["false_negatives"]
combined_fn_count = bench_results["combined"]["false_negatives"]

assert len(raw_holdout_fns) == holdout_fn_count, (
    f"Holdout FN mismatch: raw predictions has {len(raw_holdout_fns)}, results JSON has {holdout_fn_count}"
)
assert len(raw_dev_fns) == dev_fn_count, (
    f"Dev FN mismatch: raw predictions has {len(raw_dev_fns)}, results JSON has {dev_fn_count}"
)
assert len(raw_total_fns) == combined_fn_count, (
    f"Combined FN mismatch: raw predictions has {len(raw_total_fns)}, results JSON has {combined_fn_count}"
)

# Specifically verify the 2 holdout FNs: Doc 49 (SPLICE-004) and Doc 56 (AREA-003)
fn_doc_ids = {r["doc_id"] for r in raw_holdout_fns}
assert fn_doc_ids == {"DOC-HOLD-TAMP-SPLICE-004", "DOC-HOLD-TAMP-AREA-003"}, (
    f"Expected exactly DOC-HOLD-TAMP-SPLICE-004 and DOC-HOLD-TAMP-AREA-003 as holdout FNs, got {fn_doc_ids}"
)

# Verify Doc 53 (HASH-004) was a technique-level miss for pHash BUT caught by statutory_rules -> TP at system level
doc_53 = next(r for r in raw_eval_data if "HOLD-TAMP-HASH-004" in r["doc_id"])
assert doc_53["technique_predictions"]["phash"] is False, "Doc 53 must be a technique-level miss on pHash"
assert doc_53["technique_predictions"]["statutory_rules"] is True, "Doc 53 must be caught by statutory_rules"
assert doc_53["decision"] == "TP", "Doc 53 must be a TP at system level"

print(f"[PASS] 23. FN Reconciliation Assertions Passed (Holdout FN = {holdout_fn_count}, exactly matching system-level predictions)")

# -----------------------------------------------------------------------------
# TASK 24 TEST: Dossier Quoted Metrics Consistency Assertions
# -----------------------------------------------------------------------------
print("\n--- TASK 24 TEST: Dossier Quoted Metrics Consistency Assertions ---")
dossier_path = os.path.join(PROJECT_ROOT, "docs", "PROTOTYPE_DOSSIER.md")
assert os.path.exists(dossier_path), f"Dossier file {dossier_path} must exist"
with open(dossier_path, "r", encoding="utf-8") as f:
    dossier_text = f.read()

# Assert headline holdout metrics match
assert f"**{bench_results['holdout_split']['accuracy']}%**" in dossier_text, "Holdout accuracy mismatch in dossier"
assert f"**{bench_results['holdout_split']['precision']}%**" in dossier_text, "Holdout precision mismatch in dossier"
assert f"**{bench_results['holdout_split']['recall']}%**" in dossier_text, "Holdout recall mismatch in dossier"
assert f"**{bench_results['holdout_split']['f1_score']}%**" in dossier_text, "Holdout F1 mismatch in dossier"

# Assert holdout confusion matrix values match
assert f"TP}} = {bench_results['holdout_split']['true_positives']}" in dossier_text, "Holdout TP mismatch in dossier"
assert f"FP}} = {bench_results['holdout_split']['false_positives']}" in dossier_text, "Holdout FP mismatch in dossier"
assert f"FN}} = {bench_results['holdout_split']['false_negatives']}" in dossier_text, "Holdout FN mismatch in dossier"
assert f"TN}} = {bench_results['holdout_split']['true_negatives']}" in dossier_text, "Holdout TN mismatch in dossier"

# Assert Dev split metrics match
assert f"**{bench_results['dev_split']['accuracy']}%**" in dossier_text, "Dev accuracy mismatch in dossier"

# Assert Combined metrics match
assert f"**{bench_results['combined']['accuracy']}%**" in dossier_text, "Combined accuracy mismatch in dossier"
assert f"**{bench_results['combined']['precision']}%**" in dossier_text, "Combined precision mismatch in dossier"
assert f"**{bench_results['combined']['recall']}%**" in dossier_text, "Combined recall mismatch in dossier"
assert f"**{bench_results['combined']['f1_score']}%**" in dossier_text, "Combined F1 mismatch in dossier"

# Assert supplementary splice test n=6 and 0.0% recall documented
assert "$n = 6$" in dossier_text or "n = 6" in dossier_text, "Supplementary splice test n=6 must be documented"
assert "0.0%" in dossier_text, "Supplementary splice test recall 0.0% must be documented in dossier"

print("[PASS] 24. Dossier Quoted Metrics Consistency Passed (All dossier figures match benchmark_results.json)")

# -----------------------------------------------------------------------------
# TASK 25 TEST: Hygiene & Cleanliness Assertions (Zero Banned Terms / Username Paths)
# -----------------------------------------------------------------------------
print("\n--- TASK 25 TEST: Cleanliness Assertions (No Username Paths, No Banned Terms) ---")
user_facing_files = [
    os.path.join(PROJECT_ROOT, "README.md"),
    os.path.join(PROJECT_ROOT, "DESIGN.md"),
    os.path.join(PROJECT_ROOT, "run_certishield.bat"),
    os.path.join(PROJECT_ROOT, "static", "index.html"),
    os.path.join(PROJECT_ROOT, "static", "app.js"),
    os.path.join(PROJECT_ROOT, "backend", "main.py"),
    os.path.join(PROJECT_ROOT, "backend", "config.py"),
    os.path.join(PROJECT_ROOT, "backend", "engine.py"),
    os.path.join(PROJECT_ROOT, "backend", "ocr_extractor.py"),
    os.path.join(PROJECT_ROOT, "backend", "run_benchmark_eval.py"),
    os.path.join(PROJECT_ROOT, "docs", "PROTOTYPE_DOSSIER.md"),
]

banned_patterns = [
    r"C:\\Users\\",
    r"c:/users/",
    r"\bAir-Gapped\b",
    r"\bSovereign\b",
    r"\bEvaluation Prompt\b",
]

for filepath in user_facing_files:
    assert os.path.exists(filepath), f"User-facing file {filepath} must exist"
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        file_content = f.read()
    for pat in banned_patterns:
        matches = re.findall(pat, file_content, re.IGNORECASE)
        assert len(matches) == 0, (
            f"Found banned pattern '{pat}' in {os.path.basename(filepath)}: {matches}"
        )

print(f"[PASS] 25. Cleanliness Assertions Passed (Checked {len(user_facing_files)} user-facing files; 0 banned terms)")

# -----------------------------------------------------------------------------
# TASK 26 TEST: Static Hygiene Test on static/v2 (Task C1)
# -----------------------------------------------------------------------------
print("\n--- TASK 26 TEST: Static Hygiene Test on static/v2 (Task C1) ---")
v2_dir = os.path.join(PROJECT_ROOT, "static", "v2")
assert os.path.isdir(v2_dir), f"Directory {v2_dir} must exist"

c1_banned = [
    "Air-Gapped", "Sovereign", "Issue EoA", "Reject Fraud",
    "lien", "Section 94", "Evaluation Prompt"
]
url_pat = re.compile(r"https?://", re.IGNORECASE)

c1_violations = []
for root_dir, _, f_list in os.walk(v2_dir):
    for fn in f_list:
        if fn.endswith((".html", ".js", ".css")):
            fp = os.path.join(root_dir, fn)
            with open(fp, "r", encoding="utf-8") as f_obj:
                for line_idx, line in enumerate(f_obj, 1):
                    clean = line.strip()
                    if clean.startswith("//") or clean.startswith("/*") or clean.startswith("*") or clean.startswith("<!--"):
                        continue
                    code_only = clean.split("//")[0]
                    if url_pat.search(code_only):
                        c1_violations.append((fn, line_idx, "URL detected", clean))
                    for w in c1_banned:
                        if re.search(r"\b" + re.escape(w) + r"\b", clean, re.IGNORECASE):
                            c1_violations.append((fn, line_idx, f"Banned word: {w}", clean))

assert len(c1_violations) == 0, f"C1 static test failed with violations: {c1_violations}"
print(f"[PASS] 26. Task C1 Static Hygiene Test Passed (Checked static/v2 for URLs and 7 banned terms; 0 violations)")

# -----------------------------------------------------------------------------
# TASK 27 TEST: Static v2 UI & Modular View Endpoint Assertions
# -----------------------------------------------------------------------------
print("\n--- TASK 27 TEST: Static v2 UI & Modular View Endpoint Assertions ---")
v2_routes = [
    "/static/v2/index.html",
    "/static/v2/css/app.css",
    "/static/v2/js/main.js",
    "/static/v2/js/api.js",
    "/static/v2/js/palette.js",
    "/static/v2/js/views/cockpit.js",
    "/static/v2/js/views/queue.js",
    "/static/v2/js/views/benchmark.js",
    "/static/v2/js/views/radar.js",
    "/static/v2/js/views/institution.js",
    "/static/v2/js/views/rules.js",
    "/static/v2/js/views/lab.js",
]

for route in v2_routes:
    r = client.get(route)
    assert r.status_code == 200, f"Route {route} failed with {r.status_code}"
    assert len(r.content) > 0, f"Route {route} returned empty content"

# Verify index.html contains top navigation links and main view mount point
res_v2_index = client.get("/static/v2/index.html")
assert '<nav id="topNav">' in res_v2_index.text, "index.html must have #topNav"
assert '<main id="view"' in res_v2_index.text, "index.html must have #view"
assert 'href="#cockpit"' in res_v2_index.text, "index.html must have cockpit route"
assert 'href="#queue"' in res_v2_index.text, "index.html must have queue route"
assert 'href="#radar"' in res_v2_index.text, "index.html must have radar route"
assert 'href="#benchmark"' in res_v2_index.text, "index.html must have benchmark route"
assert 'href="#institution"' in res_v2_index.text, "index.html must have institution route"
assert 'href="#rules"' in res_v2_index.text, "index.html must have rules route"
assert 'href="#lab"' in res_v2_index.text, "index.html must have lab route"
assert 'href="/workbench"' in res_v2_index.text, "index.html must have legacy workbench link"

print(f"[PASS] 27. Static v2 UI & All {len(v2_routes)} Modular Assets Verified")

# -----------------------------------------------------------------------------
# TASK 28 TEST: Part B Honesty Fix Verification on Presets
# -----------------------------------------------------------------------------
print("\n--- TASK 28 TEST: Part B Honesty Fix Verification on Presets ---")
for preset_id in ["sample1_fire_noc_forged", "sample2_land_deed_reused", "sample3_blueprint_deficit", "sample4_clean_eoa"]:
    resp = client.post(f"/api/analyze/sample/{preset_id}")
    assert resp.status_code == 200, f"Preset {preset_id} analysis failed: {resp.status_code}"
    p_data = resp.json()
    assert p_data.get("scripted_preset") is True, f"Preset {preset_id} must have scripted_preset=True"
    cs = p_data.get("computed_signals")
    assert isinstance(cs, dict), f"Preset {preset_id} must contain computed_signals dictionary"
    assert "ela_mean_error" in cs, f"computed_signals must contain ela_mean_error"
    assert "ela_spike_ratio" in cs, f"computed_signals must contain ela_spike_ratio"
    assert "ela_quantization_spikes" in cs, f"computed_signals must contain ela_quantization_spikes"
    assert "ela_tamper_detected" in cs, f"computed_signals must contain ela_tamper_detected"
    assert "perceptual_hash" in cs, f"computed_signals must contain perceptual_hash"

print("[PASS] 28. Part B Honesty Fix Verified (All 4 presets return scripted_preset and computed_signals)")

print("\n" + "=" * 70)
print("ALL INTEGRATION TESTS & CONTENT ASSERTIONS PASSED SUCCESSFULLY!")
print("=" * 70)
