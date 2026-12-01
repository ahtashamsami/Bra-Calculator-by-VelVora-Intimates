/* VelVora bra size tools: calculator, converter, sister sizes */
(function () {
  var CUPS = {
    US: ['AA','A','B','C','D','DD','DDD','G','H','I','J','K','L','M'],
    UK: ['AA','A','B','C','D','DD','E','F','FF','G','GG','H','HH','J'],
    EU: ['AA','A','B','C','D','E','F','G','H','I','J','K','L','M']
  };
  CUPS.AU = CUPS.UK; CUPS.IN = CUPS.UK;
  var SYS = ['US','UK','EU','AU','IN'];
  var LABEL = { US: 'US', UK: 'UK', EU: 'EU', AU: 'AU / NZ', IN: 'India / Pakistan' };
  var SHORT = { US: 'US', UK: 'UK', EU: 'EU', AU: 'AU', IN: 'IN/PK' };
  function bandIn(sys, b) { return sys === 'EU' ? 32 + (b - 70) / 5 * 2 : sys === 'AU' ? b + 22 : b; }
  function bandOut(sys, b) { return sys === 'EU' ? 70 + (b - 32) / 2 * 5 : sys === 'AU' ? b - 22 : b; }
  function label(sys, band, d) {
    if (band < 28 || band > 52 || d < 0 || d >= CUPS.US.length) return null;
    return bandOut(sys, band) + CUPS[sys][d];
  }
  function fromMeasure(uIn, bIn) {
    var band = Math.round(uIn); if (band % 2) band += 1; if (band < 28) band = 28;
    var d = Math.round(bIn - band); if (d < 0) d = 0;
    return { band: band, d: d };
  }
  function sisters(band, d) {
    return [[-4, 2], [-2, 1], [2, -1], [4, -2]].map(function (s) { return { band: band + s[0], d: d + s[1], step: s[0] }; })
      .filter(function (s) { return label('US', s.band, s.d); });
  }
  function rowHTML(band, d) {
    return SYS.map(function (s) { return '<td>' + (label(s, band, d) || '–') + '</td>'; }).join('');
  }
  function headHTML() { return SYS.map(function (s) { return '<th>' + SHORT[s] + '</th>'; }).join(''); }
  function $(r, s) { return r.querySelector(s); }

  /* ---------- calculator ---------- */
  document.querySelectorAll('[data-vv="calc"]').forEach(function (root) {
    var unit = 'in', primary = root.getAttribute('data-primary') || 'US';
    var under = $(root, '.vv-under'), bust = $(root, '.vv-bust'), err = $(root, '.vv-error'), res = $(root, '.vv-result');
    root.querySelectorAll('.vv-units button').forEach(function (b) {
      b.addEventListener('click', function () {
        var next = b.getAttribute('data-unit'); if (next === unit) return;
        [under, bust].forEach(function (inp) {
          var v = parseFloat(inp.value);
          if (!isNaN(v)) inp.value = (next === 'cm' ? v * 2.54 : v / 2.54).toFixed(1).replace(/\.0$/, '');
        });
        unit = next;
        root.querySelectorAll('.vv-units button').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        root.querySelectorAll('.vv-unit').forEach(function (s) { s.textContent = unit; });
        under.placeholder = unit === 'cm' ? 'e.g. 81' : 'e.g. 32';
        bust.placeholder = unit === 'cm' ? 'e.g. 91' : 'e.g. 36';
      });
    });
    $(root, 'form').addEventListener('submit', function (e) {
      e.preventDefault(); err.textContent = ''; res.classList.remove('vv-show');
      var u = parseFloat(under.value), b = parseFloat(bust.value);
      if (isNaN(u) || isNaN(b) || u <= 0 || b <= 0) { err.textContent = 'Please enter both measurements.'; return; }
      var uIn = unit === 'cm' ? u / 2.54 : u, bIn = unit === 'cm' ? b / 2.54 : b;
      if (uIn < 22 || uIn > 52) { err.textContent = 'The underbust measurement looks out of range. Please check it.'; return; }
      if (bIn <= uIn) { err.textContent = 'Your bust measurement should be larger than your underbust.'; return; }
      var m = fromMeasure(uIn, bIn), main = label(primary, m.band, m.d);
      if (!main) { err.textContent = 'Your size is outside our chart. Many specialist brands carry it, so check their own size guide.'; return; }
      $(root, '.vv-size').textContent = main;
      $(root, '.vv-size-sys').textContent = LABEL[primary] + ' size';
      $(root, '.vv-bustline').textContent = 'Bust ' + (Math.round(bIn * 10) / 10) + ' in (' + Math.round(bIn * 2.54) + ' cm) · Underbust ' + (Math.round(uIn * 10) / 10) + ' in (' + Math.round(uIn * 2.54) + ' cm)';
      $(root, '.vv-table thead tr').innerHTML = headHTML();
      $(root, '.vv-table tbody tr').innerHTML = rowHTML(m.band, m.d);
      var sis = sisters(m.band, m.d).filter(function (s) { return Math.abs(s.step) === 2; }).map(function (s) { return label(primary, s.band, s.d); });
      $(root, '.vv-sister').textContent = sis.length ? 'Sister sizes to try: ' + sis.join(' or ') : '';
      res.classList.add('vv-show');
      if (window.innerWidth < 860) res.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });

  /* ---------- shared size picker (converter + sister) ---------- */
  function picker(root, onChange) {
    var sysSel = $(root, '.vv-sys'), bandSel = $(root, '.vv-band'), cupSel = $(root, '.vv-cup');
    function fill() {
      var s = sysSel.value, bv = bandSel.value ? bandIn(bandSel.getAttribute('data-sys') || 'US', +bandSel.value) : 34, cv = cupSel.selectedIndex >= 0 ? cupSel.selectedIndex : 3;
      var bh = ''; for (var b = 28; b <= 52; b += 2) bh += '<option value="' + bandOut(s, b) + '"' + (b === bv ? ' selected' : '') + '>' + bandOut(s, b) + '</option>';
      bandSel.innerHTML = bh; bandSel.setAttribute('data-sys', s);
      cupSel.innerHTML = CUPS[s].map(function (c, i) { return '<option' + (i === cv ? ' selected' : '') + '>' + c + '</option>'; }).join('');
    }
    sysSel.addEventListener('change', function () { fill(); onChange(); });
    bandSel.addEventListener('change', onChange); cupSel.addEventListener('change', onChange);
    fill();
    return function () { return { sys: sysSel.value, band: bandIn(sysSel.value, +bandSel.value), d: cupSel.selectedIndex }; };
  }

  document.querySelectorAll('[data-vv="convert"]').forEach(function (root) {
    var out = $(root, '.vv-out'), get;
    function run() {
      var v = get();
      out.innerHTML = '<table class="vv-ctable"><thead><tr><th>System</th><th>Size</th></tr></thead><tbody>' +
        SYS.map(function (s) { return '<tr' + (s === v.sys ? ' class="on"' : '') + '><td>' + LABEL[s] + '</td><td>' + (label(s, v.band, v.d) || '–') + '</td></tr>'; }).join('') + '</tbody></table>';
    }
    get = picker(root, run); run();
  });

  document.querySelectorAll('[data-vv="sister"]').forEach(function (root) {
    var out = $(root, '.vv-out'), get;
    function run() {
      var v = get(), list = [[-4, 2, 'Two bands smaller'], [-2, 1, 'One band smaller'], [0, 0, 'Your size'], [2, -1, 'One band larger'], [4, -2, 'Two bands larger']];
      out.innerHTML = '<div class="vv-sis">' + list.map(function (l) {
        var t = label(v.sys, v.band + l[0], v.d + l[1]);
        return '<div class="vv-sis-i' + (l[0] === 0 ? ' on' : '') + '"><b>' + (t || '–') + '</b><span>' + l[2] + '</span></div>';
      }).join('') + '</div><p class="vv-note">Same cup volume, different band. Go a band smaller if the band rides up, a band larger if it digs in.</p>';
    }
    get = picker(root, run); run();
  });
})();
