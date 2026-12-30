# finish2.py <rawdir> <dstdir>: white-balance paper corners to #f3eee4 (only corners that look like paper), write p/t webp
import sys, os, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
target = np.array([0xe4, 0xee, 0xf3], np.float32)
tot = 0
lo, hi = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, 46)
for i in range(lo, hi):
    im = cv2.imread(f'{src}/{i:02d}.png').astype(np.float32)
    h, w = im.shape[:2]; k = max(8, h // 40)
    b = h // 7
    band = np.concatenate([im[:b].reshape(-1,3), im[-b:].reshape(-1,3), im[b:-b,:b].reshape(-1,3), im[b:-b,-b:].reshape(-1,3)])
    good = band[(band.mean(1) > 200) & (band.max(1) - band.min(1) < 40)]
    scale = target / np.median(good, 0) if len(good) > 2000 else np.ones(3, np.float32)
    good = [1] * 4
    im = np.clip(im * scale, 0, 255).astype(np.uint8)
    cv2.imwrite(f'{dst}/p{i:02d}.webp', cv2.resize(im, (640, 640), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 80])
    cv2.imwrite(f'{dst}/t{i:02d}.webp', cv2.resize(im, (220, 220), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 78])
    tot += os.path.getsize(f'{dst}/p{i:02d}.webp')
    if len(good) < 4: print(i, 'paper corners', len(good))
print('paintings', tot // 1024, 'KB')
