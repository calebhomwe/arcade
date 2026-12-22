#!/usr/bin/env python3
"""993_retention.py - reasons to play again: free daily team crate, 'NEXT UP' goals after each run, second-chance boost after
two losses in a row, and an on-device play log in Settings (nothing is sent anywhere). Usage: python3 993_retention.py index.html"""
import sys,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'RETAIN-V1' in s: raise SystemExit('993: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'993: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
J=r"""
/*RETAIN-V1*/
const RETAIN={d:{first:'',days:[],runs:[],free:''},boost:false,
  day(){const n=new Date();return n.getFullYear()+'-'+String(n.getMonth()+1).padStart(2,'0')+'-'+String(n.getDate()).padStart(2,'0');},
  load(){try{const o=JSON.parse(localStorage.getItem('survivorPlays')||'null');if(o&&Array.isArray(o.days)&&Array.isArray(o.runs))this.d=Object.assign(this.d,o);}catch(e){}},
  save(){try{localStorage.setItem('survivorPlays',JSON.stringify(this.d));}catch(e){}},
  freeReady(){return this.d.free!==this.day();},
  dot(){const b=document.getElementById('teamBtn');if(b)b.textContent='\ud83d\udc3e TEAM'+(this.freeReady()?' \u00b7 FREE \ud83c\udf81':'');},
  run(win){const t=this.day();if(!this.d.first)this.d.first=t;if(!this.d.days.includes(t))this.d.days.push(t);if(this.logged)this.d.runs.pop();this.logged=true;this.d.runs.push([Math.round(gameTime),player.chapter||1,win?1:0]);
    if(this.d.runs.length>200)this.d.runs.shift();if(this.d.days.length>400)this.d.days.shift();this.save();},
  start(){const r=this.d.runs.slice(-2),c=(typeof chapterSel!=='undefined'&&chapterSel)||player.chapter||1;this.logged=false;this.looted=false;this.boost=r.length===2&&r.every(x=>!x[2]&&x[1]===c);
    if(this.boost){player.maxHp=Math.round(player.maxHp*1.2);player.hp=player.maxHp;player.metaAtk*=1.15;setTimeout(()=>{if(state==='play')addFloater(player.x,player.y-50,'SECOND CHANCE  +20% HP  +15% DMG','#86efac',2,15);},900);}},
  goals(win){const G=[];
    const m=TEAM.inv.find(g=>TEAM.canMerge(g)),gm=GEAR.inv.find(g=>GEAR.canMerge(g));
    if(m)G.push({p:1.2,t:'Merge ready: '+TEAM_ITEMS[m.it].name,b:'TEAM',f:()=>{TEAM.tab=TEAM_ITEMS[m.it].k;TEAM.open();TEAM.sel=m.id;TEAM.render();}});
    if(gm)G.push({p:1.15,t:'Merge ready: '+GEAR_ITEMS[gm.it].name,b:'GEAR',f:()=>{GEAR.render(gm.id);showEl('gearOv');}});
    if(this.freeReady())G.push({p:1.3,t:'Your free daily crate is waiting',b:'OPEN',f:()=>TEAM.open()});
    else G.push({p:Math.min(1.1,gold/TEAM.COST),t:gold>=TEAM.COST?'You can afford a team crate':'Team crate: '+gold+' / '+TEAM.COST+' gold',b:gold>=TEAM.COST?'OPEN':'',f:()=>TEAM.open()});
    if(!win){const q=Math.min(0.99,gameTime/600);G.push({p:0.3+q*0.75,bar:q,t:'Chapter '+(player.chapter||1)+' cleared '+Math.round(q*100)+'%'+(q>0.75?': so close!':'')});}
    const two=GEAR.inv.find(g=>g.r<5&&GEAR.inv.filter(x=>x.it===g.it&&x.r===g.r).length===2);
    if(two)G.push({p:0.67,t:'1 more '+GEAR_RAR[two.r].n+' '+GEAR_ITEMS[two.it].name+' to merge'});
    return G.sort((a,b)=>b.p-a.p).slice(0,3);},
  show(id,win){const el=document.getElementById(id);if(!el)return;const G=this.goals(win),box=document.createElement('div');box.className='nextUp';
    box.innerHTML='<div class="gLootT">NEXT UP</div>'+G.map((g,i)=>'<div class="nuRow"><div class="nuT">'+g.t+'<span class="nuB"><i style="width:'+Math.round(Math.min(1,g.bar!==undefined?g.bar:g.p)*100)+'%"></i></span></div>'+(g.b?'<button class="btn green" data-i="'+i+'">'+g.b+'</button>':'')+'</div>').join('');
    el.appendChild(box);for(const b of box.querySelectorAll('button'))b.onclick=()=>{sfx('tick');G[+b.dataset.i].f();};},
  statsHTML(){const R=this.d.runs,n=R.length,f=x=>Math.floor(x/60)+':'+String(Math.round(x%60)).padStart(2,'0');if(!n)return 'No runs logged yet';
    const L=R.filter(r=>!r[2]),dm={};for(const r of L){const k=Math.floor(r[0]/60);dm[k]=(dm[k]||0)+1;}const w=Object.keys(dm).sort((a,b)=>dm[b]-dm[a])[0];
    return this.d.days.length+' day'+(this.d.days.length===1?'':'s')+' played \u00b7 '+n+' run'+(n===1?'':'s')+'<br>Average run '+f(R.reduce((a,r)=>a+r[0],0)/n)+' \u00b7 longest '+f(Math.max(...R.map(r=>r[0])))+'<br>'+(n-L.length)+' win'+(n-L.length===1?'':'s')+(w!==undefined?' \u00b7 you die most in minute '+(+w+1):'');}
};
RETAIN.load();RETAIN.dot();
{const _g=GEAR.loot;GEAR.loot=function(win){if(RETAIN.looted&&!win)return this.lastLoot;RETAIN.looted=true;return _g.call(this,win);};} /* a revive must not pay loot twice */
{const _c=TEAM.crate,_r=TEAM.render;
 TEAM.crate=function(){if(!RETAIN.freeReady())return _c.call(this);RETAIN.d.free=RETAIN.day();RETAIN.save();const g=this.pull(0.05);this.save();RETAIN.dot();return g;};
 TEAM.render=function(){_r.call(this);if(RETAIN.freeReady()){const c=document.getElementById('teamCrate');c.textContent='\ud83c\udf81 FREE CRATE';c.style.opacity=1;}};}
"""
i=s.index("{const _l=GEAR.loot"); j=s.index("\n",s.index("GEAR.lootHTML=function(){",i))+1
s=s[:j]+J.lstrip('\n')+s[j:]
rep("  GEAR.apply();\n","  GEAR.apply();RETAIN.start();\n")
s,n=re.subn(r"(GEAR\.loot\(false\);\{const L=document\.getElementById\('finLoot'\);if\(L\))L\.innerHTML=GEAR\.lootHTML\(\);",r"\1{L.innerHTML=GEAR.lootHTML();RETAIN.run(false);RETAIN.show('finLoot',false);}",s); assert n==1
s,n=re.subn(r"(GEAR\.loot\(true\);\{const L=document\.getElementById\('winLoot'\);if\(L\))L\.innerHTML=GEAR\.lootHTML\(\);",r"\1{L.innerHTML=GEAR.lootHTML();RETAIN.run(true);RETAIN.show('winLoot',true);}",s); assert n==1
rep("if(vl[0]==='sfxVol')sfx('pop');};\n    list.appendChild(row);\n  }\n","if(vl[0]==='sfxVol')sfx('pop');};\n    list.appendChild(row);\n  }\n  {const row=document.createElement('div');row.className='shopRow';row.innerHTML='<div><div class=\"sn\">Your Play Log</div><div style=\"font-size:12.5px;line-height:1.5;color:#a8b6ce;font-weight:700\">'+RETAIN.statsHTML()+'</div></div>';list.appendChild(row);}\n")
rep("  #teamGoldRow{","  #over,#win{flex-flow:row wrap;justify-content:center;align-content:center;gap:7px 14px;padding-top:max(64px,env(safe-area-inset-top));padding-bottom:20px;box-sizing:border-box}#over>*,#win>*{flex:0 0 auto}#over>h1,#win>h1,#over>.sub,#win>.sub,#over>#finLoot,#win>#winLoot,#over>.nb,#over>#finBestRow+.stat,#win>#winStars,#win>#winStars+.stat{flex:0 0 100%;text-align:center;margin:0}\n  #over>.stat,#win>.stat{flex:0 0 42%;text-align:center;font-size:17px}#finLoot,#winLoot{display:block}#finLoot .gLoot,#winLoot .gLoot{margin:3px 0}#over>.btn,#win>.btn{margin:2px 0}\n  .nextUp{width:min(340px,86vw);margin:4px auto}.nuRow{display:flex;align-items:center;gap:10px;background:rgba(13,20,40,.82);border:2px solid #3d5387;border-radius:12px;padding:8px 10px;margin-top:6px;text-align:left}\n  .nuT{flex:1;font-size:13px;font-weight:800;color:#eef2f7;line-height:1.25}.nuB{display:block;height:6px;border-radius:4px;background:#26324f;margin-top:5px;overflow:hidden}.nuB i{display:block;height:100%;background:#ffd23f}\n  .nuRow .btn{font-size:14px;padding:9px 14px 6px;margin:0}\n  #teamGoldRow{")
open(path,'w',encoding='utf-8').write(s); print('993_retention: applied')
