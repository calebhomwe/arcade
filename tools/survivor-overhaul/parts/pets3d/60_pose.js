/* ---- a pose is a handful of numbers; solve() turns them into bone matrices ---- nothing is allocated per frame */
class Pose{constructor(){this.f=new Float64Array(12);this.fr=new Float64Array(4);this.reset();}
  /* feet: 0 front left, 1 front right, 2 hind left, 3 hind right; f: x,y,z offset of each from where it stands; fr: heel lift */
  reset(){this.x=this.y=this.z=this.yaw=this.pitch=this.roll=0;this.sq=1;this.sp=this.sy=this.sr=0;this.np=this.ny=this.hp=this.hy=this.hr=0;this.jaw=0;
    this.elr=this.err=this.elp=this.erp=this.elt=this.ert=0;/* ears: roll down, pitch back, tip */this.tp=this.ty=this.tc=this.ts=0;this.f.fill(0);this.fr.fill(0);this.arm=this.armR=0;this.pump=0;this.grip=1;
    this.ul=this.ur=0;this.ll=this.lr=0;this.smile=0;this.wide=0;this.brow=0;this.gx=this.gy=0;this.pup=1;this.tg=0;this.tcu=0;this.tgx=0;this.bic=0;this.chk=0;this.bre=0;this.gul=0;this.puff=1;this.lagx=this.lagy=this.lagz=0;this.hind=1;this.wing=0;this.fold=1;this.nup=0;this.flap=0;return this;}
}
const PF=['x','y','z','yaw','pitch','roll','sq','sp','sy','sr','np','ny','hp','hy','hr','jaw','elr','err','elp','erp','elt','ert','tp','ty','tc','ts','arm','armR','pump','grip','ul','ur','ll','lr','smile','wide','brow','gx','gy','pup','tg','tcu','tgx','bic','chk','bre','gul','puff','lagx','lagy','lagz','hind','wing','fold','nup','flap'];
Pose.prototype.set=function(o){for(let i=0;i<PF.length;i++)this[PF[i]]=o[PF[i]];this.f.set(o.f);this.fr.set(o.fr);return this;};
Pose.prototype.lerp=function(a,b,t){for(let i=0;i<PF.length;i++){const k=PF[i];this[k]=a[k]+(b[k]-a[k])*t;}for(let i=0;i<12;i++)this.f[i]=a.f[i]+(b.f[i]-a.f[i])*t;for(let i=0;i<4;i++)this.fr[i]=a.fr[i]+(b.fr[i]-a.fr[i])*t;return this;};

/* 3x3 matrices, rows, inside flat arrays */
const BF=[B.fl0,B.fr0],BH=[B.hl1,B.hr1];const M0=new Float64Array(9),M1=new Float64Array(9),M2=new Float64Array(9);
function eul(D,o,rx,ry,rz){const a=cos(rx),b=sin(rx),c=cos(ry),d=sin(ry),e=cos(rz),f=sin(rz);D[o]=c*e+d*b*f;D[o+1]=-c*f+d*b*e;D[o+2]=d*a;D[o+3]=a*f;D[o+4]=a*e;D[o+5]=-b;D[o+6]=-d*e+c*b*f;D[o+7]=d*f+c*b*e;D[o+8]=c*a;}
function mul(D,o,A,a,E,b){const a0=A[a],a1=A[a+1],a2=A[a+2],a3=A[a+3],a4=A[a+4],a5=A[a+5],a6=A[a+6],a7=A[a+7],a8=A[a+8],b0=E[b],b1=E[b+1],b2=E[b+2],b3=E[b+3],b4=E[b+4],b5=E[b+5],b6=E[b+6],b7=E[b+7],b8=E[b+8];
  D[o]=a0*b0+a1*b3+a2*b6;D[o+1]=a0*b1+a1*b4+a2*b7;D[o+2]=a0*b2+a1*b5+a2*b8;D[o+3]=a3*b0+a4*b3+a5*b6;D[o+4]=a3*b1+a4*b4+a5*b7;D[o+5]=a3*b2+a4*b5+a5*b8;D[o+6]=a6*b0+a7*b3+a8*b6;D[o+7]=a6*b1+a7*b4+a8*b7;D[o+8]=a6*b2+a7*b5+a8*b8;}
