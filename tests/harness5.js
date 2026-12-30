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
const strip=x=>x.replace(/<[^>]*>/g,'');
const out={};const samples=[];
// curated parts: both parts must be in the breakdown, and the kanji must be an example on that card
const pb=[];for(const [g,k,a] of PARTQ){const r=RR[RGI[g]];if(!r)pb.push(g+'?');else{if(!r.ex.some(e=>e[0]===k))pb.push(g+k+' not an example');if(RGI[a]==null)pb.push(a+' no card');else{if(!(COMP[k]||[]).includes(RGI[a]))pb.push(g+k+a+' part missing');if(!(COMP[k]||[]).includes(r.id))pb.push(g+k+' self missing')}}}
out.partData=pb;out.parts=PARTQ.length;
for(const c of ['r','k'])for(const listen of [true,false]){
  setCol(c);SET.listen=listen;
  const S0=JSON.stringify(S),types={},len={},bad=[];let adj=0,n=0,distinct=0;
  for(const r of R){const sig=new Set();for(let k=0;k<25;k++){
    startPrac(r.id);len[prac.n]=(len[prac.n]||0)+1;let g=0,last='';
    const miss=k%2;const seen=new Set();
    while(view!=='sum'&&g++<60){n++;
      const q=qn,sp=q.spec;types[q.type]=(types[q.type]||0)+1;if(q.type===last&&!miss)adj++;last=q.type;
      const o=q.opts.map(strip);sig.add(q.type+(sp.w?sp.w[0]:sp.e?sp.e[0]:''));
      if(o.length!==4||new Set(o).size!==4||q.ans<0||q.ans>3||o.some(x=>!x||x.includes('undefined')))bad.push([r.g,q.type,q.ans,o.join('|')]);
      if(q.type==='has'){o.forEach((x,i)=>{if(inK(x,r)!==(i===q.ans)&&i!==q.ans)bad.push([r.g,'has',x])})}
      if(q.type==='odd'&&inK(o[q.ans],r))bad.push([r.g,'odd',o[q.ans]]);
      if(cSent().includes('undefined'))bad.push([r.g,'sent',q.type]);
      if(Math.random()<.06)samples.push([c,r.g,q.type,sp.w?sp.w[0]:sp.e?sp.e[0]:'',o[q.ans],o.filter((x,i)=>i!==q.ans).join(' | ')]);
      const wrong=miss&&!seen.has(sp);seen.add(sp);choose(wrong?(q.ans+1)%4:q.ans);pNext();
    }
    if(view!=='sum'||prac.fin!==prac.n||prac.first!==(miss?0:prac.n))bad.push([r.g,'end',prac.fin,prac.n,prac.first]);
  }distinct+=sig.size}
  out[c+(listen?'':'-nolisten')]={n,types,len,adj,avgDistinct:(distinct/R.length).toFixed(1),srsSame:JSON.stringify(S)===S0,nbad:bad.length,bad:bad.slice(0,12)};
}
console.log(JSON.stringify(out,null,1));
require('fs').writeFileSync(__dirname+'/../build/samples.json',JSON.stringify(samples));
setCol('r');
require('fs').writeFileSync(__dirname+'/../build/excluded.txt',R.filter(r=>!SMALLR.includes(r.g)).map(r=>r.g+(r.v?'/'+r.v:'')+'  IN '+EXK.filter(e=>inK(e[0],r)).map(e=>e[0]).join('')).join(String.fromCharCode(10))+String.fromCharCode(10)+'ALL '+EXK.map(e=>e[0]).join(''));
`;
src=src.replace(/build\(true\);render\(\);\n(?:if\(!placeT[^\n]*\n)?\}\s*$/,'build(true);render();\n'+test+'\n}');
globalThis.require=require;eval(src);
