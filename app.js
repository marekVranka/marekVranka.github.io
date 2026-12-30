/* ---------------- state + helpers ---------------- */
const S={q:"",topic:"",method:"",year:"",co:"",journal:"",oa:false,sort:"new"};
const $=id=>document.getElementById(id);
const MAROON="#8c1933", GOLD="#b8860b", NAVY="#00102e", GRAY="#54595f";
const SANS=getComputedStyle(document.documentElement).getPropertyValue('--sans').trim();

function go(p,keep){
 document.querySelectorAll('.page').forEach(s=>s.classList.toggle('on',s.id===p));
 document.querySelectorAll('nav.main button').forEach(b=>b.classList.toggle('on',b.dataset.p===p));
 if(!keep){history.replaceState(null,'',p==='home'?location.pathname:'#'+p);window.scrollTo(0,0);}
 if(p==='research')drawYearChart();
}
document.querySelectorAll('nav.main button').forEach(b=>b.onclick=()=>go(b.dataset.p));
/* The address opens a tab (#japan) or a single paper (#paper/10.1002/ejsp.70074). */
function fromHash(){
 const h=decodeURIComponent(location.hash.slice(1));
 if(h.startsWith('paper/')){const p=PUBS.find(x=>key(x)===h.slice(6));if(p)openPaper(p.id);return;}
 const el=h&&$(h);if(el&&el.classList.contains('page'))go(h);
}
window.addEventListener('hashchange',fromHash);

function toast(m){const t=$('toast');t.textContent=m;t.classList.add('on');clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('on'),1800);}
function copy(text,msg){navigator.clipboard.writeText(text).then(()=>toast(msg),()=>toast('Copying did not work in this browser'));}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function bold(a){return esc(a).replace(/Vranka, M\.( A\.)?/g,'<b>$&</b>');}
/* address of a paper on this page: its DOI, or the title for the few papers without one */
function key(p){return p.doi?p.doi.toLowerCase():p.t2.toLowerCase().replace(/[^a-z0-9]+/g,'-').slice(0,60);}

/* ---------------- citations ---------------- */
/* The authors of large projects are shortened with "…" in the data. The shortened form has to stay visible in the
   copied citation, otherwise it would look like the complete list of authors. */
