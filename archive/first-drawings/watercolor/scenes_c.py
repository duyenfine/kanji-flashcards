from hk import *
import wc


def gloss(m, d=.35, w=None):
    apply('gofun', blur(m, 1) * d, opaque=True)


def katana():  # 刀
    wash(rect(-5, -5, 105, 105), 'ki', .14, wob=0, mod=gradient(0, 0, 0, 100, .6, 1.2))
    cloud = shape([(-5, 10), (20, 6), (46, 12), (70, 8), (105, 14), (105, 24), (72, 22), (48, 26), (20, 20), (-5, 24)])
    wash(cloud, 'kin', .45, wob=.8, edge=.5, gran=.6)
    cl = lambda x, o=0: (x, 44 - 5 * ((x - 10) / 80) ** 2 + o)
    base = shape([(12, 86), (86, 86), (88, 91), (10, 91)], smooth=False)
    wash(base, 'sumi', .9, wob=0, edge=.3)
    line([(12, 86.3), (86, 86.3)], .3, 'kin', .9, 't', 't', dry=0)
    for x, sg in ((26, -1), (72, 1)):
        post = [(x, 86), (x + sg * .4, 70), (x - sg * .2, 58), (x, 51)]
        line(post, 2.6, 'sumi', .95, 't', 't', dry=0)
        arm = [(x, 52), (x + sg * 2.4, 49.5), (x + sg * 3.6, 46.2), (x + sg * 3, 44)]
        line(arm, 1.6, 'sumi', .95, 't', 'h', dry=0)
        line([(x, 52), (x - sg * 1.8, 50), (x - sg * 2.6, 47.6)], 1.2, 'sumi', .95, 't', 'h', dry=0)
        line([(x - .4, 84), (x - .2, 70), (x - .6, 58)], .35, 'gofun', .35, 's', 'h', dry=0)
        fill(rect(x - 2.4, 78, x + 2.4, 79), 'kin', .9)
        line([(x - 4, 86.6), (x + 4, 86.6)], 1.6, 'sumi', .95, 't', 't', dry=0)
    top = [cl(x, -2.4) for x in np.arange(52, 93, 4)]
    bot = [cl(x, 2.0) for x in np.arange(92, 51, -4)]
    saya = shape(top + [(93.5, cl(93)[1])] + bot, smooth=True)
    wash(saya, 'sumi', .95, wob=0, edge=.2, gran=.1)
    line([cl(x, -1.4) for x in np.arange(54, 91, 6)], .45, 'gofun', .45, 's', 'h', dry=.2)
    fill(shape([cl(90.5, -2.4), cl(93.6, -1.2), cl(93.6, 1.2), cl(90.5, 2)], smooth=False), 'kin', .95)
    fill(shape([cl(52, -2.5), cl(54, -2.5), cl(54, 2.1), cl(52, 2.1)], smooth=False), 'kogecha', .9)
    fill(ell(*cl(60, 2.6), 1.4, 1), 'sumi', .95)
    blade = shape([cl(34.5, -1.7), cl(43, -1.75), cl(52, -1.8), cl(52, 1.7), cl(43, 1.6), cl(34.5, 1.5)], smooth=False)
    fill(blade, (.82, .84, .86), .95, .3, opaque=True)
    wash(blade, 'ai', .35, wob=0, mod=gradient(0, cl(43, -1.7)[1], 0, cl(43, 1.6)[1], 1, 0), gran=.1)
    ham = [cl(x, .55 + .35 * math.sin(x * 1.3)) for x in np.arange(34.5, 52.1, .8)]
    hm = shape(ham + [cl(52, 1.7), cl(34.5, 1.5)])
    fill(hm * blade, 'gofun', .85, .5, opaque=True)
    line([cl(34.5, -1.7), cl(52, -1.8)], .25, 'sumi', .7, 't', 't', dry=0, wob=0)
    line([cl(34.5, 1.5), cl(52, 1.7)], .2, 'usu', .6, 't', 't', dry=0, wob=0)
    fill(shape([cl(32, -2), cl(34.8, -2), cl(34.8, 1.9), cl(32, 1.8)], smooth=False), 'kin', .95)
    line([cl(33.4, -1.9), cl(33.4, 1.8)], .2, 'cha', .7, 't', 't', dry=0)
    tb = ell(*cl(31), 1.5, 6.8)
    wash(tb, 'kin', .95, wob=0, edge=.6, mod=gradient(0, 37, 0, 50, 1.2, .7), gran=.2)
    apply('kogecha', np.clip(tb - blur(tb, .6), 0, 1) * 2)
    tsuka = shape([cl(11, -2.3), cl(20, -2.5), cl(30, -2.6), cl(30, 2.4), cl(20, 2.3), cl(11, 2.1)], smooth=False)
    fill(tsuka, (.93, .91, .85), .95, .3, opaque=True)
    for x in np.arange(11, 30, 3):
        line([cl(x, -2.4), cl(x + 3, 2.3)], 1.2, 'ai', .95, 't', 't', dry=0, wob=0)
        line([cl(x, 2.3), cl(x + 3, -2.4)], 1.2, 'ai', .95, 't', 't', dry=0, wob=0)
    apply('sumi', np.clip(tsuka - blur(tsuka, .5), 0, 1) * 2)
    fill(ell(*cl(20, .2), 1.8, .9), 'kin', .95)
    fill(shape([cl(8.6, -2.2), cl(11.2, -2.4), cl(11.2, 2.2), cl(8.6, 1.8)]), 'sumi', .95)
    line([cl(9.6, -1.6), cl(9.6, 1.4)], .25, 'kin', .8, 't', 't', dry=0)
    for pts in [[cl(60, 2.6), (59, 52), (61, 58), (66, 62), (72, 61.5), (75, 57)], [cl(61, 2.8), (63, 54), (62.5, 62), (60, 70)], [(60, 70), (58.6, 75)], [(60, 70), (61.6, 75.4)], [(75, 57), (77, 62)]]:
        line(pts, 1.3, 'shu', .95, 'b', 't', dry=0)
    for t in np.linspace(.05, .95, 18):
        P = spline([cl(60, 2.6), (59, 52), (61, 58), (66, 62), (72, 61.5), (75, 57)])
        p = P[int(t * (len(P) - 1))]
        line([(p[0] - .4, p[1] - .4), (p[0] + .4, p[1] + .4)], .15, 'aka', .8, 't', 't', dry=0, wob=0)
    wash(ell(50, 92.5, 40, 1.6), 'usu', .3, wob=.3)


def noh_mask():  # 口
    halo = ell(50, 50, 40, 40)
    wash(halo, 'kin', .5, wob=1, edge=.6, gran=.6, mod=radial(50, 50, 40, .7, 1.1))
    wash(ell(53, 54, 24, 32), 'sumi', .3, wob=.3, wet=3)
    face = ell(50, 50, 22.5, 31)
    fill(face, (.97, .95, .89), .97, .5, opaque=True)
    wash(face, 'ki', .35, wob=0, mod=radial(50, 52, 30, 0, 1.2), gran=.3)
    wash(face, 'beni', .18, wob=0, mod=radial(40, 56, 8, 1, 0) + radial(60, 56, 8, 1, 0))
    hair = shape([(27.6, 44), (28.4, 32), (33, 24), (41, 20), (50, 19), (59, 20), (67, 24), (71.6, 32), (72.4, 44), (69, 34), (63, 27.5), (56, 25), (50.6, 29), (50, 26.5), (49.4, 29), (44, 25), (37, 27.5), (31, 34)])
    wash(hair, 'sumi', .95, wob=0, edge=.2, gran=.1)
    for s_ in (-1, 1):
        for k in range(3):
            line([(50 - s_ * (2 + k * 2.2), 27 + k * .4), (50 - s_ * (10 + k * 3), 29 + k * 1.4), (50 - s_ * (17 + k * 2), 36 + k * 3), (50 - s_ * (20.5 + k * .4), 46 + k * 3)], .55, 'sumi', .9, 's', 'h', dry=0)
    for s_ in (-1, 1):
        wash(ell(50 + s_ * 9.5, 33.5, 3.2, 1.6, s_ * 8), 'usu', .55, wob=.2, wet=1.6)
    for s_ in (-1, 1):
        cx = 50 + s_ * 9.5
        e = shape([(cx - 4.6, 45), (cx - 1.5, 44), (cx + 2, 44.2), (cx + 4.6, 45.4), (cx + 1.5, 46.2), (cx - 2, 46)])
        fill(e, 'sumi', .95, .3)
        line([(cx - 5, 44.6), (cx, 43.2), (cx + 5, 44.8)], .4, 'sumi', .7, 's', 'h', dry=0)
        line([(cx - 4.4, 46.6), (cx, 47.3), (cx + 4, 46.6)], .2, 'cha', .5, 's', 'h', dry=0)
    line([(48.6, 47), (48.2, 54), (47.4, 57.6), (49, 58.6)], .35, 'cha', .55, 's', 'h', dry=0)
    fill(ell(48, 58.6, .9, .45), 'cha', .5); fill(ell(52, 58.6, .9, .45), 'cha', .5)
    up = shape([(43, 65.4), (46, 64), (48.6, 64.4), (50, 65), (51.4, 64.4), (54, 64), (57, 65.4), (50, 66.4)])
    lo = shape([(43.4, 66), (50, 67), (56.6, 66), (54.4, 68.8), (50, 69.6), (45.6, 68.8)])
    wash(up, 'shu', .95, wob=0, edge=.4, gran=.1)
    wash(lo, 'shu', .85, wob=0, edge=.4, gran=.1)
    teeth = shape([(45, 65.8), (50, 66.2), (55, 65.8), (50, 67.2)])
    fill(teeth, 'sumi', .95, .2)
    line([(42.6, 65.4), (43.6, 65.8)], .3, 'aka', .6, 't', 'h', dry=0)
    line([(57.4, 65.4), (56.4, 65.8)], .3, 'aka', .6, 't', 'h', dry=0)
    apply('cha', np.clip(face - blur(face, 1.5), 0, 1) * .9)
    for s_ in (-1, 1):
        fill(ell(50 + s_ * 21, 42, .6, .6), 'sumi', .9)
        line([(50 + s_ * 21.5, 42), (50 + s_ * 27, 46), (50 + s_ * 30, 62), (50 + s_ * 28, 84)], .7, 'fuji', .9, 't', 'h', dry=0)
    gloss(ell(41, 38, 6, 3, -20), .25)


