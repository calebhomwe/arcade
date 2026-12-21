#!/usr/bin/env python3
"""98_gear.py - Survivor.io-style gear: 6 slots, 12 items, 6 rarities (Common..Legend), merge 3 identical -> next rarity,
loot after every run, stats applied at run start. Saved in localStorage 'survivorGear'. Usage: python3 98_gear.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'GEAR-V1' in s: raise SystemExit('98: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'98: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
JS=r"""/*GEAR-V1*/
const GEAR_RAR=[{n:'Common',c:'#9ca3af'},{n:'Good',c:'#4ade80'},{n:'Better',c:'#60a5fa'},{n:'Excellent',c:'#c084fc'},{n:'Epic',c:'#facc15'},{n:'Legend',c:'#f87171'}];
const GEAR_SLOTS=[['weapon','Weapon'],['armor','Armor'],['neck','Necklace'],['belt','Belt'],['gloves','Gloves'],['boots','Boots']];
const GEAR_ITEMS={
  blade:{slot:'weapon',icon:'🗡️',name:'Field Blade',st:{atk:0.06},leg:{atk:0.08},legTxt:'+8% more damage'},
  rifle:{slot:'weapon',icon:'🔫',name:'Pulse Rifle',st:{atk:0.04,crit:0.02},leg:{crit:0.05},legTxt:'+5% crit chance'},
  vest:{slot:'armor',icon:'🦺',name:'Patrol Vest',st:{hp:18},leg:{hp:40},legTxt:'+40 max HP'},
  plate:{slot:'armor',icon:'🛡️',name:'Riot Plate',st:{hp:12,arm:0.02},leg:{arm:0.06},legTxt:'-6% damage taken'},
  tag:{slot:'neck',icon:'🏷️',name:'Lucky Tag',st:{crit:0.02},leg:{crit:0.05},legTxt:'+5% crit chance'},
  charm:{slot:'neck',icon:'📿',name:'Hunter Charm',st:{atk:0.04},leg:{gold:0.15},legTxt:'+15% gold'},
  medbelt:{slot:'belt',icon:'🩹',name:'Medic Belt',st:{regen:0.25},leg:{regen:0.8},legTxt:'+0.8 HP regen/s'},
  utbelt:{slot:'belt',icon:'🎒',name:'Utility Belt',st:{hp:12},leg:{pick:40},legTxt:'+40 pickup range'},
  grips:{slot:'gloves',icon:'🧤',name:'Grip Gloves',st:{cdr:0.02},leg:{cdr:0.05},legTxt:'Attacks 5% faster'},
  fists:{slot:'gloves',icon:'🥊',name:'Power Fists',st:{atk:0.05},leg:{atk:0.06},legTxt:'+6% more damage'},
  sprint:{slot:'boots',icon:'👟',name:'Sprint Boots',st:{spd:0.025},leg:{spd:0.05},legTxt:'+5% move speed'},
  magboots:{slot:'boots',icon:'🧲',name:'Magnet Boots',st:{pick:12},leg:{pick:45},legTxt:'+45 pickup range'}
};
const GEAR_STAT_TXT={atk:v=>'+'+Math.round(v*100)+'% DMG',hp:v=>'+'+Math.round(v)+' HP',crit:v=>'+'+Math.round(v*100)+'% CRIT',arm:v=>'-'+Math.round(v*100)+'% DMG TAKEN',
  regen:v=>'+'+v.toFixed(1)+' HP/s',cdr:v=>'+'+Math.round(v*100)+'% ATK SPD',spd:v=>'+'+Math.round(v*100)+'% SPEED',pick:v=>'+'+Math.round(v)+' PICKUP',gold:v=>'+'+Math.round(v*100)+'% GOLD'};
