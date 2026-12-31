import os as _os
ROOT = _os.path.abspath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..')) + '/'
import json, re, sys
sys.path.insert(0, ROOT + 'src')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import check
from gdata import G
from gpractice import P
from gmore import M, ORDER
assert len(M) == len(G) == 60

GD = []
for gi, g in enumerate(G):
    allx = list(g['ex']) + M[gi]
    if gi in ORDER:
        assert sorted(ORDER[gi]) == list(range(len(allx))), gi
        allx = [allx[k] for k in ORDER[gi]]
    ex = [[s, en, list(ds), check.romaji(s)[0].replace('hiru gohan', 'hirugohan')] for s, en, ds in allx]
    tiles, ben, alts = g['b']
    d = dict(p=g['p'], m=g['m'], f=g['f'], n=g['n'], L=g['L'], u=g['u'], ex=ex, b=[tiles, ben, alts])
    if g.get('cj'): d['cj'] = [list(c) for c in g['cj']]
    d['px'] = [list(x) for x in P[gi]['px']]
    d['pb'] = [list(x) for x in P[gi]['pb']]
    GD.append(d)
gdjs = json.dumps(GD, ensure_ascii=False, separators=(',', ':'))

s = open(ROOT + 'src/base.html', encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)

# ---------- data ----------
JS_DATA = r'''const GD=__GD__;
const GR=GD.map((d,i)=>({id:i,g:d.p,m:d.m,f:d.f,mn:d.n,L:d.L,ex:d.ex,px:d.px,b:d.b,pb:d.pb,cj:d.cj||[],rk:i+1,s:0,v:'',k:'',ip:'gp'+nn(i),it:'gt'+nn(i),io:null}));
const TG={};GD.forEach(d=>[d.L].concat(d.u).forEach(k=>(TG[k]||(TG[k]=[])).push(d.p)));
const CG=[
 {n:'Lessons',na:1,d:'Six lessons in teaching order, from first sentences to comparing and giving reasons. New grammar points come in this order.',lab:{l1:'Lesson 1 · Sentences & particles',l2:'Lesson 2 · Polite verbs & wants',l3:'Lesson 3 · The て-form',l4:'Lesson 4 · Plain forms & time',l5:'Lesson 5 · Adjectives, likes & skills',l6:'Lesson 6 · Comparing & reasons'},s:[['l1','1 · Sentences & particles'],['l2','2 · Polite verbs & wants'],['l3','3 · The て-form'],['l4','4 · Plain forms & time'],['l5','5 · Adjectives, likes & skills'],['l6','6 · Comparing, reasons & questions']]},
 {n:'By use',na:1,s:[['prt','Particles'],['qst','Asking questions'],['tim','Time & order'],['wnt','Wanting & inviting'],['req','Requests & rules'],['neg','Saying not'],['vfm','Verb forms'],['adj','Adjectives'],['cmp','Comparing'],['rsn','Reasons & contrast']]}
];
const rbx=s=>esc(s).replace(/\//g,'').replace(/\{([^|}]+)\|([^}]+)\}/g,'<ruby>$1<rt>$2</rt></ruby>');
const rbh=s=>rbx(s).replace(/\[([^\]]*)\]/g,'<em class="gp">$1</em>');
const rbBlank=s=>rbx(s).replace(/\[([^\]]*)\]/g,'<span class="bl" role="img" aria-label="blank"></span>');
const jpPlain=s=>s.replace(/\{([^|}]+)\|[^}]+\}/g,'$1').replace(/[\[\]\/]/g,'');
const patH=p=>p.split('・').map(x=>'<span class="nw">'+esc(x)+'</span>').join('・<wbr>');
const gsz=p=>{const n=[...p].length,m=Math.max(...p.split('・').map(x=>[...x].length));return Math.floor(Math.min(n<=3?72:n<=5?58:n<=7?46:n<=9?40:n<=12?38:34,290/m))};
'''.replace('__GD__', gdjs)
rep("const COLS={\n", JS_DATA + "const COLS={\n")
rep(" k:{id:'k',R:KR,RDG:KRD,T:TK,C:CK,noun:'kanji',nouns:'kanji',title:'N5 Kanji',sub:'漢字 · the 80 kanji of JLPT N5',seal:'漢',bk:'bushu-n5-v1',sk:'bushu-srs-n5-v1',cp:'k',mp:'n',sp:'ksettings'}\n",
    " k:{id:'k',R:KR,RDG:KRD,T:TK,C:CK,noun:'kanji',nouns:'kanji',title:'N5 Kanji',sub:'漢字 · the 80 kanji of JLPT N5',seal:'漢',bk:'bushu-n5-v1',sk:'bushu-srs-n5-v1',cp:'k',mp:'n',sp:'ksettings'},\n"
    " g:{id:'g',R:GR,RDG:{},T:TG,C:CG,noun:'grammar point',nouns:'grammar points',title:'Grammar',sub:'文法 · 60 core JLPT N5 patterns',seal:'文',bk:'bushu-gr-v1',sk:'bushu-srs-gr-v1',cp:'g',mp:'h',sp:'gsettings',np0:5}\n")
rep("X.S={};X.M={};X.SET={np:10,listen:true};", "X.S={};X.M={};X.SET={np:X.np0||10,listen:true};")
rep("{let id='r';try{if(localStorage.getItem('bushu-col')==='k')id='k'}catch(e){}useCol(id)}",
    "{let id='r';try{const c=localStorage.getItem('bushu-col');if(c&&COLS[c])id=c}catch(e){}useCol(id)}")
rep("const V='?v=16';", "const V='?v=17';")
rep("const pre=r=>{if(!r)return;for(const k of [r.ip,r.io]){", "const pre=r=>{if(!r)return;for(const k of [r.ip,r.io].filter(Boolean)){")
rep("COLS.r.look=LOOK;COLS.k.look=LOOKK;", "COLS.r.look=LOOK;COLS.k.look=LOOKK;COLS.g.look=[];")

# ---------- cards ----------
JS_CARD = r'''const gFront=r=>'<div class="art">'+img(r)+'</div><div class="gl gpat mc" style="--gs:'+gsz(r.g)+'px">'+patH(r.g)+'</div><div class="hint">Tap to turn · swipe for next</div>';
const gExs=(r,n)=>'<div class="gex">'+r.ex.slice(0,n||3).map(e=>'<button class="exg" type="button" data-say="'+esc(jpPlain(e[0]))+'" aria-label="'+esc(jpPlain(e[0])+'. '+e[1])+'">'+KS+'<span class="jp mc">'+rbh(e[0])+'</span><span class="ro">'+esc(e[3])+'</span><span class="en">'+esc(e[1])+'</span></button>').join('')+'</div>';
const gBack=(r,n)=>'<div class="gtop"><div class="gpb mc">'+patH(r.g)+'</div><div class="mn mc">'+esc(r.m)+'</div></div><div class="gform"><span class="lb">How to form it</span>'+esc(r.f)+'</div>'+gExs(r,n)+'<div class="memo gmemo"><p>'+esc(r.mn)+'</p></div>';
function fitBack(){if(COL.id!=='g'||!card.classList.contains('on'))return;const b=card.querySelector('.bk');if(!b)return;const xs=[...b.querySelectorAll('.exg')];xs.forEach(x=>x.style.display='');const over=()=>b.scrollHeight>b.clientHeight+1;for(let i=xs.length-1;i>=1&&over();i--)xs[i].style.display='none';for(let i=1;i<xs.length;i++)if(xs[i].style.display==='none'){xs[i].style.display='';if(over())xs[i].style.display='none'}}
addEventListener('resize',fitBack);
function render(){'''
rep("function render(){", JS_CARD)
rep("  card.innerHTML=\n   '<div class=\"face fr\">'+stamp+'<div class=\"art\">'",
    "  card.innerHTML=COL.id==='g'?'<div class=\"face fr\">'+stamp+gFront(r)+'</div><div class=\"face bk\">'+stamp+gBack(r)+'</div>':\n   '<div class=\"face fr\">'+stamp+'<div class=\"art\">'")
rep("card.addEventListener('pointerdown',e=>{if(e.target.closest('.say,.exb,[data-rad]'))", "card.addEventListener('pointerdown',e=>{if(e.target.closest('.say,.exb,.exg,[data-rad]'))")
rep("const b=e.target.closest('.say,.exb');if(b&&tts){speak(b.dataset.say,b);return}", "const b=e.target.closest('.say,.exb,.exg');if(b&&tts){speak(b.dataset.say,b);return}")
rep("card.classList.contains('on')){const b=card.querySelector('.say');", "card.classList.contains('on')){const b=card.querySelector('.say,.exg');")

rep("const flip=()=>{if(!deck.length||busy)return;if(rm.matches){card.classList.toggle('on');return}busy=true;card.classList.add('turn');setTimeout(()=>{card.classList.toggle('on');card.classList.remove('turn');busy=false},170)};",
    "const flip=()=>{if(!deck.length||busy)return;if(rm.matches){card.classList.toggle('on');fitBack();return}busy=true;card.classList.add('turn');setTimeout(()=>{card.classList.toggle('on');fitBack();card.classList.remove('turn');busy=false},170)};")
# ---------- review ----------
rep("function compact(id,ex){\n  const r=R[id];", "function compact(id,ex){\n  const r=R[id];if(COL.id==='g')return'<div class=\"paper cc gcc\">'+(st.pics?'<div class=\"art\">'+img(r)+'</div>':'')+gBack(r,0)+'</div>';")
rep("function pickType(id){\n  const r=R[id],s=stOf(id),fresh=sess.fresh.has(id),failed=sess.fails[id]>0;\n  if(fresh&&!failed&&!(id in sess.fails))return'mean';\n  if(fresh||failed)return Math.random()<.5?'mean':'glyph';",
    "function pickType(id){\n  const r=R[id],s=stOf(id),fresh=sess.fresh.has(id),failed=sess.fails[id]>0;\n  if(fresh&&!failed&&!(id in sess.fails))return'mean';\n  if(COL.id==='g'){\n    if(fresh||failed)return Math.random()<.5?'mean':'fill';\n    const pool=[['fill',4],['build',3],['mean',1],['pat',1]];if(r.cj.length)pool.push(['conj',3]);if(tts&&SET.listen)pool.push(['listen',2]);\n    const p=pool.filter(x=>x[0]!==(s&&s.lt));const tot=p.reduce((a,x)=>a+x[1],0);let v=Math.random()*tot;\n    for(const x of p){v-=x[1];if(v<0)return x[0]}return p[0][0];\n  }\n  if(fresh||failed)return Math.random()<.5?'mean':'glyph';")

JS_GASK = r'''const SPKB='<svg viewBox="0 0 24 24"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z"/><path d="M15.5 8.8a4.5 4.5 0 0 1 0 6.4M18.2 6.2a8.2 8.2 0 0 1 0 11.6"/></svg>';
function gOthers(id,n,ok){const r=R[id],f=ok||(()=>true);return shuffle(R.filter(q=>q.id!==id&&q.L===r.L&&f(q))).concat(shuffle(R.filter(q=>q.id!==id&&q.L!==r.L&&f(q)))).slice(0,n)}
function gAsk(spec){
  view='sess';const id=cur.id,r=R[id],type=spec?spec.type:pickType(id),pk=a=>a[Math.random()*a.length|0];
  let prompt,opts=[],ans=null,ex=null,said=null,build=null,conj=null;
  if(type==='fill'||type==='listen')ex=spec&&spec.ex||pk(r.ex.concat(r.px));
  if(type==='mean'){prompt='<p class="q">What does this pattern mean?</p><div class="gq mc" style="--gs:'+gsz(r.g)+'px">'+patH(r.g)+'</div>';const o=shuffle([r].concat(gOthers(id,3,q=>q.m!==r.m)));ans=o.indexOf(r);opts=o.map(q=>esc(q.m))}
  else if(type==='pat'){prompt='<p class="q">Which pattern means</p><div class="mean">'+esc(r.m)+'</div>';const o=shuffle([r].concat(gOthers(id,3,q=>q.g!==r.g)));ans=o.indexOf(r);opts=o.map(q=>'<span class="mc gop">'+esc(q.g)+'</span>')}
  else if(type==='fill'){const a=ex[0].match(/\[([^\]]*)\]/)[1];prompt='<p class="q">Fill in the blank</p><div class="gsent mc">'+rbBlank(ex[0])+'</div><p class="gen">'+esc(ex[1])+'</p>';const o=shuffle([a].concat(ex[2]));ans=o.indexOf(a);opts=o.map(x=>'<span class="mc gop">'+rbx(x)+'</span>')}
  else if(type==='conj'){conj=spec&&spec.c||pk(r.cj);prompt='<p class="q">Change the form</p><div class="gq mc" style="--gs:52px">'+rbx(conj[0])+'</div><div class="gneed">'+esc(conj[1])+'</div>';const o=shuffle([conj[2]].concat(conj[3]));ans=o.indexOf(conj[2]);opts=o.map(x=>'<span class="mc gop">'+rbx(x)+'</span>')}
  else if(type==='listen'){said=jpPlain(ex[0]);prompt='<p class="q">Listen. What does it mean?</p><button class="spk" id="spk" aria-label="Play the sentence again">'+SPKB+'</button>';const seen=new Set([ex[1]]),o=[ex[1]];for(const q of gOthers(id,12)){const t=pk(q.ex.concat(q.px))[1];if(!seen.has(t)){seen.add(t);o.push(t)}if(o.length===4)break}shuffle(o);ans=o.indexOf(ex[1]);opts=o.map(esc)}
  else{const B=spec&&spec.b||pk([r.b].concat(r.pb)),tiles=B[0].split('/');let ord;do{ord=shuffle(tiles.map((t,i)=>i))}while(ord.every((v,i)=>v===i));build={src:B,tiles,ord,line:[],ok:[jpPlain(B[0])].concat(B[2])};prompt='<p class="q">Put the words in order</p><div class="mean gbe">'+esc(B[1])+'</div><div class="bline mc" id="bline" aria-label="Your sentence"></div>'}
  qn={type,opts,ans,ex,said,build,conj,spec:spec||null,t0:performance.now(),done:false};
  if(build){rv.innerHTML='<div class="rw">'+pbar()+'<div class="paper qc">'+prompt+'</div><div class="bpool" id="bpool">'+build.ord.map(i=>'<button class="tl mc" data-t="'+i+'">'+rbx(build.tiles[i])+'</button>').join('')+'</div><button class="go" id="bchk" disabled>Check</button><div class="fb" id="fb"></div></div>';return}
  rv.innerHTML='<div class="rw">'+pbar()+'<div class="paper qc">'+prompt+'</div><div class="ops" id="ops">'+opts.map((h,i)=>'<button class="op" data-i="'+i+'"><kbd>'+(i+1)+'</kbd>'+h+'</button>').join('')+'</div><div class="fb" id="fb"></div></div>';
  if(type==='listen')say();
}
function bTap(b){const B=qn.build,t=+b.dataset.t;if(b.parentNode.id==='bpool'){$('bline').appendChild(b);B.line.push(t)}else{$('bpool').appendChild(b);B.line.splice(B.line.indexOf(t),1)}$('bchk').disabled=B.line.length!==B.tiles.length}
function bCheck(){const B=qn.build;if(qn.done||B.line.length!==B.tiles.length)return;const ok=B.ok.includes(B.line.map(i=>jpPlain(B.tiles[i])).join(''));document.querySelectorAll('.tl').forEach(x=>x.disabled=true);$('bchk').hidden=true;$('bline').classList.add(ok?'ok':'no');grade(ok)}
function gSent(){if(qn.build)return'<b class="mc">'+rbx(qn.build.src[0])+'</b>'+esc(qn.build.src[1]);if(qn.ex)return'<b class="mc">'+rbh(qn.ex[0])+'</b>'+esc(qn.ex[1]);if(qn.conj)return'<b class="mc">'+rbx(qn.conj[0])+' → '+rbx(qn.conj[2])+'</b>'+esc(qn.conj[1]);return''}
''' + open(ROOT + 'src/prac.js').read() + open(ROOT + 'src/cprac.js').read() + r'''function ask(){
  if(COL.id==='g'){gAsk();return}'''
rep("function ask(){\n", JS_GASK + "\n")
rep("function say(){if(!tts)return;if(qn&&qn.word){", "function say(){if(!tts)return;if(qn&&qn.said){speak(qn.said);return}if(qn&&qn.word){")

