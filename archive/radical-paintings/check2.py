# check.py <rawdir> <outpng> n1 n2 ...  : composite overlay on painting, side by side with plain painting
import sys, cv2, numpy as np
raw, out, ids = sys.argv[1], sys.argv[2], sys.argv[3:]
tiles=[]
for n in ids:
    im = cv2.imread(f"{raw}/{int(n):02d}.png"); im = cv2.resize(im,(400,400),interpolation=cv2.INTER_AREA)
    ov = cv2.imread(f"/home/claude/site/img/o{int(n):02d}.webp", cv2.IMREAD_UNCHANGED); ov = cv2.resize(ov,(400,400),interpolation=cv2.INTER_AREA)
    a = np.clip(ov[...,3:4].astype(np.float32)/255*1.9,0,1)
    comp = (ov[...,:3]*a + im*(1-a)).astype(np.uint8)
    tiles.append(np.hstack([im, comp]))
rows=[np.hstack(tiles[i:i+2]) if i+1<len(tiles) else np.hstack([tiles[i], np.full_like(tiles[i],255)]) for i in range(0,len(tiles),2)]
cv2.imwrite(out, np.vstack(rows))
