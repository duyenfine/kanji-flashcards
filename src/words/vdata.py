import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import json,re,sys,random
sys.path.insert(0,ROOT + 'src'); sys.path.insert(0,ROOT + 'src/words')
import furi
from furi import align,k2h,KAN
from parse import load,THEMES
check=furi.check
W=load(); random.seed(5)
for i,w in enumerate(W): w['src']=i
met=set(json.load(open(ROOT + 'src/kwords.json')))|{'友達'}
order=[w for t in THEMES for w in sorted([x for x in W if x['t']==t],key=lambda x:x['w'] in met)]
# ---------- verb and adjective forms ----------
G5={'う':('い','って','った','わ'),'つ':('ち','って','った','た'),'る':('り','って','った','ら'),'む':('み','んで','んだ','ま'),'ぶ':('び','んで','んだ','ば'),'ぬ':('に','んで','んだ','な'),'く':('き','いて','いた','か'),'ぐ':('ぎ','いで','いだ','が'),'す':('し','して','した','さ')}
def stems(m,pos):
    """marked dictionary form -> (masu stem, te, ta, nai stem)"""
    if pos=='vk': return ('{来|き}','{来|き}て','{来|き}た','{来|こ}')
    if pos in('vs','vsi'): b=m[:-2]; return (b+'し',b+'して',b+'した',b+'し')
    b,e=m[:-1],m[-1]
    if pos=='v1': return (b,b+'て',b+'た',b)
    i,te,ta,a=G5[e]
    if pos=='v5k': te,ta='って','った'
    return (b+i,b+te,b+ta,b+a)
def forms(m,pos):
    if pos in('i','ii'):
        b=m[:-1]; bn='よ' if pos=='ii' else b
        return dict(dict=m,neg=bn+'くない',past=bn+'かった',te=bn+'くて')
    s,te,ta,a=stems(m,pos)
    nai='ない' if pos=='v5r' else a+'ない'
    f=dict(dict=m,masu=s+'ます',masen=s+'ません',mashita=s+'ました',masendeshita=s+'ませんでした',mashou=s+'ましょう',tai=s+'たい',takunai=s+'たくない',te=te,ta=ta,nai=nai,naide=nai+'で')
    return f
VERB={'v1','v5','v5k','v5r','vs','vsi','vk'}; ADJ={'i','ii'}
for w in order:
    w['mk']=align(w['w'],w['y']) if KAN.search(w['w']) else w['w']
    if w['pos'] in VERB|ADJ: w['fm']=forms(w['mk'],w['pos'])
