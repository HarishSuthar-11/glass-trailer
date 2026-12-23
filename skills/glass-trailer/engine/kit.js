// glass-trailer kit: everything is a pure function of time t (seconds), so any frame can be rendered on its own.
const stage=document.getElementById('stage'),mbg=document.getElementById('mbg'),CFG=window.CFG,LG=window.LG||{};
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k;
const out=x=>1-Math.pow(1-cl(x),4),out3=x=>1-Math.pow(1-cl(x),3),io3=x=>{x=cl(x);return x<.5?4*x**3:1-Math.pow(-2*x+2,3)/2},bk=x=>{x=cl(x);const c=1.1;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const FPS=60,qf=x=>Math.round(x*FPS)/FPS;
const el=(p,h)=>{const d=document.createElement('div');d.innerHTML=h.trim();const e=d.firstElementChild;p.appendChild(e);return e};
// ---------- palette: 5 colours of ONE family (dark corner, deep, mid, warm, light) + accents
const hx=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)),rgba=(h,a)=>`rgba(${hx(h).join()},${a})`,mx=(a,b,k)=>'#'+hx(a).map((v,i)=>Math.round(mix(v,hx(b)[i],k)).toString(16).padStart(2,'0')).join('');
const C=CFG.palette;C.accent=C.accent||mx(C.light,'#ffffff',.35);C.letter=C.letter||C.warm;C.key=C.key||C.light;
for(const[k,v]of Object.entries({'--dark':C.dark,'--card1':rgba(mx(C.dark,C.deep,.22),.93),'--card2':rgba(C.dark,.95),'--edge':rgba(C.light,.75),'--glow':rgba(C.warm,.42),'--pill1':mx(C.light,'#ffffff',.8),'--pill2':mx(C.light,'#ffffff',.38),'--halo':rgba(mx(C.light,'#ffffff',.4),.32),'--ink':mx(C.dark,C.deep,.35),'--key':C.key}))document.documentElement.style.setProperty(k,v);
// very light colours would swallow white text: the background uses a calmer version of `light`
const lum=h=>{const[a,b,c]=hx(h);return(.299*a+.587*b+.114*c)/255};let GLOW=C.light;while(lum(GLOW)>.7&&GLOW!=C.warm)GLOW=lum(mx(GLOW,C.warm,.2))<lum(GLOW)-.002?mx(GLOW,C.warm,.2):mx(GLOW,C.mid,.2);
// shrink a text until it fits a width
const fitText=(e,W)=>{const r=document.createRange();r.selectNodeContents(e);const n=r.getBoundingClientRect().width;if(n>W)e.style.fontSize=parseFloat(getComputedStyle(e).fontSize)*W/n+'px';return e};
const INK=mx(C.dark,C.deep,.35),SOFT=mx(C.light,'#ffffff',.72);
// ---------- timeline helpers. PC.<bite id> = {t0,t1,w:[[text,start,speaker,end]]}. w('id',3) = start time of word 3 of that bite.
const PC={};TL.pieces.forEach(p=>PC[p.id]={...p,w:TL.words.filter(w=>w[2]==p.spk&&w[1]>=p.t0-.06&&w[1]<p.t1)});
const w=(id,i)=>{const x=PC[id].w[i];if(!x)throw new Error(`no word ${i} in bite "${id}"`);return x[1]};
const SFX=[],sf=(kind,t,gain=0)=>SFX.push([kind,+t.toFixed(3),gain]);
let jobs=[];const setS=(e,u)=>{if(e._u!==u){e._u=u;e.src=u;jobs.push(e.decode().catch(()=>console.log('MISSING FRAME',u)))}};
function srcT(id,t){const Q=PC[id].subs;let i=0;while(i<Q.length-1&&t>=Q[i+1][0]-.02)i++;return Q[i][2]+t-Q[i][0]}
const footage=(img,spk,src,cut)=>setS(img,`${cut?'cut':'frames'}/${spk}/${String(Math.floor(src*CFG.frame_fps+1e-4)).padStart(6,'0')}${cut?'.png':'.jpg'}`);
const S=[];const shot=(a,f)=>{const s={a:qf(a)};s.L=el(stage,'<div class=s></div>');s.f=f;S.push(s)};
// ---------- background: drifting mesh gradient, same moment of the drift in every scene so the colour always matches. v = 0 normal, 1 mirrored, 2 upside down
const mesh=(L,v=0)=>{const B0=[[-8,60,1150,C.warm],[38,-20,1000,C.deep],[70,40,1250,C.mid],[92,96,1150,GLOW],[8,-12,800,C.dark]].map(([x,y,z,c])=>[v==1?100-x:x,v==2?100-y:y,z,c]);
 const b=el(L,`<div class=full style="background:linear-gradient(${v==1?240:120}deg,${C.dark},${C.deep} 45%,${C.mid})"></div>`),B=B0.map(([x,y,z,c])=>el(b,`<div class=bl style="left:${x*19.2-z/2}px;top:${y*10.8-z/2}px;width:${z}px;height:${z}px;background:${c};opacity:.95"></div>`));
 const n=el(L,'<div class=full style="background:url(noise.png);background-size:960px 540px;opacity:.055;mix-blend-mode:overlay"></div>');
 return T=>{const t=45.6+(T-(L._a??T));B.forEach((e,i)=>e.style.transform=`translate(${Math.sin(t*.55+i*1.9)*150}px,${Math.cos(t*.45+i*2.3)*100}px) scale(${1+.12*Math.sin(t*.5+i)})`);const f=Math.round(T*30);n.style.backgroundPosition=`${(f*137)%960}px ${(f*71)%540}px`}};
