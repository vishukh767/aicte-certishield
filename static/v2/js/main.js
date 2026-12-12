import { api } from './api.js';
import { initPalette } from './palette.js';
import { initGigw } from './gigw.js';
import * as LoginView from './views/login.js';
import * as HomeView from './views/home.js';
import * as CockpitView from './views/cockpit.js';
import * as QueueView from './views/queue.js';
import * as BenchmarkView from './views/benchmark.js';
import * as RadarView from './views/radar.js';
import * as InstitutionView from './views/institution.js';
import * as RulesView from './views/rules.js';
import * as LabView from './views/lab.js';
import * as AuditView from './views/audit.js';

const $ = id => document.getElementById(id);
const viewRoot = $('view');
const toastEl = $('toast');
let toastTimer;

export function toast(t) {
  if (!toastEl) return;
  toastEl.textContent = t;
  toastEl.classList.add('show');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toastEl.classList.remove('show'), 2400);
}

const AUTH_KEY = 'certishield_user';

export function getActiveUser() {
  try {
    const raw = sessionStorage.getItem(AUTH_KEY) || localStorage.getItem(AUTH_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch (_) { return null; }
}

export function setActiveUser(user) {
  if (user) {
    sessionStorage.setItem(AUTH_KEY, JSON.stringify(user));
    localStorage.setItem(AUTH_KEY, JSON.stringify(user));
  } else {
    sessionStorage.removeItem(AUTH_KEY);
    localStorage.removeItem(AUTH_KEY);
  }
}

export function logoutUser() {
  setActiveUser(null);
  toast('Signed out from scrutiny workstation');
  window.location.hash = '#login';
}

export function loginUser(user) {
  setActiveUser(user);
  toast(`Welcome, ${user.name}`);
  window.location.hash = '#home';
}

function updateUserBadge(user) {
  const area = $('userBadgeArea');
  if (!area) return;
  if (!user) {
    area.innerHTML = '';
    return;
  }
  area.innerHTML = `<span class="officer-hdr-tag"><strong>${user.name}</strong> <span class="muted small">(${user.role || 'Officer'})</span></span>
    <button type="button" id="btnHeaderSignOut" class="small btn-logout-hdr" title="Sign out of official workstation">Sign Out</button>`;
  const bOut = $('btnHeaderSignOut');
  if (bOut) bOut.onclick = () => logoutUser();
}

const VIEW_METAS = {
  '#login': {
    module: LoginView,
    title: 'Employee Authentication Gateway',
    sub: 'National Single Sign-On Portal for AICTE Technical Scrutiny Officers'
  },
  '#home': {
    module: HomeView,
    title: 'Executive Command Hub',
    sub: 'Directorate portfolio overview, high-risk triage alerts, and direct operational workstation launchers.'
  },
  '#queue': {
    module: QueueView,
    title: 'Review Queue',
    sub: 'Pending applications, most urgent first. Priority combines the risk score (100 \u2013 integrity score) with inspection-deadline urgency; decided cases sink to the bottom.'
  },
  '#cockpit': {
    module: CockpitView,
    title: 'Scrutiny Cockpit',
    sub: 'Local pixel forensics, ELA quantization heatmap, perceptual hash duplicate matching, and statutory rule decision dock.'
  },
  '#lab': {
    module: LabView,
    title: 'Document Intake & Lab',
    sub: 'Upload local scans and multi-page PDFs up to 25 MB for immediate offline inspection and triage scoring.'
  },
  '#radar': {
    module: RadarView,
    title: 'Directorate Risk Radar',
    sub: 'Cross-regional compliance distribution, portfolio scrutiny progress, and simulated hold notice dispatches.'
  },
  '#institution': {
    module: InstitutionView,
    title: 'Institution Dossier & Vault',
    sub: 'Institutional profile, land parcel contiguity, faculty cadre ratios, and federated document vault slots.'
  },
  '#rules': {
    module: RulesView,
    title: 'Rules Handbook',
    sub: 'AICTE Approval Process Handbook (APH 2024\u201325) deterministic statutory verification criteria.'
  },
  '#benchmark': {
    module: BenchmarkView,
    title: 'Transparency Report',
    sub: 'Statutory compliance audit, holdout split evaluation, and regulatory verification report.'
  },
  '#audit': {
    module: AuditView,
    title: 'Scrutiny Audit Log & Activity Trail',
    sub: 'Chronological timeline of statutory officer determinations, case assignments, and forensic compliance timestamps.'
  }
};

let currentController = null;
let currentHash = '';
let isNavigating = false;

async function navigate(targetHash) {
  if (isNavigating) return;
  isNavigating = true;
  try {
    const user = getActiveUser();
    const rawHash = targetHash || window.location.hash || (user ? '#home' : '#login');
    const cleanHash = (rawHash === '' || rawHash === '#') ? (user ? '#home' : '#login') : rawHash.split('?')[0];

    // Auth guard: redirect to #login if unauthenticated
    if (!user && cleanHash !== '#login') {
      isNavigating = false;
      window.location.hash = '#login';
      return;
    }
    // Redirect to #home if already authenticated and trying to view #login
    if (user && cleanHash === '#login') {
      isNavigating = false;
      window.location.hash = '#home';
      return;
    }

    const meta = VIEW_METAS[cleanHash] || VIEW_METAS['#home'];
    if (cleanHash === currentHash && viewRoot.children.length > 0) return;

    if (currentController?.unmount) {
      try { currentController.unmount(); } catch (_) {}
    }
    currentController = null;
    viewRoot.innerHTML = '';
    currentHash = cleanHash;

    // Toggle Portal vs Workstation vs Login Mode
    const isAuth = cleanHash === '#login';
    const isPortal = cleanHash === '#home' || isAuth || cleanHash.startsWith('#services') || !VIEW_METAS[cleanHash];
    document.body.classList.toggle('login-mode', isAuth);
    document.body.classList.toggle('portal-mode', isPortal);
    document.body.classList.toggle('workstation-mode', !isPortal);

    // Update dynamic titles and screen reader announcements
    const tEl = $('pageTitle'), sEl = $('pageSubtitle');
    if (tEl) tEl.textContent = meta.title;
    if (sEl) sEl.textContent = meta.sub;
    document.title = `${meta.title} | AICTE CertiShield`;
    const announcer = $('ariaAnnouncer');
    if (announcer) announcer.textContent = `Navigated to ${meta.title}`;

    // Update user badge in header
    updateUserBadge(user);

    // Highlight active sidebar navigation
    document.querySelectorAll('#topNav a').forEach(a => {
      const href = a.getAttribute('href');
      a.classList.toggle('on', href === cleanHash);
    });

    const ctx = {
      toast,
      navigate: h => { window.location.hash = h; },
      filterRegion: window.__certishield_region_filter || null,
      loginUser,
      logoutUser,
      getActiveUser
    };
    window.__certishield_region_filter = null;

    currentController = await meta.module.mount(viewRoot, ctx);

    if (cleanHash === '#cockpit' && currentController) {
      if (window.__certishield_uploaded_data && currentController.loadData) {
        const d = window.__certishield_uploaded_data;
        window.__certishield_uploaded_data = null;
        await currentController.loadData(d);
      } else if (window.__certishield_sample_to_load && currentController.load) {
        const s = window.__certishield_sample_to_load;
        window.__certishield_sample_to_load = null;
        await currentController.load(s);
      }
    }
  } catch (err) {
    viewRoot.innerHTML = `<div class="card panel-err" style="margin:20px">Failed to load view ${cleanHash}: ${err.message}</div>`;
  } finally {
    isNavigating = false;
  }
}

window.addEventListener('hashchange', () => navigate(window.location.hash));

// Global Header Action Bindings
const palette = initPalette({
  navigate: h => { window.location.hash = h; },
  toast
});

const gigw = initGigw({ toast });
const bLang = $('btnLangToggle'), bWim = $('btnWim');
if (bLang) bLang.onclick = () => gigw.toggleLang();
if (bWim) bWim.onclick = () => gigw.openWimModal();

const bPal = $('palBtn'), bHelp = $('help'), bUp = $('btnHeaderUpload');
if (bPal) bPal.onclick = () => palette.openPalette();
if (bHelp) bHelp.onclick = () => palette.openHelp();
if (bUp) bUp.onclick = () => { window.location.hash = '#lab'; };

// Boot initial route (guarded by employee authentication)
const initUser = getActiveUser();
if (!initUser) {
  if (window.location.hash !== '#login') {
    window.location.hash = '#login';
  } else {
    navigate('#login');
  }
} else {
  navigate(window.location.hash || '#home');
}
