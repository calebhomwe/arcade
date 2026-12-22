#!/usr/bin/env python3
"""9996 - PROPS-V1: 3D-rendered trees, rocks, cars and street furniture, sorted by depth with the crowd; no skulls or bones in the desert;
round sparks instead of squares; better barrel and jetpack signs. Needs assets/looks/scenery.webp. Usage: python3 9996_scenery.py index.html"""
import sys,os,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); here=os.path.dirname(os.path.abspath(__file__))
if 'PROPS-V1' in s: raise SystemExit('9996: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'9996: anchor {k}x (want {c}): {o[:90]!r}')
    s=s.replace(o,n)
js=open(here+'/parts/props.js',encoding='utf-8').read().replace('/*ATLAS*/{}/*END*/',open(here+'/parts/scenery_atlas.json').read().strip())
rep("const chunkCache=new Map();",js+"const chunkCache=new Map();")
def first(fn,code):
    global s
    m=re.search(r'function '+fn+r'\([^)]*\)\{',s)
    if not m: raise SystemExit('9996: no '+fn)
    s=s[:m.end()]+code+s[m.end():]
first('drawTree','if(PROPS.tree(g,x,y,s))return;'); first('drawTreeP','if(PROPS.tree(g,x,y,s,P))return;'); first('drawBushP','if(PROPS.bush(g,x,y,s,P))return;')
first('drawSnowBush',"if(PROPS.put(g,'snowbush',x,y+7*s,s*.75))return;"); first('drawRock','if(PROPS.rock(g,x,y,s))return;')
first('drawCrate',"{const q=hash2(x*1.9,y*2.7);if(PROPS.put(g,q<.5?'crate':q<.8?'boxes':'box',x,y+9*s,s*.86,q*9%1<.5))return;}")
first('drawBarrel',"{const q=hash2(x*1.9,y*2.7);if(PROPS.put(g,q<.55?'barrel':q<.8?'tires':'gas',x,y+8*s,s*.9))return;}")
first('drawCar','if(PROPS.car(g,x,y,rot))return;'); first('drawLamp',"if(PROPS.put(g,'lamp',x,y+5,.86)){if(lamps)lamps.push({x,y:y-60});return;}")
first('drawDumpster',"if(PROPS.put(g,'dumpster',x,y+14,.8,hash2(x,y)<.5))return;"); first('drawPlanter',"if(PROPS.put(g,'planter'+(v<.5?0:1),x,y+8*s,s*.86))return;")
first('drawPine',"if(PROPS.put(g,'pine'+(hash2(x*1.3,y*2.1)<.55?0:1),x,y+10*s,s*.86,hash2(y,x)<.5))return;"); first('drawPalm',"if(PROPS.two(g,'palm',x,y+8*s,s,.92))return;")
first('drawCactus',"if(PROPS.two(g,'cactus',x,y+8*s,s,.76))return;"); first('drawDeadTree',"if(PROPS.put(g,themeFor().id==='ember'?'dead1':'dead0',x,y+9*s,s*.94,hash2(y,x)<.5))return;")
first('drawHydrant',"if(PROPS.put(g,hash2(x*1.9,y*2.7)<.6?'hydrant':'stopsign',x,y+7,.88))return;"); first('drawBench',"if(PROPS.two(g,'bench',x,y+9*s,s,.82))return;")
first('drawUmbrella',"if(PROPS.put(g,'umb'+Math.floor(v*3)%3,x,y+10*s,s*.95))return;"); first('drawRuin',"if(PROPS.two(g,'ruin',x,y+9*s,s,1.05))return;")
first('drawIceCrystal',"if(PROPS.put(g,'ice',x,y+7*s,s*.72,hash2(y,x)<.5))return;"); first('drawObsidian',"if(PROPS.put(g,'obsidian',x,y+7*s,s*.72,hash2(y,x)<.5))return;")
first('drawLog',"if(PROPS.put(g,'log',x,y+6*s,s*.8))return;"); first('drawPumpkin',"if(PROPS.put(g,'pumpkin',x,y+7*s,s*.75,hash2(y,x)<.5))return;"); first('drawMushroom',"if(PROPS.put(g,'mushroom',x,y+6*s,s*.72,hash2(y,x)<.5))return;")
first('drawSandcastle',"if(PROPS.put(g,'castle',x,y+9*s,s*.8))return;"); first('drawFountain',"if(PROPS.ok){g.fillStyle='rgba(214,204,186,.9)';g.beginPath();g.ellipse(x,y+6*s,74*s,56*s,0,0,6.283);g.fill();g.strokeStyle='rgba(120,108,92,.35)';g.lineWidth=2;for(let i=0;i<16;i++){const a=i*.3927;g.beginPath();g.moveTo(x+Math.cos(a)*50*s,y+6*s+Math.sin(a)*37*s);g.lineTo(x+Math.cos(a)*74*s,y+6*s+Math.sin(a)*56*s);g.stroke();}g.beginPath();g.ellipse(x,y+6*s,74*s,56*s,0,0,6.283);g.stroke();if(PROPS.put(g,'fountain',x,y+26*s,s*.98))return;}")
rep("else if(r<0.56)drawBones(g,px2,py2);","else if(r<0.56)drawCrate(g,px2,py2,.9);")
rep("else if(r<0.82)drawSkullPile(g,px2,py2,0.8+v*0.5);","else if(r<0.82)drawPalm(g,px2,py2,0.75+v*0.35);")
rep("""  g.strokeStyle='#3c7a30';g.lineWidth=7;
  g.beginPath();g.roundRect?g.roundRect(x,y,w,h,18):g.rect(x,y,w,h);g.stroke();
  g.strokeStyle='rgba(255,255,255,0.16)';g.lineWidth=2;
  g.beginPath();g.roundRect?g.roundRect(x+2,y+1,w-4,h-4,16):g.rect(x+2,y+1,w-4,h-4);g.stroke();
""","""  /* a clipped hedge with gaps to walk through */
  const P=[];for(let q=12;q<w-8;q+=9)if(Math.abs(q-w/2)>24)P.push([x+q,y],[x+q,y+h]);for(let q=12;q<h-8;q+=9)if(Math.abs(q-h/2)>24)P.push([x,y+q],[x+w,y+q]);P.sort((a,b)=>a[1]-b[1]);
  for(const [dy,r,c] of [[5,8.4,'rgba(16,30,20,.26)'],[1,8,'#1d5a31'],[-3,7.4,'#2f8240'],[-6,5,'#5aab4a']]){g.fillStyle=c;g.beginPath();for(const [a,b] of P){const k=hash2(a*.7,b*.9)*1.6;g.moveTo(a+r+k,b+dy);g.arc(a,b+dy,r+k-.8,0,6.283);}g.fill();}
""")
# chunks remember their tall things
rep("  c.lamps=[];c.neons=[];\n","  c.lamps=[];c.neons=[];c._tall=[];PROPS.CS=CS;\n")
rep("  c.neons=c.neons.map(N=>","  c.tall=c._tall.map(o=>(o.x+=bx,o.y+=by,o));c._tall=null;\n  c.neons=c.neons.map(N=>")
rep("    window.visLamps=[];\n","    window.visLamps=[];PROPS.vis=[];\n")
rep("        if(ch.lamps)for(const L of ch.lamps)window.visLamps.push(L);","        if(ch.lamps)for(const L of ch.lamps)window.visLamps.push(L);\n        if(ch.tall)for(const o of ch.tall)if(o.x>cam.x-130&&o.x<cam.x+W+130&&o.y>cam.y-20&&o.y<cam.y+H+230)PROPS.vis.push(o);")
rep("  actors.push({isPlayer:true,y:player.y});\n","  actors.push({isPlayer:true,y:player.y+12});\n  if(PROPS.vis)for(const o of PROPS.vis)actors.push(o);\n")
rep("    else drawEnemy(a);\n","    else if(a.p)PROPS.draw(a);\n    else drawEnemy(a);\n")
rep("    if(TH.id==='jericho'){const g=t.getContext('2d');","    PROPS.bake(ch,t.getContext('2d'),plaza.x-180,plaza.y-120,5/6);\n    if(TH.id==='jericho'){const g=t.getContext('2d');")
rep("g.drawImage(ch,x*k,y*k,Z*k,Z*k,0,0,Z,Z);","g.drawImage(ch,x*k,y*k,Z*k,Z*k,0,0,Z,Z);PROPS.bake(ch,g,cx*CHUNK+x,cy*CHUNK+y,1);")
rep("if(!HOME.cv)HOME.build();},t);","if(!HOME.cv){HOME.build();PROPS.load();LOOK.warm();}},t);")
# the gold sheen used to slide right off the title and leave it empty
rep("background-position:-40% 0;-webkit-background-clip:text;background-clip:text;animation:titleSheen","background-position:-40% 0;background-color:#ffd23f;text-shadow:none;filter:drop-shadow(0 3px 0 #5a3502);-webkit-background-clip:text;background-clip:text;animation:titleSheen")
# sparks are round
rep("color:#fff;font-size:23px;display:none;align-items:center;","color:#fff;font:19px 'Luckiest Guy',cursive;-webkit-text-stroke:0;text-shadow:0 2px 0 rgba(40,10,80,.8);padding-top:3px;display:none;align-items:center;")
rep("      else ctx.fillRect(pt.x-2,pt.y-2,4,4);","      else{ctx.beginPath();ctx.arc(pt.x,pt.y,1.2+2.1*Math.min(1,pt.life*2),0,6.283);ctx.fill();}")
# barrel and jetpack: 3D pictures and proper lettering
rep("const disc=(x,y,r,color)=>{g.fillStyle=color;g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fill();};\n    for(const d of this.drums){","const disc=(x,y,r,color)=>{g.fillStyle=color;g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fill();},sign=(t,x,y,c)=>{const b=Math.sin(performance.now()/260)*2;g.font=\"15px 'Luckiest Guy',cursive\";g.lineJoin='round';g.lineWidth=4.5;g.strokeStyle='#1a1330';g.strokeText(t,x,y+b);g.fillStyle=c;g.fillText(t,x,y+b);};\n    for(const d of this.drums){")
rep("""        g.fillStyle='#371c25';g.fillRect(x-43,y+24,86,18);
        g.fillStyle='#ffef92';g.font='bold 11px sans-serif';g.fillText('TAP OR FIRE',x,y+33,80);
""","""        sign('SHOOT ME!',x,y-52,'#ffe27a');
""")
rep("      if(d.fuse!==null)disc(0,0,148,'rgba(255,115,20,.19)');\n","      if(d.fuse!==null)disc(0,0,148,'rgba(255,115,20,.19)');\n      if(PROPS.ok&&PROPS.A.drum){const q=d.fuse!==null?1+Math.sin(performance.now()/38)*.07:1,r=26+Math.sin(performance.now()/300)*2;g.strokeStyle='rgba(255,120,60,.55)';g.lineWidth=2.5;g.beginPath();g.ellipse(0,14,r,r*.46,0,0,6.283);g.stroke();PROPS.put(g,'drum',0,16,.92*q);if(d.fuse!==null&&Math.floor(performance.now()/70)%2){g.globalCompositeOperation='lighter';disc(0,-6,20,'rgba(255,190,90,.6)');g.globalCompositeOperation='source-over';}g.restore();continue;}\n")
rep("      for(const dx of [-10,4]){\n        g.fillStyle='#083b64';","      if(PROPS.ok&&PROPS.A.jet){PROPS.put(g,'jet',x,y+12+Math.sin(performance.now()/280)*3,1);sign('JETPACK',x,y-44,'#8ff4ff');continue;}\n      for(const dx of [-10,4]){\n        g.fillStyle='#083b64';")
open(path,'w',encoding='utf-8').write(s); print('9996: applied')