const bloom=L=>{const e=el(L,`<div class=full style="background:radial-gradient(circle at 50% 50%,${SOFT},${C.light});mix-blend-mode:screen;z-index:80"></div>`);return u=>{const k=1-out3(u/.45);e.style.opacity=k*.5;e.style.display=k<.01?'none':'block'}};
// ---------- one world, one camera. K = [[time,x,y,zoom],[time,x,y,zoom,duration],...]. Motion blur follows the real camera speed.
const world=L=>el(el(L,'<div class=full style="overflow:visible"></div>'),'<div class=w></div>');
const pose=(K,t)=>{let p=K[0];for(let i=1;i<K.length;i++){const[a,x,y,z,d=.6]=K[i];if(t<a)break;const k=io3((t-a)/d);p=[a,mix(p[1],x,k),mix(p[2],y,k),Math.exp(mix(Math.log(p[3]),Math.log(z),k))]}return p};
const cam=(W,K,t,push=.02,t0=0)=>{const g=t=>{const p=pose(K,t);return[p[1],p[2],p[3]*(1+push*(t-t0)/3)]},[x,y,z]=g(t),[x2,y2,z2]=g(t-1/FPS);W.style.transform=`translate(${960-x*z}px,${540-y*z}px) scale(${z})`;const zz=Math.abs(z-z2)/z,vx=Math.abs((x-x2)*z)+zz*420,vy=Math.abs((y-y2)*z)+zz*240,F=W.parentNode;if(vx+vy>5){mbg.setAttribute('stdDeviation',`${Math.min(26,vx*.3).toFixed(2)} ${Math.min(26,vy*.3).toFixed(2)}`);F.style.filter='url(#mb)'}else F.style.filter='none'};
// ---------- type
const mixc=(a,b,k)=>`rgb(${a.map((v,i)=>Math.round(mix(v,b[i],k))).join()})`;
// big word: letters light up left to right, colour -> white (or -> accent with {to:C.accent})
const word=(P,s,css,{from=C.letter,to='#ffffff'}={})=>{const e=el(P,`<div class="a big" style="${css}">${[...s].map(c=>`<span>${c==' '?'&nbsp;':c}</span>`).join('')}</div>`),L=[...e.children],f=hx(from),o=hx(to);return(t,a,st=.045,d=.38)=>L.forEach((l,i)=>{const u=t-a-i*st;l.style.opacity=cl(u/.16);l.style.color=mixc(f,o,out3(u/d))})};
const rise=(e,u,y=20)=>{const k=out3(u/.34);e.style.opacity=cl(u/.22);e.style.transform=`translateY(${(1-k)*y}px)`;e.style.filter=k<.99?`blur(${((1-k)*9).toFixed(2)}px)`:'none'};
const small=(P,s,css)=>{const e=el(P,`<div class=a style="font-weight:500;letter-spacing:-.03em;${css}">${s.split(' ').map(x=>`<span style="display:inline-block;margin-right:.24em">${x}</span>`).join('')}</div>`),L=[...e.children];return(t,a,st=.07)=>L.forEach((l,i)=>rise(l,t-a-i*st))};
// ---------- pieces
const pop=(e,u,{y=60,s=.82,d=.55,r=''}={})=>{const k=bk(u/d);e.style.opacity=cl(u/.18);e.style.transform=`${r} translateY(${(1-k)*y}px) scale(${mix(s,1,k)})`;const h=e.querySelector(':scope>.sh');if(h){const q=(u-.45)/.75;h.style.transform=`translateX(${mix(-300,e.offsetWidth+200,io3(q))}px) rotate(18deg)`;h.style.opacity=q>0&&q<1?1:0}};
const box=(P,x,y,W,H,cls,h='',css='')=>el(P,`<div class="a ${cls}" style="left:${x}px;top:${y}px;width:${W}px;height:${H}px;${css}">${h}<div class=sh></div></div>`);
const pill=(P,x,y,fs,icon,s,css='')=>el(P,`<div class="a pill" style="left:${x}px;top:${y}px;font-size:${fs}px;padding:${fs*.42}px ${fs*.75}px;${css}">${icon}<span>${s}</span></div>`);
const logo=(n,z,c)=>{if(!LG[n])throw new Error(`logo "${n}" not in logos.js: python scripts/logos.py ${n}`);return`<svg width=${z} height=${z} viewBox="0 0 24 24" style="display:block;flex:none"><path d="${LG[n].d}" fill="${c||LG[n].c}"/></svg>`};
const icon=(inner,z=64,c='#fff',sw=1.6)=>`<svg width=${z} height=${z} viewBox="0 0 24 24" fill=none stroke="${c}" stroke-width=${sw} stroke-linecap=round stroke-linejoin=round style="display:block;flex:none">${inner}</svg>`;
const chk=(z,c='#35c07a')=>`<svg width=${z} height=${z} viewBox="0 0 40 40" style="display:block;flex:none"><circle cx=20 cy=20 r=19 fill="${c}"/><path d="M11.5 20.5 L17.5 26.5 L29 14.5" fill=none stroke=#fff stroke-width=4 stroke-linecap=round stroke-linejoin=round /></svg>`,crs=(z,c='#ef4a32')=>`<svg width=${z} height=${z} viewBox="0 0 40 40" style="display:block;flex:none"><circle cx=20 cy=20 r=19 fill="${c}"/><path d="M13.5 13.5 L26.5 26.5 M26.5 13.5 L13.5 26.5" fill=none stroke=#fff stroke-width=4 stroke-linecap=round /></svg>`;
const lines=(x,y,Ws,h=16,g=44,c=rgba(SOFT,.34))=>Ws.map((W,i)=>`<div class="a ln" style="left:${x}px;top:${y+i*g}px;width:${W}px;height:${h}px;border-radius:${h}px;background:${c};transform-origin:0 0"></div>`).join('');
// glowing line that draws itself: f(progress 0..1, position of a running light 0..1 or -1)
let wid=0;const wire=(P,d,{dash=0,wd=5}={})=>{const s=el(P,`<svg class=a style="left:0;top:0;overflow:visible" width=10 height=10><g style="filter:drop-shadow(0 0 10px ${rgba(C.light,.9)})"><path class=m d="${d}" fill=none stroke="${mx(C.light,'#ffffff',.85)}" stroke-width=${wd} stroke-linecap=round /></g><circle r=${wd*1.7} fill=#fff style="filter:drop-shadow(0 0 14px ${C.light})"/></svg>`),p=s.querySelector('.m'),c=s.querySelector('circle'),n=p.getTotalLength();let mk=null;if(dash){const id='wire'+(wid++);s.insertAdjacentHTML('afterbegin',`<mask id=${id} maskUnits=userSpaceOnUse x=-9999 y=-9999 width=29999 height=29999><path d="${d}" fill=none stroke=#fff stroke-width=${wd*4} /></mask>`);p.setAttribute('stroke-dasharray',`${wd*3.4} ${wd*2.6}`);p.setAttribute('mask',`url(#${id})`);mk=s.querySelector('mask path')}
 return(k,q=-1)=>{(mk||p).setAttribute('stroke-dasharray',`${n*k} ${n*2}`);p.style.opacity=k>.002?1:0;const u=k<1&&k>.002?k:q;c.style.opacity=u>=0&&u<=1?1:0;if(u>=0&&u<=1){const a=p.getPointAtLength(n*u);c.setAttribute('cx',a.x);c.setAttribute('cy',a.y)}}};
