#!/usr/bin/env python3
"""70_weapons.py — Shotgun fires a real wide fan; Gatling (EVO) is a sweeping bullet stream instead of
one bullet every 0.85 s. Usage: python3 70_weapons.py path/to/index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'WPN-FAN' in s: raise SystemExit('70: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'70: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
rep("""      if(w.evo){
        const a=ba+(Math.random()-0.5)*0.12;
        projectiles.push({kind:'pellet',x:player.x,y:player.y,vx:Math.cos(a)*820,vy:Math.sin(a)*820,life:0.5,dmg:st.dmg*0.5,pierce:1,hit:[],r:4});
        spawnParticles(player.x+Math.cos(ba)*22,player.y+Math.sin(ba)*22,'#fdba74',2,0.5);
        sfx('pop');return true;
      }
      const n=3+(w.lvl>=2?2:0)+(w.lvl>=4?2:0);
      const spread=0.62,life=(w.lvl>=3?0.4:0.3);
      for(let i=0;i<n;i++){
        const a=ba+(i-(n-1)/2)*(spread/Math.max(1,n-1))*1.6+(Math.random()-0.5)*0.06;
        projectiles.push({kind:'pellet',x:player.x,y:player.y,vx:Math.cos(a)*(640+Math.random()*90),vy:Math.sin(a)*(640+Math.random()*90),life:life+Math.random()*0.08,dmg:st.dmg,pierce:0,hit:[],r:4.5});
      }""",
"""      if(w.evo){/*WPN-FAN Gatling: twin-barrel stream that sweeps across the target*/
        w._gt=(w._gt||0)+1;const sw=Math.sin(w._gt*0.35)*0.32;
        for(const side of [-1,1]){const a=ba+sw+(Math.random()-0.5)*0.08,ox=-Math.sin(ba)*6*side,oy=Math.cos(ba)*6*side;
          projectiles.push({kind:'pellet',x:player.x+ox,y:player.y+oy,vx:Math.cos(a)*900,vy:Math.sin(a)*900,life:0.55,dmg:st.dmg*0.42,pierce:2,hit:[],r:4.5});}
        player.facing=ba;player.faceT=0.3;
        spawnParticles(player.x+Math.cos(ba)*22,player.y+Math.sin(ba)*22,'#fdba74',1,0.5);
        shake=Math.max(shake,1.2);if(w._gt%3===0)sfx('pop');return true;
      }
      /*WPN-FAN: wide fan (100 deg, up to 135 deg), longer reach, pellets pierce from Lv.3*/
      const n=5+(w.lvl>=2?2:0)+(w.lvl>=4?2:0);
      const fan=(100+(w.lvl>=3?15:0)+(w.lvl>=4?20:0))*Math.PI/180,life=(w.lvl>=3?0.5:0.42);
      for(let i=0;i<n;i++){
        const a=ba+(i/(n-1)-0.5)*fan+(Math.random()-0.5)*0.05,sp=660+Math.random()*90;
        projectiles.push({kind:'pellet',x:player.x,y:player.y,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,life:life+Math.random()*0.08,dmg:st.dmg,pierce:w.lvl>=3?1:0,hit:[],r:5});
      }""")
rep("let c=WEAPONS[w.id].cd(w.lvl);","let c=(w.id==='shotgun'&&w.evo)?0.085:WEAPONS[w.id].cd(w.lvl);")
open(path,'w',encoding='utf-8').write(s); print('70_weapons: applied')