plain=lambda m: re.sub(r'\{([^|}]+)\|[^}]+\}',r'\1',m)
kana=lambda m: re.sub(r'\{[^|}]+\|([^}]+)\}',r'\1',m)
# words too close in meaning to stand beside each other as wrong answers
SYN=[set(x.split()) for x in ['少し ちょっと','寒い 冷たい 涼しい','暑い 暖かい','言う 話す 教える','いつも 毎日','よく 時々 いつも','お母さん 両親 女の人','お父さん 両親 男の人','子ども 男の子 女の子','弟 男の子','妹 女の子','お兄さん 男の人 弟','お姉さん 女の人 妹','先生 医者','料理 ご飯','店 スーパー デパート','スーパー デパート 店','レストラン 喫茶店','習う 覚える 勉強する 教える','知る 分かる 覚える','きれい かわいい','家 部屋 建物','服 シャツ','電車 地下鉄','車 タクシー','昼 昼ご飯','今晩 夜 夕方 晩ご飯','今朝 朝','朝 朝ご飯','いい 大丈夫 元気 上手','私 あなた','学校 教室 授業 図書館','本 辞書','ペン 鉛筆','仕事 会社','いる ある','行く 帰る 出る 来る','帰る 行く','出る 行く 帰る','入る 来る 行く','道 橋 まっすぐ','隣 近く','近く 隣','町 国','大きい 高い 長い','小さい 短い 安い','悪い いい','痛い 悪い','楽しい 面白い いい おいしい','おいしい いい 甘い','聞く 言う 話す','見る 読む','お願いします すみません ありがとうございます','はい いいえ','たくさん 全部 とても 少し','もう まだ','テスト 宿題 授業','質問 テスト 言葉','言葉 漢字 日本語 英語','手紙 紙','動物 犬 猫 鳥','犬 猫','木 花','山 川 海','雪 雨 曇り 晴れ','天気 晴れ 曇り','今 今日 今朝','病気 薬 おなか 頭','起きる 寝る','つける 消す 開ける 閉める','始まる 終わる','乗る 降りる','立つ 座る','貸す 借りる あげる もらう','買う 売る','掃除する 洗濯する 洗う','あさって 明日 来週','働く する 勉強する','こんにちは こんばんは おはようございます','コーヒー お茶 牛乳 水','肉 魚','朝ご飯 昼ご飯 晩ご飯 ご飯 お弁当','お菓子 果物','りんご 果物','皿 はし','写真 テレビ 電話','暇 元気 大丈夫 忙しい','好き 上手 嫌い','難しい 忙しい','切る 作る','旅行 夏休み','電気 テレビ','入口 出口','毎日 今日','前 後ろ 中 隣','右 左','でも もう','靴 帽子 服']]
syn=lambda a,b: any(a in s and b in s for s in SYN)
def cls(w): return 'v' if w['pos'] in VERB else 'i' if w['pos'] in ADJ else w['pos']
by={}
for w in order: by.setdefault(cls(w),[]).append(w)
by['na']+= []          # all な-adjectives together
issues=[]
def pickd(w,mark,plaint):
    """three wrong answers in the same form as the right one"""
    c=cls(w); key=None
    if 'fm' in w:
        key=next((k for k,v in w['fm'].items() if plain(v)==plaint),None)
        if key is None: issues.append(('form?',w['w'],plaint)); return []
    pool=[x for x in by[c] if x is not w and not syn(x['w'],w['w'])]
    if c in('exp',): pool=[x for x in by['exp'] if x is not w and not syn(x['w'],w['w'])]
    if c=='conj': pool=[x for x in by['adv'] if x['w'] in('もう','よく','いつも','まだ')]
    if c=='adv': pool=[x for x in pool if x['w'] not in('まっすぐ',)] if w['w']!='まっすぐ' else pool
    same=[x for x in pool if x['t']==w['t']]; rest=[x for x in pool if x['t']!=w['t']]
    random.shuffle(same); random.shuffle(rest); out=[];seen={plaint}
    for x in same+rest:
        t=x['fm'][key] if key else x['mk']
        if plain(t) in seen or (key=='nai' and x['pos']=='v5r'): continue
        seen.add(plain(t)); out.append(t)
        if len(out)==4: break
    return out
POSN={'n':'noun','v1':'る-verb','v5':'う-verb','v5k':'う-verb','v5r':'う-verb','vs':'する-verb','vsi':'irregular verb','vk':'irregular verb','i':'い-adjective','ii':'い-adjective','na':'な-adjective','adv':'adverb','exp':'phrase','conj':'linking word'}
def wrongs(w,k):
    m,pos=w['mk'],w['pos']; right=w['fm'][k]; o=[]
    if pos in ADJ:
        b=m[:-1] if pos=='i' else 'い'
        o={'neg':[b+'いくない',b+'いじゃない',b+'くじゃない'],'past':[b+'いかった',b+'いでした',b+'くかった']}[k]
        if pos=='ii': o={'neg':['いくない','いいくない','よいない'],'past':['いかった','いいかった','よいかった']}[k]
        return o
    if pos in('vs','vsi'):
        b=m[:-2]; return {'masu':[b+'するます',b+'すます',b+'しります'],'te':[b+'すて',b+'するて',b+'しって']}[k]
    if pos=='vk': return {'masu':['{来|く}ます','{来|こ}ます','{来|く}ります'],'te':['{来|く}て','{来|こ}て','{来|き}って']}[k]
    b,e=m[:-1],m[-1]
    if pos=='v1':
        o={'masu':[b+'ります',b+'るます',b+'います'],'te':[b+'って',b+'りて',b+'んで']}[k]
    else:
        i,te,ta,a=G5[e]
        if k=='masu': o=[b+a+'ます',b+e+'ます',b+{'い':'え','ち':'て','り':'れ','み':'め','び':'べ','に':'ね','き':'け','ぎ':'げ','し':'せ'}[i]+'ます']
        else:
            al=[b+x for x in('って','んで','いて','いで','して') if b+x!=right and x!=i+'て']; o=[b+i+'て']+[x for x in al]
            o=o[:1]+random.sample(o[1:],2)
            if pos=='v5k': o=[b+'いて',b+'きて',b+'んで']
            if e=='す': o=[b+'って',b+'いて',b+'すて']
    return [x for x in o if x!=right][:3]
