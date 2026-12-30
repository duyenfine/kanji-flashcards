# refactor.py: turn the single radical deck into two collections (radicals + N5 kanji)
import re, sys
src = open('/tmp/index.v22.html').read()
kdata = open('/home/claude/n5/kdata.js').read()
h = src

def rep(old, new, count=1):
    global h
    n = h.count(old)
    if n != count:
        sys.exit(f'expected {count}, found {n}: {old[:90]!r}')
    h = h.replace(old, new)

def rep_re(pat, new, count=1):
    global h
    m = re.findall(pat, h, flags=re.S)
    if len(m) != count:
        sys.exit(f'regex expected {count}, found {len(m)}: {pat[:90]!r}')
    h = re.sub(pat, lambda _: new, h, flags=re.S)

# ---------- data ----------
rep("const R=D.map((d,i)=>({id:i,g:d[0],v:d[1],k:d[2],ro:d[3],m:d[4],s:d[5],ex:d[6].split(/,(?=[^,:]+:)/).map(x=>x.split(':')),mn:d[7],rk:RK[i],nk:NK[i]}));",
    "const nn=i=>String(i).padStart(2,'0');\n"
    "const RR=D.map((d,i)=>({id:i,g:d[0],v:d[1],k:d[2],ro:d[3],m:d[4],s:d[5],ex:d[6].split(/,(?=[^,:]+:)/).map(x=>x.split(':')),mn:d[7],rk:RK[i],nk:NK[i],ip:'p'+nn(i),it:'t'+nn(i),io:'o'+nn(i)}));\n"
    + kdata +
    "const KR=KD.map((d,i)=>{const im=d[7],ri=im[0]==='r'?+im.slice(1):null,rd=KRD[i],n=im.slice(1);return{id:i,g:d[0],v:'',m:d[1],rk:d[2],nk:9,s:d[3],parts:[...d[4]],ex:d[5],mn:d[6],rad:ri,k:rd[0].slice(0,2).concat(rd[1].slice(0,2)).join(' · '),ip:ri!=null?'p'+nn(ri):'kp'+n,it:ri!=null?'t'+nn(ri):'kt'+n,io:ri!=null?'o'+nn(ri):'ko'+n}});\n"
    "const RGI={};RR.forEach(r=>{RGI[r.g]=r.id;if(r.v)RGI[r.v]=r.id});\n"
    "const PM={寺:'temple',幺:'thread',夂:'slow feet',卜:'divining',舌:'tongue',申:'lightning',交:'crossed legs',吾:'I',可:'can',売:'sell',聿:'brush'};")
