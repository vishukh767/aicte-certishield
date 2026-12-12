# AICTE CertiShield - Frontend v2 Review Manifest

This manifest indexes all source files comprising the AICTE CertiShield v2 modular frontend and associated backend verification extensions.

---

## 1. Core Shell & Router
- **`static/v2/index.html`**
  - *Reason:* Master single-page HTML shell with top navigation, tour bar, view mount point, and command palette hooks.
- **`static/v2/css/app.css`**
  - *Reason:* Pure offline CSS design system with design tokens, layout grid, duplicate comparison split divider, and modal dialogs.
- **`static/v2/js/main.js`**
  - *Reason:* Hash router, active view lifecycle manager, demo mode tour, and global navigation dispatcher.
  - *Functions:* `navigate()`, `toast()`, `startTour()`, `stopTour()`, `go()`, `renderTour()`
- **`static/v2/js/api.js`**
  - *Reason:* Unified backend API client wrapping fetch calls with error normalization and query param builder.
  - *Functions:* `call()`, `post()`, `toQuery()`, `api.samples()`, `api.analyze()`, `api.upload()`, `api.queue()`, `api.benchmark()`, `api.radar()`, `api.institutions()`, `api.institution()`, `api.rules()`, `api.freeze()`, `api.decide()`, `api.reset()`
- **`static/v2/js/palette.js`**
  - *Reason:* Global command palette modal (Ctrl+K) and keyboard shortcuts reference overlay (?).
  - *Functions:* `initPalette()`, `openPalette()`, `renderList()`, `highlight()`, `openHelp()`, `closeModal()`

---

## 2. Modular Views (`static/v2/js/views/`)
- **`static/v2/js/views/cockpit.js`**
  - *Reason:* Document forensics scrutiny workspace, ELA viewer, duplicate side-by-side comparison, statutory decision safety rails, and honesty audit display.
  - *Functions:* `mount()`, `render()`, `panel()`, `wire()`, `freezeAction()`, `select()`, `setEla()`, `setTab()`, `zoom()`, `decide()`, `loadData()`, `load()`, `onKey()`, `unmount()`
- **`static/v2/js/views/queue.js`**
  - *Reason:* Prioritized scrutiny review queue, sortable table, multi-parameter filtering, arrow-key navigation, and hover signal previews.
  - *Functions:* `mount()`, `loadData()`, `sortAndRender()`, `renderTable()`, `wireTable()`, `highlightSelected()`, `openSelected()`, `onKey()`, `unmount()`
- **`static/v2/js/views/benchmark.js`**
  - *Reason:* Synthetic benchmark validation telemetry dashboard with honesty banner, dev/holdout toggle, confusion matrix, per-technique table, and documented misses audit.
  - *Functions:* `mount()`, `loadData()`, `render()`, `unmount()`
- **`static/v2/js/views/radar.js`**
  - *Reason:* Directorate risk radar with portfolio KPIs, interactive inline SVG regional distribution bar chart with click-through queue filtering, and active hold notices list.
  - *Functions:* `mount()`, `loadData()`, `render()`, `wireClicks()`, `unmount()`
- **`static/v2/js/views/institution.js`**
  - *Reason:* Institutional dossier viewer with search, land/infrastructure statutory metrics, faculty cadre ratio, simulated federated vault slots, and hold dispatch.
  - *Functions:* `mount()`, `searchInstitutions()`, `renderResults()`, `loadDossier()`, `renderDossier()`, `unmount()`
- **`static/v2/js/views/rules.js`**
  - *Reason:* APH 2024-25 statutory rules handbook table displaying provisional regulatory criteria, tolerance margins, and repository source references.
  - *Functions:* `mount()`, `loadData()`, `render()`, `unmount()`
- **`static/v2/js/views/lab.js`**
  - *Reason:* Drag-and-drop document upload lab with 25 MB client-side validation, real processing latency measurement, and cockpit handoff.
  - *Functions:* `mount()`, `handleFile()`, `renderResult()`, `unmount()`

---

## 3. Backend Honesty Fix & Integration
- **`backend/main.py`**
  - *Reason:* Updated `POST /api/analyze/sample/{sample_id}` to compute and attach unforced real engine signals (`computed_signals`) alongside `scripted_preset: true`.
  - *Functions:* `analyze_sample()`
- **`backend/concurrency_check.py`**
  - *Reason:* Standard-library-only automated concurrency audit script sending 20 parallel uploads to `/api/analyze/upload` and measuring p50/p95 latency and peak client memory.
  - *Functions:* `run_concurrency_audit()`
- **`backend/test_api_endpoints.py`**
  - *Reason:* Expanded 28-test verification suite covering API routes, raw prediction reconciliation, pHash transformations, C1 static hygiene, v2 modular assets, and preset honesty signals.
  - *Tests:* Tests 01–28

---

## 4. Documentation & Verification
- **`docs/OPEN_QUESTIONS_FRONTEND.md`**
  - *Reason:* Technical assumptions, font vendoring instructions, Playwright offline state, and real vs. scripted signals audit.
- **`docs/SMOKE_TEST_CHECKLIST.md`**
  - *Reason:* Step-by-step manual smoke test procedure covering all 5 critical user journeys.
- **`docs/CHANGELOG_FRONTEND.md`**
  - *Reason:* Comprehensive task-by-task engineering log with raw terminal outputs and design decisions.
