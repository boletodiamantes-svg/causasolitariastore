// api/webhook.js
// Recebe o webhook da SyncPay quando um pagamento é confirmado.
// Fluxo: pagamento completed → gera código de rastreio → salva no KV (Upstash REST) → envia email via Resend

const crypto = require('crypto');

// ─── Cliente Upstash Redis via REST ─────────────────────────────────────────
// Funciona com qualquer prefixo de variável que o Vercel Storage criar.
// Ordem de busca: KV_REST_API_* → STORAGE_REST_API_* → KV_URL parsing
function getKvConfig() {
  const url   = process.env.KV_REST_API_URL   || process.env.STORAGE_REST_API_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.STORAGE_REST_API_TOKEN;
  if (!url || !token) {
    throw new Error(
      'Redis não configurado. Esperado KV_REST_API_URL + KV_REST_API_TOKEN ' +
      '(ou STORAGE_REST_API_URL + STORAGE_REST_API_TOKEN) nas env vars do Vercel.'
    );
  }
  return { url: url.replace(/\/$/, ''), token };
}

async function kvGet(key) {
  const { url, token } = getKvConfig();
  const resp = await fetch(`${url}/get/${encodeURIComponent(key)}`, {
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!resp.ok) throw new Error(`KV GET ${resp.status}: ${await resp.text()}`);
  const data = await resp.json();
  // Upstash REST: { result: "json-string" | null }
  if (data.result === null) return null;
  try { return JSON.parse(data.result); } catch { return data.result; }
}

async function kvSet(key, value, exSeconds) {
  const { url, token } = getKvConfig();
  // Upstash REST aceita comandos como path: /set/<key>/<value>?EX=<ttl>
  // Para valor JSON complexo, usamos o endpoint de pipeline
  const body = JSON.stringify([
    ['SET', key, JSON.stringify(value), 'EX', String(exSeconds)]
  ]);
  const resp = await fetch(`${url}/pipeline`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body
  });
  if (!resp.ok) throw new Error(`KV SET ${resp.status}: ${await resp.text()}`);
}

// ─── Geração do código de rastreio ──────────────────────────────────────────
// Formato Correios simulado: XX000000000BR (2 letras + 9 dígitos + BR)
// Determinístico: mesmo pagamentoId → mesmo código (safe em retries)
const PREFIXES = ['RR', 'LC', 'PQ', 'SB', 'LD'];

function gerarCodigoRastreio(seed) {
  const hash = crypto.createHash('sha256').update(seed).digest('hex');
  const prefix = PREFIXES[parseInt(hash.slice(0, 2), 16) % PREFIXES.length];
  const digits = BigInt('0x' + hash.slice(2, 14))
    .toString()
    .slice(-9)
    .padStart(9, '0');
  return `${prefix}${digits}BR`;
}

