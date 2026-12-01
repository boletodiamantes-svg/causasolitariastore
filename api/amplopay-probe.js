// api/amplopay-probe.js — DIAGNÓSTICO TEMPORÁRIO v7 — schema edge cases
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) return res.status(500).json({ error: 'keys ausentes' });

  const BASE = 'https://app.amplopay.com/api/v1';
  const auth = { 'Content-Type': 'application/json', 'x-public-key': publicKey, 'x-secret-key': secretKey };

  const base = {
    identifier: 'probe_' + Date.now(),
    amount: 2.01,
    installments: 1,
    client: {
      name: 'Teste Silva', email: 'teste@teste.com', phone: '11999999999',
      document: '52998224725',
      address: {
        street: 'Rua Teste', number: '1', complement: '',
        neighborhood: 'Centro', city: 'Sao Paulo',
        state: 'SP', zipCode: '01310-100', country: 'BR',
      },
    },
    clientIp: '127.0.0.1',
    products: [{ id: 'teste', name: 'Produto Teste', price: 2.01, amount: 2.01, quantity: 1 }],
  };

  const rawCard = {
    number: '4111111111111111', holderName: 'TESTE SILVA',
    expirationMonth: '12', expirationYear: '28', cvv: '123',
  };

  const results = [];
  const probe = async (label, body) => {
    try {
      const r = await fetch(BASE + '/gateway/card/receive', {
        method: 'POST', headers: auth, body: JSON.stringify(body),
      });
      let bd; try { bd = await r.json(); } catch { bd = null; }
      results.push({ label, status: r.status, body: bd });
    } catch (e) { results.push({ label, error: e.message }); }
  };

  // 1. token = null explícito com raw fields
  await probe('token=null + raw', { ...base, card: { token: null, ...rawCard } });

  // 2. token = string vazia com raw fields
  await probe('token="" + raw', { ...base, card: { token: '', ...rawCard } });

  // 3. card com token=null, sem raw fields
  await probe('token=null sem raw', { ...base, card: { token: null } });

  // 4. card com token=undefined (omitido via spread)
  await probe('sem campo token (raw direto)', { ...base, card: rawCard });

  // 5. cardToken em vez de token
  await probe('cardToken field', { ...base, card: { cardToken: 'fake', ...rawCard } });

  // 6. card_token snake_case
  await probe('card_token snake', { ...base, card: { card_token: 'fake', ...rawCard } });

  // 7. payload sem campo card nenhum — ver exato erro
  await probe('sem card', { ...base });

  // 8. card vazio {}
  await probe('card vazio {}', { ...base, card: {} });

  // 9. token = 0 (numero)
  await probe('token=0', { ...base, card: { token: 0, ...rawCard } });

  // 10. card com apenas token real fake — ver mensagem 503 completa
  await probe('token fake puro 2.01', { ...base, card: { token: 'tok_test_fake_123' } });

  return res.status(200).json({ results });
}
