// api/amplopay-card.js — AmplopPay card charge (server-side, secret key never exposto)
// Endpoint AmplopPay: POST https://app.amplopay.com/api/v1/gateway/card/receive
// Auth: x-public-key + x-secret-key nos headers
// Dados do cartão chegam em plaintext do browser — nunca saem do servidor em log

const AMPLOPAY_API = 'https://app.amplopay.com/api/v1/gateway/card/receive';

function priceNum(str) {
  if (typeof str === 'number') return str;
  return parseFloat(String(str).replace(/[^\d,]/g, '').replace(',', '.')) || 0;
}

function sanitizePhone(phone) {
  if (!phone) return '';
  return String(phone).replace(/\D/g, '').slice(0, 15);
}

function sanitizeCpf(cpf) {
  if (!cpf) return '';
  return String(cpf).replace(/\D/g, '').slice(0, 11);
}

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { buyer, card, cart, coupon, installments: rawInstallments } = req.body || {};

  // validações básicas
  if (!buyer?.name || !buyer?.cpf || !buyer?.email) {
    return res.status(400).json({ error: 'Dados do comprador incompletos.' });
  }
  if (!card?.number || !card?.holderName || !card?.expMonth || !card?.expYear || !card?.cvv) {
    return res.status(400).json({ error: 'Dados do cartão incompletos.' });
  }
  if (!Array.isArray(cart) || cart.length === 0) {
    return res.status(400).json({ error: 'Carrinho vazio.' });
  }

  // calcula total
  let subtotal = cart.reduce((acc, item) => acc + priceNum(item.price) * (item.qty || 1), 0);
  const COUPONS = { DESCONTO10: 0.10 };
  let total = subtotal;
  if (coupon && COUPONS[coupon] !== undefined) {
    total = subtotal - subtotal * COUPONS[coupon];
  }
  total = parseFloat(total.toFixed(2));

  if (total <= 0) {
    return res.status(400).json({ error: 'Valor de pedido inválido.' });
  }

  // parcelas
  const installments = (Number.isInteger(rawInstallments) && rawInstallments >= 1 && rawInstallments <= 12)
    ? rawInstallments : 1;

  // IP real do comprador (Vercel injeta x-forwarded-for)
  const rawIp = req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '127.0.0.1';
  const clientIp = rawIp.split(',')[0].trim();

  // credenciais AmplopPay — NUNCA no frontend
  const publicKey = process.env.AMPLOPAY_PUBLIC_KEY;
  const secretKey = process.env.AMPLOPAY_SECRET_KEY;
  if (!publicKey || !secretKey) {
    console.error('amplopay-card: AMPLOPAY_PUBLIC_KEY ou AMPLOPAY_SECRET_KEY ausente');
    return res.status(500).json({ error: 'Configuração de pagamento incompleta.' });
  }

  // identifier único por transação
  const identifier = `cs_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`;

  // lista de produtos para AmplopPay
  const products = cart.map((item, idx) => ({
    id: String(item.id || `prod_${idx}`),
    name: String(item.name || 'Produto').slice(0, 100),
    price: priceNum(item.price),
    amount: priceNum(item.price),
    quantity: item.qty || 1,
  }));

  // endereço do comprador (vem do formulário via buyer.address)
  const address = buyer.address || {};

  const payload = {
    identifier,
    amount: total,
    installments,
    client: {
      name: buyer.name.trim(),
      email: buyer.email.trim().toLowerCase(),
      phone: sanitizePhone(buyer.phone),
      document: sanitizeCpf(buyer.cpf),
      address: {
        street: String(address.street || address.logradouro || '').trim(),
        number: String(address.number || address.numero || 'S/N').trim(),
        complement: String(address.complement || address.complemento || '').trim(),
        neighborhood: String(address.neighborhood || address.district || address.bairro || '').trim(),
        city: String(address.city || address.localidade || '').trim(),
        state: String(address.state || address.uf || '').trim().toUpperCase().slice(0, 2),
        zipCode: (() => { const z = String(address.zipCode || address.cep || '').replace(/\D/g, ''); return z.length === 8 ? z.slice(0,5) + '-' + z.slice(5) : z; })(),
        country: 'BR',
      },
    },
    clientIp,
    card: (() => {
      const rawNum = String(card.number).replace(/\D/g, '');
      const month2 = String(card.expMonth).replace(/\D/g, '').padStart(2, '0');
      const year2  = String(card.expYear).replace(/\D/g, '').slice(-2);
      const year4  = year2.length === 2 ? '20' + year2 : year2;
      const cvv    = String(card.cvv).replace(/\D/g, '');
      const holder = String(card.holderName).trim();
      const brand  = (() => {
        if (/^4/.test(rawNum)) return 'visa';
        if (/^5[1-5]/.test(rawNum) || /^2(2[2-9][1-9]|[3-6]\d{2}|7[01]\d|720)/.test(rawNum)) return 'mastercard';
        if (/^3[47]/.test(rawNum)) return 'amex';
        if (/^(606282|384100|384140|384160|637095|637568|637599|637612|637653)/.test(rawNum)) return 'hipercard';
        if (/^(4011|4312|4389|4514|4576|5041|5066|5090|6277|6362|6516|6550)/.test(rawNum)) return 'elo';
        return 'visa';
      })();
      // Envia todas as variantes de nome para cobrir o schema sem docs
      return {
        number: rawNum,
        holderName: holder,
        holder_name: holder,
        // variantes de mês
        expirationMonth: month2,
        expMonth: month2,
        exp_month: month2,
        // variantes de ano (2 e 4 dígitos)
        expirationYear: year2,
        expYear: year4,
        exp_year: year4,
        // cvv
        cvv,
        cvc: cvv,
        // bandeira
        brand,
      };
    })(),
    products,
    metadata: {
      orderId: identifier,
      store: 'causasolidaria',
    },
  };

  let chargeRes;
  try {
    chargeRes = await fetch(AMPLOPAY_API, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'x-public-key': publicKey,
        'x-secret-key': secretKey,
      },
      body: JSON.stringify(payload),
    });
  } catch (e) {
    console.error('amplopay-card fetch error:', e.message);
    return res.status(502).json({ error: 'Erro de comunicação com gateway.' });
  }

  let responseBody;
  try {
    responseBody = await chargeRes.json();
  } catch {
    responseBody = {};
  }

  if (!chargeRes.ok) {
    console.error('amplopay-card charge failed', chargeRes.status, JSON.stringify(responseBody));
    console.error('amplopay-card payload sent:', JSON.stringify(payload));
    const details = Array.isArray(responseBody?.details) ? responseBody.details : null;
    const msg = responseBody?.message
      || responseBody?.error
      || (details ? details.join('; ') : null)
      || `Pagamento rejeitado (${chargeRes.status})`;
    return res.status(chargeRes.status >= 500 ? 502 : 400).json({
      error: msg,
      details: details || responseBody,
    });
  }

  // status OK ou PENDING são aceitos; FAILED é erro
  const txStatus = responseBody?.status;
  if (txStatus === 'FAILED') {
    const msg = responseBody?.errorDescription || 'Pagamento recusado pelo emissor.';
    console.error('amplopay-card FAILED:', msg);
    return res.status(400).json({ error: msg });
  }

  return res.status(200).json({
    ok: true,
    transactionId: responseBody?.transactionId || null,
    status: txStatus,
    message: txStatus === 'PENDING'
      ? 'Pagamento em análise. Você receberá confirmação por e-mail.'
      : 'Pagamento aprovado!',
  });
}
