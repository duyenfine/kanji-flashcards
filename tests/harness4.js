global.innerWidth=440;global.innerHeight=846;
global.cancelAnimationFrame=()=>{};global.requestAnimationFrame=()=>0;
const fs=require('fs');
let src=fs.readFileSync(__dirname+'/../build/app.js','utf8');
const mk=()=>new Proxy(function(){},{get:(t,k)=>{if(k==='classList')return{add(){},remove(){},toggle(){},contains:()=>false};if(k==='style'||k==='dataset')return t[k]||(t[k]={});if(k==='querySelectorAll')return()=>[];if(k in t)return t[k];if(k===Symbol.toPrimitive)return()=>'';return mk()},set:(t,k,v)=>{t[k]=v;return true},apply:()=>mk()});
global.document={getElementById:()=>mk(),addEventListener(){},querySelectorAll:()=>[],body:{style:{},classList:{toggle(){},add(){},remove(){},contains:()=>false}},fonts:null};
global.matchMedia=()=>({matches:true});
const store={};global.localStorage={getItem:k=>store[k]??null,setItem:(k,v)=>{store[k]=v}};
global.Image=function(){};
let OFF=0;const RealNow=Date.now;Date.now=()=>RealNow()+OFF;
global.__adv=d=>{OFF+=d*864e5};
global.window={};global.addEventListener=()=>{};
const test=`
tts={speak:()=>Promise.resolve(),stop(){},onState(){}};
const ans=(ok)=>{
  if(cur.k==='i'){sess.Q.splice(Math.min(3,sess.Q.length),0,{id:cur.id,k:'q'});next();return}
  if(qn.build){qn.build.line=ok?qn.build.tiles.map((t,i)=>i):qn.build.ord.slice();grade(ok?qn.build.ok.includes(qn.build.line.map(i=>jpPlain(qn.build.tiles[i])).join('')):false);next();return}
  choose(ok?qn.ans:(qn.ans+1)%4);next();
};
const run=(policy)=>{startSession();let guard=0;while(sess&&guard++<500){if(view==='sum')break;ans(policy(cur))}};
setCol('g');const out={col:COL.id,n:R.length,np:SET.np};
let x=stats();out.start={due:x.due,nl:x.nl};
run(()=>true);
out.day0=Object.entries(S).map(([k,s])=>R[k].g+':'+s.iv).join(' ');
__adv(1);let failed=false;
run(c=>{if(c.id===0&&!failed&&c.k==='q'){failed=true;return false}return true});
x=stats();out.after1={due:x.due,nl:x.nl,streak:x.streak,acc:x.acc,fc:x.fc.join(',')};
for(let d=0;d<90;d++){__adv(1);run(()=>true)}
x=stats();out.after90={mat:x.mat,lrn:x.lrn,fresh:x.fresh,streak:x.streak,acc:x.acc};
// every type for every point
const types={},bad=[];
const forced=['mean','pat','fill','conj','listen','build'];
for(const id of R.map(r=>r.id)){for(const ty of forced){
  if(ty==='conj'&&!R[id].cj.length)continue;
  for(let rep=0;rep<6;rep++){
  sess={Q:[],cards:new Set([id]),fresh:new Set(),fin:new Set(),fails:{},ans:0,ok:0};S[id]={n:3,ef:2.5,iv:10,due:today(),lp:0,ls:1,lt:''};cur={id,k:'q'};
  const real=pickType;pickType=()=>ty;gAsk();pickType=real;
  types[qn.type]=(types[qn.type]||0)+1;
  if(qn.build){const B=qn.build;if(B.ord.every((v,i)=>v===i))bad.push([id,ty,'unshuffled']);if(!B.ok.includes(B.tiles.map(t=>jpPlain(t)).join('')))bad.push([id,ty,'order']);continue}
  if(qn.opts.length!==4||new Set(qn.opts).size!==4||qn.ans<0||qn.ans>3)bad.push([id,ty,qn.opts.length,qn.ans,qn.opts.join('|')]);
  }}}
// pickType mix for reviewed items
const mix={};for(let k=0;k<3000;k++){const id=(Math.random()*R.length)|0;sess={Q:[],cards:new Set([id]),fresh:new Set(),fin:new Set(),fails:{},ans:0,ok:0};S[id]={n:3,ef:2.5,iv:10,due:today(),lp:0,ls:1,lt:['fill','build','mean','conj',''][k%5]};const t=pickType(id);mix[t]=(mix[t]||0)+1}

// practice mode
const snap=JSON.stringify(S),store0=JSON.stringify(Object.keys(localStorage));
const pbad=[],ptypes={},plen={};let pq=0;
const pans=(ok)=>{
  if(qn.build){qn.build.line=ok?qn.build.tiles.map((t,i)=>i):qn.build.ord.slice();grade(ok?qn.build.ok.includes(qn.build.line.map(i=>jpPlain(qn.build.tiles[i])).join('')):false);return}
  choose(ok?qn.ans:(qn.ans+1)%4);
};
for(const r of R){for(const miss of [false,true]){
  startPrac(r.id);plen[prac.n]=(plen[prac.n]||0)+1;let g=0,seen=new Set();
  while(view!=='sum'&&g++<60){
    pq++;ptypes[qn.type]=(ptypes[qn.type]||0)+1;
    if(qn.build){const B=qn.build;if(B.ord.every((v,i)=>v===i))pbad.push([r.id,'unshuffled']);if(!B.ok.includes(B.tiles.map(t=>jpPlain(t)).join('')))pbad.push([r.id,'order',B.src[0]])}
    else if(qn.opts.length!==4||new Set(qn.opts).size!==4||qn.ans<0||qn.ans>3)pbad.push([r.id,qn.type,qn.opts.join('|')]);
    const sp=qn.spec,wrong=miss&&!seen.has(sp);seen.add(sp);
    pans(!wrong);pNext();
  }
  if(view!=='sum')pbad.push([r.id,'no end']);
  if(prac.fin!==prac.n)pbad.push([r.id,'fin',prac.fin,prac.n]);
  if(prac.first!==(miss?0:prac.n))pbad.push([r.id,'first',prac.first]);
  if(prac.ans!==(miss?2:1)*prac.n)pbad.push([r.id,'ans',prac.ans]);
}}
// every new sentence on its own, as fill and listen, every new word-order item
for(const r of R){
  for(const ex of r.px)for(const ty of ['fill','listen']){prac={id:r.id,Q:[],n:1,fin:0,ans:0,first:0};cur={id:r.id,k:'q'};gAsk({type:ty,ex});if(qn.opts.length!==4||new Set(qn.opts).size!==4||qn.ans<0)pbad.push([r.id,ty,ex[0],qn.opts.join('|')])}
  for(const b of r.pb){prac={id:r.id,Q:[],n:1,fin:0,ans:0,first:0};cur={id:r.id,k:'q'};gAsk({type:'build',b});const B=qn.build;if(!B.ok.includes(B.tiles.map(t=>jpPlain(t)).join('')))pbad.push([r.id,'pb order',b[0]])}
}
prac=null;
out.prac={questions:pq,types:ptypes,lengths:plen,srsUnchanged:JSON.stringify(S)===snap,storeKeysUnchanged:JSON.stringify(Object.keys(localStorage))===store0,nbad:pbad.length,bad:pbad.slice(0,20)};
out.types=types;out.mix=mix;out.bad=bad.slice(0,20);out.nbad=bad.length;
console.log(JSON.stringify(out,null,1));
`;
src=src.replace(/build\(true\);render\(\);\n(?:if\(!placeT[^\n]*\n)?\}\s*$/,'build(true);render();\n'+test+'\n}');
eval(src);
