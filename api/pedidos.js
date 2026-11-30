// api/pedidos.js
// GET /api/pedidos?cod=XX000000000BR
// Retorna { found: true, pedido: {...} } ou { found: false }
// Usado pelo rastreio.html para consultar o status do pedido no Upstash Redis.

function getKvConfig() {
  const url   = process.env.KV_REST_API_URL   || process.env.STORAGE_REST_API_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.STORAGE_REST_API_TOKEN;
  if (!url || !token) {
    throw new Error(
      'Redis não configurado. Esperado KV_REST_API_URL + KV_REST_API_TOKEN ' +
      '(ou STORAGE_REST_API_URL + STORAGE_REST_API_TOKEN).'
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
  if (data.result === null) return null;
  try { return JSON.parse(data.result); } catch { return data.result; }
}

module.exports = async function handler(req, res) {
  const allowedOrigin = process.env.STORE_URL || 'https://causasolidariastore.vercel.app';
  res.setHeader('Access-Control-Allow-Origin', allowedOrigin);
  res.setHeader('Access-Control-Allow-Methods', 'GET, OPTIONS');
  res.setHeader('Cache-Control', 'no-store');

  if (req.method === 'OPTIONS') return res.status(200).end();
  if (req.method !== 'GET') return res.status(405).json({ error: 'Method not allowed' });

  const cod = (req.query.cod || '').trim().toUpperCase();

  if (!/^[A-Z]{2}\d{9}BR$/.test(cod)) {
    return res.status(400).json({ found: false, error: 'Código inválido' });
  }

  try {
    const pedido = await kvGet(`pedido:${cod}`);
    if (!pedido) return res.status(200).json({ found: false });
    return res.status(200).json({ found: true, pedido });
  } catch (err) {
    console.error('[pedidos] KV error:', err.message);
    return res.status(500).json({ found: false, error: 'Erro interno' });
  }
};
