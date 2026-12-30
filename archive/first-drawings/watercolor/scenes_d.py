from hk import *
import wc

SKIN = (.97, .93, .86)


def edge(m, c='sumi', d=1.0, r=.5):
    apply(c, np.clip(m - blur(m, r), 0, 1) * 2 * d)


def fisherman():  # 人
    sky('ai', .5, 0, 40)
    sea = rect(-5, 40, 105, 105)
    wash(sea, 'bero', .85, wob=0, mod=gradient(0, 40, 0, 100, .55, 1.1))
    for k in range(9):
        y = 46 + k * 6.5
        crest = [(x, y + 2.2 * math.sin(x / 7 + k * 1.7)) for x in np.arange(-4, 108, 6)]
        fill(stroke(crest, .5 + k * .08, 's', 'h', None, .3, .15) * sea, 'sora', .6, .3, opaque=True)
        if k % 2 == 1:
            for x0 in np.arange(10 + k * 5 % 20, 104, 26):
                seg = [(x, y - 1.6 + 2.2 * math.sin(x / 7 + k * 1.7)) for x in np.arange(x0, x0 + 14, 3)]
                outlined(np.maximum(stroke(seg, 1, 's', 'h', None, 0, .1), claws(seg, .3, .95, 4, (1.6, 3), -50, .8)), ec='bero', ew=.4, ed=.8)
    rockpts = [(-6, 54), (8, 52), (20, 50), (32, 47.6), (44, 46.6), (54, 46.2), (60, 47.6), (58, 52), (50, 57), (42, 64), (34, 72), (28, 82), (20, 94), (14, 106), (-6, 106)]
    rm = shape(rockpts, jit=1.5)
    fill(rm, (.42, .4, .36), .97, .4, opaque=True)
    wash(rm, 'kogecha', .5, wob=.4, edge=.6, mod=gradient(0, 46, 0, 100, .5, 1.2))
    wash(rm, 'sumi', .45, wob=.4, mod=lowfreq(6))
    apply('gofun', blur(shape([(10, 52), (30, 48.6), (50, 47), (40, 54), (20, 58)]), 2) * .25 * rm, opaque=True)
    for _ in range(26):
        x, y = rng().uniform(0, 50), rng().uniform(52, 100)
        if rm[min(int(y * U), S - 1), min(int(x * U), S - 1)] > .5:
            L = rng().uniform(3, 7)
            line([(x, y), (x + L * .5, y + L * .2), (x + L, y + L * .6)], .5, 'sumi', .6, 'b', 'h', dry=.7)
    line(rockpts[:7], .6, 'sumi', .8, 's', 'h', dry=.3)
    dots([(rng().uniform(4, 54), rng().uniform(47, 52), rng().uniform(.3, .6)) for _ in range(40)], c='midori', d=.85)
    for cx, cy in [(54, 58), (42, 68), (32, 80), (24, 94)]:
        seg = [(cx - 6, cy + 3), (cx, cy - 1), (cx + 7, cy + 1)]
        outlined(np.maximum(stroke(seg, 1.4, 's', 'h', None, 0, .1), claws(seg, .2, .95, 5, (2, 4), -50, 1)), ec='bero', ew=.4)
    fx, fy = 50, 46.4
    figure(fx, fy, 24, 'cha', True, 1.6, 'stand', 1, None, 'cha', 'ai')
    k = 2.4
    mino = shape([(fx - 3.2, fy - 18.6), (fx + 4.6, fy - 18.6), (fx + 6.4, fy - 9), (fx + 4.6, fy - 6), (fx - 4.6, fy - 6.6)])
    wash(mino, 'ki', .9, wob=.2, edge=.6)
    straw = [[(x, y), (x - .3, y + 2.6)] for x in np.arange(fx - 4.4, fx + 6.4, .55) for y in np.arange(fy - 18, fy - 7, 2.4)]
    apply('cha', lines(straw, .16) * mino * .8)
    line([(fx - 3.2, fy - 18.6), (fx - 4.6, fy - 6.6), (fx + 4.6, fy - 6), (fx + 6.4, fy - 9)], .3, 'kogecha', .8, 's', 'h', dry=0)
    line([(fx - .8, fy - 7.2), (fx - 3.8, fy)], 1.1, 'kogecha', .95, 'b', 't', dry=0)
    line([(fx + 1.4, fy - 7.2), (fx + 3.6, fy)], 1.1, 'kogecha', .95, 'b', 't', dry=0)
    hand = (fx + 9, fy - 15)
    line([(fx + 4, fy - 16.4), (fx + 7, fy - 15.6), hand], .9, 'cha', .95, 'b', 't', dry=0)
    fill(ell(*hand, .7, .7), SKIN, .95, .2, opaque=True)
    for end in [(80, 70), (88, 64), (96, 76), (74, 80)]:
        line([hand, ((hand[0] + end[0]) / 2, (hand[1] + end[1]) / 2 - 3), end], .12, 'sumi', .85, 't', 'h', dry=0, wob=0)
    s_, c_ = wc._surf()
    for _ in range(80):
        x, y = rng().uniform(40, 80), rng().uniform(36, 56)
        c_.arc(x, y, rng().uniform(.2, .55), 0, 2 * math.pi); c_.fill()
    outlined(wc._arr(s_), ec='bero', ed=.5, ew=.35)


