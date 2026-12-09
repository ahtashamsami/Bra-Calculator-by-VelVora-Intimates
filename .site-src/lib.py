import html, json, os, re
DOMAIN = "https://brabustcalculator.com"
BRAND = "VelVora Intimates"
OUT = None
PAGES = []  # (path, priority)

US = ['AA','A','B','C','D','DD','DDD','G','H','I','J','K','L','M']
UK = ['AA','A','B','C','D','DD','E','F','FF','G','GG','H','HH','J']
EU = ['AA','A','B','C','D','E','F','G','H','I','J','K','L','M']
CUPS = {'US':US,'UK':UK,'EU':EU,'AU':UK,'IN':UK}
SYS = ['US','UK','EU','AU','IN']
LABEL = {'US':'US','UK':'UK','EU':'EU','AU':'AU / NZ','IN':'India / Pakistan'}
SHORT = {'US':'US','UK':'UK','EU':'EU','AU':'AU','IN':'IN/PK'}
def band_out(s,b): return 70+(b-32)//2*5 if s=='EU' else (b-22 if s=='AU' else b)
def size(s,band,d):
    if band<28 or band>52 or d<0 or d>=len(US): return None
    return f"{band_out(s,band)}{CUPS[s][d]}"
def from_measure(u,b):
    band=round(u)
    if band%2: band+=1
    band=max(band,28)
    return band, max(0, round(b-band))
def sisters(band,d):
    return [(band+x,d+y) for x,y in ((-2,1),(2,-1)) if size('US',band+x,d+y)]

e = html.escape
def clean(path):
    p = path.replace('index.html','')
    if p.endswith('.html'): p = p[:-5]
    return DOMAIN + '/' + p

NAV = [("index.html","Calculator","calc"),("bra-size-chart.html","Size Chart","chart"),("bra-size-converter.html","Converter","conv"),("sister-size-calculator.html","Sister Sizes","sister"),("bra-type-scanner.html","Bra Scanner","scan"),("blog/index.html","Blog","blog")]
def nav(pre, cur, lang='en'):
    items = NAV_LANG.get(lang, NAV)
    links = ''.join(f'<a href="{pre}{h}"{" aria-current=\"page\"" if k==cur else ""}>{t}</a>' for h,t,k in items)
    return f'''<header class="vv-nav"><div class="vv-nav-in">
<a class="vv-brand" href="{pre}{LANG_PAGES.get(lang,"index.html")}"><img src="{pre}favicon.png" alt="" width="36" height="36"><span>{BRAND}</span></a>
<nav class="vv-links" aria-label="Main">{links}</nav></div></header>'''

FOOTCOLS = [
 ("Tools",[("index.html","Bra Size Calculator"),("bra-size-chart.html","Bra Size Chart"),("bra-size-converter.html","Bra Size Converter"),("sister-size-calculator.html","Sister Size Calculator"),("sizes/index.html","Bra Size by Measurements"),("about.html","About & Sizing Method")]),
 ("By country",[("bra-size-calculator-uk.html","UK Bra Size Calculator"),("bra-size-calculator-india.html","India Bra Size Calculator"),("bra-size-calculator-australia.html","Australia Bra Size Calculator"),("bra-size-calculator-pakistan.html","Pakistan Bra Size Calculator")]),
 ("Guides",[("sports-bra-size-calculator.html","Sports Bra Size"),("nursing-bra-size-calculator.html","Nursing Bra Size"),("first-bra-size-calculator.html","First Bra Size for Teens"),("plus-size-bra-size-calculator.html","Plus Size Bra Size"),("bra-size-without-measuring-tape.html","Measure Without a Tape")]),
 ("Blog",[("blog/how-to-measure-bra-size.html","How to Measure Bra Size"),("blog/what-is-sister-size.html","What Is a Sister Size?"),("blog/bust-size-vs-band-size.html","Bust vs Band Size"),("blog/why-does-my-bra-band-ride-up.html","Why Your Band Rides Up"),("blog/signs-you-wear-wrong-bra-size.html","Signs of the Wrong Size"),("blog/bra-types-every-girl-should-know-2027.html","Bra Types Guide 2027")]),
]
LEGAL_LINKS=[("privacy-policy.html","Privacy Policy"),("terms-and-conditions.html","Terms &amp; Conditions"),("cookie-policy.html","Cookie Policy"),("privacy-policy.html#gdpr-rights","GDPR Rights")]
def footer(pre):
    cols=''.join(f'<div><h3>{h}</h3><ul>'+''.join(f'<li><a href="{pre}{u}">{t}</a></li>' for u,t in L)+'</ul></div>' for h,L in FOOTCOLS)
    legal=''.join(f'<a href="{pre}{u}">{t}</a>' for u,t in LEGAL_LINKS)+'<button type="button" class="vv-linkbtn" data-vv-cookie-settings>Cookie settings</button>'
    return f'<footer class="vv-foot"><div class="vv-foot-in">{cols}</div><nav class="vv-legal-links" aria-label="Legal">{legal}</nav><p>&copy; 2027 {BRAND} &middot; brabustcalculator.com. Results are a starting point; sizes vary between brands.</p></footer>'

