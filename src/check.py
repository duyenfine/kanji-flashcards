import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..')) + '/'
import re, sys, json, unicodedata
sys.path.insert(0, ROOT + 'src')
from gdata import G
import fugashi

T = fugashi.Tagger()
KAN = re.compile(r'[\u4e00-\u9fff々]')

def plain(s):  # kanji text, no markup
    return re.sub(r'\{([^|}]+)\|[^}]+\}', r'\1', s).replace('[', '').replace(']', '').replace('/', '')
def kana(s):   # reading in hiragana
    return re.sub(r'\{[^|}]+\|([^}]+)\}', r'\1', s).replace('[', '').replace(']', '').replace('/', '')
def k2h(s):
    return ''.join(chr(ord(c) - 0x60) if 'ァ' <= c <= 'ヶ' else c for c in s)

B = {}
rows = "あいうえお かきくけこ さしすせそ たちつてと なにぬねの はひふへほ まみむめも や_ゆ_よ らりるれろ わ___を がぎぐげご ざじずぜぞ だぢづでど ばびぶべぼ ぱぴぷぺぽ".split()
cons = ['', 'k', 's', 't', 'n', 'h', 'm', 'y', 'r', 'w', 'g', 'z', 'd', 'b', 'p']
for r, c in zip(rows, cons):
    for ch, v in zip(r, 'aiueo'):
        if ch != '_': B[ch] = c + v
B.update({'し': 'shi', 'ち': 'chi', 'つ': 'tsu', 'ふ': 'fu', 'じ': 'ji', 'ぢ': 'ji', 'づ': 'zu', 'を': 'o', 'ん': 'n'})
Y = {'ゃ': 'a', 'ゅ': 'u', 'ょ': 'o'}
SMALL = {'ぁ': 'a', 'ぃ': 'i', 'ぅ': 'u', 'ぇ': 'e', 'ぉ': 'o'}
MAC = {'a': 'ā', 'i': 'ī', 'u': 'ū', 'e': 'ē', 'o': 'ō'}

def rom(h):
    out = []
    i = 0
    h = k2h(h)
    while i < len(h):
        c = h[i]
        n = h[i + 1] if i + 1 < len(h) else ''
        if c == 'っ':
            nxt = rom(h[i + 1:i + 3])[:1] if i + 1 < len(h) else ''
            out.append('t' if nxt == 'c' else nxt)
            i += 1; continue
        if c == 'ー':
            if out and out[-1] and out[-1][-1] in MAC: out[-1] = out[-1][:-1] + MAC[out[-1][-1]]
            i += 1; continue
        if n in Y and c in B:
            base = B[c]
            if base in ('shi', 'chi', 'ji'): out.append(base[:-1] + Y[n])
            else: out.append(base[:-1] + 'y' + Y[n])
            i += 2; continue
        if n in SMALL and c in B:
            out.append(B[c][:-1] + SMALL[n]); i += 2; continue
        if c == 'ん':
            out.append("n'" if n and (n in 'あいうえおやゆよ') else 'n'); i += 1; continue
        out.append(B.get(c, c)); i += 1
    s = ''.join(out)
    s = s.replace('ou', 'ō').replace('oo', 'ō').replace('uu', 'ū').replace('aa', 'ā')
    return s

JOIN_AUX = {'助動詞', '接尾辞'}
JOIN_P = {'て', 'で', 'たり', 'だり', 'ながら', 'ば'}

def units(s):
    s = s.replace('[', '').replace(']', '').replace('/', '')
    out = []
    for m in re.finditer(r'\{([^|}]+)\|([^}]+)\}|(.)', s):
        if m.group(3) is not None: out.append((m.group(3), k2h(m.group(3))))
        else: out.append((m.group(1), m.group(2)))
    return out

