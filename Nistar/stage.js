/* The living stage: performers cut from the cover pictures, weather, shafts of light, and Glass Prayer's window.
   Everything here is set up once per song; the frame calls reuse the same objects. */
'use strict';
const STAGE=(()=>{
/* measured on each cut-out: eyes, the thing in hand, and where hair and cape are (fractions of the picture) */
const META={"zone":{"eye":[0.394,0.113],"tool":[0.184,0.874],"hair":[0.468,0.062,0.126,0.09],"cape":[0.73,0.513,0.252,0.383],"ar":0.933},"glass":{"eye":[0.227,0.227],"tool":[0.295,0.874],"hair":[0.377,0.212,0.301,0.248],"cape":[0.678,0.729,0.328,0.29],"ar":0.658},"sky":{"eye":[0.286,0.209],"tool":[0.189,0.942],"hair":[0.395,0.114,0.206,0.134],"cape":[0.677,0.64,0.282,0.313],"ar":0.888},"night":{"eye":[0.729,0.256],"tool":[0.119,0.97],"hair":[0.632,0.037,0.111,0.117],"cape":[0.674,0.62,0.36,0.437],"ar":0.842},"cross":{"eye":[0.368,0.049],"tool":[0.021,0.165],"hair":[0.362,0.049,0.116,0.107],"cape":[0.67,0.603,0.386,0.393],"ar":1.16},"burst":{"eye":[0.467,0.168],"tool":[0.238,0.93],"hair":[0.493,0.106,0.163,0.135],"cape":[0.635,0.659,0.306,0.339],"ar":0.985},"lamp":{"eye":[0.244,0.22],"tool":[0.577,0.537],"hair":[0.284,0.134,0.203,0.15],"cape":[0.634,0.675,0.294,0.346],"ar":0.777},"dnb":{"eye":[0.252,0.137],"tool":[0.643,0.957],"hair":[0.643,0.248,0.338,0.258],"cape":[0.791,0.576,0.233,0.258],"ar":0.658}};
/* weather per song: kind, colour, how many */
const W={zone:['mote',[1,.93,.72],34],glass:['glint',[.72,.86,1],30],sky:['petal',[1,1,1],30],night:['petal',[1,.66,.86],44],cross:['rain',[.75,.95,1],60],burst:['ember',[1,.62,.22],46],lamp:['ember',[1,.34,.32],40],dnb:['snow',[.86,.82,1],50]};
const DOVES={zone:1,sky:1,glass:0,cross:0};
const N=64,P=new Float32Array(N*6),CW=[1,1,1],GOLD=[1,.86,.52],HALO=[1,.9,.66];
const rnd=()=>Math.random();
const S={k:'zone',w:W.zone,im:{},ready:{},fig:null,lit:0,flash:0,flashAt:-9,drop:-1,built:0,shown:0,shat:0,form:0,need:1,good:0,glass:false,who:'zone',
 meta:META,
 load(k){return this.im[k]||(this.im[k]=new Promise((a,r)=>{const i=new Image();i.onload=()=>a(i);i.onerror=()=>{delete this.im[k];r();};i.src='art/p_'+k+'.webp';}));},
 /* choose performer and set up the song */
 async use(song,who){this.k=song.st.k;this.who=who||this.k;const im=await this.load(this.who);GLR.figure(im,META[this.who]);this.fig=this.who;this.glass=song.id==='glass_prayer';if(this.glass&&!this.paned){GLR.window(makeWindow());this.paned=true;}},
 reset(G){this.w=W[this.k]||W.zone;this.lit=0;this.flash=0;this.flashAt=-9;this.built=this.shown=this.shat=this.form=0;this.good=0;this.cheer=0;
  /* the drop: the first beat where the loud stretch begins */
  const i=G.lift?G.lift.indexOf(1):-1;this.drop=i>=0?G.S.beats[i]:G.S.dur*.45;this.need=Math.max(8,G.N.filter(n=>n.t<this.drop).length*.85);this.dropped=false;
  for(let i=0;i<N;i++){P[i*6]=rnd();P[i*6+1]=rnd();P[i*6+2]=rnd();P[i*6+3]=rnd();P[i*6+4]=rnd()<.5?0:1;P[i*6+5]=rnd()*6.28;}},
 /* a soft flash, never more than one a second, none with calm effects */
 boomFlash(v){const t=performance.now()/1000;if(SET.calm||t-this.flashAt<1)return;this.flashAt=t;this.flash=v;},
 note(){this.good++;},
 step(T,dt,G){this.lit+=((G.mixT?1:0)-this.lit)*Math.min(1,dt*2.2);this.flash=Math.max(0,this.flash-dt*1.6);this.cheer=Math.max(0,(this.cheer||0)-dt*.7);
  if(!this.glass)return;
  if(!this.dropped&&T>=this.drop){this.dropped=true;this.boomFlash(.5);AU.sfx('whoosh',.6);}
  const b=Math.min(1,this.good/this.need);this.shown+=(b-this.shown)*Math.min(1,dt*6);
  if(this.dropped){const u=T-this.drop;this.shat=Math.min(1,Math.max(0,u/1.1));this.form=Math.min(1,Math.max(0,(u-1.1)/2.4));this.shown=Math.max(this.shown,Math.min(1,u*3));}},
 /* where the performer stands */
 place(L){const m=META[this.fig],ar=m.ar;let h,w,cx,top;
  if(L.pt){h=L.H*(this.glass?.29:.375);w=h*ar;const mw=L.W*(this.glass?.70:.90);if(w>mw){w=mw;h=w/ar;}cx=L.W*(this.glass?.79:.56);top=L.H*(this.glass?.185:.085);}
  else{h=L.H*.84;w=h*ar;const mw=L.W*.34;if(w>mw){w=mw;h=w/ar;}cx=L.W*.815;top=L.H*.13+(L.H*.84-h)*.5;}
  R4[0]=cx-w/2;R4[1]=top;R4[2]=w;R4[3]=h;return R4;},
 /* everything behind the road */
 back(L,G,T,dt,now){const m=META[this.fig],r=this.place(L),gv=G.gv||0,calm=SET.calm,lit=this.lit,th=G.S.st.c,en=G.en||0,pu=calm?0:G.pulse,W_=L.W,H=L.H,cx=r[0]+r[2]*.52,sy=r[1]+r[3]*.36;
  /* shafts of light from above, more in the chorus, the sky open in Grace */
  const sh=.07+.10*lit+.22*gv;for(let i=0;i<5;i++){const u=i/4,x=W_*(.08+.84*u)+Math.sin(now*.23+i*1.9)*W_*.05,a=(u-.5)*-.55+Math.sin(now*.17+i)*.05;L.spr('pillar',x,H*.20,Math.min(W_,H)*(.12+.05*(i%2)+.05*gv),H*.74,gv>.3?GOLD:th,-(sh*(.55+.45*Math.sin(now*.6+i*2.3))+pu*.04),a+3.1416);}
  if(gv>.02){L.spr('glow',L.cx,-H*.02,W_*1.3,H*.55,GOLD,-.36*gv);L.spr('ring2',cx,r[1]+r[3]*m.eye[1],r[2]*.62,r[2]*.62,HALO,-.75*gv);L.spr('ring',cx,r[1]+r[3]*m.eye[1],r[2]*.86,r[2]*.86,HALO,-.35*gv,now*.25);
   const sp=Math.max(r[2],r[3])*.82,fl=Math.sin(now*3.1)*.05+pu*.09;for(let s=-1;s<2;s+=2)for(let j=0;j<3;j++)for(let i=0;i<7;i++){const u=i/6,a=-.30-j*.17-u*(1.0-j*.12)-fl*(1-u*.4),len=sp*(.52+.48*Math.sin(.5+u*2.2))*(1-j*.23)*gv,x=cx+s*Math.cos(a)*(len*.52+sp*.08),y=sy+Math.sin(a)*(len*.52+sp*.08);L.spr('feather',x,y,s*len,len*.30*(1-j*.1),GOLD,-(.25-j*.055)*gv*(this.glass&&this.form>0?.4:1),s>0?a:-a);}
   /* a choir of little lights */
   for(let i=0;i<14;i++){const u=i/13,x=W_*(.06+.88*u),y=L.yh+Math.sin(u*3.1416)*-H*.07+Math.sin(now*2+i)*4;L.spr('glow',x,y,34,34,HALO,-.55*gv*(.6+.4*Math.sin(now*3.3+i*1.7)));}}
  /* light behind the figure so it reads against its scene */
  L.spr('glow',cx,sy,r[2]*1.5,r[3]*1.15,th,-(.16+.20*lit+.12*gv+pu*.08));
  if(DOVES[this.k]||gv>.5)for(let i=0;i<3;i++){const u=((now*(.035+i*.011)+i*.37)%1),x=W_*(1.15-u*1.3),y=H*(.10+i*.06)+Math.sin(now*1.3+i*2)*H*.015,sz=(20+i*5)*(1+lit*.2),fl=.45+.55*Math.abs(Math.sin(now*(6+i)+i));L.spr('dove',x,y,sz*1.6,sz*fl,CW,.75);}
  this.weather(L,now,dt,0,lit,gv,pu);
  /* mist at the far end of the road: the middle distance */
  for(let i=0;i<3;i++){const x=((now*(7+i*4)+i*190)%(W_*1.8))-W_*.4;L.spr('soft',x,L.yh+H*(.045+i*.028),W_*.9,H*.085,th,.10+.03*i);}},
 /* sparks of life on the figure, drawn over it */
 glow(L,G,now){const m=META[this.fig],r=this.place(L),gv=G.gv||0,c=Math.min(1,this.cheer+gv*.6),lean=GLR.lean;
  if(c>.02){at(m.eye,r,lean);const k=r[2]*.07;if(this.fig!=='night'&&this.fig!=='cross'){L.spr('soft',AT[0],AT[1],k*1.5,k*.6,GOLD,-.45*c);L.spr('star',AT[0],AT[1],k*.9,k*.9,CW,-.45*c);}else L.spr('glow',AT[0],AT[1],k*3,k*3,HALO,-.5*c);
   at(m.tool,r,lean);const t=r[2]*(.20+.30*c);L.spr('star',AT[0],AT[1],t,t,CW,-.95*c,now*.9);L.spr('glow',AT[0],AT[1],t*1.3,t*1.3,GOLD,-.6*c);}},
 /* weather drifts in two depths: 0 behind the figure, 1 in front */
 weather(L,now,dt,layer,lit,gv,pu){const w=this.w,kind=w[0],col=gv>.5?GOLD:w[1],n=Math.min(N,Math.round(w[2]*(.55+.45*lit+.3*gv)*(SET.calm?.4:1))),W_=L.W,H=L.H;
  for(let i=0;i<n;i++){const o=i*6;if(P[o+4]!==layer)continue;const z=layer?1:.55,a=P[o+2],b=P[o+3];let x=P[o],y=P[o+1],r=P[o+5];
   if(kind==='rain'){y+=dt*(1.0+a*.5);x-=dt*.16;}else if(kind==='ember'){y-=dt*(.05+a*.09)*(1+lit);x+=Math.sin(now*1.3+r)*dt*.03;}else if(kind==='petal'){y+=dt*(.05+a*.06)*(1+lit*.6);x-=dt*(.03+b*.05);x+=Math.sin(now*1.7+r)*dt*.04;r+=dt*(1+b*2);}else if(kind==='snow'){y+=dt*(.035+a*.05)*(1+lit);x+=Math.sin(now*.9+r)*dt*.025;}else{y-=dt*(.012+a*.02);x+=Math.sin(now*.6+r)*dt*.015;}
   y=(y+1)%1;x=(x+1)%1;P[o]=x;P[o+1]=y;P[o+5]=r;const X=x*W_,Y=y*H,edge=layer&&!L.pt?1:layer?.6:1;
   if(kind==='rain')L.spr('needle',X,Y,3*z,(22+a*22)*z,col,-.32*edge,.16);else if(kind==='petal')L.spr('petal',X,Y,(9+a*8)*z,(7+a*5)*z*(.35+.65*Math.abs(Math.sin(r*.7))),col,(layer?.6:.8)*edge,r);else if(kind==='glint'){const s=(6+a*12)*z,f=Math.max(0,Math.sin(now*(1+b*2)+r));L.spr('star',X,Y,s,s,col,-(.15+.7*f*f)*edge);}else{const s=(kind==='snow'?3+a*5:5+a*8)*z*(1+pu*.2);L.spr('spark',X,Y,s,s,col,-(.45+.45*Math.sin(now*2+r))*edge);}}},
 /* in front of the road */
 /* what drifts in front stays beside the road, never over the lanes */
 front(L,G,now,dt){const f=L.spr;L.spr=(n,x,y,w,h,c,a,r)=>{if(!L.road(x-w*.4,y)&&!L.road(x+w*.4,y))f(n,x,y,w,h,c,a,r);};this.weather(L,now,dt,1,this.lit,G.gv||0,G.pulse);L.spr=f;},
 /* the finishing flash sits over everything */
 top(L){if(this.flash>0)L.spr('px',L.cx,L.H/2,L.W,L.H,CW,-Math.min(.10,this.flash));},
 /* glass window: where it hangs */
 winRect(L){if(L.pt){const h=L.H*.40,w=h/1.36;R5[0]=L.cx-w*.56-this.form*L.W*.15;R5[1]=L.H*.072;R5[2]=w;R5[3]=h;}else{const h=L.H*.80,w=h/1.36;R5[0]=L.W*.185-w/2;R5[1]=L.H*.17;R5[2]=w;R5[3]=h;}return R5;}};
const R4=new Float32Array(4),R5=new Float32Array(4),AT=[0,0],at=(p,r,lean)=>{AT[0]=r[0]+r[2]*p[0]+lean*r[2]*(1-p[1]);AT[1]=r[1]+r[3]*p[1];};

/* ---- Glass Prayer: a cathedral window of panes, each with a second home in the shape of a dove ---- */
function makeWindow(){const panes=[],C={b1:[.10,.22,.72],b2:[.16,.44,.92],c:[.22,.78,.95],v:[.46,.24,.82],g:[1,.76,.28],r:[.92,.28,.52],w:[.85,.93,1]};
 const add=(pts,col,ord)=>{let cx=0,cy=0;for(const p of pts){cx+=p[0];cy+=p[1];}cx/=pts.length;cy/=pts.length;panes.push({pts,cx,cy,col:C[col],ord});};
 /* x -.5..+.5 (in widths), y 0..1.36 (in widths) */
 const rc=[0,.46],ring=(r0,r1,n,off,cols,ord)=>{for(let i=0;i<n;i++){const a=(i+off)/n*6.2832,b=(i+1+off)/n*6.2832,m=(a+b)/2,p=(r,t)=>[rc[0]+Math.sin(t)*r,rc[1]-Math.cos(t)*r];add([p(r0,a),p(r1,a),p(r1*1.02,m),p(r1,b),p(r0,b)],cols[i%cols.length],ord+Math.abs(Math.cos(m))*.02);}};
 add([0,1,2,3,4,5,6,7].map(i=>[rc[0]+Math.sin(i*.785)*.07,rc[1]-Math.cos(i*.785)*.07]),'w',.99);ring(.078,.17,8,.5,['g','r'],.90);ring(.178,.275,12,0,['c','b2','v','b2'],.80);ring(.283,.33,24,0,['g','b1','b1'],.72);
 /* the pointed arch above the rose */
 const arch=x=>{const R=1,cx=x<0?.5:-.5;return .87-Math.sqrt(Math.max(0,R*R-(x-cx)*(x-cx)));};
 for(let s=-1;s<2;s+=2){const xs=[0,.09,.18,.27,.36,.455];for(let i=0;i<5;i++){const x0=s*xs[i],x1=s*xs[i+1],top0=arch(x0)+.02,top1=arch(x1)+.02,under=x=>Math.abs(x)<.34?rc[1]-Math.sqrt(.34*.34-x*x)-.008:rc[1]+.06,u0=under(x0),u1=under(x1);if(u0-top0<.03&&u1-top1<.03)continue;const mx=(top0+Math.max(u0,top0))/2,my=(top1+Math.max(u1,top1))/2;add([[x0,top0],[x1,top1],[x1,my],[x0,mx]],i%2?'v':'b2',.62+i*.012);add([[x0,mx+.008],[x1,my+.008],[x1,Math.max(u1,my+.02)],[x0,Math.max(u0,mx+.02)]],i%2?'b1':'c',.56+i*.012);}}
 /* three tall lancets below */
 for(let k=0;k<3;k++){const x0=-.455+k*.31,x1=x0+.29,m=(x0+x1)/2,y0=.83,y1=1.34,rows=5,H=(y1-y0-.09)/rows;add([[x0,y0+.085],[m-.004,y0],[m-.004,y0+.085]],k===1?'g':'c',.50);add([[m+.004,y0],[x1,y0+.085],[m+.004,y0+.085]],k===1?'g':'c',.50);
  for(let j=0;j<rows;j++){const a=y0+.094+j*H,b=a+H-.01,o=(rows-1-j)*.095+k*.006,mid=k===1?['b2','v','r','v','b2'][j]:['c','b2','v','b2','b1'][j];
   add([[x0+.008,a],[m-.005,a],[m-.005,b],[x0+.008,b]],(j+k)%2?mid:'b2',o);add([[m+.005,a],[x1-.008,a],[x1-.008,b],[m+.005,b]],(j+k)%2?'b2':mid,o+.004);}}
 panes.sort((a,b)=>a.ord-b.ord);panes.forEach((p,i)=>p.ord=i/panes.length);
 /* the dove: points spread evenly inside its outline, matched to panes from bottom to top */
 const dove=[[-.47,.66],[-.36,.55],[-.27,.52],[-.20,.55],[-.11,.56],[-.14,.40],[-.20,.26],[-.30,.10],[-.16,.16],[-.02,.22],[.08,.34],[.12,.50],[.20,.40],[.30,.24],[.47,.14],[.44,.30],[.48,.32],[.40,.44],[.43,.47],[.33,.57],[.35,.61],[.20,.70],[.30,.82],[.46,.92],[.36,.93],[.40,1.02],[.24,.96],[.20,1.04],[.08,.92],[-.04,.88],[-.20,.80],[-.30,.68]];
 const inside=(x,y)=>{let c=false;for(let i=0,j=dove.length-1;i<dove.length;j=i++){const a=dove[i],b=dove[j];if((a[1]>y)!==(b[1]>y)&&x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0])c=!c;}return c;};
 let step=.09,pts=[];while(step>.02){pts=[];let row=0;for(let y=.1;y<1.06;y+=step*.86,row++)for(let x=-.48+(row%2)*step/2;x<.5;x+=step)if(inside(x,y))pts.push([x,y]);if(pts.length>=panes.length)break;step*=.97;}
 pts.length=panes.length;const order=panes.slice().sort((a,b)=>a.cy-b.cy||a.cx-b.cx);pts.sort((a,b)=>a[1]-b[1]||a[0]-b[0]);
 order.forEach((p,i)=>{const t=pts[i]||[0,.6];p.tx=t[0];p.ty=t[1]*.9+.02;let r=0;for(const q of p.pts)r+=Math.hypot(q[0]-p.cx,q[1]-p.cy);p.ts=Math.min(1.5,step*.62/(r/p.pts.length));const eye=Math.hypot(t[0]+.35,t[1]-.6)<step*.6,wing=(t[1]<.52),h=Math.hypot(t[0],t[1]-.62);p.dcol=eye?C.g:wing?(t[1]<.3?C.c:C.w):h<.17?C.w:[.72,.86,1];});
 /* triangles: pos, centre, window colour, dove colour, order, random, target, scale */
 const v=[];let seed=7;const rr=()=>(seed=(seed*16807)%2147483647)/2147483647;
 const push=(x,y,p,c,d,o,r,tx,ty,ts,e,fx,fy)=>v.push(x,y,p[0],p[1],c[0],c[1],c[2],d[0],d[1],d[2],o,r,tx,ty,ts,e,fx||0,fy||0);
 /* dark stone and lead behind */
 const sil=[];for(let i=0;i<=20;i++){const x=-.5+i/20;sil.push([x,arch(x)]);}sil.push([.5,1.37],[-.5,1.37]);const sc=[0,.75],lead=[.02,.03,.09];
 for(let i=0;i<sil.length;i++){const a=sil[i],b=sil[(i+1)%sil.length];for(const q of [sc,a,b])push(q[0],q[1],sc,lead,lead,-1,0,sc[0],sc[1],1,1);}
 /* gold tracery: the arch, the rose's rims and the mullions */
 const gold=[.46,.33,.14],bar=(a,b,w,col,o)=>{const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1,nx=-dy/l*w/2,ny=dx/l*w/2,q=[[a[0]+nx,a[1]+ny],[b[0]+nx,b[1]+ny],[b[0]-nx,b[1]-ny],[a[0]-nx,a[1]-ny]];for(const i of [0,1,2,0,2,3]){const v_=q[i];push(v_[0],v_[1],v_,col,col,o,0,v_[0],v_[1],1,0);}};
 for(let i=0;i<sil.length;i++)bar(sil[i],sil[(i+1)%sil.length],.022,gold,-1);
 for(const R_ of [.076,.174,.279,.337])for(let i=0;i<36;i++){const a=i/36*6.2832,b=(i+1)/36*6.2832;bar([rc[0]+Math.sin(a)*R_,rc[1]-Math.cos(a)*R_],[rc[0]+Math.sin(b)*R_,rc[1]-Math.cos(b)*R_],R_>.3?.016:.008,gold,-1);}
 for(const x of [-.465,-.155,.155,.465])bar([x,.83],[x,1.36],.016,gold,-1);
 /* the body of the dove, a soft light that the mosaic settles on (ear clipping) */
 {const d=dove.map(q=>[q[0],q[1]*.9+.02]),ix=d.map((_,i)=>i);let area=0;for(let i=0;i<d.length;i++){const a=d[i],b=d[(i+1)%d.length];area+=a[0]*b[1]-b[0]*a[1];}const s=area>0?1:-1,cr=(a,b,c)=>((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))*s,light=[.56,.70,1];let guard=400;
  while(ix.length>2&&guard--){for(let i=0;i<ix.length;i++){const A=d[ix[(i+ix.length-1)%ix.length]],B_=d[ix[i]],C_=d[ix[(i+1)%ix.length]];if(cr(A,B_,C_)<=0)continue;let ear=true;for(const j of ix){const q=d[j];if(q===A||q===B_||q===C_)continue;if(cr(A,B_,q)>=0&&cr(B_,C_,q)>=0&&cr(C_,A,q)>=0){ear=false;break;}}if(!ear)continue;for(const q of [A,B_,C_])push(q[0],q[1],q,light,light,-2,0,q[0],q[1],1,0);ix.splice(i,1);break;}}}
 for(const p of panes){const r=rr(),n=p.pts.length;for(let i=0;i<n;i++){const a=p.pts[i],b=p.pts[(i+1)%n];const F=step*.66,turn=r*6.28,ang=j=>turn+j/n*6.2832;for(const q of [[p.cx,p.cy,1,0,0],[a[0],a[1],0,Math.cos(ang(i))*F,Math.sin(ang(i))*F],[b[0],b[1],0,Math.cos(ang(i+1))*F,Math.sin(ang(i+1))*F]]){const x=q[2]?q[0]:p.cx+(q[0]-p.cx)*.93,y=q[2]?q[1]:p.cy+(q[1]-p.cy)*.93;push(x,y,[p.cx,p.cy],p.col,p.dcol,p.ord,r,p.tx,p.ty,p.ts,q[2],q[3],q[4]);}}}
 return new Float32Array(v);}
return S;})();