rep("const RDG={", "const RDGR={")
rep("const T={", "const TR={")
rep("const inT=k=>r=>T[k].includes(r.g);\n", "")
rep("const C=[\n {n:'How common'", "const CR=[\n {n:'How common'")
rep("C.forEach(c=>{c.all=!c.na&&c.s.every(s=>T[s[0]]);c.s.forEach(s=>{if(!s[2]||typeof s[2]==='string'){s.jp=s[2]||'';s[2]=inT(s[0])}})});\n",
    """const CK=[
 {n:'How common',d:'Ranked by how often each kanji appears in Japanese newspapers. Cards play most common first.',lab:{c10:'Top 10 most common',c25:'Top 25 most common',c50:'Top 50 most common',c80:'Less common kanji'},s:[['c10','Top 10',r=>r.rk<=10],['c25','Top 25',r=>r.rk<=25],['c50','Top 50',r=>r.rk<=50],['c80','Less common (51 on)',r=>r.rk>50]]},
 {n:'Numbers & time',s:[['knm','Numbers'],['kdy','Days of the week','日 月 火 水 木 金 土'],['ktm','Time & calendar']]},
 {n:'People & nature',s:[['kpp','People & family'],['knt','Nature & weather']]},
 {n:'Places & directions',s:[['kcp','Compass points','東 西 南 北'],['kps','Position'],['kpl','Places & things']]},
 {n:'Doing & describing',s:[['kvb','Actions'],['kds','Describing'],['ksl','School & language']]},
 {n:'Strokes',s:[['s3','1–3 strokes',r=>r.s<=3],['s4','4 strokes',r=>r.s===4],['s5','5 strokes',r=>r.s===5],['s7','6–7 strokes',r=>r.s>=6&&r.s<=7],['s9','8–9 strokes',r=>r.s>=8&&r.s<=9],['s10','10 or more',r=>r.s>=10]]}
];
const COLS={
 r:{id:'r',R:RR,RDG:RDGR,T:TR,C:CR,noun:'radical',nouns:'radicals',title:'Radicals',sub:'部首 · the building blocks of kanji',seal:'部',bk:'bushu-v1',sk:'bushu-srs-v1',cp:'c',mp:'m',sp:'settings'},
 k:{id:'k',R:KR,RDG:KRD,T:TK,C:CK,noun:'kanji',nouns:'kanji',title:'N5 Kanji',sub:'漢字 · the 80 kanji of JLPT N5',seal:'漢',bk:'bushu-n5-v1',sk:'bushu-srs-n5-v1',cp:'k',mp:'n',sp:'ksettings'}
};
function loadCol(X){
  const T=X.T,inT=k=>r=>T[k].includes(r.g);
  X.C.forEach(c=>{c.all=!c.na&&c.s.every(s=>T[s[0]]);c.s.forEach(s=>{if(!s[2]||typeof s[2]==='string'){s.jp=s[2]||'';s[2]=inT(s[0])}})});
  X.F={all:()=>true};X.L={all:'All '+X.nouns};
  X.C.forEach((c,ci)=>{if(c.all){const ks=c.s.map(s=>s[0]);X.F['k'+ci]=r=>ks.some(k=>T[k].includes(r.g));X.L['k'+ci]=c.n}c.s.forEach(s=>{X.F[s[0]]=s[2];X.L[s[0]]=c.lab?c.lab[s[0]]:(c.pre?c.pre+' · ':'')+s[1]})});
  X.st={known:[],pics:true,strokes:true,f:'all',lo:false,order:null,i:0};
  try{Object.assign(X.st,JSON.parse(localStorage.getItem(X.bk)||'{}'))}catch(e){}
  if(X.st.f==='learn'){X.st.f='all';X.st.lo=true}
  X.known=new Set(X.st.known);
  X.S={};X.M={};X.SET={np:10,listen:true};
  try{const o=JSON.parse(localStorage.getItem(X.sk)||'{}');if(o.S)X.S=o.S;if(o.M)X.M=o.M;Object.assign(X.SET,o.SET||{})}catch(e){}
  X.gi={};X.R.forEach(r=>X.gi[r.g]=r.id);
}
let COL,R,RDG,T,C,F,L,st,known,S,M,SET;
function useCol(id){COL=COLS[id];({R,RDG,T,C,F,L,st,known,S,M,SET}=COL);try{localStorage.setItem('bushu-col',id)}catch(e){}}
Object.values(COLS).forEach(loadCol);
{let id='r';try{if(localStorage.getItem('bushu-col')==='k')id='k'}catch(e){}useCol(id)}
""")
rep("const nn=i=>String(i).padStart(2,'0');\nconst V=", "const V=")
rep("""const img=(i,t)=>'<img src="img/'+(t?'t':'p')+nn(i)+'.webp'+V+'" alt=""'+(t?' loading="lazy"':'')+'>';""",
    """const img=(r,t)=>'<img src="img/'+(t?r.it:r.ip)+'.webp'+V+'" alt=""'+(t?' loading="lazy"':'')+'>';
const ovl=r=>'<img class="ov" src="img/'+r.io+'.webp'+V+'" alt="">';""")
rep("const pre=i=>{if(i==null)return;for(const k of 'po'){const m=new Image();m.src='img/'+k+nn(i)+'.webp'+V}};",
    "const pre=r=>{if(!r)return;for(const k of [r.ip,r.io]){const m=new Image();m.src='img/'+k+'.webp'+V}};")