function apa(p){return p.a.replace(/\s+/g,' ').trim()+" ("+p.y+"). "+p.t2+(/[?!]$/.test(p.t2)?"":".")+" "+p.j+"."+(p.doi?" https://doi.org/"+p.doi:"");}
function authors(p){
 const cut=p.a.indexOf('…'), s=(cut<0?p.a:p.a.slice(0,cut)).replace(/&/g,',');
 const names=[...s.matchAll(/([^,]+),\s*((?:\p{Lu}\p{Ll}?\.?[\s-]*)+)(?=,|$)/gu)].map(m=>m[1].trim()+', '+m[2].trim());
 return {names,cut:cut>=0};
}
function bibKey(p){
 const plain=s=>s.normalize('NFD').replace(/[^A-Za-z]/g,'').toLowerCase();
 const w=p.t2.split(/\s+/).map(plain).find(x=>x.length>3&&!/^(this|that|with|from|what|when|does)$/.test(x))||'';
 return plain(p.a.split(',')[0])+p.y+w;
}
function bib(p){
 const t=s=>s.replace(/([&%#_$])/g,'\\$1'), a=authors(p);
 return '@article{'+bibKey(p)+',\n  author  = {'+a.names.join(' and ')+(a.cut?' and others':'')+'},\n  title   = {{'+t(p.t2)+'}},\n  journal = {'+t(p.j)+'},\n  year    = {'+p.y+'}'
  +(p.doi?',\n  doi     = {'+p.doi+'}':'')+'\n}';
}
function exportBib(){
 const r=sorted(filtered());if(!r.length)return;
 const seen={}, txt=r.map(p=>{let b=bib(p);const k=bibKey(p);seen[k]=(seen[k]||0)+1;
  return seen[k]>1?b.replace(k,k+String.fromCharCode(96+seen[k])):b;}).join('\n\n')+'\n';
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([txt],{type:'text/plain;charset=utf-8'}));
 a.download='vranka-papers.bib';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);
}

/* ---------------- related papers ---------------- */
/* Shared rare words of the title count most, then shared topics, co-authors and methods. */
const STOP=new Set('about above after against among another based been between both could does effect effects evidence experiment experimental experiments from have into more most new other over same some study than that their them these they this through under using what when where which with within without'.split(' '));
const words=p=>new Set((p.t2.toLowerCase().match(/\p{L}{4,}/gu)||[]).filter(w=>!STOP.has(w)).map(w=>w.replace(/(ing|ty|s)$/,'')));
const W=new Map(PUBS.map(p=>[p.id,words(p)])), DF={};
W.forEach(ws=>ws.forEach(w=>DF[w]=(DF[w]||0)+1));
function related(p){
 const n=(a,b)=>a.filter(x=>b.includes(x)).length;
 return PUBS.filter(q=>q!==p).map(q=>{
  let s=2*n(p.t,q.t)+Math.min(2,n(p.co,q.co))*0.7+0.3*n(p.m,q.m);
  W.get(p.id).forEach(w=>{if(W.get(q.id).has(w))s+=3/Math.sqrt(DF[w]);});
  return [s,q];
 }).filter(x=>x[0]>=2.5).sort((a,b)=>b[0]-a[0]||b[1].y-a[1].y).slice(0,4).map(x=>x[1]);
}

/* ---------------- publication list ---------------- */
function card(p){
 const b=(what,label)=>'<button class="link" onclick="show('+p.id+',\''+what+'\')">'+label+'</button>';
 const a=(u,label)=>'<a href="'+esc(u)+'" target="_blank" rel="noopener">'+label+'</a>';
 return '<div class="pub" data-id="'+p.id+'">'
  +'<h3 onclick="show('+p.id+',\'ab\')">'+esc(p.t2)+'</h3>'
  +'<div class="pub-a">'+bold(p.a)+' ('+p.y+')</div>'
  +'<div class="pub-j"><em>'+esc(p.j)+'</em>'+(p.c?', cited '+p.c+(p.c===1?' time':' times'):'')+'</div>'
  +'<div class="acts">'+(p.ab?b('ab','Abstract'):'')+(p.pdf?a(p.pdf,'Free version'):'')+(p.doi?a('https://doi.org/'+p.doi,'Journal'):'')
  +b('bib','Cite')+b('rel','Related papers')+'<button class="link" onclick="copyLink('+p.id+')">Copy link</button></div>'
  +'<div class="extra" hidden></div></div>';
}
function show(id,what){
 const p=PUBS.find(x=>x.id===id), el=document.querySelector('.pub[data-id="'+id+'"] .extra');
 if(!el||(what==='ab'&&!p.ab))return;
 if(!el.hidden&&el.dataset.w===what){el.hidden=true;return;}
 el.dataset.w=what;el.hidden=false;
 if(what==='ab')el.textContent=p.ab;
 else if(what==='bib')el.innerHTML='<p>'+esc(apa(p))+' <button class="link" onclick="copy(apa(PUBS['+id+']),\'Citation copied\')">Copy</button></p>'
  +'<pre>'+esc(bib(p))+'</pre><button class="link" onclick="copy(bib(PUBS['+id+']),\'BibTeX copied\')">Copy BibTeX</button>';
 else{const r=related(p);el.innerHTML=r.length?'<ul>'+r.map(q=>'<li><button class="link" style="text-align:left" onclick="openPaper('+q.id+')">'+esc(q.t2)+'</button> ('+q.y+')</li>').join('')+'</ul>':'Nothing close enough in the list.';}
}
function copyLink(id){const p=PUBS[id];copy(location.origin+location.pathname+'#paper/'+key(p),'Link copied');}
function openPaper(id){
 const p=PUBS[id];
 if(!filtered().includes(p))clearAll();
 go('research',true);history.replaceState(null,'','#paper/'+key(p));
 document.querySelectorAll('.pub.mark').forEach(e=>e.classList.remove('mark'));
 const el=document.querySelector('.pub[data-id="'+id+'"]');el.classList.add('mark');
 if(p.ab&&el.querySelector('.extra').hidden)show(id,'ab');
 el.scrollIntoView({block:'center'});
}

function filtered(){
 const q=S.q.split(/\s+/).filter(Boolean);
 return PUBS.filter(p=>{
  if(S.topic&&!p.t.includes(S.topic))return false;
  if(S.method&&!p.m.includes(S.method))return false;
  if(S.year&&p.y!==+S.year)return false;
  if(S.co&&!p.co.includes(S.co))return false;
  if(S.journal&&p.j!==S.journal)return false;
  if(S.oa&&!p.pdf)return false;
  if(q.length){const s=(p.t2+' '+p.a+' '+p.j+' '+(p.ab||'')).toLowerCase();if(!q.every(w=>s.includes(w)))return false;}
  return true;
 });
}
function sorted(r){return r.sort((a,b)=>S.sort==='cited'?((b.c||0)-(a.c||0)):(S.sort==='new'?b.y-a.y:a.y-b.y));}
function render(){
 const r=sorted(filtered());
 $('n').textContent=r.length;$('nl').textContent=r.length===1?'paper':'papers';
 $('clr').style.display=r.length<PUBS.length?'inline':'none';
 let y=null;
 $('papers').innerHTML=r.map(p=>{
  const head=S.sort!=='cited'&&p.y!==y?'<h2 class="yhead">'+p.y+'</h2>':'';y=p.y;return head+card(p);
 }).join('')||'<p style="padding-top:20px">No paper matches this.</p>';
}
const FILTERS={fTopic:'topic',fMethod:'method',fYear:'year',fCo:'co',fJournal:'journal'};
function clearAll(){
 S.q="";$('q').value="";S.oa=false;$('tOA').checked=false;
 Object.entries(FILTERS).forEach(([id,k])=>{S[k]="";$(id).value="";});render();
}

/* filters: every choice says how many papers it has */
function options(id,first,values,label,order){
 const c={};values.forEach(v=>c[v]=(c[v]||0)+1);
 $(id).innerHTML='<option value="">'+first+'</option>'+Object.keys(c).sort(order||((a,b)=>c[b]-c[a]||(a<b?-1:1)))
  .map(v=>'<option value="'+esc(v)+'">'+esc(label?label[v]:v)+' ('+c[v]+')</option>').join('');
 $(id).onchange=e=>{S[FILTERS[id]]=e.target.value;render();};
}
options('fTopic','All topics',PUBS.flatMap(p=>p.t),TOPICS);
options('fMethod','All methods',PUBS.flatMap(p=>p.m),METHODS);
options('fYear','All years',PUBS.map(p=>p.y),null,(a,b)=>b-a);
options('fCo','All co-authors',PUBS.flatMap(p=>p.co));
options('fJournal','All journals',PUBS.map(p=>p.j));
$('q').oninput=e=>{S.q=e.target.value.toLowerCase().trim();render();};
$('sort').onchange=e=>{S.sort=e.target.value;render();};
$('tOA').onchange=e=>{S.oa=e.target.checked;render();};

/* ---------------- canvas helpers ---------------- */
function hidpi(cv,w,h){const d=window.devicePixelRatio||1;cv.width=w*d;cv.height=h*d;cv.style.width=w+'px';cv.style.height=h+'px';
 const x=cv.getContext('2d');x.setTransform(d,0,0,d,0,0);return x;}

/* ---------------- charts ---------------- */
/* Bars: papers published in each year. Line: citations received in each year (OpenAlex counts_by_year,
   field "cy"), not the citations of the papers published that year. The current year is partial: dashed. */
function niceMax(v){if(v<=0)return 1;const e=Math.pow(10,Math.floor(Math.log10(v)));
 for(const m of [1,2,2.5,5,10])if(m*e>=v)return m*e;return 10*e;}
function drawYearChart(){
 const cv=$('chYear');if(!cv||!cv.parentElement.clientWidth)return;
 const W=cv.parentElement.clientWidth-48, H=180, x=hidpi(cv,W,H);
 const now=new Date().getFullYear(), N={}, C={};
 PUBS.forEach(p=>{N[p.y]=(N[p.y]||0)+1;Object.entries(p.cy||{}).forEach(([y,c])=>{C[y]=(C[y]||0)+c;});});
 const hasC=Object.keys(C).length>0;
 const all=Object.keys(N).concat(Object.keys(C)).map(Number).filter(y=>y<=now);
 if(!all.length)return;
 const y0=Math.min(...Object.keys(N).map(Number)), y1=Math.max(now,...Object.keys(N).map(Number).filter(y=>y<=now));
 const years=[];for(let y=y0;y<=y1;y++)years.push(y);
 const mN=Math.max(2,Math.ceil(Math.max(...years.map(y=>N[y]||0))/2)*2), mC=niceMax(Math.max(1,...years.map(y=>C[y]||0)));
 const pad={l:32,r:hasC?46:12,t:26,b:24}, iw=W-pad.l-pad.r, ih=H-pad.t-pad.b;
 const step=iw/years.length, bw=Math.max(5,step*0.58), X=i=>pad.l+step*(i+0.5);
 const YN=v=>pad.t+ih-ih*v/mN, YC=v=>pad.t+ih-ih*v/mC;
 x.clearRect(0,0,W,H);x.font="12px "+SANS;
 // gridlines with values: papers on the left, citations on the right
 for(let i=0;i<=2;i++){const yy=pad.t+ih*i/2;
  x.strokeStyle="#eef0f4";x.lineWidth=1;x.beginPath();x.moveTo(pad.l,yy);x.lineTo(W-pad.r,yy);x.stroke();
  x.fillStyle=MAROON;x.textAlign="right";x.fillText(String(Math.round(mN*(2-i)/2)),pad.l-5,yy+3);
  if(hasC){x.fillStyle=GOLD;x.textAlign="left";x.fillText(String(Math.round(mC*(2-i)/2)),W-pad.r+5,yy+3);}}
 // bars = papers published
 years.forEach((y,i)=>{const n=N[y]||0;if(!n)return;
  x.fillStyle=MAROON;x.fillRect(X(i)-bw/2,YN(n),bw,ih*n/mN);});
 // line = citations received
 if(hasC){
  const pts=years.map((y,i)=>[X(i),YC(C[y]||0),y]).filter(p=>p[2]>=Math.max(y0,Math.min(...Object.keys(C).map(Number))));
  x.strokeStyle=GOLD;x.lineWidth=2;
  pts.forEach((p,i)=>{if(!i)return;const q=pts[i-1];x.setLineDash(p[2]===now?[4,3]:[]);
   x.beginPath();x.moveTo(q[0],q[1]);x.lineTo(p[0],p[1]);x.stroke();});
  x.setLineDash([]);
  pts.forEach(p=>{x.beginPath();x.arc(p[0],p[1],2.8,0,7);
   if(p[2]===now){x.fillStyle="#fff";x.fill();x.stroke();}else{x.fillStyle=GOLD;x.fill();}});
 }
 // year labels
 x.fillStyle=GRAY;x.textAlign="center";const every=Math.ceil(years.length*44/iw);
 years.forEach((y,i)=>{if((years.length-1-i)%every)return;x.fillText(String(y),X(i),H-6);});
 // axis names
 x.textAlign="left";x.fillStyle=MAROON;x.fillText("papers published",0,pad.t-13);
 if(hasC){x.textAlign="right";x.fillStyle=GOLD;x.fillText("citations received"+(C[now]?" ("+now+" so far)":""),W,pad.t-13);}
 // hover: native tooltip with the year's numbers
 cv.onmousemove=e=>{const r=cv.getBoundingClientRect(),i=Math.floor((e.clientX-r.left-pad.l)/step),y=years[i];
  cv.title=y?y+": "+(N[y]||0)+" paper"+((N[y]||0)===1?"":"s")+(hasC?", "+(C[y]||0)+" citations"+(y===now?" so far":""):""):"";};
}
/* ---------------- co-author network ---------------- */
let VIZ={mode:'network',nodes:[],links:[],drag:null,zoom:1,raf:null,hover:null,sizeBy:'papers',minPapers:2};
function buildNetwork(){
 const cnt={},cites={},topics={};
 PUBS.forEach(p=>(p.co||[]).forEach(c=>{
  cnt[c]=(cnt[c]||0)+1;cites[c]=(cites[c]||0)+(p.c||0);
  (topics[c]=topics[c]||{});p.t.forEach(t=>topics[c][t]=(topics[c][t]||0)+1);
 }));
 const names=Object.keys(cnt).filter(n=>cnt[n]>=VIZ.minPapers).sort((x,y)=>cnt[y]-cnt[x]);
 const box=$('viz').parentElement, W=box.clientWidth, H=box.clientHeight;
 const nodes=[{id:'__me',label:'Vranka',n:PUBS.length,c:0,x:W/2,y:H/2,r:20,me:true,fx:W/2,fy:H/2}];
 names.forEach((nme,i)=>{
  const ang=Math.PI*2*i/names.length-Math.PI/2;
  const dist=Math.min(W,H)*0.30+(6-Math.min(cnt[nme],6))*9;
  const main=Object.entries(topics[nme]||{}).sort((a,b)=>b[1]-a[1])[0];
  nodes.push({id:nme,label:nme,n:cnt[nme],c:cites[nme]||0,topic:main?main[0]:null,
   x:W/2+Math.cos(ang)*dist,y:H/2+Math.sin(ang)*dist,vx:0,vy:0});
 });
 VIZ.nodes=nodes;
 VIZ.links=nodes.slice(1).map(n=>({s:0,t:nodes.indexOf(n),w:n.n}));
 sizeNodes();
}
function sizeNodes(){
 const max=Math.max(...VIZ.nodes.slice(1).map(n=>VIZ.sizeBy==='cites'?n.c:n.n),1);
 VIZ.nodes.forEach((n,i)=>{if(i===0){n.r=20;return;}
  const v=VIZ.sizeBy==='cites'?n.c:(VIZ.sizeBy==='equal'?1:n.n);
  const mx=VIZ.sizeBy==='equal'?1:max;
  n.r=7+13*Math.sqrt(v/mx||0);});
}
function stepNetwork(){
 const box=$('viz').parentElement, W=box.clientWidth, H=box.clientHeight;
 const ns=VIZ.nodes;
 for(let i=1;i<ns.length;i++){
  const n=ns[i];
  if(VIZ.drag===i)continue;
  // spring to centre
  const dx=n.x-W/2, dy=n.y-H/2, d=Math.hypot(dx,dy)||1;
  const target=Math.min(W,H)*0.32+(1-Math.min(n.n,6)/6)*40;
  const f=(d-target)*0.012;
  n.vx-=dx/d*f; n.vy-=dy/d*f;
  // repulsion
  for(let j=1;j<ns.length;j++){
   if(i===j)continue;const m=ns[j];
   let ex=n.x-m.x, ey=n.y-m.y, ed=Math.hypot(ex,ey)||1;
   const min=n.r+m.r+14;
   if(ed<min){const p=(min-ed)*0.06;n.vx+=ex/ed*p;n.vy+=ey/ed*p;}
  }
  n.vx*=0.82;n.vy*=0.82;
  n.x+=n.vx;n.y+=n.vy;
  n.x=Math.max(n.r+2,Math.min(W-n.r-2,n.x));
  n.y=Math.max(n.r+2,Math.min(H-n.r-2,n.y));
 }
}
function drawNetwork(){
 const cv=$('viz'), box=cv.parentElement, W=box.clientWidth, H=box.clientHeight;
 const x=hidpi(cv,W,H);
 x.clearRect(0,0,W,H);
 const me=VIZ.nodes[0];me.x=W/2;me.y=H/2;
 // links
 VIZ.links.forEach(l=>{const n=VIZ.nodes[l.t];
  x.strokeStyle=(VIZ.hover===l.t)?"rgba(140,25,51,.55)":"rgba(140,25,51,"+(0.09+Math.min(l.w,6)*0.035)+")";
  x.lineWidth=(VIZ.hover===l.t?2.4:0.8+Math.min(l.w,8)*0.35);
  x.beginPath();x.moveTo(me.x,me.y);x.lineTo(n.x,n.y);x.stroke();});
 // nodes
 VIZ.nodes.forEach((n,i)=>{
  const act=S.co===n.id;
  x.beginPath();x.arc(n.x,n.y,n.r,0,7);
  if(n.me)x.fillStyle=MAROON;
  else x.fillStyle=act?MAROON:(COLORS[n.topic]||"#7d858f");
  x.globalAlpha=(VIZ.hover!=null&&VIZ.hover!==i&&!n.me)?0.35:1;
  x.fill();
  if(act||VIZ.hover===i){x.strokeStyle=NAVY;x.lineWidth=2;x.stroke();}
  x.globalAlpha=1;
  // label
  if(n.me){x.fillStyle="#fff";x.font="600 13px "+SANS;x.textAlign="center";x.textBaseline="middle";
   x.fillText("me",n.x,n.y);}
  else if(n.n>=2||VIZ.hover===i){
   x.fillStyle=NAVY;x.font=(VIZ.hover===i?"600 ":"")+"13px "+SANS;
   x.textAlign="center";x.textBaseline="top";
   x.fillText(n.label,n.x,n.y+n.r+3);
   if(VIZ.hover===i){x.fillStyle=GRAY;x.font="12px "+SANS;
    x.fillText(n.n+" paper"+(n.n===1?"":"s")+", cited "+n.c+"×",n.x,n.y+n.r+16);}
  }
 });
}
function loopNetwork(){stepNetwork();drawNetwork();VIZ.raf=requestAnimationFrame(loopNetwork);}

/* ---------------- topics over the years ---------------- */
function drawDNA(){
 const cv=$('viz'), box=cv.parentElement, W=box.clientWidth, H=box.clientHeight;
 const x=hidpi(cv,W,H);
 x.clearRect(0,0,W,H);
 const strands=Object.keys(TOPICS).filter(t=>PUBS.some(p=>p.t.includes(t)));
 const years=[...new Set(PUBS.map(p=>p.y))].sort((a,b)=>a-b);
 const y0=years[0], y1=years[years.length-1];
 const pad={l:W<520?20:216,r:30,t:22,b:28}, iw=W-pad.l-pad.r, ih=H-pad.t-pad.b;
 const lane=ih/strands.length;
 const px=y=>pad.l+iw*(y-y0)/Math.max(1,(y1-y0));
 // axis
 x.strokeStyle="#eef0f4";x.lineWidth=1;
 years.forEach(y=>{if((y-y0)%2)return;x.beginPath();x.moveTo(px(y),pad.t-6);x.lineTo(px(y),H-pad.b+4);x.stroke();});
 x.fillStyle=GRAY;x.font="12px "+SANS;x.textAlign="center";
 years.forEach(y=>{if((y-y0)%2)return;x.fillText(y,px(y),H-pad.b+16);});
 // strands
 strands.forEach((t,i)=>{
  const cy=pad.t+lane*(i+0.5);
  const col=COLORS[t]||GRAY;
  const ps=PUBS.filter(p=>p.t.includes(t)).sort((a,b)=>a.y-b.y);
  // ribbon
  x.strokeStyle=col;x.globalAlpha=0.20;x.lineWidth=Math.min(16,4+ps.length*0.7);x.lineCap="round";
  if(ps.length){x.beginPath();x.moveTo(px(ps[0].y),cy);x.lineTo(px(ps[ps.length-1].y),cy);x.stroke();}
  x.globalAlpha=1;
  // label
  const narrow=W<520;
  x.fillStyle=NAVY;x.font="13px "+SANS;x.textAlign=narrow?"left":"right";x.textBaseline="middle";
  x.fillText(TOPICS[t]+" ("+ps.length+")",narrow?8:pad.l-14,narrow?cy-lane*0.36:cy);
  // dots
  const maxc=Math.max(...PUBS.map(p=>p.c||0),1);
  ps.forEach(p=>{
   const r=3.2+5.5*Math.sqrt((p.c||0)/maxc);
   const jitter=((p.id%3)-1)*3.4;
   x.beginPath();x.arc(px(p.y),cy+jitter,r,0,7);
   x.fillStyle=col;x.globalAlpha=VIZ.hover&&VIZ.hover.id===p.id?1:0.82;x.fill();
   x.globalAlpha=1;
   p._vx=px(p.y);p._vy=cy+jitter;p._vr=r;
  });
 });
 // hover tooltip
 if(VIZ.hover&&VIZ.hover.t2){
  const p=VIZ.hover;
  const txt=p.t2.length>62?p.t2.slice(0,61)+'…':p.t2;
  x.font="13px "+SANS;
  const w=Math.max(x.measureText(txt).width,x.measureText(p.j+", "+p.y).width)+18;
  let bx=Math.min(Math.max(p._vx-w/2,6),W-w-6), by=p._vy-46;
  if(by<4)by=p._vy+16;
  x.fillStyle="rgba(0,16,46,.94)";x.beginPath();x.rect(bx,by,w,40);x.fill();
  x.fillStyle="#fff";x.textAlign="left";x.textBaseline="top";x.fillText(txt,bx+9,by+7);
  x.fillStyle="rgba(255,255,255,.72)";x.font="12px "+SANS;
  x.fillText(p.j+", "+p.y+((p.c!=null)?", cited "+p.c+"×":""),bx+9,by+21);
 }
}

/* ---------------- window with the two pictures ---------------- */
const legend=ts=>ts.map(t=>'<div class="legend"><span class="dot" style="background:'+COLORS[t]+'"></span>'+TOPICS[t]+'</div>').join('');
function closeViz(){$('ovViz').classList.remove('on');if(VIZ.raf){cancelAnimationFrame(VIZ.raf);VIZ.raf=null;}}
$('ovViz').addEventListener('click',e=>{if(e.target===$('ovViz'))closeViz();});
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeViz();});
function openViz(mode){
 closeViz();VIZ.mode=mode;VIZ.hover=null;$('ovViz').classList.add('on');
 const net=mode==='network';
 $('vizTitle').textContent=net?'Co-authors':'Topics over the years';
 $('vizSwitch').textContent=net?'Topics over the years':'Map of co-authors';
 $('vizSwitch').onclick=()=>openViz(net?'dna':'network');
 $('vizHint').textContent=net?'A click on a person shows the papers we wrote together. The colour is the main topic of these papers.'
  :'Each dot is a paper, larger if it is cited more. A click opens it in the list.';
 if(net){
  $('vizControls').innerHTML='<label>Size by <select id="szBy"><option value="papers">number of papers</option><option value="cites">citations</option></select></label>'
   +'<label>Show people with <select id="minP"><option value="1">1 or more papers</option><option value="2">2 or more papers</option><option value="3">3 or more papers</option></select></label>';
  $('szBy').value=VIZ.sizeBy;$('minP').value=VIZ.minPapers;
  $('szBy').onchange=e=>{VIZ.sizeBy=e.target.value;sizeNodes();};
  $('minP').onchange=e=>{VIZ.minPapers=+e.target.value;buildNetwork();};
  buildNetwork();$('vizLegend').innerHTML=legend(Object.keys(TOPICS).filter(t=>VIZ.nodes.some(n=>n.topic===t)));
  loopNetwork();
 }else{
  $('vizControls').innerHTML='';$('vizLegend').innerHTML='';drawDNA();
 }
}

