from lib import *
import lib
MEASURE = open(os.path.join(os.path.dirname(__file__),'measure_pane.html')).read()

def build_home():
    faqs = [
     ("How do I calculate my bra size from bust and underbust?","Measure snugly around your ribcage just under the bust (underbust) and loosely around the fullest part of the bust. Round the underbust to the nearest even number to get your band. Subtract the band from the bust: each inch of difference is one cup size (1 = A, 2 = B, 3 = C, 4 = D, 5 = DD). For example, 32 underbust and 36 bust gives 32D."),
     ("How do I calculate bra size in cm?","Measure in centimetres and switch the calculator to cm. It converts automatically. If you do it by hand, every 2.5 cm of difference between bust and band is one cup size, and EU band sizes go up in steps of 5 cm (70, 75, 80, 85 and so on)."),
     ("What is a sister size in bras?","Sister sizes hold the same cup volume on a different band. When you go one band size down, go one cup up (34C to 32D). When you go one band up, go one cup down (34C to 36B). Our calculator shows your sister sizes with every result."),
     ("What is the difference between bust size and band size?","Band size is the number in your bra size and comes from your underbust (ribcage) measurement. Bust size is the measurement around the fullest part of your chest. The difference between the two decides your cup letter."),
     ("Why does my bra band ride up at the back?","A band that rides up is almost always too loose. Try one band size smaller and one cup size larger to keep the same cup volume, for example 36B to 34C. The band should sit level and snug on the loosest hook."),
     ("What are the signs I am wearing the wrong bra size?","Common signs are a band that rides up, straps that dig in or slip off, cups that gap or that you spill out of, a centre that doesn't sit flat against your chest, and underwire poking your sides. <a href=\"{P}blog/signs-you-wear-wrong-bra-size.html\">See all the signs</a>."),
     ("Is this bra size calculator accurate?","It uses the standard measuring method used by most brands and gives a reliable starting size. Bras still fit differently between brands and styles, so try your calculated size and its sister sizes, and use the fit checks on this page."),
     ("Which countries' sizes does it show?","Every result shows US, UK, EU, Australian/New Zealand and India/Pakistan sizes. Indian and Pakistani brands mostly label bands in inches with UK-style cups, but a few use their own charts, so check the brand's guide too."),
    ]
    body = f'''<main><section class="vv-calc" id="vv-bra-calculator">
<header class="vv-head"><img class="vv-logo" src="{{P}}favicon.png" alt="{BRAND} logo" width="64" height="64">
<h1>Bra Size Calculator <span>Find your bra &amp; bust size</span></h1>
<p>Two measurements, one minute. Get your size in US, UK, EU, Australian and Indian sizes, plus your sister sizes, in inches or centimetres.</p></header>
<div class="vv-grid">{calc_widget()}
{MEASURE}
</div></section>
{faq_html(faqs)}
{related([("bra-size-chart.html","Bra size chart"),("bra-size-converter.html","Bra size converter"),("sister-size-calculator.html","Sister size calculator"),("sizes/index.html","Bra size by measurements"),("blog/how-to-measure-bra-size.html","How to measure bra size")])}
<div class="vv-calc"><aside class="vv-blog-teaser">{img_tag("bra-types-every-girl-should-know-2027","{P}",cls="teaser-img",sizes="(max-width: 700px) 100vw, 320px")}<div><p>From the blog</p><h2>Bra Types Every Girl Should Know In 2027</h2><span>14 bra styles, what each is best for and what to wear it with.</span></div><a href="{{P}}blog/bra-types-every-girl-should-know-2027.html">Read the guide &rarr;</a></aside></div></main>'''
    desc = "Free bra size calculator: find your bra and bust size in inches or cm. Get US, UK, EU, Australian and Indian sizes plus sister sizes in one minute."
    page("index.html","Bra Size Calculator: Find Your Bra & Bust Size (US, UK, EU, AU, India) | VelVora Intimates",desc,body,"calc",
         [app_schema("index.html","Bra Size Calculator",desc),faq_schema(faqs),{"@context":"https://schema.org","@type":"Organization","name":BRAND,"url":DOMAIN+"/","logo":DOMAIN+"/favicon.png"},{"@context":"https://schema.org","@type":"WebSite","name":"Bra Bust Calculator","alternateName":BRAND,"url":DOMAIN+"/","publisher":{"@type":"Organization","name":BRAND}}],1.0)