rep_re(r"const K='bushu-v1';\nconst st=\{.*?\nconst save=\(\)=>\{st\.known=\[\.\.\.known\];try\{localStorage\.setItem\(K,JSON\.stringify\(st\)\)\}catch\(e\)\{\}\};\n",
       "const save=()=>{st.known=[...known];try{localStorage.setItem(COL.bk,JSON.stringify(st))}catch(e){}};\n")
rep_re(r"const F=\{all:\(\)=>true\},L=\{all:'All radicals'\};\nC\.forEach\(\(c,ci\)=>.*?\n", "")

# ---------- card faces ----------
rep("const nmHTML=r=>{", "const nmHTML=r=>{if(COL.id==='k')return partsHTML(r);")
rep("const rdBlock=", """const chip=(ri,p,plain)=>'<'+(plain?'span':'button type="button" data-rad="'+ri+'"')+' class="chip rl"><b class="mc">'+(p||RR[ri].g)+'</b>'+esc(RR[ri].m.split(/,| ·/)[0].toLowerCase())+'</'+(plain?'span':'button')+'>';
const partsHTML=(r,plain)=>{
  if(r.rad!=null)return'<div class="pts"><span class="lb">Radical card</span><div class="chips">'+chip(r.rad,'',plain)+'</div></div>';
  if(!r.parts.length)return'';
  return'<div class="pts"><span class="lb">Parts</span><div class="chips">'+r.parts.map(p=>RGI[p]!=null?chip(RGI[p],p,plain):'<span class="chip"><b class="mc">'+p+'</b>'+(PM[p]||'')+'</span>').join('')+'</div></div>';
};
const KS='<svg class="ks" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 8.8a4.5 4.5 0 0 1 0 6.4"/></svg>';
const exHTML=r=>COL.id==='k'?'<div class="exs kx">'+r.ex.map(w=>'<button class="exb" type="button" data-say="'+w[1]+'" aria-label="'+esc(w[0]+', '+w[1]+', '+w[3])+'">'+KS+'<b class="mc">'+w[0]+'</b><span class="kk">'+w[1]+'</span><span class="kr">'+w[2]+'</span><span>'+esc(w[3])+'</span></button>').join('')+'</div>':
  '<div class="exs">'+r.ex.map(([c,t])=>'<div><b>'+c+'</b><span>'+esc(t)+'</span></div>').join('')+'</div>';
const metaHTML=r=>COL.id==='k'?'<span>'+r.s+(r.s===1?' stroke':' strokes')+'</span><span>#'+r.rk+' most common</span><span>JLPT N5</span>':
  '<span>'+r.s+(r.s===1?' stroke':' strokes')+'</span><span>'+(r.nk<=2?'Rare as a radical':'#'+r.rk+' most common')+'</span>'+(r.v?'<span>Variant '+r.v+'</span>':'');
const rdBlock=""")
# esc is defined later; make it a hoisted function so it is available here
rep("""const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));""",
    """function esc(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}""")
rep("<span>Every radical here is mastered.</span>", "<span>Every '+COL.noun+' here is mastered.</span>")
rep("""'<div class="face fr">'+stamp+'<div class="art">'+img(r.id)+'<img class="ov" src="img/o'+nn(r.id)+'.webp'+V+'" alt="">'+'</div>'+""",
    """'<div class="face fr">'+stamp+'<div class="art">'+img(r)+ovl(r)+'</div>'+""")
rep("""'<div class="meta"><span>'+r.s+(r.s===1?' stroke':' strokes')+'</span><span>'+(r.nk<=2?'Rare as a radical':'#'+r.rk+' most common')+'</span>'+(r.v?'<span>Variant '+r.v+'</span>':'')+'</div>'+""",
    """'<div class="meta">'+metaHTML(r)+'</div>'+""")
rep("""   '<div class="exs">'+r.ex.map(([c,t])=>'<div><b>'+c+'</b><span>'+t+'</span></div>').join('')+'</div>'+
   '<div class="memo">'+(st.pics?img(r.id,1):'')+'<p>'+r.mn+'</p></div></div>';""",
    """   exHTML(r)+
   '<div class="memo">'+(st.pics?img(r,1):'')+'<p>'+r.mn+'</p></div></div>';""")
