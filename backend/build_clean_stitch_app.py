# -*- coding: utf-8 -*-
"""
Clean Stitch UI/UX Redesign Builder
- 100% Stitch Design Language (compliance_scrutiny_system/DESIGN.md)
- Strictly follows frontend-rules.md (accessibility, high contrast, tabular figures, keyboard shortcuts, logical hierarchy)
- Eliminates Lovable bloat
- Fixed-height layout with zero overlapping elements
- True side-by-side split screen review cockpit (7 cols canvas / 5 cols notebook)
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

# Ensure queue table has id="queue-table-body"
queue_tbody = re.search(r'<tbody[^>]*>[\s\S]*?</tbody>', queue_inner)
if queue_tbody:
    queue_inner = queue_inner[:queue_tbody.start()] + '<tbody class="divide-y divide-slate-200 font-sans text-xs text-slate-800" id="queue-table-body"><!-- Dynamic queue rows injected by app.js --></tbody>' + queue_inner[queue_tbody.end():]

# ---------------------------------------------------------------------------
# 1. HERO SCRUTINY WORKSPACE (STITCH 60/40 SPLIT REDESIGNED)
# ---------------------------------------------------------------------------
hero_view_html = """
<div class="w-full flex flex-col space-y-3.5 p-4 max-w-[1700px] mx-auto">

  <!-- Pipeline Stepper Ribbon -->
  <div class="w-full bg-white rounded-lg border border-slate-200 p-2.5 px-4 shadow-sm flex flex-col sm:flex-row items-center justify-between gap-3 text-slate-800">
    <div class="flex items-center gap-2 overflow-x-auto w-full sm:w-auto text-xs">
      <span class="font-code-tabular font-bold uppercase tracking-wider text-blue-700 mr-2 flex items-center gap-1">
        <span class="material-symbols-outlined text-[15px]">settings_ethernet</span> Pipeline V4.2
      </span>
      <div class="flex items-center gap-1.5 px-2.5 py-1 rounded bg-slate-50 border border-slate-200">
        <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
        <span class="font-medium text-slate-900">Ingest</span>
        <span class="font-code-tabular text-slate-500 text-[11px]">120ms</span>
      </div>
      <span class="text-slate-400 font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2.5 py-1 rounded bg-slate-50 border border-slate-200">
        <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
        <span class="font-medium text-slate-900">Metadata</span>
        <span class="font-code-tabular text-slate-500 text-[11px]">85ms</span>
      </div>
      <span class="text-slate-400 font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2.5 py-1 rounded bg-slate-50 border border-slate-200">
        <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
        <span class="font-medium text-slate-900">OCR</span>
        <span class="font-code-tabular text-blue-700 font-bold text-[11px]">Surya+Tess</span>
        <span class="font-code-tabular text-slate-500 text-[11px]">340ms</span>
      </div>
      <span class="text-slate-400 font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2.5 py-1 rounded bg-slate-50 border border-slate-200">
        <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
        <span class="font-medium text-slate-900">Extract</span>
        <span class="font-code-tabular text-slate-500 text-[11px]">210ms</span>
      </div>
      <span class="text-slate-400 font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2.5 py-1 rounded bg-amber-50 border border-amber-300 ring-1 ring-amber-300/40">
        <span class="w-2 h-2 rounded-full bg-amber-600 animate-pulse"></span>
        <span class="font-bold text-amber-900">Forensics</span>
        <span class="font-code-tabular text-amber-700 font-semibold text-[11px]">610ms</span>
      </div>
      <span class="text-slate-400 font-code-tabular">→</span>
      <div class="flex items-center gap-1.5 px-2.5 py-1 rounded bg-slate-50 border border-slate-200">
        <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
        <span class="font-medium text-slate-900">Rules</span>
        <span class="font-code-tabular text-slate-500 text-[11px]">140ms</span>
      </div>
    </div>
    <div class="text-[11px] font-code-tabular text-slate-600 shrink-0 flex items-center gap-2">
      <span class="px-2 py-0.5 rounded bg-slate-100 border border-slate-200">Total Latency: <strong class="text-slate-900">1.51s</strong></span>
      <span class="text-emerald-700 font-semibold flex items-center gap-1"><span class="w-1.5 h-1.5 rounded-full bg-emerald-600"></span> Pre-cached</span>
    </div>
  </div>

  <!-- Document Header Strip -->
  <div class="w-full bg-white rounded-lg border border-slate-200 p-4 shadow-sm flex flex-col md:flex-row md:items-center justify-between gap-4">
    <div class="flex items-center gap-3.5">
      <div class="w-11 h-11 rounded-lg bg-blue-50 border border-blue-200 flex items-center justify-center text-blue-700 shrink-0">
        <span class="material-symbols-outlined text-[26px]">verified</span>
      </div>
      <div>
        <div class="flex items-center gap-2 flex-wrap">
          <h2 id="header-inst-name" class="text-base font-bold text-slate-900 tracking-tight">Shri Chhatrapati Institute of Engineering & Technology</h2>
          <span id="header-pid" class="font-code-tabular text-xs px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-slate-800 font-semibold">PID: 1-102938491</span>
          <span class="text-xs text-slate-500 font-code-tabular">Western Region (Pune)</span>
        </div>
        <div class="flex items-center gap-2 text-xs text-slate-600 mt-1 font-sans">
          <span id="header-doc-type" class="font-bold text-blue-700 uppercase">FIRE SAFETY NOC</span>
          <span>•</span>
          <span class="font-code-tabular">Folio Ref: MH-PUN-2025-0842</span>
          <span>•</span>
          <span>Uploaded: 24-Oct-2026</span>
          <span>•</span>
          <span class="font-code-tabular">Scan Quality: <strong class="text-slate-900">200 DPI (High Fidelity)</strong></span>
        </div>
      </div>
    </div>

    <!-- Integrity Index & Verdict Badge -->
    <div class="flex items-center gap-4 pl-4 border-l border-slate-200 shrink-0">
      <div class="relative w-12 h-12 flex items-center justify-center">
        <svg class="w-12 h-12 -rotate-90" viewBox="0 0 36 36">
          <path class="text-slate-200" stroke-width="3.5" stroke="currentColor" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
          <path id="score-circle-bar" class="text-rose-600 transition-all duration-500" stroke-dasharray="100.5, 100.5" stroke-dashoffset="65.3" stroke-linecap="round" stroke-width="3.5" stroke="currentColor" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
        </svg>
        <span id="score-number" class="absolute font-code-tabular text-sm font-black text-slate-900">35.0</span>
      </div>
      <div>
        <span class="text-[10px] text-slate-500 uppercase font-bold tracking-wider font-code-tabular block">Document Integrity</span>
        <div id="verdict-badge" class="px-2.5 py-0.5 rounded text-xs font-bold uppercase bg-rose-50 text-rose-700 border border-rose-300 flex items-center gap-1 mt-0.5">
          <span class="material-symbols-outlined text-[15px]">cancel</span> FLAGGED NON-COMPLIANT
        </div>
      </div>
    </div>
  </div>

  <!-- Side-by-Side Split Workspace: 7 Cols Left (Canvas) / 5 Cols Right (Inspector Notebook) -->
  <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">

    <!-- LEFT WORKSTATION: Forensic Canvas & Visual Layers (7 Columns) -->
    <div class="lg:col-span-7 flex flex-col bg-white rounded-lg border border-slate-200 p-3.5 shadow-sm space-y-3">
      
      <!-- Toolbar Controls -->
      <div class="bg-slate-50 rounded border border-slate-200 p-2 px-3 flex flex-wrap items-center justify-between gap-2 text-xs">
        <!-- Zoom & Page -->
        <div class="flex items-center gap-2">
          <div class="flex items-center bg-white rounded border border-slate-200 p-0.5 shadow-xs">
            <button onclick="adjustZoom(-0.15)" aria-label="Zoom Out" class="p-1 hover:bg-slate-100 rounded text-slate-600 hover:text-slate-900 transition-colors" type="button">
              <span class="material-symbols-outlined text-[16px]">remove</span>
            </button>
            <span id="zoom-label" class="font-code-tabular font-bold text-slate-900 px-2">100%</span>
            <button onclick="adjustZoom(0.15)" aria-label="Zoom In" class="p-1 hover:bg-slate-100 rounded text-slate-600 hover:text-slate-900 transition-colors" type="button">
              <span class="material-symbols-outlined text-[16px]">add</span>
            </button>
            <button onclick="resetZoom()" class="px-2 py-0.5 hover:bg-slate-100 rounded font-semibold text-slate-700 hover:text-slate-900 border-l border-slate-200 ml-1 transition-colors" type="button">Fit</button>
          </div>
          <span class="text-slate-600 font-code-tabular">Page <strong>1</strong> of 1</span>
        </div>

        <!-- Layer Toggles & Live ELA Slider -->
        <div class="flex items-center gap-2">
          <button onclick="toggleBoundingBoxes()" id="btnToggleFindings" class="px-2.5 py-1 rounded bg-white text-slate-900 font-semibold border border-slate-300 shadow-xs flex items-center gap-1.5 transition-all" type="button">
            <span class="w-2 h-2 rounded-full bg-rose-600"></span>
            <span>Findings</span>
          </button>
          <button onclick="toggleEla()" id="btnToggleEla" class="px-2.5 py-1 rounded bg-white text-slate-700 hover:text-slate-900 font-semibold border border-slate-300 shadow-xs flex items-center gap-1.5 transition-all" type="button">
            <span class="w-2 h-2 rounded-full bg-amber-600"></span>
            <span>ELA Heatmap [e]</span>
          </button>

          <!-- ELA Opacity Range Slider -->
          <div class="flex items-center gap-1.5 pl-2 border-l border-slate-200">
            <span class="font-medium text-slate-600">ELA:</span>
            <input type="range" id="ela-slider" min="0" max="100" value="0" oninput="updateElaOpacity(this.value)" class="w-20 h-1.5 bg-slate-200 rounded-lg appearance-none cursor-pointer accent-blue-700" aria-label="ELA Opacity" />
            <span id="ela-opacity-label" class="font-code-tabular font-bold text-blue-700 w-7 text-right">0%</span>
          </div>
        </div>
      </div>

      <!-- Scrollable Canvas Viewer Stage -->
      <div class="relative w-full bg-slate-900/5 rounded-lg border border-slate-200 p-4 flex items-center justify-center overflow-auto min-h-[580px] max-h-[720px] shadow-inner">
        <div class="relative w-full max-w-[620px] bg-white rounded shadow-md border border-slate-300 overflow-hidden select-none" id="canvas-wrapper" style="transform-origin: top center; transition: transform 0.2s ease;">
          <!-- Original Scanned Document Image -->
          <img id="doc-original-img" src="/api/samples/sample1_fire_noc_forged/image" alt="Regulatory Certificate Scan" class="w-full h-auto block object-contain" />
          
          <!-- ELA Heatmap Overlay -->
          <img id="doc-ela-img" src="" alt="Error Level Analysis Heatmap" class="absolute inset-0 w-full h-full object-contain pointer-events-none transition-opacity duration-150" style="opacity: 0; mix-blend-mode: multiply;" />

          <!-- SVG Forensics Bounding Box Vector Layer -->
          <svg id="doc-svg-layer" class="absolute inset-0 w-full h-full pointer-events-none z-10" preserveAspectRatio="none" viewBox="0 0 900 1200">
            <!-- Dynamic SVG Boxes injected by app.js -->
          </svg>
        </div>
      </div>

      <!-- Canvas Command Footer Strip -->
      <div class="bg-slate-50 rounded border border-slate-200 p-2 px-3 flex flex-wrap items-center justify-between text-xs text-slate-600 font-code-tabular">
        <div class="flex items-center gap-3">
          <span><strong class="text-slate-900">[j / k]</strong> Navigate Findings</span>
          <span><strong class="text-slate-900">[e]</strong> Toggle ELA</span>
        </div>
        <div class="flex items-center gap-3">
          <span><strong class="text-emerald-700">[a]</strong> Accept</span>
          <span><strong class="text-amber-700">[r]</strong> Resubmit</span>
          <span><strong class="text-rose-700">[x]</strong> Reject</span>
        </div>
      </div>
    </div>

    <!-- RIGHT WORKSTATION: Discrepancy Inspector Notebook (5 Columns) -->
    <div class="lg:col-span-5 flex flex-col bg-white rounded-lg border border-slate-200 p-4 shadow-sm space-y-3.5">
      
      <!-- Notebook Navigation Tabs -->
      <div class="w-full bg-slate-100 rounded-lg p-1 flex items-center justify-between border border-slate-200">
        <div class="flex items-center gap-1 w-full text-xs">
          <button onclick="switchNotebookTab('findings')" id="tab-findings-btn" class="flex-1 py-1.5 rounded-md bg-white text-slate-900 font-bold shadow-xs flex items-center justify-center gap-1.5 border border-slate-200 transition-all" type="button">
            <span class="material-symbols-outlined text-[15px] text-rose-600">warning</span>
            <span>Statutory Findings</span>
          </button>
          <button onclick="switchNotebookTab('fields')" id="tab-fields-btn" class="flex-1 py-1.5 rounded-md text-slate-600 hover:text-slate-900 font-medium flex items-center justify-center gap-1.5 transition-all" type="button">
            <span class="material-symbols-outlined text-[15px]">data_table</span>
            <span>Field Diffs</span>
          </button>
          <button onclick="switchNotebookTab('audit')" id="tab-audit-btn" class="flex-1 py-1.5 rounded-md text-slate-600 hover:text-slate-900 font-medium flex items-center justify-center gap-1.5 transition-all" type="button">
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

      <!-- TAB 2: Field Diff Comparison Table -->
      <div id="tab-content-fields" class="hidden flex-1 overflow-y-auto max-h-[500px] pr-1">
        <div class="rounded-lg border border-slate-200 overflow-hidden">
          <table class="w-full text-left border-collapse text-xs">
            <thead>
              <tr class="border-b border-slate-200 font-code-tabular text-slate-600 uppercase bg-slate-50">
                <th class="py-2.5 px-3">Field</th>
                <th class="py-2.5 px-3">Web Form Claim</th>
                <th class="py-2.5 px-3">Extracted Doc Value</th>
                <th class="py-2.5 px-3 text-right">Coordinate</th>
              </tr>
            </thead>
            <tbody id="field-diff-table-body" class="divide-y divide-slate-100">
              <!-- Populated dynamically by app.js -->
            </tbody>
          </table>
        </div>
      </div>

      <!-- TAB 3: Digital Forensics & BSA Section 63 -->
      <div id="tab-content-audit" class="hidden flex-1 overflow-y-auto max-h-[500px] pr-1">
        <div id="forensics-audit-container">
          <!-- Populated dynamically by app.js -->
        </div>
      </div>

      <!-- Sticky Scrutiny Ruling Action Dock -->
      <div class="pt-3.5 border-t border-slate-200 space-y-3">
        <div class="flex items-center justify-between text-xs">
          <span class="font-bold text-slate-900 uppercase font-code-tabular tracking-wider">Scrutiny Ruling Determination</span>
          <span class="text-[11px] text-slate-500 font-code-tabular">Mandatory Note on Override</span>
        </div>
        
        <!-- Decision Triggers -->
        <div class="grid grid-cols-3 gap-2">
          <button onclick="handleDecision('accepted')" id="btnAccept" class="py-2 px-2 rounded-md bg-emerald-50 text-emerald-800 hover:bg-emerald-100 text-xs font-bold transition-all flex items-center justify-center gap-1 border border-emerald-300 shadow-xs" type="button">
            <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
            <span>Accept [a]</span>
          </button>

          <button onclick="handleDecision('resubmission_requested')" id="btnResubmit" class="py-2 px-2 rounded-md bg-amber-50 text-amber-800 hover:bg-amber-100 text-xs font-bold transition-all flex items-center justify-center gap-1 border border-amber-300 shadow-xs" type="button">
            <span class="material-symbols-outlined text-[14px]">sync_problem</span>
            <span>Resubmit [r]</span>
          </button>

          <button onclick="handleDecision('rejected')" id="btnReject" class="py-2 px-2 rounded-md bg-rose-600 text-white hover:bg-rose-700 text-xs font-bold transition-all flex items-center justify-center gap-1 shadow-sm" type="button">
            <span class="material-symbols-outlined text-[14px]">gavel</span>
            <span>Reject [x]</span>
          </button>
        </div>

        <!-- Mandatory Override Note -->
        <div>
          <input id="decision-notes" type="text" placeholder="Mandatory override justification note if accepting flagged document..." class="w-full bg-slate-50 border border-slate-200 rounded-md px-3 py-2 text-xs text-slate-900 placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-blue-600" />
        </div>

        <!-- Utility BSA Evidence Certificate & Cross-Bureau Freeze -->
        <div class="flex items-center gap-2 pt-1">
          <button onclick="openCertificateModal()" class="flex-1 py-1.5 px-2 rounded-md bg-slate-50 hover:bg-slate-100 border border-slate-200 text-slate-800 text-xs font-semibold flex items-center justify-center gap-1 transition-colors">
            <span class="material-symbols-outlined text-[15px] text-emerald-700">verified_user</span>
            <span>BSA Sec 63 Certificate</span>
          </button>
          <button onclick="triggerApprovalHoldModal()" class="flex-1 py-1.5 px-2 rounded-md bg-rose-50 hover:bg-rose-100 border border-rose-200 text-rose-800 text-xs font-semibold flex items-center justify-center gap-1 transition-colors">
            <span class="material-symbols-outlined text-[15px]">lock</span>
            <span>Cross-Bureau Freeze</span>
          </button>
        </div>
      </div>

    </div>
  </div>
