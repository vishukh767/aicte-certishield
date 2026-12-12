import { api } from '../api.js';
import { openUniversalSearch, openListModal } from '../search_modal.js';

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const vClass = v => (/FLAG|CRIT/i.test(v) ? 'hi' : /SCRUT|HIGH|MED/i.test(v) ? 'med' : 'ok');

const FEATURES = [
  { id: 'cockpit', route: '#cockpit',  title: 'Scrutiny Cockpit', desc: 'Open a submitted document, review the tampering checks and duplicate matches, then record a ruling.' },
  { id: 'queue', route: '#queue',  title: 'Review Queue', desc: 'Pending applications sorted by risk score and review deadline.' },
  { id: 'lab', route: '#lab',  title: 'Document Intake Lab', desc: 'Upload a scan or PDF (up to 25 MB) and check it on this machine.' },
  { id: 'radar', route: '#radar',  title: 'Directorate Risk Radar', desc: 'Region-wise view of flagged applications and approvals on hold.' },
  { id: 'institution', route: '#institution',  title: 'Institution Dossier Vault', desc: 'College profile, land records and submitted documents in one place.' },
  { id: 'rules', route: '#rules',  title: 'APH Rules Handbook', desc: 'APH 2024-25 clauses and the limits the checks are run against.' },
  { id: 'benchmark', route: '#benchmark',  title: 'Transparency Report', desc: 'How the checks performed on the test set, including the cases they missed.' },
  { id: 'audit', route: '#audit',  title: 'Scrutiny Audit Log', desc: 'Record of rulings, assignments and timestamps.' }
];

