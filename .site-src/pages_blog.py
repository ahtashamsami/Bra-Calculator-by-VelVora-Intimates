from lib import *
from bras import bra_svg, TYPES
from content import C

POSTS = []  # (slug, title, desc, minutes, art_ids)

import re as _re
def _inl(html_):
    return _re.sub(r'\{INL:([^|}]+)\|([^}]+)\}', lambda m: inline_img(m.group(1), "{P}", m.group(2)), html_)
def post(slug, title, desc, mins, lede, inner, faqs, art=("t-shirt","balconette","plunge")):
    inner = _inl(inner)
    path=f"blog/{slug}.html"
    figs=''.join(bra_svg(t,t["fill"],t["dark"]) for t in TYPES if t["id"] in art)
    body = hero(f'<a href="{{P}}blog/index.html" style="text-decoration:none">Blog</a> &middot; Fit guide', title, lede, f'<p class="meta">By {BRAND} &middot; {mins} min read</p>') + f'<figure class="post-img">{img_tag(slug,"{P}",eager=True)}</figure><article class="prose">{inner}<div class="cta"><div><h2>Find your size in one minute</h2><p>Enter your underbust and bust measurements for US, UK, EU, AU and India sizes.</p></div><a class="btn" href="{{P}}index.html">Use the calculator</a></div></article>' + (faq_html(faqs) if faqs else '') + related([("index.html","Bra size calculator"),("bra-size-chart.html","Bra size chart"),("sister-size-calculator.html","Sister size calculator"),("bra-size-converter.html","Bra size converter")])
    sch=[article_schema(path,title,desc),crumbs([("Home","index.html"),("Blog","blog/index.html"),(title,path)])]
    if faqs: sch.append(faq_schema(faqs))
    page(path, title+" | VelVora Intimates", desc, body, "blog", sch, 0.7, "article", slug)
    POSTS.append((slug,title,desc,mins,art))

