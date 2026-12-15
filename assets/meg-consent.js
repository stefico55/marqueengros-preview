/* Mesure d'audience (Google Analytics 4) et balises publicitaires (via Google Tag Manager : pixel Meta,
 * balise LinkedIn Insight) avec consentement préalable (RGPD / CNIL).
 *
 * - GTM n'est chargé qu'après « Accepter » ; les balises Meta et LinkedIn sont gérées dans le conteneur GTM.
 * - Un accord donné avant l'arrivée des balises publicitaires (version 1, mesure d'audience seule) n'est pas
 *   réutilisé : le bandeau est reproposé une fois.
 *
 * - Rien n'est chargé ni envoyé à Google tant que le visiteur n'a pas cliqué sur « Accepter ».
 * - « Refuser » est aussi simple que « Accepter » ; le choix est mémorisé 6 mois (localStorage « meg-consent »).
 * - Le lien « Cookies » du pied de page rouvre le bandeau (window.megConsent.open() fonctionne aussi).
 * - Langue : FR par défaut, EN si /en/… ou si le visiteur a choisi l'anglais (localStorage « meg-lang »).
 * - Le bandeau est un nœud ajouté à <body>, hors des composants React de la page.
 * ID de mesure GA4 : propriété « marqueengros.com », flux « Site Marque en Gros ».
 */
