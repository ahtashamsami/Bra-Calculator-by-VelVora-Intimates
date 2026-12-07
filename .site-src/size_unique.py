"""Size-specific sections for /sizes/ pages, so each of the 60 pages says
something only true for its own measurements (old +4 method result, how
easy the size is to find, strap and wire tips, cm table, extra FAQs)."""
from lib import size, sisters

def _bgroup(band):
    return 'petite' if band <= 32 else ('average' if band <= 36 else 'plus')

def _cgroup(d):
    return 'small' if d <= 2 else ('mid' if d <= 5 else 'full')

# How easy the size is to find, one note per band group x cup group.
AVAIL = {
 ('petite','small'): "{us} is a small band with a small cup. Most high-street and teen ranges stock it, so it is one of the easiest sizes to buy. If cups gap at the top, a plunge or lightly padded cup usually fills them better than a full-coverage style.",
 ('petite','mid'): "{us} is a small band with a medium cup. It is stocked by most brands, but many shoppers in this size wear a {old} instead because the band feels firm at first. A {band} band should feel snug; it loosens with wear.",
 ('petite','full'): "{us} is a small back with a full bust, a combination that high-street stores often skip. You are most likely to find it from UK lingerie brands, which run bands down to 28 and cups well past G. Look for it labelled {uk} on UK brands.",
 ('average','small'): "{us} is an average band with a smaller cup and is widely stocked. Many people in this size are told they are an {old} by the old method; that larger band rides up, so stick with {us} or try {sis_down} if the band is too firm.",
 ('average','mid'): "{us} is one of the most stocked sizes anywhere, from supermarkets to specialist shops, so you can pick almost any style. Because choice is wide, focus on fit: the centre should sit flat and the band level.",
 ('average','full'): "{us} is an average band with a full cup. Many mainstream ranges stop at DD, so look for brands that carry D to K cups, usually labelled {uk} in UK sizing. Seamed or three-part cups give the most support at this cup size.",
 ('plus','small'): "{us} is a larger band with a smaller cup, which some brands do not make. If it is hard to find, its sister size {sis_up} has the same cup volume on a tighter band, and a band extender can help if that feels too firm.",
 ('plus','mid'): "{us} is a plus band with a medium cup. Plus-size ranges stock it widely. Choose a band with at least three hooks and wide, padded straps so the band does the lifting, not your shoulders.",
 ('plus','full'): "{us} is a plus band with a full bust. Look in plus-size and full-bust ranges, where it is often labelled {uk} (UK). A wide band, three or four hooks, a high centre gore and side support panels make the biggest difference to comfort.",
}

STRAP = {
 'small': "Standard thin straps are fine",
 'mid': "Straps of about 1.5 cm (5/8 inch) feel comfortable",
 'full': "Wide or padded straps of 2 cm (3/4 inch) or more stop digging in",
}

def old_method(u, b):
    """The old 'add 4 inches' method many shops still use."""
    ob = u + 4 if u % 2 == 0 else u + 5
    od = b - ob
    lab = size('US', ob, max(od, 0)) if od >= 0 else None
    return ob, od, lab

def unique_sections(u, b, band, dd, us):
    uk = size('UK', band, dd)
    sis = sisters(band, dd)
    sis_down = size('US', band + 2, dd - 1) if dd > 0 else None
    sis_down = sis_down or (size('US', *sis[-1]) if sis else us)
    ob, od, old = old_method(u, b)
    old_txt = old or f"{ob}AA or smaller"
    bg, cg = _bgroup(band), _cgroup(dd)

    if od < 0:
        oldp = (f"Some shops still add 4 inches to the underbust. For you that gives a {ob} band, which is bigger than your {b}\" bust, "
                f"so the old method cannot give you a cup size at all. That is a clear sign it is wrong: your real size is {us}.")
    else:
        oldp = (f"Some shops still add 4 inches to the underbust. For a {u}\" underbust that gives a {ob} band, and a {b}\" bust then "
                f"gives {(str(od)+" inch" + ("es" if od!=1 else "") + " of difference") if od else "no difference at all"}, so they would sell you a <b>{old_txt}</b>. That band is 4 inches looser than your body, "
                f"and its cups hold less than yours, so it rides up at the back, the straps take the weight and the cups can spill. {us} is the better fit.")

    sis_up = size('US', band - 2, dd + 1) or us
    avail = AVAIL[(bg, cg)].format(us=us, uk=uk, band=band, old=old_txt, sis_down=sis_down, sis_up=sis_up)
    wire = ("short, narrow underwires" if band <= 32 and dd <= 3 else
            "wide, deep underwires that sit behind the breast tissue" if dd >= 6 else
            "medium underwires")
    tips = [f"{STRAP[cg]}.",
            f"Look for {wire}; if the wire sits on breast tissue at the side, go up a cup.",
            f"Start on the loosest hook. A {band} band should let you slide two fingers under it, no more.",
            ("A full-coverage or balconette cup suits a cup this size better than a demi or plunge." if cg == 'full'
             else "Most cup shapes work; choose by neckline: plunge for low tops, T-shirt for close-fitting tops.")]
    tips_html = ''.join(f'<li>{t}</li>' for t in tips)

    cm_rows = ''
    for bb in (b - 1, b, b + 1):
        bnd, d2 = band, max(0, bb - band)
        s = size('US', bnd, d2)
        if not s: continue
        mark = ' <b>(this page)</b>' if bb == b else ''
        cm_rows += (f'<tr><td>{u}" ({round(u*2.54)} cm)</td><td>{bb}" ({round(bb*2.54)} cm)</td>'
                    f'<td>{s}{mark}</td><td>{size("EU", bnd, d2)}</td></tr>')

    html = f"""<h2>Is {us} easy to find?</h2>
<p>{avail}</p>
<h2>Old "plus 4" sizing vs {us}</h2>
<p>{oldp}</p>
<h2>Fit tips for {us}</h2>
<ul>{tips_html}</ul>
<h2>{u} inch underbust: one inch either side</h2>
<p>Bust measurements change through the month and with weight. This table shows what happens if your bust is an inch smaller or larger with the same {u}" underbust.</p>
<div class="tbl"><table class="chart"><thead><tr><th>Underbust</th><th>Bust</th><th>US size</th><th>EU size</th></tr></thead><tbody>{cm_rows}</tbody></table></div>"""

    bigq = {'small': f"No. {us} is a small cup. On a {band} band it holds less volume than a {size('US', band, 3)}.",
            'mid': f"{us} is a medium cup, close to average. It is smaller than it sounds: a {band} band keeps the cup volume moderate.",
            'full': f"Yes, {us} is a full cup. It holds the same volume as {size('US', band-2, dd+1) or size('US', band+2, dd-1)} and needs a supportive, seamed cup."}[cg]
    faqs = [(f"Is {us} a big bust?", bigq),
            (f"Why do some shops say I am a {old_txt}?",
             f"They use the old method of adding 4 inches to a {u}\" underbust. Measuring the underbust as it is, the way this calculator does, gives {us}.")
            if od >= 0 else
            (f"Why do some shops give me a {ob} band?",
             f"They add 4 inches to a {u}\" underbust. With a {b}\" bust that leaves no cup size at all, which shows the method does not work for you. Your size is {us}.")]
    return html, faqs
