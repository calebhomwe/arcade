/* ---------- stage: one canvas, its layout, the finger, the sparkles ---------- */
const stage=$('#stage'),gameCv=$('#game'),gx=gameCv.getContext('2d');
/* W,H stage · A play area under the head bar · s size of things (1 on a phone) · land sideways · U side of the biggest square that fits */
const LY={W:390,H:844,st:0,sr:0,sb:0,sl:0,land:false,s:1,dpr:2,U:380,no:0,A:{x0:0,y0:100,x1:390,y1:830,w:390,h:730,cx:195,cy:465}};
function layout(){
  const W=Math.max(200,window.innerWidth),H=Math.max(200,window.innerHeight),p=$('#safe'),cs=p?getComputedStyle(p):null;
  const px=k=>cs?parseFloat(cs[k])||0:0;
  LY.st=px('paddingTop');LY.sr=px('paddingRight');LY.sb=px('paddingBottom');LY.sl=px('paddingLeft');
  LY.W=W;LY.H=H;LY.land=W>H;LY.dpr=Math.min(window.devicePixelRatio||1,2);
  const A=LY.A,big=Math.min(W,H)>600;
  if(LY.land){A.x0=LY.sl+8;A.x1=W-LY.sr-8;A.y0=LY.st+(big?84:52);A.y1=H-Math.max(LY.sb,6);}
  else{A.x0=0;A.x1=W;A.y0=LY.st+(big?124:112);A.y1=H-Math.max(LY.sb,10);}
  A.w=A.x1-A.x0;A.h=A.y1-A.y0;A.cx=(A.x0+A.x1)/2;A.cy=(A.y0+A.y1)/2;
  LY.s=LY.land?clamp(Math.min(W/800,A.h/325),.62,2):clamp(Math.min(W/390,A.h/640),.62,2);
  LY.U=Math.min(A.w,A.h);LY.no++;
  const w=Math.round(W*LY.dpr),h=Math.round(H*LY.dpr);
  if(gameCv.width!==w||gameCv.height!==h){gameCv.width=w;gameCv.height=h;}
  gx.setTransform(LY.dpr,0,0,LY.dpr,0,0);
  document.body.classList.toggle('land',LY.land);
}
let layT=0;
const relayout=()=>{layout();clearTimeout(layT);layT=setTimeout(()=>{layout();if(typeof afterResize==='function')afterResize();},160);if(typeof afterResize==='function')afterResize();};
window.addEventListener('resize',relayout);window.addEventListener('orientationchange',relayout);
/* where a scene puts its things, for the current play area. r = half width of the action in phone pixels */
const GEO={};
function geo(kind,o){o=o||{};const A=LY.A,key=kind+(o.r||'')+(o.dy||'')+(o.dx||'')+(o.id||'');let g=GEO[key];
  if(g&&g.no===LY.no)return g;
  const opt={cx:(A.cx+(o.dx||0)*A.w)/LY.W,cy:(A.cy+(o.dy||0)*A.h)/LY.H};
  if(o.r)opt.r=o.r;else if(!LY.land)opt.r=Math.min(LY.W,LY.H)*(/^(bowl|pan|pot)$/.test(kind)?.522:/^(board|counter|griddle|tray)$/.test(kind)?.49:.47);if(o.xmas||(seasonNow()&&(kind==='guest'||kind==='table'||kind==='pantry')))opt.xmas=true;
  g=SCENE.geo(kind,LY.W,LY.H,opt);g=Object.assign({},g);g.no=LY.no;g.kind=kind;g.opt=opt;GEO[key]=g;return g;}
