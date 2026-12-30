import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import json,os,glob,shutil
from PIL import Image
from parse import load
os.chdir(ROOT + 'src/words')
W=load(); V=json.load(open('voc.json')); D=ROOT + 'app/img/'
# ---- brushstrokes, nine to a file ----
SRC=ROOT + 'strokes/overlays'
os.makedirs(SRC,exist_ok=True)
for f in glob.glob(D+'o[0-9]*.webp')+glob.glob(D+'ko[0-9]*.webp'):
    shutil.move(f,SRC+'/'+os.path.basename(f))
names=sorted(f[:-5] for f in os.listdir(SRC) if f[0]=='o')+sorted(f[:-5] for f in os.listdir(SRC) if f[0]=='k'); assert len(names)==158
om={}
for k in range(0,158,9):
    s=Image.new('RGBA',(1920,1920),(0,0,0,0)); f=f'os{k//9:02d}'
    for j,n in enumerate(names[k:k+9]): s.paste(Image.open(f'{SRC}/{n}.webp').convert('RGBA'),((j%3)*640,(j//3)*640)); om[n]=f'{f}:{j}'
    s.save(D+f+'.webp',quality=90,method=6)
# ---- word paintings, four to a file, in card order ----
ix={w['w']:i for i,w in enumerate(W)}; pm={}; order=[]
def name(w):
    p=w['p']
    if p[0]=='@': return p
    if p[0]=='=': return 's-'+p[1:]
    if p[0]=='>': return name(W[ix[p[1:]]])
    return f"{ix[w['w']]:03d}"
for o in V:
    n=name(W[o['src']]); o['im']=n
    if n[0]!='@' and n not in order: order.append(n)
for f in glob.glob(D+'vs*.webp')+glob.glob(D+'ts-v*.webp'): os.remove(f)
for k in range(0,len(order),4):
    s=Image.new('RGB',(1280,1280),(243,238,229)); f=f'vs{k//4:02d}'
    for j,n in enumerate(order[k:k+4]): s.paste(Image.open(f'cut/{n}.png'),((j%2)*640,(j//2)*640)); pm[n]=f'{f}:{j}'
    s.save(D+f+'.webp',quality=84,method=6)
th={}; half=(len(order)+1)//2
for part,ns in enumerate((order[:half],order[half:])):
    s=Image.new('RGB',(2000,200*-(-len(ns)//10)),(243,238,229))
    for j,n in enumerate(ns): s.paste(Image.open(f'cut/{n}.png').resize((200,200),Image.LANCZOS),((j%10)*200,(j//10)*200)); th[n]=[f'v{part+1}',j]
    s.save(D+f'ts-v{part+1}.webp',quality=80,method=6)
json.dump(dict(om=om,pm=pm,th=th,n=[half,len(order)-half],im=[o['im'] for o in V]),open('pack.json','w'))
print(len(order),'paintings',len(glob.glob(D+'vs*')),'files',sum(os.path.getsize(f) for f in glob.glob(D+'vs*'))/1e6,'MB; strokes',sum(os.path.getsize(f) for f in glob.glob(D+'os*'))/1e6,'MB; thumbs',sum(os.path.getsize(f) for f in glob.glob(D+'ts-v*'))/1e6,'MB; files now',sum(len(fs) for _,_,fs in os.walk(ROOT + 'app')))
# compare one brushstroke before and after packing
import numpy as np
a=np.array(Image.open(SRC+'/o05.webp').convert('RGBA')).astype(int); f,j=om['o05'].split(':'); j=int(j)
b=np.array(Image.open(D+f+'.webp').convert('RGBA').crop(((j%3)*640,(j//3)*640,(j%3)*640+640,(j//3)*640+640))).astype(int)
print('alpha diff max',abs(a[...,3]-b[...,3]).max(),'colour diff mean where visible',abs(a[...,:3]-b[...,:3])[a[...,3]>40].mean())
