/* ---------- N5 kanji grouped by radical ---------- */
let brDone=false;
const brRd=i=>{const r=COLS.k.R[i],d=COLS.k.RDG[i],km=KMAIN[r.g];return(km?km.split('|'):[d[0][0],d[1][0]].filter(Boolean)).map(x=>'<i class="'+(d[0].includes(x)?'kun':'on')+'">'+x+'</i>').join('')};
function brRow(i,g){
  const r=COLS.k.R[i],ps=BRK[i];
  return'<button class="brw" data-kan="'+i+'"><b class="mc">'+r.g+'</b><span class="bm">'+esc(r.m)+'</span><span class="bd">'+brRd(i)+'</span><span class="bc">'+(r.g===g?'<span class="bs">The radical itself</span>':'')+ps.map(p=>'<span class="bp'+(p[2]?' mn':'')+'"><b class="mc">'+p[0]+'</b>'+esc(p[1])+'</span>').join('')+'</span></button>';
}
function brDraw(){
  const K=COLS.k.R,rad=(g,v,m,ri,n)=>{const t=(ri>=0?img(RR[ri],1):'')+'<span class="bh"><b class="mc">'+g+(v?'<small>'+v+'</small>':'')+'</b><span>'+esc(m)+(ri>=0?'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>':'')+'</span></span>';
    /* the radical opens its own card; the count is only text */
    return'<div class="brh">'+(ri>=0?'<button class="brq" data-rad="'+ri+'" aria-label="'+esc(g+', '+m)+', open the radical card">'+t+'</button>':'<div class="brq">'+t+'</div>')+'<em>'+n+' kanji</em></div>'};
  $('brj').innerHTML=BRG.map((o,j)=>'<button data-j="g'+j+'"><b class="mc">'+o[0]+'</b>'+o[5].length+'</button>').join('')+'<button data-j="o">Used once</button><button data-j="a">On their own</button>';
  $('brb').innerHTML='<p class="bri">Every N5 kanji, listed under each radical you can see in it. Many are in more than one group. The red part is the main radical, the one dictionaries file the kanji under.</p>'+
    BRG.map((o,j)=>'<section class="brg" id="br-g'+j+'"><h3>'+rad(o[0],o[1],o[2],o[3],o[5].length)+'</h3><p class="brn">'+esc(o[4])+'</p><div class="brl">'+o[5].map(i=>brRow(i,o[0])).join('')+'</div></section>').join('')+
    '<section class="brg" id="br-o"><h3 class="brt">Used once</h3><p class="brn">Each of these radicals is in only one N5 kanji.</p><div class="bro">'+BRO.map(o=>'<button data-kan="'+o[3]+'" aria-label="'+esc(o[0]+', '+o[1]+', in '+K[o[3]].g+', '+K[o[3]].m)+'"><span><b class="mc">'+o[0]+'</b>'+esc(o[1])+'</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 7l5 5-5 5"/></svg><span><b class="mc">'+K[o[3]].g+'</b>'+esc(K[o[3]].m.split(',')[0].toLowerCase())+'</span></button>').join('')+'</div></section>'+
    '<section class="brg" id="br-a"><h3 class="brt">On their own</h3><p class="brn">These kanji are radicals themselves, and no other N5 kanji has them inside. Later ones do: 海 (sea) has 水 as 氵 on its left.</p><div class="bra">'+BRA.map(i=>'<button data-kan="'+i+'"><b class="mc">'+K[i].g+'</b><span>'+esc(K[i].m.split(',')[0].toLowerCase())+'</span></button>').join('')+'</div></section>';
  brDone=true;
}
function openBr(y){closeVm();closeCm();if(!brDone)brDraw();$('byr').classList.add('open');$('byr').scrollTop=y||0;if(!y)$('brj').scrollLeft=0;$('byr').focus({preventScroll:true})}
function closeBr(f){$('byr').classList.remove('open');if(f)cb.focus()}
/* open a card from the list; "Back to the list" returns to the same spot, and closing the list then shows the card that was up before */
function brCard(col,id){
  const y=$('byr').scrollTop,o=ret&&ret.pg!=null?ret:deck.length?{col:COL.id,c:deck[st.i].id,f:st.f,lo:st.lo}:{col:COL.id,c:0,f:'all',lo:false};
  closeBr();openCard(col,id,'back');ret={pg:y,col:o.col,c:o.c,f:o.f,lo:o.lo,tc:col,ti:id};posLine();
}
$('brx').onclick=()=>closeBr(1);$('cmbr').onclick=e=>{e.stopPropagation();openBr(0)};
$('brj').onclick=e=>{const b=e.target.closest('button');if(!b)return;const t=$('br-'+b.dataset.j),s=$('byr');s.scrollTo({top:s.scrollTop+t.getBoundingClientRect().top-$('brs').getBoundingClientRect().bottom-6,behavior:rm.matches?'auto':'smooth'})};
$('brb').onclick=e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.kan)brCard('k',+b.dataset.kan);else if(b.dataset.rad)brCard('r',+b.dataset.rad)};
