from hk import *
import wc


def wave():  # 水
    sky_ = rect(-5, -5, 105, 105)
    wash(sky_, 'ki', .22, wob=0, mod=gradient(0, 30, 0, 100, 1, .5))
    wash(sky_, 'usu', .5, wob=0, mod=gradient(0, 0, 0, 28, 1, 0), var=.2)
    fj = shape([(52, 84), (60, 78), (64.5, 74.2), (67, 73.5), (69.5, 74.4), (75, 79), (84, 84)])
    wash(fj, 'bero', .6, mod=gradient(0, 74, 0, 84, .55, 1), wob=.3)
    snow = shape([(62.6, 76.2), (64.5, 74.2), (67, 73.5), (69.5, 74.4), (71.5, 76.3), (70, 77.4), (69, 76), (67.8, 78), (66.6, 76.2), (65.2, 77.6), (64, 76.4)], smooth=False)
    outlined(blur(snow, .3), ec='bero', ed=.45)
    line([(52, 84), (60, 78), (64.5, 74.2), (67, 73.5), (69.5, 74.4), (75, 79), (84, 84)], .3, 'bero', .7, 's', 'h', dry=0)
    sw = shape([(36, 102), (44, 90), (54, 85), (66, 86.5), (78, 84), (90, 86), (102, 84), (102, 102)])
    wash(sw, 'ai', .55, mod=gradient(0, 84, 0, 100, .6, 1))
    crest = [(-2, 60), (3, 44), (11, 30), (22, 19), (36, 11.5), (50, 9.5), (62, 12.5), (71, 19.5), (75.5, 28), (74, 35)]
    lip = [(74, 35), (69.5, 38.5), (64, 36.5), (59, 39.5), (54, 46), (50, 56), (48, 68), (50, 80), (56, 92), (60, 102)]
    body = shape(crest + lip[1:] + [(-2, 102)], smooth=True)
    wash(body, 'bero', .88, mod=gradient(8, 14, 52, 60, .75, 1.15), edge=.25, wob=.4, var=.15)
    wash(body, 'sumi', .22, wob=0, mod=gradient(40, 40, 56, 56, 0, 1) * gradient(0, 30, 0, 60, 0, 1))
    for k, off in enumerate([3.5, 6.5, 9.8, 13.5, 17.5, 22, 27, 32.5, 38.5, 45]):
        Q = offset(crest[:-2], [off * .25, off, off, off * .7], .3)[::5]
        m = stroke([tuple(q) for q in Q], .9 if k % 2 == 0 else .5, 's', 'h', None, .35, .25) * body
        fill(m, 'sora' if k % 2 == 0 else 'mizu', .75 - k * .045, .3, opaque=True)
    foam = band(crest, 1.2, [-.8, -2.2, -3.6, -4.4, -4.8])
    foam = np.maximum(foam, band(lip[:6], -.8, [2.4, 1.8, 1.3, .8, .3, 0]))
    c1 = claws(crest, .5, 1.0, 20, (6, 11), -40, 2.4)
    c2 = claws(lip[:6], .0, .95, 13, (7, 13), -62, 2.4)
    c3 = claws(crest, .12, .5, 14, (3, 5.5), -55, 1.7)
    outlined(np.maximum.reduce([foam, c1, c2, c3]), ec='bero', ed=.95, ew=.6)
    s_, c_ = wc._surf()
    for _ in range(190):
        x = rng().uniform(44, 98); y = rng().uniform(2, 52)
        if ((x - 74) / 26) ** 2 + ((y - 22) / 22) ** 2 < 1 and body[min(int(y * U), S - 1), min(int(x * U), S - 1)] < .3:
            c_.arc(x, y, rng().uniform(.25, .85), 0, 2 * math.pi); c_.fill()
    outlined(wc._arr(s_), ec='bero', ed=.55, ew=.45)
    hull = shape([(6, 88.5), (20, 82.5), (36, 77), (44, 74.5), (48, 71.5), (46.5, 75.5), (34, 79.8), (18, 85.8), (7, 90.5)])
    fill(hull, (.86, .76, .55), .95, .3, opaque=True)
    wash(hull, 'cha', .3, wob=.1, mod=gradient(0, 76, 0, 90, 0, 1))
    line([(6, 88.5), (20, 82.5), (36, 77), (44, 74.5), (48, 71.5)], .45, 'sumi', .85, 's', 'h', dry=0)
    line([(7, 90.5), (18, 85.8), (34, 79.8), (46.5, 75.5)], .35, 'sumi', .7, 's', 'h', dry=0)
    for i in range(8):
        x, y = 11 + i * 4.1, 85.4 - i * 1.6
        fill(ell(x, y - .4, 1, .7), 'ai', .95, .3)
        line([(x - .8, y), (x + 1.2, y + 1.6)], .3, 'sumi', .8, 't', 't', dry=0)
    fg = shape([(50, 102), (56, 92), (64, 86.5), (74, 84.2), (84, 85.5), (93, 89.5), (102, 93), (102, 102)])
    wash(fg, 'bero', .85, mod=gradient(0, 84, 0, 100, .85, 1.1))
    fcr = [(55, 93), (63, 87.2), (73, 84.4), (83, 85.4), (92, 89.2), (100, 92.6)]
    for off in [2.5, 5, 8]:
        Q = offset(fcr, off)[::5]
        fill(stroke([tuple(q) for q in Q], .5, 's', 'h', None, .3, .2) * fg, 'sora', .6, .3, opaque=True)
    outlined(np.maximum(band(fcr, .8, -1.4), claws(fcr, .2, .95, 12, (2.5, 5), -45, 1.4)), ec='bero', ew=.5)