# AI-generated product photos (Canva), stored as assets/img/<key>.webp (1600w) and <key>-800.webp
IMG = {
 "home": "Seamless nude T-shirt bra and burgundy lace balconette bra with a measuring tape, flat-lay for the bra size calculator",
 "how-to-measure-bra-size": "Soft measuring tape next to a burgundy lace bra and notebook for measuring bra size at home",
 "what-is-sister-size": "Two rose pink underwire bras side by side showing bra sister sizes with different band sizes",
 "bust-size-vs-band-size": "Burgundy bra on a dress form mannequin showing where bust size and band size are measured",
 "why-does-my-bra-band-ride-up": "Back of a nude bra band with hook-and-eye closure and adjustable straps, bra band riding up fix",
 "signs-you-wear-wrong-bra-size": "Row of bras in burgundy, rose and nude shades with a measuring tape, signs of the wrong bra size",
 "bra-types-every-girl-should-know-2027": "Different bra types on gold hangers: T-shirt bra, balconette, plunge, sports bra, bralette and strapless bra",
}

IMG.update({
 "in-measure-underbust": "Measuring tape wrapped snugly around the underbust of a dress form to measure bra band size",
 "in-bust-measure": "Measuring tape around the fullest part of the bust on a dress form wearing a nude bra",
 "in-sister-stack": "Three bras of the same style in burgundy, rose and nude showing different band sizes",
 "in-level-band": "Side view of a rose pink bra on a mannequin with the band sitting level all the way round",
 "in-strap-adjust": "Close-up of a burgundy bra strap and gold slider being adjusted for a better fit",
 "bra-size-chart": "Folded bras in burgundy, rose, blush and nude organised in a drawer, bra size chart",
 "bra-size-converter": "Bras on a world map fabric with a measuring tape, convert bra sizes between US, UK, EU and AU",
 "sister-size-calculator": "Two burgundy lace bras of the same style in a smaller and larger band, bra sister sizes",
 "bra-size-calculator-uk": "Rose pink balconette bra with a china teacup and red rose, UK bra size calculator",
 "bra-size-calculator-india": "Burgundy T-shirt bra on a magenta silk dupatta with marigold flowers, India bra size calculator",
 "bra-size-calculator-australia": "Blush lace bra and nude T-shirt bra with eucalyptus leaves and shells, Australia bra size calculator",
 "bra-size-calculator-pakistan": "Nude bra with an embroidered chiffon dupatta, glass bangles and jasmine, Pakistan bra size calculator",
 "first-bra-size-calculator": "Soft wire-free cotton first bras in pink, lilac and white for teens",
 "plus-size-bra-size-calculator": "Supportive full-figure plus size bra in burgundy with wide straps on a dress form",
 "bra-size-without-measuring-tape": "Bra with a string and wooden ruler to measure bra size without a measuring tape",
 "sports-bra-size-calculator": "Low, medium and high impact sports bras with running shoes and a water bottle",
 "nursing-bra-size-calculator": "Soft ivory cotton nursing bra with a drop-down cup clip on a knitted blanket",
})
TYPE_ALT = {}
def type_img(tid, name, pre):
    a = e(f"{name} in a product photo, {TYPE_ALT.get(tid,'bra style guide')}")
    return (f'<img src="{pre}assets/img/type-{tid}-600.webp" srcset="{pre}assets/img/type-{tid}-600.webp 600w, {pre}assets/img/type-{tid}.webp 1200w" '
            f'sizes="(max-width: 700px) 100vw, 360px" width="1200" height="900" alt="{a}" loading="lazy" decoding="async">')
def inline_img(key, pre, caption):
    return f'<figure class="in-img">{img_tag(key, pre, sizes="(max-width: 820px) 100vw, 780px")}<figcaption>{caption}</figcaption></figure>'

