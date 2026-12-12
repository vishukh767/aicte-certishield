import { api } from '../api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fmt = v => (v !== undefined && v !== null ? String(v) : 'not available');
const fmtPct = v => (v !== undefined && v !== null ? `${v}%` : 'not available');

export async function mount(root, ctx = {}) {
  const S = { data: null, split: 'holdout' };

  root.innerHTML = `<div class="benchmark-view">
    <div class="banner-warn" style="background:var(--medbg);color:var(--med);padding:10px 14px;border-radius:var(--r);border:1px solid var(--med);margin-bottom:16px;font-weight:600">
      Internal synthetic benchmark. Holdout n=30. Hard cases were hand-authored. Not an estimate of field performance.
    </div>
    <div id="bmBody"><div class="skel"></div></div>
  </div>`;

  const bmBody = root.querySelector('#bmBody');

  async function loadData() {
    try {
      S.data = await api.benchmark();
      render();
    } catch (e) {
      bmBody.innerHTML = `<div class="card panel-err">Failed to load statutory evaluation audit: ${esc(e.message)}</div>`;
    }
  }

  function render() {
    const d = S.data;
    if (!d) return;

    const cur = S.split === 'holdout'
      ? (d.holdout_split || d.headline_metrics || {})
      : (d.dev_split || {});
    const comb = d.combined || {};
    const pt = d.per_technique || [];
    const ci = cur.accuracy_95_ci ? `[${cur.accuracy_95_ci[0]}%, ${cur.accuracy_95_ci[1]}%]` : 'not available';

    bmBody.innerHTML = `
      <div class="bar" style="margin-bottom:16px">
        <span class="small font-bold">Partition Scope:</span>
        <button id="btnHoldout" class="${S.split === 'holdout' ? 'pri' : ''}">Holdout Split (n=${fmt(d.holdout_split?.n)})</button>
        <button id="btnDev" class="${S.split === 'dev' ? 'pri' : ''}">Dev Split (Tuning, n=${fmt(d.dev_split?.n)})</button>
        <span class="grow"></span>
        <span class="muted small mono">Execution: ${esc(d.metadata?.evaluation_script || 'backend/run_benchmark_eval.py')}</span>
      </div>

      <!-- HEADLINE CARDS -->
      <div class="grid" style="grid-template-columns:repeat(auto-fit, minmax(200px, 1fr));gap:12px;margin-bottom:16px">
        <div class="card">
          <div class="small muted">Accuracy (Wilson 95% CI)</div>
          <div class="score mono">${fmtPct(cur.accuracy)}</div>
          <div class="small muted mono">${esc(ci)}</div>
        </div>
        <div class="card">
          <div class="small muted">Precision</div>
          <div class="score mono">${fmtPct(cur.precision)}</div>
          <div class="small muted">TP: ${fmt(cur.true_positives)} | FP: ${fmt(cur.false_positives)}</div>
        </div>
        <div class="card">
          <div class="small muted">Recall</div>
          <div class="score mono">${fmtPct(cur.recall)}</div>
          <div class="small muted">TP: ${fmt(cur.true_positives)} | FN: ${fmt(cur.false_negatives)}</div>
        </div>
        <div class="card">
          <div class="small muted">F1-Score</div>
          <div class="score mono">${fmtPct(cur.f1_score)}</div>
          <div class="small muted">FPR Degraded: ${fmtPct(cur.fpr_degraded_scans)}</div>
        </div>
      </div>

      <!-- CONFUSION MATRIX -->
      <div class="card" style="margin-bottom:16px">
        <h3 style="margin-top:0">Confusion Matrix (${S.split === 'holdout' ? 'Holdout Evaluation' : 'Dev Calibration'})</h3>
        <table>
          <thead>
            <tr><th>Metric</th><th>Predicted Positive (Flagged)</th><th>Predicted Negative (Cleared)</th><th>Total Ground Truth</th></tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Actual Tampered</strong></td>
              <td class="mono font-bold" style="color:var(--ok)">TP: ${fmt(cur.true_positives)}</td>
              <td class="mono font-bold" style="color:var(--hi)">FN: ${fmt(cur.false_negatives)}</td>
              <td class="mono">${cur.true_positives !== undefined && cur.false_negatives !== undefined ? cur.true_positives + cur.false_negatives : 'not available'}</td>
            </tr>
            <tr>
              <td><strong>Actual Authentic</strong></td>
              <td class="mono font-bold" style="color:var(--hi)">FP: ${fmt(cur.false_positives)}</td>
              <td class="mono font-bold" style="color:var(--ok)">TN: ${fmt(cur.true_negatives)}</td>
              <td class="mono">${cur.false_positives !== undefined && cur.true_negatives !== undefined ? cur.false_positives + cur.true_negatives : 'not available'}</td>
            </tr>
          </tbody>
        </table>
      </div>

      <!-- PER-TECHNIQUE METRICS -->
      <div class="card" style="margin-bottom:16px;overflow:auto">
        <h3 style="margin-top:0">Per-Technique Statutory Verification Audit</h3>
        <table>
          <thead>
            <tr>
              <th>Technique</th><th>Type</th><th>n</th><th>TP</th><th>FP</th><th>FN</th><th>TN</th><th>Precision</th><th>Recall</th><th>F1</th><th>Status</th>
            </tr>
          </thead>
          <tbody>
            ${pt.map(t => `<tr>
              <td><strong>${esc(t.technique)}</strong></td>
              <td><span class="chip ${t.type === 'Hard' ? 'hi' : 'med'}">${esc(t.type)}</span></td>
              <td class="mono">${fmt(t.n)}</td>
              <td class="mono">${fmt(t.tp)}</td>
              <td class="mono">${fmt(t.fp)}</td>
              <td class="mono">${fmt(t.fn)}</td>
              <td class="mono">${fmt(t.tn)}</td>
              <td class="mono">${fmtPct(t.precision)}</td>
              <td class="mono">${fmtPct(t.recall)}</td>
              <td class="mono">${fmtPct(t.f1)}</td>
              <td class="small muted">${esc(t.status || 'Active')}</td>
            </tr>`).join('')}
          </tbody>
        </table>
      </div>

      <!-- DOCUMENTED MISSES AUDIT -->
      <div class="card">
        <h3 style="margin-top:0">Documented Edge Case Misses & Discrepancies (Holdout Audit)</h3>
        <table>
          <thead><tr><th>Document ID</th><th>Technique Evaluated</th><th>Outcome</th><th>Root Cause & Statutory Handling</th></tr></thead>
          <tbody>
            <tr>
              <td class="mono small">DOC-HOLD-TAMP-SPLICE-004</td>
              <td>Local Error Level Analysis</td>
              <td><span class="chip hi">FN</span></td>
              <td class="small">Spliced date patch authored with smooth, anti-aliased blending. Spike ratio was 0.0002, falling below the 0.0010 threshold.</td>
            </tr>
            <tr>
              <td class="mono small">DOC-HOLD-TAMP-HASH-004</td>
              <td>pHash Duplicate Check</td>
              <td><span class="chip ok">TP (System)</span></td>
              <td class="small">3.0° rotation caused pHash distance of 6 (> 5), but document was intercepted at system level by statutory land rules (1.85 &lt; 2.5 acres).</td>
            </tr>
            <tr>
              <td class="mono small">DOC-HOLD-TAMP-AREA-003</td>
              <td>Area Deficit Check</td>
              <td><span class="chip hi">FN</span></td>
              <td class="small">Shortfall was 1.7% (9,830 m² vs 10,000 m²), which is legally permitted under statutory 2.0% measurement tolerance margin.</td>
            </tr>
            <tr>
              <td class="mono small">DOC-HOLD-DEG-003</td>
              <td>Degraded Scan ELA</td>
              <td><span class="chip med">FP</span></td>
              <td class="small">Extreme optical sensor grain (σ = 8.0) tripped ELA threshold, generating 1 false positive out of 5 degraded scans (20.0%).</td>
            </tr>
          </tbody>
        </table>
      </div>
    `;

    bmBody.querySelector('#btnHoldout').onclick = () => { S.split = 'holdout'; render(); };
    bmBody.querySelector('#btnDev').onclick = () => { S.split = 'dev'; render(); };
  }

  await loadData();
  return { unmount: () => { root.innerHTML = ''; } };
}