const paintScene=(c,g)=>{if(typeof stageDress==='function'&&stageDress(c,g))return;SCENE(c,g.kind,LY.W,LY.H,g.opt);};
/* ---------- sparkles: a fixed pool, nothing is made while playing ---------- */
const FX={p:Array.from({length:260},()=>({on:false})),i:0,w:Array.from({length:7},()=>({on:false})),wi:0,
  clear(){for(const q of this.p)q.on=false;for(const q of this.w)q.on=false;},
  /* k: drop crumb spark puff leaf ring shave bubble dot bit */
  add(k,x,y,vx,vy,g,life,sz,col,bit){const q=this.p[this.i=(this.i+1)%this.p.length];
    q.on=true;q.k=k;q.x=x;q.y=y;q.vx=vx;q.vy=vy;q.g=g;q.life=life;q.t=0;q.sz=sz;q.col=col;q.rot=Math.random()*TAU;q.vr=(Math.random()-.5)*12;q.bit=bit||null;q.fl=1e9;return q;},
  burst(x,y,n,col,k,sp,sz){if(RM())n=Math.ceil(n*.4);const s=LY.s;sp=(sp||1)*s;k=k||'drop';
    for(let i=0;i<n;i++){const a=-PI/2+(Math.random()-.5)*(k==='spark'||k==='dot'?TAU:2.4),v=(90+Math.random()*210)*sp,
      c=Array.isArray(col)?col[i%col.length]:col;
      this.add(k,x,y,Math.cos(a)*v,Math.sin(a)*v*(k==='spark'?.9:1.1),(k==='spark'||k==='dot'?180:760)*s,.4+Math.random()*.5,(sz||1)*(2.4+Math.random()*3.8)*s,c);}},
  puff(x,y,n,col,r){if(RM())n=Math.ceil(n*.4);const s=LY.s;for(let i=0;i<n;i++)this.add('puff',x+(Math.random()-.5)*(r||30)*s,y+(Math.random()-.5)*(r||30)*.5*s,(Math.random()-.5)*60*s,(-10-Math.random()*30)*s,0,.5+Math.random()*.6,(6+Math.random()*9)*s,col||'#ffffff');},
  steam(x,y,r){if(RM()&&Math.random()<.6)return;const s=LY.s;this.add('steam',x+(Math.random()-.5)*(r||60)*s,y,(Math.random()-.5)*14*s,(-32-Math.random()*26)*s,0,1.1+Math.random()*.9,(9+Math.random()*9)*s,'#ffffff');},
  ring(x,y,r,col){const q=this.add('ring',x,y,0,0,0,.45,r,col||'#ffffff');q.vr=0;},
  bits(x,y,name,n,sp){if(RM())n=Math.ceil(n*.5);const s=LY.s;for(let i=0;i<n;i++){const a=-PI/2+(Math.random()-.5)*2.6,v=(100+Math.random()*170)*(sp||1)*s;this.add('bit',x,y,Math.cos(a)*v,Math.sin(a)*v,760*s,.5+Math.random()*.4,(9+Math.random()*4)*s,'#fff',name);}},
  /* a short warm word that floats up */
  word(tx,x,y,col,big){for(const o of this.w)if(o.on&&Math.abs(o.x-x)<220*LY.s&&Math.abs(o.y-y)<90*LY.s)o.on=false;const q=this.w[this.wi=(this.wi+1)%this.w.length];const m=Math.min(LY.A.w*.46,Math.max(40,String(tx).length*(big?30:21)*.29)*LY.s);q.on=true;q.tx=tx;q.x=clamp(x,LY.A.x0+m,LY.A.x1-m);q.y=clamp(y,LY.A.y0+(big?64:56)*LY.s+(LY.land?44:0),LY.A.y1-20*LY.s);q.t=0;q.col=col||'#fff';q.sz=(big?30:21)*LY.s;},
  upd(dt){for(const q of this.p){if(!q.on)continue;q.t+=dt;if(q.t>=q.life){q.on=false;continue;}
      q.vy+=q.g*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;q.rot+=q.vr*dt;if(q.y>q.fl){q.y=q.fl;q.vy*=-.3;q.vx*=.6;q.vr*=.5;}
      if(q.k==='steam')q.sz+=16*dt*LY.s;else if(q.k==='puff'){q.sz+=10*dt*LY.s;q.vx*=.97;}}
    for(const q of this.w){if(q.on){q.t+=dt;if(q.t>.95)q.on=false;}}},
  draw(c){
    for(const q of this.p){if(!q.on)continue;const k=1-q.t/q.life;
      if(q.k==='steam'){c.globalAlpha=k*.22*Math.min(1,q.t*5);c.fillStyle='#fff';c.beginPath();c.arc(q.x,q.y,q.sz,0,TAU);c.fill();}
      else if(q.k==='puff'){c.globalAlpha=k*.5;c.fillStyle=q.col;c.beginPath();c.arc(q.x,q.y,q.sz,0,TAU);c.fill();}
      else if(q.k==='ring'){c.globalAlpha=k;c.strokeStyle=q.col;c.lineWidth=(1+5*k)*LY.s;c.beginPath();c.arc(q.x,q.y,q.sz*(1.25-k*.75),0,TAU);c.stroke();}
      else if(q.k==='spark'){const z=q.sz*(.5+k);c.globalAlpha=Math.min(1,k*1.6);c.fillStyle=q.col;c.beginPath();
        for(let i=0;i<8;i++){const a=q.rot*.4+i*PI/4,r=i%2?z*.42:z*1.7;c.lineTo(q.x+Math.cos(a)*r,q.y+Math.sin(a)*r);}c.closePath();c.fill();}
      else if(q.k==='bit'){c.globalAlpha=Math.min(1,k*2);bit(c,q.bit,q.x,q.y,q.sz,q.rot);}
      else if(q.k==='shave'){c.globalAlpha=Math.min(1,k*2.5);c.strokeStyle=q.col;c.lineWidth=q.sz*.55;c.lineCap='round';c.beginPath();c.arc(q.x,q.y,q.sz*1.7,q.rot,q.rot+2.1);c.stroke();}
      else if(q.k==='crumb'){c.globalAlpha=Math.min(1,k*2);c.fillStyle=q.col;c.save();c.translate(q.x,q.y);c.rotate(q.rot);const z=q.sz;c.fillRect(-z*.7,-z*.55,z*1.4,z*1.1);c.restore();}
      else if(q.k==='bubble'){c.globalAlpha=Math.min(.8,k*1.6);c.strokeStyle='#fff';c.lineWidth=1.6*LY.s;c.fillStyle='rgba(255,255,255,.25)';c.beginPath();c.arc(q.x,q.y,q.sz,0,TAU);c.fill();c.stroke();}
      else if(q.k==='leaf'){c.globalAlpha=Math.min(1,k*2);c.fillStyle=q.col;c.save();c.translate(q.x,q.y);c.rotate(q.rot);c.beginPath();c.ellipse(0,0,q.sz*1.5,q.sz*.7,0,0,TAU);c.fill();c.restore();}
      else{c.globalAlpha=Math.min(1,k*2);c.fillStyle=q.col;c.beginPath();const sp=Math.min(1.8,1+Math.hypot(q.vx,q.vy)/(700*LY.s));c.ellipse(q.x,q.y,q.sz*sp,q.sz,Math.atan2(q.vy,q.vx),0,TAU);c.fill();}
    }
    for(const q of this.w){if(!q.on)continue;const k=q.t/.95,up=eo(Math.min(1,k*1.4))*34*LY.s,z=q.sz*(k<.16?.5+eback(k/.16)*.5:1);
      c.globalAlpha=k>.7?(1-k)/.3:1;label(c,q.tx,q.x,q.y-up,z,q.col);}
    c.globalAlpha=1;}
};
/* chunky readable lettering on the stage */
const FONT="'Baloo 2','Nunito',system-ui,sans-serif";
function label(c,tx,x,y,sz,col,al){c.font='800 '+Math.round(sz)+'px '+FONT;c.textAlign=al||'center';c.textBaseline='middle';c.lineJoin='round';
  c.strokeStyle='rgba(74,37,17,.92)';c.lineWidth=sz*.3;c.strokeText(tx,x,y);c.fillStyle=col||'#fff';c.fillText(tx,x,y);}
