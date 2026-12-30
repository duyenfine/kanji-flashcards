import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..')) + '/'
import sqlite3,json,re
c=sqlite3.connect('/home/claude/kjd/jd.db')
P=json.load(open('/tmp/kd/pairs.json'))
h=lambda s:''.join(chr(ord(x)-96) if 'ァ'<=x<='ヶ' else x for x in s)
K=re.compile(r'[\u4e00-\u9fff々]')
q=set()
for p in P['pairs']: q.add(tuple(p.split('|')))
def okuri(w,k):
    parts=re.findall(r'[\u4e00-\u9fff々]+|[^\u4e00-\u9fff々]+',w)
    m=re.fullmatch(''.join('(.+?)' if K.match(p) else re.escape(h(p)) for p in parts),h(k))
    assert m,(w,k); g=iter(m.groups()); return [(p,next(g)) for p in parts if K.match(p)]
for x in P['kw']:
    w,k=x.split('|')
    if K.search(w): q.update(okuri(w,k))
for x in P['er']:
    w,k=x.split('|'); k=re.sub(r'\(.*?\)','',k)
    q.add((w,h(k)))
multi=sorted((w,h(k)) for w,k in q if len(w)>1)
multi=sorted(set(multi))
tabs=[r[0] for r in c.execute("select name from sqlite_master where type='table'")]
def reads(k):
    out=set()
    for t,v in c.execute("select r.r_type,r.value from reading r join rm_group g on r.gid=g.id join character ch on g.cid=ch.id where ch.literal=? and r.r_type in('ja_on','ja_kun')",(k,)):
        v=h(v).replace('-',''); out.add(v.split('.')[0]); out.add(v.replace('.',''))
    return out
DK=dict(zip('かきくけこさしすせそたちつてとはひふへほ','がぎぐげござじずぜぞだぢづでどばびぶべぼ')); HP=dict(zip('はひふへほ','ぱぴぷぺぽ'))
EX={'日':['に','か'],'十':['じっ','じゅっ'],'一':['いっ'],'六':['ろっ'],'八':['はっ'],'百':['びゃく','ぴゃく'],'千':['ぜん'],'分':['ぷん','ふん'],'本':['ぽん','ぼん'],'時':['と'],'々':[]}
def var(k,first,prev=None):
    rs=set(reads(k) if k!='々' else prev)|set(EX.get(k,[])); o=set(rs)
    for r in rs:
        if r and r[-1] in 'つちくき' and len(r)>1: o.add(r[:-1]+'っ')
        if not first and r and r[0] in DK: o.add(DK[r[0]]+r[1:])
        if not first and r and r[0] in HP: o.add(HP[r[0]]+r[1:])
    for r in list(o):
        if not first and r and r[-1] in 'つちくき' and len(r)>1: o.add(r[:-1]+'っ')
    return o
def split(w,k):
    res=[]
    def go(i,rest,acc,prev):
        if i==len(w):
            if not rest: res.append(acc)
            return
        v=var(w[i],i==0,prev)
        for r in v:
            if r and rest.startswith(r): go(i+1,rest[len(r):],acc+[r],v)
    go(0,k,[],None); return [list(x) for x in {tuple(a) for a in res}]
ok={};bad=[];amb=[]
for w,k in multi:
    s=split(w,k)
    if len(s)==1: ok[w+'|'+k]=s[0]
    elif s: amb.append((w,k,s))
    else: bad.append((w,k))
print(len(multi),'ok',len(ok)); print('AMB',amb); print('NONE',bad)
print(' '.join(a.split('|')[0]+':'+'-'.join(b) for a,b in ok.items()))
json.dump(ok,open('/home/claude/kjd/ok.json','w'),ensure_ascii=False)
ok.update({'一日中|いちにちじゅう':['いち','にち','じゅう'],'切手|きって':['きっ','て'],'切符|きっぷ':['きっ','ぷ'],'物語|ものがたり':['もの','がたり'],'絵文字|えもじ':['え','も','じ'],'果物|くだもの':['くだ','もの'],'部屋|へや':['へ','や'],'奈良|なら':['な','ら']})
for k,v in ok.items(): assert ''.join(v)==k.split('|')[1] and len(v)==len(k.split('|')[0]),k
open(ROOT + 'src/split.txt','w',encoding='utf-8').write(' '.join(sorted(k.split('|')[0]+':'+'-'.join(v) for k,v in ok.items())))
