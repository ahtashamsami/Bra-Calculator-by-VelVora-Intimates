from lib import *

def two_col(widget, html_):
    return f'<div class="grid2">{widget}<div class="prose" style="padding:0">{html_}</div></div>'

COUNTRY = [
 dict(slug="bra-size-calculator-uk", sys="UK", name="UK",
  title="UK Bra Size Calculator: Find Your UK Bra Size in Inches or CM",
  h1="UK Bra Size Calculator",
  lede="Find your UK bra size from your underbust and bust measurements. Results use UK cup sizing (DD, E, F, FF, G) and also show the US, EU and Australian equivalents.",
  body="""<h2 style="margin-top:0">How UK bra sizes work</h2>
<p>UK bands are measured in inches (30, 32, 34, 36 and so on). UK cups go A, B, C, D, DD, E, F, FF, G, GG, H, HH, J. From DD upward they use doubled letters, which is where UK and US sizes start to differ.</p>
<h3>UK vs US bra sizes</h3>
<p>Bands are identical. Cups match up to DD, then a UK E is a US DDD, a UK F is a US G and a UK FF is a US H. If you shop UK brands online from abroad, convert first with our <a href="{P}bra-size-converter.html">bra size converter</a>.</p>
<h3>Tips for UK shoppers</h3>
<ul><li>Many UK brands fit firmly in the band, so start with the band the calculator gives you.</li><li>Fuller-bust UK brands carry sizes up to J cup and beyond.</li><li>Measure in a non-padded bra or none at all for the most accurate result.</li></ul>""",
  faqs=[("What is a UK E cup in US sizes?","A UK E cup is a US DDD (sometimes written as US F at some brands)."),("Do UK bras use inches or centimetres?","UK bands are labelled in inches, though many UK brands also print the EU centimetre size on the label.")]),
 dict(slug="bra-size-calculator-india", sys="IN", name="India",
  title="Bra Size Calculator India: Find Your Indian Bra Size (Inches & CM)",
  h1="Bra Size Calculator India",
  lede="Find your bra size the way Indian brands label it: inch bands such as 32, 34 and 36 with cups from A to F and beyond. Measure in inches or centimetres.",
  body="""<h2 style="margin-top:0">How Indian bra sizes work</h2>
<p>Most Indian brands label bras with an inch band (30, 32, 34, 36, 38, 40) and a cup letter that follows UK sizing: A, B, C, D, DD, E, F. So a size written as 34B in India is the same as a UK or US 34B.</p>
<p>Some brands also print the EU size (for example 75B for a 34B) and a few use their own charts, so check the label or size guide when you switch brands.</p>
<h3>Measuring tips</h3>
<ul><li>A tailor's inch tape works perfectly. Use the inches side, or measure in cm and switch the calculator to centimetres.</li><li>Many women in India wear a band that is too big and a cup that is too small, for example 36B instead of 34C. If your band rides up, try a <a href="{P}sister-size-calculator.html">sister size</a>.</li><li>In hot and humid months, cotton and moisture-wicking fabrics feel far more comfortable than heavily padded styles.</li></ul>""",
  faqs=[("Are Indian bra sizes the same as US sizes?","Bands are the same inch numbers and cups match up to DD. Above DD, Indian brands usually follow UK lettering (E, F), not US (DDD, G)."),("What is the most common bra size in India?","Sizes around 32B to 36C are among the most widely stocked, but there is no 'standard' size. Measure yourself rather than guessing.")]),
 dict(slug="bra-size-calculator-australia", sys="AU", name="Australia",
  title="Bra Size Calculator Australia: Find Your AU & NZ Bra Size",
  h1="Bra Size Calculator Australia",
  lede="Get your Australian and New Zealand bra size (bands 8, 10, 12, 14 and up) from your measurements, with US, UK and EU equivalents.",
  body="""<h2 style="margin-top:0">How Australian bra sizes work</h2>
<p>Australia and New Zealand use dress-size style bands: 8, 10, 12, 14, 16 and up. To convert, subtract 22 from the UK/US band, so a 34 band is an AU 12 and a 36 band is an AU 14.</p>
<p>Cups follow UK lettering: A, B, C, D, DD, E, F, FF, G. An AU 12C is the same as a UK or US 34C and an EU 75C.</p>
<h3>Quick AU conversion</h3>
<ul><li>AU 8 = 30 band (EU 65)</li><li>AU 10 = 32 band (EU 70)</li><li>AU 12 = 34 band (EU 75)</li><li>AU 14 = 36 band (EU 80)</li><li>AU 16 = 38 band (EU 85)</li></ul>
<p>Shopping overseas brands? Use the <a href="{P}bra-size-converter.html">bra size converter</a>.</p>""",
  faqs=[("What is AU 12C in US size?","AU 12C is a US 34C."),("Are NZ bra sizes the same as Australian sizes?","Yes, New Zealand uses the same band and cup sizing as Australia.")]),
 dict(slug="bra-size-calculator-pakistan", sys="IN", name="Pakistan",
  title="Bra Size Calculator Pakistan: Find Your Bra Size in Inches or CM",
  h1="Bra Size Calculator Pakistan",
  lede="Find your correct bra size in the sizes used in Pakistani shops and online stores: inch bands like 32, 34 and 36 with A to F cups.",
  body="""<h2 style="margin-top:0">How bra sizes work in Pakistan</h2>
<p>Bras sold in Pakistan, both local and imported, are mostly labelled with an inch band (30 to 44) and a cup letter (A, B, C, D, DD, E, F). This matches UK sizing, and is the same as US sizing up to DD.</p>
<p>Imported European bras may show the EU size instead, such as 75B for 34B. Our results show both, so you can shop any label with confidence.</p>
<h3>Measuring at home</h3>
<ul><li>Use a soft tailor's tape (inch tape). Measure your underbust snugly and your bust loosely, standing straight.</li><li>If you are shopping online, measure twice and use the average.</li><li>For hot summers, choose breathable cotton or bamboo fabrics; save padded and lace styles for cooler months and occasions.</li></ul>
<p>Not sure your current bra fits? Read <a href="{P}blog/signs-you-wear-wrong-bra-size.html">signs you are wearing the wrong bra size</a>.</p>""",
  faqs=[("Which bra size system is used in Pakistan?","Most shops use inch bands with UK-style cups, for example 34B or 36C. EU sizes appear on some imported brands."),("How do I measure bra size at home without help?","Stand in front of a mirror, keep the tape level all the way around and breathe out normally. Measure underbust snugly and bust loosely, then enter both numbers above.")]),
]

