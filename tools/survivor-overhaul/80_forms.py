#!/usr/bin/env python3
"""80_forms.py — two original power-up transformations:
Ascended Form (gold, charged by kills: +60% dmg, faster attacks, +20% speed, 10 s) and
Zen Instinct (silver, triggers at <25% HP: auto-dodge with afterimage + counter pulse, 6 s, 75 s cooldown).
Usage: python3 80_forms.py path/to/index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'FORMS-V1' in s: raise SystemExit('80: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'80: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
FORM=r"""/*FORMS-V1*/
const FORM={charge:0,mode:null,t:0,silverCD:0,flash:0,
  reset(){this.charge=0;this.mode=null;this.t=0;this.silverCD=0;this.flash=0;},
  dmgMul(){return this.mode==='gold'?1.6:1;}, cdMul(){return this.mode==='gold'?0.72:1;}, spdMul(){return this.mode==='gold'?1.2:this.mode==='silver'?1.1:1;},
  onKill(e){if(this.mode)return;this.charge=Math.min(1,this.charge+(e.isBoss?0.25:e.isElite?0.06:0.006));if(this.charge>=1)this.start('gold');},
  start(m){this.mode=m;this.t=m==='gold'?10:6;this.flash=0.5;
    const col=m==='gold'?'#ffd23f':'#cfe8ff';
    hitStop=Math.max(hitStop,0.28);shake=Math.max(shake,14);whiteFlash=Math.max(whiteFlash,0.35);buzz(120);
    warn(m==='gold'?'» ASCENDED FORM «':'» ZEN INSTINCT «');sfx(m==='gold'?'win':'levelup');
    if(typeof ANIME!=='undefined'){ANIME.bigHit(player.x,player.y,col,1.6);ANIME.hitRing(player.x,player.y,190,30+player.level*4,90);}
    spawnParticles(player.x,player.y,col,26,1.8,{sprite:'spark',size:20});
    if(m==='silver')this.silverCD=75;},
  update(dt){this.silverCD=Math.max(0,this.silverCD-dt);this.flash=Math.max(0,this.flash-dt);
    if(this.mode){this.t-=dt;if(this.t<=0){if(this.mode==='gold')this.charge=0;this.mode=null;}
      if(this.mode==='gold'&&Math.random()<dt*6)spawnParticles(player.x+(Math.random()-0.5)*30,player.y+8,'#ffe066',1,0.6);}},
  onHurt(){/* returns true if the hit was dodged */
    if(this.mode==='silver'){
      const a=(player.moveDir||0)+(Math.random()<0.5?1.57:-1.57);
      const tr=player._trail||(player._trail=[]);tr.push({x:player.x,y:player.y,t:0.3});
      player.x+=Math.cos(a)*26;player.y+=Math.sin(a)*26;player.iframes=Math.max(player.iframes||0,0.35);
      addFloater(player.x,player.y-34,'DODGE','#e0f2fe',0.6,16);sfx('whoosh');
      if(typeof ANIME!=='undefined'){ANIME.hitRing(player.x,player.y,110,14+player.level*3,40);ANIME.fx.push({k:'ring',x:player.x,y:player.y,t:0,dur:0.35,r:30,col:'#cfe8ff'});}
      return true;}
    return false;},
  afterHurt(){if(!this.mode&&this.silverCD<=0&&player.hp>0&&player.hp<player.maxHp*0.25)this.start('silver');},
  drawBack(px,py){
    const k=this.mode?1:0,now=performance.now()/1000;
    if(!this.mode&&this.charge>0){ctx.save();ctx.strokeStyle='rgba(255,210,63,0.85)';ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(px,py+6,24,9,0,-Math.PI/2,-Math.PI/2+Math.PI*2*this.charge);ctx.stroke();
      ctx.strokeStyle='rgba(255,210,63,0.2)';ctx.beginPath();ctx.ellipse(px,py+6,24,9,0,0,6.283);ctx.stroke();ctx.restore();}
    if(!k||typeof ANIME==='undefined')return;
    const gold=this.mode==='gold',col=gold?'#ffd23f':'#bfe3ff',spr=ANIME.glowSpr(col);
    ctx.save();ctx.globalCompositeOperation='lighter';
    const pulse=1+0.08*Math.sin(now*18);
    ctx.globalAlpha=gold?0.85:0.6;ctx.drawImage(spr,px-50*pulse,py-66*pulse,100*pulse,112*pulse);if(gold){ctx.globalAlpha=0.6;const o2=ANIME.glowSpr('#ff9d1c');ctx.drawImage(o2,px-30,py-44,60,70);}
    for(let i=0;i<7;i++){const a=i/7*6.283+now*(gold?2:1),r=16+4*Math.sin(now*9+i),fx=px+Math.cos(a)*r,fy=py+Math.sin(a)*r*0.5,h=(gold?48:28)+12*Math.sin(now*14+i*1.7);
      ctx.globalAlpha=gold?0.8:0.5;ctx.drawImage(spr,fx-9,fy-h,18,h+8);}
    if(gold&&Math.random()<0.35){ctx.globalAlpha=0.9;ctx.strokeStyle='#fff7c2';ctx.lineWidth=1.6;ctx.beginPath();let x=px+(Math.random()-0.5)*50,y=py-40;ctx.moveTo(x,y);
      for(let j=0;j<4;j++){x+=(Math.random()-0.5)*18;y+=12;ctx.lineTo(x,y);}ctx.stroke();}
    ctx.restore();},
  tintHero(g,w,h){if(!this.mode)return;g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';
    g.globalAlpha=this.mode==='gold'?0.28:0.3;g.fillStyle=this.mode==='gold'?'#ffd23f':'#dbeafe';g.fillRect(0,0,w,h);g.restore();}
};
"""
rep("function tryUlt(){", FORM+"function tryUlt(){")
rep("  player.ult=Math.min(1,(player.ult||0)+(e.isBoss?0.15:e.isElite?0.05:0.007));",
    "  player.ult=Math.min(1,(player.ult||0)+(e.isBoss?0.15:e.isElite?0.05:0.007));FORM.onKill(e);")
rep("function hurtPlayer(dmg){\n", "function hurtPlayer(dmg){\n  if(FORM.onHurt())return;\n")
rep("  player.hp-=dmg;buzz(60);\n  hurtFx();\n}", "  player.hp-=dmg;buzz(60);\n  hurtFx();\n  FORM.afterHurt();\n}")
rep("    player.speed=(player.baseSpeed||210)*(1+0.09*(player.passives.shoes||0))",
    "    player.speed=FORM.spdMul()*(player.baseSpeed||210)*(1+0.09*(player.passives.shoes||0))")
rep("  base.dmg*=player.metaAtk||1;", "  base.dmg*=player.metaAtk||1;\n  base.dmg*=FORM.dmgMul();")
rep("  c*=1-0.08*(player.passives.battery||0);", "  c*=1-0.08*(player.passives.battery||0);\n  c*=FORM.cdMul();")
rep("  ANIME.update(dt);/*ANIME-HOOK*/", "  ANIME.update(dt);/*ANIME-HOOK*/FORM.update(dt);")
rep("ANIME.reset();", "ANIME.reset();FORM.reset();")
rep("  drawHeroV(px,py);", "  FORM.drawBack(px,py);\n  drawHeroV(px,py);")
rep("  /* dash afterimage: tinted copies of this pose along the dash path */",
    "  FORM.tintHero(g,_hcv.width,_hcv.height);\n  /* dash afterimage: tinted copies of this pose along the dash path */")
open(path,'w',encoding='utf-8').write(s); print('80_forms: applied')
