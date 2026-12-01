// api/amplopay-probe.js — DIAGNÓSTICO TEMPORÁRIO v4
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) return res.status(500).json({ error: 'keys ausentes' });
  const BASE = 'https://app.amplopay.com/api/v1';
  const auth = { 'Content-Type': 'application/json', 'x-public-key': publicKey, 'x-secret-key': secretKey };
  const pub  = { 'Content-Type': 'application/json', 'x-public-key': publicKey };

  // CPF válido para teste
  const base = {
    identifier: 'probe_' + Date.now(),
    amount: 1,
    installments: 1,
    client: {
      name: 'Teste Silva',
      email: 'teste@teste.com',
      phone: '11999999999',
      document: '529.982.247-25', // CPF válido
      address: {
        street: 'Rua Teste', number: '1', complement: '',
        neighborhood: 'Centro', city: 'Sao Paulo',
        state: 'SP', zipCode: '01310-100', country: 'BR',
      },
    },
    clientIp: '127.0.0.1',
    products: [{ id: 'teste', name: 'Produto Teste', price: 1, amount: 1, quantity: 1 }],
  };

  const results = [];

  const probe = async (label, headers, body) => {
    try {
      const r = await fetch(BASE + '/gateway/card/receive', {
        method: 'POST', headers, body: JSON.stringify(body),
      });
      let bd; try { bd = await r.json(); } catch { bd = null; }
      results.push({ label, status: r.status, body: bd });
    } catch (e) { results.push({ label, error: e.message }); }
  };

  // token fake com CPF válido — ver se o erro muda
  await probe('token fake + CPF válido', auth, { ...base, card: { token: 'fake_token_123' } });

  // token fake sem pontuação no CPF
  const base2 = { ...base, client: { ...base.client, document: '52998224725' } };
  await probe('token fake + CPF sem pontuação', auth, { ...base2, card: { token: 'fake_token_123' } });

  // Tenta tokenizar via public key em POST /gateway/card/receive com só public key
  // (alguns gateways usam pk para tokenizar no mesmo endpoint com payload diferente)
  await probe('token fake pubOnly', pub, { ...base2, card: { token: 'fake_token_123' } });

  // Testa se existe endpoint de tokenização na v2
  for (const path of ['/v2/gateway/card/token', '/v2/card/token', '/v2/tokenize']) {
    const url = 'https://app.amplopay.com/api' + path;
    try {
      const r = await fetch(url, { method: 'POST', headers: auth, body: JSON.stringify({ card: { number: '4111111111111111', holderName: 'TESTE SILVA', expirationMonth: '12', expirationYear: '28', cvv: '123' } }) });
      let bd; try { bd = await r.json(); } catch { bd = null; }
      results.push({ label: 'POST ' + path, status: r.status, body: bd });
    } catch (e) { results.push({ label: 'POST ' + path, error: e.message }); }
  }

  // Testa GET no endpoint principal pra ver se tem documentação inline
  try {
    const r = await fetch(BASE + '/gateway/card/receive', { method: 'GET', headers: auth });
    let bd; try { bd = await r.json(); } catch { bd = null; }
    results.push({ label: 'GET /gateway/card/receive', status: r.status, body: bd });
  } catch (e) { results.push({ label: 'GET /gateway/card/receive', error: e.message }); }

  return res.status(200).json({ results });
}