def bijin():  # 女
    wash(rect(-5, -5, 105, 105), 'beni', .12, wob=0, mod=gradient(0, 0, 0, 100, .3, 1))
    pc = (64, 22)
    can = ell(*pc, 24, 9.6, -12)
    wash(can, 'shu', .92, wob=0, edge=.4)
    ring = np.clip(ell(*pc, 19, 7.4, -12) - ell(*pc, 15, 5.8, -12), 0, 1)
    fill(ring, 'gofun', .9, .3, opaque=True)
    fill(ell(*pc, 3.4, 1.4, -12), 'shu', .95)
    for a in range(0, 360, 15):
        p = arc(*pc, 24, 9.6, a, 0.01, -12)[0]
        line([pc, p], .12, 'aka', .6, 't', 't', dry=0, wob=0)
    line(arc(*pc, 24, 9.6, 0, 360, -12, n=48), .35, 'aka', .8, 't', 't', dry=0, wob=0)
    line([pc, (51, 47)], .45, 'kogecha', .95, 't', 't', dry=0)
    kim = shape([(40, 36), (46, 34.4), (53, 35.6), (57, 44), (58, 54), (56.4, 66), (60, 80), (68, 93), (60, 95), (46, 95), (34, 95), (37, 80), (39, 66), (37, 52)])
    wash(kim, 'ai', .9, wob=.1, edge=.4, gran=.2)
    wash(kim, 'bero', .3, wob=0, mod=gradient(0, 40, 0, 95, 0, 1))
    for row, y in enumerate(np.arange(70, 96, 2.6)):
        for x in np.arange(34 + (row % 2) * 2, 70, 4):
            line(arc(x, y + 1.6, 2, 2, 180, 180), .2, 'gofun', .6, 't', 't', dry=0, wob=0)
    apply('gofun', 0 * kim)
    for cx, cy in [(44, 44), (48, 60), (52, 50), (42, 62)]:
        fl = np.zeros((S, S), np.float32)
        for j in range(5):
            a = math.radians(j * 72 - 90)
            fl = np.maximum(fl, ell(cx + .9 * math.cos(a), cy + .9 * math.sin(a), .8, .65, j * 72))
        outlined(fl * kim, 'gofun', 'beni', .95, .6, .3)
    fill(stroke([(34.4, 94.6), (46, 95.2), (60, 95), (67.6, 92.8)], 1.2, 't', 't', 'even', 0, 0), 'shu', .95)
    obi = shape([(38, 48), (56.6, 47), (57.4, 56), (38.6, 57.4)], smooth=False)
    wash(obi, 'kin', .95, wob=0, edge=.5)
    for x in np.arange(40, 57, 3):
        line(arc(x, 52, 1, 1.4, 0, 360), .2, 'shu', .8, 't', 't', dry=0, wob=0)
    taiko = shape([(56, 46), (63, 45), (65, 52), (62, 60), (56.4, 58)])
    wash(taiko, 'kin', .95, wob=0, edge=.5)
    line([(56, 46), (63, 45), (65, 52), (62, 60), (56.4, 58)], .3, 'kogecha', .8, 's', 'h', dry=0)
    line([(38, 48), (56.6, 47)], .2, 'kogecha', .7, 't', 't', dry=0); line([(38.6, 57.4), (57.4, 56)], .2, 'kogecha', .7, 't', 't', dry=0)
    slv = shape([(44, 40), (51, 44), (50, 48), (46, 58), (44, 72), (34, 74), (33, 64), (37, 52)])
    wash(slv, 'ai', .95, wob=.1, edge=.5, gran=.2)
    fill(stroke([(34.2, 73.6), (44, 72)], .9, 't', 't', 'even', 0, 0), 'shu', .95)
    line([(44, 40), (51, 44), (50, 48), (46, 58), (44, 72), (34, 74), (33, 64), (37, 52)], .3, 'sumi', .7, 's', 'h', dry=0)
    hd = shape([(50, 44.6), (52.6, 45.6), (52.2, 48.6), (50, 48.4)])
    fill(hd, SKIN, .97, .3, opaque=True); edge(hd, 'cha', .6)
    line([(40, 36), (37, 52), (39, 66), (37, 80), (34, 95)], .4, 'sumi', .8, 's', 'h', dry=0)
    line([(53, 35.6), (57, 44), (58, 54), (56.4, 66), (60, 80), (68, 93)], .4, 'sumi', .8, 's', 'h', dry=0)
    line([(43, 35), (46, 41), (47.4, 47)], 1.4, 'gofun', .95, 't', 'h', dry=0)
    line([(43.6, 35.2), (46.6, 41.6)], .6, 'shu', .95, 't', 'h', dry=0)
    face = shape([(40.6, 21), (39, 24), (37.4, 26.6), (38.4, 27.6), (38.2, 28.8), (39.4, 30.2), (40.4, 31.6), (44, 32.2), (46.4, 30), (46, 24), (44, 20)])
    fill(face, SKIN, .98, .3, opaque=True)
    neck = shape([(41.6, 31), (45.6, 30), (46.6, 36.6), (42.6, 36.4)], smooth=False)
    fill(neck, SKIN, .98, .3, opaque=True)
    line([(40.6, 21), (39, 24), (37.4, 26.6), (38.4, 27.6), (38.2, 28.8), (39.4, 30.2), (40.4, 31.6), (42.6, 32.2)], .3, 'cha', .9, 's', 'h', dry=0)
    fill(ell(38.6, 28.8, .7, .35), 'shu', .95)
    line([(40.2, 24.4), (42.4, 24.8)], .28, 'sumi', .95, 'b', 'h', dry=0)
    line([(40, 22.8), (42.6, 22.8)], .2, 'sumi', .7, 's', 'h', dry=0)
    hair = shape([(40, 21.6), (40.6, 17), (44, 13.4), (49, 13), (53.4, 15.4), (55, 20), (54.4, 25), (51.6, 28.6), (47.6, 30.6), (46.4, 27), (46.6, 22.4), (43.4, 20.4)])
    wash(hair, 'sumi', .95, wob=0, edge=.2, gran=.1)
    mage = ell(47, 9.6, 6, 3.6, -10)
    wash(mage, 'sumi', .95, wob=0, edge=.2)
    fill(stroke([(42, 9.4), (52, 8.4)], .9, 't', 't', 'even', 0, 0), 'shu', .95)
    for k in range(4):
        line([(43 + k * 1.4, 17.6 + k * .3), (46 + k * 1.6, 22 + k * .6)], .12, 'usu', .6, 's', 'h', dry=0, wob=0)
    comb = shape(arc(46.6, 15.4, 5.6, 2.4, 180, 180) + [(52.2, 15.4), (41, 15.4)])
    wash(comb, 'kin', .95, wob=0, edge=.5)
    for a, L in [(-35, 8), (-60, 7)]:
        r = math.radians(a)
        p0 = (50, 12)
        p1 = (p0[0] + L * math.cos(r), p0[1] + L * math.sin(r))
        line([p0, p1], .3, 'kin', .95, 't', 't', dry=0)
        fill(ell(*p1, .9, .9), 'shu', .95)
    for x in (44, 49, 55):
        line([(x, 95), (x + 1, 96.5)], .9, 'kogecha', .9, 't', 't', dry=0)


