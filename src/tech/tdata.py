import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../..')) + '/'
import re,sys,json,random
sys.path[:0]=[ROOT + 'src',ROOT + 'src/words',ROOT + 'src/tech']
import furi
from furi import align,k2h,KAN
furi.OVER.update({'開いて':'{開|ひら}いて','開きます':'{開|ひら}きます','開きました':'{開|ひら}きました','知らない人':'{知|し}らない{人|ひと}','上の':'{上|うえ}の','下の':'{下|した}の','前の':'{前|まえ}の','右の':'{右|みぎ}の','左の':'{左|ひだり}の','上げて':'{上|あ}げて','私の':'{私|わたし}の','山田さん':'{山田|やまだ}さん','毎朝':'{毎朝|まいあさ}','留守番電話':'{留守番電話|るすばんでんわ}','携帯電話':'{携帯電話|けいたいでんわ}','映画館':'{映画館|えいがかん}','位置情報':'{位置情報|いちじょうほう}','機内':'{機内|きない}','再起動':'{再起動|さいきどう}','絵文字':'{絵文字|えもじ}','何ですか':'{何|なん}ですか','連絡先':'{連絡先|れんらくさき}','充電器':'{充電器|じゅうでんき}','計算機':'{計算機|けいさんき}','夜は':'{夜|よる}は','音が':'{音|おと}が','お店':'お{店|みせ}','店に':'{店|みせ}に','店です':'{店|みせ}です','今、':'{今|いま}、','今の':'{今|いま}の','五枚':'{五枚|ごまい}','二枚':'{二枚|にまい}','後で':'{後|あと}で','道を':'{道|みち}を'})
furi.KEYS[:]=sorted(furi.OVER,key=len,reverse=True)
import vdata
from vdata import forms,wrongs,plain,kana,VERB
from tparse import load,THEMES
from kdchars import KD80
check=vdata.check; W=load(); random.seed(7)
SYN=[set(x.split()) for x in '''スマホ 携帯電話 タブレット|パソコン ノートパソコン|パソコン キーボード マウス 画面|プリンター 印刷|イヤホン 音楽 音量 消音|カメラ 動画|充電器 充電 バッテリー 電源|電源 オン オフ 再起動|アプリ ダウンロード 入手|ホーム画面 戻る|ホーム画面 ロック画面 壁紙 画面|設定 変更 一般 言語|通知 着信 メッセージ メール|時計 アラーム|アラーム 停止 着信|カレンダー メモ|マップ 位置情報|連絡先 電話番号 携帯電話 留守番電話|動画 再生 音楽|再生 停止|翻訳 言語|開く 続ける 表示 次へ|閉じる キャンセル 完了 停止 戻る 後で|戻る キャンセル 取り消す 履歴|次へ 続ける 完了 確認 送信 登録|続ける 許可 確認 次へ|完了 保存 次へ|キャンセル 取り消す 停止 削除 後で|検索 確認 サイト マップ|確認 表示 許可|許可 オン 続ける|表示 画面 明るさ|選択 コピー ペースト|停止 消音 オフ|入力 キーボード 登録 メモ|編集 変更 更新 追加|追加 登録 招待 添付 入力|変更 更新 編集 設定 パスワード|保存 ダウンロード お気に入り ファイル|削除 取り消す キャンセル|共有 送信 転送 添付 投稿 メッセージ メール 招待|コピー ペースト 選択 共有|保存 コピー メモ 送信 印刷|お気に入り 表示|追加 検索 位置情報|設定 壁紙 明るさ ホーム画面 ロック画面|表示 パスワード|通知 停止|連絡先 アカウント|画面 スマホ タブレット 携帯電話|更新 アップデート 再起動|ファイル 添付 検索 履歴|お気に入り 保存 追加 選択|メール メッセージ 送信 返信 転送|送信 返信 転送 投稿 共有|添付 追加 送信|絵文字 メッセージ|通話 電話番号 着信 携帯電話 留守番電話 スマホ|着信 履歴|留守番電話 履歴 再生|電話番号 入力|音量 消音|明るさ 画面 オフ 電源|消音 オフ 機内モード 通知|機内モード オフ 電源|充電 接続|オン 通知 接続|インターネット ワイファイ 接続 サイト ダウンロード|サイト リンク|ログイン アカウント 登録 パスワード|入手 ダウンロード 無料 購入 アプリ|アップデート ダウンロード 入手|エラー 通知|履歴 検索 お気に入り|投稿 写真'''.split('|')]
syn=lambda a,b: any(a in s and b in s for s in SYN)
for w in W:
    w['mk']=align(w['w'],w['y']) if KAN.search(w['w']) else w['w']
    if w['pos'] in VERB: w['fm']=forms(w['mk'],w['pos'])