IMG_FILE = {"nursing-bra-size-calculator": "type-nursing"}
def img_tag(key, pre, cls="", eager=False, sizes="(max-width: 980px) 100vw, 960px"):
    a = e(IMG[key])
    f = IMG_FILE.get(key)
    if f:
        load = 'fetchpriority="high"' if eager else 'loading="lazy"'
        c = f' class="{cls}"' if cls else ''
        return (f'<img{c} src="{pre}assets/img/{f}-600.webp" srcset="{pre}assets/img/{f}-600.webp 600w, {pre}assets/img/{f}.webp 1200w" '
                f'sizes="{sizes}" width="1200" height="900" alt="{a}" {load} decoding="async">')
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="{pre}assets/img/{key}-800.webp" srcset="{pre}assets/img/{key}-800.webp 800w, {pre}assets/img/{key}.webp 1600w" '
            f'sizes="{sizes}" width="1600" height="900" alt="{a}" {load} decoding="async">')

# Translated calculator pages (one per language) linked to each other and to the English homepage with hreflang
LANG_PAGES = {"en":"index.html","es":"es/index.html","fr":"fr/index.html","de":"de/index.html","it":"it/index.html","pt":"pt/index.html","nl":"nl/index.html","pl":"pl/index.html","sv":"sv/index.html"}
HREFLANG_GROUPS = [LANG_PAGES]   # pages_i18n adds one group per translated page: {lang: path}
def hreflang(path):
    g = next((g for g in HREFLANG_GROUPS if path in g.values()), None)
    if not g: return ''
    return ''.join(f'<link rel="alternate" hreflang="{l}" href="{clean(p)}">' for l,p in g.items()) + f'<link rel="alternate" hreflang="x-default" href="{clean(g["en"])}">'
NAV_LANG = {}   # lang -> list of (path,label,key) for translated navigation, filled by pages_i18n

def page(path, title, desc, body, cur=None, schema=(), priority=0.6, og_type="website", image="home", lang="en"):
    pre = '../'*path.count('/')
    url = clean(path)
    stem = path.split('/')[-1][:-5] if path.endswith('.html') else ''
    if image=='home' and stem in IMG: image = stem
    og_img = f'{DOMAIN}/assets/img/{IMG_FILE.get(image,image)}.webp'
    from extra import ANSWER, EXTRA
    if path in ANSWER:
        qa = f'<div class="vv-qa"><p><b>Quick answer:</b> {ANSWER[path]}</p></div>'
        if '<article class="prose">' in body: body = body.replace('<article class="prose">', '<article class="prose">'+qa, 1)
        elif '<!--/hero-->' in body: body = body.replace('<!--/hero-->', '<!--/hero--><div class="prose">'+qa+'</div>', 1)
    if path in EXTRA:
        x = EXTRA[path]
        if '<div class="cta">' in body: body = body.replace('<div class="cta">', x+'<div class="cta">', 1)
        elif '<section class="vv-faq">' in body: body = body.replace('<section class="vv-faq">', '<div class="prose">'+x+'</div><section class="vv-faq">', 1)
        else: body += '<div class="prose">'+x+'</div>'
    if '<!--/hero-->' in body:
        fig = f'<figure class="post-img">{img_tag(stem,"{P}",eager=True)}</figure>' if (stem in IMG and 'class="post-img"' not in body and stem!='index') else ''
        body = body.replace('<!--/hero-->', fig, 1)

    desc = DESC.get(path, desc)
    title = TITLE.get(path, title)
    # SEO: keep titles under 60 characters (drop brand suffix when it would be cut off in results)
    if len(title)>60 and ' | ' in title: title = title.rsplit(' | ',1)[0]
    # SEO: visible breadcrumbs + BreadcrumbList schema on every page except the homepage
    schema = list(schema)
    if path != 'index.html' and lang == 'en':
        bc = next((x for x in schema if x.get('@type')=='BreadcrumbList'), None)
        if not bc:
            items=[("Home","index.html")]
            if path.startswith('blog/') and path!='blog/index.html': items.append(("Blog","blog/index.html"))
            if path.startswith('sizes/') and path!='sizes/index.html': items.append(("Bra size by measurements","sizes/index.html"))
            items.append((CRUMB.get(path) or re.split(r'[:|&(]', title)[0].strip(), path))
            bc = crumbs(items); schema.append(bc)
        li = bc['itemListElement']
        trail = ' <span aria-hidden="true">/</span> '.join(
            (f'<a href="{x["item"].replace(DOMAIN,"")}">{e(x["name"])}</a>' if i<len(li)-1 else f'<span aria-current="page">{e(x["name"])}</span>')
            for i,x in enumerate(li))
        crumb_html = f'<nav class="vv-crumbs" aria-label="Breadcrumb"><div class="wrap">{trail}</div></nav>'
    else:
        crumb_html = ''
    ld = ''.join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schema)
    doc = f'''<!DOCTYPE html>
<html lang="{lang}"><head><meta charset="UTF-8">
{GTM_HEAD}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">{hreflang(path)}
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:site_name" content="{BRAND}">
<meta property="og:image" content="{og_img}"><meta property="og:image:width" content="{1200 if image in IMG_FILE else 1600}"><meta property="og:image:height" content="900"><meta property="og:image:alt" content="{e(IMG[image])}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og_img}">
<link rel="icon" type="image/png" href="{pre}favicon.png"><link rel="apple-touch-icon" href="{pre}favicon.png">
<link rel="stylesheet" href="{pre}assets/site.css">{ld}</head>
<body>
{GTM_BODY}
{nav(pre,cur,lang)}{crumb_html}
{body.replace("{P}",pre)}
{footer(pre)}
<script src="{pre}assets/calc.js" defer></script>
<script src="{pre}assets/consent.js" defer></script>
</body></html>'''
    doc = cleanlinks(doc)
    full = os.path.join(OUT, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full,'w').write(doc)
    PAGES.append((url, priority))

