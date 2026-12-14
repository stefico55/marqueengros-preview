/* Marque en Gros : envoi réel des formulaires (Contact, newsletter) vers la base. Le succès n'est affiché qu'après accusé du serveur. */
(function () {
  var URL = 'https://erbaynbwpbjptvlnyrgu.supabase.co';
  var KEY = 'sb_publishable_qVFQnG6i1Kc-3XDyG7Sd1g_nRvM0pRA';
  var FIELDS = ['email', 'name', 'company', 'phone', 'siret', 'tva', 'activity', 'subject', 'message', 'lang', 'page'];
  /* Anti-spam : temps écoulé depuis le chargement de la page, transmis avec le formulaire de contact public (un envoi en moins de 3 s est mis en quarantaine côté base). */
  var T0 = Date.now();
  window.MEGFORM = {
    send: function (kind, data) {
      var body = { kind: kind };
      /* Espagnol : les pages se construisent comme en anglais ; la langue réelle du visiteur est rétablie ici (mails en espagnol). */
      var es = false; try { es = localStorage.getItem('meg-lang') === 'es'; } catch (e) {}
      FIELDS.forEach(function (k) { if (data[k]) body[k] = String(data[k]).slice(0, k === 'message' ? 5000 : 300); });
      if (es && body.lang === 'en') body.lang = 'es';
      if (kind === 'contact' && String(body.page || '').charAt(0) === '/') body.fill_ms = Math.min(Date.now() - T0, 86400000);
      if (data.payload && typeof data.payload === 'object') { var pj = JSON.stringify(data.payload); if (pj.length < 60000) body.payload = data.payload; }
      return fetch(URL + '/rest/v1/messages', {
        method: 'POST',
        headers: { apikey: KEY, Authorization: 'Bearer ' + KEY, 'Content-Type': 'application/json', Prefer: 'return=minimal' },
        body: JSON.stringify(body)
      }).then(function (r) { return { ok: r.status === 201 }; }, function () { return { ok: false }; });
    }
  };
})();
