#!/usr/bin/env python3
"""30_heroes.py - Survivor Wave HEROES overhaul: crisp vector heroes (walk cycle, squash and stretch, dash
afterimage, hurt flash, level-up burst), faceted value-coloured XP gems with a curved magnet and merging,
drawn pickups, and juicier weapon visuals.
Usage: python3 30_heroes.py path/to/index.html   (edits in place; fails loudly if an anchor is missing)"""
import sys

path = sys.argv[1]
s = open(path, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'30_heroes: anchor found {n} times (want {count}): {old[:80]!r}')
    s = s.replace(old, new)


def cut(start, end):
    """Return (i0, i1) spanning from start marker up to (not including) end marker; both must be unique."""
    if s.count(start) != 1 or s.count(end) < 1:
        raise SystemExit(f'30_heroes: span markers missing: {start[:60]!r} / {end[:60]!r}')
    i0 = s.index(start)
    i1 = s.index(end, i0)
    return i0, i1


# =====================================================================================
# 1. HEROES: vector heroes drawn at device resolution every frame (the 51x43 PNGs were
#    being upscaled and looked tiny and blurry on a phone)
# =====================================================================================
HERO_JS = r"""
/*HERO-V2: crisp vector heroes. Each hero has its own palette, headgear, pack and gun; drawn into a
  small device-resolution canvas each frame so squash/stretch, the hurt flash and the dash afterimage
  are cheap (one drawImage each). */
const HERO_LOOK={
  hero:{shirt:'#3d74d9',shirtD:'#2a4fa3',shirtL:'#7aa7f5',skin:'#e3ad80',hair:'#3a2a20',boot:'#2a2f3d',
    pack:'#8a5a34',packL:'#a8734a',gun:'#2b2f3a',gunL:'#5a6274',acc:'#ef4444',kind:'hair',gunLen:1,trail:'#7dd3fc'},
  hero_soldier:{shirt:'#7d8b49',shirtD:'#59652f',shirtL:'#a3b26a',skin:'#c98d5f',hair:'#2a2418',boot:'#2d2a20',
    hat:'#5d6a31',hatD:'#46501f',hatL:'#8a985a',pack:'#4f592a',packL:'#d2bf86',gun:'#23262d',gunL:'#4a515f',acc:'#d9c27a',kind:'helmet',gunLen:1.38,trail:'#bef264'},
  hero_scout:{shirt:'#2fa35a',shirtD:'#1f7a40',shirtL:'#6bd690',skin:'#ebb88e',hair:'#c9772f',boot:'#3a2c20',
    hat:'#1f7a40',hatL:'#4cc27a',pack:'#9a7444',packL:'#b88f5a',gun:'#2b2f3a',gunL:'#5a6274',acc:'#ffd23f',kind:'cap',gunLen:0.85,trail:'#fde047'},
  hero_medic:{shirt:'#eef2f7',shirtD:'#c3ccd8',shirtL:'#ffffff',skin:'#d39a6c',hair:'#1f1a17',boot:'#2a2f3d',
    hat:'#ffffff',hatD:'#d5dbe5',pack:'#ffffff',packL:'#e5484d',gun:'#3a3f4d',gunL:'#6a7182',acc:'#e5484d',kind:'medic',gunLen:0.9,trail:'#fca5a5'},
  hero_engi:{shirt:'#f07c22',shirtD:'#c25b12',shirtL:'#ffab5e',skin:'#d9a070',hair:'#4a3020',boot:'#2d2620',
    hat:'#ffd23f',hatD:'#d4a514',hatL:'#fff0a8',pack:'#6b5238',packL:'#9aa3b2',gun:'#3a3f4d',gunL:'#6a7182',acc:'#2b2f3a',kind:'hardhat',gunLen:1.05,trail:'#fdba74'},
};
HERO_LOOK.hero2=HERO_LOOK.hero;HERO_LOOK.hero_soldier2=HERO_LOOK.hero_soldier;HERO_LOOK.hero_scout2=HERO_LOOK.hero_scout;
const HCV_SZ=112;
let _hcv=null,_hctx=null,_hcvS=0,_htv=null,_htx=null;
function heroCanvas(){
  const S=Math.max(1,Math.min(DPR||1,3));
  if(!_hcv||_hcvS!==S){
    _hcv=document.createElement('canvas');_hcv.width=_hcv.height=Math.ceil(HCV_SZ*S);_hctx=_hcv.getContext('2d');_hcvS=S;
    _htv=document.createElement('canvas');_htv.width=_htv.height=_hcv.width;_htx=_htv.getContext('2d');
  }
  return _hctx;
}
function _rr(g,x,y,w,h,r){g.beginPath();if(g.roundRect)g.roundRect(x,y,w,h,r);else g.rect(x,y,w,h);}
function paintHero(g,L,st,u,t){
  const O='rgba(16,13,26,0.95)',OW=2.1*u;
  const ES=(x,y,rx,ry,f)=>{g.beginPath();g.ellipse(x,y,rx,ry,0,0,6.2832);g.fillStyle=f;g.fill();g.lineWidth=OW;g.strokeStyle=O;g.stroke();};
  const E=(x,y,rx,ry,f)=>{g.beginPath();g.ellipse(x,y,rx,ry,0,0,6.2832);g.fillStyle=f;g.fill();};
  const limb=(x1,y1,x2,y2,w,col)=>{g.lineCap='round';g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.strokeStyle=O;g.lineWidth=w+OW*2;g.stroke();g.strokeStyle=col;g.lineWidth=w;g.stroke();};
  /* feet: alternate along the facing as you walk */
  const fL=st*5.5*u,fR=-st*5.5*u;
  ES(2.5*u+fL,-6.4*u,4.7*u,3.3*u,L.boot);ES(2.5*u+fR,6.4*u,4.7*u,3.3*u,L.boot);
  /* scarf / bandana tails flow behind */
  if(L.kind==='hair'||L.kind==='cap'){
    const w1=Math.sin(t*14)*2.2*u,w2=Math.sin(t*14+1.7)*2.2*u;
    g.fillStyle=L.acc;g.strokeStyle=O;g.lineWidth=OW*0.8;
    for(const sg of [-1,1]){
      g.beginPath();g.moveTo(-5*u,sg*1.6*u);g.quadraticCurveTo(-11*u,sg*(2.5*u)+(sg>0?w1:w2),-17*u,sg*(4.2*u)+(sg>0?w2:w1));
      g.lineTo(-15.5*u,sg*1.2*u);g.closePath();g.fill();g.stroke();
    }
  }
  /* backpack */
  _rr(g,-15.5*u,-7.6*u,9.5*u,15.2*u,3.6*u);g.fillStyle=L.pack;g.fill();g.lineWidth=OW;g.strokeStyle=O;g.stroke();
  if(L.kind==='medic'){g.fillStyle=L.packL;g.fillRect(-12.2*u,-4.6*u,2.9*u,9.2*u);g.fillRect(-15.3*u,-1.45*u,9.1*u,2.9*u);}
  else if(L.kind==='hardhat'){g.strokeStyle=L.packL;g.lineWidth=2.2*u;g.lineCap='round';g.beginPath();g.moveTo(-13.5*u,-4*u);g.lineTo(-8.5*u,4*u);g.stroke();
    g.fillStyle=L.packL;g.beginPath();g.arc(-13.5*u,-4*u,2.2*u,0,6.2832);g.fill();}
  else if(L.kind==='helmet'){_rr(g,-17.5*u,-8.4*u,4.6*u,16.8*u,2.3*u);g.fillStyle=L.packL;g.fill();g.lineWidth=OW*0.8;g.strokeStyle=O;g.stroke();}
  else{g.fillStyle=L.packL;_rr(g,-13.8*u,-5*u,5.4*u,10*u,2*u);g.fill();}
  /* body: shoulders, with back shading and a front highlight */
  ES(0,0,9.6*u,13.3*u,L.shirt);
  g.save();g.beginPath();g.ellipse(0,0,9.6*u-OW*0.5,13.3*u-OW*0.5,0,0,6.2832);g.clip();
  E(-7.2*u,0,9*u,15.5*u,L.shirtD);
  g.globalAlpha=0.65;E(3.8*u,-5*u,4.8*u,6*u,L.shirtL);g.globalAlpha=1;
  if(L.kind==='helmet'){g.fillStyle=L.hatD||L.shirtD;g.fillRect(-2*u,-13*u,2.6*u,26*u);}
  if(L.kind==='medic'){g.fillStyle=L.acc;g.fillRect(-2.2*u,-13.5*u,1.6*u,27*u);}
  if(L.kind==='hardhat'){g.fillStyle='#fde68a';g.fillRect(-4.8*u,-13.5*u,1.7*u,27*u);g.fillRect(2.8*u,-13.5*u,1.7*u,27*u);}
  g.restore();
  g.beginPath();g.ellipse(0,0,9.6*u,13.3*u,0,0,6.2832);g.lineWidth=OW;g.strokeStyle=O;g.stroke();
  /* arms reach to the grip and the foregrip */
  const gl=(L.gunLen||1)*17*u;
  limb(1*u,9.8*u,10.4*u,5.8*u,5.4*u,L.shirt);
  limb(1*u,-9.8*u,7*u+gl*0.55,3.4*u,5*u,L.shirt);
  /* gun */
  _rr(g,6*u,2.3*u,gl,4.8*u,1.7*u);g.fillStyle=L.gun;g.fill();g.lineWidth=OW;g.strokeStyle=O;g.stroke();
  g.fillStyle=L.gunL;g.fillRect(8*u,2.9*u,gl-4.5*u,1.3*u);
  g.fillStyle=O;g.fillRect(6*u+gl-1.2*u,3.1*u,1.6*u,3.2*u);
  /* hands */
  ES(10.6*u,5.8*u,3.4*u,3.4*u,L.skin);ES(7*u+gl*0.55,3.6*u,3.1*u,3.1*u,L.skin);
  /* head */
  ES(0.8*u,-7.7*u,2.2*u,2.4*u,L.skin);ES(0.8*u,7.7*u,2.2*u,2.4*u,L.skin);
  if(L.kind==='hair'){
    ES(1*u,0,7.9*u,7.9*u,L.skin);
    g.beginPath();g.arc(1*u,0,7.9*u,0.36*Math.PI,1.64*Math.PI);g.quadraticCurveTo(5.5*u,0,1*u+Math.cos(0.36*Math.PI)*7.9*u,Math.sin(0.36*Math.PI)*7.9*u);
    g.fillStyle=L.hair;g.fill();g.lineWidth=OW;g.strokeStyle=O;g.stroke();
    g.beginPath();g.arc(1*u,0,7.2*u,0.62*Math.PI,1.38*Math.PI);g.strokeStyle=L.acc;g.lineWidth=2.6*u;g.stroke();
    g.fillStyle='rgba(255,255,255,0.22)';g.beginPath();g.arc(-1.5*u,-2.5*u,2.4*u,0,6.2832);g.fill();
  }else if(L.kind==='helmet'){
    ES(0.6*u,0,9.2*u,9*u,L.hat);
    g.fillStyle=L.hatD;g.beginPath();g.arc(-2.5*u,2.5*u,1.8*u,0,6.2832);g.arc(3*u,-3.5*u,1.5*u,0,6.2832);g.arc(-3.5*u,-4*u,1.3*u,0,6.2832);g.fill();
    g.strokeStyle=L.hatL;g.lineWidth=1.6*u;g.beginPath();g.arc(0.6*u,0,6.4*u,-2.3,-0.8);g.stroke();
    g.strokeStyle=O;g.lineWidth=OW*0.7;g.beginPath();g.arc(0.6*u,0,9.2*u,-0.55,0.55);g.stroke();
    g.fillStyle='#1d1f27';_rr(g,8*u,-3.2*u,2.4*u,6.4*u,1*u);g.fill();
  }else if(L.kind==='cap'){
    ES(1*u,0,7.9*u,7.9*u,L.skin);
    g.beginPath();g.arc(1*u,0,8.2*u,0,6.2832);g.fillStyle=L.hat;g.fill();g.lineWidth=OW;g.strokeStyle=O;g.stroke();
    g.beginPath();g.ellipse(8.2*u,0,4.8*u,6.6*u,0,-Math.PI/2,Math.PI/2);g.closePath();g.fillStyle=L.hatL;g.fill();g.stroke();
    g.fillStyle=L.hatL;g.beginPath();g.arc(1*u,0,1.6*u,0,6.2832);g.fill();
    g.strokeStyle='rgba(255,255,255,0.25)';g.lineWidth=1.4*u;g.beginPath();g.arc(1*u,0,5.6*u,-2.5,-1);g.stroke();
  }else if(L.kind==='medic'){
    ES(1*u,0,7.9*u,7.9*u,L.hair);
    ES(1.6*u,0,7.2*u,7.4*u,L.hat);
    g.fillStyle=L.acc;g.fillRect(0.4*u,-4.4*u,2.4*u,8.8*u);g.fillRect(-2.8*u,-1.2*u,8.8*u,2.4*u);
  }else{
    ES(0.6*u,0,9.4*u,9.1*u,L.hat);
    g.fillStyle=L.hatD;_rr(g,-7*u,-1.5*u,14*u,3*u,1.5*u);g.fill();
    g.fillStyle=L.hatL;_rr(g,-6*u,-1.1*u,12*u,1.2*u,0.6*u);g.fill();
    g.fillStyle='#fff7c2';g.beginPath();g.arc(8.4*u,0,1.9*u,0,6.2832);g.fill();g.lineWidth=OW*0.6;g.strokeStyle=O;g.stroke();
  }
}
function drawLvlBurst(x,y,p){
  ctx.save();ctx.globalCompositeOperation='lighter';
  const r=20+p*78,k=1-p;
  ctx.globalAlpha=k*0.5;ctx.drawImage(glowSpriteFor('#ffd23f'),x-r*0.9,y-r*0.9,r*1.8,r*1.8);
  ctx.globalAlpha=k*0.95;ctx.strokeStyle='#ffd23f';ctx.lineWidth=7*k+1.5;
  ctx.beginPath();ctx.arc(x,y,r,0,6.2832);ctx.stroke();
  ctx.globalAlpha=k*0.7;ctx.strokeStyle='#fff6c4';ctx.lineWidth=3*k+1;ctx.beginPath();
  for(let i=0;i<14;i++){const a=i*0.4488+p*1.4;ctx.moveTo(x+Math.cos(a)*r*0.5,y+Math.sin(a)*r*0.5);ctx.lineTo(x+Math.cos(a)*r*1.12,y+Math.sin(a)*r*1.12);}
  ctx.stroke();ctx.restore();
}
function drawHeroV(px,py){
  const L=HERO_LOOK[player.heroImg]||HERO_LOOK.hero;
  const g=heroCanvas(),S=_hcvS,C=HCV_SZ/2,now=performance.now();
  const dt=Math.min(0.05,Math.max(0,(now-(player._hvT||now))/1000));player._hvT=now;
  if(player._lvSeen===undefined||player.level<player._lvSeen)player._lvSeen=player.level;
  if(player.level>player._lvSeen){player._lvSeen=player.level;player._lvlT=0.9;}
  if(player._lvlT>0)player._lvlT-=dt;
  if(player._hurtT>0)player._hurtT-=dt;
  const dashing=player.dashT>0;
  const want=(player.faceT>0)?(player.facing||0):(player.moving?(player.moveDir||0):(player.facing||0));
  if(player._fa===undefined)player._fa=want;
  {let da=want-player._fa;da=((da+Math.PI*3)%(Math.PI*2))-Math.PI;player._fa+=da*Math.min(1,dt*(dashing?40:20));}
  const st=(player.moving&&!dashing)?Math.sin(player.animT*1.3):0,amp=Math.abs(st);
  let sx=1+amp*0.05,sy=1-amp*0.035;
  if(player._hurtT>0){const k=player._hurtT/0.24;sx*=1-0.14*k;sy*=1+0.16*k;}
  if(player._lvlT>0.55){const k=(player._lvlT-0.55)/0.35;sx*=1+0.22*k;sy*=1+0.22*k;}
  if(dashing){sx*=1.14;sy*=0.88;}
  if(!player.moving&&!dashing){const br=Math.sin(now/520)*0.018;sx*=1+br;sy*=1+br;}
  const u=player.r/14;
  g.setTransform(S,0,0,S,0,0);g.clearRect(0,0,HCV_SZ,HCV_SZ);
  g.save();g.translate(C,C);g.rotate(player._fa);g.scale(sx,sy);
  paintHero(g,L,st,u,now/1000);
  g.restore();
  if(player._hurtT>0){g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.globalAlpha=Math.min(1,player._hurtT/0.12)*0.9;g.fillStyle='#ffffff';g.fillRect(0,0,_hcv.width,_hcv.height);g.restore();}
  /* dash afterimage: tinted copies of this pose along the dash path */
  const tr=player._trail||(player._trail=[]);
  if(dashing&&(!tr.length||Math.hypot(tr[tr.length-1].x-px,tr[tr.length-1].y-py)>9))tr.push({x:px,y:py,t:0.26});
  for(const p of tr)p.t-=dt;
  while(tr.length&&tr[0].t<=0)tr.shift();
  if(tr.length){
    _htx.setTransform(1,0,0,1,0,0);_htx.globalCompositeOperation='source-over';_htx.clearRect(0,0,_htv.width,_htv.height);
    _htx.drawImage(_hcv,0,0);_htx.globalCompositeOperation='source-in';_htx.fillStyle=L.trail;_htx.fillRect(0,0,_htv.width,_htv.height);
    ctx.save();ctx.globalCompositeOperation='lighter';
    for(const p of tr){ctx.globalAlpha=Math.max(0,p.t/0.26)*0.5;ctx.drawImage(_htv,p.x-C,p.y-C,HCV_SZ,HCV_SZ);}
    ctx.restore();
  }
  if(player._lvlT>0)drawLvlBurst(px,py,1-player._lvlT/0.9);
  let al=1;
  if(player.iframes>0&&!(player._hurtT>0)&&Math.floor(player.iframes*16)%2===0)al=0.55;
  const bob=(player.moving&&!dashing)?amp*2.4:Math.sin(now/430)*0.8;
  ctx.globalAlpha=al;ctx.drawImage(_hcv,px-C,py-C-bob,HCV_SZ,HCV_SZ);ctx.globalAlpha=1;
}
"""