old_choose_head = """function choose(i){
  if(!qn||qn.done)return;qn.done=true;
  const id=cur.id,pick=qn.opts[i],ok=pick===id,fast=performance.now()-qn.t0<3000;
  const bs=[...document.querySelectorAll('#ops .op')];
  bs.forEach((b,k)=>{b.disabled=true;if(qn.opts[k]===id)b.classList.add('ok');else if(k===i)b.classList.add('no');else b.classList.add('dim')});
"""
new_choose_head = """function choose(i){
  if(!qn||qn.done)return;
  const id=cur.id,isOk=k=>qn.ans!=null?k===qn.ans:qn.opts[k]===id;
  const bs=[...document.querySelectorAll('#ops .op')];
  bs.forEach((b,k)=>{b.disabled=true;if(isOk(k))b.classList.add('ok');else if(k===i)b.classList.add('no');else b.classList.add('dim')});
  grade(isOk(i));
}
function grade(ok){
  qn.done=true;
  const id=cur.id,fast=performance.now()-qn.t0<(qn.build?12000:qn.ex||qn.conj?6000:3000);
"""
rep(old_choose_head, new_choose_head)
old_fb = """  $('fb').innerHTML=(ok?'<div class="msg ok"><i>✓</i>'+(firstTry?'Correct':'Got it this time')+'<span>'+r.g+' '+esc(r.m)+' · '+esc(r.k)+kx+'</span></div>':
    '<div class="msg no"><i>✕</i>Not quite<span>It will come back in a moment</span></div>'+compact(id,0))+
    '<button class="go" id="cont">Continue</button>';"""
new_fb = """  const gs=COL.id==='g'?gSent():'';
  $('fb').innerHTML=(ok?'<div class="msg ok"><i>✓</i>'+(firstTry?'Correct':'Got it this time')+'<span>'+(COL.id==='g'?esc(r.g)+' · '+esc(r.m):r.g+' '+esc(r.m)+' · '+esc(r.k)+kx)+'</span></div>'+(gs?'<p class="gfs">'+gs+'</p>':''):
    '<div class="msg no"><i>✕</i>Not quite<span>It will come back in a moment</span></div>'+(gs?'<p class="gfs"><span class="lb">Answer</span>'+gs+'</p>':'')+compact(id,0))+
    '<button class="go" id="cont">Continue</button>';"""
rep(old_fb, new_fb)
rep("const r=R[id],kx=qn.word?", "const r=R[id],kx=COL.id==='g'?'':qn.word?")
rep("  else if(b.classList.contains('op'))choose(+b.dataset.i);", "  else if(b.dataset.t!=null&&qn&&qn.build&&!qn.done)bTap(b);\n  else if(b.id==='bchk')bCheck();\n  else if(b.classList.contains('op'))choose(+b.dataset.i);")
rep("'<p style=\"font-size:13px;color:var(--soft);margin:8px 0 0\">New '+COL.nouns+' come in order of how common they are.</p></div>'",
    "'<p style=\"font-size:13px;color:var(--soft);margin:8px 0 0\">'+(COL.id==='g'?'New grammar points come in lesson order.':'New '+COL.nouns+' come in order of how common they are.')+'</p></div>'")
rep("  $('seal').textContent=COL.seal;", "  document.body.classList.toggle('col-g',COL.id==='g');\n  $('seal').textContent=COL.seal;")

# ---------- collection menu ----------
m = re.search(r'(<button class="vi" role="menuitemradio" data-col="k" aria-checked="false">.*?</button>)', s)
kbtn = m.group(1)
gbtn = kbtn.replace('data-col="k"', 'data-col="g"').replace('>漢<', '>文<').replace('N5 Kanji<small>80 kanji · JLPT N5</small>', 'N5 Grammar<small>60 patterns · N5</small>')
assert gbtn != kbtn and 'N5 Grammar' in gbtn
rep(kbtn, kbtn + '\n      ' + gbtn)

# ---------- styles ----------
CSS = r'''<style>
.gl.gpat{font-size:var(--gs);line-height:1.15;margin-top:12px;padding:0 8px;word-break:keep-all;overflow-wrap:anywhere}
.nopic .gl.gpat{font-size:calc(var(--gs)*1.5);margin:auto 0}
.gtop{display:flex;flex-direction:column;gap:2px}
.stamp~.gtop{padding-right:44px}
.gpb{font-size:26px;line-height:1.2;font-weight:800;word-break:keep-all;overflow-wrap:anywhere}
.gtop .mn{font-size:clamp(21px,5.8vw,26px)}
.gform{margin-top:10px;padding:7px 12px;border-radius:12px;background:var(--wash);font-size:14px;line-height:1.4}
.gform .lb,.gfs .lb{display:block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--soft);margin-bottom:1px}
.gex{display:flex;flex-direction:column;margin-top:6px}
.exg{position:relative;display:flex;flex-direction:column;align-items:flex-start;width:100%;text-align:left;padding:5px 24px 6px 0;border-top:1px solid var(--line);color:inherit;line-height:1.3}
.exg:first-child{border-top:0}
.exg .jp{font-size:17.5px;font-weight:600;line-height:1.65}
.exg .ro{font-size:12.5px;color:var(--soft);font-style:italic}
.exg .en{font-size:13.5px;margin-top:1px}
.exg .ks{display:none;position:absolute;top:14px;right:2px;width:15px;height:15px;fill:none;stroke:var(--soft);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;opacity:.7}
.tts .exg .ks{display:block}
.exg.on{background:color-mix(in srgb,var(--ink) 7%,transparent);border-radius:10px}
rt{font-size:.5em;font-weight:500;color:var(--soft);font-family:"Zen Kaku Gothic New",sans-serif}
em.gp{font-style:normal;color:var(--shu);font-weight:800}
em.gp rt{color:var(--shu)}
.gmemo{padding-top:6px}.gmemo p{font-size:15px;line-height:1.45}
.qc .gq{font:800 var(--gs)/1.15 "Shippori Mincho B1",serif;margin:8px 0 6px;word-break:keep-all;overflow-wrap:anywhere}
.qc .gsent{font-size:22px;line-height:2;font-weight:600;margin:6px 0 2px}
.qc .gen{font-size:15px;color:var(--soft);margin:4px 0 0}
.qc .gneed{display:inline-block;font-size:16px;font-weight:700;padding:5px 14px;border-radius:14px;background:var(--wash);margin:4px 0 6px}
.bl{display:inline-block;width:3.2em;height:1.1em;vertical-align:-.2em;border-bottom:2.5px solid var(--shu);margin:0 .15em}
.op .gop{font-size:20px;font-weight:600;line-height:1.6}
.qc .mean.gbe{font:600 clamp(19px,5.4vw,23px)/1.3 "Zen Kaku Gothic New",sans-serif;margin:8px 0 4px}
.bline{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:6px;min-height:64px;margin:12px 0 0;padding:8px;border-radius:14px;border:1.5px dashed var(--line)}
.bline.ok{border-style:solid;border-color:var(--moss);background:color-mix(in srgb,var(--moss) 14%,transparent)}
.bline.no{border-style:solid;border-color:var(--shu);background:color-mix(in srgb,var(--shu) 10%,transparent)}
.bpool{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:14px 0;min-height:48px}
.tl{min-height:46px;padding:3px 14px;border-radius:12px;border:1.5px solid var(--line);font-size:20px;font-weight:600;background:var(--card);color:var(--ink);line-height:1.6}
.bline .tl{background:var(--wash);border-color:transparent}
.tl[disabled]{cursor:default}
.gfs{margin:0 2px 12px;font-size:15px;line-height:1.45;color:var(--soft)}
.gfs b{display:block;color:var(--ink);font-size:19px;font-weight:600;line-height:1.8}
.col-g .gr b{display:block;font-size:17px;line-height:1.3;margin:0 0 2px}
.col-g .lch b{font-size:16px}
.col-g #strk{display:none}
.nw{white-space:nowrap}
</style>
<main class="stage">'''
rep('<main class="stage">', CSS)

rep(", like a deck of Japanese woodblock study cards.\"", ", like a deck of Japanese woodblock study cards. Two more collections sit beside it, each with its own reviews: the 80 JLPT N5 kanji, and 60 core JLPT N5 grammar patterns, each grammar card painted with a scene of its example sentence and turning over to show the meaning, how to form it, example sentences with furigana, romaji, English and audio, and a short note; grammar reviews mix fill-in-the-blank, putting words in order, changing verb and adjective forms, listening and matching patterns to meanings.\"")
TJ = json.load(open(ROOT + 'src/thumbs.json'))
rep("const img=(r,t)=>'<img src=\"img/'+(t?r.it:r.ip)+'.webp'+V+'\" alt=\"\"'+(t?' loading=\"lazy\"':'')+'>';",
    "const TH="+json.dumps(TJ['TH'],separators=(',',':'))+",SH="+json.dumps(TJ['SH'],separators=(',',':'))+";\n"
    "const img=(r,t)=>{const m=t&&TH[r.it];if(!m)return'<img src=\"img/'+r.ip+'.webp'+V+'\" alt=\"\">';const S=SH[m[0]],i=m[1],c=S.c,n=Math.ceil(S.n/c);"
    "return'<i class=\"th\" aria-hidden=\"true\" style=\"background-image:url(img/'+S.f+'.webp'+V+');background-size:'+c*100+'% '+n*100+'%;background-position:'+(i%c)/(c-1)*100+'% '+(n>1?Math.floor(i/c)/(n-1)*100:0)+'%\"></i>'};")
rep("'<div class=\"memo\">'+(st.pics?img(r,1):'')+'<p>'", "'<div class=\"memo\">'+(st.pics?img(r):'')+'<p>'")
rep(".col-g #strk{display:none}", ".col-g #strk{display:none}\n.gr .th{display:block;position:static;width:100%;height:auto;aspect-ratio:1;margin-bottom:6px;border-radius:0;transform:none;background-repeat:no-repeat}")
rep("+(mastered(r.id)?'<i aria-label=\"Mastered\"></i>':'')+'<b>'+r.g+'</b><span>'", "+(mastered(r.id)?'<i aria-label=\"Mastered\"></i>':'')+'<b>'+(COL.id==='g'?patH(r.g):r.g)+'</b><span>'")
rep("const pbar=()=>{const n=sess.cards.size,f=sess.fin.size;", "const pbar=()=>{const n=prac?prac.n:sess.cards.size,f=prac?prac.fin:sess.fin.size;")
rep("function grade(ok){\n  qn.done=true;", "function grade(ok){\n  if(prac){pGrade(ok);return}\n  qn.done=true;")
rep("sess=null;view='home';build(true);render();rb.focus()}", "sess=null;const wp=prac;prac=null;view='home';build(true);render();if(wp){if(wp.back){card.classList.add('on');fitBack()}$('prc').focus()}else rb.focus()}")
rep("function openRv(){view='home';", "function openRv(){prac=null;view='home';")
rep("  else if(b.id==='rvq'){sess=null;rvHome()}\n  else if(b.id==='cont'){", "  else if(b.id==='rvq'){if(prac){closeRv();return}sess=null;rvHome()}\n  else if(b.id==='pagain')startPrac(prac.id);\n  else if(b.id==='pdone')closeRv();\n  else if(b.id==='cont'){if(prac){pNext();return}")
rep("if(e.key==='Escape'){e.preventDefault();if(view==='sess'){sess=null;rvHome()}else closeRv();return}", "if(e.key==='Escape'){e.preventDefault();if(prac)closeRv();else if(view==='sess'){sess=null;rvHome()}else closeRv();return}")
rep(".col-g #strk{display:none}", ".col-g #strk{display:none}\n.gfm{margin:0 0 12px}\n.psg{font-size:28px;font-weight:800;line-height:1.25;word-break:keep-all;overflow-wrap:anywhere}\n.qc:focus,.qc:focus-visible{outline:none}\n.qc .bigg{margin-top:8px}\n.psk{font-size:72px;line-height:1.1}\n.gfs .say{vertical-align:middle;margin:-8px 0 -8px 4px}\n.pnote{font-size:13px;color:var(--soft);margin:12px 0 0}")
rep('<button class="tbtn" id="turn">', '<button class="tbtn" id="turn" aria-label="Turn card">')
rep('M4 20v-4.7h4.7"/></svg>Turn</button>', 'M4 20v-4.7h4.7"/></svg></button>')
rep('<path d="M9 5l7 7-7 7"/></svg></button>\n  </div>\n</footer>', '<path d="M9 5l7 7-7 7"/></svg></button>\n    <button class="pbtn" id="prc"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>Practice</button>\n  </div>\n</footer>')
rep("min-width:120px;height:52px;padding:0 20px;border-radius:26px;background:var(--ink);color:var(--bg);font-weight:700;font-size:16px}", "width:52px;height:52px;flex:none;border-radius:50%;background:var(--ink);color:var(--bg)}\n.pbtn{display:flex;align-items:center;justify-content:center;gap:8px;height:52px;padding:0 22px;border-radius:26px;border:1.5px solid var(--ink);color:var(--ink);font-weight:700;font-size:16px;white-space:nowrap}\n.pbtn svg{width:15px;height:15px;fill:currentColor}\n.ctl .nav{flex:none}\n@media(max-width:350px){.ctl{gap:8px}.pbtn{padding:0 11px}}")
rep(".ctl{display:flex;justify-content:center;align-items:center;gap:14px}", ".ctl{display:flex;justify-content:center;align-items:center;gap:12px}")
rep(".tbtn svg{width:19px;height:19px;", ".tbtn svg{width:22px;height:22px;")
rep("$('turn').onclick=()=>{if(deck.length)flip()};", "$('turn').onclick=()=>{if(deck.length)flip()};\n$('prc').onclick=()=>{if(deck.length)startPrac(deck[st.i].id)};")
ICON_PRC = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 10l3 3"/><path d="M6.5 21A3.5 3.5 0 1 0 3 17.5a2.62 2.62 0 0 1-.708 1.792A1 1 0 0 0 3 21z"/><path d="M9.969 17.031 21.378 5.624a1 1 0 0 0-3.002-3.002L6.967 14.031"/></svg>'
# --- compact bottom bar, sound button on the card's corner ---
rep('  <div class="bar"><i id="barI" style="width:0"></i></div>\n  <div class="prog"><span id="pos"></span><span id="kn"></span></div>\n', '')
rep('<main class="stage">\n  <div class="card" id="card" role="button" tabindex="0" aria-label="Flash card, tap to turn"></div>\n</main>',
    '<div class="prog"><span id="pos"></span><div class="bar"><i id="barI" style="width:0"></i></div><span id="kn"></span></div>\n<main class="stage">\n  <div class="cdw"><div class="card" id="card" role="button" tabindex="0" aria-label="Flash card, tap to turn"></div><i class="snd" id="snd" aria-hidden="true"></i></div>\n</main>\n<i class="sndf" id="sndf" aria-hidden="true"></i>')
rep('.face::after{content:"";position:absolute;inset:8px;border:1px solid var(--line);border-radius:16px 20px 15px 18px;pointer-events:none}', '')
rep(".prog{display:flex;justify-content:space-between;font-size:13px;color:var(--soft);margin:7px 2px 10px}",
    ".prog{display:flex;align-items:center;gap:10px;font-size:13px;line-height:18px;color:var(--soft);margin:10px 2px 0;white-space:nowrap}\n.prog .bar{flex:1}\n.stage{padding:8px 0}\n.cdw{position:relative;width:100%;flex:1 1 auto;min-height:400px;max-height:760px;display:flex}\n.cdw>.card{min-height:0;max-height:none}\n.snd{position:absolute;right:8px;bottom:8px;width:36px;height:36px;visibility:hidden;pointer-events:none}\n.sndf{position:fixed;width:36px;height:36px;border-radius:50%;z-index:7;pointer-events:none;visibility:hidden}\n.snd{border-radius:50%}\n.sndb:not(.sndfar) .snd{visibility:visible;background:#fff4da}\n.sndb.sndq .sndf{visibility:visible;background:light-dark(#dfd2b7,#000)}\n.snd::after,.sndf::after{content:\"\";position:absolute;right:-4px;top:-4px;width:8px;height:8px;border-radius:50%;background:#b5402c}\n.sndf::after{background:light-dark(#b5402c,#d9674f)}\n.sndon .snd::after{background:#5b7f45}\n.sndon .sndf::after{background:light-dark(#5b7f45,#8fb573)}\n.sndb .rv #cont,.sndb .rv #bchk{width:calc(100% - 56px)}\n.sndb .toast{bottom:calc(136px + env(safe-area-inset-bottom))}\n.dg{float:right;clear:right}\n.bk.tight .memo{padding-top:10px}.bk.tight .memo p{font-size:15px;line-height:1.42}.bk.tight .exs,.bk.tight .meta{margin-top:7px}.bk.tight .memo img{width:64px;height:64px}")
rep(".ctl{display:flex;justify-content:center;align-items:center;gap:12px}", ".ctl{display:flex;justify-content:center;align-items:center;gap:14px}")
rep(".pbtn{display:flex;align-items:center;justify-content:center;gap:8px;height:52px;padding:0 22px;border-radius:26px;border:1.5px solid var(--ink);color:var(--ink);font-weight:700;font-size:16px;white-space:nowrap}\n.pbtn svg{width:15px;height:15px;fill:currentColor}\n.ctl .nav{flex:none}\n@media(max-width:350px){.ctl{gap:8px}.pbtn{padding:0 11px}}",
    ".pbtn{width:52px;height:52px;flex:none;border-radius:50%;display:grid;place-items:center;border:1.5px solid var(--ink);color:var(--ink)}\n.pbtn svg{width:23px;height:23px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}\n.ctl .nav{flex:none}")