</div>
"""

# ---------------------------------------------------------------------------
# 2. MODEL BENCHMARK & CREDIBILITY VIEW
# ---------------------------------------------------------------------------
benchmark_view_html = """
<div class="w-full p-6 max-w-7xl mx-auto space-y-6">
  <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-200 pb-4">
    <div>
      <h2 class="text-2xl font-bold text-slate-900 tracking-tight flex items-center gap-2">
        <span class="material-symbols-outlined text-blue-700 text-[28px]">analytics</span>
        <span>Model Benchmark & Scientific Credibility Audit</span>
      </h2>
      <p class="text-sm text-slate-600 mt-1">Rigorous validation results evaluated across 60 synthetic regulatory documents (30 authentic, 10 deliberately degraded 150 DPI, 30 forged) with independent blind-test split.</p>
    </div>
    <span class="px-3 py-1 rounded-md bg-emerald-50 text-emerald-800 font-code-tabular text-xs font-bold border border-emerald-300">
      APH 2024-25 BENCHMARK PASSED
    </span>
  </div>
  <div id="benchmark-metrics-container">
    <div class="p-8 text-center text-slate-500 font-code-tabular">Loading benchmark telemetry...</div>
  </div>
</div>
"""

# ---------------------------------------------------------------------------
# 3. APH STATUTORY RULES HANDBOOK
# ---------------------------------------------------------------------------
rulebook_view_html = """
<div class="w-full p-6 max-w-7xl mx-auto space-y-6">
  <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 border-b border-slate-200 pb-4">
    <div>
      <h2 class="text-2xl font-bold text-slate-900 tracking-tight flex items-center gap-2">
        <span class="material-symbols-outlined text-blue-700 text-[28px]">gavel</span>
        <span>AICTE Approval Process Handbook (APH 2024-25) Rulebook</span>
      </h2>
      <p class="text-sm text-slate-600 mt-1">Statutory regulatory rules, mandatory clauses, tolerance thresholds, and verified citations engine.</p>
    </div>
    <button onclick="alert('Rule parameters calibrated to APH 2024-25 official gazette.')" class="px-3 py-1.5 rounded-md bg-blue-700 text-white text-xs font-bold shadow-xs flex items-center gap-1.5 hover:bg-blue-800 transition-colors">
      <span class="material-symbols-outlined text-[16px]">sync</span> Synchronize APH Gazette
    </button>
  </div>
  <div id="rules-table-container">
    <div class="p-8 text-center text-slate-500 font-code-tabular">Loading statutory rules...</div>
  </div>
