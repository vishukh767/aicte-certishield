# PS#5 TRD: AI Application Validation and Document Authentication

> **Project context (shared across all 6 files):** AICTE hackathon, Problem Statement #5. Institutions upload documents (Fire Safety NOC, Land Deed, Architect Certificate, Bank FDR) during the annual Extension of Approval (EoA) cycle. The system extracts fields, runs rule checks, cross-checks values against the application form and across documents, detects document reuse across institutions, runs soft forensic signals, and gives scrutiny officers a verdict plus visible evidence.
>
> **Sibling files:** 01-prd.md, 02-app-flow.md, 03-trd.md, 04-ui-ux-brief.md, 05-backend-schema.md, 06-implementation-plan.md
>
> **Locked decisions (do not contradict these in any file):**
> - Decision support, not adjudication. The system recommends, humans decide.
> - Hard findings (rule checks, form-vs-document, cross-document, duplicate reuse) vs soft signals (metadata, local ELA, font/stroke, clone). A soft signal is never a verdict on its own.
> - Template-anchored extraction over OCR output (Surya with Tesseract hin+eng fallback). No LayoutLMv3 fine-tuning.
> - Postgres only for the MVP: job queue via SKIP LOCKED, perceptual-hash lookup. No Redis, Qdrant or MinIO.
> - Dataset: 60 synthetic documents, 4 types, 30 clean (10 deliberately degraded) and 30 tampered, split into dev and blind sets.
> - Rule citations are data with a citation_verified flag. Treat every APH citation as unverified until checked against the real handbook.
> - Effects on PS#1, #3, #4 are a mocked status flag only.
> - Three roles: institution, scrutiny, director.
> - The demo must run offline.

## 1. Architecture

```
React SPA (Vite, TS, Tailwind)
   |  REST + SSE
FastAPI app  -- auth/RBAC, CRUD, file serving, SSE progress
   |
Postgres 16  -- data, job queue (SKIP LOCKED), audit log
   |
Worker process(es)
   ingest -> metadata -> scan quality -> OCR -> extract -> forensics -> rules -> dedupe -> score
   |
Local file store (pages, overlays, originals) behind a storage interface
```

Deliberate cuts versus the earlier stack idea: no Redis, Qdrant or MinIO for the MVP. Postgres handles the queue and perceptual-hash lookup. Fewer moving parts means fewer demo-day failures.

## 2. Stack

| Layer | Choice | Note |
|---|---|---|
| Backend | Python 3.11, FastAPI, SQLAlchemy, Alembic | |
| Queue | Postgres jobs table, SELECT ... FOR UPDATE SKIP LOCKED | Sufficient for demo load |
| PDF and imaging | PyMuPDF, pikepdf, OpenCV, Pillow, imagehash | |
| OCR | Surya (Indic) with Tesseract hin+eng fallback | Benchmark both on your samples in hours 0 to 3 |
| Frontend | React, Vite, TypeScript, Tailwind, shadcn/ui, TanStack Query, Recharts | Pages served as PNG with SVG overlays; avoids pdf.js coordinate mapping |
| Deploy | docker compose, models baked into image | Works offline |

## 3. Detection modules

Every module returns: code, score (0 to 1), severity, bounding box (page, x, y, w, h), evidence image path, confidence label (high, medium, low), and a plain-language message.

| Module | Method | Class | Known weakness |
|---|---|---|---|
| Rule checks | Deterministic over extracted fields (expired, missing, out of range) | Hard | Depends on extraction accuracy |
| Form-vs-document | Numeric and date comparison with tolerance | Hard | Same |
| Cross-document | Same field must agree across documents in one application | Hard | Same |
| Duplicate reuse | Page perceptual hash (Hamming distance 6 or lower) and normalized key match across institutions | Hard | Heavily re-scanned copies may evade the hash |
| Metadata | Producer and Creator strings, ModDate vs CreationDate, count of incremental updates (multiple %%EOF / xref sections) | Soft | Easily stripped; scanners add noise |
| Local ELA | Recompress each extracted field box and compare error level against the page median | Soft | Unreliable on re-compressed scans; downgrade with scan quality |
| Font and stroke consistency | Compare glyph height, stroke width, baseline of a field box against neighbouring text | Soft | Sensitive to OCR box accuracy |
| Clone detection | ORB keypoint matching between seal or signature regions inside and across documents | Soft | False matches on genuinely repeated stamps |

Local ELA (per field box, relative to the page) is preferred over global ELA because it should reduce false positives on noisy scans. This is a recommendation from general knowledge of the technique, not a tested result on your data. Test it.

## 4. Extraction

