# Packs words.txt, third.txt, notes.txt and the app's src/kanji.txt into widget.src.js and writes ../widget.js (the size limit is 64 KB).
import base64, os, subprocess, zlib
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
read = lambda f: open(HERE + f, encoding='utf-8').read().strip()

def text():
    words = [l.split('|') for l in read('words.txt').split('\n')]
    third = [l.split('|', 1) for l in read('third.txt').split('\n')]
    assert [w[0] for w in words] == [t[0] for t in third], 'third.txt has other words than words.txt'
    ex = [e.split('=') for w, t in zip(words, third) for e in w[5].split('^') + [t[1]]]
    assert len(ex) == 3 * len(words) and all(len(e) == 3 for e in ex)
    used = set(''.join(w[0] for w in words))   # the table also has the kanji of the Tech cards
    kanji = '\n'.join(l for l in read('../../src/kanji.txt').split('\n') if l[0] in used)
    cols = ['\n'.join('|'.join(w[:5]) for w in words)] + ['\n'.join(e[i] for e in ex) for i in range(3)] + [kanji, read('notes.txt')]
    return '\n\n'.join(cols)

def pack(t):
    best = None
    for level in (8, 9):
        c = zlib.compressobj(9, zlib.DEFLATED, -15, level); d = c.compress(t.encode()) + c.flush()
        if best is None or len(d) < len(best): best = d
    assert zlib.decompress(best, -15).decode() == t
    return base64.b64encode(best).decode().rstrip('=')

if __name__ == '__main__':
    t = text(); s = read('widget.src.js') + '\n'; assert s.count('@DATA@') == 1
    out = s.replace('@DATA@', pack(t)); size = len(out.encode())
    # the widget's own unpack() has to give the same text back
    js = out[out.index('const unpack ='):out.index('const [WORDS')]
    got = subprocess.run(['node', '-e', js + 'process.stdout.write(unpack(require("fs").readFileSync(0, "utf8")))'], input=pack(t), capture_output=True, text=True, encoding='utf-8', check=True).stdout
    assert got == t, 'unpack() gives other text'
    assert size <= 65000, f'{size} bytes is over the limit'
    open(HERE + '../widget.js', 'w', encoding='utf-8').write(out); print(size, 'bytes')
