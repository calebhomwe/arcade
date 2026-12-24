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