</div>
"""

# ---------------------------------------------------------------------------
# 4. LIVE UPLOAD LAB
# ---------------------------------------------------------------------------
upload_view_html = """
<div class="w-full p-6 max-w-3xl mx-auto space-y-6">
  <div class="border-b border-slate-200 pb-4">
    <h2 class="text-2xl font-bold text-slate-900 tracking-tight flex items-center gap-2">
      <span class="material-symbols-outlined text-blue-700 text-[28px]">upload_file</span>
      <span>Live Regulatory Forensics & Scrutiny Lab</span>
    </h2>
    <p class="text-sm text-slate-600 mt-1">Upload any physical PDF scan or high-resolution PNG image to execute real-time Error Level Analysis (ELA), DCT perceptual hashing, XMP metadata inspection, and APH compliance checks.</p>
  </div>

  <form onsubmit="handleLiveUpload(event)" class="bg-white rounded-lg border border-slate-200 p-6 shadow-sm space-y-6">
    <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
      <div>
        <label class="block text-xs font-bold text-slate-900 mb-1">Target Document Type</label>
        <select id="upload-doc-type" class="w-full bg-slate-50 border border-slate-200 rounded-md px-3 py-2 text-xs text-slate-900 focus:outline-none focus:ring-2 focus:ring-blue-600">
          <option value="FIRE_SAFETY_NOC">Municipal Fire Safety NOC</option>
          <option value="LAND_DEED">Land Title Deed & Conversion Order</option>
          <option value="ARCHITECT_CERTIFICATE">Architect Built-up Area Certificate</option>
          <option value="BANK_FDR">Bank Joint FDR Financial Security</option>
        </select>
      </div>
      <div>
        <label class="block text-xs font-bold text-slate-900 mb-1">Declared Built-up Area (Sq. Meters)</label>
        <input type="number" id="upload-declared-area" value="12500" class="w-full bg-slate-50 border border-slate-200 rounded-md px-3 py-2 text-xs text-slate-900 font-code-tabular focus:outline-none focus:ring-2 focus:ring-blue-600" />
      </div>
    </div>

    <div class="border-2 border-dashed border-slate-300 rounded-lg p-8 text-center hover:bg-slate-50 transition-colors cursor-pointer" onclick="document.getElementById('upload-file-input').click()">
      <span class="material-symbols-outlined text-[48px] text-blue-700">cloud_upload</span>
      <h4 class="font-bold text-base text-slate-900 mt-2">Drag and drop your regulatory document here</h4>
      <p class="text-xs text-slate-500 mt-1">Supports PDF (multi-page rasterized at 200 DPI), PNG, JPG, or TIFF up to 25 MB</p>
      <input type="file" id="upload-file-input" accept=".pdf,.png,.jpg,.jpeg" class="hidden" onchange="document.getElementById('upload-file-name').textContent = this.files[0]?.name || ''" />
      <div id="upload-file-name" class="mt-2 font-code-tabular text-xs font-bold text-blue-700"></div>
    </div>

    <div id="upload-stepper" class="hidden p-4 rounded-md bg-slate-50 border border-slate-200 space-y-2">
      <div class="flex items-center justify-between text-xs font-code-tabular font-bold text-blue-700">
        <span>PIPELINE EXECUTION IN PROGRESS</span>
        <span class="animate-pulse">PROCESSING...</span>
      </div>
      <div class="w-full bg-slate-200 h-2 rounded-full overflow-hidden">
        <div class="bg-blue-700 h-full w-3/4 animate-pulse"></div>
      </div>
      <p class="text-[11px] text-slate-500 font-code-tabular">Ingest (120ms) -> ELA Compression Spikes -> Surya OCR Engine -> APH Statutory Clause Verification</p>
    </div>

    <div class="flex items-center justify-end gap-3 pt-4 border-t border-slate-200">
      <button type="submit" class="px-5 py-2.5 rounded-md bg-blue-700 text-white text-xs font-bold hover:bg-blue-800 transition-all shadow-sm flex items-center gap-2">
        <span class="material-symbols-outlined text-[16px]">biotech</span>
        <span>Execute Forensic Scrutiny Analysis</span>
      </button>
    </div>
  </form>
