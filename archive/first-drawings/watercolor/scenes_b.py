from hk import *
import wc


def river():  # 川
    sky('sora', .55, 0, 42)
    hills([(-5, 34), (10, 26), (22, 30), (34, 19), (46, 27), (58, 21), (72, 29), (86, 23), (105, 31)], 'ai', .38, 18, 46)
    mist(37, 9, .85)
    rv = shape([(44, 40), (56, 40), (63, 50), (79, 62), (74, 78), (82, 104), (22, 104), (21, 84), (28, 70), (19, 58), (31, 48)])
    wash(rv, 'bero', .7, mod=gradient(0, 40, 0, 100, .45, 1.05), edge=.2)
    for k in np.linspace(-1, 1, 15):
        pts = [(50 + k * 5, 40), (52 + k * 9, 52), (58 + k * 15, 64), (52 + k * 20, 78), (51 + k * 27, 102)]
        m = stroke(pts, .45 if abs(k) > .3 else .6, 's', 'h', None, .5, .3) * rv
        fill(m, 'sora' if int(k * 7) % 2 else 'gofun', .55, .3, opaque=True)
    rock([(-6, 28), (6, 32), (15, 44), (13, 56), (22, 68), (18, 82), (25, 104), (-6, 104)], 'ai', .8, 22, 30)
    rock([(106, 26), (92, 34), (85, 48), (88, 60), (78, 74), (84, 88), (78, 104), (106, 104)], 'ai', .75, 22, 30)
    pine([(8, 33), (10, 24), (16, 18)], [(16, 17, 7, 2.6), (8, 23, 5, 2)], 1.6)
    pine([(91, 34), (90, 26), (84, 18)], [(83, 17, 7, 2.6), (92, 24, 5, 2)], 1.6)
    hull = shape([(40, 82.5), (52, 84), (64, 82), (68, 80), (63, 84.6), (52, 86.6), (42, 85)])
    fill(hull, (.55, .4, .27), .95, .3, opaque=True)
    line([(40, 82.5), (52, 84), (64, 82), (68, 80)], .4, 'sumi', .85, 's', 'h', dry=0)
    figure(55, 83, 12, 'ai', True, .6, 'stand')
    line([(58, 72), (45, 96)], .3, 'sumi', .9, 't', 't', dry=0)
    line(arc(45, 96, 4, 1, 180, 180), .3, 'gofun', .8, 's', 'h', dry=0)


def snow_house():  # 宀
    sky('usu', .5, 0, 70, 'ai', .12)
    hills([(-5, 50), (14, 42), (30, 47), (48, 40), (66, 46), (84, 40), (105, 47)], 'ai', .28, 40, 60)
    mist(52, 6, .8)
    wash(rect(-5, 60, 105, 105), 'ai', .12, wob=0, mod=gradient(0, 60, 0, 100, 0, 1))
    pine([(10, 84), (11, 66), (9, 50)], [(9, 50, 7, 3), (12, 60, 8, 3), (8, 70, 7, 3)], 1.8)
    for cx, cy, rx in [(9, 48.6, 6), (12, 58.4, 7), (8, 68.4, 6)]:
        outlined(shape(arc(cx, cy, rx, 1.6, 180, 180) + [(cx + rx, cy + .6), (cx - rx, cy + .6)]), ec='ai', ed=.5, ew=.5)
    pine([(92, 82), (90, 66), (93, 54)], [(93, 54, 6, 2.6), (89, 63, 7, 2.6), (93, 72, 6, 2.4)], 1.6)
    for cx, cy, rx in [(93, 52.8, 5), (89, 61.8, 6), (93, 70.8, 5)]:
        outlined(shape(arc(cx, cy, rx, 1.5, 180, 180) + [(cx + rx, cy + .6), (cx - rx, cy + .6)]), ec='ai', ed=.5, ew=.5)
    walls = rect(24, 58, 76, 81)
    wash(walls, 'cha', .55, wob=.1, edge=.4)
    for x in [24.5, 37, 50, 63, 75.5]:
        line([(x, 58), (x, 81)], .7, 'kogecha', .9, 't', 't', dry=.2)
    line([(24, 70), (76, 70)], .5, 'kogecha', .8, 't', 't', dry=.2)
    glow = rect(38, 61, 62, 69)
    fill(glow, (1, .86, .55), .95, .3, opaque=True)
    wash(glow, 'shu', .35, wob=0, mod=radial(50, 65, 14, 1, .2), gran=0)
    for x in np.arange(40, 62, 2.4):
        line([(x, 61), (x, 69)], .2, 'kogecha', .7, 't', 't', dry=0)
    line([(38, 65), (62, 65)], .2, 'kogecha', .7, 't', 't', dry=0)
    apply((1, .8, .45), blur(rect(36, 59, 64, 71), 6) * .3, opaque=True)
    door = rect(64.5, 71, 73.5, 81)
    wash(door, 'kogecha', .8, wob=.1)
    roof = shape([(14, 60), (26, 44), (40, 34), (50, 30), (60, 34), (74, 44), (86, 60), (50, 61)])
    wash(roof, 'cha', .8, wob=.3, edge=.5)
    wash(roof, 'kogecha', .4, wob=0, mod=gradient(0, 40, 0, 60, 0, 1))
    paths = [[(50 + (x - 50) * .2, 32), (x, 60)] for x in np.arange(16, 85, 1.6)]
    apply('kogecha', lines(paths, .2) * roof * .6)
    line([(13, 60.5), (50, 62), (87, 60.5)], 1.4, 'sumi', .85, 'b', 'h', dry=.2)
    cap = shape([(13, 57), (22, 46), (34, 36), (44, 30.5), (50, 28.5), (56, 30.5), (66, 36), (78, 46), (87, 57), (80, 55.5), (70, 50.5), (58, 47), (50, 46.5), (42, 47), (30, 50.5), (20, 55.5)])
    outlined(cap, ec='ai', ed=.55, ew=.8)
    wash(cap, 'ai', .2, wob=0, mod=gradient(0, 40, 0, 56, 0, 1), gran=0)
    for x, y in [(20, 56.5), (30, 52), (42, 48.5), (58, 48.5), (70, 52), (80, 56.5)]:
        fill(shape([(x - 2, y - .5), (x + 2, y - .5), (x + .4, y + 2.6)]), 'gofun', .95, .3, opaque=True)
    fill(rect(48.6, 23, 51.4, 30), 'kogecha', .85, .3)
    outlined(ell(50, 23.2, 2.4, 1), ec='ai', ed=.5, ew=.4)
    for i, (x, y) in enumerate([(50.5, 19), (49, 14), (51.5, 9), (49.5, 4)]):
        line(arc(x, y, 2.4 + i, 1.4, 180 if i % 2 else 0, 180), .5, 'usu', .45 - i * .08, 's', 'h', dry=.3)
    dots([(68 + i * .8 + (i % 2) * 1.2, 83 + i * 2.6, .45) for i in range(7)], c='ai', d=.6)
    snowfall(320, .25, .75)