- Document type comes from the upload slot, with a keyword sanity check. No ML classifier.
- Each template has field anchors (label text plus relative zone). Extract by label proximity plus regex.
- Normalizers: dates in dd-mm-yyyy and variants including Devanagari digits; areas in sq m or sq ft converted to sq m; survey numbers stripped of punctuation and case.
- Every extracted field stores value, normalized value, bounding box, OCR confidence and method.
- Optional vision-LLM fallback behind a flag, off by default (sends document content off-host).

## 5. Rule engine

Rules are rows in the rules table, not code constants.

| rule_type | Params (summary) | Example |
|---|---|---|
| date_not_expired | field, reference date source | Fire NOC expiry not before EoA cycle start |
| numeric_tolerance | doc field, form field, tolerance fraction | Architect area vs form area within 2% |
| field_present | field list | Survey number must exist on Land Deed |
| cross_doc_equal | field, doc types | Plot area equal on deed and architect certificate |
| duplicate_across_institutions | match kind, threshold | Same deed page used by another institution |

Each rule carries severity, an optional citation and a citation_verified flag. The UI shows a "not verified" chip on unverified citations. Illustrative rule from the source analysis:

```
FLAG_EXPIRED        if expiry_date < eoa_cycle_start
FLAG_AREA_MISMATCH  if |doc_area - form_area| > 0.02 * form_area
VERIFIED            otherwise
```

## 6. Scoring (initial guess; calibrate on the dev split only)

- Scan quality factor q between 0.3 and 1.0, from DPI, blur (Laplacian variance) and estimated JPEG quality.
- Hard points per finding: critical 40, high 25, medium 10, low 3.
- Soft contribution: 25 multiplied by the noisy-OR of (score x weight x q) across soft signals.
- risk = min(100, hard points + soft contribution).
- Verdict: flagged if any critical hard finding or risk of 70 or more; needs_review if risk of 30 or more or any medium-or-higher finding; otherwise verified.
- Weights are guesses. Do not tune them on the blind set.

## 7. API surface

| Method and path | Purpose | Roles |
|---|---|---|
| POST /auth/login, GET /me | Auth | all |
| POST /applications, GET /applications, GET /applications/{id} | Application CRUD with filters (status, risk_min) | institution, scrutiny, director |
| POST /applications/{id}/documents | Multipart upload with doc_type | institution |
| GET /documents/{id}, /extractions, /findings | Results | scoped by role |
| GET /documents/{id}/pages/{n}.png | Page image | scoped by role |
| GET /documents/{id}/overlay/{n}?layer=ela or clone | Evidence overlays | scrutiny, director |
| GET /stream/documents/{id} | SSE progress events | scoped by role |
| POST /documents/{id}/decision | Accept, request resubmission, reject | scrutiny |
| GET and PATCH /rules | List and edit rules | director |
| GET /radar/summary | Portfolio aggregates | director |
| GET /eval/latest, POST /eval/run | Benchmark results and run | director |
| POST /demo/reset | Restore the demo dataset | director (demo mode only) |

## 8. Performance budget (targets, measure them)

- Ingest and rasterize: about 0.5 s per document.
- OCR: the dominant cost; unknown on your hardware (CPU estimate 3 to 6 s for 3 pages, uncertain).
- Forensics: 1 to 2 s.
- Rules and scoring: under 0.1 s.
- End-to-end target: 10 s or less for a 3-page document. Pre-cache demo documents.

## 9. Security and privacy

- JWT auth, role checks on every route, institution scoping on every query.
- Signed, expiring file URLs. Institution users can only fetch their own originals.
- Append-only audit log for uploads, findings, decisions and rule changes.
- Default mode makes no outbound calls with document content.
- Documents contain personal data (owner names, addresses). Apply purpose limitation and a retention setting. Not legal advice: check DPDP Act obligations before any real deployment.

## 10. Testing and evaluation

- Dataset: 4 document types, 60 documents. 30 clean (10 degraded to about 150 DPI with noise and skew) and 30 tampered (6 techniques x 5: date splice, font swap, cloned seal, altered area, cloned survey number, stripped-and-resaved metadata).
- Split: dev set for tuning; blind set generated by a different teammate, with at least 2 techniques not used on the dev set. Run the blind set once, near the end.
- Report per technique: precision, recall, plus false-positive rate on clean and on degraded clean.
- Unit tests for normalizers and each rule type. One end-to-end test per document type.
- Ground truth JSON per document:

```json
{
  "document_id": "SYNTH_FIRE_NOC_042",
  "template_type": "FIRE_SAFETY_NOC",
  "tampered": true,
  "tamper_techniques": ["FONT_INCONSISTENCY", "METADATA_MISMATCH"],
  "bounding_boxes": [
    {
      "label": "EXPIRY_DATE",
      "coordinates": {"xmin": 420, "ymin": 810, "xmax": 580, "ymax": 845},
      "extracted_text": "31-03-2026",
      "original_text": "31-03-2023"
    }
  ]
}
```
