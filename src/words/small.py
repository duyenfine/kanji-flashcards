"""Writes paintings/words/001.jpg to 300.jpg, the small pictures that the widget loads.
They are cut from the app's own pictures, so they always match the cards.
After a change: commit and push, then put the new commit id into widget/src/widget.src.js."""
import json, os
from PIL import Image
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')) + '/'
V = json.load(open(ROOT + 'src/words/voc.json', encoding='utf-8')); P = json.load(open(ROOT + 'src/words/pack.json'))
im = {o['g']: n for o, n in zip(V, P['im'])}
for k, row in enumerate(open(ROOT + 'widget/src/words.txt', encoding='utf-8').read().split('\n')):
    n = im[row.split('|')[0]]
    if n[0] == '@': a = Image.open(ROOT + f'app/img/{n[1:]}.webp')
    else:
        f, j = P['pm'][n].split(':'); j = int(j)
        x, y = j % 2 * 640, j // 2 * 640; a = Image.open(ROOT + f'app/img/{f}.webp').crop((x, y, x + 640, y + 640))
    cut = ROOT + f'src/words/cut/{n}.png'      # sharper, if cut.py has just run
    if os.path.exists(cut): a = Image.open(cut)
    a.convert('RGB').resize((640, 640), Image.LANCZOS).save(ROOT + f'paintings/words/{k + 1:03d}.jpg', quality=88, optimize=True)
print('300 pictures')
