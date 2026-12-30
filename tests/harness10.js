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
const top=(c,q,n=4)=>{setCol(c);const f=find(q);return (f.near?'~':'')+f.groups.map(g=>g.X.id+'['+g.hits.length+'] '+g.hits.slice(0,n).map(h=>(h.r.g)+(h.why&&h.why.rel?'<'+h.why.rel.g:'')+':'+h.s).join(' ')).join(' | ')};
const Q={t:['save','hozon','ほぞん','保存','保存する','wifi','wi-fi','phone','smartphone','sumaho','cellphone','cell phone','mobile','pc','computer','laptop','notebook','tablet','delete','erase','remove','sakujo','settings','settei','back','modoru','mute','silent','sign in','log in','login','password','battery','charge','charger','screen','keyboard','paste','app','apps','download','notification','notifications','photo','picture','camera','send','reply','forward','print','next','done','ok','get','free','buy','pay','update','refresh','link','website','calendar','clock','watch','map','note','notes','contacts','calculator','translate','language','location','gps','airplane mode','volume','brightness','restart','reboot','voicemail','ringtone','emoji','attach','history','recents','favorites','edit','add','change','undo','search','play','stop','pause','select','choose','copy','share','file','account','register','sign up','error','internet','post','invite','call','phone number','close','open','cancel','later','continue','type','enter','video','music','alarm','headphones','earphones','printer','mouse','nezumi','power','on','off','general','connect'],v:['taberu','たべる','タベル','tabemasu','食べ','eat','to eat','kōhī','koohii','コーヒー','coffee','toukyou','gakkou','gakko','がっこ','きっさてん','kissaten','zassi','sinbun','shimbun','ohayou','おはよ','ohayō gozaimasu','kon\\'nichiwa','konnichiha','younger sister','mom','hana','はな','me','hi','to','u','ki','たb','にほn','ani','chichi','library','librari','kutsuo','flowers','running','beautiful','expensive','cold','time','x','watasi','jisho','zisyo','eki','ryokou','densya','とうきょう','今日','kyou','big sister','ice cream','big sister','nichi','a'],
 k:['nichi','ニチ','hi','ひ','sun','tokei','clock','時計','eat','taberu','たべ','東','water','shoku','ten','学校'],
 r:['ninben','にんべん','person','yasumu','休','water','sanzui','さんずい','mizu','氵','rest','hand','tehen','rittou','insect'],
 g:['い-adjectives','i-adjectives','i adjective','な-adjectives','na-adjectives','adjective','wa','は','te kudasai','てください','because','want','must','can','nakereba','tai','kara','から','past','te form','while','better','more than','o','wo','へ','not','please','counter','tewaikemasen','nani','why','ほしい','dekiru']};
const o=[];for(const c in Q)for(const q of Q[c])o.push(c+' '+q.padEnd(16)+top(c,q));
// every card must be found first, or nearly, by its own reading, romaji, glyph and meaning
const miss=[];for(const X of Object.values(COLS)){setCol(X.id);for(const r of X.R){
 const chk=(q,lab,max)=>{const f=find(q),g=f.groups.find(g=>g.X===X),i=g?g.hits.findIndex(h=>h.r===r):-1;if(i<0||i>=max)miss.push(X.id+' '+r.g+' by '+lab+' "'+q+'" at '+i)};
 if(X.id!=='g')chk(r.g,'glyph',1);else chk(r.g.split('・')[0].replace(/〜/g,'').replace(/[A-Z]/g,'').replace(/ .*/,'').replace('、',''),'pattern',12);
 if(X.wd){chk(r.k,'kana',3);chk(r.ro,'romaji',4)}
 if(X.id==='r'){r.k.split(' · ').forEach(k=>chk(k,'kana',4));r.ro.split(' / ').forEach(k=>chk(k,'romaji',4))}
 if(X.id==='k')r.k.split(' · ').forEach(k=>chk(k,'kana',12));
 chk(r.m.split(/[,;·]/)[0].split('(')[0].replace(/…/g,' ').trim(),'English',6)}}
setCol('t');console.log('TAP');for(const r of R)console.log('T '+r.g+' | '+r.q+' | '+R.filter(x=>x.id!==r.id&&!r.x.includes(x.id)&&!TGEN.has(x.g)&&(x.L===r.L||[['nav','edt'],['set','app'],['msg','net']].some(p=>p.includes(x.L)&&p.includes(r.L)))).map(x=>x.g).join(' '));
const t0=Date.now();for(let i=0;i<50;i++)find('tabe');
console.log(o.join(String.fromCharCode(10)));console.log('MISS',miss.length,miss.join(' ; '));console.log('ms per search',(Date.now()-t0)/50);
const html=[];setCol('v');for(const q of ['taberu','coffee','ani','tokei','hi','qqqq','休','wa']){$('sq').value=q;const f=find(q);html.push(...f.groups.flatMap(g=>g.hits.slice(0,3).map(h=>hitRow(g.X,h))))}
console.log(html.filter(x=>/undefined|null|NaN/.test(x)).length,html.slice(0,3).map(x=>x.replace(/<[^>]+>/g,'~').replace(/~+/g,'~')).join(String.fromCharCode(10)));
`;
src=src.replace(/build\(true\);render\(\);\n(?:if\(!placeT[^\n]*\n)?\}\s*$/,'build(true);render();\n'+test+'\n}');
eval(src);
