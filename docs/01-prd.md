# PS#5 PRD: AI Application Validation and Document Authentication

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

## 0. Honest assessment

Idea rating: **7/10**. The source analysis scored it 8.6, which is self-assigned and too generous. It is still the best of the five problem statements for demo value if positioned as decision support.

| # | Weak point in the original plan | Design response |
|---|---|---|
| 1 | Self-graded evidence: you generate the data and tune the detector, so high accuracy proves little | Blind test set built by a teammate using techniques not tuned on. Report per-technique precision and recall plus false positives on degraded clean scans |
| 2 | ELA as headline. Unreliable on re-compressed or scanned PDFs | Headline is cross-document consistency, rules and duplicate detection. ELA, clone and metadata are supporting evidence with confidence labels |
| 3 | Metadata check is easy to strip; legitimate docs carry scanner or print-to-PDF producers | Weak signal only. Prefer incremental-save detection. Never a verdict alone |
| 4 | LayoutLMv3 is (as far as I know) English-pretrained and needs labeled fine-tuning | Template-anchored extraction. Optional vision-LLM fallback behind a flag. Test Surya on Devanagari early (uncertain) |
| 5 | "Under 2 seconds" claim is unlikely on CPU | Budget 5 to 10 seconds with a progress stepper; pre-cache the demo document |
| 6 | APH clause citations could not be verified | Citations are editable data with a verified flag |
| 7 | Dataset size inconsistent in source (60, 50, 90) | Standardize on 60 |
| 8 | "Enforcement engine" blocking deposits and intake is scope creep and legally loaded | System recommends, humans decide. Mocked flag for cross-PS effects |

## 1. Problem

During the annual EoA cycle, thousands of institutions upload land deeds, Fire Safety NOCs, architect and structural certificates, and bank FDR receipts. Scrutiny committees read these manually. Date edits, reused documents across sister institutions, and figures that disagree with the application form are hard to catch by eye. Regional-language scans are hard for central officers to read.

## 2. Users

| Persona | Goal | Pain today |
|---|---|---|
| Scrutiny Committee Member (primary) | Decide quickly whether a document is acceptable | Reads every page; cross-checks values by hand; cannot spot reuse across institutions |
| Institution Principal / compliance officer | Submit a clean application first time | Rejections arrive late and without clear reasons |
| AICTE Regional or Central Director | See which institutions and regions carry risk | No aggregated view; surprises surface late |

## 3. Goals and non-goals

**Goals (hackathon MVP)**
- G1: Reduce first-pass review of one document to about 2 minutes, with every flag tied to visible evidence and a rule.
- G2 (target, not yet proven): at least 85% recall on hard findings and at most 10% false-positive rate on clean documents (including degraded ones), measured on the blind set.
- G3: Every automated finding is explainable and overridable by a human.

**Non-goals**
- Verifying documents against live issuer systems (municipal, fire services). No public APIs exist for most of them.
- Legal determination of forgery. Output is risk evidence.
- Real integration with PS#1, #3, #4.
- Handling Aadhaar or APAAR data. Mobile apps. Payments.

## 4. Scope (MoSCoW)

| Priority | Items |
|---|---|
| Must | Upload with per-type checklist; OCR and field extraction for 4 document types; rule engine; form-vs-document cross-check; cross-institution duplicate detection; metadata, local-ELA and clone signals; split-screen review UI with bounding boxes; verdict and risk score; reviewer decision plus audit log; 3 roles; benchmark page |
| Should | Scan-quality handling that downgrades soft signals; institution pre-flight check; director risk radar; exportable findings report (PDF) |
| Could | Hindi UI labels; vision-LLM extraction fallback; duplicate-network graph |
| Won't (this cycle) | Live issuer verification; cross-PS enforcement; model fine-tuning |

## 5. Functional requirements

- FR-1: An institution user can create an application for an EoA cycle and enter form values (built-up area, intake, validity expectations).
- FR-2: The user uploads documents into typed slots (Fire NOC, Land Deed, Architect Certificate, Bank FDR). Unsupported types are rejected.
- FR-3: Each upload is processed asynchronously with visible progress: ingest, metadata, OCR, extraction, forensics, rules, scoring.
- FR-4: The system extracts structured fields per type (issue date, expiry date, survey number, area, registration number, FDR amount) with bounding box and OCR confidence.
- FR-5: The rule engine evaluates configurable rules and records pass or fail with rule code and citation.
- FR-6: The system compares extracted values against form values (area tolerance default 2%) and across documents in the same application.
- FR-7: The system detects reuse: near-duplicate page images (perceptual hash) and matching normalized keys (survey number plus village) across different institutions.
- FR-8: Soft forensic signals (incremental-save metadata, local ELA anomaly, font or stroke inconsistency, cloned seal) are recorded with score, bounding box and confidence label.
- FR-9: A verdict (verified, needs_review, flagged) and a 0 to 100 risk score are produced with contributing findings listed.
- FR-10: A scrutiny member can accept, request resubmission or reject a document, with a mandatory note when overriding the system.
- FR-11: A director can view portfolio risk by institution, region and finding type, and edit rule parameters.
- FR-12: All uploads, findings, decisions and rule edits are written to an append-only audit log.
- FR-13: A benchmark page shows the latest evaluation run per technique.

## 6. Non-functional requirements

- Performance: end-to-end processing of a 3-page document in 10 seconds or less on demo hardware (target; measure it).
- Explainability: no finding without evidence (bounding box, artifact image or rule reference).
- Offline: the demo runs with no internet. Models are cached locally.
- Security: role-based access, institution data isolation, signed file URLs, no document leaves the host by default.
- Reliability: a failed stage degrades the result (shown as such) instead of failing the document.
- Accessibility: severity is never conveyed by color alone.

## 7. Success metrics

| Metric | Target | Measured by |
|---|---|---|
| Recall on hard findings | 85% or higher | Blind set |
| False-positive rate on clean documents | 10% or lower, reported separately for degraded scans | Blind set |
| Time from upload to verdict | 10 s or lower | Timed runs |
| Findings with evidence attached | 100% | Automated check |

## 8. Assumptions and open questions

- Assumed: team of 4, 36-hour window.
- Assumed: APH annexure templates can be recreated faithfully enough. Open: which annexure formats the judges expect.
- Open: exact APH rules (expiry rules, area tolerance, FDR brackets). The 2% area tolerance comes from the source file; verify it.