/* interaction */
(function(){
 const cv=$('viz');
 function pos(e){const r=cv.getBoundingClientRect();return{x:e.clientX-r.left,y:e.clientY-r.top};}
 cv.addEventListener('mousemove',e=>{
  const p=pos(e);
  if(VIZ.mode==='network'){
   if(VIZ.drag!=null){VIZ.nodes[VIZ.drag].x=p.x;VIZ.nodes[VIZ.drag].y=p.y;return;}
   let h=null;VIZ.nodes.forEach((n,i)=>{if(Math.hypot(n.x-p.x,n.y-p.y)<n.r+3)h=i;});
   VIZ.hover=h;cv.style.cursor=h!=null?'pointer':'default';
  } else {
   let h=null;PUBS.forEach(q=>{if(q._vx!=null&&Math.hypot(q._vx-p.x,q._vy-p.y)<q._vr+3.5)h=q;});
   if(h!==VIZ.hover){VIZ.hover=h;cv.style.cursor=h?'pointer':'default';drawDNA();}
  }
 });
 cv.addEventListener('mousedown',e=>{const p=pos(e);
  if(VIZ.mode==='network')VIZ.nodes.forEach((n,i)=>{if(i&&Math.hypot(n.x-p.x,n.y-p.y)<n.r+3)VIZ.drag=i;});});
 window.addEventListener('mouseup',()=>{VIZ.drag=null;});
 cv.addEventListener('click',e=>{
  const p=pos(e);
  if(VIZ.mode==='network'){
   VIZ.nodes.forEach((n,i)=>{if(i&&Math.hypot(n.x-p.x,n.y-p.y)<n.r+3){
    closeViz();clearAll();S.co=n.id;$('fCo').value=n.id;render();go('research');$('papers').parentElement.querySelector('.controls').scrollIntoView();
   }});
  } else if(VIZ.hover&&VIZ.hover.t2){closeViz();openPaper(VIZ.hover.id);}
 });
 cv.addEventListener('mouseleave',()=>{if(VIZ.mode==='dna'&&VIZ.hover){VIZ.hover=null;drawDNA();}});
})();

/* ---------------- init ---------------- */
render();fromHash();
document.fonts.ready.then(drawYearChart);
let rt;window.addEventListener('resize',()=>{clearTimeout(rt);rt=setTimeout(()=>{
 drawYearChart();if($('ovViz').classList.contains('on')&&VIZ.mode==='dna')drawDNA();},180);});
