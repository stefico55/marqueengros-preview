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
  function S(p) { return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + p + '</svg>'; }
  var IC = {
    grid: S('<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>'),
    box: S('<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>'),
    user: S('<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>'),
    bld: S('<path d="M4 21V5a1 1 0 0 1 1-1h8a1 1 0 0 1 1 1v16M14 9h5a1 1 0 0 1 1 1v11M3 21h18M8 8h2M8 12h2M8 16h2"/>'),
    truck: S('<path d="M2 6h11v10H2zM13 9h5l3 3v4h-8"/><circle cx="7" cy="18" r="2"/><circle cx="17" cy="18" r="2"/>'),
    mail: S('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'),
    phone: S('<path d="M5 4h4l2 5-2.500 1.500a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>'),
    plus: S('<path d="M12 5v14M5 12h14"/>'),
    copy: S('<rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/>'),
    ok: S('<circle cx="12" cy="12" r="9"/><path d="M8 12.500l3 3 5-6"/>'),
    warn: S('<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/>'),
    clock: S('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),
    euro: S('<path d="M18 6.500A7 7 0 1 0 18 17.500M4 10h9M4 14h9"/>'),
    out: S('<path d="M9 4H5a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h4M16 8l4 4-4 4M20 12H9"/>'),
    go: S('<path d="M5 12h14M13 6l6 6-6 6"/>'),
    pen: S('<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.500 6.500l4 4"/>'),
    id: S('<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16c.5-1.500 1.500-2 3-2s2.500.5 3 2M15 10h3M15 14h3"/>')
  };
  var CSS = '#meg-account{font-family:Inter,sans-serif;color:#0E1116;--rd:#0E1116;--mu:#6B727C;--bd:#E3E5E8}#meg-account *{box-sizing:border-box}#meg-account svg{flex:none}' +
    '.ac-top{background:#fff;border-bottom:1px solid var(--bd);padding:32px 0 28px}.ac-top .in{display:flex;flex-wrap:wrap;gap:20px 28px;align-items:center;justify-content:space-between}' +
    '.ac-id{display:flex;align-items:center;gap:18px;min-width:0}.ac-av{width:64px;height:64px;border-radius:50%;background:#0E1116;color:#fff;display:flex;align-items:center;justify-content:center;font:700 22px "Inter Tight",sans-serif;letter-spacing:.02em;flex:none}' +
    '.ac-k{font:500 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:var(--mu)}.ac-top h1{margin:4px 0 8px;font:700 clamp(24px,3vw,36px)/1.1 "Inter Tight",sans-serif;letter-spacing:-.005em;text-transform:uppercase;overflow-wrap:anywhere}' +
    '.ac-chips{display:flex;flex-wrap:wrap;gap:8px}.ac-chip{display:inline-flex;align-items:center;gap:8px;min-height:32px;padding:0 12px;background:#F5F6F7;border:1px solid #E3E5E8;border-radius:99px;font:500 12.5px "IBM Plex Mono",monospace;letter-spacing:.03em;color:#0E1116}.ac-chip b{font-weight:700}.ac-chip svg{width:16px;height:16px}.ac-chip.ok{background:#ECFDF3;border-color:#BBF7D0;color:#15803D;font-family:Inter,sans-serif;font-weight:600;letter-spacing:0}.ac-chip.wait{background:#FFF7ED;border-color:#FED7AA;color:#B45309;font-family:Inter,sans-serif;font-weight:600;letter-spacing:0}' +
    '.ac-cn{display:flex;align-items:baseline;gap:10px;margin:0 0 12px}.ac-cn span{font:500 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6B727C}.ac-cn b{font:700 20px "IBM Plex Mono",monospace;letter-spacing:.02em}.ac-cn .ac-cp{align-self:center}.ac-cp{border:0;background:none;padding:0;cursor:pointer;color:var(--mu);display:inline-flex}.ac-cp:hover{color:#0E1116}' +
    '.ac-out{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 18px;background:#fff;color:#0E1116;border:1px solid #D9DCE0;border-radius:4px;font:600 14px Inter,sans-serif;cursor:pointer}.ac-out:hover{border-color:#0E1116}.ac-out svg{width:18px;height:18px}' +
    '.ac-wrap{padding-top:32px;padding-bottom:96px;display:grid;grid-template-columns:250px minmax(0,1fr);gap:32px;align-items:start}.ac-main{display:flex;flex-direction:column;gap:20px;min-width:0}.ac-side{position:sticky;top:96px;display:flex;flex-direction:column;gap:16px;min-width:0}' +
    '.ac-nav{display:flex;flex-direction:column;border:1px solid var(--bd);border-radius:6px;background:#fff;overflow:hidden}.ac-nav a{display:flex;align-items:center;gap:12px;padding:15px 16px;font:600 15px Inter,sans-serif;color:#3B424C;text-decoration:none;border-left:4px solid transparent;border-bottom:1px solid #ECEDEF}.ac-nav a:last-child{border-bottom:0}.ac-nav a:hover{background:#F8F9FA}.ac-nav a.on{color:#0E1116;border-left-color:var(--rd);background:#F8F9FA}.ac-nav svg{color:#8A9099}.ac-nav a.on svg{color:#0E1116}.ac-nav .lb{flex:1;white-space:nowrap}.ac-nav em{font:600 11.5px "IBM Plex Mono",monospace;font-style:normal;background:#ECEDEF;border-radius:99px;padding:2px 9px}.ac-nav em.w{background:#ECEDEF;color:#3B424C}' +
    '.ac-svc{border:1px solid var(--bd);border-radius:6px;background:#fff;padding:18px;display:flex;flex-direction:column;gap:8px}.ac-svc span{font:500 11px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#6B727C}.ac-tel{display:flex;align-items:center;gap:10px;font:800 19px "Inter Tight",sans-serif;color:#0E1116;text-decoration:none;letter-spacing:-.01em}.ac-tel svg{color:#8A9099}.ac-wa{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;background:#25D366;color:#fff;font:600 14px Inter,sans-serif;text-decoration:none;border-radius:4px}.ac-wa:hover{background:#1EBE5A}.ac-hr{font-size:12.5px;color:var(--mu);margin:0}' +
    '.ac-cta{display:flex;flex-wrap:wrap;gap:10px}.ac-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:0 20px;border-radius:4px;font:600 14.5px Inter,sans-serif;text-decoration:none;cursor:pointer;border:1px solid #0E1116;background:#fff;color:#0E1116}.ac-btn.p{background:var(--rd);border-color:var(--rd);color:#fff}.ac-btn.p:hover{background:#2B3038}.ac-btn.d{background:#0E1116;color:#fff}.ac-btn svg{width:18px;height:18px}' +
    '.ac-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.ac-kpi{border:1px solid var(--bd);border-radius:6px;background:#fff;padding:18px;display:flex;flex-direction:column;gap:10px;min-width:0;text-align:left;font:inherit;color:inherit;cursor:pointer}.ac-kpi:hover{border-color:#0E1116}.ac-kpi .ib{width:40px;height:40px;border-radius:10px;background:#F5F6F7;display:flex;align-items:center;justify-content:center;color:#8A9099}.ac-kpi span{font:500 11px "IBM Plex Mono",monospace;letter-spacing:.07em;text-transform:uppercase;color:var(--mu)}.ac-kpi b{font:800 26px/1.05 "Inter Tight",sans-serif;letter-spacing:-.02em;overflow-wrap:anywhere}.ac-kpi small{font-size:12.5px;color:var(--mu)}' +
    '.ac-card{border:1px solid var(--bd);border-radius:6px;background:#fff;overflow:hidden}.ac-card>h2{margin:0;padding:18px 22px;border-bottom:1px solid #ECEDEF;font:800 17px "Inter Tight",sans-serif;letter-spacing:-.01em;text-transform:uppercase;display:flex;justify-content:space-between;align-items:center;gap:12px}.ac-card>h2 a,.ac-lk{font:600 13.5px Inter,sans-serif;letter-spacing:0;text-transform:none;color:#0E1116;background:none;border:0;cursor:pointer;padding:0;text-decoration:none;display:inline-flex;align-items:center;gap:6px}.ac-lk svg{width:16px;height:16px}' +
    '.ac-todo{border:1px solid #E3E5E8;background:#F8F9FA;border-radius:6px;padding:18px 22px;display:flex;flex-direction:column;gap:12px}.ac-todo h3{margin:0;display:flex;align-items:center;gap:10px;font:700 17px Inter,sans-serif;color:#0E1116}.ac-todo h3 svg{color:#8A9099}.ac-todo ul{margin:0;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px}.ac-todo li{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid #E3E5E8;border-radius:99px;padding:6px 12px;font:600 13px Inter,sans-serif;color:#6B727C}.ac-todo.done h3{color:#0E1116}' +
    '.ac-oc{padding:20px 22px;border-bottom:1px solid #ECEDEF;display:flex;flex-direction:column;gap:16px}.ac-oc:last-child{border-bottom:0}.ac-oh{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 20px;align-items:flex-start}.ac-ref{font:700 14px "IBM Plex Mono",monospace;overflow-wrap:anywhere}.ac-meta{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:6px;font-size:13.5px;color:var(--mu)}.ac-meta b{color:#0E1116;font-weight:700}.ac-tot{text-align:right}.ac-tot b{display:block;font:800 24px "Inter Tight",sans-serif;letter-spacing:-.02em}.ac-tot small{font-size:12.5px;color:var(--mu)}' +
    '.ac-sp{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}.ac-sp div{display:flex;flex-direction:column;gap:6px;font:600 12.5px Inter,sans-serif;color:#8A9099;min-width:0}.ac-sp div:before{content:"";height:6px;border-radius:99px;background:#E3E5E8}.ac-sp div.on{color:#0E1116}.ac-sp div.on:before{background:var(--c,#15803D)}.ac-sp div.now{color:var(--c,#15803D)}.ac-sp div.now:before{box-shadow:0 0 0 3px var(--s,#DCFCE7)}' +
    '.ac-act{display:flex;gap:10px;flex-wrap:wrap}.ac-ghost{min-height:42px;padding:0 16px;background:#fff;border:1px solid #D9DCE0;border-radius:4px;font:600 13.5px Inter,sans-serif;cursor:pointer;display:inline-flex;align-items:center;gap:8px}.ac-ghost:hover:not([disabled]){border-color:#0E1116}.ac-ghost[disabled]{opacity:.4;cursor:default}.ac-ghost svg{width:18px;height:18px}.ac-more{min-height:42px;padding:0 18px;background:#0E1116;color:#fff;border:0;border-radius:4px;font:600 13.5px Inter,sans-serif;cursor:pointer;white-space:nowrap}' +
    '.ac-dl{display:flex;flex-direction:column;gap:10px;background:#F8F9FA;border:1px solid #ECEDEF;border-radius:4px;padding:14px 16px}.ac-dl .l{display:flex;justify-content:space-between;gap:16px;font-size:14px;padding-bottom:10px;border-bottom:1px dashed #E3E5E8}.ac-dl .l:last-child{border-bottom:0;padding-bottom:0}.ac-dl .l small{display:block;color:var(--mu);margin-top:2px;font-size:13px}' +
    '.ac-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.ac-ic2{display:flex;align-items:center;gap:12px;padding:16px 20px;border-bottom:1px solid #ECEDEF;font:800 15px "Inter Tight",sans-serif;text-transform:uppercase;letter-spacing:-.005em}.ac-ic2 .ib{width:36px;height:36px;border-radius:10px;background:#F5F6F7;display:flex;align-items:center;justify-content:center;color:#8A9099}.ac-ic2 .ib svg{width:19px;height:19px}.ac-ic2 .lb{flex:1}' +
    '.ac-rows{padding:6px 20px 12px}.ac-rw{display:flex;flex-direction:column;gap:3px;padding:11px 0;border-bottom:1px solid #F0F1F3;min-width:0}.ac-rw:last-child{border-bottom:0}.ac-rw span{font:500 11px "IBM Plex Mono",monospace;letter-spacing:.07em;text-transform:uppercase;color:#6B727C}.ac-rw b{font-weight:600;font-size:15px;overflow-wrap:anywhere}.ac-rw b.miss{display:inline-flex;align-items:center;gap:6px;align-self:flex-start;background:#F2F3F4;color:#8A9099;border:1px solid #E3E5E8;border-radius:99px;padding:3px 10px;font-size:12.5px;font-weight:600}.ac-rw small{font-size:12.5px;color:#6B727C}.ac-rw small a{color:#0E1116;font-weight:600;text-decoration:underline;text-underline-offset:3px}' +
    '.ac-info{display:grid;grid-template-columns:1fr 1fr;gap:16px 20px;padding:20px 22px}.ac-info div{display:flex;flex-direction:column;gap:5px;min-width:0}.ac-info .w{grid-column:span 2}.ac-info span{font:500 11px "IBM Plex Mono",monospace;letter-spacing:.07em;text-transform:uppercase;color:#6B727C}.ac-info input{min-height:46px;padding:0 12px;border:1px solid #D9DCE0;border-radius:4px;font:500 15px Inter,sans-serif;width:100%}.ac-info input:focus{outline:2px solid #0E1116;outline-offset:1px}' +
    '.ac-ask{margin:0 22px 22px;padding:18px;background:#F8F9FA;border:1px solid var(--bd);border-radius:6px}.ac-ask p{margin:6px 0 12px;font-size:13.5px;color:#545B66}.ac-ask textarea{width:100%;padding:10px 12px;border:1px solid #D9DCE0;border-radius:4px;font:14.5px Inter,sans-serif;margin-bottom:12px}' +
    '.ac-empty{padding:40px 24px;text-align:center;color:var(--mu);font-size:15px}.ac-empty .ac-btn{margin-top:14px}.ac-empty .ac-btn.p{background:#fff;color:#0E1116;border:1.5px solid #0E1116}.ac-empty .ac-btn.p:hover{background:#0E1116;color:#fff}.ac-note{font-size:12.5px;color:#6B727C;padding:0 4px;margin:0}' +
    '@media(max-width:1100px){.ac-kpis{grid-template-columns:repeat(2,minmax(0,1fr))}}' +
    '@media(max-width:900px){.ac-wrap{grid-template-columns:minmax(0,1fr);gap:18px;padding-top:20px}.ac-side{position:static}.ac-nav{flex-direction:row;overflow-x:auto}.ac-nav a{white-space:nowrap;border-left:0;border-bottom:4px solid transparent;border-right:1px solid #ECEDEF;padding:14px 16px;flex:1 0 auto}.ac-nav a.on{border-bottom-color:var(--rd)}.ac-grid{grid-template-columns:1fr}.ac-svc{flex-direction:row;flex-wrap:wrap;align-items:center}.ac-svc span,.ac-hr{flex-basis:100%}}' +
    '@media(max-width:600px){.ac-top{padding:22px 0 20px}.ac-av{width:48px;height:48px;font-size:17px}.ac-id{gap:12px}.ac-out span{display:none}.ac-out{padding:0 12px}.ac-kpi{padding:14px}.ac-kpi b{font-size:22px}.ac-info{grid-template-columns:1fr}.ac-info .w{grid-column:span 1}.ac-tot{text-align:left}.ac-oc{padding:16px}.ac-btn{flex:1 1 100%}.ac-sp div{font-size:11px}.ac-card>h2{padding:16px}}';
  var open = {}, mounted = false;
  function bonHtml(o) { return window.MEGBON ? window.MEGBON.doc(Object.assign({}, o, { test: o.test || demo() }), A.client()) + '<script>window.addEventListener("load",function(){setTimeout(function(){window.print()},700)})<\/script>' : ''; }
  var sec = 'apercu', editing = false, asking = false, askMsg = '', approved = null, prof = null, copied = false;
  function secFromHash() { var h = (location.hash || '').replace('#', ''); if (h === 'infos' || h === 'commandes' || h === 'apercu') sec = h; }
  function adr(a, z, c) { return [a, ((z || '') + ' ' + (c || '')).trim()].filter(Boolean).join(', '); }
  function rw(l, v, extra) { return '<div class="ac-rw"><span>' + l + '</span>' + (v ? '<b>' + esc(v) + '</b>' : '<b class="miss">' + IC.warn.replace('width="20" height="20"', 'width="14" height="14"') + 'À renseigner</b>') + (extra || '') + '</div>'; }
  function inp(k, l, v, w) { return '<div class="' + (w ? 'w' : '') + '"><span>' + l + '</span><input data-ef="' + k + '" value="' + esc(v) + '" autocomplete="off"></div>'; }
  function missing(c) { var V = window.MEGV || { check: function () { return ''; } }, m = []; if (!c.siret || V.check('siret', c.siret)) m.push('SIRET'); if (!c.tva || V.check('tva', c.tva)) m.push('N° de TVA'); if (!c.mobile || V.check('mobile', c.mobile)) m.push('Téléphone mobile'); else if (c.phone && V.check('phone', c.phone)) m.push('Téléphone fixe'); if (!c.address || !c.zip || !c.city) m.push('Adresse de livraison'); if (!(c.baddress || c.address)) m.push('Adresse de facturation'); if (!c.name) m.push('Nom du contact'); return m; }
  var STEPS = ['En traitement', 'Confirmée', 'Expédiée', 'Livrée'];
  function stepper(o) {
    var i = Math.max(0, STEPS.indexOf(o.status)), s = ST[o.status] || ['#15803D', '#DCFCE7'];
    return '<div class="ac-sp" style="--c:' + s[0] + ';--s:' + s[1] + '" role="img" aria-label="Statut : ' + esc(o.status) + '">' + STEPS.map(function (n, k) { return '<div class="' + (k <= i ? 'on' : '') + (k === i ? ' now' : '') + '">' + n + '</div>'; }).join('') + '</div>';
  }
  function pcsOf(o) { return (o.lines || []).reduce(function (t, l) { return t + (l.pieces || 0); }, 0); }
  function orderCard(o, full) {
    var op = !!open[o.ref], s = ST[o.status] || ['#545B66', '#ECEDEF'];
    var h = '<div class="ac-oc"><div class="ac-oh"><div><div class="ac-ref">' + esc(o.ref) + '</div><div class="ac-meta"><span>' + fd(o.date) + '</span><span><b>' + pcsOf(o) + '</b> pièces</span><span class="ac-pill" style="color:' + s[0] + ';font-weight:700">' + esc(o.status) + '</span></div></div><div class="ac-tot"><b>' + eur(o.ttc) + '</b><small>TTC · ' + eur(o.ht) + ' HT</small></div></div>' + stepper(o) +
      '<div class="ac-act"><button class="ac-ghost" data-ac="bon" data-r="' + esc(o.ref) + '">' + IC.box.replace('width="20" height="20"', 'width="18" height="18"') + 'Bon de commande</button><button class="ac-ghost" data-ac="fa" data-r="' + esc(o.ref) + '"' + (o.invoice ? '' : ' disabled title="Facture disponible après expédition"') + '>' + I_FA + (o.invoice ? 'Facture ' + esc(o.invoice) : 'Facture après expédition') + '</button>' + (full ? '<button class="ac-more" data-ac="more" data-r="' + esc(o.ref) + '" aria-expanded="' + op + '">' + (op ? 'Masquer le détail' : 'Voir le détail') + '</button>' : '') + '</div>';
    if (full && op) h += '<div class="ac-dl">' + (o.lines || []).map(function (l) { return '<div class="l"><div><b>' + esc(l.name) + '</b> · ' + esc(l.brand) + '<small>' + (l.colour ? esc(l.colour) + ' · ' : '') + l.n + ' pack' + (l.n > 1 ? 's' : '') + ' × ' + l.pcs + ' = ' + l.pieces + ' pièces</small></div><b>' + (l.total == null ? 'sur demande' : eur(l.total) + ' HT') + '</b></div>'; }).join('') + '</div>';
    return h + '</div>';
  }
  function secOverview(c, os) {
    var tot = os.reduce(function (t, o) { return t + (o.ttc || 0); }, 0), cur = os.filter(function (o) { return o.status !== 'Livrée'; });
    var kp = function (cl, ic, lab, val, sub, go) { return '<button class="ac-kpi ' + cl + '" data-ac="nav" data-s="' + go + '"><div class="ib">' + ic + '</div><span>' + lab + '</span><b>' + val + '</b><small>' + sub + '</small></button>'; };
    var m = missing(c);
    var h = '<div class="ac-kpis">' + kp('', IC.box, 'Commandes', os.length, os.length ? 'Voir l’historique' : 'Aucune pour l’instant', 'commandes') + kp(cur.length ? 'o' : 'g', IC.clock, 'En cours', cur.length, cur.length ? 'À suivre' : 'Tout est livré', 'commandes') + kp('', IC.euro, 'Total TTC cumulé', eur(tot), 'Toutes commandes', 'commandes') + kp('r', IC.truck, 'Franco de port', 'dès 5 000 €', 'Livraison offerte, HT', 'apercu') + '</div>';
    h += m.length ? '<div class="ac-todo"><h3>' + IC.warn + 'Compléter vos informations</h3><ul>' + m.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul><div class="ac-act"><button class="ac-btn d" data-ac="nav" data-s="infos">Compléter mes informations' + IC.go + '</button></div></div>' : '<div class="ac-todo done"><h3>' + IC.ok + 'Vos informations sont complètes</h3></div>';
    h += '<section class="ac-card"><h2>' + (cur.length ? 'Commandes en cours' : 'Dernière commande') + '<a href="#commandes" data-ac="nav" data-s="commandes">Tout voir ' + IC.go.replace('width="20" height="20"', 'width="16" height="16"') + '</a></h2>';
    var show = cur.length ? cur.slice(0, 3) : os.slice(0, 1);
    h += show.length ? show.map(function (o) { return orderCard(o, false); }).join('') : '<div class="ac-empty">Vous n’avez pas encore passé de commande.<br><a class="ac-btn p" href="Collection.dc.html">' + IC.plus + 'Découvrir le catalogue</a></div>';
    return h + '</section>';
  }
  function secOrders(os) {
    var h = '<section class="ac-card"><h2>Historique des commandes<a href="Collection.dc.html">' + IC.plus.replace('width="20" height="20"', 'width="16" height="16"') + 'Nouvelle commande</a></h2>';
    if (!os.length) return h + '<div class="ac-empty">Vous n’avez pas encore passé de commande.<br><a class="ac-btn p" href="Collection.dc.html">' + IC.plus + 'Découvrir le catalogue</a></div></section>';
    return h + os.map(function (o) { return orderCard(o, true); }).join('') + '</section>';
  }
  function secInfos(c) {
    if (editing) return '<section class="ac-card"><h2>Modifier mes informations</h2><div class="ac-info">' + inp('name', 'Contact', c.name) + inp('mobile', 'Téléphone mobile', c.mobile) + inp('phone', 'Téléphone fixe', c.phone) + '<div></div>' +
      ((!c.siret || !c.tva) ? inp('siret', 'SIRET', c.siret) + inp('tva', 'N° TVA intracom.', c.tva) : '') +
      '<div class="w"><span>Adresse de livraison</span></div>' + inp('address', 'Adresse (tapez pour obtenir des suggestions)', c.address, 1) + inp('zip', 'Code postal', c.zip) + inp('city', 'Ville', c.city) +
      (!c.baddress ? '<div class="w"><span>Adresse de facturation</span></div>' + inp('baddress', 'Adresse (tapez pour obtenir des suggestions)', c.baddress, 1) + inp('bzip', 'Code postal', c.bzip) + inp('bcity', 'Ville', c.bcity) : '') + '</div>' +
      '<div class="ac-act" style="padding:0 22px 22px"><button class="ac-more" data-ac="save">Enregistrer</button><button class="ac-ghost" data-ac="cancel">Annuler</button></div></section>';
    var card = function (ic, t, body, act) { return '<section class="ac-card"><div class="ac-ic2"><div class="ib">' + ic + '</div><div class="lb">' + t + '</div>' + (act || '') + '</div><div class="ac-rows">' + body + '</div></section>'; };
    var h = '<div class="ac-grid">' +
      card(IC.bld, 'Société', rw('N° client', A.customerNo()) + rw('Raison sociale', c.company) + rw('SIRET', c.siret) + rw('N° TVA intracom.', c.tva), '') +
      card(IC.user, 'Contact', rw('Nom', c.name) + rw('E-mail', c.email) + rw('Téléphone fixe', c.phone) + rw('Mobile', c.mobile), '<button class="ac-lk" data-ac="edit">' + IC.pen.replace('width="20" height="20"', 'width="16" height="16"') + 'Modifier</button>') +
      card(IC.truck, 'Livraison', rw('Adresse de livraison', adr(c.address, c.zip, c.city), '<small>Modifiable directement.</small>'), '<button class="ac-lk" data-ac="edit">' + IC.pen.replace('width="20" height="20"', 'width="16" height="16"') + 'Modifier</button>') +
      card(IC.id, 'Facturation', rw('Adresse de facturation', adr(c.baddress, c.bzip, c.bcity), '<small>Validée par notre équipe : <a href="#" data-ac="ask">demander une modification</a>.</small>'), '') + '</div>';
    if (asking) h += '<section class="ac-card"><div class="ac-ask" style="margin:22px"><b>Demande de modification</b><p>Adresse de facturation, société, SIRET, TVA ou e-mail : précisez le changement, nous le validons sous 48 h et mettons votre compte à jour.</p><textarea data-ask rows="4" placeholder="Ex. : nouvelle adresse de facturation, 5 rue …">' + esc(askMsg) + '</textarea><div class="ac-act"><button class="ac-more" data-ac="send">Envoyer la demande</button><button class="ac-ghost" data-ac="cancel">Annuler</button></div></div></section>';
    return h;
  }
  function initials(s) { var w = String(s || '').replace(/[^A-Za-zÀ-ÿ0-9 ]/g, ' ').trim().split(/\s+/).filter(Boolean); return ((w[0] || 'M')[0] + (w[1] ? w[1][0] : '')).toUpperCase(); }
  function html() {
    secFromHash();
    var c = A.client(), os = A.orders(), m = missing(c);
    var nav = [['apercu', 'Aperçu', IC.grid, ''], ['commandes', 'Commandes', IC.box, '<em>' + os.length + '</em>'], ['infos', 'Mes informations', IC.user, m.length ? '<em class="w" title="' + m.length + ' information(s) à compléter">' + m.length + '</em>' : '']].map(function (x) { return '<a href="#' + x[0] + '" data-ac="nav" data-s="' + x[0] + '" class="' + (sec === x[0] ? 'on' : '') + '">' + x[2] + '<span class="lb">' + x[1] + '</span>' + x[3] + '</a>'; }).join('');
    var st = approved === true ? '<span class="ac-chip ok">' + IC.ok.replace('width="20" height="20"', 'width="16" height="16"') + 'Compte pro validé</span>' : approved === false ? '<span class="ac-chip wait">' + IC.clock.replace('width="20" height="20"', 'width="16" height="16"') + 'Validation en cours (48 h ouvrées)</span>' : '';
    var h = '<style>' + CSS + '</style><div class="ac-top"><div class="meg-wrap in"><div class="ac-id"><div class="ac-av" aria-hidden="true">' + esc(initials(c.company || c.name)) + '</div><div><span class="ac-k">Espace client</span><h1>' + esc(c.company || 'Mon compte') + '</h1><div class="ac-cn"><span>N° client</span><b>' + A.customerNo() + '</b><button class="ac-cp" data-ac="copy" aria-label="Copier le numéro client" title="Copier">' + (copied ? IC.ok.replace('width="20" height="20"', 'width="16" height="16"') : IC.copy.replace('width="20" height="20"', 'width="16" height="16"')) + '</button></div>' + (st ? '<div class="ac-chips">' + st + '</div>' : '') + '</div></div><button class="ac-out" data-ac="out">' + IC.out + '<span>Se déconnecter</span></button></div></div>';
    h += '<div class="meg-wrap ac-wrap"><aside class="ac-side"><nav class="ac-nav" aria-label="Espace client">' + nav + '</nav><div class="ac-svc"><span>Service client</span><a class="ac-tel" href="tel:+33768582114">' + IC.phone + '+33 7 68 58 21 14</a><a class="ac-wa" href="https://wa.me/33768582114?text=' + encodeURIComponent('Bonjour, client ' + A.customerNo() + ' : ') + '" target="_blank" rel="noopener">' + I_WA + 'Écrire sur WhatsApp</a><p class="ac-hr">Réponse sous 24 h ouvrées</p></div></aside><div class="ac-main"><div class="ac-cta"><a class="ac-btn p" href="Collection.dc.html">' + IC.plus + 'Nouvelle commande</a><a class="ac-btn" href="Favoris.dc.html">Mes favoris</a></div>' + (sec === 'infos' ? secInfos(c) : sec === 'commandes' ? secOrders(os) : secOverview(c, os)) + '<p class="ac-note">' + (demo() ? 'Données de démonstration. ' : '') + 'Le suivi détaillé et les factures seront reliés à votre compte à la mise en ligne.</p></div></div>';
    return h;
  }
  var T0 = Date.now();
  function render() { var el = document.getElementById('meg-account'); if (el) el.innerHTML = html(); }
  function tick() {
    var el = document.getElementById('meg-account'); if (!el) return;
    /* Attend que React ait monté la page : écrire dans #meg-account avant provoque « removeChild » (course au chargement). */
    if (!el._m && !Object.keys(el).some(function (k) { return k.indexOf('__reactFiber') === 0 || k.indexOf('__reactContainer') === 0; }) && Date.now() - T0 < 10000) return;
    var on = !!(M.hasSession && M.hasSession());
    document.documentElement.classList.toggle('meg-acc', on);
    if (on && !el._m) { el._m = 1; approved = demo() ? true : null; render(); el.addEventListener('click', clk); if (!demo() && M.isApproved) M.isApproved().then(function (v) { approved = v; render(); }); if (!demo() && M.profileMeta) M.profileMeta().then(function (m) { if (m) { prof = m; render(); } }); }
    if (!on && el._m) { el._m = 0; el.innerHTML = ''; }
  }
  function clk(e) {
    var b = e.target.closest('[data-ac]'); if (!b || b.disabled) return;
    var a = b.getAttribute('data-ac'), r = b.getAttribute('data-r'), o = A.orders().filter(function (x) { return x.ref === r; })[0];
    if (a === 'nav') { e.preventDefault(); sec = b.getAttribute('data-s'); editing = asking = false; try { history.replaceState(null, '', location.pathname + location.search + '#' + sec); } catch (x) {} render(); return; }
    if (a === 'copy') { try { navigator.clipboard.writeText(A.customerNo()); } catch (x) {} copied = true; render(); setTimeout(function () { copied = false; render(); }, 1800); return; }
    if (a === 'edit') { editing = true; render(); return; }
    if (a === 'cancel') { editing = asking = false; render(); return; }
    if (a === 'ask') { e.preventDefault(); asking = true; render(); return; }
    if (a === 'save') { var p = {}, bad = null; Array.prototype.forEach.call(document.querySelectorAll('#meg-account [data-ef]'), function (i) { var k = i.getAttribute('data-ef'); p[k] = i.value.trim(); var msg = window.MEGV ? MEGV.check(k, p[k]) : ''; if (msg) { MEGV.show(i, msg); if (!bad) bad = i; } }); if (bad) { bad.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; } A.saveEdit(p); editing = false; render(); return; }
    if (a === 'send') { var t = document.querySelector('#meg-account [data-ask]'), m = t ? t.value.trim() : ''; if (!m) return; var c = A.client(); b.disabled = true; b.textContent = 'Envoi…';
      (window.MEGFORM ? window.MEGFORM.send('contact', { email: c.email, name: c.name, company: c.company, phone: c.phone, lang: 'fr', page: 'Espace client', subject: (demo() ? 'TEST – ' : '') + 'Demande de modification · client ' + A.customerNo(), message: 'Client ' + A.customerNo() + ' · ' + c.company + '\n\n' + m }) : Promise.resolve({ ok: false })).then(function (r) { asking = false; askMsg = ''; render(); var n = document.querySelector('#meg-account .ac-note'); if (n) n.textContent = r.ok ? 'Demande envoyée : nous revenons vers vous sous 48 h.' : 'L’envoi a échoué, réessayez ou contactez-nous.'; }); return; }
    if (a === 'out') { try { M.signOut(); } catch (x) {} setTimeout(function () { location.reload(); }, 300); }
    else if (a === 'more') { open[r] = !open[r]; render(); }
    else if (a === 'bon' && o) { var w = window.open('', '_blank'); if (w) { w.document.write(bonHtml(o)); w.document.close(); } }
    else if (a === 'fa' && o) { var w2 = window.open('', '_blank'); if (w2) { w2.document.write('<meta charset="utf-8"><title>Facture ' + esc(o.invoice) + '</title><body style="font:15px Inter,Arial;margin:48px"><h2>Facture ' + esc(o.invoice) + '</h2><p>Commande ' + esc(o.ref) + '. Le PDF de la facture sera disponible ici à la mise en ligne.</p>'); w2.document.close(); } }
  }
  if (window.MEGV) { MEGV.attachAddress({ attr: 'data-ef', map: { address: ['zip', 'city'], baddress: ['bzip', 'bcity'] } }); MEGV.live('data-ef'); }
  setInterval(tick, 500); tick();
})();