rep('<button class="pbtn" id="prc"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>Practice</button>',
    '<button class="pbtn" id="prc" aria-label="Practice this card">'+ICON_PRC+'</button>')
rep("function fitBack(){if(COL.id!=='g'||!card.classList.contains('on'))return;const b=card.querySelector('.bk');if(!b)return;", r"""function dodge(b){
  b.querySelectorAll('.dg').forEach(x=>x.remove());b.style.paddingBottom='';
  const p=b.querySelector('.memo p');if(!p||!document.body.classList.contains('sndb'))return;
  b.scrollTop=0;const s=$('snd').getBoundingClientRect(),g=document.createRange();g.selectNodeContents(p);
  if([...g.getClientRects()].some(q=>q.right>s.left-4&&q.bottom>s.top-1)){
    const P=p.getBoundingClientRect(),mk=(w,h)=>{const e=document.createElement('i');e.className='dg';e.style.width=w+'px';e.style.height=h+'px';return e};
    p.prepend(mk(0,Math.max(0,s.top-3-P.top)),mk(Math.max(0,P.right-s.left+5),s.bottom-s.top+10));
  }
  if(b.scrollHeight>b.clientHeight+1){
    if(COL.id!=='g'&&!b.classList.contains('tight')){b.classList.add('tight');dodge(b);return}
    b.style.paddingBottom='48px';
  }
}
function fitBack(){
  const b=card.querySelector('.bk');if(!b||!card.classList.contains('on'))return;
  const t=card.classList.contains('turn');if(t){card.style.transition='none';card.style.transform='none'}
  b.classList.remove('tight');dodge(b);if(COL.id==='g'){b.querySelectorAll('.dg').forEach(x=>x.remove());b.style.paddingBottom='';fitG();dodge(b);
    const xs=[...b.querySelectorAll('.exg')].filter(x=>x.style.display!=='none');
    while(xs.length>1&&(b.style.paddingBottom||b.scrollHeight>b.clientHeight+1)){xs.pop().style.display='none';dodge(b)}}
  if(t){card.style.transform='';void card.offsetWidth;card.style.transition=''}
}
function fitG(){const b=card.querySelector('.bk');""")
rep("const SOUND_OFF='Sound is off. Tap the speaker button in the corner of the screen to turn it on.';", r"""const sndMsg=()=>'Sound is off. Tap the speaker button '+(!sndb?'in the corner of the screen':rv.classList.contains('open')?'at the bottom right':'on the corner of the card')+' to turn it on.';
/* the app draws its own sound button on phones; these spots tell it where */
let sndb=false,sndNo=false,sndEl;
function sndPlace(){
  if(!tts||!tts.soundButton||sndNo)return;
  sndLook();
  const e=rv.classList.contains('open')?(rv.querySelector('.pb')?$('sndf'):null):$('sheet').classList.contains('open')||$('fm').classList.contains('open')?null:$('snd');
  if(e===sndEl)return;sndEl=e;
  tts.soundButton(e,e&&e.id==='snd'?{tone:'light'}:{}).then(d=>{if(!d){sndNo=true;return}if(!sndb){sndb=true;document.body.classList.add('sndb');fitBack();sndLook()}}).catch(()=>{});
}
/* same spot in review and practice as on the card; no colour when the app has to put its button elsewhere */
function sndLook(){
  const q=$('snd').getBoundingClientRect(),f=$('sndf'),c=document.body.classList,safe=Math.max(0,parseFloat(getComputedStyle(document.querySelector('.app')).paddingBottom)-14)||0;
  f.style.left=q.left+'px';f.style.top=q.top+'px';
  c.toggle('sndfar',innerHeight-q.top>121+safe||q.bottom>innerHeight);c.toggle('sndq',!c.contains('sndfar')&&rv.classList.contains('open')&&!!rv.querySelector('.pb'));
}
addEventListener('resize',()=>{if(sndb)sndLook()});addEventListener('scroll',()=>{if(sndb)sndLook()},{passive:true});
if(typeof MutationObserver!=='undefined')for(const e of[rv,$('sheet'),$('fm')])new MutationObserver(sndPlace).observe(e,{childList:e===rv,attributes:true,attributeFilter:['class']});""")
s=s.replace("SOUND_OFF","sndMsg()")
rep("document.body.classList.add('tts');try{", "document.body.classList.add('tts');sndPlace();try{t.onSound&&t.onSound(e=>{document.body.classList.toggle('sndon',!!(e.drawn&&e.on))})}catch(e){}try{")
rep('button:focus-visible{outline:2px solid var(--shu);outline-offset:3px;border-radius:12px}','button:focus-visible{outline:2px solid var(--shu);outline-offset:3px}')
rep("$('prc').focus()}else rb.focus()}","$('prc').focus({preventScroll:true,focusVisible:false})}else rb.focus()}")
# --- one style for all four bottom buttons ---
import re as _re
for pat in (r"\n\.tbtn\{[^}]*\}", r"\n\.tbtn svg\{[^}]*\}", r"\n\.pbtn\{[^}]*\}", r"\n\.pbtn svg\{[^}]*\}", r"\n\.nav\{[^}]*\}", r"\n\.nav svg\{[^}]*\}", r"\n\.ctl \.nav\{[^}]*\}"):
    assert len(_re.findall(pat, s)) == 1, (pat, len(_re.findall(pat, s)))
    s = _re.sub(pat, "", s)
rep("\n.ctl{display:flex;justify-content:center;align-items:center;gap:14px}",
    "\n.ctl{display:flex;justify-content:center;align-items:center;gap:14px}\n.ctl button{width:52px;height:52px;flex:none;border-radius:50%;display:grid;place-items:center;border:1px solid var(--line);color:var(--ink);transition:background .15s}\n.ctl button:active{background:var(--wash)}\n.ctl svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}")
# --- cards with a fourth example ---
rep("""const gExs=(r,n)=>'<div class="gex">'+r.ex.slice(0,n||3)""", """const gExs=(r,n)=>'<div class="gex'+(r.ex.length>3?' four':'')+'">'+r.ex.slice(0,n||4)""")
rep("for(let i=xs.length-1;i>=1&&over();i--)xs[i].style.display='none';", "for(const i of xOrd(xs))if(over())xs[i].style.display='none';")
rep("""    const xs=[...b.querySelectorAll('.exg')].filter(x=>x.style.display!=='none');
    while(xs.length>1&&(b.style.paddingBottom||b.scrollHeight>b.clientHeight+1)){xs.pop().style.display='none';dodge(b)}}""",
"""    const xs=[...b.querySelectorAll('.exg')];
    for(const i of xOrd(xs))if(xs[i].style.display!=='none'&&(b.style.paddingBottom||b.scrollHeight>b.clientHeight+1)){xs[i].style.display='none';dodge(b)}}""")
rep("function fitG(){", "const xOrd=xs=>xs.length>3?[2,1,3]:[2,1].filter(i=>i<xs.length);\nfunction fitG(){")
rep(".gex{display:flex;flex-direction:column;margin-top:6px}", ".gex{display:flex;flex-direction:column;margin-top:6px}\n.gex.four .exg{padding-top:2px;padding-bottom:3px}.gex.four .exg .jp{line-height:1.5}.gex.four .exg .en{margin-top:0}")
# --- all examples on the card, the back scrolls ---
rep("""const gExs=(r,n)=>'<div class="gex'+(r.ex.length>3?' four':'')+'">'+r.ex.slice(0,n||4)""", """const gExs=(r,n)=>'<div class="gex">'+r.ex.slice(0,n===0?3:99)""")
rep("""+gExs(r,n)+'<div class="memo gmemo"><p>'+esc(r.mn)+'</p></div>';""", """+'<div class="memo gmemo"><p>'+esc(r.mn)+'</p></div>'+gExs(r,n);""")
rep("\n.gex.four .exg{padding-top:2px;padding-bottom:3px}.gex.four .exg .jp{line-height:1.5}.gex.four .exg .en{margin-top:0}", "")
_i = s.index("const xOrd=xs=>"); _j = s.index("addEventListener('resize',fitBack);"); s = s[:_i] + s[_j:]
_i = s.index("  b.classList.remove('tight');dodge(b);if(COL.id==='g'){"); _j = s.index("  if(t){card.style.transform='';", _i)
s = s[:_i] + "  b.classList.remove('tight');if(COL.id==='g')b.style.paddingBottom=document.body.classList.contains('sndb')?'52px':'';else dodge(b);\n" + s[_j:]
rep("card.style.transition=''}\n}\naddEventListener('resize',fitBack);", """card.style.transition=''}
  clearTimeout(fitBack.t);fitBack.t=setTimeout(moreLook,t?190:0);
}
/* a soft fade at the foot of the card while there is more to scroll to */
function moreLook(){const b=card.querySelector('.bk');card.parentNode.classList.toggle('more',!!b&&card.classList.contains('on')&&!card.classList.contains('turn')&&b.scrollHeight-b.clientHeight-b.scrollTop>14)}
card.addEventListener('scroll',moreLook,{capture:true,passive:true});
addEventListener('resize',fitBack);""")
rep("function render(){\n  card.classList.remove('on');", "function render(){\n  card.classList.remove('on');clearTimeout(fitBack.t);card.parentNode.classList.remove('more');")
rep("busy=true;card.classList.add('turn');", "busy=true;clearTimeout(fitBack.t);card.parentNode.classList.remove('more');card.classList.add('turn');")
rep("\n.cdw>.card{", "\n.cdw::after{content:\"\";position:absolute;left:0;right:0;bottom:0;height:72px;border-radius:0 0 20px 24px;background:linear-gradient(rgba(243,238,228,0),rgba(243,238,228,.94) 70%,#f3eee4);opacity:0;transition:opacity .18s;pointer-events:none}\n.cdw.more::after{opacity:1}\n.cdw .snd{z-index:1}\n.cdw>.card{")
rep(".gmemo{padding-top:6px}", ".gmemo{padding-top:9px}.gform{word-break:keep-all;overflow-wrap:anywhere}.gmemo+.gex{margin-top:9px;border-top:1px solid var(--line)}.gex{flex:none}")
# --- questions: the sound button sits on the white card's top corner ---
rep("""<div class="paper qc">'+prompt""", """<div class="paper qc">'+QS+prompt""", 4)
rep("""<div style="text-align:center"><span class="tagn">""", """<div class="tagr">'+QS+'<span class="tagn">""")
rep("(g&&!g.disabled?g:$('rvx')).focus()", "const h=g&&!g.disabled?g:$('rvx');if(h)h.focus()")
rep("rv.classList.contains('open')?'at the bottom right':'on the corner of the card')", "rv.classList.contains('open')?'at the top right':'on the corner of the card')")
_i = s.index("/* the app draws its own sound button on phones"); _j = s.index("if(typeof MutationObserver!=='undefined')for(const e of[rv,", _i)
s = s[:_i] + r"""/* The app draws its own sound button on phones; .snd (card) and .qs (question) are the spots it is asked to use.
   While sound is on the app keeps the button where it was turned on, so that place is remembered in sndAt. */
const QS='<i class="qs" aria-hidden="true"></i>';
let sndb=false,sndNo=false,sndKey='',sndOn=false,sndAt=null;
const sndSafe=()=>Math.max(0,parseFloat(getComputedStyle(document.querySelector('.app')).paddingBottom)-14)||0;
function sndWant(){
  if(document.body.classList.contains('opening'))return null;
  if(rv.classList.contains('open')){const e=rv.querySelector('.qs');if(!e)return null;const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=120?{e,k:'q',r}:null}
  if($('sheet').classList.contains('open')||$('fm').classList.contains('open'))return null;
  const e=$('snd'),r=e.getBoundingClientRect();return{e,k:innerHeight-r.top>121+sndSafe()||r.bottom>innerHeight?'x':'c',r};
}
function sndPlace(){
  if(!tts||!tts.soundButton||sndNo)return;
  const w=sndWant(),c=document.body.classList,open=rv.classList.contains('open'),f=$('sndf');
  const here=!!w&&w.k!=='x'&&(!sndOn||(!!sndAt&&sndAt.k===w.k&&Math.abs(sndAt.top-w.r.top)<4&&Math.abs(sndAt.left-w.r.left)<4));
  document.querySelectorAll('.lit').forEach(x=>{if(!here||x!==w.e)x.classList.remove('lit')});if(here&&sndb)w.e.classList.add('lit');
  /* sound is on and the button was left at the other spot */
  const away=sndOn&&!here&&!!sndAt&&sndAt.k!=='x'&&(open?sndAt.k==='c'&&!!rv.querySelector('.pb'):sndAt.k==='q');
  if(away){f.style.left=sndAt.left+'px';f.style.top=sndAt.top+'px'}
  const ask=away&&open&&!!w&&!!rv.querySelector('#spk');
  c.toggle('sndaway',away);c.toggle('sndgap',away&&!open);c.toggle('sndlow',away&&open);c.toggle('sndask',ask);
  let p=$('sndp');if(ask&&!p){p=document.createElement('button');p.id='sndp';p.type='button';p.setAttribute('aria-label','Turn sound off');p.innerHTML=SPKB;w.e.after(p)}else if(!ask&&p)p.remove();
  const light=here&&!(w.k==='q'&&!w.e.closest('.qc'))||(!here&&!away&&!!w&&w.k!=='q'),key=(w?w.k:'-')+light;
  if(key===sndKey&&w&&w.e===sndPlace.e||!w&&sndPlace.e===null)return;sndKey=key;sndPlace.e=w?w.e:null;
  tts.soundButton(sndPlace.e,light?{tone:'light'}:{}).then(d=>{if(!d){sndNo=true;return}if(!sndb){sndb=true;c.add('sndb');fitBack();sndPlace()}}).catch(()=>{});
}
function sndTold(e){
  sndOn=!!(e.drawn&&e.on);document.body.classList.toggle('sndon',sndOn);
  if(sndOn){clearTimeout(offTimer);if(/^Sound is off/.test($('toast').textContent))$('toast').classList.remove('on');const w=sndWant();sndAt=w?{k:w.k,left:w.r.left,top:w.r.top}:{k:'x',left:0,top:0}}else sndAt=null;
  sndPlace();
}
document.addEventListener('click',e=>{if(!e.target.closest||!e.target.closest('#sndp'))return;e.stopPropagation();if(tts&&tts.mute)tts.mute().catch(()=>{})},true);
addEventListener('resize',()=>{if(sndb)sndPlace()});addEventListener('scroll',()=>{if(sndb)sndPlace()},{passive:true,capture:true});
""" + s[_j:]
rep("t.onSound&&t.onSound(e=>{document.body.classList.toggle('sndon',!!(e.drawn&&e.on))})", "t.onSound&&t.onSound(sndTold)")
for _a in (".sndb:not(.sndfar) .snd{visibility:visible;background:#fff4da}", "\n.sndb.sndq .sndf{visibility:visible;background:light-dark(#dfd2b7,#000)}", "\n.sndb .rv #cont,.sndb .rv #bchk{width:calc(100% - 56px)}"):
    rep(_a, "")
rep("\n.sndon .snd::after{background:#5b7f45}", "\n.sndaway .sndf{visibility:visible;background:light-dark(#dfd2b7,#000)}\n.sndask .sndf::after{display:none}"
    "\n.tagr{text-align:center;position:relative}.sndb .tagr{min-height:50px}\n.qs{position:absolute;right:12px;top:8px;width:36px;height:36px;border-radius:50%;visibility:hidden;pointer-events:none}\n.qs::after{content:\"\";position:absolute;right:-4px;top:-4px;width:8px;height:8px;border-radius:50%;background:light-dark(#b5402c,#d9674f)}\n.qc .qs::after{background:#b5402c;right:-3px;top:-1px}"
    "\n.lit{visibility:visible;background:light-dark(#dfd2b7,#000)}\n.snd.lit,.qc .lit{background:#fff4da}"
    "\n#sndp{position:absolute;right:8px;top:4px;width:44px;height:44px;border-radius:50%;display:grid;place-items:center;color:rgba(0,0,0,.9)}\n#sndp svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}\n#sndp::after{content:\"\";position:absolute;right:1px;top:3px;width:8px;height:8px;border-radius:50%;background:#5b7f45}"
    "\n.sndb .qc .q{padding:0 26px;text-wrap:balance}\n.sndlow .rv #cont,.sndlow .rv #bchk{width:calc(100% - 56px)}\n.sndgap .fbar{padding-right:54px}"
    "\n.sndon .snd::after,.sndon .qc .qs::after{background:#5b7f45}\n.sndon .qs::after{background:light-dark(#5b7f45,#8fb573)}")
