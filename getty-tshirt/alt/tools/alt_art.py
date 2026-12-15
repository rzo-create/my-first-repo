"""Make art for the AKTR-mood alternates.
A: sketchy one-colour line art of Getty (alpha mask -> one ink colour)
B: Getty filled in one colour with lines knocked out, red ball + tomato, holding a fork of twirled spaghetti
"""
import os
from pathlib import Path
_here = Path(__file__).resolve().parent
os.chdir(_here.parent / 'assets')   # outputs land in alt/assets
import math, random
from PIL import Image, ImageChops, ImageDraw, ImageFilter

random.seed(3)
src = Image.open(_here.parent.parent / 'assets' / 'chara2.webp').convert('RGBA')
W, H = src.size
r, g, b, a = src.split()
sil = a.point(lambda v: 255 if v > 128 else 0)
mx = ImageChops.lighter(ImageChops.lighter(r, g), b)
lum = Image.merge('RGB', (r, g, b)).convert('L')
lines = ImageChops.multiply(mx.point(lambda v: 255 if v < 120 else 0), sil)

# ---------- A: sketch ----------
S = 2
big = lambda im: im.resize((W * S, H * S), Image.LANCZOS)
L = big(lines).point(lambda v: 255 if v > 110 else 0)
silB = big(sil).point(lambda v: 255 if v > 128 else 0)
outline = ImageChops.subtract(silB.filter(ImageFilter.MaxFilter(5)), silB)
# second, slightly offset pass of the lines for a re-traced pencil look
L2 = ImageChops.offset(L, 2, 1).point(lambda v: v * 0.55)
# hatching in darker / shaded areas
shade = big(lum).point(lambda v: 255 if v < 140 else 0)
shade = ImageChops.multiply(shade, silB)
shade = ImageChops.subtract(shade, L.filter(ImageFilter.MaxFilter(5)))
hatch = Image.new('L', (W * S, H * S), 0)
d = ImageDraw.Draw(hatch)
step = 13
for k in range(-H * S, W * S, step):
    j = random.uniform(-2, 2)
    d.line([(k + j, H * S), (k + H * S + j, 0)], fill=255, width=2)
hatch = ImageChops.multiply(hatch, shade)
# light hair hatching: noodle body gets short sparse strokes
mask = ImageChops.lighter(ImageChops.lighter(L, L2), ImageChops.lighter(outline, hatch.point(lambda v: v * 0.8)))
# rough, broken edge: knock out random specks
noise = Image.effect_noise((W * S, H * S), 90).point(lambda v: 0 if v < 40 else 255)
mask = ImageChops.multiply(mask, noise)
mask = mask.resize((W, H), Image.LANCZOS)
sk = Image.new('RGBA', (W, H), (255, 255, 255, 0))
sk.putalpha(mask)
sk.save('alt_sketch.png')

# ---------- B: knock-out fill + red accents + fork ----------
PADL, PADT, PADR = 10, 150, 150
CW, CH = W + PADL + PADR, H + PADT
Sx = 3
body = ImageChops.subtract(sil, lines.filter(ImageFilter.MaxFilter(3)))
# accent regions (ball = orange, tomato = red near top)
px = src.load()
ball = Image.new('L', (W, H), 0); tom = Image.new('L', (W, H), 0)
bp, tp = ball.load(), tom.load()
for y in range(H):
    for x in range(W):
        R, G, B, A = px[x, y]
        if A < 128:
            continue
        if (x - 102) ** 2 + (y - 360) ** 2 < 84 ** 2:
            bp[x, y] = 255
        if 235 <= x <= 340 and 20 <= y <= 115 and R > 170 and G < 110 and B < 100:
            tp[x, y] = 255