def build_blog():
    post("how-to-measure-bra-size","How to Measure Bra Size at Home (Inches & CM)",
     "Learn how to measure your bra size at home in inches or cm: how to measure underbust and bust, calculate band and cup size, with worked examples.",9,
     "All you need is a soft measuring tape and two minutes. Here is exactly how to measure your band and bust, and how to turn the numbers into a bra size.",
     """<h2>What you need</h2><ul><li>A soft measuring tape (or a string and ruler, see <a href="{P}bra-size-without-measuring-tape.html">measuring without a tape</a>)</li><li>A mirror</li><li>No bra, or a non-padded bra</li></ul>
<h2>Step 1: Measure your underbust (band)</h2><p>Wrap the tape around your ribcage directly under your bust, where a bra band sits. Keep it level all the way round, pull it snug and breathe out. Note the number in inches or centimetres.</p>
{INL:in-measure-underbust|Measure your underbust snugly, with the tape level all the way round.}<h2>Step 2: Measure your bust</h2><p>Wrap the tape around the fullest part of your bust, usually across the nipples. Keep it loose enough that it doesn't press in, and level across your back.</p>
{INL:in-bust-measure|Measure your bust loosely across the fullest part.}<h2>Step 3: Calculate your band size</h2><p>Round your underbust to the nearest whole inch. If it is an odd number, round up to the next even number. So 31 becomes a 32 band and 33.5 becomes a 34 band.</p>
<h2>Step 4: Calculate your cup size</h2><p>Subtract your band size from your bust measurement. Every inch of difference is one cup size:</p>
<div class="tbl"><table class="chart"><thead><tr><th>Difference</th><th>Cup (US / UK)</th></tr></thead><tbody><tr><td>0" (0 cm)</td><td>AA</td></tr><tr><td>1" (2.5 cm)</td><td>A</td></tr><tr><td>2" (5 cm)</td><td>B</td></tr><tr><td>3" (7.5 cm)</td><td>C</td></tr><tr><td>4" (10 cm)</td><td>D</td></tr><tr><td>5" (12.5 cm)</td><td>DD</td></tr><tr><td>6" (15 cm)</td><td>DDD / E</td></tr></tbody></table></div>
<h2>Worked examples</h2><ul><li>Underbust 32", bust 36": 36 − 32 = 4, so <a href="{P}sizes/32-underbust-36-bust.html">32D</a>.</li><li>Underbust 33", bust 37": band rounds to 34; 37 − 34 = 3, so 34C.</li><li>Underbust 76 cm, bust 89 cm: 76 cm is 29.9", band 30; 89 cm is 35", difference 5, so 30DD.</li></ul>
<h2>How to calculate bra size in cm</h2><p>Divide each measurement by 2.54 to convert to inches and follow the steps above, or measure in cm and use our <a href="{P}index.html">calculator</a> in centimetre mode. In EU sizing, the band is your underbust rounded to the nearest 5 cm (70, 75, 80) and each 2 to 2.5 cm of difference is one cup.</p>""",
     [("Should I measure with or without a bra?","Either without a bra or in a non-padded bra. Padding adds inches and gives a wrong cup size."),("How often should I measure my bra size?","Every 6 to 12 months, and after weight changes, pregnancy or starting a new exercise routine.")])
    post("what-is-sister-size","What Is a Sister Size in Bras? Chart & Examples",
     "What is a bra sister size? Learn how sister sizes work, when to use them, and see a bra sister size chart with examples like 34C, 32D and 36B.",5,
     "Sister sizes are the most useful bra-shopping trick nobody tells you about. They help when your usual size is sold out or the band doesn't feel right.",
     """<h2>The short answer</h2><p>A sister size is a bra size with the <b>same cup volume</b> but a <b>different band</b>. Cup letters aren't fixed sizes: a C cup on a 32 band holds less than a C cup on a 38 band. So when the band changes, the cup letter changes too.</p>
<h2>The rule</h2><ul><li><b>Band down, cup up:</b> 34C becomes 32D.</li><li><b>Band up, cup down:</b> 34C becomes 36B.</li></ul>
<h2>Sister size examples</h2><div class="tbl"><table class="chart"><thead><tr><th>Smaller band</th><th>Your size</th><th>Larger band</th></tr></thead><tbody><tr><td>32C</td><td>34B</td><td>36A</td></tr><tr><td>32D</td><td>34C</td><td>36B</td></tr><tr><td>32DD</td><td>34D</td><td>36C</td></tr><tr><td>34D</td><td>36C</td><td>38B</td></tr><tr><td>36DD</td><td>38D</td><td>40C</td></tr></tbody></table></div>
<p>See every size in the <a href="{P}sister-size-calculator.html">sister size calculator</a>.</p>
{INL:in-sister-stack|The same style in different band sizes: sister sizes share cup volume.}<h2>When to use a sister size</h2><ul><li>Your band rides up or feels loose: try the smaller band sister size.</li><li>Your band feels too tight but the cups are perfect: try the larger band sister size.</li><li>Your size is sold out in a style you love.</li><li>A brand runs small or large in the band.</li></ul>
<h2>When a sister size won't help</h2><p>If the cups themselves gap or overflow, you need a different cup volume, not a sister size. Go one cup size up or down on the same band.</p>""",
     [("Is 32D the same as 34C?","They have the same cup volume. 32D has a tighter band; 34C has a looser one."),("Can I go more than one sister size?","You can, but the further you move, the more the fit changes in the wires and straps. One step is the most reliable.")],("demi","push-up","full-coverage"))
    post("bust-size-vs-band-size","Bust Size vs Band Size: What's the Difference?",
     "Bust size and band size are not the same. Learn the difference between bust and band size, how each is measured and how they decide your cup size.",4,
     "Band size, bust size, cup size: they sound alike but measure different things. Mixing them up is one of the most common reasons for a bad fit.",
     """<h2>Band size</h2><p>Your band size is the number in your bra size (the 34 in 34C). It comes from your <b>underbust</b> measurement, taken snugly around your ribcage right under the breasts. It tells you how big the band needs to be to fit firmly around your body.</p>
{INL:in-measure-underbust|Band size comes from your underbust, measured snugly.}<h2>Bust size</h2><p>Your bust size is the measurement around the <b>fullest part</b> of your chest, taken loosely. It is not printed on the bra label on its own. Dress patterns and clothing size charts often use bust size.</p>
{INL:in-bust-measure|Bust size is measured loosely around the fullest part.}<h2>How they create your cup size</h2><p>Your cup letter comes from the <b>difference</b> between the two: bust minus band. A 34 band with a 37 inch bust has a 3 inch difference, which is a C cup: 34C.</p>
<div class="tbl"><table class="chart"><thead><tr><th></th><th>Band size</th><th>Bust size</th></tr></thead><tbody><tr><td>Measured at</td><td>Ribcage, under the bust</td><td>Fullest part of the bust</td></tr><tr><td>Tape tension</td><td>Snug</td><td>Loose</td></tr><tr><td>Shown on bra label</td><td>Yes (the number)</td><td>No</td></tr><tr><td>Used for</td><td>Band fit and support</td><td>Working out the cup</td></tr></tbody></table></div>
<h2>A common mistake</h2><p>Some people use their bust measurement as the band, for example a 36 inch bust buying a 36 band. This usually gives a band that is too loose and cups that are too small. Always take the band from the underbust.</p>""",
     [("Is bust size the same as cup size?","No. Cup size depends on the difference between your bust and band measurements, not the bust alone."),("Does a bigger band mean bigger cups?","Yes, cup volume grows with the band. That's why 36B and 34C hold the same volume.")],("t-shirt","minimizer","longline"))
    post("why-does-my-bra-band-ride-up","Why Does My Bra Band Ride Up? 5 Causes & Fixes",
     "Why does your bra band ride up at the back? Learn the 5 most common causes, from a loose band to stretched elastic, and how to fix each one.",4,
     "If the back of your bra creeps up toward your shoulder blades, your bra is telling you something. Here's what, and how to fix it.",
     """<h2>1. The band is too big</h2><p>This is the cause most of the time. A loose band can't anchor itself, so the weight of your breasts pulls the front down and the back up. <b>Fix:</b> go one band size down and one cup size up, for example 36B to 34C. See <a href="{P}blog/what-is-sister-size.html">sister sizes</a>.</p>
<h2>2. The elastic has stretched</h2><p>Bands lose elasticity over time, especially with machine washing and drying. <b>Fix:</b> move to a tighter hook. If you are already on the tightest hook, replace the bra.</p>
<h2>3. The straps are too tight</h2><p>Over-tightened straps lift the back of the band. <b>Fix:</b> loosen the straps until they rest on your shoulders without digging in. The band, not the straps, should carry most of the weight.</p>
{INL:in-strap-adjust|Loosen straps that dig in: the band should carry most of the weight.}<h2>4. The cups are too small</h2><p>When cups are too small, breast tissue pushes the band down at the front, so the back rises. <b>Fix:</b> try one cup size up.</p>
<h2>5. You started on the tightest hook</h2><p>A new bra should fit on the loosest hook, so you can tighten it as it stretches. <b>Fix:</b> if a new bra only feels right on the tightest hook, the band is too big.</p>
{INL:in-level-band|A well-fitted band sits level from front to back.}<h2>The level test</h2><p>Look at your bra from the side in a mirror. The band should run in a straight line, level with the floor. If it slopes up at the back, recheck your size with the <a href="{P}index.html">bra size calculator</a>.</p>""",
     [("Should a bra band be tight?","Snug, not tight. You should be able to fit two fingers under the band at the back, and it should stay put when you lift your arms.")],("racerback","t-shirt","sports"))
    post("signs-you-wear-wrong-bra-size","9 Signs You're Wearing the Wrong Bra Size",
     "Are you wearing the wrong bra size? Check these 9 signs, from gaping cups and slipping straps to back pain, and learn what each one means for your fit.",5,
     "Most people wear the wrong bra size at some point. These nine signs tell you something is off, and what to change.",
     """<ol>
<li><h3>The band rides up at the back</h3><p>The band is too loose. Go down a band and up a cup.</p></li>
<li><h3>Straps dig into your shoulders</h3><p>The band isn't doing its job, so the straps carry the weight. Try a firmer band.</p></li>
<li><h3>Straps keep slipping off</h3><p>Shorten them, or try a balconette or racerback style if your shoulders are narrow or sloping.</p></li>
<li><h3>You spill over the top or sides of the cups</h3><p>The cups are too small. Go up one cup size.</p></li>
<li><h3>The cups gap or wrinkle</h3><p>The cups are too big, or the shape doesn't suit you. Go down a cup or try a different style such as a demi or plunge.</p></li>
<li><h3>The centre doesn't lie flat</h3><p>The centre panel between the cups should touch your chest. If it lifts away, the cups are too small.</p></li>
<li><h3>Underwire pokes your sides or sits on breast tissue</h3><p>The cup is too small or too narrow. Go up a cup size.</p></li>
<li><h3>Red marks or itching after a day of wear</h3><p>The band is too tight, or the fabric doesn't suit you. Try the next band up and breathable cotton.</p></li>
<li><h3>Back, neck or shoulder discomfort</h3><p>Poor support is a common cause of discomfort for fuller busts. A well-fitted band gives far more support than tighter straps.</p></li></ol>
{INL:in-strap-adjust|Small adjustments like strap length can fix many fit problems.}<h2>What to do next</h2><p>Measure yourself again with the <a href="{P}index.html">bra size calculator</a>, then try your result and its sister sizes. For help with styles, read our <a href="{P}blog/bra-types-every-girl-should-know-2027.html">bra types guide</a>.</p>""",
     [("How do I know if my bra fits correctly?","The band is level and snug on the loosest hook, the cups are smooth with no gaps or spilling, the centre lies flat and the straps stay put without digging in.")],("full-coverage","balconette","bralette"))
    build_types_post()
    cards=''
    for slug_,title,desc,mins,art in reversed(POSTS):
        cards+=f'<a class="card" href="{{P}}blog/{slug_}.html"><div class="photo">{img_tag(slug_,"{P}",sizes="(max-width: 700px) 100vw, 400px")}</div><div class="body"><p class="kicker" style="margin:0">{mins} min read</p><h2>{title}</h2><p>{desc}</p><span class="more">Read more &rarr;</span></div></a>'
    body = hero(BRAND,"The VelVora Blog","Bra fit advice, measuring guides and style tips to help you feel comfortable and confident every day.") + f'<figure class="post-img">{img_tag("home","{P}",eager=True)}</figure>' + f'<div class="wrap"><div class="cards">{cards}</div></div>'
    page("blog/index.html","Bra Fit & Sizing Blog | VelVora Intimates","Bra fit and sizing blog: how to measure bra size at home, sister sizes, bust vs band size, signs of a bad fit and a guide to 14 bra types.",body,"blog",[{"@context":"https://schema.org","@type":"Blog","name":"The VelVora Blog","url":clean("blog/index.html"),"publisher":{"@type":"Organization","name":BRAND},"blogPost":[{"@type":"BlogPosting","headline":t,"url":clean(f"blog/{s_}.html"),"description":d} for s_,t,d,m,a in reversed(POSTS)]}],0.6)

