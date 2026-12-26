/* ---- put one pet together ---- */
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],add=(a,b,k)=>[a[0]+b[0]*k,a[1]+b[1]*k,a[2]+b[2]*k];
const linc=h=>{const c=typeof h==='string'?col(h):h;return new Float32Array(c.map(v=>v<=.04045?v/12.92:pow((v+.055)/1.055,2.4)));};
const mixc=(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t];
function placeEyes(o){const h=o.head,R=o.HR;o.eyes=null;const HS=(o.headFn||headShapes)(o),D=HS.pack(),L=lst(HS);
  o.eyes=[1,-1].map(s=>{const e=h.eye,r=e.r*R,p=out(D,L,o.HP(s*e.x,e.y,.05),[s*(e.dx===undefined?.10:e.dx),e.dy||0,1]),n=grad(D,L,p,.02);let f=nrm([mix(n[0],s*e.out,.75),mix(n[1],e.tip||0,.75),mix(n[2],1,.75)]);
    const c=add(p,f,-r*(e.deep===undefined?.52:e.deep)),x=nrm(cross([0,1,0],f)),y=cross(f,x);return {c,r,f,s,E:new Float32Array([...x,...y,...f])};});
  /* nose: at the tip of the bridge */
  const q=out(D,L,o.HP(0,h.my+h.mh*.30,h.mz),[0,h.nup===undefined?.10:h.nup,1]);o.nose=q;o.noseN=grad(D,L,q,.02);o.HD=[D,L];}
/* a point on the skin of the head */
const onHead=(o,x,y,z,d)=>out(o.HD[0],o.HD[1],o.HP(x,y,z),d);

function noseMesh(P,o,c1){const R=o.HR,n=o.head.nose,w=n.w*R,q=o.nose,S=new Sculpt(),z=q[2]-w*.30,y=q[1]+w*(n.y||.10);const c=typeof c1==='string'?col(c1):c1;
  if(n.cat){/* small soft triangle */S.e([0,y+w*.18,z+w*.10],[w*.86,w*.42,w*.50],{k:w*.4});S.e([0,y-w*.22,z+w*.12],[w*.36,w*.46,w*.42],{k:w*.5});for(const s of SI)S.e([s*w*.46,y-w*.06,z+w*.42],[w*.20,w*.13,w*.24],{op:1,k:w*.14,rot:[0,s*.5,s*.5]});}
  else{S.e([0,y+w*.12,z],[w*.92,w*.62,w*.62],{k:w*.4});for(const s of SI)S.e([s*w*.44,y-w*.06,z+w*.06],[w*.50,w*.46,w*.56],{k:w*.35});S.e([0,y-w*.42,z-w*.02],[w*.30,w*.34,w*.46],{k:w*.3});
    for(const s of SI)S.e([s*w*.50,y-w*.10,z+w*.60],[w*.20,w*.24,w*.30],{op:1,k:w*.16,rot:[0,s*.35,s*.45]});S.c([0,y+w*.05,z+w*.80],[0,y-w*.9,z+w*.60],w*.035,w*.05,{op:1,k:w*.10});}
  const dk=[c[0]*.25,c[1]*.22,c[2]*.22];P.sculpt(S,w*.135,B.head,(x,Y,Z,nx,ny,nz,ao)=>[mixc(dk,c,sm(.2,.85,ao)),[n.gloss||.72,0,n.cat?.35:.05]]);}
function tongueMesh(P,o){const h=o.head,J=o.J,R=o.HR,w=h.jw*.62*R*(h.tw||1),a=J[B.g1],b=J[B.g2],c=J[B.g3],S=new Sculpt(),e=add(c,nrm(add(c,b,-1)),h.ml*R*.12);
  S.c(a,b,w*.92,w,{fz:.42,up:[0,1,0],k:.02});S.c(b,e,w,w*.80,{fz:.36,up:[0,1,0],k:.02});const up=nrm(cross(add(c,a,-1),[-1,0,0]));const U=(p,k)=>add(p,up,w*k);S.c(U(a,.46),U(e,.40),w*.12,w*.10,{op:1,k:w*.22});
  P.sculpt(S,w*.20,(x,y,z)=>{const t=((z-a[2])*(e[2]-a[2])+(y-a[1])*(e[1]-a[1]))/((e[2]-a[2])**2+(e[1]-a[1])**2);return t<.5?[B.g1,B.g2,sm(.12,.5,t)]:[B.g2,B.g3,sm(.5,.86,t)];},(x,y,z,nx,ny,nz,ao)=>[mixc([.62,.20,.26],[.95,.48,.52],sm(.3,1,ao)),[.62,0,.6]]);}