def build_chart():
    # cup chart
    cup_rows=''.join(f'<tr><td>{d}" / {round(d*2.54,1):g} cm</td>'+''.join(f'<td>{CUPS[s][d]}</td>' for s in ('US','UK','EU'))+'</tr>' for d in range(0,14))
    band_rows=''.join(f'<tr><td>{b-1}–{b}" / {round((b-1)*2.54)}–{round(b*2.54)} cm</td><td>{b}</td><td>{b}</td><td>{band_out("EU",b)}</td><td>{band_out("AU",b)}</td></tr>' for b in range(28,54,2))
    # full grid
    bands=list(range(28,46,2)); diffs=list(range(1,10))
    grid_head='<tr><th>Underbust → band</th>'+''.join(f'<th>+{d}"</th>' for d in diffs)+'</tr>'
    cell=lambda b,d: f'<a href="{{P}}sizes/{b}-underbust-{b+d}-bust.html">{size("US",b,d)}</a>' if 30<=b<=40 and d<=10 else size("US",b,d)
    grid=''.join(f'<tr><td>{b}</td>'+''.join(f'<td>{cell(b,d)}</td>' for d in diffs)+'</tr>' for b in bands)
    faqs=[("How do I read a bra size chart?","Find your band from your underbust measurement in the band chart. Then subtract your band from your bust measurement and find that difference in the cup chart. Combine them: band 34 with a 3 inch difference is 34C."),
          ("Are US and UK cup sizes the same?","They match up to DD. After that they split: the next US cups are DDD and G, while the UK goes E, F, FF, G. A US 34DDD is a UK 34E."),
          ("What is the EU bra size for 34C?","A US/UK 34C is a 75C in EU sizing. EU bands are measured in centimetres and go up in steps of 5."),
          ("What cup size is a 5 inch difference?","A 5 inch (about 12.5 cm) difference between bust and band is a DD cup in US and UK sizing, and an E cup in EU sizing.")]
    body = hero("Bra size chart","Bra Size Chart: Band &amp; Cup Sizes in Inches and CM","Use these charts to turn your underbust and bust measurements into a bra size, and compare US, UK, EU and Australian sizes side by side. Want it done for you? Use the <a href=\"{P}index.html\">bra size calculator</a>.") + f'''
<div class="prose">
<h2>Band size chart</h2><p>Your band comes from your underbust measurement, rounded up to the nearest even number.</p>
<div class="tbl"><table class="chart"><thead><tr><th>Underbust</th><th>US</th><th>UK</th><th>EU</th><th>AU / NZ</th></tr></thead><tbody>{band_rows}</tbody></table></div>
<h2>Bra cup size chart</h2><p>Your cup comes from the difference between your bust measurement and your band size. Each inch (2.5 cm) is one cup.</p>
<div class="tbl"><table class="chart"><thead><tr><th>Bust minus band</th><th>US</th><th>UK / AU / IN</th><th>EU</th></tr></thead><tbody>{cup_rows}</tbody></table></div>
<h2>Full bra size chart (US)</h2><p>Find your band on the left and your bust-minus-band difference along the top. Tap a size from 30 to 40 band to see how it is worked out, its sister sizes and its size in other countries.</p>
<div class="tbl"><table class="chart"><thead>{grid_head}</thead><tbody>{grid}</tbody></table></div>
<p>Need another country's size? Use the <a href="{{P}}bra-size-converter.html">bra size converter</a>.</p>
</div>{faq_html(faqs)}{related([("index.html","Bra size calculator"),("bra-size-converter.html","Bra size converter"),("sister-size-calculator.html","Sister size chart"),("blog/how-to-measure-bra-size.html","How to measure bra size")])}'''
    desc="Bra size chart with band and cup sizes in inches and cm. Compare US, UK, EU and Australian bra sizes and find your size from your measurements."
    page("bra-size-chart.html","Bra Size Chart: Band & Cup Size Chart in Inches and CM | VelVora Intimates",desc,body,"chart",[faq_schema(faqs),crumbs([("Home","index.html"),("Bra Size Chart","bra-size-chart.html")])],0.9)

