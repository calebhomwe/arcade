/* ---------- cooking: one dish is a run of short steps ----------
   STEP[kind](cfg, K) returns the step that is on the stage:
     upd(dt)  draw(c)            every frame
     down(x,y) move(x,y) up(x,y,cancelled)      one finger, stage pixels
     hand(k)  -> {x,y,g}         where the helping hand points, k runs 0..1 over and over (g: point press swipe drag circle hold pinch)
     bot()    -> {x,y,d}         where a good cook's finger would be right now (used by the self-test and by the browser tests)
     q()      -> 0..1            how good it is so far (asked when the time is up)
     auto                        true while the step finishes something by itself
   K is the step's kit: K.done(q, tip) ends it, K.good/K.ok say something kind, K.tol(px) widens a window. */
const STEP={};
class Kit{
  constructor(s,cfg){this.s=s;this.c=cfg;this.t=0;this.live=false;this.over=false;this.hard=cfg.hard||0;this.limit=0;this.rn=rng((s.seed||1)+'|'+cfg.m+'|'+(cfg.v||0)+'|'+(cfg.i||0));this.lp=[];}
  get W(){return LY.W;} get H(){return LY.H;} get A(){return LY.A;} get z(){return LY.s;} get U(){return LY.U;} get land(){return LY.land;}
  has(u){return!!S.own[u]&&!this.s.sandbox;}
  /* windows: generous for a beginner, a little tighter later, much wider with Assist */
  tol(v,up){return v*(1.28-.42*this.hard)*(this.s.ast?1.55:1)*(up&&this.has(up)?1.35:1);}
  spd(up){return up&&this.has(up)?1.3:1;}
  loop(n,v,k){A.loop(n,v,k);}
  word(tx,x,y,col,big){FX.word(tx,x,y,col,big);}
  /* small praise and small help while playing; both feed the streak */
  good(x,y,tx){const s=this.s;s.cb++;s.best=Math.max(s.best,s.cb);FX.burst(x,y+16*LY.s,s.cb>=3?6:3,'#ffd23e','spark');if(tx||s.t-(this.gt||-9)>.75){this.gt=s.t;FX.word(tx||pick(['Nice!','Lovely!','Good!','Yes!']),x,y,'#ffe08a');}}
  ok(x,y,tx){this.s.cb=0;if(tx)FX.word(tx,x,y,'#ffffff');}
  shake(v){if(!RM())this.s.shake=Math.max(this.s.shake,v*LY.s);}
  done(q,tip){if(this.over)return;this.over=true;CK.judge(clamp(q,0,1),tip);}
}
const CK={s:null,raf:false,errs:[],
/* o: {chef, pair:[who,who], only:cfg (practice), sandbox, seed, n} */
start(id,o){o=o||{};const r=R(id)||RECIPES[0];
  const plan=o.only?[{...o.only}]:o.steps?o.steps.map(c=>({...c})):planFor(r,{chef:o.chef,n:o.n});plan.forEach((c,i)=>{c.i=i;});
  this.s={r,o,plan,i:-1,cur:null,K:null,old:null,ph:'wait',pt:0,t:0,limit:1,left:1,res:[],paused:false,shake:0,cb:0,best:0,idle:0,ptr:null,px:0,py:0,slow:1,
    rlx:o.relax!==undefined?o.relax:S.cfg.relax,ast:o.assist!==undefined?o.assist:S.cfg.assist,sandbox:!!o.sandbox,seed:o.seed||hash(id+dayKey()+(o.n!==undefined?o.n:playsOf(id))),bar:-1};
  FX.clear();document.body.classList.remove('moment');FEEL.rays=0;
  if(!o.sandbox){DRESS.mess.length=0;A.dish(r.id);go('cooking');layout();this.hudNew();
    const wait=Promise.race([Promise.resolve(ART.need(r.id,...plan.map(c=>'step.'+c.m).filter(n=>ART.known(n)))),new Promise(f=>setTimeout(f,1600))]);
    const me=this.s;$('#cover').classList.add('on');wait.then(()=>{if(this.s!==me)return;$('#cover').classList.remove('on');this.next();});}
  else this.next();
  this.loop();},
loop(){if(this.raf)return;this.raf=true;let last=performance.now();
  const f=t=>{requestAnimationFrame(f);const dt=Math.min(.05,Math.max(0,(t-last)/1000));last=t;const s=this.s;
    if(!s||s.sandbox||document.body.dataset.screen!=='cooking')return;
    try{if(!s.paused)this.upd(dt);if(this.s===s)this.draw(gx);}
    catch(e){if(this.errs.length<30)this.errs.push(String(e&&e.stack||e));if(!s.bad){s.bad=1;console.error(e);}
      /* never a dead stop: a step that breaks is handed in with a silver */
      if(s.K&&!s.K.over&&++s.bad>40){s.bad=0;s.K.done(.7);}}};
  requestAnimationFrame(f);},
/* the player for step i when two cook together */
who(i){const p=this.s.o.pair;return p?p[i%2]:null;},
next(){const s=this.s,i=s.i+1;A.off();
  if(i>=s.plan.length)return this.finish();
  s.old=s.cur;s.i=i;const cfg=s.plan[i];
  const K=new Kit(s,cfg);s.K=K;s.cur=STEP[cfg.m](cfg,K);s.pt=0;s.ptr=null;s.idle=0;s.ph=s.old&&!s.sandbox?'slide':'card';
  const base=STEPS[cfg.m].T*(s.cur.len||1);
  s.limit=s.left=s.rlx?0:base*(s.sandbox?3:1.75-.45*K.hard);K.limit=s.limit;
  if(s.sandbox){s.ph='play';K.live=true;return;}
  if(!s.o.only&&!s.sandbox)S.seen[cfg.m]=(S.seen[cfg.m]||0)+1;
  if(s.o.pair){s.ph='pass';this.pass();}else{this.card();if(s.old)A.sfx.whoosh();}
  this.hudStep();this.palStep();},
/* ---- the helper in the corner: a tip at the start of a new kind of step, and a face for how it goes ---- */
palStep(){const s=this.s,c=s.plan[s.i],k=pal(),e=$('#pal'),low=s.cur.low||s.o.pair;if(e.dataset.k!==k){e.dataset.k=k;e.firstElementChild.innerHTML=PERSON.html(k,{view:'bust',face:'happy',pose:'encourage',outfit:COOKS[k].free,hat:'chef'});}
  e.classList.toggle('on',!low&&!RM.x);this.palFace('happy');$('#palB').classList.remove('on');if(!low&&(S.seen[c.m]||0)<=1&&!s.o.only)this.palSay(TIPS[c.m]);},
palFace(f){const e=$('#pal');if(e.dataset.f===f)return;e.dataset.f=f;PERSON.set(e.firstElementChild,{face:f});},
palSay(t){if(!t)return;const b=$('#palB');b.textContent=t;b.classList.add('on');clearTimeout(this.pT);this.pT=setTimeout(()=>b.classList.remove('on'),3600);},
/* ---- title card, pass-the-phone card, judgement ---- */
card(){const s=this.s,c=s.plan[s.i],m=STEPS[c.m],e=$('#card');
  e.innerHTML=`<span class="ci">${ICON(m.i,66)}</span><span class="ct"><b>${m.v}</b><small>${c.l||m.t}</small></span>`;
  e.className='on';clearTimeout(this.cT);},
hideCard(){$('#card').className='';},
pass(){const s=this.s,w=this.who(s.i),e=$('#pass'),c=s.plan[s.i];e.innerHTML=`<div class="pbox"><div class="ph">${PERSON.head(w,'happy',128)}</div><h3>${pName(w)}’s turn</h3>
  <p>${STEPS[c.m].v}: ${c.l||''}</p><button class="btn w" id="passB">I’m ready</button></div>`;e.classList.add('on');if(s.i>0)A.sfx.pass();
  on($('#passB'),'click',()=>{A.sfx.tap();e.classList.remove('on');if(this.s!==s)return;s.ph=s.old?'slide':'card';s.pt=0;this.card();});},
judge(q,tip){const s=this.s,c=s.plan[s.i],g=medalOf(Math.max(1,Math.round(q*100)));
  s.res.push({m:c.m,q,g,l:c.l,who:this.who(s.i)});A.off();s.ptr=null;s.ph='judge';s.pt=0;
  if(g===3)s.cb++;s.best=Math.max(s.best,s.cb);
  if(s.sandbox)return;
  if(!s.o.only||true){S.skill[c.m]=Math.max(S.skill[c.m]||0,g);if(g===3)S.st.perfect++;S.st.combo=Math.max(S.st.combo,s.best);}
  A.sfx.chime(Math.round(q*100),s.cb);FEEL.grade(g,s.cb);DAILY.step(c.m,g);vib(g===3?18:8);
  this.palFace(['','wink','happy','joy'][g]);$('#palB').classList.remove('on');const e=$('#judge'),A0=LY.A;
  e.innerHTML=`<span class="jm">${ICON(['','medal.bronze','medal.silver','medal.gold'][g],LY.land?96:122)}</span><b>${pick(WORDS[g])}</b>${g<3&&tip?`<small>${tip}</small>`:''}`;
  e.className='on g'+g;const x=A0.cx,y=A0.cy-20*LY.s;
  FX.ring(x,y,130*LY.s,'#ffe08a');
  if(g===3)FX.burst(x,y,26,['#ffd23e','#ff7fa3','#fff6c8','#8fd48a'],'spark',1.5,1.2);
  else FX.burst(x,y,g===2?12:6,['#e8eef5','#fff','#ffd9e4'],'spark',1.1);
  const d=$$('#pips i')[s.i];if(d)d.className='g'+g;},
/* ---- time ---- */
upd(dt){const s=this.s;s.t+=dt;s.pt+=dt;FX.upd(dt);if(s.ph==='moment')return MOMENT.upd(dt);this.dt=dt;
  if(s.shake>.2)s.shake*=Math.pow(.0025,dt);else s.shake=0;
  const K=s.K,cur=s.cur;
  if(s.ph==='slide'){if(s.pt>.34){s.ph='card';s.pt=0;s.old=null;}else{cur.upd&&cur.upd(0);return;}}
  if(s.ph==='card'){cur.upd(0);if(s.pt>(s.o.only?.8:1)){this.begin();}return;}
  if(s.ph==='pass')return;
  if(s.ph==='play'){K.t+=dt;s.idle=s.ptr===null?s.idle+dt:0;cur.upd(dt);
    if(this.s!==s||s.ph!=='play')return;
    if(s.limit&&!cur.auto){s.left-=dt;if(s.left<=0){s.left=0;if(cur.up&&s.ptr!==null)cur.up(s.px,s.py,true);const q=cur.q?cur.q():.5;
        if(s.ph==='play')K.done(clamp(q*.92,.3,1),'Time! That will do nicely.');}}
    this.bar();return;}
  if(s.ph==='judge'){cur.upd(dt);
    if(s.pt>(s.sandbox?.02:1.02)){if(!s.sandbox)$('#judge').className='';this.next();}}},
begin(){const s=this.s;if(s.ph!=='card')return;s.ph='play';s.pt=0;s.idle=0;s.K.live=true;this.hideCard();},
bar(){const s=this.s,k=s.limit?s.left/s.limit:1,v=Math.round(k*200);if(v===s.bar)return;s.bar=v;const b=$('#tbar i');b.style.transform=`scaleX(${v/200})`;b.className=k<.25?'lo':'';},
draw(c){const s=this.s,W=LY.W;
  if(s.ph==='moment'){MOMENT.draw(c);return;}
  c.save();if(s.shake)c.translate((Math.random()-.5)*s.shake*2,(Math.random()-.5)*s.shake*2);
  if(s.ph==='slide'&&s.old&&!RM()){const k=eio(clamp(s.pt/.34,0,1));
    c.save();c.translate(-k*W,0);c.beginPath();c.rect(0,0,W+1,LY.H);c.clip();s.old.draw(c);c.restore();
    c.save();c.translate((1-k)*W,0);c.beginPath();c.rect(0,0,W+1,LY.H);c.clip();s.cur&&s.cur.draw(c);c.restore();}
  else if(s.cur){c.save();s.cur.draw(c);c.restore();stageOver(c);if(s.ph==='judge')FEEL.draw(c,this.dt||0);
    const show=s.ph==='card'?clamp(s.pt/.2,0,1):(s.ph==='play'&&s.ptr===null&&s.idle>=2&&!s.cur.auto?clamp((s.idle-1.9)/.3,0,1):0);
    if(show&&s.cur.hand&&s.ph!=='pass'){const pd=s.cur.pace||1.15,tt=s.ph==='card'?s.pt:s.idle-2,h=s.cur.hand((tt/pd)%1,tt);if(h){c.globalAlpha=show;ART.hand(c,h.g||'point',h.x,h.y,74*LY.s,s.t);c.globalAlpha=1;}}
    FX.draw(c);}
  c.restore();},
/* ---- head bar ---- */
hudNew(){const s=this.s;$('#pal').classList.remove('on');$('#palB').classList.remove('on');$('#ckName').textContent=s.o.only?'Practice':s.o.title||s.r.n;$('#pips').innerHTML=s.plan.map(()=>'<i></i>').join('');
  $('#pips').style.display=s.o.only?'none':'';$('#judge').className='';$('#card').className='';$('#pass').classList.remove('on');$('#pause').classList.remove('on');
  $('#pRlx').classList.toggle('on',s.rlx);$('#pAst').classList.toggle('on',s.ast);},
hudStep(){const s=this.s,c=s.plan[s.i];$$('#pips i').forEach((d,j)=>{if(j===s.i)d.className='cu';else if(j>s.i)d.className='';});
  $('#ckTip').innerHTML=`<span>${ICON(STEPS[c.m].i,22)}</span>${STEPS[c.m].t}`;s.bar=-1;$('#tbar').style.visibility=s.limit?'':'hidden';this.bar();
  const w=this.who(s.i);$('#ckWho').innerHTML=w?PERSON.head(w,'happy',40):'';$('#ckWho').style.display=w?'':'none';},
pause(){const s=this.s;if(!s||s.ph==='moment'||s.sandbox||s.paused||document.body.dataset.screen!=='cooking')return;if(s.ptr!==null&&s.cur&&s.cur.up){s.cur.up(s.px,s.py,true);s.ptr=null;}
  s.paused=true;A.off();$('#pause').classList.add('on');},
resume(){const s=this.s;if(!s)return;s.paused=false;$('#pause').classList.remove('on');},
/* ---- the end of a dish ---- */
score(res){const v=res.length?avg(res.map(r=>r.q)):0,t=Math.round(v*100);return{total:t,m:medalOf(Math.max(1,t)),gold:res.filter(r=>r.g===3).length,n:res.length};},
finish(){const s=this.s,sc=this.score(s.res);s.ph='finished';s.sc=sc;A.off();
  if(s.sandbox)return;
  const best=s.res.slice().sort((a,b)=>b.q-a.q)[0];
  if(s.o.only){save();return practiceDone(s,sc);}
  if(s.o.rush){save();return RUSH.done(s,sc);}
  const id=s.r.id,o=S.mast[id]||{best:0,plays:0,m:0,crown:false},wasM=o.m||0,first=!o.plays,isDod=todaysDish().id===id&&S.dod.d!==dayKey();
  const pay=[0,.45,.7,1][sc.m]*s.r.rw*(s.o.chef?1.35:1);
  let coins=Math.round(pay*(isDod?1.5:1)),extra=[];
  if(isDod){S.dod={d:dayKey(),done:1};extra.push('Dish of the day');}
  if(first){coins+=40;extra.push('New dish +40');}
  if(sc.m>wasM){coins+=20*sc.m;if(!first)extra.push('Better medal +'+20*sc.m);}
  o.plays++;o.best=Math.max(o.best,sc.total);o.m=Math.max(wasM,sc.m);const crown=s.o.chef&&sc.m===3&&!o.crown;if(s.o.chef&&sc.m===3)o.crown=true;
  if(crown){coins+=100;extra.push('Crown +100');}
  S.mast[id]=o;if(!S.found[id])S.found[id]=dayKey();
  S.coins+=coins;const l0=lvl();S.xp+=12+Math.round(sc.total/4);S.st.meals++;if(sc.m===3)S.st.gold++;if(s.o.pair)S.st.pair++;
  S.loyal[s.r.who]=(S.loyal[s.r.who]||0)+1;S.st.given++;
  save();MOMENT.start({s,sc,best,coins,extra,first,wasM,crown,up:lvl()>l0});}
};
/* ---------- finger ---------- */
const pXY=e=>({x:e.clientX,y:e.clientY});
on(gameCv,'pointerdown',e=>{e.preventDefault();A.unlock();const s=CK.s;if(!s||s.paused||s.ptr!==null)return;
  if(s.ph==='moment')return MOMENT.tap();
  if(s.ph==='card'&&s.pt>.18)CK.begin();
  if(s.ph!=='play')return;
  const p=pXY(e);s.ptr=e.pointerId;s.idle=0;s.px=p.x;s.py=p.y;FX.ring(p.x,p.y,14*LY.s,'#fff4d5');try{gameCv.setPointerCapture(e.pointerId);}catch(x){}
  const heard=FEEL.n;if(s.cur.down)s.cur.down(p.x,p.y);if(FEEL.n===heard&&s.ph==='play')FEEL.touch(s.plan[s.i].m);});
