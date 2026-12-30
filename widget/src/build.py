# Packs words.txt into widget.src.js and writes ../widget.js (the size limit is 64 KB).
import os
from collections import Counter
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
d=open(HERE+'words.txt',encoding='utf-8').read().replace('\n','~'); orig=d
s=open(HERE+'widget.src.js',encoding='utf-8').read(); assert s.count('@DATA@')==1 and s.count('@KEY@')==1
codes=[c for c in '!#%&*+/:;<>@QX[]_' if c not in d]+[chr(x) for x in list(range(0x410,0x450))]
bl=lambda t:len(t.encode()); target=64300-(bl(s)-len('@DATA@@KEY@'))
key=[]
for c in codes:
    cnt=Counter()
    for n in range(2,19):
        seen={}
        for i in range(len(d)-n+1):
            t=d[i:i+n]
            if '~' in t: continue
            if i>=seen.get(t,-1): cnt[t]+=1; seen[t]=i+n
    best=max(cnt.items(),key=lambda q:(bl(q[0])-bl(c))*q[1]-bl(q[0])-bl(c)-1)
    d=d.replace(best[0],c); key.append(c+best[0])
    if bl(d)+bl('~'.join(key))<=target: break
x=d
for k in reversed(key): x=x.replace(k[0],k[1:])
assert x==orig
out=s.replace('@DATA@',d).replace('@KEY@','~'.join(key))
open(HERE+'../widget.js','w',encoding='utf-8').write(out); print(len(key),'pieces',bl(out),'bytes',[k[1:] for k in key[:12]])
