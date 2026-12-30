import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import re,json,sqlite3,urllib.request,os,sys
s=open(ROOT + 'app/index.html',encoding='utf-8').read()
i=s.index("const KD=")+9; KD=json.JSONDecoder().raw_decode(s[i:])[0]
c=sqlite3.connect('/tmp/jd2/jamdict_data-1.5/jamdict_data/jamdict.db')
out={}
for d in KD:
    k=d[0]; f=f'kvg/{ord(k):05x}.svg'
    if not os.path.exists(f):
        r=os.system(f'curl -sS -m 30 -o {f} https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/{ord(k):05x}.svg')
    t=open(f,encoding='utf-8').read()
    els=[]
    for m in re.finditer(r'<g id="kvg:[^"]*"([^>]*)>',t):
        a=dict(re.findall(r'kvg:(\w+)="([^"]*)"',m[1]))
        if 'element' in a: els.append(a['element']+(('='+a['original']) if 'original' in a else '')+(('*'+a['radical'][0]) if 'radical' in a else ''))
    cid=c.execute("select ID from character where literal=?",(k,)).fetchone()[0]
    rad=c.execute("select value from radical where cid=? and rad_type='classical'",(cid,)).fetchone()[0]
    n=int(rad); out[k]=n
    print(k,n,chr(0x2F00+n-1),'|',' '.join(els[1:]),'| card:',d[4])
json.dump(out,open('main.json','w'))
