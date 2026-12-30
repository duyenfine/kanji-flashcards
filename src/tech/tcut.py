import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import os,sys
import numpy as np, cv2
from PIL import Image
sys.path.insert(0,ROOT + 'src/tech')
from tparse import load
W=load(); os.chdir(ROOT + 'src/tech'); os.makedirs('cut',exist_ok=True)
src=open(ROOT + 'src/words/cut.py',encoding='utf-8').read()
a=src.index('PAPER='); b=src.index('for k,ids,_,_ in SH')
exec(src[a:b].replace("originals/words/s{f}.webp","originals/tech/{f}.webp"))
for k in range(11): cut(f's{k:02d}',3,[f'{i:03d}' for i in range(k*9,k*9+9)])
ix={w['w']:f'{i:03d}' for i,w in enumerate(W)}
cut('f0',2,[ix[x] for x in('オフ','キャンセル','再起動','エラー')]); cut('f1',2,[ix['投稿'],None,ix['ログイン'],ix['ファイル']])
s=Image.new('RGB',(11*180,9*180),(243,238,229))
for i in range(99): s.paste(Image.open(f'cut/{i:03d}.png').resize((178,178),Image.LANCZOS),((i%11)*180,(i//11)*180))
s.save('tcuts.jpg',quality=88)
