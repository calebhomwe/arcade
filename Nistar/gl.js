/* NISTAR renderer: WebGL2, three passes (stage, glass road, one batch of sprites). */
'use strict';
const GLR=(()=>{
const R={L:4,ok:false,W:0,H:0,dpr:1,cx:0,yh:0,yhit:0,ws:0,K:4.6,uv:{},tex:{},shake:0,sway:0};
let gl,cv,pS,pR,pB,vao,vbo,ubufQ,vaoQ,N=0; const MAX=9000,F=9,buf=new Float32Array(MAX*F);
const VQ=`#version 300 es
in vec2 p;out vec2 q;void main(){q=p*.5+.5;gl_Position=vec4(p,0.,1.);}`;
/* the painted stage, with light that breathes with the music */
const FS=`#version 300 es
precision highp float;in vec2 q;out vec4 o;uniform sampler2D A,B;uniform vec4 fa,fb;uniform vec2 res,vp;uniform float mixv,t,en,pulse,grace,dim,sweep;uniform vec3 th;
float h(float n){return fract(sin(n)*43758.5453);}float ns(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h(i),h(i+1.),f);}
void main(){vec2 s=vec2(q.x,1.-q.y);vec2 z=(s-vp);float zm=1.-.012*pulse-.02*grace;vec2 sa=vp+z*zm;
vec3 a=texture(A,fa.xy+sa*fa.zw).rgb,b=texture(B,fb.xy+sa*fb.zw).rgb;float m=smoothstep(0.,1.,mixv);vec3 c=mix(a,b,m);
vec2 d=z*vec2(res.x/res.y,1.);float r=length(d),an=atan(d.y,d.x);float ry=(.5+.5*sin(an*9.+t*.31+1.7*sin(an*4.-t*.17)))*(.5+.5*sin(an*17.-t*.43+1.3*sin(an*6.+t*.29)))*1.25;ry=pow(ry,1.35)*exp(-r*2.1);
vec3 lc=mix(mix(th,vec3(1.),.45),vec3(1.,.86,.5),grace);c+=lc*ry*(.10+.24*en+.20*pulse+.22*grace);c+=lc*exp(-r*8.)*(.08+.18*pulse+.12*grace);
float sw=exp(-pow((r-sweep*1.6)*6.,2.))*step(.001,sweep)*(1.-sweep);c+=lc*sw*.9;
float v=smoothstep(1.25,.25,length((s-.5)*vec2(1.05,.95)));c*=mix(1.-dim,1.-dim*.55,exp(-r*2.6))*mix(.45,1.,v);c=mix(c,c*vec3(1.08,.98,.76)+vec3(.04,.025,0.),grace*.6);c=c/(1.+max(max(c.r,max(c.g,c.b))-.92,0.)*.9);o=vec4(c,1.);}`;
/* the road: dark glass that mirrors the stage */
const VR=`#version 300 es
in vec3 p;in vec2 u;out vec2 q;uniform vec2 res;void main(){q=u;gl_Position=vec4((p.x/res.x*2.-1.)*p.z,(1.-p.y/res.y*2.)*p.z,0.,p.z);}`;
const FR=`#version 300 es
precision highp float;in vec2 q;out vec4 o;uniform sampler2D A,B;uniform vec4 fa,fb;uniform float press[6];uniform float lanes;uniform vec2 res,vp;uniform float mixv,t,en,pulse,grace,far,op;uniform vec3 th;uniform float dpr,skin;
void main(){vec2 s=gl_FragCoord.xy/res/dpr;s.y=1.-s.y;vec2 m=vec2(s.x+sin(q.y*26.-t*2.)*.0025,2.*vp.y-s.y+.03);m.y=abs(m.y);
vec3 rf=mix(texture(A,fa.xy+m*fa.zw,3.6).rgb,texture(B,fb.xy+m*fb.zw,3.6).rgb,mixv);
float z=clamp(q.y,0.,1.);vec3 base=mix(vec3(.018,.028,.075),vec3(.03,.035,.10),abs(q.x));
if(skin==1.)base=mix(vec3(.075,.048,.012),vec3(.11,.07,.02),abs(q.x));else if(skin==2.)base=vec3(.008,.062,.080)+vec3(0.,.035,.04)*(.5+.5*sin(q.y*34.+q.x*5.-t*2.4));else if(skin==3.){vec2 cell=floor(vec2((q.x+1.)*4.,q.y*14.+t*1.2));float h_=fract(sin(dot(cell,vec2(12.99,78.23)))*43758.5);base=mix(vec3(.05,.03,.13),h_<.33?vec3(.03,.07,.17):h_<.66?vec3(.11,.03,.10):vec3(.02,.09,.11),.75);}
vec3 c=base+rf*(.085+.15*z);
float x=(q.x+1.)*lanes*.5;float l=fract(x);float ln=min(l,1.-l)/fwidth(x);float li=1.-smoothstep(.4,1.5,ln);c+=mix(th,vec3(1.),.55)*li*.34;
int k=int(clamp(floor(x),0.,lanes-1.));float pr=press[k];c+=mix(th,vec3(1.),.35)*pr*exp(-max(q.y,0.)*5.5)*(.55-.35*abs(l-.5));
float e=1.-abs(q.x);float ew=fwidth(q.x);float ed=1.-smoothstep(0.,ew*2.6,e);float eg=exp(-e*13.);vec3 ec=mix(mix(th,vec3(1.),.35),vec3(1.,.84,.45),grace);c+=ec*(ed*1.25+eg*(.34+.42*pulse+.3*grace));
c+=vec3(1.,.82,.42)*grace*(.05+.11*exp(-pow((fract(z*3.+t*.9)-.5)*7.,2.)));
float al=op*(1.-smoothstep(far*.62,far,q.y));al=max(al,ed*(1.-smoothstep(far*.7,far,q.y)));o=vec4(c*al,al);}`;
/* sprites: premultiplied, "add" 0..1 turns a sprite into light */
const VB=`#version 300 es
in vec3 p;in vec2 u;in vec4 c;out vec2 q;out vec4 k;uniform vec2 res;void main(){q=u;k=c;gl_Position=vec4((p.x/res.x*2.-1.)*p.z,(1.-p.y/res.y*2.)*p.z,0.,p.z);}`;
const FB=`#version 300 es
precision mediump float;in vec2 q;in vec4 k;out vec4 o;uniform sampler2D T;void main(){vec4 t=texture(T,q);float a=abs(k.a),ad=k.a<0.?1.:0.;o=vec4(t.rgb*k.rgb*a,t.a*a*(1.-ad));}`;
/* the performer: a fine mesh that breathes, leans, and lets hair and cape ride the wind */
const VC=`#version 300 es
in vec2 u;in vec3 w;out vec2 q;uniform vec2 res;uniform vec4 rc;uniform float t,wind,lean,breath;
void main(){q=u;vec2 p=rc.xy+u*rc.zw;float up=1.-u.y;p.x+=lean*rc.z*up;p.y-=breath*rc.w*(.006*up+.010*w.z);p.x+=breath*rc.z*.012*w.z*(u.x-.5);
p.x+=w.x*rc.z*(.020*sin(t*2.2+u.y*11.+u.x*5.)+.010*sin(t*3.7+u.x*17.))*wind;p.y+=w.x*rc.w*.007*sin(t*2.9+u.x*13.)*wind;
p.x+=w.y*rc.z*(.034*sin(t*1.75+u.y*7.-u.x*5.)+.012*sin(t*3.1-u.y*15.)+.012)*wind;p.y+=w.y*rc.w*.015*sin(t*2.3-u.x*9.+u.y*3.)*wind;
gl_Position=vec4(p.x/res.x*2.-1.,1.-p.y/res.y*2.,0.,1.);}`;
const FC=`#version 300 es
precision mediump float;in vec2 q;out vec4 o;uniform sampler2D T;uniform vec3 rim,tone;uniform float lit,al,grace;
void main(){vec4 c=texture(T,q);if(c.a<.004)discard;float e=max(c.a-texture(T,q+vec2(-.014,-.009),1.).a,0.)+.6*max(c.a-texture(T,q+vec2(.016,-.004),1.).a,0.);
vec3 k=c.rgb*mix(tone,vec3(1.),lit)*(1.+.12*lit+.14*grace);k+=rim*e*(.55+.45*lit+.6*grace)+rim*c.a*.035*grace;k*=mix(1.,.58,smoothstep(.58,.98,q.y));o=vec4(k*al,c.a*al);}`;
/* Glass Prayer's window: panes light one by one, fly apart, and settle as a dove */
const VG=`#version 300 es
in vec2 p;in vec2 c;in vec3 col;in vec3 dcol;in vec4 m;in vec2 e;in vec2 f2;out vec4 k;out vec2 g;uniform vec2 res;uniform vec4 rc;uniform float built,shat,form,t,pulse,grace;
void main(){float ord=m.x,r=m.y;vec2 loc=p-c;vec2 at=c;float a=1.,lum=0.;
if(ord<-1.5){a=smoothstep(.45,1.,form)*(.24+.05*sin(t*2.)+.08*grace);lum=1.;}else if(ord<0.){a=(1.-shat)*(col.r>.2?.95:.82);lum=1.;}else{
float on=clamp((built*1.04-ord)*24.,0.,1.);float s=shat*shat*(3.-2.*shat),f=form*form*(3.-2.*form);
vec2 dir=normalize(c-vec2(0.,.62)+vec2(.001));vec2 fly=c+dir*(.35+r*.55)*s+vec2(sin(r*40.)*.1,s*s*.18*r);
at=mix(fly,m.zw+vec2(sin(t*1.3+r*20.)*.004,sin(t*1.7+m.w*5.)*.012*(1.+abs(m.z)*2.)),f);
float an=(r-.5)*9.*s*(1.-f);loc=mix(mat2(cos(an),sin(an),-sin(an),cos(an))*loc,f2,f);
lum=mix(.34,1.05,on);a=mix(.74,.94,on);float fresh=clamp(1.-abs(built*1.04-ord-.05)*14.,0.,1.)*(1.-shat);lum+=fresh*.9+s*(1.-f)*.5;}
vec2 v=at+loc;vec3 cc=mix(col,dcol,form);float shim=.5+.5*sin(t*1.9+r*30.+ord*9.);
vec3 rgb=ord<0.?col*(1.+(col.r>.2?pulse*.6+grace*.5:0.)):cc*lum*(.78+.18*shim+(.35*pulse+.3*grace)*(1.-.75*form))+vec3(1.,.9,.7)*e.y*lum*(.16+.22*pulse+.2*grace)*(1.-.7*form);
k=vec4(rgb*a,a);g=vec2(e.y,ord);gl_Position=vec4(((rc.x+(v.x+.5)*rc.z)/res.x)*2.-1.,1.-(rc.y+v.y/1.36*rc.w)/res.y*2.,0.,1.);}`;
const FG=`#version 300 es
precision mediump float;in vec4 k;in vec2 g;out vec4 o;void main(){o=k;}`;
let pC,pG,vaoC,vaoG,nC=0,nG=0,figTex,figSrc,winSrc;
R.lean=0;
R.figure=(im,m)=>{figSrc=[im,m];if(!figTex||!gl.isTexture(figTex))figTex=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,figTex);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
 const GX=20,GY=28,v=[],sm=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x);},
 weigh=(x,y)=>{const hx=(x-m.hair[0])/m.hair[2],hy=(y-m.hair[1])/m.hair[3],face=Math.hypot((x-m.eye[0])/.11,(y-m.eye[1])/.10);const hair=sm((1.5-Math.hypot(hx,hy))/.9)*sm((face-.6)/.9)*sm(.35+Math.abs(hx)*.6+Math.max(0,hy)*.6);
  const cx=(x-m.cape[0])/m.cape[2],cy=(y-m.cape[1])/m.cape[3],cape=sm((1.45-Math.hypot(cx,cy))/.9)*sm(.25+(cy+1)*.45)*sm((face-1)/1);const br=Math.exp(-(Math.pow((x-m.eye[0]-.12)/.22,2)+Math.pow((y-m.eye[1]-.24)/.16,2)));return [hair,cape*sm((1-y)/.12),br];};
 for(let j=0;j<GY;j++)for(let i=0;i<GX;i++)for(const [a,b] of [[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]){const x=(i+a)/GX,y=(j+b)/GY;v.push(x,y,...weigh(x,y));}
 nC=v.length/5;vaoC=gl.createVertexArray();gl.bindVertexArray(vaoC);const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,20,0);gl.enableVertexAttribArray(1);gl.vertexAttribPointer(1,3,gl.FLOAT,false,20,8);};