s = s.replace("toast(sndMsg())", "sndHint()")
rep("const QS='<i class=", "const sndHint=()=>{if(!sndOn)toast(sndMsg())};\nconst QS='<i class=")
# --- open where you left off: the place is kept in the account, not only on the device ---
rep("const save=()=>{st.known=[...known];try{localStorage.setItem(COL.bk,JSON.stringify(st))}catch(e){}};",
r"""const save=()=>{if(deck[st.i])st.c=deck[st.i].id;st.known=[...known];try{localStorage.setItem(COL.bk,JSON.stringify(st))}catch(e){}placeSave()};
/* where you were: collection, card, filter and card order, for every collection */
let placeT=0,placeUsed=false,placeTimer=0;
try{placeT=+localStorage.getItem('bushu-place')||0}catch(e){}
const placeData=()=>{const p={};for(const X of Object.values(COLS)){const q=X.st;p[X.id]={c:q.c==null?null:q.c,i:q.i||0,f:q.f,lo:!!q.lo,o:q.order||null}}return{t:placeT,col:COL.id,pics:st.pics!==false,strokes:st.strokes!==false,p}};
const placeSend=()=>{clearTimeout(placeTimer);placeTimer=0;if(placeT)queueWrite('place',placeData)};
function placeSave(){placeUsed=true;placeT=Math.max(Date.now(),placeT+1);try{localStorage.setItem('bushu-place',placeT)}catch(e){}if(!placeTimer)placeTimer=setTimeout(placeSend,600)}
for(const n of['visibilitychange','pagehide'])addEventListener(n,()=>{if(placeTimer&&(n==='pagehide'||document.visibilityState==='hidden'))placeSend()});
function placeOpen(x){
  if(!x||typeof x.t!=='number'||!COLS[x.col]||!x.p||placeUsed||x.t<=placeT)return;
  if(rv.classList.contains('open')||$('sheet').classList.contains('open')||$('fm').classList.contains('open')||card.classList.contains('on'))return;
  for(const X of Object.values(COLS)){
    const q=x.p[X.id];if(!q)continue;const n=X.R.length,ok=v=>Number.isInteger(v)&&v>=0&&v<n;
    X.st.f=typeof q.f==='string'&&X.F[q.f]?q.f:'all';X.st.lo=q.lo===true;
    X.st.order=Array.isArray(q.o)&&q.o.length===n&&q.o.every(ok)&&new Set(q.o).size===n?q.o.slice():null;
    X.st.i=ok(q.i)?q.i:0;X.st.c=ok(q.c)?q.c:null;X.st.pics=x.pics!==false;X.st.strokes=x.strokes!==false;
    try{localStorage.setItem(X.bk,JSON.stringify(X.st))}catch(e){}
  }
  placeT=x.t;try{localStorage.setItem('bushu-place',placeT)}catch(e){}
  useCol(x.col);syncHead();build(true);render();
}
/* a short cover while the saved place is fetched, so the first card doesn't flash by */
const placeWait=on=>{clearTimeout(placeWait.t);document.body.classList.toggle('opening',on);if(on)placeWait.t=setTimeout(()=>placeWait(false),5000);else sndPlace()};""")
rep("  if(!keep)st.i=0;\n  if(st.i>=deck.length)st.i=0;", "  if(!keep)st.i=0;\n  else if(st.c!=null){const j=deck.findIndex(r=>r.id===st.c);if(j>=0)st.i=j}\n  if(st.i>=deck.length)st.i=0;")
rep("const[db,user]=await Promise.all([claude.use('db'),claude.use('user')]);\n    if(!db||!user)return;\n    const id=await user.id();if(!id)return;",
    "const[db,user]=await Promise.all([claude.use('db'),claude.use('user')]);\n    if(!db||!user){placeWait(false);return}\n    const id=await user.id();if(!id){placeWait(false);return}")
rep("      if(first&&!snap.metadata.fromCache){\n        first=false;", "      const live=!snap.metadata.fromCache,had=first;if(first)placeOpen(remote.place);\n      if(first&&live){\n        first=false;if(placeT&&(!remote.place||(+remote.place.t||0)<placeT))placeSend();")
rep("      if(chX.size){chX.forEach(X=>saveL(X));refresh()}\n    },()=>{", "      if(chX.size){chX.forEach(X=>saveL(X));refresh()}\n      if(had&&(live||remote.place))placeWait(false);\n    },()=>{placeWait(false);")
rep("sync='off';showSync()});\n  }catch(e){}\n})();", "sync='off';showSync()});\n  }catch(e){placeWait(false)}\n})();")
rep("syncHead();\nbuild(true);render();\n}", "syncHead();\nbuild(true);render();\nif(!placeT&&window.claude&&window.claude.use)placeWait(true);\n}")
rep('<i class="sndf" id="sndf" aria-hidden="true"></i>', '<i class="sndf" id="sndf" aria-hidden="true"></i>\n<div class="cover" aria-hidden="true"><i class="mc">部</i></div>')
rep("\n.cdw .snd{z-index:1}", "\n.cdw .snd{z-index:1}\n.cover{position:fixed;inset:0;z-index:20;background:var(--bg);display:grid;place-items:center;opacity:0;visibility:hidden;transition:opacity .25s,visibility 0s .25s}\n.opening .cover{opacity:1;visibility:visible;transition:none}\n.cover i{width:64px;height:64px;border-radius:14px;background:var(--shu);color:#f7f1e6;display:grid;place-items:center;font-size:34px;font-style:normal;transform:rotate(-3deg);animation:breathe 1.6s ease-in-out infinite}\n@keyframes breathe{50%{opacity:.45}}\n@media(prefers-reduced-motion:reduce){.cover i{animation:none}}")
# --- reviews: explain the word that was asked, then say which card it belongs to ---
rep("function compact(id,ex){", """const hiK=(t,r)=>[...t].map(c=>c===r.g||c===r.v?'<em class="gp">'+c+'</em>':c).join('');
function rSent(){
  const r=R[cur.id],w=qn.word;
  if(w)return'<b class="mc">'+hiK(w[0],r)+sayBtn(w[1],'Play the word')+'</b>'+w[1]+' · '+w[2]+' · '+esc(w[3]);
  if(qn.kanji){const e=r.ex.find(e=>e[0]===qn.kanji);return'<b class="mc">'+qn.kanji+'</b>'+esc(e?e[1]:'')+' · has '+r.g+(r.v?' or '+r.v:'')+' in it'}
  return'';
}
const rFrom=()=>{const x=qn.word?[qn.word[0],'word']:qn.kanji?[qn.kanji,'kanji']:null;return x&&x[0]!==R[cur.id].g?'<p class="frm"><b class="mc">'+x[0]+'</b> is an example '+x[1]+' for <b class="mc">'+R[cur.id].g+'</b>, the '+COL.noun+' you’re reviewing:</p>':''};
function compact(id,ex){""")
_i = s.index("  const r=R[id],kx=COL.id==='g'?''"); _j = s.index("  $('fb').innerHTML=", _i)
s = s[:_i] + "  const r=R[id],gs=COL.id==='g'?gSent():rSent();\n" + s[_j:]
rep("r.g+' '+esc(r.m)+' · '+esc(r.k)+kx)", "r.g+' '+esc(r.m)+(gs?'':' · '+esc(r.k)))")
rep("(gs?'<p class=\"gfs\"><span class=\"lb\">Answer</span>'+gs+'</p>':'')+compact(id,0))+\n    '<button class=\"go\" id=\"cont\">Continue</button>';\n  if(ok){$('rv')", "(gs?'<p class=\"gfs\"><span class=\"lb\">Answer</span>'+gs+'</p>':'')+(COL.id==='g'?'':rFrom())+compact(id,0))+\n    '<button class=\"go\" id=\"cont\">Continue</button>';\n  if(ok){$('rv')")
rep("if(w)return'<b class=\"mc\">'+w[0]+sayBtn(w[1],'Play the word')+'</b>'+w[1]+' · '+w[2]+' · '+esc(w[3]);\n  if(sp.type==='part')", "if(w)return'<b class=\"mc\">'+hiK(w[0],r)+sayBtn(w[1],'Play the word')+'</b>'+w[1]+' · '+w[2]+' · '+esc(w[3]);\n  if(sp.type==='part')")
rep("\n.pnote{", "\n.frm{font-size:14px;color:var(--soft);margin:2px 2px 10px}.frm b{color:var(--ink);font-size:16px}\n.pnote{")
# --- answers: what each kanji in the word means ---
KPW = open(ROOT + 'src/kwords.json', encoding='utf-8').read()
from kparts import parts as _kp, W as _KW
_words = re.findall(r'"([^"]+)"', KPW)
_pm = {w: _kp(w) for w in _words if _kp(w)}
assert set(_KW) <= set(_words), set(_KW) - set(_words)
rep("const hiK=(t,r)=>", "const KPT=" + json.dumps(_pm, ensure_ascii=False, separators=(',', ':')) + ";\nconst kpt=(w,r)=>KPT[w]?'<span class=\"wp\">'+KPT[w].map(p=>'<i class=\"mc\">'+hiK(p[0],r)+'</i>&nbsp;'+esc(p[1])).join(' + ')+'</span>':'';\nconst hiK=(t,r)=>")
rep("'</b>'+w[1]+' · '+w[2]+' · '+esc(w[3]);", "'</b>'+w[1]+' · '+w[2]+' · '+esc(w[3])+kpt(w[0],r);", 2)
rep("\n.frm{", "\n.gfs .wp{display:block;margin-top:3px}.gfs .wp i{font-style:normal;color:var(--ink);font-size:17px}\n.frm{")
# --- answers are said aloud, and shown the way they are said ---
from ereads import table as _er
rep("const KPT=", "const ERD=" + json.dumps(_er, ensure_ascii=False, separators=(',', ':')) + r""";
/* the reading worth hearing first: the first kun and on, or these where another one is far more common */
const KMAIN={'一':'ひと(つ)|イチ','二':'ふた(つ)|ニ','三':'みっ(つ)|サン','四':'よん|シ','五':'いつ(つ)|ゴ','六':'むっ(つ)|ロク','八':'やっ(つ)|ハチ','九':'ここの(つ)|キュウ','千':'セン','半':'ハン','円':'エン','天':'テン','語':'ゴ','大':'おお(きい)|ダイ','後':'うし(ろ)|ゴ','入':'はい(る)|ニュウ','食':'た(べる)|ショク','何':'なに|なん'};
/* a lone は is written ハ for the voice, so it isn't read as the particle wa */
const bare=t=>t==='は'?'ハ':t.replace(/[()]/g,''),nmSay=r=>r.k.replace(/ · /g,'、');
/* [reading, romaji, kun or on] for each reading that is said */
function mainRd(r){
  const d=RDG[r.id];if(!d)return[];const km=COL.id==='k'&&qn.type!=='read'&&KMAIN[r.g];
  return(km?km.split('|'):[d[0][0],d[1][0]].filter(Boolean)).map(x=>{const i=d[0].indexOf(x);return i>=0?[x,d[3][i],'kun']:[x,d[4][d[1].indexOf(x)],'on']});
}
const exSay=k=>ERD[k]?sayBtn(bare(ERD[k][0]),'Play '+k):'',exTxt=e=>(ERD[e[0]]?ERD[e[0]].join(' · ')+' · ':'')+esc(e[1]);
/* the reading, name or example under an answer that has no line of its own yet */
function soundLine(ok){
  const r=R[cur.id];
  if(COL.id==='g'){if(!ok&&!prac)return'';const e=r.ex[0];return'<p class="gfs"><span class="lb">Example</span><b class="mc">'+rbh(e[0])+sayBtn(esc(jpPlain(e[0])),'Play the sentence')+'</b>'+esc(e[1])+'</p>'}
  if(COL.id==='k'||qn.type==='read'){
    const m=mainRd(r),b=x=>x.split('(')[0],d=RDG[r.id],rest=(COL.id==='k'?r.k.split(' · '):d[0].concat(d[1])).filter(x=>!m.some(y=>b(y[0]).startsWith(b(x))));
    return'<p class="gfs">'+(ok?'':'<span class="lb">Readings</span>')+'<b class="mc">'+r.g+sayBtn(m.map(x=>bare(x[0])).join('、'),'Play the readings')+'</b>'+m.map(x=>'<span class="'+x[2]+'">'+x[0]+' '+x[1]+'</span>').join(' · ')+(rest.length?'<span class="wp">also '+rest.join(' · ')+'</span>':'')+'</p>';
  }
  return ok?'<p class="gfs"><b class="mc">'+r.g+sayBtn(nmSay(r),'Play the radical name')+'</b>'+r.k+' · '+r.ro.replace(/ \/ /g,' · ')+'</p>':'';
}
/* what is said once an answer is in: always the right answer */
function ansSay(){
  const r=R[cur.id],sp=qn.spec||{},ty=qn.type,ex=k=>ERD[k]?bare(ERD[k][0]):nmSay(r);
  if(COL.id==='g')return jpPlain(qn.build?qn.build.src[0]:qn.ex?qn.ex[0]:qn.conj?qn.conj[2]:r.ex[0][0]);
  const w=qn.word||sp.w;if(w)return w[1];
  if(ty==='part')return nmSay(R[sp.a]);
  if(ty==='odd')return ex(sp.e2[0]);
  if(sp.e)return ex(sp.e[0]);
  if(COL.id==='k'||ty==='read')return mainRd(r).map(x=>bare(x[0])).join('、');
  return nmSay(r);
}
function sayAns(){
  if(!tts||!qn||!qn.done)return;if(sndb&&!sndOn){sndHint(1);return}
  const t=ansSay();speak(t,[...$('fb').querySelectorAll('[data-say]')].find(b=>b.dataset.say===t),1);
}
const KPT=""")
# example kanji: button, reading and romaji
rep("return'<b class=\"mc\">'+qn.kanji+'</b>'+esc(e?e[1]:'')+' · has '+r.g+(r.v?' or '+r.v:'')+' in it'}", "return'<b class=\"mc\">'+qn.kanji+exSay(qn.kanji)+'</b>'+(e?exTxt(e):'')+'<span class=\"wp\">has <i class=\"mc\">'+r.g+'</i>'+(r.v?' or <i class=\"mc\">'+r.v+'</i>':'')+' in it: '+r.k+sayBtn(nmSay(r),'Play the radical name')+'</span>'}")
rep("return'<b class=\"mc\">'+e[0]+'</b>'+esc(e[1])+' · has '+r.g+' and '+R[sp.a].g+(R[sp.a].v?' ('+R[sp.a].v+')':'')+' in it';", "return'<b class=\"mc\">'+e[0]+exSay(e[0])+'</b>'+exTxt(e)+'<span class=\"wp\"><i class=\"mc\">'+r.g+'</i> + <i class=\"mc\">'+R[sp.a].g+'</i>'+(R[sp.a].v?' (<i class=\"mc\">'+R[sp.a].v+'</i>)':'')+' '+R[sp.a].k+sayBtn(nmSay(R[sp.a]),'Play the radical name')+'</span>';")
rep("return'<b class=\"mc\">'+sp.e2[0]+'</b>'+esc(sp.e2[1])+' · no '", "return'<b class=\"mc\">'+sp.e2[0]+exSay(sp.e2[0])+'</b>'+exTxt(sp.e2)+' · no '")
rep("return'<b class=\"mc\">'+r.g+' → '+r.v+'</b>'+esc(r.m);", "return'<b class=\"mc\">'+r.g+' → '+r.v+sayBtn(nmSay(r),'Play the radical name')+'</b>'+r.k+' · '+esc(r.m);")
rep("if(e)return'<b class=\"mc\">'+e[0]+'</b>'+esc(e[1])+(sp.type==='has'", "if(e)return'<b class=\"mc\">'+e[0]+exSay(e[0])+'</b>'+exTxt(e)+(sp.type==='has'")
# grammar answers get a play button too
rep("if(qn.build)return'<b class=\"mc\">'+rbx(qn.build.src[0])+'</b>'", "const pb=t=>sayBtn(esc(jpPlain(t)),'Play the sentence');if(qn.build)return'<b class=\"mc\">'+rbx(qn.build.src[0])+pb(qn.build.src[0])+'</b>'")
rep("if(qn.ex)return'<b class=\"mc\">'+rbh(qn.ex[0])+'</b>'", "if(qn.ex)return'<b class=\"mc\">'+rbh(qn.ex[0])+pb(qn.ex[0])+'</b>'")
rep("' → '+rbx(qn.conj[2])+'</b>'", "' → '+rbx(qn.conj[2])+pb(qn.conj[2])+'</b>'")
# reviews
rep("r.g+' '+esc(r.m)+(gs?'':' · '+esc(r.k)))+'</span></div>'+(gs?'<p class=\"gfs\">'+gs+'</p>':''):", "r.g+' '+esc(r.m))+'</span></div>'+(gs?'<p class=\"gfs\">'+gs+'</p>':soundLine(1)):")
rep("+(COL.id==='g'?'':rFrom())+compact(id,0))+", "+(COL.id==='g'?'':rFrom())+(gs?'':soundLine(0))+compact(id,0))+")
rep("  const c=$('cont');c.focus({preventScroll:true});if(!ok)$('fb').scrollIntoView({behavior:rm.matches?'auto':'smooth',block:'start'});\n}", "  const c=$('cont');c.focus({preventScroll:true});if(!ok)$('fb').scrollIntoView({behavior:rm.matches?'auto':'smooth',block:'start'});sayAns();\n}")
# practice
rep("esc(r.g)+' · '+esc(r.m)+(g?'':' · '+esc(qn.type==='read'?[RDG[r.id][0].join('、'),RDG[r.id][1].join('、')].filter(Boolean).join(' · '):r.k))+'</span>')+'</div>'+(gs?'<p class=\"gfs\">'+gs+'</p>':''):", "esc(r.g)+' · '+esc(r.m)+'</span>')+'</div>'+(gs?'<p class=\"gfs\">'+gs+'</p>':soundLine(1)):")
rep("'<p class=\"gfs\"><span class=\"lb\">Answer</span>'+gs+'</p>':'')+(g?'<div class=\"gform gfm\">", "'<p class=\"gfs\"><span class=\"lb\">Answer</span>'+gs+'</p>':soundLine(0))+(g?'<div class=\"gform gfm\">")
rep("  $('cont').focus({preventScroll:true});if(!ok)$('fb').scrollIntoView({behavior:rm.matches?'auto':'smooth',block:'start'});\n}", "  $('cont').focus({preventScroll:true});if(!ok)$('fb').scrollIntoView({behavior:rm.matches?'auto':'smooth',block:'start'});sayAns();\n}")
# speaking by itself never nags: each message shows once per opening
rep("const sndHint=()=>{if(!sndOn)toast(sndMsg())};", "const told=new Set(),once=m=>{if(!told.has(m)){told.add(m);toast(m)}};\nconst sndHint=auto=>{if(!sndOn){if(auto)once('Sound is off. To hear each answer, tap the speaker button '+(sndb?'at the top right of the question.':'in the corner of the screen.'));else toast(sndMsg())}};\nlet sayN=0;\nconst hush=()=>{sayN++;clearTimeout(offTimer);if(tts)try{tts.stop()}catch(e){}};")
rep("if(tts)try{tts.stop()}catch(e){}", "hush();", s.count("if(tts)try{tts.stop()}catch(e){}"))
rep("const hush=()=>{sayN++;clearTimeout(offTimer);hush();};", "const hush=()=>{sayN++;clearTimeout(offTimer);if(tts)try{tts.stop()}catch(e){}};")
_i = s.index("function speak(t,el){"); _j = s.index("function choose(i){", _i)
s = s[:_i] + r"""function speak(t,el,auto){
  if(!tts)return;if(sayEl)sayEl.classList.remove('on');sayEl=el||null;if(el)el.classList.add('on');
  const note=auto?once:toast,my=++sayN;spoke=false;clearTimeout(offTimer);const t0=performance.now();
  if(onStateOK)offTimer=setTimeout(()=>{if(!spoke&&my===sayN)sndHint(auto)},2500);
  tts.speak(t,{language:'ja'})
   .then(()=>{if(my===sayN&&!spoke&&(onStateOK||performance.now()-t0<300)){clearTimeout(offTimer);sndHint(auto)}})
   .catch(e=>{if(my!==sayN)return;clearTimeout(offTimer);const c=String(e&&e.code||'');if(c==='busy')note('Sound can’t play while you’re dictating.');else if(c==='rate_limited')note('Too many plays in a row. Try again in a moment.');else if(c==='not_granted'||/mute/i.test(c))sndHint(auto)})
   .finally(()=>{if(el&&sayEl===el&&my===sayN){el.classList.remove('on');sayEl=null}});
}
""" + s[_j:]
# turning sound on during an answer or a listening question plays it right away
rep("function sndTold(e){\n", "let sndWas=null;\nfunction sndTold(e){\n  const turned=sndWas===false&&!!e.on;sndWas=!!e.on;\n")
rep("}else sndAt=null;\n  sndPlace();\n}", "}else sndAt=null;\n  sndPlace();\n  if(turned&&rv.classList.contains('open')&&view==='sess'&&qn&&$('fb')){if(qn.done)sayAns();else if($('spk'))say()}\n}")
rep("\n.gfs .wp{", "\n.go[hidden]{display:none}.bpool:empty:has(+.go[hidden]){min-height:0;margin:0 0 14px}\n.gfs span.kun{color:light-dark(#a33a27,#e9967f)}.gfs span.on{color:light-dark(#2c5578,#9cc0dd)}.gfs .kun,.gfs span.on{white-space:nowrap}\n.gfs .wp{")
# --- N5 words: a fourth collection ---
_V = json.load(open(ROOT + 'src/words/voc.json', encoding='utf-8')); _K = json.load(open(ROOT + 'src/words/pack.json'))
sys.path.insert(0, ROOT + 'src/words')
from vdata import SYN as _SYN
_gid = {o['g']: i for i, o in enumerate(_V)}
def _ip(n): return n[1:] if n[0] == '@' else _K['pm'][n]
def _it(n): return n[1:].replace('p', 't') if n[0] == '@' else 'w' + n
_VD = [[o['g'], o['k'], o['mk'], o['ro'], o['m'], o['p'], o['L'], o.get('n', ''), [[a, b, d, r] for a, b, d, r in o['ex']], o.get('fm', []), o.get('cj', []), o['kj'],
        sorted({_gid[w] for st_ in _SYN if o['g'] in st_ for w in st_ if w != o['g'] and w in _gid}), o['met'], _ip(n), _it(n)] for o, n in zip(_V, _K['im'])]
