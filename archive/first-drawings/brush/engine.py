import cairocffi as cairo, numpy as np, math
from PIL import Image, ImageFilter

S = 400  # cell px


def sm(a, b, x):
    u = np.clip((x - a) / (b - a), 0, 1)
    return u * u * (3 - 2 * u)


def spline(pts, closed=False, res=24):
    P = np.array(pts, float)
    if closed:
        P = np.vstack([P[-1], P, P[0], P[1]])
    else:
        P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, res, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[1] if closed else P[-2])
    return np.array(out)


def resample(L, step=0.25):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(L, axis=0).T))]
    n = max(3, int(d[-1] / step))
    s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, L[:, 0]), np.interp(s, d, L[:, 1])], d[-1]


def wprof(t, st, en, prof):
    if prof == 'leaf':
        return np.maximum(0.05, np.sin(np.pi * np.clip(t, 0, 1)) ** 0.8)
    w = np.ones_like(t)
    if prof == 'na':
        w *= 0.55 + 0.7 * sm(0, 0.8, t)
    if st == 'b':
        w *= 0.8 + 0.4 * sm(0, 0.05, t) - 0.2 * sm(0.05, 0.2, t)
    elif st == 's':
        w *= 0.12 + 0.88 * sm(0, 0.22, t)
    if en == 'h':
        w *= 1 - 0.95 * sm(0.55 if prof != 'na' else 0.8, 1, t)
    elif en == 'f':
        w *= 1 - 0.5 * sm(0.55, 1, t)
    elif en == 't':
        w *= 1 + 0.1 * sm(0.8, 0.96, t)
    w *= 1 - 0.1 * np.sin(np.pi * t)
    return w


class Cell:
    def __init__(self, seed):
        self.surf = {k: cairo.ImageSurface(cairo.FORMAT_A8, S, S) for k in 'kwr'}
        self.ctx = {k: cairo.Context(v) for k, v in self.surf.items()}
        for c in self.ctx.values():
            c.scale(S / 100, S / 100)
        self.rng = np.random.default_rng(seed)

    def arr(self, k):
        s = self.surf[k]
        s.flush()
        st = s.get_stride()
        return np.frombuffer(s.get_data(), np.uint8).reshape(S, st)[:, :S].astype(np.float32) / 255


C = None


def begin(seed):
    global C
    C = Cell(seed)
    return C


def _noise(n, amp=1.0):
    t = np.linspace(0, 1, n)
    r = C.rng
    v = sum(r.uniform(.3, 1) * np.sin(2 * np.pi * (r.uniform(1, 7) * t + r.uniform(0, 1))) for _ in range(3))
    return v / 3 * amp


def _poly(ctx, P):
    ctx.move_to(*P[0])
    for p in P[1:]:
        ctx.line_to(*p)
    ctx.close_path()


def s(pts, w=3, st='b', en='h', dry=0.4, L='k', a=1.0, prof=None):
    """Brush stroke along points."""
    ctx = C.ctx[L]
    Lc, length = resample(spline(pts))
    n = len(Lc)
    t = np.linspace(0, 1, n)
    T = np.gradient(Lc, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9
    N = np.c_[-T[:, 1], T[:, 0]]
    wp = wprof(t, st, en, prof) * w
    left = Lc + N * (wp / 2 * (1 + 0.1 * _noise(n)))[:, None]
    right = Lc - N * (wp / 2 * (1 + 0.1 * _noise(n)))[:, None]
    parts = [left]
    if en in 'tf' and prof != 'leaf':
        r, c = wp[-1] / 2, Lc[-1]
        th = np.linspace(0, np.pi, 12)
        parts.append(c + r * (np.cos(th)[:, None] * N[-1] + np.sin(th)[:, None] * T[-1]))
    parts.append(right[::-1])
    if st in 'bt' and prof != 'leaf':
        r, c = wp[0] / 2, Lc[0]
        th = np.linspace(0, np.pi, 12)
        parts.append(c + r * (np.cos(th)[:, None] * -N[0] + np.sin(th)[:, None] * -T[0]))
    P = np.vstack(parts)
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.set_source_rgba(0, 0, 0, a)
    _poly(ctx, P)
    ctx.fill()
    # kasure: dry-brush streaks
    k = int(dry * 11 * max(0.6, w / 3) ** 0.6 * min(1.5, length / 30 + 0.3))
    if k:
        ctx.set_operator(cairo.OPERATOR_DEST_OUT)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for _ in range(k):
            u = C.rng.choice([-1, 1]) * C.rng.uniform(0.12, 0.47)
            t0 = C.rng.uniform(0.25, 0.92) if C.rng.random() < .8 else C.rng.uniform(0, .3)
            t1 = min(1, t0 + C.rng.uniform(0.08, 0.45))
            i0, i1 = int(t0 * (n - 1)), int(t1 * (n - 1))
            if i1 - i0 < 3:
                continue
            seg = Lc[i0:i1] + N[i0:i1] * (u * wp[i0:i1])[:, None]
            ctx.set_line_width(max(0.18, w * C.rng.uniform(0.025, 0.07)))
            ctx.set_source_rgba(0, 0, 0, C.rng.uniform(0.6, 1))
            ctx.move_to(*seg[0])
            for p in seg[1:]:
                ctx.line_to(*p)
            ctx.stroke()
        ctx.set_operator(cairo.OPERATOR_OVER)


def blob(pts, L='w', a=0.3, jitter=0.4):
    P = spline(pts, closed=True)
    P, _ = resample(P, 0.4)
    if jitter:
        c = P.mean(0)
        d = P - c
        P = c + d * (1 + jitter * 0.02 * _noise(len(P)))[:, None]
    ctx = C.ctx[L]
    ctx.set_operator(cairo.OPERATOR_OVER)
    ctx.set_source_rgba(0, 0, 0, a)
    _poly(ctx, P)
    ctx.fill()


def ell(cx, cy, rx, ry, L='w', a=0.3, rot=0, erase=False):
    ctx = C.ctx[L]
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_DEST_OUT if erase else cairo.OPERATOR_OVER)
    ctx.translate(cx, cy)
    ctx.rotate(math.radians(rot))
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgba(0, 0, 0, a)
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)


