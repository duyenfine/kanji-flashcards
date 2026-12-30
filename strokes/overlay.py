"""Render a kanji radical's strokes (KanjiVG) as translucent brushstrokes with stroke-order numbers.
usage: overlay.py <kanjivg.svg> <out.webp> [drop_stroke_index]"""
import os, sys, re, math, numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wc
from svgpathtools import parse_path

src, out = sys.argv[1], sys.argv[2]
drop = int(sys.argv[3]) if len(sys.argv) > 3 else None
svg = open(src, encoding='utf-8').read()
paths = re.findall(r'<path[^>]*id="kvg:[0-9a-f]+-s(\d+)"[^>]*?(?:kvg:type="([^"]*)")?[^>]*\sd="([^"]+)"', svg)
paths = [(int(n), t, d) for n, t, d in paths]
if not paths:  # attribute order may differ
    paths = []
    for m in re.finditer(r'<path([^>]*)/?>', svg):
        a = m.group(1)
        i = re.search(r'id="kvg:[0-9a-f]+-s(\d+)"', a)
        d = re.search(r'\sd="([^"]+)"', a)
        t = re.search(r'kvg:type="([^"]*)"', a)
        if i and d:
            paths.append((int(i.group(1)), t.group(1) if t else '', d.group(1)))
paths.sort()
nums = {int(n): (float(x), float(y)) for x, y, n in re.findall(r'<text transform="matrix\(1 0 0 1 ([\d.]+) ([\d.]+)\)">(\d+)</text>', svg)}
if drop:
    paths = [p for p in paths if p[0] != drop]
    nums.pop(drop, None)

pts = []
for n, t, d in paths:
    P = parse_path(d)
    L = max(P.length(), 1)
    k = max(12, int(L * 1.5))
    pts.append((n, t, np.array([[P.point(i / (k - 1)).real, P.point(i / (k - 1)).imag] for i in range(k)])))
allp = np.vstack([p for _, _, p in pts])
x0, y0 = allp.min(0); x1, y1 = allp.max(0)
scale = min(64 / max(x1 - x0, 1), 64 / max(y1 - y0, 1), .78)
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
M = lambda p: np.c_[50 + (p[:, 0] - cx) * scale, 50 + (p[:, 1] - cy) * scale]

wc.begin(7)
S = wc.S
HOOK = set('㇒㇏㇀㇚㇙㇟㇂㇁㇃㇆㇉㇈㇊㇋㇌㇎㇖㇛㇜㇝㇞㇇㇅')
def callig(q, W, kind):
    """kaisho-style brush stroke: angled entry, direction-dependent width, tome/harai/dot endings"""
    seg = np.hypot(*np.diff(q, axis=0).T)
    d = np.r_[0, np.cumsum(seg)]
    L = d[-1]
    n = max(8, int(L / .15))
    sd = np.linspace(0, L, n)
    P = np.c_[np.interp(sd, d, q[:, 0]), np.interp(sd, d, q[:, 1])]
    T = np.gradient(P, axis=0)
    T = cv2.GaussianBlur(T.reshape(-1, 1, 2).astype(np.float32), (1, 0), 2).reshape(-1, 2) if n > 10 else T
    T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
    N = np.c_[-T[:, 1], T[:, 0]]
    t = sd / max(L, 1e-6)
    ang = np.abs(T[:, 1])
    w = W * (0.6 + 0.4 * ang)
    if kind == 'dot':
        w = W * 1.05 * (0.35 + 0.85 * wc.sm(0, .75, t)) * (1 - .25 * wc.sm(.85, 1, t))
    else:
        w = w * (0.8 + 0.2 * wc.sm(0, .08, t)) * (1 - .1 * np.sin(np.pi * t))
        if kind == 'h':
            w = w * (1 - 0.95 * wc.sm(0.55, 1, t))
        else:
            w = w * (1 + .1 * wc.sm(.82, .95, t))
    w = w * (1 + .04 * wc.noise1(n))
    left = P + N * (w / 2)[:, None]; right = P - N * (w / 2)[:, None]
    parts = [left]
    if kind != 'h':
        th = np.linspace(0, np.pi, 12)
        parts.append(P[-1] + w[-1] / 2 * (np.cos(th)[:, None] * N[-1] + np.sin(th)[:, None] * T[-1]))
    parts.append(right[::-1])
    th = np.linspace(0, np.pi, 12)
    parts.append(P[0] + w[0] / 2 * (np.cos(th)[:, None] * -N[0] + np.sin(th)[:, None] * -T[0]))
    s_, c_ = wc._surf()
    wc._fillpoly(c_, np.vstack(parts))
    # angled entry press (the brush laid down at about 45 degrees)
    if kind != 'dot':
        e = P[0] - T[0] * W * .12 + np.array([-.18, -.18]) * W
        c_.save(); c_.translate(*e); c_.rotate(math.radians(45)); c_.scale(W * .62, W * .44)
        c_.arc(0, 0, 1, 0, 2 * math.pi); c_.restore(); c_.fill()
    if kind == 't' and L > 12:
        c_.save(); c_.translate(*(P[-1] + T[-1] * W * .05)); c_.rotate(math.radians(45)); c_.scale(w[-1] * .58, w[-1] * .5)
        c_.arc(0, 0, 1, 0, 2 * math.pi); c_.restore(); c_.fill()
    # a touch of dry brush in the tail
    c_.set_operator(cairo.OPERATOR_DEST_OUT); c_.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(int(3 + L / 12)):
        u = wc.R.rng.choice([-1, 1]) * wc.R.rng.uniform(.18, .46)
        t0 = wc.R.rng.uniform(.55, .9); t1 = min(1, t0 + wc.R.rng.uniform(.08, .3))
        i0, i1 = int(t0 * (n - 1)), int(t1 * (n - 1))
        if i1 - i0 < 3: continue
        sg = P[i0:i1] + N[i0:i1] * (u * w[i0:i1])[:, None]
        c_.set_line_width(W * wc.R.rng.uniform(.03, .06)); c_.set_source_rgba(0, 0, 0, wc.R.rng.uniform(.5, .9))
        c_.move_to(*sg[0])
        for pp in sg[1:]: c_.line_to(*pp)
        c_.stroke()
    return wc._arr(s_)


