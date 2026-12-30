"""Watercolour / ukiyo-e painting engine. Coordinates are 0..100."""
import cairocffi as cairo, numpy as np, math, cv2

S = 600
U = S / 100.0

def hexc(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255

PAL = {k: hexc(v) for k, v in dict(
    sumi='#1b1815', usu='#6b655d', bero='#1f4470', ai='#3a5f8c', sora='#a9c1d6', mizu='#7fa3c2',
    shu='#c2432a', aka='#a8322a', beni='#d98a7c', momo='#efb9b0', sakura='#f2cfc8',
    ki='#dcab45', kin='#c99a3a', cha='#8b6441', kogecha='#5a3f2b', tsuchi='#a07a52',
    moe='#86a05a', midori='#4f7350', fukamidori='#2f4a38', matcha='#a8b17a',
    fuji='#8a7aa8', gofun='#fbf8f0', hai='#9a948a', sumire='#5b4f8a').items()}
PAPER = hexc('#f3eee4')

R = None  # current painting


class Painting:
    def __init__(self, seed):
        self.rng = np.random.default_rng(seed)
        self.img = np.ones((S, S, 3), np.float32) * PAPER
        g = cv2.GaussianBlur(self.rng.random((S, S)).astype(np.float32), (0, 0), 1.4)
        g2 = cv2.GaussianBlur(self.rng.random((S, S)).astype(np.float32), (0, 0), 4)
        g = (g - g.mean()) / g.std() * .6 + (g2 - g2.mean()) / g2.std() * .4
        self.grain = np.clip(0.5 + g * 0.22, 0, 1)
        yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
        self.xx, self.yy = xx / U, yy / U


def begin(seed):
    global R
    R = Painting(seed)
    return R


# ---------------- geometry ----------------
def spline(pts, closed=False, res=20):
    P = np.array(pts, float)
    if len(P) < 3 and not closed:
        t = np.linspace(0, 1, res)[:, None]
        return P[0] * (1 - t) + P[-1] * t
    P = np.vstack([P[-1], P, P[0], P[1]]) if closed else np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, res, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[1] if closed else P[-2])
    return np.array(out)


def resample(L, step=0.2):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]
    n = max(3, int(d[-1] / step))
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, L[:, 0]), np.interp(s, d, L[:, 1])], d[-1]


def arc(cx, cy, rx, ry, a0, sweep, rot=0, n=None):
    n = n or max(4, int(abs(sweep) / 10) + 2)
    th = np.radians(np.linspace(a0, a0 + sweep, n))
    x, y = rx * np.cos(th), ry * np.sin(th)
    r = math.radians(rot)
    return [tuple(p) for p in zip(cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r))]


def sm(a, b, x):
    u = np.clip((x - a) / (b - a + 1e-9), 0, 1)
    return u * u * (3 - 2 * u)


def noise1(n, amp=1.0, oct=3, fmax=7):
    t = np.linspace(0, 1, n)
    r = R.rng
    v = sum(r.uniform(.3, 1) * np.sin(2 * np.pi * (r.uniform(1, fmax) * t + r.uniform(0, 1))) for _ in range(oct))
    return v / oct * amp


# ---------------- masks ----------------
def _surf():
    s = cairo.ImageSurface(cairo.FORMAT_A8, S, S)
    c = cairo.Context(s)
    c.scale(U, U)
    return s, c


def _arr(s):
    s.flush()
    return np.frombuffer(s.get_data(), np.uint8).reshape(S, s.get_stride())[:, :S].astype(np.float32) / 255


def _fillpoly(c, P):
    c.move_to(*P[0])
    for p in P[1:]:
        c.line_to(*p)
    c.close_path()
    c.fill()


def shape(pts, smooth=True, jit=0.0):
    s, c = _surf()
    P = spline(pts, closed=True) if smooth else np.array(pts, float)
    if jit:
        P, _ = resample(np.vstack([P, P[:1]]), 0.4)
        ctr = P.mean(0)
        P = ctr + (P - ctr) * (1 + jit * 0.02 * noise1(len(P)))[:, None]
    _fillpoly(c, P)
    return _arr(s)


def ell(cx, cy, rx, ry, rot=0):
    s, c = _surf()
    c.save(); c.translate(cx, cy); c.rotate(math.radians(rot)); c.scale(rx, ry)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    return _arr(s)


