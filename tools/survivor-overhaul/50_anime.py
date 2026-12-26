#!/usr/bin/env python3
"""50_anime.py — anime-style attacks for Survivor Wave (original names and designs):
Nova Beam, Ki Barrage, Flash Fist, Comet Orb, plus impact frames, speed lines and charge auras.
Apply to the live upgraded/survivor-wave/index.html (wave 1 already applied).
Usage: python3 50_anime.py path/to/index.html"""
import sys

path = sys.argv[1]
s = open(path, encoding='utf-8').read()
if 'ANIME-ATTACKS' in s:
    raise SystemExit('50_anime: already applied')


def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit(f'50_anime: anchor found {n} times: {old[:70]!r}')
    s = s.replace(old, new)


# ---------------- 1. weapon definitions ----------------
rep("const WEAPONS={\n", r"""const WEAPONS={
  /*ANIME-WEAPONS*/
  novabeam:{name:'Nova Beam',icon:'',iconK:'novabeam',color:'#60e0ff',passive:'battery',anime:true,
    evoName:'Supernova Beam',evoIcon:'🌠',
    lvlDesc:l=>l>=5?'MAX — EVO ready with Hi-Power Battery':(l===1?'Charges up, then fires a piercing energy beam':l===2?'+damage, longer beam':l===3?'+50% beam width':l===4?'Faster charge, +damage':'EVO at Lv.5 + Battery'),
    fire(w,st){const a=ANIME.aim(player.x,player.y,560);if(a===null)return false;ANIME.beam(w,st,a);return true;},
    cd:l=>Math.max(2.3,3.7-0.3*l)},
  kibarrage:{name:'Ki Barrage',icon:'',iconK:'kibarrage',color:'#ffd23f',passive:'shoes',anime:true,
    evoName:'Ki Storm',evoIcon:'💫',
    lvlDesc:l=>l>=5?'MAX — EVO ready with Lightning Shoes':(l===1?'Rapid-fire energy blasts at nearby enemies':l===2?'+2 blasts':l===3?'+damage & bigger bursts':l===4?'+3 blasts':'EVO at Lv.5 + Shoes'),
    fire(w,st){if(!nearestEnemy(player.x,player.y,520))return false;ANIME.barrage(w,st);return true;},
    cd:l=>Math.max(1.7,2.7-0.15*l)},
  flashfist:{name:'Flash Fist',icon:'',iconK:'flashfist',color:'#ff5d73',passive:'bracer',anime:true,
    evoName:'Thousand Fists',evoIcon:'👊',
    lvlDesc:l=>l>=5?'MAX — EVO ready with Exo-Bracer':(l===1?'A phantom clone blinks in and lands a shockwave punch':l===2?'+damage':l===3?'+shockwave size':l===4?'+1 strike':'EVO at Lv.5 + Bracer'),
    fire(w,st){const t=ANIME.cluster(player.x,player.y,430);if(!t)return false;ANIME.fist(w,st,t);return true;},
    cd:l=>Math.max(1.5,2.7-0.2*l)},
  cometorb:{name:'Comet Orb',icon:'',iconK:'cometorb',color:'#a78bfa',passive:'magnet',anime:true,
    evoName:'Galaxy Orb',evoIcon:'🌌',
    lvlDesc:l=>l>=5?'MAX — EVO ready with Magnet Glove':(l===1?'Gathers a giant energy orb overhead and hurls it':l===2?'+damage':l===3?'+20% blast radius':l===4?'Faster charge':'EVO at Lv.5 + Magnet'),
    fire(w,st){const t=ANIME.cluster(player.x,player.y,560);if(!t)return false;ANIME.comet(w,st,t);return true;},
    cd:l=>Math.max(5,8.2-0.6*l)},
""")

