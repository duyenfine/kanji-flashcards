/* ---------- what a word's kanji are made of ---------- */
const wkLink=c=>c?(c[0]==='r'?' data-rad="':' data-kan="')+c.slice(1)+'"':'';
/* a chip with an outline opens a card */
const wkChip=(link,html,label,cls)=>'<'+(link?'button type="button"'+wkLink(link)+' aria-label="'+esc(label+', open its card')+'"':'span')+' class="chip'+(link?' rl':'')+(cls||'')+'">'+html+'</'+(link?'button':'span')+'>';
/* plain: on a card inside a review nothing is a button, so nothing leads away from it */
function vKan(r,plain){
  const ks=[...new Set(r.g)].filter(c=>WK[c]);if(!ks.length)return'';
  return'<div class="wk"><span class="lb">Kanji</span>'+ks.map(c=>{
    const[m,k,also,ro,own,ps]=WK[c],ki=plain?-1:k,g='<b class="mc">'+c+'</b>';
    return'<div class="wkr">'+(ki<0?'<span class="wkk">'+g+'</span>':'<button type="button" class="wkk rl" data-kan="'+ki+'" aria-label="'+esc(c+', '+m+', open the kanji card')+'">'+g+'</button>')+
      '<div class="wkm">'+esc(m)+(ks.length===1&&also?'<span>also read '+also+' '+ro+'</span>':'')+'</div><div class="wkp">'+
      (own==null?'':wkChip(plain?'':own,'A radical itself',c+', a radical itself',' rm'))+
      ps.map(([p,t,main,link])=>wkChip(plain?'':link,(main?'<small>Radical</small>':'')+'<b class="mc">'+p+'</b>'+esc(t),(main?'Radical ':'')+p+', '+t,main?' rm':'')).join('')+'</div></div>'}).join('')+'</div>';
}
