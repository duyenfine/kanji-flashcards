/* ---------- search: page ---------- */
$('srb').onclick=openFind;$('srcl').onclick=()=>closeFind(1);
$('sq').addEventListener('input',()=>{cap={};showFind();$('srch').scrollTop=0});
$('sqx').onclick=()=>{$('sq').value='';showFind();$('sq').focus()};
$('sq').addEventListener('keydown',e=>{if(e.key!=='Enter'||e.isComposing||e.keyCode===229)return;e.preventDefault();const b=$('srr').querySelectorAll('.srw');if(b.length===1)b[0].click();else $('sq').blur()});
/* scrolling the list puts the keyboard away */
$('srr').addEventListener('touchmove',()=>{if(document.activeElement===$('sq'))$('sq').blur()},{passive:true});
$('srr').addEventListener('click',e=>{
  const b=e.target.closest('button');if(!b)return;
  if(b.dataset.try){$('sq').value=b.dataset.try;showFind();return}
  if(b.dataset.more){const X=COLS[b.dataset.more];cap[X.id]=(cap[X.id]||(X===COL?30:5))+30;const y=$('srch').scrollTop;showFind();$('srch').scrollTop=y;return}
  if(b.dataset.id){closeFind();openCard(b.dataset.col,+b.dataset.id,'back')}
});
