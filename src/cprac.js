/* practice questions for the radical and kanji cards: the answer is never simply "the card you are on" */
const PSYN=[['person','human being'],['front, before','ahead, first','ahead','before'],['mother','(my) mother'],['father','(my) father'],['friend','friend (formal)','best friend'],['yen, circle','round'],['to hear, to ask','to be heard'],['holiday, break','to rest, take a day off','summer holiday'],['to speak','story, talk'],['she, girlfriend','girl','woman'],['soil','land'],['river','stream, brook'],['skilful','master, expert'],['high, expensive','height'],['foreigner','foreign country'],
 ['road','street'],['street','town','market'],['I','I, self'],['turn','wheel'],['room','house','hall','palace','roof','reside'],['capital','country','state'],['teach','teaching','learn','study','research'],['cut','cut off','divide'],['cold','freeze','winter'],['exceed','cross over','pass'],['interval','period','time'],['office','bureau','institution'],['ground','place','field','plain'],['think','know','remember','feeling'],['see','view'],['place','put'],['perish','death','kill'],['fee','expense'],['strong','robust','thick'],['fresh','new'],['order','next','number'],['pardon','release'],['quiet','silence'],['mixed','mix'],['certain','correct'],['martial','war','soldier'],['take','receive'],['talk','language','call','read'],['pain','illness','sad'],['sky','heaven','clear sky'],['desire','like'],['walk','go','travel','voyage','pass'],['jump','dance'],['heap up','increase'],['number','quantity'],['gather','flock','together'],['spirit','god'],['danger','misfortune','crime'],['outside','away'],['difference','opposite'],['righteousness','correct','reason'],['benefit','wealth','happiness'],['shine','lustre','bright'],['general','public','all'],['origin','first time','beginning'],['shop','market'],['mind','spirit'],['ship','voyage'],['gold','yellow'],['stop','stay'],['write','copy'],['extend','wide'],['roof','house'],['hit','hold'],['child','grandchild'],['pull','extend'],['Cover','Lid, top','Roof','Shelter, lean-to'],['Strike, action','Strike, weapon'],['Bird','Small bird'],['Going, step','Road, movement','Long stride','Going, crossroads','Run'],['Hill · village','Village'],['Hill · village','Cliff'],['Grain, rice plant','Rice','Rice field'],['Cloth','Clothing'],['Person','Kneeling person, seal'],['Front, before','Ahead, previous'],['Talk, story','Word, language']];