def romaji(sentence):
    """romaji from my own readings; MeCab only finds word boundaries and parts of speech."""
    us = units(sentence)
    p = ''.join(u[0] for u in us)
    toks = list(T(p))
    # group tokens so that no group boundary falls inside a ruby unit
    bounds = set(); pos = 0
    for u in us: pos += len(u[0]); bounds.add(pos)
    groups = []; cur = []; pos = 0
    for w in toks:
        cur.append(w); pos += len(w.surface)
        if pos in bounds: groups.append(cur); cur = []
    if cur: groups.append(cur)
    # reading of each group from my units; join groups into words, then romanise each word
    ui = 0; words = []  # each word: [kana, cap]
    prev_prefix = False; prev_pos = ''
    for gtoks in groups:
        glen = sum(len(w.surface) for w in gtoks); r = ''; took = 0
        while took < glen:
            r += us[ui][1]; took += len(us[ui][0]); ui += 1
        f = gtoks[0].feature
        surf = ''.join(w.surface for w in gtoks)
        if f.pos1 == '補助記号':
            if words: words[-1][0] += {'。': '.', '、': ',', '？': '?', '！': '!'}.get(surf, '')
            prev_prefix = False
            continue
        if f.pos1 == '助詞' and surf == 'は': r = 'わ'
        if f.pos1 == '助詞' and surf == 'へ': r = 'え'
        if surf == 'を': r = 'お'
        lem = (f.lemma or '').split('-')[0]
        join = False
        if words and not words[-1][0].endswith(('.', ',', '?', '!')):
            if prev_prefix: join = True
            elif f.pos1 == '接尾辞': join = True; r = ('-' if surf in ('さん', 'くん', 'ちゃん') else '') + r
            elif f.pos1 == '助動詞' and lem not in ('だ', 'です'): join = True
            elif f.pos1 == '助詞' and surf in JOIN_P and ((f.pos2 == '接続助詞' and prev_pos in ('動詞', '助動詞', '形容詞')) or surf in ('たり', 'だり', 'ながら')): join = True
            elif f.pos1 == '形容詞' and lem in ('無い', 'ない') and words[-1][0].endswith('く'): join = True
            elif surf == '語': join = True
        if join: words[-1][0] += r; words[-1][1] = words[-1][1]
        else: words.append([r, f.pos2 == '固有名詞'])
        prev_prefix = gtoks[-1].feature.pos1 == '接頭辞'
        prev_pos = gtoks[-1].feature.pos1
    def romw(w):
        tail = ''
        while w[0] and w[0][-1] in '.,?!': tail = w[0][-1] + tail; w[0] = w[0][:-1]
        parts = w[0].split('-')
        x = '-'.join(rom(p) for p in parts)
        if w[1]: x = x[:1].upper() + x[1:]
        return x + tail
    words = [romw(w) for w in words]
    s2 = ' '.join(words)
    s2 = s2.replace('dō shite', 'dōshite').replace('Dō shite', 'Dōshite').replace('itsu ka', 'itsuka')
    s2 = re.sub(r'(^|[.?!] )([a-zāīūēō])', lambda m: m.group(1) + m.group(2).upper(), s2)
    return s2, None

issues = []
def bare_kanji(s):
    t = re.sub(r'\{[^}]+\}', '', s)
    return KAN.findall(t)

out = []
for i, g in enumerate(G):
    tag = f"{i:02d} {g['p']}"
    if len(g['n']) > 150: issues.append((tag, 'note long', len(g['n'])))
    for j, (s, en, ds) in enumerate(g['ex']):
        if s.count('[') != 1: issues.append((tag, 'blank count', s))
        if bare_kanji(s): issues.append((tag, 'bare kanji', s, bare_kanji(s)))
        ans = re.search(r'\[([^\]]*)\]', s).group(1)
        if len(set(ds)) != 3 or ans in ds: issues.append((tag, 'distractors', s, ds))
        for d in ds:
            if bare_kanji(d): issues.append((tag, 'bare kanji d', d))
        r, mk = romaji(s)
        if r is None: issues.append((tag, 'reading', plain(s), k2h(kana(s)), mk))
        out.append((tag, plain(s), r))
    tiles, en, alts = g['b']
    ts = tiles.split('/')
    if not 3 <= len(ts) <= 7: issues.append((tag, 'tiles', len(ts)))
    if bare_kanji(tiles): issues.append((tag, 'bare kanji b', tiles))
    r, mk = romaji(tiles)
    if r is None: issues.append((tag, 'reading b', plain(tiles), k2h(kana(tiles)), mk))
    pts = sorted(plain(t) for t in ts)
    for a in alts:
        # an alt must be a reordering of the same tiles
        rest = a; used = []
        import itertools
        ok = any(''.join(perm) == a for perm in itertools.permutations([plain(t) for t in ts]))
        if not ok: issues.append((tag, 'alt not a reordering', a))
    for c in g.get('cj', []):
        base, lab, ans, ds = c
        if len(set(ds)) != 3 or ans in ds: issues.append((tag, 'cj distractors', c))
        for x in [base, ans] + ds:
            if bare_kanji(x): issues.append((tag, 'bare kanji cj', x))
        r, mk = romaji(ans)
        if r is None: issues.append((tag, 'reading cj', plain(ans), k2h(kana(ans)), mk))

print(len(G), 'points')
for x in issues: print(*x)
json.dump(out, open(ROOT + 'src/romaji.json', 'w'), ensure_ascii=False, indent=0)
