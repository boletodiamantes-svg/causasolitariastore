// api/webhook.js
// Recebe o webhook da SyncPay quando um pagamento é confirmado.
// Fluxo: pagamento completed → gera código de rastreio → salva no KV → envia email via Resend

const { kv } = require('@vercel/kv');
const crypto = require('crypto');

// ─── Geração do código de rastreio ─────────────────────────────────────────
// Formato Correios simulado: XX000000000BR (2 letras + 9 dígitos + BR)
// Prefixos: RR = PAC/SEDEX simulado, LC = carta com AR, PQ = PAC
const PREFIXES = ['RR', 'LC', 'PQ', 'SB', 'LD'];

function gerarCodigoRastreio(seed) {
  // Determinístico: mesmo pagamento → mesmo código (evita duplicatas em retry)
  const hash = crypto.createHash('sha256').update(seed).digest('hex');
  const prefix = PREFIXES[parseInt(hash.slice(0, 2), 16) % PREFIXES.length];
  // 9 dígitos numéricos a partir dos bytes 2-13 do hash
  const digits = BigInt('0x' + hash.slice(2, 14))
    .toString()
    .slice(-9)
    .padStart(9, '0');
  return `${prefix}${digits}BR`;
}

// ─── Email via Resend ───────────────────────────────────────────────────────
async function enviarEmailRastreio({ nome, email, codigo, produtos, total, rastreioUrl }) {
  const RESEND_API_KEY = process.env.RESEND_API_KEY;
  if (!RESEND_API_KEY) throw new Error('RESEND_API_KEY não configurada');

  const produtosHtml = produtos
    .map(p => `<li style="margin:4px 0;">${escHtml(p.name)} — R$ ${Number(p.amount).toFixed(2)}</li>`)
    .join('');

  const html = `
<!DOCTYPE html>
<html lang="pt-BR">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="margin:0;padding:0;background:#f4f4f4;font-family:Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background:#f4f4f4;padding:32px 0;">
    <tr><td align="center">
      <table width="560" cellpadding="0" cellspacing="0" style="background:#fff;border-radius:12px;overflow:hidden;box-shadow:0 2px 16px rgba(0,0,0,.08);">

        <!-- Header verde -->
        <tr>
          <td style="background:#1a6b1f;padding:28px 32px;text-align:center;">
            <h1 style="margin:0;color:#fff;font-size:22px;font-weight:700;">✅ Pedido Confirmado!</h1>
            <p style="margin:8px 0 0;color:#a8d5a2;font-size:14px;">Obrigado por comprar na <strong>Causa Solidária</strong></p>
          </td>
        </tr>

        <!-- Corpo -->
        <tr>
          <td style="padding:32px;">
            <p style="margin:0 0 16px;color:#333;font-size:15px;">Olá, <strong>${escHtml(nome)}</strong>! 👋</p>
            <p style="margin:0 0 24px;color:#555;font-size:14px;line-height:1.6;">
              Seu pagamento foi aprovado e seu pedido já está sendo preparado.
              Use o código abaixo para acompanhar a entrega em tempo real.
            </p>

            <!-- Código de rastreio destacado -->
            <div style="background:#f0f9f0;border:2px solid #1a6b1f;border-radius:10px;padding:20px;text-align:center;margin:0 0 24px;">
              <p style="margin:0 0 8px;color:#1a6b1f;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;">Código de Rastreio</p>
              <p style="margin:0 0 12px;color:#1a6b1f;font-size:28px;font-weight:700;letter-spacing:.15em;font-family:monospace;">${escHtml(codigo)}</p>
              <a href="${escHtml(rastreioUrl)}" style="display:inline-block;background:#1a6b1f;color:#fff;text-decoration:none;padding:10px 24px;border-radius:6px;font-size:14px;font-weight:700;">
                🚛 Rastrear meu pedido
              </a>
            </div>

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

            <!-- Como rastrear -->
            <div style="background:#fffbec;border-left:4px solid #f0a500;padding:14px 16px;border-radius:0 8px 8px 0;margin:0 0 24px;">
              <p style="margin:0;font-size:13px;color:#665500;line-height:1.6;">
                <strong>Como rastrear:</strong><br>
                1. Acesse o link acima ou vá em <a href="${escHtml(rastreioUrl)}" style="color:#1a6b1f;">${escHtml(rastreioUrl)}</a><br>
                2. Cole o código <strong>${escHtml(codigo)}</strong> no campo de rastreio<br>
                3. Clique em "Rastrear" e acompanhe o status da entrega
              </p>
            </div>

            <p style="margin:0;color:#999;font-size:12px;text-align:center;line-height:1.6;">
              Dúvidas? Responda este email.<br>
              <strong>Causa Solidária</strong> — Moda com propósito 🌱
            </p>
          </td>
        </tr>

      </table>
    </td></tr>
  </table>
</body>
</html>`;

  const resp = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${RESEND_API_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      from: 'Causa Solidária <onboarding@resend.dev>',
      to: [email],
      subject: `✅ Pedido confirmado — rastreie agora: ${codigo}`,
      html
    })
  });

  if (!resp.ok) {
    const body = await resp.text();
    throw new Error(`Resend ${resp.status}: ${body}`);
  }

  return await resp.json();
}

function escHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

// ─── Verificação de assinatura SyncPay ─────────────────────────────────────
// A SyncPay envia um header X-Syncpay-Signature com HMAC-SHA256 do body
// Se a secret key estiver configurada, verificamos; caso contrário, apenas logamos.
function verificarAssinatura(rawBody, signature) {
  const secret = process.env.SYNCPAY_SECRET_KEY;
  if (!secret) {
    console.warn('[webhook] SYNCPAY_SECRET_KEY não definida — assinatura não verificada');
    return true; // permissivo até configurar
  }
  if (!signature) {
    console.warn('[webhook] Header de assinatura ausente');
    return false;
  }
  const expected = crypto
    .createHmac('sha256', secret)
    .update(rawBody)
    .digest('hex');
  // Comparação segura contra timing attacks
  try {
    return crypto.timingSafeEqual(Buffer.from(expected), Buffer.from(signature));
  } catch {
    return false;
  }
}

// ─── Handler principal ──────────────────────────────────────────────────────
module.exports = async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  // Lê o body raw para verificar assinatura
  let rawBody = '';
  await new Promise((resolve, reject) => {
    req.on('data', chunk => { rawBody += chunk; });
    req.on('end', resolve);
    req.on('error', reject);
  });

  const signature = req.headers['x-syncpay-signature'] || req.headers['x-webhook-signature'] || '';

  if (!verificarAssinatura(rawBody, signature)) {
    console.error('[webhook] Assinatura inválida');
    return res.status(401).json({ error: 'Unauthorized' });
  }

  let payload;
  try {
    payload = JSON.parse(rawBody);
  } catch {
    return res.status(400).json({ error: 'JSON inválido' });
  }

  // Só processa pagamentos concluídos
  if (payload.status !== 'completed') {
    console.log(`[webhook] Ignorado: status=${payload.status}`);
    return res.status(200).json({ ok: true, action: 'ignored' });
  }

  const { id: pagamentoId, client, products, final_amount, created_at } = payload;

  if (!client?.email || !client?.name) {
    console.error('[webhook] Payload sem client.email ou client.name');
    return res.status(400).json({ error: 'Dados do cliente ausentes' });
  }

  // Gera o código de rastreio deterministicamente a partir do ID do pagamento
  const codigo = gerarCodigoRastreio(pagamentoId);

  // Verifica se já foi processado (idempotência em retries da SyncPay)
  const jaExiste = await kv.get(`pedido:${codigo}`);
  if (jaExiste) {
    console.log(`[webhook] Já processado: ${codigo}`);
    return res.status(200).json({ ok: true, action: 'already_processed', codigo });
  }

  // Monta o objeto de pedido para salvar no KV
  const postadoEm = created_at
    ? new Date(created_at.replace(' ', 'T') + (created_at.includes('T') ? '' : ':00')).toISOString()
    : new Date().toISOString();

  const pedido = {
    codigo,
    nome: client.name,
    email: client.email,
    produtos: products || [],
    total: final_amount,
    postadoEm,
    pagamentoId,
    criadoEm: new Date().toISOString()
  };

  // Salva no KV (TTL de 90 dias = 7.776.000 segundos)
  await kv.set(`pedido:${codigo}`, pedido, { ex: 7776000 });

  // Envia email
  const storeUrl = process.env.STORE_URL || 'https://causasolidaria.vercel.app';
  const rastreioUrl = `${storeUrl}/rastreio.html?cod=${codigo}`;

  try {
    await enviarEmailRastreio({
      nome: client.name,
      email: client.email,
      codigo,
      produtos: products || [],
      total: final_amount,
      rastreioUrl
    });
    console.log(`[webhook] Email enviado para ${client.email} — código ${codigo}`);
  } catch (err) {
    // Email falhou, mas o pedido já está salvo — não retorna erro para a SyncPay
    // (se retornarmos erro, ela vai retentar e gerar duplicata)
    console.error('[webhook] Erro ao enviar email:', err.message);
  }

  console.log(`[webhook] Pedido processado: ${codigo} — ${client.name} <${client.email}>`);
  return res.status(200).json({ ok: true, action: 'processed', codigo });
};
