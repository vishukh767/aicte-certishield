import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const MAX_BYTES = 25 * 1024 * 1024; // 25 MB

export async function mount(root, ctx = {}) {
  const S = { file: null, uploading: false, result: null, elapsedMs: 0 };

  root.innerHTML = `<div class="lab-view">
    <div style="margin-bottom:16px">
      <h2 style="margin:0 0 4px">Forensic Upload & Inspection Lab</h2>
      <div class="muted small">Offline local document upload pipeline. Supports PDF and raster scans (PNG, JPEG) up to 25 MB.</div>
    </div>

    <div class="grid" style="grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:16px">
      <!-- UPLOAD & CONFIG CARD -->
      <div class="card">
        <div id="dropZone" class="drop-zone" tabindex="0" role="region" aria-label="Document file drop zone">
          <strong>Drag & drop document scan or PDF here</strong>
          <div class="muted small" style="margin-top:4px">or click to browse local files (max 25 MB)</div>
          <input type="file" id="labFile" accept=".png,.jpg,.jpeg,.pdf" style="display:none">
          <div id="fileInfo" class="mono small font-bold" style="margin-top:8px;color:var(--acc)"></div>
        </div>

        <div class="grid" style="margin-top:16px;grid-template-columns:1fr 1fr;gap:12px">
          <div>
            <label class="small font-bold">Document Category:
              <select id="labDocType" style="width:100%;margin-top:4px;padding:6px;border:1px solid var(--line);border-radius:var(--r)">
                <option value="FIRE_SAFETY_NOC">Municipal Fire Safety NOC</option>
                <option value="LAND_DEED">Land Conversion / Title Deed</option>
                <option value="ARCHITECT_CERTIFICATE">Architect Stability Certificate</option>
                <option value="BANK_FDR">Bank FDR / Deposit Receipt</option>
              </select>
            </label>
          </div>
          <div>
            <label class="small font-bold">Declared Built-up Area (m²):
              <input type="number" id="labArea" value="11250" style="width:100%;margin-top:4px;padding:6px;border:1px solid var(--line);border-radius:var(--r)">
            </label>
          </div>
        </div>

        <div style="margin-top:12px">
          <label class="small font-bold">Applicant Institution Name:
            <input type="text" id="labInst" value="Autonomous Institute of Technology & Research" style="width:100%;margin-top:4px;padding:6px;border:1px solid var(--line);border-radius:var(--r)">
          </label>
        </div>

        <div class="bar" style="margin-top:16px">
          <button id="btnUpload" class="pri" style="padding:8px 16px font-weight:600">Run Forensic & Statutory Analysis</button>
          <span class="grow"></span>
          <span id="labStatus" class="small muted mono"></span>
        </div>
        <div class="err" id="labErr" role="status" aria-live="polite"></div>
      </div>

      <!-- RESULTS PANEL -->
      <div class="card" id="labResultCard">
        <h3 style="margin-top:0">Scrutiny Findings &amp; Evaluation</h3>
        <div id="labResultContent">
          <p class="muted">Upload an institutional document to verify statutory compliance, validity, and municipal authority issue under APH 2024–25.</p>
        </div>
      </div>
    </div>
  </div>`;

  const dropZone = root.querySelector('#dropZone');
  const labFile = root.querySelector('#labFile');
  const fileInfo = root.querySelector('#fileInfo');
  const btnUpload = root.querySelector('#btnUpload');
  const labErr = root.querySelector('#labErr');
  const labStatus = root.querySelector('#labStatus');
  const labResultContent = root.querySelector('#labResultContent');

  function handleFile(f) {
    labErr.textContent = '';
    if (!f) return;
    if (f.size > MAX_BYTES) {
      const mb = (f.size / (1024 * 1024)).toFixed(1);
      labErr.textContent = `File size ${mb} MB exceeds the 25 MB statutory limit. Upload rejected.`;
      S.file = null;
      fileInfo.textContent = '';
      return;
    }
    S.file = f;
    const mb = (f.size / (1024 * 1024)).toFixed(2);
    fileInfo.textContent = `Selected: ${f.name} (${mb} MB)`;
  }

  dropZone.onclick = () => labFile.click();
  dropZone.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); labFile.click(); } };
  labFile.onchange = () => handleFile(labFile.files[0]);

  ['dragenter', 'dragover'].forEach(ev => {
    dropZone.addEventListener(ev, e => { e.preventDefault(); dropZone.classList.add('drag-over'); });
  });
  ['dragleave', 'drop'].forEach(ev => {
    dropZone.addEventListener(ev, e => { e.preventDefault(); dropZone.classList.remove('drag-over'); });
  });
  dropZone.addEventListener('drop', e => {
    if (e.dataTransfer?.files?.[0]) handleFile(e.dataTransfer.files[0]);
  });

  btnUpload.onclick = async () => {
    labErr.textContent = '';
    if (!S.file) {
      labErr.textContent = 'Please select a document image or PDF file first.';
      return;
    }
    const docType = root.querySelector('#labDocType').value;
    const area = parseFloat(root.querySelector('#labArea').value) || 12000.0;
    const inst = root.querySelector('#labInst').value.trim() || 'Uploaded Institution';

    const formData = new FormData();
    formData.append('file', S.file);
    formData.append('doc_type', docType);
    formData.append('declared_area', String(area));
    formData.append('institution_name', inst);

    btnUpload.disabled = true;
    labStatus.textContent = 'Analyzing locally...';
    labResultContent.innerHTML = '<div class="skel" style="height:140px"></div>';

    const t0 = performance.now();
    try {
      const res = await api.upload(formData);
      const elapsedMs = Math.round(performance.now() - t0);
      S.result = res;
      S.elapsedMs = elapsedMs;
      renderResult(res);
      ctx.toast?.('Document scrutiny completed');
    } catch (e) {
      labErr.textContent = e.message;
      labResultContent.innerHTML = `<div class="panel-err">${esc(e.message)}</div>`;
    } finally {
      btnUpload.disabled = false;
      labStatus.textContent = '';
    }
  };

  function renderResult(d) {
    const fa = d.forensic_audit || {};
    const hasTamper = Boolean(fa.ela_metrics?.tamper_detected);
    const hasDup = Boolean(fa.duplicate_detected);
    const violCount = d.statutory_violations?.length || 0;

    labResultContent.innerHTML = `
      <div class="verdict" style="margin-bottom:12px">
        <span class="score mono">${esc(fa.integrity_score ?? '--')}</span><span class="muted">/100</span>
        <span class="chip ${/FLAG/i.test(fa.overall_verdict) ? 'hi' : 'ok'}">${esc(fa.overall_verdict)}</span>
        <span class="grow"></span>
        <span class="muted small">${esc(d.doc_type || 'SCRUTINY')}</span>
      </div>
      <table>
        <tr><th>Inspection Check</th><th>Regulatory Status</th></tr>
        <tr><td>Document Authenticity</td><td>${hasTamper ? '<span class="chip hi">Tampering Flagged</span>' : '<span class="chip ok">Authentic</span>'}</td></tr>
        <tr><td>Date Splice &amp; Validity</td><td>${hasTamper ? '<span class="chip hi">Date Anomaly Detected</span>' : '<span class="chip ok">Verified Valid</span>'}</td></tr>
        <tr><td>Multi-College Title Check</td><td>${hasDup ? '<span class="chip hi">Duplicate Matched</span>' : '<span class="chip ok">Unique Filing</span>'}</td></tr>
        <tr><td>Statutory Violations Count</td><td class="mono font-bold" style="color:${violCount > 0 ? 'var(--hi)' : 'var(--ok)'}">${violCount}</td></tr>
      </table>
      <div style="margin-top:16px">
        <button id="btnOpenCockpit" class="pri" style="width:100%">Open Result in Scrutiny Cockpit &rarr;</button>
      </div>
    `;

    labResultContent.querySelector('#btnOpenCockpit').onclick = () => {
      window.__certishield_uploaded_data = d;
      window.location.hash = '#cockpit';
    };
  }

  return { unmount: () => { root.innerHTML = ''; } };
}
