/* PET3D: real-time 3D pets for Survivor Wave. Joined from tools/survivor-overhaul/parts/pets3d by build.py: change the parts, not this file. How to use it: API.md */
(function(){
'use strict';
/* ---- small maths ---- x: the pet's left, y: up, z: where the nose points. The ground is y=0. */
const {sin,cos,abs,sqrt,min,max,PI,exp,floor,atan2,acos,round,pow,sign}=Math,TAU=PI*2;
const clamp=(x,a,b)=>x<a?a:x>b?b:x,mix=(a,b,t)=>a+(b-a)*t,sm=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);},hyp=(x,y,z)=>sqrt(x*x+y*y+z*z);
/* numbers that look random but are the same every time */
const rng=s=>{s=(s*2654435761>>>0)||1;return()=>{s^=s<<13;s>>>=0;s^=s>>>17;s^=s<<5;s>>>=0;return s/4294967296;};};
const h3=(i,j,k)=>{let n=Math.imul(i,374761393)+Math.imul(j,668265263)+Math.imul(k,1274126177)|0;n=Math.imul(n^n>>>13,1274126177);return((n^n>>>16)>>>0)/4294967296;};
function vnoise(x,y,z){const i=floor(x),j=floor(y),k=floor(z);let u=x-i,v=y-j,w=z-k;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);
  const a=mix(mix(h3(i,j,k),h3(i+1,j,k),u),mix(h3(i,j+1,k),h3(i+1,j+1,k),u),v),b=mix(mix(h3(i,j,k+1),h3(i+1,j,k+1),u),mix(h3(i,j+1,k+1),h3(i+1,j+1,k+1),u),v);return mix(a,b,w);}
const fbm=(x,y,z)=>vnoise(x,y,z)*.62+vnoise(x*2.1+7,y*2.1+3,z*2.1+5)*.38;
const hex=h=>[parseInt(h.slice(1,3),16)/255,parseInt(h.slice(3,5),16)/255,parseInt(h.slice(5,7),16)/255];
const HX={};const col=h=>HX[h]||(HX[h]=hex(h));
/* distance from p to the segment a-b; t (where along it) is left in SEG */
let SEG=0;function seg(px,py,pz,a,b){const x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],l=x*x+y*y+z*z;let t=l>0?((px-a[0])*x+(py-a[1])*y+(pz-a[2])*z)/l:0;t=clamp(t,0,1);SEG=t;return hyp(px-a[0]-x*t,py-a[1]-y*t,pz-a[2]-z*t);}

/* ---- sculpting: a list of soft shapes ----
   e: ellipsoid, c: tapered capsule from a to b (fx, fz flatten it sideways). op 1 carves instead of adding. k: how far it melts into what is already there. */
const TAGS=['torso','rump','neck','skull','muzzle','jaw','ear','legf','legh','pawf','pawh','tail','mane','muscle','wool','shell','wing','belly','brow','cheek'],TI={};TAGS.forEach((t,i)=>TI[t]=i);
const SD=26;
function rotm(rx,ry,rz){const a=cos(rx),b=sin(rx),c=cos(ry),d=sin(ry),e=cos(rz),f=sin(rz);/* Ry*Rx*Rz */return [c*e+d*b*f,-c*f+d*b*e,d*a,a*f,a*e,-b,-d*e+c*b*f,d*f+c*b*e,c*a];}
class Sculpt{
  constructor(){this.l=[];}
  add(s,o){s.k=o.k===undefined?.05:o.k;s.op=o.op||0;s.tag=TI[o.tag]||0;s.b=o.b;s.fur=o.fur===undefined?-1:o.fur;s.fl=o.fl||s.fl||[0,0,0];s.mo=o.mo||null;s.g=o.g||0;this.l.push(s);return s;}
  e(c,r,o){o=o||{};r=typeof r==='number'?[r,r,r]:r;const M=o.rot?rotm(o.rot[0],o.rot[1],o.rot[2]):null;
    return this.add({t:0,c,r,M:M?[M[0],M[3],M[6],M[1],M[4],M[7],M[2],M[5],M[8]]:[1,0,0,0,1,0,0,0,1],R:max(r[0],r[1],r[2])},o);}
  c(a,b,ra,rb,o){o=o||{};let y=[b[0]-a[0],b[1]-a[1],b[2]-a[2]];const h=hyp(y[0],y[1],y[2])||1e-4;y=[y[0]/h,y[1]/h,y[2]/h];let u=o.up||(abs(y[2])<.9?[0,0,1]:[0,1,0]);
    let q=u[0]*y[0]+u[1]*y[1]+u[2]*y[2],z=[u[0]-q*y[0],u[1]-q*y[1],u[2]-q*y[2]];q=hyp(z[0],z[1],z[2])||1;z=[z[0]/q,z[1]/q,z[2]/q];const x=[y[1]*z[2]-y[2]*z[1],y[2]*z[0]-y[0]*z[2],y[0]*z[1]-y[1]*z[0]];
    const fx=o.fx||1,fz=o.fz||1;return this.add({t:fx===1&&fz===1?1:2,c:a,r:[ra,rb,h],M:[x[0]/fx,x[1]/fx,x[2]/fx,y[0],y[1],y[2],z[0]/fz,z[1]/fz,z[2]/fz],fx,fz,R:h+max(ra,rb),fl:y.map(v=>v*.9)},o);}
  /* numbers only, for the fast loop */
  pack(){const n=this.l.length,D=new Float64Array(n*SD);this.l.forEach((s,i)=>{let o=i*SD;D[o]=s.t;D[o+1]=s.k;D[o+2]=s.op;D[o+3]=s.R;D[o+4]=s.c[0];D[o+5]=s.c[1];D[o+6]=s.c[2];for(let j=0;j<9;j++)D[o+7+j]=s.M[j];
      if(s.t===0){D[o+16]=1/s.r[0];D[o+17]=1/s.r[1];D[o+18]=1/s.r[2];D[o+19]=min(s.r[0],s.r[1],s.r[2]);}
      else{const h=s.r[2],ra=s.r[0],rb=s.r[1];let b=clamp((ra-rb)/h,-.98,.98);D[o+16]=ra;D[o+17]=rb;D[o+18]=h;D[o+19]=b;D[o+20]=sqrt(1-b*b);D[o+21]=1/(s.fx*s.fx);D[o+22]=1/(s.fz*s.fz);}});return D;}
}
/* distance to one shape */
function shp(D,o,x,y,z){const px=x-D[o+4],py=y-D[o+5],pz=z-D[o+6],X=D[o+7]*px+D[o+8]*py+D[o+9]*pz,Y=D[o+10]*px+D[o+11]*py+D[o+12]*pz,Z=D[o+13]*px+D[o+14]*py+D[o+15]*pz,t=D[o];
  if(t===0){const a=X*D[o+16],b=Y*D[o+17],c=Z*D[o+18],k0=sqrt(a*a+b*b+c*c);if(k0<1e-4)return -D[o+19];const u=a*D[o+16],v=b*D[o+17],w=c*D[o+18];return k0*(k0-1)/sqrt(u*u+v*v+w*w);}
  const l=sqrt(X*X+Z*Z),b=D[o+19],a=D[o+20],h=D[o+18],k=a*Y-b*l;let d,gl,gy;
  if(k<0){const q=sqrt(l*l+Y*Y);d=q-D[o+16];gl=q>1e-6?l/q:1;gy=q>1e-6?Y/q:0;}else if(k>a*h){const y1=Y-h,q=sqrt(l*l+y1*y1);d=q-D[o+17];gl=q>1e-6?l/q:1;gy=q>1e-6?y1/q:0;}else{d=l*a+Y*b-D[o+16];gl=a;gy=b;}
  if(t===1||l<1e-6)return d;const gx=X/l*gl,gz=Z/l*gl;return d/sqrt(gx*gx*D[o+21]+gy*gy+gz*gz*D[o+22]);}
/* distance to the whole body, using only the shapes in L[a..b) */
function fld(D,L,a,b,x,y,z){let d=1e3;for(let j=a;j<b;j++){const o=L[j],q0=shp(D,o,x,y,z),k=D[o+1];
    if(D[o+2]===0){const h=k-abs(d-q0);if(h>0)d=(d<q0?d:q0)-h*h/(4*k);else if(q0<d)d=q0;}
    else{const q=-q0,h=k-abs(d-q);if(h>0)d=(d>q?d:q)+h*h/(4*k);else if(q>d)d=q;}}return d;}

/* ---- from soft shapes to triangles ----
   A sparse grid of small blocks; only blocks the skin passes through are looked at, each with the few shapes that matter there.
   Every vertex is then pulled exactly onto the skin, and a second time onto the skin of the same body with full muscles,
   so growing is a plain blend between two sets of positions. */
const BL=4,B1=5,TQ=new Int32Array(1024),TD=new Float64Array(1024);
function mesher(S0,S1,h,opt){opt=opt||{};const D0=S0.pack(),two=!!S1,D1=two?S1.pack():D0,n=S0.l.length,lo=[1e9,1e9,1e9],hi=[-1e9,-1e9,-1e9];
  for(let i=0;i<n;i++)for(const S of two?[S0,S1]:[S0]){const s=S.l[i];if(s.op!==0)continue;
      if(s.t===0){for(let a=0;a<3;a++){const e=sqrt((s.M[a]*s.r[0])**2+(s.M[3+a]*s.r[1])**2+(s.M[6+a]*s.r[2])**2);lo[a]=min(lo[a],s.c[a]-e);hi[a]=max(hi[a],s.c[a]+e);}}
      else{const f=max(s.fx,s.fz,1);for(let a=0;a<3;a++){const p=s.c[a],q=p+s.M[3+a]*s.r[2];lo[a]=min(lo[a],p-s.r[0]*f,q-s.r[1]*f);hi[a]=max(hi[a],p+s.r[0]*f,q+s.r[1]*f);}}}
  const w=h*BL,org=lo.map(v=>v-h*2.3),sb=[0,1,2].map(a=>Math.ceil((hi[a]-lo[a]+h*4.6)/(w*2))),nb=sb.map(v=>v*2),map=new Int32Array(nb[0]*nb[1]*nb[2]).fill(-1),bk=[],LN=[],LW=[],st=[],sw=[],rs=w*1.7321,rb=w*.8661,wide=(opt.wide===undefined?.34:opt.wide);
  const A0=new Float64Array(n),A1=new Float64Array(n),big=[];let KM=.012;for(const s of S0.l)if(s.op===0)KM=max(KM,.012+s.k*.42);
  /* which shapes matter within r of a point: list -> out, true when the skin may pass here */
  const cull=(list,cx,cy,cz,r,out,wd)=>{let m=1e9,m1=1e9;for(let j=0;j<list.length;j++){const o=list[j],d=shp(D0,o,cx,cy,cz);A0[j]=d;if(D0[o+2]===0&&d<m)m=d;if(two){const e=shp(D1,o,cx,cy,cz);A1[j]=e;if(D1[o+2]===0&&e<m1)m1=e;}}
    if(m>r*1.25+KM)return false;for(let j=0;j<list.length;j++){const o=list[j],k=D0[o+1],a=A0[j],b=two?A1[j]:1e9;if(D0[o+2]!==0?min(a,b)<r*1.2+k+.02:(a<m+r*2.25+k+KM*.5||two&&b<m1+r*2.25+k+.05+KM*.5))out.push(o);if(wd&&D0[o+2]===0&&a<m+r*2+wide)wd.push(o);}return true;};
  const all=[];for(let i=0;i<n;i++)all.push(i*SD);
  for(let Z=0;Z<sb[2];Z++)for(let Y=0;Y<sb[1];Y++)for(let X=0;X<sb[0];X++){const cx=org[0]+(X+.5)*w*2,cy=org[1]+(Y+.5)*w*2,cz=org[2]+(Z+.5)*w*2;big.length=0;const bw=[];if(!cull(all,cx,cy,cz,rs,big,bw))continue;
    for(let c=0;c<8;c++){const x=X*2+(c&1),y=Y*2+(c>>1&1),z=Z*2+(c>>2),px=org[0]+(x+.5)*w,py=org[1]+(y+.5)*w,pz=org[2]+(z+.5)*w,s=LN.length;if(!cull(big,px,py,pz,rb,LN,null))continue;
      const d=fld(D0,LN,s,LN.length,px,py,pz);if(d<-rb*1.6-.02||d>rb*1.6+.02){LN.length=s;continue;}
      map[x+y*nb[0]+z*nb[0]*nb[1]]=bk.length/3;bk.push(x,y,z);st.push(s,LN.length);const e=LW.length;for(let j=0;j<bw.length;j++)LW.push(bw[j]);sw.push(e,LW.length);}}
  const NBK=bk.length/3,CB=BL*BL*BL,V=new Float64Array(B1*B1*B1),cells=new Int32Array(NBK*CB).fill(-1),edge=new Uint8Array(NBK*CB);let P=new Float32Array(3*24000),nv=0;const vb=[];const E=[0,0,0,0];
  const ed=(p,r,X,Y,Z,A)=>{if((p<0)!==(r<0)){const t=p/(p-r);if(A===0)X+=t;else if(A===1)Y+=t;else Z+=t;E[0]+=X;E[1]+=Y;E[2]+=Z;E[3]++;}};
  for(let q=0;q<NBK;q++){const a=st[q*2],b=st[q*2+1],ox=org[0]+bk[q*3]*w,oy=org[1]+bk[q*3+1]*w,oz=org[2]+bk[q*3+2]*w;let i=0,pos=0;
    for(let z=0;z<B1;z++)for(let y=0;y<B1;y++)for(let x=0;x<B1;x++){const d=fld(D0,LN,a,b,ox+x*h,oy+y*h,oz+z*h);V[i++]=d;if(d>=0)pos++;}
    if(pos===0||pos===i)continue;
    for(let z=0;z<BL;z++)for(let y=0;y<BL;y++)for(let x=0;x<BL;x++){const c=x+y*B1+z*B1*B1,v0=V[c],v1=V[c+1],v2=V[c+B1],v3=V[c+B1+1],v4=V[c+25],v5=V[c+26],v6=V[c+30],v7=V[c+31];
      const m=(v0<0?1:0)|(v1<0?2:0)|(v2<0?4:0)|(v3<0?8:0)|(v4<0?16:0)|(v5<0?32:0)|(v6<0?64:0)|(v7<0?128:0);if(m===0||m===255)continue;
      E[0]=E[1]=E[2]=E[3]=0;ed(v0,v1,0,0,0,0);ed(v2,v3,0,1,0,0);ed(v4,v5,0,0,1,0);ed(v6,v7,0,1,1,0);ed(v0,v2,0,0,0,1);ed(v1,v3,1,0,0,1);ed(v4,v6,0,0,1,1);ed(v5,v7,1,0,1,1);ed(v0,v4,0,0,0,2);ed(v1,v5,1,0,0,2);ed(v2,v6,0,1,0,2);ed(v3,v7,1,1,0,2);
      const id=x+y*BL+z*BL*BL,k=E[3];cells[q*CB+id]=nv;edge[q*CB+id]=((v0<0)!==(v1<0)?1:0)|((v0<0)!==(v2<0)?2:0)|((v0<0)!==(v4<0)?4:0)|(v0<0?8:0);
      if(nv*3+3>P.length){const g=new Float32Array(P.length*2);g.set(P);P=g;}P[nv*3]=ox+(x+E[0]/k)*h;P[nv*3+1]=oy+(y+E[1]/k)*h;P[nv*3+2]=oz+(z+E[2]/k)*h;vb.push(q);nv++;}}
  P=P.slice(0,nv*3);const vbk=Uint16Array.from(vb);
  const cell=(q,x,y,z)=>{if(x>=0&&y>=0&&z>=0)return cells[q*CB+x+y*BL+z*BL*BL];const X=bk[q*3]+(x<0?-1:0),Y=bk[q*3+1]+(y<0?-1:0),Z=bk[q*3+2]+(z<0?-1:0);if(X<0||Y<0||Z<0)return -1;const r=map[X+Y*nb[0]+Z*nb[0]*nb[1]];return r<0?-1:cells[r*CB+(x&3)+(y&3)*BL+(z&3)*BL*BL];};
  const I=[],dq=(i,j)=>{const x=P[i*3]-P[j*3],y=P[i*3+1]-P[j*3+1],z=P[i*3+2]-P[j*3+2];return x*x+y*y+z*z;},quad=(a,b,c,d,f)=>{if(a<0||b<0||c<0||d<0)return;if(dq(a,c)<dq(b,d)){if(f)I.push(a,b,c,a,c,d);else I.push(a,c,b,a,d,c);}else{if(f)I.push(a,b,d,b,c,d);else I.push(a,d,b,b,d,c);}};
  for(let q=0;q<NBK;q++)for(let z=0,i=q*CB;z<BL;z++)for(let y=0;y<BL;y++)for(let x=0;x<BL;x++,i++){const e=edge[i];if(!(e&7))continue;const f=!(e&8);
    if(e&1)quad(cell(q,x,y-1,z-1),cell(q,x,y,z-1),cell(q,x,y,z),cell(q,x,y-1,z),!f);if(e&2)quad(cell(q,x-1,y,z-1),cell(q,x-1,y,z),cell(q,x,y,z),cell(q,x,y,z-1),!f);if(e&4)quad(cell(q,x-1,y-1,z),cell(q,x,y-1,z),cell(q,x,y,z),cell(q,x-1,y,z),!f);}
  /* pull onto the skin and find the normals. Four probes on the corners of a small tetrahedron give height and slope together */
  const N=new Float32Array(nv*3),P1=two?new Float32Array(nv*3):P,N1=two?new Float32Array(nv*3):N,ao=new Float32Array(nv),cv=new Float32Array(nv),ao1=two?new Float32Array(nv):ao,cv1=two?new Float32Array(nv):cv,e=h*.40,R=opt.ao||[[.035,.9],[.08,.75],[.16,.55],[.30,.38]];
  const near=(D,s0,s1,x,y,z,sl)=>{let m=1e9,c=0;for(let j=s0;j<s1;j++){const o=LN[j],d=shp(D,o,x,y,z);TD[j-s0]=d;if(D[o+2]===0&&d<m)m=d;}const g=sl+2*abs(m)+.01;for(let j=s0;j<s1;j++){const o=LN[j],d=TD[j-s0];if(D[o+2]!==0?d<D[o+1]+g:d<m+D[o+1]+g)TQ[c++]=o;}return c;};
  const proj=(D,P,N,i,s0,s1,it)=>{const j=i*3;let x=P[j],y=P[j+1],z=P[j+2],gx=0,gy=1,gz=0,l=1;const c=near(D,s0,s1,x,y,z,h*2.4);for(let r=0;r<=it;r++){const a=fld(D,TQ,0,c,x+e,y-e,z-e),b=fld(D,TQ,0,c,x-e,y-e,z+e),k=fld(D,TQ,0,c,x-e,y+e,z-e),q=fld(D,TQ,0,c,x+e,y+e,z+e),d=(a+b+k+q)*.25;gx=(a-b-k+q)/(4*e);gy=(-a-b+k+q)/(4*e);gz=(-a+b-k+q)/(4*e);l=gx*gx+gy*gy+gz*gz;if(r<it){const m=clamp(d/max(l,.3),-h*3,h*3);x-=gx*m;y-=gy*m;z-=gz*m;}}
    l=sqrt(l)||1;P[j]=x;P[j+1]=y;P[j+2]=z;N[j]=gx/l;N[j+1]=gy/l;N[j+2]=gz/l;return c;};
  const nr=R.length,OC=new Float64Array(nr);let to=0;for(const r of R)to+=r[1];
  /* soft occlusion, and how hollow or proud the spot is */
  const shade=(D,P,N,ao,cv,i,c,wa,wb,first)=>{const j=i*3,x=P[j],y=P[j+1],z=P[j+2],u=N[j],v=N[j+1],w=N[j+2],n=wb-wa;for(let k=0;k<n;k++)TD[k]=shp(D,LW[wa+k],x,y,z);let oc=0;for(let r=0;r<nr;r++){const g=R[r][0];if(r<2||first){let m=1e9;for(let k=0;k<n;k++)if(TD[k]<g*2){const d=shp(D,LW[wa+k],x+u*g,y+v*g,z+w*g);if(d<m)m=d;}OC[r]=clamp((g-m)/g,0,1)*R[r][1];}oc+=OC[r];}
    if(opt.ground!==false){const g=y+v*.14;oc+=clamp(1-g/.22,0,1)*max(0,-v)*.5;}ao[i]=clamp(1-oc/to*1.25,0,1);const q=h*2.2,dd=fld(D,TQ,0,c,x+u*q,y+v*q,z+w*q);cv[i]=clamp((q-dd)/q*2,-1,1);};
  for(let i=0;i<nv;i++){const q=vbk[i],a=st[q*2],b=st[q*2+1],wa=sw[q*2],wb=sw[q*2+1],j=i*3;let c=proj(D0,P,N,i,a,b,1);shade(D0,P,N,ao,cv,i,c,wa,wb,true);if(two){P1[j]=P[j];P1[j+1]=P[j+1];P1[j+2]=P[j+2];c=proj(D1,P1,N1,i,a,b,2);shade(D1,P1,N1,ao1,cv1,i,c,wa,wb,false);}}
  return {nv,P,N,P1,N1,ao,cv,ao1,cv1,I:nv<65536?Uint16Array.from(I):Uint32Array.from(I),D0,D1,LN,st,vbk,S:S0,h};}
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
/* ---- the sixteen lines: proportions, coat, extras ----
   Every list has five numbers, one per stage: baby, young, grown, strong, champion. Sizes are in units; a grown dog's back is about .8 high. */
const LINES={};
/* a plain friendly dog; every breed starts from this and changes what makes it itself */
function dogShape(st,x){const p=a=>Array.isArray(a)?a[st-1]:a;const o={
  /* growing is the loudest thing: each stage a clear jump, the champion a wall of shoulders and chest over a small waist and slim wrists */
  TY:p([.265,.395,.560,.690,.815]),TR:p([.158,.172,.205,.250,.305]),TW:p([.158,.158,.186,.252,.345]),TL:p([.285,.405,.580,.690,.780]),
  waist:p([1.04,.95,.86,.70,.58]),rw:p([.98,.94,.88,.68,.54]),tum:p([1.15,.6,.12,0,0]),chUp:p([.004,.012,.026,.055,.090]),
  sx:p([.096,.102,.126,.176,.246]),hx:p([.094,.100,.118,.156,.198]),EL:p([.150,.245,.365,.455,.530]),WR:p([.066,.090,.118,.146,.172]),KN:p([.165,.262,.395,.478,.545]),HK:p([.088,.150,.225,.272,.308]),
  PW:p([.068,.074,.084,.106,.134]),PH:p([.064,.070,.080,.098,.120]),LR:p([.054,.054,.063,.086,.118]),th:p([1,1,1.02,.96,.88]),
  NL:p([.080,.135,.210,.262,.310]),NA:p([.62,.58,.56,.48,.40]),N0:p([.122,.120,.140,.186,.232]),N1:p([.113,.110,.123,.152,.180]),
  HR:p([.218,.224,.234,.250,.266]),hUp:.46,hFw:.36,kb:p([.13,.12,.12,.125,.13]),mk:p([.05,.04,.026,.020,.018]),
  m0:p([0,.05,.45,.95,1.40]),m1:p([.15,.40,.90,1.40,1.90]),
  res:p([.0185,.019,.0205,.0225,.0250]),fB:.030,fH:.020,fL:.016,fP:.010,fC:.050,fN:.040,fT:.050,fE:.020,ruff:0,bib:0,fea:0,gape:.62,
  head:{w:.94,h:.88,d:.95,cy:.04,brow:.40,browx:.36,browy:.34,browz:.50,ck:.46,ckx:.50,cky:-.22,ckz:.30,my:-.28,mz:.60,ml:p([.34,.48,.62,.66,.68]),mw:p([.40,.42,.45,.48,.50]),mh:p([.25,.27,.30,.32,.33]),br:p([.10,.12,.14,.14,.14]),b0:.36,mk:.24,flew:.20,jw:.29,jb:.03,chin:.17,
    eye:{r:p([.300,.275,.235,.222,.215]),x:p([.42,.41,.39,.385,.38]),y:p([.06,.09,.12,.13,.13]),out:.20,tip:.04,deep:.60,iris:.86,pupil:.54,up:p([.78,.74,.66,.62,.60]),lo:-.80,shut:-.30,tilt:p([-.12,-.08,-.02,.06,.09]),au:.20,as:-.22,al:.10},
    nose:{w:p([.150,.155,.165,.170,.172])}},
  ear:{x:.72,y:.44,z:-.14,d:[.80,-.46,-.06],L:1.05,W:.34,w0:.72,w1:.72,f:.34,n:[.46,.90,0],rr:.52,rt:.20,rp:.06},
  tail:{L:p([.24,.38,.56,.62,.66]),r:p([.034,.032,.034,.042,.050]),a:.10,b:.35,rp:.45,rc:.18},rest:{jaw:0}};
  const mrg=(a,b)=>{for(const k in b){const v=b[k];if(v&&typeof v==='object'&&!Array.isArray(v)&&a[k]&&typeof a[k]==='object')mrg(a[k],v);else a[k]=Array.isArray(v)&&v.length===5?v[st-1]:v;}};if(x)mrg(o,typeof x==='function'?x(st,p,o):x);if(o.low){const r0=o.TY,l=max(.02,r0-o.TR);o.TY=o.TR+l*o.low;const r=o.TY/r0;o.EL*=r*mix(.86,1,o.low);o.KN*=r*mix(.92,1,o.low);o.HK*=r*mix(.9,1,o.low);o.WR=max(o.PW*1.02,o.WR*r);}return o;}
/* nose, mouth, claws, collar: the same for most animals */
function faceParts(P,o,k,S0,S1,st,x){x=x||{};noseMesh(P,o,k.nose||'#17120f');tongueMesh(P,o);teeth(P,o);if(k.claw)claws(P,o,k.claw);if(k.wh)whiskers(P,o,k.wh[0],k.wh[1],k.wh[2]);if(k.collar!==0)neckwear(P,o,k,S0,S1,st);}
function neckwear(P,o,k,S0,S1,st){const u=o.N1;
  if(st===5){const F=collar(P,o,S0,S1,Object.assign({h:u*.62,at:.30,t:u*.17,gap:o.fN*.34,c:'#ffc531',edge:'#ffe58a',m:[.80,.72,.05]},k.col5||{}));badge(P,o,F,{k:'star',r:u*.36,c:'#ffd84a',m:[.88,.75,.05],mid:1,th:.26});P.ball(add(F.mid,F.out,u*.13),u*.115,col(k.gem||'#3f8cff'),[.95,.10,.5],F.bone,12);return;}
  const F=collar(P,o,S0,S1,Object.assign({h:u*[.34,.33,.32,.36][st-1],t:u*.15,gap:o.fN*.62,c:k.collar||'#d8363f',m:[.42,0,.12]},k.colr||{}));badge(P,o,F,{k:k.tag||'bone',r:u*[.36,.33,.32,.33][st-1],c:'#ffce45',m:[.85,.65,.05]});}
