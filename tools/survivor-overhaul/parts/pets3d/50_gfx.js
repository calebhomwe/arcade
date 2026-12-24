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
