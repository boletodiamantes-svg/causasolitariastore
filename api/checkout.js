// api/checkout.js — serverless Vercel v2
// Recebe carrinho + dados do comprador do frontend,
// obtém access token OAuth da SyncPay (client_id + client_secret),
// chama SyncPay /cash-in com esse token,
// retorna { pix_code, identifier } para o frontend exibir o QR.

const SYNCPAY_AUTH_API = 'https://api.syncpayments.com.br/api/partner/v1/auth-token';
const SYNCPAY_CASHIN_API = 'https://api.syncpayments.com.br/api/partner/v1/cash-in';
const STORE_URL   = process.env.STORE_URL || 'https://causasolidariastore.vercel.app';

// ─── KV helper (mesmo padrão do webhook.js) ──────────────────────────────────
function getKvConfig() {
  const url   = process.env.KV_REST_API_URL   || process.env.STORAGE_REST_API_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.STORAGE_REST_API_TOKEN;
  if (!url || !token) throw new Error('Redis não configurado');
  return { url: url.replace(/\/$/, ''), token };
}
async function kvSet(key, value, exSeconds) {
  const { url, token } = getKvConfig();
  const body = JSON.stringify([['SET', key, JSON.stringify(value), 'EX', String(exSeconds)]]);
  const resp = await fetch(`${url}/pipeline`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body
  });
  if (!resp.ok) throw new Error(`KV SET ${resp.status}: ${await resp.text()}`);
}

async function getSyncPayToken(clientId, clientSecret) {
  const resp = await fetch(SYNCPAY_AUTH_API, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ client_id: clientId, client_secret: clientSecret }),
  });
  const rawText = await resp.text();
  console.error(`SyncPay auth status=${resp.status} body=${rawText.slice(0, 300)}`);
  if (!resp.ok) {
    throw new Error(`SyncPay auth falhou: status=${resp.status} body=${rawText.slice(0, 200)}`);
  }
  let data;
  try { data = JSON.parse(rawText); } catch(e) { throw new Error(`SyncPay auth: resposta não é JSON: ${rawText.slice(0, 200)}`); }
  if (!data.access_token) throw new Error('SyncPay auth: access_token ausente');
  return data.access_token;
}

export default async function handler(req, res) {
  // Só aceita POST
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const SYNCPAY_CLIENT_ID     = process.env.SYNCPAY_CLIENT_ID;
  const SYNCPAY_CLIENT_SECRET = process.env.SYNCPAY_CLIENT_SECRET;
  if (!SYNCPAY_CLIENT_ID || !SYNCPAY_CLIENT_SECRET) {
    console.error('SYNCPAY_CLIENT_ID / SYNCPAY_CLIENT_SECRET não configurados');
    return res.status(500).json({ error: 'Configuração de pagamento ausente' });
  }

  const { cart, coupon, buyer } = req.body || {};

  // Validações básicas
  if (!Array.isArray(cart) || cart.length === 0) {
    return res.status(400).json({ error: 'Carrinho vazio' });
  }
  // aceita tanto buyer.document (campo legado) quanto buyer.cpf (novo frontend)
  if (buyer && !buyer.document && buyer.cpf) buyer.document = buyer.cpf;
  if (!buyer || !buyer.name || !buyer.document || !buyer.email) {
    return res.status(400).json({ error: 'Dados do comprador incompletos' });
  }

  // ── Calcula total (mesmo cálculo do frontend) ──────────────────────────────
  const COUPONS = { 'DESCONTO10': 0.10, 'PROMO10': 0.10, 'FRETE20': 0.20 };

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

  // ── Obtém access token OAuth ───────────────────────────────────────────────
  let accessToken;
  try {
    accessToken = await getSyncPayToken(SYNCPAY_CLIENT_ID, SYNCPAY_CLIENT_SECRET);
  } catch (err) {
    console.error('SyncPay auth error:', err.message, err.cause || '');
    return res.status(502).json({ error: 'Falha na autenticação com pagamento', detail: err.message });
  }

  // ── Chama SyncPay cash-in ──────────────────────────────────────────────────
  let syncResp;
  try {
    const body = {
      amount:      parseFloat(total.toFixed(2)), // SyncPay espera reais (float), não centavos
      description: description,
      webhook_url: `${STORE_URL}/api/webhook`,
      client: {
        name:  buyer.name.trim(),
        cpf:   buyer.document.replace(/\D/g, ''),      // campo correto: cpf (11 dígitos)
        email: buyer.email.trim().toLowerCase(),
        phone: (buyer.phone || '').replace(/\D/g, '') || '00000000000', // obrigatório
      },
      // metadata extra para o webhook reconstruir o pedido
      metadata: {
        cart:   JSON.stringify(cart),
        coupon: coupon || null,
        total:  total.toFixed(2),
      },
    };

    const response = await fetch(SYNCPAY_CASHIN_API, {
      method:  'POST',
      headers: {
        'Content-Type':  'application/json',
        'Authorization': `Bearer ${accessToken}`,
      },
      body: JSON.stringify(body),
    });

    const rawCashin = await response.text();
    console.error(`SyncPay cashin status=${response.status} body=${rawCashin.slice(0, 500)}`);
    console.error(`SyncPay cashin body_sent=${JSON.stringify(body)}`);

    try { syncResp = JSON.parse(rawCashin); } catch(e) {
      return res.status(502).json({ error: 'Resposta não-JSON do cash-in', detail: rawCashin.slice(0, 300) });
    }

    if (!response.ok) {
      console.error('SyncPay error:', syncResp);
      return res.status(502).json({
        error: syncResp?.message || 'Erro ao criar cobrança PIX',
        detail: JSON.stringify(syncResp),
      });
    }
  } catch (err) {
    console.error('Fetch SyncPay cashin falhou:', err.message, err.cause || '');
    return res.status(502).json({ error: 'Falha de comunicação com pagamento', detail: err.message });
  }

  const { pix_code, identifier } = syncResp;
  console.log('[checkout] syncResp keys:', Object.keys(syncResp));
  console.log('[checkout] identifier:', identifier, '| pix_code presente:', !!pix_code);
  if (!pix_code) {
    return res.status(502).json({ error: 'Resposta inválida da SyncPay' });
  }

  // Salva o carrinho no KV para o webhook recuperar depois (TTL 2h)
  if (identifier) {
    try {
      await kvSet(`cart:${identifier}`, {
        cart,
        total: total.toFixed(2),
        buyer: { name: buyer.name, email: buyer.email }
      }, 7200);
      console.log(`[checkout] Carrinho salvo no KV: cart:${identifier}`);
    } catch (err) {
      console.error('[checkout] Falha ao salvar carrinho no KV:', err.message);
      // não bloqueia o fluxo — apenas loga
    }
  }

  return res.status(200).json({
    pix_code,
    identifier,
    total: total.toFixed(2),
  });
}
