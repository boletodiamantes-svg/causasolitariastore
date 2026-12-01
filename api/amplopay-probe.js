// api/amplopay-probe.js — DIAGNÓSTICO TEMPORÁRIO v5
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) return res.status(500).json({ error: 'keys ausentes' });
  const BASE = 'https://app.amplopay.com/api/v1';
  const auth = { 'Content-Type': 'application/json', 'x-public-key': publicKey, 'x-secret-key': secretKey };

  // Valor mínimo é R$2,01 — usar 201 centavos = 2.01
  const base = {
    identifier: 'probe_' + Date.now(),
    amount: 2.01,
    installments: 1,
    client: {
      name: 'Teste Silva',
      email: 'teste@teste.com',
      phone: '11999999999',
      document: '52998224725', // CPF válido sem pontuação
      address: {
        street: 'Rua Teste', number: '1', complement: '',
        neighborhood: 'Centro', city: 'Sao Paulo',
        state: 'SP', zipCode: '01310-100', country: 'BR',
      },
    },
    clientIp: '127.0.0.1',
    products: [{ id: 'teste', name: 'Produto Teste', price: 2.01, amount: 2.01, quantity: 1 }],
  };

  const cardNum = '4111111111111111';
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

  // 1. Todos os campos raw com amount correto
  await probe('raw all fields amount=2.01', { ...base, card: {
    number: cardNum, holderName: 'TESTE SILVA',
    expirationMonth: '12', expirationYear: '28', cvv: '123', brand: 'visa',
  }});

  // 2. expirationYear como 4 dígitos
  await probe('raw expirationYear=2028', { ...base, card: {
    number: cardNum, holderName: 'TESTE SILVA',
    expirationMonth: '12', expirationYear: '2028', cvv: '123', brand: 'visa',
  }});

  // 3. sem brand
  await probe('raw sem brand', { ...base, card: {
    number: cardNum, holderName: 'TESTE SILVA',
    expirationMonth: '12', expirationYear: '28', cvv: '123',
  }});

  // 4. holder_name em vez de holderName
  await probe('raw holder_name snake_case', { ...base, card: {
    number: cardNum, holder_name: 'TESTE SILVA',
    expirationMonth: '12', expirationYear: '28', cvv: '123', brand: 'visa',
  }});

  // 5. cardNumber em vez de number
  await probe('raw cardNumber field', { ...base, card: {
    cardNumber: cardNum, holderName: 'TESTE SILVA',
    expirationMonth: '12', expirationYear: '28', cvv: '123', brand: 'visa',
  }});

  // 6. amount como inteiro 201 (centavos)
  await probe('amount=201 inteiro raw', { ...base, amount: 201,
    products: [{ id: 'teste', name: 'Produto Teste', price: 201, amount: 201, quantity: 1 }],
    card: { number: cardNum, holderName: 'TESTE SILVA', expirationMonth: '12', expirationYear: '28', cvv: '123', brand: 'visa' },
  });

  // 7. token fake com amount correto
  await probe('token fake amount=2.01', { ...base, card: { token: 'fake_token_123' } });

  return res.status(200).json({ results });
}
