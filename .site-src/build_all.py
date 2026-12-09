import sys, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
lib.OUT = sys.argv[1]
from pages_tools import *; from pages_local import build_local; from pages_sizes import build_sizes; from pages_blog import build_blog; from pages_legal import build_legal; from pages_i18n import build_i18n
H=os.path.dirname(os.path.abspath(__file__))
os.makedirs(lib.OUT+'/assets',exist_ok=True)
shutil.copy(H+'/site.css',lib.OUT+'/assets/site.css'); import json as _j; open(lib.OUT+'/assets/calc.js','w').write(open(H+'/calc.js').read().replace('/*I18N*/{}', _j.dumps(_j.load(open(H+'/i18n.json')), ensure_ascii=False))); shutil.copy(H+'/consent.js',lib.OUT+'/assets/consent.js')
shutil.copytree(H+'/img',lib.OUT+'/assets/img',dirs_exist_ok=True)
build_home(); build_chart(); build_converter(); build_sister(); build_scanner(); build_about(); build_local(); build_sizes(); build_blog(); build_legal(); build_i18n()
# Custom 404 (Cloudflare Pages serves /404.html with a real 404 status). Not indexed, not in the sitemap.
lib.page("404.html","Page Not Found | VelVora Intimates","This page could not be found. Use the bra size calculator or browse our sizing guides.",
 '<main class="wrap vv-404"><h1>Sorry, this page could not be found</h1><p>The link may be old or mistyped. Try one of these instead:</p>'
 + lib.related([("index.html","Bra size calculator"),("bra-size-chart.html","Bra size chart"),("bra-size-converter.html","Bra size converter"),("sizes/index.html","Bra size by measurements"),("blog/index.html","Blog")]) + '</main>', None, [], 0)
lib.PAGES.pop()
f=lib.OUT+'/404.html'; d=open(f).read()
import re as _re
d=_re.sub(r'<link rel="canonical"[^>]*>','<meta name="robots" content="noindex">',d)
d=_re.sub(r'<nav class="vv-crumbs".*?</nav>','',d,flags=_re.S)
open(f,'w').write(d)
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>{"2026-12-09" if (_re.search(r"\.com/(es|fr|de|it|pt|nl|pl|sv)/", u) or "/sizes/" in u or u.endswith(("/sports-bra-size-calculator","/bra-size-without-measuring-tape"))) else "2026-12-01"}</lastmod><priority>{p}</priority></url>\n' for u,p in lib.PAGES)+'</urlset>\n'
open(lib.OUT+'/sitemap.xml','w').write(sm)
open(lib.OUT+'/robots.txt','w').write(f"User-agent: *\nAllow: /\n\nSitemap: {lib.DOMAIN}/sitemap.xml\n")
print(len(lib.PAGES),"pages")
