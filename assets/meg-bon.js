/* Bon de commande A4 : même mise en page que Commande.html (étape 2), utilisé par l'espace client. */
(function () {
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function eur(n) { return n.toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €'; }
  function fdate(iso) { try { return new Date(iso + 'T00:00:00').toLocaleDateString('fr-FR', { day: '2-digit', month: 'long', year: 'numeric' }); } catch (e) { return ''; } }
  var O = location.origin;
  function abs(u) { if (!u) return ''; if (/^(https?:|data:)/.test(u)) return u; return O + '/' + String(u).replace(/^\.?\//, ''); }
  var CSS = '*{box-sizing:border-box}body{margin:0;background:#E9EAEC;font-family:Inter,Arial,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}.pw{padding:24px 0}' +
    '.paper{width:210mm;min-height:297mm;margin:0 auto;background:#fff;color:#14171C;padding:14mm 14mm 12mm;position:relative;overflow:hidden;box-shadow:0 2px 6px rgba(0,0,0,.08),0 18px 50px rgba(20,23,28,.14);display:flex;flex-direction:column;font-size:11.5px;line-height:1.45}' +
    '.wm{position:absolute;left:0;right:0;top:42%;text-align:center;font:900 190px/1 "Inter Tight",sans-serif;color:rgba(200,40,40,.07);transform:rotate(-24deg);pointer-events:none;letter-spacing:.06em}' +
    '.p-head{display:flex;justify-content:space-between;align-items:flex-start;gap:20px}.p-band{margin:-14mm -14mm 12px;padding:8mm 14mm;background:#14171C;display:flex;justify-content:space-between;align-items:center}.p-band img{height:30px;display:block}.p-band span{color:#fff;font:600 11px "IBM Plex Mono",monospace;letter-spacing:.2em;text-transform:uppercase}' +
    '.p-seller{font-size:10.5px;color:#555C66;line-height:1.5}.p-doc{text-align:right}.p-kicker{font:600 11px "IBM Plex Mono",monospace;letter-spacing:.18em;text-transform:uppercase;color:#7A818B}.p-no{font:800 17px/1.2 "Inter Tight",sans-serif;letter-spacing:.02em;margin-top:3px}.p-date{font:500 11px "IBM Plex Mono",monospace;color:#555C66;margin-top:3px}' +
    '.p-rule{height:1px;background:#D5D8DC;margin:16px 0 18px}.p-cards{display:grid;grid-template-columns:1fr 1fr;gap:12px}.p-card{border:1px solid #D5D8DC;padding:11px 13px}.p-card.w{grid-column:span 2}.p-card h3{margin:0 0 6px;font:600 9.5px "IBM Plex Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#7A818B}.p-card p{margin:0}.p-card b{font-size:13px}' +
    '.p-sec{margin:24px 0 8px;font:600 9.5px "IBM Plex Mono",monospace;letter-spacing:.14em;text-transform:uppercase;color:#7A818B}table{width:100%;border-collapse:collapse}thead th{background:#14171C;color:#fff;font:600 9px "IBM Plex Mono",monospace;letter-spacing:.1em;text-transform:uppercase;text-align:left;padding:8px}' +
    'td{padding:11px 8px;border-bottom:1px solid #E3E5E8;vertical-align:middle;font-size:11.5px}th.r,td.r{text-align:right;white-space:nowrap}td img{width:34px;height:42px;object-fit:contain;background:#F3F4F6;display:block}td .ph{width:34px;height:42px;background:#F3F4F6}td .sm{color:#7A818B;font-size:10.5px}' +
    '.p-foot{display:grid;grid-template-columns:1fr 250px;gap:16px;margin-top:22px;align-items:start}.p-tot{border:1px solid #14171C}.p-tot div{display:flex;justify-content:space-between;padding:6px 11px;font-size:12px}.p-tot .g{background:#14171C;color:#fff;font-weight:800;font-size:15px;padding:9px 11px}.p-sum{font-size:11.5px;color:#555C66}.p-sum b{color:#14171C}' +
    '.p-line{margin-top:auto;padding-top:9px;font-size:9.5px;line-height:1.5;color:#555C66;border-top:1px solid #D5D8DC}.p-line+.p-line{margin-top:0;padding-top:2px;border-top:0}.p-line b{color:#14171C}' +
    '.cbx{display:inline-block;width:9px;height:9px;border:1.3px solid #14171C;vertical-align:-1px;margin:0 3px 0 2px;position:relative}.cbx.on:after{content:"";position:absolute;left:1.5px;top:-3px;width:3px;height:7px;border:solid #14171C;border-width:0 1.6px 1.6px 0;transform:rotate(40deg)}' +
    '.p-sign{margin-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:12px}.p-sign div{border:1px dashed #9AA0A8;height:26mm;padding:8px 11px;font-size:10px;color:#7A818B}.p-legal{margin-top:auto;padding-top:10px;border-top:1px solid #D5D8DC;font-size:9.5px;color:#7A818B;line-height:1.5;display:flex;justify-content:space-between;gap:16px}' +
    '@media print{body{background:#fff}.pw{padding:0}.paper{box-shadow:none;width:210mm;min-height:0;height:296mm;padding:12mm 13mm 10mm}.p-band{margin:-12mm -13mm 12px;padding:8mm 13mm}@page{size:A4;margin:0}}';
  function addr(a, z, c) { return esc(a) + '<br>' + esc((z || '') + ' ' + (c || '')) + (a ? '' : ''); }
  window.MEGBON = {
    doc: function (o, c) {
      var ls = o.lines || [], packs = 0, pieces = 0, miss = false, ht = 0;
      ls.forEach(function (l) { packs += l.n; pieces += l.pieces; if (l.total == null) miss = true; else ht += l.total; });
      var HT = o.ht != null ? o.ht : (miss ? null : ht), TTC = o.ttc != null ? o.ttc : (HT == null ? null : HT * 1.2);
      var test = !!o.test, rows = ls.map(function (l) {
        var unit = l.unit != null ? l.unit : (l.total != null && l.pieces ? l.total / l.pieces : null);
        return '<tr><td>' + (l.img ? '<img src="' + esc(abs(l.img)) + '" alt="">' : '<div class="ph"></div>') + '</td><td><b>' + esc(l.name) + '</b><div class="sm">' + esc(l.brand) + (l.colour ? ' · ' + esc(l.colour) : '') + '</div></td><td class="r">' + l.n + '</td><td class="r">' + l.pieces + '</td><td class="r">' + (unit == null ? '—' : eur(unit)) + '</td><td class="r"><b>' + (l.total == null ? 'sur demande' : eur(l.total)) + '</b></td></tr>';
      }).join('');
      var tel = [c.phone && 'Tél. ' + esc(c.phone), c.mobile && 'Mobile ' + esc(c.mobile)].filter(Boolean).join(' · ');
      var bill = c.baddress || c.address ? [c.baddress || c.address, c.bzip || c.zip, c.bcity || c.city] : ['', '', ''];
      return '<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Bon de commande ' + esc(o.ref) + '</title><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@500;600;800;900&family=Inter:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet"><style>' + CSS + '</style></head><body><div class="pw"><div class="paper">' + (test ? '<div class="wm">TEST</div>' : '') +
        '<div class="p-band"><img src="' + O + '/assets/logo-marque-en-gros-blanc.svg" alt="Marque en Gros"><span>Bon de commande</span></div>' +
        '<div class="p-head"><div class="p-seller">13 rue Spontini · 75116 Paris<br>+33 7 68 58 21 14 · info@marqueengros.com<br>Vente réservée aux professionnels</div><div class="p-doc"><div class="p-kicker">N° de commande</div><div class="p-no">' + esc(o.ref) + '</div><div class="p-date">Émis le ' + fdate(o.date) + '</div></div></div><div class="p-rule"></div>' +
        '<div class="p-cards"><div class="p-card"><h3>Adresse de facturation</h3><p><b>' + esc(c.company) + '</b><br>' + addr.apply(null, bill) + (c.country ? ' · ' + esc(c.country) : '') + '</p></div>' +
        '<div class="p-card"><h3>Adresse de livraison</h3><p><b>' + esc(c.company) + '</b><br>' + addr(c.address, c.zip, c.city) + (c.country ? ' · ' + esc(c.country) : '') + '</p></div>' +
        '<div class="p-card w"><h3>Identification</h3><p>' + esc(c.name) + ' · ' + esc(window.MEGV && MEGV.idLabel ? MEGV.idLabel() : 'SIRET') + ' : ' + esc(c.siret) + ' · TVA : ' + esc(c.tva) + '<br>' + tel + (tel ? ' · ' : '') + esc(c.email) + '</p></div></div>' +
        '<div class="p-sec">Détail de la commande</div><table><thead><tr><th style="width:44px"></th><th>Désignation</th><th class="r">Packs</th><th class="r">Pièces</th><th class="r">PU HT</th><th class="r">Total HT</th></tr></thead><tbody>' + rows + '</tbody></table>' +
        '<div class="p-foot"><div class="p-sum"><b>' + packs + ' pack' + (packs > 1 ? 's' : '') + '</b> · <b>' + pieces + ' pièces</b><br>Prix en euros, hors taxes, par pièce. Articles vendus par packs complets.</div><div class="p-tot"><div><span>Total HT</span><span>' + (HT == null ? 'à confirmer' : eur(HT)) + '</span></div><div><span>TVA 20 %</span><span>' + (HT == null ? '—' : eur(HT * 0.2)) + '</span></div><div class="g"><span>Total TTC</span><span>' + (TTC == null ? '—' : eur(TTC)) + '</span></div></div></div>' +
        '<div class="p-sign"><div>Bon pour accord · date, signature et cachet du client</div><div>Réservé à Marque en Gros · validation de la commande</div></div>' +
        '<div class="p-line"><span><b>Règlement</b> : paiement comptant à la commande · <i class="cbx on"></i> virement bancaire &nbsp; <i class="cbx"></i> carte bancaire (CB)</span></div>' +
        '<div class="p-line"><span><b>Livraison</b> : ' + (HT != null && HT >= 5000 ? '<b>Livraison offerte</b> (franco de port atteint)' : '<b>Franco de port dès 5 000 € HT</b>') + ' · disponibilités et délai confirmés par votre commercial à réception du bon.</span></div>' +
        '<div class="p-legal"><span>Marque en Gros · 13 rue Spontini · 75116 Paris<br>' + (test ? 'Document de démonstration : aucun engagement, tarifs et coordonnées fictifs.' : 'Vente aux professionnels uniquement.') + '</span><span style="text-align:right">' + esc(o.ref) + '<br>Page 1</span></div></div></div></body></html>';
    }
  };
})();