def red_fuji():  # 山
    sky = rect(0, 0, 100, 100)
    wash(sky, 'bero', .9, wob=0, mod=gradient(0, 0, 0, 64, 1, 0), var=.18)
    s_, c_ = wc._surf()
    for row in range(8):
        y0 = 6 + row * 5
        for k in range(10):
            x = -4 + k * 11 + row * 3.7 + wc.R.rng.uniform(-2, 2)
            y = y0 + (x - 50) * .14 + wc.R.rng.uniform(-.8, .8)
            if wc.R.rng.random() < .3 or y > 50 or y < 2:
                continue
            w = wc.R.rng.uniform(4, 7)
            for j in range(wc.R.rng.integers(3, 6)):
                ox = wc.R.rng.uniform(-w / 2, w / 2)
                c_.save(); c_.translate(x + ox, y + wc.R.rng.uniform(-.5, .3) - (w / 2 - abs(ox)) * .15)
                c_.scale(wc.R.rng.uniform(1.2, 2.2), wc.R.rng.uniform(.7, 1.2)); c_.arc(0, 0, 1, 0, 2 * math.pi); c_.restore(); c_.fill()
    cl = wc._arr(s_)
    cl = sm(.3, .7, blur(cl, .8) + .25 * (lowfreq(40) - .5))
    apply('ai', blur(cl, 1.2) * .35, )
    apply('gofun', blur(cl, .6) * gradient(0, 5, 0, 52, .95, .5) * (0.85 + .15 * wc.R.grain), opaque=True)
    apply('ai', np.clip(np.roll(cl, -3, 0) - cl, 0, 1) * .25)
    mt = [(-2, 87), (10, 75), (22, 62), (33, 48), (42, 35.5), (48.5, 27), (52, 23), (57, 22.3), (61, 23.5), (65, 28.5), (72, 39.5), (82, 53), (93, 66), (102, 75)]
    mtn = blur(shape(mt + [(102, 102), (-2, 102)], smooth=False), .4)
    wash(mtn, 'aka', .9, wob=.15, mod=gradient(0, 24, 0, 76, 1.05, .5), edge=.2, var=.2)
    wash(mtn, 'ki', .55, wob=.15, mod=gradient(0, 44, 0, 86, 0, 1), edge=0)
    wash(mtn, 'kogecha', .45, wob=0, mod=gradient(0, 22, 0, 40, 1, 0), edge=0)
    for x0, x1 in [(50, 38), (52.5, 46), (55, 55), (57.5, 62), (60, 71), (47.5, 28), (62, 80)]:
        line([(x0, 27), ((x0 + x1) / 2 + wc.R.rng.uniform(-1.5, 1.5), 44), (x1, 64)], .32, 'kogecha', .4, 's', 'h', dry=.4)
    snow = shape([(44.5, 31.5), (48.5, 26.5), (52, 23.2), (57, 22.6), (61, 23.8), (65, 28.5), (67.5, 32.2), (66, 31.2), (65.3, 37), (63, 31.2), (62, 42), (59.8, 31.6), (58.3, 39.5), (56.8, 31), (55.2, 37.5), (53.8, 30.6), (52.2, 40), (50.8, 30.8), (48.8, 36.5), (47.8, 32), (45.8, 34.2)], smooth=False)
    outlined(blur(snow, .35), ec='ai', ed=.45, ew=.5)
    line(mt, .4, 'kogecha', .55, 's', 'h', dry=.2)
    # forest band
    s_, c_ = wc._surf()
    for i in range(1300):
        x = wc.R.rng.uniform(-2, 102)
        top = 80 + 5 * math.sin(x / 8) + 2 * math.sin(x / 3.1)
        y = top + abs(wc.R.rng.normal(0, 7))
        if wc.R.rng.random() < .15:
            y = top - wc.R.rng.uniform(0, 3)
        c_.save(); c_.translate(x, y); c_.scale(wc.R.rng.uniform(.35, .7), wc.R.rng.uniform(.7, 1.3)); c_.arc(0, 0, 1, 0, 2 * math.pi); c_.restore(); c_.fill()
    fo = wc._arr(s_)
    wash(fo, 'fukamidori', .85, wob=0, wet=.5, edge=.3, var=.35)
    wash(fo, 'bero', .35, wob=0, wet=.5, mod=gradient(0, 84, 0, 100, 0, 1))
    wash(rect(0, 88, 100, 100), 'fukamidori', .5, wob=1, mod=gradient(0, 86, 0, 96, 0, 1))


