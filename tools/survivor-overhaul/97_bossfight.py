#!/usr/bin/env python3
"""97_bossfight.py - boss fights: cage arena, spiral bullet storm, minion summon, charge danger lane, enrage at 50% HP.
Usage: python3 97_bossfight.py path/to/index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'BOSSFIGHT-V1' in s: raise SystemExit('97: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'97: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
B=r"""/*BOSSFIGHT-V1*/
const BOSSF={arena:null,
  reset(){this.arena=null;},
  arenaStart(){if(echoMode)return;const R=Math.min(400,Math.max(300,Math.min(W,H)*0.95));this.arena={x:player.x,y:player.y,r:R,t:0,end:0};
    warn('BOSS ARENA!');shake=Math.max(shake,8);},
  alive(){for(const e of enemies)if(e.isBoss&&e.hp>0)return true;return false;},
  update(dt){const A=this.arena;if(!A)return;A.t+=dt;
    if(A.end>0){A.end-=dt;if(A.end<=0)this.arena=null;return;}
    if(A.t>1&&!this.alive()){A.end=0.6;addFloater(player.x,player.y-50,'ARENA CLEAR','#86efac',1,20);return;}
    const k=Math.min(1,A.t/0.8),R=A.r*(1.6-0.6*k);
    const dx=player.x-A.x,dy=player.y-A.y,d=Math.hypot(dx,dy);
    if(d>R-player.r){const m=(R-player.r)/d;player.x=A.x+dx*m;player.y=A.y+dy*m;if(A.t>0.8&&player.iframes<=0&&Math.random()<dt*2){hurtPlayer(4);player.iframes=0.3;}}},
  tick(b,dt){/* runs for every boss each frame */
    const A=this.arena;
    if(A&&A.end<=0){const dx=b.x-A.x,dy=b.y-A.y,d=Math.hypot(dx,dy),R=A.r-b.r;if(d>R){b.x=A.x+dx/d*R;b.y=A.y+dy/d*R;}}
    if(!b.enraged&&b.hp<b.maxHp*0.5){b.enraged=true;b.speed*=1.25;warn('ENRAGED!');sfx('buzz');shake=Math.max(shake,10);
      spawnParticles(b.x,b.y,'#ef4444',30,1.8,{sprite:'spark',size:20});if(typeof ANIME!=='undefined')ANIME.bigHit(b.x,b.y,'#ef4444',1);}
    if(b.enraged)b.bT-=dt*0.4;},
  pick(b){const r=Math.random();
    if(r<0.32)return 'telegraph';if(r<0.6)return 'windup';if(r<0.82)return 'spiral';return 'summon';},
  draw(ctx){const A=this.arena;
    if(A){const k=Math.min(1,A.t/0.8),R=A.r*(1.6-0.6*k),fade=A.end>0?A.end/0.6:1,now=performance.now()/1000;
      ctx.save();ctx.globalAlpha=0.9*fade;ctx.lineWidth=6;ctx.strokeStyle='#ef4444';ctx.setLineDash([22,14]);ctx.lineDashOffset=-now*60;
      ctx.beginPath();ctx.arc(A.x,A.y,R,0,6.283);ctx.stroke();ctx.setLineDash([]);
      ctx.globalCompositeOperation='lighter';ctx.globalAlpha=0.35*fade;ctx.lineWidth=18;ctx.strokeStyle='#f97316';ctx.beginPath();ctx.arc(A.x,A.y,R,0,6.283);ctx.stroke();
      ctx.globalAlpha=0.8*fade;ctx.strokeStyle='#fde68a';ctx.lineWidth=2;ctx.beginPath();
      for(let i=0;i<10;i++){const a=i*0.628+now*0.8,x=A.x+Math.cos(a)*R,y=A.y+Math.sin(a)*R;ctx.moveTo(x,y);ctx.lineTo(x+(Math.random()-0.5)*20,y+(Math.random()-0.5)*20);}ctx.stroke();ctx.restore();}
    for(const b of enemies){if(!b.isBoss||b.hp<=0)continue;
      if(b.bState==='windup'){ctx.save();ctx.translate(b.x,b.y);ctx.rotate(b.chargeDir);ctx.globalAlpha=0.25+0.25*Math.sin(performance.now()/60);ctx.fillStyle='#ef4444';ctx.fillRect(0,-b.r,430*0.65+b.r,b.r*2);
        ctx.globalAlpha=0.8;ctx.strokeStyle='#fca5a5';ctx.lineWidth=2;ctx.strokeRect(0,-b.r,430*0.65+b.r,b.r*2);ctx.restore();}
      if(b.bState==='telegraph'){ctx.save();ctx.globalAlpha=0.3;ctx.fillStyle='#ef4444';ctx.beginPath();ctx.arc(b.x,b.y,130*(1-Math.max(0,b.bT)/0.9),0,6.283);ctx.fill();
        ctx.globalAlpha=0.8;ctx.strokeStyle='#fca5a5';ctx.lineWidth=3;ctx.beginPath();ctx.arc(b.x,b.y,130,0,6.283);ctx.stroke();ctx.restore();}
      if(b.enraged){ctx.save();ctx.globalCompositeOperation='lighter';ctx.globalAlpha=0.35+0.15*Math.sin(performance.now()/90);
        if(typeof ANIME!=='undefined'){const g=ANIME.glowSpr('#ef4444'),r=b.r*2.2;ctx.drawImage(g,b.x-r,b.y-r,r*2,r*2);}ctx.restore();}}}
};
"""
rep("/*RELICS-V1*/", B+"/*RELICS-V1*/")
rep("function spawnBoss(){","function spawnBoss(){BOSSF.arenaStart();")
rep("function updateBoss(b,dt){\n  b.bT-=dt;","function updateBoss(b,dt){\n  b.bT-=dt;\n  BOSSF.tick(b,dt);")
rep("      b.bState=Math.random()<0.55?'telegraph':'windup';\n      b.bT=b.bState==='telegraph'?0.9:0.7;",
    "      b.bState=BOSSF.pick(b);\n      b.bT=b.bState==='telegraph'?0.9:b.bState==='windup'?0.85:b.bState==='spiral'?2.2:0.6;b.spT=0;")
rep("  }else if(b.bState==='windup'){\n    if(b.bT<=0){b.bState='charge';b.bT=0.65;}",
"""  }else if(b.bState==='spiral'){
    b.spT=(b.spT||0)-dt;
    if(b.spT<=0){b.spT=b.enraged?0.09:0.13;const base=(b.spA=(b.spA||0)+0.42),sp=170+difficulty*3;
      for(let k=0;k<(b.enraged?3:2);k++){const a=base+k*Math.PI*2/(b.enraged?3:2);eprojs.push({x:b.x,y:b.y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,life:3.4,dmg:10+difficulty});}
      if(Math.random()<0.3)sfx('tick');}
    if(b.bT<=0){b.bState='chase';b.bT=2.2+Math.random();}
  }else if(b.bState==='summon'){
    if(b.bT<=0){b.bState='chase';b.bT=2.4+Math.random();
      const n=b.enraged?10:7;for(let i=0;i<n;i++){const e=makeEnemy('fast');if(!e)continue;const a=i/n*6.283;e.x=b.x+Math.cos(a)*(b.r+40);e.y=b.y+Math.sin(a)*(b.r+40);enemies.push(e);}
      warn('MINIONS!');sfx('buzz');spawnParticles(b.x,b.y,'#a78bfa',20,1.4,{sprite:'puff',size:30});}
  }else if(b.bState==='windup'){
    if(b.bT<=0){b.bState='charge';b.bT=0.65;}""")
rep("""    if(b.bT<=0){
      b.bT=2.8;
      const n=9,sp=150+difficulty*3;""","""    if(b.spiralT>0){b.spiralT-=dt;b.spT=(b.spT||0)-dt;if(b.spT<=0){b.spT=b.enraged?0.09:0.13;const base=(b.spA=(b.spA||0)+0.42),sp=170+difficulty*3;
      for(let k=0;k<(b.enraged?3:2);k++){const a=base+k*Math.PI*2/(b.enraged?3:2);eprojs.push({x:b.x,y:b.y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,life:3.4,dmg:10+difficulty});}}}
    if(b.bT<=0&&(b.devN=(b.devN||0)+1)%3===2){b.bT=2.8;b.spiralT=2.2;warn('BULLET STORM!');}
    else if(b.bT<=0&&b.devN%3===0){b.bT=2.8;const n=b.enraged?10:7;for(let i=0;i<n;i++){const e=makeEnemy('fast');if(!e)continue;const a=i/n*6.283;e.x=b.x+Math.cos(a)*(b.r+40);e.y=b.y+Math.sin(a)*(b.r+40);enemies.push(e);}warn('MINIONS!');sfx('buzz');}
    if(b.bT<=0){
      b.bT=2.8;
      const n=9,sp=150+difficulty*3;""")
rep("FORM.update(dt);","FORM.update(dt);BOSSF.update(dt);")
rep("DIR.reset();","DIR.reset();BOSSF.reset();")
rep("  ANIME.draw(ctx);/*ANIME-HOOK*/","  ANIME.draw(ctx);/*ANIME-HOOK*/BOSSF.draw(ctx);")
open(path,'w',encoding='utf-8').write(s); print('97_bossfight: applied')
