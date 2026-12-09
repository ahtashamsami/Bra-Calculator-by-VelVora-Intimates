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
  /* ---------- calculator languages (English default + European / Americas languages) ---------- */
  var LANGS = [['en','English'],['es','Español'],['fr','Français'],['de','Deutsch'],['it','Italiano'],['pt','Português'],['nl','Nederlands'],['pl','Polski'],['sv','Svenska']];
  var T = /*I18N*/{}; /* filled from .site-src/i18n.json by build_all.py */

  /* Language comes from the visitor's country (Cloudflare IP geolocation via /cdn-cgi/trace), not a dropdown.
     Translated pages (/es/, /fr/ ...) are always in their own language. Asian countries stay English. */
  var COUNTRY_LANG = {
    es: 'ES AD MX GT HN SV NI CR PA CU DO PR CO VE EC PE BO PY CL AR UY GQ',
    fr: 'FR MC LU BE CH CA SN CI CM ML BF NE TD GN BJ TG MG CD CG GA CF DJ KM HT RE GP MQ GF YT PF NC BI RW SC',
    de: 'DE AT LI',
    it: 'IT SM VA',
    pt: 'PT BR AO MZ CV GW ST',
    nl: 'NL SR AW CW SX',
    pl: 'PL',
    sv: 'SE AX'
  };
  /* Countries with more than one official language: browser language decides, else the first one listed */
  var MULTI = { BE: ['nl', 'fr', 'de'], CH: ['de', 'fr', 'it'], CA: ['en', 'fr'], LU: ['fr', 'de'], FI: ['en', 'sv'] };
  function langForCountry(cc) {
    cc = String(cc || '').toUpperCase();
    var nav = (navigator.languages || [navigator.language || '']).map(function (l) { return String(l).slice(0, 2).toLowerCase(); });
    if (MULTI[cc]) { for (var i = 0; i < nav.length; i++) if (MULTI[cc].indexOf(nav[i]) >= 0) return nav[i]; return MULTI[cc][0]; }
    for (var k in COUNTRY_LANG) if ((' ' + COUNTRY_LANG[k] + ' ').indexOf(' ' + cc + ' ') >= 0) return k;
    return 'en';
  }
  var PAGE_LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2).toLowerCase();
  var lang = T[PAGE_LANG] ? PAGE_LANG : 'en', home = 'en', saved = null;
  try { saved = localStorage.getItem('vv-lang'); } catch (e) {}
  function detectCountry(cb) {
    var x = new XMLHttpRequest();
    x.open('GET', '/cdn-cgi/trace'); x.timeout = 2500;
    x.onload = function () { var m = /(?:^|\n)loc=([A-Z]{2})/.exec(x.responseText || ''); cb(m ? m[1] : ''); };
    x.onerror = x.ontimeout = function () { cb(''); };
    try { x.send(); } catch (e) { cb(''); }
  }
  function t(k, a) { var s = (T[lang] && T[lang][k]) || T.en[k]; return a ? s.replace(/\{(\w)\}/g, function (_, n) { return a[n]; }) : s; }
  function sysName(s) { return s === 'IN' ? t('inpk') : LABEL[s]; }
  var LANG_HOOKS = [];
  function setLang(l, remember) {
    lang = T[l] ? l : 'en';
    if (remember) try { localStorage.setItem('vv-lang', lang); } catch (e) {}
    LANG_HOOKS.forEach(function (f) { f(); });
  }
  /* The one language button: "English" while translated, or the visitor's own language while in English */
  function langButton() {
    if (PAGE_LANG !== 'en') { try { localStorage.setItem('vv-lang', 'en'); } catch (e) {} location.href = '/'; return; }
    var to = lang === 'en' ? home : 'en';
    if (to !== 'en' && /^\/(index(\.html)?)?$/.test(location.pathname)) { try { localStorage.setItem('vv-lang', to); } catch (e) {} location.href = '/' + to + '/'; return; }
    setLang(to, true);
  }
  function nativeName(l) { for (var i = 0; i < LANGS.length; i++) if (LANGS[i][0] === l) return LANGS[i][1]; return 'English'; }
  if (PAGE_LANG === 'en') {
    detectCountry(function (cc) {
      home = langForCountry(cc);
      var want = saved && T[saved] ? saved : home;
      if (!document.querySelector('[data-vv="calc"]')) want = 'en'; /* no language button on this page: keep English, offer the translated page instead */
      if (want !== 'en' && !saved && /^\/(index(\.html)?)?$/.test(location.pathname)) { location.replace('/' + want + '/'); return; }
      setLang(want, false);
    });
  }
  function trStatic(root) {
    root.querySelectorAll('[data-t]').forEach(function (el) { el.textContent = t(el.getAttribute('data-t')); });
  }
  function $(r, s) { return r.querySelector(s); }

  /* ---------- calculator ---------- */
  document.querySelectorAll('[data-vv="calc"]').forEach(function (root) {
    var unit = 'in', primary = root.getAttribute('data-primary') || 'US';
    var under = $(root, '.vv-under'), bust = $(root, '.vv-bust'), err = $(root, '.vv-error'), res = $(root, '.vv-result'), lastErr = '';
    var bar = $(root, '.vv-lang'), langBtn = $(root, '.vv-lang-en');
    function ph() {
      under.placeholder = t('eg') + ' ' + (unit === 'cm' ? '81' : '32');
      bust.placeholder = t('eg') + ' ' + (unit === 'cm' ? '91' : '36');
    }
    function showErr(k) { lastErr = k; err.textContent = k ? t(k) : ''; }
    function applyLang() {
      root.setAttribute('lang', lang);
      root.querySelectorAll('[data-t]').forEach(function (el) {
        var k = el.getAttribute('data-t'), a = el.getAttribute('data-arg');
        el.textContent = t(k, a ? { c: a } : null);
      });
      if (langBtn) {
        var other = lang === 'en' ? home : 'en';
        bar.hidden = other === 'en' && lang === 'en';
        langBtn.textContent = nativeName(other);
        langBtn.setAttribute('lang', other);
      }
      ph(); showErr(lastErr);
      if (res.classList.contains('vv-show')) render();
    }
    if (langBtn) langBtn.addEventListener('click', langButton);
    LANG_HOOKS.push(applyLang);
    var m = null;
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
        ph();
      });
    });
    $(root, 'form').addEventListener('submit', function (e) {
      e.preventDefault(); showErr(''); res.classList.remove('vv-show');
      var u = parseFloat(under.value), b = parseFloat(bust.value);
      if (isNaN(u) || isNaN(b) || u <= 0 || b <= 0) { showErr('e1'); return; }
      var uIn = unit === 'cm' ? u / 2.54 : u, bIn = unit === 'cm' ? b / 2.54 : b;
      if (uIn < 22 || uIn > 52) { showErr('e2'); return; }
      if (bIn <= uIn) { showErr('e3'); return; }
      m = fromMeasure(uIn, bIn); m.uIn = uIn; m.bIn = bIn;
      if (!label(primary, m.band, m.d)) { showErr('e4'); return; }
      render();
      res.classList.add('vv-show');
      if (window.innerWidth < 860) res.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
    function render() {
      var uIn = m.uIn, bIn = m.bIn;
      $(root, '.vv-size').textContent = label(primary, m.band, m.d);
      $(root, '.vv-size-sys').textContent = t('sizeOf', { s: sysName(primary) });
      $(root, '.vv-bustline').textContent = t('bustW') + ' ' + (Math.round(bIn * 10) / 10) + ' in (' + Math.round(bIn * 2.54) + ' cm) · ' + t('underW') + ' ' + (Math.round(uIn * 10) / 10) + ' in (' + Math.round(uIn * 2.54) + ' cm)';
      $(root, '.vv-table thead tr').innerHTML = headHTML();
      $(root, '.vv-table tbody tr').innerHTML = rowHTML(m.band, m.d);
      var sis = sisters(m.band, m.d).filter(function (s) { return Math.abs(s.step) === 2; }).map(function (s) { return label(primary, s.band, s.d); });
      $(root, '.vv-sister').textContent = sis.length ? t('sister') + ' ' + sis.join(' ' + t('or') + ' ') : '';
    }
    applyLang();
    if (PAGE_LANG !== 'en') { var cmB = root.querySelector('.vv-units [data-unit="cm"]'); if (cmB) cmB.click(); }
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
      out.innerHTML = '<table class="vv-ctable"><thead><tr><th>' + t('cSys') + '</th><th>' + t('cSize') + '</th></tr></thead><tbody>' +
        SYS.map(function (s) { return '<tr' + (s === v.sys ? ' class="on"' : '') + '><td>' + sysName(s) + '</td><td>' + (label(s, v.band, v.d) || '–') + '</td></tr>'; }).join('') + '</tbody></table>';
    }
    get = picker(root, run); run(); LANG_HOOKS.push(function () { trStatic(root); run(); }); trStatic(root);
  });

  document.querySelectorAll('[data-vv="sister"]').forEach(function (root) {
    var out = $(root, '.vv-out'), get;
    function run() {
      var v = get(), list = [[-4, 2, t('s2s')], [-2, 1, t('s1s')], [0, 0, t('sYour')], [2, -1, t('s1l')], [4, -2, t('s2l')]];
      out.innerHTML = '<div class="vv-sis">' + list.map(function (l) {
        var t = label(v.sys, v.band + l[0], v.d + l[1]);
        return '<div class="vv-sis-i' + (l[0] === 0 ? ' on' : '') + '"><b>' + (t || '–') + '</b><span>' + l[2] + '</span></div>';
      }).join('') + '</div><p class="vv-note">' + t('sisNote') + '</p>';
    }
    get = picker(root, run); run(); LANG_HOOKS.push(function () { trStatic(root); run(); }); trStatic(root);
  });

  /* English pages: offer (never force) the translated version to visitors from a matching country */
  function offerPage() {
    if (PAGE_LANG !== 'en' || home === 'en' || saved === 'en') return;
    var alt = document.querySelector('link[rel="alternate"][hreflang="' + home + '"]');
    if (!alt || document.querySelector('.vv-lang-offer')) return;
    var a = document.createElement('a'); a.className = 'vv-lang-offer'; a.lang = home;
    a.href = alt.getAttribute('href').replace(/^https?:\/\/[^/]+/, '');
    a.textContent = (T[home] || T.en).viewIn + ' \u2192';
    var hdr = document.querySelector('.vv-nav'); if (hdr) hdr.insertAdjacentElement('afterend', a);
  }
  LANG_HOOKS.push(offerPage);
})();
