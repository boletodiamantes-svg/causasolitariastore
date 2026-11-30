// api/webhook-test.js
// Rota de diagnóstico — simula um pedido completo com Redis + email real
const crypto = require('crypto');

function getKvConfig() {
  const url   = process.env.KV_REST_API_URL   || process.env.STORAGE_REST_API_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.STORAGE_REST_API_TOKEN;
  if (!url || !token) throw new Error('Redis não configurado');
  return { url: url.replace(/\/$/, ''), token };
}

async function kvSet(key, value, exSeconds) {
  const { url, token } = getKvConfig();
  const body = JSON.stringify([
    ['SET', key, JSON.stringify(value), 'EX', String(exSeconds)]
  ]);
  const resp = await fetch(`${url}/pipeline`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${token}`, 'Content-Type': 'application/json' },
    body
  });
  if (!resp.ok) throw new Error(`KV SET ${resp.status}: ${await resp.text()}`);
  return await resp.json();
}

async function kvGet(key) {
  const { url, token } = getKvConfig();
  const resp = await fetch(`${url}/get/${encodeURIComponent(key)}`, {
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!resp.ok) throw new Error(`KV GET ${resp.status}: ${await resp.text()}`);
  const data = await resp.json();
  if (data.result === null) return null;
  try { return JSON.parse(data.result); } catch { return data.result; }
}

const PREFIXES = ['RR', 'LC', 'PQ', 'SB', 'LD'];
function gerarCodigoRastreio(seed) {
  const hash = crypto.createHash('sha256').update(seed).digest('hex');
  const prefix = PREFIXES[parseInt(hash.slice(0, 2), 16) % PREFIXES.length];
  const digits = BigInt('0x' + hash.slice(2, 14)).toString().slice(-9).padStart(9, '0');
  return `${prefix}${digits}BR`;
}

function escHtml(str) {
  return String(str)
    .replace(/&/g, '&amp;').replace(/</g, '&lt;')
    .replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

module.exports = async function handler(req, res) {
  res.setHeader('Content-Type', 'application/json');

  // Proteção: exige token secreto para evitar abuso externo
  const TOKEN = process.env.WEBHOOK_TEST_TOKEN;
  const authHeader = req.headers['x-test-token'] || req.query.token || '';
  if (!TOKEN || authHeader !== TOKEN) {
    return res.status(401).json({ error: 'Não autorizado' });
  }

  const results = { redis: null, email: null, codigo: null, rastreioUrl: null, errors: [] };

  const fakeId = 'SIMTEST-' + Date.now();
  const codigo = gerarCodigoRastreio(fakeId);
  results.codigo = codigo;

  const storeUrl = process.env.STORE_URL || 'https://causasolidariastore.vercel.app';
  results.rastreioUrl = `${storeUrl}/rastreio.html?cod=${codigo}`;

  const pedido = {
    codigo,
    nome: 'Cliente Teste',
    email: 'boletodiamantes@gmail.com',
    produtos: [
      { name: 'Camiseta Causa Solidária', amount: 59.90 },
      { name: 'Ecobag Verde', amount: 29.90 }
    ],
    total: 89.80,
    postadoEm: new Date().toISOString(),
    pagamentoId: fakeId,
    criadoEm: new Date().toISOString()
  };

  // Redis
  try {
    await kvSet(`pedido:${codigo}`, pedido, 300);
    const lido = await kvGet(`pedido:${codigo}`);
    results.redis = lido && lido.codigo === codigo ? 'OK' : 'ERRO: leitura diverge';
  } catch (err) {
    results.redis = 'ERRO: ' + err.message;
    results.errors.push('redis: ' + err.message);
  }

  // Email
  const RESEND_API_KEY = process.env.RESEND_API_KEY;
  if (!RESEND_API_KEY) {
    results.email = 'ERRO: RESEND_API_KEY não definida';
    results.errors.push('email: chave ausente');
  } else {
    try {
      const produtosHtml = pedido.produtos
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
        <tr>
          <td style="background:#1a6b1f;padding:28px 32px;text-align:center;">
            <h1 style="margin:0;color:#fff;font-size:22px;font-weight:700;">&#x2705; Pedido Confirmado!</h1>
            <p style="margin:8px 0 0;color:#a8d5a2;font-size:14px;">Obrigado por comprar na <strong>Causa Solid&#xe1;ria</strong></p>
          </td>
        </tr>
        <tr>
          <td style="padding:32px;">
            <p style="margin:0 0 16px;color:#333;font-size:15px;">Ol&#xe1;, <strong>Cliente Teste</strong>! &#x1f44b;</p>
            <p style="margin:0 0 24px;color:#555;font-size:14px;line-height:1.6;">
              Seu pagamento foi aprovado e seu pedido j&#xe1; est&#xe1; sendo preparado.
              Use o c&#xf3;digo abaixo para acompanhar a entrega.
            </p>
            <div style="background:#f0f9f0;border:2px solid #1a6b1f;border-radius:10px;padding:20px;text-align:center;margin:0 0 24px;">
              <p style="margin:0 0 8px;color:#1a6b1f;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;">C&#xf3;digo de Rastreio</p>
              <p style="margin:0 0 12px;color:#1a6b1f;font-size:28px;font-weight:700;letter-spacing:.15em;font-family:monospace;">${escHtml(codigo)}</p>
              <a href="${escHtml(results.rastreioUrl)}" style="display:inline-block;background:#1a6b1f;color:#fff;text-decoration:none;padding:10px 24px;border-radius:6px;font-size:14px;font-weight:700;">
                &#x1f69b; Rastrear meu pedido
              </a>
            </div>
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
                    Total: R$ ${Number(pedido.total).toFixed(2)}
                  </p>
                </td>
              </tr>
            </table>
            <p style="margin:0;color:#999;font-size:12px;text-align:center;line-height:1.6;">
              D&#xfa;vidas? Responda este email.<br>
              <strong>Causa Solid&#xe1;ria</strong> &#x2014; Moda com prop&#xf3;sito &#x1f331;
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
        headers: { Authorization: `Bearer ${RESEND_API_KEY}`, 'Content-Type': 'application/json' },
        body: JSON.stringify({
          from: 'Causa Solidária <onboarding@resend.dev>',
          to: ['boletodiamantes@gmail.com'],
          subject: `✅ [TESTE] Pedido confirmado — rastreie agora: ${codigo}`,
          html
        })
      });
      const body = await resp.json();
      results.email = resp.ok ? 'OK — id: ' + body.id : `ERRO ${resp.status}: ${JSON.stringify(body)}`;
      if (!resp.ok) results.errors.push('email: ' + JSON.stringify(body));
    } catch (err) {
      results.email = 'ERRO: ' + err.message;
      results.errors.push('email: ' + err.message);
    }
  }

  const status = results.errors.length === 0 ? 200 : 500;
  return res.status(status).json(results);
};