def child():  # 子
    sky('sora', .5, 0, 70)
    for y, c, d in [(76, 'matcha', .55), (84, 'moe', .6)]:
        hills([(-5, y), (30, y - 4), (60, y - 1), (105, y - 5)], c, d, y - 4, y + 18)
    grass(-4, 104, 92, 60, (2, 5), 'midori', .7, .35)
    kc = (74, 22)
    kite = shape([(64, 9), (85, 12), (82.6, 36), (61.6, 33)], smooth=False)
    fill(kite, 'gofun', .97, .3, opaque=True)
    wash(kite, 'ki', .2, wob=0)
    sun = ell(73.2, 21.6, 6.4, 6.4)
    wash(sun, 'shu', .95, wob=0, edge=.4)
    line([(69, 17), (77, 25.6)], 1.6, 'sumi', .95, 'b', 'h', dry=.3)
    line([(70.6, 25), (76.6, 17.6)], 1.2, 'sumi', .95, 'b', 'h', dry=.3)
    line([(64, 9), (85, 12), (82.6, 36), (61.6, 33), (64, 9)], .45, 'ai', .9, 't', 't', dry=0)
    line([(64, 9), (82.6, 36)], .15, 'kogecha', .6, 't', 't', dry=0, wob=0)
    line([(85, 12), (61.6, 33)], .15, 'kogecha', .6, 't', 't', dry=0, wob=0)
    for x0, y0 in [(63, 33.6), (82, 36.4)]:
        line([(x0, y0), (x0 + 2, y0 + 8), (x0 - 1, y0 + 16), (x0 + 1, y0 + 24)], .3, 'shu', .9, 't', 'h', dry=0)
    hand = (40, 52)
    line([(72, 30), (60, 38), (48, 46), hand], .15, 'sumi', .8, 't', 't', dry=0, wob=0)
    fx, fy = 30, 90
    for L_ in ([(28, 74), (22, 82), (16, 86)], [(31, 74), (36, 82), (42, 84)]):
        line(L_, 2, SKIN, .97, 'b', 't', dry=0)
        line(L_, .3, 'cha', .6, 's', 'h', dry=0)
    line([(14.6, 86.4), (18, 86.6)], 1.2, 'kogecha', .9, 't', 't', dry=0)
    line([(41.6, 84.4), (45, 84.4)], 1.2, 'kogecha', .9, 't', 't', dry=0)
    body = shape([(26, 54), (33, 53.4), (37, 60), (38, 74.6), (23, 75.6), (22, 64)])
    wash(body, 'shu', .95, wob=.1, edge=.5)
    for cx, cy in [(28, 62), (33, 68), (26, 71), (34, 58)]:
        line(arc(cx, cy, 1.4, 1.4, 0, 300), .3, 'gofun', .9, 't', 'h', dry=0)
    obi = shape([(23, 64), (37.4, 63.6), (37.6, 67), (23, 67.6)], smooth=False)
    wash(obi, 'midori', .95, wob=0, edge=.4)
    line([(26, 54), (22, 64), (23, 75.6), (38, 74.6), (37, 60), (33, 53.4)], .35, 'sumi', .8, 's', 'h', dry=0)
    line([(33, 55), (37, 50), hand], 1.6, 'shu', .95, 'b', 't', dry=0)
    fill(ell(*hand, 1.2, 1.2), SKIN, .97, .2, opaque=True)
    reel = rect(hand[0] - .5, hand[1] - 3, hand[0] + .5, hand[1] + 3)
    fill(reel, 'kogecha', .95)
    line([(26, 56), (20, 62), (16, 60)], 1.5, 'shu', .95, 'b', 't', dry=0)
    fill(ell(15.6, 59.6, 1.1, 1.1), SKIN, .97, .2, opaque=True)
    head = ell(29.4, 46, 6.6, 6.8)
    fill(head, SKIN, .98, .3, opaque=True)
    edge(head, 'cha', .7)
    for x, y, rx, ry in [(29.4, 39.8, 2.4, 1.6), (23.4, 44.6, 1.4, 2), (35.4, 44.4, 1.4, 2)]:
        wash(ell(x, y, rx, ry), 'sumi', .95, wob=0, edge=.2)
    fill(ell(31.6, 46.4, .45, .6), 'sumi', .95)
    fill(ell(27.4, 46.4, .45, .6), 'sumi', .95)
    fill(ell(33.4, 49, 1.4, .9), 'beni', .5)
    fill(ell(25.6, 49, 1.4, .9), 'beni', .5)
    line([(28.6, 50.6), (29.6, 51.2), (30.6, 50.6)], .3, 'aka', .8, 's', 'h', dry=0)


def daibutsu():  # 大
    sky('sora', .45, 0, 60)
    for x, sgn in [(6, 1), (94, -1)]:
        pine([(x, 96), (x + sgn * 2, 70), (x - sgn, 44)], [(x + sgn * 3, 44, 9, 3), (x - sgn * 2, 56, 7, 2.6), (x + sgn * 4, 68, 7, 2.6)], 2.4)
    base = shape([(12, 86), (88, 86), (92, 94), (8, 94)], smooth=False)
    wash(base, 'hai', .75, wob=.1, edge=.5)
    for y in (88.6, 91.2):
        line([(10, y), (90, y)], .25, 'sumi', .5, 't', 't', dry=0)
    BR = (.5, .6, .5)
    legs = shape([(14, 86), (18, 76), (30, 70), (50, 69), (70, 70), (82, 76), (86, 86)])
    torso = shape([(28, 74), (26, 58), (28, 46), (36, 40), (50, 38), (64, 40), (72, 46), (74, 58), (72, 74)])
    head = shape([(41, 34), (40, 26), (41.6, 18), (46, 13.4), (50, 12.6), (54, 13.4), (58.4, 18), (60, 26), (59, 34), (55, 38.6), (50, 39.6), (45, 38.6)])
    ears = np.maximum(shape([(40.6, 22), (38, 24), (37.6, 34), (39.6, 38), (41, 32)]), shape([(59.4, 22), (62, 24), (62.4, 34), (60.4, 38), (59, 32)]))
    usn = ell(50, 12, 5.6, 3.6)
    fig = np.maximum.reduce([legs, torso, head, ears, usn])
    fill(fig, BR, .95, .4, opaque=True)
    wash(fig, 'midori', .45, wob=.6, edge=.5, var=.5)
    wash(fig, 'ai', .35, wob=0, mod=gradient(30, 0, 74, 0, 0, 1))
    wash(fig, 'kogecha', .25, wob=1, mod=lowfreq(7))
    apply('gofun', blur(ell(40, 50, 6, 10, 20), 4) * .25 * fig, opaque=True)
    curls = []
    for y in np.arange(13, 22, 1.6):
        for x in np.arange(42.4 + (y % 3.2) * .4, 58, 1.6):
            if head[min(int(y * U), S - 1), min(int(x * U), S - 1)] > .5 or usn[min(int(y * U), S - 1), min(int(x * U), S - 1)] > .5:
                curls.append((x, y, .5))
    for x in np.arange(46, 55, 1.6):
        for y in np.arange(9.6, 14, 1.6):
            curls.append((x, y, .5))
    dots(curls, c='fukamidori', d=.7)
    line([(42, 21.4), (46, 20.6), (50, 21.2), (54, 20.6), (58, 21.4)], .3, 'sumi', .6, 's', 'h', dry=0)
    for s_ in (-1, 1):
        line([(50 + s_ * 1.6, 24.4), (50 + s_ * 4.6, 23.2), (50 + s_ * 7.4, 24.2)], .35, 'sumi', .8, 's', 'h', dry=0)
        line([(50 + s_ * 2.4, 27.2), (50 + s_ * 4.6, 28), (50 + s_ * 6.8, 27.2)], .35, 'sumi', .9, 's', 'h', dry=0)
    fill(ell(50, 23.6, .55, .55), 'fukamidori', .9)
    line([(50, 25), (49.4, 30.4), (50.8, 31)], .3, 'sumi', .7, 's', 'h', dry=0)
    line([(47.6, 33.6), (50, 34.2), (52.4, 33.6)], .35, 'sumi', .8, 's', 'h', dry=0)
    for y in (40.6, 42.4):
        line([(45, y), (50, y + .6), (55, y)], .25, 'sumi', .5, 's', 'h', dry=0)
    for pts in [[(36, 41), (40, 52), (38, 66)], [(64, 41), (60, 50), (58, 60), (60, 70)], [(42, 44), (48, 54), (60, 60)], [(30, 50), (34, 60), (32, 70)], [(70, 50), (68, 62)],
                [(20, 80), (34, 76), (48, 78)], [(52, 78), (66, 76), (80, 80)], [(30, 84), (44, 82)], [(58, 82), (72, 84)]]:
        line(pts, .4, 'fukamidori', .7, 's', 'h', dry=.3)
    hands = ell(50, 70, 10, 4)
    wash(hands, 'midori', .3, wob=0)
    line(arc(50, 70, 10, 4, 0, 360, n=30), .35, 'sumi', .6, 't', 't', dry=0)
    line(arc(50, 67.6, 3.4, 2.2, 180, 180), .3, 'sumi', .7, 't', 't', dry=0)
    edge(fig, 'sumi', .7, .6)
    for x in (34, 40):
        figure(x, 94, 5, 'ai', True, 0, 'stand')