on(gameCv,'pointermove',e=>{const s=CK.s;if(!s||e.pointerId!==s.ptr||s.paused||s.ph!=='play')return;
  /* fast fingers: use the in-between points as well */
  const L=e.getCoalescedEvents?e.getCoalescedEvents():null;
  if(L&&L.length>1){for(let i=0;i<L.length&&s.ph==='play';i++){s.px=L[i].clientX;s.py=L[i].clientY;if(s.cur.move)s.cur.move(s.px,s.py);}}
  else{s.px=e.clientX;s.py=e.clientY;if(s.cur.move)s.cur.move(s.px,s.py);}});
const endP=e=>{const s=CK.s;if(!s||e.pointerId!==s.ptr)return;s.ptr=null;if(s.paused||s.ph!=='play')return;
  const p=pXY(e);if(s.cur.up)s.cur.up(e.type==='pointercancel'?s.px:p.x,e.type==='pointercancel'?s.py:p.y,e.type==='pointercancel');};
on(gameCv,'pointerup',endP);on(gameCv,'pointercancel',endP);on(gameCv,'contextmenu',e=>e.preventDefault());
document.addEventListener('visibilitychange',()=>{if(document.hidden)CK.pause();});
window.addEventListener('pagehide',()=>CK.pause());
window.addEventListener('blur',()=>{if(CK.s&&!CK.s.sandbox)CK.pause();});
const pName=w=>w===me()?meName():COOKS[w]?COOKS[w].n:PEOPLE[w]?PEOPLE[w].n:w;
/* ---------- shared by many steps ---------- */
/* grade of a distance: 1 inside the window, falling to 0 at three windows */
const near01=(d,w)=>clamp(1-(d-w)/(w*2.2),0,1)*(d<=w?1:1);
/* a line across a round thing is wide or narrow: does u,v lie in the unit disc */
const inDisc=(u,v,r)=>u*u+v*v<=(r||1)*(r||1);
/* how fast the finger goes, stage px per second at size 1; fed by move(), settled once a frame */
class Pace{constructor(){this.v=0;this.acc=0;this.x=null;this.y=0;}
  set(x,y){this.x=x;this.y=y;}
  move(x,y){const m=this.x===null?0:dist(x,y,this.x,this.y);this.acc+=m;this.x=x;this.y=y;return m;}
  off(){this.x=null;}
  upd(dt){if(dt<=0)return this.v;this.v=lerp(this.v,this.acc/dt/LY.s,1-Math.pow(.0004,dt));this.acc=0;return this.v;}}
