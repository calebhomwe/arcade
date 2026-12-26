#!/usr/bin/env python3
"""99994 - MEMORY-V1, CLASH-V2, CONTRAST-V1 (24 Dec 2026).
The campaign froze after a map change: Safari counts every canvas against a fixed budget until it is emptied, the old map's ground tiles
stayed counted, a new tile then got no drawing context, the error left render() and the loop was never asked for again.
The tap meter never ended when it was full: the drain ran before the check for full.
Usage: python3 99994_fixes.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'MEMORY-V1' in s: raise SystemExit('99994: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'99994: anchor {k}x (want {c}): {o[:110]!r}')
    s=s.replace(o,n)
# ---------------------------------------------------------------- ground tiles are reused and emptied
rep("const chunkCache=new Map();","""const chunkCache=new Map();
/*MEMORY-V1: Safari counts every canvas until it is emptied, so tiles are reused and never just dropped*/
const chunkPool=[];
function freeCv(c){if(c&&c.getContext){c.width=0;c.height=0;}}
function retireChunk(c){if(!c||c.flat)return;if(chunkPool.length<4)chunkPool.push(c);else freeCv(c);}
function dropChunks(){for(const c of chunkCache.values())retireChunk(c);chunkCache.clear();}""")
s=s.replace("this.im=i;chunkCache.clear();","this.im=i;dropChunks();")
rep("{curThemeId=sig;chunkCache.clear();","{curThemeId=sig;dropChunks();")
rep("Math.floor(80e6/((CHUNK*cs)*(CHUNK*cs)*4))","Math.floor(60e6/((CHUNK*cs)*(CHUNK*cs)*4))")
rep("const k0=chunkCache.keys().next().value;chunkCache.delete(k0);}","const k0=chunkCache.keys().next().value;retireChunk(chunkCache.get(k0));chunkCache.delete(k0);}")
rep("  c=buildChunk(TH,cx,cy,CS);\n  chunkCache.set(key,c);","  c=buildChunk(TH,cx,cy,CS);\n  if(!c.flat)chunkCache.set(key,c);")
rep("""  const c=document.createElement('canvas');
  c.width=Math.round(CHUNK*CS);c.height=Math.round(CHUNK*CS);
  c.lamps=[];c.neons=[];c._tall=[];PROPS.CS=CS;
  const g=c.getContext('2d');
""","""  const c=chunkPool.pop()||document.createElement('canvas');
  c.width=Math.round(CHUNK*CS);c.height=Math.round(CHUNK*CS);
  c.lamps=[];c.neons=[];c._tall=[];c.tall=null;PROPS.CS=CS;
  let g=c.getContext('2d');
  if(!g){/* the phone is out of picture memory: hand back what we hold, try once more, else paint this square plain */
    while(chunkPool.length)freeCv(chunkPool.pop());for(const [k,o] of chunkCache){freeCv(o);chunkCache.delete(k);if(chunkCache.size<8)break;}
    g=c.getContext('2d');if(!g){freeCv(c);return {flat:true,lamps:[],neons:[],tall:[],width:0,height:0};}}
