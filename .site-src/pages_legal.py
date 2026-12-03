"""Legal pages: Privacy Policy (with GDPR / UK GDPR rights), Terms & Conditions, Cookie Policy.

These are templates written to match what the site really does (static pages on Cloudflare,
calculator runs in the browser, Google Tag Manager + Google Analytics with Consent Mode v2,
no ads / other third-party embeds). Have them checked by a lawyer; they are not legal advice.
Analytics cookies are only set after "Accept" (see GTM_HEAD in lib.py and assets/consent.js).
If you add ads or other tracking, update the Privacy and Cookie policies first.
"""
from lib import page, hero, clean, BRAND, DOMAIN

# ---- FILL THESE IN -------------------------------------------------------------
LEGAL = {
    "company":  "ECORZO LLC",          # legal entity that owns VelVora Intimates
    "address":  "224 W 35th St STE 500, New York, NY 10001, United States",
    "phone":    "+1 646 427 6802",
    "email":    '<a href="mailto:Director@ecorzo.net">Director@ecorzo.net</a>',              # inbox you actually read
    "country":  "the State of New York, United States",                            # governing law / courts for the Terms
    "eu_rep":   "",                                     # optional: EU/UK representative (Art. 27), if appointed
}
UPDATED = "4 December 2026"
# -------------------------------------------------------------------------------

def _contact():
    L = LEGAL
    rep = f'<li><b>EU/UK representative:</b> {L["eu_rep"]}</li>' if L["eu_rep"] else ''
    return (f'<ul><li><b>Controller:</b> {L["company"]}, trading as {BRAND}</li>'
            f'<li><b>Address:</b> {L["address"]}</li><li><b>Phone:</b> <a href="tel:{L['phone'].replace(' ','')}">{L["phone"]}</a></li><li><b>Email:</b> {L["email"]}</li>{rep}</ul>')

def _upd():
    return f'<p class="vv-legal-upd"><b>Last updated:</b> {UPDATED}</p>'


