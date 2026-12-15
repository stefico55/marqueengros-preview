/* Marque en Gros : connexion pro (Supabase Auth) et prix protégés.
   La clé ci-dessous est publique par conception : la sécurité vient des règles RLS de la base
   (seuls les comptes validés lisent la table des prix). */
(function () {
  var URL = 'https://erbaynbwpbjptvlnyrgu.supabase.co';
  var KEY = 'sb_publishable_qVFQnG6i1Kc-3XDyG7Sd1g_nRvM0pRA';
  var SK = 'meg-sb';
  var prices = null; // { MODELE: [grossiste, public] } une fois chargés
  var loading = null;

  function read() { try { return JSON.parse(localStorage.getItem(SK)); } catch (e) { return null; } }
  function write(s) { try { if (s) localStorage.setItem(SK, JSON.stringify(s)); else localStorage.removeItem(SK); } catch (e) {} }
  function call(path, opt) {
    return fetch(URL + path, opt).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (b) { return { ok: r.ok, status: r.status, body: b }; });
    });
  }
  function head(token) { return { apikey: KEY, 'Content-Type': 'application/json', Authorization: 'Bearer ' + (token || KEY) }; }
  function toSession(b) {
    return { access_token: b.access_token, refresh_token: b.refresh_token, expires_at: Math.floor(Date.now() / 1000) + (b.expires_in || 3600), email: b.user && b.user.email };
  }
  function msg(b) { return (b && (b.msg || b.error_description || b.message || b.error)) || 'Erreur'; }

  function token() {
    var s = read();
    if (!s) return Promise.resolve(null);
    if (s.expires_at - 60 > Date.now() / 1000) return Promise.resolve(s.access_token);
    return call('/auth/v1/token?grant_type=refresh_token', { method: 'POST', headers: head(), body: JSON.stringify({ refresh_token: s.refresh_token }) }).then(function (r) {
      if (!r.ok) { write(null); prices = null; return null; }
      var n = toSession(r.body); write(n); return n.access_token;
    });
  }


  // Après le clic sur le lien de l'e-mail de confirmation : pop-up « adresse bien confirmée ».
  (function () {
    var q = location.search || '';
    if (!/[?&]confirmed=1(&|$)/.test(q)) return;
    try { history.replaceState(null, '', location.pathname + q.replace(/([?&])confirmed=1&?/, '$1').replace(/[?&]$/, '') + (location.hash || '')); } catch (e) {}
    function show() {
      var en = /^en/i.test(document.documentElement.lang || '');
      var o = document.createElement('div');
      o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true');
      o.style.cssText = 'position:fixed;inset:0;z-index:9999;background:rgba(6,8,11,.6);display:flex;align-items:center;justify-content:center;padding:20px;font-family:Inter,Helvetica,Arial,sans-serif';
      o.innerHTML = '<div style="background:#fff;color:#14171C;max-width:440px;width:100%;padding:36px 32px 30px;text-align:center;border-top:4px solid #D3201B;box-shadow:0 30px 80px rgba(0,0,0,.35)">' +
        '<div style="width:52px;height:52px;border-radius:50%;background:#D3201B;color:#fff;font-size:28px;line-height:52px;margin:0 auto 18px">✓</div>' +
        '<h2 style="margin:0 0 10px;font:800 24px/1.2 \'Inter Tight\',Inter,sans-serif;letter-spacing:-.01em">' + (en ? 'Your email address is confirmed' : 'Votre adresse e-mail est bien confirmée') + '</h2>' +
        '<p style="margin:0 0 22px;font-size:15px;line-height:1.6;color:#4A515B">' + (en ? 'Thank you. Our team is now validating your professional account (within 48 business hours). You will then see wholesale prices.' : 'Merci. Notre équipe valide maintenant votre compte professionnel sous 48 h ouvrées. Vous accéderez ensuite aux prix grossiste.') + '</p>' +
        '<button type="button" style="background:#14171C;color:#fff;border:0;padding:14px 30px;font:700 14px Inter,sans-serif;cursor:pointer">' + (en ? 'Continue' : 'Continuer') + '</button></div>';
      var closed = false, mo = null;
      function close() { closed = true; try { if (mo) mo.disconnect(); o.remove(); } catch (e) {} }
      o.addEventListener('click', function (e) { if (e.target === o || e.target.tagName === 'BUTTON') close(); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
      document.documentElement.appendChild(o);
      try { mo = new MutationObserver(function () { if (!closed && !o.isConnected) document.documentElement.appendChild(o); }); mo.observe(document.documentElement, { childList: true }); } catch (e) {}
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', show); else show();
  })();

  window.MEG = {
    email: function () { var s = read(); return s ? s.email : null; },
    hasSession: function () { return !!read(); },
    // état des prix : 'off' (pas connecté), 'loading', 'pending' (compte non validé), 'ok'
    status: function () {
      if (!read()) return 'off';
      if (prices === null) return 'loading';
      return Object.keys(prices).length ? 'ok' : 'pending';
    },
    priceMap: function () { return prices || {}; },
    loadPrices: function () {
      if (prices !== null) return Promise.resolve();
      if (loading) return loading;
      loading = token().then(function (t) {
        if (!t) { prices = null; return; }
        return call('/rest/v1/prices?select=model,wholesale,retail,list_wholesale', { headers: head(t) }).then(function (r) {
          if (r.status === 401) { write(null); prices = null; return; }
          var m = {};
          (Array.isArray(r.body) ? r.body : []).forEach(function (p) { m[String(p.model).toUpperCase()] = [Number(p.wholesale), p.retail == null ? null : Number(p.retail), p.list_wholesale == null ? null : Number(p.list_wholesale)]; });
          prices = m;
        });
      }).catch(function () { prices = null; }).then(function () { loading = null; });
      return loading;
    },
    signIn: function (email, password) {
      return call('/auth/v1/token?grant_type=password', { method: 'POST', headers: head(), body: JSON.stringify({ email: email, password: password }) }).then(function (r) {
        if (!r.ok) return { ok: false, error: r.body && r.body.error_code === 'email_not_confirmed' ? 'email_not_confirmed' : 'invalid' };
        write(toSession(r.body)); prices = null; return { ok: true };
      });
    },
    signUp: function (email, password, meta) {
      return call('/auth/v1/signup?redirect_to=' + encodeURIComponent(location.origin + '/compte-pro?confirmed=1'), { method: 'POST', headers: head(), body: JSON.stringify({ email: email, password: password, data: meta || {} }) }).then(function (r) {
        if (!r.ok) {
          var c = r.body && r.body.error_code;
          return { ok: false, error: c === 'user_already_exists' ? 'exists' : c === 'weak_password' ? 'weak' : c === 'over_email_send_rate_limit' ? 'rate' : 'other', detail: msg(r.body) };
        }
        try { window.megTrack && window.megTrack('meg_signup_pro', { meg_method: 'email' }); } catch (e) {}
        if (r.body && r.body.access_token) { write(toSession(r.body)); prices = null; return { ok: true, confirmed: true }; }
        return { ok: true, confirmed: false };
      });
    },
    resetPassword: function (email) {
      var back = encodeURIComponent(location.origin + location.pathname);
      return call('/auth/v1/recover?redirect_to=' + back, { method: 'POST', headers: head(), body: JSON.stringify({ email: email }) }).then(function (r) {
        return r.ok ? { ok: true } : { ok: false, error: r.body && r.body.error_code === 'over_email_send_rate_limit' ? 'rate' : 'other' };
      });
    },
    recoveryToken: function () {
      var h = (location.hash || '').replace(/^#/, ''), q = {};
      h.split('&').forEach(function (kv) { var i = kv.indexOf('='); if (i > 0) q[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1)); });
      if (q.type === 'recovery' && q.access_token) { try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} return q.access_token; }
      return null;
    },
    updatePassword: function (token, password) {
      return call('/auth/v1/user', { method: 'PUT', headers: head(token), body: JSON.stringify({ password: password }) }).then(function (r) {
        return r.ok ? { ok: true } : { ok: false, error: r.body && r.body.error_code === 'weak_password' ? 'weak' : 'other' };
      });
    },
    // Connexion / inscription avec Google (Supabase Auth, fournisseur Google)
    signInGoogle: function () {
      var back = encodeURIComponent(location.origin + location.pathname);
      location.href = URL + '/auth/v1/authorize?provider=google&redirect_to=' + back;
    },
    // Au retour de Google : la session arrive dans l'adresse (#access_token=...). On l'enregistre.
    oauthSession: function () {
      var h = (location.hash || '').replace(/^#/, ''), q = {};
      h.split('&').forEach(function (kv) { var i = kv.indexOf('='); if (i > 0) q[kv.slice(0, i)] = decodeURIComponent(kv.slice(i + 1)); });
      if (!q.access_token || q.type === 'recovery') return Promise.resolve(null);
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
      var s = { access_token: q.access_token, refresh_token: q.refresh_token, expires_at: Math.floor(Date.now() / 1000) + (parseInt(q.expires_in, 10) || 3600), email: null };
      write(s); prices = null;
      return call('/auth/v1/user', { headers: head(q.access_token) }).then(function (r) {
        if (r.ok) { s.email = r.body.email; write(s); }
        return { ok: r.ok };
      });
    },
    // Informations du profil pro enregistrées sur le compte (SIRET, société...) ; null si pas de vraie session
    profileMeta: function () {
      return token().then(function (t) {
        if (!t) return null;
        return call('/auth/v1/user', { headers: head(t) }).then(function (r) {
          if (r.ok) return r.body.user_metadata || {};
          // Repli : si le jeton ne permet pas /auth/v1/user, on lit la fiche profil (RLS : la sienne uniquement).
          return call('/rest/v1/profiles?select=company,siret,phone,full_name,details&limit=1', { headers: head(t) }).then(function (q) {
            var row = q.ok && q.body && q.body[0]; if (!row) return null;
            var d = (row.details && typeof row.details === 'object') ? row.details : {}, m = {};
            for (var k in d) if (d[k] != null && typeof d[k] !== 'object') m[k] = d[k];
            if (row.company) m.company = row.company; if (row.siret) m.siret = row.siret; if (row.phone) m.phone = row.phone; if (row.full_name) m.name = row.full_name;
            return m;
          });
        });
      });
    },
    // Le compte a-t-il été validé par l'équipe (profiles.approved) ? false si inconnu.
    isApproved: function () {
      return token().then(function (t) {
        if (!t) return false;
        return call('/rest/v1/profiles?select=approved&limit=1', { headers: head(t) }).then(function (r) { return !!(r.ok && r.body && r.body[0] && r.body[0].approved); });
      }).catch(function () { return false; });
    },
    updateProfile: function (meta) {
      return token().then(function (t) {
        if (!t) return { ok: false };
        return call('/auth/v1/user', { method: 'PUT', headers: head(t), body: JSON.stringify({ data: meta }) }).then(function (r) { return { ok: r.ok }; });
      });
    },
    signOut: function () {
      var s = read();
      write(null); prices = null;
      if (s) call('/auth/v1/logout', { method: 'POST', headers: head(s.access_token) }).catch(function () {});
      return Promise.resolve();
    }
  };
})();

/* === MODE DÉMO (à supprimer avant la mise en ligne) ===
   Lien secret ?demo=1 : connecte un faux client pro validé, avec des prix de démonstration.
   ?demo=0 le désactive. Une vraie session prend toujours le dessus (vrais prix). Aucun identifiant n'est embarqué. */
(function () {
  var DK = 'meg-demo';
  try {
    var m = /[?&]demo=([01])/.exec(location.search);
    if (m) { if (m[1] === '1') localStorage.setItem(DK, '1'); else localStorage.removeItem(DK); }
  } catch (e) {}
  function on() { try { return localStorage.getItem(DK) === '1'; } catch (e) { return false; } }
  var M = window.MEG; if (!M) return;
  var real = { email: M.email, hasSession: M.hasSession, status: M.status, priceMap: M.priceMap, loadPrices: M.loadPrices, signOut: M.signOut };
  var CLIENT = { email: 'demo@marqueengros.test', name: 'Julie Martin', company: 'Textiles Azur (CLIENT TEST)', phone: '04 93 00 00 00', mobile: '06 12 34 56 78', siret: '123 456 789 00012', tva: 'FR12 123456789',
    address: '12 avenue de la République', zip: '06400', city: 'Cannes', baddress: '8 rue des Entrepreneurs', bzip: '06600', bcity: 'Antibes', country: 'France' };
  function h(k) { var x = 7; for (var i = 0; i < k.length; i++) x = (x * 31 + k.charCodeAt(i)) % 100003; return x; }
  var demoPrices = (typeof Proxy === 'function') ? new Proxy({}, {
    get: function (t, k) { if (typeof k !== 'string') return undefined; var w = 12 + (h(k) % 17) + 0.9; return [w, Math.round(w * 2.4) - 0.1]; },
    has: function () { return true; }
  }) : {};
  function useDemo() { return on() && !real.hasSession(); }
  M.demo = function () { return useDemo(); };
  M.demoClient = function () { return CLIENT; };
  M.email = function () { return useDemo() ? CLIENT.email : real.email(); };
  M.hasSession = function () { return useDemo() || real.hasSession(); };
  M.status = function () { return useDemo() ? 'ok' : real.status(); };
  M.priceMap = function () { return useDemo() ? demoPrices : real.priceMap(); };
  M.loadPrices = function () { return useDemo() ? Promise.resolve() : real.loadPrices(); };
  M.signOut = function () { try { localStorage.removeItem(DK); } catch (e) {} return real.signOut(); };

  /* Initiales du client connecté (société en démo, sinon début de l'e-mail) */
  M.initials = function () {
    var src = useDemo() ? CLIENT.company.replace(/\(.*\)/, '') : String(real.email() || '').split('@')[0];
    var w = src.split(/[\s._\-+]+/).filter(Boolean);
    var t = w.length > 1 ? w[0].charAt(0) + w[1].charAt(0) : (w[0] || '?').slice(0, 2);
    return t.toUpperCase();
  };
  /* Panneau « Ma sélection » : pour un pro validé, le bouton mène à la commande. */
  var PRE = /^(Prix visibles après connexion( pro(fessionnelle)?)?|Visibles après connexion|Déjà client \? Connexion|Ouvrir mon compte pro|Prices visible after (pro|trade) login|Visible after login|Already a customer\? Log in|Open my pro account)$/;
  function hidePre() {
    if (!(M.hasSession && M.hasSession())) return;
    var L = document.querySelectorAll('.sc-interp');
    for (var i = 0; i < L.length; i++) {
      var e = L[i];
      if (e.children.length) continue;
      if (/^Ouvrir un compte pro$/.test(e.textContent.trim())) { var li = e.closest('li'); if (li) li.style.display = 'none'; continue; }
      if (e.closest('.m-hdr,footer,.m-drawer')) continue;
      if (!PRE.test(e.textContent.trim())) continue;
      var a = e.closest('a,button') || e.parentElement;
      if (a && a.style.display !== 'none') { a.style.display = 'none'; a.setAttribute('data-meg-pre', '1'); }
    }
  }
  /* Change le texte sans retirer les noeuds que React possède (évite « removeChild ») : on réécrit la valeur des noeuds texte existants. */
  function setTxt(el, txt) {
    var w = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n, first = null;
    while ((n = w.nextNode())) { if (!n.nodeValue.trim()) continue; if (!first) { first = n; if (n.nodeValue !== txt) n.nodeValue = txt; } else if (n.nodeValue) n.nodeValue = ''; }
  }
  function patch() {
    hidePre();
    var box = document.querySelector('.m-hdr header>div:last-child');
    if (box) {
      var en0 = /^en/i.test(document.documentElement.lang || '');
      if (!box.querySelector('.meg-tel')) {
        var t = document.createElement('div'); t.className = 'meg-tel';
        t.innerHTML = '<a href="Contact.dc.html">' + (en0 ? 'Contact us' : 'Contactez-nous') + '</a><a href="tel:+33768582114">+33 7 68 58 21 14</a>';
        var f0 = box.firstElementChild; box.insertBefore(t, f0 && f0.tagName === 'BUTTON' ? f0.nextSibling : box.firstChild);
      }
      var u = box.querySelector('a.m-usr');
      if (u && M.hasSession()) {
        var ini = M.initials();
        if (u.getAttribute('data-ini') !== ini) { u.setAttribute('data-ini', ini); u.title = (en0 ? 'My account' : 'Mon compte') + (M.email() ? ' · ' + M.email() : ''); }
      }
    }
    document.documentElement.classList.toggle('meg-pro', M.hasSession() && M.status() !== 'pending');
    if (M.status() !== 'ok') return;
    var en = /^en/i.test(document.documentElement.lang || '');
    var as = document.querySelectorAll('.m-selwrap a[href="Compte-Pro.dc.html"]');
    for (var i = 0; i < as.length; i++) {
      var a = as[i]; a.setAttribute('href', 'Commande.html'); setTxt(a, en ? 'Confirm my selection' : 'Valider ma sélection');
      var n = a.nextElementSibling; if (n && n.tagName === 'SPAN') setTxt(n, en ? 'Free delivery from €5,000 excl. VAT · you review your order before sending it.' : 'Livraison offerte dès 5 000 € HT · vous relisez votre bon avant envoi.');
    }
  }
  /* Panneau « Ma sélection » / « Mes favoris » : tiroir latéral pleine hauteur sur ordinateur ; compte déjà ouvert : plus de bouton « Ouvrir mon compte pro ». */
  var st = document.createElement('style');
  st.textContent = '@keyframes megSlide{from{transform:translateX(100%)}to{transform:none}}@keyframes megFade{from{opacity:0}to{opacity:1}}' +
    '@media(min-width:769px){body:has(.m-selwrap) .m-hdr{z-index:400!important}.m-selwrap{max-width:none!important;width:auto!important;padding:0!important;position:fixed!important;inset:0!important;top:0!important;bottom:0!important;left:0!important;right:0!important;z-index:300!important;background:rgba(6,8,11,.55);pointer-events:auto!important;animation:megFade .2s ease}' +
    '.m-selwrap>div{width:520px!important;background:#fff!important;color:#14171C!important;max-width:100vw;height:100%;margin:0 0 0 auto!important;display:flex;flex-direction:column;border:0!important;border-left:1px solid #E3E5E8!important;box-shadow:-24px 0 60px rgba(0,0,0,.28)!important;animation:megSlide .3s cubic-bezier(.2,.8,.2,1)}' +
    '.m-selwrap>div>div:first-child{padding:24px 24px 18px!important}' +
    '.m-selwrap>div *{color:#14171C!important;border-color:#E3E5E8!important}.m-selwrap>div [style*="#8A919B"],.m-selwrap>div [style*="#B7BDC6"],.m-selwrap>div>div:first-child>span:last-of-type{color:#6B727C!important}.m-selwrap img{background:#F3F4F6!important}.m-selwrap>div a{background:#14171C!important;color:#fff!important}.m-selwrap>div a:hover{background:#000!important}.m-selwrap>div a,.m-selwrap>div a *{color:#fff!important;-webkit-text-fill-color:#fff!important;fill:#fff!important;stroke:#fff}.m-selwrap .m-selx{color:#14171C!important}' +
    '.m-selwrap .m-selx{display:inline-flex!important;align-items:center;justify-content:center;width:36px;height:36px;border:0;background:transparent;font-size:26px;cursor:pointer;order:3}' +
    '.m-selwrap [style*="max-height: 340px"]{max-height:none!important;flex:0 1 auto;overflow-y:auto}' +
    '.m-selwrap>div>div:last-child{margin-top:0;padding:18px 24px 26px!important;border-top:1px solid #E3E5E8}}' +
    '.meg-tel{display:none;flex-direction:column;align-items:flex-end;justify-content:center;margin-right:16px;line-height:1.25;white-space:nowrap}.meg-tel a{color:#fff;text-decoration:none}.meg-tel a:first-child{font:700 12px/1.25 Inter,sans-serif;letter-spacing:.02em}.meg-tel a:last-child{font:500 12px/1.25 Inter,sans-serif;color:#C9CED6}.meg-tel a:hover{text-decoration:underline}' +
    '@media(min-width:1000px){.meg-tel{display:flex}}' +
    '.m-hdr header>div:last-child>a.m-usr{order:9}.m-hdr a.m-usr[data-ini]{font-size:0!important}.m-hdr a.m-usr[data-ini]>*{display:none!important}.m-hdr a.m-usr[data-ini]::before{content:attr(data-ini);display:flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:50%;background:#fff;color:#14171C;font:800 13px/1 "Inter Tight",Inter,sans-serif;letter-spacing:.02em}' +
    'html.meg-pro .m-hdr header>div>a[href="Compte-Pro.dc.html"]:not(.m-usr),html.meg-pro .m-cta{display:none!important}';
  document.head.appendChild(st);
  document.addEventListener('click', function (e) { var t = e.target; if (t && t.classList && t.classList.contains('m-selwrap')) { var x = t.querySelector('.m-selx'); if (x) x.click(); } });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') { var x = document.querySelector('.m-selwrap .m-selx'); if (x) x.click(); } });
  function boot() {
    if (real.hasSession() && M.status() === 'loading') real.loadPrices().then(patch);
    patch();
    setInterval(patch, 600);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();
