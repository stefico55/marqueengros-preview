/* Clients étrangers : pays, identifiant d'entreprise et numéro de TVA selon le pays.
   Partagé par le formulaire Compte pro, l'espace client et le panier.
   Le champ historique « siret » contient l'identifiant national de l'entreprise, quel que soit le pays
   (SIRET en France, NIF en Espagne, numéro BCE en Belgique, KVK aux Pays-Bas...). */
(function (root) {
  /* c : code ISO · vat : préfixe TVA (vide = pas de TVA intracommunautaire) · re : format TVA après le préfixe
     ex : exemple de TVA · id : libellé de l'identifiant [fr, en] · idP : aide de saisie [fr, en] · tel : indicatif */
  var GEN = ['N° d’immatriculation de l’entreprise', 'Company registration number'], GENP = ['Tel qu’il figure sur vos documents officiels', 'As shown on your official documents'];
  var C = [
    { c: 'FR', fr: 'France', en: 'France', vat: 'FR', re: /^[0-9A-Z]{2}\d{9}$/, ex: 'FR12345678901', id: ['SIRET', 'SIRET'], idP: ['14 chiffres', '14 digits'], tel: '+33' },
    { c: 'BE', fr: 'Belgique', en: 'Belgium', vat: 'BE', re: /^[01]\d{9}$/, ex: 'BE0123456789', id: ['Numéro d’entreprise (BCE)', 'Company number (KBO/BCE)'], idP: ['10 chiffres', '10 digits'], tel: '+32' },
    { c: 'LU', fr: 'Luxembourg', en: 'Luxembourg', vat: 'LU', re: /^\d{8}$/, ex: 'LU12345678', id: ['Numéro RCS', 'RCS number'], idP: ['Ex. : B123456', 'E.g. B123456'], tel: '+352' },
    { c: 'NL', fr: 'Pays-Bas', en: 'Netherlands', vat: 'NL', re: /^\d{9}B\d{2}$/, ex: 'NL123456789B01', id: ['Numéro KVK', 'KVK number'], idP: ['8 chiffres', '8 digits'], tel: '+31' },
    { c: 'ES', fr: 'Espagne', en: 'Spain', vat: 'ES', re: /^[0-9A-Z]\d{7}[0-9A-Z]$/, ex: 'ESB12345678', id: ['NIF / CIF', 'NIF / CIF'], idP: ['Ex. : B12345678', 'E.g. B12345678'], tel: '+34' },
    { c: 'DE', fr: 'Allemagne', en: 'Germany', vat: 'DE', re: /^\d{9}$/, ex: 'DE123456789', id: ['Numéro de registre du commerce (HRB/HRA)', 'Commercial register number (HRB/HRA)'], idP: ['Ex. : HRB 12345', 'E.g. HRB 12345'], tel: '+49' },
    { c: 'IT', fr: 'Italie', en: 'Italy', vat: 'IT', re: /^\d{11}$/, ex: 'IT12345678901', id: ['Partita IVA / Codice fiscale', 'Partita IVA / Codice fiscale'], idP: ['11 chiffres', '11 digits'], tel: '+39' },
    { c: 'PT', fr: 'Portugal', en: 'Portugal', vat: 'PT', re: /^\d{9}$/, ex: 'PT123456789', id: ['NIF / NIPC', 'NIF / NIPC'], idP: ['9 chiffres', '9 digits'], tel: '+351' },
    { c: 'AT', fr: 'Autriche', en: 'Austria', vat: 'AT', re: /^U\d{8}$/, ex: 'ATU12345678', tel: '+43' },
    { c: 'BG', fr: 'Bulgarie', en: 'Bulgaria', vat: 'BG', re: /^\d{9,10}$/, ex: 'BG123456789', tel: '+359' },
    { c: 'CY', fr: 'Chypre', en: 'Cyprus', vat: 'CY', re: /^\d{8}[A-Z]$/, ex: 'CY12345678X', tel: '+357' },
    { c: 'HR', fr: 'Croatie', en: 'Croatia', vat: 'HR', re: /^\d{11}$/, ex: 'HR12345678901', tel: '+385' },
    { c: 'DK', fr: 'Danemark', en: 'Denmark', vat: 'DK', re: /^\d{8}$/, ex: 'DK12345678', tel: '+45' },
    { c: 'EE', fr: 'Estonie', en: 'Estonia', vat: 'EE', re: /^\d{9}$/, ex: 'EE123456789', tel: '+372' },
    { c: 'FI', fr: 'Finlande', en: 'Finland', vat: 'FI', re: /^\d{8}$/, ex: 'FI12345678', tel: '+358' },
    { c: 'GR', fr: 'Grèce', en: 'Greece', vat: 'EL', re: /^\d{9}$/, ex: 'EL123456789', tel: '+30' },
    { c: 'HU', fr: 'Hongrie', en: 'Hungary', vat: 'HU', re: /^\d{8}$/, ex: 'HU12345678', tel: '+36' },
    { c: 'IE', fr: 'Irlande', en: 'Ireland', vat: 'IE', re: /^[0-9A-Z+*]{8,9}$/, ex: 'IE1234567X', tel: '+353' },
    { c: 'LV', fr: 'Lettonie', en: 'Latvia', vat: 'LV', re: /^\d{11}$/, ex: 'LV12345678901', tel: '+371' },
    { c: 'LT', fr: 'Lituanie', en: 'Lithuania', vat: 'LT', re: /^(\d{9}|\d{12})$/, ex: 'LT123456789', tel: '+370' },
    { c: 'MT', fr: 'Malte', en: 'Malta', vat: 'MT', re: /^\d{8}$/, ex: 'MT12345678', tel: '+356' },
    { c: 'PL', fr: 'Pologne', en: 'Poland', vat: 'PL', re: /^\d{10}$/, ex: 'PL1234567890', tel: '+48' },
    { c: 'CZ', fr: 'République tchèque', en: 'Czech Republic', vat: 'CZ', re: /^\d{8,10}$/, ex: 'CZ12345678', tel: '+420' },
    { c: 'RO', fr: 'Roumanie', en: 'Romania', vat: 'RO', re: /^\d{2,10}$/, ex: 'RO12345678', tel: '+40' },
    { c: 'SK', fr: 'Slovaquie', en: 'Slovakia', vat: 'SK', re: /^\d{10}$/, ex: 'SK1234567890', tel: '+421' },
    { c: 'SI', fr: 'Slovénie', en: 'Slovenia', vat: 'SI', re: /^\d{8}$/, ex: 'SI12345678', tel: '+386' },
    { c: 'SE', fr: 'Suède', en: 'Sweden', vat: 'SE', re: /^\d{12}$/, ex: 'SE123456789012', tel: '+46' },
    /* Monaco relève de la TVA française (préfixe FR). */
    { c: 'MC', fr: 'Monaco', en: 'Monaco', vat: 'FR', re: /^[0-9A-Z]{2}\d{9}$/, ex: 'FR12345678901', id: ['Numéro RCI', 'RCI number'], idP: GENP, tel: '+377' },
    /* Hors Union européenne : pas de TVA intracommunautaire, numéro de TVA facultatif. */
    { c: 'AD', fr: 'Andorre', en: 'Andorra', vat: '', tel: '+376' },
    { c: 'NO', fr: 'Norvège', en: 'Norway', vat: '', tel: '+47' },
    { c: 'GB', fr: 'Royaume-Uni', en: 'United Kingdom', vat: '', tel: '+44' },
    { c: 'CH', fr: 'Suisse', en: 'Switzerland', vat: '', tel: '+41' },
    { c: 'XX', fr: 'Autre pays', en: 'Other country', vat: '', tel: '' }
  ];
  C.forEach(function (x) { if (!x.id) { x.id = GEN; x.idP = GENP; } });
  var norm = function (s) { return String(s || '').trim().toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, ''); };
  var clean = function (v) { return String(v || '').replace(/[\s.\-]/g, '').toUpperCase(); };
  /* Retrouve un pays par code ISO, nom français ou nom anglais. Champ vide = France (comptes créés avant l'international). */
  function find(v) {
    var n = norm(v); if (!n) return C[0];
    for (var i = 0; i < C.length; i++) if (norm(C[i].c) === n || norm(C[i].fr) === n || norm(C[i].en) === n) return C[i];
    return C[C.length - 1];
  }
  function isFR(v) { return find(v).c === 'FR'; }
  function isEU(v) { var x = find(v); return !!x.vat && x.c !== 'FR' && x.c !== 'MC'; }
  /* Identifiant national : 14 chiffres en France, au moins 5 caractères alphanumériques ailleurs. */
  function idOk(country, v) {
    var x = clean(v);
    if (isFR(country)) return /^\d{14}$/.test(x);
    return x.replace(/[^0-9A-Z]/g, '').length >= 5 && x.length <= 30;
  }
  /* TVA : obligatoire et au format du pays dans l'Union européenne ; facultative ailleurs. */
  function vatRequired(country) { return !!find(country).vat; }
  function vatOk(country, v) {
    var k = find(country), x = clean(v);
    if (!k.vat) return !x || /^[A-Z0-9]{4,20}$/.test(x);
    if (x.slice(0, 2) !== k.vat) return false;
    return k.re.test(x.slice(2));
  }
  function L(country, en) {
    var k = find(country), i = en ? 1 : 0;
    return {
      id: k.id[i], idP: k.idP[i],
      vat: k.vat ? (en ? 'Intra-community VAT number' : 'N° de TVA intracommunautaire') : (en ? 'VAT number (if you have one)' : 'N° de TVA (si vous en avez un)'),
      vatP: k.ex || '', vatReq: !!k.vat,
      phoneP: k.c === 'FR' ? '06 00 00 00 00' : (k.tel ? k.tel + ' …' : (en ? 'With country code' : 'Avec l’indicatif du pays')),
      idErr: k.c === 'FR' ? (en ? 'The SIRET number must have 14 digits.' : 'Le numéro SIRET doit comporter 14 chiffres.')
        : (en ? 'Please check your company number (' + k.id[1] + ').' : 'Merci de vérifier votre numéro d’entreprise (' + k.id[0] + ').'),
      vatErr: k.vat ? (en ? 'The VAT number must look like ' + k.ex + ' for ' + k.en + '.' : 'Le numéro de TVA doit être au format ' + k.ex + ' pour ce pays (' + k.fr + ').')
        : (en ? 'Please check your VAT number.' : 'Merci de vérifier votre numéro de TVA.')
    };
  }
  /* Contrôle VIES (service de la Commission européenne) via /api/vies. Ne bloque jamais l'inscription :
     en cas de panne, le statut est « indisponible » et le commercial vérifie à la main. */
  function vies(country, v) {
    var x = clean(v);
    if (!isEU(country) && !isFR(country) && find(country).c !== 'MC') return Promise.resolve({ status: 'sans-objet' });
    if (!x) return Promise.resolve({ status: 'sans-objet' });
    var ctl = typeof AbortController !== 'undefined' ? new AbortController() : null, tm = ctl ? setTimeout(function () { ctl.abort(); }, 7000) : null;
    return fetch('/api/vies', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ vat: x }), signal: ctl ? ctl.signal : undefined })
      .then(function (r) { return r.json(); })
      .then(function (j) { if (tm) clearTimeout(tm); return { status: j && j.status ? String(j.status) : 'indisponible', name: j && j.name ? String(j.name).slice(0, 120) : '' }; })
      .catch(function () { if (tm) clearTimeout(tm); return { status: 'indisponible' }; });
  }
  /* Régime de TVA d'une commande selon le pays de facturation et le contrôle VIES du numéro de TVA.
     Mentions à faire valider par le comptable avant toute modification.
     code : fr (TVA française) · intra (livraison intracommunautaire exonérée) · intra-nv (UE, numéro non validé : TVA française)
            export (hors UE, exonérée). lang : 'fr' | 'en' | 'es'. */
  function regime(country, viesStatus, lang) {
    var k = find(country), i = lang === 'es' ? 2 : lang === 'en' ? 1 : 0, p = function (a) { return a[i]; };
    if (k.c === 'FR' || k.c === 'MC') return { code: 'fr', rate: 0.2, label: p(['TVA 20 %', 'VAT 20%', 'IVA 20 %']), note: '' };
    if (k.vat) {
      if (viesStatus === 'valide') return { code: 'intra', rate: 0, label: p(['TVA 0 % · livraison intracommunautaire', 'VAT 0% · intra-community supply', 'IVA 0 % · entrega intracomunitaria']),
        note: p(['Exonération de TVA, article 262 ter I du CGI. Numéro de TVA du client validé sur VIES.', 'VAT exempt, article 262 ter I of the French Tax Code. Customer VAT number validated on VIES.', 'Exención de IVA, artículo 262 ter I del Código General de Impuestos francés. NIF-IVA del cliente validado en VIES.']) };
      return { code: 'intra-nv', rate: 0.2, label: p(['TVA 20 %', 'VAT 20%', 'IVA 20 %']),
        note: p(['Votre numéro de TVA n’a pas pu être validé sur VIES : la TVA française s’applique. Elle est retirée à la facturation si votre numéro est validé.', 'Your VAT number could not be validated on VIES: French VAT applies. It is removed on invoicing if your number is validated.', 'Su NIF-IVA no ha podido validarse en VIES: se aplica el IVA francés. Se retira en la factura si su número queda validado.']) };
    }
    return { code: 'export', rate: 0, label: p(['TVA 0 % · exportation', 'VAT 0% · export', 'IVA 0 % · exportación']),
      note: p(['Exonération de TVA, article 262 I du CGI. Droits et taxes à l’importation à la charge du destinataire.', 'VAT exempt, article 262 I of the French Tax Code. Import duties and taxes are payable by the recipient.', 'Exención de IVA, artículo 262 I del Código General de Impuestos francés. Derechos e impuestos de importación a cargo del destinatario.']) };
  }
  /* Franco de port (montant HT de marchandises) : 5 000 € en France et à Monaco, 10 000 € dans les autres pays d'Europe
     de la liste ; « Autre pays » : pas de franco, transport toujours sur devis (null). */
  function franco(country) { var k = find(country); return k.c === 'FR' || k.c === 'MC' ? 5000 : k.c === 'XX' ? null : 10000; }
  var api = { franco: franco, regime: regime, COUNTRIES: C, find: find, isFR: isFR, isEU: isEU, idOk: idOk, vatOk: vatOk, vatRequired: vatRequired, labels: L, clean: clean, vies: vies };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.MEGI = api;
})(typeof window !== 'undefined' ? window : this);