const synM=(a,b)=>a===b||PSYN.some(g=>g.includes(a)&&g.includes(b));
/* what each radical visibly contains, or could be taken to contain */
const SUBR={里:'田土日十一',黒:'里田土火日',玉:'土士一十',頁:'目貝八',見:'目儿',走:'土止人',足:'口止',貝:'目八',青:'月土士',立:'亠一',金:'人玉',食:'人日白',車:'田日十一',言:'口',衣:'亠',示:'小一',魚:'田火',黄:'田八艹',馬:'火',鳥:'火日白',白:'日',禾:'木',米:'木十',穴:'宀八冖',宀:'冖',广:'厂',彳:'人',士:'土一十',土:'士一十',大:'人一',干:'十一',羊:'玉',虫:'口',石:'口厂',酉:'口',囗:'口',口:'囗',疒:'广厂',行:'彳人',戸:'尸',角:'月田刀',門:'日',雨:'巾',赤:'土小',舟:'月',木:'十'};
const BANR={田:'電戦神',月:'痛踊',日:'眼銀',又:'疲',矢:'鉄',牛:'鉄先年半',羊:'幸南半',見:'鏡',止:'題',足:'題',走:'題',糸:'後',力:'旅族旗放房',刀:'旅族旗放房',戈:'武',女:'海',攵:'冬後路',手:'我義',艹:'共殿翼',尸:'声',立:'幸',口:'艶',玉:'廷庭'};
const SMALLR='一十八儿亠冖冫厂小人大土士夕又干工';
const partSet={};
function inK(k,r){
  let s=partSet[k];
  if(!s){s=partSet[k]=new Set();const add=g=>{if(s.has(g))return;s.add(g);for(const x of SUBR[g]||'')add(x)};for(const c of COMP[k]||[])add(RR[c].g)}
  return s.has(r.g)||k===r.g||k===r.v||(BANR[r.g]||'').includes(k);
}
/* card → kanji → the other part to name */
const PARTQ='人休木 人何口 刀前月 力男田 力動里 口鳴鳥 山岩石 川順頁 川訓言 女好子 子字宀 宀安女 宀室土 犭猫田 犭独虫 心思田 心情青 手持寸 手指日 日明月 日時寸 日晴青 月朝日 田畑火 目見儿 示社土 禾秋火 米粉刀 米精青 糸結口 糸線水 竹箱目 竹答口 衣初刀 貝買罒 貝費弓 門間日 門聞耳 隹集木 食飲欠 魚鮮羊 魚鮭土 鳥鳴口 儿兄口 又取耳 囗国玉 寸寺土 小尖大 尸屋土 尸局口 工差羊 弓強虫 干幸土 攵教子 攵数米 斤新木 斤断米 牛特寸 牛牧攵 戸所斤 戸房方 玉理里 皿盟月 矢知口 穴窓心 立章日 立童里 羊美大 羊群口 羽習白 羽翌立 羽翼田 耳聞門 耳職戈 耳聖口 虫虹工 見親木 角解牛 角触虫 走超口 走越戈 酉酒水 赤赦攵 青晴日 青清水 黄横木 黒黙犭'.split(' ').map(s=>[...s]);
const EXK=[...new Map(RR.flatMap(r=>r.ex.filter(e=>e[0].length===1&&COMP[e[0]]).map(e=>[e[0],e]))).values()];
const KW=[...new Map(KR.flatMap(r=>r.ex).map(w=>[w[0],w])).values()];
function order(specs){
  let best=specs,bs=1e9;
  for(let t=0;t<120&&bs;t++){const q=shuffle(specs.slice());let c=0;for(let i=1;i<q.length;i++){if(q[i].type===q[i-1].type)c+=3;const a=q[i].w||q[i].e,b=q[i-1].w||q[i-1].e;if(a&&a===b)c+=2}if(c<bs){bs=c;best=q}}
  return best;
}
function cQueue(id){
  const r=R[id],sh=a=>shuffle(a.slice());
  if(COL.id==='k'){
    const ws=sh(r.ex),li=tts&&SET.listen,q=[{type:'read'}];
    ws.forEach(w=>q.push({type:'word',w}));
    sh(ws).slice(0,li?2:3).forEach(w=>q.push({type:'wmean',w}));
    sh(ws).slice(0,2).forEach(w=>q.push({type:'write',w}));
    if(li)q.push({type:'hear',w:sh(ws)[0]});
    return[{type:'mean'}].concat(order(q));
  }
  const kx=r.ex.filter(e=>e[0].length===1&&COMP[e[0]]),big=!SMALLR.includes(r.g);let some=[];
  if(RDG[id])some.push({type:'read'});
  if(r.v)some.push({type:'var'});
  if(big&&kx.length)some.push({type:'has',e:sh(kx)[0]});
  if(big&&kx.length>=3)some.push({type:'odd'});
  sh(PARTQ.filter(p=>p[0]===r.g)).slice(0,2).forEach(p=>some.push({type:'part',e:r.ex.find(e=>e[0]===p[1]),a:RGI[p[2]]}));
  some=shuffle(some).slice(0,5);
  const a=sh(r.ex),b=sh(r.ex),ks=[];
  for(let i=0;i<r.ex.length;i++){ks.push({type:'kmean',e:a[i]});ks.push({type:'kglyph',e:b[i]})}
  return[{type:'mean'}].concat(order([{type:'name'}].concat(some,ks.slice(0,8-some.length))));
}
function simW(a,b){let s=0;for(const c of new Set(a[0]))if(c>'\u3400'&&b[0].includes(c))s+=3;if(a[1].slice(-2)===b[1].slice(-2))s+=2;if(a[1][0]===b[1][0])s++;return s-Math.abs(a[1].length-b[1].length)*.6-Math.abs(a[0].length-b[0].length)*.6+Math.random()}
function wPick(r,w,val,ok){
  const out=[w],seen=new Set([val(w)]),add=x=>{if(out.length<4&&x[0]!==w[0]&&x[1]!==w[1]&&!seen.has(val(x))&&ok(x)){seen.add(val(x));out.push(x)}};
  shuffle(r.ex.slice()).slice(0,3).filter(x=>x!==w).slice(0,2).forEach(add);
  const near=KW.filter(x=>!r.ex.includes(x)).map(x=>[simW(w,x),x]).sort((a,b)=>b[0]-a[0]).map(x=>x[1]);
  shuffle(near.slice(0,5)).forEach(add);near.slice(5).forEach(add);return shuffle(out);
}
function exPick(r,e,val){
  const out=[e],seen=new Set([val(e)]),add=x=>{if(out.length<4&&x[0]!==e[0]&&!seen.has(val(x))&&!synM(x[1],e[1])){seen.add(val(x));out.push(x)}};
  r.ex.forEach(add);shuffle(EXK.slice()).forEach(add);return shuffle(out);
}
function cAsk(sp){
  view='sess';const id=cur.id,r=R[id],ty=sp.type,q=t=>'<p class="q">'+t+'</p>',big=(t,c)=>'<div class="bigg '+(c||'')+'">'+t+'</div>';
  let prompt,opts,ans,grid=false,said=null;
  const byId=(ok,txt,lab)=>{const o=shuffle([id].concat(distract(id,ok,txt)));ans=o.indexOf(id);opts=o.map(lab)},mc=(t,s)=>'<span class="mc" style="font-size:'+s+'px">'+t+'</span>';
  const list=(o,a,lab)=>{ans=o.indexOf(a);opts=o.map(lab)},unit=t=>[...t].length>1?'word':'kanji';
  if(ty==='mean'){prompt=q('What does this '+COL.noun+' mean?')+big(r.g+vform(r));byId(c=>!synM(R[c].m,r.m),c=>R[c].m,c=>esc(R[c].m))}
  else if(ty==='name'){prompt=q('What is it called?')+big(r.g+vform(r));byId(()=>true,c=>R[c].k,c=>mc(esc(R[c].k),19))}
  else if(ty==='read'){const rl=c=>{const d=RDG[c];return[d[0][0],d[1][0]].filter(Boolean).join(' · ')};prompt=q('How is it read?')+big(r.g);byId(c=>!!RDG[c],rl,c=>mc(esc(rl(c)),18))}
  else if(ty==='word'){prompt=q('How do you read this word?')+big(sp.w[0],'bigw mc');list(wPick(r,sp.w,w=>w[1],()=>true),sp.w,w=>mc(w[1],19))}
  else if(ty==='wmean'){prompt=q('What does this word mean?')+big(sp.w[0],'bigw mc');list(wPick(r,sp.w,w=>w[3],w=>!synM(w[3],sp.w[3])),sp.w,w=>esc(w[3]))}
  else if(ty==='write'){prompt=q('Which word is this?')+'<div class="gq mc" style="--gs:'+(sp.w[1].length>6?34:42)+'px">'+sp.w[1]+'</div><p class="gen">'+esc(sp.w[3])+'</p>';list(wPick(r,sp.w,w=>w[0],()=>true),sp.w,w=>mc(w[0],22))}
  else if(ty==='hear'){said=sp.w[1];prompt=q('Listen. Which word is this?')+'<button class="spk" id="spk" aria-label="Play the word again">'+SPKB+'</button>';list(wPick(r,sp.w,w=>w[0],()=>true),sp.w,w=>mc(w[0],22))}
  else if(ty==='kmean'){prompt=q('What does this '+unit(sp.e[0])+' mean?')+big(sp.e[0],unit(sp.e[0])==='word'?'bigw mc':'');list(exPick(r,sp.e,e=>e[1]),sp.e,e=>esc(e[1]))}
  else if(ty==='kglyph'){prompt=q('Which '+unit(sp.e[0])+' means')+'<div class="mean">'+esc(sp.e[1])+'</div>';grid=true;list(exPick(r,sp.e,e=>e[0]),sp.e,e=>e[0])}
  else if(ty==='has'){prompt=q('Which kanji has this radical in it?')+big(r.g+vform(r));grid=true;list(shuffle([sp.e].concat(shuffle(EXK.filter(e=>!inK(e[0],r)&&!r.ex.some(x=>x[0]===e[0]))).slice(0,3))),sp.e,e=>e[0])}
  else if(ty==='odd'){const a=shuffle(EXK.filter(e=>!inK(e[0],r)&&!r.ex.some(x=>x[0]===e[0])))[0];sp.e2=a;prompt=q('Which kanji does <b>not</b> have this radical?')+big(r.g+vform(r));grid=true;list(shuffle([a].concat(r.ex.slice(0,3))),a,e=>e[0])}
  else if(ty==='var'){const o=shuffle([id].concat(shuffle(R.filter(x=>x.v&&x.id!==id).map(x=>x.id)).slice(0,3)));prompt=q('What is its other form?')+big(r.g);grid=true;ans=o.indexOf(id);opts=o.map(c=>R[c].v)}
  else{const small=g=>SMALLR.includes(g),ok=x=>x.id!==id&&!inK(sp.e[0],x)&&(!small(x.g)||small(R[sp.a].g));const o=shuffle([sp.a].concat(shuffle(R.filter(ok).map(x=>x.id)).slice(0,3)));prompt=q('What else is in this kanji?')+big(sp.e[0])+'<div class="gneed">'+r.g+' + ?</div>';grid=true;ans=o.indexOf(sp.a);opts=o.map(c=>R[c].g+vform(R[c]))}
  qn={type:ty,opts,ans,said,spec:sp,t0:performance.now(),done:false};
  rv.innerHTML='<div class="rw">'+pbar()+'<div class="paper qc">'+prompt+'</div><div class="ops'+(grid?' g':'')+'" id="ops">'+opts.map((h,i)=>'<button class="op" data-i="'+i+'"><kbd>'+(i+1)+'</kbd>'+h+'</button>').join('')+'</div><div class="fb" id="fb"></div></div>';
  if(ty==='hear')say();
}
/* the line under an answer */
function cSent(){
  const sp=qn.spec,r=R[cur.id],w=sp.w,e=sp.e;
  if(w)return'<b class="mc">'+w[0]+sayBtn(w[1],'Play the word')+'</b>'+w[1]+' · '+w[2]+' · '+esc(w[3]);
  if(sp.type==='part')return'<b class="mc">'+e[0]+'</b>'+esc(e[1])+' · has '+r.g+' and '+R[sp.a].g+(R[sp.a].v?' ('+R[sp.a].v+')':'')+' in it';
  if(sp.type==='odd')return'<b class="mc">'+sp.e2[0]+'</b>'+esc(sp.e2[1])+' · no '+r.g+(r.v?' or '+r.v:'')+' in it';
  if(sp.type==='var')return'<b class="mc">'+r.g+' → '+r.v+'</b>'+esc(r.m);
  if(e)return'<b class="mc">'+e[0]+'</b>'+esc(e[1])+(sp.type==='has'?' · has '+r.g+(r.v?' or '+r.v:'')+' in it':'');
  return'';
}