def sprout():  # 土
    sky('sora', .45, 0, 50)
    gl = [(-5, 53), (14, 51.6), (30, 52.6), (44, 51.2), (56, 52.4), (72, 51.4), (88, 52.8), (105, 51.8)]
    soil = shape(gl + [(105, 105), (-5, 105)])
    wash(soil, 'tsuchi', .7, wob=.2, mod=gradient(0, 52, 0, 100, 1, .5), edge=.3)
    wash(soil, 'kogecha', .6, wob=.5, mod=gradient(0, 52, 0, 66, 1, 0), edge=0)
    wash(soil, 'ki', .35, wob=.5, mod=gradient(0, 74, 0, 100, 0, 1), edge=0)
    for y in [64, 78]:
        line([(-5, y), (30, y + 1.5), (60, y - 1), (105, y + 1)], .4, 'kogecha', .3, 's', 'h', dry=.8)
    dots([(rng().uniform(-2, 102), rng().uniform(54, 100), rng().uniform(.15, .45)) for _ in range(260)], c='kogecha', d=.55)
    for _ in range(14):
        x, y = rng().uniform(4, 96), rng().uniform(58, 98)
        if abs(x - 50) < 8:
            continue
        r = rng().uniform(.8, 2.2)
        pm = ell(x, y, r * 1.3, r, rng().uniform(0, 180))
        wash(pm, 'hai', .7, wob=0, edge=.6)
        apply('sumi', np.clip(pm - blur(pm, .5), 0, 1) * .8)
    worm = [(66, 80), (70, 78), (74, 80.5), (78, 78.6), (82, 80)]
    wash(stroke(worm, 1.6, 't', 't', 'even', 0, .05), 'beni', .8, wob=0, edge=.5)
    for t in np.linspace(.1, .9, 9):
        P = spline(worm); p = P[int(t * (len(P) - 1))]
        line([(p[0], p[1] - .7), (p[0] + .1, p[1] + .7)], .12, 'aka', .6, 't', 't', dry=0, wob=0)
    line([(50, 57), (50.4, 66), (49.6, 76), (50.6, 88)], .7, (.92, .86, .7), .95, 't', 'h', dry=0)
    line([(50, 57), (50.4, 66), (49.6, 76), (50.6, 88)], .2, 'cha', .5, 't', 'h', dry=0)
    for y0, s_ in [(62, -1), (66, 1), (70, -1), (74, 1), (79, -1), (83, 1)]:
        L = rng().uniform(6, 11)
        line([(50, y0), (50 + s_ * L * .4, y0 + 2), (50 + s_ * L, y0 + 4 + rng().uniform(-1, 2))], .3, (.92, .86, .7), .95, 'b', 'h', dry=0)
        line([(50, y0), (50 + s_ * L * .4, y0 + 2), (50 + s_ * L, y0 + 4)], .1, 'cha', .5, 'b', 'h', dry=0)
    seed = ell(50, 57.5, 3.4, 2.4, -10)
    wash(seed, 'cha', .9, wob=0, edge=.6)
    line([(47, 58.4), (50, 56.6), (53, 57)], .3, 'kogecha', .9, 's', 'h', dry=0)
    stem = [(50, 56.5), (50.6, 48), (49.8, 40), (50.6, 33)]
    line(stem, 1.1, 'moe', .95, 't', 'h', dry=0)
    line(stem, .3, 'midori', .7, 't', 'h', dry=0)
    for s_ in (-1, 1):
        b = (50.4, 35)
        lf = [b, (50 + s_ * 4, 31.5), (50 + s_ * 11, 30.5), (50 + s_ * 16, 33)]
        lm = stroke(lf, 7.5, 's', 'h', 'leaf', 0, .05)
        wash(lm, 'moe', .9, wob=0, edge=.6, mod=gradient(50, 0, 50 + s_ * 16, 0, 1.15, .7))
        wash(lm, 'midori', .4, wob=0, mod=gradient(0, 30, 0, 36, 0, 1))
        line(lf, .3, 'midori', .8, 's', 'h', dry=0)
        for f in (.35, .55, .75):
            P = spline(lf); p = P[int(f * (len(P) - 1))]
            line([tuple(p), (p[0] + s_ * 2.4, p[1] - 2.2)], .15, 'midori', .6, 's', 'h', dry=0, wob=0)
            line([tuple(p), (p[0] + s_ * 2.2, p[1] + 1.8)], .15, 'midori', .6, 's', 'h', dry=0, wob=0)
        line([(50.6, 33), (50.4, 30), (51.4, 27.6)], .6, 'moe', .9, 'b', 'h', dry=0)
    tl = stroke([(51, 31), (53.6, 26.6), (56.4, 26)], 3.2, 's', 'h', 'leaf', 0, .05)
    wash(tl, 'midori', .8, wob=0, edge=.5)
    dw = ell(60.5, 33.2, 1.5, 1.4)
    fill(dw, 'gofun', .85, .3, opaque=True)
    apply('ai', np.clip(dw - blur(dw, .5), 0, 1) * 1.5)
    fill(ell(60, 32.6, .4, .4), 'gofun', 1, .2, opaque=True)
    grass(-4, 36, 52.4, 26, (2, 6), 'midori', .75, .35)
    grass(64, 104, 52.4, 26, (2, 6), 'midori', .75, .35)


def daruma():  # 目
    wash(ell(50, 50, 40, 40), 'kin', .25, wob=1, edge=.5, gran=.5)
    wash(ell(52, 91, 30, 3.5), 'usu', .35, wob=.4)
    body = shape([(50, 16), (66, 20), (77, 34), (80, 54), (76, 74), (64, 87), (50, 90), (36, 87), (24, 74), (20, 54), (23, 34), (34, 20)])
    wash(body, 'shu', .95, wob=0, edge=.35, gran=.2)
    wash(body, 'aka', .55, wob=0, mod=radial(42, 34, 58, 0, 1.2))
    apply('gofun', blur(ell(36, 30, 6, 10, 30), 4) * .35, opaque=True)
    face = shape([(50, 27), (60, 28.6), (66.5, 36), (67.4, 46), (64, 55.6), (56, 60), (50, 60.6), (44, 60), (36, 55.6), (32.6, 46), (33.5, 36), (40, 28.6)])
    fill(face, (.98, .96, .9), .97, .4, opaque=True)
    wash(face, 'ki', .2, wob=0, mod=radial(50, 44, 20, 0, 1))
    line([(50, 27), (60, 28.6), (66.5, 36), (67.4, 46), (64, 55.6), (56, 60), (50, 60.6), (44, 60), (36, 55.6), (32.6, 46), (33.5, 36), (40, 28.6), (50, 27)], .7, 'kin', .95, 't', 't', dry=0)
    for s_ in (-1, 1):
        line([(50 + s_ * 2.4, 35.4), (50 + s_ * 7, 32.2), (50 + s_ * 13, 32.4), (50 + s_ * 15.6, 35.6)], 2.6, 'sumi', .95, 'b', 'h', dry=.35)
        for k in range(4):
            line([(50 + s_ * (6 + k * 2.4), 33.6 - k * .2), (50 + s_ * (7.6 + k * 2.6), 30.4 - k * .3)], .45, 'sumi', .85, 'b', 'h', dry=0)
    for cx in (42, 58):
        e = ell(cx, 43.6, 4.6, 4.6)
        fill(e, 'gofun', 1, .3, opaque=True)
        line(arc(cx, 43.6, 4.6, 4.6, 0, 360, n=40), .7, 'sumi', .95, 't', 't', dry=0, wob=0)
    fill(ell(58, 43.6, 3.2, 3.2), 'sumi', .97, .3)
    fill(ell(57, 42.6, .8, .8), 'gofun', 1, .2, opaque=True)
    fill(ell(50, 49.4, 1.6, 1.1), 'beni', .9)
    line([(48.2, 50.4), (50, 51.4), (51.8, 50.4)], .3, 'aka', .7, 's', 'h', dry=0)
    for s_ in (-1, 1):
        line([(50 - s_ * .8, 52.6), (50 + s_ * 5, 52), (50 + s_ * 9, 54), (50 + s_ * 10.4, 51.4)], 1.2, 'sumi', .95, 'b', 'h', dry=.2)
        for k in range(6):
            line([(50 + s_ * (11 + k * 1.1), 46 + k * 2), (50 + s_ * (12.6 + k * .9), 47.6 + k * 2.2)], .45, 'sumi', .85, 'b', 'h', dry=0)
    line([(46, 56.6), (50, 57.6), (54, 56.6)], .7, 'sumi', .9, 'b', 'h', dry=0)
    G = lambda p, w=1.3, en='t': fill(stroke(p, w, 'b', en, None, .3, .08), (.93, .77, .38), .97, .3, opaque=True)
    G([(39.4, 66), (40.6, 67.4)], 1.6)
    G([(37, 69.4), (43.4, 69), (39.4, 74)], 1.2, 'h')
    G([(40.8, 72), (41, 84)], 1.4)
    G([(42.4, 75.2), (44, 77)], 1)
    G([(47.6, 66.2), (60.4, 65.8)], 1.2)
    G([(50, 68.6), (50.2, 72.4)], 1); G([(50, 68.6), (57.8, 68.4), (57.6, 72.2)], 1); G([(50.2, 72), (57.6, 72)], 1)
    G([(48.6, 74.6), (48.8, 84.2)], 1.1); G([(48.6, 74.6), (59.6, 74.4), (59.4, 84.2)], 1.1)
    G([(54.1, 74.8), (54.1, 84)], 1); G([(48.8, 79.4), (59.4, 79.2)], 1); G([(48.8, 83.8), (59.4, 83.8)], 1)
    gloss(ell(36, 30, 3.5, 7, 30), .3)