def rect(x0, y0, x1, y1, L='w', a=0.3, erase=False):
    ctx = C.ctx[L]
    ctx.set_operator(cairo.OPERATOR_DEST_OUT if erase else cairo.OPERATOR_OVER)
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.set_source_rgba(0, 0, 0, a)
    ctx.fill()
    ctx.set_operator(cairo.OPERATOR_OVER)


def dot(x, y, r=2.5, ang=40, L='k', a=1.0):
    ell(x, y, r * 1.2, r * 0.85, L, a, ang)
    ell(x + r * .35 * math.cos(math.radians(ang)), y + r * .35 * math.sin(math.radians(ang)), r * 0.9, r * 0.75, L, a, ang)


def er(pts, w=1.0, L='k', a=1.0):
    ctx = C.ctx[L]
    P, _ = resample(spline(pts), 0.3)
    ctx.set_operator(cairo.OPERATOR_DEST_OUT)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_width(w)
    ctx.set_source_rgba(0, 0, 0, a)
    ctx.move_to(*P[0])
    for p in P[1:]:
        ctx.line_to(*p)
    ctx.stroke()
    ctx.set_operator(cairo.OPERATOR_OVER)


def arc(cx, cy, rx, ry, a0, sweep, rot=0, n=None):
    n = n or max(4, int(abs(sweep) / 15) + 2)
    th = np.radians(np.linspace(a0, a0 + sweep, n))
    x, y = rx * np.cos(th), ry * np.sin(th)
    r = math.radians(rot)
    return list(zip(cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))


def rect_pts(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


# ---------- post-processing ----------
def lowfreq(n, cells, rng):
    small = Image.fromarray((rng.random((cells, cells)) * 255).astype(np.uint8))
    return np.asarray(small.resize((n, n), Image.BICUBIC), np.float32) / 255


def blur(a, r):
    im = Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))
    return np.asarray(im, np.float32) / 255


def finish():
    rng = C.rng
    k = blur(C.arr('k'), 0.5)
    w = blur(C.arr('w'), 1.3)
    rim = np.clip(w - blur(w, 5), 0, 1)
    noise = 0.78 + 0.4 * lowfreq(S, 9, rng)
    grain = 0.9 + 0.2 * rng.random((S, S), dtype=np.float32)
    w = np.clip(w * noise * grain + rim * 1.2, 0, 1)
    r = blur(C.arr('r'), 0.9)
    rrim = np.clip(r - blur(r, 5), 0, 1)
    r = np.clip(r * (0.86 + 0.2 * lowfreq(S, 7, rng)) * (0.93 + 0.1 * rng.random((S, S), dtype=np.float32)) + rrim * 0.4, 0, 1)
    yy, xx = np.mgrid[0:S, 0:S]
    rr = np.hypot(xx - S / 2, yy - S / 2) / S
    vig = 1 - sm(0.36, 0.52, rr)
    w *= vig
    r *= 1 - sm(0.44, 0.56, rr)
    kw = 1 - (1 - k) * (1 - w)
    return kw, r
