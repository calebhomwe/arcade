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
  fB:.030,fH:.020,fL:.016,fP:.010,fC:.050,fN:.040,fT:.050,fE:.020,ruff:0,bib:0,fea:0,gape:.62,
  head:{w:.94,h:.88,d:.95,cy:.04,brow:.40,browx:.36,browy:.34,browz:.50,ck:.46,ckx:.50,cky:-.22,ckz:.30,my:-.28,mz:.60,ml:p([.34,.48,.62,.66,.68]),mw:p([.40,.42,.45,.48,.50]),mh:p([.25,.27,.30,.32,.33]),br:p([.10,.12,.14,.14,.14]),b0:.36,mk:.24,flew:.20,jw:.29,jb:.03,chin:.17,
    eye:{r:p([.300,.275,.235,.222,.215]),x:p([.42,.41,.39,.385,.38]),y:p([.06,.09,.12,.13,.13]),out:.20,tip:.04,deep:.60,iris:.86,pupil:.54,up:p([.78,.74,.66,.62,.60]),lo:-.80,shut:-.30,tilt:p([-.12,-.08,-.02,.06,.09]),au:.20,as:-.22,al:.10},
    nose:{w:p([.150,.155,.165,.170,.172])}},
  ear:{x:.72,y:.44,z:-.14,d:[.80,-.46,-.06],L:1.05,W:.34,w0:.72,w1:.72,f:.34,n:[.46,.90,0],rr:.52,rt:.20,rp:.06},
  tail:{L:p([.24,.38,.56,.62,.66]),r:p([.034,.032,.034,.042,.050]),a:.10,b:.35,rp:.45,rc:.18},rest:{jaw:0}};
  const mrg=(a,b)=>{for(const k in b){const v=b[k];if(v&&typeof v==='object'&&!Array.isArray(v)&&a[k]&&typeof a[k]==='object')mrg(a[k],v);else a[k]=Array.isArray(v)&&v.length===5?v[st-1]:v;}};if(x)mrg(o,typeof x==='function'?x(st,p,o):x);return o;}
/* nose, mouth, claws, collar: the same for most animals */
function faceParts(P,o,k,S0,S1,st,x){x=x||{};noseMesh(P,o,k.nose||'#17120f');tongueMesh(P,o);teeth(P,o);if(k.claw)claws(P,o,k.claw);if(k.wh)whiskers(P,o,k.wh[0],k.wh[1],k.wh[2]);if(k.collar!==0)neckwear(P,o,k,S0,S1,st);}
function neckwear(P,o,k,S0,S1,st){const u=o.N1;
  if(st===5){const F=collar(P,o,S0,S1,Object.assign({h:u*.62,at:.30,t:u*.17,gap:o.fN*.34,c:'#ffc531',edge:'#ffe58a',m:[.80,.72,.05]},k.col5||{}));badge(P,o,F,{k:'star',r:u*.36,c:'#ffd84a',m:[.88,.75,.05],mid:1,th:.26});P.ball(add(F.mid,F.out,u*.13),u*.115,col(k.gem||'#3f8cff'),[.95,.10,.5],F.bone,12);return;}
  const F=collar(P,o,S0,S1,Object.assign({h:u*[.34,.33,.32,.36][st-1],t:u*.15,gap:o.fN*.62,c:k.collar||'#d8363f',m:[.42,0,.12]},k.colr||{}));badge(P,o,F,{k:k.tag||'bone',r:u*[.36,.33,.32,.33][st-1],c:'#ffce45',m:[.85,.65,.05]});}
/* soft helpers for painting */
const rgbm=(c,k)=>[c[0]*k,c[1]*k,c[2]*k];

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
