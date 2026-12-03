#!/usr/bin/env node
// Génère la version anglaise des pages principales (.dc.html) dans en-pages/.
//
// Pourquoi : une page .dc.html est un seul fichier pour le français et l'anglais (le texte est traduit
// dans le navigateur). Servie telle quelle sur /en/…, elle garde un <title>, un canonical et une langue
// français : Google la rattache à la page française. Ce script produit, pour chaque page, une copie dont
// l'en-tête SEO est en anglais (title, description, canonical, og:*, twitter:*, données structurées,
// <html lang="en">). Le reste de la page est identique.
//
// Quand : à chaque déploiement Vercel (buildCommand de vercel.json). Les copies ne sont jamais
// enregistrées dans le dépôt : elles sont toujours refaites à partir des pages françaises du moment.
// En local : node scripts/build-en-pages.mjs
//
// Textes anglais : seo/pages-en.json (title, desc, url_fr, url_en par page).
import { readFileSync, writeFileSync, mkdirSync, copyFileSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const SITE = 'https://marqueengros.com';
const OUT = join(ROOT, 'en-pages');
const PAGES = JSON.parse(readFileSync(join(ROOT, 'seo/pages-en.json'), 'utf8'));
const ORG_DESC = 'Wholesaler of branded men’s clothing (Kaporal, Redskins, Ellesse, Maison Blaggio, Polo Team): sportswear, jeanswear and streetwear, sold in packs to trade customers.';
const CRUMBS = { Accueil: 'Home', Marques: 'Brands' };
const KNOWS = ['men’s clothing wholesaler', 'wholesale sportswear', 'jeanswear', 'streetwear', 'men’s puffer jackets'];
// FAQ des données structurées (accueil) : question française -> [question, réponse] en anglais.
// Une question absente de cette table reste en français : l'ajouter ici quand la FAQ française change.
const FAQ = {
  'Qui peut acheter chez Marque en Gros ?': ['Who can buy from Marque en Gros?', 'Sales are reserved for trade customers (resellers, shops, online retailers, buying groups). Open a trade account to see wholesale prices.'],
  'Comment fonctionne la vente par packs ?': ['How does selling by the pack work?', 'Items are sold in full packs with a set breakdown of sizes and colours. You build your selection and a sales rep calls you back to finalise it.'],
  'Livrez-vous en Europe ?': ['Do you deliver in Europe?', 'Yes, we deliver in France, Belgium, Luxembourg, the Netherlands and Spain, and we export.'],
  'Quelles marques de vêtements homme proposez-vous ?': ['Which men’s clothing brands do you offer?', 'Polo Team, Maison Blaggio, Redskins, Kaporal and Ellesse: puffer jackets, jackets, gilets, fleeces, T-shirts and sportswear.'],
};

const esc = (s) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// Remplace la valeur d'un attribut, et échoue si la balise attendue est absente.
function setAttr(html, re, value, what) {
  let n = 0;
  const out = html.replace(re, (m, a, b) => { n++; return a + esc(value) + b; });
  if (!n) throw new Error('balise absente : ' + what);
  return out;
}

function toEnglish(html, page) {
  const { url_fr, url_en, title, desc } = PAGES[page];
  const fr = SITE + url_fr, en = SITE + url_en;
  const short = title.replace(/\s*\|\s*Marque en Gros$/, '');

  const a = html.indexOf('<!-- seo:start -->'), b = html.indexOf('<!-- seo:end -->');
  if (a < 0 || b < a) throw new Error('bloc seo introuvable');
  let head = html.slice(0, a), seo = html.slice(a, b), rest = html.slice(b);

  head = setAttr(head, /(<html[^>]*\blang=")[^"]*(")/, 'en', 'html lang');
  // Contenu pré-rendu (scripts/prerender.py) : la version anglaise remplace la française.
  const pre = join(ROOT, 'seo', 'prerender', page + '.en.html');
  if (head.includes('<!-- prerender:start -->')) {
    if (!existsSync(pre)) throw new Error('pré-rendu anglais absent pour ' + page);
    head = head.replace(/(<!-- prerender:start --><div id="meg-static"><script>[^<]*<\/script>)[\s\S]*?(<\/div><!-- prerender:end -->)/,
      (m, a2, b2) => a2 + '\n' + readFileSync(pre, 'utf8') + b2);
  }
  // Liens de pied de page vers les pages statiques (blog, marques du marché) : adresse et libellé anglais dès le HTML servi.
  rest = rest.replace(/<a class="meg-fl" href="([^"]+)" data-meg-en="([^"]+)"( data-meg-en-label="([^"]+)")?>([^<]*)<\/a>/g,
    (m, fr, enHref, lab, enLabel, label) => `<a class="meg-fl" href="${enHref}" data-meg-fr="${fr}"${lab ? ` data-meg-fr-label="${label}"` : ''} data-meg-en="${enHref}"${lab || ''}>${enLabel || label}</a>`);
  head = setAttr(head, /(<title>)[^<]*(<\/title>)/, title, 'title');

  seo = setAttr(seo, /(<meta name="description" content=")[^"]*(")/, desc, 'description');
  seo = setAttr(seo, /(<link rel="canonical" href=")[^"]*(")/, en, 'canonical');
  seo = setAttr(seo, /(<meta property="og:title" content=")[^"]*(")/, title, 'og:title');
  seo = setAttr(seo, /(<meta property="og:description" content=")[^"]*(")/, desc, 'og:description');
  seo = setAttr(seo, /(<meta property="og:url" content=")[^"]*(")/, en, 'og:url');
  seo = setAttr(seo, /(<meta property="og:locale" content=")[^"]*(")/, 'en_GB', 'og:locale');
  seo = setAttr(seo, /(<meta property="og:locale:alternate" content=")[^"]*(")/, 'fr_FR', 'og:locale:alternate');
  seo = setAttr(seo, /(<meta name="twitter:title" content=")[^"]*(")/, title, 'twitter:title');
  seo = setAttr(seo, /(<meta name="twitter:description" content=")[^"]*(")/, desc, 'twitter:description');

  // Données structurées : la page décrite devient la page anglaise.
  seo = seo.replace(/(<script type="application\/ld\+json">)([\s\S]*?)(<\/script>)/g, (m, o, json, c) => {
    const data = JSON.parse(json);
    for (const node of data['@graph'] || [data]) {
      const type = node['@type'];
      if (type === 'Organization') { if (node.description) node.description = ORG_DESC; if (node.knowsAbout) node.knowsAbout = KNOWS; continue; }
      if (type === 'FAQPage') {
        for (const q of node.mainEntity || []) {
          const en = FAQ[q.name];
          if (!en) { console.warn(`[build-en-pages] ${page} : question FAQ sans traduction : ${q.name}`); continue; }
          q.name = en[0]; if (q.acceptedAnswer) q.acceptedAnswer.text = en[1];
        }
        continue;
      }
      if (type === 'WebSite') continue;
      if (type === 'BreadcrumbList') {
        const items = node.itemListElement || [];
        items.forEach((it, i) => {
          const known = CRUMBS[it.name];
          if (known) it.name = known;
          if (it.item === SITE + '/') it.item = SITE + '/en/';
          if (!known && (it.item === fr || i === items.length - 1)) { it.item = en; it.name = short; }
        });
        continue;
      }
      if (node.url === fr) node.url = en;
      if (node.name) node.name = title;
      if (node.description) node.description = desc;
      if (node.inLanguage) node.inLanguage = 'en';
      if (node.about && node.about['@type'] === 'Thing') node.about.name = short;
    }
    return o + '\n' + JSON.stringify(data, null, 1) + '\n' + c;
  });
  return head + seo + rest;
}

mkdirSync(OUT, { recursive: true });
let ok = 0, ko = 0;
for (const page of Object.keys(PAGES)) {
  const src = join(ROOT, page + '.dc.html'), dst = join(OUT, page + '.dc.html');
  try {
    writeFileSync(dst, toEnglish(readFileSync(src, 'utf8'), page));
    ok++;
  } catch (e) {
    // Ne jamais bloquer une mise en ligne : la page anglaise retombe sur la page française telle quelle.
    console.warn(`[build-en-pages] ${page} : ${e.message} -> copie de la page française`);
    try { copyFileSync(src, dst); } catch (e2) { console.warn(`[build-en-pages] ${page} : copie impossible (${e2.message})`); }
    ko++;
  }
}
console.log(`[build-en-pages] ${ok} page(s) anglaise(s) générée(s), ${ko} en repli`);