i0, i1 = cut("  const him0=IMGS[player.heroImg||'hero'];", "  /* player hp bar */")
s = s[:i0] + "  drawHeroV(px,py);\n" + s[i1:]
rep("function drawPlayer(){\n", HERO_JS + "function drawPlayer(){\n")
# hurt flash + squash: mark the hit in hurtFx (called for every player hit)
rep("function hurtFx(){\n  spawnParticles(player.x,player.y,'#f87171',8,1);",
    "function hurtFx(){\n  player._hurtT=0.24;/*HERO-V2 hurt flash*/\n  spawnParticles(player.x,player.y,'#f87171',8,1);")
# a crisper contact shadow, sized to the new hero
rep("  drawShadow(px,py+13,player.moving?16:15,0.36);", "  drawShadow(px,py+11,player.moving?18:17,0.42);")

# 2. XP gems: cached faceted artwork, curved collection without changing XP values.
rep("      g.x+=(dx/d)*sp*dt;g.y+=(dy/d)*sp*dt;", r"""      const step=Math.min(d,sp*dt);
      const bend=Math.min(0.38,Math.max(0,(d-24)/180))*Math.sin(g.ph);
      g.x+=(dx/d-dy/d*bend)*step;g.y+=(dy/d+dx/d*bend)*step;""")
