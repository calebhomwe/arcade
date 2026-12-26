#!/usr/bin/env python3
"""15_spawn.py — start each run in a park plaza instead of the middle of the asphalt crossing.
Apply after 10_maps.py. Usage: python3 15_spawn.py path/to/index.html"""
import sys

path = sys.argv[1]
s = open(path, encoding='utf-8').read()


def rep(old, new):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit(f'15_spawn: anchor found {n} times: {old[:70]!r}')
    s = s.replace(old, new)


# Layouts 0-2 put a road through the world centre, so a phone view at the centre is all road.
# Spawn beside a guaranteed landmark in the park corner of the crossing instead.
rep("function buildRoads(ch){",
    """/*SPAWN-PLAZA*/
function spawnPlaza(){const L=(((typeof chapterSel!=='undefined'&&chapterSel)||player.chapter||1)-1)%4;return L===3?null:{x:WORLD.w/2+236,y:WORLD.h/2+266};}
function spawnPoint(){const P=spawnPlaza();return P?{x:P.x,y:P.y+96}:{x:WORLD.w/2,y:WORLD.h/2};}
function buildRoads(ch){""")
rep("    x:WORLD.w/2,y:WORLD.h/2,r:15,\n    speed:baseSpd,",
    "    x:spawnPoint().x,y:spawnPoint().y,r:15,\n    speed:baseSpd,")
rep("  const lmx=150+hash2(cx,cy*13)*(C-300),lmy=150+hash2(cx*7,cy)*(C-300);\n  let landmark=false;\n  if(pl<0.30&&!nearAnyRoad(bx+lmx,by+lmy,150)){",
    "  let lmx=150+hash2(cx,cy*13)*(C-300),lmy=150+hash2(cx*7,cy)*(C-300);\n  let landmark=false;\n"
    "  const SPF=spawnPlaza(),forced=!!SPF&&SPF.x>=bx&&SPF.x<bx+C&&SPF.y>=by&&SPF.y<by+C;\n"
    "  if(forced){lmx=SPF.x-bx;lmy=SPF.y-by;}\n"
    "  if(forced||(pl<0.30&&!nearAnyRoad(bx+lmx,by+lmy,150))){")
rep("      if(hash2(cx*3,cy*9)<0.5)drawFountain(g,lmx,lmy,1);",
    "      if(forced||hash2(cx*3,cy*9)<0.5)drawFountain(g,lmx,lmy,1);")

open(path, 'w', encoding='utf-8').write(s)
print('15_spawn: applied')
