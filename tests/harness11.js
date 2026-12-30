global.innerWidth=440;global.innerHeight=846;
global.cancelAnimationFrame=()=>{};global.requestAnimationFrame=()=>0;
global.TOASTS=[];global.TO=new Proxy({classList:{add(){},remove(){}}},{set:(t,k,v)=>{if(k==='textContent')global.TOASTS.push(v);t[k]=v;return true}});global.FB={innerHTML:'',scrollIntoView(){},querySelectorAll(){return [...this.innerHTML.matchAll(/data-say="([^"]*)"/g)].map(m=>({dataset:{say:m[1].replace(/&quot;/g,'"').replace(/&#39;/g,"'").replace(/&amp;/g,'&')},classList:{add(){},remove(){}}}))}};
const fs=require('fs');
let src=fs.readFileSync(__dirname+'/../build/app.js','utf8');
const mk=()=>new Proxy(function(){},{get:(t,k)=>{if(k==='classList')return{add(){},remove(){},toggle(){},contains:()=>false};if(k==='style'||k==='dataset')return t[k]||(t[k]={});if(k==='querySelectorAll')return()=>[];if(k in t)return t[k];if(k===Symbol.toPrimitive)return()=>'';return mk()},set:(t,k,v)=>{t[k]=v;return true},apply:()=>mk()});
global.document={getElementById:id=>id==='fb'?global.FB:id==='toast'?global.TO:mk(),addEventListener(){},querySelectorAll:()=>[],body:{style:{},classList:{toggle(){},add(){},remove(){},contains:()=>false}},fonts:null};
global.matchMedia=()=>({matches:true});
const store={};global.localStorage={getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v}};
global.Image=function(){};
let OFF=0;const RealNow=Date.now;Date.now=()=>RealNow()+OFF;
global.__adv=d=>{OFF+=d*864e5};
global.window={};global.addEventListener=()=>{};
const test=`
const calls=[];let lit=0;tts={speak:(t,o)=>{calls.push(t);return Promise.resolve()},stop(){},onState(){}};
const strip=x=>x.replace(/<rt>[^<]*<\\/rt>/g,'').replace(/<[^>]*>/g,''),res={},bad=[],show={};
const sp0=speak;let lastEl=null;speak=(t,el,a)=>{lastEl=el;sp0(t,el,a)};
const chk=(where,ok)=>{
  const r=R[cur.id],ty=qn.type,t=calls[calls.length-1],n=calls.length;const key=where+' '+COL.id+' '+ty+' '+(ok?'ok':'no');res[key]=(res[key]||0)+1;
  const html=FB.innerHTML;
  if(!t||/undefined|[()·a-zA-Z<>\\[\\]{}|]/.test(t))bad.push([key,r.g,t]);
  if(COL.id!=='g'&&!(/[vt]/.test(COL.id)&&(qn.ex||qn.conj))&&/[^ぁ-ヿ、ー]/.test(t))bad.push([key,r.g,'not kana',t]);
  if(/undefined|null/.test(html))bad.push([key,r.g,'html',strip(html).slice(0,200)]);
  if(qn.opts.length&&(new Set(qn.opts.map(String)).size!==4||qn.opts.length!==4))bad.push([key,r.g,'options',qn.opts.map(o=>strip(String(o))).join('|')]);
  if(!lastEl)bad.push([key,r.g,'no button',t]);
  if(!show[key]||Math.random()<.02)show[key]=r.g+'  SAYS '+t+'  LINE '+strip((html.match(/<p class="gfs">.*?<\\/p>/)||['(card)'])[0]);
};
const drive=(where,next)=>{ // answer the current question right or wrong, expect exactly one utterance
  const ok=Math.random()<.6,c0=calls.length;
  if(qn.build){const B=qn.build;if(B.free){const n=[...Array(B.tiles.length+1).keys()].find(n=>B.tiles.slice(0,n).join('')===B.ok[0]);if(n==null||new Set(B.tiles.slice(n)).size!==B.tiles.length-n)bad.push([where,'tiles',B.tiles.join('|'),B.ok[0]]);B.line=[...Array(n).keys()];if(!ok)B.line.reverse().push(n)}else B.line=ok?B.tiles.map((_,i)=>i):B.ord.slice();const good=B.ok.includes(B.line.map(i=>jpPlain(B.tiles[i])).join(''));qn.done=false;grade(good);if(calls.length!==c0+1)bad.push([where,'calls',calls.length-c0]);chk(where,good);return}
  const a=qn.ans!=null?qn.ans:qn.opts.indexOf(cur.id);choose(ok?a:(a+1)%qn.opts.length);if(calls.length!==c0+1)bad.push([where,qn.type,'calls',calls.length-c0]);chk(where,ok);
};
for(const c of(process.env.ONLY||'r,k,g,v,t').split(',')){setCol(c);const SS=JSON.stringify(S);
 for(const r of R)for(let k=0;k<6;k++){startPrac(r.id);let g=0;while(view!=='sum'&&g++<60){drive('practice');pNext()}}
 if(JSON.stringify(S)!==SS)bad.push([c,'practice changed the schedule']);prac=null;
 sess={Q:[],cards:new Set(),fin:new Set(),fresh:new Set(),fails:{},ans:0,ok:0};
 for(const r of R)for(let k=0;k<14;k++){cur={id:r.id,k:'q'};sess={Q:[],cards:new Set([r.id]),fin:new Set(),fresh:new Set(),fails:{},ans:0,ok:0};S[r.id]={n:3,ef:2.5,iv:6,due:today(),lp:0,ls:1,lt:''};ask();drive('review')}
}
sess=null;console.log('answers',Object.values(res).reduce((a,b)=>a+b,0),'bad',bad.length,JSON.stringify(bad.slice(0,8)));
console.log(Object.keys(show).sort().map(k=>k.padEnd(26)+show[k]).join(String.fromCharCode(10)));
setCol('k');qn={type:'mean'};console.log('KANJI '+R.map(r=>r.g+' '+mainRd(r).map(x=>x[0]+' '+x[1]+' '+x[2][0]).join(' / ')).join('  '));
console.log('RADICAL READ '+(()=>{setCol('r');qn={type:'read'};return R.filter(r=>RDG[r.id]).map(r=>r.g+' '+mainRd(r).map(x=>x[0]+' '+x[1]).join(' / ')).join('  ')})());
setCol('r');sess={fresh:new Set(),fails:{},cards:new Set(),fin:new Set(),Q:[]};{const L={},T={};for(const r of R)for(let k=0;k<20;k++){const q=cQueue(r.id);L[q.length]=(L[q.length]||0)+1;q.forEach(x=>T[x.type]=(T[x.type]||0)+1);const p=pickType(r.id);T['rev '+p]=(T['rev '+p]||0)+1}console.log('LEN',JSON.stringify(L),JSON.stringify(T))}for(const c of ['r','k','v','g','t']){setCol(c);rvHome();console.log('HOME',c,/id=.lis./.test(rv.innerHTML))}
// sound off: nothing is said, and the note shows once
setCol('k');sndb=true;sndOn=false;const c1=calls.length,t1=TOASTS.length;for(let k=0;k<5;k++){startPrac(k);const o=calls.length;choose(0)}console.log('off: said',calls.length-c1,'(listening questions aside) notes',TOASTS.slice(t1));
`;
src=src.replace(/build\(true\);render\(\);\n(?:if\(!placeT[^\n]*\n)?\}\s*$/,'build(true);render();\n'+test+'\n}');
globalThis.require=require;eval(src);
