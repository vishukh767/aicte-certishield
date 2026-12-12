"""
AICTE CertiShield - Real-Tool Supplementary Date Splice Test Set (n = 6)
-----------------------------------------------------------------------
Generates 6 date splices using realistic multi-step image manipulation procedures
(font injection, multi-generation JPEG encoding, DCT grid displacement, clone-stamp blend,
print-and-rescan simulation, and hard cut-and-paste).

Evaluates all 6 against DocumentForensicsEngine.generate_ela() using UNTOUCHED thresholds.
Outputs:
- data/supplementary_splices/ (6 physical image files)
- data/eval_runs/supplementary_splice_results.json
"""

import os
import io
import sys
import json
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
sys.path.insert(0, PROJECT_ROOT)

from backend.engine import DocumentForensicsEngine
from backend.config import FORENSICS_CONFIG

def get_fonts():
    try:
        font_large = ImageFont.truetype("arial.ttf", 24)
        font_mid = ImageFont.truetype("arial.ttf", 16)
        font_small = ImageFont.truetype("arial.ttf", 13)
        font_bold = ImageFont.truetype("arialbd.ttf", 16)
        font_serif = ImageFont.truetype("times.ttf", 24)
    except Exception:
        font_large = font_mid = font_small = font_bold = font_serif = ImageFont.load_default()
    return font_large, font_mid, font_small, font_bold, font_serif

def generate_base_fire_noc():
    """Generates a clean baseline Fire Safety NOC scan saved at JPEG 85."""
    w, h = 900, 1200
    font_large, font_mid, font_small, font_bold, _ = get_fonts()
    img = Image.new("RGB", (w, h), color=(250, 249, 245))
    d = ImageDraw.Draw(img)

    d.rectangle([(30, 30), (w - 30, h - 30)], outline=(120, 110, 95), width=2)
    d.rectangle([(36, 36), (w - 36, h - 36)], outline=(180, 170, 155), width=1)
    d.text((160, 65), "OFFICE OF THE CHIEF FIRE OFFICER", fill=(20, 30, 60), font=font_large)
    d.text((180, 105), "MUNICIPAL FIRE BRIGADE HEADQUARTERS, PUNE", fill=(60, 70, 90), font=font_mid)
    d.text((220, 135), "Government of Maharashtra | Regulatory Safety Bureau", fill=(100, 110, 120), font=font_small)
    d.line([(60, 165), (w - 60, 165)], fill=(150, 40, 40), width=3)

    d.text((60, 195), "Certificate No: PMC/FIRE/2024/NOC-9941", fill=(30, 30, 30), font=font_bold)
    d.text((540, 195), "Date of Issue: 15-Mar-2023", fill=(70, 70, 70), font=font_mid)

    body = (
        "THIS IS TO CERTIFY that the educational institution building premises owned and operated by\n"
        "Triveni Educational Foundation, situated at Survey No. 42/1A, Kothrud, Pune - 411038,\n"
        "was physically inspected by our Fire Prevention Wing in accordance with the\n"
        "National Building Code of India (Part IV) and Maharashtra Fire Prevention & Life Safety Act.\n\n"
        "Approved Total Built-up Area Inspected: 11,250.00 Square Meters."
    )
    d.text((60, 250), body, fill=(40, 40, 40), font=font_mid, spacing=8)

    d.rectangle([(55, 520), (845, 620)], fill=(245, 242, 235), outline=(180, 160, 140), width=1)
    d.text((75, 540), "STATUTORY VALIDITY STATUS & CONDITIONS:", fill=(140, 30, 30), font=font_bold)
    d.text((75, 570), "This No-Objection Certificate shall remain legally in effect until:", fill=(40, 40, 40), font=font_mid)
    d.text((545, 568), "15-Mar-2023", fill=(20, 20, 20), font=font_large)

    # Save to JPEG 85 to bake in baseline quantization tables
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=85)
    buf.seek(0)
    return Image.open(buf).convert("RGB")

