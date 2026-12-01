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
        return call('/rest/v1/prices?select=model,wholesale,retail', { headers: head(t) }).then(function (r) {
          if (r.status === 401) { write(null); prices = null; return; }
          var m = {};
          (Array.isArray(r.body) ? r.body : []).forEach(function (p) { m[String(p.model).toUpperCase()] = [Number(p.wholesale), Number(p.retail)]; });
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
      return call('/auth/v1/signup', { method: 'POST', headers: head(), body: JSON.stringify({ email: email, password: password, data: meta || {} }) }).then(function (r) {
        if (!r.ok) {
          var c = r.body && r.body.error_code;
          return { ok: false, error: c === 'user_already_exists' ? 'exists' : c === 'weak_password' ? 'weak' : c === 'over_email_send_rate_limit' ? 'rate' : 'other', detail: msg(r.body) };
        }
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
    signOut: function () {
      var s = read();
      write(null); prices = null;
      if (s) call('/auth/v1/logout', { method: 'POST', headers: head(s.access_token) }).catch(function () {});
      return Promise.resolve();
    }
  };
})();
