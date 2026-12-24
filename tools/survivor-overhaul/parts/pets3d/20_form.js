/* ---- bones ---- parents always come first */
const BNAMES=['hip','mid','chest','neck','neckb','head','jaw','el1','el2','er1','er2','t1','t2','t3','t4','t5','t6','fl0','fl1','fl2','fl3','fr0','fr1','fr2','fr3','hl1','hl2','hl3','hl4','hr1','hr2','hr3','hr4','g1','g2','g3'];
const B={};BNAMES.forEach((n,i)=>B[n]=i);const NB=BNAMES.length;
const PAR=new Int8Array(NB).fill(-1);[['mid','hip'],['chest','mid'],['neck','chest'],['neckb','neck'],['head','neckb'],['jaw','head'],['el1','head'],['el2','el1'],['er1','head'],['er2','er1'],['t1','hip'],['t2','t1'],['t3','t2'],['t4','t3'],['t5','t4'],['t6','t5'],['fl0','chest'],['fl1','fl0'],['fl2','fl1'],['fl3','fl2'],['fr0','chest'],['fr1','fr0'],['fr2','fr1'],['fr3','fr2'],['hl1','hip'],['hl2','hl1'],['hl3','hl2'],['hl4','hl3'],['hr1','hip'],['hr2','hr1'],['hr3','hr2'],['hr4','hr3'],['g1','jaw'],['g2','g1'],['g3','g2']].forEach(([a,b])=>PAR[B[a]]=B[b]);

/* ---- one vertex: 60 bytes ---- */
const VS=60,FURMAX=.25,LIPS=.12;
class VBuf{constructor(n){this.n=n;this.b=new ArrayBuffer(n*VS);this.f=new Float32Array(this.b);this.i=new Int8Array(this.b);this.u=new Uint8Array(this.b);}
  pos(i,x,y,z,X,Y,Z){const f=this.f,o=i*15;f[o]=x;f[o+1]=y;f[o+2]=z;f[o+3]=X;f[o+4]=Y;f[o+5]=Z;}
  nor(i,x,y,z,a,X,Y,Z,A){const b=this.i,o=i*VS+24;b[o]=x*127;b[o+1]=y*127;b[o+2]=z*127;b[o+3]=a*127;b[o+4]=X*127;b[o+5]=Y*127;b[o+6]=Z*127;b[o+7]=A*127;}
  bone(i,k,j,w){const o=i*VS+32;this.u[o+k]=j;this.u[o+4+k]=w;}
  u4(i,at,a,b,c,d){const u=this.u,o=i*VS+at;u[o]=clamp(a,0,1)*255+.5;u[o+1]=clamp(b,0,1)*255+.5;u[o+2]=clamp(c,0,1)*255+.5;u[o+3]=clamp(d,0,1)*255+.5;}
  s4(i,at,a,b,c,d){const u=this.i,o=i*VS+at;u[o]=clamp(a,-1,1)*127;u[o+1]=clamp(b,-1,1)*127;u[o+2]=clamp(c,-1,1)*127;u[o+3]=clamp(d,-1,1)*127;}}

/* weights to bones, fur, comb direction and colour for every vertex of the body.
   paint(v): v has x,y,z (rest place), nx,ny,nz, m (how much of each tag is here), t; it sets v.a, v.b (colours), v.f (pattern edge, in units; >0 shows b), v.g, v.fur, v.fx,fy,fz */