def tea_house():  # 广
    sky('ki', .3, 50, 0, 'sora', .35)
    hills([(40, 46), (60, 42), (80, 45), (105, 42)], 'matcha', .4, 40, 60)
    wash(rect(-5, 84, 105, 105), 'tsuchi', .45, mod=gradient(0, 84, 0, 100, .5, 1))
    pine([(94, 86), (92, 64), (88, 52)], [(86, 50, 8, 3), (95, 58, 6, 2.4)], 2)
    wall = rect(12, 30, 20, 88)
    wash(wall, 'cha', .7, wob=.1, edge=.4)
    for x in [12.5, 16, 19.5]:
        line([(x, 30), (x, 88)], .35, 'kogecha', .8, 't', 't', dry=.3)
    roof = shape([(8, 27), (14, 22), (92, 33), (93, 38), (90, 39.5), (12, 32)], smooth=False)
    wash(roof, 'kogecha', .75, wob=.2, edge=.5)
    paths = [[(x, 22 + (x - 14) * .14), (x - 1.5, 32 + (x - 12) * .095)] for x in np.arange(15, 92, 1.3)]
    apply('sumi', lines(paths, .2) * roof * .45)
    line([(10, 32.5), (50, 36.2), (92, 39.5)], .9, 'sumi', .9, 'b', 'h', dry=.2)
    dot = ell(18, 18.5, 1.6, 1.2)
    fill(dot, 'hai', .9)
    line([(86, 39), (86, 88)], 1.2, 'kogecha', .9, 't', 't', dry=.3)
    line([(52, 36.5), (52, 41)], .3, 'sumi', .8, 't', 't', dry=0)
    lan = ell(52, 46, 3.2, 4.4)
    wash(lan, 'shu', .9, wob=0, edge=.3, mod=radial(51, 45, 5, .7, 1.1))
    for y in [43, 45.5, 48]:
        line(arc(52, y, 3.2, .8, 0, 180), .2, 'sumi', .6, 't', 't', dry=0)
    fill(rect(50, 50.2, 54, 51.2), 'sumi', .9)
    fill(rect(50, 40.6, 54, 41.8), 'sumi', .9)
    for i, x0 in enumerate([22, 31, 40]):
        pm = shape([(x0, 34.6 + i * .8), (x0 + 8.4, 35.3 + i * .8), (x0 + 8.4, 52), (x0, 52)], smooth=False)
        wash(pm, 'ai', .85, wob=.1, edge=.3, gran=.3)
        line([(x0, 52), (x0 + 8.4, 52)], .3, 'sumi', .6, 't', 't', dry=0)
    outlined(ell(35.2, 44, 2.6, 2.6), ec='ai', ed=0)
    fill(ell(35.2, 44, 1.4, 1.4), 'ai', .9)
    line([(21, 34.6), (49, 37.4)], .5, 'kogecha', .9, 't', 't', dry=0)
    bench = rect(34, 67, 80, 70)
    wash(bench, 'shu', .9, wob=.05, edge=.3)
    drape = shape([(34, 70), (80, 70), (79.5, 74), (34.5, 74)], smooth=False)
    wash(drape, 'aka', .9, wob=.05, edge=.2)
    for x in [37, 77]:
        line([(x, 74), (x, 86)], .9, 'kogecha', .9, 't', 't', dry=.2)
    cup = shape([(60, 66.6), (64, 66.6), (63.4, 63.4), (60.6, 63.4)], smooth=False)
    fill(cup, 'matcha', .9)
    line([(60.6, 63.4), (63.4, 63.4)], .25, 'sumi', .8, 't', 't', dry=0)
    br = rect(22, 74, 31, 86)
    wash(br, 'kogecha', .7, wob=.1, edge=.5)
    k = ell(26.5, 69.5, 4, 3.4)
    wash(k, 'sumi', .9, wob=0, mod=radial(25.5, 68.5, 4, .7, 1.1))
    line([(26.5, 66), (26.5, 64.6)], .5, 'sumi', .9, 't', 't', dry=0)
    line(arc(26.5, 66.5, 3.4, 3, 200, 140), .35, 'sumi', .9, 't', 't', dry=0)
    fill(ell(26.5, 73, 3, .9), 'shu', .6)
    for i in range(3):
        line([(26 + i * .8, 62 - i * 2), (24 + i, 58 - i * 3), (27 - i * .5, 54 - i * 3)], .45, 'usu', .35, 's', 'h', dry=.3)


