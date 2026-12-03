#!/usr/bin/env python3
"""Paint public/og.png for Ivy on Spring (Murfreesboro TN) — 1200x630 share-card art.
Lane painter pattern (the-plain-bar): font/geometry asserts + measured text width caps.
Art column is vector ivy leaf + berry cluster; text column carries the pitch.
"""
from PIL import Image, ImageDraw, ImageFont
import math, os

W, H = 1200, 630
MARGIN_TOP = 48; MARGIN_LEFT = 64; RIGHT_EDGE = 1136
ART_RIGHT = 1136; ART_LEFT = 740; TEXT_RIGHT = 700
USABLE = TEXT_RIGHT - MARGIN_LEFT
assert ART_RIGHT > ART_LEFT > TEXT_RIGHT > MARGIN_LEFT

def _fp():
    c = ["/System/Library/Fonts/Supplemental/Avenir Next.ttc|0", "/System/Library/Fonts/Supplemental/Arial Black.ttf|0"]
    for p in c:
        if os.path.exists(p.split("|")[0]): return p
    raise SystemExit("heavy sans not found")
def _fm():
    c = ["/System/Library/Fonts/Supplemental/Avenir Next.ttc|5", "/System/Library/Fonts/Supplemental/Arial Bold.ttf|0"]
    for p in c:
        if os.path.exists(p.split("|")[0]): return p
    raise SystemExit("medium sans not found")
def _gb():
    c = ["/System/Library/Fonts/Supplemental/Georgia Bold.ttf|0", "/System/Library/Fonts/Georgia Bold.ttf|0"]
    for p in c:
        if os.path.exists(p.split("|")[0]): return p
    raise SystemExit("Georgia Bold not found")
F_HEAVY = _fp(); F_MEDIUM = _fm(); F_GEORGIA_BOLD = _gb()
def F(spec, size):
    p, idx = spec.split("|"); return ImageFont.truetype(p, size, index=int(idx))
assert os.path.exists(F_HEAVY.split("|")[0]) and os.path.exists(F_MEDIUM.split("|")[0]) and os.path.exists(F_GEORGIA_BOLD.split("|")[0])

GROUND_HI = (31, 67, 41); GROUND_LO = (13, 34, 20)
CREAM = (244, 239, 226); SAGE = (173, 199, 155); MIST = (146, 172, 132)
BERRY = (169, 111, 151); IVY_LINE = (122, 160, 108)

img = Image.new("RGB", (W, H), GROUND_HI)
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    band = max(0.0, 1.0 - abs(t * 2.0 - 1.0) * 0.9)
    d.line([(0, y), (W, y)], fill=tuple(int(GROUND_HI[i] * (1 - .62 * t * band) + GROUND_LO[i] * .62 * t * band) for i in range(3)))

def text_w(s, fnt): l, t, r, b = d.textbbox((0, 0), s, font=fnt); return r - l
def fit(s, path, start, min_size, max_w):
    size = start
    while size > min_size and text_w(s, F(path, size)) > max_w: size -= 1
    assert text_w(s, F(path, size)) <= max_w, f"line too wide even at {size}px: {s[:38]!r}"
    assert size >= min_size, f"font floor hit: {s[:38]!r}"
    return F(path, size)
def wrap(s, fnt, max_w):
    lines, cur = [], ""
    for word in s.split(" "):
        cand = (cur + " " + word).strip()
        if cur and text_w(cand, fnt) > max_w: lines.append(cur); cur = word
        else: cur = cand
    lines.append(cur)
    for ln in lines: assert text_w(ln, fnt) <= max_w, f"wrap produced overlong line: {ln[:40]!r}"
    return lines

