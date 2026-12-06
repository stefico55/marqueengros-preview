/* Marque en Gros : contrôle d'un numéro de TVA intracommunautaire sur VIES (Commission européenne).
   POST /api/vies   corps = { "vat": "ESB12345678" }   (ou GET /api/vies?vat=... pour une vérification manuelle)
   Réponse : { status: "valide" | "invalide" | "indisponible", name?: string }
   « indisponible » = VIES ou l'État membre ne répond pas : ce n'est pas un numéro faux, le commercial vérifie à la main. */
const EU = ['AT', 'BE', 'BG', 'CY', 'CZ', 'DE', 'DK', 'EE', 'EL', 'ES', 'FI', 'FR', 'HR', 'HU', 'IE', 'IT', 'LT', 'LU', 'LV', 'MT', 'NL', 'PL', 'PT', 'RO', 'SE', 'SI', 'SK', 'XI'];

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  if (req.method !== 'POST' && req.method !== 'GET') { res.statusCode = 405; return res.end(JSON.stringify({ status: 'indisponible' })); }
  /* Le site appelle en POST (le numéro ne passe pas dans l'adresse) ; GET ?vat= sert aux vérifications manuelles. */
  let body = req.method === 'GET' ? (req.query || {}) : req.body;
  if (typeof body === 'string') { try { body = JSON.parse(body); } catch (e) { body = {}; } }
  const vat = String((body && body.vat) || '').replace(/[\s.\-]/g, '').toUpperCase();
  const cc = vat.slice(0, 2), num = vat.slice(2);
  if (!EU.includes(cc) || !/^[0-9A-Z+*]{2,12}$/.test(num)) return res.end(JSON.stringify({ status: 'invalide' }));
  const ctl = new AbortController(), tm = setTimeout(() => ctl.abort(), 6000);
  try {
    const r = await fetch('https://ec.europa.eu/taxation_customs/vies/rest-api/ms/' + cc + '/vat/' + encodeURIComponent(num), { headers: { Accept: 'application/json' }, signal: ctl.signal });
    const j = await r.json();
    const err = String((j && j.userError) || '').toUpperCase();
    if (j && (j.isValid === true || j.valid === true)) {
      const name = j.name && j.name !== '---' ? String(j.name).slice(0, 120) : '';
      return res.end(JSON.stringify({ status: 'valide', name }));
    }
    /* VALID / INVALID sont les deux seules réponses fermes ; tout le reste (MS_UNAVAILABLE, TIMEOUT, MS_MAX_CONCURRENT_REQ...) est une panne. */
    if (err === 'INVALID' || err === 'INVALID_INPUT') return res.end(JSON.stringify({ status: 'invalide' }));
    return res.end(JSON.stringify({ status: 'indisponible' }));
  } catch (e) {
    return res.end(JSON.stringify({ status: 'indisponible' }));
  } finally {
    clearTimeout(tm);
  }
};
