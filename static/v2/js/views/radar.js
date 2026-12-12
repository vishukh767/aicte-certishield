import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export async function mount(root, ctx = {}) {
  root.innerHTML = `<div class="radar-view">
    <div id="radarBody"><div class="skel"></div></div>
  </div>`;

  const radarBody = root.querySelector('#radarBody');

  async function loadData() {
    try {
      const data = await api.radar();
      render(data);
    } catch (e) {
      radarBody.innerHTML = `<div class="card panel-err">Failed to load risk radar metrics: ${esc(e.message)}</div>`;
    }
  }

  function render(d) {
    const ps = d.portfolio_summary || {};
    const reg = d.regional_distribution || {};
    const notices = d.active_notices || [];

    const regEntries = Object.entries(reg);
    const maxVal = Math.max(...regEntries.map(([, v]) => v), 1);
    const barHeight = 28, barGap = 12, svgWidth = 600;
    const svgHeight = regEntries.length * (barHeight + barGap) + 20;

    radarBody.innerHTML = `
      <div style="margin-bottom:16px">
        <h2 style="margin:0 0 4px">Directorate Risk Radar</h2>
        <div class="muted small">Cross-regional scrutiny progress, forensic risk distribution, and statutory hold dispatches across AICTE zones.</div>
      </div>

      <!-- KPI TILES -->
      <div class="grid" style="grid-template-columns:repeat(auto-fit, minmax(180px, 1fr));gap:12px;margin-bottom:20px">
        <div class="card">
          <div class="small muted">Total Scrutinized</div>
          <div class="score mono">${esc(ps.total_scrutinized || 0)} <span class="muted small">/ ${esc(ps.total_institutions || 300)}</span></div>
          <div class="small muted mono">${esc(ps.progress_percent || 0)}% completed</div>
        </div>
        <div class="card">
          <div class="small muted">Anomalies Flagged</div>
          <div class="score mono" style="color:var(--hi)">${esc(ps.anomalies_flagged || 0)}</div>
          <div class="small muted">High forensic risk</div>
        </div>
        <div class="card">
          <div class="small muted">Pending In Queue</div>
          <div class="score mono" style="color:var(--med)">${esc(ps.total_pending || 0)}</div>
          <div class="small muted">${ps.sla_on_schedule ? '<span class="chip ok">SLA On Schedule</span>' : '<span class="chip hi">SLA Alert</span>'}</div>
        </div>
        <div class="card">
          <div class="small muted">Simulated Approval Holds</div>
          <div class="score mono">${esc(ps.cross_bureau_holds || 0)}</div>
          <div class="small muted">Active hold notices</div>
        </div>
      </div>

      <div class="grid" style="grid-template-columns:minmax(0, 7fr) minmax(0, 5fr);gap:16px">
        <!-- REGION BARS (INLINE SVG) -->
        <div class="card">
          <div class="bar" style="margin-bottom:8px">
            <h3 style="margin:0">Regional Application Distribution</h3>
            <span class="grow"></span>
            <span class="small muted">Click any bar to filter Queue</span>
          </div>
          <div class="svg-container" style="width:100%;overflow-x:auto">
            <svg viewBox="0 0 ${svgWidth} ${svgHeight}" style="width:100%;max-width:100%;height:auto;display:block" role="img" aria-label="Regional application distribution chart">
              ${regEntries.map(([name, count], i) => {
                const y = i * (barHeight + barGap) + 10;
                const barWidth = Math.max(8, (count / maxVal) * 380);
                return `
                  <g class="region-bar-group" data-region="${esc(name)}" style="cursor:pointer" tabindex="0" role="button" aria-label="Filter queue by ${esc(name)}: ${count} cases">
                    <text x="10" y="${y + 19}" fill="var(--ink)" font-size="13" font-weight="600" font-family="inherit">${esc(name)}</text>
                    <rect x="150" y="${y}" width="${barWidth}" height="${barHeight}" rx="4" fill="var(--acc)" opacity="0.85" class="bar-rect"></rect>
                    <text x="${150 + barWidth + 8}" y="${y + 19}" fill="var(--mut)" font-size="12" font-family="JetBrains Mono, monospace" font-weight="600">${count}</text>
                  </g>
                `;
              }).join('')}
            </svg>
          </div>
        </div>

        <!-- ACTIVE NOTICES & TOP ANOMALIES -->
        <div class="card">
          <h3 style="margin:0 0 12px">Simulated Hold Notices & Top Signals</h3>
          ${notices.length ? `<div class="notices-list">
            ${notices.map(n => `
              <div class="find" style="margin-bottom:8px">
                <div class="bar" style="margin:0 0 4px">
                  <span class="mono small font-bold" style="color:var(--hi)">${esc(n.ref)}</span>
                  <span class="grow"></span>
                  <span class="chip ${/DISP/i.test(n.status) ? 'hi' : 'med'}">${esc(n.status)}</span>
                </div>
                <p><strong>${esc(n.inst)}</strong></p>
                <p class="muted small">${esc(n.reason)}</p>
              </div>
            `).join('')}
          </div>` : '<p class="muted">No active notices.</p>'}
        </div>
      </div>
    `;

    wireClicks();
  }

  function wireClicks() {
    radarBody.querySelectorAll('.region-bar-group').forEach(el => {
      const goRegion = () => {
        const region = el.dataset.region;
        window.__certishield_region_filter = region;
        window.location.hash = '#queue';
      };
      el.onclick = goRegion;
      el.onkeydown = e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); goRegion(); } };
    });
  }

  await loadData();
  return { unmount: () => { root.innerHTML = ''; } };
}
