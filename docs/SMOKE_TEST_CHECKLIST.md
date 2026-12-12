# AICTE CertiShield - Frontend v2 Manual Smoke Test Checklist (Task C2)

**Document Version:** 1.0.0  
**Target Environment:** Local offline runner (`http://127.0.0.1:8000/static/v2/index.html`)

This checklist verifies the 5 primary user and reviewer scrutiny flows in the new frontend.

---

### Step 1: Preset 1 Scrutiny & Finding Bounding Boxes
- **Action:** Open `http://127.0.0.1:8000/static/v2/index.html`. Preset 1 (`Municipal Fire Safety NOC`) is loaded by default.
- **Expected Visual State:**
  - Verdict chip displays `FLAGGED [!]` with an integrity score of `25.0 / 100`.
  - A red rectangle (`<rect class="hard">`) is visible over the date field on the document scan.
  - Clicking the red box or selecting the finding in the Findings list highlights the bounding box.
  - Raising the ELA opacity slider to `80%` lights up the spliced date region in high-contrast cyan/red.

### Step 2: Statutory Decision Safety Rail Enforcement
- **Action:**
  - With Preset 1 loaded (`FLAGGED`), leave the justification note textarea empty.
  - Click `Accept document [a]` or press `a` on the keyboard.
- **Expected Outcome:**
  - Action is blocked immediately.
  - Textarea is focused and red error message appears: `"Accepting a flagged document requires a mandatory justification note."`
  - Zero decision record is accepted by `/api/decision`.
  - Enter a valid note (e.g. `"Confirmed via municipal record"`) and click `Accept document [a]`: decision succeeds with green confirmation message.

### Step 3: Preset 2 Duplicate Document & Draggable Comparison Slider
- **Action:**
  - Click `Preset 2` (`Agricultural Land Conversion Order`) or press `Ctrl+K` -> select `Preset 2`.
- **Expected Visual State:**
  - Warning banner appears: `Duplicate Matched • Reference: Navodaya Institute of Engineering (PID: 1-9901428)`.
  - Side-by-side comparison slider is displayed with a draggable vertical divider.
  - Dragging the divider left and right smoothly resizes the submitted document on the left and the archive reference on the right.
  - Evidence tab shows: `Duplicate status: Matched` alongside the `Scripted demo scenario` badge.

### Step 4: Synthetic Benchmark Telemetry Integrity
- **Action:**
  - Click `Benchmark` in the top navigation bar or press `Ctrl+K` -> type `Benchmark`.
- **Expected Visual State:**
  - Top warning banner is present: `"Internal synthetic benchmark. Holdout n=30. Hard cases were hand-authored. Not an estimate of field performance."`
  - Headline card displays Holdout Accuracy: `90.0%`, Precision: `92.9%`, Recall: `86.7%`, F1: `89.7%`.
  - Wilson 95% CI displays: `[74.4%, 96.5%]`.
  - Confusion matrix shows: $\text{TP}=13,\; \text{FP}=1,\; \text{FN}=2,\; \text{TN}=14$.
  - Toggling to `Dev Split` updates headline numbers to: `100.0%` Accuracy, $\text{TP}=15,\; \text{FP}=0,\; \text{FN}=0,\; \text{TN}=15$.
  - Per-technique table displays all 5 techniques with TP, FP, FN, TN, and n.
  - Verified that all numbers match `data/eval_runs/benchmark_results.json` directly.

### Step 5: Upload Lab & Real Latency Measurement
- **Action:**
  - Click `Upload Lab` in the top navigation bar (`#lab`).
  - Drag and drop or browse to select `aicte_certishield/samples/sample1_fire_noc_forged.png`.
  - Click `Run Forensic & Statutory Analysis`.
- **Expected Visual State:**
  - Processing completes locally with real elapsed latency displayed (e.g. `Elapsed: ~180-240 ms`).
  - Integrity score and overall verdict are rendered.
  - Clicking `Open Result in Scrutiny Cockpit` transitions to `#cockpit` with the uploaded document loaded into the viewport.
