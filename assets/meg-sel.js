/* Sélection Marque en Gros : conservée dans le navigateur (localStorage) et partagée entre toutes les pages. */
(function () {
  var K = 'meg-sel-v1';
  function load() { try { var o = JSON.parse(localStorage.getItem(K)); return o && o.rows ? o : { rows: {} }; } catch (e) { return { rows: {} }; } }
  function save(o) { try { localStorage.setItem(K, JSON.stringify(o)); } catch (e) {} }
  function keysOf(p) { return Array.isArray(p) ? p.slice() : Object.keys(p || {}); }
  function foreign(self, o, k) {
    var r = o.rows[k];
    return { key: k, n: r.n || 1, ship: r.ship || '', pcs: r.pcs, img: r.img, name: r.name, brand: r.brand, colour: r.colour, rm: function () {
      var o2 = load(); delete o2.rows[k]; save(o2);
      var p = self.state && self.state.picked;
      if (Array.isArray(p)) self.setState({ picked: p.filter(function (x) { return x !== k; }) });
      else if (p) { var q = {}; Object.keys(p).forEach(function (x) { if (x !== k) q[x] = p[x]; }); self.setState({ picked: q }); }
      else self.setState({ menu: self.state.menu });
    } };
  }
  /* Collection Été 27 : disponible dès le 1er mars 2027 (date du site) + 1 semaine de marge = livraison à partir du 8 mars 2027 */
  window.MEGSEL = {
    shipOf: function (mm) { return mm && mm.season === 'ete' ? '2027-03-08' : ''; },
    hydrate: function (init) {
      var ks = Object.keys(load().rows);
      if (Array.isArray(init)) return ks;
      var o = load(), r = {}; ks.forEach(function (k) { r[k] = o.rows[k].n || 1; }); return r;
    },
    hydrateQty: function () { var o = load(), r = {}; Object.keys(o.rows).forEach(function (k) { r[k] = o.rows[k].n || 1; }); return r; },
    merge: function (self, rows, picked, brand) {
      var o = load(), cur = keysOf(picked), last = self.__selKeys;
      if (last) last.forEach(function (k) { if (cur.indexOf(k) < 0) delete o.rows[k]; });
      rows.forEach(function (r) { o.rows[r.key] = { n: r.n, pcs: r.pcs, img: r.img, name: r.name, brand: r.brand || brand || '', colour: r.colour, ship: r.ship || '' }; });
      self.__selKeys = cur;
      save(o);
      var have = {}; rows.forEach(function (r) { have[r.key] = 1; });
      var out = rows.slice();
      var show = picked === undefined ? Object.keys(o.rows) : cur;
      show.forEach(function (k) { if (!have[k] && o.rows[k]) out.push(foreign(self, o, k)); });
      return out;
    }
  };
})();
