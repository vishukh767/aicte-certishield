import { api } from './api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const vClass = v => (/FLAG|CRIT/i.test(v) ? 'hi' : /SCRUT|HIGH|MED/i.test(v) ? 'med' : 'ok');

const WORKSTATIONS = [
  { id: 'cockpit', route: '#cockpit', icon: '', title: 'Scrutiny Cockpit', desc: 'Forensic inspection & statutory dock', tags: ['cockpit', 'forensic', 'ela', 'tamper', 'splice', 'pixel', 'heatmap', 'photo'] },
  { id: 'queue', route: '#queue', icon: '', title: 'Review Queue', desc: 'Prioritised triage queue & inspection SLAs', tags: ['queue', 'triage', 'backlog', 'sla', 'priority', 'cases'] },
  { id: 'lab', route: '#lab', icon: '', title: 'Document Intake Lab', desc: 'Upload local scans and multi-page PDFs up to 25 MB', tags: ['lab', 'intake', 'upload', 'scan', 'pdf', 'offline'] },
  { id: 'radar', route: '#radar', icon: '', title: 'Directorate Risk Radar', desc: 'Cross-regional compliance distribution & holds', tags: ['radar', 'risk', 'director', 'regional', 'state', 'portfolio'] },
  { id: 'institution', route: '#institution', icon: '', title: 'Institution Dossier Vault', desc: 'College profiles, land parcel contiguity & vaults', tags: ['institution', 'dossier', 'college', 'pid', 'land', 'faculty', 'vault'] },
  { id: 'rules', route: '#rules', icon: '', title: 'APH Rules Handbook', desc: 'Approval Process Handbook (APH 2024–25) criteria', tags: ['rules', 'handbook', 'aph', 'clause', 'statutory', 'criteria', '6.1', '6.2'] },
  { id: 'benchmark', route: '#benchmark', icon: '', title: 'Transparency Report', desc: 'Statutory compliance audit & holdout report', tags: ['benchmark', 'transparency', 'accuracy', 'precision', 'recall', 'report'] },
  { id: 'audit', route: '#audit', icon: '', title: 'Scrutiny Audit Log', desc: 'Activity stream of rulings & timestamps', tags: ['audit', 'activity', 'log', 'trail', 'timestamp', 'history', 'decision'] }
];