/* soft helpers for painting */
const rgbm=(c,k)=>[c[0]*k,c[1]*k,c[2]*k];

/* where on the animal is this dot? az, el: like longitude and latitude on the head, 0,0 straight ahead, right side counted as left */
const ZN={};function zone(v,o){const m=v.m,C=o.C,R=o.HR,z=ZN;z.sx=(v.x-C[0])/R;z.hx=abs(z.sx);z.hy=(v.y-C[1])/R;z.hz=(v.z-C[2])/R;z.az=atan2(z.hx,z.hz);z.el=atan2(z.hy,sqrt(z.hx*z.hx+z.hz*z.hz));z.u=(v.y-o.TY)/o.TR;z.head=m[TI.skull]+m[TI.brow]+m[TI.cheek];z.mz=m[TI.muzzle]+m[TI.jaw];z.face=z.head+z.mz;z.paw=m[TI.pawf]+m[TI.pawh];
  z.leg=min(1,m[TI.legf]+m[TI.legh]+z.paw+m[TI.muscle]*sm(-.55,-1.0,z.u));z.neck=m[TI.neck];z.ear=m[TI.ear];z.tail=m[TI.tail];z.mane=m[TI.mane];z.belly=m[TI.belly];z.body=max(0,1-z.face-z.leg-z.ear-z.tail-z.mane);z.ax=abs(v.x);return z;}
/* how far along the tail, 0..1 */
function tailT(v,o){let b=9,t=0;for(let i=0;i<6;i++){const d=seg(v.x,v.y,v.z,o.TP[i],o.TP[i+1]);if(d<b){b=d;t=(i+SEG)/6;}}return t;}
/* brush strokes on the head: [az0,el0,az1,el1,r0,r1] in radians; returns how deep inside the nearest one, in units */
function strokes(L,az,el,R){let b=-1;for(const s of L){const dx=s[2]-s[0],dy=s[3]-s[1],l=dx*dx+dy*dy||1,t=clamp(((az-s[0])*dx+(el-s[1])*dy)/l,0,1),d=mix(s[4],s[5],t)-hypot2(az-s[0]-dx*t,el-s[1]-dy*t);if(d>b)b=d;}return b*R;}
/* spots: strewn over the skin with a wanted distance between them (space: 0 = none here). near(x,y,z) gives the distance to the closest, IX its number */
let IX=-1;function scatter(M,space,seed){const r=rng(seed),n=M.nv,P=M.P,C=.16,H=new Map(),pts=[],key=(a,b,c)=>(a+64)*16384+(b+64)*128+(c+64);const near=(x,y,z)=>{let b=9,k=-1;const i=floor(x/C),j=floor(y/C),l=floor(z/C);for(let a=-1;a<2;a++)for(let c=-1;c<2;c++)for(let e=-1;e<2;e++){const q=H.get(key(i+a,j+c,l+e));if(q)for(const w of q){const p=pts[w],d=hyp(p[0]-x,p[1]-y,p[2]-z);if(d<b){b=d;k=w;}}}IX=k;return b;};
  for(let t=0;t<n*1.2;t++){const i=floor(r()*n)*3,x=P[i],y=P[i+1],z=P[i+2],s=space(x,y,z,i/3);if(!s||near(x,y,z)<s*(.85+.3*r()))continue;const k=key(floor(x/C),floor(y/C),floor(z/C));let q=H.get(k);if(!q)H.set(k,q=[]);q.push(pts.length);pts.push([x,y,z,r(),r()]);}return {near,pts};}
const blot=(v,f,s)=>(fbm(v.x*f+s,v.y*f+s*1.7,v.z*f+s*.6)-.5);
const inEar=(v,c,z,dk)=>{if(v.ein<.02){const k=sm(.016,.002,v.ein);v.fur*=mix(1,.35,k);return mixc(c,dk||col('#e9a99b'),k*.85);}return c;};

/* Biscuit: golden retriever */
LINES.golden={shape:st=>dogShape(st,(s,p)=>({head:{flew:.08},ear:{y:.50,L:.92},fB:p([.045,.048,.052,.050,.048]),fM:p([.03,.034,.036,.030,.028]),fC:p([.06,.08,.13,.14,.15]),fN:p([.050,.062,.085,.090,.095]),fT:p([.06,.11,.19,.20,.21]),fE:p([.030,.042,.062,.068,.070]),fL:.022,fea:p([0,.55,1,1.05,1.1]),bib:p([0,.07,.115,.135,.155]),
    tail:{shape:u=>mix(1.05,.75,u)+.30*sin(u*PI),fur:u=>.55+.45*sin(min(1,u*1.05)*PI),flop:-.35},pant:1,gait:s<3?'bounce':'gallop',rest:{jaw:p([.10,.16,.26,.30,.32])}})),
  look:()=>({nose:'#1a1412',claw:'#4a3527',collar:'#d8363f',ir:'#5b3216',ir2:'#c07a35',lid:'#d09a55',spec:.12,shine:12}),
  parts:faceParts,
  paint(st,o){const base=col('#dc9a48'),top=col('#cf8636'),lt=col('#f4d9a2'),ear=col('#b9702c'),mz=col('#eec27c'),paw=col('#f0cd90'),C=o.C,R=o.HR;return v=>{const m=v.m,hy=(v.y-C[1])/R,hz=(v.z-C[2])/R,hx=abs(v.x-C[0])/R;
    let c=mixc(base,top,sm(.1,.8,v.ny)*(m[TI.torso]+m[TI.rump]+m[TI.neck]));const under=sm(.15,-.65,v.ny)*(m[TI.torso]+m[TI.rump])+m[TI.belly]*.92+m[TI.neck]*sm(.1,.75,v.nz)*.75;c=mixc(c,lt,clamp(under,0,1));
    c=mixc(c,lt,clamp(m[TI.tail]*sm(.3,-.6,v.ny)*.9+(m[TI.legh]+m[TI.legf])*sm(.05,-.7,v.nz)*.85*(o.fea?1:0),0,1));c=mixc(c,paw,clamp((m[TI.pawf]+m[TI.pawh])*.75,0,1));c=mixc(c,mz,clamp((m[TI.muzzle]+m[TI.jaw])*.85,0,.85));
    const br=sm(.30,.10,hypot2(hx-.36,hy-.42))*(m[TI.skull]+m[TI.brow]);c=mixc(c,lt,clamp(br*.45,0,1));c=mixc(c,ear,clamp(m[TI.ear]*.95,0,1));
    v.a=c;v.b=c;v.f=-1;faceFur(v,o,hx,hy,hz);collarFur(v,o);};}};
const hypot2=(a,b)=>sqrt(a*a+b*b);
/* short hair round eyes, nose and lips */
function faceFur(v,o,hx,hy,hz){for(const e of o.eyes||[]){const d=hyp(v.x-e.c[0],v.y-e.c[1],v.z-e.c[2])/e.r;v.fur*=sm(1.0,1.75,d);}if(o.nose){const w=o.head.nose.w*o.HR,d=hyp(v.x-o.nose[0],v.y-o.nose[1],v.z-o.nose[2]);v.fur*=sm(w*.9,w*1.7,d);}if(v.lip<.05)v.fur*=sm(.012,.05,v.lip);}
/* the collar presses the hair down */
function collarFur(v,o){const c=o.col;if(!c)return;const h=(v.x-c.c[0])*c.ax[0]+(v.y-c.c[1])*c.ax[1]+(v.z-c.c[2])*c.ax[2],m=v.m,n=m[TI.neck]+m[TI.torso]+m[TI.belly]+m[TI.muscle]+m[TI.mane];if(n>.3)v.fur*=mix(1,.30,n*sm(c.h*1.0,c.h*.5,abs(h)));}

/* upright ears */
const earUp=(p,x)=>Object.assign({x:.50,y:.70,z:-.12,d:[.17,1,-.04],L:p([.66,.84,.94,.92,.90]),W:p([.30,.29,.28,.28,.28]),w0:1.10,w1:.22,f:.42,n:[.22,0,1],hol:.44,rr:0,rt:0,rp:0,tx:0,ty:0},x||{});

