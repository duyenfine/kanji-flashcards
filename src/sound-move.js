/* ---------- a place for the sound button, chosen by dragging ----------
   The app draws the button and takes the touches on it, so the page can't be dragged by it. Here a marker is dragged
   instead, and the app is then asked for that spot on every screen. It allows only the top and the foot of the screen;
   within that, the spots that cover no button of the page are offered. The choice is kept on this device. */
let sndU=null,sndMv=false;
try{const u=JSON.parse(localStorage.getItem('kr-sndpos'));if(u&&(u.q||u.y>0&&[u.c,u.l,u.r].some(v=>typeof v==='number')))sndU=u}catch(e){}
/* spots for the button's centre: [left, top, right, bottom], and 1 for the end of the filter row */
function sndZones(){
  const W=innerWidth,H=innerHeight,s=sndSafe(),c=document.querySelector('.cdw').getBoundingClientRect(),L=c.left,R=c.right,p=sndSpot(),foot=H-102-s;
  const y=c.bottom>H||c.bottom-26<foot?foot+2:Math.min(c.bottom-26,H-26-s),z=[[L+28,y,R-30,y],[p.left+18,p.top+18,p.left+18,p.top+18,1]];
  if(L>=60)z.push([26,y,L-32,H-26-s]);
  if(W-R>=60)z.push([R+32,y,W-26,Math.max(y,H-88-s)]); /* Claude's own chat button is in that corner on an iPad */
  const h=W/2-318;if(h>=40)z.push([26,80,h,100],[W-h,80,W-26,100]);
  return z;
}
function sndFit(x,y){
  let b=null;for(const z of sndZones()){const X=Math.max(z[0],Math.min(z[2],x)),Y=Math.max(z[1],Math.min(z[3],y)),d=Math.hypot(X-x,Y-y);if(!b||d<b.d)b={x:X,y:Y,q:!!z[4],d,z}}
  return b;
}
/* kept as a share of the card's width, or as a distance from the side of the screen, so that it holds when the screen turns */
function sndKeep(f){
  const c=document.querySelector('.cdw').getBoundingClientRect(),m=c.left+c.width/2,low=f.y>innerHeight/2,o={low,y:Math.round(low?innerHeight-f.y:f.y)};
  if(f.q)return{q:1};
  if(f.x>=c.left&&f.x<=c.right)o.c=+((f.x-m)/(c.width/2)).toFixed(3);else if(f.x<m)o.l=Math.round(f.x);else o.r=Math.round(innerWidth-f.x);
  return o;
}
function sndPos(){
  if(!sndU)return null;if(sndU.q){const p=sndSpot();return{x:p.left+18,y:p.top+18,q:true}}
  const c=document.querySelector('.cdw').getBoundingClientRect(),y=sndU.low?innerHeight-sndU.y:sndU.y;
  return sndFit(sndU.c!=null?c.left+c.width/2+sndU.c*c.width/2:sndU.l!=null?sndU.l:innerWidth-(sndU.r||0),y||0);
}
function sndSave(){try{if(sndU)localStorage.setItem('kr-sndpos',JSON.stringify(sndU));else localStorage.removeItem('kr-sndpos')}catch(e){}}
(()=>{
  const box=$('sndm'),mk=$('sndmk'),zs=$('sndzs');let was=false,at=null,grab=null;
  const put=(x,y,fly)=>{mk.classList.toggle('fly',!!fly);mk.style.left=x+'px';mk.style.top=y+'px'};
  const near=f=>{const z=sndZones();[...zs.children].forEach((e,i)=>e.classList.toggle('near',!!f&&z[i]&&f.z.every((v,k)=>v===z[i][k])))};
  const draw=()=>{zs.innerHTML=sndZones().map(z=>'<i style="left:'+(z[0]-23)+'px;top:'+(z[1]-23)+'px;width:'+(z[2]-z[0]+46)+'px;height:'+(z[3]-z[1]+46)+'px"></i>').join('')};
  const drop=(x,y)=>{at=sndFit(x,y);put(at.x,at.y,1);near(at);sndU=sndKeep(at);sndSave()};
  const start=()=>{
    const U=sndPos(),s=$('snd').getBoundingClientRect();was=sndOn;
    if(sndOn&&tts&&tts.mute)tts.mute().catch(()=>{}); /* while sound is on the app leaves the button where it is */
    closeVm();sndMv=true;box.classList.add('open');draw();at=U||sndFit(s.left+18,s.top+18);at=sndFit(at.x,at.y);put(at.x,at.y);near(at);sndPlace();mk.focus({preventScroll:true});
  };
  const end=()=>{if(!sndMv)return;sndMv=false;grab=null;box.classList.remove('open');sndPlace();vb.focus({preventScroll:true});setTimeout(()=>{if(was&&!sndOn)toast('Sound is off now. Tap the speaker button to turn it back on.')},250)};
  $('sndmv').onclick=start;$('sndmd').onclick=end;
  $('sndmr').onclick=()=>{sndU=null;sndSave();end()};
  mk.addEventListener('pointerdown',e=>{e.preventDefault();const r=mk.getBoundingClientRect();grab={dx:r.left+r.width/2-e.clientX,dy:r.top+r.height/2-e.clientY};mk.classList.add('held');try{mk.setPointerCapture(e.pointerId)}catch(x){}});
  mk.addEventListener('pointermove',e=>{if(!grab)return;const x=Math.max(26,Math.min(innerWidth-26,e.clientX+grab.dx)),y=Math.max(26,Math.min(innerHeight-26,e.clientY+grab.dy));put(x,y);near(sndFit(x,y))});
  const up=e=>{if(!grab)return;const x=parseFloat(mk.style.left),y=parseFloat(mk.style.top);grab=null;mk.classList.remove('held');drop(x,y)};
  mk.addEventListener('pointerup',up);mk.addEventListener('pointercancel',up);
  mk.addEventListener('keydown',e=>{const k={ArrowLeft:[-12,0],ArrowRight:[12,0],ArrowUp:[0,-innerHeight],ArrowDown:[0,innerHeight]}[e.key];if(k){e.preventDefault();drop(at.x+k[0],at.y+k[1])}});
  box.addEventListener('keydown',e=>{if(e.key==='Escape'){e.preventDefault();e.stopPropagation();end()}});
  box.addEventListener('touchmove',e=>e.preventDefault(),{passive:false});
  addEventListener('resize',()=>{if(!sndMv)return;draw();const U=sndPos()||sndFit(innerWidth,innerHeight);at=sndFit(U.x,U.y);put(at.x,at.y);near(at)});
})();