GUIDES = [
 dict(slug="sports-bra-size-calculator", title="Sports Bra Size Calculator: Find Your Sports Bra Size (S, M, L)",
  h1="Sports Bra Size Calculator", lede="Calculate your bra size, then use the chart below to choose the right sports bra size and support level for your activity.",
  body="""<h2 style="margin-top:0">From bra size to sports bra size</h2>
<p>Many sports bras come in band-and-cup sizes, and many come in letter sizes. Use your calculated bra size with this general guide. Brands vary, so always check their chart.</p>
<div class="tbl"><table class="chart"><thead><tr><th>Letter size</th><th>Usual bra sizes</th></tr></thead><tbody>
<tr><td>XS</td><td>30A – 32B</td></tr><tr><td>S</td><td>32B – 34B</td></tr><tr><td>M</td><td>34B – 36C</td></tr><tr><td>L</td><td>36C – 38D</td></tr><tr><td>XL</td><td>38D – 40DD</td></tr></tbody></table></div>
<h3>Choose the right support level</h3>
<ul><li><b>Low impact:</b> yoga, walking, pilates.</li><li><b>Medium impact:</b> cycling, gym and strength training.</li><li><b>High impact:</b> running, HIIT, dance, jumping sports.</li></ul>
<p>Fuller cups need more support: if you are a D cup or above, choose encapsulated (separate-cup) high impact styles for running.</p>""",
  faqs=[("What sports bra size am I?","Find your regular bra size first, then use the chart: 32A to 34B is usually S, 34B to 36C is M, and 36C to 38D is L. If you are between two sizes, size down in the band for running and high-impact sports."),("Should a sports bra be tighter than a regular bra?","A sports bra should feel firmer than an everyday bra but never restrict breathing. You should fit only one finger under the band."),("If I'm between sizes, should I size up or down?","For high impact sports, size down in the band for more support. For yoga and lounging, size up for comfort.")]),
 dict(slug="nursing-bra-size-calculator", title="Nursing Bra Size Calculator: Bra Size During & After Pregnancy",
  h1="Nursing Bra Size Calculator", lede="Your size changes during pregnancy and breastfeeding. Measure now to find your nursing or maternity bra size, and learn when to measure again.",
  body="""<h2 style="margin-top:0">When to measure</h2>
<ul><li><b>Pregnancy:</b> measure whenever your bra starts to feel tight, often around the end of the first trimester and again in the second.</li><li><b>Nursing bra:</b> measure at about 36 weeks. Your milk coming in usually adds about one cup size, so allow room.</li><li><b>After pregnancy:</b> measure again about six weeks after you stop breastfeeding, when your size has settled.</li></ul>
<h2>Choosing a nursing bra</h2>
<ul><li>Pick soft, stretchy, wire-free cups that adapt as your size changes day to day.</li><li>Look for one-hand clips at the top of the straps.</li><li>Buy one that fits on the tightest hook in late pregnancy: your ribcage shrinks after birth, and you can then loosen it.</li></ul>""",
  faqs=[("How much does bra size change during pregnancy?","Many women go up one or two cup sizes and one band size during pregnancy, but it varies a lot. Measure rather than guess."),("Can I use a regular bra for nursing?","You can, but nursing bras make feeding much easier and their soft, stretchy cups are more comfortable as your size changes.")]),
 dict(slug="first-bra-size-calculator", title="First Bra Size Calculator for Teens & Girls",
  h1="First Bra Size Calculator for Teens", lede="Buying a first bra? Measure together at home and find a comfortable starter size. This guide also explains training bras and when to measure again.",
  body="""<h2 style="margin-top:0">How to measure for a first bra</h2>
<p>Measure exactly the same way as for any bra: snugly around the ribcage under the bust, and loosely around the fullest part. If the two numbers are almost the same (less than one inch apart), a <b>training bra</b>, crop top or AA cup is the best start.</p>
<h3>What to look for in a first bra</h3>
<ul><li>Soft cotton, wire-free and no padding or light padding.</li><li>Adjustable straps and a band with several hooks to grow into.</li><li>Seamless or T-shirt styles that are invisible under school uniforms.</li></ul>
<h3>Measure again often</h3>
<p>Bodies change quickly during the teen years. Measure every three to six months, or whenever the bra feels tight or the cups look too full.</p>""",
  faqs=[("What size is a training bra?","Training bras are usually sold by age or as XS, S and M, or as AA and A cups with bands from 28 to 32."),("When should a girl get her first bra?","There is no set age. A good time is when she feels she wants more coverage or comfort, often when breasts begin to develop.")]),
 dict(slug="plus-size-bra-size-calculator", title="Plus Size Bra Size Calculator: Bands 38 to 52, Cups D and Up",
  h1="Plus Size Bra Size Calculator", lede="Find your plus size bra size with bands from 38 to 52 and cups well past DD, shown in US, UK, EU and Australian sizing, plus fit tips for fuller busts.",
  body="""<h2 style="margin-top:0">Plus size fitting tips</h2>
<ul><li><b>Band first:</b> most support comes from the band. Choose a band that sits level and firm on the loosest hook.</li><li><b>Fuller cups are normal:</b> a large bust usually means a cup well above D. A 40G is not unusual, so don't size up the band to fit the cup.</li><li><b>Wider straps and side support:</b> look for three- or four-hook bands, padded straps and side panels.</li><li><b>Full coverage or minimizer</b> styles help keep shape smooth under shirts.</li></ul>
<h3>UK sizing is your friend</h3>
<p>US cup sizes above DD vary between brands. UK brands specialising in fuller busts offer more consistent sizes up to J cup and beyond. Convert your size with the <a href="{P}bra-size-converter.html">bra size converter</a>.</p>""",
  faqs=[("What bra size counts as plus size?","There is no fixed rule, but plus size ranges usually start at a 38 or 40 band, often with D cups and up."),("Why do my straps dig in?","Straps dig in when the band is too loose and the straps carry the weight. Try a firmer band, or a style with wider padded straps.")]),
 dict(slug="bra-size-without-measuring-tape", title="Bra Size Calculator Without a Measuring Tape: 3 Easy Methods",
  h1="How to Know Your Bra Size Without Measuring", lede="No tape, or no time to measure? You can work out your bra and cup size from a bra you already own, a quick fit test, or a piece of string and a ruler.",
  body="""<h2 style="margin-top:0">How to know your cup size without measuring at all</h2>
<p>You can get close to your real size without any measuring, using a bra you already wear:</p>
<ol><li><b>Start from your current bra label</b>, for example 34B.</li><li><b>Check the band.</b> If it rides up at the back, your band is too big: go down one band and up one cup (34B becomes 32C). If it digs in, go up one band and down one cup.</li><li><b>Check the cups.</b> Spilling over the top or sides means go up a cup. Gaps or wrinkles mean go down a cup.</li><li><b>Check the centre.</b> The middle part between the cups should lie flat on your chest. If it lifts away, the cups are too small.</li></ol>
<p>Each change of one cup is about one inch (2.5 cm) of bust. This gives a good starting size, but it can be one size out. Confirm it with Method 1 below when you can.</p>
<h2>Method 1: String and ruler</h2>
<ol><li>Wrap a piece of string, ribbon or a charger cable snugly around your ribcage, just under the bust.</li><li>Pinch the point where it meets, then lay it flat along a ruler (or a sheet of A4 paper: the long side is 29.7 cm, or 11.7 inches).</li><li>Repeat loosely around the fullest part of your bust, and enter both numbers in the calculator.</li></ol>
<h2>Method 2: Use a bra that fits well</h2>
<p>If one bra fits you perfectly, look at its label. That size, and its <a href="{P}sister-size-calculator.html">sister sizes</a>, are your best starting point.</p>
<h2>Method 3: Use a bra that almost fits</h2>
<ul><li>Band rides up: go one band down and one cup up.</li><li>Cups gap: go one cup down.</li><li>You spill out of the cups: go one cup up.</li></ul>
<p>An estimate without measuring is never as precise as a tape. Measure properly when you can.</p>""",
  faqs=[("How do I know my cup size without measuring?","Wear your best-fitting bra and check the cups. Spilling over means you need one cup bigger, gaps mean one cup smaller. If the band rides up, go one band down and one cup up to keep the same cup volume."),("Can I measure my bra size with my phone?","Some apps try, but a piece of string and a ruler is more reliable. Phone camera estimates are often off by a size or more."),("Can I find my bra size without a bra on?","Yes, measuring without a bra works well. Keep the tape loose over the bust and stand straight; avoid padded bras, which add inches.")]),
]