""")
rep("        const ch=getChunk(cxx,cyy);\n        ctx.drawImage(ch,","        const ch=getChunk(cxx,cyy);\n        if(ch.flat){ctx.fillStyle=TH0.g[1];ctx.fillRect(cxx*CHUNK,cyy*CHUNK,CHUNK+.8,CHUNK+.8);}else ctx.drawImage(ch,")
rep("    const ch=buildChunk(TH,cx,cy,1);\n    const t=document.createElement('canvas');t.width=300;t.height=200;\n    t.getContext('2d').drawImage(ch,","    const ch=buildChunk(TH,cx,cy,1);\n    const t=document.createElement('canvas');t.width=300;t.height=200;if(ch.flat||!t.getContext('2d'))return t;\n    t.getContext('2d').drawImage(ch,")
rep("g.save();g.scale(5/6,5/6);fortress(g,180,120);g.restore();}\n    if(_mapThumbs.size>=18)","g.save();g.scale(5/6,5/6);fortress(g,180,120);g.restore();}\n    retireChunk(ch);if(_mapThumbs.size>=18)")
rep("if(TH.id==='jericho')fortress(g,Z*.5,Z*.37);return c.toDataURL('image/jpeg',.88);","if(TH.id==='jericho')fortress(g,Z*.5,Z*.37);const u=c.toDataURL('image/jpeg',.88);freeCv(c);retireChunk(ch);return u;")
# ---------------------------------------------------------------- one bad frame may never stop the game
rep("""  update(dt*ARMY.slow());
  MIX.tick(dt);
  render();
  requestAnimationFrame(loop);
}""","""  requestAnimationFrame(loop);/* asked for first: an error in one frame must not end the game */
  try{update(dt*ARMY.slow());MIX.tick(dt);render();loopBad=0;}
  catch(e){loopBad++;if(loopBad<3)console.error('frame',e);cv.width=cv.width;resize();if(loopBad===2){dropChunks();while(chunkPool.length)freeCv(chunkPool.pop());}}
}
let loopBad=0;""")
# ---------------------------------------------------------------- the ground steps back, the fighters stand out
rep("  }finally{_thOverride=prevTH;}\n  /* lamps & neon","""    /*CONTRAST-V1: calmer, deeper ground under bright figures*/
    g.setTransform(1,0,0,1,0,0);const dk=TH.id==='neon'||TH.id==='ember';g.globalCompositeOperation='multiply';g.globalAlpha=dk?.28:.62;g.fillStyle=dk?'#a8a4c8':TH.id==='tundra'?'#7f92bd':'#8d88ab';g.fillRect(0,0,c.width,c.height);g.globalAlpha=1;g.globalCompositeOperation='source-over';
  }finally{_thOverride=prevTH;}
  /* lamps & neon""")
rep("function resize(){\n","function resize(){\n  cv.style.filter=lowFxNow?'':'contrast(1.1) saturate(1.16)';/*CONTRAST-V1*/\n")
# ---------------------------------------------------------------- beam clash: full means won
a=s.index("  reset(){this.b=null;},\n  can(b){return !this.b&&!b.clashed"); b=s.index("  draw(ctx){const b=this.b;if(!b)return;const x0=player.x,y0=player.y-8"); c0=s[a:b]
c1=c0.replace("reset(){this.b=null;}","reset(){this.b=null;this.full=0;}").replace("this.b=b;this.m=0.5;this.t=0;this.pre=0.7;","this.b=b;this.m=0.42;this.t=0;this.pre=0.7;this.full=0;this.hit=0;this.rip=[];")
c1=c1.replace("tap(){if(!this.b||this.pre>0)return;this.m=Math.min(1,this.m+0.06);","tap(){if(!this.b||this.pre>0||this.full>0)return;this.m=Math.min(1,this.m+0.09);this.hit=1;this.rip.push(performance.now());if(this.rip.length>6)this.rip.shift();if(this.m>=1){this.full=0.45;whiteFlash=Math.max(whiteFlash,0.3);shake=12;sfx('ult');buzz(60);return;}buzz(8);")
c1=c1.replace("this.t+=dt;this.m-=dt*(0.15+this.t*0.025);if(this.m>=1||this.m<=0||this.t>=5)this.end(this.m>=0.5);","this.hit=Math.max(0,this.hit-dt*7);if(this.full>0){this.full-=dt;this.m=1;if(this.full<=0){this.full=0;this.end(true);}return;}this.t+=dt;this.m-=dt*(0.10+this.t*0.02);if(this.m<=0||this.t>=5)this.end(this.m>=0.5);")
assert c1.count('this.full')>=8 and "0.09" in c1 and "this.hit=Math.max" in c1
s=s[:a]+c1+s[b:]
a=s.index("  hud(){document.body.classList.toggle('clash',!!this.b);if(!this.b)return;"); b=s.index("\n};\nwindow.addEventListener('pointerdown',e=>{if(CLASH.b)",a)
s=s[:a]+r"""  /*CLASH-V2: one meter, one big button, and a full meter ends it at once*/
  hud(){document.body.classList.toggle('clash',!!this.b);if(!this.b)return;const now=performance.now(),q=now/1000,wide=W>H,F="'Luckiest Guy',SVI,cursive",won=this.full>0,m=this.m,mw=Math.min(360,W*(wide?.46:.84)),x=(W-mw)/2,y=wide?H*.58:H*.62,bx=wide?W*.86:W/2,by=wide?H*.64:H*.79,R=wide?Math.min(62,H*.16):66;
    const T=(t,X,Y,z,c,lw)=>{ctx.font=z+'px '+F;ctx.lineWidth=lw||z*.2;ctx.strokeStyle='#0f1430';ctx.strokeText(t,X,Y,W*.94);ctx.fillStyle=c;ctx.fillText(t,X,Y,W*.94);};
    ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineJoin='round';
    const sh=ctx.createLinearGradient(0,y-120,0,H);sh.addColorStop(0,'rgba(8,10,30,0)');sh.addColorStop(.45,'rgba(8,10,30,.62)');sh.addColorStop(1,'rgba(8,10,30,.78)');ctx.fillStyle=sh;ctx.fillRect(0,y-120,W,H-y+120);
    if(this.pre>0){const k=1+this.pre*.9;ctx.translate(W/2,y-8);ctx.scale(k,k);T('BEAM CLASH!',0,0,42,'#ffd23f');ctx.restore();return;}
    T(won?'FULL POWER!':m<.25?'PUSH BACK!':'FILL THE BAR!',W/2,y-34,won?36:26,won?'#ffe27a':m<.25?'#ff8a8a':'#fff');
    /* the meter: you from the left, the boss from the right */
    const h=26;ctx.fillStyle='#0f1430';ctx.beginPath();ctx.roundRect(x-5,y-5,mw+10,h+10,18);ctx.fill();ctx.save();ctx.beginPath();ctx.roundRect(x,y,mw,h,13);ctx.clip();
    const r=ctx.createLinearGradient(0,y,0,y+h);r.addColorStop(0,'#ff7a7a');r.addColorStop(1,'#c42836');ctx.fillStyle=r;ctx.fillRect(x,y,mw,h);const u=ctx.createLinearGradient(0,y,0,y+h);if(won){u.addColorStop(0,'#fff3b0');u.addColorStop(1,'#ffb21f');}else{u.addColorStop(0,'#8fe3ff');u.addColorStop(1,'#1f86e8');}ctx.fillStyle=u;ctx.fillRect(x,y,mw*m,h);
    ctx.fillStyle='rgba(255,255,255,.28)';ctx.fillRect(x,y+3,mw,6);for(let i=1;i<5;i++){ctx.fillStyle='rgba(15,20,48,.35)';ctx.fillRect(x+mw*i/5-1,y,2,h);}ctx.restore();
    if(!won){const ex=x+mw*m;ctx.globalCompositeOperation='lighter';const g=ctx.createRadialGradient(ex,y+h/2,0,ex,y+h/2,30+this.hit*16);g.addColorStop(0,'rgba(255,255,255,.95)');g.addColorStop(.4,'rgba(160,225,255,.5)');g.addColorStop(1,'rgba(80,160,255,0)');ctx.fillStyle=g;ctx.fillRect(ex-50,y-34,100,h+68);ctx.globalCompositeOperation='source-over';}
    /* time left: a thin line under the meter */
    if(!won){ctx.fillStyle='rgba(255,255,255,.22)';ctx.fillRect(x+10,y+h+10,mw-20,3);ctx.fillStyle='#ffd23f';ctx.fillRect(x+10,y+h+10,(mw-20)*Math.max(0,1-this.t/5),3);}
    /* the button */
    if(!won){for(const t0 of this.rip){const a=(now-t0)/420;if(a<1){ctx.strokeStyle='rgba(143,227,255,'+(.8*(1-a)).toFixed(3)+')';ctx.lineWidth=6*(1-a)+1;ctx.beginPath();ctx.arc(bx,by,R*(1+a*.9),0,6.283);ctx.stroke();}}
      const k=(1+Math.sin(q*9)*.035)*(1-this.hit*.12);ctx.translate(bx,by);ctx.scale(k,k);ctx.fillStyle='#0f1430';ctx.beginPath();ctx.arc(0,5,R+8,0,6.283);ctx.fill();ctx.strokeStyle='rgba(255,255,255,.25)';ctx.lineWidth=7;ctx.beginPath();ctx.arc(0,0,R+2,0,6.283);ctx.stroke();ctx.strokeStyle='#8fe3ff';ctx.lineCap='round';ctx.beginPath();ctx.arc(0,0,R+2,-1.571,-1.571+6.283*m);ctx.stroke();
      const g=ctx.createLinearGradient(0,-R,0,R);g.addColorStop(0,'#ffe27a');g.addColorStop(1,'#f59a0b');ctx.fillStyle=g;ctx.beginPath();ctx.arc(0,0,R-5,0,6.283);ctx.fill();ctx.fillStyle='rgba(255,255,255,.35)';ctx.beginPath();ctx.ellipse(0,-R*.5,R*.6,R*.26,0,0,6.283);ctx.fill();T('TAP!',0,4,R*.62,'#fff',R*.13);}
    ctx.restore();}"""+s[b:]
rep("Tap as fast as you can. Win and the boss loses a quarter of its health.","Tap until the bar is full. Full means you win at once, and the boss loses a quarter of its health.")
open(path,'w',encoding='utf-8').write(s); print('99994: ok')