// real screenshot in a glass window. img drawn iw wide, scaled k, shifted by ox,oy (in image pixels). o._in = the image layer, for highlights in image pixels.
const win=(P,x,y,W,H,img,iw,k=1,ox=0,oy=0,bg='#000')=>{const o=box(P,x,y,W,H,'gl',`<div style="position:absolute;inset:14px;border-radius:28px;overflow:hidden;background:${bg}"><div class=in style="position:absolute;left:${-ox*k}px;top:${-oy*k}px;transform:scale(${k});transform-origin:0 0"><img src="${img}" style="display:block;width:${iw}px"></div></div>`);o._in=o.querySelector('.in');return o};
// highlighter over exact words. light:1 for a white page (multiply), default is for a dark page (screen)
const hl=(p,x,y,W,H,a,d=.8,{light=0}={})=>{const e=el(p,`<div style="position:absolute;left:${x}px;top:${y}px;width:${W}px;height:${H}px;background:${light?C.light:`linear-gradient(90deg,${C.mid},${C.warm})`};mix-blend-mode:${light?'multiply':'screen'};border-radius:9px"></div>`);sf('swipe',a);return t=>e.style.clipPath=`inset(0 ${(1-io3((t-a)/d))*100}% 0 0)`};
// ---------- plain speaker shot with a slow push. o.f(L,s) may add things on top and return an updater. o.x / o.y = zoom anchor 0..1
const speaker=(id,o={})=>(L,s)=>{const spk=PC[id].spk,c=el(L,'<div class=camw><img></div>'),im=c.firstChild;el(L,`<div class=full style="background:linear-gradient(180deg,transparent 58%,${rgba(C.dark,.55)} 82%,${rgba(C.dark,.9)})"></div>`);if(s.a>1)sf('cut',s.a);const x=o.f&&o.f(L,s);
 return t=>{const z=(o.z||1.01)*(1+.032*cl((t-s.a)/Math.max(2.5,s.b-s.a)));footage(im,spk,srcT(id,t));c.style.transform=`translate(${-1920*(z-1)*(o.x??.5)}px,${-1080*(z-1)*(o.y??.42)}px) scale(${z})`;x&&x(t)}};
