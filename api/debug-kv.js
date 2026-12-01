// api/debug-kv.js  — endpoint de diagnóstico, remova em produção
// GET /api/debug-kv?key=pix:XXXXX  ou  ?key=pedido:RRNNNNNNNBR
// Só funciona se DEBUG_TOKEN env var bater com o ?token= da query

function getKvConfig() {
  const url   = process.env.KV_REST_API_URL   || process.env.STORAGE_REST_API_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.STORAGE_REST_API_TOKEN;
  if (!url || !token) throw new Error('KV não configurado');
  return { url: url.replace(/\/$/, ''), token };
}

async function kvGet(key) {
  const { url, token } = getKvConfig();
  const resp = await fetch(`${url}/get/${encodeURIComponent(key)}`, {
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!resp.ok) return { error: `KV ${resp.status}` };
  return await resp.json();
}

export default async function handler(req, res) {
  const { key, token } = req.query;
  const debugToken = process.env.DEBUG_TOKEN;
  if (!debugToken || token !== debugToken) {
    return res.status(403).json({ error: 'forbidden' });
  }
  if (!key) return res.status(400).json({ error: 'key required' });
  const result = await kvGet(key);
  return res.status(200).json({ key, result });
}