def build_local():
    for c in COUNTRY:
        faqs=c["faqs"]
        body = hero(f'{c["name"]} bra sizes', c["h1"], c["lede"]) + two_col(calc_widget(c["sys"],f'Find your {c["name"]} bra size',country=c["name"]), c["body"]) + faq_html(faqs) + related([("index.html","Bra size calculator"),("bra-size-converter.html","Bra size converter"),("bra-size-chart.html","Bra size chart"),("blog/how-to-measure-bra-size.html","How to measure bra size")])
        desc = c["lede"][:155].rsplit(' ',1)[0]+'.' if len(c["lede"])>158 else c["lede"]
        page(c["slug"]+".html", c["title"]+" | VelVora Intimates", desc, body, None, [app_schema(c["slug"]+".html",c["h1"],desc),faq_schema(faqs)], 0.8)
    for g in GUIDES:
        faqs=g["faqs"]
        body = hero("Bra fit guide", g["h1"], g["lede"]) + two_col(calc_widget('US'), g["body"]) + faq_html(faqs) + related([("index.html","Bra size calculator"),("bra-size-chart.html","Bra size chart"),("sister-size-calculator.html","Sister size calculator")])
        desc = g["lede"][:155].rsplit(' ',1)[0]+'.' if len(g["lede"])>158 else g["lede"]
        page(g["slug"]+".html", g["title"]+" | VelVora Intimates", desc, body, None, [faq_schema(faqs),article_schema(g["slug"]+".html",g["title"],desc)], 0.7)