rep("pre(deck[(st.i+1)%deck.length]?.id);pre(deck[(st.i-1+deck.length)%deck.length]?.id);",
    "pre(deck[(st.i+1)%deck.length]);pre(deck[(st.i-1+deck.length)%deck.length]);")
rep("card.addEventListener('pointerdown',e=>{if(e.target.closest('.say')){sx=null;return}",
    "card.addEventListener('pointerdown',e=>{if(e.target.closest('.say,.exb,[data-rad]')){sx=null;return}")
rep("card.addEventListener('click',e=>{if(moved){moved=false;return}const b=e.target.closest('.say');if(b){speak(b.dataset.say,b);return}flip()});",
    "card.addEventListener('click',e=>{if(moved){moved=false;return}const c=e.target.closest('[data-rad]');if(c){openRad(+c.dataset.rad);return}const b=e.target.closest('.say,.exb');if(b&&tts){speak(b.dataset.say,b);return}if(b&&b.classList.contains('say'))return;flip()});")
rep("""$('fmb').innerHTML=opt('all','All radicals')+""", """$('fmb').innerHTML=opt('all',L.all)+""")
rep("""$('gr').innerHTML=R.map(r=>'<button data-id="'+r.id+'">'+img(r.id,1)+""", """$('reset').textContent='Reset '+COL.noun+' progress';$('gr').innerHTML=R.map(r=>'<button data-id="'+r.id+'">'+img(r,1)+""")
rep("for(const i in S)delCloud('c'+i);for(const mk in M)delCloud('m'+mk);S={};M={};saveL();",
    "for(const i in S)delCloud(COL.cp+i);for(const mk in M)delCloud(COL.mp+mk);for(const k in S)delete S[k];for(const k in M)delete M[k];saveL();")
rep("$('reset').textContent='Reset progress';delete $('reset').dataset.c", "$('reset').textContent='Reset '+COL.noun+' progress';delete $('reset').dataset.c")

# ---------- look-alikes ----------
rep("const gi={};R.forEach(r=>gi[r.g]=r.id);\nconst look=id=>{const g=R[id].g,o=new Set();LOOK.forEach(",
    "const LOOKK=['人入八','日目白百','土士工','大天太','右石左','木本休来','午牛年','千干十','西四','小少','万方','母毎','東車','見貝','話語読','間聞門','名夕外','先生','上下止','円内','今令','北比','天夫','金全','子学'];\n"
    "COLS.r.look=LOOK;COLS.k.look=LOOKK;\n"
    "const look=id=>{const g=R[id].g,o=new Set(),gi=COL.gi;COL.look.forEach(")

# ---------- SRS storage ----------
rep_re(r"const SK='bushu-srs-v1';\nlet S=\{\},M=\{\},SET=\{np:10,listen:true\};\ntry\{const o=JSON\.parse\(localStorage\.getItem\(SK\)\|\|'\{\}'\);.*?\}catch\(e\)\{\}\nconst saveL=\(\)=>\{try\{localStorage\.setItem\(SK,JSON\.stringify\(\{S,M,SET\}\)\)\}catch\(e\)\{\}\};\n",
       "const saveL=(X=COL)=>{try{localStorage.setItem(X.sk,JSON.stringify({S:X.S,M:X.M,SET:X.SET}))}catch(e){}};\n")