export async function openUniversalSearch(initialQuery = '') {
  const qClean = (initialQuery || '').trim();
  const qLower = qClean.toLowerCase();

  // Direct tool match
  const directWs = WORKSTATIONS.find(w => w.id === qLower || w.title.toLowerCase() === qLower);
  if (directWs) { window.location.hash = directWs.route; return; }

  const modal = document.createElement('div');
  modal.className = 'modal-backdrop';
  modal.id = 'universalSearchModal';
  modal.innerHTML = `
    <div class="modal-card" style="max-width:880px;width:95%;max-height:88vh;display:flex;flex-direction:column;border-radius:12px;overflow:hidden;background:#FFF;box-shadow:0 20px 45px rgba(0,0,0,0.2)">
      <div style="background:#0F2C59;color:#FFF;padding:14px 20px;display:flex;align-items:center;justify-content:space-between">
        <div>
          <div style="font-size:15px;font-weight:800;display:flex;align-items:center;gap:8px"><span>National Scrutiny Portal Search</span></div>
          <div style="font-size:11px;color:#94A3B8;margin-top:2px">Unified statutory search across Institutions, Documents, Triage Cases &amp; Workstations</div>
        </div>
        <button id="btnSearchClose" style="background:rgba(255,255,255,0.12);color:#FFF;border:none;font-size:20px;width:32px;height:32px;border-radius:6px;cursor:pointer">&times;</button>
      </div>
      <div style="padding:10px 20px;background:#F8FAFC;border-bottom:1px solid #E2E8F0;display:flex;flex-wrap:wrap;align-items:center;gap:10px">
        <input type="text" id="uniSearchIn" value="${esc(qClean)}" placeholder="Search College PID, Document Category, Case ID, or Workstation..." style="flex:1;min-width:260px;padding:8px 12px;border:1px solid #CBD5E1;border-radius:6px;font-size:13px">
        <div style="display:flex;gap:6px" id="uniFilterBar">
          <button class="small pri" data-cat="all">All</button>
          <button class="small" data-cat="inst">Institutions</button>
          <button class="small" data-cat="docs">Documents</button>
          <button class="small" data-cat="cases">Cases</button>
          <button class="small" data-cat="tools">Tools</button>
        </div>
      </div>
      <div id="uniResultsBody" style="flex:1;overflow-y:auto;padding:14px 20px;min-height:260px;background:#FAFAFA"><div class="skel" style="height:180px"></div></div>
      <div style="padding:8px 20px;background:#F8FAFC;border-top:1px solid #E2E8F0;display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#64748B">
        <span id="uniResultCount">Searching...</span>
        <button id="btnDismissUni" class="small" style="font-weight:600">Close</button>
      </div>
    </div>`;
  document.body.appendChild(modal);

  const close = () => { modal.remove(); document.removeEventListener('keydown', onEsc); };
  const onEsc = e => { if (e.key === 'Escape') close(); };
  document.addEventListener('keydown', onEsc);
  modal.onclick = e => { if (e.target === modal) close(); };
  modal.querySelector('#btnSearchClose').onclick = close;
  modal.querySelector('#btnDismissUni').onclick = close;

  const inEl = modal.querySelector('#uniSearchIn'), bodyEl = modal.querySelector('#uniResultsBody'), countEl = modal.querySelector('#uniResultCount');
  let currentCat = 'all';

  async function executeSearch(term = '') {
    const t = term.trim().toLowerCase();
    bodyEl.innerHTML = '<div class="muted small" style="padding:28px;text-align:center">Querying regulatory databases...</div>';
    try {
      const [insts, docs, qRes] = await Promise.all([
        api.institutions({ search: t, limit: 8 }).catch(() => []),
        api.documents({ search: t, limit: 8 }).catch(() => []),
        api.queue({ search: t, limit: 8 }).catch(() => ({ items: [] }))
      ]);
      const cases = qRes.items || [];
      const matchedTools = WORKSTATIONS.filter(w => !t || w.tags.some(tag => tag.includes(t)) || w.title.toLowerCase().includes(t));
      renderResults({ term: t, insts, docs, cases, tools: matchedTools });
    } catch (e) { bodyEl.innerHTML = `<div class="panel-err small" style="margin:20px">${esc(e.message)}</div>`; }
  }

  function renderResults({ term, insts, docs, cases, tools }) {
    const totalCount = insts.length + docs.length + cases.length + tools.length;
    countEl.textContent = `Found ${totalCount} match${totalCount === 1 ? '' : 'es'} across official repositories`;
    if (totalCount === 0) {
      bodyEl.innerHTML = `<div style="padding:36px;text-align:center"><div style="font-size:14px;font-weight:700">No records matching "${esc(term)}"</div><div class="muted small" style="margin:4px auto 14px;max-width:400px">Search College Name (e.g., "Bhopal", "MIT"), PID ("1-2867825"), Document Type ("Fire", "Land"), or Workstation ("Queue", "Rules").</div></div>`;
      return;
    }

    let h = '';
    if ((currentCat === 'all' || currentCat === 'tools') && tools.length) {
      h += `<div style="margin-bottom:14px"><div style="font-size:11px;font-weight:800;color:#64748B;text-transform:uppercase;margin-bottom:6px">Workstations (${tools.length})</div><div style="display:grid;grid-template-columns:repeat(auto-fill, minmax(240px, 1fr));gap:8px">`;
      tools.forEach(w => {
        h += `<div class="card" style="padding:10px;cursor:pointer;border:1px solid #CBD5E1;background:#FFF" data-open-route="${w.route}"><div style="font-weight:700;color:var(--pri);font-size:13px">${w.icon} ${esc(w.title)}</div><div class="muted small" style="font-size:11px;margin:2px 0 6px">${esc(w.desc)}</div><div style="font-size:11px;color:var(--pri);font-weight:700">Launch &rarr;</div></div>`;
      });
      h += '</div></div>';
    }

    if ((currentCat === 'all' || currentCat === 'inst') && insts.length) {
      h += `<div style="margin-bottom:14px"><div style="font-size:11px;font-weight:800;color:#64748B;text-transform:uppercase;margin-bottom:6px">Institutions Registry (${insts.length})</div><div style="display:flex;flex-direction:column;gap:6px">`;
      insts.forEach(it => {
        const pid = it.institution_id || it.application_id;
        h += `<div class="card" style="padding:9px 12px;background:#FFF;border:1px solid #E2E8F0;display:flex;align-items:center;justify-content:space-between;gap:8px"><div><div style="font-size:13px;font-weight:700">${esc(it.institution_name)}</div><div class="small muted mono" style="font-size:11px">PID: ${esc(pid)} • ${esc(it.city || '')}, ${esc(it.state || it.region || '')}</div></div><button class="small pri" style="white-space:nowrap" data-open-inst="${esc(pid)}">Open Dossier &rarr;</button></div>`;
      });
      h += '</div></div>';
    }

    if ((currentCat === 'all' || currentCat === 'docs') && docs.length) {
      h += `<div style="margin-bottom:14px"><div style="font-size:11px;font-weight:800;color:#64748B;text-transform:uppercase;margin-bottom:6px">Scrutinized Documents (${docs.length})</div><div style="display:flex;flex-direction:column;gap:6px">`;
      docs.forEach(d => {
        h += `<div class="card" style="padding:9px 12px;background:#FFF;border:1px solid #E2E8F0;display:flex;align-items:center;justify-content:space-between;gap:8px"><div><div style="font-size:13px;font-weight:700">${esc(d.doc_type || 'Statutory Filing')}</div><div class="small muted" style="font-size:11px">${esc(d.institution_name)} • Ref: ${esc(d.doc_reference_number || d.doc_id)}</div></div><span class="chip ${vClass(d.verification_status)}">${esc(d.verification_status || 'VERIFIED')}</span></div>`;
      });
      h += '</div></div>';
    }

    if ((currentCat === 'all' || currentCat === 'cases') && cases.length) {
      h += `<div style="margin-bottom:14px"><div style="font-size:11px;font-weight:800;color:#64748B;text-transform:uppercase;margin-bottom:6px">Triage Backlog Cases (${cases.length})</div><div style="display:flex;flex-direction:column;gap:6px">`;
      cases.forEach(c => {
        h += `<div class="card" style="padding:9px 12px;background:#FFF;border:1px solid #E2E8F0;display:flex;align-items:center;justify-content:space-between;gap:8px"><div><div style="font-size:13px;font-weight:700">${esc(c.institution_name)}</div><div class="small muted mono" style="font-size:11px">Case: ${esc(c.app_id)} • ${esc(c.doc_title || c.doc_type)}</div></div><div style="display:flex;align-items:center;gap:6px"><span class="chip ${vClass(c.verdict)}">${esc(c.verdict)}</span><button class="small" data-open-route="#queue">Queue &rarr;</button></div></div>`;
      });
      h += '</div></div>';
    }

    bodyEl.innerHTML = h;
    bodyEl.querySelectorAll('[data-open-route]').forEach(el => { el.onclick = () => { close(); window.location.hash = el.dataset.openRoute; }; });
    bodyEl.querySelectorAll('[data-open-inst]').forEach(el => { el.onclick = () => { close(); window.__certishield_inst_to_load = el.dataset.openInst; window.location.hash = '#institution'; }; });
  }

  modal.querySelectorAll('#uniFilterBar button').forEach(btn => {
    btn.onclick = () => {
      modal.querySelectorAll('#uniFilterBar button').forEach(b => b.classList.remove('pri'));
      btn.classList.add('pri');
      currentCat = btn.dataset.cat;
      executeSearch(inEl.value);
    };
  });

  let debounce;
  inEl.oninput = () => { clearTimeout(debounce); debounce = setTimeout(() => executeSearch(inEl.value), 260); };
  inEl.onkeydown = e => { if (e.key === 'Enter') { clearTimeout(debounce); executeSearch(inEl.value); } };
  await executeSearch(qClean);
}

