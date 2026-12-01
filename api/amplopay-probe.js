// api/amplopay-probe.js — DIAGNÓSTICO TEMPORÁRIO: descobre endpoints de tokenização AmplopPay
// REMOVER após encontrar o endpoint correto

export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();

  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) return res.status(500).json({ error: 'keys ausentes' });

  const BASE = 'https://app.amplopay.com/api/v1';
  const headers = {
    'Content-Type': 'application/json',
    'x-public-key': publicKey,
    'x-secret-key': secretKey,
  };

  // Payload mínimo de cartão de teste para descobrir o endpoint certo
  const cardPayload = {
    number: '4111111111111111',
    holderName: 'TESTE SILVA',
    expirationMonth: '12',
    expirationYear: '28',
    cvv: '123',
  };

  const candidates = [
    { method: 'POST', path: '/gateway/card/tokenize',  body: { card: cardPayload } },
    { method: 'POST', path: '/card/tokenize',           body: { card: cardPayload } },
    { method: 'POST', path: '/card-token',              body: { card: cardPayload } },
    { method: 'POST', path: '/tokenize',                body: { card: cardPayload } },
    { method: 'POST', path: '/gateway/tokenize',        body: { card: cardPayload } },
    { method: 'POST', path: '/card',                    body: { card: cardPayload } },
    { method: 'GET',  path: '/gateway/card/fields',     body: null },
    { method: 'GET',  path: '/docs',                    body: null },
  ];

  const results = [];
  for (const c of candidates) {
    try {
      const opts = {
        method: c.method,
        headers,
      };
      if (c.body) opts.body = JSON.stringify(c.body);
      const r = await fetch(BASE + c.path, opts);
      let body;
      try { body = await r.json(); } catch { body = null; }
      results.push({ path: c.path, status: r.status, body });
    } catch (e) {
      results.push({ path: c.path, error: e.message });
    }
  }

  return res.status(200).json({ results });
}