def shrine():  # 示
    sky('midori', .3, 0, 70)
    for x in [6, 18, 84, 96]:
        wash(rect(x, -5, x + 3, 80), 'kogecha', .35, wob=.2, wet=1.5)
    for cx, cy in [(10, 14), (24, 22), (88, 12), (76, 24), (94, 30)]:
        wash(ell(cx, cy, 14, 8), 'fukamidori', .5, wob=1.2, edge=.4)
    st1 = rect(14, 82, 86, 90); st2 = rect(22, 74, 78, 82)
    for m in (st1, st2):
        wash(m, 'hai', .75, wob=.1, edge=.6, var=.4)
        apply('sumi', np.clip(m - blur(m, .5), 0, 1) * .8)
    wash(rect(-5, 90, 105, 105), 'hai', .3, wob=.4)
    bodym = rect(34, 46, 66, 74)
    wash(bodym, 'cha', .85, wob=0, edge=.4)
    for x in [34.5, 50, 65.5]:
        line([(x, 46), (x, 74)], .7, 'kogecha', .9, 't', 't', dry=0)
    for x0 in (35.5, 50.6):
        dm = rect(x0, 49, x0 + 13.8, 72)
        wash(dm, 'kogecha', .4, wob=0, edge=.4)
        for y in [52, 69]:
            fill(rect(x0 + 1, y, x0 + 12.8, y + .9), 'kin', .9)
    fill(ell(48.6, 61, .7, .7), 'kin', .95); fill(ell(51.6, 61, .7, .7), 'kin', .95)
    roof = shape([(24, 48), (30, 40), (40, 33.6), (50, 32), (60, 33.6), (70, 40), (76, 48), (70, 46.4), (60, 41.6), (50, 40.4), (40, 41.6), (30, 46.4)])
    wash(roof, 'midori', .75, wob=.1, edge=.5)
    wash(roof, 'ai', .35, wob=0, mod=gradient(0, 32, 0, 48, 0, 1))
    tiles(26, 74, 36, 47, 'fukamidori', .45, 2)
    line([(23, 48.4), (30, 40.2), (40, 33.6), (50, 32), (60, 33.6), (70, 40.2), (77, 48.4)], .7, 'sumi', .85, 'b', 'h', dry=0)
    for s_ in (-1, 1):
        line([(50 + s_ * 2, 33), (50 - s_ * 4, 25)], .9, 'kogecha', .95, 't', 't', dry=0)
    for x in (44, 50, 56):
        fill(stroke([(x - 2, 31), (x + 2, 31)], 1.4, 't', 't', 'even', 0, .05), 'kogecha', .95)
        fill(ell(x - 2, 31, .7, .7), 'kin', .95); fill(ell(x + 2, 31, .7, .7), 'kin', .95)
    rope = [(30, 47.6), (40, 50.6), (50, 51.4), (60, 50.6), (70, 47.6)]
    wash(stroke(rope, 2, 't', 't', 'even', 0, .05), 'ki', .9, wob=0, edge=.4)
    for t in np.linspace(.02, .98, 26):
        P = spline(rope); p = P[int(t * (len(P) - 1))]
        line([(p[0] - .5, p[1] - .9), (p[0] + .6, p[1] + .9)], .25, 'cha', .8, 't', 't', dry=0, wob=0)
    for x in (38, 50, 62):
        y = 51 if x == 50 else 50.2
        zz = [(x, y), (x + 1.6, y + 1.2), (x - .6, y + 3), (x + 1.4, y + 4.6), (x - .4, y + 6.6), (x + 1.2, y + 8)]
        outlined(stroke(zz, 1.4, 't', 't', 'even', 0, 0), ec='usu', ed=.7, ew=.4)
    for x in (28, 72):
        line([(x, 74), (x, 66)], 2.4, (.96, .94, .88), .97, 't', 't', dry=0)
        apply('usu', np.clip(stroke([(x, 74), (x, 66)], 2.4, 't', 't', 'even', 0, 0) - blur(stroke([(x, 74), (x, 66)], 2.4, 't', 't', 'even', 0, 0), .4), 0, 1) * 1.2)
        fl = shape([(x, 59.4), (x + 1.4, 63), (x + .9, 65.4), (x - .9, 65.4), (x - 1.4, 63)])
        wash(fl, 'shu', .95, wob=0, edge=.3)
        fill(ell(x, 64, .5, 1), 'ki', .95)
        apply('ki', blur(ell(x, 63, 3, 3), 3) * .35)
    for x in (40, 60):
        b = shape([(x - 1.6, 74), (x + 1.6, 74), (x + 1.8, 70), (x + .8, 67.6), (x + .5, 66), (x - .5, 66), (x - .8, 67.6), (x - 1.8, 70)])
        fill(b, (.97, .96, .92), .97, .3, opaque=True)
        apply('usu', np.clip(b - blur(b, .4), 0, 1) * 1.2)
        fill(rect(x - 1.75, 70, x + 1.75, 71), 'ai', .8)


def bales():  # 米
    wash(rect(-5, -5, 105, 105), 'ki', .2, wob=0, mod=gradient(0, 0, 0, 100, .5, 1))
    wash(rect(-5, 84, 105, 105), 'cha', .3, wob=.2)
    def bale(cx, cy, w, h):
        body = shape([(cx - w / 2 + h * .2, cy - h / 2), (cx + w / 2 - h * .2, cy - h / 2), (cx + w / 2, cy), (cx + w / 2 - h * .2, cy + h / 2), (cx - w / 2 + h * .2, cy + h / 2), (cx - w / 2, cy)])
        wash(body, 'ki', .9, wob=0, edge=.5)
        wash(body, 'kin', .5, wob=0, mod=gradient(0, cy - h / 2, 0, cy + h / 2, 0, 1))
        paths = [[(cx - w / 2 + 2, y), (cx + w / 2 - 2, y + rng().uniform(-.4, .4))] for y in np.arange(cy - h / 2 + 1, cy + h / 2, .9)]
        apply('cha', lines(paths, .16) * body * .55)
        for f in (-.3, 0, .3):
            x = cx + f * w
            rp = [(x - .6, cy - h / 2 - .4), (x + .6, cy), (x - .6, cy + h / 2 + .4)]
            wash(stroke(rp, 1.6, 't', 't', 'even', 0, 0), 'cha', .9, wob=0, edge=.4)
            for t in np.linspace(.05, .95, 9):
                y = cy - h / 2 + t * h
                line([(x - .8, y - .5), (x + .8, y + .5)], .15, 'kogecha', .8, 't', 't', dry=0, wob=0)
        cap = ell(cx - w / 2 + h * .15, cy, h * .3, h * .52)
        wash(cap, 'kin', .9, wob=0, edge=.6)
        for a in range(0, 360, 20):
            r = math.radians(a)
            line([(cx - w / 2 + h * .15, cy), (cx - w / 2 + h * .15 + h * .28 * math.cos(r), cy + h * .5 * math.sin(r))], .12, 'cha', .7, 't', 't', dry=0, wob=0)
        line(arc(cx - w / 2 + h * .15, cy, h * .3, h * .52, 0, 360, n=30), .35, 'kogecha', .8, 't', 't', dry=0)
        line([(cx - w / 2 + h * .2, cy - h / 2), (cx + w / 2 - h * .2, cy - h / 2), (cx + w / 2, cy), (cx + w / 2 - h * .2, cy + h / 2), (cx - w / 2 + h * .2, cy + h / 2)], .4, 'kogecha', .8, 's', 'h', dry=0)
    bale(32, 72, 36, 17)
    bale(70, 72, 36, 17)
    bale(51, 55, 36, 17)
    gr = np.zeros((S, S), np.float32)
    for _ in range(90):
        x = 50 + rng().normal(0, 9); y = 88 + abs(rng().normal(0, 2.4))
        gr = np.maximum(gr, ell(x, y, .75, .45, rng().uniform(0, 180)))
    outlined(gr, 'gofun', 'usu', .97, .7, .35)
    masu = shape([(74, 84), (90, 84), (89, 95), (75, 95)], smooth=False)
    wash(masu, 'ki', .55, wob=0, edge=.5)
    paths = [[(76 + k * 1.4, 85), (76 + k * 1.3, 94.6)] for k in range(10)]
    apply('cha', lines(paths, .12) * masu * .5)
    heap = shape([(73.6, 84.4), (78, 80.4), (82, 79.6), (86, 80.4), (90.4, 84.4)])
    fill(heap, 'gofun', .95, .4, opaque=True)
    apply('usu', np.clip(heap - blur(heap, .5), 0, 1) * 1.2)
    line([(74, 84), (90, 84), (89, 95), (75, 95), (74, 84)], .35, 'kogecha', .85, 't', 't', dry=0)


