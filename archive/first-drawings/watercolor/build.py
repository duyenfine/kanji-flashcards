import sys, os, zlib, importlib, numpy as np, cv2
sys.path.insert(0, '/home/claude/wc')
import wc
ORDER = 'hito katana chikara kuchi tsuchi yama kawa onna ko ukanmuri madare gyoninben shinnyo kusa kemono kozato dai kokoro te hi tsuki ki mizu hi_fire ta me ishi shimesu nogi yamaidare kome ito take koromo gen kai kuruma kane mon ame furutori shoku ogai uma sakana tori'.split()
assert len(ORDER) == 46
sc = {}
for m in ('scenes_a', 'scenes_b', 'scenes_c', 'scenes_d'):
    sc.update(importlib.import_module(m).SCENES)
out = '/home/claude/site/img'; os.makedirs(out, exist_ok=True)
tot = 0
for i, n in enumerate(ORDER):
    wc.begin(zlib.crc32(n.encode()) % 100000)
    sc[n]()
    wc.finish(f'{out}/p{i:02d}.webp', thumb=f'{out}/t{i:02d}.webp')
    tot += os.path.getsize(f'{out}/p{i:02d}.webp')
print('total', tot // 1024, 'KB')
im = cv2.imread(f'{out}/p00.webp', cv2.IMREAD_UNCHANGED); print(im.shape)
# overview sheet
tiles = []
for i in range(46):
    t = cv2.imread(f'{out}/t{i:02d}.webp', cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    a = t[..., 3:]; bg = np.array([0xe4, 0xee, 0xf3], np.float32) / 255
    tiles.append(((t[..., :3] * a + bg * (1 - a)) * 255).astype(np.uint8))
rows = []
for r in range(6):
    row = tiles[r * 8:(r + 1) * 8]
    row += [np.full_like(tiles[0], 255)] * (8 - len(row))
    rows.append(np.hstack(row))
cv2.imwrite('/home/claude/wc/all.png', np.vstack(rows))