</div>
"""

# ---------------------------------------------------------------------------
# 5. GLOBAL MODALS & TOOLTIPS
# ---------------------------------------------------------------------------
modals_html = """
<!-- Modal 1: Section 63 BSA Certificate -->
<div id="modal-certificate" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
  <div class="bg-white rounded-lg shadow-2xl border border-slate-200 max-w-2xl w-full p-6 space-y-4 max-h-[90vh] overflow-y-auto">
    <div id="certificate-content"></div>
    <div class="flex items-center justify-end gap-3 pt-3 border-t border-slate-200">
      <button onclick="window.print()" class="px-3 py-1.5 rounded-md bg-slate-50 hover:bg-slate-100 border border-slate-200 text-slate-800 text-xs font-semibold flex items-center gap-1.5 transition-colors">
        <span class="material-symbols-outlined text-[15px]">print</span> Print / Save PDF
      </button>
      <button onclick="closeModal('modal-certificate')" class="px-4 py-1.5 rounded-md bg-blue-700 text-white text-xs font-semibold hover:bg-blue-800 transition-colors">
        Close Certificate
      </button>
    </div>
  </div>
</div>

<!-- Modal 2: Cross-Bureau Approval Hold Freeze -->
<div id="modal-freeze" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
  <div class="bg-white rounded-lg shadow-2xl border border-rose-300 max-w-lg w-full p-6 space-y-4">
    <div class="flex items-center gap-3 text-rose-700 border-b border-slate-200 pb-3">
      <span class="material-symbols-outlined text-[32px]">shield_alert</span>
      <div>
        <h3 class="font-bold text-base text-rose-700">CROSS-BUREAU APPROVAL HOLD DISPATCHED</h3>
        <p class="text-xs text-slate-500 font-code-tabular">BNSS Section 94 Notice Dispatched</p>
      </div>
    </div>
    <div id="freeze-actions-list" class="space-y-2 p-3 bg-rose-50 rounded border border-rose-200"></div>
    <div class="flex items-center justify-end pt-3 border-t border-slate-200">
      <button onclick="closeModal('modal-freeze')" class="px-4 py-1.5 rounded-md bg-rose-600 text-white text-xs font-bold hover:bg-rose-700 transition-colors">
        Acknowledge & Close
      </button>
    </div>
  </div>