def temari():  # 糸
    wash(ell(46, 80, 26, 3.6), 'usu', .35, wob=.3)
    c = (44, 54); r = 24
    ball = ell(*c, r, r)
    fill(ball, 'bero', .92, .3)
    pole = (44, 42)
    for k in range(16):
        a = math.radians(k * 22.5)
        end = (c[0] + r * math.cos(a), c[1] + r * math.sin(a))
        mid = (pole[0] + (end[0] - pole[0]) * .55 - math.sin(a) * 1.5, pole[1] + (end[1] - pole[1]) * .55 + math.cos(a) * 1.5)
        m = stroke([pole, mid, end], .9, 't', 'h', 'even', 0, 0) * ball
        fill(m, ['shu', 'gofun', 'kin'][k % 3], .95, .3, opaque=True)
    for k in range(8):
        a0 = math.radians(k * 45); a1 = math.radians(k * 45 + 22.5); a2 = math.radians(k * 45 + 45)
        p1 = (pole[0] + 10 * math.cos(a0), pole[1] + 10 * math.sin(a0))
        p2 = (pole[0] + 16 * math.cos(a1), pole[1] + 16 * math.sin(a1))
        p3 = (pole[0] + 10 * math.cos(a2), pole[1] + 10 * math.sin(a2))
        pm = shape([pole, p1, p2, p3], smooth=False) * ball
        fill(pm, 'shu' if k % 2 else 'momo', .92, .4, opaque=True)
        paths = [[pole, ((p1[0] + p2[0]) / 2 * f + pole[0] * (1 - f), (p1[1] + p2[1]) / 2 * f + pole[1] * (1 - f))] for f in (.5, .8)]
        apply('aka', lines([[pole, p2]], .12) * pm * .7)
    eq = arc(c[0], c[1] + 6, r * .98, 8, 0, 180)
    fill(stroke(eq, 1.3, 't', 't', 'even', 0, 0) * ball, 'ki', .95, .3, opaque=True)
    fill(ell(*pole, 2, 2), 'ki', .95, .3, opaque=True)
    apply('sumi', ball * np.clip(radial(38, 44, 30, -0.1, .75), 0, 1))
    apply('gofun', blur(ell(36, 42, 5, 3.4, -30), 2.5) * .5, opaque=True)
    apply('sumi', np.clip(ball - blur(ball, .6), 0, 1) * 1.4)
    for (sx, sy, tc) in [(78, 66, 'shu'), (86, 82, 'kin')]:
        top = ell(sx, sy - 7, 6, 2)
        bot = ell(sx, sy + 7, 6, 2)
        th = rect(sx - 4.6, sy - 7, sx + 4.6, sy + 7)
        wash(th, tc, .95, wob=0, edge=.4)
        paths = [[(sx - 4.6, y), (sx + 4.6, y + .5)] for y in np.arange(sy - 6.6, sy + 7, .8)]
        apply('sumi', lines(paths, .1) * th * .3)
        wash(th, 'sumi', .35, wob=0, mod=gradient(sx - 4.6, 0, sx + 4.6, 0, 0, 1))
        for m in (top, bot):
            wash(m, 'kogecha', .9, wob=0, edge=.4)
        fill(ell(sx, sy - 7, 1.3, .5), 'sumi', .9)
    line([(74, 60), (66, 58), (58, 64), (60, 74), (52, 80), (40, 84), (26, 86)], .5, 'shu', .95, 's', 'h', dry=0)
    line([(16, 90), (34, 80)], .4, (.75, .76, .78), .97, 't', 'h', dry=0)
    fill(ell(17, 89.4, .7, .3, -30), 'gofun', 1, .2, opaque=True)


def kimono():  # 衣
    wash(rect(-5, -5, 105, 105), 'ki', .12, wob=0)
    for y, x0, x1 in [(12, 6, 94), (24, 10, 90)]:
        line([(x0, y + 1), (50, y), (x1, y + 1)], 2 if y == 12 else 1.4, 'sumi', .95, 't', 't', dry=0)
    line([(3, 9.6), (8, 12.6)], 1.6, 'sumi', .95, 'b', 't', dry=0)
    line([(97, 9.6), (92, 12.6)], 1.6, 'sumi', .95, 'b', 't', dry=0)
    for x in (12, 88):
        line([(x, 12), (x, 92)], 1.6, 'sumi', .95, 't', 't', dry=0)
        line([(x - 5, 92.5), (x + 5, 92.5)], 1.6, 'sumi', .95, 'b', 't', dry=0)
    kim = shape([(16, 14), (84, 14), (85, 64), (68, 66), (67, 90), (33, 90), (32, 66), (15, 64)], smooth=False)
    kim = blur(kim, .3)
    fill(kim, 'gofun', .5, .3, opaque=True)
    wash(kim, 'bero', .92, wob=.2, edge=.3, mod=gradient(0, 14, 0, 86, 1.1, .2), gran=.2)
    for row, y in enumerate(np.arange(66, 92, 3)):
        for x in np.arange(33 + (row % 2) * 2.4, 68, 4.8):
            line(arc(x, y + 2, 2.4, 2.4, 180, 180), .25, 'gofun', .75, 't', 't', dry=0, wob=0)
            line(arc(x, y + 2, 1.4, 1.4, 180, 180), .2, 'gofun', .6, 't', 't', dry=0, wob=0)
    apply('gofun', (1 - kim) * 0, opaque=True)
    cm = shape([(20, 30), (30, 26), (40, 29), (38, 34), (26, 35)]) + shape([(56, 40), (68, 36), (80, 40), (74, 45), (60, 45)])
    fill(np.clip(cm, 0, 1) * kim, (.86, .69, .32), .95, .6, opaque=True)
    wash(np.clip(cm, 0, 1) * kim, 'kin', .4, wob=.5, edge=.8)
    for cx, cy in [(24, 44), (34, 52), (62, 28), (76, 54), (46, 40), (58, 58), (22, 58), (80, 30)]:
        fl = np.zeros((S, S), np.float32)
        for k in range(5):
            a = math.radians(k * 72 - 90)
            fl = np.maximum(fl, ell(cx + 1.1 * math.cos(a), cy + 1.1 * math.sin(a), 1, .8, k * 72 - 90))
        outlined(fl * kim, 'gofun', 'beni', .95, .7, .4)
        fill(ell(cx, cy, .5, .5), 'shu', .9)
    for pts in [[(15.5, 62.6), (32, 64.6)], [(84.5, 62.6), (68, 64.6)], [(33.5, 89.4), (66.5, 89.4)]]:
        line(pts, 1.2, 'shu', .95, 't', 't', dry=0)
    line([(16, 14), (15, 64), (32, 66), (33, 90), (67, 90), (68, 66), (85, 64), (84, 14)], .35, 'sumi', .7, 't', 't', dry=0)
    line([(32, 30), (32, 64)], .25, 'sumi', .5, 't', 't', dry=0)
    line([(68, 30), (68, 64)], .25, 'sumi', .5, 't', 't', dry=0)
    line([(44, 14), (47.4, 24), (50, 33)], 2.2, 'gofun', .95, 't', 'h', dry=0)
    line([(56, 14), (52.6, 24), (50, 33)], 2.2, 'gofun', .95, 't', 'h', dry=0)
    line([(45.8, 14), (48.8, 23), (50.6, 30)], .8, 'shu', .95, 't', 'h', dry=0)
    line([(50, 33), (54, 60), (56, 90)], .3, 'sumi', .55, 's', 'h', dry=0)
    obi = shape([(86, 23), (93, 23), (94, 70), (90, 72.4), (86.4, 70)], smooth=False)
    wash(obi, 'kin', .95, wob=0, edge=.5)
    for y in np.arange(27, 70, 4):
        line([(86.4, y), (90, y + 1.6), (93.6, y)], .25, 'shu', .8, 't', 't', dry=0)
    line([(86, 23), (86.4, 70), (90, 72.4), (94, 70), (93, 23)], .3, 'kogecha', .8, 't', 't', dry=0)