R.window=d=>{winSrc=d;nG=d.length/18;vaoG=gl.createVertexArray();gl.bindVertexArray(vaoG);const vb=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vb);gl.bufferData(gl.ARRAY_BUFFER,d,gl.STATIC_DRAW);let o=0;[2,2,3,3,4,2,2].forEach((n,i)=>{gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,72,o*4);o+=n;});};
/* layers: sprites added before mark(0) sit behind the performer, before mark(1) behind the road */
const M=[0,0];R.mark=i=>{M[i]=N;};
const sprites=(a,b)=>{if(b<=a)return;gl.useProgram(pB.p);gl.bindVertexArray(vao);bind(pB,'atlas',0,'T');gl.uniform2f(pB.u.res,R.W,R.H);gl.drawArrays(gl.TRIANGLES,a,b-a);};
const figure=(o)=>{const F_=o.fig;if(!F_||!nC)return;gl.useProgram(pC.p);gl.bindVertexArray(vaoC);gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,figTex);gl.uniform1i(pC.u.T,0);gl.uniform2f(pC.u.res,R.W,R.H);gl.uniform4fv(pC.u.rc,F_.rc);gl.uniform1f(pC.u.t,o.t);gl.uniform1f(pC.u.wind,F_.wind);gl.uniform1f(pC.u.lean,R.lean);gl.uniform1f(pC.u.breath,F_.breath);gl.uniform3fv(pC.u.rim,F_.rim);gl.uniform3fv(pC.u.tone,F_.tone);gl.uniform1f(pC.u.lit,F_.lit);gl.uniform1f(pC.u.al,F_.al);gl.uniform1f(pC.u.grace,o.grace);gl.drawArrays(gl.TRIANGLES,0,nC);};
const glassw=(o)=>{const G_=o.win;if(!G_||!nG)return;gl.useProgram(pG.p);gl.bindVertexArray(vaoG);gl.uniform2f(pG.u.res,R.W,R.H);gl.uniform4fv(pG.u.rc,G_.rc);gl.uniform1f(pG.u.built,G_.built);gl.uniform1f(pG.u.shat,G_.shat);gl.uniform1f(pG.u.form,G_.form);gl.uniform1f(pG.u.t,o.t);gl.uniform1f(pG.u.pulse,o.pulse);gl.uniform1f(pG.u.grace,o.grace);gl.drawArrays(gl.TRIANGLES,0,nG);};
const sh=(ty,s)=>{const x=gl.createShader(ty);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS)&&!gl.isContextLost())throw Error(gl.getShaderInfoLog(x));return x;};
const prog=(v,f,at)=>{const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,v));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,f));at.forEach((a,i)=>gl.bindAttribLocation(p,i,a));gl.linkProgram(p);const u={};const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name]=gl.getUniformLocation(p,a.name);}return {p,u};};
R.init=c=>{cv=c;gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance',premultipliedAlpha:true});if(!gl)return false;R.gl=gl;setup();cv.addEventListener('webglcontextlost',e=>{e.preventDefault();R.ok=false;});cv.addEventListener('webglcontextrestored',()=>{setup();if(R.atlasCv)R.atlas(R.atlasCv,R.uv);if(figSrc){figTex=null;R.figure(figSrc[0],figSrc[1]);}if(winSrc)R.window(winSrc);for(const k in R.src)R.image(k,R.src[k]);});return true;};
R.src={};
const setup=()=>{pS=prog(VQ,FS,['p']);pR=prog(VR,FR,['p','u']);pB=prog(VB,FB,['p','u','c']);pC=prog(VC,FC,['u','w']);pG=prog(VG,FG,['p','c','col','dcol','m','e','f2']);vaoQ=gl.createVertexArray();gl.bindVertexArray(vaoQ);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
 vao=gl.createVertexArray();gl.bindVertexArray(vao);vbo=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bufferData(gl.ARRAY_BUFFER,buf.byteLength,gl.DYNAMIC_DRAW);for(const [i,n,o] of [[0,3,0],[1,2,3],[2,4,5]]){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,F*4,o*4);}
 gl.disable(gl.DEPTH_TEST);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);R.ok=true;};