assert len(_gid) == 300
rep("const COLS={\n", "const VD=" + json.dumps(_VD, ensure_ascii=False, separators=(',', ':')) + ";\n" + open(ROOT + 'src/voc.js', encoding='utf-8').read() + "const COLS={\n")
rep("sp:'gsettings',np0:5}\n", "sp:'gsettings',np0:5},\n v:{id:'v',R:VR,RDG:{},T:TV,C:CV,noun:'word',nouns:'words',title:'Words',sub:'単語 · 300 everyday JLPT N5 words',seal:'語',bk:'bushu-voc-v1',sk:'bushu-srs-voc-v1',cp:'w',mp:'x',sp:'vsettings'}\n")
rep("COLS.g.look=[];", "COLS.g.look=[];COLS.v.look=[];")
# pictures: several to a file, one shown at a time
rep("const TH={", "const cell=(k,c,cls)=>{const[f,i]=k.split(':');return'<svg class=\"'+cls+'\" viewBox=\"0 0 640 640\" aria-hidden=\"true\"><image href=\"img/'+f+'.webp'+V+'\" x=\"'+-(i%c)*640+'\" y=\"'+-Math.floor(i/c)*640+'\" width=\"'+c*640+'\" height=\"'+c*640+'\"/></svg>'};\nconst TH={")
_m = re.search(r'const TH=(\{.*?\}),SH=(\{.*?\}\});', s); assert _m
_TH = json.loads(_m[1]); _SH = json.loads(_m[2])
_TH.update({'w' + k: v for k, v in _K['th'].items()}); _SH.update({'v1': {'f': 'ts-v1', 'n': _K['n'][0], 'c': 10}, 'v2': {'f': 'ts-v2', 'n': _K['n'][1], 'c': 10}})
s = s[:_m.start()] + 'const TH=' + json.dumps(_TH, separators=(',', ':')) + ',SH=' + json.dumps(_SH, separators=(',', ':')) + ';' + s[_m.end():]
rep("if(!m)return'<img src=\"img/'+r.ip+'.webp'+V+'\" alt=\"\">';", "if(!m)return r.ip.includes(':')?cell(r.ip,2,'pic'):'<img src=\"img/'+r.ip+'.webp'+V+'\" alt=\"\">';")
rep("const ovl=r=>'<img class=\"ov\" src=\"img/'+r.io+'.webp'+V+'\" alt=\"\">';", "const OV=" + json.dumps(_K['om'], separators=(',', ':')) + ";\nconst ovl=r=>cell(OV[r.io],3,'ov');")
rep("for(const k of [r.ip,r.io].filter(Boolean)){const m=new Image();m.src='img/'+k+'.webp'+V}", "for(const k of [r.ip,r.io&&OV[r.io]].filter(Boolean)){const m=new Image();m.src='img/'+k.split(':')[0]+'.webp'+V}")
rep(".art .ov{position:absolute;", ".art svg{display:block;width:100%;height:100%}\n.art .ov{position:absolute;")
rep(".art img:not(.ov){", ".art img:not(.ov),.art .pic{")
# cards
rep("function dodge(b){", open(ROOT + 'src/voc2.js', encoding='utf-8').read() + "function dodge(b){")
rep("if(COL.id!=='g'&&!b.classList.contains('tight'))", "if(!sen()&&!b.classList.contains('tight'))")
rep("b.classList.remove('tight');if(COL.id==='g')b.style", "b.classList.remove('tight');if(sen())b.style")
rep("  card.innerHTML=COL.id==='g'?", "  card.innerHTML=COL.id==='v'?'<div class=\"face fr\">'+stamp+vFront(r)+'</div><div class=\"face bk\">'+stamp+vBack(r)+'</div>':COL.id==='g'?")
rep("e.target.closest('.say,.exb,.exg,[data-rad]')", "e.target.closest('.say,.exb,.exg,[data-rad],[data-kan]')")
rep("if(c){openRad(+c.dataset.rad);return}", "if(c){openRad(+c.dataset.rad);return}const kn=e.target.closest('[data-kan]');if(kn){openKan(+kn.dataset.kan);return}")
rep("document.body.classList.toggle('col-g',COL.id==='g');", "document.body.classList.toggle('col-g',sen());document.body.classList.toggle('col-v',COL.id==='v');")
# reviews and practice
rep("const r=R[id];if(COL.id==='g')return'<div class=\"paper cc gcc\">'+(st.pics?'<div class=\"art\">'+img(r)+'</div>':'')+gBack(r,0)+'</div>';", "const r=R[id];if(sen())return'<div class=\"paper cc gcc\">'+(st.pics?'<div class=\"art\">'+img(r)+'</div>':'')+(COL.id==='v'?vBack(r,0):gBack(r,0))+'</div>';")
rep("  if(fresh||failed)return Math.random()<.5?'mean':'glyph';\n", "  if(COL.id==='v'&&(fresh||failed))return Math.random()<.5?'mean':'pat';\n  if(fresh||failed)return Math.random()<.5?'mean':'glyph';\n")
rep("  const pool=COL.id==='k'?", "  const li=tts&&SET.listen,pool=COL.id==='v'?[['mean',3],['pat',3],['spell',2],['fill',3]].concat(allN5(r)?[['read',2]]:[],r.cj.length?[['conj',2]]:[],li?[['listen',1],['hear',1]]:[]):COL.id==='k'?")
rep("  if(tts&&SET.listen)pool.push(['listen',1]);", "  if(li)pool.push(['listen',1]);")
rep("function ask(){\n  if(COL.id==='g'){gAsk();return}", "function ask(){\n  if(COL.id==='g'){gAsk();return}\n  if(COL.id==='v'){vAsk();return}")
rep("Q:COL.id==='g'?pQueue(id):cQueue(id)", "Q:COL.id==='g'?pQueue(id):COL.id==='v'?vQueue(id):cQueue(id)")
rep("if(COL.id==='g')gAsk(sp);else cAsk(sp)", "if(COL.id==='g')gAsk(sp);else if(COL.id==='v')vAsk(sp);else cAsk(sp)")
rep("gs=COL.id==='g'?gSent():rSent();", "gs=COL.id==='g'?gSent():COL.id==='v'?vSent():rSent();")
rep("(COL.id==='g'?esc(r.g)+' · '+esc(r.m):r.g+' '+esc(r.m))", "(COL.id==='g'?esc(r.g)+' · '+esc(r.m):COL.id==='v'?'':r.g+' '+esc(r.m))")
rep("+(COL.id==='g'?'':rFrom())+", "+(sen()?'':rFrom())+")
rep("g=COL.id==='g',gs=g?gSent():cSent();", "g=COL.id==='g',gs=g?gSent():COL.id==='v'?vSent():cSent();")
rep("(COL.id==='g'?'':' psk')", "(sen()?'':' psk')")
rep("  if(COL.id==='g')return jpPlain(qn.build?", "  if(COL.id==='v')return qn.ex?jpPlain(qn.ex[0]):qn.conj?jpPlain(qn.conj[2]):bare(r.k);\n  if(COL.id==='g')return jpPlain(qn.build?")
# spelling has spare tiles, so any length can be checked
rep("$('bchk').disabled=B.line.length!==B.tiles.length}", "$('bchk').disabled=B.free?!B.line.length:B.line.length!==B.tiles.length}")
rep("if(qn.done||B.line.length!==B.tiles.length)return;", "if(qn.done||(B.free?!B.line.length:B.line.length!==B.tiles.length))return;")
rep("(COL.id==='g'?'New grammar points come in lesson order.':", "(COL.id==='g'?'New grammar points come in lesson order.':COL.id==='v'?'New words mix the themes, a few from each, most useful first.':")
# menu
_kb = re.search(r'(<button class="vi" role="menuitemradio" data-col="k" aria-checked="false">.*?</button>)', s).group(1)
_vb = _kb.replace('data-col="k"', 'data-col="v"').replace('>漢<', '>語<').replace('N5 Kanji<small>80 kanji · JLPT N5</small>', 'N5 Words<small>300 words · N5</small>')
assert 'N5 Words' in _vb and '>語<' in _vb
rep(_kb, _kb + '\n      ' + _vb)
rep("\n.gfs .wp{", "\n.vw{line-height:1.5;font-size:var(--vs,32px)}.vw .say{margin:-6px 0 -6px 6px}.vw rt{font-size:.42em}\n.vro{font-size:14.5px;color:var(--soft);display:flex;flex-wrap:wrap;gap:4px 10px;align-items:center;margin-top:2px}.vro span{font-size:12.5px;padding:2px 9px;border-radius:10px;background:var(--wash);color:var(--ink)}"
    "\n.vfm{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin-top:11px}.vfm .vfb{position:relative;display:block;text-align:left;padding:7px 26px 7px 12px;border-radius:12px;background:var(--wash);color:inherit;border:0}.vfb .lb{display:block;font-size:11.5px;color:var(--soft);letter-spacing:0;text-transform:none;margin:0}.vfb b{font-size:18px;font-weight:700;line-height:1.7;overflow-wrap:anywhere}.vfb .ks{position:absolute;right:8px;top:9px}"
    "\n.vkj{margin-top:12px;padding-top:10px;border-top:1px solid var(--line);text-align:left;align-items:flex-start}.vkj .chips{display:flex;flex-direction:row;flex-wrap:wrap;justify-content:flex-start;gap:8px;margin-top:4px}\n.qc .gq rt{font-size:.3em}.op .gop rt{font-size:.55em}"
    "\n.gfs .wp{")