GEM_JS = r"""
  /* gems: cached faceted crystals, one blit per visible gem */
  for(const g of gems){
    if(!onScreen(g,20))continue;
    const bob=Math.sin(g.ph)*2, size=g.r*3.4;
    const tier=g.xp>=5?2:g.xp>=4?1:0;
    ctx.drawImage(heroGemSprite(tier),g.x-size/2,g.y-size/2+bob,size,size);
  }

"""
GEM_HELPER = r"""
const _heroGemSprites=[];
function heroGemSprite(tier){
  if(_heroGemSprites[tier])return _heroGemSprites[tier];
  const c=document.createElement('canvas');c.width=c.height=96;
  const g=c.getContext('2d');
  const p=[['#14643e','#35c976','#a5ffd1'],['#1559a1','#39bdf8','#c1f3ff'],['#7139a6','#c084fc','#f5ddff']][tier];
  const halo=g.createRadialGradient(48,48,8,48,48,46);
  halo.addColorStop(0,p[1]+'55');halo.addColorStop(1,p[1]+'00');
  g.fillStyle=halo;g.fillRect(0,0,96,96);
  g.fillStyle='rgba(0,0,0,.25)';g.beginPath();g.ellipse(48,74,19,6,0,0,Math.PI*2);g.fill();
  function face(col,pts){g.fillStyle=col;g.beginPath();pts.forEach((v,i)=>i?g.lineTo(...v):g.moveTo(...v));g.closePath();g.fill();}
  face(p[0],[[48,15],[69,39],[65,59],[48,76],[31,59],[27,39]]);
  face(p[1],[[48,15],[48,43],[27,39]]);
  face(p[2],[[48,15],[69,39],[48,43]]);
  face(p[1],[[27,39],[48,43],[48,76],[31,59]]);
  face(p[0],[[48,43],[69,39],[65,59],[48,76]]);
  face('#ffffffaa',[[48,19],[54,33],[48,40],[42,33]]);
  _heroGemSprites[tier]=c;return c;
}
"""
rep("function drawPlayer(){\n", GEM_HELPER + "function drawPlayer(){\n")
i0,i1=cut("  /* gems */\n  for(const g of gems){\n    if(!onScreen(g,20))continue;", "  /* pickups */")
s=s[:i0]+GEM_JS+s[i1:]

