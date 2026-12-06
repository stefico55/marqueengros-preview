/* Liens internes en URL propres, dans la langue affichée.
 *
 * Les pages .dc.html écrivent leurs liens sous la forme « Collection.dc.html ». Ce script les remplace, une fois
 * la page affichée, par l'adresse propre de la langue en cours (/collections ou /en/collections), sans passer
 * par une redirection. L'adresse d'origine est conservée dans l'attribut data-dc (les styles et scripts qui
 * ciblaient a[href="Main.dc.html"] doivent cibler aussi a[data-dc="Main.dc.html"]).
 *
 * Il garde aussi l'adresse de la page en accord avec la langue : si le visiteur passe en anglais sur
 * /collections, la barre d'adresse devient /en/collections (et inversement), sans rechargement.
 *
 * Compte-Pro, Favoris et les fiches produit (Fiche-*) ne sont pas concernés : pages privées ou sans URL propre.
 * Pour ajouter une page : une ligne dans PAGES, et la même dans scripts/build_vercel_routes.py.
 */
(function () {
  'use strict';
  var PAGES = {
    'Main': ['/', '/en/', '/es/'],
    'Collection': ['/collections', '/en/collections', '/es/colecciones'],
    'Contact': ['/contact', '/en/contact', '/es/contacto'],
    'Livraison': ['/livraison', '/en/delivery', '/es/entrega'],
    'CGV': ['/cgv', '/en/terms', '/es/condiciones-de-venta'],
    'Confidentialite': ['/confidentialite', '/en/privacy', '/es/privacidad'],
    'Mentions-Legales': ['/mentions-legales', '/en/mentions-legales', '/es/aviso-legal'],
    'Marque-Kaporal': ['/marques/kaporal', '/en/brands/kaporal', '/es/marcas/kaporal'],
    'Marque-Redskins': ['/marques/redskins', '/en/brands/redskins', '/es/marcas/redskins'],
    'Marque-Blaggio': ['/marques/maison-blaggio', '/en/brands/maison-blaggio', '/es/marcas/maison-blaggio'],
    'Marque-PoloTeam': ['/marques/polo-team', '/en/brands/polo-team', '/es/marcas/polo-team'],
    'Marque-Ellesse': ['/marques/ellesse', '/en/brands/ellesse', '/es/marcas/ellesse']
  };
  var BY_PATH = {};
  Object.keys(PAGES).forEach(function (k) { BY_PATH[PAGES[k][0]] = k; BY_PATH[PAGES[k][1]] = k; if (PAGES[k][2]) BY_PATH[PAGES[k][2]] = k; });
  BY_PATH['/en'] = 'Main'; BY_PATH['/es'] = 'Main';
  var RE = /^(?:\.\/|\/)?([A-Za-z-]+)\.dc\.html([?#].*)?$/;

  /* 0 = français, 1 = anglais, 2 = espagnol. Les pages statiques (blog, marques du marché) n'existent pas encore en espagnol :
     en espagnol, leurs liens pointent vers la version anglaise. */
  function english() {
    try { var l = localStorage.getItem('meg-lang'); if (l) return l === 'es' ? 2 : l === 'en' ? 1 : 0; } catch (e) {}
    return /^\/es(\/|$)/.test(location.pathname) ? 2 : /^\/en(\/|$)/.test(location.pathname) ? 1 : 0;
  }
  function url(page, en) { var p = PAGES[page]; return p[en] || p[1]; }

  function fix(a, en) {
    var href = a.getAttribute('href');
    // si la page vient de réécrire un lien .dc.html, c'est lui la référence ; sinon l'adresse d'origine mémorisée
    var orig = (href && RE.test(href)) ? href : a.getAttribute('data-dc');
    var m = orig && RE.exec(orig);
    if (!m || !PAGES[m[1]]) return;
    var target = url(m[1], en) + (m[2] || '');
    if (a.getAttribute('href') !== target) {
      a.setAttribute('data-dc', orig);
      a.setAttribute('href', target);
    }
  }

  function syncAddress(en) {
    var page = BY_PATH[location.pathname] || BY_PATH[location.pathname.replace(/\/$/, '')];
    if (!page) return;
    var target = url(page, en);
    if (target !== location.pathname && history.replaceState) {
      try { history.replaceState(history.state, '', target + location.search + location.hash); } catch (e) {}
    }
  }

  var queued = false;
  function run() {
    queued = false;
    var en = english();
    var as = document.querySelectorAll('a[href*=".dc.html"], a[data-dc]');
    for (var i = 0; i < as.length; i++) fix(as[i], en);
    // liens vers les pages statiques (blog, marques du marché) : adresse et libellé de la langue affichée
    var st = document.querySelectorAll('a[data-meg-en]');
    for (var j = 0; j < st.length; j++) {
      var b = st[j];
      if (!b.getAttribute('data-meg-fr')) { b.setAttribute('data-meg-fr', b.getAttribute('href')); if (b.getAttribute('data-meg-en-label')) b.setAttribute('data-meg-fr-label', b.textContent); }
      var h = b.getAttribute(en ? 'data-meg-en' : 'data-meg-fr');
      if (en === 2 && h === '/en/blog') h = '/es/blog';
      if (en === 2 && h === '/en/trade-terms') h = '/es/condiciones-b2b';
      if (b.getAttribute('href') !== h) b.setAttribute('href', h);
      // libellé : seulement pour les liens au texte fixe ; les autres sont traduits par la page elle-même
      if (b.getAttribute('data-meg-en-label')) {
        var t = en ? b.getAttribute('data-meg-en-label') : b.getAttribute('data-meg-fr-label');
        if (en === 2 && window.MEGES) t = window.MEGES.t(t);
        if (b.textContent !== t) b.textContent = t;
      }
    }
    syncAddress(en);
  }
  function schedule() {
    if (queued) return;
    queued = true;
    (window.requestAnimationFrame || setTimeout)(run);
  }

  run();
  try {
    new MutationObserver(schedule).observe(document.documentElement, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['href'] });
  } catch (e) {}
  // changement de langue par le bouton FR / EN : la page ne modifie parfois que du texte
  document.addEventListener('click', function () { setTimeout(schedule, 60); setTimeout(schedule, 400); }, true);
  window.addEventListener('storage', function (e) { if (e.key === 'meg-lang') schedule(); });
})();
