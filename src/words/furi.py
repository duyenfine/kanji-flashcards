import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import re,sys,json
sys.path.insert(0,ROOT + 'src'); sys.path.insert(0,ROOT + 'src/words')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import check
from check import T,KAN,k2h
from parse import load
OVER={'四人':'{四人|よにん}','二人':'{二人|ふたり}','三人':'{三人|さんにん}','七歳':'{七歳|ななさい}','何歳':'{何歳|なんさい}','三冊':'{三冊|さんさつ}','二つ':'{二|ふた}つ','三つ':'{三|みっ}つ','四つ':'{四|よっ}つ','五枚':'{五枚|ごまい}','二枚':'{二枚|にまい}','三枚':'{三枚|さんまい}','五本':'{五本|ごほん}','十個':'{十個|じゅっこ}','二匹':'{二匹|にひき}','三階':'{三階|さんがい}','二階':'{二階|にかい}','一時間':'{一時間|いちじかん}','一週間':'{一週間|いっしゅうかん}','何時':'{何時|なんじ}','十二時':'{十二時|じゅうにじ}','六時':'{六時|ろくじ}','九時':'{九時|くじ}','三時':'{三時|さんじ}','十時':'{十時|じゅうじ}','八時半':'{八時半|はちじはん}','八時':'{八時|はちじ}','五時':'{五時|ごじ}','七時':'{七時|しちじ}','十一時':'{十一時|じゅういちじ}',
'何を':'{何|なに}を','何が':'{何|なに}が','何も':'{何|なに}も','何で':'{何|なん}で','何と':'{何|なん}と','何は':'{何|なに}は','私':'{私|わたし}','昨日':'{昨日|きのう}','明日':'{明日|あした}','今日':'{今日|きょう}','今朝':'{今朝|けさ}','家':'{家|いえ}','一番':'{一番|いちばん}','日本':'{日本|にほん}','日本人':'{日本人|にほんじん}','日本語':'{日本語|にほんご}','一緒に':'{一緒|いっしょ}に','女の人':'{女|おんな}の{人|ひと}','男の人':'{男|おとこ}の{人|ひと}','人が':'{人|ひと}が','人は':'{人|ひと}は','人を':'{人|ひと}を','もう一度':'もう{一度|いちど}','時々':'{時々|ときどき}','一時間':'{一時間|いちじかん}','電話番号':'{電話番号|でんわばんごう}','大学生':'{大学生|だいがくせい}','北海道':'{北海道|ほっかいどう}','田中':'{田中|たなか}','山田':'{山田|やまだ}','晴れの日':'{晴|は}れの{日|ひ}','体に':'{体|からだ}に','外は':'{外|そと}は','上に':'{上|うえ}に','下に':'{下|した}に','下で':'{下|した}で','後で':'{後|あと}で','の前に':'の{前|まえ}に','前に':'{前|まえ}に','長いです':'{長|なが}いです','土曜日':'{土曜日|どようび}','水曜日':'{水曜日|すいようび}','月曜日':'{月曜日|げつようび}','日曜日':'{日曜日|にちようび}','小学生':'{小学生|しょうがくせい}','歯医者':'{歯医者|はいしゃ}','降りて':'{降|お}りて','駅で降ります':'{駅|えき}で{降|お}ります','丸い':'{丸|まる}い','一度':'{一度|いちど}','辛い':'{辛|から}い','入れて':'{入|い}れて','入れます':'{入|い}れます','開けて':'{開|あ}けて','開けます':'{開|あ}けます','入って':'{入|はい}って','入ります':'{入|はい}ります','入りましょう':'{入|はい}りましょう','中に':'{中|なか}に','中で':'{中|なか}で','中は':'{中|なか}は','海で':'{海|うみ}で','風が':'{風|かぜ}が','木の下':'{木|き}の{下|した}','着物':'{着物|きもの}','冷たい':'{冷|つめ}たい','紙が':'{紙|かみ}が','紙を':'{紙|かみ}を','夏休み':'{夏休|なつやす}み','歌を':'{歌|うた}を','歌が':'{歌|うた}が','母の':'{母|はは}の','母に':'{母|はは}に','母は':'{母|はは}は','母が':'{母|はは}が','母から':'{母|はは}から','父の':'{父|ちち}の','父は':'{父|ちち}は','父に':'{父|ちち}に','父が':'{父|ちち}が','兄は':'{兄|あに}は','兄に':'{兄|あに}に','兄が':'{兄|あに}が','姉は':'{姉|あね}は','祖母':'{祖母|そぼ}','祖父':'{祖父|そふ}','歳':'{歳|さい}','背が':'{背|せ}が','髪が':'{髪|かみ}が','体':'{体|からだ}','次の':'{次|つぎ}の','物':'{物|もの}','昼まで':'{昼|ひる}まで','昼は':'{昼|ひる}は','夜が':'{夜|よる}が','夜、':'{夜|よる}、','朝が':'{朝|あさ}が','朝、':'{朝|あさ}、','朝は':'{朝|あさ}は','一日':'{一日|いちにち}','皿を':'{皿|さら}を','小さく':'{小|ちい}さく','行きたい':'{行|い}きたい','行って':'{行|い}って','行きます':'{行|い}きます','行きました':'{行|い}きました','象は':'{象|ぞう}は','鼻が':'{鼻|はな}が','赤ちゃん':'{赤|あか}ちゃん','箱を':'{箱|はこ}を'}
KEYS=sorted(OVER,key=len,reverse=True)
def align(surf,read):
    """split okurigana: 食べる/たべる -> {食|た}べる"""
    read=k2h(read)
    parts=re.findall(r'[\u4e00-\u9fff々]+|[^\u4e00-\u9fff々]+',surf)
    rx=''.join('(.+?)' if KAN.match(p) else re.escape(k2h(p)) for p in parts)
    m=re.fullmatch(rx,read)
    assert m,(surf,read)
    g=iter(m.groups()); return ''.join('{%s|%s}'%(p,next(g)) if KAN.match(p) else p for p in parts)