</div>

<!-- Modal 3: Keyboard Shortcuts Guide -->
<div id="modal-shortcuts" class="hidden fixed inset-0 z-50 bg-slate-900/60 backdrop-blur-xs flex items-center justify-center p-4">
  <div class="bg-white rounded-lg shadow-2xl border border-slate-200 max-w-md w-full p-6 space-y-4">
    <div class="flex items-center justify-between border-b border-slate-200 pb-2">
      <h3 class="font-bold text-sm text-slate-900 flex items-center gap-2">
        <span class="material-symbols-outlined text-blue-700 text-[18px]">keyboard</span>
        <span>Forensic Cockpit Shortcuts</span>
      </h3>
      <button onclick="closeModal('modal-shortcuts')" class="text-slate-400 hover:text-slate-700">
        <span class="material-symbols-outlined text-[18px]">close</span>
      </button>
    </div>
    <div class="space-y-2 font-code-tabular text-xs text-slate-800">
      <div class="flex justify-between items-center py-1 border-b border-slate-100">
        <span>Cycle Next / Previous Finding</span>
        <strong class="px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-slate-900">[j] / [k]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-slate-100">
        <span>Accept Document (Compliant)</span>
        <strong class="px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-emerald-700">[a]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-slate-100">
        <span>Request Resubmission</span>
        <strong class="px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-amber-700">[r]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-slate-100">
        <span>Reject / Flag Fraud</span>
        <strong class="px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-rose-700">[x]</strong>
      </div>
      <div class="flex justify-between items-center py-1 border-b border-slate-100">
        <span>Toggle ELA Heatmap Layer</span>
        <strong class="px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-blue-700">[e]</strong>
      </div>
      <div class="flex justify-between items-center py-1">
        <span>Close Modal / Dismiss Tooltip</span>
        <strong class="px-2 py-0.5 rounded bg-slate-100 border border-slate-200 text-slate-900">[Esc]</strong>
      </div>
    </div>
  </div>
