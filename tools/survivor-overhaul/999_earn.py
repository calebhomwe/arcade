#!/usr/bin/env python3
"""999 - EARN-V1: you start alone with one weapon. Tools unlock as you level in a run, friends are rescued then join mid-run, menus and heroes
open up as you play. Level-ups get reroll, ban, keep, skip and a focus. Usage: python3 999_earn.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'EARN-V1' in s: raise SystemExit('999: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'999: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
# ---- nobody is handed out any more ----
rep("""    if(!this.inv.length){for(const it of ['pup','rex','drone']){const g=this.give(it,0);this.eq[TEAM_ITEMS[it].k]=[g.id];}this.save();}},""",
"""    /* the old free trio goes back; anything bought, merged or won stays */
    if(!localStorage.getItem('survivorEarn')){this.inv=this.inv.filter(g=>!(g.id<=3&&g.r===0&&['pup','rex','drone'].includes(g.it)));for(const k in this.eq)this.eq[k]=this.eq[k].filter(id=>this.byId(id));this.save();try{localStorage.setItem('survivorEarn','1');}catch(e){}}},""")
rep("""    if(!this.inv.length){for(const it of ['blade','vest','sprint'])this.give(it,0);for(const g of this.inv)this.eq[GEAR_ITEMS[g.it].slot]=g.id;this.save();}},""","    },")
rep("""  reset(){this.units=[];this.shots=[];this.arcs=[];this.t={};this.shieldUp=true;this.shieldT=0;let i=0;
    for(const k of ['pet','mate'])for(const id of this.eq[k]){const g=this.byId(id);if(!g)continue;
      this.units.push({it:g.it,k,r:g.r,m:this.mul(g.r),leg:g.r>=5,x:player.x+(i?30:-30),y:player.y+34,a:0,cd:0.6+i*0.4,cd2:3,t:0,slot:i++,dir:1,mv:0});}
    this.tech={};for(const id of this.eq.tech){const g=this.byId(id);if(g)this.tech[g.it]={r:g.r,m:this.mul(g.r),leg:g.r>=5};}},""",
"""  reset(){this.units=[];this.shots=[];this.arcs=[];this.t={};this.shieldUp=true;this.shieldT=0;this.tech={};EARN.reset();},""")
i=s.index("/*HIRE-V1*/")
s=s[:i]+r"""/*EARN-V1*/
const xpFor=l=>Math.floor(4+l*3.2+l*l*0.46);
const EARN={L:{ult:3,tur:5,mor:7},JOIN:[4,8,11,14,17,20],q:[],qi:0,cd:0,cage:null,done:false,said:0,pop:[],ban:{},bans:2,keep:null,focus:'any',
  life(){return {r:(RETAIN.d.runs||[]).length,k:achieves.lifeK||0,b:achieves.lifeB||0,l:Math.max(+(localStorage.getItem('survivorTopLv')||0),achieves.lifeB>1?12:0),w:achieves.lifeW||0,c:(sioc.stage||1)-1+(CAMP.save.best||0)};},
  /* menus and heroes: [needed, current value, what to do] */
  NEED:{gear:['r',1,'Finish 1 run'],shop:['r',1,'Finish 1 run'],team:['t',1,'Rescue a friend'],chapters:['r',2,'Finish 2 runs'],map:['c',1,'Clear a chapter'],daily:['r',3,'Finish 3 runs'],echo:['b',5,'Beat 5 bosses'],medals:['r',2,'Finish 2 runs'],
    soldier:['l',12,'Reach level 12 in a run'],scout:['k',1500,'Defeat 1,500 enemies'],medic:['b',4,'Beat 4 bosses'],engi:['c',1,'Clear a chapter']},
  open(id){const n=this.NEED[id];if(!n||LAB.on)return true;return this.val(n[0])>=n[1];},
  val(k){if(k==='t')return TEAM.inv.length;const L=this.life();return L[k]||0;},
  has(t){return LAB.on||echoMode||player.level>=this.L[t];},
  reset(){this.q=[];this.qi=0;this.cd=0;this.cage=null;this.done=false;this.said=player&&player.level||1;this.pop=[];this.ban={};this.bans=2;this.keep=null;this.focus='any';
    const E=TEAM.eq,m=[E.pet[0],E.mate[0],E.tech[0],E.mate[1],E.tech[1],E.tech[2]];this.q=m.filter(id=>id&&TEAM.byId(id));},
  next(){/* what the next level-up milestones bring */const L=player.level,o=[];if(L<this.L.ult)o.push([this.L.ult,'ULT']);if(L<this.L.tur)o.push([this.L.tur,'TOWERS']);if(L<this.L.mor)o.push([this.L.mor,'MORTAR']);
    for(let i=this.qi;i<this.q.length;i++){const g=TEAM.byId(this.q[i]);if(g)o.push([Math.max(L+1,this.JOIN[i]),TEAM_ITEMS[g.it].name.toUpperCase()]);}
    const rl=(Math.floor(L/5)+1)*5;o.push([rl,'RELIC']);return o.sort((a,b)=>a[0]-b[0]).slice(0,3);},
  update(dt){if(LAB.on||echoMode)return;const L=player.level;
    if(L<this.L.ult)player.ult=0;
    for(const [t,n] of [['ult','ULT UNLOCKED'],['tur','TOWERS UNLOCKED'],['mor','MORTAR UNLOCKED']])if(this.said<this.L[t]&&L>=this.L[t])this.pop.push([t,n]);
    this.said=Math.max(this.said,L);
    this.cd-=dt;if(this.cd>0)return;
    if(this.pop.length){const p=this.pop.shift();warn(p[1]);sfx('mission');this.cd=1.6;const b=document.getElementById({ult:'ultBtn',tur:'turBtn',mor:'morBtn'}[p[0]]);if(b){b.classList.remove('fresh');void b.offsetWidth;b.classList.add('fresh');}return;}
    if(this.qi<this.q.length&&L>=this.JOIN[this.qi]){const g=TEAM.byId(this.q[this.qi++]);this.cd=2;if(g&&!TEAM.units.some(u=>u.gid===g.id)){this.arrive(g);}return;}
    this.rescue(dt);},
  arrive(g){const I=TEAM_ITEMS[g.it];HIRE.join(g);const u=TEAM.units[TEAM.units.length-1];if(I.k!=='tech'&&u&&u.gid===g.id){const a=Math.random()*6.283;u.x=player.x+Math.cos(a)*430;u.y=player.y+Math.sin(a)*430;}
    warn(I.name.toUpperCase()+(I.k==='tech'?' ONLINE':' JOINS THE FIGHT'));sfx(I.k==='pet'?'bark':'dash');},
  /* first pet and first comrade are found in the field, not given */
  rescue(dt){const C=this.cage;
    if(!C){if(this.done||TEAM.units.length>7)return;const pet=!TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='pet'),mate=!TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='mate'),t=CAMP.on?CAMP.st+(CAMP.ch-1)*60:gameTime;
      const it=pet&&t>55?'pup':!pet&&mate&&t>100?'rex':null;if(!it||CLASH.on||enemies.some(e=>e.isBoss&&e.hp>0))return;
      let x=0,y=0;for(let k=0;k<30;k++){const a=Math.random()*6.283;x=player.x+Math.cos(a)*600;y=player.y+Math.sin(a)*600;if(x>120&&y>120&&x<WORLD.w-120&&y<WORLD.h-120)break;}
      x=Math.max(120,Math.min(WORLD.w-120,x));y=Math.max(120,Math.min(WORLD.h-120,y));this.cage={x,y,it,p:0,t:0};
      for(let k=0;k<9;k++){const e=makeEnemy('grunt');e.x=x+Math.cos(k*0.698)*88;e.y=y+Math.sin(k*0.698)*88;e.spawnT=0.2;enemies.push(e);}
      warn(it==='pup'?'A PUP IS TRAPPED: FOLLOW THE ARROW':'A SOLDIER IS TRAPPED: FOLLOW THE ARROW');sfx(it==='pup'?'bark':'buzz');return;}
    C.t+=dt;const near=Math.hypot(player.x-C.x,player.y-C.y)<92;C.p=Math.max(0,C.p+(near?dt/5:-dt/8));
    if(near&&C.p<1&&Math.floor(C.t*4)!==Math.floor((C.t-dt)*4))sfx('reel');
    if(C.p>=1){this.cage=null;this.done=true;const g=TEAM.give(C.it,0);if(HIRE.free(C.it))TEAM.eq[TEAM_ITEMS[C.it].k].push(g.id);TEAM.save();HIRE.join(g);const u=TEAM.units[TEAM.units.length-1];if(u){u.x=C.x;u.y=C.y;}if(CAMP.on)CAMP.guests.push(g.id);
      warn(TEAM_ITEMS[C.it].name.toUpperCase()+' IS YOUR FRIEND NOW!');sfx('fuse');sfx('win');if(C.it==='pup')setTimeout(()=>sfx('bark'),700);whiteFlash=Math.max(whiteFlash,.25);for(let i=0;i<26;i++)spawnConfetti();
      spawnParticles(C.x,C.y,'#fde68a',26,1.7,{sprite:'star',size:18});ANIME.hitRing(C.x,C.y,210,30+player.level*4,90);}},
  draw(ctx){const C=this.cage;if(!C)return;const q=performance.now()/1000;ctx.save();ctx.translate(C.x,C.y);
    const lg=ctx.createLinearGradient(0,-170,0,20);lg.addColorStop(0,'rgba(253,230,138,0)');lg.addColorStop(1,'rgba(253,230,138,.42)');ctx.fillStyle=lg;ctx.beginPath();ctx.moveTo(-26,-170);ctx.lineTo(26,-170);ctx.lineTo(40,14);ctx.lineTo(-40,14);ctx.fill();
    ctx.fillStyle='rgba(0,0,0,.3)';ctx.beginPath();ctx.ellipse(0,20,42,14,0,0,6.283);ctx.fill();
    ctx.strokeStyle='rgba(253,230,138,.55)';ctx.lineWidth=3;ctx.setLineDash([10,9]);ctx.lineDashOffset=-q*22;ctx.beginPath();ctx.ellipse(0,18,92,56,0,0,6.283);ctx.stroke();ctx.setLineDash([]);
    ctx.fillStyle='#5b3a1e';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.beginPath();ctx.roundRect(-36,10,72,13,4);ctx.fill();ctx.stroke();
    ctx.save();ctx.translate(Math.sin(q*9)*(C.p>0?1.5:.6),-8-Math.abs(Math.sin(q*5))*3);ctx.scale(1.25,1.25);TEAM.art(ctx,C.it,q,0,{face:1});ctx.restore();
    ctx.lineWidth=7;ctx.strokeStyle='#1a1330';const bars=()=>{ctx.beginPath();for(const x of [-30,-15,0,15,30]){ctx.moveTo(x,-34);ctx.lineTo(x,12);}ctx.stroke();};bars();ctx.lineWidth=3.4;ctx.strokeStyle='#cbd5e1';bars();
    ctx.fillStyle='#7c4a24';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.beginPath();ctx.roundRect(-37,-44,74,13,5);ctx.fill();ctx.stroke();
    if(C.p>0){ctx.lineWidth=8;ctx.strokeStyle='rgba(8,12,26,.6)';ctx.beginPath();ctx.arc(0,-68,14,0,6.283);ctx.stroke();ctx.strokeStyle='#4ade80';ctx.lineWidth=6;ctx.beginPath();ctx.arc(0,-68,14,-1.571,-1.571+6.283*C.p);ctx.stroke();}
    else{ctx.font="16px 'Luckiest Guy',cursive";ctx.textAlign='center';ctx.lineWidth=4;ctx.strokeStyle='#1a1330';ctx.strokeText('STAY CLOSE TO FREE',0,-58);ctx.fillStyle='#fde68a';ctx.fillText('STAY CLOSE TO FREE',0,-58);}
    ctx.restore();},
  hud(ctx){const C=this.cage;if(!C||state!=='play')return;const sx=C.x-cam.x,sy=C.y-cam.y;if(sx>20&&sx<W-20&&sy>70&&sy<H-60)return;const a=Math.atan2(sy-H/2,sx-W/2),c=Math.cos(a),n=Math.sin(a),t=Math.min((W/2-40)/Math.max(1e-4,Math.abs(c)),(H/2-(n<0?190:150))/Math.max(1e-4,Math.abs(n)));
    const x=W/2+c*t,y=H/2+n*t,p=1+Math.sin(performance.now()/170)*.1;ctx.save();ctx.translate(x,y);ctx.scale(p,p);ctx.fillStyle='#fde68a';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.save();ctx.rotate(a);ctx.beginPath();ctx.moveTo(32,0);ctx.lineTo(18,-10);ctx.lineTo(18,10);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();
    ctx.beginPath();ctx.arc(0,0,20,0,6.283);ctx.fillStyle='#22304f';ctx.fill();ctx.stroke();ctx.save();ctx.scale(.78,.78);TEAM.art(ctx,C.it,0,0,{face:1});ctx.restore();ctx.restore();},
  /* ---- level-up screen ---- */
  key(c){return (c.t==='p'?'p:':'w:')+c.id;},
  filter(pool){return pool.filter(c=>c.t==='heal'||c.t==='evo'||!this.ban[this.key(c)]).map(c=>{const own=c.t==='w'||(c.t==='p'&&passiveLv(c.id)>0),nw=c.t==='nw'||(c.t==='p'&&passiveLv(c.id)===0);
      if(this.focus==='up'&&own)c.weight*=5;if(this.focus==='new'&&nw)c.weight*=5;return c;});},
  bar(){const el=document.getElementById('lvTools');if(!el)return;const rl=relicRound;let h='';
    h+='<div class="ltRow"><button id="ltRe" '+(rerollsLeft>0?'':'disabled')+'>\ud83d\udd04 Reroll<b>'+rerollsLeft+'</b></button><button id="ltBan" class="'+(this.banning?'on':'')+'" '+(this.bans>0&&!rl?'':'disabled')+'>\ud83d\udeab Ban<b>'+this.bans+'</b></button><button id="ltSkip">\u23ed Skip<b>+'+this.skipG()+'g</b></button></div>';
    if(!rl)h+='<div class="ltRow ltF"><span>Show me more</span>'+[['any','Anything'],['up','Upgrades'],['new','New stuff']].map(f=>'<button data-f="'+f[0]+'" class="'+(this.focus===f[0]?'on':'')+'">'+f[1]+'</button>').join('')+'</div>';
    h+='<div class="ltNext">'+this.next().map(n=>'<span><b>LV '+n[0]+'</b>'+n[1]+'</span>').join('')+'</div>';el.innerHTML=h;
    document.getElementById('ltRe').onclick=()=>{if(rerollsLeft<=0)return;rerollsLeft--;sfx('tick');this.redraw();};
    document.getElementById('ltBan').onclick=()=>{if(this.bans<=0)return;this.banning=!this.banning;sfx('tick');document.getElementById('lvlup').classList.toggle('banning',this.banning);this.bar();};
    document.getElementById('ltSkip').onclick=()=>{gold+=this.skipG();saveMeta();sfx('cash');applyChoice({t:'skip'});};
    for(const b of el.querySelectorAll('[data-f]'))b.onclick=()=>{if(this.focus===b.dataset.f)return;this.focus=b.dataset.f;sfx('tick');this.bar();};},
  skipG(){return 10+player.level*3;},
  redraw(){currentChoices=relicRound?REL.choices():drawChoices();renderChoices();this.bar();},
  build(){const el=document.getElementById('lvBuild');if(!el)return;const cell=(k,l,m,g)=>'<i class="'+(g?'evo':'')+'">'+iconImg(k)+'<u>'+(g?'EVO':l+'/'+m)+'</u></i>';let h='';for(const w of player.weapons)h+=cell(WEAPONS[w.id].iconK,w.lvl,5,w.evo);for(let i=player.weapons.length;i<5;i++)h+='<i class="mt"></i>';h+='<em></em>';for(const id in player.passives)h+=cell(PASSIVES[id].iconK,player.passives[id],5);el.innerHTML=h;},
  tap(c){/* true = handled here */if(!this.banning)return false;if(c.t==='heal'||c.t==='evo'||c.t==='relic'){sfx('deny');return true;}this.ban[this.key(c)]=1;this.bans--;this.banning=false;document.getElementById('lvlup').classList.remove('banning');if(this.keep&&this.key(this.keep)===this.key(c))this.keep=null;sfx('stop');
    const i=currentChoices.indexOf(c),pool=this.filter(buildPool()).filter(p=>!currentChoices.some(x=>x.t===p.t&&x.id===p.id));if(pool.length)currentChoices[i]=pool[Math.floor(Math.random()*pool.length)];else currentChoices.splice(i,1);if(!currentChoices.length)currentChoices.push({t:'heal',id:'heal'});renderChoices();this.bar();return true;},
  pin(c){this.keep=this.keep&&this.keep.t===c.t&&this.keep.id===c.id?null:{t:c.t,id:c.id};sfx('tick');renderChoices();},
  isKept(c){return !!this.keep&&this.key(this.keep)===this.key(c);},
  /* ---- home screen ---- */
  home(){const ids={gear:'gearBtn',shop:'shopBtn',team:'teamBtn',chapters:'chaptersBtn',map:'mapBtn',daily:'dailyBtn',echo:'echoBtn',medals:'jhMedalBtn'};let shown=0,seen={};try{seen=JSON.parse(localStorage.getItem('survivorSeen')||'{}');}catch(e){}let ch=false;
    for(const k in ids){const b=document.getElementById(ids[k]);if(!b)continue;const o=this.open(k);b.classList.toggle('hidden',!o);const r=k==='medals'&&document.getElementById('jrRunBtn');if(r)r.classList.toggle('hidden',!o);if(o&&!seen[k]){seen[k]=1;ch=true;b.classList.add('isNew');b.addEventListener('click',()=>b.classList.remove('isNew'),{once:true});}}
    if(ch)try{localStorage.setItem('survivorSeen',JSON.stringify(seen));}catch(e){}
    let el=document.getElementById('nextUnlock');if(!el){el=document.createElement('div');el.id='nextUnlock';const a=document.querySelector('.actionSub');a.parentNode.insertBefore(el,a.nextSibling);}
    const N={gear:'\ud83d\udee1\ufe0f Gear',shop:'\ud83d\uded2 Armory',team:'\ud83d\udc3e Team',chapters:'\ud83d\uddfa Chapters',map:'\ud83c\udf0e Map choice',daily:'\u2600 Daily run',echo:"\u26a1 Ender's Echo",medals:'\ud83c\udfc5 Medals'};
    el.innerHTML=Object.keys(ids).filter(k=>!this.open(k)).slice(0,3).map(k=>{const n=this.NEED[k];return '<div class="nuL">\ud83d\udd12 <b>'+N[k]+'</b><span>'+n[2]+(n[1]>1?' ('+Math.min(this.val(n[0]),n[1])+'/'+n[1]+')':'')+'</span></div>';}).join('');}
};
/* wipe progress and play from the very start; sound settings stay */
function startOver(){const keep={};for(const k of ['survivorSettings','survivorMute','survivorLab'])keep[k]=localStorage.getItem(k);for(const k of Object.keys(localStorage))if(/^survivor/i.test(k)||/^(sioc|jh|jr|pd)/.test(k))localStorage.removeItem(k);for(const k in keep)if(keep[k]!==null)localStorage.setItem(k,keep[k]);localStorage.setItem('survivorEarn','1');try{sessionStorage.clear();}catch(e){}location.reload();}
"""+s[i:]
# a friend is a prize for winning, not for turning up
rep("if(win||(CAMP.on?CAMP.st>=60:gameTime>=120))for(let i=0;i<(win?2:1);i++)TEAM.last.push(TEAM.pull(win?0.05:0));","if(win)TEAM.last.push(TEAM.pull(0.05));")
# ---- hooks ----
rep("DIR.update(dt);WAVE.update(dt);","DIR.update(dt);WAVE.update(dt);EARN.update(dt);")
rep("STUDIO.draw(ctx);TEAM.draw(ctx);","STUDIO.draw(ctx);EARN.draw(ctx);TEAM.draw(ctx);")
rep("  story.hud(ctx);\n","  story.hud(ctx);EARN.hud(ctx);\n")
rep("player.xpNext=Math.floor(4+player.level*3+player.level*player.level*0.42);","player.xpNext=xpFor(player.level);",3)
rep("function placeTurret(){\n  if(state!=='play')return;","function placeTurret(){\n  if(state!=='play')return;\n  if(!EARN.has('tur')){addFloater(player.x,player.y-30,'TOWERS AT LEVEL '+EARN.L.tur,'#93c5fd',1,14);sfx('deny');return;}")
rep("function mortarStrike(){\n  if(state!=='play')return;","function mortarStrike(){\n  if(state!=='play')return;\n  if(!EARN.has('mor')){addFloater(player.x,player.y-30,'MORTAR AT LEVEL '+EARN.L.mor,'#93c5fd',1,14);sfx('deny');return;}")
rep("    pendingLevelUps++;\n    spawnParticles","    pendingLevelUps++;if(!LAB.on&&player.level>+(localStorage.getItem('survivorTopLv')||0))try{localStorage.setItem('survivorTopLv',player.level);}catch(e){}\n    spawnParticles")
# ---- level-up screen ----
rep("""  <div class="lclist" id="lvlChoices"></div>
  <button class="reroll" id="rerollBtn">🔄 Reroll (1 left)</button>""","""  <div id="lvBuild"></div>
  <div class="lclist" id="lvlChoices"></div>
  <div id="lvTools"></div>
  <button class="reroll hidden" id="rerollBtn"></button>""")
rep("  const pool=buildPool();\n  const picks=[];","  const pool=EARN.filter(buildPool());\n  const picks=[];\n  if(EARN.keep){const i=pool.findIndex(c=>EARN.isKept(c));if(i>=0)picks.push(pool.splice(i,1)[0]);else EARN.keep=null;}")
rep("rerollsLeft=1+(metaLv.reroll||0)","rerollsLeft=2+(metaLv.reroll||0)")
rep("  currentChoices=relicRound?REL.choices():drawChoices();\n  renderChoices();\n  showEl('lvlup');","  EARN.banning=false;document.getElementById('lvlup').classList.remove('banning');\n  currentChoices=relicRound?REL.choices():drawChoices();\n  renderChoices();EARN.build();EARN.bar();\n  showEl('lvlup');")
rep("    btn.onclick=()=>{applyChoice(c);};\n    list.appendChild(btn);","""    btn.onclick=()=>{if(!EARN.tap(c))applyChoice(c);};
    if(c.t==='w'||c.t==='nw'||c.t==='p'){const k=document.createElement('span'),on=EARN.isKept(c);k.className='lcPin'+(on?' on':'');k.setAttribute('role','button');k.setAttribute('aria-label',on?'Stop keeping this card':'Keep this card for next level');k.innerHTML='\\ud83d\\udccc<small>'+(on?'KEPT':'KEEP')+'</small>';k.onclick=e=>{e.stopPropagation();EARN.pin(c);};btn.appendChild(k);}
    list.appendChild(btn);""")
rep("function applyChoice(c){\n","function applyChoice(c){\n  if(EARN.isKept(c))EARN.keep=null;\n")
# ---- quieter screen: only what you can use ----
rep("  /* dash cooldown pill */\n  if(state==='play'){","  /* dash cooldown pill */\n  if(state==='play'&&!TOUCH_UI){")
rep("  /* UI-PATCH-RB */\n  drawPill(10,106,92,18,ur2>=1?","  if(EARN.has('ult')&&!TOUCH_UI){\n  /* UI-PATCH-RB */\n  drawPill(10,106,92,18,ur2>=1?")
rep("(TOUCH_UI?'ULT ':'ULT [R] ')+(Math.floor(ur2*100))+'%',56,118);\n","(TOUCH_UI?'ULT ':'ULT [R] ')+(Math.floor(ur2*100))+'%',56,118);\n  }\n")
rep("document.body.classList.toggle('inplay',state==='play');","{const B=document.body.classList;B.toggle('inplay',state==='play');B.toggle('noUlt',!EARN.has('ult'));B.toggle('noTur',!EARN.has('tur'));B.toggle('noMor',!EARN.has('mor'));}")
rep("  if(ubtn)ubtn.classList.toggle('full',ur2>=1);","  if(ubtn){ubtn.classList.toggle('full',ur2>=1);const u=Math.round(ur2*50)*2;if(ubtn._u!==u){ubtn._u=u;ubtn.style.setProperty('--u',u+'%');}}")
rep("  drawPill(10,78,92,22,'rgba(250,204,21,0.4)');\n  ctx.fillStyle='#ffd23f';\n  ctx.font='13px '+F1;\n  ctx.drawImage(COIN_CV,16,78,20,20);\n  ctx.fillText(gold,62,89.5);","  {const gy=TOUCH_UI?56:78;drawPill(10,gy,92,22,'rgba(250,204,21,0.4)');\n  ctx.fillStyle='#ffd23f';\n  ctx.font='13px '+F1;\n  ctx.drawImage(COIN_CV,16,gy,20,20);\n  ctx.fillText(gold,62,gy+11.5);}")
rep("  const popWidth=Math.min(118,W-progressX-68);\n  drawPill(","  const popWidth=Math.min(118,W-progressX-68),popOn=!TOUCH_UI||(typeof dailyActive!=='undefined'&&dailyActive);\n  if(popOn)drawPill(")
rep("  else ctx.fillText('POPS '+pops,W-16,64,popWidth-10);","  else if(popOn)ctx.fillText('POPS '+pops,W-16,64,popWidth-10);")
rep("  if(state!=='play'&&state!=='levelup'&&state!=='chest')return;\n\n  missionsEnsure();","  if(state!=='play'&&state!=='levelup'&&state!=='chest')return;\n\n  missionsEnsure();\n\n  if(TOUCH_UI&&!(performance.now()<(missions.show||0)))return; /* only when one has just moved on */")
rep("  missions.bar+=m.pts;\n","  missions.bar+=m.pts;missions.show=performance.now()+4500;\n")
rep("  const F1='\"Luckiest Guy\",cursive';\n  const F2='\"Baloo 2\",system-ui,sans-serif';\n  /* XP bar top */","  if(state==='ready'){if(TOUCH_UI)document.body.classList.remove('inplay');return;} /* no game display behind the menu */\n  const F1='\"Luckiest Guy\",cursive';\n  const F2='\"Baloo 2\",system-ui,sans-serif';\n  /* XP bar top */")
# ---- heroes are unlocked, home shows what is open ----
rep("    c.className='hcard'+(id===selectedHero?' sel':'');","    const ok=EARN.open(id),nd=EARN.NEED[id];c.className='hcard'+(id===selectedHero?' sel':'')+(ok?'':' locked');")
rep("ULT: ${h.ult.name}</b></div>`;\n    c.onclick=()=>{","ULT: ${h.ult.name}</b></div>`;\n    if(!ok){c.querySelector('.hd').innerHTML='\\ud83d\\udd12 '+nd[2]+'<br><b style=\"color:#ffd23f\">'+Math.min(EARN.val(nd[0]),nd[1]).toLocaleString()+' / '+nd[1].toLocaleString()+'</b>';c.onclick=()=>sfx('deny');row.appendChild(c);continue;}\n    c.onclick=()=>{")
rep("function renderHeroes(){\n  missionLabel();","function renderHeroes(){\n  if(!EARN.open(selectedHero))selectedHero='survivor';\n  missionLabel();EARN.home();")
rep("  {const row=document.createElement('div');row.className='shopRow';row.innerHTML='<div><div class=\"sn\">Your Play Log","""  if(!LAB.on){const row=document.createElement('div');row.className='shopRow';row.innerHTML='<div><div class="sn">Start over</div><div style="font-size:12.5px;line-height:1.4;color:#a8b6ce;font-weight:700">Erases gold, gear, team and unlocks. Play from the very beginning.</div></div><button class="btn" style="margin-left:auto;font-size:15px;padding:11px 16px 8px">ERASE</button>';const b=row.querySelector('button');let sure=0;b.onclick=()=>{if(!sure){sure=1;b.textContent='SURE?';b.style.background='linear-gradient(170deg,#f87171,#b91c1c)';sfx('deny');setTimeout(()=>{sure=0;b.textContent='ERASE';b.style.background='';},3500);return;}startOver();};list.appendChild(row);}
  {const row=document.createElement('div');row.className='shopRow';row.innerHTML='<div><div class=\"sn\">Your Play Log""")
rep("    else G.push({p:Math.min(1.1,gold/TEAM.COST)","    else if(EARN.open('team'))G.push({p:Math.min(1.1,gold/TEAM.COST)")
rep("    if(this.freeReady())G.push({p:1.3,","    if(!TEAM.inv.length)G.push({p:1.4,bar:Math.min(1,gameTime/60),t:'Last one minute and find a trapped pup to rescue'});\n    if(this.freeReady()&&EARN.open('team'))G.push({p:1.3,")
rep("""document.getElementById('setBtn').onclick=()=>{renderSettings();""","""for(const t of [200,1200])setTimeout(()=>EARN.home(),t); /* some menu buttons are added late */\ndocument.getElementById('setBtn').onclick=()=>{renderSettings();""")
rep("  #upBtn,#jackBtn{display:none}","""  @media(pointer:coarse){body:not(.inplay) .dashBtn,body:not(.inplay) .ultBtn{display:none!important}}
  body.noUlt .ultBtn,body.noTur #turBtn,body.noTur #turCycle,body.noMor #morBtn{display:none!important}
  .ultBtn::before{content:'';position:absolute;inset:-7px;border-radius:50%;background:conic-gradient(#ffd23f var(--u,0%),rgba(8,12,26,.55) 0);-webkit-mask:radial-gradient(closest-side,transparent 84%,#000 86%);mask:radial-gradient(closest-side,transparent 84%,#000 86%)}
  .fresh{animation:freshPop .5s cubic-bezier(.3,1.8,.5,1) 3}@keyframes freshPop{0%{transform:scale(.4)}60%{transform:scale(1.25)}}
  #lvBuild{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;width:min(440px,94vw)}#lvBuild i{position:relative;width:34px;height:34px;border-radius:9px;background:#22304f;border:2px solid #3d5387;display:grid;place-items:center;font-style:normal;box-sizing:border-box}#lvBuild i.mt{opacity:.35;border-style:dashed;background:none}#lvBuild i.evo{border-color:#ffd23f}#lvBuild img,#lvBuild svg,#lvBuild canvas{width:22px!important;height:22px!important}#lvBuild u{position:absolute;bottom:-7px;left:50%;transform:translateX(-50%);font:800 9px 'Baloo 2',sans-serif;text-decoration:none;background:#0d1428;color:#ffd23f;border-radius:5px;padding:0 4px;white-space:nowrap}#lvBuild em{width:4px}
  .lc{position:relative;padding-right:62px}.lcPin{position:absolute;right:8px;top:50%;transform:translateY(-50%);width:46px;height:46px;border-radius:12px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:17px;line-height:1;background:rgba(8,12,26,.45);opacity:.65}.lcPin small{font:800 9px 'Baloo 2',sans-serif;margin-top:3px;color:#c4d0e6}.lcPin.on{opacity:1;background:#ffd23f}.lcPin.on small{color:#4a2d02}
  .banning .lc{border-color:#f87171!important;animation:shk .25s infinite alternate}.banning .lcPin{visibility:hidden}@keyframes shk{from{transform:rotate(-.35deg)}to{transform:rotate(.35deg)}}
  #lvTools{width:min(440px,94vw);display:flex;flex-direction:column;gap:9px}.ltRow{display:flex;gap:7px;align-items:center}.ltRow button{flex:1;border:2px solid #3d5387;border-radius:12px;background:#1a2542;color:#eef2f7;font:800 14px 'Baloo 2',sans-serif;padding:11px 6px 9px;min-height:46px;touch-action:manipulation}.ltRow button b{color:#ffd23f;margin-left:6px}.ltRow button:disabled{opacity:.38}.ltRow .on{border-color:#ffd23f;color:#ffd23f}.banning #ltBan{background:#7f1d1d;border-color:#f87171;color:#fff}
  .ltF span{font-size:12.5px;font-weight:800;color:#a8b6ce;flex:0 0 auto}.ltF button{min-height:38px;padding:7px 4px 5px;font-size:12.5px}
  .ltNext{display:flex;gap:6px;justify-content:center;flex-wrap:wrap}.ltNext span{font-size:11.5px;font-weight:800;color:#c4d0e6;background:rgba(8,12,26,.6);border-radius:8px;padding:4px 9px}.ltNext b{color:#4ade80;margin-right:5px}
  .hcard.locked img{filter:brightness(0) opacity(.55)}.hcard.locked .hn{color:#8fa2c0}
  .isNew{position:relative}.isNew::after{content:'NEW';position:absolute;top:-9px;right:-6px;background:#ef4444;color:#fff;border-radius:9px;font:800 11px 'Baloo 2',sans-serif;padding:2px 8px}
  #nextUnlock{display:flex;flex-direction:column;gap:6px;width:min(340px,88vw);margin:6px auto 0}.nuL{display:flex;align-items:center;gap:7px;font-size:13.5px;color:#c4d0e6;background:rgba(8,12,26,.6);border-radius:11px;padding:9px 12px}.nuL span{margin-left:auto;color:#a8b6ce;font-size:12.5px;font-weight:700}
  @media(orientation:landscape) and (max-height:520px){.lvlup{gap:7px;padding:8px}.lvlup h2{font-size:24px}.lvlup .hint{display:none}#lvlChoices{flex-direction:row;width:min(790px,94vw)}#lvlChoices .lc{flex:1;padding:9px 8px 44px;flex-direction:column;align-items:flex-start;gap:6px}.lcPin{top:auto;bottom:5px;right:6px;transform:none;flex-direction:row;gap:5px;width:auto;padding:0 10px;height:32px}.lcPin small{margin:0}#lvTools{flex-direction:row;flex-wrap:wrap;width:min(790px,94vw);gap:6px}#lvTools .ltRow{flex:1 1 300px}.ltRow button{min-height:38px;padding:7px 4px 5px;font-size:12.5px}.ltNext{flex:1 1 100%}}
  #upBtn,#jackBtn{display:none}""")
open(path,'w',encoding='utf-8').write(s); print('999: applied')