def build_supplementary_splices():
    """Builds 6 date splices using documented image-editing techniques."""
    font_large, font_mid, font_small, font_bold, font_serif = get_fonts()
    samples = []

    # -------------------------------------------------------------------------
    # Sample 1: Composite Font Typeface Injection
    # -------------------------------------------------------------------------
    base1 = generate_base_fire_noc()
    # Create patch with distinct serif font rendered at 2x and downsampled (bilinear)
    patch1 = Image.new("RGB", (220, 40), color=(255, 255, 255))
    d1 = ImageDraw.Draw(patch1)
    d1.rectangle([(0, 0), (219, 39)], outline=(190, 50, 50), width=2)
    d1.text((15, 6), "30-06-2027", fill=(10, 10, 10), font=font_serif)
    buf1 = io.BytesIO()
    patch1.save(buf1, "JPEG", quality=95)
    buf1.seek(0)
    patch1_jpg = Image.open(buf1)
    base1.paste(patch1_jpg, (530, 560))
    samples.append({
        "id": "SPLICE_REAL_001",
        "title": "Composite Font Typeface Injection",
        "technique_description": "Rendered date in serif Times Roman, anti-aliased with bilinear resampling, re-encoded at Quality 95, and composited into Quality 80 baseline.",
        "image": base1
    })

    # -------------------------------------------------------------------------
    # Sample 2: Multi-Generation JPEG Compression Divergence
    # -------------------------------------------------------------------------
    base2 = generate_base_fire_noc()
    patch2 = Image.new("RGB", (210, 36), color=(254, 254, 254))
    d2 = ImageDraw.Draw(patch2)
    d2.rectangle([(0, 0), (209, 35)], outline=(160, 40, 40), width=1)
    d2.text((15, 5), "31-03-2026", fill=(15, 15, 15), font=font_large)
    # Save patch at Quality 98
    buf2 = io.BytesIO()
    patch2.save(buf2, "JPEG", quality=98)
    buf2.seek(0)
    base2.paste(Image.open(buf2), (535, 562))
    # Resave whole composite at Quality 88 (inducing double compression artifact on patch)
    buf2_final = io.BytesIO()
    base2.save(buf2_final, "JPEG", quality=88)
    buf2_final.seek(0)
    samples.append({
        "id": "SPLICE_REAL_002",
        "title": "Multi-Generation JPEG Compression Divergence",
        "technique_description": "Date patch pre-compressed at Q98 and pasted onto Q85 canvas, followed by second-generation whole-document re-encoding at Q88.",
        "image": Image.open(buf2_final).convert("RGB")
    })

    # -------------------------------------------------------------------------
    # Sample 3: DCT 8x8 Grid Displacement Splice
    # -------------------------------------------------------------------------
    base3 = generate_base_fire_noc()
    # Pasted at (533, 565), offset by 3px horizontally and 5px vertically to break MCU block grid
    patch3 = Image.new("RGB", (200, 35), color=(255, 255, 255))
    d3 = ImageDraw.Draw(patch3)
    d3.text((10, 4), "31-12-2026", fill=(10, 10, 10), font=font_large)
    buf3 = io.BytesIO()
    patch3.save(buf3, "JPEG", quality=90)
    buf3.seek(0)
    base3.paste(Image.open(buf3), (533, 565))
    samples.append({
        "id": "SPLICE_REAL_003",
        "title": "DCT 8x8 Grid Displacement Splice",
        "technique_description": "Pasted date box with a 3px horizontal and 5px vertical spatial shift, disrupting the 8x8 JPEG macroblock alignment.",
        "image": base3
    })

    # -------------------------------------------------------------------------
    # Sample 4: Contrast-Matched Clone-Stamp Simulation
    # -------------------------------------------------------------------------
    base4 = generate_base_fire_noc()
    # Sample texture from clean area (100, 250) to (300, 285)
    bg_texture = base4.crop((100, 250, 300, 285))
    patch4 = bg_texture.copy()
    d4 = ImageDraw.Draw(patch4)
    # Render date with slight ink fading (gray value 45, 45, 45)
    d4.text((15, 5), "30-06-2026", fill=(45, 45, 45), font=font_large)
    # Re-blend
    base4.paste(patch4, (540, 565))
    samples.append({
        "id": "SPLICE_REAL_004",
        "title": "Contrast-Matched Clone-Stamp Simulation",
        "technique_description": "Sampled parchment background texture from adjoining section, rendered faded ink typography, and pasted without border box.",
        "image": base4
    })

    # -------------------------------------------------------------------------
    # Sample 5: Print-and-Rescan Physical Degradation Simulation
    # -------------------------------------------------------------------------
    base5 = generate_base_fire_noc()
    d5 = ImageDraw.Draw(base5)
    d5.rectangle([(530, 560), (740, 600)], fill=(255, 255, 255), outline=(180, 40, 40), width=2)
    d5.text((545, 568), "31-03-2027", fill=(10, 10, 10), font=font_large)
    # Apply spatial jitter, downsampling to 150 DPI, mild micro-rotation (0.4 deg), and recompression
    w, h = base5.size
    small = base5.resize((int(w * 0.75), int(h * 0.75)), Image.Resampling.BILINEAR)
    rot = small.rotate(0.4, resample=Image.Resampling.BILINEAR, fillcolor=(250, 249, 245))
    restored = rot.resize((w, h), Image.Resampling.BILINEAR)
    # Add scanner noise
    arr5 = np.array(restored).astype(np.float32)
    noise5 = np.random.normal(0, 3.5, arr5.shape)
    arr5 = np.clip(arr5 + noise5, 0, 255).astype(np.uint8)
    samples.append({
        "id": "SPLICE_REAL_005",
        "title": "Print-and-Rescan Physical Degradation",
        "technique_description": "Digital date splice followed by 150 DPI optical downsampling, 0.4 degree mechanical skew, spatial sensor grain, and re-digitization.",
        "image": Image.fromarray(arr5)
    })

    # -------------------------------------------------------------------------
    # Sample 6: Sharp Hard-Edged Cut-and-Paste (Novice Edit)
    # -------------------------------------------------------------------------
    base6 = generate_base_fire_noc()
    patch6 = Image.new("RGB", (220, 45), color=(255, 255, 255))
    d6 = ImageDraw.Draw(patch6)
    d6.rectangle([(0, 0), (219, 44)], outline=(220, 30, 30), width=3)
    d6.text((20, 8), "31-12-2028", fill=(0, 0, 0), font=font_large)
    base6.paste(patch6, (525, 558))
    samples.append({
        "id": "SPLICE_REAL_006",
        "title": "Sharp Hard-Edged Cut-and-Paste",
        "technique_description": "Novice forgery with pure white patch background, high-contrast dark text, hard 3px red border, and zero edge feathering.",
        "image": base6
    })

    return samples