export async function openListModal(type, initialQuery = '', S_queue = []) {
  let items = [], title = '', icon = '', sub = '', ph = '';
  const modal = document.createElement('div');
  modal.className = 'modal-backdrop';
  modal.id = 'statListModal';
  modal.innerHTML = '<div class="modal-card" style="max-width:860px;width:95%;padding:24px;text-align:center"><div class="skel" style="height:220px"></div></div>';
  document.body.appendChild(modal);

  const close = () => { modal.remove(); document.removeEventListener('keydown', onEsc); };
  const onEsc = e => { if (e.key === 'Escape') close(); };
  document.addEventListener('keydown', onEsc);
  modal.onclick = e => { if (e.target === modal) close(); };

  try {
    if (type === 'inst') {
      title = 'Registered Institutions Directory (300)';
      icon = ''; sub = 'Official approval bureau institutional directory & verification status';
      ph = 'Filter by College Name, State, PID...';
      items = await api.institutions({ search: initialQuery, limit: 100 }).catch(() => []);
    } else if (type === 'docs') {
      title = 'Scrutinized Institutional Documents (4,019)';
      icon = ''; sub = 'Regulatory filing vault for technical education scrutiny under APH 2024–25';
      ph = 'Filter by Document Category, College, Ref...';
      items = await api.documents({ search: initialQuery, limit: 100 }).catch(() => []);
    } else {
      title = 'Scrutiny Triage Backlog (56 Cases)';
      icon = ''; sub = 'Pending scrutiny applications prioritized by compliance risk score & statutory SLA';
      ph = 'Filter by Application ID, Institution, Verdict...';
      items = S_queue.length ? S_queue : (await api.queue({ search: initialQuery }).catch(() => ({}))).items || [];
    }
    renderModalList(modal, { type, title, icon, sub, ph, items, initialQuery, close });
  } catch (e) {
    modal.innerHTML = `<div class="modal-card" style="max-width:540px;padding:24px"><div class="panel-err">${esc(e.message)}</div><button class="small" style="margin-top:14px" id="btnCloseErr">Close</button></div>`;
    modal.querySelector('#btnCloseErr').onclick = close;
  }
}

