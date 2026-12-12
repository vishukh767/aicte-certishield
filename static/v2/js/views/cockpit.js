import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const isHard = b => ['CRITICAL', 'HIGH'].includes(String(b?.severity || '').toUpperCase());
const vClass = v => (/FLAG/i.test(v) ? 'hi' : /SCRUT/i.test(v) ? 'med' : 'ok');

export async function mount(root, ctx = {}) {
  const S = { data: null, sel: null, zoom: 1, id: null, splitPos: 50 };
  root.innerHTML = '<div class="cockpit-view" id="cockpitRoot"><div id="body"><div class="skel" style="height:480px;margin:24px"></div></div></div>';
  const body = root.querySelector('#body');

  function render() {
    if (!S.data) { renderEmptyUpload(); return; }
    const d = S.data, fa = d.forensic_audit || {}, vl = d.visual_layers || {};
    const boxes = d.bounding_boxes || [], viol = d.statutory_violations || [];
    const isDup = Boolean(fa.duplicate_detected), pid = d.institution?.pid || '1-UPLOAD-LIVE';

    body.innerHTML = `
      <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:12px">
        <button id="btnNewDoc" class="btn-tb font-bold" style="display:inline-flex;align-items:center;gap:6px;padding:6px 14px;background:#0F2C59;color:#FFFFFF;border:none;border-radius:var(--r);cursor:pointer" title="Clear current analysis and upload a new document">
          <span>&larr; Scrutinize Another Document</span>
        </button>
        <div class="small mono font-bold muted" style="background:#FFFFFF;padding:6px 14px;border:1px solid var(--line);border-radius:var(--r)">
          ${esc(d.filename || d.title || 'Submitted Document')} &bull; ${esc(d.institution?.name || 'Applicant Institution')}
        </div>
      </div>

      <div class="cockpit-grid">
        <div class="cockpit-card stage-card">
          <div class="cockpit-toolbar">
            <div class="tb-group">
              <label class="toggle-pill" title="Toggle anomaly bounding boxes"><input type="checkbox" id="cbBox" checked> <span>Findings</span></label>
              <label class="toggle-pill" title="Toggle ELA heatmap overlay"><input type="checkbox" id="cbEla" checked> <span>ELA</span></label>
            </div>
            <div class="tb-slider-wrap">
              <span class="small muted">ELA Blend:</span>
              <input type="range" id="ela" min="0" max="100" value="0" aria-label="ELA opacity" class="ela-slider">
              <span id="elaOut" class="mono ela-val">0%</span>
            </div>
            <div class="tb-group tb-zoom">
              <button id="zo" class="btn-tb" aria-label="Zoom out" title="Zoom out [-]">-</button>
              <span id="zv" class="mono tb-zoom-val">100%</span>
              <button id="zi" class="btn-tb" aria-label="Zoom in (Max 100%)" title="Zoom in (Max 100%)" disabled>+</button>
              <button id="zf" class="btn-tb" title="Fit to 100%">100%</button>
            </div>
          </div>
          ${isDup ? `<div class="split-notice small">
            <div class="split-notice-title"><span class="chip hi">Duplicate Matched</span> <strong>Reference Match:</strong> ${esc(fa.matched_institution || 'Archived Application')}</div>
            <div class="split-hint muted">Perceptual hash collision. Drag divider handle to compare submissions side-by-side.</div>
          </div>
          <div class="split-container" id="splitContainer">
            <div class="split-pane split-left" style="width:${S.splitPos}%"><img src="${vl.original_image}" alt="Submitted scan"><span class="split-label left">Submitted Application Scan</span></div>
            <div class="split-divider" id="splitDivider" title="Drag to compare" tabindex="0"><div class="split-handle">&#8646;</div></div>
            <div class="split-pane split-right" style="width:${100 - S.splitPos}%"><img src="${vl.original_image}" alt="Archived reference" class="ref-img"><span class="split-label right">Archived Reference Match</span></div>
          </div>` : `<div class="viewport"><div class="stage" id="stage">
            <img src="${vl.original_image}" alt="Submitted document">
            <img class="ela" id="elaImg" src="${vl.ela_heatmap}" alt="ELA heatmap">
            <svg viewBox="0 0 ${vl.width || 1000} ${vl.height || 1400}" id="svg">${boxes.map(b => `<rect data-id="${esc(b.id)}" class="${isHard(b) ? 'hard' : 'soft'}" x="${b.box[0]}" y="${b.box[1]}" width="${b.box[2] - b.box[0]}" height="${b.box[3] - b.box[1]}"><title>${esc(b.label)}</title></rect>`).join('')}</svg>
          </div></div>`}
        </div>
        <div class="cockpit-sidebar">
          <div class="cockpit-card">
            <div class="verdict-hero">
              <div class="score-display">
                <span class="score-num mono">${esc(fa.integrity_score ?? '--')}</span><span class="score-max muted">/100</span>
              </div>
              <div class="verdict-meta">
                <div class="verdict-chips"><span class="chip ${vClass(fa.overall_verdict)} verdict-badge">${esc(fa.overall_verdict || 'PENDING')}</span></div>
                <div class="doc-title">${esc(d.title || d.filename || 'Uploaded Document')}</div>
                <div class="inst-info muted small">${esc(d.institution?.name || '')} <span class="mono">(PID: ${esc(pid)})</span></div>
              </div>
            </div>
            <div class="findings-header-row"><strong>Statutory &amp; Forensic Findings (${boxes.length + viol.length})</strong></div>
            <div id="panel" class="cockpit-panel"></div>
          </div>
          <div class="cockpit-card decision-dock">
            <div class="decision-head"><strong>Statutory Ruling Action</strong><span class="muted small">APH 2024–25 Compliance</span></div>
            <div class="decision-bar">
              <button class="btn-decision btn-accept" id="bA" title="Shortcut: a"><span>Accept Document</span> <kbd class="kbadge">a</kbd></button>
              <button class="btn-decision btn-resubmit" id="bR" title="Shortcut: r"><span>Request Resubmission</span> <kbd class="kbadge">r</kbd></button>
              <button class="btn-decision btn-reject" id="bX" title="Shortcut: x"><span>Not Accepted</span> <kbd class="kbadge">x</kbd></button>
            </div>
            <div class="justification-box">
              <textarea id="note" rows="2" placeholder="Mandatory scrutiny justification note (required if accepting flagged document)..."></textarea>
            </div>
            <div class="hold-action-row">
              <button id="bFreeze" class="btn-freeze" title="Simulate referral hold notice">Simulated approval hold notice (draft, not legally issued)</button>
            </div>
            <div class="err" id="msg" role="status" aria-live="polite"></div>
          </div>
        </div>
      </div>`;
    wire(boxes, viol); panel(boxes, viol); zoom(S.zoom);
  }

  function panel(boxes, viol) {
    const p = body.querySelector('#panel'); if (!p) return;
    const bHtml = boxes.map(b => `<div class="find-card ${S.sel === b.id ? 'sel' : ''} ${isHard(b) ? 'hard-edge' : 'soft-edge'}" tabindex="0" data-id="${esc(b.id)}">
      <div class="find-top"><span class="chip ${isHard(b) ? 'hi' : 'med'}">${isHard(b) ? 'Hard finding [!]' : 'Soft signal [i]'}</span><span class="mono small muted">${esc(b.id)}</span></div>
      <div class="find-title"><strong>${esc(b.label)}</strong></div><p class="find-desc muted small">${esc(b.description)}</p>
      ${b.violation ? `<div class="find-clause mono small">${esc(b.violation)}</div>` : ''}</div>`).join('');
    const vHtml = viol.map(v => `<div class="find-card hard-edge"><div class="find-top"><span class="chip hi">${esc(v.severity)} [!]</span></div>
      <div class="find-title"><strong>${esc(v.title)}</strong></div><p class="find-desc muted small">${esc(v.message)}</p>
      <div class="find-clause mono small">${esc(v.clause || '')}</div></div>`).join('');
    p.innerHTML = bHtml + vHtml || '<div class="empty-findings muted">No anomalies detected. Document passed all statutory criteria.</div>';
  }

  function wire(boxes, viol) {
    const btnNew = body.querySelector('#btnNewDoc');
    if (btnNew) btnNew.onclick = () => { S.data = null; S.id = null; renderEmptyUpload(); };
    const ela = body.querySelector('#ela'); if (ela) ela.oninput = () => setEla(+ela.value);
    const cbBox = body.querySelector('#cbBox'), cbEla = body.querySelector('#cbEla');
    if (cbBox) cbBox.onchange = () => { const svg = body.querySelector('#svg'); if (svg) svg.style.display = cbBox.checked ? '' : 'none'; };
    if (cbEla) cbEla.onchange = () => { const img = body.querySelector('#elaImg'); if (img) img.style.display = cbEla.checked ? '' : 'none'; };
    body.querySelector('#zo').onclick = () => zoom(S.zoom - 0.2);
    body.querySelector('#zi').onclick = () => zoom(Math.min(1.0, S.zoom + 0.2));
    body.querySelector('#zf').onclick = () => zoom(1.0);
    body.querySelectorAll('.find-card[data-id]').forEach(el => el.onclick = () => select(el.dataset.id));
    body.querySelectorAll('#svg rect').forEach(r => r.onclick = () => { select(r.dataset.id); render(); });
    body.querySelector('#bA').onclick = () => decide('accepted');
    body.querySelector('#bR').onclick = () => decide('resubmission_requested');
    body.querySelector('#bX').onclick = () => decide('rejected');
    const bFreeze = body.querySelector('#bFreeze'); if (bFreeze) bFreeze.onclick = freezeAction;

    const div = body.querySelector('#splitDivider');
    if (div) {
      let dragging = false;
      div.onmousedown = () => { dragging = true; document.body.style.cursor = 'col-resize'; };
      window.addEventListener('mouseup', () => { if (dragging) { dragging = false; document.body.style.cursor = ''; } });
      window.addEventListener('mousemove', e => {
        if (!dragging) return;
        const cont = body.querySelector('#splitContainer'); if (!cont) return;
        const rect = cont.getBoundingClientRect();
        const pct = Math.max(10, Math.min(90, ((e.clientX - rect.left) / rect.width) * 100));
        S.splitPos = pct;
        const left = cont.querySelector('.split-left'), right = cont.querySelector('.split-right');
        if (left) left.style.width = `${pct}%`; if (right) right.style.width = `${100 - pct}%`;
      });
    }
  }

  function renderEmptyUpload() {
    body.innerHTML = `<div class="cockpit-card upload-intake-card">
      <h2 class="intake-title" style="margin:0 0 8px;font-size:22px;color:var(--ink)">Upload Document for Technical Scrutiny</h2>
      <p class="muted small intake-sub" style="margin:0 0 24px;max-width:560px;margin-left:auto;margin-right:auto;line-height:1.5">
        Upload an applicant institution's document scan or photograph (PNG, JPG, PDF) to calculate Error Level Analysis (ELA), perceptual hashes, and statutory compliance.
      </p>

      <div style="max-width:540px;margin:0 auto 20px;text-align:left;display:grid;grid-template-columns:1fr 1fr;gap:12px">
        <div>
          <label class="small font-bold">Document Category:
            <select id="upDocType" style="width:100%;margin-top:4px;padding:8px;border:1px solid var(--line);border-radius:var(--r);background:var(--card);font-size:13px">
              <option value="FIRE_SAFETY_NOC">Municipal Fire Safety NOC</option>
              <option value="LAND_DEED">Land Conversion / Title Deed</option>
              <option value="ARCHITECT_CERTIFICATE">Architect Stability Certificate</option>
              <option value="BANK_FDR">Bank FDR / Deposit Receipt</option>
              <option value="EOA_APPLICATION">Extension of Approval Application</option>
            </select>
          </label>
        </div>
        <div>
          <label class="small font-bold">Applicant Institution Name:
            <input type="text" id="upInstName" placeholder="e.g. Government Engineering College" style="width:100%;margin-top:4px;padding:8px;border:1px solid var(--line);border-radius:var(--r);background:var(--card);font-size:13px">
          </label>
        </div>
      </div>

      <div class="intake-dropzone" id="dropArea" tabindex="0" role="button" aria-label="Upload document scan or photo">
        <button class="pri" type="button" style="margin-bottom:8px;padding:10px 22px;font-size:14px;pointer-events:none">Browse Document / Photo</button>
        <div class="muted small">Supports high-res photograph scans (PNG, JPG, JPEG) and multi-page PDFs (Max 25 MB)</div>
        <div class="muted small" style="margin-top:4px">Or drag and drop your file directly into this area</div>
        <input type="file" id="cockpitFile" accept=".png,.jpg,.jpeg,.pdf" style="display:none">
      </div>
      <div id="uploadStatus" class="small mono font-bold" style="margin-top:16px;min-height:22px;color:var(--acc)"></div>
    </div>`;

    const drop = body.querySelector('#dropArea'), fileIn = body.querySelector('#cockpitFile');
    if (drop && fileIn) {
      drop.onclick = () => fileIn.click();
      fileIn.onchange = async () => { const f = fileIn.files?.[0]; if (f) await handleDirectUpload(f); };
      drop.ondragover = e => { e.preventDefault(); drop.classList.add('drag'); };
      drop.ondragleave = () => drop.classList.remove('drag');
      drop.ondrop = async e => {
        e.preventDefault(); drop.classList.remove('drag');
        const f = e.dataTransfer?.files?.[0]; if (f) await handleDirectUpload(f);
      };
    }
  }

  async function handleDirectUpload(file) {
    const st = body.querySelector('#uploadStatus');
    const docType = body.querySelector('#upDocType')?.value || 'FIRE_SAFETY_NOC';
    const instName = body.querySelector('#upInstName')?.value.trim() || file.name.replace(/\.[^.]+$/, '');
    if (st) st.textContent = `Uploading and calculating Error Level Analysis (ELA) for ${file.name}...`;

    const fd = new FormData();
    fd.append('file', file);
    fd.append('doc_type', docType);
    fd.append('institution_name', instName);
    fd.append('declared_area', '12000.0');

    try {
      const res = await api.upload(fd);
      await loadData(res);
      ctx.toast?.(`Document scrutinized: ${res.forensic_audit?.overall_verdict || 'COMPLETED'}`);
    } catch (err) {
      if (st) st.textContent = `Upload failed: ${err.message}`;
    }
  }

  async function freezeAction() {
    const pid = S.data.institution?.pid || '1-UPLOAD-LIVE', note = body.querySelector('#note').value.trim();
    try {
      const res = await api.freeze(pid, note); ctx.toast?.(res.message || 'Simulated approval hold notice dispatched.');
      const m = body.querySelector('#msg'); if (m) m.innerHTML = `<span class="okmsg">[DISPATCHED] ${esc(res.message || 'Approval hold active')}</span>`;
    } catch (e) {
      const m = body.querySelector('#msg'); if (m) m.textContent = e.message;
    }
  }

  function select(id) {
    S.sel = id;
    body.querySelectorAll('.find-card').forEach(el => el.classList.toggle('sel', el.dataset.id === id));
    body.querySelectorAll('#svg rect').forEach(r => r.classList.toggle('sel', r.dataset.id === id));
    const r = body.querySelector(`#svg rect[data-id="${id}"]`); if (r) r.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function setEla(v) {
    const s = body.querySelector('#ela'), o = body.querySelector('#elaOut'), img = body.querySelector('#elaImg');
    if (s) s.value = v; if (o) o.textContent = `${v}%`;
    if (img) img.style.opacity = v / 100;
  }

  function zoom(lvl) {
    const clamped = Math.max(0.5, Math.min(1.0, Math.round(lvl * 10) / 10));
    S.zoom = clamped;
    const stage = body.querySelector('#stage'); if (stage) stage.style.transform = `scale(${clamped})`;
    const zv = body.querySelector('#zv'); if (zv) zv.textContent = `${Math.round(clamped * 100)}%`;
    const zi = body.querySelector('#zi'); if (zi) zi.disabled = clamped >= 1.0;
  }

  async function decide(action) {
    const msg = body.querySelector('#msg'), note = body.querySelector('#note').value.trim();
    msg.textContent = '';
    const pid = S.data?.institution?.pid || '1-UPLOAD-LIVE';
    try {
      await api.decision(pid, action, note);
      ctx.toast?.(`Ruling recorded: ${action}`);
      msg.innerHTML = `<span class="okmsg">Decision saved: <strong>${esc(action)}</strong></span>`; return true;
    } catch (e) { msg.textContent = e.message; return false; }
  }

  async function loadData(data) { S.data = data; S.id = data.sample_id || data.filename || 'UPLOADED'; render(); }

  async function load(id) {
    body.innerHTML = '<div class="skel"></div>'; S.id = id;
    try { S.data = await api.analyze(id); render(); }
    catch (e) { body.innerHTML = `<div class="cockpit-card panel-err">Failed to load document: ${esc(e.message)}</div>`; }
  }

  function onKey(e) {
    if (e.target.tagName === 'TEXTAREA' || e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') return;
    const ids = (S.data?.bounding_boxes || []).map(b => b.id), i = ids.indexOf(S.sel);
    if (e.key === 'a') decide('accepted'); else if (e.key === 'r') decide('resubmission_requested'); else if (e.key === 'x') decide('rejected');
    else if (e.key === 'j' && ids.length) select(ids[(i + 1) % ids.length]);
    else if (e.key === 'k' && ids.length) select(ids[(i - 1 + ids.length) % ids.length]);
    else if (e.key === 'e') { const s = body.querySelector('#ela'); setEla(+s.value > 0 ? 0 : 80); }
    else if (e.key === '+') zoom(Math.min(1.0, S.zoom + 0.2)); else if (e.key === '-') zoom(Math.max(0.5, S.zoom - 0.2));
  }

  document.addEventListener('keydown', onKey);

  // Always initialize Cockpit in clean empty state awaiting upload, unless preloaded via upload lab
  const preUploaded = window.__certishield_uploaded_data;
  window.__certishield_uploaded_data = null;
  if (preUploaded) {
    await loadData(preUploaded);
  } else {
    renderEmptyUpload();
  }

  return {
    samples: () => [], load, loadData, setEla, setTab: () => {}, zoom,
    select: i => select((S.data?.bounding_boxes?.[i] || {}).id),
    tryAccept: () => { const n = body.querySelector('#note'); if (n) n.value = ''; return decide('accepted'); },
    unmount: () => { document.removeEventListener('keydown', onKey); root.innerHTML = ''; }
  };
}