rep("const put=(id,s)=>{S[id]=s;saveL();queueWrite('c'+id,()=>S[id])};", "const put=(id,s)=>{const X=COL;X.S[id]=s;saveL(X);queueWrite(X.cp+id,()=>X.S[id])};")
rep("const putMonth=mk=>{saveL();queueWrite('m'+mk,()=>({d:M[mk]}))};", "const putMonth=mk=>{const X=COL;saveL(X);queueWrite(X.mp+mk,()=>({d:X.M[mk]}))};")
rep("const putSet=()=>{saveL();queueWrite('settings',()=>({np:SET.np,listen:!!SET.listen}))};", "const putSet=()=>{const X=COL;saveL(X);queueWrite(X.sp,()=>({np:X.SET.np,listen:!!X.SET.listen}))};")
rep_re(r"      let ch=false;const remote=\{\};\n      for\(const d of snap\.docs\)\{.*?\n      if\(ch\)\{saveL\(\);refresh\(\)\}\n",
"""      const remote={},chX=new Set(),XS=Object.values(COLS);
      for(const d of snap.docs){
        const x=d.data();if(!x)continue;const id=d.id;remote[id]=x;
        for(const X of XS){
          if(id[0]===X.cp&&/^.\\d+$/.test(id)){const i=+id.slice(1);if(i>=X.R.length||!okState(x))continue;const l=X.S[i];if(!l||(x.ls||0)>(l.ls||0)){X.S[i]={n:+x.n||0,ef:x.ef,iv:x.iv,due:x.due,lp:+x.lp||0,ls:+x.ls||0,lt:x.lt||''};chX.add(X)}}
          else if(id[0]===X.mp&&/^.\\d{4}-\\d\\d$/.test(id)&&x.d&&typeof x.d==='object'){const mk=id.slice(1),m=X.M[mk]||(X.M[mk]={});for(const dd in x.d){const a=x.d[dd];if(Array.isArray(a)&&a.length===3&&(!m[dd]||a[0]>m[dd][0]||(a[0]===m[dd][0]&&a[2]>m[dd][2]))){m[dd]=a.map(v=>+v||0);chX.add(X)}}}
          else if(id===X.sp&&first){if([5,10,15,20].includes(x.np)&&x.np!==X.SET.np){X.SET.np=x.np;chX.add(X)}if(typeof x.listen==='boolean'&&x.listen!==X.SET.listen){X.SET.listen=x.listen;chX.add(X)}}
        }
      }
      if(first&&!snap.metadata.fromCache){
        first=false;clearTimeout(timer);sync='cloud';
        for(const X of XS){
          for(const i in X.S){const r=remote[X.cp+i];if(!r||(r.ls||0)<(X.S[i].ls||0))queueWrite(X.cp+i,()=>X.S[i])}
          for(const mk in X.M){const r=remote[X.mp+mk];if(!r||JSON.stringify(r.d)!==JSON.stringify(X.M[mk]))queueWrite(X.mp+mk,()=>({d:X.M[mk]}))}
        }
        showSync();
      }
      if(chX.size){chX.forEach(X=>saveL(X));refresh()}
""")

# ---------- review texts ----------
rep("Learn 5 more new radicals", "Learn 5 more new '+COL.nouns+'")
rep("<h3>Your 101 radicals</h3>", "<h3>Your '+R.length+' '+COL.nouns+'</h3>")
rep("<span>New radicals a day</span>", "<span>New '+COL.nouns+' a day</span>")
rep('aria-label="New radicals a day"', 'aria-label="New \'+COL.nouns+\' a day"')
rep("New radicals come in order of how common they are.", "New '+COL.nouns+' come in order of how common they are.")
rep("<span>radicals reviewed</span>", "<span>'+COL.nouns+' reviewed</span>")
rep('<span class="tagn">New radical</span>', '<span class="tagn">New \'+COL.noun+\'</span>')
rep("""  return '<div class="paper cc'+(st.strokes===false?' nostroke':'')+'">'+(st.pics?'<div class="art">'+img(id)+'<img class="ov" src="img/o'+nn(id)+'.webp'+V+'" alt=""></div>':'')+
   '<div class="top"><div class="hl"><span class="sg mc">'+r.g+'</span>'+nmHTML(r)+'</div><div class="hr"><div class="mn mc">'+esc(r.m)+'</div>'+rdHTML(r)+'</div></div>'+
   (ex?'<div class="exs">'+r.ex.map(([c,t])=>'<div><b>'+c+'</b><span>'+esc(t)+'</span></div>').join('')+'</div>':'')+""",
    """  return '<div class="paper cc'+(st.strokes===false?' nostroke':'')+'">'+(st.pics?'<div class="art">'+img(r)+ovl(r)+'</div>':'')+
   '<div class="top"><div class="hl"><span class="sg mc">'+r.g+'</span>'+(COL.id==='k'?partsHTML(r,1):nmHTML(r))+'</div><div class="hr"><div class="mn mc">'+esc(r.m)+'</div>'+rdHTML(r)+'</div></div>'+
   (ex?exHTML(r):'')+""")