ball = ball.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
tom = tom.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
# halftone dots for the ball, like a printed screen
dots = Image.new('L', (W, H), 255); dd = ImageDraw.Draw(dots)
for yy in range(0, H, 6):
    for xx in range((yy // 6) % 2 * 3, W, 6):
        dd.ellipse([xx - 1.3, yy - 1.3, xx + 1.3, yy + 1.3], fill=0)
red_ball = ImageChops.multiply(ImageChops.multiply(ball, body), dots)
red_tom = ImageChops.multiply(tom, body)
red = ImageChops.lighter(red_ball, red_tom)
cream = ImageChops.subtract(body, ImageChops.multiply(ball, body))  # ball area: red dots only (+ lines show tee)
cream = ImageChops.subtract(cream, red_tom)

def place(im):
    c = Image.new('L', (CW, CH), 0)
    c.paste(im, (PADL, PADT))
    return c
cream, red = place(cream), place(red)

# fork (no spaghetti): solid cream fork, separated from the hand by a knocked-out gap,
# with knocked-out details (handle groove, hole, shoulder line, gaps between tines)
Sx = 4
F = Image.new('L', (CW * Sx, CH * Sx), 0)
fd = ImageDraw.Draw(F)
hand = (PADL + 540, PADT + 322)          # butt end sits in the open hand
ang = math.radians(-62)                  # pointing up and to the right
ux, uy = math.cos(ang), math.sin(ang)    # along the fork
nx, ny = -uy, ux                         # across the fork
def T(t, s):
    """local (t along, s across) -> canvas px at Sx"""
    return ((hand[0] + ux * t + nx * s) * Sx, (hand[1] + uy * t + ny * s) * Sx)
def poly(points, fill):
    fd.polygon([T(t, s) for t, s in points], fill=fill)
def disc(t, s, r, fill):
    x, y = T(t, s); r *= Sx
    fd.ellipse([x - r, y - r, x + r, y + r], fill=fill)
def outline_points():
    # handle: rounded butt (half-width 11) tapering to the neck (half-width 5)
    right = [(0, 11), (40, 10.5), (95, 8), (128, 5), (146, 5)]
    # shoulder flares out to the head (half-width 21)
    right += [(156, 9), (164, 16), (172, 20), (180, 21)]
    left = [(t, -s) for t, s in reversed(right)]
    return right + [(232, 21), (232, -21)] + left
def draw_fork(grow):
    pts = outline_points()
    # grow outward for the separating gap
    pts = [(t + (grow if t >= 232 else 0), s + (grow if s > 0 else -grow)) for t, s in pts]
    poly(pts, 255)
    disc(0, 0, 11 + grow, 255)
    # rounded tine tips
    for c in (-16.5, -5.5, 5.5, 16.5):
        disc(232, c, 4.5 + grow, 255)
# 1) knocked-out gap around the fork (cuts the hand where they overlap)
draw_fork(4)
gap = F.copy()
fd.rectangle([0, 0, CW * Sx, CH * Sx], fill=0)
# 2) the fork itself
draw_fork(0)
# 3) knocked-out details
for c in (-11, 0, 11):                         # gaps between the four tines
    poly([(186, c - 1.6), (240, c - 1.6), (240, c + 1.6), (186, c + 1.6)], 0)
    disc(186, c, 1.6, 0)
poly([(18, -1.4), (112, -1.1), (112, 1.1), (18, 1.4)], 0)   # groove down the handle
disc(10, 0, 3.2, 0)                                         # hole at the butt
for t in (150, 168):                                        # shoulder lines
    x0, y0 = T(t, -19 if t > 160 else -6); x1, y1 = T(t, 19 if t > 160 else 6)
    fd.line([(x0, y0), (x1, y1)], fill=0, width=int(2.4 * Sx))
F = F.resize((CW, CH), Image.LANCZOS)
gap = gap.resize((CW, CH), Image.LANCZOS)
cream = ImageChops.subtract(cream, gap)
cream = ImageChops.lighter(cream, F)
red = ImageChops.subtract(red, gap)
for name, m in (('alt_b_cream', cream), ('alt_b_red', red)):
    m.save(name + '.png')
# preview
pv = Image.new('RGBA', (CW * 2 + W, CH), (24, 36, 70, 255))
cr = Image.new('RGBA', (CW, CH), (244, 232, 200, 255)); cr.putalpha(cream)
rr_ = Image.new('RGBA', (CW, CH), (200, 36, 40, 255)); rr_.putalpha(red)
pv.alpha_composite(cr); pv.alpha_composite(rr_)
gr = Image.new('RGBA', (W, H), (18, 82, 66, 255))
skc = Image.new('RGBA', (W, H), (150, 222, 205, 255)); skc.putalpha(mask)
gr.alpha_composite(skc)
pv.paste(gr, (CW, 0))
pv.save('alt_preview.png')
print(CW, CH)
