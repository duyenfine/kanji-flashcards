/* ---------- N5 words ---------- */
const VR=VD.map((d,i)=>({id:i,g:d[0],k:d[1],mk:d[2],ro:d[3],m:d[4],p:d[5],L:d[6],mn:d[7],ex:d[8],fm:d[9],cj:d[10],kj:d[11],x:d[12],met:d[13],ip:d[14],it:d[15],io:null,rk:0,s:0,v:''}));
const VT=['ppl','bod','fod','hom','plc','trv','nat','tim','sch','vb1','vb2','vb3','ad1','ad2','adv'];
VT.forEach((t,ti)=>VR.filter(r=>r.L===t).forEach((r,k)=>{r.rk=k*VT.length+ti+1}));
const TV={};VT.forEach(t=>{TV[t]=VR.filter(r=>r.L===t).map(r=>r.g)});
{const by=(k,f)=>{TV[k]=VR.filter(f).map(r=>r.g)};by('pn',r=>r.p==='noun');by('pu',r=>r.p==='う-verb');by('pr',r=>r.p==='る-verb');by('ps',r=>r.p==='する-verb'||r.p==='irregular verb');by('pi',r=>r.p==='い-adjective');by('pa',r=>r.p==='な-adjective');by('po',r=>['adverb','phrase','linking word'].includes(r.p));by('nw',r=>!r.met);by('mt',r=>r.met)}
const CV=[
 {n:'People & home',s:[['ppl','People & family'],['bod','Body & clothes'],['fod','Food & drink'],['hom','At home']]},
 {n:'Out & about',s:[['plc','Around town'],['trv','Getting around'],['nat','Nature & weather']]},
 {n:'Time, school & work',s:[['tim','Time'],['sch','School & work']]},
 {n:'Actions',s:[['vb1','Everyday actions'],['vb2','Going & doing'],['vb3','Talking & learning']]},
 {n:'Describing & little words',s:[['ad1','Describing things'],['ad2','Feelings & tastes'],['adv','Little words & greetings']]},
 {n:'Kind of word',na:1,s:[['pn','Nouns'],['pu','う-verbs'],['pr','る-verbs'],['ps','する and 来る verbs'],['pi','い-adjectives'],['pa','な-adjectives'],['po','Adverbs & phrases']]},
 {n:'New or seen before',na:1,s:[['nw','New to you here'],['mt','Also on a kanji card']]}
];
