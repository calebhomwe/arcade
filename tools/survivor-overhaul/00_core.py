#!/usr/bin/env python3
"""Core patch for Survivor Wave: chest pacing, skippable redesigned chest screen, auto-open option,
phone-only HUD/menu clean-up. Usage: python3 00_core.py path/to/index.html"""
import sys

path = sys.argv[1]
s = open(path, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        raise SystemExit(f'00_core: anchor found {n} times (want {count}): {old[:70]!r}')
    s = s.replace(old, new)


# ---------- 1. fewer chests: first elite, then every third elite; bosses always ----------
if 'CHEST-PACING' not in s: rep("""    for(let i=0;i<3;i++)pickups.push({kind:'coin',x:e.x+(Math.random()-0.5)*60,y:e.y+(Math.random()-0.5)*60,r:8,v:8});
    pickups.push({kind:'chest',x:e.x,y:e.y,r:14});""",
"""    for(let i=0;i<3;i++)pickups.push({kind:'coin',x:e.x+(Math.random()-0.5)*60,y:e.y+(Math.random()-0.5)*60,r:8,v:8});
    /*CHEST-PACING: a chest from the 1st elite, then every 3rd (about 9 a run with bosses, was about 17); the rest pay gold*/
    if(eliteCount===1||eliteCount%3===1)pickups.push({kind:'chest',x:e.x,y:e.y,r:14});
    else for(let i=0;i<3;i++)pickups.push({kind:'coin',x:e.x+(Math.random()-0.5)*70,y:e.y+(Math.random()-0.5)*70,r:8,v:10});""")

# ---------- 2. pickup: auto-open when the player asked for it (works with or without the CHEST-LOOPFIX hotfix) ----------
rep("""      }else if(pk.kind==='chest'){\n""",
"""      }else if(pk.kind==='chest'&&settings.autoChest){
        autoChest();
      }else if(pk.kind==='chest'){\n""")

# ---------- 2b. the chest loop fix (already live as a hotfix; added here if missing) ----------
if 'CHEST-LOOPFIX' not in s:
    rep("""        sfx('levelup');
        openChest();
        return;""", """        /*CHEST-LOOPFIX: drop the opened chest before leaving the loop*/
        sweep(pickups,p=>!p.dead);
        sfx('levelup');
        openChest();
        return;""")

# ---------- 3. chest screen logic ----------
i0 = s.index('function openChest(){')
i1 = s.index("  else state='play';\n};\n", i0) + len("  else state='play';\n};\n")
s = s[:i0] + r"""/*CHEST-V2: rarity, level pips, tap anywhere to open / collect, auto-open option*/
let chestN=0,chestShown=false,chestT=null,chestAt=0;
const CHEST_RAR={
  legend:{label:'LEGENDARY \u00b7 NEW WEAPON',c:'#ffd23f',g:'rgba(255,210,63,.55)'},
  epic:{label:'EPIC \u00b7 WEAPON UPGRADE',c:'#c084fc',g:'rgba(192,132,252,.5)'},
  rare:{label:'RARE \u00b7 PASSIVE',c:'#60a5fa',g:'rgba(96,165,250,.5)'},
  common:{label:'COMMON \u00b7 SUPPLIES',c:'#4ade80',g:'rgba(74,222,128,.45)'}
};
function chestIconHTML(r,sz){return r.iconK&&SKILL_URL[r.iconK]?'<img src="'+SKILL_URL[r.iconK]+'" alt="" style="width:'+sz+'px;height:'+sz+'px">':'<span style="font-size:'+Math.round(sz*0.7)+'px">'+(r.icon||'\ud83c\udf81')+'</span>';}
function openChest(){
  state='chest';chestN++;chestShown=false;
  {const tu=document.getElementById('tut');if(tu)tu.classList.add('hidden');}
  const ov=document.getElementById('chestOv');
  ov.className='chestOv';ov.style.removeProperty('--rc');ov.style.removeProperty('--rg');
  document.getElementById('chestSpin').classList.remove('hidden');
  ['chestRes','chestRar','chestName','chestPips','chestDesc','chestBtn','chestAuto'].forEach(id=>document.getElementById(id).classList.add('hidden'));
  document.getElementById('chestTag').textContent='CHEST '+chestN;
  document.getElementById('chestHint').textContent='Tap to open';
  showEl('chestOv');
  clearTimeout(chestT);chestT=setTimeout(revealChest,650);
}
function revealChest(){
  if(chestShown)return;
  chestShown=true;clearTimeout(chestT);chestAt=performance.now();
  const reward=chestReward();
  const R=CHEST_RAR[reward.rar||'rare'];
  const ov=document.getElementById('chestOv');
  ov.classList.add('open','r-'+(reward.rar||'rare'));
  ov.style.setProperty('--rc',R.c);ov.style.setProperty('--rg',R.g);
  document.getElementById('chestSpin').classList.add('hidden');
  const rEl=document.getElementById('chestRes');
  rEl.innerHTML=chestIconHTML(reward,104);
  document.getElementById('chestRar').textContent=R.label;
  document.getElementById('chestName').textContent=reward.name;
  document.getElementById('chestDesc').textContent=reward.desc;
  const pp=document.getElementById('chestPips');
  if(reward.lvl){let h='';for(let k=1;k<=(reward.max||5);k++)h+='<i class="'+(k<reward.lvl?'on':k===reward.lvl?'on new':'')+'"></i>';pp.innerHTML=h;pp.classList.remove('hidden');}
  ['chestRes','chestRar','chestName','chestDesc','chestBtn'].forEach(id=>document.getElementById(id).classList.remove('hidden'));
  if(!settings.autoChest)document.getElementById('chestAuto').classList.remove('hidden');
  document.getElementById('chestHint').textContent='Tap anywhere to collect';
  whiteFlash=Math.max(whiteFlash,0.15);
  shake=Math.max(shake,6);
  buzz(40);sfx('levelup');
}
function closeChest(){
  if(!chestShown)return;
  hideEl('chestOv');
  player.hp=Math.min(player.maxHp,player.hp+15);
  if(pendingLevelUps>0)showLevelUp();
  else state='play';
}
function autoChest(){
  chestN++;
  const r=chestReward(),R=CHEST_RAR[r.rar||'rare'];
  player.hp=Math.min(player.maxHp,player.hp+15);
  sfx('levelup');buzz(25);whiteFlash=Math.max(whiteFlash,0.06);
  spawnParticles(player.x,player.y,R.c,14,1.2);
  const t=document.getElementById('chestToast');if(!t)return;
  t.style.setProperty('--rc',R.c);
  t.innerHTML=chestIconHTML(r,30)+'<div><b>'+r.name+'</b><small>'+R.label+'</small></div>';
  t.classList.remove('show');void t.offsetWidth;t.classList.add('show');
  clearTimeout(t._h);t._h=setTimeout(()=>t.classList.remove('show'),2400);
}
function chestReward(){
  const pool=buildPool().filter(c=>c.t!=='heal'&&c.t!=='evo');
  if(pool.length===0){
    if(player.maxHp<1500)player.maxHp+=15;player.hp=Math.min(player.maxHp,player.hp+40);
    return {icon:'\ud83c\udf57',name:'Feast',desc:'+15 max HP, +40 HP restored',rar:'common'};
  }
  const c=pool[Math.floor(Math.random()*pool.length)];
  if(c.t==='w'){ownedWeapon(c.id).lvl++;const d=WEAPONS[c.id];const lv=ownedWeapon(c.id).lvl;return {icon:'',iconK:d.iconK,name:d.name+' Lv.'+lv,desc:d.lvlDesc(lv),rar:'epic',lvl:lv,max:5};}
  if(c.t==='nw'){player.weapons.push({id:c.id,lvl:1,evo:false,cd:0.3,orbA:Math.random()*6});const d=WEAPONS[c.id];return {icon:'',iconK:d.iconK,name:d.name,desc:'New weapon!',rar:'legend',lvl:1,max:5};}
  player.passives[c.id]=passiveLv(c.id)+1;
  const d=PASSIVES[c.id];
  if(c.id==='oyoroi'){player.maxHp+=25;player.hp=Math.min(player.maxHp,player.hp+25);}
  if(c.id==='weight'){player.maxHp+=20;player.hp=Math.min(player.maxHp,player.hp+20);}
  return {icon:'',iconK:d.iconK,name:d.name+' Lv.'+passiveLv(c.id),desc:d.desc,rar:'rare',lvl:passiveLv(c.id),max:5};
}
document.getElementById('chestOv').onclick=e=>{
  if(state!=='chest')return;
  if(!chestShown){revealChest();return;}
  if(performance.now()-chestAt>350)closeChest();
};
document.getElementById('chestBtn').onclick=e=>{e.stopPropagation();closeChest();};
document.getElementById('chestAuto').onclick=e=>{
  e.stopPropagation();
  settings.autoChest=true;saveSettings();
  closeChest();
  addFloater(player.x,player.y-40,'CHESTS AUTO-OPEN','#ffe9a3',1.4,14);
};
""" + s[i1:]

# ---------- 4. chest screen markup ----------
rep("""<div class="chestOv hidden" id="chestOv">
  <div class="box">
    <div class="spin" id="chestSpin">🎁</div>
    <div class="res hidden" id="chestRes">🗡️</div>
    <div class="rn hidden" id="chestName">Kunai</div>
    <div class="rd hidden" id="chestDesc"></div>
    <button class="btn hidden" id="chestBtn">Nice!</button>
  </div>
</div>""",
"""<div class="chestOv hidden" id="chestOv">
  <div class="cRays" aria-hidden="true"></div>
  <div class="box" id="chestBox">
    <div class="cTag" id="chestTag">CHEST 1</div>
    <div class="spin" id="chestSpin">🎁</div>
    <div class="res hidden" id="chestRes"></div>
    <div class="rk hidden" id="chestRar">RARE</div>
    <div class="rn hidden" id="chestName"></div>
    <div class="pips hidden" id="chestPips"></div>
    <div class="rd hidden" id="chestDesc"></div>
    <button class="btn hidden" id="chestBtn">COLLECT</button>
    <button class="cAuto hidden" id="chestAuto">⏭ Skip chest screens from now on</button>
  </div>
  <div class="cHint" id="chestHint">Tap to open</div>
</div>
<div id="chestToast" aria-live="polite"></div>""")

# ---------- 5. chest screen styles (override the old box) + phone menu clean-up ----------
rep(""".chestOv .btn{margin-top:14px;font-size:16px;padding:10px 34px}""",
""".chestOv .btn{margin-top:14px;font-size:16px;padding:10px 34px}
/*CHEST-V2*/
.chestOv{--rc:#ffd23f;--rg:rgba(255,210,63,.45);background:radial-gradient(ellipse at 50% 46%,rgba(30,38,72,.9),rgba(4,6,14,.94) 70%);overflow:hidden;cursor:pointer}
.chestOv .cRays{position:absolute;left:50%;top:46%;width:900px;height:900px;margin:-450px 0 0 -450px;pointer-events:none;opacity:.16;
  background:repeating-conic-gradient(from 0deg,var(--rc) 0deg 7deg,transparent 7deg 22deg);
  -webkit-mask:radial-gradient(circle,#000 0,rgba(0,0,0,.6) 30%,transparent 62%);mask:radial-gradient(circle,#000 0,rgba(0,0,0,.6) 30%,transparent 62%);
  animation:cRays 16s linear infinite;transition:opacity .4s}
.chestOv.open .cRays{opacity:.42}
@keyframes cRays{to{transform:rotate(360deg)}}
.chestOv .box{position:relative;width:min(340px,86vw);min-height:340px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:30px 22px 20px;border-radius:26px;border:3px solid var(--rc);
  background:linear-gradient(172deg,#26305a 0%,#151b38 55%,#0d1226 100%);
  box-shadow:0 0 0 6px rgba(0,0,0,.25),0 0 60px var(--rg),inset 0 2px 0 rgba(255,255,255,.12);transition:border-color .25s,box-shadow .25s}
.chestOv.open .box{animation:cPop .42s cubic-bezier(.2,1.6,.4,1)}
@keyframes cPop{0%{transform:scale(.86)}100%{transform:scale(1)}}
.chestOv .cTag{position:absolute;top:-15px;left:50%;transform:translateX(-50%);font-family:'Luckiest Guy',cursive;font-size:13px;letter-spacing:2px;color:#1a1204;
  background:var(--rc);padding:6px 16px 3px;border-radius:999px;box-shadow:0 3px 0 rgba(0,0,0,.35);white-space:nowrap}
.chestOv .spin{font-size:84px;line-height:1.1;animation:cShake .5s ease-in-out infinite;filter:drop-shadow(0 8px 14px rgba(0,0,0,.5))}
@keyframes cShake{0%,100%{transform:rotate(0) scale(1)}20%{transform:rotate(-9deg) scale(1.04)}40%{transform:rotate(8deg) scale(1.08)}60%{transform:rotate(-6deg) scale(1.1)}80%{transform:rotate(4deg) scale(1.04)}}
.chestOv .res{display:flex;align-items:center;justify-content:center;width:132px;height:132px;margin:2px auto 0;border-radius:30px;
  background:radial-gradient(circle at 50% 40%,rgba(255,255,255,.16),rgba(255,255,255,.03) 70%);box-shadow:inset 0 0 0 2px rgba(255,255,255,.08),0 0 40px var(--rg);
  animation:popIn .4s cubic-bezier(.2,1.6,.4,1),cFloat 2.4s ease-in-out .4s infinite}
.chestOv .res img{filter:drop-shadow(0 6px 10px rgba(0,0,0,.45))}
@keyframes cFloat{50%{transform:translateY(-5px)}}
.chestOv .rk{display:inline-block;margin-top:14px;font-family:'Luckiest Guy',cursive;font-size:12px;letter-spacing:2px;color:var(--rc);
  border:1.5px solid var(--rc);border-radius:999px;padding:5px 12px 2px;background:rgba(0,0,0,.28)}
.chestOv .rn{font-size:27px;color:#fff;margin-top:8px;-webkit-text-stroke:1px rgba(0,0,0,.35);text-shadow:0 3px 0 rgba(0,0,0,.35)}
.chestOv .pips{display:flex;gap:5px;justify-content:center;margin-top:8px}
.chestOv .pips i{width:22px;height:7px;border-radius:4px;background:rgba(255,255,255,.14)}
.chestOv .pips i.on{background:var(--rc);box-shadow:0 0 8px var(--rg)}
.chestOv .pips i.new{animation:cPip .7s ease-in-out infinite alternate}
@keyframes cPip{to{transform:scaleY(1.5);filter:brightness(1.4)}}
.chestOv .rd{font-size:14.5px;color:#c7d2e4;margin-top:8px;line-height:1.35}
.chestOv .btn{margin-top:18px;font-size:18px;padding:12px 44px 9px}
.chestOv .cAuto{display:block;margin:12px auto 0;background:none;border:0;color:#94a3b8;font:700 13px 'Baloo 2',system-ui,sans-serif;text-decoration:underline;text-underline-offset:3px;cursor:pointer;padding:6px}
.chestOv .cHint{position:relative;margin-top:18px;color:rgba(226,232,240,.6);font-weight:700;font-size:13px;letter-spacing:.5px;animation:cHint 1.6s ease-in-out infinite}
@keyframes cHint{50%{opacity:.35}}
#chestToast{position:fixed;top:23%;white-space:nowrap;left:50%;transform:translate(-50%,-12px);z-index:60;display:flex;align-items:center;gap:10px;
  padding:8px 16px 8px 10px;border-radius:16px;background:rgba(10,14,30,.92);border:2px solid var(--rc,#ffd23f);box-shadow:0 0 24px rgba(0,0,0,.5);
  opacity:0;pointer-events:none;transition:opacity .3s,transform .3s;color:#fff;max-width:88vw}
#chestToast.show{opacity:1;transform:translate(-50%,0)}
#chestToast b{display:block;font-family:'Luckiest Guy',cursive;font-weight:400;font-size:15px;letter-spacing:.5px}
#chestToast small{display:block;font-size:11px;font-weight:800;letter-spacing:1px;color:var(--rc,#ffd23f)}
@media (pointer:coarse){.ov .keys{display:none}}""")

# ---------- 6. settings: auto-open toggle ----------
rep("lowFx:false};", "lowFx:false,autoChest:false};")
rep("['lowFx','Low FX (performance)']];", "['lowFx','Low FX (performance)'],['autoChest','Auto-open chests']];")

# ---------- 7. phone tutorial text ----------
rep("tutShow('Move: drag / WASD • Dash: SPACE or ⚡');",
    "tutShow(TOUCH_UI?'Drag anywhere to move \u2022 Tap \u26a1 to dash':'Move: drag / WASD \u2022 Dash: SPACE or \u26a1');")

# ---------- 8. phone HUD: the side buttons already show turret/mortar cost; drop the duplicate pills ----------
rep("""  drawPill(10,130,118,20,'rgba(125,162,255,0.45)');
  ctx.fillStyle='#9db8ff';
  ctx.font='12px '+F1;
  ctx.fillText(TOUCH_UI?(td2.name||'TURRET')+' TURRET '+td2.cost+'g':'T:PLACE '+td2.cost+'g G:TYPE',69,144.5);""",
"""  ctx.font='12px '+F1;
  if(!TOUCH_UI){
  drawPill(10,130,118,20,'rgba(125,162,255,0.45)');
  ctx.fillStyle='#9db8ff';
  ctx.fillText('T:PLACE '+td2.cost+'g G:TYPE',69,144.5);
  }""")
i = s.index("drawPill(10,155,118,20,")
j = s.index("\n", s.index("ctx.fillText(mortarCd<=0?", i))
s = s[:i] + "if(!TOUCH_UI){" + s[i:j] + "}" + s[j:]
rep("if(mb)mb.classList.toggle('off',mortarCd>0||gold<60);",
    "if(mb){mb.classList.toggle('off',mortarCd>0||gold<60);const ms=mb.querySelector('small'),mt=mortarCd>0?Math.ceil(mortarCd)+'s':'60';if(ms&&ms.textContent!==mt)ms.textContent=mt;}")

# ---------- 9. phone start screen: one short line instead of the long blurb ----------
rep("</body>", """<script>/*CORE-MENU: short intro on phones*/try{if(matchMedia('(pointer:coarse)').matches){var _sb=document.querySelector('#start .sub');if(_sb)_sb.innerHTML='Survive 10 minutes. Level up, evolve your weapons, <b style="color:#ffd23f">beat the bosses</b>.';}}catch(e){}</script>
</body>""")

# ---------- 10. HD icons: menu / level-up / chest icons were 72 px bitmaps stretched to 104 px ----------
rep("if(Sz===72&&!SKILL_URL[key])SKILL_URL[key]=c.toDataURL();",
    "if(Sz===72&&!SKILL_URL[key]){/*CORE-HDICON*/const hc=iconCanvas(216);try{paintIcon(key,hc[1],216);SKILL_URL[key]=hc[0].toDataURL();}catch(_){SKILL_URL[key]=c.toDataURL();}}")

open(path, 'w', encoding='utf-8').write(s)
print('00_core: applied')