GTM_ID = "GTM-T9LSM3P5"
# Google Consent Mode v2 defaults (set BEFORE GTM loads): everything denied until the visitor
# clicks "Accept" on the cookie banner; assets/consent.js then grants analytics_storage only.
# Ads signals stay denied (the site runs no ads). Followed by the official GTM head snippet.
GTM_HEAD = (
 "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}"
 "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
 "try{var c=JSON.parse(localStorage.getItem('vv_consent')||'null');if(c&&c.v===1&&c.analytics&&Date.now()-c.t<31536e6)gtag('consent','update',{analytics_storage:'granted'});}catch(e){}</script>\n"
 "<!-- Google Tag Manager -->\n"
 "<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':\n"
 "new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],\n"
 "j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=\n"
 "'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);\n"
 "})(window,document,'script','dataLayer','"+GTM_ID+"');</script>\n"
 "<!-- End Google Tag Manager -->")
GTM_BODY = ('<!-- Google Tag Manager (noscript) -->\n'
 '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id='+GTM_ID+'"\n'
 'height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>\n'
 '<!-- End Google Tag Manager (noscript) -->')

def faq_html(faqs, title="Frequently asked questions"):
    return f'<section class="vv-faq"><h2>{title}</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faqs) + '</section>'
def faq_schema(faqs):
    import re
    strip = lambda t: re.sub('<[^>]+>','',t)
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":strip(q),"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in faqs]}
def article_schema(path,title,desc):
    d={"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,"mainEntityOfPage":clean(path),"author":{"@type":"Organization","name":BRAND,"url":DOMAIN+"/about"},"publisher":{"@type":"Organization","name":BRAND},"datePublished":"2026-12-01","dateModified":"2026-12-01"}
    k=path.split('/')[-1][:-5]
    if k in IMG: d["image"]=f"{DOMAIN}/assets/img/{IMG_FILE.get(k,k)}.webp"
    return d
def app_schema(path,name,desc):
    return {"@context":"https://schema.org","@type":"WebApplication","name":name,"url":clean(path),"description":desc,"applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"USD"}}
def crumbs(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":clean(p)} for i,(n,p) in enumerate(items)]}

def calc_widget(primary='US', heading='Find your size', sub='Measure without padding, or in a non-padded bra.', country=None):
    ht = f' data-t="titleC" data-arg="{country}"' if country else (' data-t="title"' if heading=='Find your size' else '')
    return f'''<div class="vv-pane vv-calc-pane" data-vv="calc" data-primary="{primary}">
<div class="vv-lang" hidden><button type="button" class="vv-lang-en">English</button></div>
<h2{ht}>{heading}</h2><p class="vv-sub" data-t="sub">{sub}</p>
<div class="vv-units" role="group" aria-label="Measurement unit"><button type="button" data-unit="in" aria-pressed="true" data-t="in">Inches</button><button type="button" data-unit="cm" aria-pressed="false" data-t="cm">Centimetres</button></div>
<form novalidate>
<div class="vv-field"><label for="vv-under" data-t="under">Underbust (band) measurement</label><div class="vv-input"><input id="vv-under" class="vv-under" type="number" inputmode="decimal" step="0.1" min="0" placeholder="e.g. 32"><span class="vv-unit">in</span></div><small data-t="underHint">Snug around your ribcage, just below the bust.</small></div>
<div class="vv-field"><label for="vv-bust" data-t="bust">Bust measurement</label><div class="vv-input"><input id="vv-bust" class="vv-bust" type="number" inputmode="decimal" step="0.1" min="0" placeholder="e.g. 36"><span class="vv-unit">in</span></div><small data-t="bustHint">Loosely around the fullest part of your bust.</small></div>
<button type="submit" class="vv-btn" data-t="calc">Calculate my size</button><p class="vv-error" role="alert"></p></form>
<div class="vv-result" aria-live="polite"><div class="vv-label vv-size-sys">Your bra size</div><div class="vv-size">34C</div><div class="vv-bust vv-bustline"></div>
<table class="vv-table"><thead><tr></tr></thead><tbody><tr></tr></tbody></table><div class="vv-sister"></div></div>
<p class="vv-note" data-t="note">Shows your size in US, UK, EU, Australian and Indian/Pakistani sizing, plus sister sizes. Sizes vary between brands, so treat this as your starting point.</p></div>'''

def picker_html(kind, title, sub):
    opts=''.join(f'<option value="{s}">{LABEL[s]}</option>' for s in SYS)
    return f'''<div class="vv-pane vv-tool" data-vv="{kind}"><h2>{title}</h2><p class="vv-sub">{sub}</p>
<div class="vv-pick"><label><span data-t="pSys">Sizing system</span><select class="vv-sys">{opts}</select></label><label><span data-t="pBand">Band</span><select class="vv-band"></select></label><label><span data-t="pCup">Cup</span><select class="vv-cup"></select></label></div>
<div class="vv-out" aria-live="polite"></div></div>'''

def hero(kicker, h1, lede, extra=''):
    return f'<div class="hero"><div class="wrap"><p class="kicker">{kicker}</p><h1>{h1}</h1><p class="lede">{lede}</p>{extra}</div></div><!--/hero-->'

def related(pre_links):
    return '<aside class="vv-related"><h2>Related tools and guides</h2><div>' + ''.join(f'<a href="{{P}}{u}">{t} &rarr;</a>' for u,t in pre_links) + '</div></aside>'

CRUMB = {"blog/index.html":"Blog","sizes/index.html":"Bra size by measurements"}
def cleanlinks(doc):
    """Internal links point straight at the clean, canonical URL (/bra-size-chart, not ../bra-size-chart.html).
    Cloudflare Pages 308-redirects every .html URL, so .html links cost a redirect hop on each crawl."""
    def fix(m):
        attr, rel, frag = m.group(1), m.group(2), m.group(3) or ''
        rel = re.sub(r'^(\.\./)+', '', rel)
        if rel.endswith('index.html'): rel = rel[:-10]
        elif rel.endswith('.html'): rel = rel[:-5]
        return f'{attr}="/{rel}{frag}"'
    return re.sub(r'(href)="((?:\.\./)*[a-z0-9/_-]*\.html)(#[^"]*)?"', fix, doc)

# <title> overrides: primary keyword first, under 60 characters (H1s stay unchanged)
TITLE = {
 "index.html": "Bra Size Calculator: Find Your Bra & Bust Size (US, UK, EU)",
 "bra-size-calculator-india.html": "Bra Size Calculator India: Indian Bra Size in Inches & CM",
 "bra-size-calculator-pakistan.html": "Bra Size Calculator Pakistan: Find Your Size in Inches or CM",
 "bra-size-calculator-uk.html": "UK Bra Size Calculator: Find Your UK Size in Inches or CM",
 "nursing-bra-size-calculator.html": "Nursing Bra Size Calculator: During & After Pregnancy",
 "sports-bra-size-calculator.html": "What Sports Bra Size Am I? Sports Bra Size Calculator",
 "bra-size-without-measuring-tape.html": "How to Know Your Bra Size Without Measuring (or a Tape)",
 "blog/bra-types-every-girl-should-know-2027.html": "Types of Bras: 14 Bra Styles Every Girl Should Know (2027)",
}

# meta description overrides (140-155 characters)
DESC = {
 "bra-size-calculator-australia.html": "Get your Australian and New Zealand bra size (bands 8, 10, 12, 14 and up) from your measurements, with US, UK and EU equivalents and an AU size chart.",
 "bra-size-calculator-pakistan.html": "Find your correct bra size as sold in Pakistani shops and online stores: inch bands like 32, 34 and 36 with A to F cups, plus a size chart in inches and cm.",
 "bra-size-without-measuring-tape.html": "Know your bra and cup size without measuring: use a bra that fits, a 2-minute fit test, or a string and ruler. Then confirm it with the free calculator.",
 "sports-bra-size-calculator.html": "What sports bra size am I? Turn your bra size into XS, S, M, L or XL with our chart (34B = S/M, 36C = M/L) and pick the right support for your sport.",
}
