// AICTE CertiShield — Guidelines for Indian Government Websites (GIGW 3.0) Lifecycle Module
// Zero external dependencies, offline Unicode UTF-8, accessible dialogs.

const I18N = {
  en: {
    langBtn: 'हिन्दी',
    wimBtn: 'WIM & Policies',
    homeNav: 'Executive Home',
    queueNav: 'Review Queue',
    cockpitNav: 'Scrutiny Cockpit',
    labNav: 'Document Intake',
    radarNav: 'Risk Radar',
    institutionNav: 'Institution Dossier',
    rulesNav: 'Rules Handbook',
    benchmarkNav: 'Transparency Report',
    legacyNav: 'Legacy UI',
    offlineBadge: 'Offline mode',
    btnUpload: 'Upload documents',
    btnDemo: 'Generate demo scenarios',
    tourBtn: 'Tour'
  },
  hi: {
    langBtn: 'English',
    wimBtn: 'डब्ल्यूआईएम और नीतियां',
    homeNav: 'मुख्य पृष्ठ',
    queueNav: 'समीक्षा कतार',
    cockpitNav: 'संवीक्षा कॉकपिट',
    labNav: 'दस्तावेज़ अंतर्ग्रहण',
    radarNav: 'जोखिम रडार',
    institutionNav: 'संस्थान डोजियर',
    rulesNav: 'नियम पुस्तिका',
    benchmarkNav: 'पारदर्शिता रिपोर्ट',
    legacyNav: 'लेगेसी यूआई',
    offlineBadge: 'ऑफ़लाइन मोड',
    btnUpload: 'दस्तावेज़ अपलोड करें',
    btnDemo: 'डेमो परिदृश्य बनाएं',
    tourBtn: 'मार्गदर्शिका'
  }
};

const WIM_DETAILS = {
  name: 'Joint Secretary (Approval Bureau)',
  org: 'All India Council for Technical Education (AICTE)',
  ministry: 'Ministry of Education, Government of India',
  address: 'Nelson Mandela Marg, Vasant Kunj, New Delhi - 110070',
  email: 'wim-scrutiny[at]aicte-india[dot]org',
  phone: '+91-11-2958-1000'
};

const POLICIES = [
  { id: 'cmap', title: 'Content Contribution, Moderation & Approval (CMAP)', desc: '3-tier scrutiny hierarchy: Scrutiny Officer (Intake/Verification), Regional Officer (Zonal Triage), Approval Bureau (Final Statutory Determination).' },
  { id: 'cap', title: 'Content Archival Policy (CAP)', desc: '5-year cryptographically verified retention for all inspected institutional PDFs, tamper heatmaps, and evidentiary audit logs.' },
  { id: 'crp', title: 'Content Review Policy (CRP)', desc: 'Annual statutory review aligned with official gazette publication of the AICTE Approval Process Handbook (APH 2024–25).' },
  { id: 'copyright', title: 'Copyright Policy', desc: 'All scrutiny algorithms, interface components, and forensic pipelines are copyright of AICTE, Ministry of Education, Government of India.' },
  { id: 'hyperlink', title: 'Hyperlinking Policy', desc: 'Strict local intranet routing. Any external navigation triggers mandatory GIGW 3.0 exit disclaimer notifications.' },
  { id: 'terms', title: 'Terms & Conditions', desc: 'Algorithmic integrity scores and ELA quantization heatmaps serve as decision support for statutory scrutiny committees.' },
  { id: 'monitoring', title: 'Website Monitoring Plan', desc: 'Continuous automated offline health probes, local database consistency checks, and quality certification adherence.' },
  { id: 'privacy', title: 'Privacy Policy', desc: 'Strict data minimization for institutional application records. All forensic analysis executes on local device CPU without network leakage.' },
  { id: 'contingency', title: 'Contingency Management Plan', desc: 'Offline snapshot mirrors, automated local database recovery, and zero single points of failure in scrutiny operations.' },
  { id: 'security', title: 'Security Policy', desc: 'Cryptographic perceptual hashing (pHash/SHA-256), memory containment, and complete absence of unauthorized external transmission.' }
];