def build_privacy():
    body = hero("Legal", "Privacy Policy",
        f"How {BRAND} handles personal data on brabustcalculator.com, and the rights you have under the GDPR and other privacy laws.") + f'''<div class="prose vv-legal">
{_upd()}
<div class="vv-qa"><p><b>In short:</b> the bra size calculator runs entirely in your browser. Your measurements are never sent to us or stored. We use Google Analytics (through Google Tag Manager) to understand how the site is used, but analytics cookies are only set if you click "Accept". We do not use advertising cookies and we do not sell personal data.</p></div>

<h2>1. Who we are</h2>
<p>This website, brabustcalculator.com (the "site"), is run by {BRAND}. For the purposes of the EU General Data Protection Regulation (GDPR) and the UK GDPR, the data controller is:</p>
{_contact()}

<h2>2. What data we collect and why</h2>
<h3>a) Measurements you enter in our tools</h3>
<p>The bra size calculator, converter, sister size and other tools work entirely on your device using JavaScript. The underbust, bust and size values you enter are <b>not sent to our servers, not stored and not shared</b>. When you close or reload the page, they are gone.</p>
<h3>b) Technical data needed to deliver the site</h3>
<p>Like every website, when your browser requests a page our hosting and security provider, Cloudflare, automatically processes technical data such as your IP address, browser type, the page requested, the referring page and the date and time. This is used only to deliver the site, keep it secure (for example to block attacks and abuse) and fix errors.</p>
<p><b>Legal basis:</b> our legitimate interest in running a secure, working website (GDPR Art. 6(1)(f)). We do not use this data to identify you or build a profile.</p>
<h3>c) Your cookie choice</h3>
<p>When you choose "Accept" or "Reject" on our cookie banner, your choice is saved in your browser's local storage so we do not ask again on every page. See our <a href="{{P}}cookie-policy.html">Cookie Policy</a>.</p>
<p><b>Legal basis:</b> this is strictly necessary to respect your choice and to comply with our legal obligations (GDPR Art. 6(1)(c) and (f)).</p>
<h3>d) Website analytics (Google Analytics, only with your consent)</h3>
<p>We use <b>Google Tag Manager</b> and <b>Google Analytics 4</b>, provided by Google Ireland Limited / Google LLC, to count visits and see which pages and tools are useful. If you click "Accept" on the cookie banner, Google Analytics sets cookies and collects usage data such as the pages you view, how you reached the site, your approximate location (country/city, derived from a shortened IP address), device and browser type, and the date and time of your visit. Your calculator measurements are never included.</p>
<p>If you click "Reject" (or have not chosen yet, or your browser sends a Global Privacy Control signal), no analytics cookies are set. We use Google Consent Mode, which means Google may still receive basic, cookieless signals (for example that a page was loaded and that consent was denied) without any identifier stored on your device. We do not use Google Analytics data for advertising, and Google signals and ad personalisation are not enabled.</p>
<p><b>Legal basis:</b> your consent (GDPR Art. 6(1)(a)). You can withdraw it at any time with the "Cookie settings" link in the footer.</p>
<h3>e) When you contact us</h3>
<p>If you email us, we receive your email address, name (if you give it) and whatever you write. We use it only to reply and keep a record of the conversation.</p>
<p><b>Legal basis:</b> our legitimate interest in answering your message, or taking steps at your request (GDPR Art. 6(1)(b) and (f)).</p>

<h2>3. What we do not do</h2>
<ul><li>We do not set analytics cookies unless you accept them.</li>
<li>We do not show advertising or use advertising or social media pixels.</li>
<li>Apart from Google Tag Manager / Google Analytics described above, we do not load third-party fonts, videos or embeds that could track you.</li>
<li>We do not sell, rent or trade personal data.</li>
<li>We do not make automated decisions with legal or similar effects about you.</li></ul>
<p>If we ever add other analytics, advertising or similar tools, we will update this policy and the Cookie Policy first.</p>

<h2>4. Who we share data with</h2>
<p>We use <b>Cloudflare, Inc.</b> to host and protect the site. Cloudflare acts as our processor under a data processing agreement and may process technical data in the United States and other countries. Transfers out of the EU/UK are protected by the EU&ndash;US Data Privacy Framework (and its UK extension), to which Cloudflare is certified, and by Standard Contractual Clauses. You can read <a href="https://www.cloudflare.com/privacypolicy/" rel="noopener">Cloudflare's privacy policy</a>.</p>
<p>If you accept analytics cookies, we use <b>Google</b> (Google Ireland Limited for users in the EEA/UK and Switzerland, and Google LLC) as our processor for Google Analytics and Google Tag Manager. Data may be transferred to the United States; Google is certified under the EU&ndash;US Data Privacy Framework (and its UK extension) and also uses Standard Contractual Clauses. See <a href="https://policies.google.com/privacy" rel="noopener">Google's privacy policy</a> and <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">how Google uses data from sites that use its services</a>.</p>
<p>We may also disclose data if the law requires it, or to protect our rights, users or the public.</p>

<h2>5. How long we keep data</h2>
<ul><li><b>Calculator measurements:</b> never stored.</li>
<li><b>Technical / security logs:</b> kept by Cloudflare for a short period (normally no more than 30 days) unless needed to investigate abuse.</li>
<li><b>Google Analytics data:</b> kept in Google Analytics for no more than 14 months, then deleted automatically. Analytics cookies on your device expire after up to 2 years, or sooner if you clear them or withdraw consent.</li>
<li><b>Cookie choice:</b> stays in your browser until you clear it or change it; we ask again after 12 months.</li>
<li><b>Emails:</b> kept for up to 2 years after our last contact, then deleted, unless we need them longer for a legal reason.</li></ul>

<h2 id="gdpr-rights">6. Your rights under the GDPR and UK GDPR</h2>
<p>If you are in the European Economic Area, the United Kingdom or Switzerland, you have the following rights over your personal data:</p>
<ul><li><b>Access:</b> ask for a copy of the personal data we hold about you.</li>
<li><b>Rectification:</b> ask us to correct inaccurate or incomplete data.</li>
<li><b>Erasure ("right to be forgotten"):</b> ask us to delete your data.</li>
<li><b>Restriction:</b> ask us to limit how we use your data.</li>
<li><b>Data portability:</b> receive data you gave us in a common, machine-readable format.</li>
<li><b>Objection:</b> object to processing based on our legitimate interests.</li>
<li><b>Withdraw consent:</b> where we rely on consent, change your mind at any time using <button type="button" class="vv-linkbtn" data-vv-cookie-settings>Cookie settings</button>. This does not affect processing before you withdrew.</li>
<li><b>Complain:</b> lodge a complaint with your local data protection authority, for example the authority in your EU country, or the Information Commissioner's Office (ICO) in the UK.</li></ul>
<p>To use any of these rights, email us at {LEGAL["email"]}. We will reply within one month. We may ask you to confirm your identity first. Because the calculator does not store your measurements, we usually hold very little or no data about you.</p>

<h2>7. Other privacy laws</h2>
<p>Wherever you live, including in the United States (for example California), Canada, India, Pakistan or Australia, you can ask us what personal data we hold about you and ask us to correct or delete it. We do not sell or share personal data for cross-context behavioural advertising. We honour Global Privacy Control (GPC) browser signals as a choice to reject non-essential cookies.</p>

<h2>8. Children</h2>
<p>Some of our guides, such as the first bra size guide, are written for teens and their parents. The site does not ask for or knowingly collect personal data from children. If you are under 16, please ask a parent or guardian before contacting us by email. If you believe a child has sent us personal data, contact us and we will delete it.</p>

<h2>9. Security</h2>
<p>The site is served only over encrypted HTTPS. Because the calculator works in your browser, your measurements never travel over the internet. No method of transmission or storage is completely secure, but we take reasonable steps to protect the data we handle.</p>

<h2>10. Links to other websites</h2>
<p>Our pages may link to other websites. We are not responsible for their privacy practices, so please read their policies.</p>

<h2>11. Changes to this policy</h2>
<p>We may update this policy when the site or the law changes. The "Last updated" date at the top shows the latest version. If a change is significant, we will show a notice on the site.</p>

<h2>12. Contact us</h2>
<p>Questions about this policy or your data? Email {LEGAL["email"]} call {LEGAL["phone"]}, or write to {LEGAL["company"]}, {LEGAL["address"]}.</p>
<p>See also our <a href="{{P}}terms-and-conditions.html">Terms &amp; Conditions</a> and <a href="{{P}}cookie-policy.html">Cookie Policy</a>.</p>
</div>'''
    desc = f"Privacy Policy for brabustcalculator.com by {BRAND}: what data we collect, how analytics works only with your consent, how the calculator keeps your measurements private, and your GDPR rights."
    page("privacy-policy.html", f"Privacy Policy | {BRAND}", desc, body, None,
         [{"@context":"https://schema.org","@type":"WebPage","name":"Privacy Policy","url":clean("privacy-policy.html"),"description":desc,"dateModified":"2026-12-04",
           "publisher":{"@type":"Organization","name":BRAND,"url":DOMAIN+"/"}}], 0.2)


