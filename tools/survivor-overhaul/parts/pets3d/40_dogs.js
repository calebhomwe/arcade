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