def build_converter():
    rows=''.join(f'<tr><td>{s}</td>'+''.join(f'<td>{size(x,34,d)}</td>' for x in SYS)+'</tr>' for s,d in (("34A",1),("34B",2),("34C",3),("34D",4),("34DD",5),("34DDD",6),("34G",7)))
    hdr='<tr><th>US</th>'+''.join(f'<th>{SHORT[x]}</th>' for x in SYS)+'</tr>'
    faqs=[("How do I convert US to UK bra size?","The band number stays the same. Cups match up to DD; after that a US DDD is a UK E, US G is UK F, US H is UK FF, and so on."),
          ("How do I convert EU to US bra size?","Take the EU band, subtract 70, divide by 5, multiply by 2 and add 32: 75 becomes 34. Cups match up to D, then EU E is US DD and EU F is US DDD."),
          ("What is an Australian bra size in US?","Add 22 to the Australian band to get the US/UK band (AU 12 = 34). Australian cups follow UK lettering."),
          ("Are Indian bra sizes the same as UK?","Most Indian and Pakistani brands use inch bands like the UK and US, with UK-style cups. Some brands use their own charts, so always check the size guide.")]
    body = hero("Bra size converter","Bra Size Converter: US, UK, EU, AU &amp; India","Choose the size you know and see it instantly in every other sizing system, including US to UK and EU to US bra sizes.") + f'''
<div class="grid2">{picker_html("convert","Convert your bra size","Pick the system and size on your label.")}
<div class="prose" style="padding:0"><h2 style="margin-top:0">How bra size conversion works</h2>
<ul><li><b>US and UK bands</b> are the same inch numbers (32, 34, 36).</li><li><b>EU bands</b> are in centimetres: 70, 75, 80 and up, in steps of 5.</li><li><b>Australian bands</b> are the UK band minus 22: a 34 is an AU 12.</li><li><b>Cups</b> match everywhere up to D. After that, the US uses DD, DDD, G; the UK uses DD, E, F, FF; the EU uses E, F, G.</li></ul>
<div class="tbl"><table class="chart"><thead>{hdr}</thead><tbody>{rows}</tbody></table></div></div></div>
{faq_html(faqs)}{related([("index.html","Bra size calculator"),("bra-size-chart.html","Bra size chart"),("sister-size-calculator.html","Sister size calculator")])}'''
    desc="Free bra size converter: convert US to UK, EU to US, Australian and Indian bra sizes instantly. Includes a US/UK/EU/AU cup and band conversion chart."
    page("bra-size-converter.html","Bra Size Converter: US to UK, EU to US, AU & India | VelVora Intimates",desc,body,"conv",[app_schema("bra-size-converter.html","Bra Size Converter",desc),faq_schema(faqs)],0.9)

def build_sister():
    rows=''.join('<tr>'+''.join(f'<td>{size("US",b,d) or "–"}</td>' for b,d in ((base-4,i+2),(base-2,i+1),(base,i),(base+2,i-1),(base+4,i-2)))+'</tr>' for base,i in ((34,1),(34,2),(34,3),(34,4),(34,5),(36,3),(36,4),(38,4)))
    faqs=[("What is a bra sister size?","A sister size is a bra size with the same cup volume on a different band. 32D, 34C and 36B all hold the same cup volume."),
          ("When should I try a sister size?","Try one band smaller (and one cup larger) if the band rides up or feels loose. Try one band larger (and one cup smaller) if the band digs in but the cups fit."),
          ("Is 34C the same as 32D?","They have the same cup volume, but 32D has a tighter band. If 34C feels loose around your ribs, 32D is the size to try.")]
    body = hero("Sister size calculator","Bra Sister Size Calculator &amp; Chart","Enter your bra size to see its sister sizes: the sizes with the same cup volume on a smaller or larger band.") + f'''
<div class="grid2">{picker_html("sister","Find your sister sizes","Choose your current size.")}
<div class="prose" style="padding:0"><h2 style="margin-top:0">Bra sister size chart</h2><p>Each row holds the same cup volume. Move left for a tighter band, right for a looser band.</p>
<div class="tbl"><table class="chart"><thead><tr><th>Band −2 sizes</th><th>Band −1</th><th>Your size</th><th>Band +1</th><th>Band +2</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>Learn more in <a href="{{P}}blog/what-is-sister-size.html">What is a sister size in bras?</a></p></div></div>
{faq_html(faqs)}{related([("index.html","Bra size calculator"),("bra-size-chart.html","Bra size chart"),("bra-size-converter.html","Bra size converter")])}'''
    desc="Bra sister size calculator and chart: enter your size to find sister sizes with the same cup volume on a smaller or larger band, in US, UK, EU and AU sizes."
    page("sister-size-calculator.html","Sister Size Calculator & Bra Sister Size Chart | VelVora Intimates",desc,body,"sister",[app_schema("sister-size-calculator.html","Bra Sister Size Calculator",desc),faq_schema(faqs)],0.8)

