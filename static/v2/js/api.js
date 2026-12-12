async function call(path, opts = {}) {
  let res;
  try {
    res = await fetch(path, opts);
  } catch (e) {
    throw new Error('Backend not reachable. Start it with: python -m uvicorn backend.main:app --port 8000');
  }
  const body = await res.json().catch(() => ({}));
  if (!res.ok) {
    const d = body.detail;
    throw new Error(typeof d === 'string' ? d : `${path} failed (${res.status})`);
  }
  return body;
}

const post = (path, data) => call(path, {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: data ? JSON.stringify(data) : undefined,
});

const toQuery = params => {
  if (!params) return '';
  const q = new URLSearchParams();
  for (const [k, v] of Object.entries(params)) {
    if (v !== undefined && v !== null && v !== '' && v !== 'ALL') q.set(k, v);
  }
  const s = q.toString();
  return s ? `?${s}` : '';
};

export const api = {
  samples: () => call('/api/samples').then(r => r.samples || []),
  analyze: id => call(`/api/analyze/sample/${encodeURIComponent(id)}`, { method: 'POST' }),
  upload: formData => call('/api/analyze/upload', { method: 'POST', body: formData }),
  queue: params => call(`/api/queue${toQuery(params)}`),
  benchmark: () => call('/api/benchmark'),
  radar: () => call('/api/director/metrics'),
  institutions: params => call(`/api/institutions${toQuery(params)}`).then(r => r.institutions || []),
  documents: params => call(`/api/documents${toQuery(params)}`).then(r => r.documents || []),
  institution: id => call(`/api/institution/${encodeURIComponent(id)}`),
  rules: () => call('/api/rules'),
  freeze: (pid, note = '') => post(`/api/institution/${encodeURIComponent(pid)}/freeze`, { reason: note }),
  decide: d => post('/api/decision', d),
  auditLogs: params => call(`/api/audit/logs${toQuery(params)}`),
  reset: () => post('/api/demo/reset'),
};
