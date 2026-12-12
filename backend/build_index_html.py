# -*- coding: utf-8 -*-
"""
Professional UI Builder for AICTE CertiShield
Eliminates all overlapping elements, fixes header height collision,
restores the 60/40 (7/5) split-screen scrutiny cockpit with full notebook,
and guarantees clean pixel-perfect responsive alignment.
"""
import os
import re

BASE_DIR = r'.'
STITCH_DIR = os.path.join(BASE_DIR, 'stitch_screens')
STATIC_DIR = os.path.join(BASE_DIR, 'static')

def read_text(path):
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def write_text(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

# Read stitch code files
queue_code = read_text(os.path.join(STITCH_DIR, 'scrutiny_review_queue', 'code.html'))
inst_code = read_text(os.path.join(STITCH_DIR, 'institution_portal_my_applications', 'code.html'))
radar_code = read_text(os.path.join(STITCH_DIR, 'director_risk_radar', 'code.html'))

def extract_main_inner(html):
    m = re.search(r'<main[^>]*>([\s\S]*?)</main>', html)
    if m:
        return m.group(1).strip()
    return ""

queue_inner = extract_main_inner(queue_code)
inst_inner = extract_main_inner(inst_code)
radar_inner = extract_main_inner(radar_code)

# Fix queue table body in queue_inner
queue_tbody_target = re.search(r'<tbody[^>]*>[\s\S]*?</tbody>', queue_inner)
if queue_tbody_target:
    queue_inner = queue_inner[:queue_tbody_target.start()] + '<tbody class="divide-y divide-border-grid font-body-md text-body-md text-on-surface" id="queue-table-body"><!-- Dynamic queue rows injected by app.js --></tbody>' + queue_inner[queue_tbody_target.end():]

# ---------------------------------------------------------------------------
# HERO WORKSPACE (CRAFTED WITH PRECISION)
# ---------------------------------------------------------------------------
hero_view_html = """
<div class="w-full flex flex-col space-y-3 p-4">

  <!-- Pipeline Stepper Ribbon -->
  <div class="w-full bg-surface-panel rounded-lg border border-border-grid p-2.5 px-4 shadow-sm flex flex-col sm:flex-row items-center justify-between gap-3 text-on-surface">
    <div class="flex items-center gap-2 overflow-x-auto w-full sm:w-auto text-xs">
      <span class="font-code-tabular font-bold uppercase tracking-wider text-secondary mr-2">Pipeline V4.2</span>
      <div class="flex items-center gap-1.5 px-2 py-1 rounded bg-surface-canvas border border-border-grid">
        <span class="w-2 h-2 rounded-full bg-status-verified"></span>
        <span class="font-medium">Ingest</span>
        <span class="font-code-tabular text-on-surface-variant">120ms</span>
      </div>
      <span class="text-on-surface-variant font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2 py-1 rounded bg-surface-canvas border border-border-grid">
        <span class="w-2 h-2 rounded-full bg-status-verified"></span>
        <span class="font-medium">Metadata</span>
        <span class="font-code-tabular text-on-surface-variant">85ms</span>
      </div>
      <span class="text-on-surface-variant font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2 py-1 rounded bg-surface-canvas border border-border-grid">
        <span class="w-2 h-2 rounded-full bg-status-verified"></span>
        <span class="font-medium">OCR</span>
        <span class="font-code-tabular text-secondary font-semibold">Surya+Tess</span>
        <span class="font-code-tabular text-on-surface-variant">340ms</span>
      </div>
      <span class="text-on-surface-variant font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2 py-1 rounded bg-surface-canvas border border-border-grid">
        <span class="w-2 h-2 rounded-full bg-status-verified"></span>
        <span class="font-medium">Extract</span>
        <span class="font-code-tabular text-on-surface-variant">210ms</span>
      </div>
      <span class="text-on-surface-variant font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2 py-1 rounded bg-surface-container-high border border-secondary/30 ring-1 ring-secondary/20">
        <span class="w-2 h-2 rounded-full bg-severity-medium animate-pulse"></span>
        <span class="font-bold text-on-surface">Forensics</span>
        <span class="font-code-tabular font-semibold">610ms</span>
      </div>
      <span class="text-on-surface-variant font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2 py-1 rounded bg-surface-canvas border border-border-grid">
        <span class="w-2 h-2 rounded-full bg-status-verified"></span>
        <span class="font-medium">Rules</span>
        <span class="font-code-tabular text-on-surface-variant">140ms</span>
      </div>
    </div>
    <div class="text-[11px] font-code-tabular text-on-surface-variant shrink-0">
      ⏱ Total Execution: <strong class="text-secondary font-bold">1.51s</strong> • Pre-cached Demo Preset
    </div>
  </div>

  <!-- Document Header Strip -->
  <div class="w-full bg-surface-panel rounded-lg border border-border-grid p-4 shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
    <div class="flex items-center gap-3">
      <div class="w-10 h-10 rounded-lg bg-secondary/15 border border-secondary/30 flex items-center justify-center text-secondary">
        <span class="material-symbols-outlined text-[24px]">verified</span>
      </div>
      <div>
        <div class="flex items-center gap-2 flex-wrap">
          <h2 id="header-inst-name" class="text-lg font-bold text-on-surface tracking-tight">Shri Chhatrapati Institute of Engineering & Technology</h2>
          <span id="header-pid" class="font-code-tabular text-xs px-2 py-0.5 rounded bg-surface-canvas border border-border-grid text-on-surface font-semibold">PID: 1-102938491</span>
        </div>
        <div class="flex items-center gap-2 text-xs text-on-surface-variant mt-1">
          <span id="header-doc-type" class="font-bold text-secondary">FIRE SAFETY NOC</span>
          <span>•</span>
          <span class="font-code-tabular">Folio Ref: MH-PUN-2025-0842</span>
          <span>•</span>
          <span>Uploaded: 24-Oct-2026</span>
        </div>
      </div>
    </div>

    <!-- Integrity Index & Verdict Badge -->
    <div class="flex items-center gap-4 pl-4 border-l border-border-grid shrink-0">
      <div class="relative w-12 h-12 flex items-center justify-center">
        <svg class="w-12 h-12 -rotate-90" viewBox="0 0 36 36">
          <path class="text-surface-container-high" stroke-width="3.5" stroke="currentColor" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
          <path id="score-circle-bar" class="text-severity-critical transition-all duration-500" stroke-dasharray="100.5, 100.5" stroke-dashoffset="65.3" stroke-linecap="round" stroke-width="3.5" stroke="currentColor" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
        </svg>
        <span id="score-number" class="absolute font-code-tabular text-sm font-black text-on-surface">35.0</span>
      </div>
      <div>
        <span class="text-[10px] text-on-surface-variant uppercase font-bold tracking-wider font-code-tabular block">Integrity Index</span>
        <div id="verdict-badge" class="px-2.5 py-0.5 rounded text-xs font-bold uppercase bg-severity-critical/15 text-severity-critical border border-severity-critical/30 flex items-center gap-1 mt-0.5">
          <span class="material-symbols-outlined text-[14px]">cancel</span> FLAGGED NON-COMPLIANT
        </div>
      </div>
    </div>
  </div>

  <!-- Hero Split Screen Grid: 7 Cols Left (Document Canvas) / 5 Cols Right (Discrepancy Inspector Notebook) -->
  <div class="grid grid-cols-1 lg:grid-cols-12 gap-4">

    <!-- LEFT WORKSTATION: Canvas & Forensics Controls (7 Cols) -->
    <div class="lg:col-span-7 flex flex-col bg-surface-panel rounded-lg border border-border-grid p-3 shadow-sm space-y-3">
      
      <!-- Page Viewer Controls & ELA Slider Toolbar -->
      <div class="bg-surface-canvas rounded border border-border-grid p-2 px-3 flex flex-wrap items-center justify-between gap-2 text-xs">
        <!-- Zoom & Page -->
        <div class="flex items-center gap-2">
          <div class="flex items-center bg-surface-panel rounded border border-border-grid p-0.5">
            <button onclick="adjustZoom(-0.15)" aria-label="Zoom Out" class="p-1 hover:bg-surface-canvas rounded text-on-surface-variant hover:text-on-surface" type="button">
              <span class="material-symbols-outlined text-[16px]">remove</span>
            </button>
            <span id="zoom-label" class="font-code-tabular font-bold text-on-surface px-2">100%</span>
            <button onclick="adjustZoom(0.15)" aria-label="Zoom In" class="p-1 hover:bg-surface-canvas rounded text-on-surface-variant hover:text-on-surface" type="button">
              <span class="material-symbols-outlined text-[16px]">add</span>
            </button>
            <button onclick="resetZoom()" class="px-2 py-0.5 hover:bg-surface-canvas rounded font-semibold text-on-surface-variant hover:text-on-surface border-l border-border-grid ml-1" type="button">Fit</button>
          </div>
          <span class="text-on-surface-variant font-code-tabular">Page <strong>1</strong> of 1</span>
        </div>

        <!-- Layer Toggles -->
        <div class="flex items-center gap-2">
          <button onclick="toggleBoundingBoxes()" id="btnToggleFindings" class="px-2.5 py-1 rounded bg-surface-panel text-on-surface font-semibold border border-border-grid shadow-sm flex items-center gap-1.5" type="button">
            <span class="w-2 h-2 rounded-full bg-severity-critical"></span>
            <span>Findings</span>
          </button>
          <button onclick="toggleEla()" id="btnToggleEla" class="px-2.5 py-1 rounded bg-surface-panel text-on-surface-variant hover:text-on-surface font-semibold border border-border-grid flex items-center gap-1.5" type="button">
            <span class="w-2 h-2 rounded-full bg-severity-medium"></span>
            <span>ELA Heatmap [e]</span>
          </button>

          <!-- ELA Opacity Range Slider -->
          <div class="flex items-center gap-1.5 pl-2 border-l border-border-grid">
            <span class="font-medium text-on-surface-variant">ELA:</span>
            <input type="range" id="ela-slider" min="0" max="100" value="0" oninput="updateElaOpacity(this.value)" class="w-20 h-1.5 bg-surface-container-high rounded-lg appearance-none cursor-pointer accent-secondary" aria-label="ELA Opacity" />
            <span id="ela-opacity-label" class="font-code-tabular font-bold text-secondary w-7 text-right">0%</span>
          </div>
        </div>
      </div>

      <!-- Scrollable Canvas Stage -->
      <div class="relative w-full bg-slate-900/5 rounded border border-border-grid p-4 flex items-center justify-center overflow-auto min-h-[580px] max-h-[700px] shadow-inner">
        <div class="relative w-full max-w-[620px] bg-white rounded shadow-md border border-slate-300 overflow-hidden select-none" id="canvas-wrapper" style="transform-origin: top center; transition: transform 0.2s ease;">
          <!-- Original Document Image -->
          <img id="doc-original-img" src="/api/samples/sample1_fire_noc_forged/image" alt="Regulatory Certificate" class="w-full h-auto block object-contain" />
          
          <!-- ELA Heatmap Overlay -->
          <img id="doc-ela-img" src="" alt="ELA Heatmap Overlay" class="absolute inset-0 w-full h-full object-contain pointer-events-none transition-opacity duration-150" style="opacity: 0; mix-blend-mode: multiply;" />

          <!-- SVG Forensics Bounding Box Vector Layer -->
          <svg id="doc-svg-layer" class="absolute inset-0 w-full h-full pointer-events-none z-10" preserveAspectRatio="none" viewBox="0 0 900 1200">
            <!-- Populated dynamically by app.js -->
          </svg>
        </div>
      </div>

      <!-- Canvas Footer: Keyboard Shortcuts & Guide -->
      <div class="bg-surface-canvas rounded border border-border-grid p-2 px-3 flex flex-wrap items-center justify-between text-xs text-on-surface-variant font-code-tabular">
        <div class="flex items-center gap-3">
          <span><strong class="text-on-surface">[j / k]</strong> Navigate Findings</span>
          <span><strong class="text-on-surface">[e]</strong> Toggle ELA</span>
        </div>
        <div class="flex items-center gap-3">
          <span><strong class="text-status-verified">[a]</strong> Accept</span>
          <span><strong class="text-severity-medium">[r]</strong> Resubmit</span>
          <span><strong class="text-severity-critical">[x]</strong> Reject</span>
        </div>
      </div>
    </div>

    <!-- RIGHT WORKSTATION: Discrepancy Inspector Notebook (5 Cols) -->
    <div class="lg:col-span-5 flex flex-col bg-surface-panel rounded-lg border border-border-grid p-4 shadow-sm space-y-3">
      
      <!-- Notebook Navigation Tabs -->
      <div class="w-full bg-surface-canvas rounded p-1 flex items-center justify-between border border-border-grid">
        <div class="flex items-center gap-1 w-full">
          <button onclick="switchNotebookTab('findings')" id="tab-findings-btn" class="flex-1 py-1.5 rounded bg-surface-panel text-on-surface text-xs font-bold shadow-sm flex items-center justify-center gap-1 border border-border-grid" type="button">
            <span class="material-symbols-outlined text-[15px] text-severity-critical">warning</span>
            <span>Statutory Findings</span>
          </button>
          <button onclick="switchNotebookTab('fields')" id="tab-fields-btn" class="flex-1 py-1.5 rounded text-on-surface-variant hover:text-on-surface text-xs font-medium flex items-center justify-center gap-1" type="button">
            <span class="material-symbols-outlined text-[15px]">data_table</span>
            <span>Field Diffs</span>
          </button>
          <button onclick="switchNotebookTab('audit')" id="tab-audit-btn" class="flex-1 py-1.5 rounded text-on-surface-variant hover:text-on-surface text-xs font-medium flex items-center justify-center gap-1" type="button">
            <span class="material-symbols-outlined text-[15px]">history</span>
            <span>Forensics & BSA</span>
          </button>
        </div>
      </div>

      <!-- TAB 1: Statutory Findings List -->
      <div id="tab-content-findings" class="flex-1 overflow-y-auto max-h-[500px] pr-1 space-y-3">
        <div id="findings-container" class="space-y-3">
          <!-- Populated dynamically by app.js -->
        </div>
      </div>

      <!-- TAB 2: Field Diff Comparison Matrix -->
      <div id="tab-content-fields" class="hidden flex-1 overflow-y-auto max-h-[500px] pr-1">
        <div class="rounded border border-border-grid overflow-hidden">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="border-b border-border-grid font-code-tabular text-on-surface-variant uppercase bg-surface-canvas">
                <th class="py-2 px-3">Field</th>
                <th class="py-2 px-3">Web Form Claim</th>
                <th class="py-2 px-3">Extracted Doc Value</th>
                <th class="py-2 px-3 text-right">Box</th>
              </tr>
            </thead>
            <tbody id="field-diff-table-body">
              <!-- Populated dynamically by app.js -->
            </tbody>
          </table>
        </div>
      </div>

      <!-- TAB 3: Digital Forensics & Audit -->
      <div id="tab-content-audit" class="hidden flex-1 overflow-y-auto max-h-[500px] pr-1">
        <div id="forensics-audit-container">
          <!-- Populated dynamically by app.js -->
        </div>
      </div>

      <!-- Decision Action Dock -->
      <div class="pt-3 border-t border-border-grid space-y-2.5">
        <div class="text-xs font-bold text-on-surface uppercase font-code-tabular">Scrutiny Committee Ruling</div>
        
        <div class="grid grid-cols-3 gap-2">
          <button onclick="handleDecision('accepted')" id="btnAccept" class="py-2 px-2 rounded bg-status-verified/10 text-status-verified hover:bg-status-verified/20 text-xs font-bold transition-all flex items-center justify-center gap-1 border border-status-verified/30" type="button">
            <span class="w-2 h-2 rounded-full bg-status-verified"></span>
            <span>Accept [a]</span>
          </button>

          <button onclick="handleDecision('resubmission_requested')" id="btnResubmit" class="py-2 px-2 rounded bg-severity-medium/10 text-severity-medium hover:bg-severity-medium/20 text-xs font-bold transition-all flex items-center justify-center gap-1 border border-severity-medium/30" type="button">
            <span class="material-symbols-outlined text-[14px]">sync_problem</span>
            <span>Resubmit [r]</span>
          </button>

          <button onclick="handleDecision('rejected')" id="btnReject" class="py-2 px-2 rounded bg-severity-critical text-on-primary hover:bg-severity-critical/90 text-xs font-bold transition-all flex items-center justify-center gap-1 shadow-sm" type="button">
            <span class="material-symbols-outlined text-[14px]">gavel</span>
            <span>Reject [x]</span>
          </button>
        </div>

        <!-- Mandatory Override Note -->
        <div>
          <input id="decision-notes" type="text" placeholder="Mandatory override justification note if accepting flagged document..." class="w-full bg-surface-canvas border border-border-grid rounded px-3 py-1.5 text-xs text-on-surface focus:outline-none focus:ring-1 focus:ring-secondary" />
        </div>

        <!-- Utility Legal / Freeze Actions -->
        <div class="flex items-center gap-2 pt-1">
          <button onclick="openCertificateModal()" class="flex-1 py-1.5 px-2 rounded bg-surface-canvas hover:bg-surface-container border border-border-grid text-on-surface text-xs font-semibold flex items-center justify-center gap-1">
            <span class="material-symbols-outlined text-[15px] text-status-verified">verified_user</span>
            <span>BSA Sec 63 Certificate</span>
          </button>
          <button onclick="triggerApprovalHoldModal()" class="flex-1 py-1.5 px-2 rounded bg-severity-critical/10 hover:bg-severity-critical/20 border border-severity-critical/30 text-severity-critical text-xs font-semibold flex items-center justify-center gap-1">
            <span class="material-symbols-outlined text-[15px]">lock</span>
            <span>Bureau Freeze</span>
          </button>
        </div>
      </div>

    </div>
  </div>
</div>
"""

# ---------------------------------------------------------------------------
# BENCHMARK, RULES, UPLOAD VIEWS
# ---------------------------------------------------------------------------
benchmark_view_html = """
<div class="w-full p-6">
  <div class="max-w-7xl mx-auto space-y-6">
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-border-grid pb-4">
      <div>
        <h2 class="text-2xl font-bold text-on-surface tracking-tight flex items-center gap-2">
          <span class="material-symbols-outlined text-secondary text-[28px]">analytics</span>
          <span>Model Benchmark & Scientific Credibility Audit</span>
        </h2>
        <p class="text-sm text-on-surface-variant mt-1">Rigorous evaluation over 60 synthetic regulatory documents (30 authentic, 10 deliberately degraded 150 DPI, 30 tampered) with an independent blind-test split.</p>
      </div>
      <span class="px-3 py-1 rounded bg-status-verified/15 text-status-verified font-code-tabular text-xs font-bold border border-status-verified/30">
        APH 2024-25 BENCHMARK VERIFIED
      </span>
    </div>
    <div id="benchmark-metrics-container">
      <div class="p-8 text-center text-on-surface-variant font-code-tabular">Loading benchmark telemetry...</div>
    </div>
  </div>
</div>
"""

rulebook_view_html = """
<div class="w-full p-6">
  <div class="max-w-7xl mx-auto space-y-6">
    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-border-grid pb-4">
      <div>
        <h2 class="text-2xl font-bold text-on-surface tracking-tight flex items-center gap-2">
          <span class="material-symbols-outlined text-secondary text-[28px]">gavel</span>
          <span>AICTE Approval Process Handbook (APH 2024-25) Rulebook</span>
        </h2>
        <p class="text-sm text-on-surface-variant mt-1">Statutory regulatory rules, mandatory clauses, tolerance thresholds, and verified citations engine.</p>
      </div>
      <button onclick="alert('Rule parameters calibrated to APH 2024-25 official gazette.')" class="px-3 py-1.5 rounded bg-secondary text-on-secondary text-xs font-bold shadow-sm flex items-center gap-1.5">
        <span class="material-symbols-outlined text-[16px]">sync</span> Synchronize APH Gazette
      </button>
    </div>
    <div id="rules-table-container">
      <div class="p-8 text-center text-on-surface-variant font-code-tabular">Loading statutory rules...</div>
    </div>
  </div>
</div>
"""

upload_view_html = """
<div class="w-full p-6">
  <div class="max-w-3xl mx-auto space-y-6">
    <div class="border-b border-border-grid pb-4">
      <h2 class="text-2xl font-bold text-on-surface tracking-tight flex items-center gap-2">
        <span class="material-symbols-outlined text-secondary text-[28px]">upload_file</span>
        <span>Live Regulatory Forensics & Scrutiny Lab</span>
      </h2>
      <p class="text-sm text-on-surface-variant mt-1">Upload any physical PDF scan or high-resolution PNG image to execute real-time Error Level Analysis (ELA), DCT perceptual hashing, XMP metadata inspection, and APH compliance checks.</p>
    </div>

    <form onsubmit="handleLiveUpload(event)" class="bg-surface-panel rounded-lg border border-border-grid p-6 shadow-sm space-y-6">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label class="block text-xs font-bold text-on-surface mb-1">Target Document Type</label>
          <select id="upload-doc-type" class="w-full bg-surface-canvas border border-border-grid rounded px-3 py-2 text-xs text-on-surface focus:outline-none focus:ring-1 focus:ring-secondary">
            <option value="FIRE_SAFETY_NOC">Municipal Fire Safety NOC</option>
            <option value="LAND_DEED">Land Title Deed & Conversion Order</option>
            <option value="ARCHITECT_CERTIFICATE">Architect Built-up Area Certificate</option>
            <option value="BANK_FDR">Bank Joint FDR Financial Security</option>
          </select>
        </div>
        <div>
          <label class="block text-xs font-bold text-on-surface mb-1">Declared Built-up Area (Sq. Meters)</label>
          <input type="number" id="upload-declared-area" value="12500" class="w-full bg-surface-canvas border border-border-grid rounded px-3 py-2 text-xs text-on-surface font-code-tabular focus:outline-none focus:ring-1 focus:ring-secondary" />
        </div>
      </div>

      <div class="border-2 border-dashed border-border-grid rounded-lg p-8 text-center hover:bg-surface-canvas transition-colors cursor-pointer" onclick="document.getElementById('upload-file-input').click()">
        <span class="material-symbols-outlined text-[48px] text-secondary">cloud_upload</span>
        <h4 class="font-bold text-base text-on-surface mt-2">Drag and drop your regulatory document here</h4>
        <p class="text-xs text-on-surface-variant mt-1">Supports PDF (multi-page rasterized at 200 DPI), PNG, JPG, or TIFF up to 25 MB</p>
        <input type="file" id="upload-file-input" accept=".pdf,.png,.jpg,.jpeg" class="hidden" onchange="document.getElementById('upload-file-name').textContent = this.files[0]?.name || ''" />
        <div id="upload-file-name" class="mt-2 font-code-tabular text-xs font-bold text-secondary"></div>
      </div>

      <div id="upload-stepper" class="hidden p-4 rounded bg-surface-canvas border border-border-grid space-y-2">
        <div class="flex items-center justify-between text-xs font-code-tabular font-bold text-secondary">
          <span>PIPELINE EXECUTION IN PROGRESS</span>
          <span class="animate-pulse">PROCESSING...</span>
        </div>
        <div class="w-full bg-surface-container-high h-2 rounded-full overflow-hidden">
          <div class="bg-secondary h-full w-3/4 animate-pulse"></div>
        </div>
        <p class="text-[11px] text-on-surface-variant font-code-tabular">Ingest (120ms) -> ELA Compression Spikes -> Surya OCR Engine -> APH Statutory Clause Verification</p>
      </div>

      <div class="flex items-center justify-end gap-3 pt-4 border-t border-border-grid">
        <button type="submit" class="px-5 py-2 rounded bg-secondary text-on-secondary text-xs font-bold hover:bg-secondary/90 transition-all shadow-md flex items-center gap-2">
          <span class="material-symbols-outlined text-[16px]">biotech</span>
          <span>Execute Forensic Scrutiny Analysis</span>
        </button>
      </div>
    </form>
  </div>
</div>
"""

# ---------------------------------------------------------------------------
# MODALS & TOOLTIPS
# ---------------------------------------------------------------------------
modals_html = """
<!-- Modal 1: Section 63 BSA Certificate -->
<div id="modal-certificate" class="hidden fixed inset-0 z-50 bg-black/60 flex items-center justify-center p-4">
  <div class="bg-surface-panel rounded-lg shadow-2xl border border-border-grid max-w-2xl w-full p-6 space-y-4 max-h-[90vh] overflow-y-auto">
    <div id="certificate-content"></div>
    <div class="flex items-center justify-end gap-3 pt-3 border-t border-border-grid">
      <button onclick="window.print()" class="px-3 py-1.5 rounded bg-surface-canvas hover:bg-surface-container border border-border-grid text-on-surface text-xs font-semibold flex items-center gap-1.5">
        <span class="material-symbols-outlined text-[15px]">print</span> Print / Save PDF
      </button>
      <button onclick="closeModal('modal-certificate')" class="px-3 py-1.5 rounded bg-secondary text-on-secondary text-xs font-semibold">
        Close Certificate
      </button>
    </div>
  </div>
</div>

<!-- Modal 2: Cross-Bureau Approval Hold Freeze -->
<div id="modal-freeze" class="hidden fixed inset-0 z-50 bg-black/60 flex items-center justify-center p-4">
  <div class="bg-surface-panel rounded-lg shadow-2xl border border-severity-critical max-w-lg w-full p-6 space-y-4">
    <div class="flex items-center gap-3 text-severity-critical border-b border-border-grid pb-3">
      <span class="material-symbols-outlined text-[32px]">shield_alert</span>
      <div>
        <h3 class="font-bold text-base text-severity-critical">CROSS-BUREAU APPROVAL HOLD DISPATCHED</h3>
        <p class="text-xs text-on-surface-variant font-code-tabular">BNSS Section 94 Notice Dispatched</p>
      </div>
    </div>
    <div id="freeze-actions-list" class="space-y-2 p-3 bg-severity-critical/5 rounded border border-severity-critical/20"></div>
    <div class="flex items-center justify-end pt-3 border-t border-border-grid">
      <button onclick="closeModal('modal-freeze')" class="px-4 py-1.5 rounded bg-severity-critical text-on-primary text-xs font-bold">
        Acknowledge & Close
      </button>
    </div>
  </div>
</div>

<!-- Modal 3: Keyboard Shortcuts Guide -->
<div id="modal-shortcuts" class="hidden fixed inset-0 z-50 bg-black/60 flex items-center justify-center p-4">
  <div class="bg-surface-panel rounded-lg shadow-2xl border border-border-grid max-w-md w-full p-6 space-y-4">
    <div class="flex items-center justify-between border-b border-border-grid pb-2">
      <h3 class="font-bold text-sm text-on-surface flex items-center gap-2">
        <span class="material-symbols-outlined text-secondary text-[18px]">keyboard</span>
        <span>Forensic Cockpit Shortcuts</span>
      </h3>
      <button onclick="closeModal('modal-shortcuts')" class="text-on-surface-variant hover:text-on-surface">
        <span class="material-symbols-outlined text-[18px]">close</span>
      </button>
    </div>
    <div class="space-y-2 font-code-tabular text-xs text-on-surface">
      <div class="flex justify-between items-center py-1 border-b border-border-grid">
        <span>Cycle Next / Previous Finding</span>
        <strong class="px-2 py-0.5 rounded bg-surface-canvas border border-border-grid">[j] / [k]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-border-grid">
        <span>Accept Document (Compliant)</span>
        <strong class="px-2 py-0.5 rounded bg-surface-canvas border border-border-grid">[a]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-border-grid">
        <span>Request Resubmission</span>
        <strong class="px-2 py-0.5 rounded bg-surface-canvas border border-border-grid">[r]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-border-grid">
        <span>Reject / Flag Fraud</span>
        <strong class="px-2 py-0.5 rounded bg-surface-canvas border border-border-grid">[x]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-border-grid">
        <span>Toggle ELA Heatmap Layer</span>
        <strong class="px-2 py-0.5 rounded bg-surface-canvas border border-border-grid">[e]</strong>
      </div>
      <div class="flex justify-between items-center py-1">
        <span>Close Modal / Dismiss Tooltip</span>
        <strong class="px-2 py-0.5 rounded bg-surface-canvas border border-border-grid">[Esc]</strong>
      </div>
    </div>
  </div>
</div>

<!-- Floating SVG Bounding Box Tooltip -->
<div id="bbox-tooltip" class="hidden fixed z-50 bg-primary-container text-on-primary p-3 rounded shadow-2xl border border-inverse-surface max-w-sm pointer-events-none transition-opacity">
  <div id="tooltip-title" class="font-code-tabular text-xs font-bold text-on-primary mb-1"></div>
  <div id="tooltip-desc" class="text-[11px] text-on-primary-container leading-relaxed"></div>
  <div id="tooltip-violation" class="text-[10px] font-code-tabular text-status-verified font-bold mt-1.5 pt-1 border-t border-inverse-surface"></div>
</div>
"""

# ---------------------------------------------------------------------------
# MASTER index.html
# ---------------------------------------------------------------------------
master_index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>AICTE CertiShield | Regulatory Scrutiny Cockpit & Forensics System (PS#5)</title>

  <!-- Google Fonts: Inter & JetBrains Mono -->
  <link rel="preconnect" href="https://fonts.googleapis.com"/>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin=""/>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap" rel="stylesheet"/>

  <!-- Google Material Symbols Outlined -->
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200" rel="stylesheet"/>

  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>

  <!-- Tailwind Configuration matching compliance_scrutiny_system/DESIGN.md -->
  <script id="tailwind-config">
    tailwind.config = {{
      darkMode: "class",
      theme: {{
        extend: {{
          colors: {{
            "surface": "#f8f9ff",
            "surface-dim": "#cbdbf5",
            "surface-bright": "#f8f9ff",
            "surface-container-lowest": "#ffffff",
            "surface-container-low": "#eff4ff",
            "surface-container": "#e5eeff",
            "surface-container-high": "#dce9ff",
            "surface-container-highest": "#d3e4fe",
            "surface-canvas": "#f8fafc",
            "surface-panel": "#ffffff",
            "on-surface": "#0b1c30",
            "on-surface-variant": "#45464d",
            "inverse-surface": "#213145",
            "inverse-on-surface": "#eaf1ff",
            "outline": "#76777d",
            "outline-variant": "#c6c6cd",
            "primary": "#0f172a",
            "on-primary": "#ffffff",
            "primary-container": "#131b2e",
            "on-primary-container": "#7c839b",
            "secondary": "#4059aa",
            "on-secondary": "#ffffff",
            "secondary-container": "#8fa7fe",
            "on-secondary-container": "#1d3989",
            "secondary-fixed": "#dce1ff",
            "secondary-fixed-dim": "#b6c4ff",
            "border-grid": "#e2e8f0",
            "border-subtle": "#cbd5e1",
            "severity-critical": "#e11d48",
            "severity-high": "#f43f5e",
            "severity-medium": "#d97706",
            "severity-low": "#64748b",
            "severity-info": "#94a3b8",
            "status-verified": "#059669",
            "status-unverified": "#d97706",
            "status-rejected": "#be123c"
          }},
          fontFamily: {{
            "sans": ["Inter", "sans-serif"],
            "code-tabular": ["JetBrains Mono", "monospace"]
          }}
        }}
      }}
    }};
  </script>

  <style>
    @layer base {{
      html, body {{ margin: 0; padding: 0; font-family: 'Inter', sans-serif; }}
      body {{ background-color: #f8fafc; color: #0b1c30; }}
    }}
    .font-code-tabular {{ font-variant-numeric: tabular-nums; }}
    *:focus-visible {{ outline: 2px solid #4059aa; outline-offset: 2px; }}
  </style>
</head>
<body class="bg-surface-canvas text-body-md text-on-surface antialiased">

  <!-- =========================================================================
       FIXED TOP MASTER HEADER (SLEEK 64PX SINGLE ROW, NO OVERLAPS)
       ========================================================================= -->
  <header class="fixed top-0 left-0 right-0 h-16 z-50 bg-primary-container text-on-primary border-b border-inverse-surface px-4 flex items-center justify-between">
    <!-- Brand / Title -->
    <div class="flex items-center gap-3">
      <div class="w-8 h-8 rounded bg-secondary/30 border border-secondary flex items-center justify-center font-bold text-on-primary text-xs tracking-wider">
        AICTE
      </div>
      <div>
        <div class="flex items-center gap-2">
          <span class="font-bold text-sm text-on-primary tracking-tight">AICTE Scrutiny Engine (PS#5)</span>
          <span class="px-1.5 py-0.2 rounded bg-surface-container-low text-on-surface font-code-tabular text-[10px] uppercase font-bold">v4.2-Forensics</span>
        </div>
        <div class="flex items-center gap-1.5 text-[11px] text-on-primary-container">
          <span class="w-1.5 h-1.5 rounded-full bg-status-verified animate-pulse"></span>
          <span>Online • Local Offline Demo Mode</span>
        </div>
      </div>
    </div>

    <!-- Center: Role Switcher -->
    <div class="flex items-center bg-inverse-surface p-0.5 rounded border border-border-subtle/20 text-xs">
      <button onclick="setRole('institution')" id="role-btn-institution" class="px-3 py-1 rounded text-on-primary-container hover:text-on-primary transition-colors" type="button">
        🏢 Institution
      </button>
      <button onclick="setRole('scrutiny')" id="role-btn-scrutiny" class="px-3 py-1 rounded bg-secondary text-on-secondary font-bold shadow-sm" type="button">
        ⚖️ Scrutiny Officer
      </button>
      <button onclick="setRole('director')" id="role-btn-director" class="px-3 py-1 rounded text-on-primary-container hover:text-on-primary transition-colors" type="button">
        🏛️ Regional Director
      </button>
    </div>

    <!-- Right: Preset Scenarios & Controls -->
    <div class="flex items-center gap-2">
      <!-- Presets -->
      <div class="hidden xl:flex items-center gap-1 bg-inverse-surface p-0.5 rounded border border-border-subtle/20 text-xs font-code-tabular">
        <button onclick="loadSample('sample1_fire_noc_forged')" id="preset-btn-1" class="px-2 py-0.5 rounded bg-secondary text-white font-bold" type="button">P1: Fire NOC</button>
        <button onclick="loadSample('sample2_land_deed_reused')" id="preset-btn-2" class="px-2 py-0.5 rounded text-on-primary-container hover:text-white" type="button">P2: Land Deed</button>
        <button onclick="loadSample('sample3_blueprint_deficit')" id="preset-btn-3" class="px-2 py-0.5 rounded text-on-primary-container hover:text-white" type="button">P3: Architect</button>
        <button onclick="loadSample('sample4_clean_eoa')" id="preset-btn-4" class="px-2 py-0.5 rounded text-on-primary-container hover:text-white" type="button">P4: Clean EoA</button>
      </div>

      <button onclick="resetDemo()" class="px-2.5 py-1 rounded bg-inverse-surface hover:bg-surface-container-high hover:text-on-surface text-on-primary text-xs border border-border-subtle/20 transition-colors" type="button">
        Reset Demo
      </button>
      <button onclick="openShortcutsModal()" class="hidden md:flex items-center px-2 py-1 rounded bg-inverse-surface text-on-primary-container font-code-tabular text-xs border border-border-subtle/10 hover:text-on-primary" type="button">
        Shortcuts [?]
      </button>

      <!-- Profile -->
      <div class="flex items-center gap-2 pl-2 border-l border-border-subtle/20">
        <div class="w-7 h-7 rounded-full bg-secondary flex items-center justify-center font-bold text-white text-[11px]">
          AS
        </div>
        <div class="hidden lg:flex flex-col text-left">
          <span class="text-xs text-on-primary font-bold leading-none">Dr. A. Sharma</span>
          <span class="text-[10px] text-on-primary-container leading-tight mt-0.5">Scrutiny Officer</span>
        </div>
      </div>
    </div>
  </header>

  <!-- =========================================================================
       FIXED LEFT SIDEBAR (STARTS AT TOP-16 = 64PX EXACTLY)
       ========================================================================= -->
  <aside class="fixed top-16 left-0 bottom-0 w-64 bg-surface-panel border-r border-border-grid z-40 flex flex-col justify-between overflow-y-auto">
    <div class="p-3 flex flex-col gap-2">
      <!-- Active Batch Banner -->
      <div class="p-2 rounded bg-surface-canvas border border-border-grid flex flex-col gap-0.5">
        <span class="font-code-tabular text-[10px] text-secondary font-bold uppercase tracking-wider">BATCH: WR-2025-A1</span>
        <span class="text-xs text-on-surface font-semibold">Western Region Scrutiny</span>
      </div>

      <!-- Navigation Links -->
      <nav class="flex flex-col gap-0.5 text-xs">
        <a onclick="switchView('hero-cockpit')" id="nav-hero-cockpit" class="flex items-center justify-between px-3 py-2 rounded bg-surface-container text-on-surface font-bold transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px] text-secondary">verified</span>
            <span>Scrutiny Workstation</span>
          </div>
          <span class="font-code-tabular text-[10px] text-secondary font-bold">#0842</span>
        </a>

        <a onclick="switchView('scrutiny-queue')" id="nav-scrutiny-queue" class="flex items-center justify-between px-3 py-2 rounded text-on-surface-variant hover:bg-surface-container hover:text-on-surface transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">inbox</span>
            <span>Review Queue</span>
          </div>
          <span class="font-code-tabular text-[10px] bg-severity-critical/15 text-severity-critical px-1.5 py-0.5 rounded font-bold">8</span>
        </a>

        <a onclick="switchView('institution')" id="nav-institution" class="flex items-center justify-between px-3 py-2 rounded text-on-surface-variant hover:bg-surface-container hover:text-on-surface transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">domain</span>
            <span>Institution Portal</span>
          </div>
          <span class="font-code-tabular text-[10px] text-on-surface-variant">4 Slots</span>
        </a>

        <a onclick="switchView('director-radar')" id="nav-director-radar" class="flex items-center justify-between px-3 py-2 rounded text-on-surface-variant hover:bg-surface-container hover:text-on-surface transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">radar</span>
            <span>Director Risk Radar</span>
          </div>
          <span class="font-code-tabular text-[10px] text-severity-critical font-bold">Alerts</span>
        </a>

        <a onclick="switchView('benchmark')" id="nav-benchmark" class="flex items-center justify-between px-3 py-2 rounded text-on-surface-variant hover:bg-surface-container hover:text-on-surface transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">analytics</span>
            <span>Model Benchmark</span>
          </div>
          <span class="font-code-tabular text-[10px] text-status-verified font-bold">94.2%</span>
        </a>

        <a onclick="switchView('rulebook')" id="nav-rulebook" class="flex items-center justify-between px-3 py-2 rounded text-on-surface-variant hover:bg-surface-container hover:text-on-surface transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">gavel</span>
            <span>APH 2024-25 Rules</span>
          </div>
          <span class="font-code-tabular text-[10px] text-status-verified font-bold">Active</span>
        </a>

        <a onclick="switchView('upload')" id="nav-upload" class="flex items-center justify-between px-3 py-2 rounded text-on-surface-variant hover:bg-surface-container hover:text-on-surface transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">cloud_upload</span>
            <span>Live Forensics Lab</span>
          </div>
          <span class="font-code-tabular text-[10px] text-secondary font-bold">Upload</span>
        </a>
      </nav>
    </div>

    <!-- Bottom Sidebar Status Badge -->
    <div class="p-3 border-t border-border-grid bg-surface-canvas">
      <div class="rounded border border-border-grid bg-surface-panel p-2 flex flex-col gap-1 text-[11px] font-code-tabular">
        <div class="flex items-center justify-between text-on-surface-variant">
          <span>OCR ENGINE</span>
          <span class="text-status-verified font-bold">SURYA + TESS</span>
        </div>
        <div class="w-full bg-surface-container-high h-1.5 rounded-full overflow-hidden">
          <div class="bg-secondary h-full w-[85%]"></div>
        </div>
        <div class="flex justify-between items-center text-on-surface-variant mt-0.5">
          <span>ELA + DCT pHash</span>
          <span class="text-on-surface font-bold">Armed</span>
        </div>
      </div>
    </div>
  </aside>

  <!-- =========================================================================
       MAIN CONTENT CONTAINER (STARTS AT PT-16 = 64PX EXACTLY)
       ========================================================================= -->
  <div class="pl-64 pt-16 min-h-screen bg-surface-canvas">
    <main class="w-full min-h-[calc(100vh-4rem)]">

      <!-- VIEW 1: HERO SCRUTINY WORKSTATION -->
      <div id="view-hero-cockpit" class="app-view">
        {hero_view_html}
      </div>

      <!-- VIEW 2: SCRUTINY REVIEW QUEUE -->
      <div id="view-scrutiny-queue" class="app-view hidden">
        {queue_inner}
      </div>

      <!-- VIEW 3: INSTITUTION PORTAL -->
      <div id="view-institution" class="app-view hidden">
        {inst_inner}
      </div>

      <!-- VIEW 4: DIRECTOR RISK RADAR -->
      <div id="view-director-radar" class="app-view hidden">
        {radar_inner}
      </div>

      <!-- VIEW 5: MODEL BENCHMARK -->
      <div id="view-benchmark" class="app-view hidden">
        {benchmark_view_html}
      </div>

      <!-- VIEW 6: APH RULES HANDBOOK -->
      <div id="view-rulebook" class="app-view hidden">
        {rulebook_view_html}
      </div>

      <!-- VIEW 7: LIVE UPLOAD LAB -->
      <div id="view-upload" class="app-view hidden">
        {upload_view_html}
      </div>

    </main>
  </div>

  <!-- Global Modals & Tooltips -->
  {modals_html}

  <!-- Integrated Application Client Controller -->
  <script src="/static/app.js"></script>
</body>
</html>
"""

write_text(os.path.join(STATIC_DIR, 'index.html'), master_index_html)
print(f"Master static/index.html rewritten successfully! Total size: {len(master_index_html)} characters.")