(function () {
  'use strict';
  var GA_ID = 'G-DBZ9T62S2S', GTM_ID = 'GTM-TGM5K7K9', KEY = 'meg-consent', TTL = 182 * 864e5, VER = 2;
  /* GTM_ID : identifiant du conteneur Google Tag Manager « marqueengros.com ». Tant qu'il vaut GTM-XXXXXXX, GTM n'est pas chargé. */
  var host = location.hostname;
  if (host === 'localhost' || host === '127.0.0.1') return;

  function read() {
    try { var v = JSON.parse(localStorage.getItem(KEY) || 'null'); if (v && v.t && Date.now() - v.t < TTL && (v.v === 'denied' || (v.v === 'granted' && v.s === VER))) return v.v; } catch (e) {}
    return null;
  }
  function write(v) { try { localStorage.setItem(KEY, JSON.stringify({ v: v, s: VER, t: Date.now() })); } catch (e) {} }
  function en() {
    try { if (/^\/en(\/|$)/.test(location.pathname)) return true; return /^(en|es)$/.test(localStorage.getItem('meg-lang')); } catch (e) { return false; }
  }

  var loaded = false;
  function loadGA() {
    if (loaded) return; loaded = true;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    gtag('consent', 'default', { ad_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted', analytics_storage: 'granted' });
    gtag('js', new Date());
    gtag('config', GA_ID, { anonymize_ip: true, allow_google_signals: false, allow_ad_personalization_signals: false });
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
    document.head.appendChild(s);
    loadGTM();
  }
  function loadGTM() {
    if (!/^GTM-[A-Z0-9]{4,}$/.test(GTM_ID) || GTM_ID === 'GTM-XXXXXXX') return;
    window.dataLayer.push({ 'gtm.start': Date.now(), event: 'gtm.js' });
    var g = document.createElement('script'); g.async = true;
    g.src = 'https://www.googletagmanager.com/gtm.js?id=' + GTM_ID;
    document.head.appendChild(g);
  }
  function stopGA() {
    try { if (window.gtag) gtag('consent', 'update', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied' }); } catch (e) {}
    window['ga-disable-' + GA_ID] = true;
    try {
      var d = '.' + location.hostname.replace(/^www\./, '');
      document.cookie.split(';').forEach(function (c) {
        var n = c.split('=')[0].trim();
        if (/^(_ga(_|$)|_gcl_|_fbp$|_fbc$|li_fat_id$|li_gc$)/.test(n)) { document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/; domain=' + d; document.cookie = n + '=; expires=Thu, 01 Jan 1970 00:00:00 GMT; path=/'; }
      });
    } catch (e) {}
  }

  var TXT = {
    fr: { t: 'Cookies, mesure d’audience et publicité', p: 'Nous utilisons des cookies de mesure d’audience (Google Analytics) et de publicité (Meta, LinkedIn) pour améliorer le site et mesurer l’efficacité de nos campagnes. Aucune donnée n’est envoyée sans votre accord, et vous pouvez changer d’avis à tout moment.', a: 'Accepter', r: 'Refuser', m: 'En savoir plus', l: '/confidentialite' },
    en: { t: 'Cookies, analytics and advertising', p: 'We use audience measurement (Google Analytics) and advertising cookies (Meta, LinkedIn) to improve the site and measure our campaigns. Nothing is sent without your consent, and you can change your mind at any time.', a: 'Accept', r: 'Decline', m: 'Learn more', l: '/en/privacy' }
  };

  var CSS = '#meg-consent{position:fixed;left:16px;bottom:16px;z-index:2147483000;max-width:440px;width:calc(100vw - 32px);box-sizing:border-box;background:#0E1116;color:#fff;border:1px solid #2A2F36;padding:20px 22px;font-family:"Inter",system-ui,sans-serif;font-size:14px;line-height:1.55;box-shadow:0 12px 40px rgba(0,0,0,.35)}' +
    '#meg-consent *{box-sizing:border-box}' +
    '#meg-consent .mc-t{margin:0 0 6px;font-family:"Inter Tight","Inter",sans-serif;font-weight:800;font-size:15px;letter-spacing:-.01em;text-transform:uppercase}' +
    '#meg-consent .mc-p{margin:0 0 14px;color:#C9CED6}#meg-consent .mc-p a{color:#fff;text-decoration:underline}' +
    '#meg-consent .mc-b{display:flex;gap:10px;flex-wrap:wrap}' +
    '#meg-consent button{flex:1 1 140px;min-height:44px;padding:0 18px;border:1px solid #fff;background:transparent;color:#fff;font:600 13px "Inter",system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;cursor:pointer;border-radius:0}' +
    '#meg-consent button.mc-a{background:#fff;color:#0E1116}' +
    '#meg-consent button:hover{opacity:.88}#meg-consent button:focus-visible{outline:2px solid #fff;outline-offset:2px}' +
    '@media(max-width:560px){#meg-consent{left:8px;right:8px;bottom:8px;width:auto;max-width:none;padding:16px}}';

  function close() { var b = document.getElementById('meg-consent'); if (b && b.parentNode) b.parentNode.removeChild(b); }
  function choose(v) { write(v); close(); if (v === 'granted') loadGA(); else stopGA(); }
  function open() {
    if (document.getElementById('meg-consent')) return;
    var L = TXT[en() ? 'en' : 'fr'];
    if (!document.getElementById('meg-consent-css')) { var st = document.createElement('style'); st.id = 'meg-consent-css'; st.textContent = CSS; document.head.appendChild(st); }
    var d = document.createElement('div'); d.id = 'meg-consent'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', L.t);
    var t = document.createElement('p'); t.className = 'mc-t'; t.textContent = L.t;
    var p = document.createElement('p'); p.className = 'mc-p'; p.appendChild(document.createTextNode(L.p + ' '));
    var a = document.createElement('a'); a.href = L.l; a.textContent = L.m; p.appendChild(a);
    var bs = document.createElement('div'); bs.className = 'mc-b';
    var br = document.createElement('button'); br.type = 'button'; br.textContent = L.r; br.onclick = function () { choose('denied'); };
    var ba = document.createElement('button'); ba.type = 'button'; ba.className = 'mc-a'; ba.textContent = L.a; ba.onclick = function () { choose('granted'); };
    bs.appendChild(br); bs.appendChild(ba);
    d.appendChild(t); d.appendChild(p); d.appendChild(bs); document.body.appendChild(d);
  }
  window.megConsent = { open: open, status: read };

  // Les liens « Cookies » du pied de page (…#cookies) rouvrent le bandeau au lieu de naviguer.
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a');
    if (!a) return;
    var h = (a.getAttribute('data-dc') || '') + ' ' + (a.getAttribute('href') || '');
    if (/#cookies$/.test(h.trim()) || a.hasAttribute('data-meg-cookies')) { e.preventDefault(); e.stopPropagation(); open(); }
  }, true);

  function init() {
    var c = read();
    if (c === 'granted') loadGA(); else if (c === 'denied') stopGA(); else open();
  }
  if (document.body) init(); else document.addEventListener('DOMContentLoaded', init);
  // Pop-up « Merci pour votre commande » (affiché après l'envoi d'un bon de commande, sur la page d'accueil)
  try { if (sessionStorage.getItem('meg-order-done')) { var t = document.createElement('script'); t.src = '/assets/meg-thanks.js'; t.defer = true; document.head.appendChild(t); } } catch (e) {}
})();