# ---------- question types ----------
rep("""  if(fresh||failed)return Math.random()<.5?'mean':'glyph';
  const pool=[['mean',3],['glyph',3],['name',2]];
  if(r.ex.some(([c])=>COMP[c]))pool.push(['find',2]);""",
    """  if(fresh||failed)return Math.random()<.5?'mean':'glyph';
  const pool=COL.id==='k'?[['mean',3],['glyph',3],['read',2],['word',2]]:[['mean',3],['glyph',3],['name',2]];
  if(COL.id==='r'&&r.ex.some(([c])=>COMP[c]))pool.push(['find',2]);""")
rep("""  view='sess';const id=cur.id,r=R[id],type=pickType(id);let prompt,ids,glyph=true,label,kanji='';
  const all=()=>true;
  if(type==='mean'){prompt='<p class="q">What does this radical mean?</p>""",
    """  view='sess';const id=cur.id,r=R[id],type=pickType(id),N=COL.noun;let prompt,ids,glyph=true,label,kanji='',word=null;
  const all=()=>true;
  if(COL.id==='k'&&(type==='word'||type==='listen')){
    word=shuffle(r.ex.slice())[0];const ws={};
    R.forEach(q=>{if(q.id!==id){const o=shuffle(q.ex.filter(w=>w[0]!==word[0]&&w[1]!==word[1]));if(o.length)ws[q.id]=o[0]}});ws[id]=word;
    const has=c=>!!ws[c];
    if(type==='word'){prompt='<p class="q">How do you read this word?</p><div class="bigg bigw mc">'+word[0]+'</div>';ids=distract(id,has,c=>ws[c][1]);glyph=false;label=c=>'<span class="mc" style="font-size:19px">'+ws[c][1]+'</span>'}
    else{prompt='<p class="q">Listen. Which word is this?</p><button class="spk" id="spk" aria-label="Play the word again"><svg viewBox="0 0 24 24"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 8.8a4.5 4.5 0 0 1 0 6.4M18.2 6.2a8.2 8.2 0 0 1 0 11.6"/></svg></button>';ids=distract(id,has,c=>ws[c][0]);label=c=>'<span class="mc">'+ws[c][0]+'</span>'}
  }
  else if(type==='read'){const rl=c=>{const d=RDG[c];return[d[0][0],d[1][0]].filter(Boolean).join(' · ')};prompt='<p class="q">How is it read?</p><div class="bigg">'+r.g+'</div>';ids=distract(id,all,rl);glyph=false;label=c=>'<span class="mc" style="font-size:18px">'+esc(rl(c))+'</span>'}
  else if(type==='mean'){prompt='<p class="q">What does this '+N+' mean?</p>""")
rep("""else if(type==='glyph'){prompt='<p class="q">Which radical means</p>""", """else if(type==='glyph'){prompt='<p class="q">Which '+N+' means</p>""")
rep("""prompt='<p class="q">Listen. Which radical is this?</p>""", """prompt='<p class="q">Listen. Which '+N+' is this?</p>""")
rep("qn={type,opts,kanji,t0:performance.now(),done:false};", "qn={type,opts,kanji,word,t0:performance.now(),done:false};")
rep("function say(){if(!tts)return;const r=R[cur.id];speak(r.k.replace(/ · /g,'、'))}",
    "function say(){if(!tts)return;if(qn&&qn.word){speak(qn.word[1]);return}const r=R[cur.id];speak(r.k.replace(/ · /g,'、'))}")
