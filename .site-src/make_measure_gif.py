"""Generate assets/img/how-to-measure.gif - animated measuring guide.

Run: python3 .site-src/make_measure_gif.py .
Needs Pillow and ffmpeg. Output is committed, so the site build does not run this.
"""
import math, os, sys, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(sys.argv[1] if len(sys.argv) > 1 else '.', 'assets', 'img')
W, H, S = 480, 480, 2
OY = 78                         # body drawn below the caption band          # output size, supersample factor
FPS = 15
WINE, ROSE, BLUSH, SKIN, LINE = (122, 32, 72), (192, 87, 127), (251, 238, 242), (247, 222, 214), (217, 155, 177)
BG, GOLD, GOLD_D, INK = (255, 250, 251), (236, 190, 72), (184, 138, 30), (58, 30, 44)
FB = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'
FS = '/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'
def font(path, size): return ImageFont.truetype(path, int(size * S))
def P(x, y): return (x * S, (y + OY) * S)
def PH(x, y): return (x * S, y * S)

def bez(p0, p1, p2, p3, n=24):
    return [((1-t)**3*p0[0]+3*(1-t)**2*t*p1[0]+3*(1-t)*t*t*p2[0]+t**3*p3[0],
             (1-t)**3*p0[1]+3*(1-t)**2*t*p1[1]+3*(1-t)*t*t*p2[1]+t**3*p3[1]) for t in (i/n for i in range(n+1))]

def ease(t): t = max(0, min(1, t)); return t*t*(3-2*t)
def back(t): t = max(0, min(1, t)); c = 1.7; return 1 + (c+1)*(t-1)**3 + c*(t-1)**2

CX = 200                        # body centre x
def torso():
    r = []                      # right half outline, top to bottom (shoulder -> hip)
    r += bez((200, 70), (222, 70), (228, 84), (236, 92))
    r += bez((236, 92), (270, 96), (292, 104), (298, 128))   # shoulder
    r += bez((298, 128), (300, 160), (296, 190), (290, 214)) # upper arm outer
    r += bez((290, 214), (288, 260), (292, 300), (296, 330)) # forearm
    r += bez((296, 330), (290, 340), (280, 338), (276, 326))
    r += bez((276, 326), (272, 290), (270, 250), (268, 218)) # arm inner
    r += bez((268, 218), (266, 190), (266, 160), (264, 150)) # armpit
    r += bez((264, 150), (262, 200), (250, 240), (252, 270)) # waist
    r += bez((252, 270), (256, 300), (268, 330), (270, 360)) # hip
    left = [(2*CX - x, y) for x, y in reversed(r)]
    return r + [(270, 420), (130, 420)] + left

TORSO = torso()
UNDER_Y, BUST_Y = 222, 186
def body(d):
    d.ellipse([P(176, 18), P(224, 72)], fill=SKIN, outline=LINE, width=2*S)          # head
    d.polygon([P(x, y) for x, y in TORSO], fill=SKIN, outline=LINE)
    d.line([P(x, y) for x, y in TORSO], fill=LINE, width=2*S, joint='curve')
    for side in (1, -1):        # bust curves
        pts = bez((CX + side*2, 176), (CX + side*14, 214), (CX + side*52, 214), (CX + side*62, 172), 30)
        d.line([P(x, y) for x, y in pts], fill=LINE, width=2*S, joint='curve')

def ring(y):                    # ellipse for a tape at height y
    rx = {UNDER_Y: 62, BUST_Y: 70}[y]
    return CX, y + 4, rx, 11

def tape(d, y, prog, alpha=1.0):
    """Tape starts at front centre, goes right, round the back, and closes at front centre."""
    cx, cy, rx, ry = ring(y)
    if prog <= 0: return
    start = math.pi/2           # front centre (screen bottom of ellipse)
    n = 160
    pts = []
    for i in range(int(n*prog) + 1):
        a = start - 2*math.pi*(i/n)
        pts.append((cx + rx*math.cos(a), cy + ry*math.sin(a), math.sin(a) >= 0))
    col = tuple(int(BG[k] + (GOLD[k]-BG[k])*alpha) for k in range(3))
    dark = tuple(int(BG[k] + (GOLD_D[k]-BG[k])*alpha) for k in range(3))
    for i in range(len(pts)-1):  # back half: thin dashed
        x0, y0, f0 = pts[i]; x1, y1, f1 = pts[i+1]
        if not f0 and not f1 and i % 6 < 4:
            d.line([P(x0, y0), P(x1, y1)], fill=dark, width=3*S)
    front = [p for p in pts if p[2]]
    seg = []
    for p in pts + [(0, 0, False)]:
        if p[2]: seg.append(P(p[0], p[1]))
        elif seg:
            if len(seg) > 1:
                d.line(seg, fill=dark, width=10*S, joint='curve')
                d.line(seg, fill=col, width=7*S, joint='curve')
            seg = []
    for i, (x, y_, f) in enumerate(pts):  # tick marks on the front
        if f and i % 4 == 0:
            d.line([P(x, y_-3), P(x, y_+3)], fill=dark, width=1*S)
    # metal end tab held at the front centre
    d.rectangle([P(cx-4, cy+ry-6), P(cx+1, cy+ry+6)], fill=(150, 150, 160), outline=(90, 90, 100))
    if prog < 1:
        x, y_, f = pts[-1]
        d.ellipse([P(x-4, y_-4), P(x+4, y_+4)], fill=WINE if f else ROSE)

