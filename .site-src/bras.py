# Generates original SVG bra illustrations from parameters.
def bra_svg(t, fill, dark, light="#ffffff"):
    W=240; bt=128  # band top
    bh = t.get("band",14)
    ix,iy = t.get("inner",(116,96))      # inner top of left cup
    ox,oy = t.get("outer",(66,62))       # outer top (strap attach)
    cx,cy = t.get("ctrl",(92,70))        # top edge control
    g=[]
    bb0 = bt+t.get("band",14)
    g.append(f'<svg viewBox="0 0 {W} 196" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustration of a {t["name"]}">')
    g.append(f'<ellipse cx="120" cy="{bb0+26}" rx="92" ry="7" fill="{dark}" opacity=".12"/>')
    sw = t.get("strapw",4)
    # straps (drawn first, behind)
    if t.get("straps","normal")=="normal":
        for sx in (ox+4, W-ox-4):
            tx = sx + (-6 if sx<120 else 6)
            g.append(f'<path d="M{sx},{oy+2} L{tx},14" stroke="{dark}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>')
            if t.get("clip"):
                g.append(f'<rect x="{(sx+tx)/2-6:.0f}" y="{(oy+14)/2-5:.0f}" width="12" height="10" rx="3" fill="{light}" stroke="{dark}" stroke-width="2"/>')
    elif t["straps"]=="wide":
        for sx in (ox+2, W-ox-2):
            tx = sx + (-4 if sx<120 else 4)
            g.append(f'<path d="M{sx-8},{oy+4} L{tx-8},12 L{tx+8},12 L{sx+8},{oy+4} Z" fill="{fill}" stroke="{dark}" stroke-width="2"/>')
    elif t["straps"]=="racer":
        g.append(f'<path d="M{ox+4},{oy+2} Q{ox+14},30 112,14 M{W-ox-4},{oy+2} Q{W-ox-14},30 128,14" stroke="{dark}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>')
        g.append(f'<circle cx="120" cy="14" r="7" fill="{light}" stroke="{dark}" stroke-width="2"/>')
    elif t["straps"]=="halter":
        g.append(f'<path d="M{ox+4},{oy+2} C80,40 104,14 120,12 C136,14 160,40 {W-ox-4},{oy+2}" stroke="{dark}" stroke-width="{sw}" fill="none" stroke-linecap="round"/>')
    # band
    bb = bt+bh
    band_fill = t.get("bandfill", fill)
    g.append(f'<path d="M30,{bt} Q120,{bt+6} 210,{bt} L210,{bb} Q120,{bb+6} 30,{bb} Z" fill="{band_fill}" stroke="{dark}" stroke-width="2"/>')
    if t.get("scallop"):
        for x in range(34,208,10):
            g.append(f'<circle cx="{x}" cy="{bb+2+ (6*(1-((x-120)/90)**2)):.1f}" r="5" fill="{band_fill}" stroke="{dark}" stroke-width="1.5"/>')
        g.append(f'<path d="M30,{bt} Q120,{bt+6} 210,{bt} L210,{bb} Q120,{bb+6} 30,{bb} Z" fill="{band_fill}"/>')
    if t.get("bandlines"):
        for k in range(1,t["bandlines"]+1):
            y=bt+k*bh/(t["bandlines"]+1)
            g.append(f'<path d="M34,{y:.0f} Q120,{y+6:.0f} 206,{y:.0f}" stroke="{dark}" stroke-width="1" opacity=".35" fill="none"/>')
    # cups
    sidey = t.get("side", None)
    def cup():
        p=[]
        top = f'M118,{bt+4} L{ix},{iy} Q{cx},{cy} {ox},{oy}'
        if sidey: outer=f' L{sidey[0]},{sidey[1]} Q30,{(sidey[1]+bt)/2} 32,{bt+2}'
        else: outer=f' Q30,{(oy+bt)/2+6} 32,{bt+2}'
        d = top+outer+f' Q75,{bt+22} 118,{bt+4} Z'
        p.append(f'<path d="{d}" fill="{fill}" stroke="{dark}" stroke-width="2.2" stroke-linejoin="round"/>')
        # seam / detail
        if t.get("seam"):
            p.append(f'<path d="M{(ix+ox)/2+2:.0f},{(iy+oy)/2-4:.0f} Q78,{bt-10} 76,{bt+14}" stroke="{dark}" stroke-width="1.2" opacity=".5" fill="none"/>')
        if t.get("pad"):
            p.append(f'<path d="M112,{bt+2} Q80,{bt-6} 46,{bt} Q75,{bt+18} 112,{bt+2} Z" fill="{dark}" opacity=".18"/>')
        if t.get("lace"):
            for k in range(8):
                f_=k/7
                x=ix+(ox-ix)*f_; y=iy+(oy-iy)*f_ - 10*(4*f_*(1-f_))
                p.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="none" stroke="{dark}" stroke-width="1.2" opacity=".7"/>')
        if t.get("flap"):
            p.append(f'<path d="M{ix-4},{iy+10} Q{cx},{cy+16} {ox+6},{oy+12}" stroke="{dark}" stroke-width="1.6" stroke-dasharray="4 3" fill="none"/>')
        # highlight
        p.append(f'<path d="M{ox+12},{oy+16} Q{(ox+ix)/2:.0f},{(oy+iy)/2+6:.0f} {ix-12},{iy+14}" stroke="{light}" stroke-width="5" stroke-linecap="round" opacity=".35" fill="none"/>')
        return ''.join(p)
    g.append('<g>'+cup()+'</g>')
    g.append(f'<g transform="translate({W},0) scale(-1,1)">'+cup()+'</g>')
    # gore
    if t.get("bow",True):
        gy = min(iy, bt) + (bt-min(iy,bt))*0.5 if iy<bt else bt
        g.append(f'<path d="M114,{iy+6} l6,4 l6,-4 l0,8 l-6,-4 l-6,4 Z" fill="{light}" stroke="{dark}" stroke-width="1.5"/>')
    if t.get("silicone"):
        g.append(f'<path d="M50,{oy+8} Q120,{oy+4} 190,{oy+8}" stroke="{dark}" stroke-width="1.5" stroke-dasharray="2 4" opacity=".6" fill="none"/>')
    if t.get("neck"):   # sports bra high neckline fill between cups
        g.append(f'<path d="M{ix},{iy} Q120,{iy+10} {W-ix},{iy}" stroke="{dark}" stroke-width="2.2" fill="none"/>')
    g.append('</svg>')
    return ''.join(g)

