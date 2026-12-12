# AICTE CertiShield - Open Questions, Technical Assumptions & Frontend Verification

**Document Version:** 1.0.0 (Frontend v2 Architecture)  
**Context:** Modular Vanilla ES-Module Frontend (`static/v2/`)  
**Host Environment:** Offline-first regulatory prototype, local execution

---

## 1. Typography & Font Vendoring Status (Task A8)

- **Observed Machine State:** Neither `Inter.woff2` nor `JetBrainsMono.woff2` existed locally on the host machine filesystem prior to execution.
- **Active Fallback Mechanism:** `static/v2/css/app.css` defines `@font-face` rules pointing to `../vendor/fonts/Inter.woff2` and `../vendor/fonts/JetBrainsMono.woff2` with `local("Inter")` / `local("JetBrains Mono")` and graceful degradation to system font stacks:
  - Body / Headings: `"Inter", system-ui, "Segoe UI", sans-serif`
  - Monospace / Numerics: `"JetBrains Mono", ui-monospace, Consolas, monospace`
- **Offline Download Instructions for Air-Gapped / Disconnected Deployment:**
  1. On an internet-connected staging machine, download the pre-compiled WOFF2 font files:
     - Inter: `https://github.com/rsms/inter/releases/latest` (extract `Inter.woff2` or `InterVariable.woff2`)
     - JetBrains Mono: `https://github.com/JetBrains/JetBrainsMono/releases/latest` (extract `JetBrainsMono-Regular.woff2`, rename to `JetBrainsMono.woff2`)
  2. Create the destination directory:
     ```bash
     mkdir -p static/v2/vendor/fonts
     ```
  3. Transfer the files directly into:
     - `static/v2/vendor/fonts/Inter.woff2`
     - `static/v2/vendor/fonts/JetBrainsMono.woff2`
  4. The existing CSS `@font-face` definitions will immediately detect and bind these fonts without requiring any code modifications or bundler compilation.

---

## 2. End-to-End Automated Testing & Playwright Availability (Task C2)

- **Observed Environment:** The `playwright` Python package is not installed in the host environment (`ModuleNotFoundError: No module named 'playwright'`). In strict accordance with the Ground Rules ("No new dependencies"), Playwright was not installed.
- **Verification Protocol:** An end-to-end interactive manual verification checklist is documented in `docs/SMOKE_TEST_CHECKLIST.md` covering the 5 critical scrutiny pathways:
  1. Preset 1 loading, finding bounding box visualization, and ELA slider amplification.
  2. Statutory decision safety rail: attempt to accept a flagged document without a mandatory justification note is intercepted.
  3. Preset 2 duplicate document detection with draggable side-by-side comparison slider against the archive reference deed.
  4. Benchmark view telemetry verification: ensure numbers on the dashboard strictly match `GET /api/benchmark`.
  5. Upload Lab: drag-and-drop local file processing, real elapsed latency measurement, and seamless handoff to Cockpit.

---

## 3. Real Engine Signals vs. Scripted Presets (Task B1)

- **Empirical Findings Across the 4 Scenarios:**
  - **Preset 1 (`sample1_fire_noc_forged`)**:
    - *Real Engine Computed:* `mean_error = 0.7960`, `spike_ratio = 0.0024 > 0.0010`, `quantization_spikes = True`, `tamper_detected = True`.
    - *Scripted Config:* `forced_ela_tamper = True`.
    - *Status:* Both real engine and preset agreement; ELA genuinely flags the spliced date box.
  - **Preset 2 (`sample2_land_deed_reused`)**:
    - *Real Engine Computed:* `pHash = bd3b6b9cc0e03ec0`, Hamming distance to registered deed (`bd2f6a9cc0c03ee1`) is `6`.
    - *Scripted Config:* `forced_duplicate_match = True`, duplicate matched institution: `Navodaya Institute of Engineering (PID: 1-9901428)`.
    - *Status:* Distance of 6 exceeds default threshold $\le 5$ by 1 bit; scripted preset injects the matched duplicate violation for demonstration.
  - **Preset 3 (`sample3_blueprint_deficit`)**:
    - *Real Engine Computed:* Built-up area deficit is $9.3\%$ ($10,200\text{ m}^2$ vs declared $11,250\text{ m}^2$), exceeding the $2.0\%$ statutory threshold.
    - *Status:* Fully evaluated by statutory rules without forced ELA or duplicate overrides.
  - **Preset 4 (`sample4_clean_eoa`)**:
    - *Real Engine Computed:* Fully verified authentic scan, zero ELA spikes, zero duplicate matches, all APH rules pass.
- **Architectural Solution:**
  `backend/main.py` now captures and returns `scripted_preset: true` and `computed_signals` containing the raw engine outputs (`ela_mean_error`, `ela_spike_ratio`, `ela_quantization_spikes`, `ela_tamper_detected`, `perceptual_hash`, `duplicate_detected`). The Evidence tab in `views/cockpit.js` renders both side-by-side and displays a "Scripted demo scenario" badge.
