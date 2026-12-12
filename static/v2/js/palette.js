import { api } from './api.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export function initPalette(opts = {}) {
  let modalEl = null;
  let activeIdx = 0;
  let items = [];

  const baseCommands = [
    { type: 'View', title: 'Executive Command Hub (Home)', desc: 'Directorate portfolio overview and primary quick launchers', action: () => opts.navigate('#home') },
    { type: 'View', title: 'Scrutiny Cockpit', desc: 'Forensic inspection & statutory ruling workspace', action: () => opts.navigate('#cockpit') },
    { type: 'View', title: 'Prioritized Scrutiny Queue', desc: 'Case management table with SLA tracking', action: () => opts.navigate('#queue') },
    { type: 'View', title: 'Directorate Risk Radar', desc: 'Portfolio KPIs and regional distribution chart', action: () => opts.navigate('#radar') },
    { type: 'View', title: 'Statutory Evaluation Report', desc: 'Regulatory audit and holdout verification metrics', action: () => opts.navigate('#benchmark') },
    { type: 'View', title: 'Scrutiny Audit Log & Activity Trail', desc: 'Chronological timeline of statutory officer determinations & case events', action: () => opts.navigate('#audit') },
    { type: 'View', title: 'Institution Dossier & Vault', desc: 'Infrastructure, faculty ratios, and document slots', action: () => opts.navigate('#institution') },
    { type: 'View', title: 'Statutory Rules Handbook', desc: 'AICTE APH 2024-25 provisional regulatory criteria', action: () => opts.navigate('#rules') },
    { type: 'View', title: 'Forensic Upload Lab', desc: 'Drag-and-drop local scan & PDF inspection', action: () => opts.navigate('#lab') }
  ];

  function openPalette() {
    closeModal();
    activeIdx = 0;
    items = [...baseCommands];

    modalEl = document.createElement('div');
    modalEl.className = 'modal-backdrop';
    modalEl.innerHTML = `
      <div class="modal-dialog" role="dialog" aria-modal="true" aria-label="Command Palette">
        <div class="palette-header">
          <span class="mono muted">⌘</span>
          <input type="text" id="palIn" class="palette-input" placeholder="Type a workstation, view, or institution name..." autofocus>
          <span class="kbd">ESC</span>
        </div>
        <div id="palList" class="palette-list" role="listbox"></div>
      </div>
    `;

    document.body.appendChild(modalEl);
    const input = modalEl.querySelector('#palIn');
    modalEl.onclick = e => { if (e.target === modalEl) closeModal(); };

    input.oninput = async () => {
      const q = input.value.trim().toLowerCase();
      if (!q) {
        items = [...baseCommands];
        activeIdx = 0;
        renderList();
        return;
      }
      const matched = baseCommands.filter(c => c.title.toLowerCase().includes(q) || c.desc.toLowerCase().includes(q) || c.type.toLowerCase().includes(q));
      items = matched;
      activeIdx = 0;
      renderList();

      if (q.length >= 2) {
        try {
          const insts = await api.institutions({ search: q, limit: 4 });
          const instItems = insts.map(it => ({
            type: 'Institution',
            title: it.institution_name,
            desc: `PID: ${it.institution_id} • ${it.region || 'Western'} (${it.state || ''})`,
            action: () => {
              window.__certishield_inst_to_load = it.institution_id;
              opts.navigate('#institution');
            }
          }));
          items = [...matched, ...instItems];
          renderList();
        } catch (_) {}
      }
    };

    input.onkeydown = e => {
      if (e.key === 'ArrowDown') {
        e.preventDefault();
        activeIdx = (activeIdx + 1) % Math.max(1, items.length);
        highlight();
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        activeIdx = (activeIdx - 1 + items.length) % Math.max(1, items.length);
        highlight();
      } else if (e.key === 'Enter') {
        e.preventDefault();
        if (items[activeIdx]) {
          closeModal();
          items[activeIdx].action();
        }
      } else if (e.key === 'Escape') {
        closeModal();
      }
    };

    renderList();
  }

  function renderList() {
    if (!modalEl) return;
    const listEl = modalEl.querySelector('#palList');
    if (!items.length) {
      listEl.innerHTML = '<div style="padding:16px;text-align:center" class="muted small">No commands or institutions matched.</div>';
      return;
    }
    listEl.innerHTML = items.map((it, idx) => `
      <div class="palette-item ${idx === activeIdx ? 'sel' : ''}" data-idx="${idx}" role="option" aria-selected="${idx === activeIdx}">
        <span class="chip ${it.type === 'Preset' ? 'med' : it.type === 'Institution' ? 'ok' : 'acc'} small">${esc(it.type)}</span>
        <div class="grow">
          <div><strong>${esc(it.title)}</strong></div>
          <div class="small muted">${esc(it.desc)}</div>
        </div>
      </div>
    `).join('');

    listEl.querySelectorAll('.palette-item').forEach(el => {
      el.onclick = () => {
        const item = items[+el.dataset.idx];
        if (item) {
          closeModal();
          item.action();
        }
      };
      el.onmouseenter = () => {
        activeIdx = +el.dataset.idx;
        highlight();
      };
    });
  }

  function highlight() {
    if (!modalEl) return;
    modalEl.querySelectorAll('.palette-item').forEach((el, idx) => {
      el.classList.toggle('sel', idx === activeIdx);
      if (idx === activeIdx) el.scrollIntoView({ block: 'nearest' });
    });
  }

  function openHelp() {
    closeModal();
    modalEl = document.createElement('div');
    modalEl.className = 'modal-backdrop';
    modalEl.innerHTML = `
      <div class="modal-dialog" role="dialog" aria-modal="true" aria-label="Keyboard Shortcuts">
        <div class="palette-header">
          <strong>Keyboard Shortcuts Guide</strong>
          <span class="grow"></span>
          <span class="kbd">ESC</span>
        </div>
        <div class="shortcuts-grid">
          <div><span class="kbd">a</span></div><div>Accept document (requires justification note if flagged)</div>
          <div><span class="kbd">r</span></div><div>Request resubmission from applicant institution</div>
          <div><span class="kbd">x</span></div><div>Reject / Not accepted statutory ruling</div>
          <div><span class="kbd">j</span> / <span class="kbd">k</span></div><div>Navigate next / previous forensic bounding box finding</div>
          <div><span class="kbd">e</span></div><div>Toggle Error Level Analysis (ELA) heatmap overlay</div>
          <div><span class="kbd">+</span> / <span class="kbd">-</span></div><div>Zoom in / zoom out document canvas stage</div>
          <div><span class="kbd">Ctrl</span> + <span class="kbd">K</span></div><div>Open global Command Palette (jump to view, preset, or institution)</div>
          <div><span class="kbd">?</span></div><div>Open this keyboard shortcuts reference overlay</div>
          <div><span class="kbd">&uarr;</span> / <span class="kbd">&darr;</span></div><div>Navigate rows in Queue view; navigate steps in Demo mode</div>
          <div><span class="kbd">Enter</span></div><div>Open selected case in Cockpit (from Queue)</div>
          <div><span class="kbd">Esc</span></div><div>Dismiss dialogs, modal overlays, and demo tour</div>
        </div>
        <div style="padding:10px 16px;border-top:1px solid var(--line);text-align:right">
          <button id="btnCloseHelp" class="small pri">Close</button>
        </div>
      </div>
    `;

    document.body.appendChild(modalEl);
    modalEl.onclick = e => { if (e.target === modalEl) closeModal(); };
    modalEl.querySelector('#btnCloseHelp').onclick = closeModal;
  }

  function closeModal() {
    if (modalEl) {
      modalEl.remove();
      modalEl = null;
    }
  }

  document.addEventListener('keydown', e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
      e.preventDefault();
      openPalette();
    } else if (e.key === '?' && e.target.tagName !== 'INPUT' && e.target.tagName !== 'TEXTAREA') {
      e.preventDefault();
      openHelp();
    } else if (e.key === 'Escape' && modalEl) {
      closeModal();
    }
  });

  return { openPalette, openHelp, closeModal };
}