</div>

<!-- Floating SVG Bounding Box Tooltip -->
<div id="bbox-tooltip" class="hidden fixed z-50 bg-slate-900 text-white p-3 rounded-md shadow-2xl border border-slate-700 max-w-sm pointer-events-none transition-opacity">
  <div id="tooltip-title" class="font-code-tabular text-xs font-bold text-white mb-1"></div>
  <div id="tooltip-desc" class="text-[11px] text-slate-300 leading-relaxed"></div>
  <div id="tooltip-violation" class="text-[10px] font-code-tabular text-emerald-400 font-bold mt-1.5 pt-1 border-t border-slate-800"></div>
</div>
"""

# ---------------------------------------------------------------------------
# 6. MASTER index.html ASSEMBLY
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

  <script id="tailwind-config">
    tailwind.config = {{
      theme: {{
        extend: {{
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
      body {{ background-color: #f8fafc; color: #0f172a; }}
    }}
    .font-code-tabular {{ font-variant-numeric: tabular-nums; }}
    *:focus-visible {{ outline: 2px solid #2563eb; outline-offset: 2px; }}
  </style>
</head>
<body class="bg-slate-50 text-slate-900 antialiased font-sans">

  <!-- =========================================================================
       FIXED TOP MASTER HEADER (64PX HEIGHT, SINGLE ROW, ZERO OVERLAPS)
       ========================================================================= -->
  <header class="fixed top-0 left-0 right-0 h-16 z-50 bg-slate-900 text-white border-b border-slate-800 px-4 flex items-center justify-between shadow-xs">
    <!-- Brand / Title -->
    <div class="flex items-center gap-3">
      <div class="w-8 h-8 rounded bg-blue-600 flex items-center justify-center font-bold text-white text-xs tracking-wider shadow-xs">
        AICTE
      </div>
      <div>
        <div class="flex items-center gap-2">
          <span class="font-bold text-sm text-white tracking-tight">AICTE Scrutiny Engine (PS#5)</span>
          <span class="px-1.5 py-0.2 rounded bg-slate-800 text-slate-300 font-code-tabular text-[10px] uppercase font-bold border border-slate-700">v4.2-Forensics</span>
        </div>
        <div class="flex items-center gap-1.5 text-[11px] text-slate-400">
          <span class="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse"></span>
          <span>Online • Local Offline Demo Mode</span>
        </div>
      </div>
    </div>

    <!-- Center: Role Switcher -->
    <div class="flex items-center bg-slate-800 p-0.5 rounded-lg border border-slate-700 text-xs">
      <button onclick="setRole('institution')" id="role-btn-institution" class="px-3 py-1 rounded text-slate-300 hover:text-white transition-colors" type="button">
        🏢 Institution
      </button>
      <button onclick="setRole('scrutiny')" id="role-btn-scrutiny" class="px-3 py-1 rounded bg-blue-600 text-white font-bold shadow-xs" type="button">
        ⚖️ Scrutiny Officer
      </button>
      <button onclick="setRole('director')" id="role-btn-director" class="px-3 py-1 rounded text-slate-300 hover:text-white transition-colors" type="button">
        🏛️ Regional Director
      </button>
    </div>

    <!-- Right: Preset Scenarios & Controls -->
    <div class="flex items-center gap-2">
      <!-- Presets -->
      <div class="hidden xl:flex items-center gap-1 bg-slate-800 p-0.5 rounded border border-slate-700 text-xs font-code-tabular">
        <button onclick="loadSample('sample1_fire_noc_forged')" id="preset-btn-1" class="px-2 py-0.5 rounded bg-blue-600 text-white font-bold" type="button">P1: Fire NOC</button>
        <button onclick="loadSample('sample2_land_deed_reused')" id="preset-btn-2" class="px-2 py-0.5 rounded text-slate-300 hover:text-white" type="button">P2: Land Deed</button>
        <button onclick="loadSample('sample3_blueprint_deficit')" id="preset-btn-3" class="px-2 py-0.5 rounded text-slate-300 hover:text-white" type="button">P3: Architect</button>
        <button onclick="loadSample('sample4_clean_eoa')" id="preset-btn-4" class="px-2 py-0.5 rounded text-slate-300 hover:text-white" type="button">P4: Clean EoA</button>
      </div>

      <button onclick="resetDemo()" class="px-2.5 py-1 rounded bg-slate-800 hover:bg-slate-700 text-white text-xs border border-slate-700 transition-colors" type="button">
        Reset Demo
      </button>
      <button onclick="openShortcutsModal()" class="hidden md:flex items-center px-2 py-1 rounded bg-slate-800 text-slate-300 font-code-tabular text-xs border border-slate-700 hover:text-white" type="button">
        Shortcuts [?]
      </button>

      <!-- Profile -->
      <div class="flex items-center gap-2 pl-2 border-l border-slate-800">
        <div class="w-7 h-7 rounded-full bg-blue-600 flex items-center justify-center font-bold text-white text-[11px]">
          AS
        </div>
        <div class="hidden lg:flex flex-col text-left">
          <span class="text-xs text-white font-bold leading-none">Dr. A. Sharma</span>
          <span class="text-[10px] text-slate-400 leading-tight mt-0.5">Scrutiny Officer</span>
        </div>
      </div>
    </div>
  </header>

  <!-- =========================================================================
       FIXED LEFT SIDEBAR (STARTS AT TOP-16 = 64PX EXACTLY)
       ========================================================================= -->
  <aside class="fixed top-16 left-0 bottom-0 w-64 bg-white border-r border-slate-200 z-40 flex flex-col justify-between overflow-y-auto">
    <div class="p-3 flex flex-col gap-2">
      <!-- Active Batch Banner -->
      <div class="p-2.5 rounded-lg bg-slate-50 border border-slate-200 flex flex-col gap-0.5">
        <span class="font-code-tabular text-[10px] text-blue-700 font-bold uppercase tracking-wider">BATCH: WR-2025-A1</span>
        <span class="text-xs text-slate-900 font-semibold">Western Region Scrutiny</span>
      </div>

      <!-- Navigation Links -->
      <nav class="flex flex-col gap-1 text-xs">
        <a onclick="switchView('hero-cockpit')" id="nav-hero-cockpit" class="flex items-center justify-between px-3 py-2 rounded-md bg-blue-50 text-blue-900 font-bold transition-colors cursor-pointer border border-blue-100">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px] text-blue-700">verified</span>
            <span>Scrutiny Workstation</span>
          </div>
          <span class="font-code-tabular text-[10px] text-blue-700 font-bold">#0842</span>
        </a>

        <a onclick="switchView('scrutiny-queue')" id="nav-scrutiny-queue" class="flex items-center justify-between px-3 py-2 rounded-md text-slate-700 hover:bg-slate-50 hover:text-slate-900 transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">inbox</span>
            <span>Review Queue</span>
          </div>
          <span class="font-code-tabular text-[10px] bg-rose-50 text-rose-700 border border-rose-200 px-1.5 py-0.5 rounded font-bold">8</span>
        </a>

        <a onclick="switchView('institution')" id="nav-institution" class="flex items-center justify-between px-3 py-2 rounded-md text-slate-700 hover:bg-slate-50 hover:text-slate-900 transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">domain</span>
            <span>Institution Portal</span>
          </div>
          <span class="font-code-tabular text-[10px] text-slate-500">4 Slots</span>
        </a>

        <a onclick="switchView('director-radar')" id="nav-director-radar" class="flex items-center justify-between px-3 py-2 rounded-md text-slate-700 hover:bg-slate-50 hover:text-slate-900 transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">radar</span>
            <span>Director Risk Radar</span>
          </div>
          <span class="font-code-tabular text-[10px] text-rose-600 font-bold">Alerts</span>
        </a>

        <a onclick="switchView('benchmark')" id="nav-benchmark" class="flex items-center justify-between px-3 py-2 rounded-md text-slate-700 hover:bg-slate-50 hover:text-slate-900 transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">analytics</span>
            <span>Model Benchmark</span>
          </div>
          <span class="font-code-tabular text-[10px] text-emerald-700 font-bold">94.2%</span>
        </a>

        <a onclick="switchView('rulebook')" id="nav-rulebook" class="flex items-center justify-between px-3 py-2 rounded-md text-slate-700 hover:bg-slate-50 hover:text-slate-900 transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">gavel</span>
            <span>APH 2024-25 Rules</span>
          </div>
          <span class="font-code-tabular text-[10px] text-emerald-700 font-bold">Active</span>
        </a>

        <a onclick="switchView('upload')" id="nav-upload" class="flex items-center justify-between px-3 py-2 rounded-md text-slate-700 hover:bg-slate-50 hover:text-slate-900 transition-colors cursor-pointer">
          <div class="flex items-center gap-2">
            <span class="material-symbols-outlined text-[17px]">cloud_upload</span>
            <span>Live Forensics Lab</span>
          </div>
          <span class="font-code-tabular text-[10px] text-blue-700 font-bold">Upload</span>
        </a>
      </nav>
    </div>

    <!-- Bottom Sidebar Status Badge -->
    <div class="p-3 border-t border-slate-200 bg-slate-50">
      <div class="rounded-lg border border-slate-200 bg-white p-2.5 flex flex-col gap-1 text-[11px] font-code-tabular">
        <div class="flex items-center justify-between text-slate-600">
          <span>OCR ENGINE</span>
          <span class="text-emerald-700 font-bold">SURYA + TESS</span>
        </div>
        <div class="w-full bg-slate-200 h-1.5 rounded-full overflow-hidden">
          <div class="bg-blue-600 h-full w-[85%]"></div>
        </div>
        <div class="flex justify-between items-center text-slate-600 mt-0.5">
          <span>ELA + DCT pHash</span>
          <span class="text-slate-900 font-bold">Armed</span>
        </div>
      </div>
    </div>
  </aside>

  <!-- =========================================================================
       MAIN CONTENT CONTAINER (STARTS AT PT-16 = 64PX EXACTLY)
       ========================================================================= -->
  <div class="pl-64 pt-16 min-h-screen bg-slate-50">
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
