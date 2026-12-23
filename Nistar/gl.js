/* NISTAR renderer: WebGL2, three passes (stage, glass road, one batch of sprites). */
'use strict';
const GLR=(()=>{
const R={ok:false,W:0,H:0,dpr:1,cx:0,yh:0,yhit:0,ws:0,K:4.6,uv:{},tex:{},shake:0,sway:0};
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
precision highp float;in vec2 q;out vec4 o;uniform sampler2D A,B;uniform vec4 fa,fb,press;uniform vec2 res,vp;uniform float mixv,t,en,pulse,grace,far,op;uniform vec3 th;uniform float dpr;
void main(){vec2 s=gl_FragCoord.xy/res/dpr;s.y=1.-s.y;vec2 m=vec2(s.x+sin(q.y*26.-t*2.)*.0025,2.*vp.y-s.y+.03);m.y=abs(m.y);
vec3 rf=mix(texture(A,fa.xy+m*fa.zw,3.6).rgb,texture(B,fb.xy+m*fb.zw,3.6).rgb,mixv);
float z=clamp(q.y,0.,1.);vec3 base=mix(vec3(.018,.028,.075),vec3(.03,.035,.10),abs(q.x));vec3 c=base+rf*(.085+.15*z);
float x=(q.x+1.)*2.;float l=fract(x);float ln=min(l,1.-l)/fwidth(x);float li=1.-smoothstep(.4,1.5,ln);c+=mix(th,vec3(1.),.55)*li*.34;
int k=int(clamp(floor(x),0.,3.));float pr=press[k];c+=mix(th,vec3(1.),.35)*pr*exp(-max(q.y,0.)*5.5)*(.55-.35*abs(l-.5));
float e=1.-abs(q.x);float ew=fwidth(q.x);float ed=1.-smoothstep(0.,ew*2.6,e);float eg=exp(-e*13.);vec3 ec=mix(mix(th,vec3(1.),.35),vec3(1.,.84,.45),grace);c+=ec*(ed*1.25+eg*(.34+.42*pulse+.3*grace));
c+=vec3(1.,.82,.42)*grace*(.05+.11*exp(-pow((fract(z*3.+t*.9)-.5)*7.,2.)));
float al=op*(1.-smoothstep(far*.62,far,q.y));al=max(al,ed*(1.-smoothstep(far*.7,far,q.y)));o=vec4(c*al,al);}`;
/* sprites: premultiplied, "add" 0..1 turns a sprite into light */
const VB=`#version 300 es
in vec3 p;in vec2 u;in vec4 c;out vec2 q;out vec4 k;uniform vec2 res;void main(){q=u;k=c;gl_Position=vec4((p.x/res.x*2.-1.)*p.z,(1.-p.y/res.y*2.)*p.z,0.,p.z);}`;
const FB=`#version 300 es
precision mediump float;in vec2 q;in vec4 k;out vec4 o;uniform sampler2D T;void main(){vec4 t=texture(T,q);float a=abs(k.a),ad=k.a<0.?1.:0.;o=vec4(t.rgb*k.rgb*a,t.a*a*(1.-ad));}`;
const sh=(ty,s)=>{const x=gl.createShader(ty);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS)&&!gl.isContextLost())throw Error(gl.getShaderInfoLog(x));return x;};
const prog=(v,f,at)=>{const p=gl.createProgram();gl.attachShader(p,sh(gl.VERTEX_SHADER,v));gl.attachShader(p,sh(gl.FRAGMENT_SHADER,f));at.forEach((a,i)=>gl.bindAttribLocation(p,i,a));gl.linkProgram(p);const u={};const n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);for(let i=0;i<n;i++){const a=gl.getActiveUniform(p,i);u[a.name]=gl.getUniformLocation(p,a.name);}return {p,u};};
R.init=c=>{cv=c;gl=cv.getContext('webgl2',{alpha:false,antialias:false,powerPreference:'high-performance',premultipliedAlpha:true});if(!gl)return false;R.gl=gl;setup();cv.addEventListener('webglcontextlost',e=>{e.preventDefault();R.ok=false;});cv.addEventListener('webglcontextrestored',()=>{setup();if(R.atlasCv)R.atlas(R.atlasCv,R.uv);for(const k in R.src)R.image(k,R.src[k]);});return true;};
R.src={};
const setup=()=>{pS=prog(VQ,FS,['p']);pR=prog(VR,FR,['p','u']);pB=prog(VB,FB,['p','u','c']);vaoQ=gl.createVertexArray();gl.bindVertexArray(vaoQ);const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);
 vao=gl.createVertexArray();gl.bindVertexArray(vao);vbo=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bufferData(gl.ARRAY_BUFFER,buf.byteLength,gl.DYNAMIC_DRAW);for(const [i,n,o] of [[0,3,0],[1,2,3],[2,4,5]]){gl.enableVertexAttribArray(i);gl.vertexAttribPointer(i,n,gl.FLOAT,false,F*4,o*4);}
 gl.disable(gl.DEPTH_TEST);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);R.ok=true;};
const up=(k,im,pre)=>{if(R.tex[k]&&!gl.isTexture(R.tex[k].t))R.tex[k]=null;const o=R.tex[k]||(R.tex[k]={t:gl.createTexture()});o.w=im.width;o.h=im.height;gl.bindTexture(gl.TEXTURE_2D,o.t);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!!pre);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,im);gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.MIRRORED_REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.MIRRORED_REPEAT);if(pre)gl.texParameterf(gl.TEXTURE_2D,gl.TEXTURE_MIN_LOD,-1);};
R.image=(k,im)=>{R.src[k]=im;up(k,im,false);};R.drop=k=>{if(R.tex[k]){gl.deleteTexture(R.tex[k].t);delete R.tex[k];}delete R.src[k];};
R.atlas=(c,uv)=>{R.atlasCv=c;R.uv=uv;up('atlas',c,true);};
R.size=(w,h,dpr)=>{R.W=w;R.H=h;R.dpr=dpr;cv.width=Math.round(w*dpr);cv.height=Math.round(h*dpr);const pt=h>w;R.pt=pt;R.cx=w/2;R.yh=h*(pt?.205:.13);R.yhit=h*(pt?.815:.835);R.ws=pt?Math.min(w*.238,150):Math.min(w*.15,h*.31);};
/* where the picture sits: its vanishing point on ours, always covering the screen */
const fit=(k,v)=>{const T=R.tex[k];if(!T)return [0,0,1,1];const {W,H}=R,cov=Math.max(W/T.w,H/T.h),want=Math.max(R.yh/(v[1]*T.h),(H-R.yh)/((1-v[1])*T.h),cov),s=Math.min(want,cov*1.32)*1.04,iw=T.w*s,ih=T.h*s;let x=R.cx-v[0]*iw+R.sway*10,y=R.yh-v[1]*ih;x=Math.min(0,Math.max(W-iw,x));y=Math.min(0,Math.max(H-ih,y));return [-x/iw,-y/ih,W/iw,H/ih];};
const bind=(p,k,i,n)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,(R.tex[k]||R.tex.atlas).t);gl.uniform1i(p.u[n],i);};
/* road position -> screen. x in lanes from the middle, z01 0 at the line .. 1 far */
R.d=z=>1+Math.max(-.9,z)*R.K;R.sx=(x,d)=>R.cx+R.sway*6+x*R.ws/d;R.sy=(d,h)=>R.yh+(R.yhit-R.yh)/d-(h||0)*R.ws/d;
const V=(x,y,w,u,v,r,g,b,a)=>{const i=N*F;buf[i]=x;buf[i+1]=y;buf[i+2]=w;buf[i+3]=u;buf[i+4]=v;buf[i+5]=r;buf[i+6]=g;buf[i+7]=b;buf[i+8]=a;N++;};
R.begin=()=>{N=0;};
/* flat quad in screen pixels, turned by rot. a<0 = light */
R.spr=(n,x,y,w,h,c,a,rot)=>{const q=R.uv[n];if(!q||!a||N>MAX-6)return;const [r,g,b]=c||[1,1,1];let co=1,si=0;if(rot){co=Math.cos(rot);si=Math.sin(rot);}const X=w/2,Y=h/2,P=(sx,sy)=>[x+sx*X*co-sy*Y*si,y+sx*X*si+sy*Y*co],A=P(-1,-1),B=P(1,-1),C=P(1,1),D=P(-1,1);V(A[0],A[1],1,q[0],q[1],r,g,b,a);V(B[0],B[1],1,q[2],q[1],r,g,b,a);V(C[0],C[1],1,q[2],q[3],r,g,b,a);V(A[0],A[1],1,q[0],q[1],r,g,b,a);V(C[0],C[1],1,q[2],q[3],r,g,b,a);V(D[0],D[1],1,q[0],q[3],r,g,b,a);};
/* strip on the road between z0,z1; x0,w0 -> x1,w1 in lanes */
R.strip=(n,x0,w0,z0,x1,w1,z1,c,a0,a1,v0,v1)=>{const q=R.uv[n];if(!q||N>MAX-6)return;const [r,g,b]=c,d0=R.d(z0),d1=R.d(z1),y0=R.sy(d0),y1=R.sy(d1),vA=q[3]+(q[1]-q[3])*(v0||0),vB=q[3]+(q[1]-q[3])*(v1===undefined?1:v1);const a=[R.sx(x0-w0/2,d0),y0,d0,q[0],vA],b_=[R.sx(x0+w0/2,d0),y0,d0,q[2],vA],e=[R.sx(x1+w1/2,d1),y1,d1,q[2],vB],f=[R.sx(x1-w1/2,d1),y1,d1,q[0],vB];V(...a,r,g,b,a0);V(...b_,r,g,b,a0);V(...e,r,g,b,a1);V(...a,r,g,b,a0);V(...e,r,g,b,a1);V(...f,r,g,b,a1);};
R.draw=o=>{if(!R.ok)return;const {W,H,dpr}=R;gl.viewport(0,0,cv.width,cv.height);const vp=[(R.cx+R.sway*6)/W,R.yh/H],fa=fit('a',o.va),fb=fit('b',o.vb);
 gl.useProgram(pS.p);gl.bindVertexArray(vaoQ);bind(pS,'a',0,'A');bind(pS,'b',1,'B');gl.uniform4fv(pS.u.fa,fa);gl.uniform4fv(pS.u.fb,fb);gl.uniform2f(pS.u.res,W,H);gl.uniform2fv(pS.u.vp,vp);for(const k of ['mixv','t','en','pulse','grace','dim','sweep'])gl.uniform1f(pS.u[k],o[k]);gl.uniform3fv(pS.u.th,o.th);gl.drawArrays(gl.TRIANGLES,0,3);
 const sprites=N;
 if(o.road>0){const zn=((R.yhit-R.yh)/(H*1.02-R.yh)-1)/R.K,zf=1,save=N;const p=[[-2,zn],[2,zn],[2,zf],[-2,zn],[2,zf],[-2,zf]];if(N<MAX-6){for(const [x,z] of p){const d=R.d(z);V(R.sx(x,d),R.sy(d),d,x/2,z,1,1,1,1);}gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bufferSubData(gl.ARRAY_BUFFER,0,buf.subarray(0,N*F));gl.useProgram(pR.p);bind(pR,'a',0,'A');bind(pR,'b',1,'B');gl.uniform4fv(pR.u.fa,fa);gl.uniform4fv(pR.u.fb,fb);gl.uniform2f(pR.u.res,W,H);gl.uniform2fv(pR.u.vp,vp);gl.uniform4fv(pR.u.press,o.press);for(const k of ['mixv','t','en','pulse','grace'])gl.uniform1f(pR.u[k],o[k]);gl.uniform1f(pR.u.far,1);gl.uniform1f(pR.u.op,o.road);gl.uniform1f(pR.u.dpr,dpr);gl.uniform3fv(pR.u.th,o.th);gl.drawArrays(gl.TRIANGLES,save,6);}}
 else{gl.bindVertexArray(vao);gl.bindBuffer(gl.ARRAY_BUFFER,vbo);gl.bufferSubData(gl.ARRAY_BUFFER,0,buf.subarray(0,N*F));}
 if(sprites){gl.useProgram(pB.p);bind(pB,'atlas',0,'T');gl.uniform2f(pB.u.res,W,H);gl.drawArrays(gl.TRIANGLES,0,sprites);}};
return R;})();
