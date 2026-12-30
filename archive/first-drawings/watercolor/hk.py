"""Shared motifs in a Hokusai / ukiyo-e manner."""
from wc import *
import wc


def rng():
    return wc.R.rng


def outlined(m, c='gofun', ec='bero', d=0.95, ed=0.9, ew=0.9, opaque=True):
    fill(m, c, d, 0.35, opaque=opaque)
    e = np.clip(m - blur(m, ew), 0, 1) * 2.2
    apply(ec, e * ed)


def offset(curve, off, step=0.3):
    P, _ = resample(spline(curve), step)
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
    N = np.c_[-T[:, 1], T[:, 0]]
    off = np.full(len(P), float(off)) if np.ndim(off) == 0 else np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(off)), off)
    return P + N * off[:, None]


def band(curve, o0, o1):
    a = offset(curve, o0); b = offset(curve, o1)[::-1]
    P = np.vstack([a, b])[::3]
    return shape([tuple(p) for p in P], smooth=False)


def claws(curve, t0, t1, n, L=(4, 7), rot=70, w=1.8):
    """Hokusai foam fingers hanging from a curve"""
    P, _ = resample(spline(curve), 0.2)
    m = np.zeros((S, S), np.float32)
    for f in np.linspace(t0, t1, n):
        i = int(f * (len(P) - 2))
        p, q = P[i], P[i + 1]
        tg = (q - p) / (np.linalg.norm(q - p) + 1e-9)
        a = math.radians(rot + rng().uniform(-10, 10))
        d = np.array([tg[0] * math.cos(a) - tg[1] * math.sin(a), tg[0] * math.sin(a) + tg[1] * math.cos(a)])
        nr = np.array([-d[1], d[0]])
        Ln = rng().uniform(*L)
        main = [p, p + d * Ln * .5 + nr * Ln * .12, p + d * Ln * .85 + nr * Ln * .45, p + d * Ln * .7 + nr * Ln * .8]
        m = np.maximum(m, stroke([tuple(x) for x in main], w * rng().uniform(.85, 1.15), 'b', 'h', None, 0, .05))
        for k in range(rng().integers(1, 4)):
            b = p + d * Ln * rng().uniform(.25, .5)
            ang = rng().uniform(-.9, -.2)
            dd = d * math.cos(ang) + nr * math.sin(ang)
            n2 = np.array([-dd[1], dd[0]])
            l2 = Ln * rng().uniform(.3, .5)
            m = np.maximum(m, stroke([tuple(b), tuple(b + dd * l2 * .7), tuple(b + dd * l2 + n2 * l2 * .45)], w * .55, 'b', 'h', None, 0, .05))
    return m


def sky(c='ai', d=.6, y0=0, y1=60, c2=None, d2=0):
    r = rect(-5, -5, 105, 105)
    wash(r, c, d, wob=0, mod=gradient(0, y0, 0, y1, 1, 0), var=.15)
    if c2:
        wash(r, c2, d2, wob=0, mod=gradient(0, y1, 0, y0, 1, 0), var=.15)


def mist(y, h, d=.85, x0=-5, x1=105):
    m = blur(rect(x0, y - h / 2, x1, y + h / 2), h * U * .25)
    n = lowfreq(10)
    apply('gofun', np.clip(m * (0.7 + .5 * n), 0, 1) * d, opaque=True)


def hills(pts, c='ai', d=.5, top=None, bot=None, edge=.4, line_d=0):
    P = list(pts) + [(105, 105), (-5, 105)]
    m = shape(P, smooth=True)
    mod = gradient(0, top, 0, bot, 1, .35) if top is not None else None
    wash(m, c, d, mod=mod, edge=edge, wob=.4)
    if line_d:
        line(pts, .35, 'sumi', line_d, 's', 'h', dry=.4)
    return m


def needles(cx, cy, rx, ry, c='fukamidori', d=.9, n=None, tilt=0):
    """flat ukiyo-e pine foliage pad with needle tufts"""
    pad = shape(arc(cx, cy, rx, ry, 0, 360, n=16), jit=5)
    wash(pad, c, d * .75, wob=.6, edge=.6, var=.3)
    paths = []
    n = n or int(rx * 3)
    for k in range(n):
        x = cx + rng().uniform(-rx * .9, rx * .9)
        y = cy + rng().uniform(-ry * .6, ry * .5)
        for j in range(5):
            a = math.radians(-90 + (j - 2) * 28 + tilt + rng().uniform(-8, 8))
            L = rng().uniform(.9, 1.6)
            paths.append([(x, y + .6), (x + L * math.cos(a), y + .6 + L * math.sin(a))])
    apply('sumi', lines(paths, .16) * .55 * blur(pad, 1.5))
    line(arc(cx, cy + ry * .3, rx, ry * .7, 200, 140), .35, 'sumi', .45, 's', 'h', dry=.3)


