// api/checkout.js — serverless Vercel
// Recebe carrinho + dados do comprador do frontend,
// chama SyncPay /cash-in com a chave secreta server-side,
// retorna { pix_code, identifier } para o frontend exibir o QR.

const SYNCPAY_API = 'https://api.syncpayments.com.br/api/partner/v1/cash-in';
const STORE_URL   = process.env.STORE_URL || 'https://causasolidariastore.vercel.app';

export default async function handler(req, res) {
  // Só aceita POST
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const SYNCPAY_SECRET_KEY = process.env.SYNCPAY_SECRET_KEY;
  if (!SYNCPAY_SECRET_KEY) {
    console.error('SYNCPAY_SECRET_KEY não configurada');
    return res.status(500).json({ error: 'Configuração de pagamento ausente' });
  }

  const { cart, coupon, buyer } = req.body || {};

  // Validações básicas
  if (!Array.isArray(cart) || cart.length === 0) {
    return res.status(400).json({ error: 'Carrinho vazio' });
  }
  if (!buyer || !buyer.name || !buyer.document || !buyer.email) {
    return res.status(400).json({ error: 'Dados do comprador incompletos' });
  }

  // ── Calcula total (mesmo cálculo do frontend) ──────────────────────────────
  const COUPONS = { 'PROMO10': 0.10, 'FRETE20': 0.20 };

  function priceNum(str) {
    // "R$ 149,90" → 149.90
    return parseFloat(String(str).replace(/[^\d,]/g, '').replace(',', '.')) || 0;
  }

  let subtotal = cart.reduce((acc, item) => acc + priceNum(item.price) * (item.qty || 1), 0);
  let total    = subtotal;

  if (coupon && COUPONS[coupon]) {
    total = subtotal * (1 - COUPONS[coupon]);
  }

  // SyncPay espera centavos (inteiro)
  const amountCents = Math.round(total * 100);
  if (amountCents < 1) {
    return res.status(400).json({ error: 'Valor inválido' });
  }

  // Descrição do pedido
  const description = cart
    .map(i => `${i.qty || 1}x ${i.name}`)
    .join(', ')
    .slice(0, 200);

  // ── Chama SyncPay ──────────────────────────────────────────────────────────
  let syncResp;
  try {
    const body = {
      amount:      amountCents,
      description: description,
      webhook_url: `${STORE_URL}/api/webhook`,
      client: {
        name:     buyer.name.trim(),
        document: buyer.document.replace(/\D/g, ''),   // CPF só dígitos
        email:    buyer.email.trim().toLowerCase(),
        phone:    (buyer.phone || '').replace(/\D/g, '') || undefined,
      },
      // metadata extra para o webhook reconstruir o pedido
      metadata: {
        cart:   JSON.stringify(cart),
        coupon: coupon || null,
        total:  total.toFixed(2),
      },
    };

    const response = await fetch(SYNCPAY_API, {
      method:  'POST',
      headers: {
        'Content-Type':  'application/json',
        'Authorization': `Bearer ${SYNCPAY_SECRET_KEY}`,
      },
      body: JSON.stringify(body),
    });

    syncResp = await response.json();

    if (!response.ok) {
      console.error('SyncPay error:', syncResp);
      return res.status(502).json({
        error: syncResp?.message || 'Erro ao criar cobrança PIX',
      });
    }
  } catch (err) {
    console.error('Fetch SyncPay falhou:', err);
    return res.status(502).json({ error: 'Falha de comunicação com pagamento' });
  }

  const { pix_code, identifier } = syncResp;
  if (!pix_code) {
    return res.status(502).json({ error: 'Resposta inválida da SyncPay' });
  }

  return res.status(200).json({
    pix_code,
    identifier,
    total: total.toFixed(2),
  });
}
