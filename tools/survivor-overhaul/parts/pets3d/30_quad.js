/* ---- the four-legged body ----
   o: proportions of one breed at one stage (see 40_breeds.js for the list), m: how much muscle. The same call with a bigger m gives the full body. */
const SI=[-1,1];/* right, left */
const JAW0=.44;/* how far the jaw is open in the model */
function joints(o){const J=new Array(NB),{TY,TR,TL}=o,zc=TL*.5,zh=-TL*.5,cu=o.chUp;
  J[B.hip]=[0,TY-cu*.4+TR*.1,zh*.72];J[B.mid]=[0,TY+TR*.1,zc*-.08];J[B.chest]=[0,TY+cu*.6+TR*.12,zc*.52];
  const nb=[0,TY+cu+TR*.42,zc*.92],na=o.NA;J[B.neck]=nb;const hd=[0,nb[1]+cos(na)*o.NL,nb[2]+sin(na)*o.NL];J[B.head]=hd;J[B.neckb]=[0,mix(nb[1],hd[1],.5),mix(nb[2],hd[2],.5)];
  const R=o.HR,C=[0,hd[1]+R*o.hUp,hd[2]+R*o.hFw];o.C=C;J[B.jaw]=[0,C[1]-R*.34,C[2]+R*.06];
  const HP=(x,y,z)=>[C[0]+R*x,C[1]+R*y,C[2]+R*z];o.HP=HP;const jp=J[B.jaw],jc=cos(JAW0),js=sin(JAW0);
  /* a place given for the shut mouth, turned about the hinge: the jaw is modelled wide open */o.JQ=(x,y,z)=>{const P=HP(x,y,z),dy=P[1]-jp[1],dz=P[2]-jp[2];return [P[0],jp[1]+dy*jc-dz*js,jp[2]+dz*jc+dy*js];};
  for(const s of SI){const e=s>0?'l':'r',S=s*o.sx,X=s*o.hx;
    J[B['f'+e+0]]=[S*.72,TY+cu+TR*.42,zc*.62];J[B['f'+e+1]]=[S*.98,TY+cu*.8-TR*.22,zc*1.02];J[B['f'+e+2]]=[S*1.02,o.EL,zc*.80];J[B['f'+e+3]]=[S,o.WR,zc*.92];
    J[B['h'+e+1]]=[X*.86,TY-cu*.4+TR*.05,zh*.80];J[B['h'+e+2]]=[X*1.04,o.KN,zh*.52];J[B['h'+e+3]]=[X,o.HK,zh*1.26];J[B['h'+e+4]]=[X,o.PH*.62,zh*1.06];
    /* ears */const E=o.ear,a=HP(s*E.x,E.y,E.z),d=E.d,l=hyp(d[0],d[1],d[2]),q=[a[0]+s*d[0]/l*E.L*R*.5,a[1]+d[1]/l*E.L*R*.5,a[2]+d[2]/l*E.L*R*.5];J[B['e'+e+1]]=a;J[B['e'+e+2]]=q;}
  /* tail */const t=o.tail,tb=[0,TY-cu*.4+TR*(t.y===undefined?.55:t.y),zh*.72-TR*(t.z===undefined?.86:t.z)];let a=t.a,p=tb;o.TP=[];for(let i=0;i<7;i++){o.TP.push(p);if(i<6)J[B['t'+(i+1)]]=p;p=[0,p[1]+sin(a)*t.L/6,p[2]-cos(a)*t.L/6];a+=t.b/6;}
  const h=o.head,ty=h.my-h.mh*.92;o.ty=ty;J[B.g1]=o.JQ(0,ty-.02,h.mz-.05);J[B.g2]=o.JQ(0,ty+.00,h.mz+h.ml*.38);J[B.g3]=o.JQ(0,ty-.01,h.mz+h.ml*.72);if(o.fixJ)o.fixJ(J,o);return J;}