TYPES = [
 dict(id="t-shirt", name="T-Shirt Bra", inner=(116,90), outer=(64,64), ctrl=(90,62), fill="#e3b8a5", dark="#7a4a3a"),
 dict(id="full-coverage", name="Full-Coverage Bra", inner=(116,74), outer=(62,58), ctrl=(90,56), seam=True, fill="#7a2048", dark="#4a1029", strapw=6),
 dict(id="demi", name="Demi-Cup Bra", inner=(116,102), outer=(60,78), ctrl=(88,82), fill="#c0577f", dark="#6e2343", lace=True),
 dict(id="balconette", name="Balconette Bra", inner=(116,96), outer=(48,88), ctrl=(80,84), side=(36,104), seam=True, fill="#e7b6c6", dark="#7a2048"),
 dict(id="plunge", name="Plunge Bra", inner=(119,122), outer=(62,58), ctrl=(84,90), fill="#2b1d24", dark="#0f0a0d", bow=False),
 dict(id="push-up", name="Push-Up Bra", inner=(118,112), outer=(62,66), ctrl=(86,84), pad=True, fill="#b0284f", dark="#5c1636"),
 dict(id="strapless", name="Strapless Bra", inner=(116,98), outer=(36,94), ctrl=(76,86), straps="none", silicone=True, band=20, fill="#efd9cc", dark="#8a6151"),
 dict(id="sports", name="Sports Bra", inner=(112,70), outer=(66,52), ctrl=(90,70), straps="wide", band=26, bandlines=1, neck=True, bow=False, fill="#3f5a73", dark="#1f2f3e"),
 dict(id="bralette", name="Bralette", inner=(116,110), outer=(78,56), ctrl=(98,84), scallop=True, lace=True, fill="#f2c9d4", dark="#a0476b", strapw=3),
 dict(id="racerback", name="Racerback Bra", inner=(116,90), outer=(66,60), ctrl=(90,62), straps="racer", fill="#d27a96", dark="#7a2048"),
 dict(id="longline", name="Longline Bra", inner=(116,96), outer=(64,64), ctrl=(90,70), band=40, bandlines=3, lace=True, fill="#5c1636", dark="#2e0a1a"),
 dict(id="nursing", name="Nursing Bra", inner=(116,86), outer=(64,62), ctrl=(90,60), clip=True, flap=True, strapw=6, fill="#f3e6dc", dark="#8a6151"),
 dict(id="minimizer", name="Minimizer Bra", inner=(114,80), outer=(56,60), ctrl=(84,60), side=(32,92), seam=True, band=20, strapw=7, fill="#9c6b7e", dark="#4d2c39"),
 dict(id="halter", name="Halter & Multiway Bra", inner=(116,98), outer=(52,80), ctrl=(82,80), straps="halter", silicone=False, fill="#7a2048", dark="#3e0f24"),
]