function dress(M,J,paint,opt){opt=opt||{};const {nv,P,N,P1,N1}=M,S=M.S.l,nt=TAGS.length,W=new Float32Array(nv*NB),out=new VBuf(nv),FL=new Float32Array(nv*3),FU=new Float32Array(nv),MO=new Float32Array(nv*4),LP=new Float32Array(nv).fill(1),EN=new Float32Array(nv).fill(1);
  const TM=new Float32Array(nv*nt),TT=new Float32Array(nv),z0=J[B.hip][2],z1=J[B.mid][2],z2=J[B.chest][2],s=opt.soft||.030;
  for(let i=0;i<nv;i++){const j=i*3,x=P[j],y=P[j+1],z=P[j+2],q=M.vbk[i],a=M.st[q*2],b=M.st[q*2+1];let dm=1e9;for(let k=a;k<b;k++){const o=M.LN[k];if(M.D0[o+2]!==0)continue;const d=DD[k-a]=shp(M.D0,o,x,y,z);if(d<dm)dm=d;}
    let tw=0;for(let k=a;k<b;k++){const o=M.LN[k],id=o/SD,p=S[id];if(p.op!==0){if(p.lip){const d=shp(M.D0,o,x,y,z);LP[i]=min(LP[i],clamp(d/LIPS,-1,1));}if(p.inner)EN[i]=min(EN[i],shp(M.D0,o,x,y,z));continue;}
      const e=(DD[k-a]-dm)/s;if(e>5.5)continue;const w=exp(-e)*(p.g?p.g:1);tw+=w;
      const bn=p.b,r=i*NB;if(typeof bn==='number')W[r+bn]+=w;
      else if(bn==='S'){/* along the back */if(z<z1){const t=sm(z0-(z1-z0)*.1,z1,z);W[r]+=w*(1-t);W[r+1]+=w*t;}else{const t=sm(z1,z2,z);W[r+1]+=w*(1-t);W[r+2]+=w*t;}}
      else{const pa=J[bn[0]],t0=bn[2]===undefined?0:bn[2],t1=bn[3]===undefined?1:bn[3],A=bn[4]||J[bn[0]],E=bn[5]||J[bn[1]];const dx=E[0]-A[0],dy=E[1]-A[1],dz=E[2]-A[2],l=dx*dx+dy*dy+dz*dz||1,t=sm(t0,t1,((x-A[0])*dx+(y-A[1])*dy+(z-A[2])*dz)/l);W[r+bn[0]]+=w*(1-t);W[r+bn[1]]+=w*t;}
      TM[i*nt+p.tag]+=w;const f=p.fl;FL[j]+=w*f[0];FL[j+1]+=w*f[1];FL[j+2]+=w*f[2];FU[i]+=w*(p.fur<0?.03:p.fur);if(p.mo)for(let c=0;c<4;c++)MO[i*4+c]+=w*p.mo[c];
      if(p.t){const Y=M.D0[o+10]*(x-p.c[0])+M.D0[o+11]*(y-p.c[1])+M.D0[o+12]*(z-p.c[2]);TT[i]+=w*clamp(Y/p.r[2],0,1);}else TT[i]+=w*.5;}
    tw=1/(tw||1);for(let k=0;k<NB;k++)W[i*NB+k]*=tw;for(let k=0;k<nt;k++)TM[i*nt+k]*=tw;FL[j]*=tw;FL[j+1]*=tw;FL[j+2]*=tw;FU[i]*=tw;TT[i]*=tw;for(let c=0;c<4;c++)MO[i*4+c]*=tw;}
  /* what lies between the two front legs belongs to the ribcage, so raised arms leave the chest where it is */
  if(opt.sx)for(let i=0;i<nv;i++){const T0=i*nt,leg=TM[T0+TI.legf]+TM[T0+TI.pawf]+TM[T0+TI.muscle],k=max((1-sm(opt.sx*.14,opt.sx*.52,abs(P[i*3])))*sm(opt.el-.01,opt.el+opt.tr*.30,P[i*3+1]),.85*(1-sm(.10,.55,leg)));if(k<=0)continue;let g=0;for(let b=B.fl0;b<=B.fr3;b++){const q=W[i*NB+b]*k;W[i*NB+b]-=q;g+=q;}W[i*NB+B.chest]+=g;}
  /* spread the weights over the neighbours so that joints bend softly */
  const I=M.I,ne=I.length/3,T=new Float32Array(nv*NB),cn=new Float32Array(nv),use=[];for(let b=0;b<NB;b++){let k=0;for(let i=0;i<nv&&!k;i++)if(W[i*NB+b]>.004)k=1;if(k)use.push(b);}const nu=use.length;
  for(let e=0;e<ne*3;e++)cn[I[e]]+=2;
  for(let it=0,n=opt.it===undefined?5:opt.it;it<n;it++){T.fill(0);for(let e=0;e<ne;e++){const a=I[e*3]*NB,b=I[e*3+1]*NB,c=I[e*3+2]*NB;for(let u=0;u<nu;u++){const k=use[u],x=W[a+k],y=W[b+k],z=W[c+k];T[a+k]+=y+z;T[b+k]+=x+z;T[c+k]+=x+y;}}
    for(let i=0;i<nv;i++){const q=.62/cn[i];for(let u=0;u<nu;u++){const k=i*NB+use[u];W[k]=W[k]*.38+T[k]*q;}}}
  const v={x:0,y:0,z:0,nx:0,ny:0,nz:0,m:new Float32Array(nt),t:0,a:[1,1,1],b:[0,0,0],f:-1,g:0,fur:0,fx:0,fy:0,fz:0,ao:1,i:0,lip:1};
  for(let i=0;i<nv;i++){const j=i*3;v.i=i;v.x=P[j];v.y=P[j+1];v.z=P[j+2];v.nx=N[j];v.ny=N[j+1];v.nz=N[j+2];for(let k=0;k<nt;k++)v.m[k]=TM[i*nt+k];v.t=TT[i];v.f=-1;v.g=0;v.fur=FU[i];v.fx=FL[j];v.fy=FL[j+1];v.fz=FL[j+2];v.ao=M.ao[i];v.lip=LP[i]*LIPS;v.ein=EN[i];v.gl=0;
    paint(v);
    out.pos(i,v.x,v.y,v.z,P1[j],P1[j+1],P1[j+2]);out.nor(i,v.nx,v.ny,v.nz,M.ao[i],N1[j],N1[j+1],N1[j+2],M.ao1?M.ao1[i]:M.ao[i]);
    /* best four bones */
    let w0=0,w1=0,w2=0,w3=0,b0=0,b1=0,b2=0,b3=0;const r=i*NB;for(let u=0;u<nu;u++){const k=use[u],w=W[r+k];if(w>w0){w3=w2;b3=b2;w2=w1;b2=b1;w1=w0;b1=b0;w0=w;b0=k;}else if(w>w1){w3=w2;b3=b2;w2=w1;b2=b1;w1=w;b1=k;}else if(w>w2){w3=w2;b3=b2;w2=w;b2=k;}else if(w>w3){w3=w;b3=k;}}
    const q=255/(w0+w1+w2+w3);let a1=round(w1*q),a2=round(w2*q),a3=round(w3*q);out.bone(i,0,b0,255-a1-a2-a3);out.bone(i,1,b1,a1);out.bone(i,2,b2,a2);out.bone(i,3,b3,a3);
    out.u4(i,40,v.a[0],v.a[1],v.a[2],v.fur/FURMAX);out.u4(i,44,v.b[0],v.b[1],v.b[2],clamp(v.f/.1,-1,1)*.5+.5);
    /* comb: along the skin only */
    const dn=v.fx*v.nx+v.fy*v.ny+v.fz*v.nz;let fx=v.fx-dn*v.nx,fy=v.fy-dn*v.ny,fz=v.fz-dn*v.nz;out.s4(i,48,fx,fy,fz,v.lip/LIPS);
    out.u4(i,52,MO[i*4],MO[i*4+1],MO[i*4+2],MO[i*4+3]);out.u4(i,56,v.g,M.cv[i]*.5+.5,(M.cv1?M.cv1[i]:M.cv[i])*.5+.5,v.gl);}
  return {nv,V:out.b,I:M.I,W};}