export function initGigw(ctx = {}) {
  let curLang = 'en';

  function applyLanguage(lang) {
    curLang = lang;
    const t = I18N[lang] || I18N.en;

    document.querySelectorAll('#topNav a').forEach(a => {
      const h = a.getAttribute('href');
      const span = a.querySelector('span');
      if (!span) return;
      if (h === '#home') span.textContent = t.homeNav;
      else if (h === '#queue') span.textContent = t.queueNav;
      else if (h === '#cockpit') span.textContent = t.cockpitNav;
      else if (h === '#lab') span.textContent = t.labNav;
      else if (h === '#radar') span.textContent = t.radarNav;
      else if (h === '#institution') span.textContent = t.institutionNav;
      else if (h === '#rules') span.textContent = t.rulesNav;
      else if (h === '#benchmark') span.textContent = t.benchmarkNav;
      else if (h === '/workbench') span.textContent = t.legacyNav;
    });

    const bUp = document.getElementById('btnHeaderUpload');
    if (bUp) bUp.querySelector('span').textContent = t.btnUpload;
    const bDemo = document.getElementById('btnHeaderDemo');
    if (bDemo) bDemo.querySelector('span').textContent = t.btnDemo;
    const bTour = document.getElementById('demoToggle');
    if (bTour) bTour.textContent = t.tourBtn;
    const bLang = document.getElementById('btnLangToggle');
    if (bLang) bLang.textContent = t.langBtn;
    const bWim = document.getElementById('btnWim');
    if (bWim) bWim.textContent = t.wimBtn;

    const offBadge = document.querySelector('.offline-badge span');
    if (offBadge) offBadge.textContent = t.offlineBadge;

    ctx.toast?.(lang === 'hi' ? 'भाषा हिन्दी में बदली गई (Unicode UTF-8)' : 'Language set to English');
  }

  function toggleLang() {
    applyLanguage(curLang === 'en' ? 'hi' : 'en');
  }

  function openWimModal() {
    let m = document.getElementById('gModal');
    if (!m) {
      m = document.createElement('div');
      m.id = 'gModal';
      m.className = 'modal-backdrop';
      m.innerHTML = `
        <div class="modal-card" style="max-width:680px;max-height:85vh;overflow-y:auto">
          <div class="bar" style="border-bottom:1px solid var(--line);padding-bottom:12px;margin-bottom:14px">
            <h3 style="margin:0">Government Guidelines &amp; WIM Directorate</h3>
            <span class="grow"></span>
            <button id="closeGModal" class="btn-icon" aria-label="Close modal">&times;</button>
          </div>
          <div class="card" style="background:#F8FAFC;margin-bottom:14px">
            <h4 style="margin:0 0 6px">Nominated Web Information Manager (WIM)</h4>
            <div class="small"><strong>Official:</strong> ${WIM_DETAILS.name}</div>
            <div class="small"><strong>Department:</strong> ${WIM_DETAILS.org}</div>
            <div class="small"><strong>Ministry:</strong> ${WIM_DETAILS.ministry}</div>
            <div class="small"><strong>Office:</strong> ${WIM_DETAILS.address}</div>
            <div class="small"><strong>Email:</strong> <span class="mono">${WIM_DETAILS.email}</span></div>
            <div class="small"><strong>Contact:</strong> ${WIM_DETAILS.phone}</div>
          </div>
          <h4 style="margin:12px 0 8px">GIGW Mandated Governance Policies</h4>
          <div style="display:flex;flex-direction:column;gap:8px">
            ${POLICIES.map(p => `
              <div style="border:1px solid var(--line);border-radius:var(--r);padding:10px 12px;background:#FFF">
                <strong class="small" style="color:var(--navy)">${p.title}</strong>
                <p class="muted small" style="margin:4px 0 0">${p.desc}</p>
              </div>
            `).join('')}
          </div>
        </div>
      `;
      document.body.appendChild(m);
      m.querySelector('#closeGModal').onclick = () => m.remove();
      m.onclick = e => { if (e.target === m) m.remove(); };
    }
  }

  // Intercept any accidental external links and provide mandatory GIGW Exit Notice
  document.addEventListener('click', e => {
    const a = e.target.closest('a');
    if (!a) return;
    const href = a.getAttribute('href') || '';
    if (href.startsWith('http') && !href.includes(window.location.host)) {
      e.preventDefault();
      const proceed = window.confirm(
        'Government of India Notice: You are accessing an external website outside AICTE CertiShield. AICTE is not responsible for external contents. Proceed?'
      );
      if (proceed) window.open(href, '_blank', 'noopener,noreferrer');
    }
  });

  return { toggleLang, openWimModal, currentLang: () => curLang };
}
