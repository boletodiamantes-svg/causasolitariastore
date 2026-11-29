// api/pedidos.js
// Retorna o objeto PEDIDOS_REAIS armazenado no KV da Vercel.
// O rastreio.html faz GET /api/pedidos?cod=XX000000000BR
// e recebe { found: true, pedido: {...} } ou { found: false }

const { kv } = require('@vercel/kv');

module.exports = async function handler(req, res) {
  // CORS — permite que o rastreio.html hospedado no mesmo domínio (ou localmente) acesse
  res.setHeader('Access-Control-Allow-Origin', '*');
  res.setHeader('Access-Control-Allow-Methods', 'GET, OPTIONS');
  res.setHeader('Cache-Control', 'no-store');

  if (req.method === 'OPTIONS') {
    return res.status(200).end();
  }

  if (req.method !== 'GET') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const cod = (req.query.cod || '').trim().toUpperCase();

  // Formato: 2 letras + 9 dígitos + BR
  if (!/^[A-Z]{2}\d{9}BR$/.test(cod)) {
    return res.status(400).json({ found: false, error: 'Código inválido' });
  }

  try {
    const pedido = await kv.get(`pedido:${cod}`);
    if (!pedido) {
      return res.status(200).json({ found: false });
    }
    return res.status(200).json({ found: true, pedido });
  } catch (err) {
    console.error('[pedidos] KV error:', err);
    return res.status(500).json({ found: false, error: 'Erro interno' });
  }
};