def ejiri():  # 彳
    sky('sora', .4, 0, 60, 'ki', .25)
    line([(46, 62), (60, 48), (64, 46), (68, 48), (86, 62)], .35, 'bero', .5, 's', 'h', dry=.2)
    gr = shape([(-5, 70), (20, 67), (50, 70), (80, 66), (105, 69), (105, 105), (-5, 105)])
    wash(gr, 'matcha', .55, mod=gradient(0, 66, 0, 100, .5, 1), edge=.3)
    wash(shape([(-5, 80), (40, 78), (70, 84), (105, 80), (105, 105), (-5, 105)]), 'ki', .4)
    marsh = []
    for _ in range(70):
        x = rng().uniform(-2, 102); y = rng().uniform(70, 98)
        marsh.append([(x, y), (x + rng().uniform(1, 3), y - rng().uniform(2, 5))])
    apply('fukamidori', lines(marsh, .25) * .6)
    path = shape([(-5, 92), (20, 88), (40, 86), (60, 88), (105, 94), (105, 98), (60, 92.5), (30, 91.5), (-5, 97)])
    wash(path, 'tsuchi', .5, wob=.3)
    for tx, base, top, bend, sc in [(70, 88, 14, 14, 1), (82, 90, 22, 18, .85)]:
        tr = [(tx, base), (tx + bend * .2, base - (base - top) * .4), (tx + bend * .6, base - (base - top) * .75), (tx + bend, top)]
        line(tr, 1.4 * sc, 'kogecha', .9, 'b', 'h', dry=.4)
        for k in range(7):
            f = .45 + k * .08
            P = spline(tr)
            p = P[int(f * (len(P) - 1))]
            L = rng().uniform(6, 11) * sc
            line([tuple(p), (p[0] + L * .6, p[1] - L * .12), (p[0] + L, p[1] + L * .05)], .45 * sc, 'kogecha', .85, 'b', 'h', dry=.2)
            needles(p[0] + L * .75, p[1] - .4, L * .4, 1.3 * sc, 'midori', .8, tilt=30)
    for x, y, h, lean in [(18, 91, 16, -1.6), (30, 89, 14, -1.4), (42, 89.5, 13, -1.2)]:
        figure(x, y, h, 'ai' if x != 30 else 'cha', x != 18, lean, 'walk', -1)
    line([(15.4, 75), (11, 78)], .6, 'sumi', .9, 'b', 't', dry=0)
    hat = shape([(50, 26), (55, 22.5), (60, 25), (55, 27.4)])
    wash(hat, 'ki', .85, wob=.1)
    line([(50, 26), (55, 22.5), (60, 25)], .35, 'sumi', .85, 'b', 'h', dry=0)
    pap = np.zeros((S, S), np.float32)
    for i in range(16):
        t = i / 15
        x = 20 + t * 70 + rng().uniform(-6, 6); y = 70 - t * 50 - math.sin(t * 6) * 8 + rng().uniform(-4, 4)
        pap = np.maximum(pap, rect(-1.2, -.9, 1.2, .9) * 0 + shape([(x - 1.3, y - .8), (x + 1.3, y - 1.1), (x + 1.4, y + .9), (x - 1.2, y + 1.1)], smooth=False))
    outlined(pap, ec='usu', ed=.8, ew=.4)
    for y in [30, 40, 52]:
        line([(0, y + 4), (30, y), (60, y - 2)], .2, 'usu', .3, 's', 'h', dry=.6)


def tokaido():  # 辶
    sky('sora', .55, 0, 50)
    fj = shape([(30, 42), (46, 26), (50, 22.5), (54, 22.3), (58, 25.5), (74, 42)])
    wash(fj, 'bero', .55, mod=gradient(0, 22, 0, 42, .5, 1), wob=.2)
    outlined(shape([(45.5, 27), (50, 22.5), (54, 22.3), (58.6, 26.6), (57, 28), (55.6, 26.4), (54, 29.6), (52.4, 26.6), (51, 29), (49.4, 26.6), (47.8, 28.6)], smooth=False), ec='ai', ed=.45)
    mist(42, 6, .85)
    hills([(-5, 50), (20, 44), (40, 48), (60, 45), (80, 49), (105, 44)], 'matcha', .55, 44, 70)
    wash(shape([(-5, 62), (30, 58), (60, 62), (105, 58), (105, 105), (-5, 105)]), 'moe', .45, mod=gradient(0, 58, 0, 100, .4, 1))
    road = shape([(4, 104), (16, 90), (30, 80), (46, 72), (54, 64), (56, 56), (60, 51), (62, 51), (60, 57), (60, 65), (56, 74), (48, 84), (44, 94), (46, 104)])
    wash(road, 'ki', .45, wob=.3, edge=.4)
    wash(road, 'tsuchi', .3, wob=.2, mod=gradient(0, 60, 0, 100, 0, 1))
    for side, xs in [(-1, [(8, 98, 1.2), (20, 82, .8), (34, 72, .6), (46, 63, .42), (52, 56, .3)]), (1, [(56, 100, 1.2), (60, 80, .8), (64, 70, .6), (64, 62, .42), (64, 56, .3)])]:
        for x, y, sc in xs:
            x = x + side * 6 * sc
            pine([(x, y), (x + side * 1.5 * sc, y - 12 * sc), (x - side * sc, y - 24 * sc)], [(x - side * sc, y - 24 * sc, 6 * sc, 2.6 * sc), (x + side * 2 * sc, y - 17 * sc, 5 * sc, 2 * sc)], 1.4 * sc)
    figure(26, 94, 13, 'ai', True, 0, 'walk', 1, 'staff')
    figure(36, 92, 12, 'cha', True, 0, 'walk', 1, 'pole')
    figure(50, 70, 6, 'ai', True, 0, 'walk')
    figure(57, 60, 4, 'cha', True, 0, 'walk')


