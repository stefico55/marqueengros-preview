/* Finitions mobile : aucun texte sous 12 px sur écran étroit (les gabarits portent des tailles en ligne). */
(function () {
  var mq = window.matchMedia('(max-width:768px)'), MIN = 12, raf = 0;
  function fix() {
    raf = 0;
    if (!mq.matches) return;
    var bt = document.getElementsByTagName('button');
    for (var j = 0; j < bt.length; j++) {
      var tt = bt[j].textContent.trim();
      if ((tt === 'FR' || tt === 'EN') && !bt[j].dataset.mfx) { bt[j].style.setProperty('min-width', '32px', 'important'); bt[j].style.setProperty('min-height', '32px', 'important'); bt[j].dataset.mfx = '1'; }
    }
    var els = document.body ? document.body.getElementsByTagName('*') : [];
    for (var i = 0; i < els.length; i++) {
      var e = els[i];
      if (e.dataset.mfx || !e.firstChild) continue;
      var t = false;
      for (var n = e.firstChild; n; n = n.nextSibling) if (n.nodeType === 3 && n.nodeValue.trim()) { t = true; break; }
      if (!t) continue;
      var fs = parseFloat(getComputedStyle(e).fontSize);
      if (fs && fs < MIN) { e.style.setProperty('font-size', MIN + 'px', 'important'); e.dataset.mfx = '1'; }
    }
  }
  function sched() { if (!raf) raf = requestAnimationFrame(fix); }
  new MutationObserver(sched).observe(document.documentElement, { childList: true, subtree: true });
  window.addEventListener('load', sched); mq.addEventListener && mq.addEventListener('change', sched); sched();
})();
