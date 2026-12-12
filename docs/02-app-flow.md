# PS#5 App Flow: AI Application Validation and Document Authentication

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

## 1. Roles and entry points

| Role | Lands on | Can do |
|---|---|---|
| Institution | My Applications | Create application, upload documents, view own findings, resubmit |
| Scrutiny | Review Queue | View assigned applications, review documents, record decisions |
| Director | Risk Radar | View everything read-only, edit rules, run benchmark |

## 2. Primary flow

1. Institution logs in and creates an application for the current EoA cycle, entering form values.
2. Institution uploads each required document into its slot. A checklist shows slots as empty, processing, analyzed.
3. Server stores the file, computes sha256, rasterizes pages, and enqueues a job.
4. Worker runs the pipeline: metadata, scan quality, OCR, extraction, forensics, rules, duplicate check, scoring. Progress streams to the UI.
5. Institution sees a pre-flight summary: which items would likely be flagged and why (without the internal risk score).
6. Institution submits the application. Status moves to under_review.
7. Scrutiny member opens the Review Queue (sorted by risk) and opens a document in the split-screen viewer.
8. Member steps through findings (keyboard j/k), inspects evidence, compares extracted fields with form values, then records a decision.
9. If any document is rejected or resubmission is requested, the institution is notified and uploads a replacement (new version; old one kept).
10. When all documents are accepted, the application becomes cleared. The director radar updates throughout.

## 3. Pipeline sequence (what happens after upload)

```
upload -> store + sha256 -> rasterize pages (200 DPI) -> pHash per page -> scan quality
      -> metadata check -> OCR -> template extraction -> forensics (ELA, font/stroke, clone)
      -> rules + form-vs-doc + cross-doc -> duplicate check -> score + verdict -> notify (SSE)
```

Each stage reports start, finish and failure to the UI. A failed stage does not stop the pipeline; the result is marked partial.

## 4. State machines

**Document**
- Processing: uploaded, processing, analyzed (or failed).
- Review (after analysis): pending_review, accepted, resubmission_requested, rejected.
- A replacement upload creates a new document version.

**Application**
- draft, submitted, under_review, on_hold, cleared.
- on_hold is set by the system when any document has verdict flagged. It is advisory and is lifted by a reviewer.

## 5. Edge flows

- **Low scan quality** (below 150 DPI or heavy blur): soft forensic signals are downgraded and a banner explains that confidence is reduced. Rule and cross-check findings still run.
- **OCR cannot find a required field:** raise a missing_field finding (medium) and show the crop of the area where it was expected.
- **Processing stage crashes:** record the stage as failed, continue with remaining stages, show a partial-result badge.
- **Duplicate detected:** show the matched document in a side-by-side view. Institution names of other institutions are visible to scrutiny and director only.
- **Reviewer overrides a flagged verdict:** a note is required and the override is logged.
- **Unsupported or corrupt file:** reject at upload with a specific message.
- **Resubmission:** new version is analyzed from scratch; previous findings stay in history.

## 6. Screen-to-screen navigation

- Institution: Login -> My Applications -> Application detail (checklist, upload, pre-flight) -> Document detail (read-only findings).
- Scrutiny: Login -> Review Queue -> Document Review (split-screen) -> next document in queue.
- Director: Login -> Risk Radar -> Institution drill-down -> Document Review (read-only); also Rules and Benchmark screens.
