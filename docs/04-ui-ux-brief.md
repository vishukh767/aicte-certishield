# PS#5 UI/UX Design Brief: AI Application Validation and Document Authentication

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

**Stack for the frontend:** React, Vite, TypeScript, Tailwind, shadcn/ui, TanStack Query, Recharts. Pages are server-rendered PNGs with SVG overlays (no pdf.js).

## 1. Design principles

1. Evidence over assertion: every flag is one click from the proof.
2. The reviewer is in control: the system proposes, the human decides.
3. Honest confidence: low-confidence signals look quieter than hard findings.
4. Dense but calm: this is a work tool for people who review hundreds of documents.

## 2. Screens

| Screen | Purpose | Key elements |
|---|---|---|
| Login and role | Enter as one of 3 roles | Demo mode shows a one-click role switcher |
| Institution: My Applications | Track progress | Checklist of document slots, status chips, pre-flight summary, upload drop zones |
| Scrutiny: Review Queue | Prioritize work | Table sorted by risk, filters (type, verdict, region), verdict chips, time in queue |
| Document Review (hero) | Decide on a document | See section 3 |
| Director: Risk Radar | Portfolio view | Risk distribution, top finding types, institution table with drill-down, optional duplicate graph |
| Benchmark | Credibility | Per-technique precision and recall, confusion matrix, false positives on degraded scans, dataset description |
| Rules | Maintain rules | Editable table with citation and verified toggle |

## 3. Document Review layout (the hero screen)

- **Left, about 60% width:** page viewer with zoom and page strip. SVG bounding boxes on top. Layer toggles: Findings, ELA heatmap, Clone matches. Clicking a box selects its finding.
- **Right, about 40% width:** verdict header (verdict, risk score, scan-quality badge). Tabs below:
  - Findings: grouped by severity; each with message, evidence thumbnail, rule code and citation chip.
  - Fields: table of extracted value vs form value, diff highlight, OCR confidence.
  - History: versions and prior decisions.
- **Bottom bar:** Accept, Request resubmission, Reject, plus a note field. The note is mandatory when the decision opposes the verdict.
- **Keyboard:** j and k move between findings; a, r, x record decisions; e toggles the ELA layer.
- **Processing state:** a stepper (Ingest, Metadata, OCR, Extract, Forensics, Rules, Score) with elapsed time. Partial results appear as stages finish.

## 4. Visual language

- Tailwind and shadcn/ui, neutral background, Inter or similar sans, tabular numerals for figures.
- Severity palette: critical and high red, medium amber, low blue-grey, info grey. Each severity also has an icon and a text label (never color alone).
- Hard findings use solid boxes. Soft signals use dashed boxes plus a confidence label.
- Devanagari text must render correctly in the viewer and in the extracted-fields table. Use a Noto Sans Devanagari fallback.
- Empty states explain the next action. Error states name the failed stage and say what still worked.
- Unverified rule citations show a "not verified" chip.

## 5. Component inventory

Verdict chip, severity badge, confidence label, scan-quality badge, pipeline stepper, page viewer with SVG overlay, layer toggle group, finding card, field-diff row, decision bar, side-by-side duplicate viewer, upload drop zone with checklist, risk gauge, queue table, benchmark chart and confusion matrix.

## 6. States to design for each screen

- Loading and processing (partial results).
- Empty (no applications, no findings).
- Error (stage failed, upload rejected, network).
- Low-confidence (degraded scan banner).
- Read-only (director view of a document).

## 7. Copy tone

Plain, specific, non-accusatory. Example: "Expiry date region shows signs of local editing (medium confidence). Review the original." Avoid words such as "forged" or "fraud" in system text.

## 8. Accessibility

- Severity and verdict are conveyed by text and icon as well as color.
- Full keyboard operation of the review screen.
- Sufficient contrast for overlay boxes on both light scans and dark seals.
- Tables use proper headers; the page viewer has text alternatives for findings.

## 9. Demo-specific UI needs

- One-click role switcher and a "reset demo" control (demo mode only).
- Pre-cached demo documents so the processing stepper completes quickly.
- Benchmark page that is presentable on a projector: large numbers, clear labels, no scrolling.
