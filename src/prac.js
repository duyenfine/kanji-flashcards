let prac=null;
function pQueue(id){
  const r=R[id],sh=a=>shuffle(a.slice()),fills=sh(r.ex.concat(r.px)),builds=sh([r.b].concat(r.pb)),conjs=sh(r.cj),rest=[];
  const nc=Math.min(2,conjs.length),nl=tts&&SET.listen?1:0,nf=3+(2-nc)+(1-nl);
  for(let i=0;i<nf;i++)rest.push({type:'fill',ex:fills[i%fills.length]});
  for(let i=0;i<2;i++)rest.push({type:'build',b:builds[i]});
  for(let i=0;i<nc;i++)rest.push({type:'conj',c:conjs[i]});
  if(nl)rest.push({type:'listen',ex:fills[nf%fills.length]});
  rest.push({type:'pat'});
  let q,best=null,bs=99;
  for(let t=0;t<60;t++){q=shuffle(rest.slice());const k=q.filter((x,i)=>i&&x.type===q[i-1].type).length;if(k<bs){bs=k;best=q}if(!k)break}
  return[{type:'mean'}].concat(best);
}
function startPrac(id){
  prac={id,Q:COL.id==='g'?pQueue(id):cQueue(id),n:0,fin:0,ans:0,first:0,back:prac?prac.back:card.classList.contains('on')};prac.n=prac.Q.length;sess=null;
  if(!rv.classList.contains('open')){rv.classList.add('open');document.body.style.overflow='hidden'}
  pNext();
}
function pNext(){
  if(tts)try{tts.stop()}catch(e){}
  if(!prac.Q.length){pSum();return}
  cur={id:prac.id,k:'q'};{const sp=prac.Q.shift();if(COL.id==='g')gAsk(sp);else cAsk(sp)}rv.scrollTop=0;
  const f=rv.querySelector('.qc');if(f){f.tabIndex=-1;f.focus({preventScroll:true})}
}
function pGrade(ok){
  qn.done=true;prac.ans++;const sp=qn.spec;
  if(ok){prac.fin++;if(!sp.miss)prac.first++}else{sp.miss=1;prac.Q.splice(Math.min(3,prac.Q.length),0,sp)}
  const r=R[cur.id],g=COL.id==='g',gs=g?gSent():cSent();
  $('fb').innerHTML=(ok?'<div class="msg ok"><i>✓</i>'+(sp.miss?'Got it this time':'Correct')+(!g&&gs?'':'<span>'+esc(r.g)+' · '+esc(r.m)+(g?'':' · '+esc(qn.type==='read'?[RDG[r.id][0].join('、'),RDG[r.id][1].join('、')].filter(Boolean).join(' · '):r.k))+'</span>')+'</div>'+(gs?'<p class="gfs">'+gs+'</p>':''):
    '<div class="msg no"><i>✕</i>Not quite<span>It will come back in a moment</span></div>'+(gs?'<p class="gfs"><span class="lb">Answer</span>'+gs+'</p>':'')+(g?'<div class="gform gfm"><span class="lb">How to form it</span>'+esc(r.f)+'</div>':gs?'':compact(cur.id,0)))+
    '<button class="go" id="cont">Continue</button>';
  if(ok){const bar=rv.querySelector('.pb i'),lf=rv.querySelector('.left');if(bar)bar.style.width=(prac.fin/prac.n*100)+'%';if(lf)lf.textContent=(prac.n-prac.fin)+' left'}
  $('cont').focus({preventScroll:true});if(!ok)$('fb').scrollIntoView({behavior:rm.matches?'auto':'smooth',block:'start'});
}
function pSum(){
  view='sum';const r=R[prac.id],acc=prac.ans?Math.round(prac.n/prac.ans*100):0;
  rv.innerHTML='<div class="rw">'+head('Practice')+'<div class="paper hero"><div class="psg mc'+(COL.id==='g'?'':' psk')+'">'+patH(r.g)+'</div><p style="margin:4px 0 0">'+esc(r.m)+'</p>'+
   '<div class="sumg"><div class="tile"><b>'+prac.first+' of '+prac.n+'</b><span>right first time</span></div><div class="tile"><b>'+acc+'%</b><span>accuracy</span></div></div>'+
   '<p class="pnote">Practice doesn’t change your review schedule.</p><button class="go" id="pagain">Practice again</button><button class="ghost" id="pdone">Back to the card</button></div></div>';
  rv.scrollTop=0;$('pagain').focus();
}