seen={}
def furi(sent):
    br=[];p=''
    for c in sent:
        if c in '[]': br.append((len(p),c))
        else: p+=c
    toks=[];i=0
    for w in T(p):
        s=w.surface; toks.append((i,i+len(s),align(s,w.feature.kana or s) if KAN.search(s) else s,s)); i+=len(s)
    ov=[];i=0
    while i<len(p):
        for k in KEYS:
            if p.startswith(k,i) and KAN.search(k) and (k[0] in '一二三四五六七八九十' or k[:2] in('日本','時々') or not (KAN.match(k[0]) and i and KAN.match(p[i-1])) and not (KAN.match(k[-1]) and i+len(k)<len(p) and KAN.match(p[i+len(k)]))): ov.append((i,i+len(k),OVER[k],k)); i+=len(k); break
        else: i+=1
    ov=[o for o in ov if not any(t[0]<o[1] and o[0]<t[1] and any(KAN.match(p[y]) and not o[0]<=y<o[1] for y in range(t[0],t[1])) for t in toks)]
    # char-level: overrides win; tokens cut by an override must be fully covered or re-read
    cover=[None]*len(p)
    for o in ov:
        for x in range(o[0],o[1]): cover[x]=o
    segs=[];x=0
    while x<len(p):
        if cover[x]: o=cover[x]; segs.append((o[0],o[2])); x=o[1]; continue
        t=next(t for t in toks if t[0]<=x<t[1])
        if t[0]==x and all(cover[y] is None for y in range(t[0],t[1])): segs.append((x,t[2])); seen.setdefault(t[2],[]).append(p) if KAN.search(t[3]) else None; x=t[1]
        else:
            assert not KAN.match(p[x]),(p,t,x); segs.append((x,p[x])); x+=1
    # expand to units with plain positions
    units=[];pos=0
    for st,mk in segs:
        for m in re.finditer(r'\{([^|}]+)\|([^}]+)\}|(.)',mk):
            u=m[0]; L=len(m[1]) if m[1] else 1; units.append((pos,u,L)); pos+=L
    assert pos==len(p),(p,pos)
    s='';b=br[:]
    for st,u,L in units:
        while b and b[0][0]==st and (b[0][1]==']' or True): s+=b.pop(0)[1]
        assert not (b and st<b[0][0]<st+L),(sent,u)
        s+=u
    while b: s+=b.pop(0)[1]
    return s
if __name__=='__main__':
    W=load()
    for w in W: w['fs']=[(furi(a),e) for a,e in w['s']]
    print(' '.join(sorted(seen)))
