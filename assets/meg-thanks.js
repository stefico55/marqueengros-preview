/* Pop-up de confirmation de commande : voile sur la page d'accueil + fenêtre blanche. */
(function () {
  var raw; try { raw = sessionStorage.getItem('meg-order-done'); sessionStorage.removeItem('meg-order-done'); } catch (e) {}
  if (!raw) return;
  /* Conversion « commande envoyée » pour GTM (valeur HT, sans donnée personnelle ; les commandes TEST ne sont pas comptées). */
  try { var od = JSON.parse(raw); if (!od.test) (window.dataLayer = window.dataLayer || []).push({ event: 'meg_order', meg_order_no: String(od.no || ''), value: typeof od.ht === 'number' ? Math.round(od.ht * 100) / 100 : undefined, currency: 'EUR', meg_packs: od.packs, meg_pieces: od.pieces }); } catch (e) {}
  var en = false; try { en = /^(en|es)$/.test(localStorage.getItem('meg-lang')) || /^\/en\//.test(location.pathname); } catch (e) {}
  var T = en
    ? { h: 'Thank you for your order', p: 'Your order will be processed <b>within 48 hours</b>.', b: 'Continue browsing' }
    : { h: 'Merci pour votre commande', p: 'Votre commande sera traitée <b>sous 48 heures</b>.', b: 'Continuer ma visite' };
  var css = document.createElement('style');
  css.textContent = '#meg-thanks{position:fixed;inset:0;z-index:99999;display:flex;align-items:center;justify-content:center;padding:20px;background:rgba(20,23,28,.62);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);font-family:Inter,system-ui,sans-serif}' +
    '#meg-thanks .box{position:relative;background:#fff;color:#14171C;max-width:480px;width:100%;padding:44px 34px 34px;text-align:center;box-shadow:0 24px 70px rgba(0,0,0,.35)}' +
    '#meg-thanks .ic{position:relative;width:64px;height:64px;border-radius:50%;background:#14171C;color:#fff;display:inline-flex;align-items:center;justify-content:center;margin-bottom:20px}' +
    '#meg-thanks .ic i{position:absolute;right:-4px;bottom:-2px;width:22px;height:22px;border-radius:50%;background:#2E9E4F;color:#fff;font:700 12px/22px Inter,sans-serif;font-style:normal;border:3px solid #fff;box-sizing:content-box}' +
    '#meg-thanks h2{font-size:clamp(21px,4.2vw,32px);line-height:1.15;margin:0 0 14px;font-weight:700;color:#14171C}' +
    '#meg-thanks p{font-size:16px;line-height:1.55;margin:0 0 26px;color:#14171C}' +
    '#meg-thanks button.go{background:#14171C;color:#fff;border:0;padding:14px 26px;font:600 15px Inter,sans-serif;cursor:pointer;width:100%}' +
    '#meg-thanks button.x{position:absolute;top:8px;right:12px;background:none;border:0;font-size:26px;line-height:1;color:#7A818B;cursor:pointer}';
  document.head.appendChild(css);
  var o = document.createElement('div');
  o.id = 'meg-thanks'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-modal', 'true'); o.setAttribute('aria-labelledby', 'meg-thanks-h');
  o.innerHTML = '<div class="box"><button class="x" type="button" aria-label="Fermer">×</button><div class="ic" aria-hidden="true"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 7 8.5 6.5L20.5 7"/></svg><i>✓</i></div><h2 id="meg-thanks-h">' + T.h + '</h2><p>' + T.p + '</p><button class="go" type="button">' + T.b + '</button></div>';
  function close() { document.removeEventListener('keydown', key); o.remove(); }
  function key(e) { if (e.key === 'Escape') close(); }
  o.addEventListener('click', function (e) { if (e.target === o || e.target.closest('button')) close(); });
  document.addEventListener('keydown', key);
  function show() { document.body.appendChild(o); o.querySelector('.go').focus(); }
  if (document.body) show(); else document.addEventListener('DOMContentLoaded', show);
})();