def buddha_hand():  # 手
    wash(ell(50, 48, 40, 40), 'kin', .4, wob=1, edge=.6, gran=.6)
    for cx, cy, rx in [(18, 24, 12), (82, 70, 12), (80, 20, 9)]:
        cl = shape(arc(cx, cy, rx, rx * .35, 0, 360, n=14), jit=6)
        fill(cl, 'gofun', .85, .6, opaque=True)
        line(arc(cx, cy + rx * .05, rx * .9, rx * .25, 10, 160), .3, 'kin', .7, 's', 'h', dry=0)
    sleeve = shape([(30, 104), (32, 86), (38, 80), (62, 80), (70, 86), (74, 104)])
    wash(sleeve, 'aka', .9, wob=0, edge=.4)
    wash(sleeve, 'sumi', .3, wob=0, mod=gradient(30, 0, 74, 0, 0, 1))
    fill(stroke([(32, 86), (38, 80.6), (50, 79.8), (62, 80.6), (70, 86)], 1.6, 't', 't', 'even', 0, 0), (.9, .74, .36), .97, .3, opaque=True)
    for pts in [[(40, 84), (38, 96), (40, 104)], [(52, 84), (54, 96)], [(62, 84), (66, 98)]]:
        line(pts, .4, 'sumi', .5, 's', 'h', dry=.2)
    GOLD = (.92, .76, .4)
    def part(pts):
        m = shape(pts)
        fill(m, GOLD, .98, .3, opaque=True)
        wash(m, 'kin', .55, wob=0, mod=radial(46, 46, 30, .3, 1.2), edge=.5, gran=.2)
        edge(m, 'kogecha', .9, .5)
        return m
    def finger(base, tip, w0, w1):
        b = np.array(base); t = np.array(tip)
        d = (t - b) / np.linalg.norm(t - b); n = np.array([-d[1], d[0]])
        L = np.linalg.norm(t - b)
        m = stroke([tuple(b), tuple(b + d * L * .5 + n * .3), tuple(t - d * w1 * .45)], (w0 + w1) / 2, 't', 't', 'even', 0, .02)
        fill(m, GOLD, .98, .3, opaque=True)
        wash(m, 'kin', .55, wob=0, mod=radial(46, 46, 30, .3, 1.2), edge=.5, gran=.2)
        edge(m, 'kogecha', .9, .5)
        for f in (.35, .66):
            c = b + d * L * f
            line([tuple(c - n * w0 * .32), tuple(c + d * .4), tuple(c + n * w0 * .32)], .25, 'cha', .7, 's', 'h', dry=0)
        return m
    finger((61, 54), (65, 31), 5.6, 4.8)
    finger((55, 50), (57, 20), 6.4, 5.6)
    finger((47.6, 49), (47.4, 15.6), 6.8, 6)
    finger((40.6, 51), (38.4, 22.4), 6.4, 5.6)
    palm = part([(37.6, 50), (48, 47.6), (58, 49), (64, 53.6), (64, 66), (60, 76), (52, 80), (42, 79), (37, 70), (36.4, 60)])
    line([(39, 62), (46, 60), (56, 58), (62, 60)], .3, 'cha', .7, 's', 'h', dry=0)
    line([(40, 56), (50, 55), (60, 56.6)], .25, 'cha', .6, 's', 'h', dry=0)
    line([(46, 78), (44, 70), (42, 62)], .25, 'cha', .6, 's', 'h', dry=0)
    wc_ = (52, 67)
    line(arc(*wc_, 3.2, 3.2, 0, 360, n=24), .3, 'shu', .9, 't', 't', dry=0, wob=0)
    for a in range(0, 360, 45):
        r = math.radians(a)
        line([wc_, (wc_[0] + 3 * math.cos(r), wc_[1] + 3 * math.sin(r))], .15, 'shu', .9, 't', 't', dry=0, wob=0)
    finger((38, 66), (25, 50), 7.2, 6)
    line([(30, 54), (34, 58)], .25, 'cha', .7, 's', 'h', dry=0)
    apply('gofun', blur(stroke([(45, 20), (45.2, 40)], 1, 's', 'h', None, 0, 0), 1) * .5, opaque=True)
    apply('gofun', blur(stroke([(38.4, 26), (38.6, 44)], .8, 's', 'h', None, 0, 0), 1) * .4, opaque=True)


