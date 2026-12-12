const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function genCaptcha() {
  const chars = '23456789ABCDEFGHJKLMNPQRSTUVWXYZ';
  let out = '';
  for (let i = 0; i < 5; i++) out += chars[Math.floor(Math.random() * chars.length)];
  return out;
}

export async function mount(root, ctx = {}) {
  let activeTab = 'signin', currentCaptcha = genCaptcha();

  function render() {
    root.innerHTML = `<div class="gov-auth-wrapper">
      <div class="gov-utility-bar">
        <div><strong>भारत सरकार</strong> | GOVERNMENT OF INDIA • Ministry of Education</div>
        <div class="gov-utility-right">
          <span>Official Scrutiny Access Only</span>
          <div class="gov-flag" title="National Flag of India">
            <svg width="20" height="13" viewBox="0 0 225 150">
              <rect width="225" height="50" fill="#FF9933"/><rect y="50" width="225" height="50" fill="#FFFFFF"/><rect y="100" width="225" height="50" fill="#138808"/><circle cx="112.5" cy="75" r="20" fill="none" stroke="#000080" stroke-width="2"/>
            </svg>
            <strong>INDIA</strong>
          </div>
        </div>
      </div>

      <div class="auth-card-container">
        <div class="auth-header-block">
          <div class="gov-emblem-wrap">
            <svg class="gov-emblem-svg" viewBox="0 0 24 24" fill="none" stroke="#E5C76B" stroke-width="1.75">
              <path d="M12 2L4 6v6c0 5 3.5 9.5 8 10 4.5-.5 8-5 8-10V6l-8-4z"/><path d="m9 12 2 2 4-4"/>
            </svg>
            <span class="gov-satyameva">सत्यमेव जयते</span>
          </div>
          <h1 class="auth-portal-title">aicte.gov.in</h1>
          <div class="gov-tricolor-line"></div>
          <p class="auth-portal-sub">Centralized Employee Scrutiny Gateway</p>
          <p class="auth-portal-tagline">Restricted to Authorized AICTE Evaluation Officers &amp; Committee Evaluators (APH 2024–25)</p>
        </div>

        <div class="auth-card">
          <div class="auth-tabs" role="tablist">
            <button type="button" id="tabBtnSignIn" class="auth-tab-btn ${activeTab === 'signin' ? 'on' : ''}">Officer Sign In</button>
            <button type="button" id="tabBtnSignUp" class="auth-tab-btn ${activeTab === 'signup' ? 'on' : ''}">New Officer Registration</button>
          </div>

          <div id="authAlert" class="auth-alert" style="display:none" role="alert"></div>

          <!-- SIGN IN FORM -->
          <form id="formSignIn" class="auth-form" style="display:${activeTab === 'signin' ? 'block' : 'none'}">
            <div class="form-group">
              <label for="inpSignEmail" class="form-label">Official Email ID / Employee Code</label>
              <input type="text" id="inpSignEmail" class="form-input" placeholder="e.g. officer.scrutiny@aicte-india.org" required>
            </div>
            <div class="form-group">
              <label for="inpSignPassword" class="form-label">Password</label>
              <input type="password" id="inpSignPassword" class="form-input" placeholder="Enter secure password" required>
            </div>
            <div class="form-group">
              <label for="selSignBureau" class="form-label">AICTE Bureau / Regional Zone</label>
              <select id="selSignBureau" class="form-select">
                <option value="Western Regional Office (Mumbai)">Western Regional Office (Mumbai / Pune)</option>
                <option value="Approval Bureau (HQ New Delhi)">Approval Bureau (HQ New Delhi)</option>
                <option value="Northern Regional Office (Kanpur)">Northern Regional Office (Kanpur / Lucknow)</option>
                <option value="Southern Regional Office (Chennai)">Southern Regional Office (Chennai)</option>
                <option value="Central Regional Office (Bhopal)">Central Regional Office (Bhopal)</option>
              </select>
            </div>
            <div class="form-group">
              <label class="form-label">Security Verification (CAPTCHA)</label>
              <div class="captcha-row">
                <div class="captcha-box" id="captchaDisplay" title="Click to refresh CAPTCHA">${currentCaptcha}</div>
                <button type="button" id="btnRefreshCaptcha" class="btn-refresh-captcha" title="Regenerate CAPTCHA">Refresh</button>
                <input type="text" id="inpSignCaptcha" class="form-input captcha-input" placeholder="Enter code" maxlength="5" required>
              </div>
            </div>
            <button type="submit" class="btn-gov-submit">Sign In to Scrutiny Workstation &rarr;</button>
            <div class="quick-demo-login-box">
              <div class="quick-demo-lbl">Demo access</div>
              <button type="button" id="btnQuickDemoLogin" class="btn-quick-demo">Sign in as demo evaluation officer</button>
            </div>
          </form>

          <!-- SIGN UP FORM -->
          <form id="formSignUp" class="auth-form" style="display:${activeTab === 'signup' ? 'block' : 'none'}">
            <div class="form-grid-2">
              <div class="form-group">
                <label for="inpRegName" class="form-label">Full Officer Name (with Title)</label>
                <input type="text" id="inpRegName" class="form-input" placeholder="e.g. Dr. Rajesh Kumar" required>
              </div>
              <div class="form-group">
                <label for="inpRegEmpId" class="form-label">Employee Service Code</label>
                <input type="text" id="inpRegEmpId" class="form-input" placeholder="e.g. AICTE-SCR-2024-912" required>
              </div>
            </div>
            <div class="form-grid-2">
              <div class="form-group">
                <label for="inpRegEmail" class="form-label">Official Email ID (@gov.in / @aicte)</label>
                <input type="email" id="inpRegEmail" class="form-input" placeholder="officer@aicte-india.org" required>
              </div>
              <div class="form-group">
                <label for="selRegRole" class="form-label">Designation / Cadre</label>
                <select id="selRegRole" class="form-select">
                  <option value="Scrutiny Officer">Scrutiny Officer</option>
                  <option value="Assistant Director (Approval)">Assistant Director (Approval)</option>
                  <option value="Regional Officer">Regional Officer</option>
                  <option value="Technical Committee Member">Technical Committee Member</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label for="selRegBureau" class="form-label">Designated AICTE Zone / Bureau</label>
              <select id="selRegBureau" class="form-select">
                <option value="Western Regional Office (Mumbai)">Western Regional Office (Mumbai / Pune)</option>
                <option value="Approval Bureau (HQ New Delhi)">Approval Bureau (HQ New Delhi)</option>
                <option value="Northern Regional Office (Kanpur)">Northern Regional Office (Kanpur)</option>
                <option value="Southern Regional Office (Chennai)">Southern Regional Office (Chennai)</option>
                <option value="Central Regional Office (Bhopal)">Central Regional Office (Bhopal)</option>
              </select>
            </div>
            <div class="form-grid-2">
              <div class="form-group">
                <label for="inpRegPassword" class="form-label">Create Password</label>
                <input type="password" id="inpRegPassword" class="form-input" placeholder="Min 6 characters" minlength="6" required>
              </div>
              <div class="form-group">
                <label for="inpRegConfirm" class="form-label">Confirm Password</label>
                <input type="password" id="inpRegConfirm" class="form-input" placeholder="Repeat password" minlength="6" required>
              </div>
            </div>
            <div class="form-group">
              <label class="form-label">Security Verification (CAPTCHA)</label>
              <div class="captcha-row">
                <div class="captcha-box" id="captchaDisplayReg" title="Click to refresh CAPTCHA">${currentCaptcha}</div>
                <button type="button" id="btnRefreshCaptchaReg" class="btn-refresh-captcha" title="Regenerate CAPTCHA">Refresh</button>
                <input type="text" id="inpRegCaptcha" class="form-input captcha-input" placeholder="Enter code" maxlength="5" required>
              </div>
            </div>
            <div class="form-group">
              <label class="check-declaration">
                <input type="checkbox" id="chkRegDeclare" required>
                <span>I certify that I am a designated AICTE officer authorized to evaluate confidential institutional filings.</span>
              </label>
            </div>
            <button type="submit" class="btn-gov-submit">Submit Officer Credentials &amp; Register &rarr;</button>
          </form>

          <div class="auth-card-footer">
            Guidelines for Indian Government Websites (GIGW 3.0) • Parichay SSO Architecture
          </div>
        </div>
      </div>

      <footer class="portal-footer">
        <div class="portal-container" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:16px;font-size:12px">
          <div>
            <strong style="color:#FFFFFF;font-size:14px">All India Council for Technical Education (AICTE)</strong>
            <p style="margin:4px 0 0;max-width:560px">Ministry of Education, Government of India. Official Technical Education Scrutiny System.</p>
          </div>
          <div style="font-size:11px;color:#64748B">Authorized Evaluation Officers Only • Official Regulatory Intranet</div>
        </div>
      </footer>
    </div>`;

    wireHandlers();
  }

  function wireHandlers() {
    const alertEl = root.querySelector('#authAlert');
    const showAlert = (msg, isErr = true) => {
      if (!alertEl) return;
      alertEl.textContent = msg;
      alertEl.className = isErr ? 'auth-alert err' : 'auth-alert ok';
      alertEl.style.display = 'block';
    };

    root.querySelector('#tabBtnSignIn').onclick = () => { activeTab = 'signin'; render(); };
    root.querySelector('#tabBtnSignUp').onclick = () => { activeTab = 'signup'; render(); };

    const refreshCaptcha = () => {
      currentCaptcha = genCaptcha();
      const c1 = root.querySelector('#captchaDisplay'), c2 = root.querySelector('#captchaDisplayReg');
      if (c1) c1.textContent = currentCaptcha;
      if (c2) c2.textContent = currentCaptcha;
    };
    const b1 = root.querySelector('#btnRefreshCaptcha'), b2 = root.querySelector('#btnRefreshCaptchaReg');
    if (b1) b1.onclick = refreshCaptcha;
    if (b2) b2.onclick = refreshCaptcha;

    const bQuick = root.querySelector('#btnQuickDemoLogin');
    if (bQuick) {
      bQuick.onclick = () => {
        ctx.loginUser?.({
          name: 'Dr. Rajesh K. Sharma',
          email: 'officer.scrutiny@aicte-india.org',
          emp_id: 'AICTE-SCR-8841',
          role: 'Senior Scrutiny Officer',
          bureau: 'Approval Bureau (HQ New Delhi)'
        });
      };
    }

    const formIn = root.querySelector('#formSignIn');
    if (formIn) {
      formIn.onsubmit = e => {
        e.preventDefault();
        const email = root.querySelector('#inpSignEmail').value.trim();
        const bureau = root.querySelector('#selSignBureau').value;
        const cap = (root.querySelector('#inpSignCaptcha').value || '').trim().toUpperCase();
        if (cap !== currentCaptcha) { showAlert('Security CAPTCHA code is incorrect.'); refreshCaptcha(); return; }

        ctx.loginUser?.({
          name: email.split('@')[0].replace(/[._]/g, ' ').toUpperCase(),
          email,
          emp_id: `AICTE-EMP-${Math.floor(1000 + Math.random() * 9000)}`,
          role: 'Scrutiny Officer',
          bureau
        });
      };
    }

    const formUp = root.querySelector('#formSignUp');
    if (formUp) {
      formUp.onsubmit = e => {
        e.preventDefault();
        const name = root.querySelector('#inpRegName').value.trim();
        const emp_id = root.querySelector('#inpRegEmpId').value.trim();
        const email = root.querySelector('#inpRegEmail').value.trim();
        const role = root.querySelector('#selRegRole').value;
        const bureau = root.querySelector('#selRegBureau').value;
        const p1 = root.querySelector('#inpRegPassword').value;
        const p2 = root.querySelector('#inpRegConfirm').value;
        const cap = (root.querySelector('#inpRegCaptcha').value || '').trim().toUpperCase();

        if (p1 !== p2) { showAlert('Passwords do not match.'); return; }
        if (cap !== currentCaptcha) { showAlert('Security CAPTCHA code is incorrect.'); refreshCaptcha(); return; }

        const newUser = { name, emp_id, email, role, bureau };
        try {
          const list = JSON.parse(localStorage.getItem('certishield_registered_officers') || '[]');
          list.push(newUser);
          localStorage.setItem('certishield_registered_officers', JSON.stringify(list));
        } catch (_) {}

        ctx.toast?.(`Officer registration complete. Welcome, ${name}`);
        ctx.loginUser?.(newUser);
      };
    }
  }

  render();
  return { unmount: () => { root.innerHTML = ''; } };
}