/* Duke: German shepherd */
LINES.shep={shape:st=>dogShape(st,(s,p)=>({pant:1,gait:s<3?'bounce':'gallop',chUp:p([.006,.020,.042,.075,.108]),TL:p([.285,.415,.61,.72,.81]),head:{w:.90,h:.84,ml:p([.38,.56,.76,.80,.82]),mw:p([.37,.38,.41,.45,.47]),mh:p([.23,.25,.27,.30,.31]),flew:.05,br:.16,nose:{w:p([.14,.145,.155,.16,.165])}},
    ear:earUp(p,s===1?{rr:.35,rt:.95,d:[.45,.9,-.04]}:s===2?{rt:.12}:{}),fB:p([.045,.046,.046,.044,.042]),fM:p([.03,.03,.03,.026,.024]),fC:p([.05,.07,.10,.11,.12]),fN:p([.05,.065,.095,.10,.11]),fT:p([.05,.08,.13,.14,.15]),fE:.016,bib:p([0,.05,.095,.11,.125]),fea:p([0,.3,.55,.55,.55]),tail:{L:p([.24,.40,.60,.68,.72]),a:-.35,b:.5,rp:p([.35,-.05,-.35,-.30,-.25]),rc:p([.2,.4,.6,.7,.8]),shape:u=>mix(1.05,.7,u)+.32*sin(u*PI)},rest:{jaw:p([.10,.14,.20,.22,.24])}})),
  look:()=>({nose:'#17120f',claw:'#2a2220',collar:'#2f6fd0',tag:'round',ir:'#5a3316',ir2:'#b8752f',lid:'#3a2c26',spec:.12,shine:13}),parts:faceParts,
  paint(st,o){const tan=col('#c98a4e'),red=col('#b5703a'),lt=col('#ead0a4'),bk=col('#2a2322'),gz=col('#6d533f');return v=>{const z=zone(v,o),n=blot(v,7,3)*.35;let c=mixc(tan,lt,clamp(z.belly*.8+z.body*sm(-.1,-.8,v.ny)*.7,0,1));
    const sad=sm(p1(st),p1(st)+.45,z.u+n+.25*v.ny)*z.body;c=mixc(c,bk,clamp(sad*(1-z.belly),0,1));c=mixc(c,red,z.leg*.25);c=mixc(c,bk,clamp(z.tail*sm(-.35,.25,v.ny+n)*.9+z.tail*sm(.75,.95,tailT(v,o)),0,1));c=mixc(c,lt,z.paw*.35);
    const top=z.head*sm(.25,.75,z.el+n*.5);c=mixc(c,gz,top*.75);c=mixc(c,bk,clamp(z.mz*sm(st<3?-.40:-.62,.30,z.hz-1.02+.5*(z.hy+.28))*.95+z.head*sm(.42,.18,hypot2(z.hx-.20,(z.hy+.02)*.8))*.75,0,.95));c=mixc(c,lt,z.head*sm(.70,1.05,z.az)*sm(.05,-.35,z.el)*.65);c=mixc(c,lt,z.head*sm(.13,.05,hypot2(z.az-.42,z.el-.50))*.55);
    c=mixc(c,bk,z.ear*.85);c=inEar(v,c,z,col('#c79a82'));v.a=v.b=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};
const p1=st=>[-.15,-.05,-.02,-.02,-.02][st-1];

/* Koda: husky, then a big friendly wolf */
LINES.husky={shape:st=>dogShape(st,(s,p)=>({pant:s<4?1:0,roar:p([0,0,1.35,1.50,1.60]),gait:s<3?'bounce':'gallop',TW:p([.162,.164,.196,.268,.362]),head:{w:.96,h:.86,ck:.48,ckf:1.5,ml:p([.32,.46,.60,.70,.74]),mw:p([.37,.38,.42,.46,.48]),mh:p([.23,.25,.27,.30,.31]),flew:.04,br:.13,eye:{tilt:p([-.04,.02,.08,.12,.13])}},
    ear:earUp(p,{L:p([.52,.62,.64,.66,.66]),W:.29,x:.52}),fB:p([.055,.060,.075,.085,.092]),fM:p([.036,.040,.046,.046,.046]),fC:p([.07,.10,.14,.17,.19]),fN:p([.06,.08,.11,.15,.17]),fH:p([.02,.022,.026,.034,.038]),fT:p([.07,.12,.18,.20,.22]),fE:.024,ruff:p([0,0,.10,.17,.20]),bib:p([0,.06,.11,.14,.16]),fea:p([0,.3,.6,.8,.9]),
    tail:{L:p([.26,.42,.60,.68,.74]),a:.5,b:.4,rp:p([.65,.60,.55,-.40,-.40]),rc:p([1.6,2.6,3.3,.9,.8]),shape:u=>mix(1.1,.8,u)+.45*sin(u*PI)},rest:{jaw:p([.08,.14,.18,.05,.05])},smile:p([.12,.12,.2,.35,.4])})),
  look:()=>({nose:'#17130f',claw:'#3a3432',collar:'#e2703a',tag:'star',ir:'#2f7fd6',ir2:'#8fd4ff',lid:'#cfd3da',spec:.12,shine:12}),parts:faceParts,
  paint(st,o){const wolf=st>3,g=col(wolf?'#7b8089':'#6c737e'),dk=col(wolf?'#4a4d57':'#3f444f'),w=col('#f6f6f4'),wm=col(wolf?'#b8ab9c':'#aab0b8');return v=>{const z=zone(v,o),n=blot(v,6,5)*.5;const top=sm(-.30,.10,z.u*.55+n*.6+v.ny*.55);let c=mixc(w,g,z.body*top*(1-z.belly));c=mixc(c,dk,z.body*sm(.45,.95,z.u*.5+v.ny*.6+n)*(1-z.belly)*.85);c=mixc(c,wm,z.body*top*(1-top)*1.6);
    c=mixc(c,g,z.leg*sm(.35,.9,(v.y/o.TY)*1.1+n)*sm(-.2,.5,v.nx*sign(v.x))*.85);const t=z.tail?tailT(v,o):0;c=mixc(c,g,z.tail*sm(-.1,.5,v.ny+n)*(1-t*.3));c=mixc(c,w,z.tail*sm(.35,-.25,v.ny+n));
    /* the mask: a dark cap with a point down to the nose, white brows, cheeks and muzzle */
    const lim=mix(.18,.46,sm(.10,.42,z.az))-.42*sm(.75,1.35,z.az)+n*.12,cap=sm(-.05,.05,z.el-lim)*z.head;c=mixc(c,w,z.face);c=mixc(c,dk,clamp(cap,0,1)*.92);c=mixc(c,w,z.head*sm(.15,.10,hypot2((z.az-.40)*1.1,z.el-.50)));c=mixc(c,dk,(z.head+z.mz)*sm(.085,.045,z.hx)*sm(-.12,.0,z.hy)*sm(.3,.7,z.hz)*.75);
    c=mixc(c,dk,z.ear*.9);c=inEar(v,c,z,col('#f0d3c8'));v.a=v.b=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Tank: rottweiler */
LINES.rott={shape:st=>dogShape(st,(s,p)=>({pant:1,mus:1.06,gait:s<3?'bounce':s<5?'gallop':'trot',TW:p([.168,.172,.205,.285,.385]),TR:p([.162,.178,.214,.262,.318]),LR:p([.057,.059,.069,.094,.128]),PW:p([.071,.079,.092,.116,.146]),N0:p([.126,.126,.155,.205,.255]),N1:p([.116,.116,.136,.168,.198]),HR:p([.222,.230,.244,.262,.280]),head:{w:1.02,h:.86,d:.96,ck:.52,ml:p([.28,.40,.50,.54,.55]),mw:p([.42,.45,.51,.55,.57]),mh:p([.26,.29,.33,.36,.37]),b0:.40,flew:.26,jw:.33,br:.13,nose:{w:p([.155,.165,.18,.19,.19])},eye:{r:p([.30,.27,.215,.20,.195])}},
    ear:{x:.66,y:.62,z:-.06,d:[.86,-.32,.22],L:p([.62,.66,.66,.64,.62]),W:.31,w0:.85,w1:.55,f:.30,n:[.35,.93,.15],rr:.55,rt:.35,rp:0},fB:.013,fM:.012,fH:.010,fL:.010,fC:.016,fN:.015,fT:.012,fE:.010,tail:{L:p([.16,.22,.28,.30,.32]),r:p([.030,.030,.036,.042,.048]),a:.3,b:.3},rest:{jaw:p([.08,.12,.18,.22,.24])}})),
  look:()=>({nose:'#120e0d',claw:'#191413',collar:'#e8a020',ir:'#4a2812',ir2:'#a9652b',lid:'#241e1f',spec:.15,shine:14}),parts:faceParts,
  paint(st,o){const b=col('#252124'),t=col('#b8682c'),t2=col('#cf8543');return v=>{const z=zone(v,o),n=blot(v,9,2)*.10;let c=b;let k=0;
    k=max(k,z.mz*sm(-.02,-.14,z.hy-.10+n)*sm(-.05,.02,1.35+o.head.ml-z.hz)*.98);k=max(k,z.head*sm(.12,.09,hypot2(z.az-.40,z.el-.47)));k=max(k,z.face*sm(.60,.85,z.az)*sm(1.25,1.05,z.az)*sm(-.22,-.34,z.el));
    const ch=hypot2((z.ax-o.TW*.40)/(o.TW*.42),(v.y-o.TY-o.chUp+o.TR*.15)/(o.TR*.46));k=max(k,sm(1.05,.85,ch+n*3)*sm(.2,.6,v.nz)*(z.belly+z.body)*sm(.6,.9,v.z/(o.TL*.5)));k=max(k,z.leg*sm(.56,.44,v.y/o.EL+n*2)*(.35+.65*sm(-.3,.3,v.nz+.35)));k=max(k,z.paw*.95);k=max(k,z.body*sm(-.35,-.75,v.ny)*sm(0,-.6,v.z/(o.TL*.5))*.0);
    c=mixc(c,mixc(t,t2,z.paw),clamp(k,0,1));c=inEar(v,c,z,b);v.a=v.b=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Meatball: bulldog */
LINES.bull={shape:st=>dogShape(st,(s,p)=>({pant:1,low:p([.62,.52,.50,.50,.52]),gait:s<3?'bounce':'trot',TW:p([.182,.195,.245,.330,.430]),TR:p([.165,.182,.220,.268,.325]),TL:p([.28,.39,.50,.58,.66]),waist:p([1.0,.92,.84,.72,.62]),sx:p([.112,.128,.172,.236,.312]),hx:p([.10,.11,.132,.172,.215]),LR:p([.060,.064,.078,.104,.138]),PW:p([.072,.080,.098,.122,.152]),NL:p([.07,.10,.13,.17,.21]),NA:p([.62,.66,.62,.52,.44]),N0:p([.13,.14,.18,.235,.285]),N1:p([.12,.13,.165,.205,.235]),HR:p([.232,.248,.272,.292,.312]),
    head:{w:1.10,h:.80,d:.88,brow:.46,browy:.36,ck:.48,ckx:.56,cky:-.26,ml:p([.10,.13,.17,.18,.18]),mw:p([.46,.50,.55,.58,.59]),mh:p([.26,.29,.33,.35,.36]),b0:.40,br:.10,flew:p([.22,.26,.32,.34,.34]),jw:.42,jb:-.05,chin:.22,cw:.62,smile:.05,tw:.75,eye:{r:p([.30,.265,.215,.20,.195]),x:.47,y:.14,out:.22},nose:{w:p([.17,.18,.20,.21,.21]),y:.30},nup:.25},
    ear:{x:.66,y:.62,z:-.10,d:[.80,.42,-.10],L:p([.52,.50,.46,.44,.42]),W:.25,w0:1,w1:.6,f:.34,n:[-.3,.5,.8],rr:.55,rt:.9,rp:.1},fB:.013,fM:.012,fH:.011,fL:.011,fC:.016,fN:.016,fT:.012,fE:.010,tail:{L:.10,r:p([.030,.034,.044,.050,.056]),a:.2,b:.2,rp:.2,rc:0},rest:{jaw:p([.10,.18,.22,.24,.26])},flexH:1.45})),
  look:()=>({nose:'#1d1617',claw:'#5b4a42',collar:'#c8323c',tag:'round',ir:'#50301a',ir2:'#ae7338',lid:'#d9b79a',lip:'#3a2526',spec:.16,shine:18,colr:{at:.30}}),parts:faceParts,
  paint(st,o){const w=col('#f7efe4'),br=col('#b07a4a'),dk=col('#6d4427'),pk=col('#efc4b4');return v=>{const z=zone(v,o),n=blot(v,8,4)*.5;let c=w,k=0;/* patch over the left eye and ear, saddle, rump */if(v.x>0)k=max(k,z.head*sm(.62,.50,hypot2(z.az-.62,(z.el-.30)*.9)+n*.4));k=max(k,z.ear*(v.x>0?1:.0));if(v.x<0)k=max(k,z.ear*.9+z.head*sm(.35,.25,hypot2(z.az-1.1,z.el-.75)));
    k=max(k,z.body*sm(1.05,.85,hyp((v.z+o.TL*.10)/(o.TL*.44),(z.u-.55)/1.15,(v.x-o.TW*.45)/(o.TW*1.05))+n*.7));k=max(k,(z.body+z.tail)*sm(1.0,.8,hyp((v.z+o.TL*.52)/(o.TL*.20),(z.u-.45)/.8,(v.x+o.TW*.25)/(o.TW*.9))+n*.6));k=clamp(k,0,1);
    const st_=sin((v.z*1.0+v.y*.55+blot(v,5,9)*.35)*78)*.5+.5;c=mixc(w,mixc(br,dk,sm(.35,.75,st_)*.75),k);c=mixc(c,pk,(1-k)*clamp(z.mz*.35+z.belly*.15,0,1));c=inEar(v,c,z,pk);v.a=v.b=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Noodle: dachshund, longer and longer */
LINES.dach={shape:st=>dogShape(st,(s,p)=>({pant:1,low:p([.55,.34,.30,.32,.35]),gait:s<3?'bounce':'gallop',TL:p([.42,.68,1.02,1.28,1.52]),TW:p([.148,.144,.166,.224,.300]),TR:p([.150,.156,.182,.222,.268]),waist:p([1.0,.94,.88,.78,.70]),rw:p([.98,.95,.92,.80,.70]),chUp:p([.004,.010,.022,.045,.075]),LR:p([.052,.052,.060,.082,.112]),PW:p([.066,.070,.082,.104,.132]),PH:p([.062,.066,.076,.096,.118]),NL:p([.085,.135,.190,.230,.265]),HR:p([.212,.210,.218,.234,.250]),
    head:{w:.88,h:.84,d:1.0,ck:.42,ml:p([.42,.66,.86,.92,.94]),mw:p([.35,.35,.37,.41,.43]),mh:p([.22,.23,.25,.28,.29]),b0:.33,br:p([.12,.15,.17,.17,.17]),flew:.04,jw:.24,chin:.13,nose:{w:p([.14,.145,.155,.165,.17])}},ear:{x:.74,y:.42,z:-.16,d:[.78,-.52,-.04],L:p([1.10,1.30,1.40,1.36,1.32]),W:.37,w0:.62,w1:.80,f:.30,rr:.50,rt:.20},
    fB:.014,fM:.013,fH:.011,fL:.011,fC:.018,fN:.016,fT:.012,fE:.014,tail:{L:p([.26,.44,.58,.66,.72]),r:p([.026,.026,.030,.038,.044]),a:.15,b:.5,rp:.45,rc:.35},flexH:p([1.7,2.0,2.2,2.25,2.3]),rest:{jaw:p([.08,.12,.18,.22,.24])}})),
  look:()=>({nose:'#15100e',claw:'#241815',collar:'#38a852',ir:'#4a2812',ir2:'#b06a2c',lid:'#7a3f1f',spec:.10,shine:14}),parts:faceParts,
  paint(st,o){const a=col('#97491f'),d=col('#6e2f14'),l=col('#c77d45');return v=>{const z=zone(v,o);let c=mixc(a,d,clamp(z.body*sm(.2,.95,v.ny)*.7+z.tail*.35+z.head*sm(.5,1.1,z.el)*.45,0,1));c=mixc(c,l,clamp(z.belly*.75+z.body*sm(-.2,-.8,v.ny)*.6+z.paw*.55+z.mz*sm(.05,-.3,z.hy+.10)*.55+z.leg*sm(.1,-.6,v.nx*sign(v.x))*.3,0,1));c=mixc(c,d,z.ear*.8);v.a=v.b=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Domino: dalmatian */
LINES.dal={shape:st=>dogShape(st,(s,p)=>({pant:1,gait:s<3?'bounce':'gallop',TW:p([.155,.152,.176,.242,.332]),NL:p([.085,.145,.230,.280,.325]),N0:p([.118,.114,.130,.176,.224]),N1:p([.110,.104,.112,.142,.172]),head:{w:.90,h:.84,ml:p([.36,.52,.68,.72,.74]),mw:p([.37,.39,.42,.46,.48]),flew:.14},ear:{x:.72,y:.50,z:-.12,L:p([.90,.98,1.0,.98,.96]),W:.33,w0:.70,w1:.60,f:.28},fB:.013,fM:.012,fH:.010,fL:.010,fC:.015,fN:.014,fT:.012,fE:.012,tail:{L:p([.28,.46,.64,.72,.78]),r:p([.026,.025,.028,.036,.042]),b:.6,rc:.5}})),
  look:()=>({nose:'#15110f',claw:'#2a2422',collar:'#d8232f',tag:'round',ir:'#4a2c16',ir2:'#b57a3a',lid:'#e9e4dc',spec:.16,shine:18,fuzz:.006}),parts:faceParts,
  paint(st,o,k,M){const w=col('#fbfaf6'),b=col('#231f24'),pk=col('#f2d2c6'),S=o.TR/.205,few=st===1?1.25:1,sp=scatter(M,(x,y,z)=>{const h=hyp(x-o.C[0],y-o.C[1],z-o.C[2])<o.HR*1.5;return (h?.085*sqrt(S):y<o.EL*.8?.075*S:.112*S)*few;},11);return v=>{const z=zone(v,o),d=sp.near(v.x,v.y,v.z),p=sp.pts[IX]||[0,0,0,.5,.5];const small=clamp(z.face+z.leg*.8,0,1),r=mix(.044*S,.024*sqrt(S),small)*(.55+.75*p[3]);v.f=r-d+blot(v,20,p[4]*9)*.016;if(z.mz>.5&&z.hz>.95)v.f=min(v.f,-.004);if(z.ear>.35)v.f=max(v.f,(z.ear-.45)*.08+blot(v,14,2)*.03);v.a=mixc(w,pk,clamp(z.mz*.25+z.belly*.10,0,1));v.b=b;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Waffles: corgi */
LINES.corgi={shape:st=>dogShape(st,(s,p)=>({pant:1,low:p([.55,.40,.36,.37,.40]),gait:s<3?'bounce':'gallop',TL:p([.33,.50,.70,.82,.94]),TW:p([.160,.164,.198,.268,.355]),rw:p([1.02,1.02,1.02,.90,.82]),tum:p([1.1,.7,.3,.1,0]),LR:p([.054,.056,.066,.090,.122]),HR:p([.224,.228,.240,.256,.272]),head:{w:1.0,h:.84,ck:.47,ckf:1.6,ml:p([.32,.44,.56,.60,.62]),mw:p([.34,.35,.37,.41,.43]),mh:p([.22,.23,.25,.28,.29]),b0:.34,flew:.02,jw:.25,chin:.13},
    ear:earUp(p,{x:.56,y:.66,d:[.30,1,-.02],L:p([.80,.96,1.02,1.0,.98]),W:p([.33,.33,.33,.33,.33]),w1:.42}),fB:p([.045,.050,.056,.054,.052]),fM:.032,fC:p([.06,.09,.13,.14,.15]),fN:p([.05,.07,.10,.11,.12]),fE:.016,fT:p([.05,.06,.08,.09,.09]),bib:p([0,.07,.125,.15,.17]),fea:p([0,.9,1.35,1.3,1.25]),tail:{L:.11,r:p([.036,.04,.05,.055,.06]),a:.2,b:.2,rp:.2,rc:0},rest:{jaw:p([.12,.18,.26,.28,.30])},smile:.3})),
  look:()=>({nose:'#17120f',claw:'#4a3a32',collar:'#2f8fd8',ir:'#4f2c14',ir2:'#bd7a35',lid:'#dd9a5a',spec:.12,shine:12}),parts:faceParts,
  paint(st,o){const a=col('#de8638'),d=col('#c56c25'),w=col('#fdf6ea'),pk=col('#efb7a4');return v=>{const z=zone(v,o),n=blot(v,7,1)*.3;let k=0;k=max(k,clamp(z.belly,0,1));k=max(k,z.neck*sm(.0,.5,v.nz+n));k=max(k,z.body*sm(-.15,-.45,v.ny*.6+z.u*.4+n));k=max(k,z.leg*sm(1.0,.75,v.y/o.EL+n));k=max(k,z.paw);k=max(k,z.mz*sm(.06,-.06,z.hy-.02+n*.2));k=max(k,z.face*sm(.13,.08,z.az*(1.0+1.1*sm(.9,.2,z.el)))*sm(1.05,.85,z.el));k=max(k,z.head*sm(.42,.62,z.az)*sm(-.20,-.34,z.el));k=max(k,z.tail*sm(.2,-.4,v.ny));
    const seat=(m=>m[TI.rump]+m[TI.legh])(v.m)*sm(.05,-.55,v.nz)*sm(.7,-.3,z.u);v.fur*=1+.7*seat;k=max(k,seat*sm(.15,-.3,z.u+n)*.95);let c=mixc(a,d,clamp(z.body*sm(.3,1,v.ny)*.55+z.ear*.4,0,1));c=mixc(c,w,clamp(k,0,1));c=inEar(v,c,z,pk);v.a=v.b=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};
/* ---- the cats: round kittens that grow into big cats ---- */
function catShape(st,x){return dogShape(st,(s,p,b)=>{const o={cat:1,wag:.45,smile:p([.25,.25,.32,.38,.42]),roar:p([0,0,1.50,1.65,1.75]),gait:s<2?'bounce':s<4?'gallop':'trot',
  TY:p([.245,.368,.520,.672,.800]),TR:p([.146,.148,.196,.250,.306]),TW:p([.142,.134,.178,.256,.350]),TL:p([.280,.410,.640,.790,.900]),waist:p([1.02,.92,.86,.72,.60]),rw:p([.98,.95,.90,.78,.68]),tum:p([1.1,.5,.15,0,0]),chUp:p([.002,.006,.018,.040,.070]),
  sx:p([.086,.084,.120,.178,.248]),hx:p([.084,.084,.112,.156,.200]),EL:p([.138,.228,.338,.440,.518]),WR:p([.058,.078,.112,.144,.170]),KN:p([.150,.246,.372,.468,.536]),HK:p([.080,.142,.212,.268,.304]),PW:p([.058,.060,.092,.124,.152]),PH:p([.056,.058,.086,.112,.134]),LR:p([.047,.043,.062,.088,.120]),
  NL:p([.062,.100,.165,.215,.250]),NA:p([.66,.62,.74,.66,.56]),N0:p([.108,.098,.136,.188,.236]),N1:p([.102,.090,.122,.160,.190]),HR:p([.222,.204,.232,.262,.286]),hUp:.44,hFw:.34,fB:p([.034,.030,.030,.030,.030]),fM:.020,fH:p([.022,.020,.020,.022,.022]),fL:.014,fP:.010,fC:p([.045,.040,.050,.060,.065]),fN:p([.036,.032,.036,.044,.048]),fT:p([.034,.030,.026,.026,.026]),fE:.012,gape:.66,
  head:{w:p([1.04,1.00,.98,1.00,1.02]),h:p([.86,.86,.86,.86,.86]),d:.92,cy:.03,brow:.40,browx:.36,browy:.30,browz:.48,ck:p([.46,.44,.48,.52,.54]),ckx:p([.52,.50,.52,.54,.55]),cky:-.26,ckz:p([.30,.28,.26,.24,.24]),ckf:1.9,my:p([-.30,-.30,-.30,-.31,-.31]),mz:p([.66,.66,.62,.60,.60]),ml:p([.14,.20,.38,.46,.48]),mw:p([.31,.31,.43,.49,.51]),mh:p([.18,.19,.27,.31,.33]),br:p([.08,.09,.15,.17,.17]),b0:p([.24,.25,.33,.37,.38]),bfx:1.2,mk:.20,flew:0,jw:p([.19,.19,.27,.32,.34]),jb:p([.02,.02,.03,.03,.03]),chin:p([.11,.11,.18,.22,.24]),smile:.26,cw:.76,teeth:.62,
    eye:{r:p([.350,.315,.245,.215,.205]),x:p([.44,.43,.42,.42,.42]),y:p([.04,.07,.14,.16,.17]),out:.20,tip:.03,deep:.60,iris:p([.93,.92,.88,.86,.86]),pupil:p([.62,.56,.44,.40,.40]),up:p([.86,.84,.76,.72,.70]),lo:p([-.84,-.80,-.76,-.74,-.74]),tilt:p([.06,.06,.03,.03,.03]),tiltLo:.06,au:.18},nose:{cat:1,w:p([.090,.092,.150,.175,.182]),y:.10},nup:.12,phw:.014},
  ear:{x:p([.52,.54,.62,.66,.66]),y:p([.68,.68,.62,.60,.60]),z:-.08,d:p1a(s,[[.36,1,.02],[.32,1,.02],[.50,1,-.02],[.58,1,-.04],[.58,1,-.04]]),L:p([.78,.82,.52,.46,.44]),W:p([.34,.31,.29,.29,.28]),w0:1.12,w1:p([.14,.14,.72,.86,.88]),f:.40,n:[.30,-.1,1],hol:.46,rr:0,rt:0,rp:0},
  tail:{L:p([.32,.52,.74,.84,.92]),r:p([.024,.021,.032,.042,.050]),a:-.30,b:.75,rp:p([1.05,.95,-.10,-.05,0]),rc:p([.45,.6,1.0,1.1,1.1]),shape:u=>mix(1.1,.92,u)},rest:{jaw:0},flexH:1.5};
  const e=x?x(s,p):{};const m=(a,b)=>{for(const k in b){const v=b[k];if(v&&typeof v==='object'&&!Array.isArray(v)&&a[k]&&typeof a[k]==='object'&&!Array.isArray(a[k]))m(a[k],v);else a[k]=v;}};m(o,e);return o;});}
const p1a=(s,a)=>a[s-1];
const catLook=x=>Object.assign({nose:'#e59a93',lip:'#4a2c2c',mouth:'#8a2f3c',spec:.14,shine:15,wh:['#fffdf6',4,1.25],eyeRim:'#221818'},x);
/* stripes across the body: d>0 inside a stripe. gap: distance between them, w: half width at the back; they run out to a point towards the belly */
function bodyStripes(v,z,o,gap,w,end){const s=(v.z+blot(v,4.2,3)*.16+z.ax*.10)/gap+20,k=floor(s),r=h3(k,v.x>0?1:2,5),q=abs(s-k-.5)*gap,top=sm(end-.35-r*.55,end+.75,z.u+.15*v.ny);return w*(.65+.6*r)*top-q-(1-top)*.012;}
const legStripes=(v,z,gap,w,lo,hi)=>{const s=(v.y+blot(v,6,8)*.05)/gap+9,k=floor(s),r=h3(k,v.x>0?3:4,v.z>0?6:7),q=abs(s-k-.5)*gap,a=sm(-.75,.35,v.nx*sign(v.x)*.8-v.nz*.45);return w*(.6+.6*r)*a*sm(lo,lo+.10,v.y)*(1-sm(hi,hi+.1,v.y)*.0)-q-(1-a)*.012;};
const TIGER_FACE=[[0,1.50,0,1.02,.055,.045],[.02,.98,.34,.88,.050,.012],[.02,.80,.30,.70,.046,.012],[.03,.64,.22,.57,.034,.010],[.20,1.38,.62,1.10,.055,.015],[.46,.98,.74,.86,.045,.012],[.98,.44,1.34,.66,.060,.016],[.94,.08,1.42,.26,.062,.018],[.92,-.24,1.36,-.16,.058,.018],[.98,-.52,1.30,-.56,.050,.016],[.64,.44,.86,.62,.036,.010],[1.62,.55,1.9,.0,.06,.03],[1.7,1.0,2.3,.7,.06,.03]];

/* Mochi: calico kitten, then a tiger */
LINES.tiger={shape:st=>catShape(st,(s,p)=>({fB:p([.036,.032,.032,.032,.032])})),
  look:st=>catLook(st<3?{ir:'#3f8f4a',ir2:'#a8dc6a',lid:'#f2e6d6',collar:'#ff6f91',tag:'heart'}:{ir:'#b8741c',ir2:'#ffd35c',lid:'#d9812f',nose:'#d98579',collar:'#2f7de0',tag:'paw',gem:'#2f8fff'}),parts:faceParts,
  paint(st,o){const w=col('#fffaf2'),or=col('#ee8a33'),od=col('#dc6f1f'),bk=col('#2a2024'),pk=col('#f4b9ae'),gap=o.TL/7.2,sw=gap*.17;
    if(st<3)return v=>{/* calico: white with ginger and dark patches; the ginger already has stripes */const z=zone(v,o),n=blot(v,8,2)*.5;let g=0,d=0;
      if(v.x>0){g=max(g,z.head*sm(.60,.46,hypot2(z.az-.62,(z.el-.52)*.85)+n*.3),z.ear);}else d=max(d,z.head*sm(.52,.40,hypot2(z.az-.66,(z.el-.62)*.85)+n*.3),z.ear);
      g=max(g,z.body*sm(1,.82,hyp((v.z-o.TL*.05)/(o.TL*.30),(z.u-.7)/.95,(v.x-o.TW*.45)/(o.TW*.95))+n*.6));d=max(d,z.body*sm(1,.82,hyp((v.z+o.TL*.38)/(o.TL*.22),(z.u-.6)/.8,(v.x+o.TW*.40)/(o.TW*.8))+n*.6));const t=z.tail?tailT(v,o):0;g=max(g,z.tail);d=max(d,z.leg*(v.x<0&&v.z>0?0:0));
      let c=mixc(w,or,clamp(g*(1-d),0,1));c=mixc(c,bk,clamp(d,0,1));c=mixc(c,pk,z.mz*.18);v.f=-.1;if(g>.4){v.f=z.tail>.5?.010-abs((t*5)%1-.5)*o.tail.L/5+.012:z.head>.5?strokes(TIGER_FACE,z.az,z.el,o.HR):bodyStripes(v,z,o,gap*1.1,sw*.8,.2);v.f-=(1-clamp(g,0,1))*.04;}v.b=od.map(x=>x*.82);c=inEar(v,c,z,pk);v.a=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};
    return v=>{const z=zone(v,o),n=blot(v,7,6)*.3;let k=0;/* white: belly, inside of the legs, cheeks, muzzle, over the eyes */k=max(k,clamp(z.belly*.95,0,1),z.body*sm(-.25,-.70,v.ny*.6+z.u*.45+n));k=max(k,z.leg*sm(.0,-.55,v.nx*sign(v.x)+n)*.6);k=max(k,z.paw*.35);k=max(k,z.mz*sm(.10,-.05,z.hy+.16)*.98,z.head*sm(.66,.90,z.az)*sm(.10,-.18,z.el)*.95,z.head*sm(.20,.12,hypot2((z.az-.44)*.9,z.el-.46)),z.neck*sm(.1,.6,v.nz)*.9);k=max(k,z.tail*sm(-.1,-.6,v.ny)*.8);
      let c=mixc(or,od,clamp(z.body*sm(.3,1,v.ny)*.8+z.head*sm(.6,1.2,z.el)*.5,0,1));c=mixc(c,w,clamp(k,0,1));let f=-.1;const t=z.tail?tailT(v,o):0,W=max(z.body+z.neck*.0,0);
      if(z.tail>.5){const q=t*7;f=t>.93?.03:o.tail.L/7*(.20-abs(q-floor(q)-.5)*1.0)+.01;}else if(z.head+z.neck*.3>.5&&z.mz<.4){f=strokes(TIGER_FACE,z.az,z.el,o.HR);}else if(z.leg>.5)f=legStripes(v,z,gap*.62,gap*.115,o.PW*1.5,o.TY);else if(W>.3)f=bodyStripes(v,z,o,gap,sw,-.25);
      if(z.ear>.45&&v.ein>.02){const r=hyp(v.x-sign(v.x)*abs(o.J[B.el2][0]),v.y-o.J[B.el2][1],0)/(o.ear.W*o.HR);f=r<.42?-.02:.03;c=mixc(c,w,.9);}c=inEar(v,c,z,col('#f6d3c4'));if(v.ein<.02)f=-.02;v.a=c;v.b=bk;v.f=f;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Judah: golden kitten, then a lion with a full mane */
const mane=(S,m,o)=>{const st=o.st;if(st<3)return;const R=o.HR,J=o.J,C=o.C,N=J[B.neck],r=rng(5),add_=(a,b,ra,rb,bn,l)=>S.c(a,b,ra,rb,{b:bn,k:R*.16,tag:'mane',fur:l,fl:nrm([b[0]-a[0],b[1]-a[1],b[2]-a[2]]).map(v=>v*.95)});
  if(st===3){/* the first tufts: a crest and side burns */for(let i=0;i<5;i++){const a=.35+i*.42,p=[0,C[1]+R*(.95*sin(1.9-a*.55)),C[2]+R*(.45-a*.72)];add_([0,p[1]-R*.20,p[2]],[0,p[1]+R*.16,p[2]-R*.30],R*.17,R*.06,B.head,.075);}for(const s of SI)for(let i=0;i<3;i++)add_([s*R*.70,C[1]-R*(.20+i*.26),C[2]-R*.05],[s*R*(1.02-.10*i),C[1]-R*(.42+i*.30),C[2]-R*.30],R*.18,R*.07,B.head,.07);add_([0,C[1]-R*.95,C[2]+R*.10],[0,C[1]-R*1.30,C[2]+R*.05],R*.20,R*.08,B.neckb,.08);return;}
  const big=st===5?1.12:1,L=.115*big*(R/.262);/* a ring of locks round the face, a second one behind and lower, then the bib down the chest */
  for(let q=0;q<3;q++){const n=[17,19,17][q];for(let i=0;i<n;i++){const a=(i+(q&1)*.5)/n*TAU+(r()-.5)*.12,ca=cos(a),sa=sin(a),up=max(0,ca),dn=max(0,-ca),r0=R*[.70,.86,.98][q],r1=R*([1.34,1.56,1.62][q]+dn*[.18,.36,.46][q]-up*[.06,.14,.30][q])*big*(.93+.14*r()),z0=C[2]+R*[.02,-.34,-.72][q],z1=z0-R*[.30,.36,.40][q]-R*.2*up,y0=C[1]-R*[.02,.14,.30][q];
      add_([sa*r0*.96,y0+ca*r0*.94,z0],[sa*r1*.98,y0+ca*r1,z1],R*.235,R*.075,q?[B.neck,B.head,.15,.9]:B.head,L);}}
  for(let q=0;q<3;q++)for(let i=0;i<5-q%2;i++){const u=(i-(4-q%2)/2)/2.4,y=mix(C[1]-R*.95,o.TY+o.chUp-o.TR*.25,q/2.2),z=mix(C[2]-R*.02,N[2]+o.N0*.95,sm(0,.8,q/2))-abs(u)*R*.30;add_([u*R*1.05,y,z-R*.25],[u*R*1.25,y-R*.62,z+R*.10],R*.27,R*.07,B.neck,L*1.15);}};
LINES.lion={shape:st=>catShape(st,(s,p)=>({more:mane,TL:p([.280,.405,.620,.760,.860]),head:{w:p([1.02,.98,.96,.96,.98]),ml:p([.15,.22,.42,.52,.54]),mw:p([.31,.31,.42,.48,.50]),chin:p([.11,.12,.20,.26,.28]),eye:{tilt:p([.04,.04,.02,.02,.02])}},fC:p([.045,.045,.06,.09,.10]),tail:{shape:u=>u>.80?mix(.9,2.3,sm(.80,.90,u))*(1-.45*sm(.93,1,u)):mix(1,.78,u),fur:u=>s>1&&u>.75?3.2:1},nup:s>3?.50:.3})),
  look:st=>catLook(st<3?{ir:'#c07a1e',ir2:'#ffd76a',lid:'#e9b973',nose:'#dd8f86',collar:'#7a4be0',tag:'star'}:{ir:'#a8651a',ir2:'#ffcf5e',lid:'#d9a052',nose:'#a8655a',collar:'#7a4be0',tag:'star',gem:'#a45cff',col5:{at:.02,ty:.5,h:o5(.20),gap:.12},spec:.12}),parts:faceParts,
  paint(st,o){const a=col('#e6a850'),d=col('#cf8a38'),w=col('#fbe9c8'),pk=col('#f2bfae'),m0=col(st===3?'#c98238':'#c9772c'),m1=col('#8a4a20'),m2=col('#4a2814');return v=>{const z=zone(v,o),n=blot(v,7,6)*.3;let k=max(clamp(z.belly*.85,0,1),z.body*sm(-.2,-.75,v.ny*.6+z.u*.45+n)*.9,z.leg*sm(0,-.6,v.nx*sign(v.x))*.6,z.mz*sm(.06,-.10,z.hy+.18)*.95,z.head*sm(.16,.09,hypot2((z.az-.44)*.9,z.el-.42))*.8,z.head*sm(.55,.8,z.az)*sm(-.05,-.30,z.el)*.6,z.neck*sm(.1,.6,v.nz)*.8,z.paw*.4);
      let c=mixc(a,d,clamp(z.body*sm(.2,1,v.ny)*.7+z.head*sm(.5,1.2,z.el)*.45,0,1));c=mixc(c,w,clamp(k,0,1));if(z.mane>.02){const r=hyp(v.x,v.y-o.C[1]+o.HR*.15,(v.z-o.C[2])*.8)/o.HR,q=sm(1.0,2.0,r+n*.6);let e=mixc(m0,m1,sm(0,.6,q));e=mixc(e,m2,sm(.55,1,q)*(st>3?1:.2));c=mixc(c,e,clamp(z.mane*1.2,0,1));}if(z.tail>.3){const t=tailT(v,o);c=mixc(c,st>1?m2:d,z.tail*sm(.74,.84,t));}
      v.f=-.1;if(st<3){v.b=mixc(d,m1,.25);v.f=(z.head>.5?strokes(TIGER_FACE,z.az,z.el,o.HR)*.8-.004:z.body>.5?bodyStripes(v,z,o,o.TL/6.5,o.TL/6.5*.12,.45):-.1);}else v.b=c;c=mixc(c,mixc(d,m1,.35),z.ear*(v.ein<.02?0:.45));c=inEar(v,c,z,w);v.a=c;faceFur(v,o,z.hx,z.hy,z.hz);if(st<4)collarFur(v,o);};}};
function o5(k){return k*.55;}

/* Inky: black kitten, then a black panther; the rosettes only show as a sheen */
LINES.panther={shape:st=>catShape(st,(s,p)=>({gait:s<2?'bounce':'gallop',TL:p([.280,.420,.660,.800,.900]),head:{ml:p([.14,.20,.38,.45,.47]),eye:{r:p([.350,.320,.255,.225,.215])}},fB:p([.030,.024,.020,.020,.020]),fM:.015,fC:p([.036,.030,.028,.030,.032]),fN:.024,tail:{L:p([.32,.54,.80,.92,1.0])}})),
  look:st=>catLook({ir:st<3?'#4f9e3a':'#8fa52a',ir2:st<3?'#c9f07a':'#f2e36a',lid:'#2b2933',nose:'#3a3038',lip:'#17131a',collar:'#e8b23a',tag:'paw',gem:'#38d39f',wh:['#d9dbe6',4,1.25],spec:.17,shine:13,pat:[1,.62,.22,.36],fuzz:.01}),parts:faceParts,
  paint(st,o,k,M){const a=col('#2b2932'),d=col('#1f1d26'),l=col('#3d3a48'),b=col('#131118'),S=o.TR/.196,R=.062*S,sp=scatter(M,(x,y,z)=>.135*S,21);return v=>{const z=zone(v,o),q=sp.near(v.x,v.y,v.z);let c=mixc(a,d,sm(.2,1,v.ny)*.5);c=mixc(c,l,clamp(z.belly*.5+z.mz*.55+z.head*sm(.5,.8,z.az)*sm(0,-.3,z.el)*.4,0,1));c=inEar(v,c,z,col('#6b5560'));v.a=c;v.b=st<3?c:b;v.f=clamp(q/(R*1.6),0,1)*.1;v.g=clamp(.5+blot(v,14,3)*1.6,0,1);if(z.face>.4)v.f=.1;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Dash: spotted kitten, then a cheetah: long, light and fast */
LINES.cheetah={shape:st=>catShape(st,(s,p)=>({roar:0,mus:.92,gait:s<2?'bounce':'stretch',TY:p([.245,.385,.600,.755,.880]),TW:p([.138,.126,.150,.206,.285]),TR:p([.142,.142,.184,.232,.286]),waist:p([1.0,.86,.74,.62,.54]),TL:p([.280,.420,.660,.800,.900]),chUp:p([.002,.012,.040,.066,.095]),HR:p([.216,.192,.196,.218,.236]),EL:p([.138,.240,.405,.510,.585]),KN:p([.150,.258,.430,.540,.605]),HK:p([.080,.150,.248,.312,.345]),PW:p([.056,.056,.074,.098,.120]),PH:p([.054,.055,.070,.090,.108]),LR:p([.045,.039,.050,.071,.098]),NL:p([.062,.115,.215,.265,.295]),NA:p([.66,.56,.52,.46,.40]),N0:p([.104,.090,.112,.152,.194]),N1:p([.098,.082,.096,.126,.154]),
    head:{w:p([1.02,.98,.94,.94,.96]),ml:p([.14,.20,.30,.35,.36]),mw:p([.30,.30,.36,.40,.42]),mh:p([.18,.19,.24,.27,.28]),b0:p([.24,.25,.30,.32,.33]),chin:p([.11,.11,.15,.18,.19]),nose:{w:p([.09,.092,.135,.15,.155])}},ear:{L:p([.72,.70,.46,.42,.40])},fB:p([.034,.024,.018,.018,.018]),fM:.014,fN:p([.034,.040,.045,.045,.045]),fC:p([.040,.034,.034,.036,.038]),tail:{L:p([.32,.54,.82,.94,1.02]),r:p([.024,.021,.028,.036,.042]),rc:1.3}})),
  look:()=>catLook({ir:'#b06a18',ir2:'#ffc64f',lid:'#f3d9a8',nose:'#2a1f1f',lip:'#241a1a',collar:'#e2452f',tag:'star',gem:'#ff5a3c',fuzz:.005,spec:.16}),parts:faceParts,
  paint(st,o,k,M){const a=col('#efb95c'),d=col('#dd9c3c'),w=col('#fff6e2'),b=col('#2a2023'),S=o.TR/.184,sp=scatter(M,(x,y,z)=>(hyp(x-o.C[0],y-o.C[1],z-o.C[2])<o.HR*1.35?.050:y<o.EL?.060:.074)*sqrt(S)*(st<3?.95:1),31);return v=>{const z=zone(v,o),n=blot(v,7,6)*.3,q=sp.near(v.x,v.y,v.z),r3=sp.pts[IX]?sp.pts[IX][3]:.5;let K=max(clamp(z.belly*.95,0,1),z.body*sm(-.25,-.7,v.ny*.6+z.u*.45+n),z.leg*sm(0,-.6,v.nx*sign(v.x))*.7,z.mz*sm(.08,-.06,z.hy+.16),z.head*sm(.18,.10,hypot2((z.az-.44)*.9,z.el-.44))*.9,z.head*sm(.55,.8,z.az)*sm(0,-.25,z.el)*.8,z.neck*sm(.1,.6,v.nz)*.9);
      let c=mixc(a,d,clamp(sm(.3,1,v.ny)*z.body*.7,0,1));c=mixc(c,w,clamp(K,0,1));let f=mix(.0215,.0135,clamp(z.face+z.leg*.55,0,1))*sqrt(S)*(.8+.4*r3)-q;f-=.05*clamp(z.belly*.9+K*.25,0,1)*(z.face>.3?0:1);
      if(z.face>.35){/* tear lines from the inner corner of the eye to the mouth */const e=o.head.eye,az0=e.x*.62,t=clamp((e.y-.02-z.hy)/.62,0,1),x=mix(az0,o.head.mw*.78,t*t*.75+t*.25);const td=z.hy<e.y-.02&&z.hy>-.62&&z.hz>.35?(.034*(1-.25*t)-abs(z.hx-x))*o.HR*1.1:-.1;if(z.mz>.35)f=-.05;if(z.az<.95&&z.el<.35)f=min(f,-.01);f=max(f,td);}
      if(z.tail>.4){const t=tailT(v,o);if(t>.62){const u=(t-.62)/.38*3.4;f=t>.955?-.03:o.tail.L*.11*(.27-abs(u-floor(u)-.5));c=mixc(c,w,sm(.6,.7,t));}}if(z.ear>.4&&v.ein>.02){const h=(v.y-o.J[B.el1][1])/(o.ear.L*o.HR);f=h<.55?.02:-.02;}c=inEar(v,c,z,w);if(v.ein<.02)f=-.02;v.a=c;v.b=b;v.f=f;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Flurry: silver kitten, then a snow leopard with an enormous tail */
LINES.snow={shape:st=>catShape(st,(s,p)=>({gait:s<2?'bounce':'gallop',TW:p([.146,.140,.190,.268,.362]),PW:p([.062,.066,.104,.136,.164]),PH:p([.060,.064,.096,.122,.146]),fB:p([.045,.046,.056,.062,.066]),fM:.034,fH:p([.024,.024,.026,.030,.032]),fC:p([.055,.06,.085,.10,.11]),fN:p([.045,.05,.070,.085,.09]),fL:.024,fT:p([.06,.09,.14,.155,.17]),head:{ck:p([.48,.47,.50,.54,.56]),ml:p([.14,.19,.31,.38,.40]),eye:{r:p([.350,.320,.252,.222,.212])}},ear:{L:p([.66,.62,.42,.38,.36])},ruff:p([0,.0,.07,.10,.12]),
    tail:{L:p([.36,.66,1.02,1.16,1.28]),r:p([.030,.034,.056,.070,.082]),a:-.25,b:.9,rp:p([.95,.75,.05,.10,.12]),rc:p([.7,1.1,1.7,1.7,1.7]),shape:u=>mix(1,1.05,u)-.25*sm(.9,1,u)}})),
  look:st=>catLook({ir:st<3?'#4a9fd0':'#6fa6b8',ir2:st<3?'#bfeaff':'#d9f2d0',lid:'#dfe0e2',nose:'#c98d86',collar:'#38b6d8',tag:'star',gem:'#7fe6ff',pat:[1,.64,.19,.42],fuzz:.012,spec:.12}),parts:faceParts,
  paint(st,o,k,M){const a=col('#d6d6d8'),d=col('#bcbabd'),w=col('#fdfcfa'),b=col('#66636d'),S=o.TR/.196,R=.066*S,sp=scatter(M,(x,y,z)=>(hyp(x-o.C[0],y-o.C[1],z-o.C[2])<o.HR*1.3?.066*sqrt(S):y<o.EL*.95?.072*sqrt(S):.150*S)*(st===1?.92:1),41);return v=>{const z=zone(v,o),n=blot(v,7,6)*.3,q=sp.near(v.x,v.y,v.z);let K=max(clamp(z.belly*.98,0,1),z.body*sm(-.2,-.65,v.ny*.6+z.u*.45+n),z.leg*sm(0,-.6,v.nx*sign(v.x))*.7,z.mz*sm(.10,-.05,z.hy+.14),z.head*sm(.18,.10,hypot2((z.az-.44)*.9,z.el-.44))*.9,z.head*sm(.55,.8,z.az)*sm(.05,-.2,z.el)*.9,z.neck*sm(.1,.6,v.nz)*.9);
      let c=mixc(a,d,clamp(sm(.2,1,v.ny)*z.body*.8,0,1));c=mixc(c,w,clamp(K,0,1));/* rings on the body, plain spots on head and legs */const solid=clamp(z.face+z.leg+z.ear,0,1)>.5,r0=(z.face>.4?.0125:.018)*sqrt(S);let f=solid?(q<r0?.062:.062+min(.038,(q-r0)*2.4)):clamp(q/(R*1.6),0,1)*.1;v.g=solid?1:clamp(.56+blot(v,15,3)*1.7,0,1);if(z.belly>.5||z.body*K>.8||z.mz>.35||(z.face>.3&&z.az<.9&&z.el<.38))f=.1;
      if(z.tail>.4){const t=tailT(v,o)*7,e=abs(t-floor(t)-.5);f=.062+clamp((e-.20)*.30,0,.038);v.g=1;}if(z.ear>.4){f=v.ein<.02?.1:.062;}c=inEar(v,c,z,w);v.a=c;v.b=b;v.f=f;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};
/* ---- lamb, tortoise, owl ---- */
/* Selah: lamb, then a big woolly sheep. The wool is sculpted from soft puffs; arms, chest and legs stay short-haired so that the muscles show */
const wool=(S,m,o)=>{const st=o.st,at=trunk(S,4),z=o.TR,n=[44,54,66,74,84][st-1],r=rng(9),W=(c,q,b,f)=>S.e(c,q,{b,k:q*.26,tag:'wool',fur:f||.030,fl:[0,-.25,-.5]}),low=st>3?-.12:-.55;
  for(let i=0;i<n;i++){const y=1-(i+.5)/n*(1-low),a=i*2.39996,q=sqrt(1-y*y),dx=cos(a)*q,dz=sin(a)*q,front=dz>.55&&y<.5&&st>3;const p=at([0,o.TY+o.TR*.05,dz*o.TL*.44],[dx,y,dz*.55]),s=z*(.30+.09*r())*(front?.55:1)*(st>3?1.12:1),e=st>3?1.09+m*.03:1.02;W([p[0]*e,o.TY+(p[1]-o.TY)*e,p[2]],s,'S');}
  /* neck and the curly top of the head */const J=o.J,N=J[B.neckb];for(let i=0;i<11;i++){const a=i/11*TAU;if(st>3&&cos(a)<-.55)continue;W([sin(a)*o.N0*.95,N[1]+cos(a)*o.N0*.55,N[2]-o.N0*.25-cos(a)*o.N0*.45],z*.27,B.neck);}
  const R=o.HR;for(const [x,y,q,s] of[[0,.92,-.02,.34],[.34,.82,-.08,.30],[-.34,.82,-.08,.30],[.20,.86,.26,.28],[-.20,.86,.26,.28],[0,.80,.44,.24],[.50,.58,-.34,.32],[-.50,.58,-.34,.32],[0,.66,-.55,.38]])W(o.HP(x,y,q),R*s,B.head,.026);
  const T=o.TP;W([0,T[1][1],T[1][2]],z*.30,B.t1);W([0,T[3][1],T[3][2]],z*.24,B.t2);};
LINES.lamb={shape:st=>dogShape(st,(s,p)=>({hoof:1,wag:.8,smile:p([.3,.3,.35,.4,.4]),gait:p1a(s,['skip','skip','gallop','trot','trot']),more:wool,mk:p([.05,.04,.028,.022,.020]),TW:p([.150,.156,.186,.250,.335]),waist:p([1.05,1.02,1.0,.92,.86]),rw:p([1,1,1,.92,.86]),chUp:p([.002,.004,.010,.030,.050]),LR:p([.046,.045,.054,.080,.112]),PW:p([.050,.054,.064,.090,.116]),PH:p([.048,.052,.062,.084,.106]),NL:p([.09,.14,.19,.225,.255]),HR:p([.205,.205,.212,.232,.250]),
    head:{w:p([.94,.90,.86,.88,.90]),h:.84,d:.94,ck:.40,ckx:.44,my:-.26,mz:.58,ml:p([.30,.40,.50,.54,.56]),mw:p([.33,.34,.36,.39,.40]),mh:p([.23,.25,.27,.29,.30]),br:.14,b0:.34,flew:0,jw:.23,chin:.13,smile:.24,teeth:.5,eye:{r:p([.310,.285,.240,.225,.218]),x:p([.46,.46,.47,.47,.46]),y:p([.06,.09,.12,.13,.13]),out:.40,iris:.86,pupil:.56,tilt:p([-.05,-.02,.02,.06,.08])},nose:{cat:1,w:p([.10,.105,.12,.13,.135]),y:.05},nup:.05,phw:.013},
    ear:{x:.76,y:.28,z:-.14,d:[1,-.10,-.10],L:p([.66,.72,.74,.70,.68]),W:.23,w0:.62,w1:.55,f:.40,n:[.1,.6,.9],hol:.40,rr:.22,rt:.10,rp:0},fB:.030,fM:.016,fH:.014,fL:.013,fC:.030,fN:.030,fT:.03,fE:.012,fP:.004,tail:{L:p([.12,.15,.18,.20,.22]),r:p([.03,.034,.04,.048,.055]),a:-.5,b:.1,rp:.3,rc:0}})),
  look:()=>({nose:'#e58f94',lip:'#5a3436',mouth:'#8a2f3c',ir:'#5a3a20',ir2:'#b98548',lid:'#f3dcc6',eyeRim:'#33211f',collar:'#4f8df0',tag:'round',spec:.06,shine:10,colr:{t:o5(.05),gap:.022,at:.45},col5:{gap:.03,at:.42}}),parts:faceParts,
  paint(st,o){const w=col('#fffaf0'),w2=col('#efe2cd'),f=col(st<3?'#f8e2cf':'#efd2b8'),h=col('#5d4a44'),pk=col('#f4b3a8');return v=>{const z=zone(v,o);let c=mixc(w,w2,sm(.4,1,1-v.ao)*.8);c=mixc(c,f,clamp(z.face+z.ear+z.leg*.55,0,1));c=mixc(c,pk,z.head*sm(.26,.10,hypot2(z.az-.66,z.el+.20))*.45+z.mz*.18);c=mixc(c,h,sm(.45,.75,z.paw)*sm(o.PW*1.35,o.PW*1.0,v.y));if(v.m[TI.wool]>.4)c=mixc(w,w2,sm(.35,1,1-v.ao)*.9);c=inEar(v,c,z,pk);if(z.paw>.6)v.fur*=.2;v.a=v.b=c;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};

/* Shelly: turtle, then a giant tortoise. The shell rides on the back, the arms are pure muscle */
const SCUTE=[[0,.98,.0],[0,.74,.62],[0,.76,-.60],[.52,.70,.30],[-.52,.70,.30],[.56,.68,-.30],[-.56,.68,-.30],[.40,.40,.80],[-.40,.40,.80],[.40,.38,-.82],[-.40,.38,-.82],[.88,.34,.0],[-.88,.34,.0]];
function shellMesh(P,o,k,st){const a=o.TW*1.42,b=o.TR*2.35,c=o.TL*.92,y0=o.TY-o.TR*.10,S=new Sculpt(),z0=-o.TL*.05,cen=SCUTE.map(s=>{const l=hyp(s[0],s[1],s[2]);return [s[0]/l*a,y0+s[1]/l*b,z0+s[2]/l*c];});
  S.e([0,y0,z0],[a,b,c],{k:.02});cen.forEach(p=>S.e([p[0]*.88,y0+(p[1]-y0)*.88,z0+(p[2]-z0)*.88],[a*.44,b*.17,c*.40],{k:.022}));for(let i=0;i<40;i++){const t=i/40*TAU;if(cos(t)>.72)continue;S.e([sin(t)*a*1.02,y0-b*.01,z0+cos(t)*c*1.02],[a*.15,b*.085,a*.15],{k:.05});}S.e([0,y0-b*1.10,z0],[a*1.7,b*1.02,c*1.7],{op:1,k:.02});
  const lt=col(k.sh[0]),md=col(k.sh[1]),dk=col(k.sh[2]),rm=col(k.sh[3]);P.sculpt(S,(o.res||.02)*1.15,B.mid,(x,y,z,nx,ny,nz,ao)=>{let d=9,e=9;for(const p of cen){const q=hyp((x-p[0])/a,(y-p[1])/b*.8,(z-p[2])/c);if(q<d){e=d;d=q;}else if(q<e)e=q;}const g=sm(.02,.10,e-d),ring=.5+.5*sin(d*46);let cl=mixc(dk,mixc(lt,md,sm(.05,.42,d)+ring*.18),g);if(y<y0+b*.13)cl=mixc(rm,dk,.25*(.5+.5*sin(atan2(x/a,(z-z0)/c)*22)));return [mixc(cl,rgbm(cl,.55),(1-ao)*.8),[.26,0,.12]];});}
LINES.turtle={shape:st=>dogShape(st,(s,p)=>({low:p([.55,.50,.46,.46,.50]),gait:'plod',wag:.4,smile:.45,rear:.95,TW:p([.165,.180,.225,.300,.380]),TR:p([.120,.132,.160,.205,.255]),TL:p([.300,.390,.500,.620,.730]),tum:0,chUp:0,waist:.8,rw:.72,th:.72,LR:p([.056,.060,.074,.098,.126]),PW:p([.066,.070,.090,.118,.146]),PH:p([.062,.066,.084,.108,.132]),NL:p([.100,.145,.205,.260,.310]),NA:p([.95,.95,.92,.82,.72]),N0:p([.080,.084,.104,.142,.186]),N1:p([.080,.080,.094,.120,.146]),HR:p([.185,.180,.185,.206,.226]),sx:p([.130,.145,.185,.245,.312]),hx:p([.125,.138,.172,.220,.268]),
    head:{w:.96,h:.84,d:1.0,ck:.40,ckx:.44,cky:-.24,my:-.24,mz:.62,ml:p([.18,.22,.26,.28,.28]),mw:p([.44,.44,.46,.48,.48]),mh:p([.25,.26,.28,.30,.30]),b0:.40,bfx:1.25,br:.08,flew:0,jw:.33,jb:.0,chin:.14,smile:.30,cw:.90,teeth:0,ph:0,eye:{r:p([.330,.300,.255,.235,.225]),x:p([.50,.50,.50,.50,.50]),y:p([.14,.17,.20,.21,.21]),out:.42,iris:.86,pupil:.56,tilt:.05},nose:{cat:1,w:.055,y:.05}},ear:{none:1,x:.7,y:.4,z:0,d:[1,0,0],L:.2,W:.1,n:[0,1,0]},
    fB:.001,fM:.001,fH:.001,fL:.001,fP:.001,fC:.001,fN:.001,fT:.001,fE:.001,tail:{L:p([.10,.12,.15,.18,.20]),r:p([.026,.030,.038,.048,.058]),a:-.4,b:0,rp:0,rc:0,shape:u=>mix(1,.25,u)},flexH:1.6})),
  look:st=>({nose:'#3e5a34',lip:'#2f4a2c',mouth:'#8a3a44',ir:'#5a3a1c',ir2:'#c08a3e',lid:st<4?'#6aa04c':'#8a9a5a',eyeRim:'#24301f',claw:'#e9dcb8',collar:'#e2603a',tag:'star',spec:.35,shine:9,sh:p1a(st,[['#c8b45a','#8f9a45','#4f6a34','#e3d38a'],['#cf9f4c','#a06f35','#5b4426','#e6cf8f'],['#d49a48','#9a6230','#523820','#e2c480'],['#d89c4a','#94592c','#46301e','#d9b46c'],['#eab04e','#9a5a2a','#452c1c','#f2c84e']])}),
  parts(P,o,k,a,b,st){shellMesh(P,o,k,st);faceParts(P,o,k,a,b,st);},
  paint(st,o,k,M){const a=col(st<4?'#7fbf58':'#9aa968'),d=col(st<4?'#5a9a42':'#748250'),l=col(st<4?'#d6e8a0':'#dcd7a6'),b=col(st<4?'#4a8638':'#606d42'),S=o.TR/.16,sp=scatter(M,()=>.062*S,51);return v=>{const z=zone(v,o),q=sp.near(v.x,v.y,v.z);let c=mixc(a,d,sm(.2,1,v.ny)*.5);c=mixc(c,l,clamp(z.belly+sm(-.2,-.8,v.ny)*z.body+z.neck*sm(.2,.8,v.nz)*.6+z.mz*sm(.1,-.4,z.hy+.2)*.6,0,1));v.a=c;v.b=b;/* scales: big plates on the arms and legs, few on the face */const on=clamp(z.leg*1.2+z.neck*.3+z.tail,0,1);v.f=on>.3?(.0185*S-q):(z.head*sm(.55,.9,z.el)>.4?.014*S-q:-.05);v.fur=0;v.gl=.4;};}};

/* Hoot: owlet, then a great eagle owl. Own body: an egg on two legs, wings instead of front legs */
const owlHead=o=>{const S=new Sculpt(),R=o.HR,p=o.HP,H=B.head,e=(c,r,q)=>S.e(p(c[0],c[1],c[2]),r.map(v=>v*R),Object.assign({b:H,k:R*.22,tag:'skull',fur:o.fH,fl:[0,-.2,-1]},q));e([0,0,-.04],[1.10,.90,.94]);for(const s of SI){e([s*.40,.02,.42],[.52,.56,.42],{tag:'cheek',fl:[s*1,-.1,-.3],mo:[0,1,0,0]});e([s*.62,-.30,.10],[.44,.40,.46],{tag:'cheek',fl:[s*.6,-.6,-.4]});}e([0,-.10,.62],[.20,.34,.30],{tag:'muzzle',k:R*.18,fur:o.fH*.5,fl:[0,-1,0]});return S;};
function owlBuild(o,m){const S=new Sculpt(),J=o.J,{TY,TR,TW}=o,M=m,F=o.fB,up=[B.mid,B.chest,.2,1,[0,TY-TR*.2,0],[0,TY+TR*.7,0]],D=[0,-1,-.1],bw=1+M*.10;
  S.e([0,TY,0],[TW*bw,TR*1.10,TW*.94*bw],{b:up,k:.1,tag:'torso',fur:F,fl:D,mo:[0,0,1,0]});S.e([0,TY-TR*.30,TW*.10],[TW*1.02*mix(1,.88,min(1,M)),TR*.80,TW*.98],{b:B.mid,k:.1,tag:'torso',fur:F,fl:D,mo:[0,0,1,0]});S.e([0,TY+TR*.62,TW*.02],[TW*.84*bw,TR*.62,TW*.76*bw],{b:[B.chest,B.head,.2,1.1,[0,TY+TR*.5,0],J[B.head]],k:.1,tag:'neck',fur:o.fN,fl:D});
  const sh=mix(-.02,.04,min(1.3,M))*(TW/.25);for(const s of SI){const e=s>0?'l':'r',a=J[B['f'+e+1]],b=J[B['f'+e+2]],c=J[B['f'+e+3]],b1=B['f'+e+1],b2=b1+1,b3=b1+2,w=o.wg,A=[0,1,0],X=[s,0,0];
    /* chest pair */S.e([s*TW*.30,TY+TR*.44,TW*.62+sh*.25],[TW*.62+sh*.3,TR*.34+sh*.2,TW*.26+sh*.35],{b:B.chest,k:.12,tag:'belly',fur:F*.6,fl:D,mo:[.2,0,.8,0]});
    /* wing: a flat plate with finger feathers at the end; the upper arm hides a real biceps */
    S.c([a[0]-s*w*.4,a[1],a[2]],b,w*.62,w*.74,{b:[B.chest,b1,-.1,.35,[a[0]-s*w*.4,a[1],a[2]],b],k:.06,tag:'wing',fz:o.wf,up:A,fur:o.fL,fl:X});S.c(b,c,w*.74,w*.66,{b:[b1,b2,-.3,.3],k:.05,tag:'wing',fz:o.wf*.8,up:A,fur:o.fL,fl:X});
    S.e([mix(a[0],b[0],.50),a[1]+w*.10+sh*.5,a[2]+w*.10],[w*.62+sh*.5,w*.24+sh*.85,w*.44+sh*.7],{b:b1,k:.02,tag:'wing',fur:o.fL*.7,fl:X,mo:[1.1,0,0,0]});S.e([a[0]-s*w*.05,a[1]+sh*.3,a[2]],[w*.50+sh*.7,w*.42+sh*.9,w*.52+sh*.8],{b:[B.chest,b1,-.2,.7,[a[0]-s*w*.4,a[1],a[2]],b],k:.022,tag:'wing',fur:o.fL*.7,fl:X,mo:[.5,0,0,0]});
    for(let i=0;i<5;i++){const u=i/4,q=[c[0]-s*w*.10,c[1],c[2]+w*mix(.40,-.55,u)],L=o.wt*mix(.80,1.0,sin(u*PI))*(1-u*.18);S.c(q,[q[0]+s*L*cos(u*1.05),q[1],q[2]-L*sin(u*1.05)],w*.23,w*.13,{b:[b2,b3,-.1,.4,b,c],k:.014,tag:'wing',fz:.34,up:A,fur:o.fL*.6,fl:X});}
    for(let i=0;i<4;i++){const u=i/3,x=mix(b[0],c[0],u*.9)-s*w*.1;S.c([x,b[1],b[2]-w*.35],[x+s*w*.18,b[1],b[2]-w*1.30],w*.25,w*.15,{b:b2,k:.014,tag:'wing',fz:.34,up:A,fur:o.fL*.6,fl:[0,0,-1]});}
    /* legs in feather trousers, yellow feet */const f=J[B['h'+e+1]],g=J[B['h'+e+2]],h=J[B['h'+e+3]],t=J[B['h'+e+4]],h1=B['h'+e+1],Q=o.PH;S.c([f[0],f[1],f[2]],g,o.LR*2.0*(1+M*.2),o.LR*1.35*(1+M*.25),{b:[B.mid,h1,-.3,.4,f,g],k:.06,tag:'legh',fur:F*.8,fl:D});S.c(g,h,o.LR*1.25*(1+M*.2),o.LR*.70,{b:[h1,h1+1,-.3,.3],k:.03,tag:'legh',fur:o.fL,fl:D});S.c(h,[t[0],Q*.42,t[2]],o.LR*.62,o.LR*.66,{b:[h1+1,h1+2,-.3,.3],k:.03,tag:'legh',fur:o.fL*.5,fl:D});
    for(let i=0;i<3;i++){const v=(i-1)*.50;S.c([t[0],Q*.36,t[2]],[t[0]+sin(v)*Q*1.25,Q*.28,t[2]+cos(v)*Q*1.35],Q*.36,Q*.26,{b:h1+3,k:Q*.12,tag:'pawh',fur:0});}S.c([t[0],Q*.36,t[2]],[t[0],Q*.26,t[2]-Q*.85],Q*.34,Q*.22,{b:h1+3,k:Q*.12,tag:'pawh',fur:0});}
  /* tail fan */const T=o.TP;for(let i=0;i<5;i++){const u=(i-2)/2;S.c([u*TW*.16,T[0][1],T[0][2]],[u*TW*.62,T[6][1]+abs(u)*TR*.05,T[6][2]],TW*.20,TW*.15,{b:[B.mid,B.t1,-.3,.4,T[0],T[3]],k:.02,tag:'tail',fz:.36,up:[0,.6,.8],fur:o.fL*.7,fl:[u*.3,-.5,-.8]});}
  for(const x of owlHead(o).l)S.l.push(x);for(const e of o.eyes||[])S.e([e.c[0]+e.f[0]*e.r*.42,e.c[1]+e.f[1]*e.r*.42,e.c[2]+e.f[2]*e.r*.42],e.r,{op:1,k:e.r*.45});
  const E=o.ear,R=o.HR;for(const s of SI){const e=s>0?'l':'r',a=J[B['e'+e+1]],q=J[B['e'+e+2]],i=B['e'+e+1],tp=[2*q[0]-a[0]+s*E.W*R*.3,2*q[1]-a[1],2*q[2]-a[2]];S.c([a[0],a[1]-E.L*R*.2,a[2]],q,E.W*R*1.2,E.W*R*.8,{b:[B.head,i,.1,.6,a,q],k:R*.14,tag:'ear',fz:.6,up:[0,0,1],fur:o.fE,fl:[s*.4,1,-.2]});S.c(q,tp,E.W*R*.8,E.W*R*.22,{b:[i,i+1,-.3,.4],k:R*.05,tag:'ear',fz:.6,up:[0,0,1],fur:o.fE,fl:[s*.4,1,-.2]});}
  return S;}
LINES.owl={build:owlBuild,shape:st=>dogShape(st,(s,p)=>({bird:1,rear:0,nup:.10,hipUp:.02,flexH:1.5,legsF:0,gait:'fly',wag:.12,smile:.25,headFn:owlHead,TY:p([.262,.370,.520,.660,.780]),TR:p([.185,.225,.285,.352,.420]),TW:p([.178,.192,.232,.315,.410]),TL:p([.24,.27,.32,.40,.48]),PW:.05,PH:p([.050,.056,.070,.092,.115]),LR:p([.034,.036,.044,.062,.084]),hx:p([.075,.085,.108,.150,.200]),HR:p([.225,.228,.252,.290,.325]),hUp:.44,hFw:.10,
    wg:p([.085,.115,.165,.215,.260]),wf:.30,wt:p([.07,.15,.27,.36,.44]),fB:p([.050,.040,.036,.036,.038]),fN:p([.050,.045,.044,.046,.050]),fH:p([.040,.030,.026,.026,.026]),fL:p([.030,.022,.018,.018,.018]),fE:p([.03,.03,.03,.03,.03]),
    head:{my:-.18,mh:.10,mz:.60,ml:.30,mw:.20,ph:0,eye:{r:p([.360,.350,.320,.300,.290]),x:p([.43,.43,.42,.42,.42]),y:p([.04,.05,.06,.07,.07]),dx:.16,out:.24,tip:.02,deep:.56,iris:.90,pupil:p([.60,.54,.46,.43,.42]),up:p([.86,.84,.78,.74,.72]),lo:-.82,shut:-.25,tilt:p([.02,.03,.05,.06,.06]),au:.14,as:-.22,al:.10},nose:{w:.12}},
    ear:{x:p([.50,.52,.56,.58,.58]),y:p([.66,.68,.68,.68,.68]),z:.10,d:[.42,1,-.15],L:p([.18,.34,.66,.78,.84]),W:p([.12,.15,.19,.20,.21]),n:[0,0,1],rr:0,rt:0,rp:0},tail:{L:p([.06,.12,.24,.32,.38]),r:.05,a:-1.0,b:.25,y:-.55,z:.55,rp:0,rc:0},
    fixJ(J,o){const {TY,TR,TW}=o,q=o.wg;J[B.hip]=[0,TY-TR*.35,0];J[B.mid]=[0,TY-TR*.1,0];J[B.chest]=[0,TY+TR*.30,0];J[B.neck]=[0,TY+TR*.62,0];J[B.neckb]=[0,TY+TR*.72,0];const h=[0,TY+TR*.82,.0],d=[0,h[1]-J[B.head][1],h[2]-J[B.head][2]];for(const b of[B.head,B.jaw,B.el1,B.el2,B.er1,B.er2,B.g1,B.g2,B.g3])J[b]=[J[b][0],J[b][1]+d[1],J[b][2]+d[2]];o.C=[0,o.C[1]+d[1],o.C[2]+d[2]];const C=o.C,R=o.HR;o.HP=(x,y,z)=>[C[0]+R*x,C[1]+R*y,C[2]+R*z];o.JQ=o.HP;J[B.jaw]=o.HP(0,-.24,.62);
      for(const s of SI){const e=s>0?'l':'r',y=TY+TR*.46,x=TW*.80;J[B['f'+e+0]]=[s*x*.7,y,-.01];J[B['f'+e+1]]=[s*x,y,-.01];J[B['f'+e+2]]=[s*(x+q*1.35),y,-.01];J[B['f'+e+3]]=[s*(x+q*2.55),y,-.01];const X=s*o.hx,Q=o.PH;J[B['h'+e+1]]=[X,TY-TR*.55,.0];J[B['h'+e+2]]=[X,max(Q*2.0,(TY-TR)*.75+Q*.6),.035];J[B['h'+e+3]]=[X,max(Q*1.25,(TY-TR)*.42),-.02];J[B['h'+e+4]]=[X,Q*.42,.02];}
      const T=[0,TY-TR*.62,-TW*.62];o.TP=[];let a=o.tail.a,p=T;for(let i=0;i<7;i++){o.TP.push(p);if(i<6)J[B['t'+(i+1)]]=p;p=[0,p[1]+sin(a)*o.tail.L/6,p[2]-cos(a)*o.tail.L/6];a+=o.tail.b/6;}o.mouthAt=o.HP(0,-.26,.92);},
    solve(r,P){for(let i=0;i<2;i++){const s=i?-1:1,b=BF[i],f=P.flap,w=P.wing,A=P.arm,g=P.pump;const q=(fold,fly,flex)=>s*mix(mix(fold,fly,w),flex,A);r.fk(b,0,0,q(-.10,.10*sin(f),.05));r.fk(b+1,0,s*mix(.18*(1-w),.10,A),q(-1.40,.12+.80*sin(f),.02+.14*g));r.fk(b+2,0,s*mix(.10*(1-w),0,A),q(-.04,.05+.50*sin(f-.75),1.36+.22*g));r.fk(b+3,0,0,q(.02,.05+.45*sin(f-1.35),.42+.2*g));}}})),
  look:st=>({ir:st<3?'#c9851c':'#d9701a',ir2:st<3?'#ffe07a':'#ffc04a',lid:st<2?'#d9cfc2':'#b98d5c',eyeRim:'#2a1c16',nose:'#4a3d36',claw:0,collar:'#3f8fd8',tag:'star',spec:.10,shine:12,colr:{at:.2,gap:.02},col5:{at:.15,gap:.02,h:.10,t:.03},pat0:1}),
  parts(P,o,k,S0,S1,st){const R=o.HR,c0=col('#4b3f3a'),c1=col('#e0a53c'),H=(x,y,z)=>o.HP(x,y,z);{const S=new Sculpt();S.c(H(0,-.08,.80),H(0,-.24,1.02),R*.135,R*.075,{fx:.85,k:R*.05});S.c(H(0,-.24,1.02),H(0,-.42,1.00),R*.078,R*.022,{fx:.85,k:R*.05});P.sculpt(S,R*.030,B.head,(x,y,z,nx,ny,nz,ao)=>[mixc(c1,c0,sm(-.16,-.44,(y-o.C[1])/R)),[.62,0,.1]]);}{const S=new Sculpt();S.c(H(0,-.26,.72),H(0,-.36,.93),R*.095,R*.035,{fx:.95,fz:.6,k:.01});P.sculpt(S,R*.030,B.jaw,()=>[mixc(c1,c0,.25),[.55,0,.1]]);}
    P.ball(H(0,-.27,.84),[R*.055,R*.018,R*.10],[.90,.45,.50],[.5,0,.5],B.jaw,8);for(const s of SI){const e=s>0?'l':'r',b=B['h'+e+4],t=o.J[b],Q=o.PH;for(let i=0;i<3;i++){const v=(i-1)*.5;P.ball([t[0]+sin(v)*Q*1.52,Q*.24,t[2]+cos(v)*Q*1.62],[Q*.10,Q*.13,Q*.26],col('#3a302c'),[.6,0,0],b,7,[.45,v,0]);}}
    o.N1=o.HR*.62;o.fN=.03;if(st>1){const S=[S0,S1];for(const s of S)for(const q of s.l)q.coll=q.tag===TI.neck||q.tag===TI.torso;neckwear(P,o,k,S0,S1,st);}},
  paint(st,o,k,M){const y=st===1,br=col(y?'#b9aea2':st===2?'#a5835f':'#94683c'),dk=col(y?'#8d8177':'#4a3022'),bf=col(y?'#f4efe6':'#ecca94'),w=col('#fff6e6'),ft=col('#eeb43e'),S=o.TR/.285,sp=scatter(M,(x,Y,z)=>.092*S,61);return v=>{const z=zone(v,o),n=blot(v,8,4)*.4,q=sp.near(v.x,v.y,v.z),p=sp.pts[IX]||[v.x,v.y,v.z];const front=z.belly+(v.m[TI.torso]+z.neck)*sm(-.05,.45,v.nz+n*.4);let c=mixc(br,bf,clamp(front,0,1));c=mixc(c,dk,clamp((v.m[TI.torso]+z.neck)*sm(.2,-.8,v.nz)*.35,0,1));
      /* streaks on the breast, bars on the wings */const X=v.x-p[0],Y=v.y-p[1],Z=v.z-p[2];let f=y?-.05:.020*S-hyp(X*1.9,Y*.55,Z*1.9);if(v.m[TI.wing]>.5){const s=(abs(v.x)+blot(v,7,2)*.06)/(.085*S);f=(.24-abs(s-floor(s)-.5))*.085*S*(y?.3:1)-(y?.03:0);c=mixc(br,bf,.18+.3*n);}
      if(z.tail>.4){const s=v.y/(.06*S);f=(.24-abs(s-floor(s)-.5))*.06*S;}if(z.leg>.4)c=mixc(c,bf,.6);if(z.leg>.4&&v.m[TI.pawh]<.4)f=-.05;const pw=v.m[TI.pawh];if(pw>.45){c=mixc(c,ft,sm(.45,.7,pw));f=-.05;v.fur=0;}
      if(z.face>.3){/* the pale face with a dark frame, white brows that meet over the beak */const e=hypot2((z.az-.50)*.95,z.el-.04);c=mixc(c,mixc(bf,w,.45),z.face*sm(.66,.52,e)*sm(.1,.4,z.hz));f=(z.face>.5&&z.hz>-.1?.050-abs(e-.70)*.9:-.1)*o.HR*(y?.4:.9)-(y?.012:0)+n*.01;if(z.el>.75)f=max(f,.012*S-hyp(X*1.6,Y,Z*1.6));c=mixc(c,w,z.face*sm(.16,.06,abs(z.el-.12-z.az*.75))*sm(.62,.45,z.az)*sm(.2,.5,z.hz)*.95);if(z.az<.62&&z.el<.5&&e<.6)f=-.05;}
      if(z.ear>.4){c=mixc(c,dk,.75);f=-.05;}v.a=c;v.b=dk;v.f=f;faceFur(v,o,z.hx,z.hy,z.hz);collarFur(v,o);};}};
/* ---- drawing: own small WebGL2 code ---- */
const GH=`#version 300 es
precision highp float;precision highp int;precision highp sampler3D;
`;
const SKIN=GH+`
layout(location=0)in vec3 aP0;layout(location=1)in vec3 aP1;layout(location=2)in vec4 aN0;layout(location=3)in vec4 aN1;layout(location=4)in uvec4 aJ;layout(location=5)in vec4 aW;
layout(location=6)in vec4 aA;layout(location=7)in vec4 aB;layout(location=8)in vec4 aF;layout(location=9)in vec4 aM;layout(location=10)in vec4 aX;
uniform mat4 uVP;uniform vec4 uBn[108];uniform float uBulk,uFur,uShells,uGrow;uniform vec4 uMo;uniform vec3 uLag;uniform float uAo;
out vec3 vR,vN,vW,vA,vB,vT;out vec4 vO,vQ;
vec3 lin(vec3 c){return c*(c*(c*.305306+.682171)+.012523);}
void main(){vec3 p=mix(aP0,aP1,uBulk),n=normalize(mix(aN0.xyz,aN1.xyz,uBulk));float t=uShells>0.?(float(gl_InstanceID)+1.)/uShells:0.;float L=aA.a*${FURMAX}*uFur;
  p+=n*(dot(aM,uMo)+uGrow);vec3 f=aF.xyz;float fl=length(f);vec3 T=n*(1.-.45*fl)+f*(.35+.9*t);p+=(n*t*(1.-.42*fl*t)+f*(.30*t+.70*t*t))*L;
  ivec4 j=ivec4(aJ)*3;vec4 a=uBn[j.x]*aW.x+uBn[j.y]*aW.y+uBn[j.z]*aW.z+uBn[j.w]*aW.w,b=uBn[j.x+1]*aW.x+uBn[j.y+1]*aW.y+uBn[j.z+1]*aW.z+uBn[j.w+1]*aW.w,c=uBn[j.x+2]*aW.x+uBn[j.y+2]*aW.y+uBn[j.z+2]*aW.z+uBn[j.w+2]*aW.w;
  vec4 q=vec4(p,1.);vec3 w=vec3(dot(a,q),dot(b,q),dot(c,q));w+=uLag*(t*t*L);w.y=max(w.y,.0015);
  vN=vec3(dot(a.xyz,n),dot(b.xyz,n),dot(c.xyz,n));vT=vec3(dot(a.xyz,T),dot(b.xyz,T),dot(c.xyz,T));vW=w;vR=aP0;vA=lin(aA.rgb);vB=lin(aB.rgb);
  vO=vec4(mix(mix(aN0.w,aN1.w,uBulk),1.,uAo),mix(aX.y,aX.z,uBulk)*2.-1.,aF.w*${LIPS},L);vQ=vec4(aB.a*.2-.1,aX.x,t,aX.w);gl_Position=uVP*vec4(w,1.);}`;
const LIGHT=`
uniform vec3 uEye,uKey,uRim,uKeyC,uRimC,uSky,uGnd;uniform vec4 uGlow;uniform float uOrtho,uExp;uniform vec3 uFwd;
vec3 view(vec3 w){return uOrtho>.5?-uFwd:normalize(uEye-w);}
vec3 tone(vec3 c){c*=uExp;vec3 x=max(c-.70,0.);c=min(c,.70)+.30*(1.-exp(-x/.30));return mix(c*12.92,1.055*pow(max(c,1e-5),vec3(.41667))-.055,step(.0031308,c));}
vec3 glow(vec3 c,vec3 N,vec3 V){float r=pow(1.-clamp(dot(N,V),0.,1.),1.6);return mix(c,uGlow.rgb*(.95+.08*r),clamp(uGlow.a*(1.+r*.6),0.,1.));}`;
const FUR_FS=GH+`
in vec3 vR,vN,vW,vA,vB,vT;in vec4 vO,vQ;out vec4 o;uniform sampler3D uNs;uniform float uFq,uShells,uSharp,uShine,uSpec,uFuzz,uClay;uniform vec4 uPat;uniform vec3 uMouth,uLipC;uniform vec4 uPh[2];
uniform vec4 uEyeA,uEyeB;uniform float uArm;uniform vec3 uRimEye;`+LIGHT+`
void main(){float t=vQ.z,L=vO.w;vec4 n=texture(uNs,vR*uFq);float cl=texture(uNs,vR*uFq*.19+.37).b,lg=smoothstep(.02,.07,L);
  float c2=texture(uNs,vR*uFq*.43+.11).b;float h=n.r*mix(1.,.36+.75*cl+.62*c2,.30+.62*lg);
  float al=1.;if(uShells>0.){if(L<.0022)discard;float th=pow(t,1.5)*.80;al=clamp((h-th)*uSharp+.5,0.,1.);if(al<.10)discard;}
  vec3 N=normalize(vN),V=view(vW),T=normalize(vT);if(dot(N,V)<-.20)N=-N;
  /* coat */
  float jit=(n.g-.5);float e=vQ.x+jit*uFuzz;float pm;
  if(uPat.x<.5)pm=smoothstep(-.0065,.0065,e);else{float d=vQ.x*10.+.0;float ring=smoothstep(uPat.y-uPat.z,uPat.y-uPat.z*.35,d+jit*.10)*(1.-smoothstep(uPat.y+uPat.z*.35,uPat.y+uPat.z,d+jit*.10));pm=ring*smoothstep(uPat.w-.12,uPat.w+.12,vQ.y+jit*.2);}
  vec3 A=mix(vA,vB,pm);if(uPat.x>.5){float ins=1.-smoothstep(uPat.y-uPat.z,uPat.y,vQ.x*10.+jit*.1);A=mix(A,mix(A,vB,.20),ins);}
  A*=1.+jit*.26*(.4+.6*lg)+(cl-.5)*.36*lg+(c2-.5)*.30*lg;
  float dep=uShells>0.?t:0.;float ro=mix(mix(.62,.40,lg),1.06,pow(dep,.75));ro=mix(1.,ro,smoothstep(.004,.018,L));
  /* skin that shows: inside of the mouth, lips, ears */
  float lip=vO.z;vec3 mouthC=uMouth*(.35+.65*vO.x);float inn=1.-smoothstep(.003,.010,lip);A=mix(A,uLipC,(1.-smoothstep(.012,.030,lip)));A=mix(A,mouthC,inn);ro=mix(ro,1.,1.-smoothstep(.01,.04,lip));
  /* the line under the nose */
  vec3 pa=vR-uPh[0].xyz,ba=uPh[1].xyz-uPh[0].xyz;float hh=clamp(dot(pa,ba)/max(dot(ba,ba),1e-6),0.,1.);float ph=length((pa-ba*hh)*vec3(1.,1.,.55));A=mix(A,uLipC,(1.-smoothstep(uPh[0].w*.6,uPh[0].w*1.3,ph))*uPh[1].w);
  /* dark rims round the eyes */
  float ed=min(length(vR-uEyeA.xyz)/uEyeA.w,length(vR-uEyeB.xyz)/uEyeB.w);A=mix(A,uRimEye,(1.-smoothstep(1.0,1.16,ed))*.9);
  if(uClay>.5){A=vec3(.62,.60,.58);ro=1.;}
  float ao=vO.x,cv=vO.y;float cre=mix(1.,mix(.60,.82,uArm),smoothstep(.02,.55,cv))*mix(1.,1.10,smoothstep(.05,.5,-cv));
  float s2=texture(uNs,(vR+uKey*.0045)*uFq).r;float ss=mix(1.,clamp(.62+(n.r-s2)*1.5+t*.35,.35,1.18),smoothstep(.004,.02,L));
  float nl=dot(N,uKey);float d=clamp((nl+.38)/1.38,0.,1.);d=mix(d,d*d*(3.-2.*d),.55);
  vec3 term=mix(vec3(1.),vec3(1.18,.92,.80),smoothstep(.0,.35,d)*(1.-smoothstep(.35,.8,d))*.5);/* a warm edge where light turns to shade */
  vec3 li=uKeyC*d*term*mix(ao,1.,.40)*ss+mix(uGnd,uSky,N.y*.5+.5)*mix(.25,1.,ao);
  float nv=clamp(dot(N,V),0.,1.);float fr=pow(1.-nv,2.6)*smoothstep(-.35,.55,dot(N,uRim))*mix(.35,1.,ao);
  vec3 H=normalize(uKey+V);float th=dot(T,H);float sp=pow(max(1.-th*th,0.),uShine)*smoothstep(-.1,.5,nl)*uSpec*(.35+.65*dep)*ao*n.r;
  vec3 c=A*li*ro*cre+uRimC*fr*(.28+.72*dep)*(.30+.70*sqrt(max(A,vec3(0.))))+uKeyC*sp;
  c=glow(tone(c),N,V);o=vec4(c,al);}`;
const HARD_FS=GH+`
in vec3 vR,vN,vW,vA,vB,vT;in vec4 vO,vQ;out vec4 o;`+LIGHT+`
vec3 env(vec3 r){vec3 c=mix(uGnd*1.2,uSky*1.25,smoothstep(-.5,.7,r.y));vec3 q=r-uKey*dot(r,uKey);float b=smoothstep(.80,.93,dot(r,uKey));c+=uKeyC*b*1.6;c+=uRimC*smoothstep(.55,.95,dot(r,uRim))*.8;return c;}
void main(){vec3 N=normalize(vN),V=view(vW);if(dot(N,V)<0.)N=-N;float gl=vQ.y,me=vO.y*.5+.5,so=vQ.w;/* gloss, metal, soft */
  float ao=vO.x,nl=dot(N,uKey),w=mix(.15,.6,so),d=clamp((nl+w)/(1.+w),0.,1.);vec3 li=uKeyC*d*mix(ao,1.,.3)+mix(uGnd,uSky,N.y*.5+.5)*mix(.3,1.,ao);float nv=clamp(dot(N,V),0.,1.);
  vec3 R=reflect(-V,N),e=env(R),H=normalize(uKey+V);float F=mix(.04,1.,pow(1.-nv,5.));vec3 c=vA*li*(1.-me*.75);c+=mix(vec3(F),vA,me)*e*mix(.25,1.,gl)*ao;c+=uKeyC*pow(max(dot(N,H),0.),mix(6.,160.,gl*gl))*mix(.05,.9,gl)*mix(vec3(1.),vA*1.6,me);
  c+=uRimC*pow(1.-nv,3.)*smoothstep(-.3,.6,dot(N,uRim))*.45*ao;c+=vA*so*.10;o=vec4(glow(tone(c),N,V),1.);}`;
/* eyes and lids share one round mesh; what is lid and what is eye is decided per dot */
const EYE_VS=GH+`
layout(location=0)in vec3 aP;uniform mat4 uVP;uniform vec4 uM[3];uniform vec3 uC;uniform mat3 uE;uniform float uR;out vec3 vL,vN,vW;
void main(){vec3 p=uC+uE*(aP*uR);vec4 q=vec4(p,1.);vec3 w=vec3(dot(uM[0],q),dot(uM[1],q),dot(uM[2],q)),n=uE*aP;vN=vec3(dot(uM[0].xyz,n),dot(uM[1].xyz,n),dot(uM[2].xyz,n));vW=w;vL=aP;gl_Position=uVP*vec4(w,1.);}`;
const EYE_FS=GH+`
in vec3 vL,vN,vW;out vec4 o;uniform float uLidOn;uniform vec4 uLid;uniform vec4 uArch;uniform vec3 uGz,uIr,uIr2,uLc,uLine;uniform vec4 uIs;uniform float uSide;uniform vec3 uFwdR,uFwdU;`+LIGHT+`
vec3 lin(vec3 c){return c*(c*(c*.305306+.682171)+.012523);}
void main(){vec3 L=normalize(vL),N=normalize(vN),V=view(vW);
  float up=uLid.x+uLid.z*L.x*uSide-uArch.x*L.x*L.x,lo=uLid.y+uLid.w*L.x*uSide+uArch.y*L.x*L.x;
  if(uLidOn>.5){float a=L.y-up,b=lo-L.y,m=max(a,b);float w=fwidth(m)*.7+.0005;float al=smoothstep(-w,w,m);if(al<.12||L.z<-.62)discard;
    float ao=smoothstep(-.7,.15,L.z);vec3 A=mix(lin(uLine),lin(uLc),smoothstep(.055,.13,m));float d=clamp((dot(N,uKey)+.4)/1.4,0.,1.);vec3 c=A*(uKeyC*d+mix(uGnd,uSky,N.y*.5+.5))*mix(.65,1.,ao);c+=uRimC*pow(1.-clamp(dot(N,V),0.,1.),3.)*smoothstep(-.3,.6,dot(N,uRim))*.3;o=vec4(glow(tone(c),N,V),al);return;}
  /* the coloured part lies a little behind the clear front */
  vec3 g=normalize(uGz),gx=normalize(cross(vec3(0.,1.,0.),g)),gy=cross(g,gx);vec2 p=vec2(dot(L,gx),dot(L,gy));float r=length(p)+(dot(L,g)<0.?2.:0.);float ri=uIs.x,rp=uIs.y;
  vec3 wh=vec3(.90,.885,.86);float q=r/ri;vec3 ir=mix(uIr2,uIr,smoothstep(.30,.95,q+p.y/ri*.42));float an=atan(p.y,p.x);ir*=1.+.10*sin(an*23.+sin(an*7.)*2.)*smoothstep(.3,.6,q);ir=mix(ir,ir*.28,smoothstep(.74,1.,q));ir+=uIr2*.55*smoothstep(.75,.15,length(p-vec2(0.,-ri*.52))/ri);
  float w=fwidth(r)+.004;vec3 c=mix(ir,wh,smoothstep(ri-w,ri+w,r));c=mix(vec3(.012,.010,.016),c,smoothstep(rp-w*1.6,rp+w*1.6,r));
  float sh=smoothstep(.0,.42,up-L.y)*smoothstep(-.05,.25,L.y-lo);float d=clamp((dot(N,uKey)+.6)/1.6,0.,1.);c*=(uKeyC*d*.72+mix(uGnd,uSky,N.y*.5+.5)*.85)*mix(.50,1.,sh);
  /* lights in the eye: one big soft window, one small dot, a faint bow below */
  vec3 K=normalize(uIs.z*.0+vec3(-.36,.46,.82)),K2=normalize(vec3(.40,-.34,.86));
  vec2 s=vec2(dot(N,uFwdR),dot(N,uFwdU));float h1=1.-smoothstep(.150*uIs.w,.195*uIs.w,length((s-vec2(-.20,.27))*vec2(1.,1.12))),h2=1.-smoothstep(.055*uIs.w,.090*uIs.w,length(s-vec2(.20,-.20)));
  vec3 cc=tone(c);cc=mix(cc,vec3(1.),h1*.97);cc=mix(cc,vec3(1.),h2*.80);float fr=pow(1.-clamp(dot(N,V),0.,1.),3.);cc+=vec3(.35,.45,.60)*fr*.35;o=vec4(glow(cc,N,V),1.);}`;
const BLOB_VS=GH+`layout(location=0)in vec2 aP;uniform mat4 uVP;uniform vec4 uBl[8];uniform vec4 uBa[8];out vec2 vP;out float vK;void main(){vec4 b=uBl[gl_InstanceID],a=uBa[gl_InstanceID];vec2 q=aP*b.zw;float c=cos(a.y),s=sin(a.y);q=vec2(q.x*c+q.y*s,q.y*c-q.x*s);vP=aP;vK=a.x;gl_Position=uVP*vec4(b.x+q.x,.0,b.y+q.y,1.);}`;
const BLOB_FS=GH+`in vec2 vP;in float vK;out vec4 o;uniform vec3 uSh;void main(){float r=length(vP);float a=smoothstep(1.,0.,r);a=a*a*(3.-2.*a)*vK;o=vec4(uSh*a,a);}`;
const HALO_FS=GH+`in vec3 vR,vN,vW,vA,vB,vT;in vec4 vO,vQ;out vec4 o;uniform vec4 uGlow;void main(){o=vec4(uGlow.rgb*uGlow.a,uGlow.a*.45);}`;
/* little lights: 0 soft dot, 1 star, 2 ring on the ground, 3 ray, 4 heart, 5 puff of dust */
const FX_VS=GH+`layout(location=0)in vec2 aP;layout(location=1)in vec4 iA;layout(location=2)in vec4 iB;layout(location=3)in vec4 iC;uniform mat4 uVP;uniform vec3 uR,uU;out vec2 vP;out vec4 vC;out float vK;void main(){float c=cos(iB.x),s=sin(iB.x);vec2 q=vec2(aP.x*c-aP.y*s,aP.x*s+aP.y*c)*iA.w;vec3 w=iA.xyz;vK=iB.y;
  if(iB.y>1.5&&iB.y<2.5)w+=vec3(aP.x,0.,aP.y)*iA.w;else if(iB.y>2.5&&iB.y<3.5){vec2 d=vec2(c,s),n=vec2(-s,c);vec2 r=d*(aP.y*.5+.5)*iA.w+n*aP.x*iB.z*(aP.y*.5+.5);w+=uR*r.x+uU*r.y;}else w+=uR*q.x+uU*q.y;vP=aP;vC=iC;gl_Position=uVP*vec4(w,1.);}`;
const FX_FS=GH+`in vec2 vP;in vec4 vC;in float vK;out vec4 o;void main(){float r=length(vP),a;float add=.25;if(vK<.5){a=smoothstep(1.,0.,r);a*=a;}else if(vK<1.5){float s=max(0.,1.-r);a=pow(max(0.,1.-abs(vP.x)*abs(vP.y)*26.),3.)*s*s+smoothstep(.35,0.,r);add=.5;}else if(vK<2.5)a=smoothstep(.70,.86,r)*smoothstep(1.,.88,r);else if(vK<3.5)a=smoothstep(1.,.2,abs(vP.x))*smoothstep(1.,-1.,vP.y);
  else if(vK<4.5){vec2 p=vP*1.15;p.y-=.12;p.x=abs(p.x);float d=length(p-vec2(clamp(p.x,0.,.42),.22+.0*p.x))-.0;d=min(length(p-vec2(.36,.28))-.38,max(p.x*.80-p.y*.0+abs(p.y-.0)*.0-.72,max(dot(p-vec2(.62,.02),normalize(vec2(.78,-.62))),p.y-.30)));a=smoothstep(.04,-.04,d);add=1.;}else{a=smoothstep(1.,.1,r)*.8;add=1.;}
  a*=vC.a;o=vec4(vC.rgb*a,a*add);}`;
const QUAD_VS=GH+`layout(location=0)in vec2 aP;uniform float uZ;out vec2 vP;void main(){vP=aP*.5+.5;gl_Position=vec4(aP,uZ,1.);}`;
const FILL_FS=GH+`out vec4 o;void main(){o=vec4(1.);}`;

/* strands: every cell of a wrapping 3D grid holds one hair. r: how high the hair still is at this spot, g: its own random number, b: slow clouds for tufts */
let NOISE=null;function noise3(){if(NOISE)return NOISE;const S=64,C=16,q=S/C,D=new Uint8Array(S*S*S*4),r=rng(77);const px=[],id=[];for(let i=0;i<C*C*C;i++){px.push((r()*.86+.07),(r()*.86+.07),(r()*.86+.07));id.push(r());}
  const best=new Float32Array(S*S*S).fill(9);for(let z=0;z<C;z++)for(let y=0;y<C;y++)for(let x=0;x<C;x++){const i=x+y*C+z*C*C,cx=(x+px[i*3])*q,cy=(y+px[i*3+1])*q,cz=(z+px[i*3+2])*q,R=q*1.15,hh=.62+.38*id[(i*7)%id.length];
    for(let c=floor(cz-R);c<=cz+R;c++)for(let b=floor(cy-R);b<=cy+R;b++)for(let a=floor(cx-R);a<=cx+R;a++){const d=hyp(a+.5-cx,b+.5-cy,c+.5-cz)/R;if(d>1)continue;const k=(a&63)+(b&63)*S+(c&63)*S*S;const v=d/hh;if(v<best[k]){best[k]=v;D[k*4]=clamp(1-d*d*.55-d*.45,0,1)*hh*255;D[k*4+1]=id[i]*255;}}}
  /* clouds that wrap */const G=8,cv=[];for(let i=0;i<G*G*G;i++)cv.push(r());const g=(x,y,z)=>cv[(x&7)+(y&7)*8+(z&7)*64],s3=t=>t*t*(3-2*t);
  for(let z=0;z<S;z++)for(let y=0;y<S;y++)for(let x=0;x<S;x++){let v=0,a=.66;for(let o=0;o<2;o++){const f=(o?8:4)/S,X=x*f,Y=y*f,Z=z*f,i=floor(X),j=floor(Y),k=floor(Z),u=s3(X-i),w=s3(Y-j),t=s3(Z-k),M=o?7:3;const G3=(a,b,c)=>g((a&M)+o,(b&M)+o*2,(c&M)+o*3);v+=a*mix(mix(mix(G3(i,j,k),G3(i+1,j,k),u),mix(G3(i,j+1,k),G3(i+1,j+1,k),u),w),mix(mix(G3(i,j,k+1),G3(i+1,j,k+1),u),mix(G3(i,j+1,k+1),G3(i+1,j+1,k+1),u),w),t);a=.34;}D[(x+y*S+z*S*S)*4+2]=clamp((v-.5)*1.7+.5,0,1)*255;D[(x+y*S+z*S*S)*4+3]=255;}
  return NOISE=D;}

const LIGHTS={/* live page */live:{key:[-.52,.70,.50],rim:[.62,.42,-.66],keyC:[1.62,1.44,1.20],rimC:[.62,.80,1.10],sky:[.50,.58,.74],gnd:[.34,.30,.27],exp:1},/* pictures for the run, like the other creatures there */bake:{key:[-.46,.80,.40],rim:[.55,.55,-.62],keyC:[1.62,1.48,1.28],rimC:[.55,.70,.95],sky:[.62,.70,.84],gnd:[.36,.34,.34],exp:1.04}};
const nrm=v=>{const l=hyp(v[0],v[1],v[2]);return [v[0]/l,v[1]/l,v[2]/l];};
class Gfx{
  constructor(gl){this.gl=gl;this.forms=new Map();this.init();}
  prog(v,f){const g=this.gl,mk=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o;},p=g.createProgram(),a=mk(g.VERTEX_SHADER,v),b=mk(g.FRAGMENT_SHADER,f);g.attachShader(p,a);g.attachShader(p,b);g.linkProgram(p);
    if(!g.getProgramParameter(p,g.LINK_STATUS)&&!g.isContextLost())throw new Error('pet shader: '+(g.getShaderInfoLog(a)||'')+(g.getShaderInfoLog(b)||'')+(g.getProgramInfoLog(p)||''));const u={},n=g.getProgramParameter(p,g.ACTIVE_UNIFORMS)||0;for(let i=0;i<n;i++){const q=g.getActiveUniform(p,i),k=q.name.replace(/\[0\]$/,'');u[k]=g.getUniformLocation(p,q.name);}return {p,u};}
  init(){const g=this.gl;this.fur=this.prog(SKIN,FUR_FS);this.hard=this.prog(SKIN,HARD_FS);this.eye=this.prog(EYE_VS,EYE_FS);this.blob=this.prog(BLOB_VS,BLOB_FS);this.fill=this.prog(QUAD_VS,FILL_FS);this.halo=this.prog(SKIN,HALO_FS);this.fxp=this.prog(FX_VS,FX_FS);
    {const a=this.fa=g.createVertexArray(),q=g.createBuffer(),b=this.fb=g.createBuffer();g.bindVertexArray(a);g.bindBuffer(g.ARRAY_BUFFER,q);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,8,0);g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,96*48,g.DYNAMIC_DRAW);for(let i=0;i<3;i++){g.enableVertexAttribArray(i+1);g.vertexAttribPointer(i+1,4,g.FLOAT,false,48,i*16);g.vertexAttribDivisor(i+1,1);}g.bindVertexArray(null);}
    this.ns=g.createTexture();g.bindTexture(g.TEXTURE_3D,this.ns);g.pixelStorei(g.UNPACK_ALIGNMENT,1);g.texImage3D(g.TEXTURE_3D,0,g.RGBA8,64,64,64,0,g.RGBA,g.UNSIGNED_BYTE,noise3());g.generateMipmap(g.TEXTURE_3D);for(const w of[g.TEXTURE_WRAP_S,g.TEXTURE_WRAP_T,g.TEXTURE_WRAP_R])g.texParameteri(g.TEXTURE_3D,w,g.REPEAT);g.texParameteri(g.TEXTURE_3D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);g.texParameteri(g.TEXTURE_3D,g.TEXTURE_MAG_FILTER,g.LINEAR);
    /* round mesh for eyes */const V=[],I=[],n=28,m=18;for(let a=0;a<=m;a++)for(let b=0;b<=n;b++){const u=a/m*PI*.72,w=b/n*TAU;V.push(sin(u)*cos(w),sin(u)*sin(w),cos(u));if(a<m&&b<n){const i=a*(n+1)+b;I.push(i,i+n+1,i+1,i+1,i+n+1,i+n+2);}}
    this.ball=this.vao([[0,3,g.FLOAT,false,0]],new Float32Array(V),new Uint16Array(I),12);this.sq=this.vao([[0,2,g.FLOAT,false,0]],new Float32Array([-1,-1,1,-1,-1,1,1,1]),new Uint16Array([0,1,2,2,1,3]),8);}
  vao(at,v,i,st){const g=this.gl,a=g.createVertexArray(),b=g.createBuffer(),c=g.createBuffer();g.bindVertexArray(a);g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,v,g.STATIC_DRAW);g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,c);g.bufferData(g.ELEMENT_ARRAY_BUFFER,i,g.STATIC_DRAW);for(const [l,n,t,nm,o,int] of at){g.enableVertexAttribArray(l);if(int)g.vertexAttribIPointer(l,n,t,st,o);else g.vertexAttribPointer(l,n,t,nm,st,o);}g.bindVertexArray(null);return {a,b,c,n:i.length,t:i instanceof Uint32Array?g.UNSIGNED_INT:g.UNSIGNED_SHORT};}
  up(m){const g=this.gl,F=g.FLOAT,BY=g.BYTE,U=g.UNSIGNED_BYTE;return this.vao([[0,3,F,false,0],[1,3,F,false,12],[2,4,BY,true,24],[3,4,BY,true,28],[4,4,U,false,32,1],[5,4,U,true,36],[6,4,U,true,40],[7,4,U,true,44],[8,4,BY,true,48],[9,4,U,true,52],[10,4,U,true,56]],m.V,m.I,VS);}
  /* bring a pet onto the graphics chip once */
  form(f){let q=this.forms.get(f);if(!q){q={body:this.up(f.body),parts:this.up(f.parts)};this.forms.set(f,q);}return q;}
  drop(f){const q=this.forms.get(f),g=this.gl;if(!q)return;for(const v of[q.body,q.parts]){g.deleteVertexArray(v.a);g.deleteBuffer(v.b);g.deleteBuffer(v.c);}this.forms.delete(f);}
  common(P,c,L){const g=this.gl,u=P.u;g.useProgram(P.p);g.uniformMatrix4fv(u.uVP,false,c.vp);g.uniform3fv(u.uEye,c.eye);g.uniform3fv(u.uFwd,c.fwd);g.uniform1f(u.uOrtho,c.ortho?1:0);const k=L._k||(L._k=nrm(L.key)),r=L._r||(L._r=nrm(L.rim));g.uniform3fv(u.uKey,k);g.uniform3fv(u.uRim,r);g.uniform3fv(u.uKeyC,L.keyC);g.uniform3fv(u.uRimC,L.rimC);g.uniform3fv(u.uSky,L.sky);g.uniform3fv(u.uGnd,L.gnd);g.uniform1f(u.uExp,L.exp);}
  /* s: {f: form, bones, pose, bulk, cam, light, glow, shells, clay, shadow} into the buffer that is bound now */
  pet(s){const g=this.gl,f=s.f,q=this.form(f),c=s.cam,L=s.light||LIGHTS.live,P=s.pose,o=f.o,k=f.look;
    g.enable(g.DEPTH_TEST);g.depthFunc(g.LEQUAL);g.enable(g.CULL_FACE);g.cullFace(g.BACK);g.disable(g.BLEND);
    if(s.shadow){g.depthMask(false);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.disable(g.CULL_FACE);const B_=this.blob;g.useProgram(B_.p);g.uniformMatrix4fv(B_.u.uVP,false,c.vp);g.uniform4fv(B_.u.uBl,s.shadow.p);g.uniform4fv(B_.u.uBa,s.shadow.a);g.uniform3f(B_.u.uSh,.045,.06,.12);g.bindVertexArray(this.sq.a);g.drawElementsInstanced(g.TRIANGLES,6,g.UNSIGNED_SHORT,0,s.shadow.n);g.depthMask(true);g.disable(g.BLEND);g.enable(g.CULL_FACE);}
    if(s.halo){const p=this.halo,u=p.u;g.useProgram(p.p);g.uniformMatrix4fv(u.uVP,false,c.vp);g.uniform4fv(u.uBn,s.bones);g.uniform1f(u.uBulk,s.bulk);g.uniform1f(u.uShells,0);g.uniform1f(u.uFur,0);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.cullFace(g.FRONT);g.depthMask(false);g.bindVertexArray(q.body.a);for(let i=0;i<6;i++){const v=i/5;g.uniform1f(u.uGrow,(s.grow||0)+s.halo[4]*(.15+.85*v));g.uniform4f(u.uGlow,s.halo[0],s.halo[1],s.halo[2],s.halo[3]*(1-v*.75)*.34);g.drawElements(g.TRIANGLES,q.body.n,q.body.t,0);}g.depthMask(true);g.cullFace(g.BACK);g.disable(g.BLEND);}
    g.colorMask(true,true,true,false);const gl4=s.glow||ZERO4;
    const sk=p=>{const u=p.u;g.uniform4fv(u.uBn,s.bones);g.uniform1f(u.uBulk,s.bulk);g.uniform4f(u.uMo,P.bic,P.chk,P.bre,P.gul);g.uniform4fv(u.uGlow,gl4);g.uniform1f(u.uGrow,s.grow||0);g.uniform1f(u.uAo,P.arm*.92);};
    this.common(this.fur,c,L);sk(this.fur);let u=this.fur.u;g.activeTexture(g.TEXTURE0);g.bindTexture(g.TEXTURE_3D,this.ns);g.uniform1i(u.uNs,0);g.uniform1f(u.uFq,(k.fq||1)*o.fq);g.uniform1f(u.uFur,P.puff*(s.furk===undefined?1:s.furk));g.uniform3f(u.uLag,P.lagx,P.lagy,P.lagz);
    g.uniform1f(u.uArm,P.arm);g.uniform1f(u.uShine,k.shine||14);g.uniform1f(u.uSpec,k.spec===undefined?.10:k.spec);g.uniform1f(u.uFuzz,k.fuzz===undefined?.010:k.fuzz);g.uniform4fv(u.uPat,k.pat||ZERO4);g.uniform3fv(u.uMouth,k.mouthL);g.uniform3fv(u.uLipC,k.lipL);g.uniform4fv(u.uPh,f.phil);g.uniform4fv(u.uEyeA,f.eyeR[0]);g.uniform4fv(u.uEyeB,f.eyeR[1]);g.uniform3fv(u.uRimEye,k.eyeRimL);g.uniform1f(u.uClay,s.clay?1:0);
    g.uniform1f(u.uShells,0);g.bindVertexArray(q.body.a);g.drawElements(g.TRIANGLES,q.body.n,q.body.t,0);
    const n=s.clay?0:s.shells===undefined?16:s.shells;if(n>0){g.uniform1f(u.uShells,n);g.uniform1f(u.uSharp,s.sharp||3.2);g.enable(g.SAMPLE_ALPHA_TO_COVERAGE);g.drawElementsInstanced(g.TRIANGLES,q.body.n,q.body.t,0,n);g.disable(g.SAMPLE_ALPHA_TO_COVERAGE);}
    if(!s.bare){this.common(this.hard,c,L);sk(this.hard);g.uniform1f(this.hard.u.uShells,0);g.uniform1f(this.hard.u.uFur,0);g.bindVertexArray(q.parts.a);g.drawElements(g.TRIANGLES,q.parts.n,q.parts.t,0);this.eyes(s,L,gl4);}
    /* whatever was touched is solid: alpha 1 where depth was written */
    g.colorMask(false,false,false,true);g.depthMask(false);g.depthFunc(g.GREATER);g.useProgram(this.fill.p);g.uniform1f(this.fill.u.uZ,.99999);g.bindVertexArray(this.sq.a);g.drawElements(g.TRIANGLES,6,g.UNSIGNED_SHORT,0);g.depthFunc(g.LEQUAL);g.depthMask(true);g.colorMask(true,true,true,true);g.bindVertexArray(null);}
  /* D: 12 numbers a light: x,y,z,size, turn,kind,width,0, r,g,b,a */
  fx(c,D,n){if(!n)return;const g=this.gl,p=this.fxp;g.useProgram(p.p);g.uniformMatrix4fv(p.u.uVP,false,c.vp);g.uniform3fv(p.u.uR,c.right);g.uniform3fv(p.u.uU,c.up);g.bindBuffer(g.ARRAY_BUFFER,this.fb);g.bufferSubData(g.ARRAY_BUFFER,0,D,0,n*12);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);g.disable(g.CULL_FACE);g.enable(g.DEPTH_TEST);g.depthMask(false);g.bindVertexArray(this.fa);g.drawArraysInstanced(g.TRIANGLE_STRIP,0,4,n);g.bindVertexArray(null);g.depthMask(true);g.disable(g.BLEND);g.enable(g.CULL_FACE);}
  eyes(s,L,gl4){const g=this.gl,f=s.f,P=s.pose,k=f.look,c=s.cam,p=this.eye;this.common(p,c,L);const u=p.u;g.uniform4fv(u.uGlow,gl4);const h=this.hb||(this.hb=new Float32Array(12));for(let i=0;i<12;i++)h[i]=s.bones[B.head*12+i];g.uniform4fv(u.uM,h);g.uniform3fv(u.uFwdR,c.right);g.uniform3fv(u.uFwdU,c.up);g.uniform3fv(u.uIr,k.irL);g.uniform3fv(u.uIr2,k.ir2L);g.uniform3fv(u.uLine,k.eyeRim3);g.bindVertexArray(this.ball.a);
    for(let i=0;i<2;i++){const e=f.eyes[i],E=k.eye,sd=i?-1:1;g.uniform3fv(u.uC,e.c);g.uniformMatrix3fv(u.uE,false,e.E);g.uniform1f(u.uSide,sd);const sh=i?P.ur:P.ul,lo=i?P.lr:P.ll;
      const U=mix(E.up+P.wide*.25,E.shut,sh),D=mix(mix(E.lo-P.wide*.08,E.lo+.42,max(P.smile,lo)),E.shut-.015,sh*sh);g.uniform4f(u.uLid,U,D,mix(E.tilt+P.brow,E.tilt*.4,sh),mix(E.tiltLo||0,E.tilt*.4,sh));g.uniform4f(u.uArch,mix(E.au,E.as,sh),mix(E.al-.55*P.smile,-E.as,sh*sh),0,0);
      const gx=clamp(P.gx-sd*(E.cross||0),-.62,.62),gy=clamp(P.gy,-.45,.45);g.uniform3f(u.uGz,sin(gx)*cos(gy),sin(gy),cos(gx)*cos(gy));g.uniform4f(u.uIs,E.iris,E.pupil*P.pup,0,E.hl||1);g.uniform3fv(u.uLc,e.lid);
      g.uniform1f(u.uR,e.r);g.uniform1f(u.uLidOn,0);g.drawElements(g.TRIANGLES,this.ball.n,this.ball.t,0);g.uniform1f(u.uR,e.r*(E.lidR||1.085));g.uniform1f(u.uLidOn,1);g.enable(g.SAMPLE_ALPHA_TO_COVERAGE);g.disable(g.CULL_FACE);g.drawElements(g.TRIANGLES,this.ball.n,this.ball.t,0);g.enable(g.CULL_FACE);g.disable(g.SAMPLE_ALPHA_TO_COVERAGE);}}
}
const ZERO4=new Float32Array(4);

/* ---- camera ---- */
function camera(o){/* {yaw, elev, dist, fov, at:[x,y,z], asp} or {ortho: half height} */const c=o.out||{vp:new Float32Array(16),eye:new Float32Array(3),fwd:new Float32Array(3),right:new Float32Array(3),up:new Float32Array(3)};const ce=cos(o.elev),se=sin(o.elev),cy=cos(o.yaw||0),sy=sin(o.yaw||0),a=o.at;
  const f=[-sy*ce,-se,-cy*ce],r=[cy,0,-sy],u=[-sy*se,ce,-cy*se],d=o.dist||20;const e=[a[0]-f[0]*d,a[1]-f[1]*d,a[2]-f[2]*d];for(let i=0;i<3;i++){c.eye[i]=e[i];c.fwd[i]=f[i];c.right[i]=r[i];c.up[i]=u[i];}c.ortho=!!o.ortho;
  const tx=-(r[0]*e[0]+r[1]*e[1]+r[2]*e[2]),ty=-(u[0]*e[0]+u[1]*e[1]+u[2]*e[2]),tz=f[0]*e[0]+f[1]*e[1]+f[2]*e[2];/* view rows: r, u, -f */
  const v=[r[0],u[0],-f[0],0,r[1],u[1],-f[1],0,r[2],u[2],-f[2],0,tx,ty,tz,1];const n=max(.05,d-6),F=d+8,V=c.vp;let sx,sy2,zz,zw,wz,ww;const ox=o.ox||0,oy=o.oy||0;
  if(o.ortho){sy2=1/o.ortho;sx=sy2/o.asp;zz=-2/(F-n);zw=-(F+n)/(F-n);wz=0;ww=1;}else{sy2=1/Math.tan(o.fov/2);sx=sy2/o.asp;zz=-(F+n)/(F-n);zw=-2*F*n/(F-n);wz=-1;ww=0;}
  for(let i=0;i<4;i++){const x=v[i*4],y=v[i*4+1],z=v[i*4+2],w=v[i*4+3],W=wz*z+ww*w;V[i*4]=sx*x+ox*W;V[i*4+1]=sy2*y+oy*W;V[i*4+2]=zz*z+zw*w;V[i*4+3]=W;}return c;}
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
/* ---- how they move ---- every function only writes numbers into a pose. t seconds, u 0..1 through the move */
const bump=(a,b,c,d,u)=>sm(a,b,u)*(1-sm(c,d,u)),ez=u=>u*u*(3-2*u),back_=u=>{const c=1.6;u-=1;return 1+(c+1)*u*u*u+c*u*u;};
/* one foot over a stride: on the ground for the share d, then swinging forward */
function step(P,i,u,d,S,L,H){u-=floor(u);const k=i*3;if(u<d){const q=u/d;P.f[k+2]=S*(.5-q);P.f[k+1]=0;P.fr[i]=H*sm(.62,1,q)*.8;}else{const q=(u-d)/(1-d),e=ez(q);P.f[k+2]=S*(e-.5);P.f[k+1]=L*sin(PI*pow(q,.85));P.fr[i]=H*(.8*(1-sm(0,.55,q))+.35*sin(PI*q))-.25*H*sm(.7,1,q);}}
const GAITS={
  /* puppy: rocking-horse bounce, ears flying */
  bounce(P,u,o){const h=o.TY+o.TR,w=TAU*u,S=h*.62;step(P,2,u,.48,S,h*.20,.9);step(P,3,u+.07,.48,S,h*.20,.9);step(P,0,u+.50,.46,S,h*.22,.9);step(P,1,u+.58,.46,S,h*.22,.9);P.y=h*(.045+.085*sin(w*1-.6));P.pitch=.17*sin(w+.9);P.sp=-.13*sin(w+.9);P.hp=-.10*sin(w+.6);P.elr=-.55-.45*sin(w-.8);P.err=P.elr;P.elt=P.ert=-.3-.3*sin(w-1.4);P.tp=.25+.2*sin(w);P.ts=w*2;P.ty=.5;P.roll=.05*sin(w);},
  /* gallop: gather and stretch */
  gallop(P,u,o,k){k=k||1;const h=o.TY+o.TR,w=TAU*u,S=h*.95*k;step(P,2,u,.36,S,h*.17,1);step(P,3,u+.10,.36,S,h*.17,1);step(P,0,u+.46,.34,S,h*.21,1);step(P,1,u+.58,.34,S,h*.21,1);const a=sin(w+1.1);P.y=h*(.02+.055*sin(w*1-.5));P.pitch=.13*a;P.sp=-.24*k*sin(w+.5);P.np=.22-.10*a;P.hp=-.20-.05*a;P.elp=-.5-.25*a;P.erp=P.elp;P.elr=-.25-.25*a;P.err=P.elr;P.tp=-.25+.18*sin(w-.7);P.ty=.12;P.ts=w;P.jaw=.22;},
  /* the cheetah: longer, lower, the back bends like a bow */
  stretch(P,u,o){GAITS.gallop(P,u,o,1.32);const w=TAU*u;P.sp=-.44*sin(w+.5);P.y-=o.TY*.05;P.np=.55;P.hp=-.48;P.tp=-.10+.22*sin(w-.8);},
  /* heavy and proud: a big trot, shoulders rolling */
  trot(P,u,o){const h=o.TY+o.TR,w=TAU*u,S=h*.66;step(P,0,u,.54,S,h*.17,.95);step(P,3,u+.03,.54,S,h*.13,.95);step(P,1,u+.50,.54,S,h*.17,.95);step(P,2,u+.53,.54,S,h*.13,.95);P.y=h*.022*sin(w*2-.7);P.roll=.045*sin(w);P.pitch=.015*sin(w*2);P.sy=.07*sin(w);P.hy=-.05*sin(w);P.np=.03*sin(w*2+.4);P.hp=-.03*sin(w*2);P.elr=-.10-.12*sin(w*2-1);P.err=P.elr;P.tp=.10+.05*sin(w*2);P.ty=.26;P.ts=w;},
  plod(P,u,o){const h=o.TY+o.TR,w=TAU*u,S=h*.42;step(P,0,u,.70,S,h*.10,.5);step(P,3,u+.25,.70,S,h*.08,.5);step(P,1,u+.50,.70,S,h*.10,.5);step(P,2,u+.75,.70,S,h*.08,.5);P.roll=.06*sin(w);P.y=h*.012*sin(w*2);P.pitch=.02*sin(w*2+1);P.hy=.06*sin(w);P.np=.06+.05*sin(w*2);P.ty=.3;P.ts=w;},
  skip(P,u,o){GAITS.bounce(P,u,o);P.elr*=.4;P.err*=.4;P.elt*=.3;P.ert*=.3;P.y*=1.15;},
  fly(P,u,o){const w=TAU*u,h=o.TY+o.TR;P.wing=1;P.fold=0;P.flap=w;P.y=h*(.42-.09*cos(w-.5));P.pitch=.50;P.hp=-.42;P.elr=P.err=-.1;P.tp=-.25+.10*sin(w);for(let i=2;i<4;i++){P.f[i*3+1]=P.y+h*.04;P.f[i*3+2]=-h*.16;P.fr[i]=.8;}}
};
const GDUR={bounce:.42,gallop:.46,stretch:.44,trot:.62,plod:1.25,skip:.46,fly:.42};
/* pseudo-random but repeatable little habits */
const tick=(t,p,s)=>{const k=floor(t/p);return [t/p-k,h3(k,s,7)];};
function blink(t,s){let [u,r]=tick(t,2.9,s);u=(u-.15-r*.6)*2.9;let b=u>0&&u<.17?sin(u/.17*PI):0;if(r>.72){u-=.26;if(u>0&&u<.17)b=max(b,sin(u/.17*PI));}return b;}
function idle(P,t,o,id){const br=sin(t*2.3),z=o.HR/.234;P.bre=.0065*z*(.5+.5*br);P.y=-.004*z*(1-br);P.np=.012*br;const s=IDS_.indexOf(id)+1;P.ul=P.ur=blink(t,s);
  const [a,ra]=tick(t,4.3,s+20);const lk=bump(.10,.22,.62,.75,a)*(ra-.5)*.55;P.hy=lk;P.gx=lk*.55;P.hr=bump(.15,.3,.6,.8,a)*(ra>.7?.22:ra<.2?-.18:0);
  const [e,re]=tick(t,1.9,s+40),fl=e<.16?sin(e/.16*TAU*1.5)*(1-e/.16):0;if(re<.35)P.elp=fl*.30;else if(re>.68)P.erp=fl*.30;
  const wg=o.wag===undefined?1:o.wag;P.ts=t*(wg>.6?8.5:2.2);P.ty=(wg>.6?.34:.30)*wg*(.65+.35*sin(t*.9));P.tp=.05*sin(t*1.3);if(o.pant){P.jaw=o.rest.jaw+.05*sin(t*11)*(.6+.4*sin(t*.7));P.tg=.55+.12*sin(t*11);}else P.jaw=0;P.smile=o.smile||.12;}
const callD=o=>o.roar?o.roar+.30:.95,durOf=(n,o)=>n==='call'?callD(o):ACTS[n]||1;
const ACTS={chew:1.6,gulp:.8,happy:1.35,flex:2.9,call:.95,sit:2.8,sleep:4.2,sniff:1.4,no:1.0,spin:1.1,lick:1.3,shake:.7};
function act(P,n,u,o,t){const h=o.TY+o.TR,R=o.HR;switch(n){
  case'chew':{const k=bump(0,.08,.88,1,u),w=u*ACTS.chew*TAU*2.6,s=sin(w);P.jaw=mix(P.jaw,.14+.24*max(0,s),k);P.chk=.030*R/.234*k*(.5+.5*sin(w*.5));P.hr=.07*sin(w*.5)*k;P.hp+=.05*s*k;P.smile=max(P.smile,.75*k);P.ul=P.ur=max(P.ul,.18*k);P.tg*=1-k;P.gx*=1-k;P.hy*=1-k;P.ts=t*13;P.ty=max(P.ty,.4*(o.wag===undefined?1:o.wag));break;}
  case'gulp':{const k=bump(0,.25,.7,1,u);P.jaw*=1-k;P.tg*=1-k;P.np-=.18*k;P.hp-=.28*k;P.gul=.035*R/.234*sin(PI*clamp((u-.25)/.5,0,1));P.ul=P.ur=max(P.ul,.75*k);P.smile=.5*k;break;}
  case'lick':{const k=bump(0,.15,.85,1,u),w=u*TAU*2.2;P.jaw=.42*k;P.tg=mix(P.tg,.10+.5*max(0,-sin(w)),k);P.tcu=k*(.55+.45*sin(w));P.tgx=.55*k*sin(w*.5);P.hp-=.10*k;P.smile=.7*k;P.hr=.08*sin(w*.5)*k;break;}
  case'happy':{if(o.bird){const k=bump(0,.1,.85,1,u);GAITS.fly(P,u*4,o);P.wing=k;P.y*=.55*k;P.pitch*=k*.4;P.hp*=k*.3;for(let i=0;i<12;i++)P.f[i]*=.55*k;P.fr[2]*=k;P.fr[3]*=k;P.jaw=.6*k;P.smile=.8*k;break;}const w=u*2,q=w-floor(w),k=bump(0,.05,.9,1,u),j=sin(PI*clamp((q-.14)/.72,0,1)),c=q<.14?sin(q/.14*PI):q>.86?sin((q-.86)/.14*PI):0;P.y+=h*.20*j*k;for(let i=0;i<4;i++){P.f[i*3+1]=h*(.20*j)*k;P.f[i*3+2]=(i<2?.10:-.12)*h*j*k;P.fr[i]=.9*j*k;}P.sq=1-.13*c*k+.05*j*k;P.pitch=-.12*sin(TAU*q)*k;P.elr-=.7*j*k;P.err-=.7*j*k;P.elt-=.4*j*k;P.ert-=.4*j*k;P.ts=t*17;P.ty=.6*k;P.tp+=.3*k;P.jaw=mix(P.jaw,.62,k);P.smile=.85*k;P.ul=P.ur=max(P.ul,.45*j*k);P.tg=mix(P.tg,.5,k);break;}
  case'call':{const D=callD(o),s=u*D,a=bump(.02,.20,D-.42,D-.17,s),b=bump(0,.10,.14,.3,s);if(o.roar){P.sr+=.02*sin(s*46)*a;P.bre+=.006*a;}P.hp+=.12*b-.36*a;P.np-=.14*a;P.jaw=max(P.jaw*(1-a),a);P.sp-=.06*a;P.bre+=.012*b;P.y-=h*.02*b;P.tg*=1-a*.5;P.ul=P.ur=max(P.ul,.35*a);P.elp-=.3*a;P.erp-=.3*a;P.hr*=1-a;P.hy*=1-a;P.puff+=.12*a;break;}
  case'sit':{const k=bump(0,.16,.84,1,u);sitP(P,k,o,h);break;}
  case'sleep':{const k=bump(0,.14,.88,1,u);lieP(P,k,o,h,t);break;}
  case'sniff':{const k=bump(0,.2,.82,1,u),w=t*24;P.np+=.50*k;P.hp+=.06*k+.03*sin(w)*k;P.y-=h*.05*k;P.pitch+=.08*k;P.f[2]=P.f[5]=h*.05*k;P.gy=-.25*k;P.hy=.22*sin(u*TAU)*k;P.chk=.006*sin(w)*k;P.jaw*=1-k;P.tg*=1-k;break;}
  case'no':{const k=bump(0,.1,.75,1,u);P.hy=.48*sin(u*TAU*2.5)*k;P.hp+=.08*k;P.ul=P.ur=max(P.ul,.55*k);P.jaw*=1-k;P.tg*=1-k;P.elr-=.25*abs(cos(u*TAU*2.5))*k;P.err-=.25*abs(cos(u*TAU*2.5))*k;P.smile=0;break;}
  case'spin':{const e=ez(clamp(u/.86,0,1));P.spin=e*TAU;const j=bump(0,.12,.80,.95,u);(o.bird?GAITS.fly:GAITS.bounce)(P,o.bird?u*4:u*2.6,o);P.y*=j;P.pitch*=j;P.hp*=j;P.wing*=j;for(let i=0;i<12;i++)P.f[i]*=.55*j;for(let i=0;i<4;i++)P.fr[i]*=j;P.sy=-.32*j;P.hy=.45*j;P.jaw=.5*j;P.ty=.6;P.ts=t*14;P.smile=.8*j;break;}
  case'shake':{const k=bump(0,.12,.6,1,u),w=u*TAU*4.5;P.roll+=.16*sin(w)*k;P.sr=.34*sin(w-.7)*k;P.hr=.42*sin(w+.7)*k;P.puff+=.45*k;P.elr-=.9*k*(.5+.5*sin(w+1));P.err-=.9*k*(.5-.5*sin(w+1));P.ul=P.ur=max(P.ul,.9*k);P.lagx=.8*cos(w)*k;break;}
  case'flex':flexP(P,u*ACTS.flex,o,h,t);break;}}
function sitP(P,k,o,h){if(k<=0)return;if(o.bird){P.y-=(o.J[B.hip][1]-o.TR*.55)*.55*k;P.puff+=.35*k;P.smile=.6*k;P.hr+=.15*k;return;}const a=.62*k;P.pitch-=a;P.y-=(o.J[B.hip][1]-o.TR*1.02)*k*.86;P.z-=o.TL*.06*k;P.f[8]+=o.TL*.30*k;P.f[11]+=o.TL*.30*k;P.f[2]-=o.TL*.05*k;P.f[5]-=o.TL*.05*k;P.sp+=.10*k;P.np+=a*.45;P.hp+=a*.50;P.tp+=a*1.0;P.f[6]+=o.hx*.25*k;P.f[9]-=o.hx*.25*k;P.smile=max(P.smile,.5*k);}
function lieP(P,k,o,h,t){if(k<=0)return;if(o.bird){P.y-=(o.J[B.hip][1]-o.TR*.55)*.70*k+.004*sin(t*1.5)*k;P.puff+=.5*k;P.ul=P.ur=max(P.ul,k);P.hp+=.30*k;P.nup=-o.HR*.14*k;P.hy=.2*k;P.jaw=0;return;}const dy=(o.TY-o.TR*1.0)*.94*k,br=sin(t*1.5);P.y-=dy;P.f[2]+=o.EL*.75*k;P.f[5]+=o.EL*.75*k;P.f[8]+=o.TL*.26*k;P.f[11]+=o.TL*.26*k;P.f[6]+=o.hx*.45*k;P.f[9]-=o.hx*.45*k;P.np+=.78*k;P.hp-=.50*k;P.y+=.004*br*k;P.bre+=.010*(.5+.5*br)*k;P.ul=P.ur=max(P.ul,k);P.jaw*=1-k;P.tg*=1-k;P.ty*=1-k*.9;P.tp-=.4*k;P.hr=.14*k;P.hy=.25*k;P.smile=.4*k;P.gx*=1-k;}
/* the star of the show: up on the hind legs, both arms flexed, chest out, two pumps and a wink */
function flexP(P,s,o,h,t){const D=ACTS.flex,dip=bump(0,.20,.22,.42,s),r=s<.62?back_(clamp((s-.22)/.40,0,1)):1,w=max(0,r)*(1-ez(clamp((s-(D-.45))/.45,0,1))),c=min(1,w),J=o.J,a=(o.rear===undefined?1.04:o.rear)*w;
  P.y-=h*.10*dip;P.pitch=mix(P.pitch,0,c)-a;const L=o.hipUp===undefined?.05:o.hipUp;P.y+=h*L*c;P.z+=(J[B.hl4][2]-J[B.hip][2]+o.TL*.02)*c;P.f[8]+=o.TL*.05*c;P.f[11]+=o.TL*.05*c;P.f[6]+=o.hx*.35*c;P.f[9]-=o.hx*.35*c;P.sp-=.14*c;P.np+=a*.42;P.hp+=a*.56-.04*c;P.nup=(o.nup===undefined?.30:o.nup)*o.HR*c;P.arm=c;P.tp+=a*.95;if(o.bird){P.hr=0;P.y+=h*.03*c;}
  const p=c>.6?(bump(.70,.86,1.02,1.18,s)+bump(1.30,1.46,1.72,1.94,s)*1.1):0;P.pump=p;P.bic=(.012+.034*p)*(o.LR/.075)*c*(.55+.45*(o.mus===undefined?1:o.mus)*min(1.4,o.m0+.35));P.bre=mix(P.bre,.014*o.HR/.234*(1+p*.6),c);P.hr+=.10*sin(s*2.4)*c;P.hy+=.24*sin((s-.6)*2.1)*c;P.jaw=mix(P.jaw,.38,c);P.tg=mix(P.tg,.25,c);P.smile=max(P.smile,.65*c);
  const wk=bump(1.12,1.20,1.42,1.52,s);P.ur=max(P.ur,wk);P.ul*=1-c;P.brow=.05*c;P.elr-=.12*p;P.err-=.12*p;P.ts=t*10;P.ty=.4;P.gx*=1-c;}
/* any pose by name, for pictures: "run@.25" "flex@1.1" (seconds for acts, share of the stride for run) */
function poseAt(F,P,s){const [n,x]=s.split('@'),o=F.o,v=+(x||0);P.reset();P.spin=0;o.rest=o.rest||{};if(n==='rest'){idle(P,.62,o,F.id);P.ul=P.ur=0;P.hy=P.gx=P.hr=0;P.elp=P.erp=0;return P;}if(n==='run'){P.smile=.4;(GAITS[o.gait]||GAITS.gallop)(P,v,o);if(o.pant)P.tg=.8;return P;}idle(P,.62,o,F.id);if(n==='idle'){P.reset();P.spin=0;idle(P,v,o,F.id);return P;}P.ul=P.ur=0;P.hy=P.gx=P.hr=0;act(P,n,v/durOf(n,o),o,v);return P;}
/* where the light cannot reach: under the body and under each paw */
const SHAD={p:new Float32Array(32),a:new Float32Array(32),n:5};
function shadow(F,rig,P,G){const o=F.o,p=SHAD.p,a=SHAD.a,s=G?G.s:1,q=SQ;rig.at(B.mid,F.J[B.mid],q);const lift=clamp(1-(q[1]/s-F.J[B.mid][1])*.6,.35,1.2),yaw=(G?G.yaw:0);const up=P.arm||0;p[0]=q[0];p[1]=q[2];p[2]=o.TW*1.75*s;p[3]=mix(o.TL*.95,o.TW*1.6,up)*s;a[0]=.42*lift;a[1]=yaw;
  for(let i=0;i<4;i++){const b=i<2?BF[i]+3:BH[i-2]+3,w=i<2?o.PW:o.PH;rig.at(b,F.J[b],q);const y=max(0,q[1]-F.J[b][1]*s)/s,k=i+1;p[k*4]=q[0]+sin(yaw)*w*.3*s;p[k*4+1]=q[2]+cos(yaw)*w*.3*s;p[k*4+2]=w*1.7*s;p[k*4+3]=w*1.95*s;a[k*4]=.62*clamp(1-y*4.5,0,1);a[k*4+1]=yaw;}SHAD.n=5;return SHAD;}
const SQ=[0,0,0];
/* ---- the live pet on its page ---- */
const FORMS=new Map();/* the last few pets, ready to show */
function formOf(id,st,q){const k=id+st+(q||'');let f=FORMS.get(k);if(f){FORMS.delete(k);FORMS.set(k,f);return f;}f=makeForm(id,st,q);f.rig=new Rig(f);f.key=k;FORMS.set(k,f);while(FORMS.size>4){const o=FORMS.keys().next().value;FORMS.delete(o);}return f;}
/* how tall the champion of a line is, without building him: the camera keeps the same measure for all five stages */
const TALL={};const tall=id=>{if(!TALL[id]){const o=LINES[id].shape(5);joints(o);TALL[id]=(o.C?o.C[1]+o.HR:o.TY+o.TR)*1.02;}return TALL[id];};
const spring=(s,to,k,d,dt)=>{s.v+=((to-s.x)*k-s.v*d)*dt;s.x+=s.v*dt;return s.x;};
/* the change, in seconds: the flash is the brightest moment and meets the bright chord of its sound */
const EVT={flash:1.5,land:1.79,shake:1.90,call:2.36,flex:2.86,said:3.5};
class View{
  constructor(cv,o){this.cv=cv;this.w=o.w;this.h=o.h;this.dpr=o.dpr||1;this.t=0;this.last=0;this.raf=0;this.on=true;this.dead=false;this.f=null;this.bulk=0;this.tb=0;this.P=new Pose();this.lk=null;this.op=0;this.opT=0;this.ac=null;this.ev=null;this.stk=0;this.part='head';this.yaw0=o.yaw===undefined?.52:o.yaw;
    this.sy={x:0,v:0};this.sp={x:0,v:0};this.se={x:0,v:0};this.cz={x:0,v:0};this.hy=0;this.G={x:0,y:0,z:0,yaw:this.yaw0,s:1};this.cam=camera({elev:.2,yaw:0,dist:5,fov:.42,asp:1,at:[0,.6,0]});this.co={elev:.17,yaw:0,dist:5,fov:.42,asp:1,at:[0,.6,0],out:this.cam,oy:0};this.shells=16;this.slow=0;this.fxD=new Float32Array(96*12);this.fxN=0;this.rays=0;this.fxP=[];for(let i=0;i<90;i++)this.fxP.push({l:0,m:1,k:0,x:0,y:0,z:0,vx:0,vy:0,vz:0,s:0,r:0,vr:0,c:null,g:0});this.halo=new Float32Array(5);this.glow=new Float32Array(4);this.S={f:null,bones:null,pose:this.P,bulk:0,cam:this.cam,light:LIGHTS.live,shells:16,shadow:null,glow:this.glow,halo:null,grow:0};
    this.tick=this.tick.bind(this);this.kick=this.kick.bind(this);this.lost=e=>{e.preventDefault();this.gone=true;this.poster(true);};this.back=()=>{this.gone=false;this.start();this.poster(false);this.kick();};cv.addEventListener('webglcontextlost',this.lost);cv.addEventListener('webglcontextrestored',this.back);document.addEventListener('visibilitychange',this.kick);
    this.start();this.size(this.w,this.h,this.dpr);}
  start(){const gl=this.gl=this.gl||this.cv.getContext('webgl2',{antialias:true,alpha:true,premultipliedAlpha:true,powerPreference:'high-performance'});if(!gl)throw new Error('no webgl2');this.gfx=new Gfx(gl);}
  /* while the phone has taken the graphics memory away, the ready-made picture stands in */
  poster(b){if(!this.f)return;const s=this.cv.style;if(b){const t=PET.thumb(this.f.id,this.f.st),q=min(this.w,this.h);s.backgroundRepeat='no-repeat';s.backgroundImage='url('+t.src+')';s.backgroundSize=q*5+'px '+q*16+'px';s.backgroundPosition=(this.w-q)/2-t.x/t.w*q+'px '+((this.h-q)/2-t.y/t.h*q)+'px';s.clipPath='inset('+(this.h-q)/2+'px '+(this.w-q)/2+'px)';}else{s.backgroundImage='';s.clipPath='';}}
  size(w,h,d){this.w=w;this.h=h;if(d)this.dpr=d;const k=min(this.dpr,3,sqrt(2.6e6/(w*h)));this.pr=k;this.cv.width=round(w*k);this.cv.height=round(h*k);this.cv.style.width=w+'px';this.cv.style.height=h+'px';this.kick();}
  show(id,st,b){const same=this.f&&this.f.id===id&&this.f.st===st;this.tb=clamp(b||0,0,1);if(!same){if(this.ev){const e=this.ev;this.ev=null;this.rays=0;if(!e.said)e.r();}this.f=formOf(id,st);this.bulk=this.tb;this.cz.x=0;this.cz.v=0;this.stopAct();this.tl=tall(id);if(this.gone)this.poster(true);}this.kick();}
  kick(){if(!this.raf&&this.on&&!this.dead&&!document.hidden&&this.f){this.last=0;this.raf=requestAnimationFrame(this.tick);}}
  stopAct(){if(this.ac){const a=this.ac;this.ac=null;a.r();}}
  act(n){if(!ACTS[n]||!this.f)return Promise.resolve();if(this.ev){if(!this.ev.said)return Promise.resolve();this.ev=null;this.rays=0;}this.stopAct();return new Promise(r=>{this.ac={n,t:0,d:durOf(n,this.f.o),r};this.kick();});}
  tick(ms){this.raf=0;if(this.dead||!this.on||document.hidden)return;let dt=this.last?(ms-this.last)/1000:.016;this.last=ms;/* too slow for this phone? thinner coat, then fewer dots */if(dt>.0235)this.slow++;else this.slow=max(0,this.slow-.6);if(this.slow>45&&!this.ev){this.slow=0;if(this.shells>9)this.shells-=3;else if(this.pr>1.3){this.dpr=this.pr*.8;this.size(this.w,this.h);}}
    this.step(min(dt,.05));if(!this.gone)this.draw();if(!this.raf)this.raf=requestAnimationFrame(this.tick);}
  step(dt){const P=this.P,F=this.f,o=F.o;this.t+=dt;const t=this.t;this.bulk+=(this.tb-this.bulk)*min(1,dt*3.5);this.op+=(this.opT-this.op)*min(1,dt*12);P.reset();P.spin=0;idle(P,t,o,F.id);
    /* follow the finger: eyes first, then the head */
    let ty=0,tp=0,on=0;const q=this.pt||(this.pt=[0,0,0]);if(this.lk&&!this.ev){const c=this.cam,H=this.hd||(this.hd=[0,.8,.3]),D=hyp(c.eye[0]-H[0],c.eye[1]-H[1],c.eye[2]-H[2])*.80,th=Math.tan(.21),nx=(this.lk[0]/this.w*2-1)*th*this.w/this.h,ny=(1-this.lk[1]/this.h*2)*th;for(let i=0;i<3;i++)q[i]=c.eye[i]+(c.fwd[i]+c.right[i]*nx+c.up[i]*ny)*D-H[i];ty=atan2(q[0],q[2])-this.yaw0;tp=-atan2(q[1],hyp(q[0],0,q[2]));on=1;}
    const n=this.ac?this.ac.n:'',calm=n==='sleep'||n==='no'||n==='shake'||n==='spin'||n==='call'||n==='flex'?0:1;ty=clamp(ty,-1.15,.95)*calm;tp=clamp(tp,-.75,.75)*calm;const y=spring(this.sy,ty,60,13,dt),p=spring(this.sp,tp,60,13,dt);P.ny+=y*.42;P.hy+=y*.46;P.np+=p*.35;P.hp+=p*.55;P.gx=clamp(P.gx*(1-on)+(ty-y)*.9+ty*.20,-.5,.5);P.gy=clamp(-(tp-p)*.9-tp*.18,-.35,.35);
    if(this.op>.01){P.jaw=max(P.jaw,this.op*.95);P.tg=mix(P.tg,.30,this.op);P.wide=.5*this.op;P.smile=max(P.smile,.5*this.op);P.ts=t*13;P.ty=max(P.ty,.42*this.op);}
    /* stroking */if(this.stk>0){const k=min(1,this.stk*1.6);this.stk=max(0,this.stk-dt*1.1);const s=this.part==='head'?1:this.part==='tail'?-.3:.5;P.ul=P.ur=max(P.ul,.96*k*(this.part==='tail'?.3:1));P.smile=max(P.smile,.9*k);P.hr+=.20*k*s*sin(t*1.7)+.10*k*s;P.hp+=.10*k*s;P.roll+=.05*k*sin(t*3.1);P.jaw*=1-k*.6;P.elr+=.15*k;P.err+=.15*k;P.ts=t*15;P.ty=max(P.ty,.55*k*(o.wag===undefined?1:max(.4,o.wag)));const b=floor(t*7);if(this.hd&&this.hf!==b&&h3(b,3,1)>.55){this.hf=b;this.spark(4,1,this.hd[0],this.hd[1]+o.HR*1.1,this.hd[2],.5,o.HR*.30,'#ff7d95',1.1,-.25);}}
    if(this.ac){const a=this.ac,first=a.t===0;a.t+=dt;act(P,a.n,min(1,a.t/a.d),o,t);if(a.n==='happy'&&first)this.spark(1,7,0,F.hi*.9,0,1.1,o.HR*.5,'#ffd75a',.8,.5);if(a.t>=a.d)this.stopAct();}
    const G=this.G;G.yaw=this.yaw0+(P.spin||0);G.y=0;G.s=1;this.haloOn=0;this.glow[3]=0;if(this.ev)this.evo(dt);
    /* hair lags behind the head and body */const v=(P.hy+P.ny-this.hy)/max(dt,.004);this.hy=P.hy+P.ny;const e=spring(this.se,clamp(v*.05,-.5,.5),90,9,dt);P.elr+=e*.5;P.err-=e*.5;P.lagx+=.10*sin(t*1.3)+.05*sin(t*3.7);P.lagz+=.05*sin(t*1.7);
    /* camera: the same measure for all stages (so growing shows), a baby a little closer; it steps back for the flex */
    const f=this.f,hv=mix(f.hi,this.tl||f.hi,.52),ln=(f.zf-f.zb)*.70,asp=this.w/this.h,need=max(hv*1.20,ln/asp*1.02*mix(1,(this.tl||1)/f.hi,.45))*(1+(n==='happy'?.10:0)),want=mix(need,max(need,f.hi*(f.o.flexH||1.52),(f.o.TW*2+f.o.LR*9)/asp),P.arm);if(!this.cz.x)this.cz.x=want;spring(this.cz,want,40,12.5,dt);
    const H=this.cz.x,c=this.co;c.dist=H*.5/Math.tan(.21);c.asp=asp;c.at[1]=H*.44;c.at[2]=0;c.at[0]=0;camera(c);this.S.bones=f.rig.solve(P,G);f.rig.at(B.head,f.J[B.head],this.hd||(this.hd=[0,0,0]));this.fxStep(dt);}
  draw(){const g=this.gl,S=this.S,F=this.f;if(!F||g.isContextLost())return;g.viewport(0,0,this.cv.width,this.cv.height);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);S.f=F;S.bulk=this.bulk;S.shells=this.shells;S.halo=this.haloOn?this.halo:null;S.shadow=shadow(F,F.rig,this.P,this.G);this.gfx.pet(S);this.gfx.fx(this.cam,this.fxD,this.fxN);
    /* keep only a few pets on the chip */if(this.gfx.forms.size>3)for(const k of this.gfx.forms.keys())if(k!==F&&!(this.ev&&(k===this.ev.a||k===this.ev.b))){this.gfx.drop(k);break;}}
  /* k kind, n how many, from x,y,z, speed, size, colour, seconds, gravity */
  spark(k,n,x,y,z,sp,s,c,l,gr,flat){const q=linc(c),R=Math.random;for(const p of this.fxP){if(n<=0)break;if(p.l>0)continue;n--;const a=R()*TAU,e=flat?0:R()*1.4-.25,v=sp*(.45+.75*R());p.k=k;p.x=x;p.y=y;p.z=z;p.vx=cos(a)*cos(e)*v;p.vy=(flat?.1:sin(e)*v+sp*.25);p.vz=sin(a)*cos(e)*v;p.s=s*(k===2?1:.55+.7*R());p.r=k===4?R()*.6-.3:R()*TAU;p.vr=k===4?0:(R()-.5)*4;p.m=p.l=l*(k===2?1:.7+.5*R());p.c=q;p.g=gr===undefined?1:gr;}}
  fxStep(dt){const D=this.fxD;let n=0;for(const p of this.fxP){if(p.l<=0)continue;p.l-=dt;if(p.l<=0)continue;const d=1-min(1,dt*1.8);p.vx*=d;p.vz*=d;p.vy=p.vy*d-p.g*dt*1.6;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.r+=p.vr*dt;const u=1-p.l/p.m,o=n*12;D[o]=p.x;D[o+1]=max(.02,p.y);D[o+2]=p.z;D[o+3]=p.s*(p.k===5?.6+1.6*u:p.k===2?.3+u*3:min(1,u*8)*(1-.5*u));D[o+4]=p.r;D[o+5]=p.k;D[o+6]=p.s*.16;D[o+7]=0;D[o+8]=p.c[0];D[o+9]=p.c[1];D[o+10]=p.c[2];D[o+11]=(1-u*u)*(p.k===5?.45:1);n++;if(n>=80)break;}
    if(this.rays>.01){const r=this.rays,y=this.f.hi*.48;for(let i=0;i<12;i++){const o=n*12;D[o]=0;D[o+1]=y;D[o+2]=-.35;D[o+3]=this.tl*(1.0+.35*sin(i*2.4+this.t*2))*min(1,r*1.4);D[o+4]=i/12*TAU+this.t*.5;D[o+5]=3;D[o+6]=.16;D[o+7]=0;D[o+8]=1;D[o+9]=.82;D[o+10]=.42;D[o+11]=.55*min(1,r);n++;}}this.fxN=n;}
  /* the change: warm light, the outline swells three times between old and new, a burst, the new form lands, shakes, calls and flexes */
  evolve(st,o){this.stopAct();if(!this.f)return Promise.resolve();if(this.ev){const e=this.ev;this.ev=null;if(!e.said)e.r();}const a=this.f,b=formOf(a.id,st);this.lk=null;this.opT=0;return new Promise(r=>{this.ev={a,b,t:0,o:o||{},r,sa:a.hi,sb:b.hi};if(!this.gone)this.gfx.form(b);this.kick();});}
  evo(dt){const e=this.ev,P=this.P,G=this.G,o=e.a.o,t0=e.t;e.t+=dt;const t=e.t,hit=n=>t0<n&&t>=n,T1=EVT.flash,LAND=EVT.land;let gl=0;
    if(t<T1){/* gathering */const c=bump(0,.22,T1-.1,T1,t);P.y-=(o.TY+o.TR)*.05*c;P.smile=.8;P.ty=.6;P.ts=t*18;P.jaw=.4;P.ul=P.ur=sm(.30,.55,t);P.roll=.02*sin(t*46)*c;gl=sm(.12,.55,t);
      const r=e.sb/e.sa;let grow=0;for(let i=0;i<3;i++){const c0=.62+i*.31,u=clamp((t-c0+.155)/.31,0,1),s=sin(u*PI);if(s>grow)grow=s;if(hit(c0)){this.spark(2,1,0,.05,0,0,e.sb*.55,'#ffd978',.5,0,1);this.spark(1,8,0,e.sa*.5,0,1.6,.12*e.sb,'#fff0b8',.7,.2);}}
      const third=t>1.09,B2=third||t>.78&&t<.94,F=B2?e.b:e.a;this.f=F;G.s=B2?mix(1/r,1,third?ez(sm(1.09,T1,t)):.45)*(1+.10*grow):mix(1,mix(1,r,.35),sm(.5,1.09,t))*(1+.14*grow);this.S.grow=.004+.030*grow*e.sb;this.halo[3]=gl*(.65+.6*grow);this.halo[4]=(.05+.13*grow)*e.sb;this.haloOn=1;this.rays=sm(1.1,T1,t);if(B2)this.bulk=0;}
    else{const F=this.f=e.b,h=F.o.TY+F.o.TR;this.S.grow=0;if(hit(T1)){this.bulk=0;this.tb=0;if(e.o.flash)e.o.flash();this.spark(1,26,0,F.hi*.55,0,3.0,.20*F.hi,'#ffe9a0',1.0,.6);this.spark(0,10,0,F.hi*.55,0,2.0,.30*F.hi,'#fff6d8',.8,0);}
      gl=1-sm(T1+.05,T1+.46,t);this.rays=1-sm(T1,T1+.55,t);if(gl>0){this.haloOn=1;this.halo[3]=gl;this.halo[4]=.16*F.hi*(1+.8*(1-gl));}
      const u=clamp((t-T1)/(LAND-T1),0,1);if(t<LAND){P.y+=h*.42*(1-u*u);for(let i=0;i<4;i++){P.f[i*3+1]=P.y*.95;P.fr[i]=.7*(1-u);}P.elr-=.8;P.err-=.8;P.jaw=.5;}
      if(hit(LAND)){this.spark(5,14,0,.06,0,2.4,.16*F.hi,'#d9cbb0',.7,0,1);this.spark(2,1,0,.04,0,0,F.hi*.62,'#fff0c4',.45,0,1);if(e.o.land)e.o.land();}
      if(t>=LAND){const q=t-LAND,s=exp(-q*7)*cos(q*17);P.sq=1-.20*s;P.y-=h*.07*max(0,s);const cu=clamp((t-EVT.call)/callD(F.o),0,1);if(t<EVT.call)act(P,'shake',clamp((t-EVT.shake)/(EVT.call-EVT.shake),0,1),F.o,t);else if(t<EVT.flex)act(P,'call',cu,F.o,t);else{flexP(P,min(ACTS.flex,(t-EVT.flex)*1.12),F.o,h,t);if(cu<1)P.jaw=max(P.jaw,1-sm(.70,.95,cu));}}
      if(t>=EVT.said&&!e.said){e.said=1;e.r();}if(t>=EVT.flex+ACTS.flex/1.12){this.ev=null;this.rays=0;}}
    this.halo[0]=1;this.halo[1]=.80;this.halo[2]=.36;this.glow[0]=1;this.glow[1]=.96;this.glow[2]=.82;this.glow[3]=gl;}
  proj(p,out){const v=this.cam.vp,w=v[3]*p[0]+v[7]*p[1]+v[11]*p[2]+v[15];out=out||{};out.x=((v[0]*p[0]+v[4]*p[1]+v[8]*p[2]+v[12])/w*.5+.5)*this.w;out.y=(.5-(v[1]*p[0]+v[5]*p[1]+v[9]*p[2]+v[13])/w*.5)*this.h;out.k=.5*this.h/Math.tan(.21)/w;return out;}
  mouth(){const F=this.f;if(!F)return {x:this.w/2,y:this.h/2,r:20};if(!this.S.bones)this.step(.001);const o=F.o,m=o.mouthAt||o.HP(0,o.ty-.02,o.head.mz+o.head.ml*.80),q=this.proj(F.rig.at(B.head,m,[0,0,0]));return {x:q.x,y:q.y,r:max(16,o.HR*.62*q.k)};}
  tap(x,y){const F=this.f;if(!F)return null;if(!this.S.bones)this.step(.001);const o=F.o,r=F.rig,J=F.J;let best=null,bd=1;const T=(p,b,rad,n)=>{const q=this.proj(r.at(b,p,[0,0,0])),d=hypot2(q.x-x,q.y-y)/(rad*q.k);if(d<bd){bd=d;best=n;}};T(o.C,B.head,o.HR*1.25,'head');T(o.HP(0,o.head?o.head.my:0,1),B.head,o.HR*.7,'head');for(let i=1;i<6;i++)T(o.TP[i],B['t'+i],o.tail.r+o.fT+.05,'tail');
    if(best!=='head'){T(J[B.chest],B.chest,o.TR*1.35,'body');T(J[B.mid],B.mid,o.TR*1.35,'body');T(J[B.hip],B.hip,o.TR*1.35,'body');T(J[B.fl2],B.fl2,o.LR*2.4,'body');T(J[B.fr2],B.fr2,o.LR*2.4,'body');}if(best==='body'){const q=this.proj(r.at(B.mid,J[B.mid],[0,0,0]));best=y<q.y?'back':'belly';}return best;}
  stop(){this.dead=true;this.stopAct();if(this.ev){const e=this.ev;this.ev=null;if(!e.said)e.r();}if(this.raf)cancelAnimationFrame(this.raf);this.raf=0;document.removeEventListener('visibilitychange',this.kick);this.cv.removeEventListener('webglcontextlost',this.lost);this.cv.removeEventListener('webglcontextrestored',this.back);if(this.gl&&!this.gl.isContextLost()){for(const f of[...this.gfx.forms.keys()])this.gfx.drop(f);const x=this.gl.getExtension('WEBGL_lose_context');if(x)x.loseContext();}}
}
/* ---- pictures for the run ---- the same model seen from the game's camera, with the ink line the other creatures have.
   Nine directions, the left ones are mirrored; a few pictures per frame so that nothing stutters. */
const ANIM={run:[8,9],idle:[2,5],bite:[3,9],call:[2,5],eat:[3,5],flex:[2,5]},EL=36*PI/180,PXMAX=2.9e6;
const INK_FS=GH+`in vec2 vP;out vec4 o;uniform sampler2D uT;uniform float uR;void main(){vec4 c=texture(uT,vP);float a=c.a;vec2 z=uR/vec2(textureSize(uT,0));for(int i=0;i<16;i++){float q=float(i)*.3927;a=max(a,texture(uT,vP+vec2(cos(q),sin(q))*z).a);}for(int i=0;i<8;i++){float q=float(i)*.7854;a=max(a,texture(uT,vP+vec2(cos(q),sin(q))*z*.5).a);}
  a=smoothstep(.25,.75,a);vec3 ink=vec3(.0745,.1020,.2000);o=vec4(c.rgb+ink*a*(1.-c.a),max(c.a,a));}`;
let BK=null;/* one hidden canvas for all */
function baker(){if(BK&&!BK.gl.isContextLost())return BK;const cv=document.createElement('canvas');cv.width=cv.height=64;const gl=cv.getContext('webgl2',{antialias:false,alpha:true,premultipliedAlpha:true});if(!gl)return null;const G=new Gfx(gl);BK={cv,gl,G,ink:G.prog(QUAD_VS,INK_FS),W:0,H:0};return BK;}
function bakeSize(b,W,H){W=Math.ceil(W/16)*16;H=Math.ceil(H/16)*16;if(b.W>=W&&b.H>=H)return;W=max(W,b.W);H=max(H,b.H);const g=b.gl;b.W=W;b.H=H;b.cv.width=W;b.cv.height=H;for(const k of['ms','ds'])if(b[k])g.deleteRenderbuffer(b[k]);if(b.tx)g.deleteTexture(b.tx);if(b.f1){g.deleteFramebuffer(b.f1);g.deleteFramebuffer(b.f2);}const w=W*2,h=H*2,n=min(4,g.getParameter(g.MAX_SAMPLES));
  b.ms=g.createRenderbuffer();g.bindRenderbuffer(g.RENDERBUFFER,b.ms);g.renderbufferStorageMultisample(g.RENDERBUFFER,n,g.RGBA8,w,h);b.ds=g.createRenderbuffer();g.bindRenderbuffer(g.RENDERBUFFER,b.ds);g.renderbufferStorageMultisample(g.RENDERBUFFER,n,g.DEPTH_COMPONENT24,w,h);b.f1=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,b.f1);g.framebufferRenderbuffer(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.RENDERBUFFER,b.ms);g.framebufferRenderbuffer(g.FRAMEBUFFER,g.DEPTH_ATTACHMENT,g.RENDERBUFFER,b.ds);
  b.tx=g.createTexture();g.bindTexture(g.TEXTURE_2D,b.tx);g.texStorage2D(g.TEXTURE_2D,1,g.RGBA8,w,h);for(const [a,v] of[[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,v);b.f2=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,b.f2);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,b.tx,0);g.bindFramebuffer(g.FRAMEBUFFER,null);}
/* the pose of one picture */
function bakePose(F,P,an,i,n){const o=F.o,u=i/n;P.reset();P.spin=0;if(an==='run'){P.smile=.4;(GAITS[o.gait]||GAITS.gallop)(P,u,o);if(o.pant)P.tg=.7;return;}
  idle(P,.62,o,F.id);P.ul=P.ur=0;P.hy=P.gx=P.hr=0;P.elp=P.erp=0;if(o.gait==='fly'&&an!=='flex'&&an!=='idle')GAITS.fly(P,u,o);
  if(an==='idle'){P.y-=i*.010*o.HR/.234;P.bre=i*.008;P.ty=(i?1:-1)*.38;P.ts=0;}else if(an==='bite'){/* a playful pounce, not a nasty one */const k=[.0,1,.45][i],h=o.TY+o.TR;P.jaw=[.55,.95,.15][i];P.pitch+=[.10,-.16,.03][i];P.z+=h*[-.10,.22,.10][i];P.y+=h*[-.07,.10,0][i];P.np+=[-.15,.40,.2][i];P.hp+=[-.10,-.22,0][i];for(const q of[0,3]){P.f[q+1]=h*.16*k;P.f[q+2]=h*[-.06,.40,.16][i];}P.fr[0]=P.fr[1]=.5*k;P.elr-=.4*k;P.err-=.4*k;}
  else if(an==='call')act(P,'call',(i?.36:.12)/callD(o),o,0);else if(an==='eat'){act(P,'chew',.30+i*.08,o,.3);P.np+=.35;P.hp+=.12;}else if(an==='flex'){flexP(P,i?1.46:1.12,o,o.TY+o.TR,0);P.ur=0;}}
const ARY=a=>{const w=atan2(sin(a)/.588,cos(a));let t=1.5708-w;if(t>PI)t-=TAU;if(t<-PI)t+=TAU;return t;};
function bakeAtlas(id,st,o){o=o||{};const b=baker();if(!b)return Promise.resolve(paperAtlas(id,st));const F=formOf(id,st,.56),h0=F.back*cos(EL),P=new Pose(),bulk=o.bulk||0;let ppu=(o.px||120)/h0;
  /* find the edges of every picture by moving a thin set of dots, then pack */
  const fr=[],V=new Float32Array(F.body.V),U=new Uint8Array(F.body.V),PV=new Float32Array(F.parts.V),PU=new Uint8Array(F.parts.V),ce=cos(EL),se=sin(EL),job=[];for(const an in ANIM){const [n,d]=ANIM[an];for(let i=0;i<n;i++)for(let k=0;k<d;k++)job.push([an,i,n,d===9?k:k*2]);}
  const dots=(O,V,U,n,sk,e)=>{for(let i=0;i<n;i+=sk){const q=i*15,x=mix(V[q],V[q+3],bulk),y=mix(V[q+1],V[q+4],bulk),z=mix(V[q+2],V[q+5],bulk);let X=0,Y=0,Z=0;for(let k=0;k<4;k++){const w=U[i*VS+36+k]/255;if(!w)continue;const m=U[i*VS+32+k]*12;X+=w*(O[m]*x+O[m+1]*y+O[m+2]*z+O[m+3]);Y+=w*(O[m+4]*x+O[m+5]*y+O[m+6]*z+O[m+7]);Z+=w*(O[m+8]*x+O[m+9]*y+O[m+10]*z+O[m+11]);}const sy=Y*ce-Z*se,L=U[i*VS+43]/255*FURMAX*.7+.012;if(X-L<e.a)e.a=X-L;if(X+L>e.b)e.b=X+L;if(sy-L<e.c)e.c=sy-L;if(sy+L>e.d)e.d=sy+L;}};
  let area=0;const G={x:0,y:0,z:0,yaw:0,s:1};for(const [an,i,n,d] of job){bakePose(F,P,an,i,n);G.yaw=d*PI/8;const O=F.rig.solve(P,G),e={a:9,b:-9,c:9,d:-9};dots(O,V,U,F.body.nv,5,e);dots(O,PV,PU,F.parts.nv,9,e);area+=(e.b-e.a)*(e.d-e.c);fr.push({an,i,n,d,e});}
  ppu=min(ppu,sqrt((o.max||PXMAX)*.80/area));const pad=3,ink=clamp(ppu*F.back*.022,1.1,3.2);let mw=0,mh=0;for(const q of fr){q.w=Math.ceil((q.e.b-q.e.a)*ppu+pad*2+ink*2);q.h=Math.ceil((q.e.d-q.e.c)*ppu+pad*2+ink*2);mw=max(mw,q.w);mh=max(mh,q.h);}
  const AW=2048;fr.sort((a,b)=>b.h-a.h);let x=0,y=0,rh=0;for(const q of fr){if(x+q.w>AW){x=0;y+=rh;rh=0;}q.x=x;q.y=y;x+=q.w;rh=max(rh,q.h);}const A=document.createElement('canvas');A.width=AW;A.height=y+rh;const g2=A.getContext('2d');bakeSize(b,mw,mh);
  const map={};for(const q of fr)map[q.an+q.i+'_'+q.d]=q;const cam=camera({elev:EL,yaw:0,ortho:1,asp:1,at:[0,0,0]}),co={elev:EL,yaw:0,ortho:1,asp:1,at:[0,0,0],out:cam,dist:20};
  const one=q=>{const g=b.gl,w=b.W*2,h=b.H*2;bakePose(F,P,q.an,q.i,q.n);G.yaw=q.d*PI/8;const O=F.rig.solve(P,G),cx=(q.e.a+q.e.b)/2,cy=(q.e.c+q.e.d)/2;co.ortho=b.H/ppu/2;co.asp=b.W/b.H;co.at[0]=cx;co.at[1]=cy*ce;co.at[2]=-cy*se;camera(co);
    g.bindFramebuffer(g.FRAMEBUFFER,b.f1);g.viewport(0,0,w,h);g.clearColor(0,0,0,0);g.colorMask(true,true,true,true);g.depthMask(true);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);b.G.pet({f:F,bones:O,pose:P,bulk,cam,light:LIGHTS.bake,shells:o.shells||8,furk:1.15,sharp:2.6});g.bindFramebuffer(g.READ_FRAMEBUFFER,b.f1);g.bindFramebuffer(g.DRAW_FRAMEBUFFER,b.f2);g.blitFramebuffer(0,0,w,h,0,0,w,h,g.COLOR_BUFFER_BIT,g.NEAREST);
    g.bindFramebuffer(g.FRAMEBUFFER,null);g.viewport(0,0,b.W,b.H);g.clear(g.COLOR_BUFFER_BIT);g.disable(g.DEPTH_TEST);g.disable(g.BLEND);g.useProgram(b.ink.p);g.activeTexture(g.TEXTURE1);g.bindTexture(g.TEXTURE_2D,b.tx);g.uniform1i(b.ink.u.uT,1);g.uniform1f(b.ink.u.uR,ink*2);g.uniform1f(b.ink.u.uZ,0);g.bindVertexArray(b.G.sq.a);g.drawElements(g.TRIANGLES,6,g.UNSIGNED_SHORT,0);g.bindVertexArray(null);g.activeTexture(g.TEXTURE0);
    const sx=round((b.W-q.w)/2),sy=round((b.H-q.h)/2);g2.drawImage(b.cv,sx,sy,q.w,q.h,q.x,q.y,q.w,q.h);/* where the ground point 0,0,0 falls in the cell */q.ax=b.W/2-cx*ppu-sx;q.ay=b.H/2+cy*ppu-sy;};
  const at=new Atlas(id,st,A,map,ppu*h0,F);return new Promise(res=>{let i=0;const go=()=>{const t=performance.now();do{if(b.gl.isContextLost()){res(paperAtlas(id,st));return;}one(fr[i++]);}while(i<fr.length&&performance.now()-t<(o.ms||5)&&i%6!==0);if(i>=fr.length){b.G.drop(F);at.ready=true;res(at);}else if(document.hidden)setTimeout(go,0);else requestAnimationFrame(go);};go();});}
const ADUR={idle:1.7,eat:.62,bite:.36,call:.7,flex:1.5};let TMPC=null;
class Atlas{constructor(id,st,A,map,u,F){this.id=id;this.stage=st;this.im=A;this.map=map;this.u=u;this.top=F.hi/F.back;this.wide=(F.zf-F.zb)/F.back;this.rd=GDUR[F.o.gait]||.46;this.cd=F.o.roar||ADUR.call;this.bytes=A.width*A.height*4;}
  dur(a){return a==='run'?this.rd:a==='call'?this.cd:ADUR[a]||1;}
  draw(g,x,y,h,yaw,an,t,o){const A=ANIM[an]||ANIM.idle,D=this.dur(an);let f;if(an==='run'||an==='idle'||an==='eat')f=min(A[0]-1,floor(((t/D)%1+1)%1*A[0]));else{const u=t/D;f=an==='bite'?(u<.28?0:u<.72?1:2):an==='flex'?floor(max(0,t)*2.6)&1:t<.14||u>.88?0:1;}
    const w=ARY(yaw),d9=min(8,round(abs(w)/.3927)),d=A[1]===9?d9:min(8,round(d9/2)*2),q=this.map[(ANIM[an]?an:'idle')+f+'_'+d];if(!q||!this.im)return false;const z=h/this.u;let im=this.im,sx=q.x,sy=q.y;
    if(o&&(o.flash||o.tint)){const c=TMPC||(TMPC=document.createElement('canvas'));if(c.width<q.w||c.height<q.h){c.width=max(c.width,q.w);c.height=max(c.height,q.h);}const m=c.getContext('2d');m.globalCompositeOperation='copy';m.globalAlpha=1;m.drawImage(im,q.x,q.y,q.w,q.h,0,0,q.w,q.h);m.globalCompositeOperation='source-atop';if(o.tint){m.globalAlpha=o.ta===undefined?.4:o.ta;m.fillStyle=o.tint;m.fillRect(0,0,q.w,q.h);}if(o.flash){m.globalAlpha=(o.flash===true?1:o.flash)*.78;m.fillStyle='#fff';m.fillRect(0,0,q.w,q.h);}m.globalAlpha=1;m.globalCompositeOperation='source-over';im=c;sx=sy=0;}
    g.save();if(o&&o.alpha!==undefined)g.globalAlpha*=o.alpha;g.translate(x,y-(o&&o.lift||0));if(o&&o.r)g.rotate(o.r);g.scale((w<0?-1:1)*(o&&o.sx||1),o&&o.sy||1);g.drawImage(im,sx,sy,q.w,q.h,-q.ax*z,-q.ay*z,q.w*z,q.h*z);g.restore();return true;}
  free(){if(this.im){this.im.width=this.im.height=1;this.im=null;}}}
/* no WebGL2: the ready-made picture hops along */
const IMGS={};const img=s=>{let i=IMGS[s];if(!i){i=IMGS[s]=new Image();i.src=s;}return i;};
function paperAtlas(id,st){const t=PET.thumb(id,st),i=img(t.src);return {id,stage:st,paper:true,top:1.5,wide:1.8,ready:true,bytes:0,dur:a=>a==='run'?.46:ADUR[a]||1,free(){},draw(g,x,y,h,yaw,an,tm,o){if(!i.complete||!i.naturalWidth)return false;const s=h*1.75,k=an==='run'?abs(sin(tm*7)):0;g.save();if(o&&o.alpha!==undefined)g.globalAlpha*=o.alpha;g.translate(x,y-(o&&o.lift||0)-k*h*.12);if(o&&o.r)g.rotate(o.r);g.scale((ARY(yaw)<0?-1:1)*(o&&o.sx||1),(o&&o.sy||1)*(an==='flex'?1.1:1));g.drawImage(i,t.x,t.y,t.w,t.h,-s/2,-s*.94,s,s);g.restore();return true;}};}
/* ---- the outside ---- */
const IDS_=['golden','shep','husky','rott','bull','dach','dal','corgi','tiger','lion','panther','cheetah','snow','lamb','turtle','owl'],FOODS_=['kibble','bone','fish','drum','steak','feast','greens'];
const HGT=[0,20,27,36,47,60],HK_={tiger:1.08,lion:1.1,rott:1.06,dach:.62,corgi:.70,bull:.84,turtle:.80,owl:.92,lamb:.92};
/* lines whose sculpture is not ready yet borrow a cousin, so that nothing ever breaks */
const kin=id=>LINES[id]?id:({lion:1,panther:1,cheetah:1,snow:1}[id]&&LINES.tiger?'tiger':'golden');
let OKK=null;const testGL=()=>{if(OKK===null){try{const c=document.createElement('canvas');c.width=c.height=8;const g=c.getContext('webgl2');OKK=!!g&&g.getParameter(g.MAX_VERTEX_UNIFORM_VECTORS)>=160;const x=g&&g.getExtension('WEBGL_lose_context');if(x)x.loseContext();}catch(e){OKK=false;}}return OKK;};
/* every call is safe without WebGL2: the picture nods along */
function paperView(cv,o){const g=cv.getContext('2d');let W=o.w,H=o.h,D=o.dpr||1,id='golden',st=1,run=true,raf=0,t0=0,dead=false;const size=(w,h,d)=>{W=w;H=h;D=d||D;cv.width=round(W*D);cv.height=round(H*D);cv.style.width=W+'px';cv.style.height=H+'px';};size(W,H,D);
  const draw=t=>{raf=0;if(dead||!run||document.hidden)return;const p=PET.thumb(id,st),i=img(p.src);if(g){g.setTransform(D,0,0,D,0,0);g.clearRect(0,0,W,H);if(i.complete&&i.naturalWidth){const s=min(W,H)*.94*(1+.015*sin(t/420)),k=max(0,1-(t-t0)/600),y=abs(sin(k*9))*k*H*.08;g.drawImage(i,p.x,p.y,p.w,p.h,(W-s)/2,H*.97-s-y,s,s);}}raf=requestAnimationFrame(draw);};const kick=()=>{if(!raf&&!dead&&run)raf=requestAnimationFrame(draw);};kick();document.addEventListener('visibilitychange',kick);
  const later=ms=>new Promise(r=>setTimeout(r,ms));return {show(i,s){id=i;st=s;kick();},look(){},mouth(){const q=min(W,H);return {x:W/2+q*.14,y:H-q*.62,r:q*.12};},open(){},act(n){t0=performance.now();return later((ACTS[n]||1)*1000);},tap(x,y){const q=min(W,H),X=(x-W/2)/q,Y=(H-y)/q;return abs(X)>.45||Y>.95?null:Y>.55?'head':Y>.35?'back':'belly';},stroke(){t0=performance.now();},evolve(s,q){t0=performance.now();return later(EVT.flash*1000).then(()=>{st=s;if(q&&q.flash)q.flash();return later(1400);});},size(w,h,d){size(w,h,d);kick();},pause(b){run=!b;kick();},stop(){dead=true;document.removeEventListener('visibilitychange',kick);}};}
const PET={IDS:IDS_,FOODS:FOODS_,version:1,get ok(){return testGL();},
  thumb(id,st){const i=max(0,IDS_.indexOf(id));return {src:'assets/pets/thumbs.webp',x:(clamp(st,1,5)-1)*192,y:i*192,w:192,h:192};},
  food(f,s){const i=max(0,FOODS_.indexOf(f));return {src:'assets/pets/food.webp',x:clamp(s|0,0,3)*128,y:i*128,w:128,h:128};},
  height(id,st){return round(HGT[clamp(st,1,5)]*(HK_[id]||1));},
  callTime(id,st){return callD(LINES[kin(id)].shape(clamp(st|0,1,5)))-.17;},
  view(cv,o){let v;if(!testGL())return paperView(cv,o);try{v=new View(cv,o);}catch(e){if(typeof console!=='undefined')console.warn('PET3D',e);return paperView(cv,o);}
    return {_:v,show(id,st,b){v.show(kin(id),clamp(st|0,1,5),b);},look(x,y){v.lk=x===null||x===undefined?null:[x,y];},mouth(){return v.mouth();},open(k){v.opT=clamp(k||0,0,1);},act(n){return v.act(n);},tap(x,y){return v.tap(x,y);},stroke(p,k){v.part=p||'head';v.stk=max(v.stk,.35+.45*(k===undefined?1:clamp(k,0,1)));v.kick();},evolve(st,q){return v.evolve(clamp(st|0,1,5),q);},size(w,h,d){v.size(w,h,d);},pause(b){v.on=!b;if(b){if(v.raf)cancelAnimationFrame(v.raf);v.raf=0;}else v.kick();},stop(){v.stop();}};},
  bake(id,st,o){if(!testGL())return Promise.resolve(paperAtlas(id,st));return new Promise((r,j)=>setTimeout(()=>{try{bakeAtlas(kin(id),clamp(st|0,1,5),o).then(r,j);}catch(e){if(typeof console!=='undefined')console.warn('PET3D',e);r(paperAtlas(id,st));}},0));}};
const DEV={LINES,makeForm,Gfx,Rig,Pose,camera,LIGHTS,B,NB,mesher,Sculpt,TI,TAGS,poseAt,shadow,ACTS,GAITS,View,bakeAtlas,bakePose,ANIM,EVT};
(typeof window!=='undefined'?window:globalThis).PET3D=typeof PET!=='undefined'?PET:{};
})();