def pill(d, cx, cy, text, fill, fnt, fg=(255, 255, 255), pad=12):
    w = d.textlength(text, font=fnt)/S
    h = fnt.size/S + 10
    d.rounded_rectangle([P(cx - w/2 - pad, cy - h/2), P(cx + w/2 + pad, cy + h/2)], radius=h/2*S, fill=fill)
    d.text(P(cx, cy), text, font=fnt, fill=fg, anchor='mm')

def loupe(img, y, value, unit, label, k):
    """Magnifier that zooms in on the tape where it closes and shows the number."""
    if k <= 0: return
    d = ImageDraw.Draw(img)
    cx, cy, rx, ry = ring(y)
    tx, ty = cx, cy + ry                       # point where the tape closes
    lx, ly, R = 370, 168, 78 * back(k)
    d.line([P(tx, ty), P(lx - R*0.7, ly + R*0.7)], fill=WINE, width=3*S)
    d.ellipse([P(tx-6, ty-6), P(tx+6, ty+6)], outline=WINE, width=3*S)
    if R < 4: return
    # draw magnified tape on its own layer, then mask to the circle
    lay = Image.new('RGB', (int(2*R*S)+2, int(2*R*S)+2), (255, 255, 255))
    ld = ImageDraw.Draw(lay)
    sc = R / 78
    ox, oy = R, R
    def Q(x, y): return ((ox + x*sc)*S, (oy + y*sc)*S)
    ld.rectangle([Q(-120, -26), Q(120, 26)], fill=GOLD, outline=GOLD_D, width=max(1, int(2*S*sc)))
    step = 34                                  # px per inch in the zoom
    fn = font(FB, 20*sc); fsm = font(FS, 13*sc)
    for i in range(-4, 5):
        x = i*step
        ld.line([Q(x, -26), Q(x, -8)], fill=INK, width=max(1, int(2*S*sc)))
        ld.line([Q(x, 26), Q(x, 14)], fill=INK, width=max(1, int(2*S*sc)))
        for j in (0.25, 0.5, 0.75):
            hh = -16 if j == 0.5 else -20
            ld.line([Q(x + j*step, -26), Q(x + j*step, hh)], fill=INK, width=max(1, int(S*sc)))
        if i > 0:
            ld.text(Q(x, 4), str(value + i), font=fsm, fill=INK, anchor='mm')
    # start end of tape (the metal tab) overlapping at the reading
    ld.rectangle([Q(-120, -30), Q(-8, 30)], fill=(255, 214, 110), outline=GOLD_D, width=max(1, int(2*S*sc)))
    ld.rectangle([Q(-14, -30), Q(-4, 30)], fill=(160, 160, 172), outline=(90, 90, 100))
    ld.line([Q(0, -40), Q(0, 40)], fill=WINE, width=max(1, int(3*S*sc)))
    ld.rounded_rectangle([Q(-26, 34), Q(26, 62)], radius=int(8*S*sc), fill=WINE)
    ld.text(Q(0, 48), str(value), font=fn, fill=(255, 255, 255), anchor='mm')
    mask = Image.new('L', lay.size, 0)
    ImageDraw.Draw(mask).ellipse([0, 0, lay.size[0]-1, lay.size[1]-1], fill=255)
    img.paste(lay, (int((lx-R)*S), int((ly-R+OY)*S)), mask)
    d.ellipse([P(lx-R, ly-R), P(lx+R, ly+R)], outline=WINE, width=int(5*S))
    if k > 0.6:
        a = ease((k-0.6)/0.4)
        pill(d, lx, ly + 78 + 24, f'{label}: {value} {unit}', tuple(int(255 + (WINE[c]-255)*a) for c in range(3)), font(FB, 15))

