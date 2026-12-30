import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import json,os,sys
import numpy as np, cv2
from PIL import Image
sys.path.insert(0,ROOT + 'src/words')
from parse import load
_os.chdir(ROOT + 'src/words'); W=load(); SH=json.load(open('sheets/3.json')); os.makedirs('cut',exist_ok=True)
PAPER=np.array([243,238,229],np.float32)
def cut(f,n,ids):
    im=cv2.cvtColor(cv2.imread(ROOT + f'paintings/originals/words/s{f}.webp'),cv2.COLOR_BGR2RGB); H=im.shape[0]
    sm=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)
    b=np.concatenate([sm[:14].reshape(-1,3),sm[-14:].reshape(-1,3),sm[:,:14].reshape(-1,3),sm[:,-14:].reshape(-1,3)]); paper=np.median(b,0)
    d=np.abs(cv2.GaussianBlur(sm,(0,0),1.6)-paper).max(2); m=(d>9).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    k=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    N,lab,st,ce=cv2.connectedComponentsWithStats(k)
    cells={i:[] for i in range(n*n)}; c=1024/n
    for i in range(1,N):
        if st[i,4]<60: continue
        cx,cy=st[i,0]+st[i,2]/2,st[i,1]+st[i,3]/2; g=min(range(n*n),key=lambda q:((q%n+.5)*c-cx)**2+((q//n+.5)*c-cy)**2); cells[g].append(i)
    for g,name in enumerate(ids):
        if name is None: continue
        cs=[i for i in cells[g] if st[i,4]>200] or cells[g]; big=max(st[i,4] for i in cs); cs=[i for i in cs if st[i,4]>big*.004]
        x0=min(st[i,0] for i in cs)+4;y0=min(st[i,1] for i in cs)+4;x1=max(st[i,0]+st[i,2] for i in cs)-4;y1=max(st[i,1]+st[i,3] for i in cs)-4
        flag='' if max(x1-x0,y1-y0)<c*1.08 else ' WIDE'
        side=max(x1-x0,y1-y0)/.90; cx,cy=(x0+x1)/2,(y0+y1)/2
        # keep only this picture; anything belonging to a neighbour becomes paper
        other=np.isin(lab,[i for q in cells if q!=g for i in cells[q]]).astype(np.uint8)
        sc=H/1024; M=np.array([[sc*side/640,0,(cx-side/2)*sc],[0,sc*side/640,(cy-side/2)*sc]],np.float32)
        f1=640/(side*sc); src=cv2.GaussianBlur(im,(0,0),max(.01,.45/f1)) if f1<.9 else im
        o=cv2.warpAffine(src,M,(640,640),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT,borderValue=tuple(float(v) for v in paper)).astype(np.float32)
        M2=np.array([[side/640,0,cx-side/2],[0,side/640,cy-side/2]],np.float32)
        ow=cv2.GaussianBlur(cv2.warpAffine(other*255,M2,(640,640),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP),(0,0),4).astype(np.float32)[...,None]/255
        o=o*(1-ow)+paper*ow; o=np.clip(o*(PAPER/paper),0,255)
        Image.fromarray(o.astype(np.uint8)).save(f'cut/{name}.png')
        if flag or len(cs)==0: print(f,g,name,flag)
for k,ids,_,_ in SH[:30]:
    ids=list(ids)
    if k==29: ids[7]=None          # a better "three suns" is on sheet 30
    cut(f'{k:02d}',3,ids)
cut('30',2,['s-year','s-adv','s-day',None])
ix={w['w']:i for i,w in enumerate(W)}
cut('31',2,[f"{ix[x]:03d}" for x in('曇り','右','左','知る')])
fs=sorted(os.listdir('cut')); print(len(fs))
s=Image.new('RGB',(20*110,14*110),(243,238,229))
for i,f in enumerate(fs): s.paste(Image.open('cut/'+f).resize((108,108),Image.LANCZOS),((i%20)*110,(i//20)*110))
s.save('cuts.jpg',quality=88)