def build_terms():
    body = hero("Legal", "Terms &amp; Conditions",
        "The rules for using brabustcalculator.com and its free bra size tools and guides.") + f'''<div class="prose vv-legal">
{_upd()}
<h2>1. About these terms</h2>
<p>These Terms &amp; Conditions ("Terms") apply to your use of brabustcalculator.com (the "site"), run by {LEGAL["company"]}, trading as {BRAND} ("we", "us", "our"). By using the site you agree to these Terms. If you do not agree, please do not use the site.</p>

<h2>2. What the site provides</h2>
<p>The site offers free bra size and bust size calculators, size charts, converters and guides. You do not need an account and we do not charge for these tools.</p>

<h2>3. Results are a guide only</h2>
<p>Calculator results, size charts and conversions are <b>estimates and a starting point</b>. Bra sizes vary between brands, styles, fabrics and countries, and body measurements can change. We cannot guarantee that a size from the site will fit you. Always check the fit and the size guide of the brand you are buying from.</p>
<p>The content on this site is general information. It is <b>not medical advice</b>. If you have pain, a medical condition, are pregnant or nursing, or have had surgery, please speak to a qualified health professional or a professional bra fitter.</p>

<h2>4. Acceptable use</h2>
<p>You agree not to:</p>
<ul><li>use the site in any way that breaks the law or harms others;</li>
<li>try to gain unauthorised access to, overload or disrupt the site or its servers;</li>
<li>use bots, scrapers or other automated tools to copy large parts of the site, except for normal search engine indexing;</li>
<li>copy, republish or sell our content in breach of section 5.</li></ul>

<h2>5. Intellectual property</h2>
<p>All content on the site, including text, size charts, calculators and code, images, illustrations, logos and the {BRAND} name, belongs to us or our licensors and is protected by copyright and trade mark laws. You may view, print and share pages for your own personal, non-commercial use, and you may link to any page. Any other use needs our written permission.</p>

<h2>6. Links to other websites</h2>
<p>The site may link to websites we do not control. We are not responsible for their content, products or privacy practices.</p>

<h2>7. Availability and changes</h2>
<p>We aim to keep the site available and accurate, but we may change, suspend or remove any part of it at any time without notice, and we do not promise it will be free of errors or interruptions.</p>

<h2>8. Disclaimer</h2>
<p>The site is provided "as is" and "as available". To the extent the law allows, we give no warranties of any kind, express or implied, including about accuracy, fitness for a particular purpose or non-infringement.</p>

<h2>9. Limitation of liability</h2>
<p>To the extent the law allows, we are not liable for any indirect, incidental or consequential loss, or for any loss arising from buying products based on results from the site (for example the cost of returns or exchanges). Nothing in these Terms limits liability that cannot be limited by law, such as liability for death or personal injury caused by negligence, or for fraud, and nothing affects your statutory rights as a consumer.</p>

<h2>10. Privacy</h2>
<p>How we handle personal data is explained in our <a href="{{P}}privacy-policy.html">Privacy Policy</a> and <a href="{{P}}cookie-policy.html">Cookie Policy</a>.</p>

<h2>11. Changes to these Terms</h2>
<p>We may update these Terms from time to time. The "Last updated" date shows the current version. If you keep using the site after a change, you accept the updated Terms.</p>

<h2>12. Governing law</h2>
<p>These Terms are governed by the laws of {LEGAL["country"]}, and the courts of {LEGAL["country"]} have jurisdiction. If you are a consumer living in the EU or UK, you also keep the protection of the mandatory laws of your country and may bring a claim in your local courts.</p>

<h2>13. Contact</h2>
<p>Questions about these Terms? Email {LEGAL["email"]} call {LEGAL["phone"]}, or write to {LEGAL["company"]}, {LEGAL["address"]}.</p>
</div>'''
    desc = f"Terms & Conditions for using brabustcalculator.com by {BRAND}: free bra size tools, results as a guide only, acceptable use, intellectual property and liability."
    page("terms-and-conditions.html", f"Terms & Conditions | {BRAND}", desc, body, None,
         [{"@context":"https://schema.org","@type":"WebPage","name":"Terms & Conditions","url":clean("terms-and-conditions.html"),"description":desc,"dateModified":"2026-12-01",
           "publisher":{"@type":"Organization","name":BRAND,"url":DOMAIN+"/"}}], 0.2)