const GEAR={inv:[],eq:{},nid:1,lastLoot:[],
  load(){try{const d=JSON.parse(localStorage.getItem('survivorGear')||'null');if(d&&Array.isArray(d.inv)){this.inv=d.inv.filter(g=>GEAR_ITEMS[g.it]);this.eq=d.eq||{};this.nid=d.nid||1;}}catch(e){}
    if(!this.inv.length){for(const it of ['blade','vest','sprint'])this.give(it,0);for(const g of this.inv)this.eq[GEAR_ITEMS[g.it].slot]=g.id;this.save();}},
  save(){try{localStorage.setItem('survivorGear',JSON.stringify({inv:this.inv,eq:this.eq,nid:this.nid}));}catch(e){}},
  give(it,r){const g={id:this.nid++,it,r};this.inv.push(g);return g;},
  byId(id){return this.inv.find(g=>g.id===id);},
  stats(g){const I=GEAR_ITEMS[g.it],o={},m=1+g.r*0.75;for(const k in I.st)o[k]=I.st[k]*m;if(g.r>=5)for(const k in I.leg)o[k]=(o[k]||0)+I.leg[k];return o;},
  total(){const t={};for(const sl in this.eq){const g=this.byId(this.eq[sl]);if(!g)continue;const st=this.stats(g);for(const k in st)t[k]=(t[k]||0)+st[k];}return t;},
  apply(){const t=this.total();
    if(t.atk)player.metaAtk*=1+t.atk; if(t.hp){player.maxHp+=Math.round(t.hp);player.hp=player.maxHp;}
    if(t.crit)player.metaCrit=(player.metaCrit||0)+t.crit; if(t.arm)player.metaArmor=Math.min(0.7,(player.metaArmor||0)+t.arm);
    if(t.regen)player.metaRegen=(player.metaRegen||0)+t.regen; if(t.spd){player.baseSpeed*=1+t.spd;player.speed=player.baseSpeed;}
    if(t.pick)player.gearPick=t.pick; else player.gearPick=0; if(t.gold)player.goldMul*=1+t.gold;
    player.gearCdr=Math.min(0.4,t.cdr||0);},
  roll(ch,win){const base=Math.min(4,Math.floor((ch-1)/3)),u=Math.random();let r=base;if(u<0.04)r+=2;else if(u<0.25)r+=1;else if(u>0.8&&r>0)r-=1;return Math.max(0,Math.min(win?5:4,r));},
  loot(win){const ch=player.chapter||1,n=Math.min(5,1+Math.floor(gameTime/150)+(win?2:0)),keys=Object.keys(GEAR_ITEMS),got=[];
    for(let i=0;i<n;i++)got.push(this.give(keys[Math.floor(Math.random()*keys.length)],this.roll(ch,win)));
    this.lastLoot=got;this.save();return got;},
  canMerge(g){return this.inv.filter(x=>x.it===g.it&&x.r===g.r).length>=3&&g.r<5;},
  merge(g){if(!this.canMerge(g))return null;const same=this.inv.filter(x=>x.it===g.it&&x.r===g.r);
    const eqIds=new Set(Object.values(this.eq));same.sort((a,b)=>(eqIds.has(b.id)?1:0)-(eqIds.has(a.id)?1:0));const use=same.slice(0,3),keep=use[0];
    for(const x of use.slice(1)){this.inv=this.inv.filter(y=>y.id!==x.id);for(const sl in this.eq)if(this.eq[sl]===x.id)delete this.eq[sl];}
    keep.r++;this.save();return keep;},
  mergeAll(){let n=0,go=true;while(go){go=false;for(const g of this.inv.slice().sort((a,b)=>a.r-b.r)){if(this.canMerge(g)){this.merge(g);n++;go=true;break;}}}return n;},
  equip(g){this.eq[GEAR_ITEMS[g.it].slot]=g.id;this.save();},
  cardHTML(g,small){const I=GEAR_ITEMS[g.it],R=GEAR_RAR[g.r];return '<div class="gCard'+(small?' sm':'')+'" style="--rc:'+R.c+'" data-id="'+g.id+'"><div class="gIc">'+I.icon+'</div>'+(small?'':'<div class="gNm">'+I.name+'</div>')+'<div class="gRr">'+R.n+'</div></div>';},
  render(sel){
    const t=this.total(),eqIds=new Set(Object.values(this.eq));
    document.getElementById('gearSlots').innerHTML=GEAR_SLOTS.map(([k,n])=>{const g=this.byId(this.eq[k]);return '<div class="gSlot"><div class="gSl">'+n+'</div>'+(g?this.cardHTML(g):'<div class="gEmpty">—</div>')+'</div>';}).join('');
    document.getElementById('gearTotal').textContent=Object.keys(t).length?Object.entries(t).map(([k,v])=>GEAR_STAT_TXT[k](v)).join(' · '):'No bonuses yet';
    const inv=this.inv.slice().sort((a,b)=>b.r-a.r||a.it.localeCompare(b.it));
    document.getElementById('gearInv').innerHTML=inv.map(g=>this.cardHTML(g,true).replace('class="gCard sm"','class="gCard sm'+(eqIds.has(g.id)?' on':'')+(sel===g.id?' sel':'')+(this.canMerge(g)?' mg':'')+'"')).join('');
    const d=document.getElementById('gearDetail'),g=sel&&this.byId(sel);
    if(g){const I=GEAR_ITEMS[g.it],R=GEAR_RAR[g.r],st=this.stats(g);
      d.innerHTML='<b style="color:'+R.c+'">'+R.n+' '+I.name+'</b><div>'+Object.entries(st).map(([k,v])=>GEAR_STAT_TXT[k](v)).join(' · ')+'</div><div class="gLeg'+(g.r>=5?' on':'')+'">Legend skill: '+I.legTxt+'</div>'+
        '<div class="gBtns"><button class="btn" id="gEq" style="font-size:14px;padding:9px 20px 7px">'+(eqIds.has(g.id)?'EQUIPPED':'EQUIP')+'</button>'+(this.canMerge(g)?'<button class="btn green" id="gMg" style="font-size:14px;padding:9px 20px 7px">MERGE 3 → '+GEAR_RAR[g.r+1].n.toUpperCase()+'</button>':'<span class="gHint">'+(g.r>=5?'Max rarity':'Merge 3 of these to upgrade ('+this.inv.filter(x=>x.it===g.it&&x.r===g.r).length+'/3)')+'</span>')+'</div>';
      document.getElementById('gEq').onclick=()=>{this.equip(g);sfx('tap');this.render(g.id);};
      const mb=document.getElementById('gMg');if(mb)mb.onclick=()=>{const k=this.merge(g);sfx('levelup');this.render(k&&k.id);};}
    else d.innerHTML='<span class="gHint">Tap an item to see it. Merge 3 identical items to raise their rarity.</span>';
    for(const el of document.querySelectorAll('#gearInv .gCard'))el.onclick=()=>{sfx('tick');this.render(+el.dataset.id);};
  },
  lootHTML(){return this.lastLoot.length?'<div class="gLoot"><div class="gLootT">GEAR FOUND</div><div class="gLootR">'+this.lastLoot.map(g=>this.cardHTML(g,true)).join('')+'</div></div>':'';}
};
GEAR.load();
"""
rep("function saveMeta(){", JS+"function saveMeta(){")
rep("  if(hero.regen)player.metaRegen=(player.metaRegen||0)+hero.regen;","  GEAR.apply();\n  if(hero.regen)player.metaRegen=(player.metaRegen||0)+hero.regen;")
rep("  player.pickupR=90+35*(player.passives.magnet||0);","  player.pickupR=90+35*(player.passives.magnet||0)+(player.gearPick||0);")
rep("  c*=REL.cdMul();","  c*=REL.cdMul();\n  c*=1-(player.gearCdr||0);")
# loot on game over / victory
rep("  document.getElementById('finGold').textContent=gEarn;","  document.getElementById('finGold').textContent=gEarn;\n  GEAR.loot(false);{const L=document.getElementById('finLoot');if(L)L.innerHTML=GEAR.lootHTML();const tu=document.getElementById('tut');if(tu)tu.classList.add('hidden');}")
rep("  document.getElementById('winGold').textContent=gEarn;","  document.getElementById('winGold').textContent=gEarn;\n  GEAR.loot(true);{const L=document.getElementById('winLoot');if(L)L.innerHTML=GEAR.lootHTML();const tu=document.getElementById('tut');if(tu)tu.classList.add('hidden');}")
rep('<div class="stat" style="color:#ffd23f">Gold earned: <i class="coin"></i> <b id="finGold">0</b></div>','<div class="stat" style="color:#ffd23f">Gold earned: <i class="coin"></i> <b id="finGold">0</b></div>\n  <div id="finLoot"></div>')
rep('<b id="winGold">0</b><span id="winGoldNote"></span></div>','<b id="winGold">0</b><span id="winGoldNote"></span></div>\n  <div id="winLoot"></div>')
# start-screen button + overlay
rep('    <button class="btn green" id="mapBtn" style="font-size:17px;padding:14px 30px 11px">🌎 MAP: AUTO</button>',
    '    <button class="btn green" id="mapBtn" style="font-size:17px;padding:14px 30px 11px">🌎 MAP: AUTO</button>\n    <button class="btn" id="gearBtn" style="font-size:17px;padding:14px 30px 11px">🛡️ GEAR</button>')
rep('<div class="shopOv hidden" id="mapsOv">','''<div class="shopOv hidden" id="gearOv">
  <style>
  #gearOv .shopBox{max-width:420px}
  #gearSlots{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:10px 0 6px}
  .gSlot{display:flex;flex-direction:column;align-items:center;gap:3px}.gSl{font-size:10px;font-weight:800;letter-spacing:1px;color:#93a4c3;text-transform:uppercase}
  .gCard{--rc:#9ca3af;width:100%;min-height:86px;border-radius:12px;border:2.5px solid var(--rc);background:linear-gradient(170deg,rgba(255,255,255,.08),rgba(0,0,0,.25)),#141d36;
    box-shadow:0 0 12px color-mix(in srgb,var(--rc) 35%,transparent),inset 0 2px 0 rgba(255,255,255,.08);display:flex;flex-direction:column;align-items:center;justify-content:center;padding:5px 3px;cursor:pointer;text-align:center}
  .gCard .gIc{font-size:30px;line-height:1.1}.gCard .gNm{font-size:10.5px;font-weight:800;color:#eef2f7;line-height:1.15}.gCard .gRr{font-size:9.5px;font-weight:900;color:var(--rc);letter-spacing:.5px;text-transform:uppercase}
  .gCard.sm{min-height:62px;width:62px}.gCard.sm .gIc{font-size:24px}.gCard.on{outline:2px solid #fff;outline-offset:1px}.gCard.sel{transform:translateY(-3px)}
  .gCard.mg::after{content:'MERGE';position:absolute;margin-top:-58px;margin-left:34px;font-size:8px;font-weight:900;background:#22c55e;color:#062;padding:1px 4px;border-radius:5px}
  .gEmpty{width:100%;min-height:86px;border-radius:12px;border:2px dashed #3d5387;display:flex;align-items:center;justify-content:center;color:#3d5387;font-size:22px}
  #gearTotal{font-size:11.5px;font-weight:800;color:#a3e635;margin:6px 0 10px;line-height:1.4}
  #gearInv{display:flex;flex-wrap:wrap;gap:7px;justify-content:center;max-height:180px;overflow-y:auto;padding:4px;margin-bottom:8px}
  #gearDetail{min-height:64px;font-size:12.5px;color:#dbe4f3;font-weight:700;line-height:1.45;margin-bottom:10px}
  .gLeg{color:#64748b;font-size:11.5px}.gLeg.on{color:#f87171}.gBtns{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:6px}.gHint{font-size:11.5px;color:#93a4c3}
  .gLoot{margin:8px 0}.gLootT{font-family:'Luckiest Guy',cursive;color:#ffd23f;letter-spacing:1px;font-size:15px}.gLootR{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin-top:6px}
  </style>
  <div class="shopBox">
    <h2>GEAR</h2>
    <div id="gearSlots"></div>
    <div id="gearTotal"></div>
    <div id="gearDetail"></div>
    <div id="gearInv"></div>
    <div class="gBtns"><button class="btn green" id="gearMergeAll" style="font-size:15px;padding:11px 24px 8px">⚡ MERGE ALL</button><button class="btn" id="gearBack" style="font-size:15px;padding:11px 30px 8px">BACK</button></div>
  </div>
</div>
<div class="shopOv hidden" id="mapsOv">''')
rep("document.getElementById('mapBtn').onclick=()=>{renderMaps();showEl('mapsOv');sfx('tick');};",
    "document.getElementById('mapBtn').onclick=()=>{renderMaps();showEl('mapsOv');sfx('tick');};\n"
    "document.getElementById('gearBtn').onclick=()=>{GEAR.render();showEl('gearOv');sfx('tick');};\n"
    "document.getElementById('gearBack').onclick=()=>{hideEl('gearOv');sfx('tap');};\n"
    "document.getElementById('gearMergeAll').onclick=()=>{const n=GEAR.mergeAll();sfx(n?'levelup':'tap');GEAR.render();};")
open(path,'w',encoding='utf-8').write(s); print('98_gear: applied')