def irises():  # 艹
    wash(rect(-5, 60, 105, 105), 'sora', .4, wob=0, mod=gradient(0, 60, 0, 100, 0, 1))
    water_lines(76, 100, 'ai', .25, 4, .3)
    leaves = [(18, 26, -8), (24, 14, -3), (30, 40, 6), (40, 22, 2), (46, 34, -6), (54, 10, 4), (60, 30, 8), (66, 18, -2), (74, 36, 10), (80, 24, 5), (86, 46, 12), (12, 48, -12)]
    for x, top, bend in leaves:
        pts = [(x - bend * .3, 104), (x - bend * .1, (104 + top) / 2 + 10), (x + bend * .4, top + 14), (x + bend, top)]
        m = stroke(pts, 4.2, 'b', 'h', 'leaf', 0, .05)
        wash(m, 'midori', .8, wob=.1, edge=.5, mod=gradient(0, top, 0, 100, .7, 1.2))
        line(pts, .3, 'fukamidori', .7, 's', 'h', dry=0)
    def bloom(cx, cy, s=1.0, rot=0):
        for a in [rot + 28, rot + 152, rot + 90]:
            r = math.radians(a)
            d = np.array([math.cos(r), math.sin(r)]); n = np.array([-d[1], d[0]])
            b = np.array([cx, cy])
            pts = [b, b + d * 3 * s + n * 2.6 * s, b + d * 7.5 * s + n * 3.6 * s, b + d * 10 * s + n * 1 * s, b + d * 10.3 * s - n * 1.4 * s, b + d * 7.5 * s - n * 3.4 * s, b + d * 3 * s - n * 2.4 * s]
            pm = shape([tuple(p) for p in pts])
            wash(pm, 'sumire', .85, wob=.2, edge=.6, mod=gradient(cx, cy, *(b + d * 10 * s), .4, 1.2), gran=.2)
            sig = shape([tuple(b + d * 1.5 * s), tuple(b + d * 4 * s + n * 1 * s), tuple(b + d * 6 * s), tuple(b + d * 4 * s - n * 1 * s)])
            fill(sig, 'gofun', .85, .5, opaque=True)
            fill(shape([tuple(b + d * 2.2 * s), tuple(b + d * 4 * s + n * .5 * s), tuple(b + d * 5 * s), tuple(b + d * 4 * s - n * .5 * s)]), 'ki', .9, .4)
            for k in (-1.6, -.6, .6, 1.6):
                line([tuple(b + d * 4.5 * s + n * k * .6 * s), tuple(b + d * 8.6 * s + n * k * 1.1 * s)], .14, 'sumire', .7, 's', 'h', dry=0, wob=0)
            line([tuple(p) for p in pts] + [tuple(pts[0])], .3, 'sumire', .7, 's', 'h', dry=0)
        for a in [rot - 60, rot - 120, rot - 90]:
            r = math.radians(a)
            d = np.array([math.cos(r), math.sin(r)]); n = np.array([-d[1], d[0]])
            b = np.array([cx, cy - s])
            pts = [b, b + d * 3 * s + n * 1.8 * s, b + d * 7 * s + n * 1.5 * s, b + d * 8.6 * s, b + d * 7 * s - n * 1.5 * s, b + d * 3 * s - n * 1.8 * s]
            pm = shape([tuple(p) for p in pts])
            wash(pm, 'fuji', .9, wob=.2, edge=.6, gran=.2)
            wash(pm, 'sumire', .5, wob=0, mod=gradient(*b, *(b + d * 8 * s), 1, 0))
            line([tuple(p) for p in pts] + [tuple(pts[0])], .25, 'sumire', .6, 's', 'h', dry=0)
    for cx, cy, s, top in [(34, 30, 1.1, 30), (58, 18, 1.15, 18), (72, 46, 1, 46)]:
        line([(cx, cy + 4), (cx - 1, 70), (cx - 2, 104)], .9, 'midori', .9, 't', 'h', dry=0)
        bloom(cx, cy, s)
    for x, y, a in [(48, 50, -80), (84, 30, -100)]:
        line([(x, y + 12), (x, 104)], .7, 'midori', .9, 't', 'h', dry=0)
        bd = shape(arc(x, y + 4, 1.6, 6, 0, 360, n=12))
        wash(bd, 'sumire', .85, wob=0, edge=.5)
        line([(x - .6, y + 10), (x - 1.6, y + 3)], .35, 'midori', .8, 'b', 'h', dry=0)


