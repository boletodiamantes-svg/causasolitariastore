// api/tokenize-card.js — proxy de tokenização de cartão
// Chave pública pode ficar aqui; nenhuma chave secreta é usada neste endpoint.

const SYNCPAY_TOKENS_API = 'https://api.syncpayments.com.br/api/public/v1/card-tokens';
const SYNCPAY_PUBLIC_KEY = process.env.SYNCPAY_PUBLIC_KEY || 'pk_live_J0s8O58bovb9TV9s8fgQCSWn5Ih58kfQ';

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const { number, holder_name, expiry_month, expiry_year, cvv } = req.body?.card || {};

  if (!number || !holder_name || !expiry_month || !expiry_year || !cvv) {
    return res.status(400).json({ error: 'Dados do cartão incompletos.' });
  }

  let syncRes;
  try {
    syncRes = await fetch(SYNCPAY_TOKENS_API, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-Public-Key': SYNCPAY_PUBLIC_KEY,
        'Origin': 'https://causasolidariastore.vercel.app',
        'Referer': 'https://causasolidariastore.vercel.app/',
      },
      body: JSON.stringify({
        card: { number, holder_name, expiry_month, expiry_year, cvv },
      }),
    });
  } catch (e) {
    console.error('tokenize-card fetch error:', e.message);
    return res.status(502).json({ error: 'Erro de comunicação com gateway.' });
  }

  const body = await syncRes.json().catch(() => ({}));

  if (!syncRes.ok) {
    console.error('tokenize-card error', syncRes.status, JSON.stringify(body));
    return res.status(syncRes.status >= 500 ? 502 : 400).json({
      error: body?.message || body?.error || `Erro ao tokenizar (${syncRes.status})`,
    });
  }

  const token = body?.data?.token;
  if (!token) {
    return res.status(502).json({ error: 'Token não retornado pela SyncPay.' });
  }

  return res.status(200).json({ token });
}
