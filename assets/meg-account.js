/* Espace client : numéro de client, informations, historique des commandes.
   BROUILLON : les commandes sont gardées dans ce navigateur (localStorage 'meg-orders-v1').
   À brancher sur Supabase (tables clients / commandes) avant la mise en ligne. */
(function () {
  var KEY = 'meg-orders-v1', EK = 'meg-acc-edit-v1', M = window.MEG; if (!M) return;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function eur(n) { return n == null ? '—' : n.toFixed(2).replace('.', ',').replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + ' €'; }
  function fd(iso) { try { return new Date(iso).toLocaleDateString('fr-FR', { day: '2-digit', month: '2-digit', year: 'numeric' }); } catch (e) { return ''; } }
  function hash(k) { var x = 7; for (var i = 0; i < k.length; i++) x = (x * 31 + k.charCodeAt(i)) % 100003; return x; }
  function demo() { return !!(M.demo && M.demo()); }
  function load() { try { var a = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function edits() { try { return JSON.parse(localStorage.getItem(EK) || '{}') || {}; } catch (e) { return {}; } }
  function store(a) { try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} }
  var SAMPLE = [
    { ref: 'BC-TEST-20261104-4821', date: '2026-11-04', status: 'Livrée', ht: 3180, ttc: 3816, invoice: 'FA-2026-0412', lines: [{ brand: 'Polo Team', name: 'ANIS TEAM', img: './assets/pt-anis-noir-face.webp', colour: 'Carton assorti', n: 2, pcs: 36, pieces: 72, total: 1073.28 }, { brand: 'Redskins', name: 'MALKED', img: './assets/12a946b35eb483518b447c09194588ff.webp', colour: 'Carton assorti', n: 3, pcs: 30, pieces: 90, total: 2106.72 }] },
    { ref: 'BC-TEST-20261118-2290', date: '2026-11-18', status: 'Expédiée', ht: 5486.4, ttc: 6583.68, invoice: 'FA-2026-0455', lines: [{ brand: 'Maison Blaggio', name: 'ATOLAL', img: './assets/bl-atolal-noir-face.webp', colour: '3 coloris assortis', n: 4, pcs: 20, pieces: 80, total: 5486.4 }] },
    { ref: 'BC-TEST-20261128-7013', date: '2026-11-28', status: 'En traitement', ht: 1452, ttc: 1742.4, invoice: '', lines: [{ brand: 'Polo Team', name: 'SOFY TEAM', img: './assets/pt-sofy-noir-face.webp', colour: 'Carton assorti', n: 1, pcs: 36, pieces: 36, total: 536.4 }, { brand: 'Kaporal', name: 'Jean', colour: '', n: 2, pcs: 12, pieces: 24, total: 915.6 }] }
  ];
  var A = window.MEGACC = {
    orders: function () { var a = load().filter(function (o) { return !!o.test === demo(); }); if (demo()) a = a.concat(SAMPLE); return a.sort(function (x, y) { return String(y.date).localeCompare(String(x.date)); }); },
    addOrder: function (o) { var a = load(); a.push(o); store(a); },
    customerNo: function () { var e = (M.email && M.email()) || ''; return 'MEG-' + String(100000 + hash(e.toLowerCase())).slice(-6); },
    client: function () {
      var base = demo() && M.demoClient ? M.demoClient() : { email: M.email() || '', name: '', company: '', phone: '', mobile: '', siret: '', tva: '', address: '', zip: '', city: '', baddress: '', bzip: '', bcity: '', country: 'France' };
      var c = {}; for (var k in base) c[k] = base[k];
      if (!demo() && prof) { ['name', 'company', 'siret', 'tva', 'phone', 'mobile', 'address', 'zip', 'city'].forEach(function (f) { if (prof[f] && !c[f]) c[f] = prof[f]; }); var mp = { address: 'delivery_address', zip: 'delivery_zip', city: 'delivery_city', baddress: 'billing_address', bzip: 'billing_zip', bcity: 'billing_city', country: 'country' }; for (var mk in mp) { if (prof[mp[mk]] && (!c[mk] || mk === 'country')) c[mk] = prof[mp[mk]]; } var ch = (prof.details && prof.details.champs) || {}; for (var q in ch) { if (/^(address|adresse)$/i.test(q) && !c.address) c.address = ch[q]; } }
      var ed = edits()[(c.email || '').toLowerCase()] || {}; for (var j in ed) c[j] = ed[j];
      if (!c.baddress) { c.baddress = c.address; c.bzip = c.zip; c.bcity = c.city; }
      return c;
    },
    saveEdit: function (patch) { var all = edits(), k = ((M.email && M.email()) || '').toLowerCase(); all[k] = Object.assign(all[k] || {}, patch); try { localStorage.setItem(EK, JSON.stringify(all)); } catch (e) {} }
  };
  var ST = { 'En traitement': ['#B45309', '#FEF3C7'], 'Confirmée': ['#1D4ED8', '#DBEAFE'], 'Expédiée': ['#6D28D9', '#EDE9FE'], 'Livrée': ['#15803D', '#DCFCE7'] };
  var I_BC = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/></svg>';
  var I_FA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/></svg>';
  var I_WA = '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.3c-.2.6-1.300 1.200-1.800 1.200-.5.1-1 .2-3.300-.7-2.800-1.200-4.600-4-4.700-4.200-.1-.2-1.100-1.500-1.100-2.800s.7-2 1-2.300c.2-.3.500-.3.700-.3h.5c.2 0 .4 0 .6.500l.8 2c.1.1.1.3 0 .5l-.4.600-.4.500c-.1.1-.3.300-.1.600.2.300.8 1.300 1.700 2.100 1.200 1 2.100 1.300 2.400 1.500.3.100.5.100.6-.1l.9-1.100c.2-.3.400-.2.700-.1l1.900.9c.3.100.5.200.5.300.1.200.1.700-.1 1.300z"/></svg>';
  var CSS = '#meg-account{font-family:Inter,sans-serif;color:#0E1116}#meg-account *{box-sizing:border-box}' +
    '.ac-top{background:#F2F3F4;border-bottom:1px solid #E3E5E8;padding:44px 0 40px}.ac-top .in{display:flex;flex-wrap:wrap;gap:20px 32px;align-items:flex-end;justify-content:space-between}' +
    '.ac-k{font:500 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6B727C}.ac-top h1{margin:8px 0 12px;font:700 clamp(28px,3.4vw,42px)/1.05 "Inter Tight",sans-serif;letter-spacing:-.01em;text-transform:uppercase}' +
    '.ac-chips{display:flex;flex-wrap:wrap;gap:10px}.ac-chip{display:inline-flex;align-items:center;gap:8px;padding:7px 12px;background:#fff;border:1px solid #D9DCE0;border-radius:2px;font:500 12px "IBM Plex Mono",monospace;letter-spacing:.04em}.ac-chip b{font-weight:700}.ac-chip i{width:7px;height:7px;border-radius:50%;background:#15803D}' +
    '.ac-out{min-height:42px;padding:0 20px;background:#fff;color:#0E1116;border:1px solid #D9DCE0;border-radius:2px;font:600 14px Inter,sans-serif;cursor:pointer}' +
    '.ac-wrap{padding-top:40px;padding-bottom:96px;display:grid;grid-template-columns:240px minmax(0,1fr);gap:36px;align-items:start}.ac-main{display:flex;flex-direction:column;gap:20px;min-width:0}' +
    '.ac-side,.ac-main{min-width:0}.ac-side{position:sticky;top:96px;display:flex;flex-direction:column;gap:16px}.ac-svc{border:1px solid #E3E5E8;border-radius:2px;background:#fff;padding:18px;display:flex;flex-direction:column;gap:6px}.ac-svc span{font:500 10.5px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#8A9099}.ac-tel{font:800 19px "Inter Tight",sans-serif;color:#0E1116;text-decoration:none;letter-spacing:-.01em}.ac-wa{margin-top:8px;display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:42px;background:#25D366;color:#fff;font:600 14px Inter,sans-serif;text-decoration:none;border-radius:2px}.ac-wa:hover{background:#1EBE5A}.ac-nav{display:flex;flex-direction:column;border:1px solid #E3E5E8;border-radius:2px;background:#fff}.ac-nav a{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:15px 18px;font:600 14px Inter,sans-serif;color:#3B424C;text-decoration:none;border-left:3px solid transparent;border-bottom:1px solid #ECEDEF}.ac-nav a:last-child{border-bottom:0}.ac-nav a:hover{background:#F8F9FA}.ac-nav a.on{color:#0E1116;border-left-color:#D3201B;background:#F8F9FA}.ac-nav em{font:600 11px "IBM Plex Mono",monospace;font-style:normal;background:#ECEDEF;border-radius:99px;padding:2px 8px}' +
    '.ac-lk{font:600 12px Inter,sans-serif;letter-spacing:0;text-transform:none;color:#D3201B;background:none;border:0;cursor:pointer;padding:0}.ac-act{display:flex;gap:10px;padding:0 24px 22px}.ac-ghost{min-height:34px;padding:0 14px;background:#fff;border:1px solid #D9DCE0;border-radius:2px;font:600 12.5px Inter,sans-serif;cursor:pointer}' +
    '.ac-info input{min-height:40px;padding:0 12px;border:1px solid #D9DCE0;border-radius:2px;font:500 14.5px Inter,sans-serif;width:100%}.ac-info .ad small{font-size:12px;color:#8A9099}.ac-info .ad small a{color:#D3201B}' +
    '.ac-ask{margin:0 24px 24px;padding:18px;background:#F8F9FA;border:1px solid #E3E5E8}.ac-ask p{margin:6px 0 12px;font-size:13px;color:#545B66}.ac-ask textarea{width:100%;padding:10px 12px;border:1px solid #D9DCE0;border-radius:2px;font:14px Inter,sans-serif;margin-bottom:12px}.ac-ask .ac-act{padding:0}' +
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
    '.ac-note{font-size:12px;color:#8A9099;padding:0 4px}@media(max-width:600px){.ac-t .hs{display:none}.ac-t th,.ac-t td{padding:12px 5px!important}.ac-more{padding:0 8px!important;font-size:11px!important}.ac-t .n{font-size:13px}.ac-card h2{padding:16px}.ac-t .r{font-size:11px;white-space:normal;word-break:break-all}.ac-pill{font-size:11px;padding:3px 7px}.ac-t th,.ac-t td{padding:12px 8px}.ac-more{padding:0 9px;font-size:11.5px}.ac-ic{width:30px;height:30px}.ac-info{grid-template-columns:1fr}.ac-info .w{grid-column:span 1}}@media(max-width:900px){.ac-wrap{grid-template-columns:minmax(0,1fr);gap:20px;padding-top:24px}.ac-side{position:static}.ac-nav{flex-direction:row;overflow-x:auto}.ac-nav a{white-space:nowrap;border-left:0;border-bottom:3px solid transparent;border-right:1px solid #ECEDEF;padding:14px 16px}.ac-nav a.on{border-bottom-color:#D3201B}.ac-t .hm{display:none}.ac-card.tb{overflow-x:auto}}';
  var open = {}, mounted = false;
  function bonHtml(o) { return window.MEGBON ? window.MEGBON.doc(Object.assign({}, o, { test: o.test || demo() }), A.client()) + '<script>window.addEventListener("load",function(){setTimeout(function(){window.print()},700)})<\/script>' : ''; }
  var sec = 'infos', editing = false, asking = false, askMsg = '', approved = null, prof = null;
  function secFromHash() { var h = (location.hash || '').replace('#', ''); if (h === 'infos' || h === 'commandes' || h === 'apercu') sec = h; }
  function row(l, v, w) { return '<div class="' + (w ? 'w' : '') + '"><span>' + l + '</span><b>' + (esc(v) || '—') + '</b></div>'; }
  function inp(k, l, v, w) { return '<div class="' + (w ? 'w' : '') + '"><span>' + l + '</span><input data-ef="' + k + '" value="' + esc(v) + '" autocomplete="off"></div>'; }
  function adr(a, z, c) { return [a, ((z || '') + ' ' + (c || '')).trim()].filter(Boolean).join(', '); }
  function secInfos(c) {
    var h = '<section class="ac-card"><h2>Mes informations' + (editing ? '' : '<button class="ac-lk" data-ac="edit">Modifier</button>') + '</h2>';
    if (editing) {
      h += '<div class="ac-info">' + inp('name', 'Contact', c.name) + inp('phone', 'Téléphone fixe', c.phone) + inp('mobile', 'Téléphone mobile', c.mobile) + '<div></div>' +
        '<div class="w"><span>Adresse de livraison</span></div>' + inp('address', 'Adresse', c.address, 1) + inp('zip', 'Code postal', c.zip) + inp('city', 'Ville', c.city) + '</div>' +
        '<div class="ac-act"><button class="ac-more" data-ac="save">Enregistrer</button><button class="ac-ghost" data-ac="cancel">Annuler</button></div>';
    } else {
      h += '<div class="ac-info">' + row('Société', c.company, 1) + row('Contact', c.name) + row('E-mail', c.email) + row('Téléphone fixe', c.phone) + row('Téléphone mobile', c.mobile) + row('SIRET', c.siret) + row('N° TVA intracom.', c.tva) + '<div></div>' +
        '<div class="w ad"><span>Adresse de livraison</span><b>' + (esc(adr(c.address, c.zip, c.city)) || '—') + '</b><small>Modifiable directement.</small></div>' +
        '<div class="w ad"><span>Adresse de facturation</span><b>' + (esc(adr(c.baddress, c.bzip, c.bcity)) || '—') + '</b><small>Validée par notre équipe : <a href="#" data-ac="ask">demander une modification</a>.</small></div></div>';
      if (asking) h += '<div class="ac-ask"><b>Demande de modification</b><p>Adresse de facturation, société, SIRET, TVA ou e-mail : précisez le changement, nous le validons sous 48 h et mettons votre compte à jour.</p><textarea data-ask rows="4" placeholder="Ex. : nouvelle adresse de facturation, 5 rue …">' + esc(askMsg) + '</textarea><div class="ac-act"><button class="ac-more" data-ac="send">Envoyer la demande</button><button class="ac-ghost" data-ac="cancel">Annuler</button></div></div>';
    }
    return h + '</section>';
  }
  function secStats(os) {
    var tot = os.reduce(function (t, o) { return t + (o.ttc || 0); }, 0);
    return '<section class="ac-card"><h2>En un coup d’œil</h2><div class="ac-st"><div><span>Commandes</span><b>' + os.length + '</b></div><div><span>Total TTC cumulé</span><b>' + eur(tot) + '</b></div><div><span>En cours</span><b>' + os.filter(function (o) { return o.status !== 'Livrée'; }).length + '</b></div><div><span>Franco de port</span><b style="font-size:20px">dès 5 000 € HT</b></div></div></section>';
  }
  function secOrders(os) {
    var h = '<section class="ac-card tb"><h2>Historique des commandes<a href="Collection.dc.html">Nouvelle commande →</a></h2>';
    if (!os.length) return h + '<div class="ac-empty">Vous n’avez pas encore passé de commande.<br><a href="Collection.dc.html">Découvrir le catalogue</a></div></section>';
    h += '<table class="ac-t"><thead><tr><th>Référence</th><th class="hm">Date</th><th>Statut</th><th class="n" style="text-align:right">Total TTC</th><th class="hs">Bon</th><th class="hs">Facture</th><th></th></tr></thead><tbody>';
    os.forEach(function (o) {
      var s = ST[o.status] || ['#545B66', '#ECEDEF'], op = !!open[o.ref];
      h += '<tr><td class="r">' + esc(o.ref) + '</td><td class="hm">' + fd(o.date) + '</td><td><span class="ac-pill" style="color:' + s[0] + ';background:' + s[1] + '">' + esc(o.status) + '</span></td><td class="n">' + eur(o.ttc) + '</td>' +
        '<td class="hs"><button class="ac-ic" data-ac="bon" data-r="' + esc(o.ref) + '" title="Bon de commande" aria-label="Bon de commande ' + esc(o.ref) + '">' + I_BC + '</button></td>' +
        '<td class="hs"><button class="ac-ic" data-ac="fa" data-r="' + esc(o.ref) + '" title="' + (o.invoice ? 'Facture ' + esc(o.invoice) : 'Facture disponible après expédition') + '" aria-label="Facture"' + (o.invoice ? '' : ' disabled') + '>' + I_FA + '</button></td>' +
        '<td style="text-align:right"><button class="ac-more" data-ac="more" data-r="' + esc(o.ref) + '" aria-expanded="' + op + '">' + (op ? 'Masquer' : 'Voir le détail') + '</button></td></tr>';
      if (op) h += '<tr class="d"><td colspan="7"><div class="ac-dl">' + (o.lines || []).map(function (l) { return '<div class="l"><div><b>' + esc(l.name) + '</b> · ' + esc(l.brand) + '<small>' + (l.colour ? esc(l.colour) + ' · ' : '') + l.n + ' pack' + (l.n > 1 ? 's' : '') + ' × ' + l.pcs + ' = ' + l.pieces + ' pièces</small></div><b>' + (l.total == null ? 'sur demande' : eur(l.total) + ' HT') + '</b></div>'; }).join('') +
        '<div class="ft"><button data-ac="bon" data-r="' + esc(o.ref) + '">' + I_BC + ' Bon de commande</button>' + (o.invoice ? '<button data-ac="fa" data-r="' + esc(o.ref) + '">' + I_FA + ' Facture ' + esc(o.invoice) + '</button>' : '') + '</div></div></td></tr>';
    });
    return h + '</tbody></table></section>';
  }
  function html() {
    secFromHash();
    var c = A.client(), os = A.orders();
    var nav = [['infos', 'Mes informations'], ['commandes', 'Historique des commandes'], ['apercu', 'En un coup d’œil']].map(function (x) { return '<a href="#' + x[0] + '" data-ac="nav" data-s="' + x[0] + '" class="' + (sec === x[0] ? 'on' : '') + '">' + x[1] + (x[0] === 'commandes' ? '<em>' + os.length + '</em>' : '') + '</a>'; }).join('');
    var h = '<style>' + CSS + '</style><div class="ac-top"><div class="meg-wrap in"><div><span class="ac-k">Espace client</span><h1>' + esc(c.company || 'Mon compte') + '</h1><div class="ac-chips"><span class="ac-chip">N° client <b>' + A.customerNo() + '</b></span>' + (approved === true ? '<span class="ac-chip"><i></i>Compte pro validé</span>' : approved === false ? '<span class="ac-chip"><i></i>Validation en cours (48 h ouvrées)</span>' : '') + '</div></div><button class="ac-out" data-ac="out">Se déconnecter</button></div></div>';
    h += '<div class="meg-wrap ac-wrap"><aside class="ac-side"><nav class="ac-nav" aria-label="Espace client">' + nav + '</nav><div class="ac-svc"><span>Service client</span><a class="ac-tel" href="tel:+33768582114">+33 7 68 58 21 14</a><a class="ac-wa" href="https://wa.me/33768582114?text=' + encodeURIComponent('Bonjour, client ' + A.customerNo() + ' : ') + '" target="_blank" rel="noopener">' + I_WA + 'Écrire sur WhatsApp</a></div></aside><div class="ac-main">' + (sec === 'infos' ? secInfos(c) : sec === 'commandes' ? secOrders(os) : secStats(os)) + '<p class="ac-note">' + (demo() ? 'Données de démonstration. ' : '') + 'Le suivi détaillé et les factures seront reliés à votre compte à la mise en ligne.</p></div></div>';
    return h;
  }
  function render() { var el = document.getElementById('meg-account'); if (el) el.innerHTML = html(); }
  function tick() {
    var el = document.getElementById('meg-account'); if (!el) return;
    var on = !!(M.hasSession && M.hasSession());
    document.documentElement.classList.toggle('meg-acc', on);
    if (on && !el._m) { el._m = 1; approved = demo() ? true : null; render(); el.addEventListener('click', clk); if (!demo() && M.isApproved) M.isApproved().then(function (v) { approved = v; render(); }); if (!demo() && M.profileMeta) M.profileMeta().then(function (m) { if (m) { prof = m; render(); } }); }
    if (!on && el._m) { el._m = 0; el.innerHTML = ''; }
  }
  function clk(e) {
    var b = e.target.closest('[data-ac]'); if (!b || b.disabled) return;
    var a = b.getAttribute('data-ac'), r = b.getAttribute('data-r'), o = A.orders().filter(function (x) { return x.ref === r; })[0];
    if (a === 'nav') { e.preventDefault(); sec = b.getAttribute('data-s'); editing = asking = false; try { history.replaceState(null, '', '#' + sec); } catch (x) {} render(); return; }
    if (a === 'edit') { editing = true; render(); return; }
    if (a === 'cancel') { editing = asking = false; render(); return; }
    if (a === 'ask') { e.preventDefault(); asking = true; render(); return; }
    if (a === 'save') { var p = {}; Array.prototype.forEach.call(document.querySelectorAll('#meg-account [data-ef]'), function (i) { p[i.getAttribute('data-ef')] = i.value.trim(); }); A.saveEdit(p); editing = false; render(); return; }
    if (a === 'send') { var t = document.querySelector('#meg-account [data-ask]'), m = t ? t.value.trim() : ''; if (!m) return; var c = A.client(); b.disabled = true; b.textContent = 'Envoi…';
      (window.MEGFORM ? window.MEGFORM.send('contact', { email: c.email, name: c.name, company: c.company, phone: c.phone, lang: 'fr', page: 'Espace client', subject: (demo() ? 'TEST – ' : '') + 'Demande de modification · client ' + A.customerNo(), message: 'Client ' + A.customerNo() + ' · ' + c.company + '\n\n' + m }) : Promise.resolve({ ok: false })).then(function (r) { asking = false; askMsg = ''; render(); var n = document.querySelector('#meg-account .ac-note'); if (n) n.textContent = r.ok ? 'Demande envoyée : nous revenons vers vous sous 48 h.' : 'L’envoi a échoué, réessayez ou contactez-nous.'; }); return; }
    if (a === 'out') { try { M.signOut(); } catch (x) {} setTimeout(function () { location.reload(); }, 300); }
    else if (a === 'more') { open[r] = !open[r]; render(); }
    else if (a === 'bon' && o) { var w = window.open('', '_blank'); if (w) { w.document.write(bonHtml(o)); w.document.close(); } }
    else if (a === 'fa' && o) { var w2 = window.open('', '_blank'); if (w2) { w2.document.write('<meta charset="utf-8"><title>Facture ' + esc(o.invoice) + '</title><body style="font:15px Inter,Arial;margin:48px"><h2>Facture ' + esc(o.invoice) + '</h2><p>Commande ' + esc(o.ref) + '. Le PDF de la facture sera disponible ici à la mise en ligne.</p>'); w2.document.close(); } }
  }
  setInterval(tick, 500); tick();
})();
