#!/usr/bin/env python3
"""9997 - ARMY-V1: thirteen 3D units (gunner, sniper, mortar, frost, hospital, piggy bank, flame, tesla, rockets, tank, helicopter, submarine, jet),
a five-slot loadout, a build tray that slows time, and two upgrade paths per unit. Replaces the old round turrets.
Needs assets/looks/army.webp. Usage: python3 9997_army.py index.html"""
import sys,os
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); here=os.path.dirname(os.path.abspath(__file__))
if 'ARMY-V1' in s: raise SystemExit('9997: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'9997: anchor {k}x (want {c}): {o[:90]!r}')
    s=s.replace(o,n)
def cut(a,b,n):
    global s
    i=s.index(a); j=s.index(b,i); assert s.count(a)==1; s=s[:i]+n+s[j:]
js=open(here+'/parts/army.js',encoding='utf-8').read().replace('/*ATLAS*/{}/*END*/',open(here+'/parts/army_atlas.json').read().strip())
rep("let score=0;\nlet paused=false;",js+"let score=0;\nlet paused=false;")
# prices and reach
rep("(ty==='bank'?Math.pow(1.35,b):1)*(player.turrDisc||1));}","(ty==='bank'?Math.pow(1.35,b):ARMY.BIG[ty]?Math.pow(1.5,turrets.filter(t=>t.ty===ty).length):1)*(player.turrDisc||1));}")
rep("up(t){return Math.round(40*t.tier*Math.pow(1.1,t.tier-1));}","up(t){return Math.round(40*Math.sqrt(TURRETS[t.ty].cost/60)*t.tier*Math.pow(1.1,t.tier-1));}")
rep("range(t){return TURRETS[t.ty].range*Math.min(2,1+0.12*(t.tier-1));}","range(t){return TURRETS[t.ty].range*Math.min(2,1+(TURRETS[t.ty].range>300?.06:.10)*(t.tier-1))*ARMY.mods(t).R;}")
rep("pay(t){return 6+4*(t.tier-1);}","pay(t){return Math.round((6+4*(t.tier-1))*ARMY.mods(t).g);}")
rep("near(){let b=null,d=140*140;for(const t of turrets){const q=(t.x-player.x)**2+(t.y-player.y)**2;if(q<d){d=q;b=t;}}return b;}","near(){let b=null,d=140*140;for(const t of turrets){const q=((t.x-player.x)**2+(t.y-player.y)**2)*(t.ty==='tank'?2.6:1);if(q<d){d=q;b=t;}}return b;}")
# every unit runs and draws through ARMY
cut("  /* turrets */\n  for(const t of turrets){","  /* crowd separation","  for(const t of turrets)ARMY.tick(t,dt);\n  ARMY.update(dt);\n")
cut("  /* coin turrets */","  /* guardian drones */","  ARMY.air(ctx);\n\n")
rep("  story.draw(ctx);field.draw(ctx);\n","  story.draw(ctx);ARMY.ground(ctx);field.draw(ctx);\n")
rep("  if(PROPS.vis)for(const o of PROPS.vis)actors.push(o);\n","  if(PROPS.vis)for(const o of PROPS.vis)actors.push(o);\n  for(const t of turrets){if(t.ty==='heli'){if(t.fx!==undefined&&onScreen({x:t.fx,y:t.fy,r:20},110))actors.push({hl:t,y:t.fy+90});}else if(onScreen(t,120))actors.push({tw:t,y:t.y});}\n")
rep("    else if(a.p)PROPS.draw(a);\n","    else if(a.p)PROPS.draw(a);\n    else if(a.tw)ARMY.draw(a);\n    else if(a.hl)ARMY.chopper(a);\n")
# upgrading
cut("  let best=null,bd=140*140;\n  for(const t of turrets){","  if(!best){addFloater","  const best=TOW.near();\n")
rep("'STAND BY A TURRET'","'STAND BY A UNIT'")
rep("  const cost=TOW.up(best);\n  if(gold<cost)","  if(best.tier>=3&&best.tier<8&&!best.p&&!LAB.on){ARMY.choose(best);return;}\n  const cost=TOW.up(best);\n  if(gold<cost)")
cut("  if(best.tier===3||best.tier===6||best.tier===10)addFloater(best.x,best.y-54,","  sfx('merge');\n}\nfunction mortarStrike","  ARMY.up(best);\n")
rep("if(state!=='play'||!t||gold<TOW.up(t))return stop();","if(state!=='play'||!t||ARMY.ask||gold<TOW.up(t))return stop();")
rep("addFloater(player.x,player.y-30,def.name+' UP!','#93c5fd',1,15);","addFloater(player.x,player.y-40,ARMY.U[selTurret].n.toUpperCase()+'!','#93c5fd',1,16);")
rep("  turrets=[];pops=0;popMile=0;selTurret='dart';mortarCd=0;\n","  turrets=[];ARMY.reset();pops=0;popMile=0;selTurret=ARMY.load5[0];mortarCd=0;\n")
rep("decals=[];corpses=[];turrets=[];\n","decals=[];corpses=[];turrets=[];ARMY.reset();\n")
# buttons and keys
rep("document.getElementById('turBtn').onclick=()=>{ if(state==='play') placeTurret(); };","document.getElementById('turBtn').onclick=()=>ARMY.open();")
rep("if(document.getElementById('turBtn'))document.getElementById('turBtn').onclick=()=>placeTurret();\n","")
rep("  if(k==='t'&&state==='play')placeTurret();","  if(k==='t'&&state==='play')ARMY.open();\n  if(state==='play'&&k>='1'&&k<='5'&&EARN.has('tur'))ARMY.key(+k-1);")
rep("  const i=TORDER.indexOf(selTurret);\n  selTurret=TORDER[(i+1)%TORDER.length];","  const L5=ARMY.load5,i=L5.indexOf(selTurret);\n  selTurret=L5[(i+1)%L5.length];")
rep("'T:PLACE '+TOW.cost(selTurret)+'g G:TYPE'","'T: ARMY   1-5: BUILD'")
rep("  update(dt);\n  MIX.tick(dt);","  update(dt*ARMY.slow());\n  MIX.tick(dt);")
rep("const tk=TOW.cost(selTurret);tb.classList.toggle('off',gold<tk);if(tc&&tc.textContent!=String(tk))tc.textContent=tk;if(tb.firstChild.nodeValue!==TOW.ic[selTurret])tb.firstChild.nodeValue=TOW.ic[selTurret];","const tk=Math.min(...ARMY.load5.map(q=>TOW.cost(q)));tb.classList.toggle('off',gold<tk);if(tc&&tc.textContent!=='ARMY')tc.textContent='ARMY';if(tb.firstChild.nodeValue!=='\\ud83e\\ude96')tb.firstChild.nodeValue='\\ud83e\\ude96';")
rep("['tur','TOWERS UNLOCKED']","['tur','ARMY UNLOCKED']"); rep("['tur','TOWERS']","['tur','ARMY']"); rep("'TOWERS AT LEVEL '","'ARMY AT LEVEL '"); rep("'TOWERS SOLD +'","'ARMY SOLD +'")
rep("team:['t',1,'Rescue a friend'],","team:['t',1,'Rescue a friend'],army:['r',1,'Finish 1 run'],")
rep("A('Towers',TURRETS[ty].name,'Stand near it and tap \\u2b06 (or hold) to upgrade. No limit.',()=>{F();selTurret=ty;placeTurret();","A('Towers',TURRETS[ty].name,'Path 1 is on. Stand near it and tap \\u2b06 (or hold) to upgrade. Tier 8 has both paths.',()=>{F();selTurret=ty;placeTurret();if(turrets[0]){turrets[0].tier=3;turrets[0].p='a';if(ty==='jet')turrets[0].cd=.5;}")
# style prices: a won run pays thousands, so clothes should be worth saving for
i=s.index("  HAIR:{quiff:"); j=s.index("  SKIN:[",i); import re
s=s[:i]+re.sub(r"(\['[^']+',)(\d+)",lambda m:m[1]+str(int(m[2])*4),s[i:j])+s[j:]
rep("(own?'':'<em>'+T[k][1]+'</em>')","(own?'':'<em>'+T[k][1].toLocaleString()+'</em>')"); rep("'Unlock for '+c[1]+' gold':'Needs '+c[1]+' gold'","'Unlock for '+c[1].toLocaleString()+' gold':'Needs '+c[1].toLocaleString()+' gold'")
# home
rep("card.append(sty);","card.append(sty);const arm=el('button','hmSty hmArm','\\ud83e\\ude96 ARMY','hmArm');arm.onclick=()=>{arm.classList.remove('dot');ARMY.show();};card.append(arm);")
rep("    this.$('playBtn').textContent='\\u25b6 PLAY';","    {const a=this.$('hmArm');if(a){a.classList.toggle('hidden',!EARN.open('army'));a.classList.toggle('dot',ARMY.can());}}\n    this.$('playBtn').textContent='\\u25b6 PLAY';")
rep("HOME.build();PROPS.load();","HOME.build();PROPS.load();ARMY.load();")
rep("while(A.length>9)","while(A.length>13)")
rep("RETAIN.start();DIFF.start();LOOK.warm();","RETAIN.start();DIFF.start();LOOK.warm();for(const [a,b] of [['dart','cgun'],['sniper','csnipe']])if(ARMY.load5.includes(a))LOOK.sheet(b,'',true);")
css="""
  /*ARMY-V1*/
  .hmSty.hmArm{right:auto;left:10px}.hmSty.dot::after{content:'';position:absolute;right:-5px;top:-5px;width:14px;height:14px;border-radius:50%;background:#ff4d4d;border:2.5px solid #1a1330}
  #turCycle{display:none!important}#turBtn small{letter-spacing:.3px}
  #armyTray{position:fixed;left:50%;transform:translate(-50%,24px);bottom:calc(92px + env(safe-area-inset-bottom));width:min(430px,calc(100vw - 20px));z-index:12;background:linear-gradient(#22366ef2,#111b3cf2);border:2.5px solid #ffd23f;border-radius:20px;padding:8px 10px 11px;box-sizing:border-box;box-shadow:0 10px 30px rgba(0,0,0,.5);opacity:0;pointer-events:none;transition:opacity .13s,transform .13s;text-align:center;touch-action:manipulation}
  #armyTray.on{opacity:1;transform:translate(-50%,0);pointer-events:auto}
  .atH{display:flex;align-items:center;gap:10px;color:#fff;margin:0 0 6px 4px}.atH b{font:400 17px 'Luckiest Guy',cursive;color:#ffd23f;letter-spacing:.5px;padding-top:4px;flex:1;text-align:left}.atH span{font:800 13px system-ui;color:#ffe9a8}#atX{width:44px;height:40px;border:0;border-radius:12px;background:rgba(255,255,255,.12);color:#fff;font:800 17px system-ui}
  .atR{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}.atR button{position:relative;min-width:0;border:2px solid rgba(255,255,255,.18);border-radius:14px;background:linear-gradient(#4763b8,#2a3d7c);color:#fff;padding:0 2px 6px}.atR canvas,.arBox canvas{position:static!important;inset:auto!important;width:100%!important;height:auto!important;display:block}
  .atR i{display:block}.atR span{display:block;font:800 10.5px/1.1 system-ui;min-height:23px;display:flex;align-items:center;justify-content:center}.atR em{display:inline-block;font:400 14px 'Luckiest Guy',cursive;color:#1a1330;background:#ffd23f;border-radius:8px;padding:3px 8px 0;margin-top:2px}.atR .no{filter:saturate(.35) brightness(.72)}.atR .no em{background:#aab4c8}.atR button:active{transform:scale(.95)}
  .nope{animation:nope .3s}@keyframes nope{25%{transform:translateX(-5px)}75%{transform:translateX(5px)}}
  #armyTray.ask{border-color:#c084fc}.ask .atR{grid-template-columns:1fr 1fr}.ask .atR button{padding:12px 8px;min-height:92px}.ask .atR b{display:block;font:400 18px 'Luckiest Guy',cursive;color:#f0d9ff}.ask .atR span{font:700 13px/1.3 system-ui}.ask small{display:block;color:#c9d6f2;font:700 12px system-ui;margin-top:8px}
  @media(pointer:coarse){body:not(.inplay) #armyTray{display:none}}
  body.traying .sideBtn,body.traying .ultBtn,body.traying .dashBtn{visibility:hidden}
  #armyOv{padding:0;align-items:stretch;background:radial-gradient(120% 60% at 50% 10%,#2c4a94,#131c3a 62%,#0b1126)}#armyOv .stBox>p{margin:0 4px 8px;color:#c9d6f2;font:700 13px system-ui;text-align:left}
  .arS{display:grid;grid-template-columns:repeat(5,1fr);gap:7px;margin-bottom:8px}.arS button{aspect-ratio:1;border-radius:15px;border:2.5px solid #ffd23f;background:linear-gradient(#4a64b4,#2c4080);padding:0;color:#8fa3d8;font:800 24px system-ui;overflow:hidden}.arS button[data-k=""]{border:2.5px dashed rgba(255,255,255,.3);background:none}.arS .on{box-shadow:0 0 0 3px #fff}
  .arD{display:grid;grid-template-columns:104px 1fr;gap:4px 10px;align-items:center;background:rgba(8,14,34,.5);border-radius:16px;padding:8px 12px 12px 6px;margin-bottom:8px;text-align:left;color:#fff}.arD>div>b{font:400 19px 'Luckiest Guy',cursive;color:#ffd23f}.arD p{margin:1px 0 4px;font:600 13px/1.32 system-ui;color:#dbe4f8}.arD .arP{font-size:12px;color:#b8c5e6}.arD .arP b{color:#e2c4ff}.arD .btn{grid-column:1/3;justify-self:center;font-size:16px;padding:11px 30px 8px;min-height:44px}.arD .btn.no{filter:grayscale(1);opacity:.65}
  .arI{flex:1 1 auto;min-height:0;overflow-y:auto;-webkit-overflow-scrolling:touch;display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:max-content;gap:8px;padding:2px 2px 10px}.arI button{position:relative;border:2.5px solid transparent;border-radius:14px;background:linear-gradient(#33477f,#22315d);color:#fff;padding:0 2px 7px;overflow:hidden;min-width:0}.arI span{display:block;font:800 11.5px/1.15 system-ui}.arI small{display:block;font:600 11px system-ui;color:#a9b9dc}.arI .on{border-color:#fff}.arI .in{background:linear-gradient(#4a64b4,#2c4080);border-color:#ffd23f}.arI .in.on{border-color:#fff}.arI .lk canvas{filter:grayscale(.8) brightness(.75)}.arI em{position:absolute;right:4px;top:4px;font:800 11.5px system-ui;color:#1a1330;background:#ffd23f;border-radius:8px;padding:2px 6px}
  #arOk{align-self:center;font-size:20px;padding:13px 54px 9px;margin:8px 0 2px;flex:0 0 auto}
  @media(orientation:landscape) and (max-height:560px){#armyTray{bottom:12px}.arBox{display:grid!important;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);grid-template-rows:auto auto auto 1fr auto;gap:0 16px}.arBox .stH{grid-column:1}.arBox>p{grid-column:1}.arS{grid-column:1}.arD{grid-column:1;grid-row:4/6;align-self:start;overflow-y:auto;max-height:100%}.arI{grid-column:2;grid-row:1/5;grid-template-columns:repeat(5,1fr)}#arOk{grid-column:2;grid-row:5;padding:9px 40px 6px;font-size:16px;justify-self:center}}
"""
rep("  /*LOOKS-V1*/\n",css+"  /*LOOKS-V1*/\n")
open(path,'w',encoding='utf-8').write(s); print('9997: applied')
