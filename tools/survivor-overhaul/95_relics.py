#!/usr/bin/env python3
"""95_relics.py - Relics: run-changing level-up cards. Every 5th level the level-up screen offers 3 relics
instead of normal upgrades. Some are CURSED (big upside, real downside). Usage: python3 95_relics.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'RELICS-V1' in s: raise SystemExit('95: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'95: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
R=r"""/*RELICS-V1*/
const RELICS={
  glass:{icon:'💎',name:'Glass Cannon',desc:'Damage ×2, but max HP is halved',cursed:true},
  overclock:{icon:'⚙️',name:'Overclock',desc:'Attacks 35% faster, but you take 25% more damage',cursed:true},
  chain:{icon:'💥',name:'Chain Reaction',desc:'Kills have a 25% chance to explode and hit nearby enemies'},
  thunder:{icon:'⚡',name:'Storm Caller',desc:'Every 15th kill calls lightning on the biggest crowd'},
  fangs:{icon:'🦇',name:'Vampire Fangs',desc:'Each kill heals 1 HP (elites 10, bosses 50)'},
  berserk:{icon:'😤',name:'Berserker',desc:'+60% damage while below 50% HP'},
  thorns:{icon:'🌵',name:'Thorns',desc:'When hit, blast enemies around you for 4× the damage'},
  momentum:{icon:'🏃',name:'Momentum',desc:'+30% damage while moving'},
  frenzy:{icon:'🔥',name:'Frenzy',desc:'Fast kills stack up to +40% attack speed'},
  lucky:{icon:'🍀',name:'Lucky Star',desc:'+15% crit chance and crits hit 50% harder'},
  wind:{icon:'🪽',name:'Second Wind',desc:'Once per run, survive a fatal hit and go Ascended'},
  scholar:{icon:'📜',name:'Scholar',desc:'+40% XP from gems'}
};
const REL={own:{},kills:0,frenzy:0,frenzyT:0,windUsed:false,healAcc:0,
  reset(){this.own={};this.kills=0;this.frenzy=0;this.frenzyT=0;this.windUsed=false;this.healAcc=0;},
  has(id){return !!this.own[id];},
  isRound(){return player.level>=5&&player.level%5===0&&this.choices().length>0;},
  choices(){const ids=Object.keys(RELICS).filter(id=>!this.own[id]);for(let i=ids.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[ids[i],ids[j]]=[ids[j],ids[i]];}
    return ids.slice(0,3).map(id=>({t:'relic',id,weight:1}));},
  add(id){this.own[id]=true;const r=RELICS[id];
    if(id==='glass'){player.maxHp=Math.max(1,Math.round(player.maxHp/2));player.hp=Math.min(player.hp,player.maxHp);}
    if(id==='lucky'){player.critCh=(player.critCh||0)+0.15;player.critMul=(player.critMul||2)*1.5;}
    warn('RELIC: '+r.name.toUpperCase());sfx('win');whiteFlash=Math.max(whiteFlash,0.2);
    spawnParticles(player.x,player.y,r.cursed?'#f87171':'#c084fc',24,1.6,{sprite:'star',size:18});},
  dmgMul(){let m=1;if(this.own.glass)m*=2;if(this.own.berserk&&player.hp<player.maxHp*0.5)m*=1.6;if(this.own.momentum&&player.moving)m*=1.3;return m;},
  cdMul(){let m=1;if(this.own.overclock)m*=0.65;if(this.own.frenzy)m*=1-this.frenzy;return m;},
  xpMul(){return this.own.scholar?1.4:1;},
  onKill(e){this.kills++;
    if(this.own.chain&&Math.random()<0.25&&typeof ANIME!=='undefined'){const x=e.x,y=e.y,d=18+player.level*3;
      setTimeout(()=>{try{if(state!=='play')return;ANIME.hitRing(x,y,64,d,30);ANIME.fx.push({k:'pop',x,y,t:0,dur:0.25,r:64});}catch(_){}},60);}
    if(this.own.thunder&&this.kills%15===0&&typeof strikeLightning==='function'&&typeof ANIME!=='undefined'){const t=ANIME.cluster(player.x,player.y,520);if(t)strikeLightning(t.x,t.y,120,40+player.level*6);}
    if(this.own.fangs){const h=e.isBoss?50:e.isElite?10:1;if(this.healAcc<25||h>1){player.hp=Math.min(player.maxHp,player.hp+h);this.healAcc+=h;}}
    if(this.own.frenzy){this.frenzy=Math.min(0.4,this.frenzy+0.02);this.frenzyT=1.6;}},
  update(dt){this.healAcc=Math.max(0,this.healAcc-25*dt);if(this.frenzyT>0){this.frenzyT-=dt;if(this.frenzyT<=0)this.frenzy=0;}},
  hurtIn(d){return this.own.overclock?d*1.25:d;},
  afterHurt(d){
    if(this.own.thorns&&typeof ANIME!=='undefined'){ANIME.hitRing(player.x,player.y,110,d*4,50);ANIME.fx.push({k:'ring',x:player.x,y:player.y,t:0,dur:0.3,r:30,col:'#86efac'});}
},
  preDeath(){if(this.own.wind&&!this.windUsed&&player.hp<=0){this.windUsed=true;player.hp=1;player.iframes=3;addFloater(player.x,player.y-44,'SECOND WIND!','#fef08a',1,22);if(typeof FORM!=='undefined')FORM.start('gold');}}
};
"""
rep("/*DIRECTOR-V1*/", R+"/*DIRECTOR-V1*/")
rep("  base.dmg*=FORM.dmgMul();","  base.dmg*=FORM.dmgMul();\n  base.dmg*=REL.dmgMul();")
rep("  c*=FORM.cdMul();","  c*=FORM.cdMul();\n  c*=REL.cdMul();")
rep("FORM.onKill(e);","FORM.onKill(e);REL.onKill(e);")
rep("  if(FORM.onHurt())return;\n","  if(FORM.onHurt())return;\n  dmg=REL.hurtIn(dmg);\n")
rep("  player.hp-=dmg;buzz(60);\n  hurtFx();","  player.hp-=dmg;buzz(60);\n  REL.preDeath();\n  hurtFx();")
rep("  DIR.hurt(dmg);FORM.afterHurt();","  DIR.hurt(dmg);REL.afterHurt(dmg);FORM.afterHurt();")
rep("FORM.update(dt);","FORM.update(dt);REL.update(dt);")
rep("DIR.reset();","DIR.reset();REL.reset();")
rep("function gainXP(amt){\n","function gainXP(amt){\n  amt*=REL.xpMul();\n")
# offer relics every 5th level
rep("  currentChoices=drawChoices();\n  renderChoices();\n  showEl('lvlup');",
    "  relicRound=REL.isRound();\n  if(relicRound)document.getElementById('lvlTitle').textContent='RELIC!';\n  {const h=document.querySelector('#lvlup .hint');if(h)h.textContent=relicRound?'Pick one: it changes the whole run':'Choose an upgrade';}\n  currentChoices=relicRound?REL.choices():drawChoices();\n  renderChoices();\n  showEl('lvlup');")
rep("function showLevelUp(){","let relicRound=false;\nfunction showLevelUp(){")
rep("  currentChoices=drawChoices();\n  renderChoices();\n};","  currentChoices=relicRound?REL.choices():drawChoices();\n  renderChoices();\n};")
rep("    btn.className='lc'+(c.t==='evo'?' gold':c.t==='heal'?' green':'');",
    "    btn.className='lc'+(c.t==='evo'?' gold':c.t==='heal'?' green':c.t==='relic'?(RELICS[c.id].cursed?' relic cursed':' relic'):'');")
rep("    }else{\n      iconK='feast';icon='';name='Roast Chicken';lvTxt='+50 HP';",
    "    }else if(c.t==='relic'){\n      const r=RELICS[c.id];icon='<span style=\"font-size:30px\">'+r.icon+'</span>';name=r.name;lvTxt=r.cursed?'CURSED':'RELIC';desc=r.desc;\n    }else{\n      iconK='feast';icon='';name='Roast Chicken';lvTxt='+50 HP';")
rep("  else if(c.t==='heal'){if(player.maxHp<1500)","  else if(c.t==='relic'){REL.add(c.id);}\n  else if(c.t==='heal'){if(player.maxHp<1500)")
rep(".lc.gold{background:", ".lc.relic{background:linear-gradient(168deg,#4c1d95,#1e1240);border-color:#c084fc;box-shadow:0 0 18px rgba(192,132,252,.45)}\n.lc.relic.cursed{background:linear-gradient(168deg,#7f1d1d,#2a0a0a);border-color:#f87171;box-shadow:0 0 18px rgba(248,113,113,.45)}\n.lc.relic .lc-lv{background:#c084fc;color:#1a0b2e}.lc.relic.cursed .lc-lv{background:#f87171;color:#2a0a0a}\n.lc.gold{background:")
open(path,'w',encoding='utf-8').write(s); print('95_relics: applied')
