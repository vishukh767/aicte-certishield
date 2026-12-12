# CertiShield frontend: implementation plan and Antigravity build plan

## What is built (this delivery)
New UI at `static/v2/` (served by the existing `/static` mount, so no backend change): shell, offline CSS, `api.js`, scrutiny cockpit wired to `/api/samples`, `/api/analyze/sample/{id}`, `/api/decision`, `/api/demo/reset`; demo mode (5 steps as data); keyboard shortcuts. Legacy UI at `/workbench` is untouched.

## Not built yet
Queue, Benchmark, Radar, Institution, Rules, Lab views; command palette; duplicate side-by-side viewer; Playwright smoke test; vendored woff2 fonts (CSS falls back to system fonts).

## Implementation plan
1. **Install and verify (30 min).** Copy `frontend/static/v2` into `static/v2`. Open `http://127.0.0.1:8000/static/v2/index.html`. Run the 22 backend tests. Turn the network off and confirm the page still renders.
2. **Fonts (15 min).** Put `Inter.woff2` and `JetBrainsMono.woff2` in `static/v2/vendor/fonts/` (one-time download on a connected machine).
3. **Queue view (3 h).** `js/views/queue.js`: `GET /api/queue`, filters, arrow keys plus Enter opens cockpit.
4. **Benchmark view (3 h).** `GET /api/benchmark`: honesty banner, dev/holdout toggle, matrix, per-technique TP/FP/FN/TN/n. No typed numbers.
5. **Radar view (2 h).** `GET /api/director/metrics`: KPI tiles, region bars in inline SVG.
6. **Institution, Rules, Lab (4 h).** Reuse card, chip and table styles. Lab: real elapsed time, result opens in cockpit.
7. **Refactor (1 h).** Move cockpit to `js/views/`, add a tiny router in `main.js` (`#queue`, `#benchmark`, ...).
8. **Tests (2 h).** Static test: no `http(s)://` in `static/v2`, no banned words. Playwright smoke test if it installs offline, otherwise a manual checklist.
9. **Rehearsal.** Clean machine, network off, run the demo steps, record a backup video.

Cut line if short on time: command palette, duplicate viewer, restyling Institution/Rules/Lab.

## Known issues to fix in the backend
- `/api/analyze/sample/{id}` forces `tamper_detected` and `duplicate` from preset config instead of computing them. Label presets as scripted demo scenarios in the UI (done in the Evidence tab) and in the pitch.

## Antigravity prompt (paste as one message)
```
You are extending the CertiShield frontend in static/v2/ (plain HTML, CSS, ES modules; no build step, no external URLs, no npm). Read static/v2/js/cockpit.js, api.js, main.js and css/app.css first and follow their patterns (esc() for all backend text, api.js for every call, tokens in :root).

TASKS
1. Move cockpit.js to js/views/cockpit.js and add a hash router in main.js for #cockpit, #queue, #benchmark, #radar, #institution, #rules, #lab. Each view exports mount(root, ctx) and returns a controller; unmount old views.
2. Build views/queue.js (GET /api/queue with priority, region, search filters; sortable table; arrow keys + Enter open the cockpit for that case).
3. Build views/benchmark.js from GET /api/benchmark only. Show a banner: internal synthetic benchmark, holdout n=30, hand-authored hard cases, not an estimate of field performance. Dev/holdout toggle, confusion matrix, per-technique table with TP/FP/FN/TN/n, list of documented misses. Do not hardcode any number.
4. Build views/radar.js (GET /api/director/metrics): KPI tiles and region bars as inline SVG. Clicking a region goes to #queue with that filter.
5. Restyle Institution, Rules and Lab using existing components. Lab shows real elapsed time and opens the result in the cockpit.
6. Add a command palette (Ctrl+K) to jump to views and presets.
7. Add tests: (a) fail if any file under static/v2 contains http:// or https:// (except in comments or docs), (b) fail on the words Air-Gapped, Sovereign, Issue EoA, Reject Fraud, lien, Section 94, (c) a smoke test of the demo steps. Run the 22 backend tests too.

RULES
- No new dependencies. No hand-typed metrics. Do not edit backend files except to report problems.
- Wording: "Accept document", "Simulated approval hold notice (draft, not legally issued)", "Forensic evidence report: not a certificate under any statute".
- Keep each file under 300 lines. If unsure, write it in docs/OPEN_QUESTIONS.md.
- Paste raw test output in docs/CHANGELOG_FRONTEND.md and list every file you changed with the reason.
```
