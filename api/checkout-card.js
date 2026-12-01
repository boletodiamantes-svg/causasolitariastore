// api/checkout-card.js — SyncPay credit-card charge via card token
// Token vem do iFrame SyncPay (nunca toca dados de cartão cru)

const SYNCPAY_AUTH_API  = 'https://api.syncpayments.com.br/api/partner/v1/auth-token';
const SYNCPAY_CARD_API  = 'https://api.syncpayments.com.br/api/partner/v1/credit-card';
const STORE_URL         = process.env.STORE_URL || 'https://causasolidariastore.vercel.app';
const WEBHOOK_URL       = `${STORE_URL}/api/syncpay-webhook`;

async function getSyncPayToken(clientId, clientSecret) {
  const r = await fetch(SYNCPAY_AUTH_API, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ client_id: clientId, client_secret: clientSecret }),
  });
  if (!r.ok) {
    const t = await r.text();
    throw new Error(`SyncPay auth failed ${r.status}: ${t}`);
  }
  const d = await r.json();
  return d.access_token || d.token;
}

function priceNum(str) {
  if (typeof str === 'number') return str;
  return parseFloat(String(str).replace(/[^\d,]/g, '').replace(',', '.')) || 0;
}

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { token, buyer, cart, coupon, installments: rawInstallments } = req.body || {};

  // validações básicas
  if (!token || typeof token !== 'string') {
    return res.status(400).json({ error: 'Token de cartão ausente.' });
  }
  if (!buyer?.name || !buyer?.cpf || !buyer?.email) {
    return res.status(400).json({ error: 'Dados do comprador incompletos.' });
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

  // IP real do comprador (Vercel injeta x-forwarded-for)
  const rawIp = req.headers['x-forwarded-for'] || req.socket?.remoteAddress || '0.0.0.0';
  const buyerIp = rawIp.split(',')[0].trim();

  const userAgent = req.headers['user-agent'] || 'unknown';

  // autenticação SyncPay
  const clientId     = process.env.SYNCPAY_CLIENT_ID;
  const clientSecret = process.env.SYNCPAY_CLIENT_SECRET;
  if (!clientId || !clientSecret) {
    console.error('checkout-card: SYNCPAY_CLIENT_ID ou SYNCPAY_CLIENT_SECRET ausente');
    return res.status(500).json({ error: 'Configuração de pagamento incompleta.' });
  }

  let accessToken;
  try {
    accessToken = await getSyncPayToken(clientId, clientSecret);
  } catch (e) {
    console.error('checkout-card auth error:', e.message);
    return res.status(502).json({ error: 'Falha na autenticação com gateway de pagamento.' });
  }

  // monta descrição do pedido
  const descItems = cart
    .slice(0, 3)
    .map(i => `${i.qty || 1}x ${i.name}`)
    .join(', ');
  const description = descItems.length > 60 ? descItems.slice(0, 57) + '…' : descItems;

  // payload cartão
  const payload = {
    amount: total,                // reais (float) — diferente do iFrame que usa centavos
    description,
    installments: (Number.isInteger(rawInstallments) && rawInstallments >= 1 && rawInstallments <= 12) ? rawInstallments : 1,
    webhook_url: WEBHOOK_URL,
    card: { token },
    client: {
      name: buyer.name,
      email: buyer.email,
      phone: buyer.phone || '',
      document: { type: 'cpf', number: buyer.cpf },
    },
    device: {
      ip: buyerIp,
      user_agent: userAgent,
      page_url: STORE_URL + '/checkout',
      metadata: { session_id: `sess_${Date.now().toString(36)}` },
    },
  };

  let chargeRes;
  try {
    chargeRes = await fetch(SYNCPAY_CARD_API, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${accessToken}`,
      },
      body: JSON.stringify(payload),
    });
  } catch (e) {
    console.error('checkout-card fetch error:', e.message);
    return res.status(502).json({ error: 'Erro de comunicação com gateway.' });
  }

  const responseBody = await chargeRes.json().catch(() => ({}));

  if (!chargeRes.ok) {
    console.error('checkout-card charge failed', chargeRes.status, JSON.stringify(responseBody));
    const msg = responseBody?.message || responseBody?.error || `Pagamento rejeitado (${chargeRes.status})`;
    return res.status(chargeRes.status >= 500 ? 502 : 400).json({ error: msg });
  }

  const transactionId = responseBody?.data?.transaction_id || null;
  return res.status(200).json({
    ok: true,
    transaction_id: transactionId,
    message: 'Pagamento enviado para processamento.',
  });
}