def scroll():  # 言
    wash(rect(-5, -5, 105, 105), 'ki', .2, wob=0)
    wash(rect(-5, 90, 105, 105), 'cha', .55, wob=0, edge=.3)
    line([(-5, 90), (105, 90)], .4, 'kogecha', .8, 't', 't', dry=0)
    line([(45, 4), (50, 1), (55, 4)], .3, 'sumi', .8, 't', 't', dry=0)
    mount = rect(28, 6, 72, 86)
    wash(mount, 'kin', .7, wob=0, edge=.3, gran=.4)
    for y in np.arange(8, 86, 3):
        for x in np.arange(30 + (y % 6) * .5, 72, 3):
            fill(ell(x, y, .5, .35), 'cha', .35)
    fill(rect(28, 14, 72, 15.4), 'shu', .9); fill(rect(28, 73, 72, 74.4), 'shu', .9)
    pap = rect(32, 15.4, 68, 73)
    fill(pap, (.97, .95, .9), .98, .2, opaque=True)
    wash(pap, 'ki', .12, wob=0)
    for x in (36.5, 63.5):
        line([(x, 6), (x, 14)], 1, 'usu', .6, 't', 't', dry=0)
    S_ = 1.0
    dot(50.5, 24.6, .9) if False else None
    fill(shape([(48.6, 22.6), (50.6, 23), (52.4, 25.6), (51.6, 27), (49.8, 25.6)]), 'sumi', .95, .3)
    line([(38, 32), (50, 30.8), (62.5, 31.6)], 2.4, 'sumi', .95, 'b', 't', dry=.6)
    line([(41.5, 38), (51, 37.2), (58.6, 37.8)], 1.9, 'sumi', .95, 'b', 't', dry=.6)
    line([(41.5, 44), (51, 43.2), (58.6, 43.8)], 1.9, 'sumi', .95, 'b', 't', dry=.6)
    line([(41.6, 50), (42, 57), (42, 62)], 2, 'sumi', .95, 'b', 't', dry=.5)
    line([(41.8, 50.2), (50, 49.4), (58.2, 49.8), (58, 56), (57.6, 62)], 1.9, 'sumi', .95, 'b', 't', dry=.5)
    line([(42.4, 61.4), (50, 61), (57.4, 61.4)], 1.7, 'sumi', .95, 'b', 't', dry=.5)
    for y in (64.5, 66.6):
        line([(64.6, y), (65.6, y + .3)], .35, 'sumi', .85, 'b', 'h', dry=0)
    seal(63.4, 68.2, 2.6)
    rod = shape([(27, 86), (73, 86), (73, 88.4), (27, 88.4)], smooth=False)
    wash(rod, 'kogecha', .9, wob=0, edge=.3)
    for x in (24.6, 75.4):
        fill(ell(x, 87.2, 2.4, 1.8), (.93, .9, .82), .97, .3, opaque=True)
        apply('cha', np.clip(ell(x, 87.2, 2.4, 1.8) - blur(ell(x, 87.2, 2.4, 1.8), .5), 0, 1) * 1.5)
    fill(rect(27, 4.8, 73, 6.4), 'kogecha', .9)
    vase = shape([(82, 89.6), (90, 89.6), (91, 84), (88.6, 77), (88.8, 72), (83.2, 72), (83.4, 77), (81, 84)])
    wash(vase, 'matcha', .8, wob=0, edge=.6, mod=gradient(81, 0, 91, 0, .7, 1.2))
    line([(86, 72), (84, 62), (82, 56)], .5, 'kogecha', .9, 'b', 'h', dry=0)
    for (lx, ly, a) in [(84.2, 64, -150), (85, 68, -30)]:
        r = math.radians(a)
        wash(stroke([(lx, ly), (lx + 5 * math.cos(r), ly + 5 * math.sin(r))], 2.6, 's', 'h', 'leaf', 0, 0), 'fukamidori', .9, wob=0)
    fl = np.zeros((S, S), np.float32)
    for k in range(5):
        a = math.radians(k * 72 - 90)
        fl = np.maximum(fl, ell(81.6 + 1.6 * math.cos(a), 55 + 1.6 * math.sin(a), 1.7, 1.4, k * 72 - 90))
    wash(fl, 'aka', .95, wob=0, edge=.6)
    fill(ell(81.6, 55, .9, .9), 'ki', .95)


def shells():  # 貝
    sand = rect(-5, -5, 105, 105)
    wash(sand, 'ki', .3, wob=0, mod=gradient(0, 0, 0, 100, .5, 1))
    wash(sand, 'tsuchi', .2, wob=1, mod=lowfreq(6))
    for y in np.arange(8, 100, 5):
        line([(x, y + 1.2 * math.sin(x / 9 + y)) for x in np.arange(-4, 106, 8)], .3, 'cha', .3, 's', 'h', dry=.6)
    dots([(rng().uniform(0, 100), rng().uniform(0, 100), rng().uniform(.1, .3)) for _ in range(300)], c='cha', d=.35)
    def clam(cx, cy, s, inside):
        u = (cx, cy + 12 * s)
        rim = arc(cx, cy, 15 * s, 12 * s, 180, 180, n=20)
        pts = [u] + [(cx - 15 * s, cy + 1 * s)] + rim[1:-1] + [(cx + 15 * s, cy + 1 * s)]
        m = shape(pts)
        wash(blur(ell(cx + 2, cy + 3, 15 * s, 12 * s), 2), 'usu', .2, wob=0)
        if inside:
            wash(m, 'kin', .9, wob=.3, edge=.6, gran=.5)
            fill(shape(arc(cx, cy + 2 * s, 10 * s, 7.5 * s, 180, 180) + [(cx, cy + 9 * s)]), 'gofun', .7, .5, opaque=True)
            for k in range(5):
                a = math.radians(k * 72 - 90)
                x0, y0 = cx - 2 * s, cy + 1 * s
                fill(ell(x0 + 1.4 * s * math.cos(a), y0 + 1.4 * s * math.sin(a), 1.2 * s, 1 * s, k * 72), 'shu', .85)
            fill(ell(cx - 2 * s, cy + 1 * s, .5 * s, .5 * s), 'ki', .95)
            for k, (lx, ly) in enumerate([(4, -1), (6, 2), (2, 3)]):
                wash(stroke([(cx + lx * s - 1.5 * s, cy + ly * s), (cx + lx * s + 1.5 * s, cy + ly * s - 1)], 1.2 * s, 's', 'h', 'leaf', 0, 0), 'midori', .85, wob=0)
            line(arc(cx, cy, 15 * s, 12 * s, 180, 180, n=20), .9 * s, 'cha', .85, 't', 't', dry=0)
        else:
            wash(m, 'ki', .8, wob=.3, edge=.6)
            for k, f in enumerate(np.linspace(.25, .95, 7)):
                bandm = shape([u] + arc(cx, cy + 12 * s * (1 - f), 15 * s * f, 12 * s * f, 180, 180, n=16)) * m
                if k % 2:
                    wash(bandm - shape([u] + arc(cx, cy + 12 * s * (1 - f + .08), 15 * s * (f - .08), 12 * s * (f - .08), 180, 180, n=16)) * m, 'cha', .7, wob=0, edge=0)
                line(arc(cx, cy + 12 * s * (1 - f), 15 * s * f, 12 * s * f, 186, 168, n=16), .2, 'kogecha', .6, 't', 't', dry=0, wob=0)
            for a in np.linspace(190, 350, 12):
                r = math.radians(a)
                line([u, (cx + 15 * s * math.cos(r), cy + 12 * s * math.sin(r))], .12, 'cha', .5, 't', 't', dry=0, wob=0)
            gloss(ell(cx - 4 * s, cy - 4 * s, 4 * s, 2 * s, -20), .3)
        line(pts + [u], .45, 'kogecha', .9, 't', 't', dry=0)
    clam(34, 46, 1.25, True)
    clam(60, 72, 1.0, False)
    cw = ell(78, 40, 9, 6, -20)
    wash(cw, 'cha', .7, wob=0, edge=.5, mod=radial(76, 38, 10, .6, 1.2))
    dots([(78 + rng().uniform(-7, 7), 40 + rng().uniform(-4, 4), rng().uniform(.3, .7)) for _ in range(30)], c='kogecha', d=.6)
    gloss(ell(75, 37, 4, 1.6, -20), .5)
    apply('kogecha', np.clip(cw - blur(cw, .6), 0, 1) * 2)
    sp = [(20, 80), (24, 76), (28, 78.6), (25, 82), (21, 80)]
    con = shape([(14, 86), (20, 76), (28, 74), (32, 79), (26, 86)])
    wash(con, 'beni', .7, wob=0, edge=.6, mod=gradient(14, 86, 32, 74, 1, .5))
    for k in range(4):
        line(arc(26, 79, 5 - k * 1.1, 4 - k * .9, 200 + k * 30, 220), .3, 'aka', .7, 't', 'h', dry=0)
    line([(14, 86), (20, 76), (28, 74), (32, 79), (26, 86), (14, 86)], .35, 'aka', .8, 't', 't', dry=0)


