import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
THEMES=['dev','app','nav','edt','msg','set','net']
def load():
    W=[];t=None
    for l in open(ROOT + 'src/tech/t1.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='#': t=l[2:]; continue
        if l[1:3]==': ':
            k=l[0];v=l[3:]
            if k=='s': a,b=v.split('= ',1); W[-1]['s'].append((a.strip(),b.strip()))
            else: assert k in 'nqpu' and k not in W[-1],l; W[-1][k]=v
        else:
            w,y,m,p=l.split('|'); W.append(dict(w=w,y=y,m=m,pos=p,t=t,s=[]))
    assert len(W)==99 and all(len(x['s'])==2 and x['p'] and x['q'] for x in W)
    return W
