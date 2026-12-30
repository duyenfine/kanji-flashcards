import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import json,re,unicodedata
# parts of each kanji in reading order; a part in ( ) is not a radical and starts no group
P=dict(x.split(':') for x in '''日:日|一:一|国:囗 玉|人:人|年:干|大:大|十:十|二:二|本:木 一|中:口 丨|長:長|出:山 凵|三:一|時:日 土 寸|行:行 彳|見:見 目 儿|月:月|分:八 刀|後:彳 幺 夂|前:月 刀|生:生|五:二|間:門 日|上:卜 一|東:木 日|四:囗 儿|今:人|金:金|九:乙|入:入|学:冖 子|高:高 亠 口 冂|円:冂|子:子|外:夕 卜|八:八|六:亠 八|下:一 卜|来:木|気:气|小:小|七:一|山:山|話:言 舌|女:女|北:匕|午:十|百:一 白|書:聿 日|先:儿|名:夕 口|川:川|千:十|水:水|半:十|男:田 力|西:西|電:雨 (申)|校:木 亠 父|語:言 (五) 口|土:土|木:木|聞:門 耳|食:食|車:車|何:人 口 (丁)|南:十 冂|万:一|毎:母|白:白|天:一 大|母:母|火:火|右:口|読:言 士 冖 儿|友:又|左:工|休:人 木|父:父|雨:雨'''.split('|'))
SHOW={('何','人'):'亻',('休','人'):'亻',('前','刀'):'刂'}  # the shape the radical takes in that kanji
# meanings of radicals without a card in the app, and of the parts that are not radicals
M={'丨':'line','凵':'open box','乙':'hook','气':'steam','匕':'spoon','入':'enter','長':'long','生':'life','高':'tall','西':'west','二':'two','冂':'open frame','卜':'divining','父':'father','母':'mother','舌':'tongue','聿':'brush','幺':'thread','夂':'slow feet','申':'lightning','五':'five','丁':'nail'}
N=dict(x.split('=') for x in '''一=Often just a line. In 上 and 下 it’s the level that things are above or below.
口=A mouth in 名 and 右. In 中 and 高 it’s only a box shape.
木=Trees and wood. 本 marks the root, and 休 is a person resting by a tree.
日=The sun, and time. In 書 the bottom part is really 曰 (say), which looks almost the same.
十=The number ten. In the other kanji here it’s mostly a cross shape.
人=People. On the left side it’s squeezed into 亻.
儿=Legs under something. 見 is an eye on legs, and 先 is a foot out in front.
亠=A lid on top. Mostly a shape, not a clue to the meaning.
冂=A frame, open at the bottom. Mostly a shape.
言=Words. A strong clue: these kanji are about speaking, language or reading.
八=It meant “divide” before it meant eight. 分 cuts something in two.
卜=A crack used in fortune-telling. In 上 and 下 it’s only a shape.
二=Two lines. In 五 they’re the top and the bottom.
囗=A border that wraps all the way round. The smaller 口 is a mouth.
彳=Going. 行 is the whole crossroads, and 彳 is its left half.
土=Earth. In 時 it’s part of 寺 (temple), which gives the sound.
月=The moon. In 前 it only looks like one: that part began as a boat.
刀=A blade. On the right side it turns into 刂, as in 前.
門=A gate. The sun shines through it in 間, and an ear listens at it in 聞.
子=A child. In 学 the child is learning under a roof.
冖=A cover over something. Mostly a shape.
夕=Evening. 名 is calling out your name in the dark.
大=A person with arms spread wide. 天 adds the sky above the head.
白=White. In 百 it also gives the sound.
雨=Rain and weather. 電 began as lightning.
母=A mother. Dictionaries write this radical as 毋.
父=Father. In 校 it’s part of 交 (cross), which gives the sound.
山=A mountain. 出 looks like two of them stacked, but it began as a foot stepping out.'''.split('\n'))
def build(html):
    i=html.index("const KD=")+9; KD=json.JSONDecoder().raw_decode(html[i:])[0]; ID={d[0]:n for n,d in enumerate(KD)}
    rows=re.findall(r"\n\['(.)','([^']*)','[^']*','[^']*','([^']*)',\d+,",html[html.index("const D=["):html.index('const RK=')]); assert len(rows)==101
    RI={g:n for n,(g,_,_) in enumerate(rows)}; mean=lambda g: re.split(r',| ·',rows[RI[g]][2])[0].lower() if g in RI else M[g]
    assert set(P)==set(ID) and len(P)==80
    main=json.load(open(ROOT + 'src/byrad/main.json')); KX=[unicodedata.normalize('NFKC',chr(0x2F00+n)) for n in range(214)]
    G={}; K={}
    for k,v in P.items():
        ps=v.split(); mr=KX[main[k]-1]; mr={'曰':'日','毋':'母','川':'川','巛':'川','襾':'西'}.get(mr,mr)
        assert mr in ps,(k,mr,ps)
        K[ID[k]]=[[SHOW.get((k,p.strip('()')),p.strip('()')),mean(p.strip('()')),int(p==mr)] for p in ps if p!=k]+([] if k not in ps else [])
        for p in ps:
            if p[0]!='(' : G.setdefault(p,[]).append(ID[k])
    big=[];once=[];alone=[]
    for r,ks in G.items():
        ks=sorted(ks,key=lambda n:(KD[n][0]!=r,n)); v=rows[RI[r]][1] if r in RI else ''
        shown={SHOW.get((KD[n][0],r)) for n in ks}-{None}
        o=[r,''.join(sorted(shown)),mean(r),RI.get(r,-1),N.get(r,''),ks]
        if len(ks)>1: assert r in N,r; big.append(o)
        elif KD[ks[0]][0]==r: alone.append(ks[0])
        else: once.append([r,mean(r),RI.get(r,-1),ks[0]])
    assert set(N)=={o[0] for o in big},set(N)^{o[0] for o in big}
    big.sort(key=lambda o:(-len(o[5]),min(o[5]))); once.sort(key=lambda o:o[3]); alone.sort()
    assert set(sum((o[5] for o in big),[]))|{o[3] for o in once}|set(alone)==set(range(80))
    return big,once,alone,K,KD
if __name__=='__main__':
    b,o,a,K,KD=build(open(ROOT + 'app/index.html',encoding='utf-8').read())
    for x in b: print(x[0],x[1],x[2],x[3],''.join(KD[n][0] for n in x[5]),'|',x[4])
    print('once',' '.join(x[0]+'('+x[1]+')'+KD[x[3]][0] for x in o)); print('alone',''.join(KD[n][0] for n in a)); print(len(b),len(o),len(a),'radicals',len(b)+len(o)+len(a))
    for n in K: print(KD[n][0],' + '.join(('*' if m else '')+g+' '+t for g,t,m in K[n]) or '-',end='; ')