def sickroom():  # 疒
    wall = rect(-5, -5, 105, 42)
    fill(wall, (.95, .93, .86), .9, .3, opaque=True)
    for x in np.arange(-2, 104, 7.4):
        line([(x, -5), (x, 42)], .4, 'cha', .7, 't', 't', dry=0, wob=0)
    for y in np.arange(4, 42, 6):
        line([(-5, y), (105, y)], .3, 'cha', .55, 't', 't', dry=0, wob=0)
    apply('ki', radial(30, 10, 60, .35, 0) * wall)
    fill(rect(-5, 40, 105, 42.4), 'kogecha', .9)
    floor = rect(-5, 42.4, 105, 105)
    wash(floor, 'matcha', .55, wob=0, edge=0, mod=gradient(0, 42, 0, 100, .7, 1.1))
    paths = [[(x, 42.4), (x + (x - 50) * .9, 105)] for x in np.arange(-30, 130, 1.2)]
    apply('cha', lines(paths, .1) * floor * .4)
    for pts in [[(-5, 64), (105, 64)], [(38, 42.4), (24, 105)]]:
        line(pts, 1.1, 'sumi', .85, 't', 't', dry=0)
    mat = shape([(10, 60), (80, 52), (96, 70), (24, 82)], smooth=False)
    fill(blur(mat, .4), 'gofun', .95, .3, opaque=True)
    edge(mat, 'usu', .8)
    quilt = shape([(30, 58), (82, 52.6), (95, 69), (36, 80.6), (32, 72), (30, 64)])
    wash(quilt, 'ai', .9, wob=.2, edge=.4)
    for k in range(8):
        p0 = (32 + k * 7.2, 58 - k * .66); p1 = (36 + k * 8.2, 80.6 - k * 1.5)
        line([p0, p1], .4, 'gofun', .5, 't', 't', dry=0)
    for cx, cy in [(48, 64), (66, 60), (60, 72), (80, 66), (42, 74)]:
        line(arc(cx, cy, 2, 1.4, 0, 360), .4, 'shu', .9, 't', 't', dry=0)
    fill(stroke([(30, 58.4), (82, 53)], 1.6, 't', 't', 'even', 0, 0), 'gofun', .95, .3, opaque=True)
    line([(30, 58), (82, 52.6), (95, 69), (36, 80.6), (32, 72), (30, 64)], .35, 'sumi', .7, 's', 'h', dry=0)
    pil = ell(16, 64, 6, 3.6, -8)
    wash(pil, 'cha', .7, wob=0, edge=.5)
    head = ell(22, 60, 5, 4.6, -8)
    fill(head, SKIN, .98, .3, opaque=True)
    hair = shape(arc(21.4, 59.6, 5.2, 4.8, 120, 150, -8) + [(18, 60)])
    wash(hair, 'sumi', .95, wob=0)
    line([(23, 60.4), (25, 60.2)], .3, 'sumi', .9, 's', 'h', dry=0)
    fill(ell(25, 62, 1.2, .8), 'beni', .55)
    towel = shape([(19, 56), (25.6, 54.8), (26.4, 57), (19.8, 58)], smooth=False)
    fill(towel, 'gofun', .97, .3, opaque=True)
    line([(19.4, 57), (26, 55.9)], .3, 'ai', .7, 't', 't', dry=0)
    edge(towel, 'usu', .7)
    hb = ell(78, 84, 9, 5)
    hbody = np.maximum(hb, rect(69, 84, 87, 92) * shape([(69, 84), (87, 84), (86, 92), (70, 92)], smooth=False))
    wash(hbody, 'ai', .7, wob=0, edge=.5)
    for x in np.arange(71, 86, 3):
        line(arc(x, 88, 1.2, 1.2, 0, 360), .2, 'gofun', .7, 't', 't', dry=0, wob=0)
    fill(ell(78, 84, 7.6, 3.8), 'hai', .9)
    fill(ell(78, 84, 3, 1.4), 'shu', .8)
    kt = ell(78, 79, 5, 3.6)
    wash(kt, 'sumi', .95, wob=0, edge=.3)
    line(arc(78, 77, 4.4, 4, 200, 140), .35, 'sumi', .9, 't', 't', dry=0)
    line([(82.6, 78.6), (86, 76.4)], .7, 'sumi', .9, 'b', 'h', dry=0)
    for i in range(3):
        line([(86 + i, 75), (84 + i * 1.5, 68), (88 + i, 62), (85 + i, 54)], .5, 'usu', .35, 's', 'h', dry=.4, bleed=1)
    tray = shape([(4, 84), (18, 82.6), (20, 90), (6, 91.6)], smooth=False)
    wash(tray, 'sumi', .9, wob=0)
    cup = ell(11, 85.6, 2.4, 1.2)
    fill(cup, 'gofun', .95, .2, opaque=True)
    fill(ell(11, 85.6, 1.6, .6), 'cha', .9)
    for k in range(2):
        pk = shape([(14 + k * 2, 86.6), (16.4 + k * 2, 86.4), (16.6 + k * 2, 88.4), (14.2 + k * 2, 88.6)], smooth=False)
        fill(pk, 'gofun', .95, .2, opaque=True)
        edge(pk, 'usu', .6)


def bust():  # 頁
    bg = rect(-5, -5, 105, 105)
    wash(bg, 'hai', .55, wob=0, gran=.7, mod=gradient(0, 0, 0, 100, 1, .6))
    s_, c_ = wc._surf()
    for _ in range(400):
        c_.arc(rng().uniform(0, 100), rng().uniform(0, 100), rng().uniform(.08, .18), 0, 2 * math.pi); c_.fill()
    fill(wc._arr(s_), 'gofun', .6, .2, opaque=True)
    sh = shape([(4, 104), (10, 80), (24, 68), (38, 63.4), (50, 62.6), (62, 63.4), (76, 68), (90, 80), (96, 104)])
    wash(sh, 'ai', .95, wob=.1, edge=.4)
    for row, y in enumerate(np.arange(78, 104, 3)):
        for x in np.arange(8 + (row % 2) * 2.4, 96, 4.8):
            line(arc(x, y + 2, 2.2, 2.2, 180, 180), .2, 'gofun', .55, 't', 't', dry=0, wob=0)
    apply('gofun', 0 * sh)
    for c, w, off in [('gofun', 2.2, 0), ('shu', 1.4, 2.2)]:
        line([(36 + off, 104), (43 + off * .4, 78), (48.6, 63.6)], w, c, .95, 't', 'h', dry=0)
        line([(66 - off, 104), (59 - off * .4, 78), (53, 63.6)], w, c, .95, 't', 'h', dry=0)
    neck = shape([(43.4, 52), (57, 52), (58.4, 62), (54, 66), (50.6, 67.4), (47, 66), (42.4, 62)])
    fill(neck, SKIN, .98, .3, opaque=True)
    line([(43.6, 54), (42.6, 62)], .3, 'cha', .7, 's', 'h', dry=0)
    line([(57, 56), (58, 62)], .25, 'cha', .5, 's', 'h', dry=0)
    face = shape([(40, 30), (40.4, 40), (42.4, 48), (46.4, 54.4), (51.6, 58), (56, 57.6), (59.6, 54), (61.4, 48.4), (62.4, 42), (62.2, 36), (60, 30)])
    fill(face, SKIN, .98, .3, opaque=True)
    wash(face, 'beni', .1, wob=0, mod=radial(48, 48, 7, 1, 0))
    line([(40, 32), (40.4, 40), (42.4, 48), (46.4, 54.4), (51.6, 58), (56, 57.6)], .3, 'cha', .85, 's', 'h', dry=0)
    line([(59.6, 54), (61.2, 49.6), (62.8, 48.6), (61.8, 46.4), (62.4, 42), (62.2, 36)], .3, 'cha', .85, 's', 'h', dry=0)
    for cx, w in [(48, 5.4), (58.2, 3.6)]:
        line([(cx - w / 2, 40.4), (cx, 39.4), (cx + w / 2, 40.2)], .4, 'sumi', .95, 'b', 'h', dry=0)
        line([(cx - w / 2 + .6, 41.2), (cx + w / 2 - .4, 41)], .25, 'sumi', .6, 's', 'h', dry=0)
        line([(cx - w / 2, 36.6), (cx, 35.6), (cx + w / 2 + .4, 36.2)], .25, 'sumi', .7, 's', 'h', dry=0)
    line([(60.4, 41), (61.8, 47), (60.4, 48.2)], .25, 'cha', .8, 's', 'h', dry=0)
    lips = shape([(54.6, 52.4), (56.6, 51.6), (58.4, 52.2), (56.8, 53.6)])
    fill(lips, 'shu', .95)
    hair = shape([(36.4, 44), (35, 34), (37, 24), (42, 18.4), (50, 16), (58, 17), (64, 22), (66, 30), (64.6, 36), (62.6, 31.6), (57, 28), (50, 28.4), (44, 29.4), (40.6, 33), (40, 44)])
    wash(hair, 'sumi', .95, wob=0, edge=.2, gran=.1)
    for k in range(6):
        line([(41 + k * 3, 29.8 - k * .2), (40 + k * 3.6, 24 - k * .4)], .12, 'usu', .6, 's', 'h', dry=0, wob=0)
    bin_ = shape([(36.4, 44), (32.6, 40), (33, 32), (36, 28), (38, 36), (40, 44)])
    wash(bin_, 'sumi', .8, wob=0)
    mage = shape([(42, 18), (40, 12), (44, 7), (52, 6), (58, 8.6), (60, 14), (56, 18), (50, 17)])
    wash(mage, 'sumi', .95, wob=0, edge=.2)
    comb = shape(arc(50, 20.4, 10, 3.6, 180, 180) + [(60, 20.4), (40, 20.4)])
    wash(comb, 'cha', .9, wob=0, edge=.6)
    wash(comb, 'kogecha', .5, wob=1, mod=lowfreq(14))
    for x in np.arange(41, 60, 1.2):
        line([(x, 20.4), (x, 22)], .2, 'kogecha', .8, 't', 't', dry=0, wob=0)
    for a, L, c in [(-40, 14, 'shu'), (-65, 12, 'kin'), (-140, 12, 'shu')]:
        r = math.radians(a)
        p0 = (52, 12)
        p1 = (p0[0] + L * math.cos(r), p0[1] + L * math.sin(r))
        line([p0, p1], .4, 'kin', .95, 't', 't', dry=0)
        fill(ell(*p1, 1.2, 1.2), c, .95)
    fill(stroke([(42, 13), (58, 11.6)], 1, 't', 't', 'even', 0, 0), 'shu', .95)