def build_cookies():
    body = hero("Legal", "Cookie Policy",
        "Which cookies and similar technologies brabustcalculator.com uses, and how to control them.") + f'''<div class="prose vv-legal">
{_upd()}
<div class="vv-qa"><p><b>In short:</b> we only set Google Analytics cookies if you click "Accept". We never use advertising cookies. We always store your cookie choice, and our security provider may set a strictly necessary cookie to protect the site.</p></div>

<h2>1. What are cookies?</h2>
<p>Cookies are small text files a website saves in your browser. Similar technologies, such as local storage, let a site remember information on your device. Under the EU ePrivacy rules, the GDPR and the UK PECR, sites may use <b>strictly necessary</b> cookies without consent, but need your consent for any others.</p>

<h2>2. What we use</h2>
<div class="tbl"><table><thead><tr><th>Name</th><th>Provider</th><th>Type</th><th>Purpose</th><th>Duration</th></tr></thead><tbody>
<tr><td><code>vv_consent</code></td><td>{BRAND} (this site)</td><td>Local storage, strictly necessary</td><td>Remembers whether you accepted or rejected non-essential cookies, so the banner does not appear on every page.</td><td>Until you clear it; we ask again after 12 months</td></tr>
<tr><td><code>__cf_bm</code>, <code>cf_clearance</code></td><td>Cloudflare</td><td>Cookie, strictly necessary</td><td>Only set if Cloudflare's security checks are triggered, to tell real visitors from bots and block attacks.</td><td>30 minutes (<code>__cf_bm</code>), up to 1 year (<code>cf_clearance</code>)</td></tr>
<tr><td><code>_ga</code></td><td>Google Analytics</td><td>Cookie, analytics (only after "Accept")</td><td>Tells visits from the same browser apart so we can count visitors without knowing who you are.</td><td>2 years</td></tr>
<tr><td><code>_ga_&lt;ID&gt;</code></td><td>Google Analytics</td><td>Cookie, analytics (only after "Accept")</td><td>Keeps track of the current visit (session).</td><td>2 years</td></tr>
</tbody></table></div>
<p>The site also loads <b>Google Tag Manager</b> (googletagmanager.com), a tool that manages which of the scripts above run. It does not set cookies itself. It uses Google Consent Mode, so until you click "Accept" no analytics cookies are set and Google only receives basic cookieless signals.</p>
<p><b>Calculator data:</b> the measurements you type into our tools stay in the page in your browser and are not saved in cookies or storage.</p>
<p><b>Not used:</b> we do not use advertising cookies, social media pixels or any other third-party tracking.</p>

<h2>3. Your choice</h2>
<p>When you first visit, a banner lets you <b>Accept</b> or <b>Reject</b> non-essential cookies. Both buttons are equal and rejecting has no effect on how the tools work. If you accept, Google Analytics cookies are set; if you reject, they are not. If we add other tools in future, we will update this policy first.</p>
<p>You can change your choice at any time: <button type="button" class="vv-linkbtn" data-vv-cookie-settings>Open cookie settings</button> (also linked in the footer of every page).</p>
<p>If your browser sends a Global Privacy Control (GPC) signal, we treat it as a rejection of non-essential cookies.</p>

<h2>4. Browser controls</h2>
<p>You can also block or delete cookies and local storage in your browser settings. Blocking strictly necessary items may mean the cookie banner appears again or that security checks repeat. Help pages: <a href="https://support.google.com/chrome/answer/95647" rel="noopener">Chrome</a>, <a href="https://support.mozilla.org/kb/clear-cookies-and-site-data-firefox" rel="noopener">Firefox</a>, <a href="https://support.apple.com/guide/safari/manage-cookies-sfri11471/mac" rel="noopener">Safari</a>, <a href="https://support.microsoft.com/microsoft-edge/delete-cookies-in-microsoft-edge-63947406-40ac-c3b8-57b9-2a946a29ae09" rel="noopener">Edge</a>.</p>

<h2>5. More information</h2>
<p>See our <a href="{{P}}privacy-policy.html">Privacy Policy</a> for how we handle personal data and your GDPR rights. Questions? Email {LEGAL["email"]}.</p>
</div>'''
    desc = f"Cookie Policy for brabustcalculator.com by {BRAND}: Google Analytics cookies only with your consent, no ad cookies. See what is stored and change your settings any time."
    page("cookie-policy.html", f"Cookie Policy | {BRAND}", desc, body, None,
         [{"@context":"https://schema.org","@type":"WebPage","name":"Cookie Policy","url":clean("cookie-policy.html"),"description":desc,"dateModified":"2026-12-04",
           "publisher":{"@type":"Organization","name":BRAND,"url":DOMAIN+"/"}}], 0.2)


def build_legal():
    build_privacy(); build_terms(); build_cookies()