const DD=new Float64Array(4096);

/* ---- everything that is not fur: nose, tongue, teeth, claws, collar ---- same vertices, so the same bones and the same bulk work.
   gloss, metal, soft (light shining through) sit in the last four bytes */
class Parts{
  constructor(){this.v=[];this.i=[];this.n=0;}
  /* pts: [x,y,z,nx,ny,nz, X,Y,Z,NX,NY,NZ (bulk 1), r,g,b, ao] */
  vert(p,q,c,m,bone,ao){this.v.push([p,q,c,m,bone,ao===undefined?1:ao]);return this.n++;}
  /* a small sculpture; paint(x,y,z,nx,ny,nz) -> [colour, mat] */
  sculpt(S,h,bone,paint,S1){const M=mesher(S,S1||null,h,{ground:false,ao:[[.012,.8],[.03,.7],[.07,.5]]}),b0=this.n;for(let i=0;i<M.nv;i++){const j=i*3,x=M.P[j],y=M.P[j+1],z=M.P[j+2],r=paint(x,y,z,M.N[j],M.N[j+1],M.N[j+2],M.ao[i]);
      this.vert([x,y,z,M.N[j],M.N[j+1],M.N[j+2]],S1?[M.P1[j],M.P1[j+1],M.P1[j+2],M.N1[j],M.N1[j+1],M.N1[j+2]]:null,r[0],r[1],typeof bone==='function'?bone(x,y,z):bone,M.ao[i]);}for(let k=0;k<M.I.length;k++)this.i.push(M.I[k]+b0);}
  ball(c,r,cl,mt,bone,seg,rot){seg=seg||10;r=typeof r==='number'?[r,r,r]:r;const R=rot?rotm(rot[0],rot[1],rot[2]):null,b0=this.n,sh=seg>>1;for(let a=0;a<=sh;a++)for(let b=0;b<=seg;b++){const u=a/sh*PI,w=b/seg*TAU,n=[sin(u)*cos(w),cos(u),sin(u)*sin(w)];let p=[n[0]*r[0],n[1]*r[1],n[2]*r[2]],m=[n[0]/r[0],n[1]/r[1],n[2]/r[2]];if(R){p=[R[0]*p[0]+R[1]*p[1]+R[2]*p[2],R[3]*p[0]+R[4]*p[1]+R[5]*p[2],R[6]*p[0]+R[7]*p[1]+R[8]*p[2]];m=[R[0]*m[0]+R[1]*m[1]+R[2]*m[2],R[3]*m[0]+R[4]*m[1]+R[5]*m[2],R[6]*m[0]+R[7]*m[1]+R[8]*m[2]];}
      const l=hyp(m[0],m[1],m[2]);this.vert([c[0]+p[0],c[1]+p[1],c[2]+p[2],m[0]/l,m[1]/l,m[2]/l],null,typeof cl==='function'?cl(n):cl,mt,bone);}
    for(let a=0;a<sh;a++)for(let b=0;b<seg;b++){const i=b0+a*(seg+1)+b;this.i.push(i,i+1,i+seg+1,i+1,i+seg+2,i+seg+1);}}
  /* a bent, tapering rod; bone may be a function of how far along */
  rod(pts,rs,cl,mt,bone,n){n=n||6;const b0=this.n,L=pts.length;for(let i=0;i<L;i++){const p=pts[i],a=pts[max(0,i-1)],b=pts[min(L-1,i+1)];let d=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],l=hyp(d[0],d[1],d[2])||1;d=d.map(q=>q/l);const u=abs(d[1])<.8?[0,1,0]:[1,0,0];let s=[d[1]*u[2]-d[2]*u[1],d[2]*u[0]-d[0]*u[2],d[0]*u[1]-d[1]*u[0]];l=hyp(s[0],s[1],s[2]);s=s.map(q=>q/l);const w=[s[1]*d[2]-s[2]*d[1],s[2]*d[0]-s[0]*d[2],s[0]*d[1]-s[1]*d[0]];
      for(let k=0;k<n;k++){const a=k/n*TAU,c=cos(a),e=sin(a),m=[s[0]*c+w[0]*e,s[1]*c+w[1]*e,s[2]*c+w[2]*e];this.vert([p[0]+m[0]*rs[i],p[1]+m[1]*rs[i],p[2]+m[2]*rs[i],m[0],m[1],m[2]],null,typeof cl==='function'?cl(i/(L-1)):cl,mt,typeof bone==='function'?bone(i/(L-1)):bone);}}
    for(let i=0;i<L-1;i++)for(let k=0;k<n;k++){const a=b0+i*n+k,b=b0+i*n+(k+1)%n;this.i.push(a,b,a+n,b,b+n,a+n);}
    for(let k=1;k<n-1;k++){this.i.push(b0,b0+k+1,b0+k);const e=b0+(L-1)*n;this.i.push(e,e+k,e+k+1);}}
  done(){const o=new VBuf(this.n);this.v.forEach(([p,q,c,m,b,ao],i)=>{q=q||p;o.pos(i,p[0],p[1],p[2],q[0],q[1],q[2]);o.nor(i,p[3],p[4],p[5],ao,q[3],q[4],q[5],ao);if(typeof b==='number'){o.bone(i,0,b,255);}else{const w=round(b[2]*255);o.bone(i,0,b[0],255-w);o.bone(i,1,b[1],w);}
      o.u4(i,40,c[0],c[1],c[2],0);o.u4(i,44,0,0,0,0);o.s4(i,48,0,0,0,1);o.u4(i,52,0,0,0,0);o.u4(i,56,m[0],m[1],m[2]||0,m[3]||0);});return {nv:this.n,V:o.b,I:Uint16Array.from(this.i)};}
}
