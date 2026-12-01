// api/amplopay-probe.js — DIAGNÓSTICO TEMPORÁRIO v6 — tokenize endpoints
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) return res.status(500).json({ error: 'keys ausentes' });

  const BASE = 'https://app.amplopay.com/api/v1';
  const auth = { 'Content-Type': 'application/json', 'x-public-key': publicKey, 'x-secret-key': secretKey };
  const authPubOnly = { 'Content-Type': 'application/json', 'x-public-key': publicKey };

  const cardNum = '4111111111111111';
  const results = [];

  const probe = async (label, url, method, headers, body) => {
    try {
      const r = await fetch(url, {
        method: method || 'POST',
        headers,
        body: body ? JSON.stringify(body) : undefined,
      });
      let bd; try { bd = await r.json(); } catch { bd = null; }
      results.push({ label, url, status: r.status, body: bd });
    } catch (e) { results.push({ label, url, error: e.message }); }
  };

  const cardBody = {
    number: cardNum, holderName: 'TESTE SILVA',
    expirationMonth: '12', expirationYear: '28', cvv: '123',
  };

  // Endpoints de tokenização com auth completo
  await probe('POST /gateway/card/tokenize', `${BASE}/gateway/card/tokenize`, 'POST', auth, cardBody);
  await probe('POST /card/tokenize', `${BASE}/card/tokenize`, 'POST', auth, cardBody);
  await probe('POST /tokenize', `${BASE}/tokenize`, 'POST', auth, cardBody);
  await probe('POST /tokens', `${BASE}/tokens`, 'POST', auth, cardBody);
  await probe('POST /gateway/tokenize', `${BASE}/gateway/tokenize`, 'POST', auth, cardBody);

  // Com pub key apenas
  await probe('POST /gateway/card/tokenize pubOnly', `${BASE}/gateway/card/tokenize`, 'POST', authPubOnly, cardBody);
  await probe('POST /tokenize pubOnly', `${BASE}/tokenize`, 'POST', authPubOnly, cardBody);

  // GET para ver se há documentação de endpoints
  await probe('GET /gateway', `${BASE}/gateway`, 'GET', auth, null);
  await probe('GET /', `${BASE}/`, 'GET', auth, null);

  return res.status(200).json({ results });
}
