# finishk.py: raw/NN.png -> site/img/kpNN.webp (640) + ktNN.webp (220), paper white-balanced to #f3eee4
import sys, os, json, cv2, numpy as np
target = np.array([0xe4, 0xee, 0xf3], np.float32)
new = json.load(open('new.json')); tot = 0
for i in new:
    im = cv2.imread(f'raw/{i:02d}.png').astype(np.float32)
    h, w = im.shape[:2]; b = h // 7
    band = np.concatenate([im[:b].reshape(-1,3), im[-b:].reshape(-1,3), im[b:-b,:b].reshape(-1,3), im[b:-b,-b:].reshape(-1,3)])
    good = band[(band.mean(1) > 200) & (band.max(1) - band.min(1) < 40)]
    scale = target / np.median(good, 0) if len(good) > 2000 else np.ones(3, np.float32)
    if len(good) <= 2000: print(i, 'no paper corners')
    im = np.clip(im * scale, 0, 255).astype(np.uint8)
    d = '/home/claude/site/img'
    cv2.imwrite(f'{d}/kp{i:02d}.webp', cv2.resize(im, (640, 640), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 80])
    cv2.imwrite(f'{d}/kt{i:02d}.webp', cv2.resize(im, (220, 220), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 78])
    tot += os.path.getsize(f'{d}/kp{i:02d}.webp')
print('paintings', tot // 1024, 'KB')