// ---------- captions: [bite id, first word, last word, 'text with *key words'] - whole words, fade + small rise, key words in colour
const CP=[];const captions=l=>CP.push(...l);let CE,cur=-2;const nz=x=>x.toLowerCase().replace(/[^\p{L}\p{N}']/gu,'');
function prepCaps(){CP.forEach(c=>{let j=c[1];const P=PC[c[0]].w;c.L=[];c[3].split(' ').forEach(q=>{let m=j;while(m<=c[2]&&nz(P[m][0])!=nz(q))m++;if(m>c[2]){console.log('CAPTION WORD NOT FOUND IN SPEECH:',q,'in',c[3]);m=Math.min(j,c[2])}c.L.push(P[m][1]-.04);if(q[0]=='*')sf('key',P[m][1]-.02);j=m+1});c.a=c.L[0]-.02;c.e=P[c[2]][3]+.4});
 CP.sort((a,b)=>a.a-b.a);CP.forEach((c,i)=>{const n=CP[i+1];if(n&&n.a<c.e+.35)c.e=n.a});
 CP.forEach(c=>{const h=S.findLast(x=>c.a+.12>=x.a),E=Math.min(c.e,h.b),l=c.L[c.L.length-1],lim=E-Math.min(.32,(E-c.L[0])*.3),k=l>lim?(lim-c.L[0])/(l-c.L[0]):1;if(k<1)c.L=c.L.map(x=>c.L[0]+(x-c.L[0])*k);c.h=E-c.L[c.L.length-1]})}
async function init(){await Promise.all([400,500,600,700,800].map(f=>document.fonts.load(f+' 40px In')));S.forEach((s,i)=>{s.b=S[i+1]?S[i+1].a:TL.dur;if(s.b<=s.a)console.log('SHOT ORDER PROBLEM at',s.a)});S.forEach(s=>{s.L._a=s.a;s.d=s.f(s.L,s)});prepCaps();CE=el(stage,'<div class=cap></div>');
 await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>console.log('MISSING IMAGE',i.src))));return{dur:TL.dur,sfx:SFX.sort((a,b)=>a[1]-b[1]),shots:S.map(s=>[s.a,s.b]),caps:CP.map(c=>[c[3],c.a,c.e,c.h])}}
async function seek(t){jobs=[];S.forEach(s=>{const on=t>=s.a-1e-4&&t<s.b-1e-4;s.L.style.display=on?'block':'none';if(on)s.d(t)});
 let i=CP.findIndex(c=>t>=c.a&&t<c.e),sh=S.findLast(s=>t>=s.a-1e-4);if(i>=0&&!(CP[i].a>=sh.a-.12&&CP[i].a<sh.b))i=-1;
 if(i!==cur){cur=i;CE.style.display=i<0?'none':'block';if(i>=0){const o=CP[i][4]||{};CE.innerHTML=CP[i][3].split(' ').map(q=>`<span class=wd style="display:inline-block;margin:0 .115em">${q[0]=='*'?`<b>${q.slice(1)}</b>`:q}</span>`).join('');CE.style.left=(o.x??0)+'px';CE.style.width=(o.w??1920)+'px';CE.style.top=(o.y??914)+'px';CE.style.fontSize=(o.fs??68)+'px'}}
 if(i>=0)CE.querySelectorAll('.wd').forEach((e,j)=>rise(e,t-CP[i].L[j],22));await Promise.all(jobs)}
