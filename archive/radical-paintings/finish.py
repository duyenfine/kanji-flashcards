import sys, os, cv2, numpy as np
src, dst = sys.argv[1], sys.argv[2]
target = np.array([0xe4, 0xee, 0xf3], np.float32)  # BGR of #f3eee4
tot = 0
for i in range(46):
    im = cv2.imread(f'{src}/{i:02d}.png').astype(np.float32)
    h, w = im.shape[:2]; k = max(8, h // 64)
    corners = np.concatenate([im[:k, :k].reshape(-1, 3), im[:k, -k:].reshape(-1, 3), im[-k:, :k].reshape(-1, 3), im[-k:, -k:].reshape(-1, 3)])
    paper = np.median(corners, 0)
    im = np.clip(im * (target / paper), 0, 255).astype(np.uint8)
    p = cv2.resize(im, (640, 640), interpolation=cv2.INTER_AREA)
    t = cv2.resize(im, (220, 220), interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'{dst}/p{i:02d}.webp', p, [cv2.IMWRITE_WEBP_QUALITY, 80])
    cv2.imwrite(f'{dst}/t{i:02d}.webp', t, [cv2.IMWRITE_WEBP_QUALITY, 78])
    tot += os.path.getsize(f'{dst}/p{i:02d}.webp')
print('paintings', tot // 1024, 'KB')