function renderModalList(modal, M) {
  let list = [...M.items];
  const renderTable = () => {
    const q = (modal.querySelector('#modalSearchIn')?.value || '').toLowerCase().trim();
    const filtered = q ? list.filter(i => JSON.stringify(i).toLowerCase().includes(q)) : list;
    const cnt = modal.querySelector('#modalCount');
    if (cnt) cnt.textContent = `${filtered.length} Records`;
    const tbl = modal.querySelector('#modalTableArea');
    if (!tbl) return;

    if (!filtered.length) {
      tbl.innerHTML = '<div class="muted small" style="padding:32px;text-align:center">No records matching search query.</div>';
      return;
    }

    if (M.type === 'inst') {
      tbl.innerHTML = `<table style="width:100%;font-size:12px;text-align:left">
        <thead><tr><th style="width:110px">Institution PID</th><th>Institution Name</th><th>State / Region</th><th style="width:120px">Compliance</th><th>Action</th></tr></thead>
        <tbody>${filtered.map(it => `<tr>
          <td class="mono small font-bold">${esc(it.institution_id || it.application_id)}</td>
          <td><strong>${esc(it.institution_name)}</strong><br><span class="muted small">${esc(it.city || '')}</span></td>
          <td>${esc(it.state || it.region || '')}</td>
          <td><span class="chip ${vClass(it.validation_status)}">${esc(it.validation_status || 'Validated')}</span></td>
          <td><button class="small" data-load-inst="${esc(it.institution_id || it.application_id)}">Open Dossier</button></td>
        </tr>`).join('')}</tbody></table>`;
      tbl.querySelectorAll('[data-load-inst]').forEach(b => {
        b.onclick = () => { M.close(); window.__certishield_inst_to_load = b.dataset.loadInst; window.location.hash = '#institution'; };
      });
    } else if (M.type === 'docs') {
      tbl.innerHTML = `<table style="width:100%;font-size:12px;text-align:left">
        <thead><tr><th style="width:110px">Doc ID</th><th>Document Category</th><th>Institution Name</th><th style="width:120px">Status</th></tr></thead>
        <tbody>${filtered.map(it => `<tr>
          <td class="mono small font-bold">${esc(it.doc_id || it.doc_reference_number)}</td>
          <td><strong>${esc(it.doc_type || 'Statutory Filing')}</strong><br><span class="muted small">${esc(it.issuing_authority || '')}</span></td>
          <td>${esc(it.institution_name)}</td>
          <td><span class="chip ${vClass(it.verification_status)}">${esc(it.verification_status || 'VERIFIED')}</span></td>
        </tr>`).join('')}</tbody></table>`;
    } else {
      tbl.innerHTML = `<table style="width:100%;font-size:12px;text-align:left">
        <thead><tr><th style="width:120px">Application ID</th><th>Institution Name</th><th>Document Title</th><th style="width:90px">Verdict</th><th style="width:90px">Action</th></tr></thead>
        <tbody>${filtered.map(it => `<tr>
          <td class="mono small font-bold">${esc(it.app_id)}</td>
          <td><strong>${esc(it.institution_name)}</strong></td>
          <td>${esc(it.doc_title || it.doc_type)}</td>
          <td><span class="chip ${vClass(it.verdict)}">${esc(it.verdict)}</span></td>
          <td><button class="small" onclick="window.location.hash='#queue'">Review</button></td>
        </tr>`).join('')}</tbody></table>`;
    }
  };

  modal.innerHTML = `
    <div class="modal-card" style="max-width:860px;width:95%;max-height:85vh;display:flex;flex-direction:column;border-radius:12px;overflow:hidden;background:#FFF">
      <div style="background:#0F2C59;color:#FFF;padding:14px 20px;display:flex;align-items:center;justify-content:space-between">
        <div>
          <div style="font-size:15px;font-weight:800;display:flex;align-items:center;gap:8px"><span>${M.icon}</span><span>${esc(M.title)}</span></div>
          <div style="font-size:11px;color:#94A3B8;margin-top:2px">${esc(M.sub)}</div>
        </div>
        <button id="btnCloseModal" style="background:rgba(255,255,255,0.12);color:#FFF;border:none;font-size:20px;width:32px;height:32px;border-radius:6px;cursor:pointer">&times;</button>
      </div>
      <div style="padding:10px 20px;background:#F8FAFC;border-bottom:1px solid #E2E8F0;display:flex;align-items:center;gap:12px">
        <input type="text" id="modalSearchIn" value="${esc(M.initialQuery || '')}" placeholder="${esc(M.ph)}" style="flex:1;padding:8px 12px;border:1px solid #CBD5E1;border-radius:6px;font-size:13px">
        <span id="modalCount" class="chip ok small">--</span>
      </div>
      <div id="modalTableArea" style="flex:1;overflow-y:auto;padding:0 20px 20px 20px;min-height:240px"></div>
      <div style="padding:8px 20px;background:#F8FAFC;border-top:1px solid #E2E8F0;display:flex;justify-content:space-between;align-items:center;font-size:11px;color:#64748B">
        <span>AICTE Approval Bureau • Scrutiny Management System</span>
        <button id="btnDismissModal" class="small" style="font-weight:600">Close List</button>
      </div>
    </div>`;

  modal.querySelector('#btnCloseModal').onclick = M.close;
  modal.querySelector('#btnDismissModal').onclick = M.close;
  modal.querySelector('#modalSearchIn').oninput = renderTable;
  renderTable();
}