def rect(x0, y0, x1, y1):
    s, c = _surf()
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.fill()
    return _arr(s)


def wprof(t, st, en, prof):
    if prof == 'leaf':
        return np.maximum(0.04, np.sin(np.pi * np.clip(t, 0, 1)) ** 0.75)
    if prof == 'even':
        return np.ones_like(t)
    w = np.ones_like(t)
    if prof == 'na':
        w *= 0.5 + 0.75 * sm(0, 0.8, t)
    if st == 'b':
        w *= 0.82 + 0.35 * sm(0, 0.05, t) - 0.17 * sm(0.05, 0.2, t)
    elif st == 's':
        w *= 0.1 + 0.9 * sm(0, 0.25, t)
    if en == 'h':
        w *= 1 - 0.96 * sm(0.5 if prof != 'na' else 0.8, 1, t)
    elif en == 'f':
        w *= 1 - 0.5 * sm(0.55, 1, t)
    w *= 1 - 0.12 * np.sin(np.pi * t)
    return w


def stroke(pts, w=1.0, st='b', en='h', prof=None, dry=0.0, wob=0.08):
    """mask of a brush stroke"""
    s, c = _surf()
    Lc, length = resample(spline(pts), 0.15)
    n = len(Lc)
    t = np.linspace(0, 1, n)
    T = np.gradient(Lc, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
    N = np.c_[-T[:, 1], T[:, 0]]
    wp = wprof(t, st, en, prof) * w
    left = Lc + N * (wp / 2 * (1 + wob * noise1(n)))[:, None]
    right = Lc - N * (wp / 2 * (1 + wob * noise1(n)))[:, None]
    parts = [left]
    if en in 'tf' and prof not in ('leaf',):
        th = np.linspace(0, np.pi, 10)
        parts.append(Lc[-1] + wp[-1] / 2 * (np.cos(th)[:, None] * N[-1] + np.sin(th)[:, None] * T[-1]))
    parts.append(right[::-1])
    if st in 'bt' and prof not in ('leaf',):
        th = np.linspace(0, np.pi, 10)
        parts.append(Lc[0] + wp[0] / 2 * (np.cos(th)[:, None] * -N[0] + np.sin(th)[:, None] * -T[0]))
    _fillpoly(c, np.vstack(parts))
    k = int(dry * 14 * max(0.5, w) ** 0.5 * min(1.6, length / 25 + 0.3))
    if k:
        c.set_operator(cairo.OPERATOR_DEST_OUT)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for _ in range(k):
            u = R.rng.choice([-1, 1]) * R.rng.uniform(0.1, 0.48)
            t0 = R.rng.uniform(0.25, 0.92) if R.rng.random() < .8 else R.rng.uniform(0, .3)
            t1 = min(1, t0 + R.rng.uniform(0.08, 0.45))
            i0, i1 = int(t0 * (n - 1)), int(t1 * (n - 1))
            if i1 - i0 < 3:
                continue
            seg = Lc[i0:i1] + N[i0:i1] * (u * wp[i0:i1])[:, None]
            c.set_line_width(max(0.08, w * R.rng.uniform(0.03, 0.08)))
            c.set_source_rgba(0, 0, 0, R.rng.uniform(.6, 1))
            c.move_to(*seg[0])
            for p in seg[1:]:
                c.line_to(*p)
            c.stroke()
    return _arr(s)


def lines(paths, w=0.3, cap=True):
    """mask of thin constant-width polylines"""
    s, c = _surf()
    c.set_line_width(w)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for p in paths:
        P = spline(p) if len(p) > 2 else np.array(p, float)
        c.move_to(*P[0])
        for q in P[1:]:
            c.line_to(*q)
        c.stroke()
    return _arr(s)


def hatch(angle, spacing, w=0.25, jitter=0.3, x0=-20, x1=120):
    a = math.radians(angle)
    d = np.array([math.cos(a), math.sin(a)])
    nrm = np.array([-d[1], d[0]])
    paths = []
    for k in np.arange(-100, 200, spacing):
        o = nrm * (k + R.rng.uniform(-jitter, jitter)) + np.array([50, 50]) - nrm * 50
        p0 = o - d * 150
        p1 = o + d * 150
        paths.append([tuple(p0), tuple(p1)])
    return lines(paths, w)


# ---------------- painting ops ----------------
def blur(a, r):
    if r <= 0:
        return a
    return cv2.GaussianBlur(a, (0, 0), r)


def lowfreq(cells):
    small = R.rng.random((cells, cells)).astype(np.float32)
    return cv2.resize(small, (S, S), interpolation=cv2.INTER_CUBIC).clip(0, 1)


def col(c):
    return PAL[c] if isinstance(c, str) else np.asarray(c, np.float32)


def apply(c, D, opaque=False):
    c = col(c)[None, None, :]
    D = np.clip(D, 0, 1)[..., None]
    if opaque:
        R.img = R.img * (1 - D) + c * D
    else:
        R.img = R.img * (1 - D * (1 - c))


def gradient(x0, y0, x1, y1, a0, a1):
    dx, dy = x1 - x0, y1 - y0
    t = ((R.xx - x0) * dx + (R.yy - y0) * dy) / (dx * dx + dy * dy + 1e-9)
    t = np.clip(t, 0, 1)
    t = t * t * (3 - 2 * t)
    return a0 + (a1 - a0) * t


def radial(cx, cy, r, a0, a1):
    t = np.clip(np.hypot(R.xx - cx, R.yy - cy) / r, 0, 1)
    return a0 + (a1 - a0) * t * t * (3 - 2 * t)


def wash(m, c, d=0.5, wet=1.2, edge=0.45, var=0.3, gran=0.25, wob=1.0, mod=None, opaque=False, bloom=0):
    if wob:
        b = blur(m, 2.2 * wob)
        n = lowfreq(16)
        m = sm(0.32, 0.68, b + 0.2 * wob * (n - 0.5))
    m = blur(m, wet)
    e = np.clip(m - blur(m, 6), 0, 1)
    D = m * (1 - var + 2 * var * lowfreq(8)) + edge * e * 1.8
    if bloom:
        for _ in range(bloom):
            cx, cy = R.rng.uniform(10, 90, 2)
            r = R.rng.uniform(5, 12)
            bm = blur(ell(cx, cy, r, r * R.rng.uniform(.7, 1.2), R.rng.uniform(0, 180)), 3)
            ring = np.clip(bm - blur(bm, 3), 0, 1)
            D = D * (1 - 0.45 * bm) + ring * m * 0.8
    if gran:
        D *= (1 - gran / 2 + gran * R.grain)
    if mod is not None:
        D *= mod
    apply(c, D * d, opaque)


def line(pts, w=0.6, c='sumi', d=0.92, st='b', en='h', prof=None, dry=0.1, bleed=0.5, wob=0.08):
    m = stroke(pts, w, st, en, prof, dry, wob)
    m = blur(m, bleed)
    apply(c, m * d * (0.9 + 0.1 * R.grain))


def fill(m, c, d=0.9, bleed=0.5, opaque=False):
    apply(c, blur(m, bleed) * d * (0.92 + 0.08 * R.grain), opaque)


def dots(pts, r=0.5, c='sumi', d=0.9):
    s, cx = _surf()
    for x, y, *rr in pts:
        cx.arc(x, y, rr[0] if rr else r, 0, 2 * math.pi)
        cx.fill()
    fill(_arr(s), c, d, 0.4)


def finish(path, vignette='soft', thumb=None):
    img = np.clip(R.img, 0, 1)
    # paper fibre texture
    fib = blur(R.rng.random((S, S)).astype(np.float32), 0.6)
    img = img * (0.985 + 0.03 * fib[..., None])
    xx, yy = R.xx, R.yy
    if vignette == 'none':
        a = np.ones((S, S), np.float32)
    else:
        n = blur(R.rng.random((S, S)).astype(np.float32), 18)
        n = (n - n.mean()) / (n.std() + 1e-6)
        dist = np.minimum.reduce([xx, 100 - xx, yy, 100 - yy])
        a = sm(0.2, 3.4, dist + 0.7 * n)
    rgba = np.dstack([img, a])
    out = (rgba * 255 + 0.5).clip(0, 255).astype(np.uint8)
    bgra = cv2.cvtColor(out, cv2.COLOR_RGBA2BGRA)
    cv2.imwrite(path, bgra, [cv2.IMWRITE_WEBP_QUALITY, 82])
    if thumb:
        t = cv2.resize(bgra, (200, 200), interpolation=cv2.INTER_AREA)
        cv2.imwrite(thumb, t, [cv2.IMWRITE_WEBP_QUALITY, 78])
    return out
