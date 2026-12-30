import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import hashlib,json,sys,os
from parse import load,SCENES
W=load(); N=int(sys.argv[1]) if len(sys.argv)>1 else 3
items=[(f'{i:03d}',x['p']) for i,x in enumerate(W) if x['p'][0] not in '@=>']+[('s-'+k,v) for k,v in SCENES.items()]
POS={2:['Top left','Top right','Bottom left','Bottom right'],3:[r+' '+c for r in('Top row','Middle row','Bottom row') for c in('left','centre','right')]}[N]
num={2:'FOUR',3:'NINE'}[N]
os.makedirs('sheets',exist_ok=True); out=[]
for k in range(0,len(items),N*N):
    g=items[k:k+N*N]
    p=(f"A single square sheet of plain warm cream washi paper holding {num} completely separate small paintings in an even {N} x {N} grid. Wide empty paper margins between all of them: no frames, no borders, no lines, no dividers. Every painting is centred in its own cell, about four fifths of the cell wide, and fades out softly into the plain paper on every side; nothing crosses into another cell.\n"
     "All of them share exactly the style of the reference image: refined Hokusai-inspired ukiyo-e brush painting with fine confident ink linework, soft watercolour washes in indigo, vermilion, ochre and moss green, minimalist, one clear subject, lots of calm empty space, natural anatomy, correct hands with five fingers, elegant and precise, finely finished. Period setting: Meiji to early Showa Japan. Any people are ordinary, invented people.\n"
     "Absolutely no writing anywhere: no letters, no Japanese characters, no numbers, no seals, no signatures, no captions. Signs, books, labels and screens are blank.\n"
     "Do not number or label the paintings. The scenes are:\n"+'\n'.join(f"{POS[j]}: {d}." for j,(i,d) in enumerate(g))
     +("\nLeave any remaining cells as empty paper." if len(g)<N*N else ''))
    if len(p)<2050: p+='\n'+' '.join(['Keep every subject whole and fully visible inside its own cell.']*((2050-len(p))//60+1))
    f=ROOT + f'src/words/sheets/{N}-{k//(N*N):02d}.txt'; open(f,'w',encoding='utf-8').write(p)
    out.append((k//(N*N),[i for i,_ in g],hashlib.sha256(open(f,'rb').read()).hexdigest(),len(p)))
json.dump(out,open(f'sheets/{N}.json','w'))
print(len(items),'pictures',len(out),'sheets'); 
for o in out: print(o[0],o[2],o[1][0],o[1][-1])
