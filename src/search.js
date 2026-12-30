/* ---------- search: romaji, kana, kanji or English ---------- */
/* extra ways to find a grammar point: readings the pattern hides, then plain English words for it */
const GK={0:['は です wa','am is are topic particle to be'],1:['じゃありません ではありません じゃないです','not negative'],2:['か','question particle ask'],3:['の','possessive possession'],4:['も','too as well'],5:['これ それ あれ どれ この その あの どの ここ そこ あそこ どこ','this that which here there where'],6:['なに なん だれ どこ いつ','question words'],7:['ね よ','right emphasis'],8:['を o','particle direct object'],9:['に','time particle'],10:['へ に e','direction going particle'],11:['で','place by with particle'],12:['と','with and particle'],13:['や など','etc such as'],14:['から まで','until since'],15:['が あります います ある いる','have has exists'],16:['つ にん ほん まい さつ ひき いくつ ひとつ ふたつ みっつ','counters numbers how many'],17:['ます ません','polite present'],18:['ました ませんでした','past polite didn’t'],19:['ましょう ましょうか','lets suggest'],20:['ませんか','invite invitation'],21:['たい たくない','would like'],22:['がほしい ほしい','want'],23:['にいきます にいく','purpose'],24:['をください ください','give order please'],25:['て','te form then'],26:['てください','te form request'],27:['ないでください ないで','request'],28:['ています ている','ing progressive te form'],29:['てもいいです てもいい','can permission allowed'],30:['てはいけません','cannot can’t not allowed prohibited'],31:['てから','after'],32:['もう まだ','yet still'],33:['だ','plain form casual'],34:['ない','plain form negative nai form'],35:['た','plain form past ta form'],36:['なければなりません','need to must have to'],37:['たり','such as'],38:['まえに','before'],39:['たあとで あとで','after'],40:['とき','when time'],41:['ながら','while same time'],42:['がすき がきらい すき きらい','love hate'],43:['がじょうず がへた じょうず へた','skill'],44:['ができます できます できる','able ability'],45:['い くない','i adjectives i adjective not'],46:['な じゃない','na adjectives na adjective not'],47:['かった でした','past was adjectives'],48:['くて で','and joining'],49:['くなる になる なる','get turn'],50:['く に','adverb ly'],51:['より','compare comparison than better'],52:['どちらが のほうが どちら ほう','compare comparison which'],53:['でいちばん いちばん','best superlative'],54:['から','reason because'],55:['が','however contrast'],56:['あまり ぜんぜん','not really never'],57:['なにも だれも どこへも','no one anything'],58:['でしょう','maybe guess'],59:['どうして どう どんな なぜ','reason question words']};
/* other everyday ways to say a word that has its own card */
const VX={'家':'うち','お兄さん':'あに','お姉さん':'あね','お母さん':'はは','お父さん':'ちち','いい':'よい','医者':'おいしゃさん','昨日':'さくじつ','明日':'あす','早い':'はやい','ご飯':'めし'};
/* everyday English for words the cards put another way */
const ENX={'big sister':'older sister','big brother':'older brother','little sister':'younger sister','little brother':'younger brother','elder sister':'older sister','elder brother':'older brother','post box':'post office','cell phone':'telephone',mom:'mother',mum:'mother',mommy:'mother',dad:'father',daddy:'father',kid:'child',kids:'child',children:'child',beautiful:'pretty',tasty:'delicious',yummy:'delicious',fridge:'refrigerator',phone:'telephone',bike:'bicycle',plane:'airplane',film:'movie',cinema:'movie',theatre:'theater',picture:'photo',cab:'taxi',street:'road',path:'road',cop:'police',bathroom:'restroom',washroom:'restroom',grocery:'supermarket',shut:'close',tired:'rest',spectacles:'glasses',trousers:'clothes',metro:'subway',underground:'subway',bookbag:'bag',backpack:'bag',purse:'bag',lamp:'light',journey:'trip',holiday:'vacation',television:'tv',nice:'good',large:'big',hard:'difficult',hi:'hello',hey:'hello',thanks:'thank',okay:'ok',automobile:'car',beach:'ocean',drugs:'medicine',pill:'medicine',buddy:'friend',pal:'friend',physician:'doctor',chilly:'cold',start:'begin',everybody:'everyone',quick:'early',ill:'sick'};
const KRO=(()=>{const m={し:'shi',ち:'chi',つ:'tsu',ふ:'fu',じ:'ji',ぢ:'ji',づ:'zu',や:'ya',ゆ:'yu',よ:'yo',わ:'wa',を:'o',ん:'n',ゔ:'vu'};
  'あいうえお,かきくけこk,がぎぐげごg,さしすせそs,ざじずぜぞz,たちつてとt,だぢづでどd,なにぬねのn,はひふへほh,ばびぶべぼb,ぱぴぷぺぽp,まみむめもm,らりるれろr'.split(',').forEach(x=>{const c=x[5]||'';[...x.slice(0,5)].forEach((k,i)=>{if(!m[k])m[k]=c+'aiueo'[i]})});return m})();