const up=(k,im,pre)=>{if(R.tex[k]&&!gl.isTexture(R.tex[k].t))R.tex[k]=null;const o=R.tex[k]||(R.tex[k]={t:gl.createTexture()});o.w=im.width;o.h=im.height;gl.bindTexture(gl.TEXTURE_2D,o.t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!!pre);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.MIRRORED_REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.MIRRORED_REPEAT);if(pre)gl.texParameterf(gl.TEXTURE_2D,gl.TEXTURE_MIN_LOD,-1);};
R.image=(k,im)=>{R.src[k]=im;up(k,im,false);};R.drop=k=>{if(R.tex[k]){gl.deleteTexture(R.tex[k].t);delete R.tex[k];}delete R.src[k];};
R.atlas=(c,uv)=>{R.atlasCv=c;R.uv=uv;up('atlas',c,true);};
R.size=(w,h,dpr)=>{R.W=w;R.H=h;R.dpr=dpr;cv.width=Math.round(w*dpr);cv.height=Math.round(h*dpr);const pt=h>w;R.pt=pt;R.cx=w/2;R.yh=h*(pt?.205:.13);R.yhit=h*(pt?.815:.835);R.ws=R.L===6?(pt?Math.min(w*.159,110):Math.min(w*.136,h*.30)):pt?Math.min(w*.238,150):Math.min(w*.15,h*.31);};
R.lanes=n=>{if(R.L!==n){R.L=n;R.size(R.W,R.H,R.dpr);}};
/* where the picture sits: its vanishing point on ours, always covering the screen */
const FA=new Float32Array(4),FB_=new Float32Array(4),VP=new Float32Array(2),fit=(k,v,out)=>{const T=R.tex[k];if(!T){out[0]=out[1]=0;out[2]=out[3]=1;return out;}const {W,H}=R,cov=Math.max(W/T.w,H/T.h),want=Math.max(R.yh/(v[1]*T.h),(H-R.yh)/((1-v[1])*T.h),cov),s=Math.min(want,cov*1.32)*1.04,iw=T.w*s,ih=T.h*s;let x=R.cx-v[0]*iw+R.sway*10,y=R.yh-v[1]*ih;x=Math.min(0,Math.max(W-iw,x));y=Math.min(0,Math.max(H-ih,y));out[0]=-x/iw;out[1]=-y/ih;out[2]=W/iw;out[3]=H/ih;return out;};
const bind=(p,k,i,n)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,(R.tex[k]||R.tex.atlas).t);gl.uniform1i(p.u[n],i);};
/* road position -> screen. x in lanes from the middle, z01 0 at the line .. 1 far */
R.d=z=>1+Math.max(-.9,z)*R.K;R.sx=(x,d)=>R.cx+R.sway*6+x*R.ws/d;R.sy=(d,h)=>R.yh+(R.yhit-R.yh)/d-(h||0)*R.ws/d;
/* is this point of the screen on the road? */
R.road=(x,y)=>y>R.yh&&Math.abs(x-R.cx-R.sway*6)<(R.L/2+.15)*R.ws*(y-R.yh)/(R.yhit-R.yh);
const V=(x,y,w,u,v,r,g,b,a)=>{const i=N*F;buf[i]=x;buf[i+1]=y;buf[i+2]=w;buf[i+3]=u;buf[i+4]=v;buf[i+5]=r;buf[i+6]=g;buf[i+7]=b;buf[i+8]=a;N++;};
R.begin=()=>{N=0;};
/* flat quad in screen pixels, turned by rot. a<0 = light. No allocations: this runs hundreds of times a frame. */
const WH=[1,1,1];
R.spr=(n,x,y,w,h,c,a,rot)=>{const q=R.uv[n];if(!q||!a||N>MAX-6)return;c=c||WH;const r=c[0],g=c[1],b=c[2];let co=1,si=0;if(rot){co=Math.cos(rot);si=Math.sin(rot);}const X=w/2,Y=h/2,ax=X*co,ay=X*si,bx=-Y*si,by=Y*co,Ax=x-ax-bx,Ay=y-ay-by,Bx=x+ax-bx,By=y+ay-by,Cx=x+ax+bx,Cy=y+ay+by,Dx=x-ax+bx,Dy=y-ay+by;V(Ax,Ay,1,q[0],q[1],r,g,b,a);V(Bx,By,1,q[2],q[1],r,g,b,a);V(Cx,Cy,1,q[2],q[3],r,g,b,a);V(Ax,Ay,1,q[0],q[1],r,g,b,a);V(Cx,Cy,1,q[2],q[3],r,g,b,a);V(Dx,Dy,1,q[0],q[3],r,g,b,a);};
/* strip on the road between z0,z1; x0,w0 -> x1,w1 in lanes */
R.strip=(n,x0,w0,z0,x1,w1,z1,c,a0,a1,v0,v1)=>{const q=R.uv[n];if(!q||N>MAX-6)return;const r=c[0],g=c[1],b=c[2],d0=R.d(z0),d1=R.d(z1),y0=R.sy(d0),y1=R.sy(d1),vA=q[3]+(q[1]-q[3])*(v0||0),vB=q[3]+(q[1]-q[3])*(v1===undefined?1:v1),l0=R.sx(x0-w0/2,d0),r0=R.sx(x0+w0/2,d0),r1=R.sx(x1+w1/2,d1),l1=R.sx(x1-w1/2,d1);V(l0,y0,d0,q[0],vA,r,g,b,a0);V(r0,y0,d0,q[2],vA,r,g,b,a0);V(r1,y1,d1,q[2],vB,r,g,b,a1);V(l0,y0,d0,q[0],vA,r,g,b,a0);V(r1,y1,d1,q[2],vB,r,g,b,a1);V(l1,y1,d1,q[0],vB,r,g,b,a1);};
R.draw=o=>{if(!R.ok)return;const {W,H,dpr}=R;gl.viewport(0,0,cv.width,cv.height);VP[0]=(R.cx+R.sway*6)/W;VP[1]=R.yh/H;const vp=VP,fa=fit('a',o.va,FA),fb=fit('b',o.vb,FB_);
 gl.useProgram(pS.p);gl.bindVertexArray(vaoQ);bind(pS,'a',0,'A');bind(pS,'b',1,'B');gl.uniform4fv(pS.u.fa,fa);gl.uniform4fv(pS.u.fb,fb);gl.uniform2f(pS.u.res,W,H);gl.uniform2fv(pS.u.vp,vp);gl.uniform1f(pS.u.mixv,o.mixv);gl.uniform1f(pS.u.t,o.t);gl.uniform1f(pS.u.en,o.en);gl.uniform1f(pS.u.pulse,o.pulse);gl.uniform1f(pS.u.grace,o.grace);gl.uniform1f(pS.u.dim,o.dim);gl.uniform1f(pS.u.sweep,o.sweep);gl.uniform3fv(pS.u.th,o.th);gl.drawArrays(gl.TRIANGLES,0,3);
 const top=N,save=N;
 if(o.road>0&&N<MAX-6){const zn=((R.yhit-R.yh)/(H*1.02-R.yh)-1)/R.K;for(let i=0;i<6;i++){const x=RX[i],z=RZ[i]?1:zn,d=R.d(z);V(R.sx(x*R.L/2,d),R.sy(d),d,x,z,1,1,1,1);}}
 gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bufferSubData(gl.ARRAY_BUFFER,0,buf,0,N*F);
 sprites(0,M[0]);glassw(o);figure(o);sprites(M[0],M[1]);
 if(N>save){gl.useProgram(pR.p);gl.bindVertexArray(vao);bind(pR,'a',0,'A');bind(pR,'b',1,'B');gl.uniform4fv(pR.u.fa,fa);gl.uniform4fv(pR.u.fb,fb);gl.uniform2f(pR.u.res,W,H);gl.uniform2fv(pR.u.vp,vp);gl.uniform1fv(pR.u['press[0]']||pR.u.press,o.press);gl.uniform1f(pR.u.lanes,R.L);gl.uniform1f(pR.u.mixv,o.mixv);gl.uniform1f(pR.u.t,o.t);gl.uniform1f(pR.u.en,o.en);gl.uniform1f(pR.u.pulse,o.pulse);gl.uniform1f(pR.u.grace,o.grace);gl.uniform1f(pR.u.far,1);gl.uniform1f(pR.u.op,o.road);gl.uniform1f(pR.u.dpr,dpr);gl.uniform1f(pR.u.skin,o.skin||0);gl.uniform3fv(pR.u.th,o.th);gl.drawArrays(gl.TRIANGLES,save,6);}
 sprites(M[1],top);M[0]=M[1]=0;};
const RX=[-1,1,1,-1,1,-1],RZ=[0,0,1,0,1,1];
return R;})();