def cls(w): return 'v' if w['pos'] in VERB else w['pos']
by={}
for w in W: by.setdefault(cls(w),[]).append(w)
FIX={'次へ':['{戻|もど}る','{完了|かんりょう}','{保存|ほぞん}','キャンセル'],'後で':['{昨日|きのう}','{毎朝|まいあさ}','{今|いま}','{来年|らいねん}']}
issues=[]
def pickd(w,t):
    if w['w'] in FIX: return FIX[w['w']]
    key=None
    if 'fm' in w:
        key=next((k for k,v in w['fm'].items() if plain(v)==plain(t)),None); assert key,(w['w'],t)
    pool=[x for x in by[cls(w)] if x is not w and not syn(x['w'],w['w'])]
    if key and len(pool)<3: pool=[x for x in by['v'] if x is not w]
    same=[x for x in pool if x['t']==w['t']]; rest=[x for x in pool if x['t']!=w['t']]; random.shuffle(same); random.shuffle(rest)
    return [x['fm'][key] if key else x['mk'] for x in (same+rest)][:4]
POSN={'n':'noun','sn':'noun, or verb with する','v1':'る-verb','v5':'う-verb','exp':'phrase','adv':'adverb'}
RO=[('hōmugamen','hōmu gamen'),('rokkugamen','rokku gamen'),('keitaidenwa','keitai denwa'),('kinaimōdo','kinai mōdo'),('rusubandenwa','rusuban denwa'),('denwabangō','denwa bangō'),('ichijōhō','ichi jōhō'),('nōtopasokon','nōto pasokon'),('o ki ni iri','okiniiri'),('oki ni iri','okiniiri'),('rogu in','roguin'),('hikō ki','hikōki'),('saikidōshite','saikidō shite')]
def ro(r):
    r=vdata.fixro(r)
    for a,b in RO: r=r.replace(a,b).replace(a[0].upper()+a[1:],b[0].upper()+b[1:])
    return r
IC={'設定','時計','カレンダー','マップ','ファイル','メモ','計算機','翻訳','メール','メッセージ','カメラ'}
ALT={'後で':'あとで','ワイファイ':'Wi-Fi'}
def mock(w):
    if 'u' not in w: return None
    a,c=w['u'].split(' // '); k,*it=a.split('|'); hit=re.findall(r'\[([^\]]*)\]',a)
    assert hit and all(h==ALT.get(w['w'],w['w']) for h in hit),(w['w'],hit)
    assert k in('rw','ic','bt','li','al','br','tb','mn','st','sr','fd','sl','pw'),k
    if k=='ic': assert all(x.strip('[]') in IC for x in it)
    return [k,it,c]
OUT=[]
for w in W:
    ex=[]
    for a,e in w['s']:
        f=furi.furi(a); t=re.search(r'\[(.*?)\]',f)[1]
        if plain(t)==w['w']: f=f.replace('['+t+']','['+w['mk']+']'); t=w['mk']
        rd=k2h(kana(t)); ok=rd==k2h(w['y']) or ('fm' in w and any(k2h(kana(v))==rd and plain(v)==plain(t) for v in w['fm'].values()))
        if not ok: issues.append(('reading',w['w'],f))
        d=pickd(w,t); assert len(d)>=3 and len(set(map(plain,d+[t])))==len(d)+1,(w['w'],d)
        ex.append([f,e,d,ro(check.romaji(f)[0])])
    o=dict(g=w['w'],k=w['y'],mk=w['mk'],ro={'次へ':'tsugi e','後で':'ato de'}.get(w['w']) or ro(check.rom(w['y'])),m=w['m'],p=POSN[w['pos']],L=w['t'],ex=ex,n=w.get('n',''),q=w['q'],u=mock(w),fm=[],cj=[])
    if w['pos']=='sn': o['fm']=[['as a verb',w['mk']+'する'],['polite',w['mk']+'します']]
    if w['pos'] in VERB:
        o['fm']=[['ます form',w['fm']['masu']],['て form',w['fm']['te']]]; mm=vdata.short(w['m'])
        o['cj']=[[w['mk'],'polite: '+mm,w['fm']['masu'],wrongs(w,'masu')],[w['mk'],'て form: '+mm,w['fm']['te'],wrongs(w,'te')]]
        for c in o['cj']: assert len(set(plain(x)+kana(x) for x in c[3]+[c[2]]))==4,c
    o['kj']=[c for c in dict.fromkeys(w['w']) if c in KD80]
    o['x']=[y['w'] for y in W if y is not w and syn(y['w'],w['w'])]
    OUT.append(o)
if __name__=='__main__':
    for i in issues: print(i)
    json.dump(OUT,open(ROOT + 'src/tech/tech.json','w'),ensure_ascii=False)
    print(len(OUT),'max x',max((len(o['x']),o['g']) for o in OUT))
    for o in OUT:
        print(o['g'],o['mk'] if '{' in o['mk'] else '',o['ro'],'|',' '.join(e[0]+' ~ '+e[3] for e in o['ex']))