def pulse(d, y, t):
    if not 0 < t < 1: return
    cx, cy, rx, ry = ring(y)
    r = 6 + 26*t
    c = tuple(int(WINE[k] + (BG[k]-WINE[k])*t) for k in range(3))
    d.ellipse([P(cx-r, cy+ry-r), P(cx+r, cy+ry+r)], outline=c, width=3*S)

def header(d, step, title, sub):
    d.text(PH(W/2, 22), step, font=font(FB, 13), fill=ROSE, anchor='mm')
    d.text(PH(W/2, 46), title, font=font(FB, 22), fill=WINE, anchor='mm')
    d.text(PH(W/2, 70), sub, font=font(FS, 13), fill=(120, 90, 104), anchor='mm')

UNDER, BUST, UNIT = 32, 36, 'in'
STEPS = [(UNDER_Y, UNDER, 'Underbust', 'STEP 1', 'Measure your underbust', 'Snug, level, right under the bust'),
         (BUST_Y, BUST, 'Bust', 'STEP 2', 'Measure your bust', 'Loose, across the fullest part')]
# timeline (seconds) per step
T_IN, T_WRAP, T_PULSE, T_ZOOM, T_HOLD, T_OUT = 0.5, 2.2, 0.4, 0.6, 1.8, 0.5
T_STEP = T_IN + T_WRAP + T_PULSE + T_ZOOM + T_HOLD + T_OUT
T_RESULT = 3.0

def frame(t):
    img = Image.new('RGB', (W*S, H*S), BG)
    d = ImageDraw.Draw(img)
    si = int(t // T_STEP)
    if si < len(STEPS):
        y, val, lab, s1, s2, s3 = STEPS[si]
        u = t - si*T_STEP
        header(d, s1, s2, s3)
        body(d)
        a = u - T_IN
        prog = ease(a / T_WRAP) if a > 0 else 0
        b = a - T_WRAP
        z = (b - T_PULSE) / T_ZOOM
        out = (b - T_PULSE - T_ZOOM - T_HOLD) / T_OUT
        alpha = 1 - ease(out) if out > 0 else 1
        tape(d, y, prog, alpha)
        pulse(d, y, b / T_PULSE)
        k = min(1, max(0, z))
        if out > 0: k = 1 - ease(out)
        loupe(img, y, val, UNIT, lab, k)
    else:
        u = t - len(STEPS)*T_STEP
        header(d, 'STEP 3', 'Get your size', 'Bust minus band = cup size')
        body(d)
        tape(d, UNDER_Y, 1, 0.55); tape(d, BUST_Y, 1, 0.55)
        a = ease(u / 0.5)
        cx = 370
        d.rounded_rectangle([P(cx-88, 120), P(cx+88, 300)], radius=18*S, fill=(255, 255, 255), outline=ROSE, width=2*S)
        fs, fb = font(FS, 14), font(FB, 16)
        for yy, lab, v in ((146, 'Bust', BUST), (170, 'Underbust', UNDER)):
            d.text(P(cx-66, yy), lab, font=fs, fill=INK, anchor='lm')
            d.text(P(cx+66, yy), f'{v} {UNIT}', font=fb, fill=INK, anchor='rm')
        d.line([P(cx-64, 186), P(cx+64, 186)], fill=LINE, width=2*S)
        d.text(P(cx, 204), f'{BUST - UNDER} in = D cup', font=fb, fill=ROSE, anchor='mm')
        if u > 0.6:
            k = back((u-0.6)/0.5)
            d.text(P(cx, 230), 'Your size', font=fs, fill=(120, 90, 104), anchor='mm')
            d.text(P(cx, 262), f'{UNDER}D', font=font(FB, max(1, 40*k)), fill=WINE, anchor='mm')
    return img.resize((W, H), Image.LANCZOS)

def main():
    os.makedirs(OUT, exist_ok=True)
    total = len(STEPS)*T_STEP + T_RESULT
    n = int(total*FPS)
    with tempfile.TemporaryDirectory() as tmp:
        for i in range(n):
            frame(i/FPS).save(f'{tmp}/f{i:04d}.png')
        src = ['-framerate', str(FPS), '-i', f'{tmp}/f%04d.png']
        gif = os.path.join(OUT, 'how-to-measure.gif')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *src, '-vf',
                        'split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=none:diff_mode=rectangle',
                        '-loop', '0', gif], check=True)


if __name__ == '__main__':
    main()