def wheel():  # 車
    wash(rect(-5, -5, 105, 105), 'ki', .18, wob=0)
    cx, cy, r = 52, 44, 30
    for k in range(14):
        a = math.radians(k * 360 / 14 + 8)
        line([(cx + 5 * math.cos(a), cy + 5 * math.sin(a)), (cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a))], 1.1, 'sumi', .95, 't', 't', dry=0, wob=0)
    rim = ell(cx, cy, r, r) - ell(cx, cy, r - 4, r - 4)
    wash(np.clip(rim, 0, 1), 'sumi', .95, wob=0, edge=.3, gran=.1)
    for k in range(16):
        a = k * 22.5
        r_ = math.radians(a)
        pm = shape(arc(cx, cy, r + .3, r + .3, a - 3, 6, n=5) + arc(cx, cy, r - 4.3, r - 4.3, a + 3, -6, n=5), smooth=False)
        wash(pm, 'kin', .95, wob=0, edge=.5)
    line(arc(cx, cy, r - 2, r - 2, 0, 360, n=80), .25, 'kin', .8, 't', 't', dry=0, wob=0)
    hub = ell(cx, cy, 6, 6)
    wash(hub, 'kin', .95, wob=0, edge=.6, mod=radial(cx - 2, cy - 2, 7, .7, 1.2))
    fill(ell(cx, cy, 2.4, 2.4), 'sumi', .95)
    for k in range(8):
        a = math.radians(k * 45)
        fill(ell(cx + 4.4 * math.cos(a), cy + 4.4 * math.sin(a), .45, .45), 'kogecha', .9)
    gloss(shape(arc(cx, cy, r - .5, r - .5, 200, 50) + arc(cx, cy, r - 3, r - 3, 250, -50)), .35)
    wave = shape([(-5, 58), (14, 54), (30, 60), (50, 56), (70, 61), (88, 55), (105, 59), (105, 105), (-5, 105)])
    wash(wave, 'bero', .75, wob=.2, edge=.3, mod=gradient(0, 56, 0, 100, .6, 1.1))
    apply('gofun', wave * .15, opaque=True)
    for k in range(7):
        y = 58 + k * 6
        ph = rng().uniform(0, 10)
        pts = [(x, y + 2.4 * math.sin(x / 8 + ph)) for x in np.arange(-6, 108, 5)]
        fill(stroke(pts, 1.1 if k % 2 == 0 else .6, 's', 'h', None, .3, .15) * wave, 'gofun', .85, .3, opaque=True)
        fill(stroke([(p[0], p[1] + 1.6) for p in pts], .4, 's', 'h', None, .3, .15) * wave, 'ai', .7, .3)
    for x, y in [(26, 66), (60, 78), (80, 64), (40, 88)]:
        for k in range(3):
            line(arc(x + k * 1.6, y, 3 - k * .8, 2.4 - k * .6, 160, 220), .45, 'gofun', .9, 's', 'h', dry=0)
    for x, y, c in [(20, 72, 'shu'), (70, 70, 'ki'), (54, 90, 'shu'), (88, 84, 'aka')]:
        lf = np.zeros((S, S), np.float32)
        for k in range(5):
            a = math.radians(-90 + (k - 2) * 38)
            lf = np.maximum(lf, stroke([(x, y), (x + 3.2 * math.cos(a), y + 3.2 * math.sin(a))], 1.6, 's', 'h', 'leaf', 0, 0))
        wash(lf, c, .95, wob=0, edge=.5)


def koban():  # 金
    tray = ell(50, 64, 44, 26)
    wash(tray, 'sumi', .92, wob=0, edge=.3, gran=.15)
    line(arc(50, 64, 41, 23.5, 0, 360, n=80), .5, 'kin', .7, 't', 't', dry=0, wob=0)
    gloss(shape(arc(50, 64, 42, 25, 200, 60) + arc(50, 64, 38, 22, 260, -60)), .25)
    def coin(cx, cy, rot, s=1):
        m = ell(cx, cy, 6.4 * s, 10 * s, rot)
        wash(ell(cx + 1.2, cy + 1.6, 6.4 * s, 10 * s, rot), 'sumi', .5, wob=0)
        fill(m, (.93, .76, .36), .98, .4, opaque=True)
        wash(m, 'kin', .55, wob=0, mod=radial(cx - 2, cy - 4, 12, .2, 1.3))
        r = math.radians(rot)
        for k in np.arange(-7, 7.5, 1.2):
            p0 = (cx + (-4.6 * s) * math.cos(r) - k * s * math.sin(r), cy + (-4.6 * s) * math.sin(r) + k * s * math.cos(r))
            p1 = (cx + (4.6 * s) * math.cos(r) - k * s * math.sin(r), cy + (4.6 * s) * math.sin(r) + k * s * math.cos(r))
            line([p0, p1], .12, 'cha', .55, 't', 't', dry=0, wob=0)
        for k in (-5.4, 5.4):
            fill(ell(cx - k * s * math.sin(r), cy + k * s * math.cos(r), 2 * s, 1.4 * s, rot), 'cha', .55)
        fill(rect(cx - 1.4, cy - 2, cx + 1.4, cy + 2), 'kogecha', .5)
        gloss(ell(cx - 2 * s, cy - 4 * s, 1.4 * s, 3 * s, rot), .45)
        apply('kogecha', np.clip(m - blur(m, .5), 0, 1) * 1.6)
    for cx, cy, rot in [(30, 58, -20), (42, 54, -8), (54, 52, 4), (66, 54, 16), (78, 58, 28), (46, 70, -4), (62, 72, 10)]:
        coin(cx, cy, rot)
    cord = [(8, 40), (14, 54), (16, 70), (24, 84), (36, 90)]
    line(cord, .9, 'shu', .95, 's', 't', dry=0)
    for t in np.linspace(.15, .9, 5):
        P = spline(cord); p = P[int(t * (len(P) - 1))]
        m = ell(*p, 4, 4)
        fill(m, (.72, .52, .3), .97, .3, opaque=True)
        wash(m, 'cha', .5, wob=0, edge=.6, mod=radial(p[0] - 1, p[1] - 1, 5, .3, 1.2))
        fill(rect(p[0] - 1, p[1] - 1, p[0] + 1, p[1] + 1), 'sumi', .9)
        line(arc(*p, 3.1, 3.1, 0, 360, n=24), .15, 'kogecha', .7, 't', 't', dry=0, wob=0)
        apply('kogecha', np.clip(m - blur(m, .5), 0, 1) * 1.6)
    for k in range(5):
        line([(36, 90), (40 + k * 1.2, 97)], .5, 'shu', .95, 't', 'h', dry=.3)


def gate():  # 門
    sky('sora', .5, 0, 50)
    pg = (50, 54)
    for i in range(5):
        w = 6 - i * .8; y = 60 - i * 4.4
        line([(pg[0] - w, y), (pg[0], y - 1.2), (pg[0] + w, y)], .7, 'ai', .55, 'b', 'h', dry=0)
    line([(50, 38), (50, 33)], .4, 'ai', .55, 't', 't', dry=0)
    wash(rect(-5, 62, 105, 105), 'tsuchi', .4, wob=.3)
    path = shape([(44, 62), (56, 62), (66, 104), (34, 104)], smooth=False)
    fill(path, 'gofun', .5, .5, opaque=True)
    for x in (4, 96):
        pine([(x, 70), (x + 2, 50), (x - 2, 32)], [(x - 4, 32, 8, 3), (x + 4, 44, 7, 2.6)], 2.2)
    for x0, x1 in [(14, 40), (60, 86)]:
        bay = rect(x0, 36, x1, 84)
        wash(bay, 'kogecha', .7, wob=0, edge=.3)
        for x in np.arange(x0 + 1.5, x1, 2.4):
            line([(x, 40), (x, 82)], .3, 'cha', .7, 't', 't', dry=0, wob=0)
        for y in np.arange(40, 82, 3):
            line([(x0, y), (x1, y)], .2, 'cha', .5, 't', 't', dry=0, wob=0)
    for x0, x1, sgn in [(40, 47, -1), (53, 60, 1)]:
        dm = rect(x0, 38, x1, 84)
        wash(dm, 'shu', .9, wob=0, edge=.4)
        wash(dm, 'aka', .35, wob=0, mod=gradient(x0, 0, x1, 0, 1, .2) if sgn < 0 else gradient(x0, 0, x1, 0, .2, 1))
        for y in np.arange(44, 82, 6):
            for x in np.arange(x0 + 1.5, x1, 2.2):
                fill(ell(x, y, .45, .45), 'kin', .95)
    for x in (13, 40, 60, 87):
        pm = rect(x - 1.6, 34, x + 1.6, 86)
        wash(pm, 'shu', .95, wob=0, edge=.3)
        wash(pm, 'aka', .4, wob=0, mod=gradient(x - 1.6, 0, x + 1.6, 0, 0, 1))
        fill(rect(x - 2.4, 84, x + 2.4, 87), 'hai', .9)
    for y, h in [(30.5, 2.4), (35, 1.6)]:
        bm = rect(8, y, 92, y + h)
        wash(bm, 'shu', .95, wob=0, edge=.3)
    for x in np.arange(10, 91, 5.2):
        fill(rect(x, 27, x + 2.8, 30.5), 'ki', .9)
        line([(x, 28.6), (x + 2.8, 28.6)], .2, 'shu', .7, 't', 't', dry=0, wob=0)
    roof = shape([(0, 27), (10, 22), (24, 18), (50, 16), (76, 18), (90, 22), (100, 27), (88, 26.4), (50, 25.6), (12, 26.4)])
    wash(roof, 'ai', .85, wob=0, edge=.5)
    paths = [[(x, 16.5 + abs(x - 50) * .02), (x + (x - 50) * .05, 26 + abs(x - 50) * .02)] for x in np.arange(4, 97, 1.6)]
    apply('sumi', lines(paths, .25) * roof * .6)
    line([(0, 27), (12, 26.4), (50, 25.6), (88, 26.4), (100, 27)], .8, 'sumi', .9, 't', 't', dry=0)
    up = shape([(14, 16.6), (50, 10), (86, 16.6), (76, 18), (50, 16.2), (24, 18)])
    wash(up, 'ai', .9, wob=0, edge=.5)
    line([(14, 16.6), (50, 10), (86, 16.6)], .7, 'sumi', .9, 'b', 'h', dry=0)
    for x in (14, 86):
        line([(x, 16.6), (x + (-3 if x < 50 else 3), 13.6)], 1, 'sumi', .9, 'b', 'h', dry=0)
    for k in range(5):
        st = rect(30 - k * 2, 86 + k * 2.6, 70 + k * 2, 88.6 + k * 2.6)
        wash(st, 'hai', .5 + k * .05, wob=0, edge=.4)
        line([(30 - k * 2, 86 + k * 2.6), (70 + k * 2, 86 + k * 2.6)], .3, 'sumi', .6, 't', 't', dry=0)


