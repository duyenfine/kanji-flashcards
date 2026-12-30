import sys, os, numpy as np
sys.path.insert(0, '/home/claude/brush')
import engine
from art import ART
from PIL import Image

S = engine.S
COLS, ROWS = 8, 6
out = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/site'
os.makedirs(out, exist_ok=True)
K = np.zeros((ROWS * S, COLS * S), np.float32)
R = np.zeros_like(K)
for i, f in enumerate(ART):
    engine.begin(1000 + i)
    f()
    kw, r = engine.finish()
    y, x = (i // COLS) * S, (i % COLS) * S
    K[y:y + S, x:x + S] = kw
    R[y:y + S, x:x + S] = r
print(len(ART), 'cells')

def save(a, name):
    al = (np.clip(a, 0, 1) * 255).astype(np.uint8)
    im = Image.merge('RGBA', [Image.new('L', al.shape[::-1], 0)] * 3 + [Image.fromarray(al)])
    p = f'{out}/{name}.webp'
    im.save(p, 'WEBP', quality=80, method=6, alpha_quality=70)
    print(name, os.path.getsize(p) // 1024, 'KB')

save(K, 'ink'); save(R, 'shu')

# contact sheet preview
bg = np.array([244, 240, 232], np.float32); ink = np.array([35, 32, 28], np.float32); shu = np.array([181, 64, 44], np.float32)
img = bg * (1 - R[..., None]) + shu * R[..., None]
img = img * (1 - K[..., None]) + ink * K[..., None]
Image.fromarray(img.astype(np.uint8)).resize((COLS * 200, ROWS * 200), Image.LANCZOS).save('/home/claude/brush/sheet.png')
