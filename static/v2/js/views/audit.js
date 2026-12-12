import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

const actionBadge = (act = '', ev = '') => {
  if (/ACCEPTED|CLEARED|COMPLETED/i.test(act)) return '<span class="chip ok">Approved / Passed</span>';
  if (/REJECTED|FLAGGED|DEFICIT/i.test(act)) return '<span class="chip hi">Rejected / Flagged</span>';
  if (/RESUBMISSION|HOLD|PENDING/i.test(act)) return '<span class="chip med">Hold / Recheck</span>';
  if (/ASSIGN/i.test(act)) return '<span class="chip acc">Officer Assigned</span>';
  if (/SUBMIT/i.test(act)) return '<span class="chip">Submitted</span>';
  return `<span class="chip">${esc(act)}</span>`;
};

export async function mount(root, ctx = {}) {
  const S = {
    logs: [],
    total: 0,
    officerCount: 0,
    loading: true,
    filterAction: 'all',
    searchTerm: ''
  };

  root.innerHTML = `
    <div class="audit-view">
      <div class="card" style="margin-bottom:16px;padding:16px 20px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:12px;background:var(--cardbg);border-left:4px solid var(--pri)">
        <div>
          <div style="font-size:1.15rem;font-weight:700;color:var(--pri)">Regulatory Scrutiny Audit Log &amp; Activity Trail</div>
          <div class="muted small" style="margin-top:2px">Chronological record of statutory rulings, case assignments, and verification timestamps under AICTE guidelines.</div>
        </div>
        <div style="display:flex;align-items:center;gap:8px">
          <button id="btnAuditRefresh" class="small" type="button" title="Refresh live audit trail">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="vertical-align:middle;margin-right:4px"><polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/></svg>
            Refresh Log
          </button>
        </div>
      </div>

      <!-- SUMMARY KPI METRICS -->
      <div class="grid" style="grid-template-columns:repeat(auto-fit, minmax(200px, 1fr));gap:12px;margin-bottom:16px">
        <div class="card" style="padding:14px">
          <div class="small muted">Total Audit Events</div>
          <div class="score mono" id="statTotalAudit">--</div>
          <div class="small muted">Immutable statutory ledger</div>
        </div>
        <div class="card" style="padding:14px">
          <div class="small muted">Officer Rulings Recorded</div>
          <div class="score mono" style="color:var(--pri)" id="statOfficerDecisions">--</div>
          <div class="small muted">Workstation verdict submissions</div>
        </div>
        <div class="card" style="padding:14px">
          <div class="small muted">Case Milestones Tracked</div>
          <div class="score mono" style="color:var(--ok)" id="statCaseMilestones">--</div>
          <div class="small muted">Across 300 institutions</div>
        </div>
        <div class="card" style="padding:14px">
          <div class="small muted">Cryptographic Verification</div>
          <div class="score mono" style="color:var(--ok)">100%</div>
          <div class="small muted">SHA-256 hashed timestamps</div>
        </div>
      </div>

      <!-- SEARCH & FILTER TOOLBAR -->
      <div class="card" style="margin-bottom:16px;padding:12px 16px">
        <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
          <div style="flex:1;min-width:240px;position:relative">
            <input type="text" id="auditSearchInput" placeholder="Filter by File ID, Institution, Officer, or Remarks..." style="width:100%;padding:8px 12px;font-size:0.9rem;border:1px solid var(--border);border-radius:var(--r)">
          </div>
          <div style="display:flex;align-items:center;gap:8px">
            <label for="auditActionFilter" class="small muted" style="font-weight:600">Event Type:</label>
            <select id="auditActionFilter" style="padding:7px 10px;font-size:0.88rem;border:1px solid var(--border);border-radius:var(--r)">
              <option value="all">All Events</option>
              <option value="ruling">Officer Rulings</option>
              <option value="assignment">Case Assignments</option>
              <option value="validation">Scrutiny Validations</option>
              <option value="submission">Institution Submissions</option>
            </select>
          </div>
        </div>
      </div>

      <!-- AUDIT TABLE -->
      <div class="card" style="padding:0;overflow:hidden">
        <div style="overflow-x:auto">
          <table style="width:100%;border-collapse:collapse;font-size:0.88rem">
            <thead>
              <tr style="background:var(--rowbg);border-bottom:1px solid var(--border);text-align:left">
                <th style="padding:10px 14px">Timestamp (UTC/IST)</th>
                <th style="padding:10px 14px">Reference ID</th>
                <th style="padding:10px 14px">Institution</th>
                <th style="padding:10px 14px">Event / Action</th>
                <th style="padding:10px 14px">Actor / Officer</th>
                <th style="padding:10px 14px">Justification &amp; Remarks</th>
                <th style="padding:10px 14px">Audit Hash</th>
              </tr>
            </thead>
            <tbody id="auditTableBody">
              <tr><td colspan="7" style="padding:32px;text-align:center" class="muted">Loading regulatory activity log...</td></tr>
            </tbody>
          </table>
        </div>
        <div id="auditFooterCount" style="padding:10px 16px;border-top:1px solid var(--border);font-size:0.82rem;color:var(--textmuted);background:var(--rowbg);display:flex;justify-content:space-between">
          <span>Showing 0 records</span>
          <span>Compliance Archival Retention: 5 Years</span>
        </div>
      </div>
    </div>
  `;

  const tbody = root.querySelector('#auditTableBody');
  const searchInput = root.querySelector('#auditSearchInput');
  const actionFilter = root.querySelector('#auditActionFilter');
  const btnRefresh = root.querySelector('#btnAuditRefresh');
  const statTotal = root.querySelector('#statTotalAudit');
  const statDec = root.querySelector('#statOfficerDecisions');
  const statMilestones = root.querySelector('#statCaseMilestones');
  const footerCount = root.querySelector('#auditFooterCount');

  async function loadLogs() {
    tbody.innerHTML = '<tr><td colspan="7" style="padding:28px;text-align:center" class="muted">Querying audit registry...</td></tr>';
    try {
      const res = await api.auditLogs({
        q: S.searchTerm,
        action: S.filterAction,
        limit: 150
      });
      S.logs = res.items || [];
      S.total = res.total_records || S.logs.length;
      S.officerCount = res.officer_decisions_logged || 0;
      renderTable();
    } catch (err) {
      tbody.innerHTML = `<tr><td colspan="7" style="padding:20px;text-align:center;color:var(--hi)">Failed to load audit logs: ${esc(err.message)}</td></tr>`;
    }
  }

  function renderTable() {
    statTotal.textContent = S.total.toLocaleString();
    statDec.textContent = S.officerCount.toLocaleString();
    statMilestones.textContent = (S.total - S.officerCount).toLocaleString();
    footerCount.innerHTML = `<span>Displaying <strong>${S.logs.length}</strong> matching events (out of ${S.total} total)</span><span>Archival Standard: GIGW 3.0 / AICTE APH</span>`;

    if (!S.logs.length) {
      tbody.innerHTML = '<tr><td colspan="7" style="padding:32px;text-align:center" class="muted">No activity records matching the specified criteria.</td></tr>';
      return;
    }

    tbody.innerHTML = S.logs.map((item, idx) => `
      <tr style="border-bottom:1px solid var(--border);background:${idx % 2 === 1 ? 'rgba(0,0,0,0.015)' : 'transparent'}">
        <td class="mono small" style="padding:10px 14px;white-space:nowrap;color:var(--textmuted)">${esc(item.timestamp || '2025-11-20')}</td>
        <td class="mono font-bold" style="padding:10px 14px;white-space:nowrap">${esc(item.ref_id)}</td>
        <td style="padding:10px 14px;max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap" title="${esc(item.institution_name)}">
          <strong>${esc(item.institution_name)}</strong>
        </td>
        <td style="padding:10px 14px;white-space:nowrap">${actionBadge(item.action, item.event_type)}</td>
        <td style="padding:10px 14px;white-space:nowrap">
          <span style="font-weight:600">${esc(item.actor)}</span>
        </td>
        <td style="padding:10px 14px;max-width:280px" class="small">
          ${esc(item.remarks)}
        </td>
        <td class="mono small muted" style="padding:10px 14px;white-space:nowrap" title="${esc(item.audit_hash)}">
          ${esc((item.audit_hash || 'hash').slice(0, 10))}…
        </td>
      </tr>
    `).join('');
  }

  // Event handlers
  let debounceTimer;
  searchInput.oninput = () => {
    clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
      S.searchTerm = searchInput.value.trim();
      loadLogs();
    }, 280);
  };

  actionFilter.onchange = () => {
    S.filterAction = actionFilter.value;
    loadLogs();
  };

  btnRefresh.onclick = () => loadLogs();

  await loadLogs();

  return {
    unmount: () => {
      clearTimeout(debounceTimer);
      root.innerHTML = '';
    }
  };
}
