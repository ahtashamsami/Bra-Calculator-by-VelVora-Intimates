/* VelVora cookie consent (GDPR / ePrivacy / UK PECR).
   - Shows an Accept / Reject banner until the visitor chooses (equal buttons, no pre-ticked boxes).
   - Saves the choice in localStorage "vv_consent" (strictly necessary) and asks again after 12 months.
   - Honours Global Privacy Control as a rejection.
   - Google Tag Manager (GTM-T9LSM3P5) loads on every page with Google Consent Mode v2 set to "denied"
     (see GTM_HEAD in .site-src/lib.py). "Accept" sends gtag('consent','update',{analytics_storage:'granted'});
     "Reject" sends 'denied'. Ads signals always stay denied.
   - Other non-essential scripts can be added as <script type="text/plain" data-consent="analytics" data-src="...">
     (or inline body); they are only activated after "Accept".
   - Any element with [data-vv-cookie-settings] reopens the banner. */
(function () {
  var KEY = 'vv_consent', MAX = 365 * 864e5, VER = 1;
  function read() {
    try {
      var c = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (c && c.v === VER && Date.now() - c.t < MAX) return c;
    } catch (e) {}
    return null;
  }
  function save(ok) {
    var c = { v: VER, analytics: !!ok, t: Date.now() };
    try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {}
    return c;
  }
  function activate() {
    var s = document.querySelectorAll('script[type="text/plain"][data-consent]');
    for (var i = 0; i < s.length; i++) {
      var o = s[i], n = document.createElement('script');
      if (o.dataset.src) n.src = o.dataset.src; else n.text = o.text;
      o.parentNode.replaceChild(n, o);
    }
  }
  var bar;
  function hide() { if (bar) { bar.hidden = true; } }
  function gconsent(ok) {
    window.dataLayer = window.dataLayer || [];
    if (typeof window.gtag !== 'function') window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag('consent', 'update', { analytics_storage: ok ? 'granted' : 'denied' });
    window.dataLayer.push({ event: 'vv_consent_update', vv_analytics: ok ? 'granted' : 'denied' });
  }
  function decide(ok) {
    var c = save(ok); hide(); gconsent(!!ok);
    if (c.analytics) activate();
    try { document.dispatchEvent(new CustomEvent('vv:consent', { detail: c })); } catch (e) {}
  }
  function show(focus) {
    if (!bar) {
      bar = document.createElement('div');
      bar.className = 'vv-cookie';
      bar.setAttribute('role', 'dialog');
      bar.setAttribute('aria-live', 'polite');
      bar.setAttribute('aria-label', 'Cookie consent');
      bar.innerHTML = '<div class="vv-cookie-in"><p><b>Your privacy</b> We only use what is strictly necessary to run this site. ' +
        'With your OK we also use Google Analytics cookies to count visits and see which pages help most. Your measurements never leave your device. ' +
        '<a href="/cookie-policy">Cookie Policy</a> &middot; <a href="/privacy-policy">Privacy Policy</a></p>' +
        '<div class="vv-cookie-btns"><button type="button" class="vv-cbtn" data-c="0">Reject</button>' +
        '<button type="button" class="vv-cbtn" data-c="1">Accept</button></div></div>';
      bar.addEventListener('click', function (e) {
        var b = e.target.closest('[data-c]');
        if (b) decide(b.getAttribute('data-c') === '1');
      });
      document.body.appendChild(bar);
    }
    bar.hidden = false;
    if (focus) { var first = bar.querySelector('button'); if (first) first.focus(); }
  }
  window.vvConsent = { get: read, open: show };
  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('[data-vv-cookie-settings]');
    if (t) { e.preventDefault(); show(true); }
  });
  function init() {
    var c = read();
    if (!c && navigator.globalPrivacyControl === true) c = save(false);
    if (c) { if (c.analytics) activate(); }
    else show(false);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