/* march outwards from inside until the skin is met */
function out(D,L,p,d,far){const l=hyp(d[0],d[1],d[2]);d=[d[0]/l,d[1]/l,d[2]/l];let t=0;for(let i=0;i<60;i++){const q=fld(D,L,0,L.length,p[0]+d[0]*t,p[1]+d[1]*t,p[2]+d[2]*t);if(q>-.0004)break;t+=max(-q*.8,.0015);if(t>(far||2))break;}return [p[0]+d[0]*t,p[1]+d[1]*t,p[2]+d[2]*t];}
function grad(D,L,p,e){const f=(x,y,z)=>fld(D,L,0,L.length,x,y,z),n=[f(p[0]+e,p[1],p[2])-f(p[0]-e,p[1],p[2]),f(p[0],p[1]+e,p[2])-f(p[0],p[1]-e,p[2]),f(p[0],p[1],p[2]+e)-f(p[0],p[1],p[2]-e)],l=hyp(n[0],n[1],n[2])||1;return [n[0]/l,n[1]/l,n[2]/l];}
const lst=S=>S.l.map((_,i)=>i*SD);

/* the head alone: used for the body and to find where eyes, nose and whiskers sit */
function headShapes(o){const S=new Sculpt(),R=o.HR,p=o.HP,H=B.head,h=o.head,k=R*.30,f=o.fH;const e=(c,r,q)=>S.e(p(c[0],c[1],c[2]),r.map(v=>v*R),Object.assign({b:H,k,tag:'skull',fur:f,fl:[0,.25,-1]},q));
  const Z=h.mz,my=h.my,ml=h.ml,mw=h.mw,mh=h.mh,tz=Z+ml;/* tz: tip of the muzzle */
  e([0,h.cy||.04,-.06],[h.w,h.h,h.d||.98]);/* skull */
  if(h.brow)for(const s of SI)e([s*h.browx,h.browy,h.browz],[h.brow,h.brow*.72,h.brow*.8],{k:R*.22,tag:'brow'});
  for(const s of SI)e([s*h.ckx,h.cky,h.ckz],[h.ck,h.ck*.92,h.ck*1.05],{k:R*.28,tag:'cheek',fl:[s*.5,-.25,-1],fur:f*(h.ckf||1),mo:[0,1,0,0]});
  /* muzzle: bridge, then the two soft upper lips */
  S.c(p(0,my+h.br,Z-.25),p(0,my+mh*.30,tz-mh*.62),R*h.b0,R*mh*.72,{b:H,k:R*h.mk,tag:'muzzle',fur:f*.42,fl:[0,.35,-1],fx:h.bfx||1.1});
  for(const s of SI)e([s*mw*.50,my-mh*.18,tz-mh*1.0],[mw*.62,mh*.92,mh*1.18+ml*.14],{k:R*.10,tag:'muzzle',fur:f*.42,fl:[s*.4,-.1,-1],mo:[0,.4,0,0],rot:[0,s*-.12,0]});
  if(h.flew)for(const s of SI)e([s*(mw*.86),my-mh*.55-h.flew*.35,Z+ml*.34],[h.flew*.52,h.flew*.80,h.flew*.95],{k:R*.14,tag:'muzzle',fur:f*.42,fl:[s*.2,-.5,-1],mo:[0,.8,0,0]});
  return S;}
/* lower jaw, modelled wide open; the pose closes it */
function jawShapes(S,o){const R=o.HR,h=o.head,p=o.HP,j=o.J[B.jaw],Z=h.mz,tz=Z+h.ml,mw=h.mw,a=JAW0,c=cos(a),s=sin(a),f=o.fH;
  const q=o.JQ;
  const ty=h.my-h.mh*.92,jw=h.jw;/* ty: height of the lip line in front */
  S.c(q(0,ty-jw*.40,Z*.30),q(0,ty-jw*.36,tz-h.mh*1.05-h.jb),R*jw*1.15,R*jw*.82,{b:B.jaw,k:R*.10,tag:'jaw',fur:f*.5,fl:[0,-.2,-1],fx:mw/jw*.80,up:[0,1,0]});
  if(h.chin)S.e(q(0,ty-jw*.35,tz-h.mh*1.0-h.jb),[R*h.chin*1.1,R*h.chin,R*h.chin],{b:B.jaw,k:R*.10,tag:'jaw',fur:f*.5,fl:[0,-.2,-1]});
  /* hollow of the mouth: under the lips, and a trough in the jaw */
  S.e(p(0,ty+.01,Z+h.ml*.26),[R*mw*(h.cw||.80),R*h.mh*.62,R*(h.ml*.66+.22)],{op:1,k:R*.05,lip:1,rot:[h.smile===undefined?.20:h.smile,0,0]});
  const t=q(0,ty+.05,Z+h.ml*.22-h.jb*.5);S.e(t,[R*mw*.56,R*jw*.56,R*(h.ml*.60+.12)],{op:1,k:R*.05,lip:1,rot:[a,0,0]});}