rep("""const r=R[id],kx=qn.kanji?(' · '+qn.kanji+' '+esc((r.ex.find(e=>e[0]===qn.kanji)||[,''])[1])):'';""",
    """const r=R[id],kx=qn.word?(' · '+qn.word[0]+' '+qn.word[1]+' '+esc(qn.word[3])):qn.kanji?(' · '+qn.kanji+' '+esc((r.ex.find(e=>e[0]===qn.kanji)||[,''])[1])):'';""")

# ---------- collection switcher ----------
rep("""  <div class="seal mc" aria-hidden="true">部</div>
  <h1 class="mc">Radicals<small>部首 · the building blocks of kanji</small></h1>""",
    """  <div class="cw">
    <h1 class="mc"><button class="colb" id="colb" aria-haspopup="true" aria-expanded="false" aria-controls="cmenu"><span class="seal mc" aria-hidden="true" id="seal">部</span><span class="cttl"><span class="ct"><span id="ctitle">Radicals</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></span><small id="csub">部首 · the building blocks of kanji</small></span></button></h1>
    <div class="vmenu cmenu" id="cmenu" role="menu" aria-label="Collections" hidden>
      <button class="vi" role="menuitemradio" data-col="r" aria-checked="true"><span class="cs mc" aria-hidden="true">部</span><span>Radicals<small>101 radicals · 部首</small></span><svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button>
      <button class="vi" role="menuitemradio" data-col="k" aria-checked="false"><span class="cs mc" aria-hidden="true">漢</span><span>N5 Kanji<small>80 kanji · JLPT N5</small></span><svg class="ck" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></button>
    </div>
  </div>""")
rep("""h1{margin:0;font-size:32px;line-height:1.05;font-weight:700;flex:1}""",
    """h1{margin:0;font-size:32px;line-height:1.05;font-weight:700;flex:1;min-width:0}
.cw{position:relative;flex:1;min-width:0}
.colb{display:flex;align-items:center;gap:12px;width:100%;min-height:44px;text-align:left;color:inherit;padding:0;font-weight:inherit}
.cttl{display:flex;flex-direction:column;min-width:0}
.ct{display:inline-flex;align-items:center;gap:4px;white-space:nowrap}
.ct svg{width:20px;height:20px;flex:none;fill:none;stroke:var(--soft);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;margin-top:4px}
.cmenu{left:0;right:auto;min-width:250px}
.cmenu .vi{min-height:56px}
.cmenu .vi small{display:block;font-size:12px;color:var(--soft);margin-top:1px}
.vi .cs{width:32px;height:32px;flex:0 0 32px;border-radius:5px;background:var(--shu);color:#f6efe4;display:grid;place-items:center;font-size:18px;font-weight:800;transform:rotate(-4deg)}
.vi .ck{visibility:hidden;stroke:var(--moss)}.vi[aria-checked=true] .ck{visibility:visible}""")
rep("""@media(max-width:420px){header{gap:6px}h1{font-size:26px}h1 small{display:none}.seal{width:32px;height:32px;font-size:18px;margin-right:4px}""",
    """@media(max-width:420px){header{gap:6px}.colb{gap:8px}h1{font-size:26px}h1 small{display:none}.seal{width:32px;height:32px;font-size:18px;margin-right:4px}""")
