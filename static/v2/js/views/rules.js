import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export async function mount(root, ctx = {}) {
  root.innerHTML = `<div class="rules-view">
    <div style="margin-bottom:16px">
      <h2 style="margin:0 0 4px">AICTE Approval Process Handbook (APH 2024–25) Rulebook</h2>
      <div class="muted small">Deterministic statutory criteria evaluated by the scrutiny engine. All rules designated PROVISIONAL pending full official gazette asset inclusion.</div>
    </div>
    <div id="rulesBody"><div class="skel"></div></div>
  </div>`;

  const rulesBody = root.querySelector('#rulesBody');

  async function loadData() {
    try {
      const data = await api.rules();
      render(data);
    } catch (e) {
      rulesBody.innerHTML = `<div class="card panel-err">Failed to load rules: ${esc(e.message)}</div>`;
    }
  }

  function render(d) {
    const list = d.clauses || [];
    rulesBody.innerHTML = `
      <div class="card" style="padding:0;overflow:auto">
        <table>
          <thead>
            <tr>
              <th>Rule Code</th>
              <th>Statutory Title</th>
              <th>Norm & Mandate</th>
              <th>APH Clause Reference</th>
              <th>Tolerance</th>
              <th>Status</th>
              <th>Repo / Source Reference</th>
            </tr>
          </thead>
          <tbody>
            ${list.map(c => `
              <tr>
                <td class="mono font-bold">${esc(c.code)}</td>
                <td><strong>${esc(c.title)}</strong></td>
                <td class="small">${esc(c.mandate)}</td>
                <td class="small mono">${esc(c.clause)}</td>
                <td class="mono small">${esc(c.tolerance || '0%')}</td>
                <td>
                  <span class="chip ${c.verification_status === 'VERIFIED' ? 'ok' : 'med'}">
                    ${esc(c.verification_status || 'PROVISIONAL')}
                  </span>
                </td>
                <td class="mono small muted">${esc(c.repo_reference || 'backend/config.py')}</td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      </div>
    `;
  }

  await loadData();
  return { unmount: () => { root.innerHTML = ''; } };
}