function quad(o,m){const S=new Sculpt(),J=o.J,{TY,TR,TW,TL,LR}=o,zc=TL*.5,zh=-TL*.5,cu=o.chUp,mus=o.mus||1,M=m*mus,kb=o.kb;
  const back=[0,-.35,-1],F=o.fB;
  /* trunk */
  const T=(c,r,q)=>S.e(c,r,Object.assign({b:'S',k:kb,tag:'torso',fl:back,fur:F},q));
  T([0,TY+cu,zc*.50],[TW,TR*1.06,TL*.40],{mo:[0,0,1,0]});
  T([0,TY+cu*.2-TR*o.tum*.12,zc*-.10],[TW*o.waist,TR*(.86+o.tum*.12),TL*.46],{mo:[0,0,.5,0]});
  T([0,TY-cu*.4,zh*.72],[TW*o.rw,TR*.98,TL*.34],{tag:'rump'});
  T([0,TY+cu-TR*.10,zc*1.02],[TW*.74,TR*.80,TL*.20+TR*.12],{b:B.chest,fl:[0,-1,-.1],fur:o.fC,tag:'belly',mo:[0,0,1,0]});
  /* neck */
  const nb=J[B.neck],n2=J[B.neckb],hd=J[B.head],N0=o.N0*(1+M*.34),N1=o.N1*(1+M*.26),nf=[0,nb[1]-hd[1],nb[2]-hd[2]-.05].map(v=>v*3);
  S.c([0,nb[1]-TR*.12,nb[2]-TR*.12],n2,N0,mix(N0,N1,.5),{b:['neck','neckb'].map(x=>B[x]),k:kb,tag:'neck',fur:o.fN,fl:nf});
  S.c(n2,[0,hd[1],hd[2]],mix(N0,N1,.5),N1,{b:[B.neckb,B.head],k:kb*.8,tag:'neck',fur:o.fN,fl:nf});
  if(o.ruff)for(const s of SI)S.e([s*o.ruff*.42,mix(nb[1],hd[1],.42),mix(nb[2],hd[2],.40)+o.ruff*.12],[o.ruff*.72,o.ruff*.85,o.ruff*.72],{b:B.neck,k:kb,tag:'neck',fur:o.fC,fl:[s*.5,-1,-.4]});
  if(o.bib)S.e([0,mix(nb[1],TY,.35),nb[2]+o.N0*.55],[o.bib*.95,o.bib*1.25,o.bib*.62],{b:B.neck,k:kb,tag:'belly',fur:o.fC,fl:[0,-1,.1]});
  /* legs */
  for(const s of SI){const e=s>0?'l':'r',a0=J[B['f'+e+0]],a=J[B['f'+e+1]],b=J[B['f'+e+2]],c=J[B['f'+e+3]],k=kb*.55,b0=B['f'+e+0],b1=b0+1,b2=b0+2,b3=b0+3,P=o.PW,lm=1+M*.20;
    S.e([a[0]*.98,mix(a0[1],a[1],.62),mix(a0[2],a[2],.6)],[TW*.36+LR*.3,TR*.66,TL*.17],{b:[B.chest,b0,.45,1.5,[0,TY,0],[s*TW,TY,0]],k:kb,tag:'torso',fl:[0,-1,-.4],fur:F});
    S.c(a,b,LR*1.45*(1+M*.26),LR*1.16*lm,{b:[b0,b1,-.25,.35],k,tag:'legf',fur:mix(F,o.fL,.6)});
    S.c(b,c,LR*1.12*(1+M*.22),LR*.78*(1+M*.02),{b:[b1,b2,-.35,.25],k:k*.8,tag:'legf',fur:o.fL});
    /* paw */const px=c[0],pz=c[2]+P*.30;
    S.c([c[0],c[1]+P*.1,c[2]],[px,P*.60,pz],LR*.82,P*.62,{b:[b2,b3,.0,.7],k:P*.4,tag:'pawf',fur:o.fP});
    S.e([px,P*.56,pz],[P*.94,P*.60,P*.98],{b:b3,k:P*.3,tag:'pawf',fur:o.fP,fl:[0,-.3,1]});
    for(let i=0,T=o.hoof?2:4;i<T;i++){const u=o.hoof?i*2-1:i-1.5,w=1-abs(u)*.08;S.e([px+u*P*.46,P*.42*w,pz+P*(.86-abs(u)*.18)],[P*.32,P*.42*w,P*.46],{b:b3,k:P*.16,tag:'pawf',fur:o.fP*.8,fl:[0,-.4,1],rot:[0,u*.16,0]});}
    /* hind leg */
    const f=J[B['h'+e+1]],g=J[B['h'+e+2]],h=J[B['h'+e+3]],t=J[B['h'+e+4]],c1=B['h'+e+1],Q=o.PH;
    S.c([f[0],f[1],f[2]],g,LR*2.05*o.th*(1+M*.10),LR*1.28*o.th*lm,{b:[B.hip,c1,-.35,.40],k:kb,tag:'legh',fur:mix(F,o.fL,.4),fl:[0,-1,-.5]});
    S.c(g,h,LR*1.22*(1+M*.16),LR*.70,{b:[c1,c1+1,-.35,.25],k:k*.8,tag:'legh',fur:o.fL});
    S.c(h,[t[0],Q*.55,t[2]-Q*.1],LR*.76,LR*.80,{b:[c1+1,c1+2,-.35,.25],k:k*.8,tag:'legh',fur:o.fL});
    const qz=t[2]+Q*.10;S.e([t[0],Q*.54,qz],[Q*.90,Q*.58,Q*1.02],{b:[c1+2,c1+3,-.1,.6,h,t],k:Q*.35,tag:'pawh',fur:o.fP,fl:[0,-.3,1]});
    for(let i=0,T=o.hoof?2:4;i<T;i++){const u=o.hoof?i*2-1:i-1.5,w=1-abs(u)*.08;S.e([t[0]+u*Q*.45,Q*.40*w,qz+Q*(.88-abs(u)*.16)],[Q*.31,Q*.40*w,Q*.44],{b:c1+3,k:Q*.16,tag:'pawh',fur:o.fP*.8,fl:[0,-.4,1],rot:[0,u*.14,0]});}
    /* long hair behind the legs */
    if(o.fea){const z=o.fea;S.c([b[0],b[1]+.02,b[2]-LR*.9],[c[0],c[1]+LR*1.2,c[2]-LR*.7],LR*.62*z,LR*.35*z,{b:[b1,b2,-.35,.25],k:k*.8,tag:'legf',fur:o.fC*.75,fl:[0,-.8,-1],fx:.6});
      S.c([f[0]*.96,f[1]-TR*.15,f[2]-LR*1.9],[g[0]*.95,mix(g[1],h[1],.4),mix(f[2],h[2],.72)],LR*1.2*z,LR*.62*z,{b:[B.hip,c1,-.2,.5,f,g],k:kb*.8,tag:'legh',fur:o.fC*.9,fl:[0,-.9,-.8],fx:.8});}
    /* ---- muscles: tight joins, so that the creases show ---- */
    const u=LR/.075,z=o.mk||.020,mu=(c,r,q)=>S.e(c,r,Object.assign({tag:'muscle',k:z,fur:o.fM===undefined?min(F,.022):o.fM,fl:[0,-1,-.25]},q)),g0=M;
    const sh=mix(-.030,.034,min(1,g0))*u+max(0,g0-1)*.046*u;/* how far they stand out */
    if(o.arm!==0){
    /* shoulder: three flat heads that run together into the upper arm, soft grooves between them */
    {const e0=[mix(a[0],b[0],.78)+s*(LR*.72+sh*.30),mix(a[1],b[1],.78),mix(a[2],b[2],.70)];for(let i=0;i<3;i++){const q=i-1,w=i===1?1:.86;S.c([a[0]+s*(LR*(.42-.10*abs(q))+sh*(.55-.12*abs(q))),a[1]+TR*(.40-.06*abs(q)),a[2]-LR*.12+q*(LR*.88+sh*.55)],[e0[0]-s*abs(q)*LR*.10,e0[1]+abs(q)*LR*.35,e0[2]+q*LR*.34],(LR*.80+sh*.72)*w,(LR*.40+sh*.22)*w,{b:[b0,b1,-.15,.80],k:z*.75,tag:'muscle',fx:.80,fz:1,up:[0,0,1],fur:o.fM===undefined?min(F,.022):o.fM,fl:[0,-1,-.25],mo:[.45,0,0,0]});}}/* shoulder cap */
    mu([mix(a[0],b[0],.50)+s*LR*.22,mix(a[1],b[1],.46),mix(a[2],b[2],.5)-LR*.70-sh*.7],[LR*.72+sh*.55,LR*1.55+sh*.4,LR*.72+sh*.9],{b:b1,mo:[.5,0,0,0],rot:[-.25,0,0]});/* triceps */
    mu([mix(a[0],b[0],.62)+s*LR*.10,mix(a[1],b[1],.62),mix(a[2],b[2],.6)+LR*.72+sh*.5],[LR*.66+sh*.5,LR*1.05+sh*.3,LR*.55+sh*.9],{b:b1,mo:[1,0,0,0],rot:[-.15,0,0]});/* biceps */
    mu([b[0]+s*(LR*.42+sh*.35),mix(b[1],c[1],.24),mix(b[2],c[2],.25)+LR*.12],[LR*.72+sh*.6,LR*1.45+sh*.3,LR*.82+sh*.65],{b:[b1,b2,-.35,.25],mo:[.45,0,0,0]});/* forearm */
    /* chest pair */
    mu([s*(TW*.36+sh*.15),TY+cu-TR*.18,zc*1.02+TL*.10+TR*.12+sh*.75],[TW*.42+sh*.25,TR*.46+sh*.45,TR*.34+sh*.85],{b:[B.chest,b0,1.0,2.4,[0,TY,0],[s*TW,TY,0]],k:z*.8,fl:[s*.3,-1,0],fur:min(o.fC,.03),mo:[.25,0,.6,0],rot:[.15,s*.35,s*-.2]});
    /* neck to shoulder, broad back, pair along the spine */
    S.c([s*TW*.52,TY+cu+TR*.72,zc*.62],[s*o.N1*.55,mix(nb[1],hd[1],.72),mix(nb[2],hd[2],.62)-o.N1*.35],TR*.30+sh*1.0,o.N1*.42+sh*.7,{b:[B.chest,B.neckb,0,1],k:z,tag:'muscle',fur:min(o.fN,.03),fl:[0,-.6,-1]});
    mu([s*(TW*.74+sh*.10),TY+cu*.8+TR*.16,zc*.16],[TW*.26+sh*.75,TR*.58+sh*.3,TL*.25+sh*.3],{b:'S',k:z*2.6,fl:back,rot:[.45,0,0],mo:[0,0,.7,0]});
    S.c([s*TW*.34,TY+cu+TR*.80,zc*.45],[s*TW*.34,TY-cu*.4+TR*.72,zh*.72],TR*.20+sh*.60,TR*.18+sh*.35,{b:'S',k:z*2,tag:'muscle',fur:min(F,.024),fl:back});}
    if(o.abs!==0)for(let i=0;i<2;i++)mu([s*TW*.24,TY-TR*(.80+o.tum*.05)+cu*.2-sh*.05,zc*(.50-i*.44)],[TW*.22+sh*.2,TR*.10+sh*.50,TL*.088+sh*.12],{b:'S',k:z*.6,tag:'belly',fl:[0,0,-1],mo:[0,0,.6,0]});
    if(o.leg!==0){
    mu([f[0]+s*(LR*.85*o.th+sh*.55),mix(f[1],g[1],.36),mix(f[2],g[2],.45)-LR*.85],[LR*1.05*o.th+sh*.75,LR*2.15+sh*.6,LR*1.30*o.th+sh*.8],{b:[B.hip,c1,-.1,.6,f,g],rot:[-.30,0,0]});/* back of the thigh */
    mu([f[0]+s*(LR*.62*o.th+sh*.45),mix(f[1],g[1],.55),mix(f[2],g[2],.6)+LR*.75],[LR*.86*o.th+sh*.6,LR*1.75+sh*.5,LR*.90+sh*.75],{b:c1,rot:[-.42,0,0]});/* front of the thigh */
    mu([mix(g[0],h[0],.3)+s*LR*.15,mix(g[1],h[1],.32),mix(g[2],h[2],.32)-LR*.55-sh*.4],[LR*.72+sh*.45,LR*1.35+sh*.3,LR*.70+sh*.7],{b:[c1,c1+1,-.3,.3,g,h],rot:[.55,0,0]});/* calf */}
  }
  /* head, jaw */
  const HS=headShapes(o);for(const x of HS.l)S.l.push(x);for(const e of o.eyes||[])S.e([e.c[0]+e.f[0]*e.r*.42,e.c[1]+e.f[1]*e.r*.42,e.c[2]+e.f[2]*e.r*.42],e.r*(o.head.sock||1.0),{op:1,k:e.r*.55});jawShapes(S,o);
  /* ears */
  const E=o.ear,R=o.HR;if(!E.none)for(const s of SI){const e=s>0?'l':'r',a=J[B['e'+e+1]],q=J[B['e'+e+2]],d=[q[0]-a[0],q[1]-a[1],q[2]-a[2]],tp=[q[0]+d[0]+(E.tx||0)*s*R,q[1]+d[1]+(E.ty||0)*R,q[2]+d[2]+(E.tz||0)*R],i=B['e'+e+1],up=[s*E.n[0],E.n[1],E.n[2]],w=E.W*R,f=E.f,c={k:R*.16,tag:'ear',fur:o.fE,fz:f,up};
    S.c([a[0]-d[0]*.35,a[1]-d[1]*.35,a[2]-d[2]*.35],q,w*E.w0,w,{...c,b:[B.head,i,.05,.55,a,q]});S.c(q,tp,w,w*E.w1,{...c,b:[i,i+1,-.4,.4],k:R*.10});
    if(E.hol){/* the inside of an upright ear */const o1=E.hol*w,n=up,l=hyp(n[0],n[1],n[2]),z=[n[0]/l*o1,n[1]/l*o1,n[2]/l*o1];S.c([a[0]+d[0]*.12+z[0],a[1]+d[1]*.12+z[1],a[2]+d[2]*.12+z[2]],[mix(q[0],tp[0],.62)+z[0],mix(q[1],tp[1],.62)+z[1],mix(q[2],tp[2],.62)+z[2]],w*.62,w*mix(1,E.w1,.62)*.42,{op:1,k:R*.05,fz:f*1.15,up,inner:1});}}
  /* tail */
  const t=o.tail,P=o.TP;for(let i=0;i<6;i++){const r=u=>t.r*(t.shape?t.shape(u):mix(1,.55,u));S.c(P[i],P[i+1],r(i/6),r((i+1)/6),{b:i?[B['t'+i],B['t'+(i+1)],-.4,.4]:[B.hip,B.t1,-.4,.4],k:i?.09:kb*.6,tag:'tail',fur:o.fT*(t.fur?t.fur(i/5):1),fl:[0,sin(t.a+t.b*i/6)*.9+(t.flop||0),-cos(t.a+t.b*i/6)*.9]});}
  if(o.more)o.more(S,m,o);return S;}
/* the skin of the first n shapes (the trunk) seen from inside: for wool and shells */
function trunk(S,n){const T=new Sculpt();T.l=S.l.slice(0,n);const D=T.pack(),L=lst(T);return (p,d)=>out(D,L,p,d);}
