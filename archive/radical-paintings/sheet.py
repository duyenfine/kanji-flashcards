import sys, os, cv2, numpy as np
d, ids, out = sys.argv[1], sys.argv[2].split(','), sys.argv[3]
tiles = [cv2.resize(cv2.imread(f'{d}/{i}.png'), (300, 300), interpolation=cv2.INTER_AREA) for i in ids if os.path.exists(f'{d}/{i}.png')]
while len(tiles) % 4: tiles.append(np.full_like(tiles[0], 255))
cv2.imwrite(out, np.vstack([np.hstack(tiles[r:r + 4]) for r in range(0, len(tiles), 4)]))