# kanji card styles
rep(""".memo{display:flex;gap:12px;align-items:flex-start;margin-top:0;padding-top:16px}""",
    """.memo{display:flex;gap:12px;align-items:flex-start;margin-top:0;padding-top:16px}
.pts{display:flex;flex-direction:column;align-items:center;gap:4px;margin-top:10px}
.pts .lb{font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--soft)}
.chips{display:flex;flex-direction:column;align-items:center;gap:5px}
.chip{display:inline-flex;align-items:center;gap:5px;min-height:32px;padding:2px 10px 2px 7px;border-radius:16px;background:var(--wash);font-size:13px;color:var(--ink);white-space:nowrap;max-width:124px;overflow:hidden;text-overflow:ellipsis}
.chip b{font-size:19px;font-weight:700;line-height:1}
.chip.rl{background:transparent;border:1px solid color-mix(in srgb,var(--shu) 50%,var(--line));color:var(--ink)}
button.chip.rl:active{background:var(--wash)}
.exs.kx{gap:6px}
.exb{position:relative;display:flex;flex-direction:column;align-items:center;min-width:0;border-top:1px solid var(--line);padding:8px 2px 0;text-align:center;color:inherit;line-height:1.3}
.exb b{font:700 26px/1.15 "Shippori Mincho B1",serif;white-space:nowrap}
.exb .kk{font-size:13px;color:var(--ink);margin-top:2px}
.exb .kr{font-size:12px;color:var(--soft);font-style:italic}
.exb span{font-size:13px;color:var(--soft);overflow-wrap:anywhere}
.exb .ks{display:none;position:absolute;top:6px;right:0;width:14px;height:14px;fill:none;stroke:var(--soft);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;opacity:.7}
.tts .exb .ks{display:block}
.exb.on{background:color-mix(in srgb,var(--ink) 7%,transparent);border-radius:0 0 10px 10px}
@media(max-width:420px){.exb b{font-size:23px}}""")

rep("if(e.target===card||!vm.hidden)return;", "if(e.target===card||!vm.hidden||!$('cmenu').hidden)return;")
rep("vb.onclick=e=>{e.stopPropagation();if(vm.hidden){vm.hidden=false;", "vb.onclick=e=>{e.stopPropagation();if(vm.hidden){closeCm();vm.hidden=false;")
rep("$('reset').textContent='Reset '+COL.noun+' progress';$('gr').innerHTML=", "$('reset').textContent='Reset '+COL.noun+' progress';delete $('reset').dataset.c;$('gr').innerHTML=")
# switcher logic + cross-links, before the first build/render at the end
rep("\nbuild(true);render();\n}", """
const cm=$('cmenu'),cb=$('colb');
function closeCm(f){if(cm.hidden)return;cm.hidden=true;cb.setAttribute('aria-expanded','false');if(f)cb.focus()}
cb.onclick=e=>{e.stopPropagation();if(cm.hidden){closeVm();cm.hidden=false;cb.setAttribute('aria-expanded','true');cm.querySelector('[aria-checked=true]').focus()}else closeCm()};
document.addEventListener('click',e=>{if(!cm.hidden&&!e.target.closest('.cw'))closeCm()});
cm.addEventListener('keydown',e=>{const it=[...cm.querySelectorAll('.vi')],i=it.indexOf(document.activeElement);if(e.key==='Escape'){e.stopPropagation();closeCm(1)}else if(e.key==='ArrowDown'){e.preventDefault();it[(i+1)%it.length].focus()}else if(e.key==='ArrowUp'){e.preventDefault();it[(i-1+it.length)%it.length].focus()}});
cm.onclick=e=>{const b=e.target.closest('[data-col]');if(b){setCol(b.dataset.col);closeCm()}};
function syncHead(){
  $('seal').textContent=COL.seal;$('ctitle').textContent=COL.title;$('csub').textContent=COL.sub;
  cb.setAttribute('aria-label','Collection: '+COL.title+'. Change collection');
  cm.querySelectorAll('.vi').forEach(b=>b.setAttribute('aria-checked',b.dataset.col===COL.id));
  const sh=$('sheet');sh.setAttribute('aria-label','All '+COL.nouns);sh.querySelector('h2').textContent='All '+COL.nouns;
}
function setCol(id){
  if(!COLS[id]||COL.id===id)return;
  if(tts)try{tts.stop()}catch(e){}
  const p=st.pics,k=st.strokes;save();useCol(id);st.pics=p;st.strokes=k;
  syncHead();build(true);save();render();
}
function openRad(ri){setCol('r');st.f='all';st.lo=false;build();st.i=Math.max(0,deck.findIndex(r=>r.id===ri));save();render();card.focus({preventScroll:true})}
syncHead();
build(true);render();
}""")
open('/home/claude/site/index.html', 'w').write(h)
print('ok', len(h))
