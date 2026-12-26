#!/usr/bin/env python3
"""996 - FOE: enemies themed to each map; INTRO: boss entrances; CLASH: tap-to-win beam clash with a weakened boss;
STYLE: D to SSS rank that rises while you avoid hits. Also corrects the daily chest label. Usage: python3 996_foes_clash_style.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'FOE-V1' in s: raise SystemExit('996: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'996: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
J=r"""
/*FOE-V1: a third of the crowd carries the map's own trait; the coloured ring tells you which*/
const FOE={T:{grass:{n:'SPROUTS',c:'#4ade80',d:'Green rings: a baby hops out when they fall.'},sand:{n:'ARMOURED',c:'#fbbf24',d:'Yellow rings: slower, but much tougher.'},stone:{n:'ARMOURED',c:'#fbbf24',d:'Yellow rings: slower, but much tougher.'},beach:{n:'SURGERS',c:'#38bdf8',d:'Blue rings: they surge forward in bursts.'},snow:{n:'FROSTY',c:'#bae6fd',d:'Ice rings: touching one slows you down.'},city:{n:'CHARGED',c:'#f472b6',d:'Pink rings: they throw sparks when they fall.'},scorch:{n:'BURNING',c:'#fb923c',d:'Orange rings: they blow up a moment after they fall. Step back.'}},
  slowT:0,fuse:[],rate:0.33,said:'',
  reset(){this.slowT=0;this.fuse=[];this.said='';},
  key(){const g=themeFor().group;return this.T[g]?g:'grass';},
  give(e){if(!e||e.isBoss||e.isElite||e.gold||e.type==='baby'||echoMode||(gameTime<25&&!CAMP.on&&!LAB.on)||Math.random()>this.rate)return e;const k=this.key();e.tr=k;if(k==='sand'||k==='stone'){e.hp*=1.8;e.maxHp*=1.8;e.speed*=0.85;}else if(k==='beach'){e.bs=e.speed;e.st=Math.random()*2.4;}
    if(this.said!==k&&state==='play'){this.said=k;setTimeout(()=>{if(state==='play'&&warnT<=0&&this.said===k&&this.key()===k)warn(this.T[k].n+': '+this.T[k].d.split(': ')[1]);},2600);}return e;},
  dead(e){if(!e.tr)return;if(e.tr==='grass'){if(Math.random()<0.4&&enemies.length<300){const b=makeEnemy('baby');b.x=e.x;b.y=e.y;b.spawnT=0.15;enemies.push(b);}}
    else if(e.tr==='city'){if(eprojs.length<60&&onScreen(e,40)){const a=Math.random()*6.283;for(let i=0;i<3;i++)eprojs.push({x:e.x,y:e.y,vx:Math.cos(a+i*2.094)*150,vy:Math.sin(a+i*2.094)*150,life:1.5,dmg:6+difficulty*0.6});}}
    else if(e.tr==='scorch'&&this.fuse.length<9&&onScreen(e,60))this.fuse.push({x:e.x,y:e.y,t:0.75,r:62});},
  update(dt){if(this.slowT>0)this.slowT-=dt;
    for(const e of enemies){if(!e.tr||e.hp<=0)continue;if(e.tr==='beach'){e.st=(e.st+dt)%2.4;e.speed=e.bs*(e.st<0.5?2.3:0.85);}else if(e.tr==='snow'&&player.iframes<=0){const dx=e.x-player.x,dy=e.y-player.y,R=e.r+player.r+6;if(dx*dx+dy*dy<R*R){if(this.slowT<=0)addFloater(player.x,player.y-40,'CHILLED','#bae6fd',0.7,14);this.slowT=1;}}}
    for(const f of this.fuse){f.t-=dt;if(f.t<=0){ANIME.fx.push({k:'pop',x:f.x,y:f.y,t:0,dur:0.25,r:f.r});spawnParticles(f.x,f.y,'#fb923c',8,1.2);sfx('pop');const dx=player.x-f.x,dy=player.y-f.y;if(dx*dx+dy*dy<f.r*f.r&&player.iframes<=0){hurtPlayer(9+difficulty*0.9);player.iframes=Math.max(player.iframes,0.5);}}}
    if(this.fuse.length)this.fuse=this.fuse.filter(f=>f.t>0);},
  ring(e){const c=this.T[e.tr].c;ctx.save();ctx.strokeStyle=c;ctx.globalAlpha=0.85;ctx.lineWidth=2.4;ctx.beginPath();ctx.ellipse(e.x,e.y+e.r*0.7,e.r*1.15,e.r*0.5,0,0,6.283);ctx.stroke();ctx.globalAlpha=0.22;ctx.fillStyle=c;ctx.fill();ctx.restore();},
  draw(ctx){for(const f of this.fuse){const k=1-f.t/0.75;ctx.save();ctx.fillStyle='rgba(249,115,22,.28)';ctx.beginPath();ctx.arc(f.x,f.y,f.r*k,0,6.283);ctx.fill();ctx.strokeStyle='#fdba74';ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(f.x,f.y,f.r,0,6.283);ctx.stroke();ctx.restore();}}
};
/*INTRO-V1*/
const INTRO={t:0,n:'',s:'',D:1.7,N:{devourer:['HORNET QUEEN','Watch for the bullet storm'],brute:['TITAN BOA','Step out of the red lane'],goliath:['GOLIATH','Five stones and a sling']},
  go(k){const N=this.N[k];if(!N||echoMode)return;this.two=this.t>0&&this.n!==N[0];this.n=this.two?this.n+' + '+N[0]:N[0];this.s=this.two?'Two at once!':N[1];this.t=this.D;player.iframes=Math.max(player.iframes,1.9);},
  update(dt){if(this.t>0)this.t-=dt;},
  draw(){if(this.t<=0)return;const p=this.D-this.t,k=Math.min(1,p/0.22,this.t/0.25),bh=Math.min(64,H*0.09)*k,y=H*0.4;ctx.save();ctx.fillStyle='#07070f';ctx.fillRect(0,0,W,bh);ctx.fillRect(0,H-bh,W,bh);
    ctx.globalAlpha=k;const g=ctx.createLinearGradient(0,0,W,0);g.addColorStop(0,'rgba(127,29,29,0)');g.addColorStop(.25,'rgba(127,29,29,.92)');g.addColorStop(.75,'rgba(127,29,29,.92)');g.addColorStop(1,'rgba(127,29,29,0)');ctx.fillStyle=g;ctx.fillRect(0,y-38,W,82);
    const x=W/2+(1-k)*(p<0.4?-W*0.5:W*0.5);ctx.textAlign='center';ctx.textBaseline='middle';ctx.font="44px 'Luckiest Guy',cursive";ctx.lineWidth=8;ctx.strokeStyle='#1c0505';ctx.strokeText(this.n,x,y-4,W*0.92);ctx.fillStyle='#ffd23f';ctx.fillText(this.n,x,y-4,W*0.92);ctx.font="800 15px 'Baloo 2',sans-serif";ctx.fillStyle='#fecaca';ctx.fillText(this.s,x,y+28,W*0.9);ctx.restore();}
};
/*CLASH-V1: once per boss, below 35% health*/
const CLASH={b:null,m:0.5,t:0,pre:0,
  reset(){this.b=null;},
  can(b){return !this.b&&!b.clashed&&b.hp>0&&b.hp<b.maxHp*0.35&&b.hp>b.maxHp*0.06&&b.kind!=='goliath'&&INTRO.t<=0&&state==='play'&&!echoMode;},
  start(b){b.clashed=true;for(const o of enemies)if(o.isBoss)o.clashed=true;this.b=b;this.m=0.5;this.t=0;this.pre=0.7;joy.active=false;const d=Math.hypot(b.x-player.x,b.y-player.y)||1;if(d<170){const a=Math.atan2(b.y-player.y,b.x-player.x);b.x=Math.max(b.r,Math.min(WORLD.w-b.r,player.x+Math.cos(a)*170));b.y=Math.max(b.r,Math.min(WORLD.h-b.r,player.y+Math.sin(a)*170));}eprojs=[];sfx('charge');buzz(60);},
  tap(){if(!this.b||this.pre>0)return;this.m=Math.min(1,this.m+0.06);shake=Math.max(shake,4);sfx('ki');},
  update(dt){const b=this.b;ANIME.impact=0;ANIME.speed=0;hitStop=0;whiteFlash=Math.max(0,whiteFlash-dt*1.6);redFlash=Math.max(0,redFlash-dt*2);shake=Math.max(0,shake-dt*24);/* the world is frozen, so flashes must fade here */if(b.hp<=0){this.b=null;return;}if(this.pre>0){this.pre-=dt;if(this.pre<=0){sfx('beam');whiteFlash=0.25;}return;}this.t+=dt;this.m-=dt*(0.15+this.t*0.025);if(this.m>=1||this.m<=0||this.t>=5)this.end(this.m>=0.5);},
  end(win){const b=this.b;this.b=null;player.iframes=Math.max(player.iframes,1.5);whiteFlash=0.4;shake=16;if(win){sfx('bigboom');sfx('ascend');ANIME.bigHit(b.x,b.y,'#7dd3fc',1.6);addFloater(b.x,b.y-60,'OVERPOWERED!','#7dd3fc',1.4,24);b.stun=2;STYLE.v=Math.min(STYLE.MAX,STYLE.v+120);dealDamage(b,b.maxHp*0.25,player.x,player.y);}
    else{sfx('boom');ANIME.bigHit(player.x,player.y,'#f87171',1.2);player.hp=Math.max(1,player.hp-player.maxHp*0.2);redFlash=0.5;addFloater(player.x,player.y-50,'PUSHED BACK','#f87171',1.2,20);}},
  draw(ctx){const b=this.b;if(!b)return;const x0=player.x,y0=player.y-8,x1=b.x,y1=b.y,d=Math.hypot(x1-x0,y1-y0)||1,ux=(x1-x0)/d,uy=(y1-y0)/d,q=performance.now()/1000,on=this.pre<=0,mx=x0+(x1-x0)*(0.12+0.76*this.m),my=y0+(y1-y0)*(0.12+0.76*this.m);ctx.save();ctx.globalCompositeOperation='lighter';ctx.lineCap='round';
    if(on)for(const [ax,ay,c] of [[x0,y0,'#38bdf8'],[x1,y1,'#ef4444']]){for(const [w,al,cc] of [[44,.25,c],[26,.6,c],[10,1,'#fff']]){ctx.globalAlpha=al;ctx.strokeStyle=cc;ctx.lineWidth=w*(1+Math.sin(q*40)*0.12);ctx.beginPath();ctx.moveTo(ax,ay);ctx.lineTo(mx,my);ctx.stroke();}}
    const G=(x,y,c,r)=>ctx.drawImage(ANIME.glowSpr(c),x-r,y-r,r*2,r*2);ctx.globalAlpha=1;const pr=on?1:1-this.pre/0.7;G(x0+ux*16,y0+uy*16,'#38bdf8',40*pr);G(x1-ux*b.r*0.7,y1-uy*b.r*0.7,'#ef4444',55*pr);if(on)G(mx,my,'#fff7c2',62+Math.sin(q*30)*12);ctx.restore();},
  hud(){document.body.classList.toggle('clash',!!this.b);if(!this.b)return;const w=Math.min(320,W*0.8),x=(W-w)/2,y=H*0.72,q=performance.now()/1000,s=1+Math.sin(q*16)*0.05;ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';ctx.translate(W/2,y-34);ctx.scale(s,s);ctx.font="38px 'Luckiest Guy',cursive";ctx.lineWidth=8;ctx.strokeStyle='#141b33';const t=this.pre>0?'BEAM CLASH!':'TAP! TAP! TAP!';ctx.strokeText(t,0,0,W*0.9);ctx.fillStyle='#ffd23f';ctx.fillText(t,0,0,W*0.9);ctx.restore();
    ctx.save();ctx.fillStyle='#141b33';ctx.beginPath();ctx.roundRect(x-4,y-4,w+8,28,14);ctx.fill();ctx.fillStyle='#ef4444';ctx.beginPath();ctx.roundRect(x,y,w,20,10);ctx.fill();ctx.fillStyle='#38bdf8';ctx.beginPath();ctx.roundRect(x,y,Math.max(20,w*this.m),20,10);ctx.fill();ctx.fillStyle='#fff';ctx.fillRect(x+w/2-1,y-3,2,26);ctx.restore();}
};
window.addEventListener('pointerdown',e=>{if(CLASH.b){e.preventDefault();CLASH.tap();}},{capture:true,passive:false});
window.addEventListener('keydown',e=>{if(CLASH.b&&!e.repeat)CLASH.tap();});
/*STYLE-V1*/
const STYLE={v:0,MAX:700,best:0,w:0,k:0,pop:0,L:[['D','#94a3b8'],['C','#4ade80'],['B','#60a5fa'],['A','#c084fc'],['S','#ffd23f'],['SS','#fb923c'],['SSS','#f43f5e']],
  reset(){this.v=0;this.best=0;this.w=0;this.k=player.kills||0;this.pop=0;},r(){return Math.min(6,Math.floor(this.v/100));},xp(){return 1+this.r()*0.05;},
  hit(){this.v*=0.65;},
  update(dt){this.w+=dt;if(this.pop>0)this.pop-=dt;if(this.w<0.5)return;this.w=0;const n=Math.max(0,player.kills-this.k);this.k=player.kills;const a=this.r();this.v=Math.max(0,Math.min(this.MAX,this.v+(n?2+Math.min(3.5,Math.sqrt(n)):-4)));const b=this.r();if(b>a){this.pop=0.5;if(b>this.best){this.best=b;if(b>=4){const g=(b-3)*10;gold+=g;addFloater(player.x,player.y-60,'RANK '+this.L[b][0]+'  +'+g+' GOLD',this.L[b][1],1.2,17);sfx('levelup');}}}},
  draw(){if(state!=='play'||this.v<20)return;const i=this.r(),x=W-64,y=207,z=1+Math.max(0,this.pop)*1.2,c=this.L[i][1];ctx.save();ctx.translate(x,y);ctx.scale(z,z);ctx.textAlign='center';ctx.textBaseline='middle';ctx.font="34px 'Luckiest Guy',cursive";ctx.lineWidth=7;ctx.strokeStyle='#141b33';ctx.strokeText(this.L[i][0],0,0);ctx.fillStyle=c;ctx.fillText(this.L[i][0],0,0);ctx.restore();
    const f=i>=6?1:(this.v%100)/100;ctx.save();ctx.fillStyle='rgba(13,20,40,.8)';ctx.fillRect(x-28,y+19,56,5);ctx.fillStyle=c;ctx.fillRect(x-28,y+19,56*f,5);ctx.restore();}
};
"""
i=s.index("/*LAB-V1"); s=s[:i]+J.lstrip('\n')+s[i:]
rep("  return _me0?DIFF.foe(_me0):_me0;","  return _me0?FOE.give(DIFF.foe(_me0)):_me0;")
rep("REL.reset();STUDIO.reset();TEAM.reset();","REL.reset();STUDIO.reset();TEAM.reset();FOE.reset();CLASH.reset();STYLE.reset();INTRO.t=0;")
rep("function killEnemy(e){\n  e.hp=0;\n","function killEnemy(e){\n  e.hp=0;FOE.dead(e);\n")
rep("STUDIO.update(dt);TEAM.update(dt);REL.update(dt);","STUDIO.update(dt);TEAM.update(dt);REL.update(dt);FOE.update(dt);INTRO.update(dt);STYLE.update(dt);")
rep("function update(dt){\n  if(state!=='play')return;\n","function update(dt){\n  if(state!=='play')return;\n  if(CLASH.b){CLASH.update(dt);return;}\n")
rep("  e._shDone=false;\n  if(e.kind==='goliath')","  e._shDone=false;if(e.tr)FOE.ring(e);\n  if(e.kind==='goliath')")
rep("TEAM.draw(ctx);CAMP.draw(ctx);","TEAM.draw(ctx);CAMP.draw(ctx);FOE.draw(ctx);CLASH.draw(ctx);")
rep("DIR.draw();STUDIO.drawScreen();\n","DIR.draw();STUDIO.drawScreen();INTRO.draw();CLASH.hud();STYLE.draw();\n")
rep("ty=my*player.speed*(player.gustSlow||1),","ty=my*player.speed*(player.gustSlow||1)*(FOE.slowT>0?0.68:1),")
rep("const tx=mx*player.speed*(player.gustSlow||1),","const tx=mx*player.speed*(player.gustSlow||1)*(FOE.slowT>0?0.68:1),")
rep("  player._hurtT=0.24;/*HERO-V2 hurt flash*/\n","  player._hurtT=0.24;STYLE.hit();/*HERO-V2 hurt flash*/\n")
rep("  amt*=REL.xpMul();\n","  amt*=REL.xpMul()*STYLE.xp();\n")
rep("  tick(b,dt){/* runs for every boss each frame */\n","  tick(b,dt){/* runs for every boss each frame */\n    if(CLASH.can(b))CLASH.start(b);\n")
rep("  warn(bossSpawnN%2===1?'HORNET QUEEN INCOMING':'TITAN BOA INCOMING');\n","  warnT=0;INTRO.go(bossSpawnN%2===1?'devourer':'brute');\n")
rep("enemies.push(b);warn('GOLIATH • DODGE THE SPEAR');","enemies.push(b);INTRO.go('goliath');")
rep("(+150 DAILY CHEST)","(+600 DAILY CHEST)"); rep("+150g CHEST","+600g CHEST")
# campaign chapters move the hero: clear leftovers
rep("BOSSF.reset();STUDIO.b=null;STUDIO.cd=0;","BOSSF.reset();FOE.reset();CLASH.reset();STUDIO.b=null;STUDIO.cd=0;")
rep("  #upBtn,#jackBtn{display:none}","  body.clash .sideBtn,body.clash .dashBtn,body.clash .ultBtn{visibility:hidden}\n  #upBtn,#jackBtn{display:none}")
# lab
rep("    A('World','Nightfall',","""    for(const id of ['autumn','jericho','coast','tundra','neon','ember']){const k=THEME_BY_ID[id].group,t=FOE.T[k];A('Map enemies',t.n,t.d,()=>{F({map:id,foes:null});FOE.rate=1;this.pack('grunt',12);FOE.rate=0.33;player.weapons=[{id:'kunai',lvl:3,evo:false,cd:0.2,orbA:0}];});}
    A('Bosses','Beam clash','Tap as fast as you can. Win and the boss loses a quarter of its health.',()=>{F({foes:null});bossSpawnN=1;spawnBoss();const b=enemies.find(e=>e.isBoss);INTRO.t=0;BOSSF.arena=null;b.spawnT=0;b.x=player.x+190;b.y=player.y-120;b.hp=b.maxHp*0.34;});
    A('Powers','Style rank','A letter under the radar climbs from D to SSS while you get kills and avoid hits.',()=>{F();STYLE.v=380;player.weapons=[{id:'shotgun',lvl:5,evo:true,cd:0.2,orbA:0},{id:'lightning',lvl:5,evo:true,cd:0.2,orbA:0}];});
    A('World','Nightfall',""")
open(path,'w',encoding='utf-8').write(s); print('996: applied')
