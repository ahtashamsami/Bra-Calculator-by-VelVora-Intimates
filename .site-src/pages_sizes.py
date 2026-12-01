from lib import *
UNDERS = list(range(30,42,2))
DIFFS = list(range(1,11))
CUPNOTE = {1:"an A cup, a small cup that suits a petite bust",2:"a B cup",3:"a C cup",4:"a D cup",5:"a DD cup (E in EU sizing)",
 6:"a DDD cup in the US, which is an E in the UK and an F in the EU",7:"a G cup in the US, which is an F in the UK",8:"an H cup in the US, which is an FF in the UK",
 9:"an I cup in the US, which is a G in the UK",10:"a J cup in the US, which is a GG in the UK"}
def slug(u,b): return f"sizes/{u}-underbust-{b}-bust.html"

def build_sizes():
    for u in UNDERS:
        for d in DIFFS:
            b=u+d; band,dd=from_measure(u,b); us=size('US',band,dd)
            sis=[size('US',x,y) for x,y in sisters(band,dd)]
            conv=''.join(f'<tr><td>{LABEL[s]}</td><td>{size(s,band,dd)}</td></tr>' for s in SYS)
            nb=[]
            if d>1: nb.append((slug(u,b-1),f"{u} underbust, {b-1} bust"))
            if d<10: nb.append((slug(u,b+1),f"{u} underbust, {b+1} bust"))
            if u-2 in UNDERS and 1<=b-(u-2)<=10: nb.append((slug(u-2,b),f"{u-2} underbust, {b} bust"))
            if u+2 in UNDERS and 1<=b-(u+2)<=10: nb.append((slug(u+2,b),f"{u+2} underbust, {b} bust"))
            nbl=''.join(f'<a href="{{P}}{p}"><b>{size("US",*from_measure(int(t.split()[0]),int(t.split()[2])))}</b> · {t}</a>' for p,t in nb)
            faqs=[(f"What bra size is {u} underbust {b} bust?",f"A {u} inch underbust and {b} inch bust is a {us} in US and UK sizing, {size('EU',band,dd)} in EU sizing and {size('AU',band,dd)} in Australia."),
                  (f"What are the sister sizes of {us}?",f"The sister sizes of {us} are {' and '.join(sis)}. They hold the same cup volume on a different band." if sis else f"{us} is at the edge of standard size ranges; check specialist brands."),
                  (f"What is {us} in cm?",f"{us} fits an underbust of about {round(u*2.54)} cm and a bust of about {round(b*2.54)} cm. In EU sizing it is {size('EU',band,dd)}.")]
            body = f'''<main><div class="prose">
<p class="kicker" style="margin-top:28px"><a href="{{P}}sizes/index.html" style="text-decoration:none">Bra size by measurements</a></p>
<h1 style="font-size:clamp(28px,4.5vw,44px);color:var(--wine)">What Bra Size Is {u} Underbust {b} Bust?</h1>
<div class="answer"><div class="big">{us}</div><p>A {u}" underbust ({round(u*2.54)} cm) and a {b}" bust ({round(b*2.54)} cm) is a <b>{us}</b> in US and UK sizes, <b>{size('EU',band,dd)}</b> in EU and <b>{size('AU',band,dd)}</b> in Australia.</p></div>
<h2>How we worked it out</h2>
<ol><li><b>Band:</b> your underbust of {u} inches gives a band size of {band}.</li><li><b>Difference:</b> {b} − {band} = {d} inch{'es' if d>1 else ''} ({round(d*2.54,1):g} cm).</li><li><b>Cup:</b> a {d} inch difference is {CUPNOTE[d]}.</li></ol>
<h2>{us} in other countries</h2>
<div class="tbl"><table class="vv-ctable"><thead><tr><th>System</th><th>Size</th></tr></thead><tbody>{conv}</tbody></table></div>
<h2>Sister sizes of {us}</h2>
<p>{('If '+us+' feels loose in the band, try <b>'+sis[0]+'</b>. If the band feels tight but the cups fit, try <b>'+sis[-1]+'</b>.') if sis else 'Specialist brands carry the widest range at this size.'}</p>
<h2>Check the fit</h2>
<ul><li>The band sits level and snug on the loosest hook.</li><li>The cups lie smooth with no gaps or spilling.</li><li>The centre lies flat against your chest.</li></ul>
<p>Measurements not exact whole numbers? Use the <a href="{{P}}index.html">bra size calculator</a> for decimals and centimetres.</p>
<h2>Similar measurements</h2><div class="vv-sizes">{nbl}</div>
</div>{faq_html(faqs)}</main>'''
            desc=f"{u} underbust and {b} bust is a {us} bra size (US/UK), {size('EU',band,dd)} in EU and {size('AU',band,dd)} in Australia. See the calculation, sister sizes and fit tips."
            page(slug(u,b), f"{u} Underbust {b} Bust Bra Size: {us} | Bra Size Calculator", desc, body, None,
                 [faq_schema(faqs),crumbs([("Home","index.html"),("Bra size by measurements","sizes/index.html"),(f"{u} underbust {b} bust","" + slug(u,b))])], 0.5)
    groups=''
    for u in UNDERS:
        links=''.join(f'<a href="{{P}}{slug(u,u+d)}"><b>{size("US",u,d)}</b> · {u}" underbust, {u+d}" bust</a>' for d in DIFFS)
        groups+=f'<h2>{u} inch underbust ({round(u*2.54)} cm)</h2><div class="vv-sizes">{links}</div>'
    body = hero("Bra size by measurements","Bra Size by Underbust and Bust Measurements","Find your exact underbust and bust measurements below to see your bra size, how it is calculated, its sister sizes and international sizes.") + f'<div class="prose">{groups}<p>Measurements in between? Use the <a href="{{P}}index.html">bra size calculator</a>.</p></div>'
    page("sizes/index.html","Bra Size by Underbust and Bust Measurements (Inches) | VelVora Intimates","Look up your bra size by underbust and bust measurements: 60 common combinations from 30 to 40 inch underbust, with US, UK, EU and AU sizes.",body,None,[],0.7)
