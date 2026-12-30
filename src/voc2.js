/* ---------- N5 words: cards ---------- */
const sen=()=>COL.id==='g'||COL.id==='v';
const N5K=new Set(KR.map(r=>r.g)),hasK=t=>/[\u4e00-\u9fff]/.test(t),allN5=r=>hasK(r.g)&&[...r.g].every(c=>!hasK(c)||N5K.has(c));
/* furigana only over kanji that aren't among the 80 N5 ones */
const rbq=m=>esc(m).replace(/\{([^|}]+)\|([^}]+)\}/g,(a,b,c)=>[...b].every(x=>N5K.has(x))?b:'<ruby>'+b+'<rt>'+c+'</rt></ruby>');
const vFront=r=>'<div class="art">'+img(r)+'</div><div class="gl gpat mc" style="--gs:'+gsz(r.g)+'px">'+esc(r.g)+'</div><div class="hint">Tap to turn · swipe for next</div>';
const vForms=r=>r.fm.length?'<div class="vfm">'+r.fm.map(f=>'<button class="exb vfb" type="button" data-say="'+esc(jpPlain(f[1]))+'" aria-label="'+esc(f[0]+': '+jpPlain(f[1]))+'">'+KS+'<span class="lb">'+esc(f[0])+'</span><b class="mc">'+rbx(f[1])+'</b></button>').join('')+'</div>':'';
const vKan=(r,plain)=>r.kj.length?'<div class="pts vkj"><span class="lb">Kanji card'+(r.kj.length>1?'s':'')+'</span><div class="chips">'+r.kj.map(c=>{const k=KR[COLS.k.gi[c]];return'<'+(plain?'span':'button type="button" data-kan="'+k.id+'"')+' class="chip rl"><b class="mc">'+c+'</b>'+esc(k.m.split(/,| ·/)[0].toLowerCase())+'</'+(plain?'span':'button')+'>'}).join('')+'</div></div>':'';
const vBack=(r,n)=>'<div class="gtop"><div class="gpb mc vw" style="--vs:'+Math.min(32,Math.floor(262/[...r.g].length))+'px">'+rbx(r.mk)+sayBtn(bare(r.k),'Play the word')+'</div><div class="mn mc">'+esc(r.m)+'</div><div class="vro">'+r.ro+'<span>'+r.p+'</span></div></div>'+vForms(r)+(r.mn?'<div class="memo gmemo"><p>'+esc(r.mn)+'</p></div>':'')+gExs(r,n)+(n===0?'':vKan(r));
/* ---------- N5 words: questions ---------- */
const DAK={か:'が',き:'ぎ',く:'ぐ',け:'げ',こ:'ご',さ:'ざ',し:'じ',す:'ず',せ:'ぜ',そ:'ぞ',た:'だ',て:'で',と:'ど',は:'ば',ひ:'び',ふ:'ぶ',へ:'べ',ほ:'ぼ',カ:'ガ',コ:'ゴ',タ:'ダ',テ:'デ',ト:'ド',ハ:'パ',ス:'ズ',シ:'ツ',ツ:'シ',ン:'ソ',ヒ:'ピ',バ:'パ',デ:'テ',パ:'バ',ビ:'ピ',タ:'ダ'};
Object.entries(DAK).forEach(([a,b])=>{if(!DAK[b])DAK[b]=a});
function kTiles(r){
  const t=r.k.match(/[ぁ-ゖァ-ヺ][ゃゅょャュョァィゥェォ]?|ー/g),kat=/^[ァ-ヺー]+$/.test(r.k),want=t.length<=2?4:t.length<=4?3:2,out=[],add=x=>{if(x&&out.length<want&&!t.includes(x)&&!out.includes(x))out.push(x)};
  shuffle(t.slice()).slice(0,want-1).forEach(x=>add(DAK[x[0]]&&DAK[x[0]]+x.slice(1)));
  shuffle([...(kat?'ーッンイルラスト':'うっいんおまなりき')]).forEach(add);return{t,extra:out};
}
function kNear(r){
  const seen=new Set([r.k]),out=[];
  R.filter(q=>q.id!==r.id&&hasK(q.g)).map(q=>[-Math.abs(q.k.length-r.k.length)*1.2+(q.k.slice(-1)===r.k.slice(-1)?1:0)+(q.k[0]===r.k[0]?1:0)+(q.L===r.L?.6:0)+(q.p===r.p?.8:0)+Math.random()*1.4,q]).sort((a,b)=>b[0]-a[0]).forEach(([,q])=>{if(out.length<3&&!seen.has(q.k)){seen.add(q.k);out.push(q)}});
  return out;
}
function vAsk(spec){
  view='sess';const id=cur.id,r=R[id],type=spec?spec.type:pickType(id),pk=a=>a[Math.random()*a.length|0],q=t=>'<p class="q">'+t+'</p>',mc=t=>'<span class="mc gop">'+t+'</span>';
  const word=m=>'<div class="gq mc" style="--gs:'+Math.min(64,gsz(r.g))+'px">'+m+'</div>',far=f=>gOthers(id,3,x=>!r.x.includes(x.id)&&x.m!==r.m&&(!f||f(x)));
  let prompt,opts=[],ans=null,ex=null,said=null,build=null,conj=null;
  const pick=(o,a,lab)=>{shuffle(o);ans=o.indexOf(a);opts=o.map(lab)};
  if(type==='fill'||type==='hear')ex=spec&&spec.ex||pk(r.ex);
  if(type==='mean'){prompt=q('What does this '+(r.p==='phrase'?'phrase':'word')+' mean?')+word(rbq(r.mk));pick([r].concat(far()),r,x=>esc(x.m))}
  else if(type==='pat'){prompt=q('How do you say')+'<div class="mean">'+esc(r.m)+'</div>';pick([r].concat(far()),r,x=>mc(rbq(x.mk)))}
  else if(type==='read'){prompt=q('How do you read this word?')+word(esc(r.g));pick([r].concat(kNear(r)),r,x=>mc(x.k))}
  else if(type==='listen'){said=bare(r.k);prompt=q('Listen. What does this word mean?')+'<button class="spk" id="spk" aria-label="Play the word again">'+SPKB+'</button>';pick([r].concat(far(x=>x.k!==r.k)),r,x=>esc(x.m))}
  else if(type==='hear'){said=jpPlain(ex[0]);prompt=q('Listen. What does it mean?')+'<button class="spk" id="spk" aria-label="Play the sentence again">'+SPKB+'</button>';const o=[ex[1]];for(const x of gOthers(id,12)){const t=pk(x.ex)[1];if(!o.includes(t))o.push(t);if(o.length===4)break}pick(o,ex[1],esc)}
  else if(type==='fill'){const a=ex[0].match(/\[([^\]]*)\]/)[1];prompt=q('Fill in the blank')+'<div class="gsent mc">'+rbBlank(ex[0])+'</div><p class="gen">'+esc(ex[1])+'</p>';pick([a].concat(shuffle(ex[2].slice()).slice(0,3)),a,x=>mc(rbx(x)))}
  else if(type==='conj'){conj=spec&&spec.c||pk(r.cj);prompt=q('Change the form')+'<div class="gq mc" style="--gs:'+Math.min(52,gsz(r.g))+'px">'+rbx(conj[0])+'</div><div class="gneed">'+esc(conj[1])+'</div>';pick([conj[2]].concat(conj[3]),conj[2],x=>mc(rbx(x)))}
  else{const K=kTiles(r),tiles=K.t.concat(K.extra);build={src:[r.mk,r.m],tiles,ord:shuffle(tiles.map((t,i)=>i)),line:[],ok:[r.k],free:true};prompt=q('Spell it in kana')+(hasK(r.g)?'<div class="gq mc" style="--gs:'+Math.min(48,gsz(r.g))+'px">'+esc(r.g)+'</div>':'')+'<div class="mean gbe">'+esc(r.m)+'</div><div class="bline mc" id="bline" aria-label="Your spelling"></div>'}
  qn={type,opts,ans,ex,said,build,conj,spec:spec||null,t0:performance.now(),done:false};
  rv.innerHTML='<div class="rw">'+pbar()+'<div class="paper qc">'+QS+prompt+'</div>'+(build?'<div class="bpool" id="bpool">'+build.ord.map(i=>'<button class="tl mc" data-t="'+i+'">'+build.tiles[i]+'</button>').join('')+'</div><button class="go" id="bchk" disabled>Check</button>':'<div class="ops" id="ops">'+opts.map((h,i)=>'<button class="op" data-i="'+i+'"><kbd>'+(i+1)+'</kbd>'+h+'</button>').join('')+'</div>')+'<div class="fb" id="fb"></div></div>';
  if(said)say();
}
function vQueue(id){
  const r=R[id],li=tts&&SET.listen,q=[{type:'pat'},{type:'spell'},{type:'fill',ex:r.ex[0]},{type:'fill',ex:r.ex[1]}];
  if(allN5(r))q.push({type:'read'});if(li)q.push({type:'listen'},{type:'hear',ex:shuffle(r.ex.slice())[0]});
  r.cj.forEach(c=>q.push({type:'conj',c}));
  for(const t of['spell','pat'])if(q.length<6)q.push({type:t});
  return[{type:'mean'}].concat(order(q));
}
/* the line under an answer: the sentence or form that was asked, then the word itself */
function vSent(){
  const r=R[cur.id];
  if(qn.ex||qn.conj)return gSent()+'<span class="wp"><i class="mc">'+esc(r.g)+'</i> '+(hasK(r.g)?r.k+' · ':'')+r.ro+' · '+esc(r.m)+'</span>';
  return'<b class="mc">'+rbx(r.mk)+sayBtn(bare(r.k),'Play the word')+'</b>'+r.ro+' · '+esc(r.m);
}
function openKan(ki){setCol('k');st.f='all';st.lo=false;build();st.i=Math.max(0,deck.findIndex(r=>r.id===ki));save();render();card.focus({preventScroll:true})}