# ---------------- 2. damage + the ANIME module ----------------
rep("function weaponStats(w){\n  const base={dmg:10+ (w.lvl-1)*4, area:1+0.12*(player.passives.cube||0)};\n",
    r"""/*ANIME-ATTACKS: effects live in ANIME.fx; drawn in world space (ANIME.draw) and screen space (ANIME.drawScreen)*/
const ANIME={fx:[],impact:0,impactCD:0,speed:0,speedX:0,speedY:0,spr:{},
  rgba(h,a){const n=parseInt(h.slice(1),16);return 'rgba('+(n>>16&255)+','+(n>>8&255)+','+(n&255)+','+a+')';},
  glowSpr(col){let c=this.spr['g'+col];if(c)return c;c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d');
    const gr=g.createRadialGradient(64,64,0,64,64,64);gr.addColorStop(0,'rgba(255,255,255,1)');gr.addColorStop(0.2,this.rgba(col,0.95));gr.addColorStop(0.5,this.rgba(col,0.35));gr.addColorStop(1,this.rgba(col,0));
    g.fillStyle=gr;g.fillRect(0,0,128,128);return this.spr['g'+col]=c;},
  beamSpr(col){let c=this.spr['b'+col];if(c)return c;c=document.createElement('canvas');c.width=4;c.height=64;const g=c.getContext('2d');
    const gr=g.createLinearGradient(0,0,0,64);gr.addColorStop(0,this.rgba(col,0));gr.addColorStop(0.22,this.rgba(col,0.55));gr.addColorStop(0.4,this.rgba(col,1));gr.addColorStop(0.5,'rgba(255,255,255,1)');gr.addColorStop(0.6,this.rgba(col,1));gr.addColorStop(0.78,this.rgba(col,0.55));gr.addColorStop(1,this.rgba(col,0));
    g.fillStyle=gr;g.fillRect(0,0,4,64);return this.spr['b'+col]=c;},
  live(){const a=[];for(const e of enemies)if(e.hp>0&&onScreen(e,140))a.push(e);return a;},
  aim(x,y,R){const A=[];for(const e of enemies){if(e.hp<=0)continue;const dx=e.x-x,dy=e.y-y;if(dx*dx+dy*dy<R*R)A.push(Math.atan2(dy,dx));if(A.length>=90)break;}
    if(!A.length)return null;let best=A[0],bs=0;for(const a0 of A){let s=0;for(const a of A){const d=Math.abs(((a-a0)%(Math.PI*2)+Math.PI*3)%(Math.PI*2)-Math.PI);if(d<0.2)s++;}if(s>bs){bs=s;best=a0;}}return best;},
  cluster(x,y,R){const C=[];for(const e of enemies){if(e.hp<=0)continue;const dx=e.x-x,dy=e.y-y;if(dx*dx+dy*dy<R*R)C.push(e);if(C.length>=70)break;}
    if(!C.length)return null;let best=C[0],bs=-1;for(const a of C){let s=0;for(const b of C){const dx=a.x-b.x,dy=a.y-b.y;if(dx*dx+dy*dy<8100)s++;}if(a.isBoss||a.isElite)s+=3;if(s>bs){bs=s;best=a;}}return {x:best.x,y:best.y,e:best};},
  hitRing(x,y,r,dmg,kb){let n=0;for(const e of enemies){if(e.hp<=0)continue;const dx=e.x-x,dy=e.y-y,d=Math.hypot(dx,dy);if(d<r+e.r){dealDamage(e,dmg,x,y);n++;
    if(kb&&!e.isBoss){const k=kb*(1-d/(r+e.r+1));e.x+=dx/(d||1)*k;e.y+=dy/(d||1)*k;}}}return n;},
  bigHit(x,y,col,power){/* anime impact: freeze, shake, inverted frame, speed lines */
    hitStop=Math.max(hitStop,0.05+0.05*power);shake=Math.max(shake,8+8*power);
    if(settings.flash!==false&&this.impactCD<=0&&power>=1){this.impact=0.07;this.impactCD=1.4;}
    this.speed=Math.max(this.speed,0.32+0.2*power);this.speedX=x;this.speedY=y;
    this.fx.push({k:'ring',x,y,t:0,dur:0.45,r:30+40*power,col});this.fx.push({k:'burst',x,y,t:0,dur:0.22,r:60+50*power,col,rot:Math.random()*6});
    buzz(30+20*power);},
  beam(w,st,a){const L=(w.evo?720:480)+(w.lvl>=2?60:0);
    this.fx.push({k:'beam',a,a0:a,t:0,charge:w.lvl>=4?0.36:0.5,dur:w.evo?1.15:0.72,len:L,wid:(w.evo?44:22)*(w.lvl>=3?1.5:1)*st.area,dmg:st.dmg*(w.evo?1.5:1),tick:0,sweep:w.evo?0.55:0,col:w.evo?'#ffd23f':'#60e0ff',fired:false});
    sfx('whoosh');},
  barrage(w,st){const n=(w.evo?22:6)+(w.lvl>=2?2:0)+(w.lvl>=4?3:0);
    this.fx.push({k:'barrage',left:n,t:0,int:w.evo?0.032:0.055,dmg:st.dmg*(w.evo?1.2:1),r:(w.lvl>=3?40:30)*st.area,homing:!!w.evo,side:1});},
  fist(w,st,t){this.fx.push({k:'fist',sx:player.x,sy:player.y,tx:t.x,ty:t.y,t:0,left:(w.evo?5:1)+(w.lvl>=4?1:0),r:(w.lvl>=3?95:75)*st.area*(w.evo?1.2:1),dmg:st.dmg*(w.evo?1.3:1),hitDone:false});sfx('whoosh');},
  comet(w,st,t){this.fx.push({k:'comet',ph:'charge',t:0,charge:w.lvl>=4?0.75:1.05,x:player.x,y:player.y-96,tx:t.x,ty:t.y,tg:t.e,r:(w.evo?210:140)*(w.lvl>=3?1.2:1)*st.area,dmg:st.dmg*(w.evo?1.5:1),evo:!!w.evo,trail:[]});sfx('whoosh');},
  reset(){this.fx.length=0;this.impact=0;this.speed=0;this.impactCD=0;},
  update(dt){
    this.impact=Math.max(0,this.impact-dt);this.impactCD=Math.max(0,this.impactCD-dt);this.speed=Math.max(0,this.speed-dt);
    const add=[];
    for(const f of this.fx){
      f.t+=dt;
      if(f.k==='beam'){
        if(f.t<f.charge){if(Math.random()<0.5)spawnParticles(player.x+Math.cos(f.a)*24,player.y+Math.sin(f.a)*24,f.col,1,0.5);continue;}
        if(!f.fired){f.fired=true;sfx('boom');shake=Math.max(shake,7);this.speed=Math.max(this.speed,0.25);this.speedX=player.x;this.speedY=player.y;}
        const bt=f.t-f.charge;if(f.sweep)f.a=f.a0+Math.sin(bt/f.dur*Math.PI*2)*f.sweep;
        f.tick-=dt;if(f.tick<=0){f.tick=0.08;const x1=player.x+Math.cos(f.a)*f.len,y1=player.y+Math.sin(f.a)*f.len;
          for(const e of enemies){if(e.hp<=0)continue;if(distToSeg(e.x,e.y,player.x,player.y,x1,y1)<f.wid*0.8+e.r){dealDamage(e,f.dmg,player.x,player.y);if(Math.random()<0.3)spawnParticles(e.x,e.y,f.col,2,0.7,{sprite:'spark',size:14});}}}
        if(bt>=f.dur)f.dead=true;
      }else if(f.k==='barrage'){
        f.cd=(f.cd||0)-dt;
        while(f.cd<=0&&f.left>0){f.cd+=f.int;f.left--;f.side*=-1;
          const near=[];for(const e of enemies){if(e.hp<=0)continue;const d=Math.hypot(e.x-player.x,e.y-player.y);if(d<560)near.push([d,e]);if(near.length>40)break;}
          if(!near.length){f.left=0;break;}near.sort((a,b)=>a[0]-b[0]);const tg=near[Math.floor(Math.random()*Math.min(5,near.length))][1];
          const a=Math.atan2(tg.y-player.y,tg.x-player.x),ox=Math.cos(a+Math.PI/2)*12*f.side,oy=Math.sin(a+Math.PI/2)*12*f.side;
          const sp=f.homing?620:700;add.push({k:'ki',x:player.x+ox,y:player.y+oy,vx:Math.cos(a+(Math.random()-0.5)*0.12)*sp,vy:Math.sin(a+(Math.random()-0.5)*0.12)*sp,t:0,life:0.95,dmg:f.dmg,r:f.r,tg,homing:f.homing});
          if(Math.random()<0.5)sfx('tick');}
        if(f.left<=0)f.dead=true;
      }else if(f.k==='ki'){
        if(f.homing&&f.tg&&f.tg.hp>0){const a=Math.atan2(f.tg.y-f.y,f.tg.x-f.x),sp=Math.hypot(f.vx,f.vy),ca=Math.atan2(f.vy,f.vx);let d=((a-ca+Math.PI*3)%(Math.PI*2))-Math.PI;const na=ca+Math.max(-9*dt,Math.min(9*dt,d));f.vx=Math.cos(na)*sp;f.vy=Math.sin(na)*sp;}
        f.x+=f.vx*dt;f.y+=f.vy*dt;
        let boom=f.t>=f.life;
        if(!boom)for(const e of enemies){if(e.hp<=0)continue;const dx=e.x-f.x,dy=e.y-f.y;if(dx*dx+dy*dy<(e.r+8)*(e.r+8)){boom=true;break;}}
        if(boom){f.dead=true;this.hitRing(f.x,f.y,f.r,f.dmg,10);add.push({k:'pop',x:f.x,y:f.y,t:0,dur:0.22,r:f.r});spawnParticles(f.x,f.y,'#ffd23f',4,0.8,{sprite:'spark',size:14});}
      }else if(f.k==='fist'){
        const D=0.13;
        if(!f.hitDone&&f.t>=D){f.hitDone=true;const n=this.hitRing(f.tx,f.ty,f.r,f.dmg,46);this.bigHit(f.tx,f.ty,'#ff5d73',n>4?1:0.6);sfx('boom');addFloater(f.tx,f.ty-30,'BAM!','#ffe066',0.7,30);}
        if(f.t>=D+0.17){f.left--;if(f.left>0){const t=this.cluster(f.tx,f.ty,300);if(t){f.sx=f.tx;f.sy=f.ty;f.tx=t.x;f.ty=t.y;f.t=0;f.hitDone=false;continue;}}f.dead=true;}
      }else if(f.k==='comet'){
        if(f.ph==='charge'){f.x=player.x;f.y=player.y-96;if(f.tg&&f.tg.hp>0){f.tx=f.tg.x;f.ty=f.tg.y;}
          if(Math.random()<0.7){const a=Math.random()*6.283,d=220;add.push({k:'mote',x:f.x+Math.cos(a)*d,y:f.y+Math.sin(a)*d,ox:f.x,oy:f.y,t:0,dur:0.45,ref:f});}
          if(f.t>=f.charge){f.ph='fly';f.t=0;f.fx0=f.x;f.fy0=f.y;sfx('whoosh');}}
        else if(f.ph==='fly'){const u=Math.min(1,f.t/0.42);f.x=f.fx0+(f.tx-f.fx0)*u;f.y=f.fy0+(f.ty-f.fy0)*u-Math.sin(u*Math.PI)*70;f.trail.push([f.x,f.y]);if(f.trail.length>10)f.trail.shift();
          if(u>=1){f.ph='boom';f.t=0;this.hitRing(f.tx,f.ty,f.r,f.dmg,70);this.bigHit(f.tx,f.ty,'#a78bfa',1.6);sfx('boom');addFloater(f.tx,f.ty-40,'DOOM!','#e9d5ff',0.9,40);
            spawnParticles(f.tx,f.ty,'#c4b5fd',16,1.6,{sprite:'spark',size:20});if(f.evo)add.push({k:'vortex',x:f.tx,y:f.ty,t:0,dur:2.2,r:f.r*0.9,dmg:f.dmg*0.12,tick:0});}}
        else if(f.t>=0.5)f.dead=true;
      }else if(f.k==='vortex'){
        f.tick-=dt;for(const e of enemies){if(e.hp<=0||e.isBoss)continue;const dx=f.x-e.x,dy=f.y-e.y,d=Math.hypot(dx,dy);if(d<f.r*1.6&&d>8){e.x+=dx/d*150*dt;e.y+=dy/d*150*dt;}}
        if(f.tick<=0){f.tick=0.25;this.hitRing(f.x,f.y,f.r,f.dmg,0);}
        if(f.t>=f.dur)f.dead=true;
      }else if(f.t>=(f.dur||0.3))f.dead=true;
    }
    for(const a of add)this.fx.push(a);
    if(this.fx.length)this.fx=this.fx.filter(f=>!f.dead);
  },
  aura(ctx,x,y,col,k){const s=this.glowSpr(col),r=40+26*k+Math.sin(performance.now()/60)*4;ctx.globalAlpha=0.35+0.3*k;ctx.drawImage(s,x-r,y-r,r*2,r*2);
    ctx.globalAlpha=0.6*k;ctx.strokeStyle=col;ctx.lineWidth=2;for(let i=0;i<2;i++){const rr=(r*0.6)*(1-((performance.now()/400+i*0.5)%1)*0.6);ctx.beginPath();ctx.arc(x,y,rr,0,6.283);ctx.stroke();}ctx.globalAlpha=1;},
  draw(ctx){
    if(!this.fx.length)return;
    ctx.save();ctx.globalCompositeOperation='lighter';
    for(const f of this.fx){
      if(f.k==='beam'){
        const ca=Math.cos(f.a),sa=Math.sin(f.a),hx=player.x+ca*22,hy=player.y+sa*22;
        if(f.t<f.charge){const k=f.t/f.charge;this.aura(ctx,player.x,player.y,f.col,k);const s=this.glowSpr(f.col),r=6+f.wid*1.1*k;ctx.drawImage(s,hx-r,hy-r,r*2,r*2);
          ctx.strokeStyle=f.col;ctx.globalAlpha=0.7;ctx.lineWidth=1.5;for(let i=0;i<8;i++){const a=i*0.785+f.t*6,d=60*(1-k)+14;ctx.beginPath();ctx.moveTo(hx+Math.cos(a)*d,hy+Math.sin(a)*d);ctx.lineTo(hx+Math.cos(a)*(d+14),hy+Math.sin(a)*(d+14));ctx.stroke();}ctx.globalAlpha=1;continue;}
        const bt=f.t-f.charge,io=Math.min(1,bt/0.08)*Math.min(1,(f.dur-bt)/0.18),w=f.wid*io*(0.9+0.1*Math.sin(f.t*70));
        ctx.save();ctx.translate(hx,hy);ctx.rotate(f.a);
        ctx.drawImage(this.beamSpr(f.col),0,-w*1.6,f.len,w*3.2);ctx.drawImage(this.beamSpr('#ffffff'),0,-w*0.45,f.len,w*0.9);
        const g=this.glowSpr(f.col);ctx.drawImage(g,-w*2,-w*2,w*4,w*4);ctx.drawImage(g,f.len-w*1.6,-w*1.6,w*3.2,w*3.2);
        ctx.strokeStyle=this.rgba('#ffffff',0.5*io);ctx.lineWidth=2;for(let i=0;i<5;i++){const xx=((bt*900+i*f.len/5)%f.len);ctx.beginPath();ctx.ellipse(xx,0,6,w*1.25,0,0,6.283);ctx.stroke();}
        ctx.restore();
        this.aura(ctx,player.x,player.y,f.col,0.6*io);
      }else if(f.k==='ki'){const s=this.glowSpr('#ffd23f'),r=14;ctx.drawImage(s,f.x-r,f.y-r,r*2,r*2);ctx.globalAlpha=0.45;ctx.drawImage(s,f.x-f.vx*0.025-r*0.7,f.y-f.vy*0.025-r*0.7,r*1.4,r*1.4);ctx.globalAlpha=1;}
      else if(f.k==='pop'){const k=f.t/f.dur,s=this.glowSpr('#ffd23f'),r=f.r*(0.6+0.8*k);ctx.globalAlpha=1-k;ctx.drawImage(s,f.x-r,f.y-r,r*2,r*2);ctx.globalAlpha=1;}
      else if(f.k==='fist'){
        const u=Math.min(1,f.t/0.13),x=f.sx+(f.tx-f.sx)*u,y=f.sy+(f.ty-f.sy)*u,s=this.glowSpr('#ff5d73');
        if(!f.hitDone){ctx.save();ctx.translate(f.sx,f.sy);const a=Math.atan2(f.ty-f.sy,f.tx-f.sx),len=Math.hypot(f.tx-f.sx,f.ty-f.sy)*u;ctx.rotate(a);ctx.drawImage(this.beamSpr('#ff5d73'),0,-10,len,20);ctx.restore();
          for(let i=0;i<3;i++){const uu=Math.max(0,u-i*0.18),gx=f.sx+(f.tx-f.sx)*uu,gy=f.sy+(f.ty-f.sy)*uu;ctx.globalAlpha=0.7-i*0.2;ctx.drawImage(s,gx-18,gy-18,36,36);}ctx.globalAlpha=1;}
        else{const k=Math.min(1,(f.t-0.13)/0.17);ctx.globalAlpha=1-k;ctx.drawImage(s,f.tx-f.r*0.8,f.ty-f.r*0.8,f.r*1.6,f.r*1.6);ctx.globalAlpha=1;}
      }else if(f.k==='comet'){
        const R=f.ph==='charge'?8+(f.evo?60:44)*Math.min(1,f.t/f.charge):(f.evo?62:46);const s=this.glowSpr(f.evo?'#f0abfc':'#a78bfa');
        if(f.ph==='charge')this.aura(ctx,player.x,player.y,'#a78bfa',Math.min(1,f.t/f.charge));
        if(f.ph!=='boom'){for(let i=0;i<f.trail.length;i++){const p=f.trail[i],r=R*(0.3+0.7*i/f.trail.length);ctx.globalAlpha=0.08+0.5*i/f.trail.length;ctx.drawImage(s,p[0]-r,p[1]-r,r*2,r*2);}
          ctx.globalAlpha=1;ctx.drawImage(s,f.x-R*1.7,f.y-R*1.7,R*3.4,R*3.4);ctx.drawImage(this.glowSpr('#ffffff'),f.x-R*0.7,f.y-R*0.7,R*1.4,R*1.4);
          ctx.strokeStyle=this.rgba('#e9d5ff',0.7);ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(f.x,f.y,R*1.25,R*0.45,f.t*3,0,6.283);ctx.stroke();}
        else{const k=f.t/0.5,r=f.r*(0.7+0.6*k);ctx.globalAlpha=1-k;ctx.drawImage(s,f.tx-r,f.ty-r,r*2,r*2);ctx.globalAlpha=1;}
      }else if(f.k==='mote'){if(!f.ref||f.ref.ph!=='charge'){f.dead=true;continue;}const k=f.t/f.dur,x=f.x+(f.ref.x-f.x)*k*k,y=f.y+(f.ref.y-f.y)*k*k,s=this.glowSpr('#c4b5fd');ctx.globalAlpha=0.9;ctx.drawImage(s,x-7,y-7,14,14);ctx.globalAlpha=1;}
      else if(f.k==='vortex'){const k=f.t/f.dur,a=f.t*5;ctx.globalAlpha=0.55*(1-k*k);ctx.strokeStyle='#c084fc';ctx.lineWidth=5;for(let i=0;i<4;i++){ctx.beginPath();ctx.arc(f.x,f.y,f.r*(0.35+0.15*i),a+i*1.57,a+i*1.57+2.2);ctx.stroke();}
        const s=this.glowSpr('#7c3aed');ctx.drawImage(s,f.x-f.r*0.6,f.y-f.r*0.6,f.r*1.2,f.r*1.2);ctx.globalAlpha=1;}
      else if(f.k==='ring'){const k=f.t/f.dur;ctx.globalAlpha=1-k;ctx.strokeStyle=f.col;ctx.lineWidth=10*(1-k)+2;ctx.beginPath();ctx.arc(f.x,f.y,f.r+f.r*2.4*k,0,6.283);ctx.stroke();ctx.globalAlpha=1;}
      else if(f.k==='burst'){const k=f.t/f.dur;ctx.globalAlpha=1-k;ctx.fillStyle='#ffffff';ctx.beginPath();for(let i=0;i<12;i++){const a=f.rot+i*0.5236,r1=f.r*(0.35+0.25*k),r2=f.r*(i%2?0.9:1.35)*(0.6+0.6*k);
        ctx.moveTo(f.x+Math.cos(a-0.06)*r1,f.y+Math.sin(a-0.06)*r1);ctx.lineTo(f.x+Math.cos(a)*r2,f.y+Math.sin(a)*r2);ctx.lineTo(f.x+Math.cos(a+0.06)*r1,f.y+Math.sin(a+0.06)*r1);}ctx.fill();ctx.globalAlpha=1;}
    }
    ctx.restore();
  },
  drawScreen(ctx){
    if(this.speed>0){const k=Math.min(1,this.speed/0.3),cx=this.speedX-cam.x,cy=this.speedY-cam.y,R=Math.hypot(W,H);
      ctx.save();ctx.globalAlpha=0.5*k;ctx.fillStyle='#ffffff';ctx.beginPath();
      for(let i=0;i<30;i++){const a=Math.random()*6.283,r0=R*(0.28+Math.random()*0.18),w=0.006+Math.random()*0.01;
        ctx.moveTo(cx+Math.cos(a)*R,cy+Math.sin(a)*R);ctx.lineTo(cx+Math.cos(a-w)*r0,cy+Math.sin(a-w)*r0);ctx.lineTo(cx+Math.cos(a+w)*r0,cy+Math.sin(a+w)*r0);}
      ctx.fill();ctx.restore();}
    if(this.impact>0){ctx.save();ctx.globalCompositeOperation='difference';ctx.fillStyle='#ffffff';ctx.globalAlpha=0.9;ctx.fillRect(0,0,W,H);ctx.restore();}
  }
};
function weaponStats(w){
  const base={dmg:10+ (w.lvl-1)*4, area:1+0.12*(player.passives.cube||0)};
  if(w.id==='novabeam')base.dmg=6+(w.lvl-1)*2.6;
  if(w.id==='kibarrage')base.dmg=9+(w.lvl-1)*3.5;
  if(w.id==='flashfist')base.dmg=24+(w.lvl-1)*9;
  if(w.id==='cometorb')base.dmg=55+(w.lvl-1)*22;
""")

