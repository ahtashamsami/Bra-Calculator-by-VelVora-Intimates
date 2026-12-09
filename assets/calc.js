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
  var T = {"en": {"lang": "Language", "title": "Find your size", "titleC": "Find your {c} bra size", "sub": "Measure without padding, or in a non-padded bra.", "in": "Inches", "cm": "Centimetres", "under": "Underbust (band) measurement", "underHint": "Snug around your ribcage, just below the bust.", "bust": "Bust measurement", "bustHint": "Loosely around the fullest part of your bust.", "eg": "e.g.", "calc": "Calculate my size", "sizeOf": "{s} size", "bustW": "Bust", "underW": "Underbust", "sister": "Sister sizes to try:", "or": "or", "e1": "Please enter both measurements.", "e2": "The underbust measurement looks out of range. Please check it.", "e3": "Your bust measurement should be larger than your underbust.", "e4": "Your size is outside our chart. Many specialist brands carry it, so check their own size guide.", "inpk": "India / Pakistan", "note": "Shows your size in US, UK, EU, Australian and Indian/Pakistani sizing, plus sister sizes. Sizes vary between brands, so treat this as your starting point.", "pSys": "Sizing system", "pBand": "Band", "pCup": "Cup", "cSys": "System", "cSize": "Size", "s2s": "Two bands smaller", "s1s": "One band smaller", "sYour": "Your size", "s1l": "One band larger", "s2l": "Two bands larger", "sisNote": "Same cup volume, different band. Go a band smaller if the band rides up, a band larger if it digs in.", "viewIn": "View this page in English"}, "es": {"lang": "Idioma", "title": "Encuentra tu talla", "titleC": "Encuentra tu talla de sujetador ({c})", "sub": "Mídete sin relleno o con un sujetador sin relleno.", "in": "Pulgadas", "cm": "Centímetros", "under": "Contorno bajo el pecho (banda)", "underHint": "Ajustado alrededor de las costillas, justo debajo del pecho.", "bust": "Contorno de pecho", "bustHint": "Sin apretar, por la parte más llena del pecho.", "eg": "p. ej.", "calc": "Calcular mi talla", "sizeOf": "Talla {s}", "bustW": "Pecho", "underW": "Bajo pecho", "sister": "Tallas hermanas para probar:", "or": "o", "e1": "Introduce ambas medidas.", "e2": "La medida bajo el pecho parece fuera de rango. Revísala.", "e3": "La medida del pecho debe ser mayor que la del contorno bajo el pecho.", "e4": "Tu talla está fuera de nuestra tabla. Muchas marcas especializadas la tienen; consulta su propia guía de tallas.", "inpk": "India / Pakistán", "note": "Muestra tu talla en los sistemas de EE. UU., Reino Unido, UE, Australia e India/Pakistán, además de las tallas hermanas. Las tallas varían entre marcas, así que tómala como punto de partida.", "pSys": "Sistema de tallas", "pBand": "Banda", "pCup": "Copa", "cSys": "Sistema", "cSize": "Talla", "s2s": "Dos bandas menos", "s1s": "Una banda menos", "sYour": "Tu talla", "s1l": "Una banda más", "s2l": "Dos bandas más", "sisNote": "Mismo volumen de copa, distinta banda. Baja una banda si se te sube, sube una banda si aprieta.", "viewIn": "Ver esta página en español"}, "fr": {"lang": "Langue", "title": "Trouvez votre taille", "titleC": "Trouvez votre taille de soutien-gorge ({c})", "sub": "Mesurez-vous sans rembourrage, ou avec un soutien-gorge non rembourré.", "in": "Pouces", "cm": "Centimètres", "under": "Tour de dessous de poitrine (bande)", "underHint": "Bien ajusté autour des côtes, juste sous la poitrine.", "bust": "Tour de poitrine", "bustHint": "Sans serrer, à l’endroit le plus fort de la poitrine.", "eg": "ex.", "calc": "Calculer ma taille", "sizeOf": "Taille {s}", "bustW": "Poitrine", "underW": "Dessous de poitrine", "sister": "Tailles sœurs à essayer :", "or": "ou", "e1": "Veuillez saisir les deux mesures.", "e2": "Le tour de dessous de poitrine semble hors limites. Vérifiez-le.", "e3": "Le tour de poitrine doit être plus grand que le tour de dessous de poitrine.", "e4": "Votre taille dépasse notre tableau. De nombreuses marques spécialisées la proposent : consultez leur guide des tailles.", "inpk": "Inde / Pakistan", "note": "Affiche votre taille en systèmes US, UK, UE, australien et indien/pakistanais, ainsi que les tailles sœurs. Les tailles varient selon les marques : c’est un point de départ.", "pSys": "Système de tailles", "pBand": "Tour de dos", "pCup": "Bonnet", "cSys": "Système", "cSize": "Taille", "s2s": "Deux tours de dos en moins", "s1s": "Un tour de dos en moins", "sYour": "Votre taille", "s1l": "Un tour de dos en plus", "s2l": "Deux tours de dos en plus", "sisNote": "Même volume de bonnet, autre tour de dos. Prenez plus petit si la bande remonte, plus grand si elle serre.", "viewIn": "Voir cette page en français"}, "de": {"lang": "Sprache", "title": "Finde deine Größe", "titleC": "Finde deine BH-Größe ({c})", "sub": "Ohne Polster messen oder in einem ungepolsterten BH.", "in": "Zoll", "cm": "Zentimeter", "under": "Unterbrustumfang (Unterband)", "underHint": "Eng um den Brustkorb, direkt unter der Brust.", "bust": "Brustumfang", "bustHint": "Locker über die vollste Stelle der Brust.", "eg": "z. B.", "calc": "Meine Größe berechnen", "sizeOf": "Größe {s}", "bustW": "Brust", "underW": "Unterbrust", "sister": "Schwestergrößen zum Probieren:", "or": "oder", "e1": "Bitte beide Maße eingeben.", "e2": "Der Unterbrustumfang scheint außerhalb des Bereichs zu liegen. Bitte prüfen.", "e3": "Der Brustumfang sollte größer sein als der Unterbrustumfang.", "e4": "Deine Größe liegt außerhalb unserer Tabelle. Viele Spezialmarken führen sie, prüfe deren Größentabelle.", "inpk": "Indien / Pakistan", "note": "Zeigt deine Größe in US-, UK-, EU-, australischen und indisch/pakistanischen Größen sowie Schwestergrößen. Größen variieren je nach Marke, also nimm sie als Ausgangspunkt.", "pSys": "Größensystem", "pBand": "Unterband", "pCup": "Körbchen", "cSys": "System", "cSize": "Größe", "s2s": "Zwei Bänder kleiner", "s1s": "Ein Band kleiner", "sYour": "Deine Größe", "s1l": "Ein Band größer", "s2l": "Zwei Bänder größer", "sisNote": "Gleiches Körbchenvolumen, anderes Unterband. Ein Band kleiner, wenn es hochrutscht, ein Band größer, wenn es einschneidet.", "viewIn": "Diese Seite auf Deutsch ansehen"}, "it": {"lang": "Lingua", "title": "Trova la tua taglia", "titleC": "Trova la tua taglia di reggiseno ({c})", "sub": "Misurati senza imbottitura o con un reggiseno non imbottito.", "in": "Pollici", "cm": "Centimetri", "under": "Sottoseno (fascia)", "underHint": "Aderente intorno alla cassa toracica, appena sotto il seno.", "bust": "Circonferenza seno", "bustHint": "Morbida, nel punto più pieno del seno.", "eg": "es.", "calc": "Calcola la mia taglia", "sizeOf": "Taglia {s}", "bustW": "Seno", "underW": "Sottoseno", "sister": "Taglie sorelle da provare:", "or": "o", "e1": "Inserisci entrambe le misure.", "e2": "La misura del sottoseno sembra fuori intervallo. Controllala.", "e3": "La circonferenza del seno deve essere maggiore del sottoseno.", "e4": "La tua taglia è fuori dalla nostra tabella. Molti marchi specializzati la offrono: controlla la loro guida alle taglie.", "inpk": "India / Pakistan", "note": "Mostra la tua taglia nei sistemi USA, UK, UE, australiano e indiano/pakistano, più le taglie sorelle. Le taglie variano tra i marchi, quindi considerala un punto di partenza.", "pSys": "Sistema di taglie", "pBand": "Fascia", "pCup": "Coppa", "cSys": "Sistema", "cSize": "Taglia", "s2s": "Due fasce in meno", "s1s": "Una fascia in meno", "sYour": "La tua taglia", "s1l": "Una fascia in più", "s2l": "Due fasce in più", "sisNote": "Stesso volume di coppa, fascia diversa. Scendi di una fascia se sale, sali di una se stringe.", "viewIn": "Vedi questa pagina in italiano"}, "pt": {"lang": "Idioma", "title": "Descubra o seu tamanho", "titleC": "Descubra o seu tamanho de sutiã ({c})", "sub": "Meça sem enchimento ou com um sutiã sem bojo.", "in": "Polegadas", "cm": "Centímetros", "under": "Medida abaixo do busto (faixa)", "underHint": "Justa em volta das costelas, logo abaixo do busto.", "bust": "Medida do busto", "bustHint": "Solta, na parte mais cheia do busto.", "eg": "ex.", "calc": "Calcular o meu tamanho", "sizeOf": "Tamanho {s}", "bustW": "Busto", "underW": "Abaixo do busto", "sister": "Tamanhos irmãos para experimentar:", "or": "ou", "e1": "Introduza as duas medidas.", "e2": "A medida abaixo do busto parece fora do intervalo. Verifique-a.", "e3": "A medida do busto deve ser maior do que a medida abaixo do busto.", "e4": "O seu tamanho está fora da nossa tabela. Muitas marcas especializadas têm-no; consulte o guia de tamanhos delas.", "inpk": "Índia / Paquistão", "note": "Mostra o seu tamanho nos sistemas dos EUA, Reino Unido, UE, Austrália e Índia/Paquistão, além dos tamanhos irmãos. Os tamanhos variam entre marcas, por isso use-o como ponto de partida.", "pSys": "Sistema de tamanhos", "pBand": "Faixa", "pCup": "Bojo", "cSys": "Sistema", "cSize": "Tamanho", "s2s": "Duas faixas abaixo", "s1s": "Uma faixa abaixo", "sYour": "O seu tamanho", "s1l": "Uma faixa acima", "s2l": "Duas faixas acima", "sisNote": "Mesmo volume de bojo, faixa diferente. Desça uma faixa se ela sobe, suba uma se aperta.", "viewIn": "Ver esta página em português"}, "nl": {"lang": "Taal", "title": "Vind je maat", "titleC": "Vind je BH-maat ({c})", "sub": "Meet zonder vulling, of in een BH zonder vulling.", "in": "Inch", "cm": "Centimeter", "under": "Onderborstomvang (band)", "underHint": "Strak om je ribbenkast, net onder de borst.", "bust": "Borstomvang", "bustHint": "Losjes om het volste deel van je borst.", "eg": "bijv.", "calc": "Bereken mijn maat", "sizeOf": "Maat {s}", "bustW": "Borst", "underW": "Onderborst", "sister": "Zustermaten om te proberen:", "or": "of", "e1": "Vul beide maten in.", "e2": "De onderborstomvang lijkt buiten het bereik te liggen. Controleer deze.", "e3": "Je borstomvang moet groter zijn dan je onderborstomvang.", "e4": "Je maat valt buiten onze tabel. Veel gespecialiseerde merken hebben hem; bekijk hun eigen maattabel.", "inpk": "India / Pakistan", "note": "Toont je maat in Amerikaanse, Britse, Europese, Australische en Indiase/Pakistaanse maten, plus zustermaten. Maten verschillen per merk, dus zie dit als startpunt.", "pSys": "Maatsysteem", "pBand": "Band", "pCup": "Cup", "cSys": "Systeem", "cSize": "Maat", "s2s": "Twee banden kleiner", "s1s": "Eén band kleiner", "sYour": "Jouw maat", "s1l": "Eén band groter", "s2l": "Twee banden groter", "sisNote": "Zelfde cupvolume, andere band. Een band kleiner als hij omhoog kruipt, een band groter als hij knelt.", "viewIn": "Bekijk deze pagina in het Nederlands"}, "pl": {"lang": "Język", "title": "Znajdź swój rozmiar", "titleC": "Znajdź swój rozmiar biustonosza ({c})", "sub": "Mierz bez wkładek lub w biustonoszu bez usztywnienia.", "in": "Cale", "cm": "Centymetry", "under": "Obwód pod biustem (pas)", "underHint": "Ciasno wokół klatki piersiowej, tuż pod biustem.", "bust": "Obwód biustu", "bustHint": "Luźno w najpełniejszym miejscu biustu.", "eg": "np.", "calc": "Oblicz mój rozmiar", "sizeOf": "Rozmiar {s}", "bustW": "Biust", "underW": "Pod biustem", "sister": "Rozmiary siostrzane do przymierzenia:", "or": "lub", "e1": "Wpisz oba pomiary.", "e2": "Obwód pod biustem wydaje się poza zakresem. Sprawdź go.", "e3": "Obwód biustu powinien być większy niż obwód pod biustem.", "e4": "Twój rozmiar wykracza poza naszą tabelę. Wiele specjalistycznych marek go oferuje, sprawdź ich tabelę rozmiarów.", "inpk": "Indie / Pakistan", "note": "Pokazuje rozmiar w systemach USA, UK, UE, australijskim i indyjskim/pakistańskim oraz rozmiary siostrzane. Rozmiary różnią się między markami, więc traktuj wynik jako punkt wyjścia.", "pSys": "System rozmiarów", "pBand": "Obwód", "pCup": "Miseczka", "cSys": "System", "cSize": "Rozmiar", "s2s": "Dwa obwody mniej", "s1s": "Jeden obwód mniej", "sYour": "Twój rozmiar", "s1l": "Jeden obwód więcej", "s2l": "Dwa obwody więcej", "sisNote": "Ta sama pojemność miseczki, inny obwód. Mniejszy obwód, gdy pas podjeżdża, większy, gdy uciska.", "viewIn": "Zobacz tę stronę po polsku"}, "sv": {"lang": "Språk", "title": "Hitta din storlek", "titleC": "Hitta din BH-storlek ({c})", "sub": "Mät utan vaddering, eller i en ovadderad BH.", "in": "Tum", "cm": "Centimeter", "under": "Underbystmått (band)", "underHint": "Tätt runt bröstkorgen, precis under bysten.", "bust": "Bystmått", "bustHint": "Löst runt den fylligaste delen av bysten.", "eg": "t.ex.", "calc": "Beräkna min storlek", "sizeOf": "Storlek {s}", "bustW": "Byst", "underW": "Underbyst", "sister": "Systerstorlekar att prova:", "or": "eller", "e1": "Ange båda måtten.", "e2": "Underbystmåttet verkar ligga utanför intervallet. Kontrollera det.", "e3": "Bystmåttet ska vara större än underbystmåttet.", "e4": "Din storlek ligger utanför vår tabell. Många specialmärken har den, så kolla deras storleksguide.", "inpk": "Indien / Pakistan", "note": "Visar din storlek i amerikanska, brittiska, europeiska, australiska och indiska/pakistanska storlekar, plus systerstorlekar. Storlekar varierar mellan märken, så se det som en utgångspunkt.", "pSys": "Storlekssystem", "pBand": "Band", "pCup": "Kupa", "cSys": "System", "cSize": "Storlek", "s2s": "Två band mindre", "s1s": "Ett band mindre", "sYour": "Din storlek", "s1l": "Ett band större", "s2l": "Två band större", "sisNote": "Samma kupvolym, annat band. Ett band mindre om det åker upp, ett band större om det skaver.", "viewIn": "Visa sidan på svenska"}}; /* filled from .site-src/i18n.json by build_all.py */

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
