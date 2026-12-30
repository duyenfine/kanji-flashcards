import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import re
THEMES=['ppl','bod','fod','hom','plc','trv','nat','tim','sch','vb1','vb2','vb3','ad1','ad2','adv']
def load():
    W=[];t=None
    for f in ('w1.txt','w2.txt','w3.txt'):
        for l in open(ROOT + 'src/words/'+f,encoding='utf-8'):
            l=l.rstrip('\n')
            if not l: continue
            if l[0]=='#': t=l[2:]; continue
            if l[:3]=='n: ': W[-1]['n']=l[3:]
            elif l[:3]=='p: ': W[-1]['p']=l[3:]
            elif l[:3]=='s: ': a,b=l[3:].split('= ',1); W[-1]['s'].append((a.strip(),b.strip()))
            else:
                w,y,m,p=l.split('|'); W.append(dict(w=w,y=y,m=m,pos=p,t=t,s=[],n=''))
    assert len(W)==300 and all(len(x['s'])==2 for x in W)
    return W
SCENES={'day':'three red suns in a row in a pale sky above one long road, the first setting, the middle one high, the last just rising','week':'seven paper lanterns of different soft colours hanging in a row on one long string between two pines, no writing','year':'one large tree whose four quarters show spring blossom, summer green, autumn red and winter snow','adv':'an open wooden box of small everyday treasures: buttons, a shell, a bell, marbles and folded paper stars'}