short=lambda m: re.sub(r'^to ','',re.sub(r'\s*\(.*?\)','',m)).split(',')[0]
def fixro(r,word=0):
    for a,b in (('okā-san','okāsan'),('otō-san','otōsan'),('onii-san','oniisan'),('onee-san','oneesan'),('mina-san','minasan'),('otokonohito','otoko no hito'),('onnanohito','onna no hito'),('otokonoko','otoko no ko'),('onnanoko','onna no ko'),('sōjisuru','sōji suru'),('sentakusuru','sentaku suru'),('benkyōsuru','benkyō suru'),('onegaishimasu','onegai shimasu'),('ohayōgozaimasu','ohayō gozaimasu'),('arigatōgozaimasu','arigatō gozaimasu'),('konnichiha','konnichiwa'),('konbanha','konbanwa'),('itsu mo','itsumo'),('de mo, ','demo, '),('isshoni','issho ni')):
        r=r.replace(a,b).replace(a[0].upper()+a[1:],b[0].upper()+b[1:])
    return r
OUT=[];KS=set()
from kdchars import KD80
for w in order:
    ex=[]
    for a,e in w['s']:
        f=furi.furi(a); t=re.search(r'\[(.*?)\]',f)[1]
        if plain(t)==w['w']: f=f.replace('['+t+']','['+w['mk']+']'); t=w['mk']
        # the marked part must belong to this word
        rd=k2h(kana(t)); ok=rd==k2h(w['y']) or ('fm' in w and any(k2h(kana(v))==rd and plain(v)==plain(t) for v in w['fm'].values()))
        if not ok: issues.append(('reading',w['w'],f))
        d=pickd(w,t,plain(t))
        if len(d)<3: issues.append(('few',w['w'],f,d))
        ex.append([f,e,d[:4],fixro(check.romaji(f)[0])])
    o=dict(g=w['w'],k=w['y'],mk=w['mk'],ro=fixro(check.rom(w['y']),1),m=w['m'],p=POSN[w['pos']],L=w['t'],ex=ex,src=w['src'],met=int(w['w'] in met))
    if w['n']: o['n']=w['n']
    if w['pos'] in VERB:
        o['fm']=[['ます form',w['fm']['masu']],['て form',w['fm']['te']]]
        mm=short(w['m']); o['cj']=[[w['mk'],'polite: '+mm,w['fm']['masu'],wrongs(w,'masu')],[w['mk'],'て form: '+mm,w['fm']['te'],wrongs(w,'te')]]
    if w['pos'] in ADJ:
        o['fm']=[['not '+short(w['m']),w['fm']['neg']],['was '+short(w['m']),w['fm']['past']]]
        o['cj']=[[w['mk'],'not '+short(w['m']),w['fm']['neg'],wrongs(w,'neg')],[w['mk'],'was '+short(w['m']),w['fm']['past'],wrongs(w,'past')]]
    if w['pos']=='na': o['fm']=[['before a noun',w['mk']+'な'],['not '+short(w['m']),w['mk']+'じゃない']]
    if 'cj' in o:
        for c in o['cj']:
            if len(set(plain(x)+kana(x) for x in c[3]+[c[2]]))!=4: issues.append(('conj',w['w'],c))
    o['kj']=[c for c in dict.fromkeys(w['w']) if c in KD80]
    OUT.append(o)
if __name__=='__main__':
    for i in issues: print(i)
    print(len(OUT),sum(o['met'] for o in OUT),'already met'); 
    for o in OUT:
        if 'cj' in o: print(o['g'],' | '.join(plain(c[2])+' × '+' '.join(plain(x) if '来' not in x else x for x in c[3]) for c in o['cj']))
    json.dump(OUT,open('voc.json','w'),ensure_ascii=False)
