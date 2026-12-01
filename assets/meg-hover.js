/* Survol des cartes produit (bureau) : affiche le dos / une vue complémentaire quand elle existe. */
(function () {
  if (!window.matchMedia || !matchMedia('(hover:hover) and (pointer:fine)').matches) return;
  var seen = {};
  function alt(src) {
    var m = src.match(/^(.*?)(-face|-gb|-gh)\.webp(\?.*)?$/);
    if (m) return m[1] + '-dos.webp';
    m = src.match(/^(.*\/ell-[^?]*?)\.webp(\?.*)?$/);
    if (m && !/-v[23]$/.test(m[1])) return m[1] + '-v2.webp';
    return null;
  }
  function load(url, cb) {
    if (seen[url] === 1) return cb(true);
    if (seen[url] === 0) return cb(false);
    var i = new Image();
    i.onload = function () { seen[url] = 1; cb(true); };
    i.onerror = function () { seen[url] = 0; cb(false); };
    i.src = url;
  }
  function card(e) { return e.target && e.target.closest ? e.target.closest('.kp-card') : null; }
  document.addEventListener('mouseover', function (e) {
    var c = card(e); if (!c || (e.relatedTarget && c.contains(e.relatedTarget))) return;
    var img = c.querySelector('img.kp-ph'); if (!img) return;
    var cur = img.getAttribute('src') || ''; var a = alt(cur); if (!a) return;
    c._hov = true;
    load(a, function (ok) {
      if (!ok || !c._hov || img.getAttribute('src') !== cur) return;
      img.setAttribute('data-orig', cur); img.setAttribute('src', a);
    });
  });
  document.addEventListener('mouseout', function (e) {
    var c = card(e); if (!c || (e.relatedTarget && c.contains(e.relatedTarget))) return;
    c._hov = false;
    var img = c.querySelector('img.kp-ph'); var o = img && img.getAttribute('data-orig');
    if (o) { img.setAttribute('src', o); img.removeAttribute('data-orig'); }
  });
})();