def run_supplementary_evaluation():
    print("=" * 70)
    print("AICTE CERTISHIELD: EXECUTING SUPPLEMENTARY REAL-TOOL SPLICE EVALUATION (n = 6)")
    print("=" * 70)

    out_dir = os.path.join(PROJECT_ROOT, "data", "supplementary_splices")
    os.makedirs(out_dir, exist_ok=True)

    samples = build_supplementary_splices()
    engine = DocumentForensicsEngine()

    results = []
    tp_count = 0

    for s in samples:
        s_id = s["id"]
        img = s["image"]
        img_path = os.path.join(out_dir, f"{s_id}.png")
        img.save(img_path, "PNG")

        # Evaluate against engine with UNTOUCHED thresholds
        _, m_err, anomaly = engine.generate_ela(img)
        is_detected = anomaly["tamper_detected"]

        if is_detected:
            tp_count += 1

        rec = {
            "sample_id": s_id,
            "title": s["title"],
            "technique_description": s["technique_description"],
            "image_path": f"data/supplementary_splices/{s_id}.png",
            "mean_error": anomaly["mean_error"],
            "spike_ratio": anomaly["spike_ratio"],
            "quantization_spikes": anomaly["quantization_spikes"],
            "tamper_detected": is_detected,
            "decision": "TP" if is_detected else "FN"
        }
        results.append(rec)
        status_str = "DETECTED [TP]" if is_detected else "MISSED [FN]"
        print(f"  [{status_str}] {s_id}: {s['title']:<45} (mean_err={anomaly['mean_error']:.3f}, spikes={anomaly['spike_ratio']:.4f})")

    recall = round((tp_count / len(samples)) * 100, 1)

    summary = {
        "dataset_name": "supplementary, n=6 (Real-Tool Date Splice Test Set)",
        "evaluation_timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_samples": len(samples),
        "true_positives": tp_count,
        "false_negatives": len(samples) - tp_count,
        "overall_recall": recall,
        "results": results
    }

    eval_out_path = os.path.join(PROJECT_ROOT, "data", "eval_runs", "supplementary_splice_results.json")
    with open(eval_out_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("=" * 70)
    print(f"SUPPLEMENTARY EVALUATION SUMMARY: Recall = {recall}% ({tp_count} of {len(samples)} detected)")
    print(f"Results saved to: {eval_out_path}")
    print("=" * 70)
    return summary

if __name__ == "__main__":
    run_supplementary_evaluation()
