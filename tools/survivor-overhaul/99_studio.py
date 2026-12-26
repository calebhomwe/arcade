#!/usr/bin/env python3
"""99_studio.py - Munesu's Studio: a building appears ~40 s into each run. Stand in the door to record a track and
come out with 25 s of music powers (rainbow sound beams, note spray, bass drops). Reusable after 90 s.
Usage: python3 99_studio.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'STUDIO-V1' in s: raise SystemExit('99: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'99: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
J=r"""/*STUDIO-V1: Munesu's Studio*/
const STUDIO={b:null,act:0,cd:0,enter:0,notes:[],noteT:0,bassT:0,beamT:0,beamA:0,
  tracks:['Bass Drop (Literally)','Too Loud For The Neighbours','Studio Session #47','Mixtape On Fire','Zombies Hate This Beat','Remix Of The Remix','Volume: Yes'],
  reset(){this.b=null;this.act=0;this.cd=0;this.enter=0;this.notes.length=0;},
  place(){const a=Math.random()*6.283;let x=player.x+Math.cos(a)*620,y=player.y+Math.sin(a)*620;x=Math.max(160,Math.min(WORLD.w-160,x));y=Math.max(160,Math.min(WORLD.h-160,y));
    this.b={x,y,w:150,h:118};addFloater(player.x,player.y-50,"MUNESU'S STUDIO IS OPEN!",'#f0abfc',1,16);},
  door(){return {x:this.b.x,y:this.b.y+this.b.h/2-6};},
  update(dt){
    if(!this.b){if(gameTime>=40&&state==='play')this.place();return;}
    this.cd=Math.max(0,this.cd-dt);
    const B=this.b;
    if(Math.abs(player.x-B.x)<B.w/2+player.r&&player.y>B.y-B.h/2-player.r&&player.y<B.y+B.h/2-14){/* walls: push out */
      const d=this.door();if(Math.abs(player.x-d.x)>30){player.y=B.y+B.h/2-14+player.r;}}
    const d=this.door(),near=Math.hypot(player.x-d.x,player.y-d.y)<44;
    if(near&&this.cd<=0&&this.act<=0){this.enter+=dt;if(this.enter>=1.2){this.enter=0;this.start();}}else this.enter=Math.max(0,this.enter-dt*2);
    if(this.act>0){this.act-=dt;this.powers(dt);}
    for(const n of this.notes){n.t+=dt;n.x+=n.vx*dt;n.y+=n.vy*dt;
      for(const e of enemies){if(e.hp<=0||n.hit.includes(e))continue;const dx=e.x-n.x,dy=e.y-n.y;if(dx*dx+dy*dy<(e.r+12)*(e.r+12)){dealDamage(e,n.dmg,n.x,n.y);n.hit.push(e);if(n.hit.length>=3){n.t=99;break;}}}}
    if(this.notes.length)this.notes=this.notes.filter(n=>n.t<1.4);
  },
  start(){this.act=25;this.cd=90;const tr=this.tracks[Math.floor(Math.random()*this.tracks.length)];
    whiteFlash=Math.max(whiteFlash,0.3);shake=Math.max(shake,8);sfx('win');warn("♪ MUNESU'S STUDIO ♪");
    addFloater(player.x,player.y-60,'NOW PLAYING: '+tr,'#f0abfc',1.2,16);
    if(typeof ANIME!=='undefined')ANIME.bigHit(player.x,player.y,'#f0abfc',1);
    spawnParticles(player.x,player.y,'#f0abfc',26,1.6,{sprite:'star',size:18});},
  powers(dt){const L=player.level||1;
    this.noteT-=dt;if(this.noteT<=0){this.noteT=0.11;const a=(this.beamA*1.7)+Math.random()*0.5;
      this.notes.push({x:player.x,y:player.y,vx:Math.cos(a)*330,vy:Math.sin(a)*330,t:0,dmg:12+L*2.5,hit:[],ch:Math.random()<0.5?'♪':'♫',col:'hsl('+Math.floor(Math.random()*360)+',95%,65%)'});}
    this.beamA+=dt*2.4;this.beamT-=dt;
    if(this.beamT<=0){this.beamT=0.15;for(let i=0;i<3;i++){const a=this.beamA+i*2.094,x1=player.x+Math.cos(a)*250,y1=player.y+Math.sin(a)*250;
      for(const e of enemies){if(e.hp>0&&distToSeg(e.x,e.y,player.x,player.y,x1,y1)<16+e.r)dealDamage(e,5+L*1.2,player.x,player.y);}}}
    this.bassT-=dt;if(this.bassT<=0){this.bassT=1.4;if(typeof ANIME!=='undefined'){ANIME.hitRing(player.x,player.y,170,20+L*4,55);ANIME.fx.push({k:'ring',x:player.x,y:player.y,t:0,dur:0.45,r:40,col:'#f0abfc'});}
      shake=Math.max(shake,4);sfx('boom');if(Math.random()<0.35)addFloater(player.x,player.y-46,'BASS DROP!','#f0abfc',0.6,15);}},
  draw(ctx){
    const B=this.b;if(!B)return;const now=performance.now()/1000,x=B.x-B.w/2,y=B.y-B.h/2;
    ctx.save();
    ctx.fillStyle='rgba(0,0,0,0.28)';ctx.beginPath();ctx.ellipse(B.x,B.y+B.h/2+4,B.w*0.58,16,0,0,6.283);ctx.fill();
    ctx.fillStyle='#2a1745';ctx.fillRect(x,y,B.w,B.h);ctx.fillStyle='#3b2163';ctx.fillRect(x,y,B.w,16);
    ctx.strokeStyle='#120a20';ctx.lineWidth=3;ctx.strokeRect(x,y,B.w,B.h);
    ctx.fillStyle='#120a20';ctx.fillRect(x+8,y-22,B.w-16,26);
    const glow=0.75+0.25*Math.sin(now*6);ctx.font="15px 'Luckiest Guy',cursive";ctx.textAlign='center';ctx.textBaseline='middle';
    ctx.fillStyle='rgba(240,171,252,'+glow+')';ctx.fillText("MUNESU'S STUDIO",B.x,y-8);
    for(const sx of [x+20,x+B.w-20]){const p=1+0.12*Math.max(0,Math.sin(now*(this.act>0?14:4)));ctx.fillStyle='#0b0612';ctx.fillRect(sx-14,y+30,28,40);
      ctx.fillStyle='#4b5563';ctx.beginPath();ctx.arc(sx,y+44,8*p,0,6.283);ctx.fill();ctx.beginPath();ctx.arc(sx,y+62,5*p,0,6.283);ctx.fill();}
    ctx.fillStyle='#111';ctx.beginPath();ctx.arc(B.x,y+44,16,0,6.283);ctx.fill();ctx.fillStyle='#f472b6';ctx.beginPath();ctx.arc(B.x,y+44,5,0,6.283);ctx.fill();
    ctx.strokeStyle='#333';ctx.lineWidth=1;ctx.beginPath();ctx.arc(B.x,y+44,11,now*3,now*3+2);ctx.stroke();
    const d=this.door();ctx.fillStyle=this.cd>0?'#3f3f46':'#f0abfc';ctx.fillRect(d.x-20,d.y-34,40,34);ctx.fillStyle='#1a0f2a';ctx.fillRect(d.x-16,d.y-30,32,30);
    ctx.font="bold 10px system-ui,sans-serif";ctx.fillStyle=this.cd>0?'#a1a1aa':'#fde68a';ctx.fillText(this.cd>0?'RECORDING… '+Math.ceil(this.cd)+'s':'♪ WALK IN ♪',B.x,d.y+12);
    if(this.enter>0){ctx.strokeStyle='#f0abfc';ctx.lineWidth=4;ctx.beginPath();ctx.arc(d.x,d.y-16,28,-Math.PI/2,-Math.PI/2+6.283*this.enter/1.2);ctx.stroke();}
    if(this.act>0){ctx.globalCompositeOperation='lighter';
      for(let i=0;i<3;i++){const a=this.beamA+i*2.094;ctx.save();ctx.translate(player.x,player.y);ctx.rotate(a);
        if(typeof ANIME!=='undefined')ctx.drawImage(ANIME.beamSpr(['#f472b6','#60a5fa','#facc15'][i]),0,-12,250,24);ctx.restore();}
      ctx.globalCompositeOperation='source-over';}
    ctx.font="bold 28px system-ui,sans-serif";ctx.lineWidth=3;ctx.strokeStyle="rgba(20,8,40,.7)";for(const n of this.notes){ctx.globalAlpha=Math.max(0,1-n.t/1.4);ctx.strokeText(n.ch,n.x,n.y);ctx.fillStyle=n.col;ctx.fillText(n.ch,n.x,n.y);}
    ctx.globalAlpha=1;ctx.restore();},
  drawScreen(){const B=this.b;if(!B||this.act>0)return;const sx=B.x-cam.x,sy=B.y-cam.y;if(sx>20&&sx<W-20&&sy>60&&sy<H-60)return;
    const a=Math.atan2(sy-H/2,sx-W/2),r=Math.min(W,H)*0.42,ax=W/2+Math.cos(a)*Math.min(W/2-30,r),ay=H/2+Math.sin(a)*Math.min(H/2-90,r*1.6);
    ctx.save();ctx.translate(ax,ay);ctx.fillStyle=this.cd>0?'rgba(161,161,170,.85)':'rgba(240,171,252,.95)';ctx.rotate(a);ctx.beginPath();ctx.moveTo(16,0);ctx.lineTo(-6,-10);ctx.lineTo(-6,10);ctx.closePath();ctx.fill();
    ctx.rotate(-a);ctx.font="bold 11px system-ui,sans-serif";ctx.textAlign='center';ctx.fillStyle='#fff';ctx.fillText('🎵 STUDIO',0,-16);ctx.restore();}
};
"""
rep("/*BOSSFIGHT-V1*/", J+"/*BOSSFIGHT-V1*/")
rep("BOSSF.update(dt);","BOSSF.update(dt);STUDIO.update(dt);")
rep("BOSSF.draw(ctx);","BOSSF.draw(ctx);STUDIO.draw(ctx);")
rep("DIR.draw();","DIR.draw();STUDIO.drawScreen();")
rep("REL.reset();","REL.reset();STUDIO.reset();")
open(path,'w',encoding='utf-8').write(s); print('99_studio: applied')