def horse():  # 馬
    wash(rect(-5, -5, 105, 105), 'ki', .15, wob=0)
    outline = [(44, 17), (36, 26), (28, 38), (21, 50), (17, 58), (18, 63.6), (23, 65.6), (30, 64.4), (38, 60), (48, 55), (56, 53), (60, 58), (64, 70), (68, 84), (70, 104), (96, 104), (93, 74), (86, 50), (76, 32), (64, 20), (56, 15)]
    m = shape(outline)
    ears = np.maximum(shape([(45, 18), (44, 5), (50, 12), (51, 16)]), shape([(51, 15.6), (55, 4.4), (58, 14)]))
    hm = np.maximum(m, ears)
    wash(hm, 'cha', .9, wob=.2, edge=.5)
    wash(hm, 'kogecha', .45, wob=0, mod=gradient(30, 30, 80, 80, 0, 1))
    wash(hm, 'ki', .35, wob=0, mod=gradient(20, 60, 40, 40, 1, 0))
    jaw = ell(46, 46, 10, 9)
    wash(jaw, 'kogecha', .25, wob=.2, wet=3)
    apply('gofun', blur(ell(40, 46, 5, 4, -30), 3) * .3, opaque=True)
    blaze = shape([(43, 21), (45, 22), (40, 32), (31, 44), (24, 54), (21.6, 57), (21, 54.6), (25, 46), (32, 34), (39, 25)])
    fill(blaze, 'gofun', .95, .6, opaque=True)
    wash(np.maximum(shape([(17, 58), (24, 56), (28, 62), (23, 65.6), (18, 63.6)]), 0), 'sumi', .45, wob=0)
    line(outline[:10], .6, 'kogecha', .95, 's', 'h', dry=.2)
    line([(56, 53), (60, 58), (64, 70), (68, 84), (70, 104)], .6, 'kogecha', .9, 's', 'h', dry=.3)
    line([(56, 15), (64, 20), (76, 32), (86, 50), (93, 74), (96, 104)], .6, 'kogecha', .9, 's', 'h', dry=.3)
    line([(45, 18), (44, 5), (50, 12)], .45, 'kogecha', .95, 's', 't', dry=0)
    line([(51, 15.6), (55, 4.4), (58, 14)], .45, 'kogecha', .95, 's', 't', dry=0)
    wash(shape([(45.6, 15), (45, 8), (48.6, 12)]), 'sumi', .5, wob=0)
    eye = shape([(36.4, 31.6), (39, 29.8), (42.2, 30.4), (40, 32.8)])
    fill(eye, 'sumi', .97, .2)
    fill(ell(39.6, 30.8, .5, .45), 'gofun', 1, .2, opaque=True)
    line([(35.8, 30.4), (39, 28.4), (43, 29.4)], .3, 'kogecha', .9, 's', 'h', dry=0)
    line([(20.6, 55.6), (23, 57.6), (21.8, 60)], .5, 'sumi', .9, 'b', 'h', dry=0)
    line([(18.6, 63), (24, 62.6)], .3, 'sumi', .8, 's', 'h', dry=0)
    line([(36, 50), (44, 54), (52, 52)], .3, 'kogecha', .5, 's', 'h', dry=.3)
    for k in range(34):
        t = rng().uniform(.0, 1)
        P = spline([(54, 15), (64, 20), (76, 32), (86, 50), (93, 74)])
        p = P[int(t * (len(P) - 1))]
        L = rng().uniform(8, 16)
        a = math.radians(rng().uniform(10, 40) + t * 20)
        line([tuple(p), (p[0] + L * .5 * math.cos(a), p[1] + L * .5 * math.sin(a) - 2), (p[0] + L * math.cos(a), p[1] + L * math.sin(a))], rng().uniform(.8, 2), 'sumi', .9, 'b', 'h', dry=.7)
    for k in range(9):
        x0 = 47 + rng().uniform(-1, 3)
        line([(x0, 15), (x0 - 4 - k * .4, 21 + k * .4), (x0 - 6 - k * .6, 27 + rng().uniform(-1, 2))], rng().uniform(.6, 1.2), 'sumi', .9, 'b', 'h', dry=.6)
    R_ = lambda p, w=1.3: fill(stroke(p, w, 't', 't', 'even', 0, 0), 'shu', .95, .3)
    R_([(42, 20), (48, 17.6), (54, 16.4)])
    R_([(44.6, 18.6), (42, 32), (40, 44), (38.6, 55)])
    R_([(22, 50), (28, 54), (33, 58)])
    R_([(28, 54), (38.6, 55)])
    for x0 in np.arange(36, 46, .8):
        line([(x0, 56), (x0 + rng().uniform(-1, 1), 64 + rng().uniform(0, 4))], .35, 'shu', .9, 't', 'h', dry=0)
    fill(ell(38.6, 55, 1.4, 1.4), 'kin', .95)
    fill(ell(42, 32, 1, 1), 'kin', .95)


