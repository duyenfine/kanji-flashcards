/* ---------- phone & tech words ---------- */
const XR=XDT.map((d,i)=>({id:i,g:d[0],k:d[1],mk:d[2],ro:d[3],m:d[4],p:d[5],L:d[6],mn:d[7],ex:d[8],fm:d[9],cj:d[10],kj:d[11],x:d[12],q:d[13],u:d[14],ip:d[15],it:'y'+String(i).padStart(3,'0'),io:null,rk:0,s:0,v:'',met:0}));
const XTO=['nav','dev','app','edt','msg','set','net'];
XTO.forEach((t,ti)=>XR.filter(r=>r.L===t).forEach((r,k)=>{r.rk=k*XTO.length+ti+1}));
const XTH={};XTO.forEach(t=>{XTH[t]=XR.filter(r=>r.L===t).map(r=>r.g)});
XTH.kt=XR.filter(r=>/^[ァ-ヺー]+$/.test(r.g)).map(r=>r.g);XTH.kn=XR.filter(r=>/[\u4e00-\u9fff]/.test(r.g)).map(r=>r.g);
const XCT=[
 {n:'On the screen',s:[['nav','Buttons: getting around'],['edt','Buttons: editing & saving'],['app','Apps & home screen'],['set','Settings']]},
 {n:'Gear & people',s:[['dev','Devices'],['msg','Messages & calls'],['net','Internet & accounts']]},
 {n:'How it’s written',na:1,s:[['kn','In kanji'],['kt','In katakana']]}
];
