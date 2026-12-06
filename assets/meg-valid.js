/* Validation + saisie assistée partagées (panier et espace client) : SIRET, TVA, téléphones, adresses. */
(function () {
  var ES = function () { return !!(window.MEGES && MEGES.active()); };
  var EN = function () { return ES() || document.documentElement.lang === 'en'; };
  var T = function (fr, en) { return ES() ? MEGES.t(en) : EN() ? en : fr; };
  var X = function (s) { return ES() ? MEGES.t(s) : s; };
  var digits = function (v) { return String(v || '').replace(/\D/g, ''); };
  /* Pays du client (nom ou code ISO) : fixé par l'espace client et le panier ; vide = France. */
  var ctry = '';
  var I = function () { return window.MEGI || null; };
  var foreign = function () { return !!(I() && !I().isFR(ctry)); };
  function siretOk(v) { if (foreign()) return I().idOk(ctry, v); return /^\d{14}$/.test(String(v || '').replace(/[\s.\-]/g, '')); }
  function tvaOk(v) { if (foreign()) return I().vatOk(ctry, v); var x = String(v || '').replace(/[\s.\-]/g, '').toUpperCase(); if (/^FR/.test(x)) return /^FR[0-9A-Z]{2}\d{9}$/.test(x); return /^[A-Z]{2}[0-9A-Z]{2,12}$/.test(x); }
  function phoneOk(v) {
    var s = String(v || '').replace(/[\s.\-()]/g, ''), d = digits(s);
    if (/^(\+|00)/.test(s)) { if (/^(\+|00)33/.test(s)) return /^(\+|00)33\d{9}$/.test(s) || /^(\+|00)330\d{9}$/.test(s); return d.length >= 8 && d.length <= 15; }
    if (foreign()) return d.length >= 6 && d.length <= 15;
    return /^0\d{9}$/.test(s);
  }
  var emailOk = function (v) { return /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(String(v || '')); };
  /* Retourne le message d'erreur de format ('' si valide ou vide) */
  function check(k, v) {
    v = String(v || '').trim(); if (!v) return '';
    if (k === 'siret' && foreign() && !siretOk(v)) return X(I().labels(ctry, EN()).idErr);
    if (k === 'tva' && foreign() && !tvaOk(v)) return X(I().labels(ctry, EN()).vatErr);
    if ((k === 'phone' || k === 'mobile') && foreign() && !phoneOk(v)) return T('Numéro invalide : indiquez-le avec l’indicatif du pays (ex. +34 612 34 56 78).', 'Invalid number: please include the country code (e.g. +34 612 34 56 78).');
    if (k === 'siret' && !siretOk(v)) return T('Votre SIRET doit comporter 14 chiffres (vous en avez saisi ' + digits(v).length + ').', 'Your SIRET must have 14 digits (you entered ' + digits(v).length + ').');
    if (k === 'tva' && !tvaOk(v)) return T('Votre n° de TVA doit être au format FR + 2 caractères + 9 chiffres (ex. FR12345678901).', 'Your VAT number must look like FR + 2 characters + 9 digits (e.g. FR12345678901).');
    if ((k === 'phone' || k === 'mobile') && !phoneOk(v)) return T('Numéro invalide : 10 chiffres pour la France (ex. 06 12 34 56 78), ou avec indicatif (ex. +33 6 12 34 56 78).', 'Invalid number: 10 digits for France (e.g. 06 12 34 56 78), or with country code (e.g. +33 6 12 34 56 78).');
    if (k === 'email' && !emailOk(v)) return T('Adresse e-mail invalide.', 'Invalid email address.');
    return '';
  }
  var css = document.createElement('style');
  css.textContent = '.megv-b{position:absolute;left:0;bottom:calc(100% + 8px);z-index:40;max-width:min(100%,380px);background:#C0392B;color:#fff;font:600 13px/1.35 Inter,Arial,sans-serif;padding:8px 12px;border-radius:4px;box-shadow:0 6px 16px rgba(0,0,0,.18);pointer-events:none}' +
    '.megv-b:after{content:"";position:absolute;left:18px;top:100%;border:6px solid transparent;border-top-color:#C0392B}' +
    '.megv-in{border-color:#C0392B!important;background:#FDECEA!important}' +
    '.megv-ac{position:absolute;left:0;right:0;top:100%;z-index:50;background:#fff;border:1px solid #14171C;border-top:0;box-shadow:0 8px 20px rgba(0,0,0,.12);max-height:260px;overflow:auto}' +
    '.megv-ac button{display:block;width:100%;text-align:left;padding:10px 12px;border:0;border-bottom:1px solid #ECEDEF;background:#fff;font:inherit;font-size:13.5px;color:#14171C;cursor:pointer}.megv-ac button:hover{background:#F5F6F7}.megv-ac small{display:block;color:#7A818B;font-size:12px}';
  document.head.appendChild(css);
  function host(inp) { var p = inp.parentNode; if (p && getComputedStyle(p).position === 'static') p.style.position = 'relative'; return p; }
  function hide(inp) { var p = inp.parentNode, b = p && p.querySelector(':scope > .megv-b'); if (b) b.remove(); inp.classList.remove('megv-in'); }
  function show(inp, msg) { hide(inp); if (!msg) return; var p = host(inp), b = document.createElement('div'); b.className = 'megv-b'; b.setAttribute('role', 'alert'); b.textContent = msg; p.appendChild(b); inp.classList.add('megv-in'); }
  /* Saisie assistée d'adresse (Base Adresse Nationale). opts : attr ('data-f'|'data-ef'), map { cléAdresse: [cléCP, cléVille] } */
  function attachAddress(opts) {
    var tmr = null, seq = 0, attr = opts.attr;
    function field(k) { return document.querySelector('[' + attr + '="' + k + '"]'); }
    function clear() { Array.prototype.forEach.call(document.querySelectorAll('.megv-ac'), function (b) { b.remove(); }); }
    document.addEventListener('input', function (e) {
      var inp = e.target, k = inp && inp.getAttribute && inp.getAttribute(attr);
      if (!k || !opts.map[k]) return;
      clearTimeout(tmr); var q = inp.value.trim(); if (q.length < 4) { clear(); return; }
      var my = ++seq;
      tmr = setTimeout(function () {
        fetch('https://data.geopf.fr/geocodage/search/?autocomplete=1&limit=5&q=' + encodeURIComponent(q)).then(function (r) { return r.json(); }).then(function (j) {
          if (my !== seq || document.activeElement !== inp) return;
          var fs = (j && j.features) || []; clear(); if (!fs.length) return;
          var b = document.createElement('div'); b.className = 'megv-ac'; host(inp).appendChild(b);
          fs.forEach(function (f) {
            var p = f.properties, btn = document.createElement('button'); btn.type = 'button';
            btn.innerHTML = '<span></span><small></small>'; btn.firstChild.textContent = p.name; btn.lastChild.textContent = p.postcode + ' ' + p.city; b.appendChild(btn);
            btn.addEventListener('mousedown', function (ev) {
              ev.preventDefault();
              [[k, p.name], [opts.map[k][0], p.postcode], [opts.map[k][1], p.city]].forEach(function (kv) { var el = field(kv[0]); if (el) { el.value = p.name && kv[0] === k ? p.name : kv[1]; hide(el); el.classList.remove('bad'); if (el.previousElementSibling) el.previousElementSibling.classList.remove('bad-l'); } });
              clear();
            });
          });
        }).catch(function () {});
      }, 250);
    });
    document.addEventListener('click', function (e) { if (!e.target.closest || !e.target.closest('.megv-ac')) clear(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') clear(); });
  }
  /* Contrôle au fil de la saisie : message à la sortie du champ, effacé dès qu'on corrige */
  function live(attr) {
    document.addEventListener('focusout', function (e) { var i = e.target, k = i && i.getAttribute && i.getAttribute(attr); if (k) show(i, check(k, i.value)); });
    document.addEventListener('input', function (e) { var i = e.target; if (i && i.classList && i.classList.contains('megv-in')) hide(i); });
  }
  function setCountry(c) { ctry = String(c || ''); }
  function vatRequired() { return I() ? I().vatRequired(ctry) : true; }
  function idLabel() { return I() ? X(I().labels(ctry, EN()).id) : 'SIRET'; }
  window.MEGV = { setCountry: setCountry, vatRequired: vatRequired, idLabel: idLabel, siretOk: siretOk, tvaOk: tvaOk, phoneOk: phoneOk, emailOk: emailOk, check: check, show: show, hide: hide, attachAddress: attachAddress, live: live };
})();
