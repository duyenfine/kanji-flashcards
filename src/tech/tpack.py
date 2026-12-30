import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import json,os,glob,sys
from PIL import Image
D=ROOT + 'app/img/'; os.chdir(ROOT + 'src/tech')
V=json.load(open('tech.json'))
for f in glob.glob(D+'tq*.webp')+glob.glob(D+'ts-t*.webp'): os.remove(f)
pm=[]
for k in range(0,99,4):
    s=Image.new('RGB',(1280,1280),(243,238,229)); f=f'tq{k//4:02d}'
    for j,n in enumerate(range(k,min(99,k+4))): s.paste(Image.open(f'cut/{n:03d}.png'),((j%2)*640,(j//2)*640)); pm.append(f'{f}:{j}')
    s.save(D+f+'.webp',quality=84,method=6)
s=Image.new('RGB',(2000,2000),(243,238,229))
for j in range(99): s.paste(Image.open(f'cut/{j:03d}.png').resize((200,200),Image.LANCZOS),((j%10)*200,(j//10)*200))
s.save(D+'ts-t1.webp',quality=80,method=6)
json.dump(pm,open('tpack.json','w'))
fs=glob.glob(D+'tq*')+glob.glob(D+'ts-t*'); print(len(fs),'files',sum(map(os.path.getsize,fs))/1e6,'MB; files in site',sum(len(f) for _,_,f in os.walk(ROOT + 'app')))