def village():  # 阝
    sky('ki', .3, 60, 0, 'sora', .4)
    hills([(-5, 40), (14, 30), (30, 34), (46, 24), (62, 32), (80, 26), (105, 34)], 'ai', .35, 24, 55)
    mist(40, 7, .8)
    m2 = hills([(-5, 56), (18, 46), (40, 50), (58, 40), (76, 46), (105, 42)], 'matcha', .6, 40, 80, line_d=.4)
    px, py = 58, 40
    for i in range(5):
        w = 4.2 - i * .55; y = py - 1.5 - i * 3.2
        line([(px - w, y), (px, y - 1), (px + w, y)], .55, 'sumi', .9, 'b', 'h', dry=0)
        fill(rect(px - w * .55, y, px + w * .55, y + 2.4), 'shu', .7)
    line([(px, py - 17), (px, py - 21)], .3, 'sumi', .9, 't', 't', dry=0)
    mist(58, 6, .75)
    near = hills([(-5, 74), (14, 64), (34, 62), (56, 66), (80, 62), (105, 68)], 'moe', .55, 62, 100, line_d=.5)
    for y in [76, 84, 92]:
        line([(-5, y + 2), (30, y - 1), (60, y + 1), (105, y - 2)], .3, 'fukamidori', .35, 's', 'h', dry=.3)
    houses = [(18, 70, 1), (30, 67, 1.1), (42, 68, .95), (54, 71, 1.05), (66, 68, 1), (78, 70, .9), (36, 78, 1.2), (60, 80, 1.15)]
    for x, y, k in houses:
        wall = rect(x - 4 * k, y, x + 4 * k, y + 4.5 * k)
        fill(wall, 'gofun', .95, .3, opaque=True)
        wash(wall, 'hai', .2, wob=0)
        line([(x - 4 * k, y + 4.5 * k), (x + 4 * k, y + 4.5 * k)], .3, 'sumi', .5, 't', 't', dry=0)
        fill(rect(x - .9 * k, y + 1.6 * k, x + .9 * k, y + 4.5 * k), 'kogecha', .85)
        r = shape([(x - 6 * k, y + .6 * k), (x - 2.4 * k, y - 4 * k), (x + 2.4 * k, y - 4 * k), (x + 6 * k, y + .6 * k)], smooth=False)
        wash(r, 'cha' if (x // 6) % 2 else 'ai', .85, wob=.1, edge=.5)
        line([(x - 6 * k, y + .6 * k), (x - 2.4 * k, y - 4 * k), (x + 2.4 * k, y - 4 * k), (x + 6 * k, y + .6 * k)], .35, 'sumi', .8, 's', 't', dry=0)
    for _ in range(26):
        x = rng().uniform(4, 96); y = rng().uniform(62, 96)
        needles(x, y, rng().uniform(2, 3.5), rng().uniform(1.4, 2.2), 'fukamidori', .85, 6)


def sunrise():  # 日
    r = rect(-5, -5, 105, 105)
    wash(r, 'ai', .55, wob=0, mod=gradient(0, 0, 0, 40, 1, 0))
    wash(r, 'ki', .55, wob=0, mod=gradient(0, 20, 0, 62, 0, 1))
    wash(r, 'beni', .4, wob=0, mod=gradient(0, 40, 0, 62, 0, 1) * radial(50, 56, 50, 1, .2))
    sun = ell(50, 52, 17, 17)
    fill(sun, 'shu', .95, .6)
    apply('shu', blur(sun, 18) * .25)
    for y, x0, x1, h, d in [(28, -5, 62, 4, .55), (36, 30, 105, 3.2, .5), (47, -5, 46, 3, .45), (57, 52, 105, 2.6, .5)]:
        cm = shape([(x0, y), (x0 + (x1 - x0) * .2, y - h * .6), (x1 - 8, y - h * .5), (x1, y), (x1 - 6, y + h * .5), (x0 + 6, y + h * .5)])
        wash(cm, 'fuji', d, wob=.6, edge=.5, mod=gradient(0, y - h, 0, y + h, .6, 1.2))
        line([(x0 + 4, y - h * .45), (x0 + (x1 - x0) * .3, y - h * .62), (x1 - 8, y - h * .5)], .3, 'gofun', .7, 's', 'h', dry=.4)
    sea = rect(-5, 64, 105, 105)
    fill(sea, 'gofun', 1, .2, opaque=True)
    wash(sea, 'bero', .8, wob=0, mod=gradient(0, 64, 0, 100, .55, 1.1), edge=0)
    for row, y in enumerate(np.arange(66, 104, 3.2)):
        for x in np.arange(-4 + (row % 2) * 3, 106, 6):
            line(arc(x, y + 1.4, 3, 1.6, 200, 140), .3, 'sora', .6 - row * .03, 's', 'h', dry=0)
    for i, y in enumerate(np.arange(65.5, 84, 2.2)):
        w = 14 - i * 1.4 + rng().uniform(-2, 2)
        fill(stroke([(50 - w / 2, y), (50 + w / 2, y + .2)], .9, 's', 'h', None, .4, .3), 'shu', .8 - i * .06, .4)
    line([(-5, 64), (105, 64)], .3, 'sumi', .5, 't', 't', dry=.3)
    hull = shape([(14, 76), (26, 76.5), (24, 78.6), (16, 78.4)])
    fill(hull, 'sumi', .9)
    sail = shape([(19, 75.6), (19.4, 62), (25, 66), (24, 75.4)], smooth=False)
    outlined(sail, ec='sumi', ed=.8, ew=.4)
    for y in [66, 69, 72]:
        line([(19.3, y), (24.6, y + .6)], .16, 'sumi', .6, 't', 't', dry=0)


def moon():  # 月
    r = rect(-5, -5, 105, 105)
    wash(r, 'ai', .9, wob=0, mod=gradient(0, 0, 0, 90, 1, .45), var=.12)
    wash(r, 'bero', .3, wob=0)
    m = ell(60, 36, 17, 17)
    apply((1, .93, .74), blur(m, 14) * .35, opaque=True)
    fill(m, (.98, .95, .84), .97, .7, opaque=True)
    wash(m, 'ki', .2, wob=0, mod=radial(56, 32, 20, .2, 1), gran=.3)
    for x, y, rr in [(55, 32, 3), (64, 40, 2.4), (62, 30, 1.6), (54, 41, 1.8)]:
        wash(ell(x, y, rr, rr * .8), 'hai', .18, wob=.4, gran=0)
    for x, y, k in [(14, 22, 1), (22, 17, .85), (28, 25, .9), (35, 19, .7)]:
        line([(x - 3 * k, y - 1.4 * k), (x - 1.2 * k, y - .4 * k), (x, y), (x + 1.2 * k, y - .4 * k), (x + 3 * k, y - 1.4 * k)], .5 * k, 'sumi', .9, 's', 'h', dry=0)
    hl = shape([(-5, 82), (20, 76), (50, 79), (80, 74), (105, 78), (105, 105), (-5, 105)])
    wash(hl, 'sumi', .85, wob=.3)
    blades = []
    for _ in range(90):
        x = rng().uniform(-2, 102); y = 100
        top = rng().uniform(48, 80)
        bend = rng().uniform(4, 16)
        blades.append(([(x, y), (x + bend * .2, (y + top) / 2), (x + bend, top)], rng().uniform(.4, .9)))
    for pts, w in blades:
        line(pts, w, 'sumi', .9, 'b', 'h', dry=0)
    for i in range(14):
        x = rng().uniform(6, 94); y = rng().uniform(48, 64)
        for k in range(5):
            line([(x, y), (x + 3 + k * .9, y - 2 + k * 1.4), (x + 6 + k * 1.3, y + k * 1.6)], .7, (.86, .8, .66), .75, 's', 'h', dry=.7)
        line([(x, y), (x - 2, y + 12), (x - 3, 100)], .4, 'sumi', .9, 's', 'h', dry=0)


def terraces():  # 田
    sky('sora', .5, 0, 26)
    hills([(-5, 24), (20, 16), (44, 21), (70, 13), (105, 20)], 'ai', .4, 12, 34)
    mist(25, 5, .8)
    edges = [24, 36, 50, 66, 84, 104]
    for i in range(len(edges) - 1):
        y0, y1 = edges[i], edges[i + 1]
        top = [(x, y0 + 3 * math.sin(x / 18 + i) + (x - 50) ** 2 * .0006 * (i + 1)) for x in np.arange(-5, 106, 10)]
        bot = [(x, y1 + 3 * math.sin(x / 18 + i + 1) + (x - 50) ** 2 * .0006 * (i + 2)) for x in np.arange(105, -6, -10)]
        m = shape(top + bot)
        fill(m, 'gofun', .4, .3, opaque=True)
        wash(m, 'sora', .55, wob=.2, edge=.6, mod=gradient(0, y0, 0, y1, 1.1, .5))
        wash(m, 'mizu', .25, wob=.6, mod=lowfreq(5))
        line(top, .9 + i * .25, 'tsuchi', .85, 's', 'h', dry=.4)
        grass(-5, 105, y0 + 1, int(14 + i * 6), (1, 2.5 + i * .4), 'moe', .7, .3)
        rows = int(4 + i)
        for rr in range(1, rows):
            f = rr / rows
            yy = y0 + (y1 - y0) * f
            for x in np.arange(-4 + (rr % 2) * 1.5, 105, 2.4 + i * .5):
                yb = yy + 3 * math.sin(x / 18 + i + f) + (x - 50) ** 2 * .0006 * (i + 1 + f)
                h = .9 + i * .3
                line([(x, yb), (x - .3 * h, yb - h)], .22 + i * .04, 'midori', .85, 'b', 'h', dry=0, wob=0)
                line([(x, yb), (x + .4 * h, yb - h * .9)], .2 + i * .04, 'moe', .85, 'b', 'h', dry=0, wob=0)
    for x, y, h in [(30, 60, 9), (62, 76, 11), (46, 94, 13)]:
        k = h / 10
        hat = shape([(x - 3.2 * k, y - 5 * k), (x, y - 7 * k), (x + 3.2 * k, y - 5 * k), (x, y - 4.4 * k)])
        bodyp = [(x - 1.6 * k, y - 4.6 * k), (x + 2.6 * k, y - 3.6 * k), (x + 2.2 * k, y - 1.2 * k), (x - .6 * k, y - 1 * k)]
        wash(shape(bodyp), 'ai', .9, wob=.1)
        wash(hat, 'ki', .85, wob=.1)
        line([(x - 3.2 * k, y - 5 * k), (x, y - 7 * k), (x + 3.2 * k, y - 5 * k)], .3 * k, 'sumi', .8, 'b', 'h', dry=0)
        line([(x - .4 * k, y - 1.2 * k), (x - .8 * k, y + .4 * k)], .45 * k, 'sumi', .85, 'b', 't', dry=0)
        line([(x + 1.8 * k, y - 1.3 * k), (x + 2.2 * k, y + .4 * k)], .45 * k, 'sumi', .85, 'b', 't', dry=0)
        line([(x + 2.4 * k, y - 3 * k), (x + 3.6 * k, y + .2 * k)], .3 * k, 'beni', .7, 'b', 't', dry=0)
        line(arc(x + .6 * k, y + .8 * k, 4 * k, .7 * k, 180, 180), .2 * k, 'ai', .5, 's', 'h', dry=0)


def zen_garden():  # 石
    wash(rect(-5, -5, 105, 105), 'hai', .18, wob=0, gran=.5)
    rocks = [([(19, 61), (21, 53), (25, 48), (29, 42), (33, 38.5), (37, 40), (41, 44), (45, 47), (48, 53), (49.5, 61), (36, 63)], (34, 59, 17, 5.5), 1),
             ([(60.5, 46), (62, 40), (65.5, 35.5), (69.5, 33), (73, 35.5), (76.5, 40), (78.5, 46), (70, 47.6)], (69.5, 45.5, 11, 3.6), .8),
             ([(67.5, 77), (68.8, 73), (72, 70.4), (75.6, 70.8), (78.6, 73.6), (80, 77), (74, 78.2)], (74, 76.6, 8, 2.6), .6)]
    zone = np.zeros((S, S), np.float32)
    for pts, (x, y, rx, ry), k in rocks:
        zone = np.maximum(zone, ell(x, y, rx + 6, ry + 4.4))
    paths = [[(x, y + .25 * math.sin(x / 7)) for x in np.arange(-4, 106, 6)] for y in np.arange(4, 100, 1.7)]
    hz = lines(paths, .18) * (1 - zone)
    apply('usu', hz * .55)
    apply('gofun', np.roll(hz, 2, 0) * .5, opaque=True)
    for pts, (x, y, rx, ry), k in rocks:
        for g in np.arange(1.6, 6.5, 1.6):
            line(arc(x, y, rx + g, ry + g * .72, 0, 360, n=60), .18, 'usu', .55, 't', 't', dry=0, wob=0)
    for pts, (x, y, rx, ry), k in rocks:
        ms = ell(x, y, rx * .82, ry * .8)
        wash(ms, 'midori', .75, wob=.9, edge=.4, var=.5)
        dots([(x + rng().uniform(-rx * .8, rx * .8), y + rng().uniform(-ry * .5, ry * .6), rng().uniform(.2, .45)) for _ in range(int(30 * k))], c='fukamidori', d=.8)
        m = shape(pts, smooth=False, jit=1.5)
        m = blur(m, .3)
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        wash(m, 'usu', .75, wob=.2, edge=.7, var=.35, mod=gradient(min(xs), 0, max(xs), 0, .55, 1.2))
        wash(m, 'ai', .3, wob=.2, mod=gradient(0, min(ys), 0, max(ys), .3, 1))
        apex = pts[int(np.argmin(ys))]
        for j in range(int(12 * k)):
            f = rng().uniform(.1, .9)
            xx = min(xs) + (max(xs) - min(xs)) * f
            y0 = apex[1] + abs(xx - apex[0]) * .55 + rng().uniform(1, 3)
            L = rng().uniform(3, 8) * k
            line([(xx, y0), (xx + (xx - apex[0]) * .08, y0 + L * .5), (xx + (xx - apex[0]) * .12 + rng().uniform(-.6, .6), y0 + L)], .5, 'sumi', .55, 'b', 'h', dry=.8)
        hi = shape([pts[0], pts[1], pts[2], apex, (apex[0] - 1, apex[1] + 4), (pts[1][0] + 2, pts[1][1] + 3)], smooth=False)
        apply('gofun', blur(hi * m, 1.5) * .3, opaque=True)
        line(pts + [pts[0]], .5, 'sumi', .8, 's', 'h', dry=.4)
    leaf = shape([(56, 86), (57.4, 82.8), (58.6, 85.2), (61.6, 83.4), (60.4, 86.4), (63, 87.6), (59.6, 88), (58.4, 91), (57.6, 88.2), (54.4, 88.6), (56.2, 86.8)], smooth=False)
    wash(blur(leaf, .3), 'shu', .95, wob=0, edge=.4, gran=.2)
    for a in [(58.4, 82.8), (61.6, 83.4), (63, 87.6), (58.4, 91), (54.4, 88.6)]:
        line([(58.2, 87.2), a], .15, 'aka', .8, 't', 'h', dry=0, wob=0)


def shower():  # 雨
    r = rect(-5, -5, 105, 105)
    wash(r, 'sumi', .85, wob=0, mod=gradient(0, 0, 0, 30, 1, 0), var=.25)
    wash(r, 'ai', .3, wob=0, mod=gradient(0, 20, 0, 50, 1, 0))
    shore = shape([(-5, 42), (10, 39), (20, 41), (34, 38), (50, 40), (70, 37), (88, 40), (105, 38), (105, 47), (-5, 47)])
    wash(shore, 'usu', .55, wob=.4)
    for x in np.arange(2, 100, 4.5):
        wash(ell(x + rng().uniform(-1, 1), 39 + rng().uniform(-1, 1), 2.2, 2.8), 'sumi', .3, wob=.3)
    rv = rect(-5, 46, 105, 105)
    wash(rv, 'bero', .7, wob=0, mod=gradient(0, 46, 0, 100, .5, 1.1))
    water_lines(50, 104, 'sora', .35, 4.5, .3)
    deck_top = [(-5, 66), (30, 60), (60, 56), (105, 52)]
    deck_bot = [(105, 56), (60, 60.5), (30, 64.5), (-5, 71)]
    deck = shape(deck_top + deck_bot)
    wash(deck, 'cha', .85, wob=.1, edge=.4)
    for x in np.arange(-2, 104, 7):
        yb = 66 - x * .135
        line([(x, yb + 4), (x + rng().uniform(-.5, .5), 104)], .7, 'kogecha', .9, 't', 't', dry=.3)
        line([(x, yb + 5), (x + 5, 104)], .3, 'kogecha', .5, 't', 't', dry=.3)
    for x in np.arange(0, 104, 5):
        yb = 66 - x * .135
        line([(x, yb), (x, yb - 4.2)], .4, 'kogecha', .9, 't', 't', dry=0)
    line([(-5, 61.6), (30, 55.8), (60, 51.8), (105, 47.6)], .55, 'kogecha', .9, 't', 't', dry=0)
    line(deck_top, .4, 'sumi', .8, 't', 't', dry=0)
    for x, h, c, c2, lean in [(22, 14, 'ai', 'ki', -1), (34, 13, 'cha', 'cha', -.8), (64, 12, 'ai', 'ki', 1), (74, 11.5, 'ki', 'ai', 1)]:
        y = 66 - x * .135 + 1
        figure(x, y, h, c, False, lean, 'walk', 1 if lean > 0 else -1, 'umbrella', c2)
    rain(102, 1.1, .14, .55)
    rain(98, 2.4, .1, .35, c='usu')


def bamboo():  # 竹
    wash(rect(-5, -5, 105, 105), 'matcha', .15, wob=0, mod=gradient(0, 0, 0, 100, 1, .3))
    for x in [8, 20, 46, 58, 88]:
        wash(rect(x, -5, x + 2.4, 105), 'midori', .16, wob=.2, wet=2)
    mist(80, 14, .5)
    culms = [(30, 6.2, 1.5), (64, 5.2, -1), (82, 4.4, 2)]
    for x, w, lean in culms:
        nodes = np.arange(102, -8, -rng().uniform(14, 18))
        for y0, y1 in zip(nodes, nodes[1:]):
            xa, xb = x + lean * (100 - y0) / 100, x + lean * (100 - y1) / 100
            seg = shape([(xa - w / 2, y0 - .6), (xa + w / 2, y0 - .6), (xb + w / 2, y1 + .6), (xb - w / 2, y1 + .6)], smooth=False)
            wash(seg, 'moe', .8, wob=0, edge=.4, mod=gradient(xa - w / 2, 0, xa + w / 2, 0, 1.15, .55))
            wash(seg, 'midori', .5, wob=0, mod=gradient(xa - w / 2, 0, xa + w / 2, 0, 1, 0))
            line([(xa - w / 2, y0 - .6), (xb - w / 2, y1 + .6)], .3, 'fukamidori', .6, 't', 't', dry=.3)
            line([(xa + w * .2, y0 - 2), (xb + w * .2, y1 + 2)], .5, 'gofun', .35, 's', 'h', dry=.4)
            line([(xb - w / 2 - .3, y1), (xb + w / 2 + .3, y1 - .3)], .9, 'fukamidori', .9, 'b', 't', dry=.1)
            line([(xb - w / 2, y1 + 1), (xb + w / 2, y1 + .8)], .35, 'gofun', .6, 's', 'h', dry=0)
    def cluster(x, y, dirs, c='sumi', d=.9):
        for dx, dy in dirs:
            L = math.hypot(dx, dy)
            line([(x, y), (x + dx * .5 + dy * .1, y + dy * .5 - dx * .1), (x + dx, y + dy)], L * .22, c, d, 'b', 'h', dry=.15)
    for x, y, dirs in [(36, 26, [(14, 6), (12, 12), (6, 14), (16, -2)]), (26, 44, [(-14, 8), (-12, 13), (-6, 14)]), (58, 18, [(-12, 8), (-14, 2), (-8, 12)]), (68, 50, [(12, 10), (14, 3), (6, 13)]), (86, 30, [(12, 8), (10, 12), (-4, 13)]), (78, 70, [(-12, 6), (-10, 11)])]:
        line([(x - (dirs[0][0] > 0 and 6 or -6), y - 3), (x, y)], .4, 'fukamidori', .9, 's', 'h', dry=0)
        cluster(x, y, dirs, 'fukamidori' if y > 40 else 'sumi', .85)
    cluster(10, 12, [(10, 8), (12, 2)], 'midori', .4)
    cluster(96, 60, [(-10, 8), (-12, 2)], 'midori', .4)
    grass(-5, 105, 101, 50, (2, 6), 'midori', .6, .35)


def harvest():  # 禾
    sky('sora', .45, 0, 50, 'ki', .3)
    hills([(-5, 40), (20, 32), (44, 36), (70, 28), (105, 35)], 'ai', .3, 28, 50)
    mist(42, 6, .8)
    wash(rect(-5, 48, 105, 105), 'ki', .5, wob=.3, mod=gradient(0, 48, 0, 100, .4, 1))
    for i in range(70):
        x = rng().uniform(-4, 104); y = rng().uniform(52, 64)
        line([(x, y + 6), (x + .4, y), (x + 1.8, y + 1.4)], .3, 'kin', .6, 'b', 'h', dry=0)
    stalks = [(10, 30), (18, 36), (26, 26), (34, 40), (42, 30), (50, 22), (58, 34), (66, 28), (74, 38), (82, 26), (90, 34), (96, 42), (14, 48), (38, 52), (62, 50), (86, 52)]
    for x, top in stalks:
        lean = rng().uniform(-.4, .4)
        tipx = x + 5 + lean * 4
        stem = [(x - 2, 104), (x - .5, (104 + top) / 2), (x + 1, top + 4), (x + 3, top)]
        line(stem, .55, 'kin', .9, 't', 'h', dry=0)
        for side in (-1, 1):
            ly = rng().uniform(top + 20, 96)
            line([(x - 1.2, ly), (x - 1.2 + side * 6, ly - 8), (x - 1.2 + side * 11, ly - 6)], 1.6, 'matcha', .85, 'b', 'h', 'leaf', dry=0)
        head = [(x + 3, top), (x + 6, top + 2), (x + 8, top + 7), (x + 8.6, top + 13)]
        P, _ = resample(spline(head), .2)
        for j, f in enumerate(np.linspace(.04, .98, 13)):
            p = P[int(f * (len(P) - 1))]; q = P[min(len(P) - 1, int(f * (len(P) - 1)) + 4)]
            t = (q - p) / (np.linalg.norm(q - p) + 1e-9); n = np.array([-t[1], t[0]])
            sd = 1 if j % 2 else -1
            g = p + n * sd * .9 + t * .6
            m = ell(*g, 1.3, .75, math.degrees(math.atan2(t[1], t[0])) + sd * 30)
            wash(m, 'kin', .95, wob=0, edge=.6, gran=.2)
            line([tuple(g), tuple(g + t * 2.4 + n * sd * .8)], .1, 'cha', .7, 's', 'h', dry=0, wob=0)
        line(head, .35, 'cha', .9, 's', 'h', dry=0)
    for x, y, a in [(30, 14, 15), (62, 10, -10), (78, 16, 5)]:
        r = math.radians(a)
        d = np.array([math.cos(r), math.sin(r)]); n = np.array([-d[1], d[0]])
        b = np.array([x, y])
        line([tuple(b - d * 1), tuple(b + d * 6)], .6, 'aka', .95, 'b', 'h', dry=0)
        fill(ell(*(b - d * 1.4), .9, .8), 'aka', .95)
        for s_ in (1, -1):
            for off in (.2, 1.4):
                w = shape(arc(*(b + d * off + n * s_ * 3), 3.2, .9, 0, 360, math.degrees(math.atan2(n[1], n[0]))))
                fill(w, 'gofun', .4, .3, opaque=True)
                apply('usu', np.clip(w - blur(w, .5), 0, 1) * 1.6)


SCENES = {'kawa': river, 'ukanmuri': snow_house, 'madare': tea_house, 'gyoninben': ejiri, 'shinnyo': tokaido, 'kusa': irises, 'kozato': village,
          'hi': sunrise, 'tsuki': moon, 'ta': terraces, 'ishi': zen_garden, 'ame': shower, 'take': bamboo, 'nogi': harvest}