def cat():  # 犭
    wash(ell(58, 90.5, 30, 3.6), 'usu', .22, wob=.6)
    body = shape([(35, 38), (32, 50), (32, 64), (34, 78), (36, 89), (70, 89), (77, 82), (78, 68), (74, 54), (66, 43), (56, 37)])
    head = shape([(30.5, 31), (33, 22), (38, 17.5), (44, 16.5), (50, 17.5), (56, 22), (58.5, 31), (56.5, 37), (50, 41), (44, 42), (38, 41), (32.5, 37)])
    earL = shape([(33.5, 24), (31.5, 8.5), (42, 17.5)], smooth=False)
    earR = shape([(48.5, 17), (57.5, 7.5), (57.5, 23)], smooth=False)
    cat = np.maximum.reduce([body, head, earL, earR])
    wash(cat, 'ai', .14, wob=.3, edge=.5, mod=gradient(40, 0, 78, 0, .3, 1.2))
    wash(head, 'ai', .1, wob=.3, mod=gradient(0, 30, 0, 42, 0, 1))
    tail = stroke([(74, 86), (70, 90.2), (60, 91.6), (50, 91.4), (43, 89.8)], 4.2, 't', 'f', 'even', 0, .05)
    wash(tail, 'ai', .12, wob=.2)
    wash(tail * gradient(54, 0, 44, 0, 0, 1), 'sumi', .85, wob=.3)
    p1 = shape([(56, 40), (66, 44), (74, 54), (77, 66), (70, 64), (62, 58), (56, 50)]) * body
    p2 = shape([(36, 17), (46, 15), (52, 18), (50, 23), (44, 22), (38, 24)]) * head
    p3 = shape([(63, 66), (72, 66), (77, 74), (76, 84), (68, 84), (64, 76)]) * body
    for pm, c, dd in [(np.maximum(p1, p2), 'ki', .8), (p3, 'sumi', .85)]:
        wash(pm, c, dd, wob=.8, edge=.45, gran=.3)
        e = np.clip(blur(pm, 1.5) - blur(pm, 4), 0, 1)
        furs = []
        for _ in range(240):
            x, y = wc.R.rng.uniform(30, 80), wc.R.rng.uniform(12, 90)
            if e[min(int(y * U), S - 1), min(int(x * U), S - 1)] < .08:
                continue
            a = math.radians(95 + wc.R.rng.uniform(-25, 25))
            Ln = wc.R.rng.uniform(1, 2.2)
            furs.append([(x, y), (x + Ln * math.cos(a), y + Ln * math.sin(a))])
        apply(c, lines(furs, .3) * cat * dd * .8)
    wash(np.maximum(p1, p2), 'cha', .35, wob=.4, edge=.3)
    wash(earR, 'sumi', .85, wob=.1)
    wash(shape([(48.5, 17), (52, 14), (56, 22), (51, 21)]), 'sumi', .6, wob=.3)
    furs = []
    for _ in range(260):
        x, y = wc.R.rng.uniform(32, 78), wc.R.rng.uniform(16, 88)
        if cat[min(int(y * U), S - 1), min(int(x * U), S - 1)] < .5:
            continue
        a = math.radians(100 + (x - 55) * .8 + wc.R.rng.uniform(-15, 15)) if y > 40 else math.radians(wc.R.rng.uniform(60, 120))
        Ln = wc.R.rng.uniform(1.2, 2.6)
        furs.append([(x, y), (x + Ln * math.cos(a), y + Ln * math.sin(a))])
    apply('usu', lines(furs, .18) * cat * .4)
    wash(shape([(34.5, 21.5), (33.2, 12), (39.5, 17.5)]), 'momo', .7, wob=.2)
    wash(shape([(51, 17.5), (56.3, 11), (56.2, 20.5)]), 'momo', .4, wob=.2)
    L = lambda p, w=.7, **k: line(p, w, 'sumi', k.pop('d', .9), k.pop('st', 's'), k.pop('en', 'h'), dry=k.pop('dry', .15), **k)
    L([(33.5, 24), (31.5, 8.5), (42, 17.5)], .65, en='t')
    L([(48.5, 17), (57.5, 7.5), (57.5, 23)], .65, en='t')
    L([(42, 17.3), (46, 16.4), (48.6, 16.9)], .45)
    L([(33.4, 24), (31.5, 30), (31, 33), (33.5, 36.5), (32.8, 37.8), (36, 39.5), (40, 41.6), (44, 42), (48, 41.2), (52, 40.2), (55, 38.2), (55.2, 36.8), (57.6, 33), (58.4, 28), (57.5, 23)], .6)
    L([(36, 40), (33.5, 48), (32, 60), (33, 74), (35, 86)], .7, dry=.3)
    L([(55, 38), (64, 42), (71, 49), (76, 60), (78, 72), (76, 82), (73, 86)], .85, dry=.35)
    L([(42, 58), (41.6, 72), (41.2, 88)], .5)
    L([(49, 58), (49.6, 72), (49.6, 88)], .5)
    L([(73, 85.5), (69, 88.8), (60, 89.8), (50, 89.4), (43.4, 87.8)], .55)
    L([(75, 88), (71, 92.4), (60, 93.6), (50, 93.4), (43, 91.8)], .55)
    for x in (36.5, 44.8):
        L([(x - 1, 89.5), (x + 2.2, 88.6), (x + 4.8, 89.5)], .55, st='b', en='t')
        L([(x + 1.6, 88), (x + 1.6, 89.6)], .28)
        L([(x + 3.2, 88), (x + 3.2, 89.6)], .28)
    L([(66, 70), (62, 80), (61.5, 87.5)], .5)
    for cx, cy, rot in [(39.2, 28.6, 12), (50.4, 28.4, -12)]:
        e = ell(cx, cy, 3.1, 2.1, rot)
        fill(e, 'ki', .85, .4)
        wash(e, 'moe', .6, wob=0, mod=radial(cx, cy, 3, 0, 1), gran=0)
        fill(ell(cx, cy, .55, 1.8, 0), 'sumi', .95, .3)
        fill(ell(cx - .8, cy - .7, .5, .5), 'gofun', 1, .2, opaque=True)
        apply('sumi', np.clip(e - blur(e, .7), 0, 1) * 2.2 * .9)
        line(arc(cx, cy - .4, 3.4, 2.4, 190 + rot, 160), .5, 'sumi', .9, 'b', 'h', dry=0)
    fill(shape([(43.2, 33), (46.6, 33), (44.9, 35)]), 'beni', .9, .3)
    L([(44.9, 35), (44.9, 36.4)], .3, st='t', en='t')
    L([(44.9, 36.4), (42.8, 37.6), (41.6, 37)], .35)
    L([(44.9, 36.4), (47, 37.6), (48.2, 37)], .35)
    for a, b in [((40.5, 35.2), (26, 32.4)), ((40.5, 36.2), (26.4, 37)), ((40.8, 37), (28, 40.5)), ((49.2, 35), (63, 32.2)), ((49.2, 36), (63.4, 36.6)), ((49, 36.8), (62, 40))]:
        line([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .4), b], .15, 'sumi', .75, 'b', 'h', dry=0, wob=0)
    col_ = stroke([(33.8, 39.5), (40, 42.4), (47, 42.6), (54, 40.4), (56, 38.8)], 1.6, 't', 't', 'even', 0, .03)
    wash(col_, 'shu', .95, wob=0, edge=.2, gran=.1)
    b = ell(44.6, 45.2, 2.3, 2.3)
    wash(b, 'ki', .95, wob=0, mod=radial(43.6, 44.2, 3, .6, 1.2), edge=.3, gran=0)
    apply('kogecha', np.clip(b - blur(b, .6), 0, 1) * 2)
    L([(43.2, 46.2), (46, 46.2)], .3, st='t', en='t')
    fill(ell(44.6, 47, .4, .7), 'sumi', .9)


