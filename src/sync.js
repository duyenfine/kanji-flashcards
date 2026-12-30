/* ---------- each character lights up as it is said ----------
   The voice reports how much of a phrase has been heard, not which character is being said. Japanese is spoken in
   even beats (one kana, one beat), so the place is worked out from the beats, and the pace is learned from what has played. */
const SPL={};'@SPLIT@'.split(' ').forEach(x=>{const[w,r]=x.split(':'),p=r.split('-');SPL[w+'|'+p.join('')]=p.map(q=>q.length)});
const syH=s=>s.replace(/[ァ-ヶ]/g,c=>String.fromCharCode(c.charCodeAt(0)-96)),syK=/[\u4e00-\u9fff々]/,sySm=/[ぁぃぅぇぉゃゅょゎ]/;
/* the characters under e, in order: {c,n,i}, or a word with its reading above it: {b:[…],r:[…]} */
function syRead(e,out=[]){
  for(const n of e.childNodes){
    if(n.nodeType===3){[...n.data].forEach((c,i)=>out.push({c,n,i}))}
    else if(n.nodeType!==1||n.matches('button,svg,.lb,.en,.ro,.kr,.wp,small'))continue;
    else if(n.tagName==='RUBY'){const b=[],r=[];for(const k of n.childNodes)syRead(k.nodeType===3?{childNodes:[k]}:k,k.tagName==='RT'?r:b);out.push({b,r})}
    else syRead(n,out);
  }
  return out;
}
/* where t is written in the characters l: as it stands, or by its readings */
function syFind(l,t,from){
  const w=syH(t.replace(/[\s()]/g,''));
  for(const rd of[0,1]){
    let s='';const at=[];
    l.forEach((x,k)=>{if(k<from)return;const add=c=>{if(!/[\s()]/.test(c)){s+=syH(c);at.push(k)}};x.b?(rd?x.r:x.b).forEach(y=>add(y.c)):add(x.c)});
    const p=s.indexOf(w);if(w&&p>=0)return[at[p],at[p+w.length-1]+1];
  }
  return null;
}
/* kanji of a word written beside its reading: which part of the reading each one takes */
function syWord(l,kana){
  const w=l.map(x=>x.c||'').join(''),runs=w.match(/[\u4e00-\u9fff々]+|[^\u4e00-\u9fff々]+/g);if(!runs||!syK.test(w))return[];
  const m=syH(kana).match(new RegExp('^'+runs.map(r=>syK.test(r)?'(.+?)':'('+syH(r).replace(/[^ぁ-ゖー]/g,'\\$&')+')').join('')+'$'));if(!m)return[];
  let i=0,p=0;const out=[];
  runs.forEach((r,k)=>{const y=m[k+1],q=syK.test(r)?SPL[r+'|'+y]:[...y].map(()=>1);
    if(q&&q.length===r.length){let a=p;q.forEach((n,j)=>{out.push({x:l.slice(i+j,i+j+1),a,z:a+n});a+=n})}else out.push({x:l.slice(i,i+r.length),a:p,z:p+y.length});
    i+=r.length;p+=y.length});
  return out;
}
/* the timeline of one spoken text: parts {x:characters,s,e} in beats, and its length */
function syPlan(el,t){
  const parts=[];let cur=0,last=null;
  const beat=(c,x,prev)=>{ // one kana; a small one belongs to the kana before it
    c=syH(c);if(sySm.test(c)&&last){if(x)last.x.push(x);return last}
    const w=c==='す'&&(prev==='で'||prev==='ま')?.7:1;last={x:x?[x]:[],s:cur,e:cur+=w};parts.push(last);return last};
  const rest=n=>{if(last&&cur===last.e)last.e=cur+=.5;cur+=n;last=null};
  const run=l=>{let prev='';l.forEach(x=>{
    if(x.b){const m=x.r.map(y=>{const q=beat(y.c,y,prev);prev=syH(y.c);return q}),k=SPL[x.b.map(y=>y.c).join('')+'|'+syH(x.r.map(y=>y.c).join(''))];if(!m.length)return;
      if(k&&k.length===x.b.length){let a=0;k.forEach((n,j)=>{parts.push({x:[x.b[j]],s:m[a].s,e:0,to:m[a+n-1]});a+=n})}else parts.push({x:x.b.slice(),s:m[0].s,e:0,to:m[m.length-1]})}
    else if(/[ぁ-ゖァ-ヶー]/.test(x.c)){beat(x.c,x,prev);prev=syH(x.c)}
    else if(/[、，,]/.test(x.c))rest(1.8);else if(/[。！？!?…]/.test(x.c))rest(2.6);
    else if(syK.test(x.c)){last={x:[x],s:cur,e:cur+=2};parts.push(last);prev=''}
    else if(/[0-9A-Za-z０-９Ａ-Ｚａ-ｚ]/.test(x.c)){last={x:[x],s:cur,e:cur+=1.5};parts.push(last)}})};
  const say=(scope,word)=>{ // t in one stretch, or reading by reading
    const l=syRead(scope),one=syFind(l,t,0),segs=one?[t]:t.split('、');let from=0;const hit=[];
    for(const g of segs){const f=one||syFind(l,g,from);if(!f)return false;hit.push([g,f]);from=f[1]}
    const wl=word?syRead(word):null;
    hit.forEach(([g,f],k)=>{if(k)rest(1.8);const n0=parts.length;run(l.slice(f[0],f[1]));
      if(wl&&/^[ぁ-ヿ]+$/.test(g)&&wl[0]&&wl[0].n!==l[f[0]].n){const m=[];parts.slice(n0).forEach(p=>p.x.forEach(()=>m.push(p)));
        if(m.length===[...g].length)syWord(wl,g).forEach(q=>{if(m[q.a]&&m[q.z-1])parts.push({x:q.x,s:m[q.a].s,e:0,to:m[q.z-1]})})}});
    return true};
  let ok=false;
  if(el.classList.contains('exg'))ok=say(el.querySelector('.jp'));
  else if(el.classList.contains('exb')){const k=el.querySelector('.kk'),b=el.querySelector('b');ok=k?say(k,b):say(b)}
  else for(let p=el.parentElement,b=p,n=0;p&&n<3&&!ok&&!p.matches('#fb,.face,#card');p=p.parentElement,n++)ok=say(p,n&&b.tagName==='B'?b:null);
  if(!ok||!parts.length)return null;
  rest(0);parts.forEach(p=>{if(p.to)p.e=p.to.e});
  /* put a tag round each lit piece: inline and unstyled until its turn, so nothing on the card moves */
  const by=new Map();parts.forEach(p=>{p.el=[];p.x.forEach(x=>{if(!by.has(x.n))by.set(x.n,new Map());const m=by.get(x.n);if(!m.has(x.i))m.set(x.i,{len:x.c.length,ps:[]});m.get(x.i).ps.push(p)})});
  by.forEach((m,n)=>{const f=document.createDocumentFragment(),d=n.data,ks=[...m.keys()].sort((x,y)=>x-y);let i=0;
    for(let k=0;k<ks.length;k++){const s=ks[k],{len,ps}=m.get(s);let e=s+len;
      while(ks[k+1]===e){const q=m.get(e);if(q.ps.length!==ps.length||q.ps.some((x,j)=>x!==ps[j]))break;e+=q.len;k++}
      if(s>i)f.append(d.slice(i,s));const g=document.createElement('s-y');g.textContent=d.slice(s,e);ps.forEach(p=>p.el.push(g));f.append(g);i=e}
    if(i<d.length)f.append(d.slice(i));n.replaceWith(f)});
  return{parts:parts.map(p=>({el:p.el,s:p.s,e:p.e,on:false})),n:cur};
}
const syMap=new WeakMap(),syLen=new Map();
/* pace: milliseconds = a + b × beats, a running fit over what has been heard on this device; two made-up readings start it off */
let syFit=[2,23,4010,409,67790];try{const f=JSON.parse(localStorage.getItem('kr-sy'));if(Array.isArray(f)&&f.length===5&&f.every(Number.isFinite)&&f[0]>=1)syFit=f}catch(e){}
const syClamp=(x,a,b)=>Math.min(b,Math.max(a,x));
function syPace(t,n){
  const[c,x,y,xx,xy]=syFit,b=syClamp((c*xy-x*y)/((c*xx-x*x)||1),95,260),a=syClamp((y-b*x)/c,60,900),P=syLen.get(t);
  return{lead:Math.min(120,a*.35),b:P?syClamp((P-a)/n,b*.55,b*1.7):b};
}
function syLearn(t,ms){
  if(!syA||syA.t!==t||!(ms>0))return;const n=syA.n;if(ms<n*60||ms>n*420+1500)return;
  syLen.set(t,ms);syFit=syFit.map(v=>v*.97);[1,n,ms,n*n,n*ms].forEach((v,i)=>syFit[i]+=v);
  try{localStorage.setItem('kr-sy',JSON.stringify(syFit))}catch(e){}
}
let syA=null,syRaf=0,syMs=0,syAt=0,syGo=false,syEv=false;
function syOff(){cancelAnimationFrame(syRaf);if(syA)syA.parts.forEach(p=>{if(p.on){p.on=false;p.el.forEach(x=>x.classList.remove('sy'))}});syA=null;syGo=false}
const syGet=(el,t)=>{let p=syMap.get(el);if(!p){p=syPlan(el,t);if(p)syMap.set(el,p)}return p};
/* a card is prepared as it is drawn, so not even a line break can change once it is on show */
function syPrep(){if(!tts)return;try{card.querySelectorAll('.bk [data-say]').forEach(b=>syGet(b,b.dataset.say))}catch(e){}}
function syStart(t,el){
  syOff();if(!el)return;
  try{const p=syGet(el,t);if(p)syA={t,n:p.n,parts:p.parts,p:syPace(t,p.n)}}catch(e){syA=null}
}
function syPos(ms){ // the voice has been heard for ms
  if(!syA)return;const now=performance.now(),est=syGo?syMs+now-syAt:0;
  syMs=syGo&&ms<est&&est-ms<220?(est+ms)/2:ms;syAt=now;if(!syGo){syGo=true;syStep()}
}
function syStep(){
  if(!syA)return;
  const ms=syMs+Math.min(700,performance.now()-syAt),m=Math.max(0,Math.min((ms-syA.p.lead)/syA.p.b,syA.n-.01));
  syA.parts.forEach(p=>{const on=m>=p.s&&m<p.e;if(on!==p.on){p.on=on;p.el.forEach(x=>x.classList.toggle('sy',on))}});
  syRaf=requestAnimationFrame(syStep);
}