def build_types_post():
    slug="bra-types-every-girl-should-know-2027"
    title="Bra Types Every Girl Should Know In 2027: The Complete Bra Style Guide"
    desc="From T-shirt bras to balconettes, plunge, strapless and sports bras: the complete 2027 guide to 14 bra types, what each is best for and what to wear it with."
    secs=[]
    for i,t in enumerate(TYPES,1):
        s,best,wear,tip=C[t["id"]]
        secs.append(f'<section class="type" id="{t["id"]}"><figure>{type_img(t["id"],t["name"],"{P}")}<figcaption>{t["name"]}</figcaption></figure><div><div class="num">{i:02d} of {len(TYPES)}</div><h2>{t["name"]}</h2><p>{s}</p><dl class="facts"><dt>Best for</dt><dd>{best}</dd><dt>Wear it with</dt><dd>{wear}</dd></dl><div class="tip"><b>Fit tip:</b> {tip}</div></div></section>')
    toc=''.join(f'<li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in TYPES)
    rows=[("Plain or fitted T-shirt","T-shirt bra (nude shade)"),("V-neck or wrap dress","Plunge bra"),("Square or sweetheart neckline","Balconette or demi-cup"),("Off-shoulder or tube top","Strapless bra"),("Halter neck or open back","Halter / multiway bra"),("Racerback tank or sleeveless kurta","Racerback bra"),("Button-up shirt","Minimizer or full-coverage bra"),("Party wear or lehenga choli","Push-up or balconette"),("Gym, yoga or running","Sports bra (matched to impact level)"),("Sheer or lace top","Bralette or longline bra"),("Lounging at home","Bralette or wire-free T-shirt bra")]
    table=''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in rows)
    faqs=[("How many bras should I own?","A practical wardrobe is about three to five everyday bras, plus one strapless, one sports bra and one occasion bra such as a push-up or plunge."),
          ("How often should I replace my bras?","Most everyday bras last around 6 to 12 months of regular wear. Replace one when the band rides up even on the tightest hook, or the underwire pokes out."),
          ("Wired or wire-free: which is better?","Neither is better for everyone. Underwire gives more lift and shape, especially for fuller busts. Wire-free bras are softer. Many people keep both."),
          ("What colour bra is invisible under a white top?","A bra close to your own skin tone, not white. White contrasts with your skin and shows through light fabric.")]
    body = hero('<a href="{P}blog/index.html" style="text-decoration:none">Blog</a> &middot; Style guide', title, f"The right bra changes how your clothes look and how you feel all day. Here are the {len(TYPES)} bra styles every wardrobe should know, what each one does, and exactly what to wear it with.", f'<p class="meta">By {BRAND} &middot; 8 min read</p><ul class="toc" aria-label="Bra types in this guide">{toc}</ul>') + f'<figure class="post-img">{img_tag(slug,"{P}",eager=True)}</figure>' + f'''
<article class="article"><p>Most of us reach for the same one or two bras every day, then wonder why a new dress never sits quite right. Different necklines, fabrics and activities need different bra styles. Learn the main types below and you will always know which one to pick.</p>
<p>Before you shop, make sure you know your correct size. Use our <a href="{{P}}index.html">free bra size calculator</a> to find yours in under a minute.</p>
{''.join(secs)}
<div class="section"><h2>Quick guide: which bra for which outfit?</h2><div class="tbl"><table><thead><tr><th>If you are wearing</th><th>Choose</th></tr></thead><tbody>{table}</tbody></table></div></div>
<div class="cta"><div><h2>Not sure about your size?</h2><p>Two measurements, one minute. Find your perfect fit with our bra calculator.</p></div><a class="btn" href="{{P}}index.html">Find my size</a></div></article>{faq_html(faqs)}'''
    path=f"blog/{slug}.html"
    page(path,title+" | VelVora Intimates",desc,body,"blog",[article_schema(path,title,desc),faq_schema(faqs)],0.7,"article",slug)
    POSTS.append((slug,title,desc,8,("balconette","plunge","sports")))