def meal():  # 食
    wash(rect(-5, -5, 105, 105), 'ki', .2, wob=0)
    tb = rect(-5, 60, 105, 105)
    wash(tb, 'cha', .6, wob=0, edge=.2, mod=gradient(0, 60, 0, 100, .7, 1.1))
    paths = [[(x, y + .8 * math.sin(x / 9 + y)) for x in np.arange(-4, 106, 6)] for y in np.arange(62, 104, 2.6)]
    apply('kogecha', lines(paths, .18) * tb * .45)
    line([(-5, 60), (105, 60)], .4, 'kogecha', .7, 't', 't', dry=0)
    wash(ell(48, 84, 26, 4), 'sumi', .45, wob=.3)
    body = shape([(20, 56), (22, 64), (28, 73), (36, 79.6), (46, 81.4), (56, 79.6), (64, 73), (70, 64), (72, 56)])
    wash(body, 'shu', .95, wob=0, edge=.35)
    wash(body, 'aka', .55, wob=0, mod=gradient(24, 0, 70, 0, 0, 1))
    foot = shape([(38, 80), (54, 80), (55, 85), (37, 85)], smooth=False)
    wash(foot, 'aka', .95, wob=0, edge=.3)
    band = stroke([(21.5, 63), (30, 67.6), (46, 69.6), (62, 67.6), (70.5, 63)], 1.4, 't', 't', 'even', 0, 0) * body
    fill(band, (.93, .77, .38), .97, .3, opaque=True)
    for x in np.arange(26, 68, 5):
        y = 63 + 6.6 * (1 - ((x - 46) / 25) ** 2)
        fill(stroke(arc(x, y + 3.4, 1.8, 1.4, 180, 180), .45, 't', 't', 'even', 0, 0) * body, (.93, .77, .38), .95, .2, opaque=True)
    apply('gofun', blur(stroke([(26, 60), (28, 68), (33, 74)], 1.6, 's', 'h', None, 0, 0), 1) * .45, opaque=True)
    rim = ell(46, 56, 26, 7.6)
    fill(rim, 'sumi', .95, .3)
    heap = np.maximum(shape(arc(46, 56.6, 24, 6.4, 0, 180, n=16) + [(68, 52), (60, 44), (46, 39), (32, 44), (24, 52)]), ell(46, 56.4, 24.4, 6.6) * shape([(-5, 54), (105, 54), (105, 70), (-5, 70)], smooth=False))
    heap = np.maximum(heap, shape([(22, 56), (24, 50), (32, 43.6), (46, 39), (60, 43.6), (68, 50), (70, 56), (46, 60)]))
    fill(heap, 'gofun', .98, .4, opaque=True)
    wash(heap, 'ai', .12, wob=0, mod=gradient(30, 40, 66, 60, 0, 1))
    gr = []
    for _ in range(140):
        x, y = rng().uniform(24, 68), rng().uniform(40, 62)
        if heap[min(int(y * U), S - 1), min(int(x * U), S - 1)] > .6:
            a = rng().uniform(0, 180)
            gr.append(arc(x, y, 1.1, .6, 0, 360, a, n=10))
    apply('usu', lines(gr, .12) * .55)
    apply('sumi', np.clip(rim - blur(rim, .5), 0, 1) * .6)
    for x, ph in [(36, 0), (48, 1), (58, 2)]:
        line([(x, 36), (x - 2, 30), (x + 1.4, 24), (x - 1, 17)], .6, 'usu', .35, 's', 'h', dry=.5, bleed=1.2)
    dish = ell(84, 70, 11, 3.8)
    wash(ell(85, 72, 11, 3.6), 'sumi', .35, wob=0)
    fill(dish, (.95, .95, .92), .97, .3, opaque=True)
    line(arc(84, 70, 11, 3.8, 0, 360, n=40), .3, 'ai', .8, 't', 't', dry=0, wob=0)
    line(arc(84, 70, 8.6, 2.8, 0, 360, n=40), .2, 'ai', .5, 't', 't', dry=0, wob=0)
    for k in range(3):
        m = ell(79 + k * 3.4, 69.4, 2.2, 1.6, 15)
        wash(m, 'ki', .95, wob=0, edge=.6)
    um = ell(89, 68.6, 1.9, 1.7)
    wash(um, 'aka', .95, wob=0, edge=.5)
    fill(ell(88.4, 68, .4, .3), 'gofun', .9, .2, opaque=True)
    rest = ell(74, 89, 3.6, 1.6)
    wash(rest, 'ai', .85, wob=0, edge=.5)
    for k in range(2):
        cs = stroke([(30 + k * 2, 95.6 - k * 1.6), (98, 84 - k * 1.8)], 1.3, 't', 'h', None, 0, 0)
        wash(cs, 'kogecha', .95, wob=0, edge=.3)
        apply('gofun', blur(stroke([(32 + k * 2, 95 - k * 1.6), (90, 85.2 - k * 1.8)], .3, 't', 'h', None, 0, 0), .3) * .35, opaque=True)


def fire():  # 火
    bg = rect(-5, -5, 105, 105)
    wash(bg, 'sumi', .9, wob=0, mod=radial(50, 58, 62, .35, 1.1), var=.15)
    wash(bg, 'bero', .35, wob=0, mod=radial(50, 58, 60, 0, 1))
    apply('shu', radial(50, 64, 40, .45, 0) * 1.0)
    apply((1, .8, .4), np.clip(radial(50, 62, 26, .4, 0), 0, 1), opaque=True)
    tongues = [[(30, 74), (24, 60), (28, 48), (22, 38), (26, 30)], [(38, 72), (34, 54), (40, 40), (36, 26), (42, 14)], [(50, 72), (46, 52), (54, 36), (48, 20), (54, 6)],
               [(60, 72), (64, 56), (58, 42), (64, 28), (60, 18)], [(70, 74), (76, 60), (70, 48), (78, 38), (74, 28)]]
    fm = np.zeros((S, S), np.float32)
    for k, t in enumerate(tongues):
        fm = np.maximum(fm, stroke(t, 14 - abs(k - 2) * 2, 'b', 'h', None, 0, .2))
    fm = np.maximum(fm, ell(50, 70, 22, 8))
    wash(fm, 'aka', .9, wob=.6, edge=.6, gran=.2)
    inner = np.zeros((S, S), np.float32)
    for k, t in enumerate(tongues[1:4]):
        inner = np.maximum(inner, stroke([(p[0] + (50 - p[0]) * .3, p[1] + (74 - p[1]) * .25) for p in t], 8, 'b', 'h', None, 0, .2))
    fill(inner, 'shu', .95, 1.2, opaque=True)
    core = np.maximum(stroke([(50, 72), (48, 60), (52, 50), (50, 42)], 7, 'b', 'h', None, 0, .2), ell(50, 70, 10, 4))
    fill(core, 'ki', .95, 1.5, opaque=True)
    fill(blur(np.maximum(stroke([(50, 72), (49, 64), (51, 58)], 3.4, 'b', 'h', None, 0, .2), ell(50, 70, 5, 2)), 1), (1, .96, .8), .95, .5, opaque=True)
    for k, t in enumerate(tongues):
        line(t, .5, 'ki', .8, 's', 'h', dry=.2)
        tip = t[-1]
        line([tip, (tip[0] + (3 if k % 2 else -3), tip[1] - 2), (tip[0] + (5 if k % 2 else -5), tip[1] + 1)], .8, 'aka', .9, 'b', 'h', dry=0)
    for pts in [[(16, 88), (50, 72), (84, 58)], [(16, 60), (50, 74), (86, 88)], [(30, 92), (52, 78), (74, 92)]]:
        lm = stroke(pts, 5, 't', 't', None, .4, .1)
        wash(lm, 'kogecha', .95, wob=0, edge=.4)
        wash(lm, 'sumi', .5, wob=0)
        apply('shu', np.clip(lm - np.roll(lm, 6, 0), 0, 1) * .8)
    dots([(50 + rng().normal(0, 14), rng().uniform(4, 50), rng().uniform(.25, .6)) for _ in range(60)], c=(1, .85, .5), d=.95) if False else None
    s_, c_ = wc._surf()
    for _ in range(70):
        c_.arc(50 + rng().normal(0, 15), rng().uniform(2, 52), rng().uniform(.25, .65), 0, 2 * math.pi); c_.fill()
    fill(wc._arr(s_), (1, .86, .5), .95, .3, opaque=True)
    for k in range(3):
        line([(60 + k * 6, 10), (68 + k * 6, 4), (64 + k * 6, -2)], 1.2, 'usu', .35, 's', 'h', dry=.4)


