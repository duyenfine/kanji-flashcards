/* ---------- phone & tech words: how a word looks on a screen ---------- */
const tmk=t=>esc(t).replace(/\[([^\]]*)\]/g,'<mark>$1</mark>');
function mockH(r){
  const[k,it,cap]=r.u,bad=t=>t.endsWith('!'),tx=t=>tmk(t.replace(/!$/,'')),one=(t,c)=>'<span class="'+c+(bad(t)?' bad':'')+'">'+tx(t)+'</span>',lens='<svg viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.2"/><path d="M15.2 15.2L20 20"/></svg>';let h='';
  if(k==='rw')h=it.map(t=>{const j=t.lastIndexOf(':'),v=t.slice(j+1);return'<div class="mr"><span>'+tx(t.slice(0,j))+'</span>'+(v==='>'?'<svg viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></svg>':v==='0'||v==='1'?'<i class="msw'+(v==='1'?' on':'')+'"></i>':'<em>'+tx(v)+'</em>')+'</div>'}).join('');
  else if(k==='ic')h=it.map(t=>{const w=t.replace(/[\[\]]/g,''),x=XR.find(q=>q.g===w);return'<span class="mi">'+img(x,1)+'<b>'+tx(t)+'</b></span>'}).join('');
  else if(k==='al')h='<p>'+tx(it[0])+'</p><div class="mab">'+it.slice(1).map(t=>one(t,'')).join('')+'</div>';
  else if(k==='br')h=it.map((t,i)=>one(t,i===1?'mt':'')).join('');
  else if(k==='st')h='<i class="mico mc" aria-hidden="true">漢</i><b>'+tx(it[0])+'</b>'+one(it[1],'mget');
  else if(k==='sr')h=lens+one(it[0],'');
  else if(k==='sl')h=one(it[0],'')+'<i class="mtr"></i>';
  else if(k==='pw')h='<i class="mkn"><svg viewBox="0 0 24 24"><path d="M12 4v8M7.5 7a7 7 0 1 0 9 0"/></svg></i>'+one(it[0],'');
  else h=it.map(t=>one(t,'')).join('');
  return'<div class="mock m-'+k+'" lang="ja" role="img" aria-label="'+esc(cap)+'"><div class="mb" aria-hidden="true">'+h+'</div></div>';
}
const tSeen=r=>r.u?'<div class="mkw"><span class="lb">On your phone</span>'+mockH(r)+'<p>'+esc(r.u[2])+'</p></div>':'';
/* words too general to be a fair wrong answer when the question describes a situation */
const TGEN=new Set(['アプリ','スマホ','パソコン','設定','画面','インターネット','サイト','オン','オフ']);
const tRead=r=>/^[\u4e00-\u9fff]+$/.test(r.g);
function tQueue(id){
  const r=R[id],li=tts&&SET.listen,q=[{type:'pat'},{type:'tap'},{type:'fill',ex:r.ex[0]},{type:'fill',ex:r.ex[1]},{type:tRead(r)?'read':'spell'}];
  if(r.u&&r.u[0]!=='ic')q.push({type:'seen'});
  if(li)q.push({type:'listen'},{type:'hear',ex:shuffle(r.ex.slice())[0]});
  r.cj.forEach(c=>q.push({type:'conj',c}));
  if(q.length<6)q.push({type:'spell'});
  if(q.length<6)q.push({type:'pat'});
  return[{type:'mean'}].concat(order(q));
}
