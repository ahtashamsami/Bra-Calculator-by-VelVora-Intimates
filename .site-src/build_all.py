import sys, os, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib
lib.OUT = sys.argv[1]
from pages_tools import *; from pages_local import build_local; from pages_sizes import build_sizes; from pages_blog import build_blog
H=os.path.dirname(os.path.abspath(__file__))
os.makedirs(lib.OUT+'/assets',exist_ok=True)
shutil.copy(H+'/site.css',lib.OUT+'/assets/site.css'); shutil.copy(H+'/calc.js',lib.OUT+'/assets/calc.js')
shutil.copytree(H+'/img',lib.OUT+'/assets/img',dirs_exist_ok=True)
build_home(); build_chart(); build_converter(); build_sister(); build_local(); build_sizes(); build_blog()
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{u}</loc><lastmod>2026-12-01</lastmod><priority>{p}</priority></url>\n' for u,p in lib.PAGES)+'</urlset>\n'
open(lib.OUT+'/sitemap.xml','w').write(sm)
open(lib.OUT+'/robots.txt','w').write(f"User-agent: *\nAllow: /\n\nSitemap: {lib.DOMAIN}/sitemap.xml\n")
print(len(lib.PAGES),"pages")