/* a soft cream chip with text, used sparingly inside a step */
function chip(c,tx,x,y,sz,col){c.font='800 '+Math.round(sz)+'px '+FONT;c.textAlign='center';c.textBaseline='middle';const w=c.measureText(tx).width+sz*1.3,h=sz*1.75;
  c.fillStyle='rgba(74,37,17,.22)';rr(c,x-w/2,y-h/2+2.5*LY.s,w,h,h/2);c.fill();c.fillStyle=col||'#fffaf0';rr(c,x-w/2,y-h/2,w,h,h/2);c.fill();c.fillStyle='#4a2511';c.fillText(tx,x,y+sz*.06);}
/* a value that springs back: squash and stretch for anything */
class Spring{constructor(k,d){this.x=0;this.v=0;this.k=k||260;this.d=d||13;}
  hit(v){this.v+=v;}
  upd(dt){const n=Math.max(1,Math.ceil(dt/.012)),h=dt/n;for(let i=0;i<n;i++){this.v+=(-this.k*this.x-this.d*this.v)*h;this.x+=this.v*h;}return this.x;}}
/* paint that covers something: sauce, butter, dirt, glaze. A small mask that only ever grows (or shrinks) */
class Cover{constructor(n){this.n=n||18;this.a=new Float32Array(this.n*this.n);this.ok=new Uint8Array(this.n*this.n);this.tot=0;}
  /* f(u,v) in -1..1 says whether that spot counts */
  shape(f){const n=this.n;this.tot=0;for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=(i+.5)/n*2-1,v=(j+.5)/n*2-1,k=f(u,v)?1:0;this.ok[j*n+i]=k;this.tot+=k;}return this;}
  dab(u,v,r,am){const n=this.n,x=(u+1)/2*n-.5,y=(v+1)/2*n-.5,q=r*n/2,i0=Math.max(0,Math.floor(x-q)),i1=Math.min(n-1,Math.ceil(x+q)),j0=Math.max(0,Math.floor(y-q)),j1=Math.min(n-1,Math.ceil(y+q));let got=0;
    for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){const d=Math.hypot(i-x,j-y);if(d>q)continue;const k=j*n+i,o=this.a[k];this.a[k]=Math.min(1.6,o+am*(1-.5*d/q));if(this.ok[k]&&o<.5&&this.a[k]>=.5)got++;}
    return got;}
  done(){let c=0;const m=this.a.length;for(let k=0;k<m;k++)if(this.ok[k]&&this.a[k]>=.5)c++;return this.tot?c/this.tot:1;}
  even(){let s=0,q=0,c=0;const m=this.a.length;for(let k=0;k<m;k++)if(this.ok[k]){const v=Math.min(1.6,this.a[k]);s+=v;q+=v*v;c++;}const mu=s/c;return mu?clamp(1-Math.sqrt(Math.max(0,q/c-mu*mu))/mu,0,1):0;}
  gap(){const n=this.n;let b=-1,bv=9;for(let k=0;k<this.a.length;k++)if(this.ok[k]&&this.a[k]<bv){bv=this.a[k];b=k;}return b<0?null:{u:(b%n+.5)/n*2-1,v:(Math.floor(b/n)+.5)/n*2-1,a:bv};}}