# ---------------- 3. hooks: update, draw, reset ----------------
rep("""      if(w.cd<=0){
        const ok=WEAPONS[w.id].fire(w,weaponStats(w));
        if(ok)w.cd=weaponCd(w);else w.cd=0.12;
      }
    }
  }
""", """      if(w.cd<=0){
        const ok=WEAPONS[w.id].fire(w,weaponStats(w));
        if(ok)w.cd=weaponCd(w);else w.cd=0.12;
      }
    }
  }
  ANIME.update(dt);/*ANIME-HOOK*/
""")
rep("  /* floaters */\n  ctx.textAlign='center';\n", "  ANIME.draw(ctx);/*ANIME-HOOK*/\n  /* floaters */\n  ctx.textAlign='center';\n")
rep("  ctx.globalAlpha=1;\n\n  ctx.restore();\n\n  /* bloom composite */",
    "  ctx.globalAlpha=1;\n\n  ctx.restore();\n  ANIME.drawScreen(ctx);/*ANIME-HOOK*/\n\n  /* bloom composite */")
rep("  shake=0;hitStop=0;redFlash=0;whiteFlash=0;", "  shake=0;hitStop=0;redFlash=0;whiteFlash=0;ANIME.reset();")

# ---------------- 4. icons ----------------
rep("  const F=(col)=>{g.fillStyle=col;g.fill();g.stroke();};\n  if(key==='kunai'){",
    r"""  const F=(col)=>{g.fillStyle=col;g.fill();g.stroke();};
  /*ANIME-ICONS*/
  if(key==='novabeam'){g.rotate(-0.45);g.beginPath();g.roundRect(-4*u,-6*u,26*u,12*u,6*u);F('#5fd8ff');g.beginPath();g.roundRect(-2*u,-2.5*u,24*u,5*u,2.5*u);g.fillStyle='#f0fdff';g.fill();
    g.beginPath();g.arc(-10*u,0,10*u,0,6.283);F('#a5f3fc');g.beginPath();g.arc(-10*u,0,4.5*u,0,6.283);g.fillStyle='#fff';g.fill();g.restore();return;}
  if(key==='kibarrage'){for(const [x,y,r] of [[-11,9,7.5],[2,-1,6.5],[13,-12,5.5]]){g.beginPath();g.arc(x*u,y*u,r*u,0,6.283);F('#ffd23f');g.beginPath();g.arc(x*u-r*0.25*u,y*u-r*0.25*u,r*0.42*u,0,6.283);g.fillStyle='#fffbe6';g.fill();}
    g.restore();return;}
  if(key==='flashfist'){g.beginPath();for(let i=0;i<10;i++){const a=i*0.628,r=(i%2?11:19)*u;g.lineTo(Math.cos(a)*r+4*u,Math.sin(a)*r-3*u);}g.closePath();F('#ff5d73');
    g.beginPath();g.roundRect(-13*u,-6*u,20*u,17*u,6*u);F('#ffcfb8');g.beginPath();g.moveTo(-6*u,-6*u);g.lineTo(-6*u,1*u);g.moveTo(0,-6*u);g.lineTo(0,1*u);g.stroke();g.restore();return;}
  if(key==='cometorb'){g.beginPath();g.moveTo(16*u,-16*u);g.lineTo(-2*u,-11*u);g.lineTo(5*u,-3*u);g.closePath();F('#c4b5fd');g.beginPath();g.arc(-4*u,5*u,14*u,0,6.283);F('#a78bfa');
    g.beginPath();g.arc(-8*u,1*u,5*u,0,6.283);g.fillStyle='#f5f3ff';g.fill();g.restore();return;}
  if(key==='kunai'){""")

open(path, 'w', encoding='utf-8').write(s)
print('50_anime: applied')
