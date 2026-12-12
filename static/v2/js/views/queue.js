import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const vClass = v => (/FLAG/i.test(v) ? 'hi' : /SCRUT/i.test(v) ? 'med' : 'ok');

const FALLBACK_ITEMS = [
  { app_id: 'AICTE-2024-MH-9901', sample_id: 'sample1_fire_noc_forged', institution_name: 'Shri Chhatrapati Shivaji Institute of Technology', state: 'Maharashtra', doc_title: 'Municipal Fire Safety NOC', doc_type: 'FIRE_NOC', verdict: 'FLAGGED', risk_score: 65, key_signals: 'Date splice anomaly (2023 vs 2024) detected via ELA', in_queue: 'Due in 2 days' },
  { app_id: 'AICTE-2024-KA-9902', sample_id: 'sample2_land_deed_reused', institution_name: 'Karnataka Institute of Advanced Engineering', state: 'Karnataka', doc_title: 'Land Conversion & Title Deed', doc_type: 'LAND_DEED', verdict: 'FLAGGED', risk_score: 72, key_signals: 'pHash collision (Hamming <= 4) with Navodaya Inst', in_queue: 'Due in 3 days' },
  { app_id: 'AICTE-2024-TN-9903', sample_id: 'sample3_blueprint_deficit', institution_name: 'Tamil Nadu College of Technology & Science', state: 'Tamil Nadu', doc_title: 'Architect Built-up Certificate', doc_type: 'ARCHITECT_CERT', verdict: 'SCRUTINY_REQUIRED', risk_score: 48, key_signals: 'Statutory built-up area deficit > 2.0% (APH Cl. 4.1)', in_queue: 'Due in 4 days' },
  { app_id: 'AICTE-2024-DL-9904', sample_id: 'sample4_clean_eoa', institution_name: 'Delhi Institute of Engineering & Research', state: 'Delhi', doc_title: 'Extension of Approval Baseline', doc_type: 'CLEAN_EOA', verdict: 'VERIFIED', risk_score: 12, key_signals: 'Verified compliant across all statutory criteria', in_queue: 'Due in 7 days' },
  { app_id: 'AICTE-2024-GJ-9905', institution_name: 'Gujarat Technical Academy, Ahmedabad', state: 'Gujarat', doc_title: 'Fire Safety NOC', doc_type: 'FIRE_NOC', verdict: 'VERIFIED', risk_score: 15, key_signals: 'Authentic municipal authority issue verified', in_queue: 'Due in 8 days' },
  { app_id: 'AICTE-2024-UP-9906', institution_name: 'National Institute of Technology & Management', state: 'Uttar Pradesh', doc_title: 'Land Ownership Title Deed', doc_type: 'LAND_DEED', verdict: 'SCRUTINY_REQUIRED', risk_score: 45, key_signals: 'Boundary survey coordinates pending sub-registrar match', in_queue: 'Due in 3 days' }
];

