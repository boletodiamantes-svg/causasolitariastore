// api/amplopay-probe.js — DIAGNÓSTICO TEMPORÁRIO v3
// REMOVER após encontrar o schema correto

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();

  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) return res.status(500).json({ error: 'keys ausentes' });

  const BASE = 'https://app.amplopay.com/api/v1';
  const authHeaders = {
    'Content-Type': 'application/json',
    'x-public-key': publicKey,
    'x-secret-key': secretKey,
  };
  const pubOnly = {
    'Content-Type': 'application/json',
    'x-public-key': publicKey,
  };

  const card = {
    number: '4111111111111111',
    holderName: 'TESTE SILVA',
    expirationMonth: '12',
    expirationYear: '28',
    cvv: '123',
    brand: 'visa',
  };

  // Fase 1: descoberta de endpoint de tokenização via GET (405 = existe, 404 = não existe)
  const discoveryPaths = [
    '/gateway/card/tokenize',
    '/gateway/card/token',
    '/gateway/tokenize',
    '/gateway/token',
    '/card/tokenize',
    '/card/token',
    '/tokenize',
    '/token',
    '/gateway/card',
    '/gateway/card/encrypt',
    '/encrypt',
    '/gateway/encrypt',
    '/card/encrypt',
  ];

  const discoveryResults = [];
  for (const path of discoveryPaths) {
    const url = BASE + path;
    // GET com auth
    try {
      const r = await fetch(url, { method: 'GET', headers: authHeaders });
      discoveryResults.push({ path, method: 'GET', status: r.status });
    } catch (e) {
      discoveryResults.push({ path, method: 'GET', error: e.message });
    }
  }

  // Fase 2: o endpoint /gateway/card/receive com payload mínimo só com token vazio
  // para ver o que mais o validador reclama (outros campos faltando)
  const base = {
    identifier: 'probe_' + Date.now(),
    amount: 1,
    installments: 1,
    client: {
      name: 'Teste Silva',
      email: 'teste@teste.com',
      phone: '11999999999',
      document: '12345678901',
      address: {
        street: 'Rua Teste', number: '1', complement: '',
        neighborhood: 'Centro', city: 'Sao Paulo',
        state: 'SP', zipCode: '01310-100', country: 'BR',
      },
    },
    clientIp: '127.0.0.1',
    products: [{ id: 'teste', name: 'Produto Teste', price: 1, amount: 1, quantity: 1 }],
  };

  const tokenProbes = [];

  // token vazio string
  try {
    const r = await fetch(BASE + '/gateway/card/receive', {
      method: 'POST', headers: authHeaders,
      body: JSON.stringify({ ...base, card: { token: '' } }),
    });
    let body; try { body = await r.json(); } catch { body = null; }
    tokenProbes.push({ label: 'card.token vazio string', status: r.status, body });
  } catch (e) { tokenProbes.push({ label: 'card.token vazio string', error: e.message }); }

  // token = "fake_token_123"
  try {
    const r = await fetch(BASE + '/gateway/card/receive', {
      method: 'POST', headers: authHeaders,
      body: JSON.stringify({ ...base, card: { token: 'fake_token_123' } }),
    });
    let body; try { body = await r.json(); } catch { body = null; }
    tokenProbes.push({ label: 'card.token fake string', status: r.status, body });
  } catch (e) { tokenProbes.push({ label: 'card.token fake string', error: e.message }); }

  // token com todos os campos raw também
  try {
    const r = await fetch(BASE + '/gateway/card/receive', {
      method: 'POST', headers: authHeaders,
      body: JSON.stringify({ ...base, card: { token: 'fake_token_123', ...card } }),
    });
    let body; try { body = await r.json(); } catch { body = null; }
    tokenProbes.push({ label: 'card.token fake + campos raw', status: r.status, body });
  } catch (e) { tokenProbes.push({ label: 'card.token fake + campos raw', error: e.message }); }

  // sem campo card nenhum — ver erro base
  try {
    const r = await fetch(BASE + '/gateway/card/receive', {
      method: 'POST', headers: authHeaders,
      body: JSON.stringify({ ...base }),
    });
    let body; try { body = await r.json(); } catch { body = null; }
    tokenProbes.push({ label: 'sem card nenhum', status: r.status, body });
  } catch (e) { tokenProbes.push({ label: 'sem card nenhum', error: e.message }); }

  return res.status(200).json({ discovery: discoveryResults, tokenProbes });
}
