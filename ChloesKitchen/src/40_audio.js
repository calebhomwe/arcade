/* ---------- sound ----------
   Everything heard is a recording (assets/audio, cut by assets/audio/make). 41_sounds.js holds SND: where each one sits.
   How to use it: AUDIO_API.md. How it is wired: one-shots + loops -> fx, music -> duck -> mus, voc, amb -> mix -> limiter -> out. */
const A={c:null,b:{},pk:{},lp:{},want:{},err:[],live:0,last:{},bag:{},late:[],raw:{},fillv:0,
  tune:null,auto:true,mu:null,duckT:0,busy:0,
/* ----- start, and staying alive on a phone ----- */
init(ctx){
  if(this.c)return;
  try{this.session();const AC=window.AudioContext||window.webkitAudioContext;if(!ctx&&!AC)return;this.c=ctx||new AC();}catch(e){this.oops('context',e);this.c=null;return;}
  const c=this.c,g=(to,v)=>{const n=c.createGain();n.gain.value=v===undefined?1:v;if(to)n.connect(to);return n;};
  try{
    const b=this.b;b.out=g(c.destination,0);
    b.trim=g(b.out,.94);                                  /* takes back the gain the limiter adds by itself */
    b.lim=c.createDynamicsCompressor();b.lim.threshold.value=-9;b.lim.knee.value=7;b.lim.ratio.value=9;b.lim.attack.value=.002;b.lim.release.value=.14;b.lim.connect(b.trim);
    b.mix=g(b.lim);b.fx=g(b.mix);b.one=g(b.fx);b.bed=g(b.fx);b.mus=g(b.mix);b.duck=g(b.mus);b.voc=g(b.mix);b.amb=g(b.mix);
    this.apply(true);this.load('ui');this.queue(['ui','cut','egg','dough','cook','water','serve']);
    if(!ctx){this.beat=setInterval(()=>this.tick(),110);this.music();}
  }catch(e){this.oops('graph',e);}
},
session(){try{if(navigator.audioSession)navigator.audioSession.type=(typeof S!=='undefined'&&S.cfg&&S.cfg.silentOk)?'playback':'ambient';}catch(e){}},   /* iOS 17+: ambient follows the silent switch */
unlock(){const c=this.c;if(!c||document.hidden)return;
  try{
    const stuck=c.state==='running'&&this.seen&&c.currentTime===this.seen[0]&&performance.now()-this.seen[1]>700;      /* iOS: says running, clock stands still */
    this.seen=[c.currentTime,performance.now()];
    if(stuck&&c.suspend)c.suspend().then(()=>c.resume()).catch(()=>{});
    else if(c.state!=='running'&&c.state!=='closed'){c.resume&&c.resume().catch(()=>{});const s=c.createBufferSource();s.buffer=c.createBuffer(1,1,22050);s.connect(c.destination);s.start(0);}
  }catch(e){}},
sleep(){const c=this.c;if(c&&c.state==='running'&&c.suspend)c.suspend().catch(()=>{});},
oops(w,e){if(this.err.length<20)this.err.push(w+': '+String(e&&e.message||e).slice(0,120));},
/* ----- volumes ----- */
apply(now){if(!this.c)return;this.session();const g=S.cfg,b=this.b,t=this.c.currentTime,k=(v,d,ref,p)=>Math.pow(clamp(v===undefined?d:v,0,100)/ref,p);
  const set=(n,v)=>{if(now===true)n.gain.setValueAtTime(v,t);n.gain.setTargetAtTime(v,t,.06);};
  set(b.out,g.mute?0:1);set(b.fx,k(g.sfx,88,88,1.4)*(g.asmr?1.18:1));set(b.voc,k(g.voice,88,80,1.3));set(b.amb,k(g.amb,50,50,1.3)*(g.asmr?1.6:1));
  this.mv=g.asmr?0:k(g.music,55,55,1.3);set(b.mus,this.mv);
  if(this.mv>0&&!g.mute&&this.tune&&!this.mu)this.start(this.tune);if(this.mv<=0&&this.mu)this.halt(.3);},
/* ----- files: read, decode once, find the true start by the hidden mark ----- */
get(f){return this.raw[f]||(this.raw[f]=(typeof fetch==='function'?fetch(SND.dir+f).then(r=>{if(!r.ok&&r.status!==0)throw Error(r.status+' '+f);return r.arrayBuffer();}):Promise.reject(Error('no fetch')))
  .catch(e=>new Promise((y,n)=>{const x=new XMLHttpRequest();x.open('GET',SND.dir+f);x.responseType='arraybuffer';x.onload=()=>x.response&&x.response.byteLength?y(x.response):n(e);x.onerror=()=>n(e);x.send();}))
  .catch(e=>{delete this.raw[f];throw e;}));},
/* effects are decoded at their own 32 kHz (a third less memory on a phone), music at the phone's rate */
low(){if(this.oc===undefined)try{this.oc=new (window.OfflineAudioContext||window.webkitOfflineAudioContext)(1,1,32000);}catch(e){this.oc=null;}return this.oc;},
decode(f,small){const w=this.get(f);delete this.raw[f];const dec=(c,a)=>new Promise((y,n)=>{const p=c.decodeAudioData(a,y,e=>n(e||Error('decode '+f)));if(p&&p.catch)p.catch(()=>{});});
  return w.then(a=>{const o=small&&this.low();return o?dec(o,a.slice(0)).catch(()=>dec(this.c,a)):dec(this.c,a);})
  .then(b=>{const d=b.getChannelData(0),m=Math.floor(b.sampleRate*.135);let k=0,v=0;for(let i=0;i<m;i++){const q=Math.abs(d[i]);if(q>v){v=q;k=i;}}return{b,o:k/b.sampleRate-SND.mark};});},
load(p){const k=this.pk;if(k[p])return k[p].w;const e=k[p]={b:null,o:0,s:'loading'};
  return e.w=this.decode(SND.f[p],true).then(r=>{e.b=r.b;e.o=r.o;e.s='ready';this.ready(p);}).catch(x=>{e.s='error';this.oops(p,x);setTimeout(()=>{if(k[p]===e&&this.c)delete k[p];},8000);});},
queue(L){const go=()=>{const p=L.shift();if(p)this.load(p).then(go,go);};go();},
ready(p){const t=performance.now();this.late=this.late.filter(q=>{if(SND.s[q[0]][0]!==p)return true;if(t-q[1]<450)this.hit(q[0],q[2],q[3]);return false;});if(p==='ui')this.room();},
room(){if(this.rm||!SND.l.room_l)return;try{const r=this.ring('room_l',this.b.amb,.0001);r.g.gain.setTargetAtTime(1,this.c.currentTime,1.5);this.rm=r;}catch(e){this.oops('room',e);}},
dish(r){if(!this.c)return;let s='';try{s=JSON.stringify(typeof r==='string'&&typeof RECIPES!=='undefined'?RECIPES.find(x=>x.id===r)||r:r);}catch(e){}
  const n=[['cut',/"(slice|cut|peel|grate|skewer)"/],['egg',/"(crack|wash|mash|squeeze|whisk|pipe)"/],['dough',/"(stir|whisk|knead|roll|fold|shape|spread|season|toss|mix)"/],['water',/"(pour|wash|ladle|simmer)"/],['cook',/"(fry|simmer|bake|blend|toss)"/],['serve',/./]];
  n.filter(x=>x[1].test(s)).forEach(x=>this.load(x[0]));},
/* ----- one-shots ----- */
GAP:{tap:.05,back:.05,pop:.05,tick:.06,timer:.09,coin:.09,drip:.12,whisk:.09,peel:.12,grate:.12,scrape:.12,clap:.08,spoon:.07,buzz:.25,mm:2.5,mm_big:2.5,giggle:3,ooh:2.5,season_salt:.09,season_pepper:.12,season_sprinkle:.07,season_flour:.12,sizzle:.25,wash:.14,steam:.4,bell:.4,ding:.6,done:.3,star:.12,whoosh:.08},
VAR:{ding:.004,bell:.004,medal_bronze:0,medal_silver:0,medal_gold:0,mm:.03,mm_big:.02,giggle:.03,ooh:.03,clap_few:.02,timer:.015,tick:.02,plate:.02,cutlery:.025,glass:.02},
hit(id,o,g){                                                /* returns true when it sounds */
  const s=SND.s[id],c=this.c;if(!s||!c)return false;o=o||{};const P=this.pk[s[0]],T=c.currentTime;
  if(!P||!P.b){this.load(s[0]);if(this.late.length<8)this.late.push([id,performance.now(),o,g]);return false;}
  const when=T+(o.t>0?+o.t:0);if(when-(this.last[id]===undefined?-9:this.last[id])<(this.GAP[id]||.045)||this.live>22)return false;this.last[id]=when;
  const n=(s.length-1)/2;let bag=this.bag[id];if(!bag||!bag.length){const l=this.bag['~'+id];bag=this.bag[id]=Array.from({length:n},(_,i)=>i);for(let i=n-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[bag[i],bag[j]]=[bag[j],bag[i]];}
    if(n>1&&bag[n-1]===l)bag.unshift(bag.pop());}
  const i=bag.pop();this.bag['~'+id]=i;
  try{
    const u=c.createBufferSource(),q=c.createGain(),v=this.VAR[id]===undefined?.045:this.VAR[id],vo=/^(mm|giggle|ooh)/.test(id);
    u.buffer=P.b;u.playbackRate.value=clamp((o.p||1)*(1+(Math.random()*2-1)*v),.4,2.4);
    const str=o.v===undefined?1:clamp(+o.v||0,0,1.5);q.gain.value=(g===undefined?1:g)*str*(1+(Math.random()*2-1)*.11);
    let e=q;const x=o.x===undefined?(Math.random()*2-1)*.07:clamp(+o.x||0,-1,1)*.6;if(c.createStereoPanner){e=c.createStereoPanner();e.pan.value=x;q.connect(e);}
    e.connect(vo?this.b.voc:this.b.one);u.connect(q);u.start(when,Math.max(0,P.o+s[1+i*2]),s[2+i*2]+.02);this.live++;
    u.onended=()=>{this.live--;try{u.disconnect();q.disconnect();e!==q&&e.disconnect();}catch(z){}};
    if(vo)this.dip(.5,s[2+i*2]+.2);return true;
  }catch(e){this.oops(id,e);return false;}},
/* ----- loops that follow a value ----- */
ring(l,to,g){const c=this.c,s=SND.l[l],P=this.pk[s[0]],u=c.createBufferSource(),q=c.createGain();u.buffer=P.b;u.loop=true;u.loopStart=P.o+s[1];u.loopEnd=P.o+s[1]+s[2];q.gain.value=g;u.connect(q);q.connect(to);
  u.start(c.currentTime,u.loopStart+Math.random()*s[2]*.98);return{u,g:q,stop(){try{u.stop();u.disconnect();q.disconnect();}catch(e){}}};},
/* layers: [loop, gain(v)]; r: speed(v); f: tone, a low-pass in Hz(v); hand: fades by itself when nobody calls */
LOOPS:(()=>{const R=(v,a,b)=>clamp((v-a)/(b-a),0,1),X=(v,a,b)=>Math.sin(R(v,a,b)*Math.PI/2),Y=(v,a,b)=>Math.cos(R(v,a,b)*Math.PI/2);const hand=(l,a,b,f)=>({l:[[l,v=>.22+.78*Math.pow(v,.8)]],r:v=>a+(b-a)*v,f:f||(v=>2600+9000*v),hand:1});
  return{
  sizzle:{l:[['siz_lo',v=>X(v,0,.12)*(.55+.45*Y(v,.35,.8))],['siz_mid',v=>.95*X(v,.14,.5)*(.62+.38*Y(v,.7,1))],['siz_hi',v=>1.05*X(v,.5,1)]],r:v=>.96+.08*v,f:v=>3600+9500*v},
  simmer:{l:[['sim_lo',v=>1.15*X(v,0,.2)*Y(v,.4,.8)],['sim_mid',v=>1.05*X(v,.18,.55)*(.55+.45*Y(v,.7,1))],['sim_hi',v=>1.02*X(v,.55,1)]],r:v=>.94+.1*v,f:v=>2400+8000*v},
  oven:{l:[['oven',v=>.35+.75*v]],r:v=>.97+.05*v,f:v=>900+2600*v},
  tap:{l:[['tap_lo',v=>1.1*X(v,0,.15)*(.45+.55*Y(v,.3,.7))],['tap_hi',v=>X(v,.22,.95)]],r:v=>.96+.07*v,f:v=>4200+8000*v},
  mixer:{l:[['mixer',v=>.3+.6*v]],r:v=>.74+.34*v,f:v=>2600+6500*v,slow:.16},
  blender:{l:[['blender',v=>.3+.62*v]],r:v=>.72+.36*v,f:v=>2400+6500*v,slow:.18},
  pour:{k:{water:'pr_water',milk:'pr_milk',batter:'pr_batter',syrup:'pr_syrup'},d:'water',l:[['',v=>.3+.75*v]],r:v=>.95+.08*v,f:v=>3200+7000*v,jug:1},
  stir:{k:{batter:'st_batter',eggs:'st_eggs',egg:'st_eggs',smoothie:'st_batter',pot:'st_pot',dough:'st_dough',beef:'st_dough',salad:'st_salad'},d:'st',l:[['',v=>.24+.76*Math.pow(v,.8)]],r:v=>.7+.62*v,f:v=>2200+7000*v,hand:1},
  whisk:hand('whisk_l',.74,1.3),roll:hand('roll_l',.72,1.22),knead:hand('knead_l',.74,1.2),grate:hand('grate_l',.74,1.3),peel:hand('peel_l',.8,1.24),spread:hand('spread_l',.72,1.2),shake:hand('shake_l',.86,1.18)};})(),
SAME:{water:'tap',bubble:'simmer',boil:'simmer',fry:'sizzle',mix:'stir'},
loop(n,v,kind){n=this.SAME[n]||n;const D=this.LOOPS[n];if(!D)return;v=clamp(+v||0,0,1);
  let l='';if(D.k){l=D.k[kind]||(n==='stir'?'st_batter':'pr_water');}const w=this.want[n]||(this.want[n]={v:0,l:''});
  if(w.l!==l&&this.lp[n]){this.drop(n,.12);}w.l=l;w.v=v;w.at=performance.now();if(!this.c)return;
  const L=this.lp[n];if(!L){if(v>.001)this.spin(n);return;}
  if(Math.abs(L.v-v)>.012||(v===0)!==(L.v===0))this.steer(L,v,.07);},
spin(n){const D=this.LOOPS[n],w=this.want[n],c=this.c,ls=D.l.map(x=>x[0]||w.l),p=SND.l[ls[0]]&&SND.l[ls[0]][0];if(!p)return;
  const P=this.pk[p];if(!P||!P.b){this.load(p);return;}
  try{const g=c.createGain(),f=c.createBiquadFilter();g.gain.value=0;f.type='lowpass';f.Q.value=.3;f.frequency.value=3000;let head=f,j=null;if(D.jug){j=c.createBiquadFilter();j.type='peaking';j.Q.value=1.3;j.gain.value=5;j.frequency.value=500;j.connect(f);head=j;}
    f.connect(g);g.connect(this.b.bed);const L=this.lp[n]={n,D,g,f,j,v:-1,rs:ls.map(x=>this.ring(x,head,0)),dr:ls.map(()=>1),dp:1,quiet:0};this.steer(L,w.v,D.slow||.05);}catch(e){this.oops(n,e);}},
steer(L,v,k){const t=this.c.currentTime,D=L.D;k=Math.max(k,D.slow||0);L.v=v;const on=v>.001;
  L.g.gain.setTargetAtTime(on?1:0,t,on?k:D.hand?.05:.07);if(!on)return;
  L.f.frequency.setTargetAtTime(D.f(v),t,k);const r=D.r(v)*L.dp*(D.jug?.94+.17*this.fillv:1);if(L.j)L.j.frequency.setTargetAtTime(430*Math.pow(2,1.7*this.fillv),t,.1);
  L.rs.forEach((x,i)=>{x.g.gain.setTargetAtTime(D.l[i][1](v)*L.dr[i],t,k);x.u.playbackRate.setTargetAtTime(r,t,k);});},
drop(n,after){const L=this.lp[n];if(!L)return;delete this.lp[n];L.g.gain.setTargetAtTime(0,this.c.currentTime,.05);setTimeout(()=>{L.rs.forEach(x=>x.stop());try{L.f.disconnect();L.g.disconnect();L.j&&L.j.disconnect();}catch(e){}},400);},
fill(v){this.fillv=clamp(+v||0,0,1);},
off(){for(const n in this.want)this.want[n].v=0;if(this.c)for(const n in this.lp){this.steer(this.lp[n],0,.04);this.lp[n].quiet=Math.max(this.lp[n].quiet,1);}this.fillv=0;},
/* nine times a second: loops breathe, hands stop, quiet loops are let go, music makes room */
tick(){const c=this.c;if(!c||c.state!=='running')return;const t=performance.now();let act=0;this.k=(this.k||0)+1;
  for(const n in this.want)if(this.want[n].v>.001&&!this.lp[n])this.spin(n);
  for(const n in this.lp){const L=this.lp[n],w=this.want[n];
    if(L.D.hand&&L.v>0&&t-w.at>200){w.v=0;this.steer(L,0,.05);}
    if(L.v>0){L.quiet=0;act+=n==='oven'?.15:.5+.5*L.v;
      if((this.k+n.length)%6===0){L.dr=L.dr.map(()=>.84+Math.random()*.32);L.dp=.985+Math.random()*.03;this.steer(L,L.v,.45);}else if(L.D.jug)this.steer(L,L.v,.09);}
    else if(++L.quiet>9)this.drop(n);}
  const d=t<this.duckT?this.duckV:1-.38*Math.min(1,act);if(Math.abs(d-(this.dv||0))>.02){this.dv=d;this.b.duck.gain.setTargetAtTime(d,c.currentTime,d<this.dl?.12:.5);}this.dl=d;
  this.flow();},
dip(v,s){this.duckV=v;this.duckT=performance.now()+s*1000;},
/* ----- music: sections of one tune, put in a new order every time, each ringing over into the next ----- */
FLOW:{home:{g:1,A:'BCB',B:'ACAA',C:'ABA'},cook:{g:.8,A:'BCB',B:'ACC',C:'ABA'},bake:{g:.85,A:'BBA',B:'A'},xmas:{g:.95,A:'BB',B:'CCA',C:'A'}},
music(n){if(n==='auto'){this.auto=true;n=undefined;}else if(n!==undefined)this.auto=false;
  if(n===undefined){let s='';try{s=document.body.dataset.screen;}catch(e){}n=s==='cooking'?'cook':'home';}
  if(n!==null&&!SND.m[n])n='home';if(n===this.tune)return;this.tune=n;if(!this.c)return;this.halt(.45);if(n&&this.mv>0)this.start(n);},
start(n){const m=this.mu={n,s:{},at:0,cur:null,g:this.c.createGain()};m.g.gain.value=this.FLOW[n].g;m.g.connect(this.b.duck);const ks=Object.keys(SND.m[n]);
  const next=()=>{const k=ks.shift();if(!k||this.mu!==m)return;this.decode(SND.m[n][k][0]).then(r=>{if(this.mu!==m)return;m.s[k]=r;this.flow();next();}).catch(e=>{this.oops('music '+n+k,e);next();});};next();},
halt(k){const m=this.mu;if(!m)return;this.mu=null;const t=this.c.currentTime;m.g.gain.setTargetAtTime(0,t,k);setTimeout(()=>{(m.u||[]).forEach(u=>{try{u.stop();u.disconnect();}catch(e){}});try{m.g.disconnect();}catch(e){}m.s={};},k*5500+300);},
flow(){const m=this.mu,c=this.c;if(!m||!c)return;const t=c.currentTime;if(m.at&&m.at-t>1.3)return;const have=Object.keys(m.s);if(!have.length)return;
  let k='A';if(m.cur){const f=this.FLOW[m.n][m.cur].split('').filter(x=>m.s[x]);k=f.length?pick(f):m.cur;}else if(!m.s.A)k=have[0];
  const at=Math.max(m.at||0,t+.06),u=c.createBufferSource();u.buffer=m.s[k].b;u.connect(m.g);u.start(at,Math.max(0,m.s[k].o+SND.head));m.cur=k;m.at=at+SND.m[m.n][k][1];
  m.u=(m.u||[]).filter(x=>!x.fin);m.u.push(u);u.onended=()=>{u.fin=1;try{u.disconnect();}catch(e){}};},
/* ----- the rest ----- */
say(k){const id={mm:'mm',yum:'mm',ooh:'ooh',wow:'ooh',giggle:'giggle',mmm:'mm_big'}[k];return id?this.hit(id,{}):false;},
names(){return{sfx:Object.keys(this.sfx0),loops:Object.keys(this.LOOPS),music:Object.keys(SND.m)};},
info(){const p={};for(const k in SND.f)p[k]=this.pk[k]?this.pk[k].s:'waiting';return{state:this.c?this.c.state:'none',packs:p,live:this.live,loops:Object.keys(this.lp).filter(n=>this.lp[n].v>0),tune:this.tune,section:this.mu?this.mu.cur:null,err:this.err.slice()};}
};
/* ----- the names the game uses ----- */
{const FOOD={hard:/carrot|potato|apple|pear|pumpkin|squash|beet|choc|nut|radish|ginger$|cinnamon|swede|turnip/,herb:/herb|chive|basil|parsley|mint|dill|spinach|thyme|coriander|spring/,
   bread:/bread|toast|sandwich|bun|roll|pizza|pie|cake|tortilla|cookie|biscuit|pastry|croissant|wrap/,crisp:/crisp|onion|cuke|cucumber|lettuce|pepper|chil|celery|leek|cabbage|broccoli|corn|green|bean|pea|slaw/,soft:/./};
 const H=(id,o,g)=>A.hit(id,o,g),o2=(k,o)=>k&&typeof k==='object'?k:o,kd=(k,list,d)=>typeof k==='string'&&list.includes(k)?k:d;
 const one=(id,g)=>(k,o)=>H(id,o2(k,o),g),two=(a,b,g)=>(on,o)=>H(on===false||on==='close'?b:a,o2(on,o),g);
 A.sfx={
  /* prep */
  chop(f,o){f=typeof f==='string'?f.toLowerCase():'crisp';let k=FOOD[f]&&f!=='soft'?f:null;if(!k)for(k in FOOD)if(FOOD[k].test(f))break;return H('chop_'+k,o2(arguments[0],o));},
  peel:one('peel'),grate:one('grate'),skewer:one('skewer'),eggTap:one('eggtap'),crack:one('crack'),eggOpen:one('eggopen'),
  plop(k,o){return H('plop_'+kd(k,['egg','berry','dough','water','heavy'],'egg'),o2(k,o));},
  whisk:one('whisk'),slap:one('slap'),press:one('press'),fold:one('fold'),mash:one('mash'),wash:one('wash'),drip:one('drip'),
  squeeze(k,o){return H('squeeze_'+kd(k,['lemon','sauce','cream'],'lemon'),o2(k,o));},
  season(k,o){const m={sugar:'salt',pepper:'pepper',flour:'flour',cocoa:'flour',cinnamon:'flour',icing:'flour',powder:'flour',sprinkle:'sprinkle',seed:'sprinkle',nut:'sprinkle',choc:'sprinkle',chive:'sprinkle',herb:'sprinkle',cheese:'sprinkle'};return H('season_'+(m[k]||'salt'),o2(k,o));},
  place(k,o){return H(k==='plate'?'plate':'place_'+kd(k,['soft','bread','leaf','board','pan'],'soft'),o2(k,o));},
  scrape:one('scrape'),pour(k,o){return H('pour_'+kd(k,['water','milk','batter','syrup'],'water'),o2(k,o));},
  /* cooking */
  sizzle:one('sizzle'),steam:one('steam'),knob:one('knob'),timer:one('timer'),ding:one('ding'),
  flip(k,o){if(k==='up')return H('flip_up',o);if(k==='land')return H('flip_land',o);H('flip_up',o2(k,o));return H('flip_land',{...(o2(k,o)||{}),t:.45});},
  lid:two('lid_open','lid_close'),ovenDoor:two('oven_open','oven_close'),cupboard:two('cupboard_open','cupboard_close'),drawer:two('drawer_open','drawer_close'),fridge:two('fridge_open','fridge_close'),
  /* serving */
  plate:one('plate'),cutlery:one('cutlery'),glass:one('glass'),napkin:one('napkin'),towel:one('towel'),bite(k,o){return H(k==='soft'?'bite_soft':'bite_crunchy',o2(k,o));},sip:one('sip'),
  /* kind words without words */
  good(){return H('spoon',{},.95);},great(){return H('clap',{},.9);},perfect(){H('clap',{});H('spoon',{t:.11},.6);if(Math.random()<.22)H('mm',{t:.32},.8);return true;},
  chime(v,cb){v=+v||0;if(v>=90)return this.perfect();if(v>=70)return H('spoon',{},.95);return H('place_soft',{},.6);},
  clap(k){return H(k==='few'?'clap_few':'clap',{});},mm(k){return H(k==='big'||k==='adult'?'mm_big':'mm',{});},giggle:one('giggle'),ooh:one('ooh'),spoon:one('spoon'),
  done:one('done'),star:one('star'),pass:one('pass'),gift:one('gift'),
  medal(k){k=kd(k,['bronze','silver','gold'],'gold');A.dip(.32,k==='gold'?3:2.3);if(k==='gold')H('clap_few',{t:.5},.62);return H('medal_'+k,{},.7);},
  fan(n){return this.medal(n>=3?'gold':n===2?'silver':'bronze');},
  coin:one('coin'),buzz:one('buzz'),
  /* interface */
  tap:one('tap'),back:one('back'),toggle:two('toggle_on','toggle_off'),open:one('open'),close:one('close'),page:one('page'),pop:one('pop'),whoosh:one('whoosh'),tick:one('tick'),bell:one('bell')};
 A.sfx0=A.sfx;
 /* the first real touch starts sound, every later one wakes it if the phone put it to sleep */
 const wake=()=>{if(!A.c)A.init();A.unlock();};['touchend','pointerup','click','keydown'].forEach(e=>document.addEventListener(e,wake,{capture:true,passive:true}));
 const vis=()=>{if(document.hidden)A.sleep();else A.unlock();};document.addEventListener('visibilitychange',vis);window.addEventListener('pagehide',()=>A.sleep());window.addEventListener('pageshow',()=>A.unlock());
 try{new MutationObserver(()=>{if(A.auto&&A.c)A.music();}).observe(document.body,{attributes:true,attributeFilter:['data-screen']});}catch(e){}
 /* fetch the first two files early (no sound yet), so the first tap is heard at once */
 window.addEventListener('load',()=>setTimeout(()=>{try{A.get(SND.f.ui).catch(()=>{});A.get(SND.m.home.A[0]).catch(()=>{});}catch(e){}},900));}