export async function mount(root, ctx = {}) {
  const initialTab = sessionStorage.getItem('certishield_queue_tab') || 'all';
  sessionStorage.removeItem('certishield_queue_tab');

  const S = {
    rawItems: [...FALLBACK_ITEMS], items: [], filterTab: initialTab, pendingOnly: false,
    sortMode: 'priority', selectedIdx: 0, loading: false
  };

  root.innerHTML = `<div class="queue-view">
    <!-- 5 STAT TILES STRIP MATCHING REFERENCE MOCKUP -->
    <div class="stats-strip" id="statsStrip">
      <div class="stat-box"><span class="stat-label">DOCUMENTS</span><span class="stat-value" id="stTotal">--</span></div>
      <div class="stat-box"><span class="stat-label">FLAGGED</span><span class="stat-value red" id="stFlagged">--</span></div>
      <div class="stat-box"><span class="stat-label">SCRUTINY REQUIRED</span><span class="stat-value amber" id="stScrutiny">--</span></div>
      <div class="stat-box"><span class="stat-label">VERIFIED</span><span class="stat-value green" id="stVerified">--</span></div>
      <div class="stat-box"><span class="stat-label">PENDING, DUE &le; 5 DAYS</span><span class="stat-value blue" id="stPending">--</span></div>
    </div>

    <!-- FILTER & SORT TOOLBAR -->
    <div class="queue-toolbar">
      <div class="filter-tabs" role="tablist" aria-label="Filter review queue">
        <button class="filter-tab on" role="tab" aria-selected="true" data-tab="all">All</button>
        <button class="filter-tab" role="tab" aria-selected="false" data-tab="flagged">Flagged</button>
        <button class="filter-tab" role="tab" aria-selected="false" data-tab="scrutiny">Scrutiny Required</button>
        <button class="filter-tab" role="tab" aria-selected="false" data-tab="verified">Verified</button>
      </div>
      <div class="toolbar-right">
        <label class="check-label"><input type="checkbox" id="chkPending" aria-label="Filter pending cases only"> <span>Pending only</span></label>
        <select id="selSort" class="sort-select" aria-label="Sort queue orders">
          <option value="priority">Priority (risk &times; deadline)</option>
          <option value="score_asc">Score (lowest first)</option>
          <option value="score_desc">Score (highest first)</option>
          <option value="app_id">Application ID</option>
        </select>
      </div>
    </div>

    <!-- MAIN TABLE / EMPTY STATE CONTAINER -->
    <div class="table-card" id="qTableArea"><div class="skel" style="margin:20px"></div></div>
  </div>`;

  const qTableArea = root.querySelector('#qTableArea');
  const selSort = root.querySelector('#selSort');
  const chkPending = root.querySelector('#chkPending');
  const tabs = root.querySelectorAll('.filter-tab');

  tabs.forEach(t => {
    const isOn = t.dataset.tab === S.filterTab;
    t.classList.toggle('on', isOn);
    t.setAttribute('aria-selected', String(isOn));
  });

  // Immediately render baseline fallback data so screen is never blank
  updateStats();
  applyFilterAndRender();

  async function loadData() {
    try {
      const res = await api.queue();
      if (res.items && res.items.length) {
        S.rawItems = res.items;
        updateStats();
        applyFilterAndRender();
      }
    } catch (_) {}
  }

  function updateStats() {
    const list = S.rawItems;
    root.querySelector('#stTotal').textContent = list.length;
    root.querySelector('#stFlagged').textContent = list.filter(i => /FLAG/i.test(i.verdict)).length;
    root.querySelector('#stScrutiny').textContent = list.filter(i => /SCRUT/i.test(i.verdict)).length;
    root.querySelector('#stVerified').textContent = list.filter(i => /VERIF/i.test(i.verdict)).length;
    root.querySelector('#stPending').textContent = list.filter(i => /CRIT|HIGH/i.test(i.priority)).length;
  }

  function applyFilterAndRender() {
    let filtered = [...S.rawItems];
    if (S.filterTab === 'flagged') filtered = filtered.filter(i => /FLAG/i.test(i.verdict));
    else if (S.filterTab === 'scrutiny') filtered = filtered.filter(i => /SCRUT/i.test(i.verdict));
    else if (S.filterTab === 'verified') filtered = filtered.filter(i => /VERIF/i.test(i.verdict));

    if (S.pendingOnly) filtered = filtered.filter(i => !i.decided);

    if (S.sortMode === 'priority') filtered.sort((a, b) => (b.risk_score || 0) - (a.risk_score || 0));
    else if (S.sortMode === 'score_asc') filtered.sort((a, b) => (a.risk_score || 0) - (b.risk_score || 0));
    else if (S.sortMode === 'score_desc') filtered.sort((a, b) => (b.risk_score || 0) - (a.risk_score || 0));
    else if (S.sortMode === 'app_id') filtered.sort((a, b) => String(a.app_id).localeCompare(String(b.app_id)));

    S.items = filtered;
    if (S.selectedIdx >= filtered.length) S.selectedIdx = Math.max(0, filtered.length - 1);
    renderTable();
  }

  function renderTable() {
    if (!S.items.length) {
      qTableArea.innerHTML = `
        <div class="empty-queue">
          <svg class="empty-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75">
            <path d="M10 2v7.31M14 9.3V2M8.5 2h7M14 9.3a6.5 6.5 0 1 1-4 0"/>
          </svg>
          <h3 class="empty-title">The queue is empty</h3>
          <p class="empty-sub">Upload scanned NOCs, deeds or architect certificates, or generate the scripted demo set</p>
        </div>
      `;
      return;
    }

    qTableArea.innerHTML = `
      <table>
        <caption class="sr-only">AICTE Scrutiny Review Queue Backlog</caption>
        <thead>
          <tr>
            <th scope="col" style="width:70px">Score</th>
            <th scope="col">Institution</th>
            <th scope="col">Document</th>
            <th scope="col" style="width:110px">Triage</th>
            <th scope="col">Top finding</th>
            <th scope="col" style="width:130px">Deadline</th>
            <th scope="col" style="width:100px;text-align:right">Decision</th>
          </tr>
        </thead>
        <tbody>
          ${S.items.map((it, idx) => `
            <tr class="q-row ${idx === S.selectedIdx ? 'sel' : ''}" data-idx="${idx}" tabindex="0">
              <td class="mono font-bold" style="color:${it.risk_score > 70 ? 'var(--hi)' : it.risk_score > 30 ? 'var(--med)' : 'var(--ok)'}">
                ${(100 - (it.risk_score || 0)).toFixed(1)}
              </td>
              <td><strong>${esc(it.institution_name)}</strong><br><span class="muted small">${esc(it.state || it.region || '')} (${esc(it.app_id)})</span></td>
              <td>${esc(it.doc_title || it.doc_type)}</td>
              <td><span class="chip ${vClass(it.verdict)}">${esc(String(it.verdict||"").replace(/_/g," ").toLowerCase().replace(/^./,c=>c.toUpperCase()))}</span></td>
              <td class="small" title="${esc(it.key_signals || 'Clean submission')}"><span style="max-width:260px;display:inline-block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(it.key_signals || 'Clean submission')}</span></td>
              <td class="mono small muted">${esc(it.in_queue || 'SLA Active')}</td>
              <td style="text-align:right">
                <button class="small pri btn-open-case" data-idx="${idx}">Open</button>
              </td>
            </tr>
          `).join('')}
        </tbody>
      </table>
    `;

    wireRows();
  }

  function wireRows() {
    qTableArea.querySelectorAll('.q-row').forEach(row => {
      row.onclick = () => { S.selectedIdx = +row.dataset.idx; openSelected(); };
      row.onmouseenter = () => { S.selectedIdx = +row.dataset.idx; highlight(); };
    });
    qTableArea.querySelectorAll('.btn-open-case').forEach(btn => {
      btn.onclick = e => { e.stopPropagation(); S.selectedIdx = +btn.dataset.idx; openSelected(); };
    });
  }

  function highlight() {
    qTableArea.querySelectorAll('.q-row').forEach((r, idx) => {
      r.classList.toggle('sel', idx === S.selectedIdx);
    });
  }

  function openSelected() {
    const item = S.items[S.selectedIdx];
    if (!item) return;
    window.__certishield_case_to_load = item;
    if (item.sample_id) window.__certishield_sample_to_load = item.sample_id;
    window.location.hash = '#cockpit';
  }

  tabs.forEach(tab => {
    tab.onclick = () => {
      tabs.forEach(t => {
        const isOn = t === tab;
        t.classList.toggle('on', isOn);
        t.setAttribute('aria-selected', String(isOn));
      });
      S.filterTab = tab.dataset.tab;
      applyFilterAndRender();
    };
  });

  chkPending.onchange = () => { S.pendingOnly = chkPending.checked; applyFilterAndRender(); };
  selSort.onchange = () => { S.sortMode = selSort.value; applyFilterAndRender(); };

  function onKey(e) {
    if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') return;
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      S.selectedIdx = Math.min(S.items.length - 1, S.selectedIdx + 1);
      highlight();
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      S.selectedIdx = Math.max(0, S.selectedIdx - 1);
      highlight();
    } else if (e.key === 'Enter') {
      e.preventDefault();
      openSelected();
    }
  }

  document.addEventListener('keydown', onKey);
  await loadData();

  return {
    unmount: () => {
      document.removeEventListener('keydown', onKey);
      root.innerHTML = '';
    }
  };
}