ink = np.zeros((S, S), np.float32)
W = {1: 5.2, 2: 5.2, 3: 5.0, 4: 4.6, 5: 4.4, 6: 4.2, 7: 3.9, 8: 3.8, 9: 3.6}.get(len(pts), 3.3)
if out.endswith('.guide.png'): W *= 1.6
for n, t, p in pts:
    q = M(p)
    t0 = t[:1] if t else ''
    length = np.hypot(*np.diff(q, axis=0).T).sum()
    if t0 == '㇔' or length < 8:
        kind = 'dot'
    else:
        kind = 'h' if any(ch in HOOK for ch in t) else 't'
    ink = np.maximum(ink, callig(q, W, kind))
ink = cv2.GaussianBlur(ink, (0, 0), .5)
if out.endswith('.guide.png'):
    g = cv2.resize((ink > .35).astype(np.uint8) * 255, (192, 192), interpolation=cv2.INTER_AREA)
    g = 255 - (g > 110).astype(np.uint8) * 255
    from PIL import Image
    Image.fromarray(g).convert('1').save(out, optimize=True)
    print(out); sys.exit(0)
halo = cv2.GaussianBlur(cv2.dilate(ink, np.ones((5, 5), np.uint8)), (0, 0), 1.6)
halo = np.clip(halo * 1.6, 0, 1) * .55
# stroke numbers
s_, c_ = wc._surf()
c_.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
c_.set_font_size(3.6)
dots = []
for i, (n, t, p) in enumerate(pts, 1):
    if n in nums:
        nx, ny = nums[n]
    else:
        nx, ny = p[0][0] - 4, p[0][1] - 2
    q = M(np.array([[nx, ny]]))[0]
    q = q + (np.array([50, 50]) - q) * 0  # keep KanjiVG's placement
    label = str(i)
    xb, yb, ew, eh, _, _ = c_.text_extents(label)
    dots.append((q[0], q[1] - 1.4))
    c_.move_to(q[0] - ew / 2 - xb, q[1] - 1.4 - eh / 2 - yb)
    c_.show_text(label)
numm = wc._arr(s_)
s2, c2 = wc._surf()
for x, y in dots:
    c2.arc(x, y, 2.25, 0, 2 * math.pi); c2.fill()
disc = wc._arr(s2)
# compose RGBA: cream halo, sumi ink, vermilion number discs with cream digits
cream = np.array([0xf3, 0xee, 0xe4], np.float32) / 255
sumi = np.array([0x1b, 0x18, 0x15], np.float32) / 255
shu = np.array([0xb5, 0x40, 0x2c], np.float32) / 255
rgb = np.zeros((S, S, 3), np.float32); a = np.zeros((S, S), np.float32)
def over(c, al):
    global rgb, a
    al = np.clip(al, 0, 1)
    rgb = c * al[..., None] + rgb * (1 - al[..., None])
    a = al + a * (1 - al)
over(cream, halo)
over(sumi, ink * .74 * (0.92 + .08 * wc.R.grain))
F = float(os.environ.get('STROKE_OPACITY', '1'))  # opacity of the brushstroke layer (halo + ink); numbers stay solid
rgb *= F; a *= F
over(shu, disc * .95)
over(cream, numm)
pre = np.where(a[..., None] > 1e-3, rgb / np.maximum(a[..., None], 1e-3), 0)
rgba = np.dstack([pre, a])
o = (np.clip(rgba, 0, 1) * 255 + .5).astype(np.uint8)
o = cv2.resize(o, (640, 640), interpolation=cv2.INTER_AREA)
cv2.imwrite(out, cv2.cvtColor(o, cv2.COLOR_RGBA2BGRA), [cv2.IMWRITE_WEBP_QUALITY, 90])
print(out, len(pts), 'strokes')