/* what a good cook's finger does, as a list of strokes: next() gives {p:[points],t:seconds,gap,until} */
function strokes(next){let s=null,t=0,gap=0,lx=0,ly=0;
  return dt=>{if(gap>0){gap-=dt;return{x:lx,y:ly,d:false};}
    if(s&&s.no!==LY.no){s=null;return{x:lx,y:ly,d:false};} /* the phone was turned: aim again */
    if(!s){s=next();t=0;if(!s)return{x:lx,y:ly,d:false};s.no=LY.no;lx=s.p[0].x;ly=s.p[0].y;return{x:lx,y:ly,d:true};}
    t+=dt;const P=s.p,n=P.length-1,k=s.t?clamp(t/s.t,0,1):1,u=k*n,i=Math.min(n-1,Math.floor(u));
    if(s.go){const g=s.go(t);if(g){lx=g.x;ly=g.y;}}
    else if(n<1){lx=P[0].x;ly=P[0].y;}else{lx=lerp(P[i].x,P[i+1].x,u-i);ly=lerp(P[i].y,P[i+1].y,u-i);}
    if(s.until?s.until(t):k>=1){gap=s.gap===undefined?.07:s.gap;s=null;return{x:lx,y:ly,d:gap<=0};}
    return{x:lx,y:ly,d:true};};}