def sakura():  # 木
    wash(rect(0, 0, 100, 100), 'sakura', .25, wob=0, mod=radial(50, 36, 60, 1, 0))
    gr = shape([(-2, 92), (20, 88.5), (50, 90), (80, 87.5), (102, 90), (102, 102), (-2, 102)])
    wash(gr, 'matcha', .5, mod=gradient(0, 88, 0, 100, .4, 1))
    clusters = [(12, 36, 10, 7), (24, 28, 11, 8), (20, 46, 8, 5), (36, 18, 10, 7), (28, 10, 8, 5), (48, 10, 10, 6), (64, 9, 10, 6), (58, 24, 10, 7), (75, 26, 11, 7), (89, 26, 9, 7), (86, 40, 9, 6), (70, 38, 8, 5), (38, 38, 6, 4), (10, 50, 6, 4)]
    haze = np.zeros((S, S), np.float32)
    for x, y, rx, ry in clusters:
        haze = np.maximum(haze, shape(arc(x, y, rx * 1.15, ry * 1.2, 0, 360, n=12), jit=8))
    wash(haze, 'sakura', .45, wob=2, wet=3, edge=.5, var=.4)
    trunk = [(40, 98), (43, 87), (40.5, 75), (45, 63), (47, 53), (51, 45)]
    limbs = [([(46, 57), (36, 49), (24, 41), (12, 37)], 3.4), ([(48, 51), (60, 41), (74, 35), (88, 31)], 3.2), ([(50, 46), (54, 33), (60, 21), (66, 10)], 2.6),
             ([(46, 55), (38, 39), (32, 25), (28, 14)], 2.4)]
    twigs = [[(24, 41), (18, 47), (10, 51)], [(74, 35), (80, 41), (90, 45)], [(60, 22), (52, 16), (44, 11)], [(36, 49), (34, 58), (28, 63)], [(66, 38), (70, 27), (78, 19)],
             [(12, 37), (6, 33)], [(88, 31), (94, 26)], [(32, 25), (24, 22), (18, 24)], [(28, 14), (26, 7)], [(66, 10), (72, 5)], [(54, 33), (46, 28), (40, 22)], [(80, 33), (86, 22)], [(17, 39), (14, 28), (18, 22)]]
    tm = stroke(trunk, 7.5, 'b', 'f', None, .5, .18)
    for p, w in limbs:
        tm = np.maximum(tm, stroke(p, w, 'b', 'h', None, .4, .2))
    wash(tm, 'kogecha', .9, wob=.3, edge=.6, var=.45)
    wash(tm, 'sumi', .5, wob=0, mod=gradient(38, 0, 50, 0, 1, .2))
    for p in twigs:
        line(p, .8, 'kogecha', .9, 'b', 'h', dry=.3)
    for k in range(30):
        y = wc.R.rng.uniform(52, 96)
        x = 42.5 + wc.R.rng.uniform(-2.4, 2.4)
        line([(x - 1.3, y), (x + 1.3, y + .2)], .3, 'gofun', .45, 's', 'h', dry=0)
    line([(37, 98), (39.5, 87), (37.5, 75), (42, 63), (44.5, 53)], .45, 'sumi', .8, 's', 'h', dry=.5)
    # soft blossom dabs
    s_, c_ = wc._surf()
    s2, c2 = wc._surf()
    for x, y, rx, ry in clusters:
        for _ in range(int(rx * ry * .9)):
            a = wc.R.rng.uniform(0, 2 * math.pi); r = math.sqrt(wc.R.rng.uniform(0, 1))
            px, py = x + r * rx * math.cos(a), y + r * ry * math.sin(a)
            cc = c_ if wc.R.rng.random() < .6 else c2
            cc.arc(px, py, wc.R.rng.uniform(.7, 1.6), 0, 2 * math.pi); cc.fill()
    wash(wc._arr(s_), 'momo', .75, wob=.6, wet=.8, edge=.6, var=.35)
    wash(wc._arr(s2), 'beni', .45, wob=.6, wet=.8, edge=.5, var=.4)
    # crisp flowers
    fl = np.zeros((S, S), np.float32); ctrs = []
    for x, y, rx, ry in clusters[::1]:
        for _ in range(2):
            cx, cy = x + wc.R.rng.uniform(-.7, .7) * rx, y + wc.R.rng.uniform(-.7, .7) * ry
            ctrs.append((cx, cy)); r0 = wc.R.rng.uniform(1.4, 2)
            for k in range(5):
                a = math.radians(k * 72 + wc.R.rng.uniform(0, 72))
                pet = ell(cx + r0 * .62 * math.cos(a), cy + r0 * .62 * math.sin(a), r0 * .6, r0 * .48, math.degrees(a))
                fl = np.maximum(fl, pet)
    outlined(fl, 'gofun', 'beni', .9, .75, .45)
    wash(fl, 'sakura', .35, wob=0, gran=0, mod=1 - blur(fl, 3) * 0 + 0)
    for cx, cy in ctrs:
        for k in range(7):
            a = wc.R.rng.uniform(0, 2 * math.pi)
            line([(cx, cy), (cx + 1.1 * math.cos(a), cy + 1.1 * math.sin(a))], .12, 'aka', .8, 'b', 'h', dry=0, wob=0)
    dots([(x, y, .4) for x, y in ctrs], c='aka', d=.85)
    for _ in range(16):
        x, y = wc.R.rng.uniform(6, 96), wc.R.rng.uniform(52, 90)
        fill(ell(x, y, .9, .55, wc.R.rng.uniform(0, 180)), 'momo', .8, .3)


SCENES = {'mizu': wave, 'yama': red_fuji, 'kemono': cat, 'ki': sakura}