def koi():  # 魚
    water = rect(-5, -5, 105, 105)
    wash(water, 'midori', .55, wob=0, mod=gradient(0, 0, 100, 100, .7, 1))
    wash(water, 'ai', .45, wob=0, mod=lowfreq(4))
    for _ in range(40):
        x, y = rng().uniform(0, 100), rng().uniform(0, 100)
        line(arc(x, y, rng().uniform(2, 5), rng().uniform(.6, 1.4), 200, 140), .3, 'gofun', .35, 's', 'h', dry=.4)
    k2 = shape([(70, 14), (78, 12), (86, 16), (92, 24), (96, 32), (92, 30), (86, 24), (78, 20), (72, 18)])
    wash(blur(k2, 1.2), 'ki', .55, wob=0)
    for cx, cy, r in [(12, 86, 12), (90, 74, 9)]:
        pad = shape(arc(cx, cy, r, r * .8, 20, 330, n=24) + [(cx, cy)])
        wash(pad, 'midori', .85, wob=.2, edge=.6)
        for a in range(30, 350, 30):
            rr = math.radians(a)
            line([(cx, cy), (cx + r * .9 * math.cos(rr), cy + r * .72 * math.sin(rr))], .2, 'fukamidori', .5, 't', 'h', dry=0, wob=0)
    spine = [(30, 24), (40, 34), (52, 48), (60, 62), (66, 76)]
    P, _ = resample(spline(spine), .3)
    T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    N = np.c_[-T[:, 1], T[:, 0]]
    t = np.linspace(0, 1, len(P))
    wprof_ = 8.6 * np.sin(np.clip(t * 1.05 + .1, 0, 1) * np.pi) ** .7 * (1 - .55 * t) + .8
    L_ = P + N * wprof_[:, None]; Rr = P - N * wprof_[:, None]
    body = shape([tuple(p) for p in np.vstack([L_, Rr[::-1]])[::4]], smooth=False)
    body = blur(body, .4)
    tail = shape([(64, 74), (60, 86), (64, 94), (68, 86), (76, 92), (76, 84), (70, 74)])
    fins = [shape([(36, 36), (26, 42), (24, 48), (32, 44), (40, 40)]), shape([(46, 34), (56, 28), (58, 32), (52, 40)]), shape([(52, 42), (60, 32), (68, 34), (60, 46)])]
    for f in fins + [tail]:
        fill(f, 'gofun', .55, .5, opaque=True)
        wash(f, 'shu', .3, wob=0)
        edge(f, 'shu', .5)
    for f, base in [(tail, (67, 74))]:
        for a in np.linspace(80, 120, 7):
            r = math.radians(a)
            apply('shu', lines([[base, (base[0] + 20 * math.cos(r), base[1] + 20 * math.sin(r))]], .12) * f * .5)
    fill(body, 'gofun', .97, .3, opaque=True)
    wash(body, 'ai', .15, wob=0, mod=gradient(0, 0, 100, 100, 0, 1))
    reds = [shape([(26, 22), (32, 18), (38, 22), (40, 30), (34, 30), (28, 28)]), shape([(40, 32), (48, 34), (56, 44), (58, 52), (50, 48), (44, 40)]), shape([(58, 56), (64, 62), (64, 70), (58, 66)])]
    for rm in reds:
        wash(rm * body, 'shu', .95, wob=.3, edge=.5)
    sc = []
    for i, f in enumerate(np.linspace(.2, .85, 14)):
        p = P[int(f * (len(P) - 1))]; n = N[int(f * (len(P) - 1))]; tt = T[int(f * (len(P) - 1))]
        w = wprof_[int(f * (len(P) - 1))]
        for j in np.linspace(-.7, .7, 5):
            c = p + n * w * j
            sc.append(arc(*c, 1.6, 1.6, math.degrees(math.atan2(tt[1], tt[0])) + 120, 120))
    apply('aka', lines(sc, .14) * body * .5)
    edge(body, 'sumi', .55, .5)
    fill(ell(29.6, 26, .9, .9), 'sumi', .95)
    fill(ell(29.4, 25.7, .3, .3), 'gofun', 1, .1, opaque=True)
    for d0 in [(-1, 1), (1, -1)]:
        line([(25.6, 22.6), (22 + d0[0] * 2, 22 + d0[1] * 2), (18 + d0[0] * 3, 24 + d0[1] * 3)], .2, 'sumi', .7, 's', 'h', dry=0)
    line(arc(32.6, 27.6, 4, 4, 140, 80), .3, 'aka', .6, 's', 'h', dry=0)
    for x, y in [(30, 60), (80, 40), (50, 86)]:
        for k in range(3):
            line(arc(x, y, 3 + k * 2.4, 1 + k * .8, 0, 360, n=30), .2, 'gofun', .4 - k * .1, 't', 't', dry=0)