def vdraw(pts, width, fill, closed=False):
    if len(pts) < 2: return
    if closed: pts = pts + pts[:1]
    n = len(pts)
    for i in range(n - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        poly = [(x1 + nx * width / 2, y1 + ny * width / 2), (x2 + nx * width / 2, y2 + ny * width / 2),
                (x2 - nx * width / 2, y2 - ny * width / 2), (x1 - nx * width / 2, y1 - ny * width / 2)]
        d.polygon(poly, fill=fill)

# ------------------- art column: ivy leaf + stem + berry cluster (asserted geometry)
AX, AY = 950, 556           # leaf tip anchor
LOBE_R = 78; OFFX = 44; OFFY = 135
assert AX - OFFX - LOBE_R >= ART_LEFT and AX + OFFX + LOBE_R <= RIGHT_EDGE, "leaf bbox"
assert AY - OFFY - LOBE_R >= 16 and AY + 52 <= H - 14, "leaf vertical"
cL = (AX - OFFX, AY - OFFY); cR = (AX + OFFX, AY - OFFY)
for cc in (cL, cR):  # lobe outlines
    d.ellipse([cc[0] - LOBE_R, cc[1] - LOBE_R, cc[0] + LOBE_R, cc[1] + LOBE_R], outline=CREAM, width=10)
vdraw([(AX - OFFX, AY - OFFY + LOBE_R), (AX, AY)], 10, CREAM)     # V to tip, left
vdraw([(AX + OFFX, AY - OFFY + LOBE_R), (AX, AY)], 10, CREAM)     # V to tip, right
vdraw([(AX, AY), (AX, AY - OFFY + 16)], 8, CREAM)                 # midrib
vdraw([(AX, AY), (AX, AY + 48)], 9, SAGE)                         # stem
for bx, by in ((AX + 92, AY - 26), (AX + 118, AY + 8), (AX + 96, AY + 40)):  # berry cluster
    d.ellipse([bx - 13, by - 13, bx + 13, by + 13], fill=BERRY)
    vdraw([(AX, AY + 18), (bx, by)], 4, BERRY)
    assert bx + 13 <= RIGHT_EDGE and by + 13 <= H - 8, "berries"
d.ellipse([cL[0] - 6, cL[1] - 6, cL[0] + 6, cL[1] + 6], fill=BERRY)   # top notch dot
d.ellipse([cR[0] - 6, cR[1] - 6, cR[0] + 6, cR[1] + 6], fill=BERRY)

# ------------------- text column (lane painter pattern: fitted lines, asserted x-extents)
def put(s, path, size_min, size_start, color, y, max_w=USABLE, tracking=0):
    f = fit(s, path, size_start, size_min, max_w)
    w = text_w(s, f)
    assert MARGIN_LEFT + w <= TEXT_RIGHT + 1, f"line past text right: {s[:28]!r}"
    d.text((MARGIN_LEFT, y), s, font=f, fill=color)
    return size_start if f.size == size_start else f.size, y

def putline(s, f, color, y, x=MARGIN_LEFT):
    assert MARGIN_LEFT + text_w(s, f) <= TEXT_RIGHT + 1, f"line past text right: {s[:28]!r}"
    d.text((x, y), s, font=f, fill=color)

y = MARGIN_TOP
K = "NOW OPEN · 203 E STATE ST · MURFREESBORO, TN"
fk = fit(K, F_HEAVY, 26, 16, USABLE); k_w = text_w(K, fk); assert k_w <= USABLE, "kicker"
putline(K, fk, SAGE, y); y += 44

W0 = "IVY ON SPRING"
fw = fit(W0, F_GEORGIA_BOLD, 68, 48, USABLE); assert text_w(W0, fw) <= USABLE, "wordmark"
putline(W0, fw, CREAM, y); y += 92

RULE_X0, RULE_X1 = MARGIN_LEFT, 486
assert RULE_X1 <= TEXT_RIGHT
d.rectangle([RULE_X0, y, RULE_X1, y + 6], fill=BERRY); y += 42

B1 = "Coffee, a boutique,"
fb = fit(B1, F_GEORGIA_BOLD, 54, 40, USABLE); assert text_w(B1, fb) <= USABLE, "big 1"
putline(B1, fb, CREAM, y); y += 72
B2 = "and a cause."
putline(B2, fb, CREAM, y); y += 82

M1 = "Open Tue–Sat 7 a.m.–3 p.m. · Proceeds support"
fm = fit(M1, F_MEDIUM, 31, 21, USABLE); assert text_w(M1, fm) <= USABLE, "mid 1"
putline(M1, fm, CREAM, y); y += 44
M2 = "Greenhouse Ministries · Local vendor boutique"
putline(M2, fm, CREAM, y); y += 46

N1 = "203 East State Street · Murfreesboro, TN 37130 · (615) 494-0499"
fn = fit(N1, F_MEDIUM, 25, 18, USABLE); n_w = text_w(N1, fn); assert n_w <= USABLE, "nap"
putline(N1, fn, SAGE, y); y += 40
assert y - 24 <= H - 8, "nap bottom"

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public", "og.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, img.size)
