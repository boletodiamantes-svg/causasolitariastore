// api/pix-status.js
// GET /api/pix-status?id=<syncpay_identifier>
// Retorna { paid: true } se o webhook já processou o pagamento (chave existe no KV).
// O frontend faz polling a cada 5 s após gerar o PIX.

function getKvConfig() {
  const url   = process.env.KV_REST_API_URL   || process.env.STORAGE_REST_API_URL;
  const token = process.env.KV_REST_API_TOKEN || process.env.STORAGE_REST_API_TOKEN;
  if (!url || !token) throw new Error('KV não configurado');
  return { url: url.replace(/\/$/, ''), token };
}

async function kvExists(key) {
  const { url, token } = getKvConfig();
  const resp = await fetch(`${url}/exists/${encodeURIComponent(key)}`, {
    headers: { Authorization: `Bearer ${token}` }
  });
  if (!resp.ok) throw new Error(`KV EXISTS ${resp.status}`);
  const data = await resp.json();
  // Upstash REST: { result: 1 } se existe, { result: 0 } se não existe
  return data.result === 1;
}

export default async function handler(req, res) {
  if (req.method !== 'GET') return res.status(405).json({ error: 'Method not allowed' });

  const { id } = req.query;
  if (!id || id.length < 4) return res.status(400).json({ error: 'id inválido' });

  try {
    // O webhook salva a chave como pedido:<codigo_rastreio>.
    // Precisamos saber se ALGUM pedido com esse pagamentoId já foi salvo.
    // O webhook usa gerarCodigoRastreio(pagamentoId) como chave — mas o frontend
    // só tem o identifier (pagamentoId). Usamos uma chave auxiliar gravada pelo webhook.
    const paid = await kvExists(`pix:${id}`);
    return res.status(200).json({ paid });
  } catch (e) {
    console.error('[pix-status]', e.message);
    return res.status(200).json({ paid: false }); // falha silenciosa — frontend tenta de novo
  }
}
