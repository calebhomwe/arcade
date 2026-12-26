/* NISTAR gameplay: judging, holds, ribbons, flicks, Grace, and everything drawn on the road */
'use strict';
const clamp=(v,a,b)=>v<a?a:v>b?b:v,lerp=(a,b,t)=>a+(b-a)*t,ease=t=>t*t*(3-2*t),R3=3;
const WIN={p:.048,g:.095,o:.135};            /* seconds either side of the beat */
const RANK=[['SSS',.99],['SS',.97],['S',.94],['A',.88],['B',.78],['C',.62],['D',0]];
const rankOf=a=>RANK.find(r=>a>=r[1])[0];
const GLASS=[[1,.42,.66],[.36,.9,1],[1,.8,.36],[.72,.52,1],[.45,1,.66],[1,.6,.36]],HIT={pp:[1,.9,.55],p:[.42,.74,1],g:[.78,.52,1],o:[.36,.86,.68]},GREY=[.62,.66,.8];
/* reused every frame, so drawing makes no rubbish for the phone to collect */
const TH=new Float32Array(3),FIG={rc:null,rim:TH,tone:[1,1,1],wind:1,breath:0,lit:0,al:1},WIN_={rc:null,built:0,shat:0,form:0},DRAW={va:null,vb:null,th:null,t:0,en:0,pulse:0,grace:0,mixv:0,dim:0,sweep:0,road:0,press:null,fig:null,win:null,skin:0},GTH=[1,.82,.42],C1=[1,1,1],BAR=[1,.85,.5],TBAR=[1,1,1],VIS=[];
const ringing=n=>n.st===1,keep=(a,f)=>{let k=0;for(let i=0;i<a.length;i++)if(f(a[i]))a[k++]=a[i];a.length=k;},fxLive=f=>f.t<.42,ptLive=p=>p.l>0&&p.y<GLR.H+60;
const AP={easy:1.62,normal:1.32,hard:1.08,master:.94};
const HC=[1,1,1],TIPS=['w_tap','w_hold','w_flick','w_follow'],K0=[.45,.5,.62],K1=[1,.88,.58],K2=[.78,1,1],K3=[.55,.92,1],K4=[.5,.5,.6],K5=[.5,.48,.45],K6=[1,.72,.25],K7=[1,.86,.52],K8=[1,.78,.36],K9=[.5,.9,1],K10=[1,.95,.8],K11=[1,.78,.32],K12=[.74,.42,1],K13=[.3,.9,1],K14=[1,.8,.4],K15=[.32,.62,1],K16=[1,.9,.6],VC=[1,.52,.70];
let HID=false;
const fade=z=>{let a=1-clamp((z-.80)/.2,0,1);if(HID)a*=clamp((z-.20)/.16,0,1);return a;},silkX=(t,k,now)=>Math.sin(t*8.2+k*2.1+now*(1.3+k*.4))*.17,silkW=(t,k,now)=>.30+.13*Math.sin(t*6.1+k*1.7-now*1.1);
function drawSay(m,y,now){if(!m)return;const u=now-m.t;if(u<0||u>m.d)return;const L=GLR,W=L.W,Q=L.uv['_'+m.w],k=Math.min(1,(W-24)/Q[0])*(1+.5*Math.max(0,1-u*6)),o=clamp(Math.min(u*8,(m.d-u)*4),0,1);L.spr('soft',L.cx,y,W*1.2,Q[1]*k*2,[.1,.14,.4],.55*o);L.spr(m.w,L.cx,y,Q[0]*k,Q[1]*k,C1,o);}
const G={on:false,S:null,N:[],fx:[],pt:[],press:new Float32Array(6),L:4,mid:1.5,P:new Map(),
 /* ---- set up a song ---- */
 prep(S,diff,mod){mod=mod||{};this.S=S;this.diff=diff;this.mod=mod;this.help=mod.lesson?null:UI.who();this.covers=this.help==='glass'?1:0;this.T0=0;this.sung=0;this.L=mod.lesson||mod.chart||!S.charts6||SET.six===false||GLR.H>=GLR.W?4:6;const TP=this.L-1;this.mid=TP/2;GLR.lanes(this.L);const mir=!mod.lesson&&!!mod.mirror!==!!(SET.mirror),B=S.beats;const PA=this.parts=S.parts||[[0,'']],pe=i=>i+1<PA.length?PA[i+1][0]:S.dur+9;let CH=mod.chart||(this.L===6?S.charts6:S.charts)[diff];if(mod.part!==undefined)CH=CH.filter(n=>n[0]>=PA[mod.part][0]-.06&&n[0]<pe(mod.part)-.06);this.N=CH.map((n,i)=>{const l=mir?TP-n[1]:n[1];return {i,t:n[0],l,ty:n[2],dur:n[3]||0,c:n[4]&1,src:n[4]>>1,path:n[5]?n[5].map(p=>[p[0],mir?TP-p[1]:p[1]]):null,st:0,on:false,held:0,tk:0,w:(n[4]?1.5:1)*(n[2]===1?1.8:n[2]===3?2.2:1)};});
  this.win={p:WIN.p*(mod.tight?.62:1)*(diff==='easy'?1.25:diff==='normal'?1.1:1),g:WIN.g*(mod.tight?.62:1)*(diff==='easy'?1.25:1),o:WIN.o*(mod.tight?.7:1)*(diff==='easy'?1.2:1)};
  this.ap=AP[diff]*Math.pow(1.13,5-SET.speed)*(mod.fast?.72:1);this.W=this.N.reduce((a,n)=>a+n.w,0);this.tot=this.N.length;
  Object.assign(this,{acc:0,got:0,combo:0,max:0,cnt:{pp:0,p:0,g:0,o:0,m:0},err:[],life:1000,bonus:0,score:0,shown:0,gm:0,ga:0,gEnd:0,gN:0,saved:0,rose:0,head:0,fx:[],pt:[],end:false,hist:[],last:null,jt:-9,cp:0,mixv:0,mixT:0,sweep:0,bi:0,act:[],hint:{},cut:0,lifeT:0,brk:0});this.P.clear();this.press.fill(0);
  /* loud stretches of 16 beats change the stage */
  const blk=[];for(let i=S.ph;i<B.length;i+=16){const a=S.nrg.slice(i,i+16);blk.push(a.reduce((x,y)=>x+y,0)/Math.max(1,a.length));}const hi=Math.max(...blk)*.86;this.lift=B.map((_,i)=>{const b=Math.floor((i-S.ph)/16);return b>=1&&blk[b]>=hi?1:0;});
  this.pw=PA.map(()=>0);this.pa=PA.map(()=>0);let pv=null;for(const n of this.N){let k=0;while(k+1<PA.length&&n.t>=PA[k+1][0]-.06)k++;n.pt=k;this.pw[k]+=n.w;if(n.src===1){if(pv&&n.t-pv.t-pv.dur<1.15&&n.t>pv.t+.02)pv.nx=n;pv=n;}}
  this.win0=this.win;if(mod.lesson){this.win={p:.09,g:.16,o:.24};this.ap=1.7;}
  this.last_t=this.N.length?Math.max(...this.N.map(n=>n.t+n.dur)):S.dur-1;},
 /* ---- time ---- */
 now(){return this.fake!==undefined?this.fake:AU.at(performance.now());},tev(e){const p=performance.now(),x=e&&e.timeStamp;return this.fake!==undefined?this.fake:AU.at(x&&Math.abs(p-x)<160?x:p);},
 /* ---- judging ---- */
 lf(x){return (x-GLR.cx)/GLR.ws+this.L/2;},
 near(T,lf,kb){const l=clamp(Math.floor(lf),0,this.L-1),h=this.help,w=this.win.o*(h==='zone'&&this.head<10?1.35:h==='dnb'&&this.head<this.N.length&&this.N[this.head].ty===2?1.25:1);let b=null,bs=9;for(let i=this.head;i<this.N.length;i++){const n=this.N[i];if(n.t-T>w)break;if(n.st)continue;const d=Math.abs(n.t-T);if(d>w)continue;const off=n.l===l?0:kb?9:Math.min(Math.abs(lf-n.l),Math.abs(lf-n.l-1));if(off>.42)continue;const s=(n.t-T)*.6+d*.4+off*.5;if(s<bs){bs=s;b=n;}}return b;},
 down(id,x,y,e,key){const T=this.tev(e),lf=key===undefined?this.lf(x):key+.5,l=clamp(Math.floor(lf),0,this.L-1);const p={x,y,lf,l,x0:x,y0:y,lx:x,ly:y,lt:T,T,arm:null,key:key!==undefined};this.P.set(id,p);this.press[l]=1;
  const n=this.near(T,lf,p.key);if(!n){/* catch a hold that already started */for(const h of this.act)if(!h.on&&T<h.t+h.dur-.12&&Math.abs(this.hx(h,T)+this.L/2-lf)<1.05){h.on=true;return;}return;}
  const er=T-n.t;if(n.ty===2&&!p.key){p.arm=n;n.st=9;n.er=er;n.at=T;return;}this.hit(n,er,T);},
 move(id,x,y,e){const p=this.P.get(id);if(!p||p.key)return;const T=this.tev(e);p.x=x;p.y=y;p.lf=this.lf(x);p.l=clamp(Math.floor(p.lf),0,this.L-1);if(p.arm&&Math.hypot(x-p.x0,y-p.y0)>13){const n=p.arm;p.arm=null;this.hit(n,n.er,T);p.x0=x;p.y0=y;return;}
  if(T-p.lt>.07){const v=Math.hypot(x-p.lx,y-p.ly);if(v>24)for(let i=this.head;i<this.N.length;i++){const n=this.N[i];if(n.t-T>this.win.g)break;if(!n.st&&n.ty===2&&Math.abs(n.l+.5-p.lf)<1){this.hit(n,T-n.t,T);break;}}p.lx=x;p.ly=y;p.lt=T;}},
 up(id,e){const p=this.P.get(id);if(!p)return;this.P.delete(id);if(p.arm){const n=p.arm;p.arm=null;this.hit(n,Math.sign(n.er||1)*Math.max(Math.abs(n.er),this.win.p+.002),this.tev(e));}},
 hit(n,er,T){const a=Math.abs(er)/(n.i<10&&this.help==='zone'?1.35:n.ty===2&&this.help==='dnb'?1.25:1),w=this.win,j=a<=w.p*.5?'pp':a<=w.p?'p':a<=w.g?'g':'o';n.st=1;this.err.push([n.t,er*1000]);if(n.ty===1||n.ty===3){n.on=true;n.j=j;this.act.push(n);this.judge(j,n,er,.5);}else{n.st=2;this.judge(j,n,er,1);}
  AU.tap(n,this.L,j==='o'?.55:1);this.boom(n,j);if(navigator.vibrate&&SET.haptic)try{navigator.vibrate(8);}catch(e){}},
 judge(j,n,er,part){if(this.mod.lesson&&j==='m')return;const v={pp:1,p:1,g:.7,o:.35,m:0}[j],w=n.w*part;this.got+=w;this.acc+=w*v;this.pa[n.pt]+=w*v;if(part!==.5||j==='m')this.cnt[j]++;else n.hj=j;const x=n.l-this.mid;
  if(j==='m'){if(this.ga>0||this.covers>0){if(this.ga<=0)this.covers--;this.saved++;this.say('w_saved',.9);this.combo++;}else{if(this.combo>=10)AU.sfx('miss',.6);AU.dull();this.combo=0;this.brk=1;this.crack(x);this.hurt({easy:32,normal:46,hard:58,master:64}[this.diff]*(this.help==='night'?.85:1));}}
  else{STAGE.note();if(n.c||n.ty===3)STAGE.cheer=1;this.combo++;this.max=Math.max(this.max,this.combo);this.cp=1;if(this.combo%50===0)this.mile(this.combo);if(j!=='o')this.life=Math.min(1000,this.life+(j==='g'?2:5));if(this.ga>0){this.bonus+=w*v;this.gN++;}else this.gm=Math.min(1,this.gm+(j==='g'?.45:j==='o'?.15:1)*(n.c?3:1)*(this.help==='burst'?1.15:1)/Math.min(72,this.tot*.2));}
  this.last={j:j==='pp'?'w_pp':{p:'w_p',g:'w_g',o:'w_o',m:'w_m'}[j],e:j==='m'||Math.abs(er)<this.win.p*.62?0:er<0?-1:1,x};this.jt=performance.now()/1000;},
 mile(c){const L=GLR,w=c>=800?'w_m800':c===50||c%100===0?'w_m'+c:null;if(!w)return;this.say(w,1.3);STAGE.cheer=1;this.sweep=this.sweep||.001;if(this.help==='sky')this.life=Math.min(1000,this.life+60);AU.sfx('whoosh',.45);this.fx.push({x:0,t:0,c:HIT.pp,k:1.6,g:1,ty:0,j:'pp'});if(SET.calm)return;for(let i=0;i<26;i++)this.pt.push({k:'spark',x:L.W*Math.random(),y:L.yhit,vx:(Math.random()-.5)*80,vy:-260-Math.random()*420,r:0,vr:0,s:8+Math.random()*10,l:.6+Math.random()*.6,c:HIT.pp,a:-1,g:260});},
 /* a miss: dull pieces fall away from the line */
 crack(x){const L=GLR;for(let i=0;i<6&&this.pt.length<260;i++)this.pt.push({k:'shard',x:L.sx(x,1)+(Math.random()-.5)*L.ws*.7,y:L.yhit,vx:(Math.random()-.5)*70,vy:-40-Math.random()*90,r:Math.random()*6,vr:(Math.random()-.5)*7,s:7+Math.random()*9,l:.5,c:GREY,a:.6,g:520});},
 hurt(d){if(SET.nofail||this.mod.nofail||this.mod.lesson||this.mod.part!==undefined)return;this.life-=d;if(this.diff==='easy'&&this.T0<30)this.life=Math.max(this.life,60);if(this.life<=0){this.life=0;UI.fell();}},
 say(w,t){this.msg={w,t:performance.now()/1000,d:t};},
 /* centre of a hold or ribbon at a song time, in lanes from the middle */
 hx(n,T){if(!n.path)return n.l-this.mid;const d=T-n.t,p=n.path;if(d<=0)return p[0][1]-this.mid;for(let i=1;i<p.length;i++)if(d<=p[i][0]){const u=(d-p[i-1][0])/(p[i][0]-p[i-1][0]||1);return lerp(p[i-1][1],p[i][1],ease(clamp((u-.18)/.64,0,1)))-this.mid;}return p[p.length-1][1]-this.mid;},
 /* ---- each frame ---- */
 step(T,dt){const S=this.S,N=this.N;this.T0=T;STAGE.step(T,dt,this);while(this.head<N.length&&N[this.head].st&&N[this.head].st!==9)this.head++;
  for(let i=this.head;i<N.length;i++){const n=N[i];if(n.t>T+.02&&!(this.auto&&n.t<=T+.02))if(n.t-T>.02)break;if(n.st===9&&T-n.at>.17){const p=[...this.P.values()].find(p=>p.arm===n);if(p)p.arm=null;this.hit(n,Math.sign(n.er||1)*Math.max(Math.abs(n.er),this.diff==='easy'?0:this.win.p+.002),T);continue;}if(n.st)continue;
   if(this.auto){if(T>=n.t){const m=this.auto===2?(Math.random()<.02?9:(Math.random()-.5)*.09):0;if(m===9){n.st=2;this.judge('m',n,1,1);}else{this.hit(n,m,T);this.press[n.l]=1;}}continue;}
   if(T-n.t>this.win.o){if(n.ty===1||n.ty===3){n.st=1;n.on=false;n.j='m';this.act.push(n);this.judge('m',n,1,.5);}else{n.st=2;this.judge('m',n,1,1);}}}
  /* holds and ribbons that are ringing */
  if(this.act.length){for(const n of this.act){const e=n.t+n.dur,x=this.hx(n,T);let ok=!!this.auto&&n.j!=='m';if(!ok)for(const p of this.P.values()){const q=p.lf-this.L/2;if(p.key?(n.path?(p.l<this.L/2)===(x<0)||Math.abs(p.l-this.mid-x)<1.1:p.l===n.l):Math.abs(q-x)<(n.path?1.2:.95)){ok=true;break;}}
    if(ok&&!n.on&&T<e-.1)n.on=true;if(!ok)n.on=false;n.lit=ok;if(ok)n.held+=dt;if(ok&&T<e){n.tk+=dt;const q=30/S.bpm;if(n.tk>=q){n.tk-=q;this.combo++;this.max=Math.max(this.max,this.combo);this.cp=.5;if(this.ga<=0)this.gm=Math.min(1,this.gm+.35/Math.min(72,this.tot*.2));}if(Math.random()<dt*46)this.spark(GLR.sx(x,1)+(Math.random()-.5)*GLR.ws*.5,GLR.yhit,n.path?[1,.82,.4]:[.55,.9,1],1);}
    if(T>=e){n.st=2;const f=n.held/Math.max(.05,n.dur-.10)+(this.help==='lamp'?.08:0),j=f>=.86?(n.j==='pp'||n.j==='p'?n.j:'p'):f>=.6?'g':f>=.3?'o':'m';if(j!=='m'){this.boom(n,j,this.hx(n,e));AU.tap(n,this.L,.5,1);}this.judge(j,n,0,.5000001);}}
   keep(this.act,ringing);}
  /* while a held note rings, the song itself blooms */
  let sing=0;for(let i=0;i<this.act.length;i++)if(this.act[i].lit)sing=1;if(sing!==this.sung){this.sung=sing;AU.sing(sing);}
  /* beats */
  const B=S.beats;while(this.bi<B.length&&B[this.bi]<=T){const i=this.bi++;this.pulse=1;const bar=(i-S.ph)%4===0;if(bar){if(this.gm>=1&&this.ga<=0)this.grace(T,i);const l=this.lift[i];if(l!==this.mixT){this.mixT=l;this.sweep=.001;}}}
  this.pulse=Math.max(0,(this.pulse||0)-dt*3.1);this.mixv+=clamp(this.mixT-this.mixv,-dt/.9,dt/.9);if(this.sweep){this.sweep+=dt/1.1;if(this.sweep>=1)this.sweep=0;}
  if(this.gEnd){this.gm=clamp((this.gEnd-T)/(this.gEnd-this.gBeg),0,1);if(T>=this.gEnd){this.gEnd=0;this.gm=0;this.ga=-1;UI.grace(false);}}this.gv=lerp(this.gv||0,this.ga>0?1:0,1-Math.exp(-dt*5));
  for(let i=0;i<6;i++){let h=0;for(const p of this.P.values())if(p.l===i)h=1;this.press[i]=h?Math.max(.62,this.press[i]-dt*2):Math.max(0,this.press[i]-dt*5);}
  this.cp=Math.max(0,this.cp-dt*6);this.brk=Math.max(0,this.brk-dt*3);
  const a=this.W?this.acc/this.W:0;this.score=Math.round(900000*a+100000*Math.min(1,this.max/Math.max(1,this.tot))+60000*this.bonus/this.W);this.shown+=(this.score-this.shown)*Math.min(1,dt*14);
  if(this.mod.lesson)LESSON.step(T,this);
  if(!this.end&&T>this.last_t+1.5){this.end=true;UI.finish();}},
 grace(T,i){const B=this.S.beats,bl=60/this.S.bpm,n=Math.ceil(7.2/(bl*4))*4;this.ga=1;this.gBeg=T;this.gEnd=B[Math.min(B.length-1,i+n)]||T+7;this.sweep=.001;STAGE.boomFlash(.3);this.cut=performance.now()/1000;AU.sfx('grace',.8);AU.sfx('hit',.55);UI.grace(true);for(let k=0;k<22;k++)this.pt.push({k:'feather',x:(k%2?Math.random()*.34:1-Math.random()*.34)*GLR.W,y:-20-Math.random()*GLR.H*.22,vx:(Math.random()-.5)*40,vy:70+Math.random()*90,r:Math.random()*6,vr:(Math.random()-.5)*2.4,s:16+Math.random()*24,l:1.4+Math.random()*1.6,c:[1,.96,.84],a:.95});},
 boom(n,j,x){x=x===undefined?(n.path?n.path[0][1]:n.l)-this.mid:x;const glass=STAGE.glass,c=glass?GLASS[n.l]:n.c||n.ty===3?[1,.80,.36]:j==='g'||j==='o'?HIT[j]:n.ty===2?[.80,.52,1]:n.ty===1?[.45,.95,1]:HIT.p,k=j==='pp'||j==='p'?1:j==='g'?.72:.45;this.fx.push({x,t:0,c,k,g:n.c,ty:n.ty,j});const X=GLR.sx(x,1),Y=GLR.yhit,m=(10*k+(n.c?8:0))*(SET.calm?.5:1);for(let i=0;i<m;i++)this.spark(X+(Math.random()-.5)*GLR.ws*.6,Y,c,1.3,glass&&i%2?'shard':0);if(n.ty===2)for(let i=0;i<5;i++)this.pt.push({k:'chev',x:X,y:Y-20,vx:(Math.random()-.5)*160,vy:-360-Math.random()*240,r:0,vr:0,s:26,l:.5,c,a:-.9});
  if(n.ty===3)for(let i=0;i<6&&this.pt.length<260;i++)this.pt.push({k:'feather',x:X,y:Y-12,vx:(i-2.5)*55,vy:-150-Math.random()*120,r:Math.random()*6,vr:(Math.random()-.5)*5,s:13,l:.7,c:HIT.pp,a:-.8,g:240});},
 spark(x,y,c,k,kind){if(this.pt.length>260)return;const a=-1.57+(Math.random()-.5)*2.2,v=(130+Math.random()*330)*k;this.pt.push({k:kind||'spark',x,y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,r:a,vr:kind?8:0,s:(kind?9:5)+Math.random()*9,l:.32+Math.random()*.4,c,a:-1,g:520});},
 /* ---- drawing ---- */
 z(t,T){return (t-T)/this.ap;},
 render(T,dt){const L=GLR,S=this.S,th=S.st.c,now=performance.now()/1000,W=L.W,H=L.H,calm=SET.calm;L.begin();const en=(S.nrg[clamp(this.bi,0,S.nrg.length-1)]||0)/9;this.en=lerp(this.en||0,en,1-Math.exp(-dt*2));const lvl=this.lv=lerp(this.lv||0,AU.level(),.35),pu=Math.max(this.pulse*(.35+.65*this.en),lvl*.55)*(calm?.35:1),gv=this.gv||0;
  L.sway=calm?0:lerp(L.sway,Math.sin(now*.5)*.25,.04);const px=L.ws/110;
  /* the performer leans with each beat, the other way every time */
  const Bs=S.beats,bi=this.bi,u=bi>0&&bi<Bs.length?clamp((T-Bs[bi-1])/(Bs[bi]-Bs[bi-1]),0,1):0,lit=STAGE.lit;L.lean=lerp(L.lean,calm?0:(bi&1?1:-1)*Math.sin(u*3.1416)*(.006+.014*this.en+.008*lit)+Math.sin(now*.7)*.004,.2);
  STAGE.back(L,this,T,dt,now);L.mark(0);STAGE.glow(L,this,now);L.mark(1);
  /* bar lines */
  const B=S.beats;for(let i=Math.max(0,this.bi-2);i<B.length;i++){const z=this.z(B[i],T);if(z>1)break;if(z<-.06)continue;const bar=(i-S.ph)%4===0,a=(bar?.55:.20)*(1-z*z),h=bar?.0042:.0022,h2=h*(1+z*3);L.strip('px',0,L.L,z-h2,0,L.L,z+h2,gv>.5?[1,.85,.5]:[th[0]*.5+.5,th[1]*.5+.5,th[2]*.5+.5],-a*.55,-a*.55);}
  /* combo sits on the glass, under the notes */
  if(this.combo>4&&!this.end){const s=(''+this.combo),k=(W>H?.70:.86)*Math.min(1.1,px*1.0)*(1+.16*this.cp),w=52*k,y=L.yh+(L.yhit-L.yh)*.44,x0=L.cx-(s.length-1)*w/2,c=gv>.4?[1,.88,.56]:[1,1,1];for(let i=0;i<s.length;i++)L.spr('d'+s[i],x0+i*w,y,74*k,112*k,c,.80);const q=L.uv._w_c;L.spr('w_c',L.cx,y+66*k,q[0]*.72*k,q[1]*.72*k,c,.75);}
  /* holds and ribbons */
  const vis=VIS;vis.length=0;for(let i=this.head;i<this.N.length;i++){const n=this.N[i];if(n.t-T>this.ap)break;if(n.st!==2)vis.push(n);}for(let i=0;i<this.act.length;i++)if(vis.indexOf(this.act[i])<0)vis.unshift(this.act[i]);
  HID=this.mod.hidden;
  for(let q=vis.length-1;q>=0;q--){const n=vis[q];if(!n.dur)continue;const lit=n.st===1&&n.lit,dead=n.st===1&&!n.lit,t0=n.st===1?Math.max(n.t,T):n.t,e=n.t+n.dur,z0=Math.max(this.z(t0,T),-.12),z1=Math.min(1,this.z(e,T));if(z1<=z0)continue;
   if(n.ty===1){const c=dead?K0:gv>.5?K1:lit?K2:K3,a=dead?.34:lit?1:.80,x=n.l-this.mid,m=(z0+z1)/2;L.strip('beam',x,.80,z0,x,.80,z1,c,a*fade(z0),a*fade(z1));L.strip('px',x,.56,z0,x,.56,z1,c,-(lit?.42:.12)*fade(z0),-(lit?.2:.05)*fade(z1));if(z1<1){const d=L.d(z1),w=.84*L.ws/d;L.spr('n_hold',L.sx(x,d),L.sy(d),w,w*.17,dead?K4:C1,.8*fade(z1));}}
   else{const st=Math.max(.018,n.dur/ Math.max(6,Math.ceil(n.dur/.045))),c=dead?K5:C1;let on_=false,pu_=0,pz_=0,px_=0;for(let u=t0;;u=Math.min(e,u+st)){const z=this.z(u,T);if(z>1)break;const x=this.hx(n,u);if(on_){const a0=fade(pz_)*(dead?.35:1),a1=fade(z)*(dead?.35:1);L.strip('px',px_,.74,pz_,x,.74,z,K6,-(lit?.40:.16)*a0,-(lit?.40:.16)*a1);for(let k=0;k<3;k++){const o0=silkX(pu_,k,now),w0=silkW(pu_,k,now),o1=silkX(u,k,now),w1=silkW(u,k,now);L.strip('silk',px_+o0,w0,pz_,x+o1,w1,z,k===1?K7:c,(lit?1:.86)*a0,(lit?1:.86)*a1);}}on_=true;pu_=u;pz_=z;px_=x;if(u>=e)break;}
     if(z1<1){const d=L.d(z1),w=.80*L.ws/d;L.spr('n_ribbon',L.sx(this.hx(n,e),d),L.sy(d),w,w*.2,C1,.9*fade(z1));}}
   if(lit){const x=L.sx(this.hx(n,T),1),k=1+.12*Math.sin(now*40);L.spr('glow',x,L.yhit,L.ws*1.9*k,L.ws*1.2*k,n.ty===3?K8:K9,-.8);L.spr('star',x,L.yhit,L.ws*1.5*k,L.ws*1.5*k,C1,-.8,now*1.7);}}
  /* a thread of light joins the sung notes, so the tune can be seen before it is heard */
  for(let q=0;q<vis.length;q++){const n=vis[q],m=n.nx;if(!m||n.st===2||m.st===2)continue;const a0=n.t+n.dur,a1=m.t,x0=n.path?n.path[n.path.length-1][1]-this.mid:n.l-this.mid,x1=m.l-this.mid;let s0=Math.max(a0,T),s1=Math.min(a1,T+this.ap);if(s1<=s0)continue;const at=s=>lerp(x0,x1,ease((s-a0)/(a1-a0||1)));let p=s0;const st=(s1-s0)/6;for(let k=0;k<6;k++){const s=p+st,z0=this.z(p,T),z1=this.z(s,T);L.strip('px',at(p),.055,z0,at(s),.055,z1,VC,-.55*fade(z0),-.55*fade(z1));L.strip('px',at(p),.20,z0,at(s),.20,z1,VC,-.13*fade(z0),-.13*fade(z1));p=s;}}
  /* notes, far to near; lines join notes struck together */
  for(let q=vis.length-1;q>=0;q--){const n=vis[q];if(n.st===1||n.st===2)continue;const z=this.z(n.t,T);if(z>1||z<-.13)continue;const d=L.d(z),a=fade(z),x=L.sx(n.l-this.mid,d),y=L.sy(d),w=1.12*L.ws/d,h=w*.30;const m=vis[q-1];if(m&&!m.st&&Math.abs(m.t-n.t)<.004&&m.l!==n.l){const x2=L.sx(m.l-this.mid,d);L.spr('line',(x+x2)/2,y,Math.abs(x2-x),10/d*px,K10,-.8*a);}
   const c=n.c?K11:n.src===1&&n.ty===0?VC:n.ty===2?K12:n.ty===1?K13:n.ty===3?K14:K15;L.spr('soft',x,y+h*.35,w*1.45,h*1.9,c,-(n.c?.62:.42)*a);L.spr(n.c&&n.ty===0?'n_gold':n.ty===2?'n_flick':n.ty===1?'n_hold':n.ty===3?'n_ribbon':n.src===1?'n_voice':'n_tap',x,y-h*.10,w,h,C1,a);
   if(STAGE.glass){const gc=GLASS[n.l];L.spr('needle',x,y-h*2.0,w*.11,h*3.6,gc,-.85*a*(1-z*.5));L.spr('star',x,y-h*.1,w*.5,w*.5,gc,-.7*a,0);}
   if(n.c)L.spr('star',x,y-h*.1,w*.85,w*.85,K16,-(.55+.3*Math.sin(now*9+n.i))*a,now*.8);if(n.ty===2)for(let k=0;k<2;k++){const u=(now*1.7+k*.5)%1;L.spr('chev',x,y-h*(.85+u*1.15),w*.44,w*.27,C1,a*Math.sin(u*3.1416));}
   if(UI.hints&&!UI.hints[n.ty]&&z<.62&&z>0){const k=TIPS[n.ty],Q=L.uv['_'+k],s=Math.min(.9,px)*.8;L.spr(k,clamp(x,Q[0]*s/2+4,W-Q[0]*s/2-4),y-h*1.5-18*s,Q[0]*s,Q[1]*s,C1,a);if(z<.03)(UI.seen=UI.seen||{})[n.ty]=1;}}
  /* the line you play on */
  const Y=L.yhit;if(gv>.4){HC[0]=1;HC[1]=.86;HC[2]=.5;}else for(let c=0;c<3;c++)HC[c]=lerp(th[c],1,.5);const hc=HC;L.spr('line',L.cx+L.sway*6,Y,L.ws*(L.L+.1),20*px*(1+pu*.5),hc,-1);L.spr('soft',L.cx+L.sway*6,Y,L.ws*(L.L+.6),54*px,hc,-(.30+.35*pu));for(let i=0;i<L.L;i++){const x=L.sx(i-this.mid,1),p=this.press[i];L.spr('pad',x,Y,L.ws*(1.0+.05*p),L.ws*.30,p>.05?C1:hc,.42+.5*p);if(p>.05){L.spr('soft',x,Y,L.ws*1.3,L.ws*.5,hc,-.7*p);L.spr('pillar',x,Y-L.ws*.75,L.ws*.9,L.ws*1.5,hc,-.34*p);}}for(let i=0;i<=L.L;i++){const s=(15+5*pu)*px;L.spr('node',L.sx(i-L.L/2,1),Y,s,s,C1,.95);}
  /* hits */
  for(const f of this.fx){f.t+=dt;const u=f.t/.42;if(u>=1)continue;const x=L.sx(f.x,1),k=f.k,o=1-u,e=1-Math.pow(1-u,3),s=L.ws*(f.g?1.75:1.35)*k;
   if(f.j==='o'){L.spr('ring2',x,Y,s*(.8+1.2*e),s*(.8+1.2*e)*.42,f.c,-.6*o);continue;}
   if(f.j==='pp'){L.spr('diamond',x,Y-s*.1,s*(.35+1.15*e),s*(.35+1.15*e),HIT.pp,-1*o*o);L.spr('line',x,Y,s*(1+2.2*e),9,C1,-o*o);}L.spr('ring',x,Y,s*(.55+.9*e),s*(.55+.9*e)*.42,f.c,-1.0*o);L.spr('ring2',x,Y,s*(.3+1.6*e),s*(.3+1.6*e)*.42,C1,-.55*o*o);L.spr('star',x,Y,s*(1.25-.4*u),s*(1.25-.4*u),C1,-1*o,f.g?u*.7:0);L.spr('glow',x,Y,s*1.6,s*1.0,f.c,-.95*o*o);L.spr('pillar',x,Y-L.ws*(f.g?1.6:.95),L.ws*.86*(1-.4*u),L.ws*(f.g?3.3:2.0),f.c,-.62*o*k);}
  if(this.fx.length)keep(this.fx,fxLive);
  for(const p of this.pt){p.l-=dt;p.vy+=(p.g||0)*dt;if(p.k==='feather'){p.vx+=Math.sin(now*2+p.r*3)*30*dt;}p.x+=p.vx*dt;p.y+=p.vy*dt;p.r+=p.vr*dt;const o=clamp(p.l*3,0,1);L.spr(p.k,p.x,p.y,p.k==='feather'?p.s*1.6:p.s,p.k==='feather'?p.s*.6:p.k==='chev'?p.s*.62:p.s,p.c,p.a*o,p.r);}if(this.pt.length)keep(this.pt,ptLive);
  STAGE.front(L,this,now,dt);
  /* words */
  const jt=now-this.jt;if(this.last&&jt<.55){const o=clamp((.55-jt)*5,0,1),k=Math.min(.80,px*.66)*(1+.30*Math.max(0,1-jt*9)),Q=L.uv['_'+this.last.j],y=L.yh+(L.yhit-L.yh)*(L.pt?.715:.66);L.spr(this.last.j,L.cx,y,Q[0]*k,Q[1]*k,C1,o*.92);if(this.last.e){const w=this.last.e<0?'w_e':'w_l',q=L.uv['_'+w];L.spr(w,L.cx,y+36*k,q[0]*k*.9,q[1]*k*.9,C1,o*.9);}}
  drawSay(this.msg,L.yh+(L.yhit-L.yh)*.24,now);drawSay(this.big,H*.42,now);
  if(this.count){const u=this.count.u,Q=L.uv['_'+this.count.w],k=Math.min(1,px)*(1.25-.25*Math.min(1,u*4));L.spr(this.count.w,L.cx,H*.42,Q[0]*k,Q[1]*k,C1,clamp((1-u)*3,0,1));}
  STAGE.top(L);
  const D=DRAW,F=FIG;for(let c=0;c<3;c++){TH[c]=gv>.5?GTH[c]:th[c]*.55+.45;}
  F.rc=STAGE.place(L);F.lit=lit;F.al=this.roadIn===undefined?1:this.roadIn;F.wind=calm?.3:.55+.6*this.en+.45*lit+.6*gv;F.breath=calm?0:Math.sin(now*1.7)*.5+.5+pu*.5*lit;F.tone[0]=.84;F.tone[1]=.85;F.tone[2]=.93;
  D.va=S.st.va;D.vb=S.st.vb;D.th=gv>.5?GTH:th;D.t=now%1000;D.en=this.en;D.pulse=pu;D.grace=gv;D.mixv=this.mixv;D.dim=SET.dim/10*.85;D.sweep=calm?0:this.sweep;D.road=.93*(this.roadIn===undefined?1:this.roadIn);D.press=this.press;D.fig=F;D.skin=SV.road_skin||0;
  if(STAGE.glass){const G_=WIN_;G_.rc=STAGE.winRect(L);G_.built=STAGE.shown;G_.shat=STAGE.shat;G_.form=STAGE.form;D.win=G_;}else D.win=null;
  L.draw(D);}
};