def pine(trunk, pads, w=2.4, c='fukamidori', bark='kogecha'):
    P = spline(trunk)
    for cx, cy, rx, ry in pads:
        i = int(np.argmin(np.hypot(P[:, 0] - cx, P[:, 1] - cy) + np.abs(P[:, 1] - cy) * .3))
        b = P[i]
        line([tuple(b), ((b[0] + cx) / 2, (b[1] + cy) / 2 + ry * .5), (cx, cy + ry * .3)], w * .45, bark, .9, 'b', 'h', dry=.3)
    tm = stroke(trunk, w, 'b', 'h', None, .45, .25)
    wash(tm, bark, .85, wob=.2, edge=.5)
    line(trunk, w * .25, 'sumi', .6, 'b', 'h', dry=.6)
    for cx, cy, rx, ry in pads:
        needles(cx, cy, rx, ry, c=c)
        needles(cx + rx * .25, cy - ry * .55, rx * .6, ry * .6, c=c, d=.7)


def rain(angle=100, spacing=1.6, w=.14, d=.5, region=None, c='sumi'):
    paths = []
    a = math.radians(angle)
    for _ in range(int(2600 / spacing)):
        x, y = rng().uniform(-10, 110), rng().uniform(-10, 110)
        L = rng().uniform(5, 14)
        paths.append([(x, y), (x + L * math.cos(a), y + L * math.sin(a))])
    m = lines(paths, w)
    if region is not None:
        m = m * region
    apply(c, m * d)


def snowfall(n=260, rmin=.25, rmax=.8, region=None, y0=0, y1=100):
    s_, c_ = wc._surf()
    for _ in range(n):
        c_.arc(rng().uniform(0, 100), rng().uniform(y0, y1), rng().uniform(rmin, rmax), 0, 2 * math.pi); c_.fill()
    m = wc._arr(s_)
    if region is not None:
        m *= region
    fill(m, 'gofun', .95, .3, opaque=True)


def rock(pts, c='ai', d=.7, cun=10, moss=0, lit=(0, -1)):
    m = shape(pts, jit=2)
    bx = [p[0] for p in pts]; by = [p[1] for p in pts]
    x0, x1, y0, y1 = min(bx), max(bx), min(by), max(by)
    wash(m, c, d, wob=.5, edge=.7, var=.4, mod=gradient(x0, y0, x1, y1, .55, 1.15))
    for _ in range(cun):
        x = rng().uniform(x0 + 2, x1 - 2); y = rng().uniform(y0 + 2, y1 - 1)
        if m[min(int(y * U), S - 1), min(int(x * U), S - 1)] < .5:
            continue
        L = rng().uniform(2, 6)
        line([(x, y), (x - L * .2, y + L * .5), (x - L * .1, y + L)], .45, 'sumi', .6, 'b', 'h', dry=.7)
    line(pts + [pts[0]], .55, 'sumi', .75, 's', 'h', dry=.35)
    if moss:
        dots([(rng().uniform(x0, x1), rng().uniform(y0, y0 + (y1 - y0) * .4), rng().uniform(.3, .6)) for _ in range(moss)], c='midori', d=.9)
    return m


