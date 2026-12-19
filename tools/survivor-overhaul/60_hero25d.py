#!/usr/bin/env python3
"""60_hero25d.py — 2.5D hero (camera tilt, body height with a shaded side, lean, bigger) and
smoother movement (acceleration + glide). Usage: python3 60_hero25d.py path/to/index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'HERO-25D' in s: raise SystemExit('60: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'60: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
# movement: ease into full speed, glide to a stop
rep("""    player.x+=mx*player.speed*dt*(player.gustSlow||1);
    player.y+=my*player.speed*dt*(player.gustSlow||1);""",
"""    {/*HERO-25D smooth move*/const tx=mx*player.speed*(player.gustSlow||1),ty=my*player.speed*(player.gustSlow||1),k=Math.min(1,dt*13);
    player.mvx=(player.mvx||0)+(tx-(player.mvx||0))*k;player.mvy=(player.mvy||0)+(ty-(player.mvy||0))*k;
    player.x+=player.mvx*dt;player.y+=player.mvy*dt;}""")
rep("  if(player.slideX||player.slideY){ /*BFX-PATCH*/",
"""  if(!(ml>0)&&!(player.dashT>0)&&(player.mvx||player.mvy)){const k=Math.min(1,dt*16);player.mvx-=player.mvx*k;player.mvy-=player.mvy*k;
    player.x+=player.mvx*dt;player.y+=player.mvy*dt;if(Math.abs(player.mvx)+Math.abs(player.mvy)<6)player.mvx=player.mvy=0;}
  if(player.dashT>0){player.mvx=Math.cos(player.dashDir)*player.speed;player.mvy=Math.sin(player.dashDir)*player.speed;}
  if(player.slideX||player.slideY){ /*BFX-PATCH*/""")
# bigger hero
rep("  const u=player.r/14;\n  g.setTransform(S,0,0,S,0,0);g.clearRect(0,0,HCV_SZ,HCV_SZ);",
    "  const u=player.r/14*1.2;\n  g.setTransform(S,0,0,S,0,0);g.clearRect(0,0,HCV_SZ,HCV_SZ);")
# 2.5D draw: tilted camera, shaded body side, lifted figure, lean into motion
rep("  ctx.globalAlpha=al;ctx.drawImage(_hcv,px-C,py-C-bob,HCV_SZ,HCV_SZ);ctx.globalAlpha=1;\n}",
"""  /*HERO-25D: camera tilt + body height: a dark silhouette stack forms the figure's side, the lit top sits above it*/
  const TILT=0.88,HT=6,HH=HCV_SZ*TILT;
  if(!_hdv){_hdv=document.createElement('canvas');_hdx=_hdv.getContext('2d');}
  if(_hdv.width!==_hcv.width){_hdv.width=_hcv.width;_hdv.height=_hcv.height;}
  _hdx.setTransform(1,0,0,1,0,0);_hdx.globalCompositeOperation='source-over';_hdx.clearRect(0,0,_hdv.width,_hdv.height);
  _hdx.drawImage(_hcv,0,0);_hdx.globalCompositeOperation='source-atop';_hdx.fillStyle='rgba(12,10,30,0.5)';_hdx.fillRect(0,0,_hdv.width,_hdv.height);
  const sp=Math.hypot(player.mvx||0,player.mvy||0)/((player.baseSpeed||210)),lean=Math.min(1,sp)*3.2;
  const lx=Math.cos(player.moveDir||0)*lean,ly=Math.sin(player.moveDir||0)*lean*TILT;
  ctx.globalAlpha=al;
  ctx.globalAlpha=al*0.75;ctx.drawImage(_hdv,px-C+lx*0.5,py-C*TILT-HT+2.2-bob+ly*0.5,HCV_SZ,HH);ctx.globalAlpha=al;
  ctx.drawImage(_hcv,px-C+lx,py-C*TILT-HT-bob+ly,HCV_SZ,HH);
  ctx.globalAlpha=1;
}
let _hdv=null,_hdx=null;""")
# shadow sized for the bigger, lifted hero
rep("  drawShadow(px,py+11,player.moving?18:17,0.42);","  drawShadow(px,py+6,player.moving?21:20,0.4);")
open(path,'w',encoding='utf-8').write(s); print('60_hero25d: applied')