s, _n = re.subn(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Flash cards for learning Japanese, with watercolour paintings in a Hokusai-like style on cream paper. Four collections: 101 kanji radicals, the 80 JLPT N5 kanji, 300 N5 vocabulary words by theme, and 60 N5 grammar patterns. Tap a card to turn it for readings, romaji, meaning and example sentences read aloud. Each collection has practice questions and its own spaced-repetition reviews, like an Anki deck.">', s); assert _n == 1
# --- search ---
rep("\n  <button class=\"fbtn\" id=\"fbtn\"", "\n  <button class=\"ib gb\" id=\"srb\" title=\"Search\" aria-label=\"Search\"><svg viewBox=\"0 0 24 24\"><circle cx=\"10.5\" cy=\"10.5\" r=\"6.2\"/><path d=\"M15.2 15.2L20 20\"/></svg></button>\n  <button class=\"fbtn\" id=\"fbtn\"")
rep("<section class=\"sheet\" id=\"sheet\"", """<section class="sheet srch" id="srch" role="dialog" aria-modal="true" aria-label="Search">
  <div class="srh"><div class="srf"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.2"/><path d="M15.2 15.2L20 20"/></svg><input id="sq" type="text" enterkeyhint="search" autocomplete="off" autocorrect="off" autocapitalize="none" spellcheck="false" aria-label="Search in romaji, kana or English"><button id="sqx" aria-label="Clear" hidden><svg viewBox="0 0 24 24"><path d="M7 7l10 10M17 7L7 17"/></svg></button></div><button class="srcl" id="srcl">Cancel</button></div>
  <div id="srr" class="srr" aria-live="polite"></div>
</section>
<section class="sheet" id="sheet\"""")
rep(".sheet.open{display:block}", """.sheet.open{display:block}
.srch{padding-top:0}
.srh{position:sticky;top:0;z-index:2;display:flex;align-items:center;gap:4px;max-width:560px;margin:0 auto;padding:max(14px,env(safe-area-inset-top)) 0 10px;background:var(--bg)}
.srf{flex:1;min-width:0;display:flex;align-items:center;gap:9px;height:48px;padding:0 4px 0 14px;border-radius:24px;background:var(--card);border:1px solid var(--line)}
.srf:focus-within{border-color:var(--ink)}
.srf svg{width:20px;height:20px;flex:none;fill:none;stroke:var(--soft);stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.srf input{flex:1;min-width:0;height:46px;border:0;outline:0;background:none;color:inherit;font:inherit;font-size:17px;padding:0}
.srf input::placeholder{color:var(--soft);opacity:1}
.srf button{width:40px;height:40px;flex:none;display:grid;place-items:center;border-radius:50%}.srf button[hidden]{display:none}
.srcl{height:48px;padding:0 4px 0 10px;font-size:15.5px;font-weight:500}
.srr{max-width:560px;margin:0 auto;padding-bottom:45vh}
.srr h3{display:flex;align-items:baseline;gap:8px;margin:16px 2px 7px;font-size:15px;font-weight:700}.srr h3 small{font-size:13px;font-weight:400;color:var(--soft)}
.srg{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden}
.srw{display:grid;grid-template-columns:52px minmax(0,1fr);column-gap:12px;align-items:center;width:100%;text-align:left;padding:9px 14px 9px 9px;position:relative}
.srw+.srw{border-top:1px solid var(--line)}
.srw .th{grid-row:1/4;width:52px;height:52px;border-radius:10px;background-color:#f3eee4;background-repeat:no-repeat;align-self:center}
.srw>span{display:block;min-width:0}
.sg2{font-size:24px;font-weight:800;line-height:1.25}.sg2.sgl{font-size:19px;line-height:1.35}.sg2 small{font-size:17px;font-weight:700;color:var(--soft);margin-left:8px}
.sm2{font-size:15px;line-height:1.35}
.sk2{font-size:13.5px;line-height:1.4;color:var(--soft);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.sk2 mark{background:none;color:light-dark(#a33a27,#e9967f);font-weight:600}
.srw:active{background:color-mix(in srgb,var(--ink) 7%,transparent)}
.srm{display:block;margin:4px auto 0;min-height:44px;padding:0 18px;color:var(--soft);font-size:14.5px;text-decoration:underline}
.srn{padding:18px 6px;color:var(--soft);font-size:15.5px;line-height:1.5;text-align:center}.srn p{margin:0 auto 10px;max-width:360px;text-wrap:balance}
.srnt{margin:10px 4px 0;color:var(--soft);font-size:14.5px}
.srt{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin-top:16px}.srt button{min-height:44px;padding:0 18px;border:1px solid var(--line);border-radius:22px;color:var(--ink);font-size:16px}
.rbk{display:inline-flex;align-items:center;gap:3px;margin:-13px -8px -13px -8px;padding:13px 8px;color:var(--ink);font-size:13.5px;line-height:18px}.rbk svg{width:16px;height:16px;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}.rbk span{max-width:176px;overflow:hidden;text-overflow:ellipsis}
@media(max-width:420px){.fbtn em{display:none}.fbar{gap:7px}.fbtn{padding:0 10px 0 14px;gap:6px}.lrn{padding:0 12px}.lrn[aria-pressed=true] svg{display:none}}
@media(max-width:385px){h1{font-size:23px}.seal{width:30px;height:30px;font-size:17px;margin-right:2px}.ct{gap:3px}.rvp{gap:6px;padding:0 9px 0 13px}.rvp>svg{display:none}.fbar{gap:6px}.fbtn,.lrn{font-size:13.5px}.fbtn{gap:4px;padding:0 8px 0 12px}.fbtn svg{width:16px;height:16px}.lrn{padding:0 10px}}
@media(max-width:345px){h1{font-size:21px}.lrn i{display:none}.lrn{text-transform:capitalize}.colb .seal{display:none}}
.lrn i{font-style:normal}.card.qf{outline:none}""")
rep("</svg>Still learning</button>", "</svg><span><i>Still </i>learning</span></button>")
rep("const go=d=>{if(!deck.length)return;", open(ROOT + 'src/search.js', encoding='utf-8').read() + "const go=d=>{if(!deck.length)return;")
rep("$('pos').textContent='Deck empty';updRb();return;", "ret=null;$('pos').textContent='Deck empty';updRb();return;")
rep("  $('pos').textContent='Card '+(st.i+1)+' of '+deck.length;\n", "  posLine();\n")
rep("  if($('sheet').classList.contains('open')){if(e.key==='Escape')closeSheet();return}\n", "  if($('sheet').classList.contains('open')){if(e.key==='Escape')closeSheet();return}\n  if($('srch').classList.contains('open')){if(e.key==='Escape')closeFind(1);return}\n")
rep("  else if(e.key==='r'&&!e.metaKey&&!e.ctrlKey)openRv();", "  else if(e.key==='/'){e.preventDefault();openFind()}\n  else if(e.key==='r'&&!e.metaKey&&!e.ctrlKey)openRv();")
rep("if($('sheet').classList.contains('open')||$('fm').classList.contains('open'))return null;", "if($('sheet').classList.contains('open')||$('fm').classList.contains('open')||$('srch').classList.contains('open'))return null;")
rep("rv.classList.contains('open')||$('sheet').classList.contains('open')||", "rv.classList.contains('open')||$('srch').classList.contains('open')||$('sheet').classList.contains('open')||")
rep("for(const e of[rv,$('sheet'),$('fm')])", "for(const e of[rv,$('sheet'),$('fm'),$('srch')])")
rep("function openKan(ki){setCol('k');st.f='all';st.lo=false;build();st.i=Math.max(0,deck.findIndex(r=>r.id===ki));save();render();card.focus({preventScroll:true})}", "function openKan(ki){openCard('k',ki)}")
rep("function openRad(ri){setCol('r');st.f='all';st.lo=false;build();st.i=Math.max(0,deck.findIndex(r=>r.id===ri));save();render();card.focus({preventScroll:true})}", "function openRad(ri){openCard('r',ri)}")
rep("syncHead();\nbuild(true);render();\n", open(ROOT + 'src/search2.js', encoding='utf-8').read() + "syncHead();\nbuild(true);render();\n")
# the word on a card had the same class name as the menu holder at the top
rep('<div class="gpb mc vw"', '<div class="gpb mc vwd"'); rep("\n.vw{line-height:1.5;font-size:var(--vs,32px)}.vw .say{margin:-6px 0 -6px 6px}.vw rt{font-size:.42em}", "\n.vwd{line-height:1.5;font-size:var(--vs,32px)}.vwd .say{margin:-6px 0 -6px 6px}.vwd rt{font-size:.42em}")
# --- phone & tech words: a fifth collection, built on the same cards as the N5 words ---
_T = json.load(open(ROOT + 'src/tech/tech.json', encoding='utf-8')); _P = json.load(open(ROOT + 'src/tech/tpack.json'))
_tid = {o['g']: i for i, o in enumerate(_T)}; assert len(_tid) == 99 == len(_P)
_TDD = [[o['g'], o['k'], o['mk'], o['ro'], o['m'], o['p'], o['L'], o['n'], o['ex'], o['fm'], o['cj'], o['kj'], sorted(_tid[w] for w in o['x']), o['q'], o['u'], ip] for o, ip in zip(_T, _P)]
rep("const COLS={\n", "const XDT=" + json.dumps(_TDD, ensure_ascii=False, separators=(',', ':')) + ";\n" + open(ROOT + 'src/tech.js', encoding='utf-8').read() + "const COLS={\n")
rep("cp:'w',mp:'x',sp:'vsettings'}\n", "cp:'w',mp:'x',sp:'vsettings',wd:1},\n t:{id:'t',R:XR,RDG:{},T:XTH,C:XCT,noun:'word',nouns:'words',cn:'tech words',title:'Tech',sub:'電 · 99 words for phones and computers',seal:'電',bk:'bushu-tech-v1',sk:'bushu-srs-tech-v1',cp:'y',mp:'z',sp:'tsettings',wd:1}\n")
rep("COLS.v.look=[];", "COLS.v.look=[];COLS.t.look=[];")
_m = re.search(r'const TH=(\{.*?\}),SH=(\{.*?\}\});', s); assert _m
_TH = json.loads(_m[1]); _SH = json.loads(_m[2])
_TH.update({f'y{i:03d}': ['t1', i] for i in range(99)}); assert 't1' not in _SH; _SH['t1'] = {'f': 'ts-t1', 'n': 99, 'c': 10}
s = s[:_m.start()] + 'const TH=' + json.dumps(_TH, separators=(',', ':')) + ',SH=' + json.dumps(_SH, separators=(',', ':')) + ';' + s[_m.end():]
# everything the word cards do, both collections do
rep("const sen=()=>COL.id==='g'||COL.id==='v';", "const wd=()=>!!COL.wd,sen=()=>COL.id==='g'||wd();")
rep("  if(COL.id==='v'&&(fresh||failed))return Math.random()<.5?'mean':'pat';\n", "  if(wd()&&(fresh||failed))return Math.random()<.5?'mean':'pat';\n")
rep("pool=COL.id==='v'?[['mean',3]", "pool=COL.id==='t'?[['mean',2],['pat',3],['tap',3],['fill',3],['spell',1]].concat(tRead(r)?[['read',2]]:[],r.u&&r.u[0]!=='ic'?[['seen',2]]:[],r.cj.length?[['conj',2]]:[],li?[['listen',1],['hear',1]]:[]):COL.id==='v'?[['mean',3]")
rep("COL.id==='v'?vQueue(id):", "COL.id==='t'?tQueue(id):COL.id==='v'?vQueue(id):")
s = s.replace("COL.id==='v'?vQueue(id):", "@@1").replace(":COL.id==='v'?[['mean',3]", "@@2")
_n = s.count("COL.id==='v'"); s = s.replace("COL.id==='v'", "wd()"); assert _n == 10, _n
s = s.replace("@@1", "COL.id==='v'?vQueue(id):").replace("@@2", ":COL.id==='v'?[['mean',3]")
rep("function vQueue(id){", open(ROOT + 'src/tech2.js', encoding='utf-8').read() + "function vQueue(id){")
rep("+vForms(r)+(r.mn?", "+(n===0||COL.id!=='t'?'':tSeen(r))+vForms(r)+(r.mn?")
rep("+word(rbq(r.mk));pick([r].concat(far()),r,x=>esc(x.m))}", "+word(COL.id==='t'?esc(r.g):rbq(r.mk));pick([r].concat(far()),r,x=>esc(x.m))}\n  else if(type==='tap'){prompt=q('Which word do you look for?')+'<div class=\"mean tapq\">'+esc(r.q)+'</div>';pick([r].concat(far(x=>!TGEN.has(x.g))),r,x=>mc(esc(x.g)))}\n  else if(type==='seen'){prompt=q('What does the marked word mean?')+mockH(r);pick([r].concat(far()),r,x=>esc(x.m))}")
rep("?'<div class=\"vfm\">'+r.fm", "?'<div class=\"vfm'+(r.fm.some(f=>jpPlain(f[1]).length>6)?' stk':'')+'\">'+r.fm")
# search
rep("}else if(X.id==='v'){\n    add(r.k", "}else if(X.wd){\n    add(r.k")
rep("else if(X.id==='v')a=(hasK", "else if(X.wd)a=(hasK")
assert "X.id==='v'" not in s
rep("v:'N5 Words',g:'N5 Grammar'}", "v:'N5 Words',g:'N5 Grammar',t:'Tech'}")
rep("v:['neko','ねこ','cat'],", "v:['neko','ねこ','cat'],t:['hozon','ほぞん','save'],")
rep("X.R.length+' '+X.nouns)", "X.R.length+' '+(X.cn||X.nouns))")
# menu
_tb = _vb.replace('data-col="v"', 'data-col="t"').replace('>語<', '>電<').replace('N5 Words<small>300 words · N5</small>', 'Tech<small>99 words · phones</small>')
assert '>電<' in _tb and 'data-col="t"' in _tb
rep(_vb, _vb + '\n      ' + _tb)
rep("Four collections: 101 kanji radicals, the 80 JLPT N5 kanji, 300 N5 vocabulary words by theme, and 60 N5 grammar patterns.", "Five collections: 101 kanji radicals, the 80 JLPT N5 kanji, 300 N5 vocabulary words by theme, 99 words for phones, apps and computers, and 60 N5 grammar patterns.")
rep("\n.gfs .wp{", """
.mkw{margin-top:12px;text-align:left}.mkw .lb{font-size:11.5px;color:var(--soft)}.mkw p{margin:6px 0 0;font-size:13.5px;line-height:1.4;color:var(--soft)}
.mock{margin-top:5px;font-size:16px;line-height:1.35;color:#23211d;text-align:left}.qc .mock{margin:14px auto 2px;max-width:310px}
.mock mark{background:#f3d3c9;color:#8f2f1e;font-weight:700;border-radius:5px;padding:1px 4px;margin:0 -2px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.mb{background:#fff;border:1px solid #d9d0c0;border-radius:14px;overflow:hidden}.mb span{min-width:0;overflow-wrap:anywhere}
.mb svg{width:18px;height:18px;flex:none;fill:none;stroke:#8d8475;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.mr{display:flex;align-items:center;gap:10px;min-height:44px;padding:4px 12px 4px 14px}.mr+.mr{border-top:1px solid #e8e1d4}.mr span{flex:1}.mr em{font-style:normal;color:#6f675a}
.msw{width:44px;height:26px;border-radius:13px;background:#d6cfc2;position:relative;flex:none}.msw::after{content:"";position:absolute;left:2px;top:2px;width:22px;height:22px;border-radius:50%;background:#fff}.msw.on{background:#4f8a5b}.msw.on::after{left:20px}
.m-ic .mb{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:4px;padding:12px 6px 9px;background:#dbe3e6}.mi{display:flex;flex-direction:column;align-items:center;gap:5px;text-align:center}.mi .th{width:46px;height:46px;border-radius:11px;background-color:#f3eee4;background-repeat:no-repeat}.mi b{font-size:11px;font-weight:500;white-space:nowrap}.mi mark{margin:0;padding:1px 3px}
.m-bt .mb{background:none;border:0;border-radius:0;display:grid;gap:7px;overflow:visible}.m-bt span{display:block;text-align:center;padding:9px 12px;border-radius:12px;background:#fff;border:1px solid #d9d0c0}
.m-li span{display:block;padding:10px 14px}.m-li span+span{border-top:1px solid #e8e1d4}.mock .bad{color:#b3261e}
.m-al .mb{max-width:290px;margin:0 auto;text-align:center}.m-al p{margin:0;padding:14px 14px 12px;font-size:15.5px;font-weight:700;color:#23211d;line-height:1.45}.mab{display:flex;border-top:1px solid #e8e1d4}.mab span{flex:1;padding:10px 6px}.mab span+span{border-left:1px solid #e8e1d4}
.m-br .mb{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:8px;padding:11px 14px}.m-br span:last-child{text-align:right}.m-br .mt{font-weight:700}
.m-tb .mb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px;padding:11px 4px;text-align:center;font-size:13.5px}
.m-mn .mb{display:flex;flex-wrap:wrap;width:fit-content;max-width:100%;margin:0 auto;font-size:15px}.m-mn span{padding:9px 13px}.m-mn span+span{border-left:1px solid #e8e1d4}
.m-st .mb{display:flex;align-items:center;gap:11px;padding:10px 12px}.mico{width:42px;height:42px;border-radius:10px;background:#b8402b;color:#fff;font-style:normal;font-weight:800;font-size:23px;display:grid;place-items:center;flex:none}.m-st b{flex:1;min-width:0;font-weight:500;font-size:15px}.mget{padding:6px 13px;border-radius:16px;background:#ece6da;font-size:14.5px;flex:none}
.m-sr .mb,.m-fd .mb{display:flex;align-items:center;gap:8px;padding:10px 13px}.m-sr span,.m-fd span{color:#6f675a}
.m-sl .mb{display:flex;align-items:center;gap:14px;padding:12px 16px}.mtr{flex:1;height:6px;border-radius:3px;background:linear-gradient(90deg,#6f675a 60%,#ddd5c7 60%);position:relative}.mtr::after{content:"";position:absolute;left:calc(60% - 11px);top:-8px;width:22px;height:22px;border-radius:50%;background:#fff;border:1px solid #cfc6b6}
.m-pw .mb{display:flex;align-items:center;gap:12px;padding:5px;border-radius:28px;max-width:290px;margin:0 auto}.mkn{width:44px;height:44px;border-radius:50%;background:#f0ebe1;display:grid;place-items:center;flex:none}.mkn svg{stroke:#b3261e}
.vfm.stk{grid-template-columns:minmax(0,1fr)}@media(max-width:370px){.vfb b{font-size:16px}}@media(max-width:345px){.vfm{grid-template-columns:minmax(0,1fr)}}
.tapq{font-size:19px!important;line-height:1.5;text-wrap:balance}
.gfs .wp{""")
# --- the title as renamed by the owner; radical names are shown on the card but no longer tested ---
rep("<title>Kanji radical cards</title>", "<title>Kanji Cards</title>")
rep(":[['mean',3],['glyph',3],['name',2]];", ":[['mean',3],['glyph',3]];")
rep("  if(li)pool.push(['listen',1]);\n", "  if(li&&COL.id!=='r')pool.push(['listen',1]);\n")
rep("concat(order([{type:'name'}].concat(some,ks.slice(0,8-some.length))))", "concat(order(some.concat(ks.slice(0,9-some.length))))")
rep("(tts?'<div class=\"setrow\" style=\"margin-top:6px\"><span>Listening questions", "(tts&&COL.id!=='r'?'<div class=\"setrow\" style=\"margin-top:6px\"><span>Listening questions")
# --- the N5 kanji grouped by radical: a full-screen list opened from the section menu ---
import importlib.util as _iu
_sp = _iu.spec_from_file_location('brdata', ROOT + 'src/byrad/data.py'); _bd = _iu.module_from_spec(_sp); _sp.loader.exec_module(_bd)
_bg, _bo, _ba, _bk, _bd_KD = _bd.build(s); _js = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
rep("$('srb').onclick=openFind;", "const BRG=" + _js(_bg) + ",BRO=" + _js(_bo) + ",BRA=" + _js(_ba) + ",BRK=" + _js([_bk[i] for i in range(80)]) + ";\n" + open(ROOT + 'src/byrad.js', encoding='utf-8').read() + "$('srb').onclick=openFind;")
_kb = re.search(r'\n      <button class="vi" role="menuitemradio" data-col="k".*?</button>', s)[0]
rep(_kb, _kb + '\n      <button class="vi" role="menuitem" id="cmbr"><span class="cs mc" aria-hidden="true">組</span><span>Kanji by radical<small>80 N5 kanji, grouped</small></span></button>')
rep('<section class="sheet srch" id="srch"', '<section class="sheet byr" id="byr" tabindex="-1" role="dialog" aria-modal="true" aria-label="N5 kanji by radical">\n  <div class="brs" id="brs"><div class="sh"><h2 class="mc">Kanji by radical</h2><button class="ib" id="brx" aria-label="Close"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div><div class="brj" id="brj" role="group" aria-label="Jump to a radical"></div></div>\n  <div id="brb" class="brb"></div>\n</section>\n<section class="sheet srch" id="srch"')
rep("||$('srch').classList.contains('open')||$('sheet').classList.contains('open')||$('fm').classList.contains('open')||card", "||$('srch').classList.contains('open')||$('byr').classList.contains('open')||$('sheet').classList.contains('open')||$('fm').classList.contains('open')||card")
rep("  if($('srch').classList.contains('open')){if(e.key==='Escape')closeFind(1);return}\n", "  if($('srch').classList.contains('open')){if(e.key==='Escape')closeFind(1);return}\n  if($('byr').classList.contains('open')){if(e.key==='Escape')closeBr(1);return}\n")
rep("||$('srch').classList.contains('open'))return null;", "||$('srch').classList.contains('open')||$('byr').classList.contains('open'))return null;")
rep("[rv,$('sheet'),$('fm'),$('srch')]", "[rv,$('sheet'),$('fm'),$('srch'),$('byr')]")
rep("st.i=Math.max(0,i);save();render();softFocus();\n}\nfunction posLine", "st.i=Math.max(0,i);save();render();if(q.pg!=null)openBr(q.pg);else softFocus();\n}\nfunction posLine")
rep("<span>Back to <b class=\"mc\">'+esc(o.g)+'</b></span>", "<span>'+(ret.pg!=null?'Back to the list':'Back to <b class=\"mc\">'+esc(o.g)+'</b>')+'</span>")
rep("\n.srch{padding-top:0}", """
.byr{padding-top:0;outline:none}.brs{position:sticky;top:0;z-index:2;background:var(--bg);margin:0 calc(0px - max(16px,env(safe-area-inset-right))) 0 calc(0px - max(16px,env(safe-area-inset-left)));padding-top:max(14px,env(safe-area-inset-top));border-bottom:1px solid var(--line)}
.brs .sh{max-width:560px;margin:0 auto;padding:0 max(16px,env(safe-area-inset-right)) 0 max(16px,env(safe-area-inset-left))}.brs .sh h2{font-size:26px}
.brj{display:flex;gap:7px;overflow-x:auto;padding:8px max(16px,env(safe-area-inset-right)) 10px max(16px,env(safe-area-inset-left));scrollbar-width:none;max-width:592px;margin:0 auto}.brj::-webkit-scrollbar{display:none}
.brj button{flex:none;display:flex;align-items:center;gap:6px;min-height:44px;padding:0 13px;border:1px solid var(--line);border-radius:22px;background:var(--card);font-size:13.5px;color:var(--soft)}.brj b{font-size:19px;font-weight:700;color:var(--ink);line-height:1}.brj button:active{background:var(--wash)}
.brb{max-width:560px;margin:0 auto;padding-bottom:24px}.bri{margin:14px 2px 4px;font-size:14.5px;line-height:1.5;color:var(--soft)}
.brg{margin-top:26px}.brg h3{margin:0}.brh{display:flex;align-items:center;justify-content:space-between;gap:12px;font-weight:400}.brq{display:flex;align-items:center;gap:12px;min-width:0;min-height:44px;text-align:left}button.brq{padding-right:8px;border-radius:14px}button.brq:active{background:var(--wash)}.brh .th{width:58px;height:58px;flex:none;border-radius:13px;background-color:#f3eee4;background-repeat:no-repeat}
.bh{flex:1;min-width:0;display:flex;flex-wrap:wrap;align-items:center;gap:0 11px}.bh b{font-size:31px;font-weight:800;line-height:1.15}.bh b small{font-size:21px;margin-left:7px;color:var(--soft);font-weight:700}.bh>span{display:inline-flex;align-items:center;gap:3px;font-size:17px}.bh svg{width:17px;height:17px;flex:none;fill:none;stroke:var(--soft);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.brh em{font-style:normal;font-size:13.5px;color:var(--soft);flex:none;padding-right:4px}
.brt{font-size:21px;font-weight:700}.brn{margin:7px 2px 10px;font-size:14.5px;line-height:1.45;color:var(--soft);text-wrap:pretty}
.brl{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden}
.brw{display:grid;grid-template-columns:54px minmax(0,1fr);column-gap:10px;width:100%;text-align:left;padding:10px 14px 11px 10px}.brw+.brw{border-top:1px solid var(--line)}.brw:active{background:var(--wash)}
.brw>b{grid-row:1/4;align-self:center;text-align:center;font-size:40px;font-weight:800;line-height:1.15}.bm{font-size:16px;line-height:1.35}.bd{display:flex;flex-wrap:wrap;gap:0 12px;font-size:14.5px;line-height:1.45}.bd i{font-style:normal}.bd .kun{color:light-dark(#a33a27,#e9967f)}.bd .on{color:light-dark(#2c5578,#9cc0de)}
.bc{display:flex;flex-wrap:wrap;gap:5px 6px;margin-top:5px}.bp{display:inline-flex;align-items:center;gap:5px;min-height:26px;padding:1px 9px 1px 7px;border-radius:13px;background:var(--wash);font-size:13px}.bp b{font-size:16px;font-weight:700;line-height:1}.bp.mn{background:light-dark(#f0d5cb,#5a2d23);color:light-dark(#7d2917,#f6d5ca)}.bs{font-size:13px;color:var(--soft);line-height:26px}.bc:empty{display:none}
.bro{display:grid;grid-template-columns:repeat(auto-fill,minmax(158px,1fr));gap:8px}.bro button{display:grid;grid-template-columns:minmax(0,1fr) 16px minmax(0,1fr);align-items:center;gap:4px;padding:10px 6px;background:var(--card);border:1px solid var(--line);border-radius:14px;text-align:center}.bro button:active,.bra button:active{background:var(--wash)}
.bro span{font-size:13px;line-height:1.25;color:var(--soft);min-width:0;overflow-wrap:anywhere}.bro b{display:block;font-size:27px;font-weight:800;line-height:1.2;color:var(--ink)}.bro svg{width:16px;height:16px;fill:none;stroke:var(--soft);stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.bra{display:grid;grid-template-columns:repeat(auto-fill,minmax(82px,1fr));gap:8px}.bra button{padding:9px 4px 10px;background:var(--card);border:1px solid var(--line);border-radius:14px;text-align:center}.bra b{display:block;font-size:31px;font-weight:800;line-height:1.2}.bra span{font-size:13px;color:var(--soft)}
.srch{padding-top:0}""")
# --- opening a card in another section goes straight to it, without drawing that section's last card first ---
rep("function setCol(id){", "function setCol(id,quiet){")
rep("  syncHead();build(true);save();render();\n}\nfunction openRad", "  syncHead();if(quiet)return;build(true);save();render();\n}\nfunction openRad")
rep("  if(COL.id!==col)setCol(col);\n", "  if(COL.id!==col)setCol(col,1);\n")
rep("if(!q)return;if(COL.id!==q.col)setCol(q.col);\n", "if(!q)return;if(COL.id!==q.col)setCol(q.col,1);\n")
# --- characters light up as they are said ---
_sy = open(ROOT + 'src/sync.js', encoding='utf-8').read().replace('@SPLIT@', open(ROOT + 'src/split.txt', encoding='utf-8').read().strip())
rep("function speak(t,el,auto){", _sy + "function speak(t,el,auto){")
rep("if(el)el.classList.add('on');\n  const note=auto?once:toast,my=++sayN;", "if(el)el.classList.add('on');syStart(t,el);\n  const note=auto?once:toast,my=++sayN;")
rep(".then(()=>{if(my===sayN&&!spoke", ".then(r=>{if(my===sayN&&r)syLearn(t,r.playedMs);if(my===sayN&&!spoke")
rep(".finally(()=>{if(el&&sayEl===el", ".finally(()=>{if(my===sayN)syOff();if(el&&sayEl===el")
rep("const hush=()=>{sayN++;clearTimeout(offTimer);", "const hush=()=>{sayN++;syOff();clearTimeout(offTimer);")
rep("if(state==='speaking'){spoke=true;clearTimeout(offTimer)}});onStateOK=true}catch(e){}", "if(state==='speaking'){spoke=true;clearTimeout(offTimer);if(!syEv)syPos(0)}});onStateOK=true}catch(e){}try{t.onPosition(({ms})=>syPos(ms));syEv=true}catch(e){}")
rep("em.gp{font-style:normal;", "s-y.sy{position:relative;z-index:0;color:light-dark(#23201c,#fff6e2)}s-y.sy::before{content:\"\";position:absolute;z-index:-1;left:-.05em;right:-.05em;top:50%;height:1.18em;margin-top:-.56em;border-radius:.2em;background:light-dark(#efcf86,#7d5e22);animation:syi .12s ease-out}@keyframes syi{from{opacity:0}}\n.card s-y.sy,.paper s-y.sy{color:#23201c}.card s-y.sy::before,.paper s-y.sy::before{background:#efcf86}\nem.gp{font-style:normal;")
rep("  card.setAttribute('aria-label',r.g+' flash card, tap to turn');\n  posLine();", "  syPrep();card.setAttribute('aria-label',r.g+' flash card, tap to turn');\n  posLine();")
rep("document.body.classList.add('tts');sndPlace();", "document.body.classList.add('tts');syPrep();sndPlace();")
# --- one fixed spot for the sound button in reviews: the end of the filter row, so it sits in that row when the review closes ---
rep(".qs{position:absolute;right:12px;top:8px;", ".qs{position:fixed;right:12px;top:80px;z-index:2;")
rep("const sndSafe=()=>", """/* where the button goes in a review: level with the filter row behind it, at its right end (the app allows no lower than 102) */
function sndSpot(){const f=document.querySelector('.fbar').getBoundingClientRect(),y=f.top+(document.scrollingElement||document.documentElement).scrollTop+f.height/2;return{left:Math.round(f.right-40),top:Math.round(Math.min(y,101)-18)}}
/* while sound is on the button keeps its distance from the right and from the nearer of top and foot */
const sndMark=w=>w?{k:w.k,r:innerWidth-w.r.left,top:w.r.top,b:innerHeight-w.r.top}:{k:'x',r:0,top:0,b:0},sndXY=()=>({left:innerWidth-sndAt.r,top:sndAt.k==='c'?innerHeight-sndAt.b:sndAt.top});
const sndSafe=()=>""")
rep("const e=rv.querySelector('.qs');if(!e)return null;const r=e.getBoundingClientRect();", "const e=rv.querySelector('.qs');if(!e)return null;const p=sndSpot();e.style.left=p.left+'px';e.style.top=p.top+'px';const r=e.getBoundingClientRect();")
rep("  const here=!!w&&w.k!=='x'&&(!sndOn||(!!sndAt&&sndAt.k===w.k&&Math.abs(sndAt.top-w.r.top)<4&&Math.abs(sndAt.left-w.r.left)<4));", "  const at=sndAt&&sndXY(),here=!!w&&w.k!=='x'&&(!sndOn||(!!at&&sndAt.k===w.k&&Math.abs(at.top-w.r.top)<4&&Math.abs(at.left-w.r.left)<4));")
rep("if(away){f.style.left=sndAt.left+'px';f.style.top=sndAt.top+'px'}", "if(away){const d=open?0:4;f.style.left=at.left-d+'px';f.style.top=at.top-d+'px'}")
rep("const w=sndWant();sndAt=w?{k:w.k,left:w.r.left,top:w.r.top}:{k:'x',left:0,top:0}}else sndAt=null;", "/* the app can say on again later; the button has not moved then */if(!sndAt)sndAt=sndMark(sndWant())}else sndAt=null;")
rep("addEventListener('resize',()=>{if(sndb)sndPlace()});", """/* when the width changes the app looks for the spot again for a moment, even with sound on */
let sndW=innerWidth;const sndAgain=()=>{const w=sndOn&&sndWant();if(w&&w.k!=='x')sndAt=sndMark(w);sndPlace()};
addEventListener('resize',()=>{if(!sndb)return;if(innerWidth!==sndW){sndW=innerWidth;[0,300,1000,2300].forEach(d=>setTimeout(sndAgain,d))}sndPlace()});""")
rep(".sndgap .fbar{padding-right:54px}", ".sndgap .fbar{padding-right:52px}.sndgap .sndf{width:44px;height:44px;border:1px solid var(--line);background:var(--bg)}.sndgap .sndf::after{right:2px;top:2px}.sndgap .fbtn>svg:first-child,.sndgap .fbtn em{display:none}.sndb .rh:has(.pb){margin-bottom:8px}@media(max-width:420px){.sndgap .lrn i{display:none}.sndgap .lrn{text-transform:capitalize}}@media(min-width:421px){.fbar{margin-top:8px}h1 small{margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}")
rep("'部首 · the building blocks of kanji'", "'部首 · the parts of kanji'")
rep(">部首 · the building blocks of kanji<", ">部首 · the parts of kanji<")
rep("'漢字 · the 80 kanji of JLPT N5'", "'漢字 · 80 kanji, JLPT N5'")
rep("'文法 · 60 core JLPT N5 patterns'", "'文法 · 60 core patterns'")
rep("'単語 · 300 everyday JLPT N5 words'", "'単語 · 300 everyday words'")
rep("'電 · 99 words for phones and computers'", "'電 · phone and computer'")
rep(".qc .qs::after{background:#b5402c;right:-3px;top:-1px}", ".qc .qs::after{background:#b5402c;right:0;top:0}")
# the same spot on the start and end pages of a review, only while sound is on, and room for the button on the pages that open over the cards
rep('<div class="paper hero">', '<div class="paper hero"><i class="qs hs" aria-hidden="true"></i>', 3)
rep("const e=rv.querySelector('.qs');if(!e)return null;", "const e=rv.querySelector('.qs');if(!e||!sndOn&&e.classList.contains('hs'))return null;")
rep("w.e.closest('.qc')", "w.e.closest('.paper')")
rep(".snd.lit,.qc .lit{", ".snd.lit,.paper .lit{")
rep(".qc .qs::after{background:#b5402c;right:0;top:0}", ".paper .qs::after{background:#b5402c;right:-2px;top:-1px}")
rep(".sndon .snd::after,.sndon .qc .qs::after{", ".sndon .snd::after,.sndon .paper .qs::after{")
rep("@media(max-width:420px){.sndgap .lrn i", ".sndgap .gr{margin-top:50px}.sndgap #vmenu{right:52px}@media(max-width:460px){.fbtn>svg:first-child{display:none}}.sndgap .srr{padding-top:46px}.sndgap .brj{margin-right:62px}@media(max-width:420px){.sndgap .fbtn{font-size:14px;gap:4px;padding:0 8px 0 12px}.sndgap .lrn i")
rep("'単語 · 300 everyday words'", "'単語 · 300 N5 words'")
# four paintings share a file: a card shows its own quarter only, as a square, however tall the card is
rep("""viewBox="0 0 640 640" aria-hidden="true"><image href="img/'+f+'.webp'+V+'" x="'+-(i%c)*640+'" y="'+-Math.floor(i/c)*640+'" width="'+c*640+'" height="'+c*640+'"/></svg>'};""", """viewBox="0 0 640 640" aria-hidden="true"><svg width="640" height="640" overflow="hidden"><image href="img/'+f+'.webp'+V+'" x="'+-(i%c)*640+'" y="'+-Math.floor(i/c)*640+'" width="'+c*640+'" height="'+c*640+'"/></svg></svg>'};""")
rep("aspect-ratio:1;margin:-4px auto 0}", "aspect-ratio:1;margin:-4px auto 0;display:flex;flex-direction:column;justify-content:center}")
rep(".art img{display:block;width:100%;height:100%;object-fit:contain}", ".art img{display:block;width:100%;height:auto;aspect-ratio:1;flex:none;object-fit:contain}")
rep(".art svg{display:block;width:100%;height:100%}", ".art>svg{display:block;width:100%;height:auto;aspect-ratio:1;flex:none}")
rep(".art .ov{position:absolute;inset:0;", ".art .ov{position:absolute;inset:0;margin:auto 0;")
# the button stands 12px clear of the card's edges; in the filter row its place is a pill, so the row still ends at the margin
rep("left:Math.round(f.right-40)", "left:Math.round(f.right-48)")
rep("const d=open?0:4;f.style.left=at.left-d+'px';f.style.top=at.top-d+'px'", "f.style.left=at.left-(open?0:12)+'px';f.style.top=at.top-(open?0:4)+'px'")
rep(".sndgap .fbar{padding-right:52px}.sndgap .sndf{width:44px;height:44px;", ".sndgap .fbar{padding-right:68px}.sndgap .sndf{width:60px;height:44px;border-radius:22px;")
rep(".sndgap .sndf::after{right:2px;top:2px}", ".sndgap .sndf::after{right:7px;top:4px}")
rep(".sndgap #vmenu{right:52px}", ".sndgap #vmenu{right:68px}")
rep(".sndgap .brj{margin-right:62px}", ".sndgap .brj{margin-right:78px}")
rep(".sndb .qc .q{padding:0 26px;", ".sndb .qc .q{padding:0 32px;")
rep("@media(max-width:420px){.sndgap .fbtn{", "@media(max-width:420px){.sndb .rh:has(.pb){margin-bottom:4px}.sndgap .fbtn{")
rep(".sndb .qc .q{padding:0 32px;", ".sndb .qc .q{padding:0 32px;margin-bottom:8px;")
rep("@media(max-width:460px){.fbtn>svg:first-child{display:none}}", "@media(max-width:460px){.fbtn>svg:first-child{display:none}.sndgap .lrn i{display:none}.sndgap .lrn{text-transform:capitalize}}@media(max-width:345px){.sndgap .fbtn{justify-content:space-between}.sndgap .fbtn>svg:first-child{display:block}.sndgap .fbtn b,.sndgap .fbtn>svg:last-child{display:none}.sndgap .fbtn{justify-content:center;padding:0}}.col-g:not(.col-v) #ctitle{font-size:.88em}@media(min-width:421px){.ct{min-height:34px}}@media(max-width:460px){.sndgap .fbtn b{font-size:14px}}")
rep("X.L={all:'All '+X.nouns};", "X.L={all:X.id==='g'?'All patterns':'All '+X.nouns};")
rep(".snd{position:absolute;right:8px;bottom:8px;", ".snd{position:absolute;right:12px;bottom:8px;")
rep(".snd.lit,.paper .lit{", ".snd::after{right:-2px;top:-1px}.snd.lit,.paper .lit{")
# the radical shortcuts end where the button's pill begins, at any width, and sit level with it
rep(".sndgap .brj{margin-right:78px}", ".sndgap .brj{margin-left:max(0px,calc(50% - 296px));margin-right:calc(100% - var(--sndl,100%) + 8px);padding-right:14px;padding-top:max(8px,calc(var(--sndc,88px) - 80px));-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 16px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 16px),transparent)}")
rep("f.style.top=at.top-(open?0:4)+'px'}", "f.style.top=at.top-(open?0:4)+'px';document.body.style.setProperty('--sndl',at.left-12+'px');document.body.style.setProperty('--sndc',at.top+18+'px')}")
# a turn of the screen or a change of window: the app looks again for a moment, so the place in the filter row is offered to it then
rep('<i class="sndf" id="sndf" aria-hidden="true">', '<i class="qs" id="sndh" aria-hidden="true"></i><i class="sndf" id="sndf" aria-hidden="true">')
rep("function sndWant(){\n  if(document.body.classList.contains('opening'))return null;", "let sndTurn=0;\nfunction sndWant(){\n  if(document.body.classList.contains('opening'))return null;\n  if(sndOn&&sndAt&&sndAt.k==='q'&&performance.now()<sndTurn&&!rv.classList.contains('open')){const e=$('sndh'),p=sndSpot();e.style.left=p.left+'px';e.style.top=p.top+'px';return{e,k:'q',r:e.getBoundingClientRect(),h:1}}")
rep("here=!!w&&w.k!=='x'&&(", "here=!!w&&!w.h&&w.k!=='x'&&(")
rep("sndW=innerWidth;[0,300,1000,2300].forEach(d=>setTimeout(sndAgain,d))}sndPlace()});", "sndW=innerWidth;sndTurn=performance.now()+2700;[0,300,1000,2300].forEach(d=>setTimeout(sndAgain,d));setTimeout(sndPlace,2800)}sndPlace()});")
rep(".sndgap .gr{margin-top:50px}", ".sndgap .gr{margin-top:70px}")
rep(".sndgap .srr{padding-top:46px}", ".sndgap .srr{padding-top:58px}")
# the filter window opens below the button, which dims with the page behind it
rep(".sndgap .srr{padding-top:58px}", ".sndgap .srr{padding-top:58px}.sndgap .fm{padding-top:calc(var(--sndc,97px) + 30px)}.sndgap .fm .fp{max-height:100%}body:has(#fm.open) .sndf{z-index:4}@media(min-width:560px){.sndgap .fm{padding-bottom:16px}}")
# --- the kanji of a word, each with its radical and parts, right under the word ---
_sp = _iu.spec_from_file_location('breakdown', ROOT + 'src/words/breakdown.py'); _wb = _iu.module_from_spec(_sp); _sp.loader.exec_module(_wb)
_wk = _wb.build(ROOT, s, [o['g'] for o in _V] + [o['g'] for o in _T], _bk, _bd_KD, check.rom)
_i = s.index("const vKan="); _j = s.index("\n", _i)
s = s[:_i] + "const WK=" + _js(_wk) + ";\n" + open(ROOT + 'src/kanji.js', encoding='utf-8').read().strip() + s[_j:]
rep("</span></div></div>'+(n===0||COL.id!=='t'?'':tSeen(r))+vForms(r)", "</span></div></div>'+vKan(r,n===0)+(n===0||COL.id!=='t'?'':tSeen(r))+vForms(r)")
rep("+gExs(r,n)+(n===0?'':vKan(r));", "+gExs(r,n);")
_i = s.index("\n.vkj{"); _j = s.index("\n", _i + 1)
s = s[:_i] + "\n" + open(ROOT + 'src/kanji.css', encoding='utf-8').read().rstrip() + s[_j:]
# Enter on a button inside the card presses that button instead of turning the card
rep("card.addEventListener('keydown',e=>{if(e.key==='Enter'", "card.addEventListener('keydown',e=>{if(e.target!==card)return;if(e.key==='Enter'")
# Back returns to the side of the card that you left
rep("{col:COL.id,c:deck[st.i].id,f:st.f,lo:st.lo}:null,from=ret||now;", "{col:COL.id,c:deck[st.i].id,f:st.f,lo:st.lo,on:card.classList.contains('on')}:null,from=ret||now;")
rep("save();render();if(q.pg!=null)openBr(q.pg);else softFocus();", "save();render();if(q.pg!=null)openBr(q.pg);else{if(q.on){card.classList.add('on');fitBack()}softFocus()}")
# a tap on any sound button while sound is off says so at once, and where the button to turn it on is
rep("if(onStateOK)offTimer=setTimeout(", "if(sndb&&!sndOn)sndHint(auto);\n  if(onStateOK)offTimer=setTimeout(")
rep("else if(c==='not_granted'||/mute/i.test(c))sndHint(auto)})", "else if(c==='not_granted'||/mute/i.test(c)||c==='stopped'&&!spoke&&!sndOn)sndHint(auto);else if(c==='unavailable'||c==='upstream_error')note('The sound didn’t load. Try again in a moment.')})")
rep("rv.classList.contains('open')?'at the top right':'on the corner of the card')", "rv.classList.contains('open')?'at the top right':(sndWant()||{}).k==='c'?'on the corner of the card':'in the corner of the screen')")
rep("e.textContent=m;e.classList.add('on');clearTimeout(toast.t)", "e.textContent=m;e.classList.toggle('mut',/^Sound is off/.test(m));e.classList.add('on');clearTimeout(toast.t)")
rep(".toast.on{opacity:1;transform:translate(-50%,0)}", '''.toast.on{opacity:1;transform:translate(-50%,0)}
.toast.mut{display:flex;align-items:center;gap:12px;max-width:min(92vw,350px);text-align:left;text-wrap:balance}.toast.mut::before{content:"";flex:none;width:24px;height:24px;background:currentColor;-webkit-mask:var(--mut) center/contain no-repeat;mask:var(--mut) center/contain no-repeat;--mut:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M4 9.5h3.5L12 5.5v13l-4.5-4H4zM16 9.5l5 5M21 9.5l-5 5'/%3E%3C/svg%3E")}''')
# on a tall screen (an iPad held upright) the card fills the height, a little wider to keep its shape, so the sound button fits in its corner
rep(".app{min-height:100%;box-sizing:border-box;display:flex;flex-direction:column;max-width:520px;", ":root{--col:max(520px,min(50vh,660px))}\n.app{min-height:100%;box-sizing:border-box;display:flex;flex-direction:column;max-width:var(--col);")
rep(".cdw{position:relative;width:100%;flex:1 1 auto;min-height:400px;max-height:760px;", ".cdw{position:relative;width:100%;flex:1 1 auto;min-height:400px;")
rep(".rw{max-width:520px;", ".rw{max-width:var(--col);")
rep("max-width:min(100%,380px);aspect-ratio:1;margin:-4px auto 0;", "max-width:min(100%,max(380px,var(--col) - 100px));aspect-ratio:1;margin:-4px auto 0;")
# in a review, the button to go on gives way to the sound button only where the two would meet
rep(".sndlow .rv #cont,.sndlow .rv #bchk{", ".sndcut .rv #cont,.sndcut .rv #bchk{")
rep("c.toggle('sndlow',away&&open);", "c.toggle('sndlow',away&&open);{const g=away&&open&&($('cont')||$('bchk')),q=g&&g.getBoundingClientRect();c.toggle('sndcut',!!q&&q.bottom>at.top-4&&q.top<at.top+40)}")
rep("for(const e of[rv,$('sheet'),", "new MutationObserver(sndPlace).observe(rv,{childList:true,subtree:true});\nif(typeof MutationObserver!=='undefined')for(const e of[rv,$('sheet'),")
rep("if(typeof MutationObserver!=='undefined')new MutationObserver(sndPlace).observe(rv,{childList:true,subtree:true});", "if(typeof MutationObserver!=='undefined')new MutationObserver(sndPlace).observe(rv,{childList:true,subtree:true});")
# --- the sound button can be moved by hand: a marker is dragged, and the app is asked for that spot on every screen ---
rep("<i class=\"qs\" id=\"sndh\" aria-hidden=\"true\"></i>", """<div class="sndm" id="sndm" role="dialog" aria-modal="true" aria-labelledby="sndmt"><div class="zs" id="sndzs" aria-hidden="true"></div><div class="sndmp"><h2 id="sndmt">Move the sound button</h2><p>Drag the speaker into any outlined spot. It will stay there on every screen.</p><button class="go" id="sndmd">Done</button><button class="ghost" id="sndmr">Put it back where it was</button></div><button class="sndmk" id="sndmk" aria-label="Sound button. Drag it, or use the arrow keys."><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4zM15.5 8.8a4.5 4.5 0 0 1 0 6.4M18.2 6.2a8.2 8.2 0 0 1 0 11.6"/></svg></button></div>
<i class="qs" id="sndu" aria-hidden="true"></i><i class="qs" id="sndh" aria-hidden="true"></i>""")
rep("<span id=\"shufl\">Shuffle cards</span></button>", """<span id="shufl">Shuffle cards</span></button>
      <button class="vi" id="sndmv" role="menuitem"><svg viewBox="0 0 24 24"><path d="M12 3v18M3 12h18M9.5 5.5L12 3l2.5 2.5M9.5 18.5L12 21l2.5-2.5M5.5 9.5L3 12l2.5 2.5M18.5 9.5L21 12l-2.5 2.5"/></svg><span>Move sound button</span></button>""")
rep("const it=[...vm.querySelectorAll('.vi')],i=", "const it=[...vm.querySelectorAll('.vi')].filter(x=>x.offsetParent),i=")
rep(".sndaway .sndf{visibility:visible;background:light-dark(#dfd2b7,#000)}", ".sndaway .sndf{visibility:visible;background:light-dark(#dfd2b7,#000)}\n" + open(ROOT + 'src/sound-move.css', encoding='utf-8').read().rstrip())
rep("b:innerHeight-w.r.top}:{k:'x',r:0,top:0,b:0},sndXY=()=>({left:innerWidth-sndAt.r,top:sndAt.k==='c'?", "b:innerHeight-w.r.top,low:w.k==='c'||w.k==='u'&&w.r.top>innerHeight/2}:{k:'x',r:0,top:0,b:0},sndXY=()=>({left:innerWidth-sndAt.r,top:sndAt.low?")
rep("  if(document.body.classList.contains('opening'))return null;\n", """  if(sndMv||document.body.classList.contains('opening'))return null;
  /* a spot chosen by hand holds on every screen; the end of the filter row has its own place inside a review */
  if(sndU&&!(sndU.q&&rv.classList.contains('open'))){const p=sndPos(),e=$('sndu');e.style.left=Math.round(p.x-18)+'px';e.style.top=Math.round(p.y-18)+'px';return{e,k:p.q?'q':'u',r:e.getBoundingClientRect(),u:1}}
""")
rep("const at=sndAt&&sndXY(),here=", "const at=sndAt?sndXY():w&&w.u?{left:w.r.left,top:w.r.top}:null,here=")
rep("if(here&&sndb)w.e.classList.add('lit');", "if(here&&sndb&&!w.u)w.e.classList.add('lit');")
rep("const away=sndOn&&!here&&", "const own=here&&!!w.u&&sndb,gap=!open&&(own?w.k:sndAt&&sndAt.k)==='q',away=own||sndOn&&!here&&")
rep("(open?sndAt.k==='c'&&!!rv.querySelector('.pb'):sndAt.k==='q')", "(open?sndAt.k!=='q'&&!!rv.querySelector('.pb'):sndAt.k==='q')")
rep("if(away){f.style.left=at.left-(open?0:12)+'px';f.style.top=at.top-(open?0:4)+'px';", "c.toggle('sndu',own&&w.k==='u');c.toggle('sndlowc',own&&w.k==='u'&&at.top>innerHeight/2);\n  if(away){f.style.left=at.left-(gap?12:0)+'px';f.style.top=at.top-(gap?4:0)+'px';")
rep("const ask=away&&open&&!!w&&", "const ask=away&&open&&!own&&!!w&&")
rep("c.toggle('sndgap',away&&!open);", "c.toggle('sndgap',away&&gap);")
rep("const light=here&&!(w.k==='q'", "const light=!own&&here&&!(w.k==='q'")
rep("(!here&&!away&&!!w&&w.k!=='q')", "(!here&&!away&&!!w&&!w.u&&w.k!=='q')")
rep("function toast(m){const e=$('toast');", open(ROOT + 'src/sound-move.js', encoding='utf-8').read().rstrip() + "\nfunction toast(m){const e=$('toast');")
rep("const sndMsg=()=>'Sound is off. Tap the speaker button '+(!sndb?", "const sndSide=w=>w.r.top<innerHeight/2?'at the top of the screen':'at the bottom of the screen';\nconst sndMsg=()=>'Sound is off. Tap the speaker button '+(sndb&&(sndWant()||{}).u?sndSide(sndWant()):!sndb?")
rep("tap the speaker button '+(sndb?'at the top right of the question.'", "tap the speaker button '+(sndb&&(sndWant()||{}).u?sndSide(sndWant())+'.':sndb?'at the top right of the question.'")
# in a review, the button to go on steps below the sound button where the two would meet
rep("{const g=away&&open&&($('cont')||$('bchk')),q=g&&g.getBoundingClientRect();c.toggle('sndcut',!!q&&q.bottom>at.top-4&&q.top<at.top+40)}", "{const g=open&&($('cont')||$('bchk'));if(g){g.style.translate='';const q=away&&g.getBoundingClientRect();if(q&&q.bottom>at.top-4&&q.top<at.top+42&&q.right>at.left-4&&q.left<at.left+40)g.style.translate='0 '+(at.top+42-q.top)+'px'}}")
rep(".sndcut .rv #cont,.sndcut .rv #bchk{width:calc(100% - 56px)}", "")
open(ROOT + 'app/index.html', 'w', encoding='utf-8').write(s)
print('ok', len(s))