// ─── Email via Resend ────────────────────────────────────────────────────────
async function enviarEmailRastreio({ nome, email, codigo, produtos, total, rastreioUrl }) {
  const RESEND_API_KEY = process.env.RESEND_API_KEY;
  if (!RESEND_API_KEY) throw new Error('RESEND_API_KEY não configurada');

  const produtosHtml = (produtos || [])
    .map(p => {
      const nome = p.name || p.nome || p.title || 'Produto';
      const preco = p.amount || p.price || p.valor || 0;
      const qty = p.qty || p.quantity || p.quantidade || 1;
      const qtyStr = qty > 1 ? `${qty}x ` : '';
      return `<li style="margin:4px 0;">${escHtml(qtyStr + nome)} &mdash; R$ ${Number(preco).toFixed(2)}</li>`;
    })
    .join('');

  const html = `
<!DOCTYPE html>
<html lang="pt-BR">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="margin:0;padding:0;background:#f4f4f4;font-family:Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f4f4;padding:32px 0;">
    <tr><td align="center">
      <table width="560" cellpadding="0" cellspacing="0" style="background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 2px 16px rgba(0,0,0,.08);">

        <tr>
          <td style="background:#1a6b1f;padding:28px 32px;text-align:center;">
            <h1 style="margin:0;color:#fff;font-size:22px;font-weight:700;">&#x2705; Pedido Confirmado!</h1>
            <p style="margin:8px 0 0;color:#a8d5a2;font-size:14px;">Obrigado por comprar na <strong>Causa Solid&#xe1;ria</strong></p>
          </td>
        </tr>

        <tr>
          <td style="padding:32px;">
            <p style="margin:0 0 16px;color:#333;font-size:15px;">Ol&#xe1;, <strong>${escHtml(nome)}</strong>! &#x1f44b;</p>
            <p style="margin:0 0 24px;color:#555;font-size:14px;line-height:1.6;">
              Seu pagamento foi aprovado e seu pedido j&#xe1; est&#xe1; sendo preparado com carinho.
              Abaixo est&#xe1; o seu c&#xf3;digo de rastreio e as instru&#xe7;&#xf5;es para acompanhar a entrega.
            </p>

            <!-- Bloco principal do código -->
            <div style="background:#f0f9f0;border:2px solid #1a6b1f;border-radius:10px;padding:24px;text-align:center;margin:0 0 24px;">
              <p style="margin:0 0 6px;color:#1a6b1f;font-size:11px;font-weight:700;letter-spacing:.10em;text-transform:uppercase;">Seu C&#xf3;digo de Rastreio</p>
              <p style="margin:0 0 18px;color:#1a6b1f;font-size:30px;font-weight:700;letter-spacing:.18em;font-family:'Courier New',Courier,monospace;">${escHtml(codigo)}</p>
              <a href="${escHtml(rastreioUrl)}"
                 style="display:inline-block;background:#1a6b1f;color:#fff;text-decoration:none;padding:13px 32px;border-radius:8px;font-size:15px;font-weight:700;letter-spacing:.02em;">
                &#x1f69b; Rastrear meu pedido agora
              </a>
            </div>

            <!-- Instruções passo a passo -->
            <table width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #e8e8e8;border-radius:8px;overflow:hidden;margin:0 0 24px;">
              <tr>
                <td style="background:#f8f8f8;padding:12px 16px;font-size:12px;font-weight:700;color:#666;text-transform:uppercase;letter-spacing:.06em;">
                  &#x1f4cd; Como rastrear seu pedido
                </td>
              </tr>
              <tr>
                <td style="padding:16px;">
                  <table cellpadding="0" cellspacing="0" style="width:100%;">
                    <tr>
                      <td style="vertical-align:top;padding:0 0 12px;">
                        <span style="display:inline-block;background:#1a6b1f;color:#fff;border-radius:50%;width:22px;height:22px;text-align:center;font-size:12px;font-weight:700;line-height:22px;margin-right:8px;">1</span>
                        <span style="font-size:14px;color:#333;">Clique no bot&#xe3;o <strong>"Rastrear meu pedido agora"</strong> acima</span>
                      </td>
                    </tr>
                    <tr>
                      <td style="vertical-align:top;padding:0 0 12px;">
                        <span style="display:inline-block;background:#1a6b1f;color:#fff;border-radius:50%;width:22px;height:22px;text-align:center;font-size:12px;font-weight:700;line-height:22px;margin-right:8px;">2</span>
                        <span style="font-size:14px;color:#333;">O c&#xf3;digo j&#xe1; vir&#xe1; preenchido automaticamente</span>
                      </td>
                    </tr>
                    <tr>
                      <td style="vertical-align:top;">
                        <span style="display:inline-block;background:#1a6b1f;color:#fff;border-radius:50%;width:22px;height:22px;text-align:center;font-size:12px;font-weight:700;line-height:22px;margin-right:8px;">3</span>
                        <span style="font-size:14px;color:#333;">Ou acesse <a href="${escHtml(rastreioUrl.split('?')[0])}" style="color:#1a6b1f;font-weight:700;">${escHtml(rastreioUrl.split('?')[0].replace('https://', ''))}</a> e cole o c&#xf3;digo manualmente</span>
                      </td>
                    </tr>
                  </table>
                  <p style="margin:14px 0 0;font-size:12px;color:#999;">&#x26a0;&#xfe0f; O rastreio pode levar at&#xe9; 3 dias &#xfa;teis para aparecer ap&#xf3;s a postagem.</p>
                </td>
              </tr>
            </table>

            <!-- Resumo do pedido -->
            <table width="100%" cellpadding="0" cellspacing="0" style="border:1px solid #e8e8e8;border-radius:8px;overflow:hidden;margin:0 0 24px;">
              <tr>
                <td style="background:#f8f8f8;padding:12px 16px;font-size:12px;font-weight:700;color:#666;text-transform:uppercase;letter-spacing:.06em;">
                  Resumo do Pedido
                </td>
              </tr>
              <tr>
                <td style="padding:16px;">
                  <ul style="margin:0 0 12px;padding-left:20px;color:#444;font-size:14px;">
                    ${produtosHtml}
                  </ul>
                  <p style="margin:0;font-size:15px;font-weight:700;color:#1a6b1f;text-align:right;">
                    Total: R$ ${Number(total).toFixed(2)}
                  </p>
                </td>
              </tr>
            </table>

            <p style="margin:0;color:#999;font-size:12px;text-align:center;line-height:1.8;">
              N&#xe3;o encontrou o email? Verifique a caixa de <strong>spam</strong> e a <strong>lixeira</strong>.<br>
              D&#xfa;vidas? Responda este email que retornamos em breve.<br><br>
              <strong>Causa Solid&#xe1;ria</strong> &mdash; Moda com prop&#xf3;sito &#x1f331;
            </p>
          </td>
        </tr>

      </table>
    </td></tr>
  </table>
</body>
</html>`;

  // Tenta enviar com até 2 tentativas (retry automático em caso de erro transitório)
  for (let tentativa = 1; tentativa <= 2; tentativa++) {
    const resp = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${RESEND_API_KEY}`,
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        from: process.env.RESEND_FROM || 'Causa Solidária <onboarding@resend.dev>',
        to: [email],
        subject: `✅ Pedido confirmado — seu código de rastreio: ${codigo}`,
        html
      })
    });

    if (resp.ok) {
      const data = await resp.json();
      console.log(`[email] Enviado com sucesso (tentativa ${tentativa}) para ${email} — id: ${data.id}`);
      return data;
    }

    const body = await resp.text();
    console.error(`[email] Tentativa ${tentativa} falhou — Resend ${resp.status}: ${body}`);

    if (tentativa < 2) {
      // Aguarda 2s antes de tentar novamente
      await new Promise(r => setTimeout(r, 2000));
    } else {
      throw new Error(`Resend ${resp.status}: ${body}`);
    }
  }
}

function escHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

// ─── Verificação de assinatura SyncPay ──────────────────────────────────────
function verificarAssinatura(rawBody, signature) {
  const secret = process.env.SYNCPAY_SECRET_KEY;
  if (!secret) {
    console.error('[webhook] SYNCPAY_SECRET_KEY não definida — rejeitando por segurança');
    return false;
  }
  if (!signature) {
    console.warn('[webhook] Header de assinatura ausente');
    return false;
  }
  const expected = crypto
    .createHmac('sha256', secret)
    .update(rawBody)
    .digest('hex');
  try {
    return crypto.timingSafeEqual(Buffer.from(expected), Buffer.from(signature));
  } catch {
    return false;
  }
}

// ─── Handler principal ───────────────────────────────────────────────────────
module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  let rawBody = '';
  await new Promise((resolve, reject) => {
    req.on('data', chunk => { rawBody += chunk; });
    req.on('end', resolve);
    req.on('error', reject);
  });

  let payload;
  try {
    payload = JSON.parse(rawBody);
  } catch {
    return res.status(400).json({ error: 'JSON inválido' });
  }

  // Log completo do payload para diagnóstico (remover após confirmar funcionamento)
  const payloadStr = JSON.stringify(payload);
  console.log('[webhook] PAYLOAD KEYS:', Object.keys(payload).join(', '));
  console.log('[webhook] PAYLOAD PARTE1:', payloadStr.slice(0, 500));
  if (payloadStr.length > 500) console.log('[webhook] PAYLOAD PARTE2:', payloadStr.slice(500, 1000));
  console.log('[webhook] status field:', payload.status);
  console.log('[webhook] event field:', payload.event);
  console.log('[webhook] payment_status field:', payload.payment_status);
  console.log('[webhook] type field:', payload.type);

  // Payload de teste do SyncPay — retorna 200 sem processar
  if (payload.test === true || payload.message === 'This is a test webhook payload.') {
    console.log('[webhook] Payload de teste recebido — OK');
    return res.status(200).json({ ok: true, action: 'test_received' });
  }

  const signature = req.headers['x-syncpay-signature'] || req.headers['x-webhook-signature'] || '';
  console.log('[webhook] headers recebidos:', JSON.stringify(Object.keys(req.headers)));
  console.log('[webhook] signature header:', signature ? signature.slice(0,20)+'...' : '(vazio)');

  // SYNCPAY_SKIP_SIG=1 → desabilita verificação (usar só até confirmar o secret correto)
  const skipSig = process.env.SYNCPAY_SKIP_SIG === '1';
  if (!skipSig && !verificarAssinatura(rawBody, signature)) {
    console.error('[webhook] Assinatura inválida — SYNCPAY_SECRET_KEY configurada:', !!process.env.SYNCPAY_SECRET_KEY);
    return res.status(401).json({ error: 'Unauthorized' });
  }
  if (skipSig) console.warn('[webhook] AVISO: verificação de assinatura desabilitada (SYNCPAY_SKIP_SIG=1)');

  // SyncPay envolve tudo em payload.data
  const data = payload.data || payload;

  const PAID_STATUSES = ['PAID_OUT', 'completed', 'paid', 'approved', 'confirmed'];
  if (!PAID_STATUSES.includes(data.status)) {
    console.log(`[webhook] Ignorado: status=${data.status} (esperado: ${PAID_STATUSES.join('/')})`);
    return res.status(200).json({ ok: true, action: 'ignored', status: data.status });
  }
  console.log(`[webhook] Processando pagamento confirmado: status=${data.status}`);

  // SyncPay usa client_name / client_email (não client.name / client.email)
  const clientEmail = data.client_email || data.client?.email;
  const clientName  = data.client_name  || data.client?.name || 'Cliente';
  const pagamentoId = data.idtransaction || data.id;
  const finalAmount = data.amount || data.final_amount;
  const createdAt   = data.data_registro || data.created_at;
  let products    = data.products || [];
  console.log('[webhook] products:', JSON.stringify(products).slice(0, 400));

  // Se SyncPay não mandou produtos, busca o carrinho salvo no checkout
  if (products.length === 0 && pagamentoId) {
    try {
      const cartData = await kvGet(`cart:${pagamentoId}`);
      if (cartData && cartData.cart) {
        // Normaliza o carrinho do frontend para o formato de produtos
        products = cartData.cart.map(item => ({
          name:   item.name || item.title || 'Produto',
          amount: item.price ? parseFloat(String(item.price).replace(/[^\d,]/g,'').replace(',','.')) : 0,
          qty:    item.qty || 1
        }));
        console.log(`[webhook] Produtos recuperados do KV cart:${pagamentoId}:`, products.length);
      }
    } catch (err) {
      console.error('[webhook] Falha ao buscar carrinho do KV:', err.message);
    }
  }

  if (!clientEmail) {
    console.error('[webhook] Payload sem client_email');
    return res.status(400).json({ error: 'Dados do cliente ausentes' });
  }

  const codigo = gerarCodigoRastreio(pagamentoId);

  // Idempotência: já processado?
  const jaExiste = await kvGet(`pedido:${codigo}`);
  if (jaExiste) {
    console.log(`[webhook] Já processado: ${codigo}`);
    return res.status(200).json({ ok: true, action: 'already_processed', codigo });
  }

  const postadoEm = createdAt
    ? new Date(createdAt.replace(' ', 'T') + (createdAt.includes('T') ? '' : ':00')).toISOString()
    : new Date().toISOString();

  const pedido = {
    codigo,
    nome: clientName,
    email: clientEmail,
    produtos: products,
    total: finalAmount,
    postadoEm,
    pagamentoId,
    criadoEm: new Date().toISOString()
  };

  // Salva no KV: TTL 90 dias
  await kvSet(`pedido:${codigo}`, pedido, 7776000);
  // Chave auxiliar para polling do frontend: pix:<pagamentoId> → 1
  await kvSet(`pix:${pagamentoId}`, '1', 7776000);

  const storeUrl = process.env.STORE_URL || 'https://causasolidariastore.vercel.app';
  const rastreioUrl = `${storeUrl}/rastreio.html?cod=${codigo}`;

  try {
    await enviarEmailRastreio({
      nome: clientName,
      email: clientEmail,
      codigo,
      produtos: products,
      total: finalAmount,
      rastreioUrl
    });
    console.log(`[webhook] Email enviado para ${clientEmail} — código ${codigo}`);
  } catch (err) {
    // Email falhou mas pedido já salvo — não retorna erro (evita retry duplicado da SyncPay)
    console.error('[webhook] Erro ao enviar email:', err.message);
  }

  console.log(`[webhook] Pedido processado: ${codigo} — ${clientName} <${clientEmail}>`);
  return res.status(200).json({ ok: true, action: 'processed', codigo });
};