def crane():  # 鳥
    wash(rect(-5, -5, 105, 105), 'ki', .14, wob=0)
    sun = ell(76, 24, 12, 12)
    wash(sun, 'shu', .92, wob=0, edge=.3)
    pine([(-6, 14), (10, 18), (24, 14), (38, 18)], [(30, 12, 10, 3), (14, 22, 8, 2.6), (40, 22, 7, 2.4)], 2.4)
    wash(rect(-5, 90, 105, 105), 'ai', .12, wob=.5)
    body = shape([(38, 54), (44, 48), (54, 47), (66, 50), (74, 57), (66, 64), (52, 66), (42, 62)])
    fill(body, 'gofun', .97, .3, opaque=True)
    wash(body, 'ai', .2, wob=0, mod=gradient(0, 50, 0, 66, 0, 1))
    for k in range(5):
        line([(48 + k * 4, 52 + k * .4), (52 + k * 4, 58 + k * .6)], .2, 'usu', .55, 's', 'h', dry=0)
    tail = np.zeros((S, S), np.float32)
    for k in range(7):
        pts = [(62 + k * .6, 54 + k * 1.1), (72 + k * .8, 58 + k * 1.6), (80 + k * .4, 64 + k * 2.4)]
        tail = np.maximum(tail, stroke(pts, 3.2, 'b', 'h', None, .6, .1))
    wash(tail, 'sumi', .92, wob=0, edge=.3)
    neck = [(40, 54), (35, 46), (34.6, 36), (37.6, 27), (39.6, 21)]
    fill(stroke(neck, 3.4, 't', 't', 'even', 0, .05), 'gofun', .97, .3, opaque=True)
    nm = stroke([(42.6, 51.4), (37.6, 44), (37.4, 35), (39.6, 28), (41.2, 22)], 2.4, 't', 'h', None, .3, .05)
    wash(nm, 'sumi', .95, wob=0)
    line([(38.6, 54), (33.4, 46), (33, 36), (36, 27), (38, 21.4)], .3, 'usu', .7, 's', 'h', dry=0)
    head = ell(40, 19.4, 3, 2.6)
    fill(head, 'gofun', .97, .2, opaque=True)
    fill(ell(40.6, 17.4, 2, 1.2), 'shu', .97)
    wash(shape([(38.6, 19), (42.6, 19.2), (42, 21.6), (39, 21.6)]), 'sumi', .9, wob=0)
    fill(ell(38.6, 19.2, .45, .45), 'sumi', .95)
    line([(37.4, 19.6), (31, 22.4), (26.4, 23.6)], .9, 'matcha', .95, 't', 'h', dry=0)
    line([(37.4, 19.6), (31, 22.4), (26.4, 23.6)], .2, 'sumi', .6, 't', 'h', dry=0)
    line([(38, 54), (44, 48), (54, 47), (66, 50), (74, 57)], .3, 'usu', .8, 's', 'h', dry=0)
    line([(42, 62), (52, 66), (66, 64)], .3, 'usu', .8, 's', 'h', dry=0)
    for pts in [[(52, 65), (52, 78), (51, 93)], [(57, 65), (60, 78), (62, 93)]]:
        line(pts, .7, 'usu', .95, 't', 't', dry=0)
        k_ = pts[1]
        fill(ell(*k_, .6, .9), 'usu', .95)
    for x in (51, 62):
        line([(x - 4, 93.6), (x + 4, 93.2)], .5, 'usu', .9, 'b', 'h', dry=0)
    grass(70, 104, 94, 14, (3, 8), 'fukamidori', .6, .4)


def sparrow():  # 隹
    wash(rect(-5, -5, 105, 105), 'sora', .2, wob=0, mod=gradient(0, 0, 0, 100, 1, .3))
    br = [(-6, 78), (16, 70), (30, 66), (48, 64.6), (64, 58), (80, 50), (96, 40)]
    line(br, 3.4, 'kogecha', .95, 'b', 'h', dry=.6)
    for pts, w in [([(30, 66), (34, 56), (30, 44), (36, 34)], 1.6), ([(64, 58), (70, 66), (82, 70)], 1.4), ([(80, 50), (86, 38), (84, 26)], 1.4), ([(16, 70), (10, 60), (14, 50)], 1.2)]:
        line(pts, w, 'kogecha', .95, 'b', 'h', dry=.5)
    def blossom(cx, cy, r, c):
        fl = np.zeros((S, S), np.float32)
        for k in range(5):
            a = math.radians(k * 72 - 90 + rng().uniform(-10, 10))
            fl = np.maximum(fl, ell(cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a), r * .75, r * .7))
        outlined(fl, 'gofun', 'beni', .97, .7, .4)
        if c:
            wash(fl, c, .4, wob=0, mod=radial(cx, cy, r * 2, 1, .2), gran=0)
        for k in range(8):
            a = rng().uniform(0, 2 * math.pi)
            line([(cx, cy), (cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a))], .1, 'kin', .9, 's', 'h', dry=0, wob=0)
            fill(ell(cx + r * .9 * math.cos(a), cy + r * .9 * math.sin(a), .25, .25), 'kin', .95)
    for cx, cy, r, c in [(34, 34, 2.6, None), (30, 46, 2.2, 'momo'), (84, 26, 2.6, None), (86, 40, 2.2, 'momo'), (14, 50, 2.2, None), (82, 70, 2.6, 'momo'), (8, 74, 2.2, None), (92, 44, 1.6, None)]:
        blossom(cx, cy, r, c)
    for x, y in [(36, 44), (10, 60), (74, 64), (88, 32)]:
        fill(ell(x, y, .9, 1.1), 'aka', .95)
    body = shape([(36, 52), (40, 42), (48, 37.6), (58, 39), (63, 46), (62, 56), (54, 63), (44, 64), (38, 60)])
    wash(body, 'ki', .35, wob=.2, edge=.4)
    belly = shape([(40, 54), (46, 50), (56, 52), (58, 58), (50, 63), (42, 62)])
    fill(belly, 'gofun', .8, 1.2, opaque=True)
    wash(belly, 'hai', .15, wob=0)
    back = shape([(36, 52), (40, 44), (48, 42), (56, 46), (52, 54), (42, 56)])
    wash(back, 'cha', .85, wob=.2, edge=.5)
    for k in range(9):
        x = 40 + k * 1.6; y = 46 + rng().uniform(-2, 2)
        line([(x, y), (x - 1.4, y + 3.4)], .6, 'sumi', .8, 'b', 'h', dry=0)
    line([(42, 51), (52, 52)], .6, 'gofun', .9, 's', 'h', dry=0)
    tail = shape([(37, 54), (26, 56), (22, 58), (25, 60), (38, 59)])
    wash(tail, 'kogecha', .9, wob=0, edge=.4)
    head = ell(57, 39.4, 6.6, 6)
    fill(head, 'gofun', .95, .4, opaque=True)
    cap = shape(arc(57, 39.4, 6.6, 6, 180, 200) + [(62, 38), (54, 37.6)])
    wash(cap, 'cha', .95, wob=.1, edge=.5)
    fill(ell(58.6, 42.4, 1.5, 1.4), 'sumi', .9)
    bib = shape([(61, 44), (63.4, 44.4), (62.6, 48), (60, 47)])
    wash(bib, 'sumi', .9, wob=0)
    fill(ell(60.6, 38.4, .9, .9), 'sumi', .97)
    fill(ell(60.3, 38.1, .3, .3), 'gofun', 1, .1, opaque=True)
    beak = shape([(62.8, 38.8), (66, 40), (62.8, 41.2)], smooth=False)
    fill(beak, 'sumi', .95, .2)
    line([(36, 52), (40, 42), (48, 37.6)], .3, 'kogecha', .7, 's', 'h', dry=0)
    line([(63, 46), (62, 56), (54, 63), (44, 64)], .3, 'usu', .7, 's', 'h', dry=0)
    for x in (48, 52):
        line([(x, 63), (x + .6, 66)], .5, 'kogecha', .9, 't', 't', dry=0)
        line([(x - 1.2, 66), (x + 2, 65.6)], .35, 'kogecha', .9, 't', 'h', dry=0)


SCENES = {'hito': fisherman, 'onna': bijin, 'ko': child, 'dai': daibutsu, 'te': buddha_hand, 'yamaidare': sickroom, 'ogai': bust, 'uma': horse, 'sakana': koi, 'tori': crane, 'furutori': sparrow}