def build_about():
    body = hero("About", "About VelVora Intimates &amp; How Our Bra Size Calculator Works",
        "VelVora Intimates makes free tools and guides that help you find a bra that fits. This page explains exactly how our calculator works, so you can check every result yourself.") + '''<div class="prose">
<h2>Who we are</h2>
<p>VelVora Intimates is a lingerie brand focused on comfort and fit. We built brabustcalculator.com because most people wear the wrong bra size, and finding the right one should not need a shop visit or a sales pitch. Every tool on this site is free and works without an account.</p>
<h2>Our sizing method</h2>
<ol><li><b>Band size:</b> your underbust measurement in inches, rounded to the nearest whole inch, then up to the next even number if it is odd (31 becomes 32). The smallest band we show is 28.</li>
<li><b>Cup size:</b> your bust measurement minus your band size. Each full inch of difference is one cup: 0 = AA, 1 = A, 2 = B, 3 = C, 4 = D, 5 = DD.</li>
<li><b>Centimetres:</b> measurements in cm are divided by 2.54 and then follow the same steps.</li>
<li><b>Other countries:</b> US and UK bands are the same; EU bands are 70 for a 32 and go up by 5 for every 2 inches; Australian bands are the inch band minus 22. Cups follow each country's lettering (US: DD, DDD, G; UK, AU and India: DD, E, F, FF; EU: E, F, G).</li>
<li><b>Sister sizes:</b> one band down and one cup up, or one band up and one cup down.</li></ol>
<p>The full conversion tables are on the <a href="{P}bra-size-chart.html">bra size chart</a> and <a href="{P}bra-size-converter.html">bra size converter</a> pages.</p>
<h2>Why we do not add inches to the band</h2>
<p>Some older guides add 4 or 5 inches to the underbust. That method dates from bras with little stretch. Modern bands stretch, so adding inches usually gives a band that is too loose. We use the underbust measurement directly, which matches how most brands size today.</p>
<h2>Limits of any calculator</h2>
<p>A calculator gives a reliable starting size, but brands, fabrics and cup shapes vary. Always check the fit: the band level and snug on the loosest hook, cups smooth with no gaps or spilling, and the centre flat against your chest. If something is off, our <a href="{P}blog/signs-you-wear-wrong-bra-size.html">fit guide</a> tells you which size to try next.</p>
<h2>Privacy</h2>
<p>Your measurements are calculated in your browser and are not sent to us or stored anywhere. Read our <a href="{P}privacy-policy.html">Privacy Policy</a>, <a href="{P}cookie-policy.html">Cookie Policy</a> and <a href="{P}terms-and-conditions.html">Terms &amp; Conditions</a>.</p>
</div>'''
    desc = "About VelVora Intimates and how our free bra size calculator works: the exact band, cup, sister size and international conversion rules we use."
    page("about.html", "About Us & Our Bra Sizing Method | VelVora Intimates", desc, body, None,
         [{"@context":"https://schema.org","@type":"AboutPage","name":"About VelVora Intimates","url":clean("about.html"),"description":desc,
           "publisher":{"@type":"Organization","name":BRAND,"url":DOMAIN+"/"}}], 0.5)

def build_scanner():
    body = hero("Free tool", "Bra Type Scanner: Identify Any Bra With Your Camera",
        "Not sure what kind of bra you have? Point your phone camera at it and our scanner tells you the type, such as T-shirt, push-up, balconette or sports bra, with the features it spotted.") + '''<div class="wrap">
<iframe class="vv-scan-frame" src="https://scan.velvoraintimates.com/?embed=1" title="VelVora bra type scanner" allow="camera" loading="lazy"></iframe>
</div>
<div class="prose">
<h2>How to get a good result</h2>
<ol><li>Lay the bra flat or hang it up, with the cups facing the camera.</li>
<li>Use good light and keep the whole bra in the picture.</li>
<li>If the result is unsure, turn the bra to show the straps, band or closure, then scan again.</li></ol>
<h2>What it can recognise</h2>
<p>T-shirt, padded, push-up, non-padded, underwire, wire-free, sports, bralette, strapless, balconette, plunge, minimizer, full-coverage, nursing and front-open bras, plus common panty styles, shapewear and nightwear.</p>
<h2>Privacy</h2>
<p>Your photo is sent to our AI only to identify the garment type and is not saved by us. Scan the garment on its own, not while wearing it. Read our <a href="{P}privacy-policy.html">Privacy Policy</a>.</p>
<p>Once you know the type, use the <a href="{P}index.html">bra size calculator</a> to find your size.</p>
</div>''' + related([("index.html","Bra size calculator"),("blog/bra-types-every-girl-should-know-2027.html","Bra types every girl should know"),("bra-size-chart.html","Bra size chart")])
    desc = "Free bra type scanner: point your camera at a bra and instantly see whether it is a T-shirt, push-up, balconette, sports bra or another type."
    page("bra-type-scanner.html", "Bra Type Scanner: Identify Your Bra Type With Your Camera | VelVora Intimates", desc, body, "scan",
         [app_schema("bra-type-scanner.html","Bra Type Scanner",desc), crumbs([("Home","index.html"),("Bra Type Scanner","bra-type-scanner.html")])], 0.7)