/* the shortest turn that brings direction u onto direction v */
function arc(D,ux,uy,uz,vx,vy,vz){const x=uy*vz-uz*vy,y=uz*vx-ux*vz,z=ux*vy-uy*vx,c=ux*vx+uy*vy+uz*vz,k=1/(1+max(c,-.9999));D[0]=c+x*x*k;D[1]=x*y*k-z;D[2]=x*z*k+y;D[3]=x*y*k+z;D[4]=c+y*y*k;D[5]=y*z*k-x;D[6]=x*z*k-y;D[7]=y*z*k+x;D[8]=c+z*z*k;}

class Rig{
  constructor(form){this.J=form.J;this.form=form;this.R=new Float64Array(NB*9);this.T=new Float64Array(NB*3);this.S=new Float64Array(NB*3).fill(1);this.out=new Float32Array(NB*12);this.K=new Float64Array(3);
    const J=this.J,d=(a,b)=>hyp(J[a][0]-J[b][0],J[a][1]-J[b][1],J[a][2]-J[b][2]);this.L=['l','r'].map(e=>({f1:d(B['f'+e+1],B['f'+e+2]),f2:d(B['f'+e+2],B['f'+e+3]),h1:d(B['h'+e+1],B['h'+e+2]),h2:d(B['h'+e+2],B['h'+e+3]),h0:hyp(J[B['h'+e+1]][0]-J[B['h'+e+4]][0],J[B['h'+e+1]][1]-J[B['h'+e+4]][1],J[B['h'+e+1]][2]-J[B['h'+e+4]][2])}));}
  /* place a bone from its parent, then turn it by its own angles */
  fk(b,rx,ry,rz){const J=this.J,R=this.R,T=this.T,p=PAR[b],o=b*9,q=p*9,t=b*3,u=p*3,x=J[b][0]-J[p][0],y=J[b][1]-J[p][1],z=J[b][2]-J[p][2];T[t]=T[u]+R[q]*x+R[q+1]*y+R[q+2]*z;T[t+1]=T[u+1]+R[q+3]*x+R[q+4]*y+R[q+5]*z;T[t+2]=T[u+2]+R[q+6]*x+R[q+7]*y+R[q+8]*z;if(rx||ry||rz){eul(M0,0,rx,ry,rz);mul(R,o,R,q,M0,0);}else for(let i=0;i<9;i++)R[o+i]=R[q+i];}
  /* turn bone b (already placed) so that it points from its joint to x,y,z */
  aim(b,c,x,y,z){const J=this.J,R=this.R,T=this.T,q=PAR[b]*9,t=b*3,dx=J[c][0]-J[b][0],dy=J[c][1]-J[b][1],dz=J[c][2]-J[b][2],l=hyp(dx,dy,dz);const ux=(R[q]*dx+R[q+1]*dy+R[q+2]*dz)/l,uy=(R[q+3]*dx+R[q+4]*dy+R[q+5]*dz)/l,uz=(R[q+6]*dx+R[q+7]*dy+R[q+8]*dz)/l;let vx=x-T[t],vy=y-T[t+1],vz=z-T[t+2];const m=hyp(vx,vy,vz)||1;arc(M1,ux,uy,uz,vx/m,vy/m,vz/m);mul(R,b*9,M1,0,R,q);}
  /* two-bone reach: root joint at bone b, lengths l1,l2, target x,y,z, the middle joint bends towards px,py,pz. The middle goes to K */
  ik(b,l1,l2,x,y,z,px,py,pz){const T=this.T,t=b*3;let dx=x-T[t],dy=y-T[t+1],dz=z-T[t+2],d=hyp(dx,dy,dz)||1e-5;dx/=d;dy/=d;dz/=d;const D=clamp(d,abs(l1-l2)*1.02+1e-4,(l1+l2)*.9985),a=(l1*l1-l2*l2+D*D)/(2*D),h=sqrt(max(0,l1*l1-a*a));const q=px*dx+py*dy+pz*dz;px-=q*dx;py-=q*dy;pz-=q*dz;const n=hyp(px,py,pz)||1,K=this.K;K[0]=T[t]+dx*a+px/n*h;K[1]=T[t+1]+dy*a+py/n*h;K[2]=T[t+2]+dz*a+pz/n*h;}
  solve(P,G){const J=this.J,R=this.R,T=this.T,F=this.form,o=F.o,H=B.hip;
    /* trunk */
    eul(R,0,P.pitch,P.yaw,P.roll);T[0]=J[H][0]+P.x;T[1]=J[H][1]+P.y;T[2]=J[H][2]+P.z;
    this.fk(B.mid,P.sp*.5,P.sy*.5,P.sr*.5);this.fk(B.chest,P.sp*.5,P.sy*.5,P.sr*.5);
    const r=F.rest||{};this.fk(B.neck,P.np*.55+(r.np||0),P.ny*.5,0);if(P.nup){T[B.neck*3+1]+=P.nup*.35;T[B.neck*3+2]+=P.nup*.25;}this.fk(B.neckb,P.np*.45,P.ny*.5,0);if(P.nup)T[B.neckb*3+1]+=P.nup*.65;this.fk(B.head,P.hp+(r.hp||0),P.hy,P.hr);
    this.fk(B.jaw,-JAW0+(P.jaw+(r.jaw||0)*(1-P.jaw))*(o.gape||.62),0,0);this.fk(B.g1,-P.tcu*.2,P.tgx*.5,0);{/* a shut mouth hides the tongue */const k=(1-sm(.04,.22,P.jaw+(r.jaw||0)*(1-P.jaw)))*o.HR*.34,h=B.head*9,g=B.g1*3;T[g]-=R[h+2]*k;T[g+1]-=R[h+5]*k;T[g+2]-=R[h+8]*k;}this.fk(B.g2,P.tg*.35-P.tcu*.8,P.tgx,0);this.fk(B.g3,P.tg*.55-P.tcu*1.4,P.tgx,0);
    const e=o.ear;this.fk(B.el1,P.elp+(e.rp||0),0,-(P.elr+(e.rr||0)));this.fk(B.el2,P.elp*.5+(e.rp2||0),0,-(P.elt+(e.rt||0)));this.fk(B.er1,P.erp+(e.rp||0),0,P.err+(e.rr||0));this.fk(B.er2,P.erp*.5+(e.rp2||0),0,P.ert+(e.rt||0));
    const t=o.tail;for(let i=0;i<6;i++){const w=i/5;this.fk(B.t1+i,(i?P.tc*.2+(t.rc||0)/5:P.tp+(t.rp||0)),P.ty*(i?mix(.5,.85,w):.6)*cos(P.ts-w*1.7)*(i?.42:1),0);}
    /* legs */
    for(let i=0;i<2;i++){const s=i?-1:1,L=this.L[i],f=P.f;
      if(o.legsF!==0){const b0=BF[i],b1=b0+1,b2=b0+2,b3=b0+3,u=i*3,arm=i?P.arm*(1-P.armR):P.arm;const sw=f[u+2]/(J[b1][1]+.05);
        this.fk(b0,-sw*.22*(1-arm),0,arm*s*.16);const g=arm*L.f1*.06;this.fk(b1,0,0,0);T[b1*3]+=s*g;T[b1*3+1]+=g*.8;
        /* where the wrist must be: over the paw on the ground */
        const h=P.fr[i],pz=o.PW*.35,wy=J[b3][1],cx=cos(h),sx=sin(h);let x=J[b3][0]+f[u],y=wy*cx+pz*sx+f[u+1],z=J[b3][2]+pz+(wy*sx-pz*cx)+f[u+2],px=s*.10,py=.0,pzz=-1;
        if(arm>0){/* biceps pose: elbow out, fist up */const l1=L.f1,l2=L.f2,ex=T[b1*3]+s*l1*(.93+.03*P.pump),ey=T[b1*3+1]-l1*(.24-.20*P.pump),ez=T[b1*3+2]+l1*.20,ax=ex+s*l2*(.34-.30*P.pump),ay=ey+l2*(.96-.06*P.pump),az=ez+l2*.16;x=mix(x,ax,arm);y=mix(y,ay,arm);z=mix(z,az,arm);px=mix(px,s*1.0,arm);py=mix(py,-.75,arm);pzz=mix(pzz,-.15,arm);}
        this.ik(b1,L.f1,L.f2,x,y,z,px,py,pzz);this.aim(b1,b2,this.K[0],this.K[1],this.K[2]);this.fk(b2,0,0,0);this.aim(b2,b3,x,y,z);this.fk(b3,0,0,0);
        /* paw: flat on the ground, or a fist */
        eul(M2,0,h,P.yaw*0,0);if(arm>0){eul(M0,0,-.35-1.15*P.grip*arm,s*.25,s*-.25);mul(M1,0,R,b2*9,M0,0);for(let k=0;k<9;k++)R[b3*9+k]=mix(M2[k],M1[k],arm);this.orth(b3*9);}else for(let k=0;k<9;k++)R[b3*9+k]=M2[k];}
      if(o.legsH!==0){const c1=BH[i],c2=c1+1,c3=c1+2,c4=c1+3,u=6+i*3;this.fk(c1,0,0,0);
        const h=P.fr[2+i],x=J[c4][0]+f[u],y=J[c4][1]+f[u+1],z=J[c4][2]+f[u+2];const rho=hyp(T[c1*3]-x,T[c1*3+1]-y,T[c1*3+2]-z)/L.h0,mu=h*.9-clamp((1-rho)*1.35,-.5,.75);
        const dy=J[c3][1]-J[c4][1],dz=J[c3][2]-J[c4][2],cm=cos(mu),sm_=sin(mu),lift=sin(max(0,h))*o.PH*.8,ax=J[c3][0]+f[u],ay=y+lift+dy*cm-dz*sm_,az=z+dz*cm+dy*sm_;
        this.ik(c1,L.h1,L.h2,ax,ay,az,s*.22,.15,1);this.aim(c1,c2,this.K[0],this.K[1],this.K[2]);this.fk(c2,0,0,0);this.aim(c2,c3,ax,ay,az);this.fk(c3,0,0,0);this.aim(c3,c4,x,y+lift,z);this.fk(c4,0,0,0);eul(R,c4*9,h*.75,0,0);}}
    if(o.solve)o.solve(this,P);
    /* whole pet: G is {x,y,z,yaw,s}; then relative to where each bone was modelled */
    const O=this.out,gs=G?G.s:1,q=P.sq,wx=gs/sqrt(q),wy=gs*q,ca=G?cos(G.yaw):1,sa=G?sin(G.yaw):0,gx=G?G.x:0,gy=G?G.y:0,gz=G?G.z:0,X=this.S;
    for(let b=0;b<NB;b++){const k=b*9,j=J[b],k3=b*3,z=X[k3];let r0=R[k]*z,r1=R[k+1]*z,r2=R[k+2]*z,r3=R[k+3]*z,r4=R[k+4]*z,r5=R[k+5]*z,r6=R[k+6]*z,r7=R[k+7]*z,r8=R[k+8]*z;const tx=(T[k3]-r0*j[0]-r1*j[1]-r2*j[2])*wx,ty=(T[k3+1]-r3*j[0]-r4*j[1]-r5*j[2])*wy,tz=(T[k3+2]-r6*j[0]-r7*j[1]-r8*j[2])*wx;r0*=wx;r1*=wx;r2*=wx;r3*=wy;r4*=wy;r5*=wy;r6*=wx;r7*=wx;r8*=wx;const w=b*12;
      O[w]=ca*r0+sa*r6;O[w+1]=ca*r1+sa*r7;O[w+2]=ca*r2+sa*r8;O[w+3]=ca*tx+sa*tz+gx;O[w+4]=r3;O[w+5]=r4;O[w+6]=r5;O[w+7]=ty+gy;O[w+8]=ca*r6-sa*r0;O[w+9]=ca*r7-sa*r1;O[w+10]=ca*r8-sa*r2;O[w+11]=ca*tz-sa*tx+gz;}
    return O;}
  orth(o){const R=this.R;let l=hyp(R[o],R[o+3],R[o+6])||1;R[o]/=l;R[o+3]/=l;R[o+6]/=l;let d=R[o]*R[o+1]+R[o+3]*R[o+4]+R[o+6]*R[o+7];R[o+1]-=d*R[o];R[o+4]-=d*R[o+3];R[o+7]-=d*R[o+6];l=hyp(R[o+1],R[o+4],R[o+7])||1;R[o+1]/=l;R[o+4]/=l;R[o+7]/=l;R[o+2]=R[o+3]*R[o+7]-R[o+6]*R[o+4];R[o+5]=R[o+6]*R[o+1]-R[o]*R[o+7];R[o+8]=R[o]*R[o+4]-R[o+3]*R[o+1];}
  /* where a rest-place point is now */
  at(b,p,q){const O=this.out,w=b*12;q=q||[0,0,0];q[0]=O[w]*p[0]+O[w+1]*p[1]+O[w+2]*p[2]+O[w+3];q[1]=O[w+4]*p[0]+O[w+5]*p[1]+O[w+6]*p[2]+O[w+7];q[2]=O[w+8]*p[0]+O[w+9]*p[1]+O[w+10]*p[2]+O[w+11];return q;}
}