function teeth(P,o){const h=o.head,R=o.HR,ty=o.ty,tz=h.mz+h.ml,mw=h.mw,c=[.97,.95,.90],m=[.7,0,.3],k=h.teeth===undefined?1:h.teeth;if(!k)return;const zf=tz-h.mh*.92,w=mw*.50;
  for(const s of SI){P.ball(o.HP(s*w*.92,ty+.035,zf-.10),[R*.036*k,R*.085*k,R*.036*k],c,m,B.head,8);P.ball(o.JQ(s*w*.72,ty-.03,zf-.09-h.jb),[R*.032*k,R*.070*k,R*.032*k],c,m,B.jaw,8);
    for(let i=0;i<3;i++){P.ball(o.HP(s*w*(.14+.25*i),ty+.045,zf-.02-i*i*.012),[R*.032*k,R*.040*k,R*.026*k],c,m,B.head,7);P.ball(o.JQ(s*w*(.11+.20*i),ty-.055,zf-.02-h.jb-i*i*.012),[R*.026*k,R*.036*k,R*.022*k],c,m,B.jaw,7);}
    for(let i=0;i<3;i++){P.ball(o.HP(s*w*(1.02+.05*i),ty+.050,zf-.20-i*.11),[R*.034*k,R*.042*k,R*.055*k],c,m,B.head,7);}}}
function claws(P,o,c){const J=o.J,cl=typeof c==='string'?col(c):c;for(const s of SI){const e=s>0?'l':'r';for(const [b,Q,z0] of[[B['f'+e+3],o.PW,.30],[B['h'+e+4],o.PH,.10]]){const x=J[b][0],pz=J[b][2]+Q*z0;for(let i=0;i<4;i++){const u=i-1.5,fz=pz+Q*(1.27-abs(u)*.19);P.ball([x+u*Q*(.47+.03),Q*.27,fz],[Q*.085,Q*.095,Q*.17],q=>mixc(cl,[1,1,1],.10*max(0,q[1])),[.6,0,.1],b,7,[.45,u*.16,0]);}}}}
/* rods that stand out from the lips */
function whiskers(P,o,c,n,len){const h=o.head,R=o.HR,cl=col(c);for(const s of SI)for(let i=0;i<n;i++){const v=i/(n-1||1)-.5,p=onHead(o,s*h.mw*.42,h.my-h.mh*(.18+v*.7),h.mz+h.ml*.55,[s*1,0,.30]),d=nrm([s*1,.10-v*.34,-.10+.12*v]),L=len*R*(1-abs(v)*.35),pt=[],rs=[];for(let k=0;k<7;k++){const u=k/6;pt.push([p[0]+d[0]*L*u,p[1]+d[1]*L*u-L*.26*u*u,p[2]+d[2]*L*u-L*.20*u*u]);rs.push(R*.0125*(1-u*.82));}P.rod(pt,rs,cl,[.3,0,.4],B.head,4);}}

