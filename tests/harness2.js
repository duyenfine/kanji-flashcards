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
const ans=(ok,fast)=>{ // answer current quiz: pick right or a wrong option
  if(cur.k==='i'){sess.Q.splice(Math.min(3,sess.Q.length),0,{id:cur.id,k:'q'});next();return}
  const i=ok?qn.opts.indexOf(cur.id):qn.opts.findIndex(c=>c!==cur.id);
  if(fast===false)qn.t0-=10000;
  choose(i);next();
};
const run=(policy)=>{startSession();let guard=0;while(sess&&guard++<500){if(view==='sum')break;const okk=policy(cur);ans(okk,true)}};
if(process.env.COLX)setCol(process.env.COLX);const out={col:COL.id,n:R.length};
let x=stats();out.start={due:x.due,nl:x.nl};
run(()=>true);
out.day0=Object.entries(S).map(([k,s])=>R[k].g+':'+s.iv+'/'+(s.due-today())).join(' ');
x=stats();out.after0={due:x.due,nl:x.nl,streak:x.streak,acc:x.acc,lrn:x.lrn};
__adv(1);x=stats();out.day1={due:x.due,nl:x.nl,streak:x.streak};
// day1: fail 水 once, rest correct
let failed=false;
run(c=>{if(R[c.id].g===(COL.id==='r'?'水':'一')&&!failed&&c.k==='q'){failed=true;return false}return true});
out.day1after=(COL.id==='r'?['水','人','手']:['一','人','日']).map(g=>{const s=S[COL.gi[g]];return g+' iv'+s.iv+' ef'+s.ef.toFixed(2)+' lp'+s.lp+' due+'+(s.due-today())}).join(' | ');
x=stats();out.after1={due:x.due,nl:x.nl,streak:x.streak,acc:x.acc,fc:x.fc.join(',')};
// skip ahead a few cycles answering all correct
for(let d=0;d<60;d++){__adv(1);run(()=>true)}
x=stats();out.after60={mat:x.mat,lrn:x.lrn,fresh:x.fresh,streak:x.streak,acc:x.acc,fc:x.fc.join(',')};
out.sample=(COL.id==='r'?['水','人','手','木']:['一','人','日','木']).map(g=>{const s=S[COL.gi[g]];return g+' iv'+s.iv+' n'+s.n+' ef'+s.ef.toFixed(2)}).join(' | ');
// seeded known card
if(COL.id==='r'){known.add(COL.gi['里']);delete S[COL.gi['里']];x=stats();out.seedDue=stOf(COL.gi['里']).due===today();}
// question types used + distractor sanity for find questions
const types={};let badFind=0,dup=0;
for(let k=0;k<400;k++){const id=(Math.random()*R.length)|0;sess={Q:[],cards:new Set([id]),fresh:new Set(),fin:new Set(),fails:{},ans:0,ok:0};S[id]=S[id]||{n:3,ef:2.5,iv:10,due:today(),lp:0,ls:1,lt:''};cur={id,k:'q'};ask();types[qn.type]=(types[qn.type]||0)+1;
 if(qn.opts.length!==4||new Set(qn.opts).size!==4)dup++;
 if(qn.type==='find'){const inK=new Set(COMP[qn.kanji]);if(qn.opts.filter(c=>inK.has(c)).length!==1)badFind++}}
out.types=types;out.badFind=badFind;out.dupOpts=dup;
console.log(JSON.stringify(out,null,1));
`;
src=src.replace(/build\(true\);render\(\);\n(?:if\(!placeT[^\n]*\n)?\}\s*$/,'build(true);render();\n'+test+'\n}');
eval(src);