def lotus():  # 心
    wash(rect(-5, -5, 105, 105), 'sora', .35, wob=0, mod=gradient(0, 0, 0, 100, .3, 1))
    for y in np.arange(62, 100, 4):
        line([(x, y + .6 * math.sin(x / 5 + y)) for x in np.arange(-4, 106, 6)], .3, 'ai', .3, 's', 'h', dry=.5)
    leaf = ell(30, 80, 30, 11, -4)
    wash(leaf, 'midori', .85, wob=.3, edge=.6, mod=radial(30, 80, 30, .6, 1.2))
    wash(leaf, 'fukamidori', .3, wob=.6, mod=lowfreq(5))
    for a in range(0, 360, 24):
        r = math.radians(a)
        line([(30, 80), (30 + 29 * math.cos(r), 80 + 10.6 * math.sin(r))], .25, 'matcha', .7, 't', 'h', dry=0, wob=0)
    line(arc(30, 80, 30, 11, 0, 360, n=40, rot=-4), .45, 'fukamidori', .7, 't', 't', dry=0)
    dw = ell(24, 78, 1.8, 1.2)
    fill(dw, 'gofun', .8, .3, opaque=True); apply('ai', np.clip(dw - blur(dw, .5), 0, 1) * 1.4)
    for pts in [[(54, 104), (54, 76), (52, 54)], [(80, 104), (82, 70), (80, 44)]]:
        line(pts, 1, 'midori', .9, 't', 't', dry=0)
    def petal(base, ang, L, W, depth=1.0):
        r = math.radians(ang)
        d = np.array([math.cos(r), math.sin(r)]); n = np.array([-d[1], d[0]])
        b = np.array(base)
        pts = [b - n * W * .25, b + d * L * .35 - n * W * .5, b + d * L * .78 - n * W * .35, b + d * L, b + d * L * .78 + n * W * .35, b + d * L * .35 + n * W * .5, b + n * W * .25]
        m = shape([tuple(p) for p in pts])
        fill(m, 'gofun', .97, .3, opaque=True)
        wash(m, 'beni', .8 * depth, wob=0, edge=.5, mod=gradient(*b, *(b + d * L), 0, 1.3), gran=.2)
        for k in (-.25, 0, .25):
            line([tuple(b + d * L * .15 + n * W * k * .5), tuple(b + d * L * .85 + n * W * k * .3)], .12, 'aka', .4, 's', 'h', dry=0, wob=0)
        line([tuple(p) for p in pts], .3, 'aka', .6, 's', 'h', dry=0)
    c = (52, 52)
    for ang in [-150, -30, -120, -60]:
        petal(c, ang, 16, 9, .9)
    pod = ell(52, 46, 6, 2.6)
    wash(pod, 'ki', .95, wob=0, edge=.6)
    for k in range(14):
        x = 46 + k * .9
        line([(x, 47), (x + rng().uniform(-1, 1), 43.4)], .2, 'kin', .9, 't', 't', dry=0, wob=0)
        fill(ell(x, 43.2, .35, .35), 'kin', .95)
    for ang in [-170, -10, -95, -135, -45]:
        petal((52, 54), ang, 15 if ang in (-95,) else 17, 9.5, 1)
    for ang in [160, 20]:
        petal((52, 54), ang, 12, 8, 1.1)
    bud = shape([(80, 44), (77, 38), (77, 30), (80, 24), (83, 30), (83, 38)])
    fill(bud, 'gofun', .97, .3, opaque=True)
    wash(bud, 'beni', .9, wob=0, edge=.5, mod=gradient(0, 44, 0, 24, .3, 1.2))
    line([(80, 44), (79, 34), (80, 24)], .25, 'aka', .6, 's', 'h', dry=0)
    line([(80, 44), (77, 38), (77, 30), (80, 24), (83, 30), (83, 38), (80, 44)], .3, 'aka', .7, 's', 'h', dry=0)
    db = [(18, 26), (30, 22)]
    line(db, .7, 'ai', .95, 'b', 'h', dry=0)
    for s_ in (-1, 1):
        for off in (0, 1.6):
            w = shape(arc(23 + off, 24 + s_ * 3, 4, 1.2, 0, 360, rot=-15 * s_))
            fill(w, 'gofun', .5, .3, opaque=True)
            apply('ai', np.clip(w - blur(w, .4), 0, 1) * 1.2)


def plough():  # 力
    r = rect(-5, -5, 105, 105)
    wash(r, 'ai', .45, wob=0, mod=gradient(0, 0, 0, 34, 1, 0))
    wash(r, 'ki', .5, wob=0, mod=gradient(0, 10, 0, 50, 0, 1))
    wash(r, 'beni', .35, wob=0, mod=gradient(0, 28, 0, 50, 0, 1))
    sun = ell(76, 40, 7, 7)
    fill(sun, 'shu', .9, .6)
    hills([(-5, 46), (20, 40), (44, 44), (70, 38), (105, 44)], 'fuji', .45, 38, 56)
    field = shape([(-5, 50), (105, 48), (105, 105), (-5, 105)])
    wash(field, 'tsuchi', .75, wob=.2, mod=gradient(0, 48, 0, 100, .5, 1.1))
    vp = (82, 49)
    for k in range(-12, 26):
        x = vp[0] + k * 9
        line([vp, (x - 60, 104)], .35 + max(0, k) * .01, 'kogecha', .45, 's', 't', dry=.5)
    for y in [60, 72, 86]:
        line([(-5, y), (105, y - 3)], .2, 'kogecha', .2, 's', 'h', dry=.8)
    fig_x, fig_y = 34, 90
    k = 3.4
    figure(fig_x, fig_y, 34, 'ai', True, 2.4, 'walk', 1, None, 'cha', 'shu')
    beam = [(52, 88), (64, 82), (80, 72), (96, 64)]
    line(beam, 1.8, 'cha', .95, 'b', 't', dry=.3)
    line(beam, .3, 'kogecha', .7, 'b', 't', dry=.3)
    stilt = [(56, 60), (54, 72), (52, 88)]
    line(stilt, 1.6, 'cha', .95, 't', 't', dry=.3)
    line([(53, 61), (59, 59.6)], 1.2, 'cha', .95, 't', 't', dry=0)
    share = shape([(48, 87), (60, 86), (64, 89), (50, 91)], smooth=False)
    wash(share, 'sumi', .9, wob=0, edge=.3)
    line([(52, 92), (70, 96), (100, 98)], 2, 'kogecha', .6, 's', 'h', dry=.7)
    hx = fig_x + 2.4 * k * 1.6 * .1
    line([(41, 64), (48, 62), (54, 60.6)], 1.6, 'ai', .95, 'b', 't', dry=0)
    fill(ell(55, 60.4, 1.4, 1.2), (.96, .86, .76), .95, .3, opaque=True)
    line([(40, 70), (48, 66), (54, 62)], 1.4, 'ai', .9, 'b', 't', dry=0)
    for i in range(4):
        line([(72 + i * 3, 30 - i * 2), (74 + i * 3, 29 - i * 2), (76 + i * 3, 30 - i * 2)], .35, 'sumi', .8, 's', 'h', dry=0)


SCENES = {'katana': katana, 'kuchi': noh_mask, 'tsuchi': sprout, 'me': daruma, 'shimesu': shrine, 'kome': bales, 'ito': temari, 'koromo': kimono,
          'gen': scroll, 'kai': shells, 'kuruma': wheel, 'kane': koban, 'mon': gate, 'shoku': meal, 'hi_fire': fire, 'kokoro': lotus, 'chikara': plough}
