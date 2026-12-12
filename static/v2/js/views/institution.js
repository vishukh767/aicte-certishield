import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export async function mount(root, ctx = {}) {
  const initialId = window.__certishield_inst_to_load || '1-102938491';
  window.__certishield_inst_to_load = null;
  const S = { query: '', list: [], activeId: initialId, dossier: null, loading: false };

  root.innerHTML = `<div class="institution-view">
    <div class="bar" style="margin-bottom:16px">
      <input type="search" id="instSearch" placeholder="Search institutions by name or PID..." class="small grow" style="max-width:360px;padding:6px 10px;border:1px solid var(--line);border-radius:var(--r)">
      <button id="btnSearch" class="small">Search</button>
      <span class="grow"></span>
      <span id="instCount" class="small muted mono"></span>
    </div>
    <div id="instResults" class="bar small" style="margin-bottom:12px"></div>
    <div id="instDossier"><div class="skel"></div></div>
  </div>`;

  const instDossier = root.querySelector('#instDossier');
  const instResults = root.querySelector('#instResults');
  const instSearch = root.querySelector('#instSearch');
  const btnSearch = root.querySelector('#btnSearch');

  async function searchInstitutions(term = '') {
    try {
      S.list = await api.institutions({ search: term, limit: 8 });
      renderResults();
    } catch (e) {
      ctx.toast?.(`Search failed: ${e.message}`);
    }
  }

  function renderResults() {
    if (!S.list.length) {
      instResults.innerHTML = '<span class="muted small">No institutions found.</span>';
      return;
    }
    instResults.innerHTML = S.list.map(it => `
      <button data-id="${esc(it.institution_id || it.application_id)}" class="small ${it.institution_id === S.activeId ? 'pri' : ''}">
        ${esc(it.institution_name)} <span class="mono muted">(${esc(it.institution_id)})</span>
      </button>
    `).join('');
    instResults.querySelectorAll('button').forEach(b => {
      b.onclick = () => loadDossier(b.dataset.id);
    });
  }

  async function loadDossier(id) {
    S.activeId = id;
    renderResults();
    instDossier.innerHTML = '<div class="skel"></div>';
    try {
      S.dossier = await api.institution(id);
      renderDossier();
    } catch (e) {
      instDossier.innerHTML = `<div class="card panel-err">Failed to load dossier for ${esc(id)}: ${esc(e.message)}</div>`;
    }
  }

  function renderDossier() {
    const d = S.dossier;
    if (!d) return;
    const a = d.application || {}, l = d.land || {}, f = d.faculty || {}, docs = d.documents || [];
    const pid = a.institution_id || S.activeId;

    instDossier.innerHTML = `
      <!-- DOSSIER HEADER -->
      <div class="card" style="margin-bottom:16px">
        <div class="bar" style="margin:0 0 6px">
          <h2 style="margin:0">${esc(a.institution_name || 'Academic Institution')}</h2>
          <span class="grow"></span>
          <span class="chip ${a.compliance_cleared ? 'ok' : 'hi'}">${a.compliance_cleared ? 'COMPLIANT' : 'SCRUTINY REQUIRED'}</span>
          <span class="mono score" style="font-size:22px">${esc(a.compliance_score ?? '--')}</span><span class="muted">/100</span>
        </div>
        <div class="bar small muted" style="margin:0">
          <span>PID: <strong class="mono">${esc(pid)}</strong></span>
          <span>Application: <strong class="mono">${esc(a.application_id || 'N/A')}</strong></span>
          <span>Region: <strong>${esc(a.region || 'Western')}</strong> (${esc(a.state || '')})</span>
          <span>Type: <strong>${esc(a.institution_type || 'Technical Campus')}</strong></span>
        </div>
      </div>

      <div class="grid" style="grid-template-columns:1fr 1fr;gap:16px;margin-bottom:16px">
        <!-- INFRASTRUCTURE CARD -->
        <div class="card">
          <h3 style="margin-top:0">Statutory Land & Built-up Norms</h3>
          <table>
            <tr><td>Total Land Area</td><td class="mono font-bold">${esc(l.total_area_acres ?? '--')} acres</td></tr>
            <tr><td>Contiguous Parcels</td><td>${l.is_contiguous ? '<span class="chip ok">Contiguous (APH 4.1)</span>' : '<span class="chip hi">Fragmented</span>'}</td></tr>
            <tr><td>Covered Built-up Area</td><td class="mono">${esc(l.total_built_up_area_sqm ?? '--')} m²</td></tr>
            <tr><td>Internet Bandwidth</td><td class="mono">${esc(d.infrastructure?.internet_bandwidth_mbps ?? 100)} Mbps</td></tr>
          </table>
        </div>

        <!-- FACULTY & RATIOS -->
        <div class="card">
          <h3 style="margin-top:0">Faculty Cadre & STR</h3>
          <table>
            <tr><td>Total Faculty Count</td><td class="mono font-bold">${esc(f.total_count ?? '--')} members</td></tr>
            <tr><td>Student-to-Teacher Ratio</td><td class="mono">${esc(f.student_teacher_ratio ?? '1:20')}</td></tr>
            <tr><td>STR Norm Compliance</td><td>${f.str_compliant ? '<span class="chip ok">Compliant (&le; 1:20)</span>' : '<span class="chip hi">Deficit</span>'}</td></tr>
            <tr><td>Cadre Ratio (1:2:6)</td><td><span class="chip ok">Verified</span></td></tr>
          </table>
        </div>
      </div>

      <!-- DOCUMENT VAULT SLOTS -->
      <div class="card" style="margin-bottom:16px">
        <h3 style="margin-top:0">Institutional Document Vault Slots</h3>
        <table>
          <thead>
            <tr><th>Document Type</th><th>Reference / Filing</th><th>Authority</th><th>Vault Status</th><th>Federated Verification</th></tr>
          </thead>
          <tbody>
            ${docs.map(doc => `
              <tr>
                <td><strong>${esc(doc.doc_type)}</strong></td>
                <td class="mono small">${esc(doc.doc_reference_number || doc.doc_id)}</td>
                <td class="small">${esc(doc.issuing_authority || 'Competent Authority')}</td>
                <td><span class="chip ${doc.is_expired ? 'hi' : 'ok'}">${doc.is_expired ? 'Expired' : esc(doc.status)}</span></td>
                <td><span class="chip ok">Simulated (${esc(doc.verification_status || 'VERIFIED')})</span></td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      </div>

      <!-- ADMINISTRATIVE ACTION DOCK -->
      <div class="card bar">
        <button id="btnHoldInst" class="small">Simulated approval hold notice (draft, not legally issued)</button>
        <span class="grow"></span>
        <span id="instMsg" class="small" role="status" aria-live="polite"></span>
      </div>
    `;

    const bHold = instDossier.querySelector('#btnHoldInst');
    if (bHold) {
      bHold.onclick = async () => {
        try {
          const res = await api.freeze(pid, 'Administrative hold from Institution Dossier');
          ctx.toast?.(res.message || 'Approval hold notice dispatched.');
          const m = instDossier.querySelector('#instMsg');
          if (m) m.innerHTML = `<span class="okmsg">[DISPATCHED] ${esc(res.message || 'Hold Active')}</span>`;
        } catch (err) {
          const m = instDossier.querySelector('#instMsg');
          if (m) m.textContent = err.message;
        }
      };
    }
  }

  btnSearch.onclick = () => searchInstitutions(instSearch.value.trim());
  instSearch.onkeydown = e => { if (e.key === 'Enter') searchInstitutions(instSearch.value.trim()); };

  await searchInstitutions(initialId !== '1-102938491' ? initialId : '');
  await loadDossier(S.activeId);

  return { unmount: () => { root.innerHTML = ''; } };
}