/* a shaded ball, painted once per colour: lumps, meatballs, filling */
const BALLS={};
function ball(c,x,y,rx,ry,col,a){let v=BALLS[col];if(!v){v=BALLS[col]=document.createElement('canvas');v.width=v.height=128;const k=v.getContext('2d'),q=col.split(',');
    k.fillStyle=rg(k,46,40,4,66,[[0,q[0]],[.45,q[1]],[1,q[2]]]);k.beginPath();k.arc(64,64,62,0,TAU);k.fill();
    k.fillStyle=rg(k,42,36,1,24,[[0,'rgba(255,255,255,.75)'],[1,'rgba(255,255,255,0)']]);k.beginPath();k.arc(42,36,24,0,TAU);k.fill();}
  const g=c.globalAlpha;if(a!==undefined)c.globalAlpha=g*a;c.drawImage(v,x-rx,y-ry,rx*2,ry*2);c.globalAlpha=g;}
const BALL={avocado:'#eef5b0,#b7d063,#7f9a35',potato:'#fff8d8,#f4dd97,#c9a24c',strawberry:'#ffb3bd,#e8405a,#9c1730',cookie:'#fff0cf,#e9c68a,#b1803f',roll:'#fff6e0,#f3d9a4,#c79a55',meatball:'#eb9c8c,#c4604f,#7c2d22',patty:'#eb9c8c,#c4604f,#7c2d22',
  fill:'#ffe0b0,#d8a058,#8a5a28',veg:'#ffd9a0,#e08c3c,#9a5418',beef:'#d99a78,#94583a,#542a18',fruit:'#a86a7c,#5a2438,#2c0f1c',apple:'#fff2c4,#eccb78,#b98a38'};
/* fixed little random numbers for things that are drawn in heaps */
const HR=Array.from({length:400},(_,i)=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x);});
