/* Espace client : numéro de client, informations, historique des commandes.
   BROUILLON : les commandes sont gardées dans ce navigateur (localStorage 'meg-orders-v1').
   À brancher sur Supabase (tables clients / commandes) avant la mise en ligne. */
(function () {
  var KEY = 'meg-orders-v1', M = window.MEG; if (!M) return;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function eur(n) { return n == null ? '—' : n.toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €'; }
  function fd(iso) { try { return new Date(iso).toLocaleDateString('fr-FR', { day: '2-digit', month: '2-digit', year: 'numeric' }); } catch (e) { return ''; } }
  function hash(k) { var x = 7; for (var i = 0; i < k.length; i++) x = (x * 31 + k.charCodeAt(i)) % 100003; return x; }
  function demo() { return !!(M.demo && M.demo()); }
  function load() { try { var a = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function store(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} }
  var SAMPLE = [
    { ref: 'BC-TEST-20261104-4821', date: '2026-11-04', status: 'Livrée', ht: 3180, ttc: 3816, invoice: 'FA-2026-0412', lines: [{ brand: 'Polo Team', name: 'ANIS TEAM', colour: 'Carton assorti', n: 2, pcs: 36, pieces: 72, total: 1073.28 }, { brand: 'Redskins', name: 'MALKED', colour: 'Carton assorti', n: 3, pcs: 30, pieces: 90, total: 2106.72 }] },
    { ref: 'BC-TEST-20261118-2290', date: '2026-11-18', status: 'Expédiée', ht: 5486.4, ttc: 6583.68, invoice: 'FA-2026-0455', lines: [{ brand: 'Maison Blaggio', name: 'ATOLAL', colour: '3 coloris assortis', n: 4, pcs: 20, pieces: 80, total: 5486.4 }] },
    { ref: 'BC-TEST-20261128-7013', date: '2026-11-28', status: 'En traitement', ht: 1452, ttc: 1742.4, invoice: '', lines: [{ brand: 'Polo Team', name: 'SOFY TEAM', colour: 'Carton assorti', n: 1, pcs: 36, pieces: 36, total: 536.4 }, { brand: 'Kaporal', name: 'Jean', colour: '', n: 2, pcs: 12, pieces: 24, total: 915.6 }] }
  ];
  var A = window.MEGACC = {
    orders: function () { var a = load().filter(function (o) { return !!o.test === demo(); }); if (demo()) a = a.concat(SAMPLE); return a.sort(function (x, y) { return String(y.date).localeCompare(String(x.date)); }); },
    addOrder: function (o) { var a = load(); a.push(o); store(a); },
    customerNo: function () { var e = (M.email && M.email()) || ''; return 'MEG-' + String(100000 + hash(e.toLowerCase())).slice(-6); },
    client: function () { return demo() && M.demoClient ? M.demoClient() : { email: M.email() || '', name: '', company: '', phone: '', siret: '', tva: '', address: '', zip: '', city: '' }; }
  };
  var ST = { 'En traitement': ['#B45309', '#FEF3C7'], 'Confirmée': ['#1D4ED8', '#DBEAFE'], 'Expédiée': ['#6D28D9', '#EDE9FE'], 'Livrée': ['#15803D', '#DCFCE7'] };
  var I_BC = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>';
  var I_FA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/></svg>';
  var CSS = '#meg-account{font-family:Inter,sans-serif;color:#0E1116}#meg-account *{box-sizing:border-box}' +
    '.ac-top{background:#F2F3F4;border-bottom:1px solid #E3E5E8;padding:44px 0 40px}.ac-top .in{display:flex;flex-wrap:wrap;gap:20px 32px;align-items:flex-end;justify-content:space-between}' +
    '.ac-k{font:500 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6B727C}.ac-top h1{margin:8px 0 12px;font:900 clamp(30px,3.6vw,46px)/1 "Inter Tight",sans-serif;letter-spacing:-.04em;text-transform:uppercase}' +
    '.ac-chips{display:flex;flex-wrap:wrap;gap:10px}.ac-chip{display:inline-flex;align-items:center;gap:8px;padding:7px 12px;background:#fff;border:1px solid #D9DCE0;border-radius:2px;font:500 12px "IBM Plex Mono",monospace;letter-spacing:.04em}.ac-chip b{font-weight:700}.ac-chip i{width:7px;height:7px;border-radius:50%;background:#15803D}' +
    '.ac-out{min-height:42px;padding:0 20px;background:#fff;color:#0E1116;border:1px solid #D9DCE0;border-radius:2px;font:600 14px Inter,sans-serif;cursor:pointer}' +
    '.ac-wrap{padding-top:40px;padding-bottom:96px;display:flex;flex-direction:column;gap:28px}.ac-g{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:28px}' +
    '.ac-card{border:1px solid #E3E5E8;border-radius:2px;background:#fff}.ac-card h2{margin:0;padding:20px 24px;border-bottom:1px solid #ECEDEF;font:800 18px "Inter Tight",sans-serif;letter-spacing:-.02em;text-transform:uppercase;display:flex;justify-content:space-between;align-items:center;gap:12px}' +
    '.ac-card h2 a{font:600 12px Inter,sans-serif;letter-spacing:0;text-transform:none;color:#D3201B;text-decoration:none}' +
    '.ac-info{display:grid;grid-template-columns:1fr 1fr;gap:18px 24px;padding:22px 24px}.ac-info div{display:flex;flex-direction:column;gap:4px;min-width:0}.ac-info .w{grid-column:span 2}.ac-info span{font:500 10.5px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8A9099}.ac-info b{font-weight:600;font-size:14.5px;overflow-wrap:anywhere}' +
    '.ac-st{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:#ECEDEF;border-radius:0 0 2px 2px;overflow:hidden}.ac-st div{background:#fff;padding:22px 24px;display:flex;flex-direction:column;gap:6px}.ac-st span{font:500 10.5px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8A9099}.ac-st b{font:900 28px "Inter Tight",sans-serif;letter-spacing:-.03em}' +
    '.ac-t{width:100%;border-collapse:collapse;font-size:14px}.ac-t th{padding:12px 16px;text-align:left;font:500 10.5px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8A9099;border-bottom:1px solid #ECEDEF;white-space:nowrap}.ac-t td{padding:16px;border-bottom:1px solid #ECEDEF;vertical-align:middle}.ac-t tr.d td{background:#F8F9FA;padding:0}' +
    '.ac-t .r{font:600 13px "IBM Plex Mono",monospace;white-space:nowrap}.ac-t .n{text-align:right;font-weight:700;white-space:nowrap}.ac-pill{display:inline-block;padding:4px 10px;border-radius:99px;font:600 12px Inter,sans-serif;white-space:nowrap}' +
    '.ac-ic{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border:1px solid #D9DCE0;border-radius:2px;background:#fff;color:#0E1116;cursor:pointer;padding:0}.ac-ic:hover{border-color:#0E1116}.ac-ic[disabled]{opacity:.3;cursor:default;border-style:dashed}' +
    '.ac-more{min-height:34px;padding:0 14px;background:#0E1116;color:#fff;border:0;border-radius:2px;font:600 12.5px Inter,sans-serif;cursor:pointer;white-space:nowrap}' +
    '.ac-dl{padding:16px 24px 20px;display:flex;flex-direction:column;gap:10px}.ac-dl .l{display:flex;justify-content:space-between;gap:16px;font-size:13.5px;padding-bottom:10px;border-bottom:1px dashed #E3E5E8}.ac-dl .l small{display:block;color:#6B727C;margin-top:2px}' +
    '.ac-dl .ft{display:flex;gap:10px;flex-wrap:wrap;padding-top:4px}.ac-dl .ft button{min-height:36px;padding:0 14px;border:1px solid #0E1116;border-radius:2px;background:#fff;font:600 13px Inter,sans-serif;cursor:pointer;display:inline-flex;align-items:center;gap:8px}' +
    '.ac-empty{padding:40px 24px;text-align:center;color:#6B727C;font-size:14.5px}.ac-empty a{display:inline-block;margin-top:14px;padding:12px 22px;background:#D3201B;color:#fff;text-decoration:none;font-weight:600;border-radius:2px}' +
    '.ac-note{font-size:12px;color:#8A9099;padding:0 4px}@media(max-width:600px){.ac-t th,.ac-t td{padding:12px 8px}.ac-more{padding:0 9px;font-size:11.5px}.ac-ic{width:30px;height:30px}.ac-info{grid-template-columns:1fr}.ac-info .w{grid-column:span 1}}@media(max-width:900px){.ac-g{grid-template-columns:1fr}.ac-t .hm{display:none}.ac-card.tb{overflow-x:auto}}';
  var open = {}, mounted = false;
  function bonHtml(o) {
    var c = A.client(), L = (o.lines || []).map(function (l) { return '<tr><td>' + esc(l.brand + ' ' + l.name + (l.colour ? ' (' + l.colour + ')' : '')) + '</td><td style="text-align:right">' + l.n + ' × ' + l.pcs + ' = ' + l.pieces + '</td><td style="text-align:right">' + (l.total == null ? 'sur demande' : eur(l.total) + ' HT') + '</td></tr>'; }).join('');
    return '<!doctype html><meta charset="utf-8"><title>Bon de commande ' + esc(o.ref) + '</title><style>body{font:14px Inter,Arial,sans-serif;margin:40px;color:#0E1116}h1{font-size:22px;text-transform:uppercase;margin:0 0 4px}table{width:100%;border-collapse:collapse;margin-top:20px}td,th{padding:9px 6px;border-bottom:1px solid #ddd;text-align:left}small{color:#666}.t{text-align:right;margin-top:18px;font-size:15px}</style><h1>Bon de commande</h1><small>' + esc(o.ref) + ' · ' + fd(o.date) + (o.test ? ' · TEST' : '') + '</small><p><b>' + esc(c.company) + '</b><br>' + esc(c.name) + '<br>SIRET ' + esc(c.siret) + ' · TVA ' + esc(c.tva) + '<br>Livraison : ' + esc(c.address) + ', ' + esc(c.zip) + ' ' + esc(c.city) + '</p><table><tr><th>Article</th><th style="text-align:right">Packs · pièces</th><th style="text-align:right">Montant</th></tr>' + L + '</table><div class="t"><b>Total HT ' + eur(o.ht) + '</b> · TTC ' + eur(o.ttc) + '</div><p><small>Marque en Gros · Maison des Marques · Réservé aux professionnels · Franco de port dès 5 000 € HT</small></p><script>window.onload=function(){window.print()}<\/script>';
  }
  function html() {
    var c = A.client(), os = A.orders(), tot = os.reduce(function (t, o) { return t + (o.ttc || 0); }, 0);
    var h = '<style>' + CSS + '</style><div class="ac-top"><div class="meg-wrap in"><div><span class="ac-k">Espace client</span><h1>' + esc(c.company || 'Mon compte') + '</h1><div class="ac-chips"><span class="ac-chip">N° client <b>' + A.customerNo() + '</b></span><span class="ac-chip"><i></i>Compte pro validé</span></div></div><button class="ac-out" data-ac="out">Se déconnecter</button></div></div>';
    h += '<div class="meg-wrap ac-wrap"><div class="ac-g"><section class="ac-card"><h2>Mes informations<a href="Contact.dc.html">Demander une modification</a></h2><div class="ac-info">' +
      [['Société', c.company, 1], ['Contact', c.name], ['E-mail', c.email], ['Téléphone', c.phone], ['SIRET', c.siret], ['N° TVA intracom.', c.tva], ['Adresse de livraison', [c.address, ((c.zip || '') + ' ' + (c.city || '')).trim()].filter(Boolean).join(', '), 1]].map(function (x) { return '<div class="' + (x[2] ? 'w' : '') + '"><span>' + x[0] + '</span><b>' + (esc(x[1]) || '—') + '</b></div>'; }).join('') +
      '</div></section><section class="ac-card"><h2>En un coup d’œil</h2><div class="ac-st"><div><span>Commandes</span><b>' + os.length + '</b></div><div><span>Total TTC cumulé</span><b>' + eur(tot) + '</b></div><div><span>En cours</span><b>' + os.filter(function (o) { return o.status !== 'Livrée'; }).length + '</b></div><div><span>Franco de port</span><b style="font-size:20px">dès 5 000 € HT</b></div></div></section></div>';
    h += '<section class="ac-card tb"><h2>Historique des commandes<a href="Collection.dc.html">Nouvelle commande →</a></h2>';
    if (!os.length) h += '<div class="ac-empty">Vous n’avez pas encore passé de commande.<br><a href="Collection.dc.html">Découvrir le catalogue</a></div>';
    else {
      h += '<table class="ac-t"><thead><tr><th>Référence</th><th class="hm">Date</th><th>Statut</th><th class="n" style="text-align:right">Total TTC</th><th>Bon</th><th>Facture</th><th></th></tr></thead><tbody>';
      os.forEach(function (o) {
        var s = ST[o.status] || ['#545B66', '#ECEDEF'], op = !!open[o.ref];
        h += '<tr><td class="r">' + esc(o.ref) + '</td><td class="hm">' + fd(o.date) + '</td><td><span class="ac-pill" style="color:' + s[0] + ';background:' + s[1] + '">' + esc(o.status) + '</span></td><td class="n">' + eur(o.ttc) + '</td>' +
          '<td><button class="ac-ic" data-ac="bon" data-r="' + esc(o.ref) + '" title="Bon de commande" aria-label="Bon de commande ' + esc(o.ref) + '">' + I_BC + '</button></td>' +
          '<td><button class="ac-ic" data-ac="fa" data-r="' + esc(o.ref) + '" title="' + (o.invoice ? 'Facture ' + esc(o.invoice) : 'Facture disponible après expédition') + '" aria-label="Facture"' + (o.invoice ? '' : ' disabled') + '>' + I_FA + '</button></td>' +
          '<td style="text-align:right"><button class="ac-more" data-ac="more" data-r="' + esc(o.ref) + '" aria-expanded="' + op + '">' + (op ? 'Masquer' : 'Voir le détail') + '</button></td></tr>';
        if (op) h += '<tr class="d"><td colspan="7"><div class="ac-dl">' + (o.lines || []).map(function (l) { return '<div class="l"><div><b>' + esc(l.name) + '</b> · ' + esc(l.brand) + '<small>' + (l.colour ? esc(l.colour) + ' · ' : '') + l.n + ' pack' + (l.n > 1 ? 's' : '') + ' × ' + l.pcs + ' = ' + l.pieces + ' pièces</small></div><b>' + (l.total == null ? 'sur demande' : eur(l.total) + ' HT') + '</b></div>'; }).join('') +
          '<div class="ft"><button data-ac="bon" data-r="' + esc(o.ref) + '">' + I_BC + ' Bon de commande</button>' + (o.invoice ? '<button data-ac="fa" data-r="' + esc(o.ref) + '">' + I_FA + ' Facture ' + esc(o.invoice) + '</button>' : '') + '</div></div></td></tr>';
      });
      h += '</tbody></table>';
    }
    h += '</section><p class="ac-note">' + (demo() ? 'Données de démonstration. ' : '') + 'Le suivi détaillé et les factures seront reliés à votre compte à la mise en ligne.</p></div>';
    return h;
  }
  function render() { var el = document.getElementById('meg-account'); if (el) el.innerHTML = html(); }
  function tick() {
    var el = document.getElementById('meg-account'); if (!el) return;
    var on = !!(M.hasSession && M.hasSession());
    document.documentElement.classList.toggle('meg-acc', on);
    if (on && !el._m) { el._m = 1; render(); el.addEventListener('click', clk); }
    if (!on && el._m) { el._m = 0; el.innerHTML = ''; }
  }
  function clk(e) {
    var b = e.target.closest('[data-ac]'); if (!b || b.disabled) return;
    var a = b.getAttribute('data-ac'), r = b.getAttribute('data-r'), o = A.orders().filter(function (x) { return x.ref === r; })[0];
    if (a === 'out') { try { M.signOut(); } catch (x) {} setTimeout(function () { location.reload(); }, 300); }
    else if (a === 'more') { open[r] = !open[r]; render(); }
    else if (a === 'bon' && o) { var w = window.open('', '_blank'); if (w) { w.document.write(bonHtml(o)); w.document.close(); } }
    else if (a === 'fa' && o) { var w2 = window.open('', '_blank'); if (w2) { w2.document.write('<meta charset="utf-8"><title>Facture ' + esc(o.invoice) + '</title><body style="font:15px Inter,Arial;margin:48px"><h2>Facture ' + esc(o.invoice) + '</h2><p>Commande ' + esc(o.ref) + '. Le PDF de la facture sera disponible ici à la mise en ligne.</p>'); w2.document.close(); } }
  }
  setInterval(tick, 500); tick();
})();
