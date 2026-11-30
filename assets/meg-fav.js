/* Favoris Marque en Gros : liste stockée dans le navigateur (localStorage), partagée entre toutes les pages. */
(function () {
  var K = 'meg-fav';
  function read() { try { var a = JSON.parse(localStorage.getItem(K) || '[]'); return Array.isArray(a) ? a : []; } catch (e) { return []; } }
  function write(a) { try { localStorage.setItem(K, JSON.stringify(a)); } catch (e) {} }
  window.MEGFAV = {
    list: read,
    count: function () { return read().length; },
    has: function (ref) { return read().some(function (f) { return f.ref === ref; }); },
    remove: function (ref) { write(read().filter(function (f) { return f.ref !== ref; })); },
    toggle: function (item) {
      var a = read(), i = -1;
      a.forEach(function (f, n) { if (f.ref === item.ref) i = n; });
      if (i >= 0) a.splice(i, 1); else a.push(item);
      write(a);
    }
  };
})();
