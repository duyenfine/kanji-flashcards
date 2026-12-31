"""What each word's kanji are made of, for the word and Tech cards.
src/kanji.txt holds: kanji | meaning | radical | other parts | another common reading. "*" stands for a kanji that is a radical itself.
The 80 N5 kanji take their parts from the by-radical page, so that all the pages agree."""
import re

def rows(root):
    out = {}
    for l in open(root + 'src/kanji.txt', encoding='utf-8').read().strip().split('\n'):
        k, m, rad, rest, also = l.split('|'); assert k not in out, k
        out[k] = (m, rad, rest, also)
    return out

def build(root, html, words, brk, KD, rom):
    """words: every word shown on a card. Gives {kanji: [meaning, kanji card, reading, romaji, own radical card, parts]}.
    A part is [shape, meaning, 1 for the radical, card], and a card is 'r12', 'k3' or ''."""
    T = rows(root); N5 = {d[0]: i for i, d in enumerate(KD)}
    R = re.findall(r"\n\['(.)','([^']*)','[^']*','[^']*','([^']*)',\d+,", html[html.index("const D=["):html.index('const RK=')]); assert len(R) == 101
    RI = {g: i for i, (g, _, _) in enumerate(R)}; RI.update({v: i for i, (_, v, _) in enumerate(R) if v and v not in RI})
    name = lambda i: re.split(r',| ·', R[i][2])[0].lower()
    def part(g, m, main):
        if g == '阝': return [g, m, main, f'r{RI[g]}']          # one card for hill (left) and village (right)
        if g in RI: return [g, name(RI[g]), main, f'r{RI[g]}']
        if g in N5 and not main: return [g, m, main, f'k{N5[g]}']
        return [g, m, main, '']
    out = {}
    for k in dict.fromkeys(c for w in words for c in w if '\u4e00' <= c <= '\u9fff'):
        m, rad, rest, also = T[k]; own = None; ps = []
        if k in N5:
            m = KD[N5[k]][1][0].lower() + KD[N5[k]][1][1:]
            for g, t, main in brk[N5[k]]: ps.append(part(g, t, main))
            if not any(p[2] for p in ps): own = f'r{RI[k]}' if k in RI else ''
        else:
            if rest.startswith('*'): own = f'r{RI[k]}' if k in RI else ''; rest = rest[1:]
            else: ps.append(part(rad[0], rad[2:], 1))
            for t in filter(None, rest.split(', ')):
                a = re.fullmatch(r'(?:(two|another|four more) )?(.)(?: (.+))?', t); assert a, (k, t)
                n, g, tm = a.groups(); p = part(g, {'人': 'person', '百': 'hundred'}.get(g, tm), 0)
                if n in ('two', 'four more'): p[1] = {'斤': 'axe'}.get(g, p[1]) + (' ×2' if n == 'two' else ' ×4')
                ps.append(p)
        ps.sort(key=lambda p: -p[2])
        out[k] = [m, N5.get(k, -1), also, rom(also) if also else '', own, ps]
    return out