/* a band round the neck, fitted to the skin of the lean and of the full body */
function collar(P,o,S0,S1,st){const J=o.J,a=J[B.neck],b=J[B.head],u=st.at===undefined?.36:st.at,ax=nrm([0,b[1]-a[1]+(st.ty||0),b[2]-a[2]+(st.tz||0)]),c=[0,mix(a[1],b[1],u),mix(a[2],b[2],u)],w=[0,-ax[2],ax[1]].map(v=>v*1);if(w[2]<0){w[1]*=-1;w[2]*=-1;}
  const n=44,rr=[S0,S1].map(S=>{const D=S.pack(),L=lst(S).filter(i=>{const q=S.l[i/SD];return q.op===0&&(q.tag===TI.neck||q.tag===TI.mane||q.coll);}),r=[];for(let i=0;i<n;i++){const f=i/n*TAU,d=[cos(f),w[1]*sin(f),w[2]*sin(f)];const q=out(D,L,c,d,o.HR*3);r.push(hyp(q[0]-c[0],q[1]-c[1],q[2]-c[2]));}
    for(let k=0;k<3;k++){const t=r.slice();for(let i=0;i<n;i++)r[i]=max(t[i]*.6,(t[(i+n-1)%n]+t[i]*2+t[(i+1)%n])/4);}return r;});
  o.col={c,ax,h:st.h};const bone=st.bone||B.neck,cl=typeof st.c==='string'?col(st.c):st.c,ed=typeof st.edge==='string'?col(st.edge):st.edge||cl,hh=st.h,tk=st.t,gp=st.gap,pr=st.prof||[[0,-1,0],[.75,-1,1],[1,-.72,1],[.86,-.58,0],[.92,0,0],[.86,.58,0],[1,.72,1],[.75,1,1],[0,1,0]],m=pr.length,b0=P.n;
  const pt=(r,i,p)=>{const f=i/n*TAU,k=r[i%n]+gp+p[0]*tk,h=p[1]*hh*.5,x=[cos(f),w[1]*sin(f),w[2]*sin(f)];return [c[0]+x[0]*k+ax[0]*h,c[1]+x[1]*k+ax[1]*h,c[2]+x[2]*k+ax[2]*h];};
  const nr=(r,i,j)=>{const A=pt(r,(i+1)%n,pr[j]),Z=pt(r,(i+n-1)%n,pr[j]),U=pt(r,i,pr[min(m-1,j+1)]),D=pt(r,i,pr[max(0,j-1)]);return nrm(cross(add(U,D,-1),add(A,Z,-1)));};
  for(let j=0;j<m;j++)for(let i=0;i<n;i++){const p=pt(rr[0],i,pr[j]),q=pt(rr[1],i,pr[j]);let N=nr(rr[0],i,j),Q=nr(rr[1],i,j);const d=[cos(i/n*TAU),w[1]*sin(i/n*TAU),w[2]*sin(i/n*TAU)],s=(N[0]*d[0]+N[1]*d[1]+N[2]*d[2])*(pr[j][0]>.3?1:0)<0?-1:1;N=N.map(v=>v*s);Q=Q.map(v=>v*s);P.vert([...p,...N],[...q,...Q],pr[j][2]?ed:cl,st.m,bone,j===0||j===m-1?.35:1);}
  for(let j=0;j<m-1;j++)for(let i=0;i<n;i++){const A=b0+j*n+i,C=b0+j*n+(i+1)%n;P.i.push(A,A+n,C,C,A+n,C+n);}
  /* the front: a tag or a medal */const k=round(n*.25),f0=pt(rr[0],k,[1,-1]),f1=pt(rr[1],k,[1,-1]),dn=ax.map(v=>-v);o.colF={p:f0,p1:f1,dn,out:[0,w[1],w[2]],mid:pt(rr[0],k,[1,0]),mid1:pt(rr[1],k,[1,0]),bone};return o.colF;}
/* a small flat shape on the collar: star, bone, heart, round */
function badge(P,o,F,s){const r=s.r,z=nrm(F.out),y=nrm(F.dn.map(v=>-v)),x=[1,0,0],S=new Sculpt(),base=s.mid?F.mid:F.p,b1=s.mid?F.mid1:F.p1,ctr=add(add(base,y,s.mid?0:-r*(s.drop||1.02)),z,s.mid?r*.05:-r*.02),L=(u,v,w)=>[ctr[0]+x[0]*u*r+y[0]*v*r+z[0]*w*r,ctr[1]+x[1]*u*r+y[1]*v*r+z[1]*w*r,ctr[2]+x[2]*u*r+y[2]*v*r+z[2]*w*r];const th=s.th||.20,zc=s.c.map?s.c:col(s.c);
  const disc=(R,w0,w1,k,q)=>S.c(L(0,0,w0),L(0,0,w1),R*r,R*r,{k:k||.002,fx:1,fz:1,...q});
  /* a flat round: ball squashed along the outward way */const fl=(u,v,w,R,h,q)=>{const e=S.e(L(u,v,w),[R*r,R*r,h*r],{k:r*.05,...q});e.M=[x[0]/1,x[1],x[2],y[0],y[1],y[2],z[0],z[1],z[2]];return e;};
  if(s.k==='bone'){for(const a of SI)for(const b of SI)fl(a*.62,b*.26,0,.36,th);const e=S.e(L(0,0,0),[.70*r,.25*r,th*r],{k:r*.06});e.M=[1,0,0,...y,...z];}
  else if(s.k==='star'){fl(0,0,-.06,1,th);for(let i=0;i<5;i++){const a=i/5*TAU+PI/2;const e=S.c(L(0,0,th*.7),L(cos(a)*.62,sin(a)*.62,th*.62),r*.20,r*.045,{k:r*.03});}}
  else if(s.k==='heart'){for(const a of SI)fl(a*.40,.26,0,.52,th);fl(0,-.12,0,.55,th);const e=fl(0,-.62,0,.28,th*.8,{k:r*.55});}
  else{fl(0,0,0,1,th);fl(0,0,th*.95,.70,th*.35,{op:1,k:r*.08});if(s.k==='paw'){fl(0,-.14,th*.70,.30,th*.5);for(const a of[-.42,-.15,.15,.42])fl(a,.28-abs(a)*.35,th*.70,.13,th*.45);}}
  const d=add(b1,base,-1),b0=P.n;P.sculpt(S,r*(s.q||.13),F.bone,()=>[zc,s.m]);for(let i=b0;i<P.n;i++){const v=P.v[i];v[1]=[v[0][0]+d[0],v[0][1]+d[1],v[0][2]+d[2],v[0][3],v[0][4],v[0][5]];}
  if(!s.mid)P.rod([0,1,2,3,4,5,6,7,8].map(i=>{const a=i/8*TAU;return add(add(add(ctr,y,r*(th+.92)),y,cos(a)*r*.20),z,sin(a)*r*.20);}),new Array(9).fill(r*.055),[.80,.78,.74],[.8,.8,0],F.bone,5);}

