import sys, os, importlib, time, numpy as np, cv2
sys.path.insert(0, '/home/claude/wc')
import wc

mods = sys.argv[1].split(',')
only = sys.argv[2].split(',') if len(sys.argv) > 2 and sys.argv[2] else None
os.makedirs('/home/claude/wc/out', exist_ok=True)
tiles = []
for mn in mods:
    M = importlib.import_module(mn)
    for name, f in M.SCENES.items():
        if only and name not in only:
            continue
        t = time.time()
        wc.begin(abs(hash(name)) % 10000)
        f()
        out = wc.finish(f'/home/claude/wc/out/{name}.webp')
        rgb = out[..., :3].astype(np.float32) / 255
        a = out[..., 3:].astype(np.float32) / 255
        card = np.array([0xf3, 0xee, 0xe4], np.float32) / 255
        tiles.append(((rgb * a + card * (1 - a)) * 255).astype(np.uint8))
        print(name, f'{time.time() - t:.1f}s', os.path.getsize(f'/home/claude/wc/out/{name}.webp') // 1024, 'KB')
cols = min(4, len(tiles))
rows = (len(tiles) + cols - 1) // cols
size = int(sys.argv[3]) if len(sys.argv) > 3 else 400
sheet = np.full((rows * size, cols * size, 3), 255, np.uint8)
for i, t in enumerate(tiles):
    r, c = divmod(i, cols)
    sheet[r * size:(r + 1) * size, c * size:(c + 1) * size] = cv2.resize(t, (size, size), interpolation=cv2.INTER_AREA)
cv2.imwrite('/home/claude/wc/sheet.png', cv2.cvtColor(sheet, cv2.COLOR_RGB2BGR))
