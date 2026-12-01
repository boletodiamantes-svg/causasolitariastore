// api/amplopay-probe.js — DIAGNÓSTICO TEMPORÁRIO v2
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) return res.status(500).json({ error: 'keys ausentes' });
  const BASE = 'https://app.amplopay.com/api/v1';
  const authHeaders = { 'Content-Type': 'application/json', 'x-public-key': publicKey, 'x-secret-key': secretKey };
  const pubOnly = { 'Content-Type': 'application/json', 'x-public-key': publicKey };
  const base = { identifier: 'probe_' + Date.now(), amount: 1, installments: 1, client: { name: 'Teste Silva', email: 'teste@teste.com', phone: '11999999999', document: '12345678901', address: { street: 'Rua Teste', number: '1', complement: '', neighborhood: 'Centro', city: 'Sao Paulo', state: 'SP', zipCode: '01310-100', country: 'BR' } }, clientIp: '127.0.0.1', products: [{ id: 'teste', name: 'Produto Teste', price: 1, amount: 1, quantity: 1 }] };
  const card = { number: '4111111111111111', holderName: 'TESTE SILVA', expirationMonth: '12', expirationYear: '28', cvv: '123', brand: 'visa' };
  const candidates = [
    { label: 'card raw (expirationMonth/Year)', headers: authHeaders, body: { ...base, card } },
    { label: 'card expiry MM/YY', headers: authHeaders, body: { ...base, card: { number: card.number, holderName: card.holderName, expiry: '12/28', cvv: card.cvv, brand: 'visa' } } },
    { label: 'card expiry MM/YYYY', headers: authHeaders, body: { ...base, card: { number: card.number, holderName: card.holderName, expiry: '12/2028', cvv: card.cvv, brand: 'visa' } } },
    { label: 'card validity', headers: authHeaders, body: { ...base, card: { number: card.number, holderName: card.holderName, validity: '12/28', cvv: card.cvv, brand: 'visa' } } },
    { label: 'card expire_month/expire_year', headers: authHeaders, body: { ...base, card: { number: card.number, holderName: card.holderName, expire_month: '12', expire_year: '2028', cvv: card.cvv, brand: 'visa' } } },
    { label: 'card month/year', headers: authHeaders, body: { ...base, card: { number: card.number, holderName: card.holderName, month: '12', year: '2028', cvv: card.cvv, brand: 'visa' } } },
    { label: 'card exp objeto', headers: authHeaders, body: { ...base, card: { number: card.number, holderName: card.holderName, exp: { month: '12', year: '28' }, cvv: card.cvv, brand: 'visa' } } },
    { label: 'card expiration objeto', headers: authHeaders, body: { ...base, card: { number: card.number, holderName: card.holderName, expiration: { month: '12', year: '28' }, cvv: card.cvv, brand: 'visa' } } },
    { label: 'pubOnly + card raw', headers: pubOnly, body: { ...base, card } },
    { label: 'POST /gateway/card/token pub', headers: pubOnly, path: '/gateway/card/token', body: { card } },
    { label: 'POST /token pub', headers: pubOnly, path: '/token', body: { card } },
    { label: 'POST /gateway/token pub', headers: pubOnly, path: '/gateway/token', body: { card } },
  ];
  const results = [];
  for (const c of candidates) {
    const url = BASE + (c.path || '/gateway/card/receive');
    try {
      const r = await fetch(url, { method: 'POST', headers: c.headers, body: JSON.stringify(c.body) });
      let body; try { body = await r.json(); } catch { body = null; }
      results.push({ label: c.label, url, status: r.status, body });
    } catch (e) { results.push({ label: c.label, url, error: e.message }); }
  }
  return res.status(200).json({ results });
}