/* everything one pet needs for drawing. q: 1 for the live view, smaller numbers are coarser (pictures for the run) */
const NOPAT=null;
function makeForm(id,st,q){const L=LINES[id],o=L.shape(st);o.id=id;o.st=st;o.fq=o.fq||(1/.165);o.J=joints(o);if(!o.noHead)placeEyes(o);const build=L.build||quad,S0=build(o,o.m0),S1=build(o,o.m1);
  const P=new Parts(),look=Object.assign({lip:'#2b1a1c',mouth:'#7a2430',eyeRim:'#1d1416',ir:'#6b3f1f',ir2:'#c98a45'},L.look(st,o));L.parts(P,o,look,S0,S1,st);
  const M=mesher(S0,S1,(o.res||.0200)/(q||1)),body=dress(M,o.J,L.paint(st,o,look,M),{it:q&&q<.8?3:5,sx:o.bird?0:o.sx,el:o.EL,tr:o.TR});const parts=P.done();
  for(const k of['lip','mouth','eyeRim','ir','ir2'])look[k+'L']=linc(look[k]);look.eyeRim3=new Float32Array(col(look.eyeRim));look.eye=o.head?o.head.eye:null;if(look.pat)look.pat=new Float32Array(look.pat);
  const er=o.eyes||[],h=o.head,ph=[0,0,0,0,0,0,0,0];if(o.nose&&h){const w=h.nose.w*o.HR,a=add(o.nose,[0,1,0],-w*.35),b=o.HP(0,o.ty+.02,h.mz+h.ml-h.mh*.35);ph.splice(0,8,a[0],a[1],a[2],o.HR*(h.phw||.016),b[0],b[1],b[2],h.ph===undefined?1:h.ph);}
  const F={id,st,o,J:o.J,body,parts,look,rest:o.rest||{},phil:new Float32Array(ph),eyeR:er.map(e=>new Float32Array([...e.c,e.r*1.0])),eyes:er.map((e,i)=>({c:new Float32Array(e.c),r:e.r,E:e.E,f:e.f,s:e.s,lid:new Float32Array(typeof look.lid==='string'?col(look.lid):look.lid||[.6,.45,.3])}))};
  while(F.eyeR.length<2)F.eyeR.push(new Float32Array([0,-9,0,1]));
  /* how big it stands */let hi=0,wd=0,lo=9,zf=0,zb=0;for(let i=0,f=new Float32Array(body.V);i<body.nv;i++){hi=max(hi,f[i*15+1]);wd=max(wd,abs(f[i*15]));zf=max(zf,f[i*15+2]);zb=min(zb,f[i*15+2]);}F.hi=hi;F.wd=wd;F.zf=zf;F.zb=zb;F.back=o.TY+o.TR+(o.chUp||0)*.5;F.tris=body.I.length/3;return F;}
