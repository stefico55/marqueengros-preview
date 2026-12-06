/* Marque en Gros : génère le PDF du bon de commande (A4, plusieurs pages) à partir de la commande structurée.
   POST /api/bon-de-commande   en-tête x-meg-secret = MEG_PDF_SECRET   corps = payload JSON (messages.payload)
   Réponse : application/pdf */
const CSS = require('./_bon-css.js');
const INTL = require('../assets/meg-intl.js');

const ORIGIN = 'https://marqueengros.com';
const FRANCO = 5000;
const esc = (s) => String(s == null ? '' : s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const ESP = require('../assets/meg-es.js');
/* EN : textes anglais (aussi la base de l'espagnol) ; ES : chaque texte anglais est traduit par le dictionnaire du site. */
let EN = false, ES = false;
const t = (fr, en) => (ES ? ESP.t(en) : EN ? en : fr);
const eur = (n) => (ES ? Number(n).toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, '.') + ' €' : EN ? '€' + Number(n).toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',') : Number(n).toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €');
const fdate = (iso) => new Date(iso + 'T00:00:00').toLocaleDateString(ES ? 'es-ES' : EN ? 'en-GB' : 'fr-FR', { day: 'numeric', month: 'long', year: 'numeric' });
const cb = (on) => '<i class="cbx' + (on ? ' on' : '') + '"></i>';
const num = (v) => (typeof v === 'number' && isFinite(v) ? v : null);
const str = (v, n) => String(v == null ? '' : v).slice(0, n || 200);

