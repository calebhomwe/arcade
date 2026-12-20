#!/usr/bin/env python3
"""90_director.py - pacing Director (Left 4 Dead style build-up / peak / relax) for Survivor Wave.
- Cycles build-up -> peak (a wave event: ring closing in, line rush, or swarm block) -> relax (thin spawns + a gem shower).
- Cycles shorten as the run goes on. Peaks wait while a boss is alive.
- Hidden stress score (HP, recent damage, crowding) nudges spawn rate within 0.8x-1.3x and drops pity food.
- Add ?dir=1 to the URL to see a tuning readout.
Usage: python3 90_director.py path/to/index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'DIRECTOR-V1' in s: raise SystemExit('90: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'90: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
D=r"""/*DIRECTOR-V1*/
const DIR={phase:'build',t:0,cycle:0,stress:0,dmgWin:0,lowT:0,pityCD:0,dbg:/[?&]dir=1/.test(location.search),log:[],
  reset(){this.phase='build';this.t=0;this.cycle=0;this.stress=0;this.dmgWin=0;this.lowT=0;this.pityCD=0;this.log.length=0;},
  dur(){const c=this.cycle;return this.phase==='build'?Math.max(20,34-2.5*c):this.phase==='peak'?8:Math.max(5,8-0.4*c);},
  hurt(d){this.dmgWin+=d;},
  bossAlive(){for(const e of enemies)if(e.isBoss&&e.hp>0)return true;return false;},
  spawnMul(){/* >1 = slower spawns */
    let m=this.phase==='build'?1.35-0.5*Math.min(1,this.t/this.dur()):this.phase==='peak'?0.62:2.6;
    if(gameTime<25)m=1;
    const adj=Math.max(0.8,Math.min(1.3,1+(this.stress-0.45)*0.6));
    return m*adj;},
  update(dt){
    if(echoMode)return;
    this.dmgWin*=Math.pow(0.5,dt/4);
    let near=0;for(const e of enemies){if(e.hp>0&&Math.abs(e.x-player.x)<160&&Math.abs(e.y-player.y)<160)near++;}
    const hp=player.hp/Math.max(1,player.maxHp);
    const raw=0.5*(1-hp)+0.3*Math.min(1,this.dmgWin/(player.maxHp*0.35))+0.2*Math.min(1,near/30);
    this.stress+=(raw-this.stress)*Math.min(1,dt*1.5);
    /* pity food: low HP for a while and no food on the ground */
    this.pityCD=Math.max(0,this.pityCD-dt);
    if(hp<0.35){this.lowT+=dt;}else this.lowT=0;
    if(this.lowT>10&&this.pityCD<=0&&!pickups.some(p=>p.kind==='chicken')){const a=Math.random()*6.283;
      pickups.push({kind:'chicken',x:player.x+Math.cos(a)*140,y:player.y+Math.sin(a)*140,r:11});addFloater(player.x,player.y-40,'FOOD NEARBY','#86efac',0.8,13);this.pityCD=45;this.lowT=0;}
    if(gameTime<25)return;
    this.t+=dt;
    if(this.t<this.dur())return;
    this.t=0;
    if(this.phase==='build'){if(this.bossAlive()){this.t=this.dur()*0.6;return;}this.phase='peak';this.peakEvent();}
    else if(this.phase==='peak'){this.phase='relax';this.relax();}
    else{this.phase='build';this.cycle++;}
    if(this.dbg)this.log.push(Math.round(gameTime)+'s '+this.phase);
  },
  ring(n,type,R){for(let i=0;i<n;i++){const a=i/n*6.283;const e=makeEnemy(type);if(!e)continue;e.x=player.x+Math.cos(a)*R;e.y=player.y+Math.sin(a)*R;if(player.chHP){e.hp*=player.chHP;e.maxHp*=player.chHP;}enemies.push(e);}},
  peakEvent(){
    const c=this.cycle,kinds=['ring','line','block'],k=kinds[c%3],n=Math.min(70,18+c*6),t=gameTime>110&&Math.random()<0.4?'fast':'grunt';
    if(enemies.length>260)return;
    if(k==='ring'){this.ring(n,t,Math.max(W,H)*0.62);warn('SURROUNDED!');}
    else if(k==='line'){const a=Math.random()*6.283,ca=Math.cos(a),sa=Math.sin(a),R=Math.max(W,H)*0.6;
      for(let i=0;i<n;i++){const e=makeEnemy(t);if(!e)continue;const off=(i/(n-1)-0.5)*Math.max(W,H)*1.3;e.x=player.x+ca*R-sa*off;e.y=player.y+sa*R+ca*off;enemies.push(e);}warn('STAMPEDE!');}
    else{const a=Math.random()*6.283,R=Math.max(W,H)*0.6,bx=player.x+Math.cos(a)*R,by=player.y+Math.sin(a)*R;
      for(let i=0;i<n;i++){const e=makeEnemy(t);if(!e)continue;e.x=bx+(Math.random()-0.5)*160;e.y=by+(Math.random()-0.5)*160;enemies.push(e);}warn('SWARM INCOMING!');}
    sfx('buzz');shake=Math.max(shake,5);},
  relax(){/* breather: a little gem shower around the player */
    for(let i=0;i<6;i++){const a=Math.random()*6.283,d=80+Math.random()*160;if(typeof dropGem==='function')dropGem(player.x+Math.cos(a)*d,player.y+Math.sin(a)*d,3+Math.floor(this.cycle/2));}
    addFloater(player.x,player.y-46,'BREATHER','#a5f3fc',0.9,14);},
  draw(){if(!this.dbg)return;ctx.save();ctx.font='11px monospace';ctx.fillStyle='rgba(0,0,0,0.6)';ctx.fillRect(W-170,H-300,164,86);ctx.fillStyle='#fff';
    ctx.fillText('phase '+this.phase+' '+this.t.toFixed(1)+'/'+this.dur().toFixed(0),W-164,H-284);ctx.fillText('cycle '+this.cycle+' stress '+this.stress.toFixed(2),W-164,H-270);
    ctx.fillText('spawn x'+this.spawnMul().toFixed(2)+' enemies '+enemies.length,W-164,H-256);ctx.fillText((this.log.slice(-2).join(' | ')),W-164,H-242);ctx.restore();}
};
"""
rep("/*FORMS-V1*/", D+"/*FORMS-V1*/")
rep("\n  spawnT-=dt;\n  if(!echoMode&&spawnT<=0&&enemies.length<300){\n    spawnT=Math.max(0.18,1.05-gameTime*0.011);",
    "\n  DIR.update(dt);\n  spawnT-=dt;\n  if(!echoMode&&spawnT<=0&&enemies.length<300){\n    spawnT=Math.max(0.18,1.05-gameTime*0.011)*DIR.spawnMul();")
rep("FORM.reset();","FORM.reset();DIR.reset();")
rep("  FORM.afterHurt();","  DIR.hurt(dmg);FORM.afterHurt();")
rep("  ANIME.drawScreen(ctx);/*ANIME-HOOK*/","  ANIME.drawScreen(ctx);/*ANIME-HOOK*/DIR.draw();")
open(path,'w',encoding='utf-8').write(s); print('90_director: applied')
