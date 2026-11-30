// api/webhook-test.js
// Rota de diagnóstico — simula um pagamento completo sem verificar assinatura.
// REMOVER antes de ir para produção real, ou proteger com senha.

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

module.exports = async function handler(req, res) {
  res.setHeader('Content-Type', 'application/json');

  const results = { redis: null, email: null, codigo: null, rastreioUrl: null, errors: [] };

  // Payload simulado
  const fakeId = 'TEST-' + Date.now();
  const codigo = gerarCodigoRastreio(fakeId);
  results.codigo = codigo;

  const pedido = {
    codigo,
    nome: 'Cliente Teste',
    email: 'teste@causasolidaria.vercel.app',
    produtos: [{ name: 'Produto Teste', amount: 1.00 }],
    total: 1.00,
    postadoEm: new Date().toISOString(),
    pagamentoId: fakeId,
    criadoEm: new Date().toISOString()
  };

  // Testa Redis
  try {
    await kvSet(`pedido:${codigo}`, pedido, 300); // TTL 5 min
    const lido = await kvGet(`pedido:${codigo}`);
    results.redis = lido && lido.codigo === codigo ? 'OK' : 'ERRO: leitura diverge';
  } catch (err) {
    results.redis = 'ERRO: ' + err.message;
    results.errors.push('redis: ' + err.message);
  }

  // Testa Resend
  const RESEND_API_KEY = process.env.RESEND_API_KEY;
  if (!RESEND_API_KEY) {
    results.email = 'ERRO: RESEND_API_KEY não definida';
    results.errors.push('email: chave ausente');
  } else {
    try {
      const storeUrl = process.env.STORE_URL || 'https://causasolidariastore.vercel.app';
      results.rastreioUrl = `${storeUrl}/rastreio.html?cod=${codigo}`;

      const resp = await fetch('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${RESEND_API_KEY}`,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          from: 'Causa Solidária <onboarding@resend.dev>',
          to: ['delivered@resend.dev'], // endereço de teste do Resend — não entrega de verdade
          subject: `[TESTE] Código de rastreio: ${codigo}`,
          html: `<p>Teste de integração. Código: <strong>${codigo}</strong>. <a href="${results.rastreioUrl}">Rastrear</a></p>`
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