const hira=t=>t.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96));
const norm=t=>t.normalize('NFKD').replace(/[\u0300-\u036f]/g,'').normalize('NFC').toLowerCase().replace(/’/g,"'").trim();
/* kana, romaji or a half-typed mix of the two, to plain letters */
function toRo(t){
  let o='',dbl=false;const put=x=>{o+=dbl&&/^[a-z]/.test(x)&&!/^[aiueon]/.test(x)?x[0]+x:x;dbl=false};
  for(const c of hira(norm(t))){
    if(c==='っ')dbl=true;
    else if('ゃゅょ'.includes(c)){const v={ゃ:'a',ゅ:'u',ょ:'o'}[c];o=/(sh|ch|j)i$/.test(o)?o.slice(0,-1)+v:/i$/.test(o)?o.slice(0,-1)+'y'+v:o+'y'+v}
    else if('ぁぃぅぇぉ'.includes(c)){const v='aiueo'['ぁぃぅぇぉ'.indexOf(c)];o=/[aiueo]$/.test(o)?o.slice(0,-1)+v:o+v}
    else if(KRO[c])put(KRO[c]);
    else if(/[a-z]/.test(c))put(c);
  }
  return o;
}
/* spellings that mean the same sound come out the same: ou/ō/o, si/shi, tu/tsu, nn/n' … */
const loose=t=>t.replace(/[^a-z]/g,'').replace(/sy([auo])/g,'sh$1').replace(/ty([auo])/g,'ch$1').replace(/[zjd]y([auo])/g,'j$1').replace(/si/g,'shi').replace(/ti/g,'chi').replace(/tu/g,'tsu').replace(/(^|[^csk])hu/g,'$1fu').replace(/zi|di/g,'ji').replace(/du|dzu/g,'zu').replace(/tch/g,'cch').replace(/wo/g,'o').replace(/m(?=[bmp])/g,'n').replace(/l/g,'r').replace(/nn/g,'n').replace(/ou/g,'o').replace(/([aiueo])\1+/g,'$1');
const kkey=t=>loose(toRo(t)),hkey=t=>hira(norm(t)).replace(/[^ぁ-ゖー]/g,'');
const STOP=new Set(['a','an','the','to','of','is','it','i','in','on','at','or','and','be']);
const enWords=t=>norm(t).replace(/[^a-z0-9' ]+/g,' ').split(/\s+/).filter(Boolean);
/* phone words: other names people use, and other English for them */
const TVX={スマホ:'スマートフォン',携帯電話:'ケータイ',パソコン:'コンピューター コンピュータ',バッテリー:'でんち',計算機:'でんたく',動画:'ビデオ',音楽:'ミュージック',消音:'マナーモード',ペースト:'はりつけ',印刷:'プリント',留守番電話:'るすでん',インターネット:'ネット',サイト:'ウェブサイト ホームページ',ログイン:'サインイン',アプリ:'アプリケーション',イヤホン:'ヘッドホン'};
const TEN={スマホ:'phone,iphone,android,cell phone,mobile phone,mobile',携帯電話:'phone,cellphone,cell,mobile,flip phone',パソコン:'desktop,mac',ノートパソコン:'notebook',タブレット:'ipad',画面:'display',プリンター:'print',イヤホン:'headphones,headphone,earbuds,earphone,airpods',充電器:'cable,charge',バッテリー:'batteries',電源:'power button,power off,turn off,turn on,shut down',アプリ:'application,applications',壁紙:'background',設定:'set up,setup,set,options,preferences',通知:'alert,alerts,notify',時計:'watches,time',メモ:'notes,notepad',連絡先:'contact,address book',動画:'movie,clip',音楽:'song,songs',翻訳:'translator',戻る:'back,return,go back',閉じる:'shut',次へ:'go on',続ける:'keep going,go on',完了:'finish,completed',キャンセル:'cancelled,quit',後で:'not now,remind me later',検索:'find,look up',確認:'verify,ok,make sure',許可:'permit,allow access',表示:'view,see',選択:'choose,pick',再生:'play',停止:'pause,snooze',入力:'type,fill in',編集:'crop',変更:'switch',保存:'keep,store',削除:'remove,erase,trash',ペースト:'insert',取り消す:'unsend,revoke',更新:'reload',ファイル:'document,folder,files',お気に入り:'favourite,favourites,favorite,bookmark,bookmarks',メール:'mail,emails,e-mail',メッセージ:'text,texts,sms,text message',送信:'submit',添付:'attached',絵文字:'emoticon,smiley,emojis',通話:'phone call',着信:'ringtone,ringing,missed call',留守番電話:'voice mail,answering machine',電話番号:'number,cell number',音量:'sound,loudness',明るさ:'bright',消音:'silent mode,vibrate,quiet',機内モード:'flight mode',充電:'charging',位置情報:'gps,location services',再起動:'reboot',インターネット:'online,web,net',ワイファイ:'wifi,wi fi,wireless',サイト:'webpage,web page,page,homepage',リンク:'url,address',ログイン:'login,sign in,signin',パスワード:'passcode,pin',アカウント:'profile',登録:'signup,join,subscribe',アップデート:'upgrade,software update',接続:'link up,pair',エラー:'problem,mistake',無料:'for free,no charge',入手:'install',購入:'pay,purchase,checkout',履歴:'recent,recent calls'};
/* one card's entry: glyphs, readings [kana, romaji, weight, label], meanings, other English, related words */
function entry(X,r){
  const rd=[],add=(k,ro,w,lab)=>{if(!k&&!ro)return;const p=k.replace(/[()]/g,''),y=[...new Set([kkey(p)].concat(ro?[loose(norm(ro))]:[],/\(/.test(k)?[kkey(k.split('(')[0])]:[]))].filter(Boolean);rd.push({k,ro,w,lab,y,h:hkey(p)})},rel=[],gl=[r.g];
  let ew='';
  if(X.id==='r'){
    if(r.v)gl.push(...r.v.split(/[ ,、·]+/));const ro=r.ro.split(' / ');r.k.split(' · ').forEach((k,i)=>add(k,ro[i]||'',0));
    const d=RDGR[r.id];if(d)[0,1].forEach(j=>d[j].forEach((k,i)=>add(k,d[j+3][i],1)));
    r.ex.forEach(e=>{const y=ERD[e[0]]||['',''];rel.push({g:e[0],k:y[0],ro:y[1],m:e[1],pre:'part of '})});
  }else if(X.id==='k'){
    const d=X.RDG[r.id];[0,1].forEach(j=>d[j].forEach((k,i)=>add(k,d[j+3][i],0)));
    r.ex.forEach(e=>rel.push({g:e[0],k:e[1],ro:e[2],m:e[3],pre:'in '}));
  }else if(X.id==='v'){
    add(r.k,r.ro,0);[].concat(VX[r.g]||(X.id==='t'&&TVX[r.g]?TVX[r.g].split(' '):[])).forEach(k=>add(k,'',1));
    r.fm.concat(r.ex.map(e=>['',e[0].match(/\[([^\]]*)\]/)[1]])).forEach(f=>{const p=jpPlain(f[1]),k=f[1].replace(/\{[^|}]+\|([^}]+)\}/g,'$1');if(p!==r.g&&!gl.includes(p)){gl.push(p);add(k,'',1,p)}});
  }else{
    const g=GK[r.id]||['',''];g[0].split(' ').forEach(k=>add(/[a-z]/.test(k)?'':k,/[a-z]/.test(k)?k:'',0));
    ew=g[1]+' '+r.f;
  }
  return{r,gl,rd,en:r.m.split(/[,·;/]| or /).map(x=>norm(x.replace(/\(.*?\)/g,' ').replace(/[….?…]+/g,' ')).replace(/^(to|a|an|the) /,'').replace(/\s+/g,' ').trim()).filter(Boolean),mw:enWords(r.m),ew:enWords(ew),rel,al:X.id==='t'&&TEN[r.g]?TEN[r.g].split(','):null};
}
let IDX=null;
const index=()=>IDX||(IDX=Object.fromEntries(Object.values(COLS).map(X=>[X.id,X.R.map(r=>entry(X,r))])));
function query(raw){
  const t=norm(raw),jp=/[ぁ-ゖァ-ヺ一-鿿々]/.test(t),kan=/[一-鿿々]/.test(t),q={t:t.replace(/\s+/g,jp?'':' '),jp,kan,ro:kan?'':kkey(t),h:jp&&!/[a-z]/.test(t)?hkey(t):'',en:[]};
  if(!jp){const w=enWords(t),one=w.length===1;let e=w.join(' ').replace(/^(to|a|an|the) (?=.)/,'');q.en=[e];
    if(ENX[e]&&ENX[e]!==e)q.en.push(ENX[e]);if(one&&e.length>3)for(const[x,y]of[[/ies$/,'y'],[/es$/,''],[/s$/,''],[/ing$/,''],[/ing$/,'e'],[/ed$/,''],[/ed$/,'e']])if(x.test(e)){const z=e.replace(x,y);if(z.length>2)q.en.push(z,z.replace(/(.)\1$/,'$1'))}
    q.en=[...new Set(q.en)]}
  return q;
}
const rdScore=(x,q)=>{let s=0;for(const y of x.y)s=Math.max(s,y===q.ro?90:y.startsWith(q.ro)?66-Math.min(16,(y.length-q.ro.length)*2):q.ro.length>2&&y.includes(q.ro)?30:0);return s?s+(q.h&&(x.h===q.h?6:0))-x.w*7:0};
function enScore(en,mw,q){
  let b=0;q.en.forEach((e,i)=>{if(!e)return;let s=0;const st=STOP.has(e);
    if(en.includes(e))s=94;
    else if(!st&&mw.includes(e))s=78;
    else if(e.includes(' ')&&mw.join(' ').includes(e))s=80;
    else if(e.includes(' ')&&e.split(' ').filter(w=>!STOP.has(w)).every(w=>mw.includes(w))&&e.split(' ').some(w=>!STOP.has(w)))s=70;
    else if(!st&&e.length>1&&mw.some(w=>w.startsWith(e)))s=e.length>2?62:44;
    else if(e.length>3&&mw.some(w=>w.includes(e)))s=30;
    if(s)b=Math.max(b,s-(i?6:0))});
  return b;
}
/* best way this card answers the query, and why */
function match(e,q){
  let s=0,why=null;const up=(n,w)=>{if(n>s){s=n;why=w}};
  if(q.kan){
    e.gl.forEach((g,i)=>up(g===q.t?100-(i?8:0):g.startsWith(q.t)?80-(i?8:0):g.includes(q.t)?64-(i?8:0):0,i?{g}:null));
    if([...e.r.g].length===1&&q.t.includes(e.r.g)&&q.t!==e.r.g)up(48,null);
    e.rel.forEach(x=>up(x.g===q.t?42:x.g.includes(q.t)?34:0,{rel:x}));
    return s?{s,why,r:e.r}:null;
  }
  if(q.ro)e.rd.forEach(x=>up(rdScore(x,q),{rd:x}));
  if(q.en.length)up(enScore(e.en,e.mw,q),null);
  if(e.al&&q.en.some(x=>e.al.includes(x)))up(88,null);
  if(s<40){
    if(e.ew.length&&q.en.length){const w=q.en[0];if(!STOP.has(w)&&(e.ew.includes(w)||w.length>2&&e.ew.some(x=>x.startsWith(w))||w.includes(' ')&&w.split(' ').every(z=>e.ew.includes(z)||e.mw.includes(z))))up(46,null)}
    e.rel.forEach(x=>{let n=0;const y=x.k?kkey(x.k.replace(/[()]/g,'')):'';if(q.ro&&y)n=y===q.ro?38:q.ro.length>2&&y.startsWith(q.ro)?26:0;if(q.en.length){const z=enScore(enAlt(x.m),enWords(x.m),q);n=Math.max(n,z>=78?36:z>=62?24:0)}up(n,{rel:x})});
  }
  return s?{s,why,r:e.r}:null;
}
const enAlt=m=>m.split(/[,;/]/).map(x=>norm(x).replace(/^(to|a|an|the) /,''));
const dist1=(a,b)=>{if(Math.abs(a.length-b.length)>1||a===b)return a===b;let i=0;while(i<a.length&&a[i]===b[i])i++;return a.slice(i+1)===b.slice(i+1)||a.slice(i)===b.slice(i+1)||a.slice(i+1)===b.slice(i)||a[i]===b[i+1]&&a[i+1]===b[i]&&a.slice(i+2)===b.slice(i+2)};
function find(raw){
  raw=raw.replace(/^\s*[いイ][\s-]*(?=adj)/i,'i ').replace(/^\s*[なナ][\s-]*(?=adj)/i,'na ');const q=query(raw);if(!q.t||!(q.kan||q.ro||q.en.length))return{groups:[],near:false};
  const by=(a,b)=>b.s-a.s||a.r.rk-b.r.rk||a.r.id-b.r.id,run=f=>Object.values(COLS).map(X=>({X,hits:index()[X.id].map(f).filter(Boolean).sort(by)})).filter(g=>g.hits.length);
  let g=run(e=>match(e,q)),near=false;
  /* in other sections, leave out cards that only mention it */
  g=g.map(x=>x.X===COL?x:{X:x.X,hits:x.hits.filter(h=>!(h.why&&h.why.rel))}).filter(x=>x.hits.length);
  /* loose hits only count when nothing better turned up */
  const B=Math.max(0,...g.map(x=>x.hits[0].s)),own=g.find(x=>x.X===COL),oB=own?own.hits[0].s:0;
  if(B>=60)g=g.map(x=>({X:x.X,hits:x.hits.filter(h=>h.s>=40||x.X===COL&&oB<60&&h.why&&h.why.rel)})).filter(x=>x.hits.length);
  if(!g.length&&!q.kan&&(q.ro.length>3||(q.en[0]||'').length>3)){near=true;const e0=q.en[0]||'';g=run(e=>e.rd.some(x=>x.w<1&&x.y.some(y=>y.length>3&&q.ro.length>3&&dist1(y,q.ro)))||e0.length>3&&e.mw.some(w=>w.length>3&&dist1(w,e0))?{s:20,why:null,r:e.r}:null)}
  g.sort((a,b)=>(b.X===COL)-(a.X===COL)||b.hits[0].s-a.hits[0].s);
  return{groups:g,near};
}
const TRY={r:['mizu','みず','water'],k:['taberu','たべる','eat'],v:['neko','ねこ','cat'],g:['kara','から','because']};
let cap={};
function hitRow(X,h){
  const r=h.r,w=h.why,hl=t=>'<mark>'+t+'</mark>';let a='',b=esc(r.m);
  if(X.id==='g')a=w&&w.rd&&w.rd.k&&!r.g.includes(w.rd.k)?hl(esc(w.rd.k))+' · '+esc(r.f):esc(r.f);
  else if(X.id==='v')a=(hasK(r.g)?esc(r.k)+' · ':'')+esc(r.ro)+(w&&(w.g||w.rd&&w.rd.w)?' · '+hl(esc(w.g||w.rd.lab||w.rd.k)):'');
  else{
    const own=X.id==='r'?r.k.split(' · ').map((k,i)=>[k,r.ro.split(' / ')[i]||'']):[0,1].flatMap(j=>X.RDG[r.id][j].slice(0,2).map((k,i)=>[k,X.RDG[r.id][j+3][i]]));
    const m=w&&w.rd,list=own.filter(x=>!m||x[0]!==m.k).slice(0,m?2:4);
    a=(m?[hl(esc(m.k)+' '+esc(m.ro))]:[]).concat(list.map(x=>esc(x[0]+' '+x[1]))).join(' · ');
  }
  if(w&&w.rel)a=w.rel.pre+hl(w.rel.g)+' '+esc([w.rel.k,w.rel.ro,w.rel.m].filter(Boolean).join(' · '));
  return'<button class="srw" data-col="'+X.id+'" data-id="'+r.id+'">'+img(r,1)+'<span class="sg2 mc'+([...r.g].length>1?' sgl':'')+'">'+(X.id==='g'?patH(r.g):esc(r.g)+(r.v&&X.id==='r'?'<small>'+esc(r.v)+'</small>':''))+'</span><span class="sm2">'+b+'</span><span class="sk2">'+a+'</span></button>';
}
const secName=X=>({r:'Radicals',k:'N5 Kanji',v:'N5 Words',g:'N5 Grammar'}[X.id]);
function showFind(){
  const v=$('sq').value,o=$('srr');$('sqx').hidden=!v;
  if(!v.trim()){o.innerHTML='<div class="srn"><p>Look up any '+(COL.id==='g'?'grammar point':COL.noun)+' in romaji, kana or English. Matches from your other sections show below.</p><div class="srt">'+TRY[COL.id].map(t=>'<button data-try="'+t+'" class="'+(/[a-z]/.test(t)?'':'mc')+'">'+t+'</button>').join('')+'</div></div>';return}
  const{groups:g,near}=find(v);
  if(!g.length){o.innerHTML='<div class="srn"><p>Nothing here matches “'+esc(v.trim())+'”.</p><p>The app covers '+Object.values(COLS).map(X=>X.R.length+' '+X.nouns).join(', ').replace(/, ([^,]*)$/,' and $1')+', so it may not have a card yet.</p></div>';return}
  const has=g.some(x=>x.X===COL);
  o.innerHTML=(near?'<p class="srnt">No exact match. Did you mean one of these?</p>':'')+(has||near?'':'<p class="srnt">No match in '+secName(COL)+', but it’s in your other sections.</p>')+g.map(({X,hits})=>{
    const n=cap[X.id]||(X===COL?30:5),more=hits.length-n;
    return'<h3>'+secName(X)+'<small>'+hits.length+'</small></h3><div class="srg">'+hits.slice(0,n).map(h=>hitRow(X,h)).join('')+'</div>'+(more>0?'<button class="srm" data-more="'+X.id+'">Show '+(more>30?30:more)+' more</button>':'');
  }).join('');
}
function openFind(){
  closeVm();closeCm();cap={};$('srch').classList.add('open');const i=$('sq');i.placeholder='Romaji, kana or English';showFind();$('srch').scrollTop=0;i.focus();i.select();
}
function closeFind(f){$('srch').classList.remove('open');$('sq').blur();if(f)$('srb').focus()}
/* move the focus to the card without a ring round it (the ring is for people who use Tab) */
function softFocus(){card.classList.add('qf');card.focus({preventScroll:true})}
addEventListener('keydown',()=>card.classList.remove('qf'),true);
/* go to one card and remember the one you came from */
let ret=null;
function openCard(col,id,side){
  const now=deck.length?{col:COL.id,c:deck[st.i].id,f:st.f,lo:st.lo}:null,from=ret||now;
  if(COL.id!==col)setCol(col);
  build();let i=deck.findIndex(r=>r.id===id);if(i<0){st.f='all';st.lo=false;build();i=deck.findIndex(r=>r.id===id)}
  st.i=Math.max(0,i);save();ret=from&&!(from.col===col&&from.c===id)?Object.assign(from,{tc:col,ti:id}):null;render();
  if(side==='back'){card.classList.add('on');fitBack()}
  softFocus();
}
function goBack(){
  const q=ret;ret=null;if(!q)return;if(COL.id!==q.col)setCol(q.col);
  st.f=q.f;st.lo=q.lo;build();let i=deck.findIndex(r=>r.id===q.c);if(i<0){st.f='all';st.lo=false;build();i=deck.findIndex(r=>r.id===q.c)}st.i=Math.max(0,i);save();render();softFocus();
}
function posLine(){
  const p=$('pos'),r=deck[st.i];if(ret&&!(COL.id===ret.tc&&r&&r.id===ret.ti))ret=null;
  if(!ret){p.textContent='Card '+(st.i+1)+' of '+deck.length;return}
  const o=COLS[ret.col].R[ret.c];p.innerHTML='<button class="rbk" id="rbk"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg><span>Back to <b class="mc">'+esc(o.g)+'</b></span></button>';$('rbk').onclick=goBack;
}