function imgUrl(p) {
  p = str(p, 300);
  if (!p) return '';
  if (/^https:\/\//.test(p)) return p;
  if (p.startsWith('./')) return ORIGIN + '/' + p.slice(2);
  if (p.startsWith('/')) return ORIGIN + p;
  return '';
}

/* Nom du pays dans la langue du document (le pays est enregistré en français). */
function pays(v) { const k = INTL.find(str(v)); if (!str(v) || k.c === 'XX') return str(v); return ES ? ESP.t(k.en) : EN ? k.en : k.fr; }

function buildHtml(o) {
  ES = o.lang === 'es'; EN = ES || o.lang === 'en';
  const c = o.client || {};
  const lines = (Array.isArray(o.lines) ? o.lines : []).slice(0, 200);
  const test = !!o.test;
  const virement = o.pay !== 'cb';
  const ht = num(o.ht), tva = num(o.tva_amount), ttc = num(o.ttc);
  const missing = !!o.missing || ht == null;
  /* Régime de TVA : recalculé ici à partir du pays et du statut VIES transmis (anciennes commandes sans pays : TVA française). */
  const vat = INTL.regime(str(c.country), str(o.vies, 20), ES ? 'es' : EN ? 'en' : 'fr');
  const rows = lines.map((l) => {
    const total = num(l.total), unit = num(l.unit);
    const im = imgUrl(l.img);
    return '<tr><td>' + (im ? '<img src="' + esc(im) + '" alt="">' : '') + '</td><td><b>' + esc(str(l.name)) + '</b><div class="sm">' + esc(str(l.brand)) + (l.colour ? ' · ' + esc(str(l.colour)) : '') + '</div>' +
      (l.ship ? '<div class="sm late">' + t('Livraison à partir du ', 'Delivery from ') + esc(fdate(str(l.ship, 10))) + '</div>' : '') + '</td><td class="r">' + esc(num(l.n)) + '</td><td class="r">' + esc(num(l.pieces)) + '</td><td class="r">' + (unit == null ? '—' : eur(unit)) + '</td><td class="r"><b>' + (total == null ? 'sur demande' : eur(total)) + '</b></td></tr>';
  }).join('');
  const packs = num(o.packs) || 0, pieces = num(o.pieces) || 0;
  /* Seuil de franco selon le pays (5 000 € France, 10 000 € Europe, aucun ailleurs) ; anciennes commandes : France. */
  const seuil = INTL.franco(str(c.country));
  const franco = seuil != null && !missing && ht >= seuil;
  const seuilTxt = seuil == null ? '' : (ES ? (seuil / 1000) + '.000 €' : EN ? '€' + (seuil / 1000) + ',000' : (seuil / 1000) + ' 000 €');
  return '<!doctype html><html lang="' + (EN ? 'en' : 'fr') + '"><head><meta charset="utf-8"><title>' + esc(str(o.no)) + '</title>' +
    '<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;800;900&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">' +
    '<style>' + CSS + '</style></head><body class="doc"><div class="wrap"><div class="pw"><div class="paper" id="paper">' +
    (test ? '<div class="wm">TEST</div>' : '') +
    '<div class="p-band"><img src="' + ORIGIN + '/assets/logo-marque-en-gros-blanc.svg" alt="Marque en Gros"><span>' + t('Bon de commande', 'Purchase order') + '</span></div>' +
    '<div class="p-head"><div class="p-seller">13 rue Spontini · 75116 Paris<br>+33 7 68 58 21 14 · info@marqueengros.com<br>' + t('Vente réservée aux professionnels', 'Trade customers only') + '</div>' +
    '<div class="p-doc"><div class="p-kicker">' + t('N° de commande', 'Order no.') + '</div><div class="p-no">' + esc(str(o.no)) + '</div><div class="p-date">' + t('Émis le ', 'Issued on ') + esc(str(o.date)) + '</div></div></div><div class="p-rule"></div>' +
    '<div class="p-cards"><div class="p-card"><h3>' + t('Adresse de facturation', 'Billing address') + '</h3><p><b>' + esc(str(c.company)) + '</b><br>' + esc(str(c.baddress || c.address)) + '<br>' + esc(str(c.bzip || c.zip)) + ' ' + esc(str(c.bcity || c.city)) + (c.country ? ' · ' + esc(pays(c.country)) : '') + '</p></div>' +
    '<div class="p-card"><h3>' + t('Adresse de livraison', 'Delivery address') + '</h3><p><b>' + esc(str(c.company)) + '</b><br>' + esc(str(c.address)) + '<br>' + esc(str(c.zip)) + ' ' + esc(str(c.city)) + (c.country ? ' · ' + esc(pays(c.country)) : '') + '</p></div>' +
    '<div class="p-card w"><h3>' + t('Identification', 'Customer') + '</h3><p>' + esc(str(c.name)) + ' · ' + esc(INTL.labels(str(c.country), EN).id) + ' : ' + esc(str(c.siret)) + ' · ' + t('TVA', 'VAT') + ' : ' + esc(str(c.tva)) + '<br>' + (c.phone ? t('Tél. ', 'Tel. ') + esc(str(c.phone)) + ' · ' : '') + (c.mobile ? t('Mobile ', 'Mobile ') + esc(str(c.mobile)) + ' · ' : '') + esc(str(c.email)) + '</p></div></div>' +
    '<div class="p-sec">' + t('Détail de la commande', 'Order details') + '</div>' +
    '<table><thead><tr><th style="width:44px"></th><th>' + t('Désignation', 'Item') + '</th><th class="r">Packs</th><th class="r">' + t('Pièces', 'Pieces') + '</th><th class="r">' + t('PU HT', 'Unit excl. VAT') + '</th><th class="r">' + t('Total HT', 'Total excl. VAT') + '</th></tr></thead><tbody>' + rows + '</tbody></table>' +
    '<div class="p-foot"><div class="p-sum"><b>' + packs + ' pack' + (packs > 1 ? 's' : '') + '</b> · <b>' + pieces + t(' pièces', ' pieces') + '</b><br>' + t('Prix en euros, hors taxes, par pièce. Articles vendus par packs complets.', 'Prices in euros, excluding VAT, per piece. Items sold in full packs.') + '</div>' +
    '<div class="p-tot"><div><span>' + t('Total HT', 'Total excl. VAT') + '</span><span>' + (missing ? t('à confirmer', 'to be confirmed') : eur(ht)) + '</span></div><div><span>' + esc(vat.label) + '</span><span>' + (missing ? '—' : eur(tva != null ? tva : ht * vat.rate)) + '</span></div><div class="g"><span>' + t('Total TTC', 'Total incl. VAT') + '</span><span>' + (missing ? '—' : eur(ttc != null ? ttc : ht * (1 + vat.rate))) + '</span></div></div></div>' +
    '<div class="p-sign"><div>' + t('Bon pour accord · date, signature et cachet du client', 'Agreed · date, signature and stamp of the customer') + '</div><div>' + t('Réservé à Marque en Gros · validation de la commande', 'Reserved for Marque en Gros · order validation') + '</div></div>' +
    '<div class="p-line"><span><b>' + t('Règlement', 'Payment') + '</b> : ' + t('paiement comptant à la commande · ', 'cash payment on order · ') + cb(virement) + t(' virement bancaire', ' bank transfer') + ' &nbsp; ' + cb(!virement) + t(' carte bancaire (CB)', ' bank card') + '</span></div>' +
    '<div class="p-line"><span><b>' + t('Livraison', 'Delivery') + '</b> : ' + (o.late ? '<b class="late">' + esc(str(o.late, 400)) + '</b> · ' : '') + (franco ? t('<b>Livraison offerte</b> (franco de port atteint)', '<b>Free delivery</b> (threshold reached)') : seuil == null ? t('<b>Frais de port sur devis</b>', '<b>Shipping on quotation</b>') : '<b>' + t('Franco de port dès ', 'Free delivery from ') + seuilTxt + t(' HT', ' excl. VAT') + '</b>' + (o.shipping_quote ? t(' · frais de port sur devis en dessous', ' · shipping quoted below that') : '')) + (vat.note ? ' · ' + esc(vat.note) : '') + t(' · disponibilités et délai confirmés par votre commercial à réception du bon.', ' · availability and lead time confirmed by your sales contact on receipt of the order.') + '</span></div>' +
    '<div class="p-legal"><span>Marque en Gros · 13 rue Spontini · 75116 Paris<br>' + (test ? t('Document de démonstration : aucun engagement, tarifs et coordonnées fictifs.', 'Demo document: no commitment, fictitious prices and details.') : t('Vente aux professionnels uniquement.', 'Trade sales only.')) + '</span><span style="text-align:right">' + esc(str(o.no)) + '</span></div>' +
    '</div></div></div></body></html>';
}

module.exports = async (req, res) => {
  if (req.method !== 'POST') { res.statusCode = 405; return res.end('POST only'); }
  const secret = process.env.MEG_PDF_SECRET;
  if (!secret || req.headers['x-meg-secret'] !== secret) { res.statusCode = 401; return res.end('unauthorized'); }
  const o = req.body && typeof req.body === 'object' ? req.body : null;
  if (!o || !o.no || !Array.isArray(o.lines)) { res.statusCode = 400; return res.end('payload invalide'); }
  let browser;
  try {
    const chromiumMod = await import('@sparticuz/chromium');
    const chromium = chromiumMod.default || chromiumMod;
    const pptr = await import('puppeteer-core');
    const puppeteer = pptr.default || pptr;
    browser = await puppeteer.launch({ args: chromium.args, executablePath: await chromium.executablePath(), headless: 'shell' });
    const page = await browser.newPage();
    await page.setJavaScriptEnabled(false);
    await page.setContent(buildHtml(o), { waitUntil: 'networkidle0', timeout: 25000 });
    await page.evaluateHandle('document.fonts.ready');
    const pdf = await page.pdf({ format: 'A4', printBackground: true, preferCSSPageSize: true });
    res.setHeader('Content-Type', 'application/pdf');
    res.setHeader('Content-Disposition', 'attachment; filename="' + String(o.no).replace(/[^A-Za-z0-9_-]/g, '') + '.pdf"');
    res.setHeader('Cache-Control', 'no-store');
    res.statusCode = 200;
    res.end(Buffer.from(pdf));
  } catch (e) {
    console.error('bon-de-commande', e && e.message);
    res.statusCode = 500;
    res.end('erreur pdf');
  } finally {
    if (browser) await browser.close().catch(() => {});
  }
};
module.exports.config = { maxDuration: 30 };
module.exports.buildHtml = buildHtml; /* pour les vérifications hors ligne */