# 3. Weapon VFX: cached energy streaks, no changes to projectile physics.
WEAPON_HELPER = r"""
const _weaponStreaks={};
function weaponStreak(col){
  if(_weaponStreaks[col])return _weaponStreaks[col];
  const c=document.createElement('canvas');c.width=128;c.height=32;
  const g=c.getContext('2d'),grad=g.createLinearGradient(0,0,128,0);
  grad.addColorStop(0,col+'00');grad.addColorStop(.65,col+'99');grad.addColorStop(1,col);
  g.fillStyle=grad;g.beginPath();g.moveTo(0,16);g.quadraticCurveTo(90,0,124,10);
  g.quadraticCurveTo(132,16,124,22);g.quadraticCurveTo(90,32,0,16);g.fill();
  g.fillStyle='#ffffffdd';g.beginPath();g.moveTo(48,16);g.lineTo(119,12);
  g.lineTo(127,16);g.lineTo(119,20);g.closePath();g.fill();
  return _weaponStreaks[col]=c;
}
function drawWeaponStreak(p,col,len,width){
  ctx.save();ctx.translate(p.x,p.y);ctx.rotate(Math.atan2(p.vy,p.vx));
  ctx.drawImage(weaponStreak(col),-len,-width/2,len+5,width);ctx.restore();
}
"""
rep("function drawPlayer(){\n", WEAPON_HELPER+"function drawPlayer(){\n")
i0,i1=cut("    }else if(p.kind==='laser'){\n      ctx.strokeStyle=", "    }else if(p.kind==='rocket'){")
s=s[:i0]+"""    }else if(p.kind==='laser'){
      drawWeaponStreak(p,'#67e8f9',Math.max(18,Math.hypot(p.vx,p.vy)*0.035),12);
"""+s[i1:]
rep("      const fl=ctx.createLinearGradient(-26,0,0,0);", """      ctx.drawImage(weaponStreak('#fb923c'),-45,-8,39,16);
      const fl=ctx.createLinearGradient(-26,0,0,0);""")

open(path, 'w', encoding='utf-8').write(s)
print('30_heroes: applied (heroes and XP gems)')