export async function mount(root, ctx = {}) {
  let S = { metrics: {}, queue: [] };
  const user = ctx.getActiveUser?.();
  root.innerHTML = '<div class="home-portal-view" id="portalRoot"><div class="skel" style="height:480px;margin:24px"></div></div>';
  const portalRoot = root.querySelector('#portalRoot');

  async function loadData() {
    try {
      const [m, q] = await Promise.all([api.radar().catch(() => ({})), api.queue().catch(() => ({ items: [] }))]);
      S.metrics = m; S.queue = q.items || []; render();
    } catch (_) { render(); }
  }

  function render() {
    const totalInst = S.metrics?.portfolio_summary?.total_institutions || 300;

    portalRoot.innerHTML = `
      <div class="gov-utility-bar">
        <div><strong>भारत सरकार</strong> | GOVERNMENT OF INDIA • Ministry of Education</div>
        <div class="gov-utility-right">
          ${user ? `<span class="gov-officer-pill"><strong>${esc(user.name)}</strong> (${esc(user.role || 'Officer')})</span>
          <span id="btnHomeLogout" class="gov-logout-link" style="cursor:pointer;color:#E5C76B;text-decoration:underline" title="Sign out of scrutiny workstation">Sign Out</span>` : ''}
          <div class="gov-flag" title="National Flag of India">
            <svg width="20" height="13" viewBox="0 0 225 150">
              <rect width="225" height="50" fill="#FF9933"/><rect y="50" width="225" height="50" fill="#FFFFFF"/><rect y="100" width="225" height="50" fill="#138808"/><circle cx="112.5" cy="75" r="20" fill="none" stroke="#000080" stroke-width="2"/>
            </svg>
            <strong>INDIA</strong>
          </div>
        </div>
      </div>

      <section class="portal-hero-gov">
        <div class="gov-emblem-wrap">
          <svg class="gov-emblem-svg" viewBox="0 0 24 24" fill="none" stroke="#E5C76B" stroke-width="1.75">
            <path d="M12 2L4 6v6c0 5 3.5 9.5 8 10 4.5-.5 8-5 8-10V6l-8-4z"/><path d="m9 12 2 2 4-4"/>
          </svg>
          <span class="gov-satyameva">सत्यमेव जयते</span>
        </div>
        <h1 class="gov-brand-title">aicte.gov.in</h1>
        <div class="gov-tricolor-line"></div>
        <p class="gov-brand-sub">National Portal for Technical Education &amp; Scrutiny</p>

        <div class="gov-search-bar">
          <div class="gov-search-icon">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
          </div>
          <input type="text" id="portalSearchInput" class="gov-search-input" placeholder="Search for Scrutiny Case, College PID, Fire NOC, or APH Clause...">
          <button id="btnPortalSearch" class="gov-search-btn">Search</button>
        </div>
      </section>

      <!-- 3 STAT CARDS: OPENS MODAL LIST POPUPS INSTEAD OF FEATURE FUNCTION -->
      <div class="gov-stats-floating gov-stats-3col">
        <div class="gov-stat-item clickable" id="btnPopupInst" title="Click to view Institutions list">
          <div><div class="gov-stat-num">${totalInst}</div><div class="gov-stat-lbl">Institutions</div></div>
        </div>
        <div class="gov-stat-item clickable" id="btnPopupDocs" title="Click to view Scrutinized Documents list">
          <div><div class="gov-stat-num">4,019</div><div class="gov-stat-lbl">Scrutinized Docs</div></div>
        </div>
        <div class="gov-stat-item clickable" id="btnPopupQueue" title="Click to view Triage Backlog list">
          <div><div class="gov-stat-num">${S.queue.length || 56}</div><div class="gov-stat-lbl">Triage Backlog</div></div>
        </div>
      </div>

      <section class="gov-services-section" id="servicesSection">
        <div class="gov-section-header">
          <h2 class="gov-section-title">Official Scrutiny Workstations</h2>
          <p class="gov-section-sub">Operational tools for AICTE evaluation officers, regional directors, and scrutiny committees.</p>
        </div>
        <div class="features-grid">
          ${FEATURES.map(f => `
            <a class="feature-card" href="${f.route}" data-route="${f.route}">
              <div class="feature-card-title"><strong>${esc(f.title)}</strong></div>
              <p class="feature-card-desc">${esc(f.desc)}</p>
            </a>
          `).join('')}
        </div>
      </section>

      <footer class="portal-footer">
        <div class="portal-container" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:16px;font-size:12px">
          <div>
            <strong style="color:#FFFFFF;font-size:14px">All India Council for Technical Education (AICTE)</strong>
            <p style="margin:4px 0 0;max-width:560px">Ministry of Education, Government of India. Official Regulatory Scrutiny Intranet.</p>
          </div>
          <div style="font-size:11px;color:#64748B">Approval Bureau • APH 2024–25 Regulatory Framework</div>
        </div>
      </footer>
    `;

    // Unified Search handler
    const doSearch = () => {
      const q = (portalRoot.querySelector('#portalSearchInput')?.value || '').trim();
      if (!q) { portalRoot.querySelector('#servicesSection')?.scrollIntoView({ behavior: 'smooth' }); return; }
      openUniversalSearch(q);
    };

    portalRoot.querySelector('#btnPortalSearch')?.addEventListener('click', doSearch);
    portalRoot.querySelector('#portalSearchInput')?.addEventListener('keydown', e => { if (e.key === 'Enter') doSearch(); });
    portalRoot.querySelector('#btnHomeLogout')?.addEventListener('click', () => ctx.logoutUser?.());

    // Stat cards trigger modal lists only
    portalRoot.querySelector('#btnPopupInst')?.addEventListener('click', () => openListModal('inst'));
    portalRoot.querySelector('#btnPopupDocs')?.addEventListener('click', () => openListModal('docs'));
    portalRoot.querySelector('#btnPopupQueue')?.addEventListener('click', () => openListModal('queue', '', S.queue));

    // Feature cards navigate to workstations
    portalRoot.querySelectorAll('.feature-card').forEach(el => {
      el.onclick = () => { if (el.dataset.route) window.location.hash = el.dataset.route; };
    });
  }

  loadData();
  return { unmount: () => { portalRoot.innerHTML = ''; } };
}
