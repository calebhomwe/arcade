#!/usr/bin/env python3
"""99992 - EQUIP-V1 and HUB-V1: gear levels, blueprints, merge steps, item skills, player level, rubies, treasures, trials and the five menu pages.
Art: assets/looks/gear.webp (parts/art3d/gear_icons.py, pack_gear.py). Usage: python3 99992_equipment.py index.html"""
import sys,os,re,json,math
path=sys.argv[1]; s=open(path,encoding='utf-8').read(); P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'parts')+'/'
if 'EQUIP-V1' in s: raise SystemExit('99992: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'99992: anchor {k}x (want {c}): {o[:110]!r}')
    s=s.replace(o,n)
rd=lambda f:open(P+f,encoding='utf-8').read()
atlas=json.load(open(P+'gear_atlas.json')); rows=math.ceil(len(atlas)/12)
# ---- items and rules
a=s.index('const GEAR_ITEMS={'); b=s.index('const GEAR_STAT_TXT='); s=s[:a]+rd('gear_items.js')+s[b:]
rep('\nGEAR.load();\n','\n'+rd('equip_core.js').replace('__ATLAS__',json.dumps(atlas,separators=(',',':'))).replace('__ROWS__',str(rows))+'HD.load();GEAR.load();\n')
# ---- weapon parts: a new kind of team item
rep("const TEAM_KINDS={pet:{n:'PETS',max:1},mate:{n:'SQUAD',max:2},tech:{n:'TECH',max:3}};","const TEAM_KINDS={pet:{n:'PETS',max:1},mate:{n:'SQUAD',max:2},tech:{n:'TECH',max:3},chip:{n:'PARTS',get max(){return HD.d.lv>=16?3:HD.d.lv>=8?2:1;}}};")
rep("desc:'Slows enemies that get near you',leg:'Also damages them'}\n};","desc:'Slows enemies that get near you',leg:'Also damages them'}\n};\nfor(const [i,w,ic,n,W] of [['c_kunai','kunai','t_scroll','Wind Scroll','Kunai'],['c_bolt','lightning','t_coil','Storm Coil','Lightning'],['c_field','forcefield','t_lens','Field Lens','ForceField'],['c_molo','molotov','t_drum','Fuel Drum','Molotov'],['c_guard','guardian','t_brain','Drone Brain','Guardian'],['c_rpg','rpg','t_fins','Rocket Fins','RPG'],['c_shot','shotgun','t_shells','Shell Box','Shotgun'],['c_nova','novabeam','t_cell','Nova Cell','Nova Beam']])TEAM_ITEMS[i]={k:'chip',w,icon:GI(ic,46),name:n,desc:W+' hits 15% harder',leg:W+' is 20% faster too'};")
rep("eq:{pet:[],mate:[],tech:[]},nid:1,tab:'pet'","eq:{pet:[],mate:[],tech:[],chip:[]},nid:1,tab:'pet'")
rep("ultcore:350,frost:300}","ultcore:350,frost:300,c_kunai:350,c_bolt:350,c_field:350,c_molo:350,c_guard:350,c_rpg:350,c_shot:350,c_nova:450}")
rep("    const k=TEAM_ITEMS[g.it].k;if(k==='tech'){const o=","    const k=TEAM_ITEMS[g.it].k;if(k==='chip'){const w=TEAM_ITEMS[g.it].w,o=GX.chip[w],d=.15*TEAM.mul(g.r);if(!o||o.d<d)GX.chip[w]={d,c:g.r>=5?.2:0};return;}if(k==='tech'){const o=")
rep("dmg(m){return (7+(player.level||1)*1.15)*m*(player.metaAtk||1);}","dmg(m){return (7+(player.level||1)*1.15)*m*(player.metaAtk||1)*(1+(GX.t.team||0));}")
rep("  open(){this.got=null;this.sel=0;this.render();showEl('teamOv');sfx('tick');}\n};","  open(k){sfx('tick');HUB.open('gear',{mate:'surv',tech:'tech',chip:'tech',pet:'pet'}[k||this.tab]||'pet');}\n};")
core=s.index('/*EQUIP-V1'); i=s.index('for(const id of TEAM.eq.tech)',core); s=s[:i]+s[i:].replace('for(const id of TEAM.eq.tech)','for(const id of TEAM.eq.chip)',1)
# ---- in the run
rep("player.weapons=[{id:hero.weapon,lvl:1,evo:false,cd:0.4,orbA:0}];","player.weapons=[{id:GX.first(hero.weapon),lvl:GX.lvl(),evo:false,cd:0.4,orbA:0}];TRI.cur=TRI.req;TRI.req=null;")
rep("if(marks>=1)player.passives[WEAPONS[hero.weapon].passive]=1;","if(marks>=1)player.passives[WEAPONS[player.weapons[0].id].passive]=1;")
rep("if(marks>=3)player.weapons[0].lvl=2;","if(marks>=3)player.weapons[0].lvl=Math.min(5,player.weapons[0].lvl+1);")
rep("  if(player.ultActive>0)base.dmg*=1.02;\n","  if(player.ultActive>0)base.dmg*=1.02;\n  base.dmg*=GX.wd(w.id);\n")
rep("  c*=1-(player.gearCdr||0);\n","  c*=1-(player.gearCdr||0);\n  c*=GX.wc(w.id);\n")
rep("let d=dmg*(crit?player.critMul:1);","let d=dmg*(crit?player.critMul:1);if(d<1e8){d*=GX.mul(e);if(crit)GX.crit(e);}")
rep("  if(SUIT.block())return;\n  if(LAB.on)","  if(SUIT.block())return;\n  if(GX.block())return;\n  if(LAB.on)")
rep("  REL.preDeath();\n  hurtFx();","  REL.preDeath();GX.save();\n  hurtFx();GX.hurt();")
rep("    bossCount++;\n    missionsProg('boss',1);","    bossCount++;GX.boss();\n    missionsProg('boss',1);")
rep("  amt*=REL.xpMul()*STYLE.xp()*RUN.xp();","  amt*=REL.xpMul()*STYLE.xp()*RUN.xp()*(1+(GX.t.xp||0));")
rep("        player.hp=Math.min(player.maxHp,player.hp+30);\n        addFloater(player.x,player.y-26,'+30 HP','#4ade80',1,16);","        {const h=Math.round(30*(1+(GX.t.food||0)));player.hp=Math.min(player.maxHp,player.hp+h);addFloater(player.x,player.y-26,'+'+h+' HP','#4ade80',1,16);}")
rep("  player.dashCd=3;\n","  player.dashCd=3*(1-(GX.t.dash||0));\n")
m=re.search(r'TEAM\.update\(dt\);',s); assert m and s.count('TEAM.update(dt);')==1; rep('TEAM.update(dt);','TEAM.update(dt);GX.update(dt);')
# ---- wins
rep("  if(bossCount>=2&&!cst.slay){cst.slay=1;chBonus+=60+30*cn;}","  if(bossCount>=2&&!cst.slay){cst.slay=1;chBonus+=60+30*cn;HD.d.ru+=20;const t=TREA.give(cn-1);HUB.note('SLAYER STAR! '+GI('ruby',20)+'20 '+GI(t[0],28)+t[1]);HD.save();}")
rep("  if(!cst.clr){cst.clr=1;chBonus+=80+40*cn;}","  if(!cst.clr){cst.clr=1;chBonus+=80+40*cn;HD.d.ru+=20;HUB.note('CHAPTER CLEARED! '+GI('ruby',20)+'20');HD.save();}")
rep("/* DAILY-PATCH-R2 */if(dailyActive&&!dailyDone){dailyDone=true;","/* DAILY-PATCH-R2 */if(TRI.cur)TRI.win();else if(dailyActive&&!dailyDone){dailyDone=true;")
rep("+(n?p.name+' Lv.1':'Clear 1 to start with '+p.name)\n    +(n>=3?' + '+w.name+' Lv.2':n?' · Clear 3 for '+w.name+' Lv.2':'');","+(n>=3?'starts with a passive and +1 weapon level':n?'starts with a passive':'clear 1 to start with a passive');")
rep(" GEAR.lootHTML=function(){return _h.call(this)+(TEAM.last.length?'<div class=\"gLoot\"><div class=\"gLootT\">TEAM FOUND</div><div class=\"gLootR\">'+TEAM.last.map(g=>TEAM.card(g,'sm')).join('')+'</div></div>':'');};}","}")
rep("return G.sort((a,b)=>b.p-a.p).slice(0,3);}","return G.sort((a,b)=>b.p-a.p).slice(0,win?2:3);}")
# ---- next-up buttons on the end screens lead to the new pages
rep("f:()=>{TEAM.tab=TEAM_ITEMS[m.it].k;TEAM.open();TEAM.sel=m.id;TEAM.render();}","f:()=>TEAM.open(TEAM_ITEMS[m.it].k)")
rep("f:()=>{GEAR.render(gm.id);showEl('gearOv');}","f:()=>HUB.open('gear','merge',gm.id)")
rep("    if(this.freeReady()&&EARN.open('team'))G.push({p:1.3,t:'Your free daily crate is waiting',b:'OPEN',f:()=>TEAM.open()});","    const bt=GEAR_SLOTS.map(x=>GEAR.better(x[0])).find(Boolean),ru=GEAR_SLOTS.map(x=>GEAR.on(x[0])).find(g=>GEAR.canUp(g));if(bt)G.push({p:1.45,t:(GEAR.inv.length<3&&GEAR_ITEMS[bt.it].w?'New weapon! Wear it to start with ':'Better gear: ')+(GEAR.inv.length<3&&GEAR_ITEMS[bt.it].w?WEAPONS[GEAR_ITEMS[bt.it].w].name:GEAR_ITEMS[bt.it].name),b:'WEAR',f:()=>HUB.open('gear')});else if(ru)G.push({p:1.1,t:'You can level up your '+GEAR_ITEMS[ru.it].name,b:'GEAR',f:()=>HUB.open('gear')});\n    if(this.freeReady()&&EARN.open('team'))G.push({p:1.3,t:'Your free daily crate is waiting',b:'OPEN',f:()=>HUB.open('shop')});")
rep("b:gold>=TEAM.COST?'OPEN':'',f:()=>TEAM.open()}","b:gold>=TEAM.COST?'OPEN':'',f:()=>HUB.open('shop')}")
rep("const two=GEAR.inv.find(g=>g.r<5&&","const two=GEAR.inv.find(g=>g.r<3&&")
rep("daily:['r',3,'Finish 3 runs']","chal:['r',1,'Finish 1 run'],daily:['r',3,'Finish 3 runs']")
rep("shop:'\\ud83d\\uded2 Armory'","shop:'\\ud83d\\uded2 Shop'")
# ---- home: new frame
a=s.index("const HOME={cv:null"); rep("const HOME={cv:null",rd('hub.js')+"const HOME={cv:null")
a=s.index("  build(){const st=this.$('start');st.classList.add('hm');"); b=s.index("    this.cv=this.$('hmCv');this.ui();",a)
s=s[:a]+r"""  build(){const st=this.$('start');st.classList.add('hm');const el=(t,c,h,id)=>{const e=document.createElement(t);if(c)e.className=c;if(h)e.innerHTML=h;if(id)e.id=id;return e;};
    const card=el('div','hmCard','<img id="hmMap" alt=""><div class="hmFade"></div><canvas id="hmCv" width="720" height="560" aria-hidden="true"></canvas><button class="hmA" id="hmL" aria-label="Previous chapter">\u2039</button><button class="hmA r" id="hmR" aria-label="Next chapter">\u203a</button><div class="hmT"><small id="hmN"></small><b id="hmM"></b><span id="hmS"></span></div>');
    const sty=el('button','hmSty','\ud83d\udc55 STYLE');sty.onclick=()=>LOOK.open(selectedHero);card.append(sty);const arm=el('button','hmSty hmArm','\ud83e\ude96 ARMY','hmArm');arm.onclick=()=>{arm.classList.remove('dot');ARMY.show();};card.append(arm);
    const keep=el('div','hidden');keep.append(document.querySelector('#start .goldChip'),document.querySelector('#start .patrolRow'),this.$('heroRow'));{const n=document.createElement('div');n.id='nextUnlock';keep.append(n);const o=document.querySelector('#start .actionSub #nextUnlock');if(o)o.remove();}
    const h1=st.querySelector('h1');st.prepend(h1,card,this.$('diffRow'),this.$('playBtn'),this.$('campBtn'));st.append(keep);const sp=this.$('spinBtn');if(sp)card.append(sp);HUB.build(st);EARN.home();
    this.$('hmL').onclick=()=>this.step(-1);this.$('hmR').onclick=()=>this.step(1);let x0=null;card.addEventListener('pointerdown',e=>{x0=e.clientX;});card.addEventListener('pointerup',e=>{if(x0!==null&&Math.abs(e.clientX-x0)>46)this.step(e.clientX<x0?1:-1);x0=null;});
"""+s[b:]
rep("if(state==='ready'&&!document.hidden&&!st.classList.contains('hidden'))this.paint();};loop();}","if(state==='ready'&&!document.hidden&&!st.classList.contains('hidden')){if(HUB.pg==='home')this.paint();else HUB.paint();}};loop();}")
a=s.index("  tab(k,b){const need={gear:'gear'"); b=s.index("  say(t){let m=this.$('hmMsg')",a); s=s[:a]+s[b:]
a=s.index("    for(const b of document.querySelectorAll('.hmNav button')){const k=b.dataset.k,o=k==='hero'"); b=s.index("},\n",a); s=s[:a]+"    HUB.nav();"+s[b:]
rep("if(!document.getElementById('teamOv').classList.contains('hidden'))TEAM.render();this.warm();","if(HUB.pg!=='home')HUB.draw();this.warm();")
rep("document.getElementById('gearBtn').onclick=()=>{GEAR.render();showEl('gearOv');sfx('tick');};","document.getElementById('gearBtn').onclick=()=>HUB.open('gear');")
rep("document.getElementById('gearMergeAll').onclick=()=>{const n=GEAR.mergeAll();sfx(n?'merge':'tap');GEAR.render();};","")
rep("document.getElementById('shopBtn').onclick=()=>{renderShop();showEl('shopOv');};","document.getElementById('shopBtn').onclick=()=>HUB.open('shop');")
# starting a run from a page goes back to Battle next time
rep("function startGame(){\n","function startGame(){\n  if(HUB.pg!=='home'&&HOME.cv){HUB.pg='home';HUB.sub='';HUB.shut();document.getElementById('hbPg').classList.add('hidden');document.body.classList.remove('pgOn');}document.body.classList.remove('hub');\n")
# ---- twelve chapters, nine maps: Wild Streets was never used and four maps came up twice in a row
rep("  if(ch===1)return THEME_BY_ID.jericho;\n  if(ch===2)return THEME_BY_ID.elah;\n  return THEMES[Math.max(0,Math.min(THEMES.length-1,Math.floor(((ch||1)-1)*7/12)))];}","  return THEME_BY_ID[['jericho','elah','streets','autumn','desert','coast','tundra','neon','ember','autumn','neon','ember'][Math.max(0,Math.min(11,(ch||1)-1))]];}")
# ---- css
i=s.rindex('</style>',0,s.index('/*EQUIP-V1')); s=s[:i]+rd('hub.css').replace('__ROWPC__',str(rows*100))+s[i:]   # last style block, so it wins over the older home rules
open(path,'w',encoding='utf-8').write(s); print('99992: applied',len(s))
