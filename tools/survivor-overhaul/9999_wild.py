#!/usr/bin/env python3
"""9999 - WILD-V1 / HAZ-V1 / KING-V1 / ZOO-V1 / SUIT-V1: 3D creatures per map that each fight their own way, a boss per map with its own
moves, a mech suit, two new stage goals and a creature collection. Needs assets/looks/foes_*.webp + json. Usage: python3 9999_wild.py index.html"""
import sys,os,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); here=os.path.dirname(os.path.abspath(__file__))
if 'WILD-V1' in s: raise SystemExit('9999: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'9999: anchor {k}x (want {c}): {o[:100]!r}')
    s=s.replace(o,n)
js=open(here+'/parts/wild.js',encoding='utf-8').read()
rep("let score=0;\nlet paused=false;",js+"let score=0;\nlet paused=false;")
# --- making and killing
rep("return _me0?FOE.give(DIFF.foe(_me0)):_me0;","return _me0?WILD.give(FOE.give(DIFF.foe(_me0))):_me0;")
rep("  e.hp=0;FOE.dead(e);\n","  e.hp=0;FOE.dead(e);WILD.dead(e);\n")
rep("corpses.push({ty:critterType(e),","corpses.push({sp:e.sp,r:e.r,ty:critterType(e),")
rep("  if(e.hp<=0)return;\n  let crit=","  if(e.hp<=0)return;\n  if(e.gone)return;/*underground or in the sky*/\n  if(e.shell>0&&dmg<1e8){e.shell=0;e.flash=.08;dmg*=.1;spawnParticles(e.x,e.y-6,'#8ff5ff',6,1,{sprite:'spark',size:14});addFloater(e.x,e.y-e.r-6,'CLINK','#8ff5ff',.5,12);sfx('hit');}\n  if(e.dazed>0)dmg*=2;\n  if(e.thief&&Math.random()<.2)pickups.push({kind:'coin',x:e.x+(Math.random()-.5)*30,y:e.y+(Math.random()-.5)*20,r:8,v:3});\n  let crit=")
rep("    if(!onScreen(c2,80))continue;\n","    if(!onScreen(c2,80)||WILD.corpse(c2))continue;\n")
rep("  warnT=0;INTRO.go(bossSpawnN%2===1?'devourer':'brute');","  warnT=0;{const b=enemies[enemies.length-1];INTRO.go(b.kind,b.sp);}")
rep("go(k){const N=this.N[k];if(!N||echoMode)return;","go(k,sp){const N=sp&&WILD.S[sp]?[WILD.S[sp].n,WILD.S[sp].d]:this.N[k];if(!N||echoMode)return;")
rep("ctx.fillText(boss.kind==='goliath'?'GOLIATH':'BOSS',W/2,by+5);","ctx.fillText(boss.kind==='goliath'?'GOLIATH':WILD.S[boss.sp]?WILD.S[boss.sp].n:'BOSS',W/2,by+5);")
# --- thinking
rep("    if(e.isElite&&!e.blimp){\n","    if(e.isElite&&!e.blimp&&WILD.elite(e,dt))continue;\n    if(e.isElite&&!e.blimp){\n")
rep("    const dx=player.x-e.x,dy=player.y-e.y,d=Math.hypot(dx,dy)||1;\n    /*ENEMY-OVERHAUL","    const G=e.goal&&e.goal.hp>0?e.goal:player,dx=G.x-e.x,dy=G.y-e.y,d=Math.hypot(dx,dy)||1;\n    /*ENEMY-OVERHAUL")
rep("    if(e.type==='spitter'){\n      if(e.chg>0){","    if(e.goal&&e.goal.hp>0){WILD.go(e,Math.atan2(dy,dx),e.spdM,dt);e.face=Math.atan2(dy,dx);if(d<e.r+30){e.gc=(e.gc||0)-dt;if(e.gc<=0){e.gc=.8;RUN.dent(e);}}continue;}\n    if(WILD.move(e,dt,dx,dy,d)){}\n    else if(e.type==='spitter'){\n      if(e.chg>0){")
rep("    if(d<e.r+player.r&&player.iframes<=0){\n      if(e.type!=='spitter'){","    if(d<e.r+player.r&&player.iframes<=0&&!(e.z>26)&&!(e.dazed>0)&&e.sp!=='squirrel'&&!e.thief){\n      if(e.type!=='spitter'){")
rep("  /* enemy projectiles */\n  for(const p of eprojs){\n    p.x+=p.vx*dt","  HAZ.update(dt);SUIT.update(dt);ZOO.update(dt);\n  /* enemy projectiles */\n  for(const p of eprojs){\n    p.x+=p.vx*dt")
rep("      hurtPlayer(p.dmg);player.iframes=0.5;p.life=0;\n","      hurtPlayer(p.dmg*(RUN.on&&RUN.n<3?.72:.9));player.iframes=0.5;p.life=0;if(p.k==='ink')FOE.slowT=1.4;\n")
rep("sweep(eprojs,p=>p.life>0&&p.x>cam.x-60","sweep(eprojs,p=>p.life>0&&p.far||p.life>0&&p.x>cam.x-60")
rep("  BOSSF.tick(b,dt);\n","  BOSSF.tick(b,dt);\n  if(!echoMode&&b.kind!=='goliath'&&KING.step(b,dt))return;\n")
rep("  if(TEAM.block())return;\n","  if(TEAM.block())return;\n  if(SUIT.block())return;\n")
# --- drawing
rep("  if(!e._shDone)drawShadow(px,py+e.r*0.8,e.r*1.05*(e.isBoss?1.25:1),0.32);\n","  if(e.sink>=1)return;\n  if(!e._shDone)drawShadow(px,py+e.r*0.8,e.r*1.05*(e.isBoss?1.25:1)*(e.z>60?.7:1),0.32);\n")
rep("  if(e.nest)return RUN.nestArt(e);\n","  if(e.nest){if(!WILD.A.nest)return RUN.nestArt(e);e.still=0;const q=1+Math.sin(performance.now()/320+e.seed)*.03;WILD.spr(ctx,'nest',px,py+e.r*.8,e.r*1.75,0,Math.floor(e.anim)&2,e.flash>0,{sx:q,sy:2-q});const w=54,h=Math.max(0,e.hp/e.maxHp);ctx.fillStyle='rgba(10,8,22,.78)';critRR(px-w/2-2,py-e.r-24,w+4,9,4.5);ctx.fill();ctx.fillStyle='#f59e0b';critRR(px-w/2,py-e.r-22,Math.max(5,w*h),5,2.5);ctx.fill();return;}\n")
rep("  if(e.kind==='goliath')return giantArt(ctx,e);\n","  if(e.kind==='goliath'){if(!WILD.A.giant)return giantArt(ctx,e);e.sp='giant';e.dazed=e.stun>0?1:0;if(e.bState==='spear'){ctx.save();ctx.translate(px,py);ctx.rotate(e.aim);ctx.fillStyle='rgba(255,72,60,.22)';ctx.fillRect(0,-30,420,60);ctx.strokeStyle='rgba(255,120,100,.9)';ctx.lineWidth=2;ctx.strokeRect(0,-30,420,60);ctx.restore();}e.still=e.stun>0||e.bState==='spear';WILD.paint(e,e.bState==='spear'?e.aim:Math.atan2(player.y-py,player.x-px),1,1,1,1);return;}\n")
rep("  critPal(ty,e.flash);\n  ctx.globalAlpha=0.35+0.65*sp0;\n  paintCritter(ctx,ty,px,py,ang+Math.sin(e.anim*1.4)*st2*0.1,e.anim+(e.seed||0),e.r*spn,e.flash);\n","  ctx.globalAlpha=0.35+0.65*sp0;\n  if(e.sink>0)sy*=1-e.sink*.9;\n  if(!WILD.paint(e,ang,spn,sp0,sx,sy)){critPal(ty,e.flash);paintCritter(ctx,ty,px,py,ang+Math.sin(e.anim*1.4)*st2*0.1,e.anim+(e.seed||0),e.r*spn,e.flash);}\n  if(e.isBoss)KING.draw(e,ang);\n")
rep("    ctx.beginPath();ctx.arc(px,py,e.r+4,0,Math.PI*2);ctx.fill();\n    ctx.strokeStyle='rgba(200,235,255,0.7)';ctx.lineWidth=1.6;\n    ctx.beginPath();ctx.arc(px,py,e.r+5,0,Math.PI*2);ctx.stroke();","    ctx.beginPath();ctx.ellipse(px,py+e.r*.7,e.r+6,(e.r+6)*.5,0,0,Math.PI*2);ctx.fill();\n    ctx.strokeStyle='rgba(200,235,255,0.85)';ctx.lineWidth=1.8;ctx.stroke();")
rep("    ctx.beginPath();ctx.arc(px,py,e.r+8+Math.sin(e.anim)*2,0,Math.PI*2);ctx.stroke();","    ctx.beginPath();ctx.ellipse(px,py+e.r*.72,e.r*1.25+8+Math.sin(e.anim)*2,(e.r*1.25+8+Math.sin(e.anim)*2)*.5,0,0,Math.PI*2);ctx.stroke();")
rep("  if(e.isBoss||e.isElite||e.type==='tank'){\n    const bw=e.r*2.1,bx=px-bw/2,byy=py-e.r-14,","  if((e.isBoss||e.isElite||e.type==='tank')&&!e.gone){\n    const bw=e.r*2.1,bx=px-bw/2,byy=py-(WILD.A[e.sp]?WILD.top(e):e.r)-14,")
rep("  story.draw(ctx);ARMY.ground(ctx);field.draw(ctx);\n","  story.draw(ctx);WILD.nf=0;HAZ.ground();ARMY.ground(ctx);SUIT.drawBox();field.draw(ctx);WILD.wires(ctx);\n")
rep("  ARMY.air(ctx);\n","  ARMY.air(ctx);HAZ.air();\n")
rep("""    ctx.fillStyle='#d9e021';
    ctx.beginPath();ctx.arc(p.x,p.y,6,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='rgba(220,40,40,0.55)';
    ctx.beginPath();ctx.arc(p.x,p.y,2.6,0,Math.PI*2);ctx.fill();
    ctx.fillStyle='rgba(217,224,33,0.3)';
    ctx.beginPath();ctx.arc(p.x,p.y,10,0,Math.PI*2);ctx.fill();
""","    HAZ.shotArt(p);\n")
rep("      drawPlayer();ctx.restore();\n","      if(!SUIT.draw())drawPlayer();ctx.restore();\n")
# --- pets
rep("  art(g,it,t,mv,o){o=o||{};const O='#1a1330',","  art(g,it,t,mv,o){o=o||{};if(WILD.pet(g,it,t,mv,o))return;const O='#1a1330',")
rep("if(u.it!=='turtle')ctx.scale(u.dir,1);\n      this.art(ctx,u.it,now,Math.min(1,u.mv||0),{spin:u.it==='turtle',kick:u.kick});","const p3=WILD.A[u.it];if(u.it!=='turtle'&&!p3)ctx.scale(u.dir,1);{const dx=u.x-(u._x===undefined?u.x:u._x),dy=u.y-(u._y===undefined?u.y:u._y);u._x=u.x;u._y=u.y;if(dx*dx+dy*dy>.12){const w=((Math.atan2(dy,dx)-(u._a||0)+9.4248)%6.2832)-3.1416;u._a=(u._a||0)+w*.22;}}\n      this.art(ctx,u.it,now,Math.min(1,u.mv||0),{spin:u.it==='turtle',kick:u.kick,yaw3:u.it==='turtle'?now*9:u.fire>0?u.fa:u._a||1.2});")
rep("return '<img src=\"'+this.ic[it]+'\" alt=\"\" style","return '<img data-pi=\"'+it+'\" src=\"'+this.ic[it]+'\" alt=\"\" style")
# --- new run, new map
rep("turrets=[];ARMY.reset();pops=0;","turrets=[];ARMY.reset();HAZ.reset();SUIT.reset();ZOO.hide();WILD.warm();pops=0;")
rep("decals=[];corpses=[];turrets=[];ARMY.reset();\n","decals=[];corpses=[];turrets=[];ARMY.reset();HAZ.reset();WILD.warm();\n")
rep("end(){for(const e of enemies)if(e.hp>0)dealDamage(e,1e9);eprojs.length=0;","end(){for(const e of enemies)if(e.hp>0){e.gone=0;e.shell=0;dealDamage(e,1e9);}eprojs.length=0;HAZ.reset();")
rep("HOME.build();PROPS.load();ARMY.load();","HOME.build();PROPS.load();ARMY.load();ZOO.load();setTimeout(()=>{WILD.warm();WILD.file('pets');},700);")
# --- stage goals
rep("rush:'HOLD OUT',cage:'FREE THE PRISONER'}","rush:'HOLD OUT',cage:'FREE THE PRISONER',defend:'DEFEND THE POWER CORE',thief:'CATCH THE THIEF'}")
rep("cage:'Stay next to the cage to open it.'}","cage:'Stay next to the cage to open it.',defend:'They want the core, not you. 200 gold to build with.',thief:'It drops gold as you hit it. Cut it off before it gets away.'}")
rep("cage:'\\ud83d\\udd13'}","cage:'\\ud83d\\udd13',defend:'\\ud83d\\udd0b',thief:'\\ud83d\\udcb0'}")
rep("['hold','nests','hunt','gather','cart','rush'].filter(k=>!this.used.includes(k));if(this.n===1)L=L.filter(k=>k!=='rush'&&k!=='hunt');if(!L.length){this.used=[];L=['hold','nests','hunt','gather','cart','rush'];}","['hold','nests','hunt','gather','cart','rush','defend','thief'].filter(k=>!this.used.includes(k));if(this.n===1)L=L.filter(k=>k!=='rush'&&k!=='hunt'&&k!=='defend');if(!L.length){this.used=[];L=['hold','nests','hunt','gather','cart','rush','defend','thief'];}")
rep("    this.ob=o;warn(this.NAME[k]);sfx('mission');},","""    else if(k==='defend'){const q=this.spot(150),h=(90+difficulty*26)*(DIFF.i===0?1.4:1);Object.assign(o,{x:q.x,y:q.y,hp:h,maxHp:h});gold+=200;addFloater(player.x,player.y-46,'+200 GOLD: BUILD!','#ffd23f',1.6,19);}
    else if(k==='thief'){const e=makeEnemy('fast'),q=this.spot(300),h=Math.max(60+difficulty*30,this.dps*4.5)*DIFF.d.hp;Object.assign(e,{x:q.x,y:q.y,sp:'thief',thief:1,tr:null,hp:h,maxHp:h,cap:h/4,bank:h/3,r:17,speed:165,dmg:0,xp:12,spawnT:.4});enemies.push(e);o.e=e;}
    this.ob=o;warn(this.NAME[k]);sfx('mission');},
  /* an attacker reached the core */
  dent(e){const o=this.ob;if(!o||o.k!=='defend')return;o.hp-=e.dmg*.8;o.fl=.12;e.flash=.08;if(!o.sn||o.t-o.sn>.35){o.sn=o.t;sfx('hit');}spawnParticles(o.x,o.y-20,'#7dd3fc',3,.8,{sprite:'spark',size:12});if(o.hp<=0){for(const q of enemies)q.goal=null;HAZ.boom(o.x,o.y,150,0);warn('THE CORE IS GONE');sfx('lose');this.ob=null;}},""")
rep("target(){const o=this.ob;if(!o)return null;return o.k==='nests'?","target(){const o=this.ob;if(!o)return null;return o.k==='thief'?(o.e.hp>0?o.e:null):o.k==='nests'?")
rep("    else if(o.k==='cage'){o.p=EARN.cage?EARN.cage.p:1;if(!EARN.cage)this.win();}},","""    else if(o.k==='cage'){o.p=EARN.cage?EARN.cage.p:1;if(!EARN.cage)this.win();}
    else if(o.k==='defend'){o.fl=Math.max(0,(o.fl||0)-dt);o.p=Math.min(1,o.t/30);this.spT-=dt;if(this.spT<=0){this.spT=1.15;const n=enemies.length;call(1+Math.floor(difficulty/6),Math.random()<.2?'tank':Math.random()<.5?'fast':'grunt');for(let i=n;i<enemies.length;i++){enemies[i].goal=o;enemies[i].tr=null;}}if(o.p>=1){for(const q of enemies)q.goal=null;this.win(o.x,o.y);}}
    else if(o.k==='thief'){o.p=1-Math.max(0,o.e.hp)/o.e.maxHp;if(o.e.hp<=0){const g=Math.round(80+difficulty*14);gold+=g;addFloater(o.e.x,o.e.y-30,'+'+g+' GOLD','#ffd23f',1.4,22);for(let i=0;i<10;i++)pickups.push({kind:'coin',x:o.e.x+Math.cos(i)*40,y:o.e.y+Math.sin(i)*30,r:8,v:6});this.win(o.e.x,o.e.y);}else if(o.t>32){o.e.hp=0;o.e.dead=1;spawnParticles(o.e.x,o.e.y,'#e2e8f0',14,1.2,{sprite:'smoke',size:34});warn('THE THIEF GOT AWAY');sfx('lose');this.ob=null;}}},""")
rep("  draw(ctx){const o=this.ob;if(!o)return;const q=performance.now()/1000;ctx.save();ctx.lineJoin='round';\n","""  draw(ctx){const o=this.ob;if(!o)return;const q=performance.now()/1000;ctx.save();ctx.lineJoin='round';
    if(o.k==='defend'){HAZ.ell(o.x,o.y+8,64,'rgba(56,189,248,.10)','rgba(125,211,252,.7)',3);const b=1+Math.sin(q*3)*.02;if(!WILD.spr(ctx,'core',o.x,o.y+14,36,0,Math.floor(q*5)&3,o.fl>0,{sx:b,sy:2-b})){ctx.fillStyle='#38bdf8';ctx.fillRect(o.x-14,o.y-40,28,50);}const w=84,h=Math.max(0,o.hp/o.maxHp);ctx.fillStyle='rgba(8,12,26,.85)';ctx.beginPath();ctx.roundRect(o.x-w/2-3,o.y-96,w+6,13,6);ctx.fill();ctx.fillStyle=h>.5?'#38bdf8':h>.25?'#fbbf24':'#ef4444';ctx.beginPath();ctx.roundRect(o.x-w/2,o.y-93,Math.max(6,w*h),7,3.5);ctx.fill();ctx.restore();return;}
""")
rep("this.ph='wave';this.t=0;WAVE.next();","this.ph='wave';this.t=0;WAVE.next();if(this.n===2||this.n>2&&this.n===this.total-1){const q=this.spot(150);SUIT.drop(q.x,q.y);}")
rep("    else if(this.ph==='wave'){","    else if(this.ph==='wave'){if(this.n>=2&&this.stp!==this.n&&this.t>5){this.stp=this.n;HAZ.stampede();}")
rep("  for(const t of turrets){if(t.ty==='heli'){if(t.fx!==undefined","  for(const h of HAZ.H)actors.push({hd:h,y:h.y});\n  for(const t of turrets){if(t.ty==='heli'){if(t.fx!==undefined")
rep("    else if(a.p)PROPS.draw(a);\n","    else if(a.p)PROPS.draw(a);\n    else if(a.hd)HAZ.beast(a.hd);\n")
# --- test lab
rep("if(th){_thOverride=th;}","if(th){_thOverride=th;WILD.warm();}")
rep("['hold','nests','hunt','gather','cart','rush'])A('Objectives'","['hold','nests','hunt','gather','cart','rush','defend','thief'])A('Objectives'")
rep("    A('Bosses','Goliath',","""    for(const m in WILD.MAP){if(m==='elah'||m==='jericho')continue;WILD.MAP[m].forEach((sp,i)=>{const S=WILD.S[sp];if(i===4&&m!=='streets'&&sp==='gorilla'||i===4&&m==='coast')return;const t=['grunt','fast','tank','spitter','elite'][i];
      if(i<5)A('Creatures',S.n,S.d,()=>{F({foes:null,map:m});this.pack(t,i===4?1:7);gold=500;player.weapons=[{id:'kunai',lvl:3,evo:false,cd:0.2,orbA:0}];});else A('Bosses',S.n,S.d+'. It adds a new move below half health.',()=>{F({foes:null,map:m});bossSpawnN=1;spawnBoss();player.weapons=[{id:'kunai',lvl:5,evo:true,cd:0.2,orbA:0},{id:'shotgun',lvl:5,evo:true,cd:0.2,orbA:0}];});});}
    A('Powers','Mech suit','Climb in. Guns fire by themselves, walking stomps, dash slams.',()=>{F();player.weapons=[{id:'kunai',lvl:2,evo:false,cd:0.2,orbA:0}];SUIT.drop(player.x+70,player.y);});
    A('Objectives','Stampede','Three lanes light up, then a herd runs through. Lure enemies into it.',()=>{F();this.pack('grunt',14);setTimeout(()=>HAZ.stampede(),300);});
    A('Bosses','Goliath',""")
rep("[1,'Titan Boa']])A(","])A(") if "[1,'Titan Boa']])A(" in s and s.count("[1,'Titan Boa']])A(")==1 else None
s=s.replace("[[0,'Hornet Queen'],])A(","[[0,'Hornet Queen']])A(")
# --- collection button
rep("const nu=this.$('nextUnlock');if(nu)mb.insertBefore(nu,mb.lastChild);","{const z=el('button','btn green','CREATURES');z.id='zooBtn';z.onclick=()=>{hideEl('moreOv');ZOO.show();};sub.append(z);}const nu=this.$('nextUnlock');if(nu)mb.insertBefore(nu,mb.lastChild);")
css="""
  /*WILD-V1*/
  #zooCard{position:fixed;left:50%;top:calc(112px + env(safe-area-inset-top));transform:translate(-50%,-26px) scale(.94);opacity:0;pointer-events:none;z-index:11;display:flex;align-items:center;gap:10px;width:min(330px,calc(100vw - 150px));background:linear-gradient(#22366ef0,#111b3cf0);border:2.5px solid #ffd23f;border-radius:18px;padding:6px 14px 6px 6px;box-sizing:border-box;box-shadow:0 8px 24px rgba(0,0,0,.45);transition:opacity .2s,transform .22s;color:#fff;text-align:left}
  #zooCard.on{opacity:1;transform:translate(-50%,0) scale(1)}#zooCard i{flex:0 0 64px}#zooCard canvas,#zooOv canvas{position:static!important;inset:auto!important;width:100%!important;height:auto!important;display:block}#zooCard small{display:block;font:800 11px system-ui;color:#8fd0ff;letter-spacing:.4px}#zooCard b{display:block;font:400 18px/1.15 'Luckiest Guy',cursive;color:#ffd23f}#zooCard span{display:block;font:700 12.5px/1.25 system-ui;color:#dbe4f8}
  #zooOv{padding:0;align-items:stretch;background:radial-gradient(120% 60% at 50% 10%,#2c4a94,#131c3a 62%,#0b1126)}#zooOv .stBox>p{margin:0 4px 8px;color:#c9d6f2;font:700 13px system-ui;text-align:left}#zooOv .zoD{min-height:42px;background:rgba(8,14,34,.5);border-radius:14px;padding:10px 14px;margin:0 0 10px;color:#dbe4f8;font:600 13.5px/1.35 system-ui;text-align:left}#zooOv .zoD b{font:400 16px 'Luckiest Guy',cursive;color:#ffd23f}#zooOv .lk canvas{filter:brightness(0) opacity(.42)!important}#zoOk{align-self:center;font-size:20px;padding:13px 54px 9px;margin:8px 0 2px;flex:0 0 auto}
  @media(orientation:landscape) and (max-height:560px){#zooCard{top:56px}#zooOv .arI{grid-template-columns:repeat(8,1fr)}}
"""
rep("  /*ARMY-V1*/\n",css+"  /*ARMY-V1*/\n")
open(path,'w',encoding='utf-8').write(s); print('9999: applied')