def figure(x, y, h=10, c='ai', hat=True, lean=0, legs='walk', facing=1, load=None, c2='cha', obi='shu'):
    """small ukiyo-e figure; (x,y) = feet"""
    k = h / 10
    hx, sx, wx = x + lean * k * 1.6, x + lean * k * 1.1, x + lean * k * .6
    if legs == 'walk':
        L1 = [(wx - .4 * k * facing, y - 3.2 * k), (x - 1.9 * k * facing, y)]
        L2 = [(wx + .4 * k * facing, y - 3.2 * k), (x + 1.4 * k * facing, y - 1.6 * k), (x + 1.8 * k * facing, y - .1 * k)]
    else:
        L1 = [(wx - .5 * k, y - 3.2 * k), (x - .7 * k, y)]
        L2 = [(wx + .5 * k, y - 3.2 * k), (x + .7 * k, y)]
    for L_ in (L1, L2):
        line(L_, .5 * k, 'sumi', .9, 'b', 't', dry=0)
        line([L_[-1], (L_[-1][0] + .7 * k * facing, L_[-1][1])], .35 * k, 'sumi', .9, 'b', 't', dry=0)
    body = [(sx - 1.4 * k, y - 7.8 * k), (sx + 1.4 * k, y - 7.8 * k), (sx + 2.4 * k, y - 5.4 * k), (wx + 1.4 * k, y - 5.2 * k), (x + 1.9 * k + lean * .3 * k, y - 2.9 * k),
            (x - 1.9 * k + lean * .3 * k, y - 2.9 * k), (wx - 1.4 * k, y - 5.2 * k), (sx - 2.4 * k, y - 5.4 * k)]
    bm = shape(body, smooth=False)
    wash(blur(bm, .3), c, .9, wob=.1, edge=.4)
    fill(shape([(wx - 1.45 * k, y - 5.7 * k), (wx + 1.45 * k, y - 5.7 * k), (wx + 1.5 * k, y - 4.9 * k), (wx - 1.5 * k, y - 4.9 * k)], smooth=False), obi, .85)
    line(body + [body[0]], .22 * k, 'sumi', .75, 's', 't', dry=0, wob=0)
    line([(sx - .7 * k, y - 7.8 * k), (sx + .1 * k, y - 6.6 * k), (sx + .8 * k, y - 7.8 * k)], .2 * k, 'gofun', .8, 't', 't', dry=0)
    hm = ell(hx, y - 8.75 * k, .95 * k, 1.05 * k)
    fill(hm, (.96, .86, .76), .95, .3, opaque=True)
    apply('sumi', np.clip(hm - blur(hm, .5), 0, 1) * 1.2)
    if hat:
        hp = [(hx - 3.4 * k, y - 8.7 * k), (hx - 1 * k, y - 10.2 * k), (hx, y - 10.8 * k), (hx + 1 * k, y - 10.2 * k), (hx + 3.4 * k, y - 8.7 * k), (hx, y - 8.9 * k)]
        wash(shape(hp), 'ki', .85, wob=.1, edge=.5)
        line(hp[:5], .25 * k, 'sumi', .85, 'b', 'h', dry=0)
    else:
        fill(shape(arc(hx - .1 * k * facing, y - 9.1 * k, 1 * k, .8 * k, 180, 200)), 'sumi', .9)
        fill(ell(hx - .2 * k * facing, y - 10 * k, .45 * k, .3 * k), 'sumi', .9)
    if load == 'pole':
        line([(sx - 4.2 * k, y - 7.6 * k), (sx + 4.2 * k, y - 8.2 * k)], .28 * k, 'kogecha', .9, 't', 't', dry=0)
        for e in (-1, 1):
            fill(ell(sx + e * 4 * k, y - 6.4 * k, 1 * k, 1.1 * k), c2, .85)
    if load == 'staff':
        line([(sx + 2 * k * facing, y - 7.4 * k), (x + 3 * k * facing, y + .2 * k)], .22 * k, 'kogecha', .9, 't', 't', dry=0)
    if load == 'umbrella':
        up = [(hx - 4.4 * k, y - 9.3 * k), (hx - 2 * k, y - 11.2 * k), (hx, y - 12 * k), (hx + 2 * k, y - 11.2 * k), (hx + 4.4 * k, y - 9.3 * k), (hx, y - 9.8 * k)]
        wash(shape(up), c2, .9, wob=.1, edge=.5)
        line(up[:5], .25 * k, 'sumi', .85, 'b', 'h', dry=0)
        for e in (-2.6, -1, 1, 2.6):
            line([(hx, y - 11.8 * k), (hx + e * 1.6 * k, y - 9.5 * k)], .1 * k, 'sumi', .6, 't', 't', dry=0, wob=0)
        line([(hx, y - 9.8 * k), (sx + .6 * k, y - 6.8 * k)], .2 * k, 'kogecha', .9, 't', 't', dry=0)


def grass(x0, x1, y, n=40, h=(2, 5), c='midori', d=.8, w=.35):
    for _ in range(n):
        x = rng().uniform(x0, x1)
        L = rng().uniform(*h)
        a = math.radians(-90 + rng().uniform(-30, 30))
        line([(x, y), (x + L * .5 * math.cos(a), y + L * .5 * math.sin(a)), (x + L * math.cos(a) + rng().uniform(-1, 1), y + L * math.sin(a))], w, c, d, 'b', 'h', dry=0)


def water_lines(y0, y1, c='bero', d=.5, step=3, w=.35, amp=.6, x0=-2, x1=102, region=None):
    for y in np.arange(y0, y1, step):
        pts = [(x, y + amp * math.sin(x / 3 + rng().uniform(0, 6))) for x in np.arange(x0, x1, 4)]
        m = stroke(pts, w, 's', 'h', None, .5, .2)
        if region is not None:
            m *= region
        apply(c, blur(m, .4) * d)


def tiles(x0, x1, y0, y1, c='ai', d=.8, step=2.2, curve=0):
    """roof tiles: vertical rows"""
    for x in np.arange(x0 + step / 2, x1, step):
        line([(x, y0 + curve * ((x - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2), (x, y1)], .35, c, d, 't', 't', dry=.2)


def seal(x, y, s=4):
    m = rect(x, y, x + s, y + s)
    wash(m, 'shu', .9, wob=.1, edge=.3, gran=.4)
    for p in ([(x + s * .25, y + s * .3), (x + s * .75, y + s * .3)], [(x + s * .5, y + s * .2), (x + s * .5, y + s * .8)], [(x + s * .25, y + s * .7), (x + s * .75, y + s * .7)]):
        apply('gofun', blur(stroke(p, s * .1, 't', 't', 'even', 0, .05), .3) * .9, opaque=True)
