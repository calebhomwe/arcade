#!/usr/bin/env python3
"""995 - HIRE: buy pets/squad/tech with gold (menu, and a recruit drop from every boss); bosses come sooner;
CAMP: 12 chapters in one run, each ends at a boss and a gate, with a camp and checkpoint between; LAB: ?lab=1 guided test of
every feature on a throwaway copy of the save. Usage: python3 995_campaign_hire_lab.py index.html"""
import sys,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'CAMP-V1' in s: raise SystemExit('995: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'995: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
# lab storage: reads the real save, writes go to memory only
rep('<meta charset="UTF-8">\n','''<meta charset="UTF-8">
<script>/*LAB storage: reads the real save, writes stay in memory*/if(/[?&]lab=1/.test(location.search))try{(function(){var P=Storage.prototype,g=P.getItem,s=P.setItem,m={};window.LAB_SET=function(k,v){try{s.call(localStorage,k,v)}catch(e){}};P.setItem=function(k,v){m[k]=String(v)};P.getItem=function(k){return Object.prototype.hasOwnProperty.call(m,k)?m[k]:g.call(this,k)};P.removeItem=function(k){m[k]=null};P.clear=function(){}})()}catch(e){}</script>
''')
J=r"""
/*HIRE-V1*/
const HIRE={P:{pup:200,cat:250,turtle:300,owl:350,lamb:400,drake:500,rex:250,bruno:350,grace:400,nova:500,munesu:700,drone:200,missile:300,shield:300,vacuum:250,ultcore:350,frost:300},off:[],
  price(it,r){return Math.round(this.P[it]*[1,1.7,2.8,4.5,7,11][r||0]);},
  has(it){return TEAM.inv.some(g=>g.it===it);},
  free(it){const k=TEAM_ITEMS[it].k;return TEAM.eq[k].length<TEAM_KINDS[k].max&&!TEAM.eq[k].some(id=>(TEAM.byId(id)||{}).it===it);},
  buy(it,r){const c=this.price(it,r);if(gold<c)return null;gold-=c;const g=TEAM.give(it,r||0);if(this.free(it))TEAM.eq[TEAM_ITEMS[it].k].push(g.id);TEAM.save();saveMeta();return g;},
  join(g){/* fights with you for the rest of this run, even when your slots are full */
    const k=TEAM_ITEMS[g.it].k;if(k==='tech'){const o=TEAM.tech[g.it];if(!o||o.r<g.r)TEAM.tech[g.it]={r:g.r,m:TEAM.mul(g.r),leg:g.r>=5};return;}
    if(TEAM.units.length>=8)return;TEAM.units.push({it:g.it,k,r:g.r,m:TEAM.mul(g.r),leg:g.r>=5,x:player.x+30,y:player.y+34,a:0,cd:0.5,cd2:2,t:0,slot:TEAM.units.length,dir:1,mv:0,gid:g.id});},
  roll(){const all=Object.keys(TEAM_ITEMS),nw=all.filter(i=>!this.has(i)),mix=a=>a.map(x=>[Math.random(),x]).sort((p,q)=>p[0]-q[0]).map(x=>x[1]);
    this.off=[...new Set([...mix(nw).sort((a,b)=>(TEAM_ITEMS[a].k==='tech')-(TEAM_ITEMS[b].k==='tech')).slice(0,2),...mix(all)])].slice(0,3).map(it=>{const u=Math.random()-Math.min(0.25,bossCount*0.03);return {it,r:u<0.05?2:u<0.35?1:0,got:false};});},
  cards(){return '<div class="hrRow">'+this.off.map((o,i)=>{const c=this.price(o.it,o.r);return '<div class="hrC">'+TEAM.card({id:0,it:o.it,r:o.r},'')+'<div class="hrD">'+TEAM_ITEMS[o.it].desc+'</div>'+(o.got?'<div class="hrOk">JOINED!</div>':'<button class="btn green" data-i="'+i+'" style="opacity:'+(gold>=c?1:.45)+'">'+c+' g</button>')+'</div>';}).join('')+'</div>';},
  wire(redraw){for(const b of document.querySelectorAll('#jackBox .hrC button'))b.onclick=()=>{const o=this.off[+b.dataset.i];const g=this.buy(o.it,o.r);if(!g){sfx('deny');return;}o.got=true;this.join(g);sfx('crate');if(TEAM_ITEMS[o.it].k==='pet')sfx('bark');redraw();};},
  show(){state='jackpot';JACK.at=performance.now();const d=()=>{JACK.body('<div class="jkR">RECRUITS</div><div class="jkS">They join your team for good, and this fight right now</div>'+this.cards()+'<div class="jkS" style="color:#ffd23f">You have '+gold+' gold</div><div class="jkB"><button class="btn" id="hrGo">BACK TO THE FIGHT</button></div>');this.wire(d);document.getElementById('hrGo').onclick=()=>{if(performance.now()-JACK.at<350)return;sfx('tick');JACK.close();};};
    document.getElementById('jackOv').classList.remove('hidden');d();}
};
{const _r=TEAM.render;let pick='';TEAM.render=function(){_r.call(this);if(this.sel)pick='';const inv=document.getElementById('teamInv'),need=Object.keys(TEAM_ITEMS).filter(i=>TEAM_ITEMS[i].k===this.tab&&!HIRE.has(i));if(pick&&!need.includes(pick))pick='';
  for(const it of need){const w=document.createElement('div');w.innerHTML=this.card({id:0,it,r:0},'sm lock'+(pick===it?' sel':''));const c=w.firstChild;c.querySelector('.gRr').textContent='\ud83d\udd12 '+HIRE.price(it,0)+'g';c.onclick=()=>{this.sel=0;pick=it;sfx('tick');this.render();};inv.appendChild(c);}
  if(pick){const I=TEAM_ITEMS[pick],c=HIRE.price(pick,0),d=document.getElementById('teamDetail');d.innerHTML='<b style="color:#ffd23f">'+I.name+'</b><div>'+I.desc+'</div><div class="gLeg">Legend: '+I.leg+'</div><div class="gBtns"><button class="btn green" id="tBuy" style="opacity:'+(gold>=c?1:.45)+'">'+(I.k==='tech'?'BUY ':'HIRE ')+c+'g</button></div>'+(gold<c?'<div class="gHint">'+(c-gold)+' more gold needed</div>':'');
    document.getElementById('tBuy').onclick=()=>{const g=HIRE.buy(pick,0);if(!g){sfx('deny');return;}sfx('crate');pick='';this.sel=this.got=g.id;this.render();};}};}
/*CAMP-V1*/
const CAMP={on:false,req:false,ch:1,st:0,step:0,gate:null,boss:0,base:0,prev:1,guests:[],doneT:0,save:{best:0,cp:null,wins:0},
  BM:[1.5,3,4,5.5,6.5,7,7,7,4.5,5,5.5,5],dead(){return this.on&&this.save.cp?Math.min(8,this.save.cp.dead||0):0;},mercy(){return 1+0.15*this.dead();},/* each retry of a chapter makes you a bit stronger */
  hit(){return this.on?(1+0.29*(this.ch-1))/(1+0.2*this.dead()):1;},
  M:['jericho','elah','streets','autumn','desert','coast','ember','neon','tundra','autumn','neon','elah'],
  N:['Walls of Jericho','Goliath','City Outbreak','Falling Leaves','Sand Trap','High Tide','Hot Ground','Neon Night','Frozen Pass','Dark Woods','Storm City','The Last Stand'],
  load(){try{const o=JSON.parse(localStorage.getItem('survivorCampaign')||'null');if(o)this.save=Object.assign(this.save,o);}catch(e){}},
  store(){try{localStorage.setItem('survivorCampaign',JSON.stringify(this.save));}catch(e){}},
  eff(){return (this.ch-1)*48+Math.min(this.st,60)*0.8;},
  hook(){/* first line of startGame */if(this.req){if(!this.on)this.prev=chapterSel;this.on=true;this.req=false;chapterSel=this.ch;_thOverride=THEME_BY_ID[this.M[this.ch-1]];}else this.end();},
  end(){if(!this.on)return;this.on=false;this.gate=null;_thOverride=null;chapterSel=this.prev;},
  begin(){this.save.cp=null;this.ch=1;this.req=true;this.guests=[];startGame();this.base=0;this.go(1);},
  resume(){const c=this.save.cp;if(!c)return this.begin();this.ch=c.ch;this.req=true;if(HEROES[c.hero])selectedHero=c.hero;if(DIFF.L[c.diff])DIFF.i=c.diff;startGame();
    Object.assign(player,c.p);player.weapons=c.w.map(w=>({id:w.id,lvl:w.lvl,evo:w.evo,cd:0.4,orbA:0}));player.passives=Object.assign({},c.ps);REL.own=Object.assign({},c.own);gameTime=c.gt;bossCount=c.bc;eliteCount=c.ec;bossSpawnN=c.bs;rerollsLeft=c.rr;this.base=c.base;this.guests=c.g||[];
    for(const id of this.guests){const g=TEAM.byId(id);if(g&&!TEAM.isOn(g))HIRE.join(g);}player.hp=player.maxHp;this.go(c.ch);},
  check(){const p={};for(const k in player)if(['number','string','boolean'].includes(typeof player[k])&&!['x','y','iframes','dashT','dashCd'].includes(k))p[k]=player[k];
    const od=this.save.cp&&this.save.cp.ch===this.ch?this.save.cp.dead||0:0;
    this.save.cp={dead:od,ch:this.ch,hero:selectedHero,diff:DIFF.i,p,w:player.weapons.map(w=>({id:w.id,lvl:w.lvl,evo:!!w.evo})),ps:player.passives,own:REL.own,gt:gameTime,bc:bossCount,ec:eliteCount,bs:bossSpawnN,rr:rerollsLeft,base:this.base,g:this.guests};this.store();},
  go(ch){this.ch=ch;chapterSel=ch;player.chapter=ch;player.chHP=Math.pow(1.17,ch-1);player.chSpawn=1+0.07*(ch-1);_thOverride=THEME_BY_ID[this.M[ch-1]];
    let back=0;for(const t of turrets){back+=TURRETS[t.ty].cost*0.6;for(let k=1;k<t.tier;k++)back+=TOW.up({tier:k})*0.6;}back=Math.round(back+TOW.cashAll()*0);gold+=back;
    enemies=[];projectiles=[];eprojs=[];gems=[];pickups=[];zones=[];particles=[];floaters=[];bolts=[];decals=[];corpses=[];turrets=[];
    ROADS=buildRoads(ch);const p=spawnPoint();player.x=p.x;player.y=p.y;for(const u of TEAM.units){u.x=p.x;u.y=p.y+30;}
    BOSSF.reset();STUDIO.b=null;STUDIO.cd=0;field.reset();story.reset();DIR.reset();WAVE.live=0;ultGen++;
    this.st=0;this.step=0;this.gate=null;this.boss=0;this.doneT=0;dusk=ch===4||ch>=8;storm=ch===6||ch>=11;runGoal=1e9;endless=false;extraBossDone=true;nextElite=nextHorde=nextBoss=nextRush=1e9;spawnT=1.5;levelSlow=0;player.iframes=2;
    this.check();warn('CHAPTER '+ch+': '+this.N[ch-1].toUpperCase());if(this.dead())setTimeout(()=>addFloater(player.x,player.y-66,'COMEBACK +'+this.dead()*15+'% DAMAGE','#86efac',2,15),900);if(back)setTimeout(()=>addFloater(player.x,player.y-50,'TOWERS SOLD +'+back+'g','#ffd23f',1.4,14),600);
    if(pendingLevelUps>0)showLevelUp();else state='play';},
  spawnBosses(){const c=this.ch;if(this.M[c-1]!=='elah')spawnBoss();if(c>=9&&c<12){spawnBoss();}if(c===12){spawnBoss();spawnBoss();}this.boss=1;for(const e of enemies)if(e.isBoss&&e.kind!=='goliath'){e.hp*=this.BM[c-1];e.maxHp*=this.BM[c-1];}},
  update(dt){if(!this.on)return;this.st+=dt;const s=this.step;
    if(s===0&&this.st>=9){this.step=1;WAVE.next();}else if(s===1&&this.st>=30){this.step=2;enemies.push(makeEnemy('elite'));if(this.ch>=6)enemies.push(makeEnemy('elite'));warn('ELITE INCOMING');sfx('warn');}
    else if(s===2&&this.st>=42){this.step=3;WAVE.next();}else if(s===3&&this.st>=62){this.step=4;this.spawnBosses();}
    if(story.giant&&!story.giant.cs){const b=story.giant,m=this.ch===2?3.2:this.BM[11]*4;b.cs=1;b.hp*=m;b.maxHp*=m;}
    if(this.step===4&&!this.gate&&!(this.M[this.ch-1]==='elah'&&!story.giant)&&!enemies.some(e=>e.isBoss&&e.hp>0)){this.doneT+=dt;if(this.doneT>1){if(!this.boss)return;
      for(const e of enemies)if(e.hp>0)dealDamage(e,1e9);for(const g of gems)g.magnet=true;
      if(this.ch>=12){this.gate={x:-9999,y:-9999,end:2.6};warn('THE LAST BOSS IS DOWN!');sfx('win');return;}
      const a=player.x<WORLD.w/2?0:Math.PI;this.gate={x:Math.max(80,Math.min(WORLD.w-80,player.x+Math.cos(a)*150)),y:player.y,t:0};warn('THE GATE IS OPEN');sfx('win');}}
    if(this.gate&&this.gate.end){this.gate.end-=dt;if(this.gate.end<=0)this.finish();return;}
    if(this.gate&&this.gate.t!==undefined){this.gate.t+=dt;if(this.gate.t>0.8&&Math.hypot(player.x-this.gate.x,player.y-this.gate.y)<46)this.clear();}},
  pay(){const t=goldEarned(),v=Math.max(0,t-this.base);this.base=t;return v;},
  clear(){const c=this.ch,g=this.pay()+Math.round((50+20*c)*DIFF.d.g);gold+=g;this.save.best=Math.max(this.save.best,c);for(const q of gems)if(!q.dead)player.xp+=q.xp;gems=[];gainXP(0);
    const st=sioc.stars[c]||{clr:0,slay:0};st.clr=1;sioc.stars[c]=st;sioc.stage=Math.max(sioc.stage||1,Math.min(12,c+1));try{localStorage.setItem('survivorChapters',JSON.stringify(sioc));}catch(e){}
    player.hp=player.maxHp;let it=null;if(c%3===0){it=TEAM.pull(0.1);TEAM.save();HIRE.join(it);this.guests.push(it.id);}saveMeta();HIRE.roll();state='jackpot';JACK.at=performance.now();levelSlow=0;sfx('relic');
    const TH=THEME_BY_ID[this.M[c]],img=(()=>{try{return mapThumb(TH).toDataURL('image/jpeg',.8);}catch(e){return '';}})();
    const d=()=>{JACK.body('<div class="jkR">CHAPTER '+c+' CLEARED</div><div class="cpDots">'+this.N.map((x,i)=>'<i class="'+(i<c?'on':i===c?'cur':'')+'"></i>').join('')+'</div><div class="jkL"><span>\ud83e\ude99 +'+g+' gold</span><span>\u2764\ufe0f Full heal</span>'+(it?'<span>\ud83d\udc3e '+TEAM_ITEMS[it.it].name+' joined free!</span>':'')+'</div><div class="jkR" style="font-size:16px">RECRUIT CAMP \u00b7 <b style="color:#ffd23f">'+gold+' g</b></div>'+HIRE.cards()+'<div class="cpNext">'+(img?'<img alt="" src="'+img+'">':'')+'<div><small>NEXT: CHAPTER '+(c+1)+'</small><b>'+this.N[c]+'</b><small>'+TH.name+'</small></div></div><div class="jkB"><button class="btn green" id="cpGo">MARCH ON</button></div>');
      HIRE.wire(()=>{for(const u of TEAM.units)if(u.gid&&!this.guests.includes(u.gid))this.guests.push(u.gid);d();});document.getElementById('cpGo').onclick=()=>{if(performance.now()-JACK.at<350)return;sfx('dash');document.getElementById('jackOv').classList.add('hidden');this.go(c+1);};};
    document.getElementById('jackOv').classList.remove('hidden');d();},
  finish(){const g=this.pay()+Math.round(2000*DIFF.d.g);gold+=g;this.save.best=12;this.save.wins++;this.save.cp=null;this.store();const ks=Object.keys(TEAM_ITEMS),it=TEAM.give(ks[Math.floor(Math.random()*ks.length)],3);TEAM.save();saveMeta();state='jackpot';sfx('ascend');Music.stop();
    JACK.body('<div class="jkR">CAMPAIGN COMPLETE</div><div class="jkT pop" style="--jc:#ffd23f">CHAMPION!</div><div class="cpDots">'+this.N.map(()=>'<i class="on"></i>').join('')+'</div><div class="jkS">'+DIFF.d.n+' \u00b7 '+fmtTime(gameTime)+' \u00b7 '+player.kills+' kills \u00b7 level '+player.level+'</div><div class="jkL"><span>\ud83e\ude99 +'+g+' gold</span><span>\ud83d\udc3e Excellent '+TEAM_ITEMS[it.it].name+'</span></div><div class="jkB"><button class="btn green" id="cpEnd">HOME</button></div>');
    document.getElementById('jackOv').classList.remove('hidden');for(let i=0;i<80;i++)spawnConfetti();document.getElementById('cpEnd').onclick=()=>{document.getElementById('jackOv').classList.add('hidden');state='win';this.end();returnHome();this.ui();};},
  left(){return Math.max(0,Math.ceil(62-this.st));},
  hud(){return 'CH '+this.ch+'/12 \u00b7 '+(this.gate?'GATE OPEN':this.step===4?'BOSS':'BOSS '+fmtTime(this.left()));},
  draw(ctx){const G=this.gate;if(!this.on||!G||G.t===undefined)return;const q=performance.now()/1000,k=Math.min(1,G.t*2);ctx.save();ctx.translate(G.x,G.y);ctx.scale(k,k);ctx.fillStyle='rgba(0,0,0,.3)';ctx.beginPath();ctx.ellipse(0,34,40,11,0,0,7);ctx.fill();
    const g=ctx.createRadialGradient(0,0,4,0,0,42);g.addColorStop(0,'#fff');g.addColorStop(.35,'#7dd3fc');g.addColorStop(1,'rgba(37,99,235,.15)');ctx.fillStyle=g;ctx.beginPath();ctx.ellipse(0,0,32,42,0,0,7);ctx.fill();
    for(let i=0;i<3;i++){ctx.strokeStyle=['#fff','#bae6fd','#ffd23f'][i];ctx.lineWidth=3;ctx.beginPath();ctx.ellipse(0,0,32-i*8,42-i*10,0,q*(2+i)+i,q*(2+i)+i+3.6);ctx.stroke();}ctx.strokeStyle='#141b33';ctx.lineWidth=7;ctx.beginPath();ctx.ellipse(0,0,37,47,0,0,7);ctx.stroke();ctx.strokeStyle='#ffd23f';ctx.lineWidth=3.5;ctx.stroke();ctx.restore();
    const d=Math.hypot(G.x-player.x,G.y-player.y);if(d>120){const a=Math.atan2(G.y-player.y,G.x-player.x);ctx.save();ctx.translate(player.x+Math.cos(a)*62,player.y+Math.sin(a)*62);ctx.rotate(a);ctx.fillStyle='#ffd23f';ctx.strokeStyle='#141b33';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(15,0);ctx.lineTo(-8,-10);ctx.lineTo(-3,0);ctx.lineTo(-8,10);ctx.closePath();ctx.stroke();ctx.fill();ctx.restore();}},
  ui(){const b=document.getElementById('campBtn');if(!b)return;const c=this.save.cp;b.innerHTML='\ud83d\udcd6 CAMPAIGN<small>'+(c?'Continue \u00b7 Chapter '+c.ch+': '+this.N[c.ch-1]:this.save.wins?'Beaten '+this.save.wins+'\u00d7 \u00b7 play again':'12 chapters, one run')+'</small>';b.onclick=()=>this.menu();},
  menu(){sfx('tick');const c=this.save.cp;JACK.body('<div class="jkT" style="--jc:#ffd23f;font-size:36px">CAMPAIGN</div><div class="jkS">Beat each boss to open the gate. Keep your weapons, hire help on the way. Saved at every chapter.</div><div class="cpList">'+this.N.map((n,i)=>'<div class="'+(c&&i+1<c.ch?'on':c&&i+1===c.ch?'cur':'')+'"><b>'+(i+1)+'</b>'+n+'</div>').join('')+'</div><div class="jkB">'+(c?'<button class="btn green" id="cpC">CONTINUE</button>':'')+'<button class="btn'+(c?'':' green')+'" id="cpN">'+(c?'START OVER':'START')+'</button></div><div class="jkB" style="margin-top:8px"><button class="btn" id="cpX" style="flex:0 0 auto;font-size:14px;padding:10px 26px 7px">BACK</button></div>');
    const ov=document.getElementById('jackOv'),x=f=>()=>{sfx('tick');ov.classList.add('hidden');f&&f();};ov.classList.remove('hidden');document.getElementById('cpN').onclick=x(()=>this.begin());document.getElementById('cpX').onclick=x();if(c)document.getElementById('cpC').onclick=x(()=>this.resume());}
};
CAMP.load();
"""
i=s.index("DIFF.load();JACK.load();\n"); s=s[:i+len("DIFF.load();JACK.load();\n")]+J.lstrip('\n')+s[i+len("DIFF.load();JACK.load();\n"):]
# --- hooks ---
rep("function startGame(){\n  resumeAudio();\n","function startGame(){\n  resumeAudio();CAMP.hook();\n")
rep("function returnHome(){\n","function returnHome(){\n  if(CAMP.on&&!['ready','win','over'].includes(state)){if(!window.confirm('Go home? Your campaign is saved at the start of this chapter.'))return;state='over';}\n")
rep("state='ready';ultGen++;Music.stop();","CAMP.end();CAMP.ui();document.getElementById('jackOv').classList.add('hidden');state='ready';ultGen++;Music.stop();")
rep("document.getElementById('againBtn').onclick=startGame;","document.getElementById('againBtn').onclick=()=>CAMP.on?CAMP.resume():startGame();CAMP.ui();")
rep("e.stopPropagation();startGame();};","e.stopPropagation();if(CAMP.on)CAMP.resume();else startGame();};")
rep("  state='over';TOW.cashAll();\n","  state='over';TOW.cashAll();document.getElementById('againBtn').textContent=CAMP.on?'Retry Ch '+CAMP.ch:'Try Again';\n")
rep("  const gEarn=goldEarned();\n  gold+=gEarn;","  const gEarn=CAMP.on?Math.max(0,goldEarned()-CAMP.base):goldEarned();if(CAMP.on&&CAMP.save.cp){CAMP.save.cp.dead=(CAMP.save.cp.dead||0)+1;CAMP.store();}\n  gold+=gEarn;")
rep("Math.min(5,1+Math.floor(gameTime/150)+(win?2:0))","Math.min(5,1+Math.floor((CAMP.on?CAMP.st:gameTime)/150)+(win?2:0))")
rep("TEAM.last=[];if(win||gameTime>=120)","TEAM.last=[];if(win||(CAMP.on?CAMP.st>=60:gameTime>=120))")
rep("  run(win){const t=this.day();","  run(win){if(CAMP.on||LAB.on)return;const t=this.day();")
rep("this.boost=r.length===2&&","this.boost=!CAMP.on&&!LAB.on&&r.length===2&&")
rep("    if(!win){const q=Math.min(0.99,gameTime/600);","    if(CAMP.on)G.push({p:1.25,bar:(CAMP.ch-1)/12,t:'Campaign: '+(CAMP.ch-1)+' of 12 chapters beaten'});else if(!win){const q=Math.min(0.99,gameTime/600);")
rep("  difficulty=(1+gameTime/26)*(endless?1+(gameTime-runGoal)/240:1);","  const gT=CAMP.on?CAMP.eff():gameTime;\n  difficulty=CAMP.on?1+gT/26:(1+gameTime/26)*(endless?1+(gameTime-runGoal)/240:1);CAMP.update(dt);LAB.update(dt);")
rep("  const late=gameTime>240?1+(gameTime-240)/240:1;","  const gT=CAMP.on?CAMP.eff():gameTime,late=gT>240?1+(gT-240)/240:1;")
rep("!dusk&&!echoMode&&gameTime>=300","!dusk&&!echoMode&&!CAMP.on&&gameTime>=300")
rep("!storm&&!echoMode&&gameTime>=365","!storm&&!echoMode&&!CAMP.on&&gameTime>=365")
a=s.index("  if(!echoMode&&spawnT<=0&&enemies.length<300){"); b=s.index("  if(!echoMode&&gameTime>=nextElite){",a)
s=s[:a]+s[a:b].replace("gameTime","gT").replace("if(!echoMode&&","if(!echoMode&&!LAB.quiet&&!CAMP.gate&&",1)+s[b:]
rep("gameTime>=35||!this.points.length","(CAMP.on?CAMP.st:gameTime)>=35||!this.points.length")
rep("Math.ceil(35-gameTime)","Math.ceil(35-(CAMP.on?CAMP.st:gameTime))")
rep("const missionPct=Math.max(0,Math.min(1,gameTime/Math.max(1,runGoal)));","const missionPct=CAMP.on?Math.min(1,CAMP.st/62):Math.max(0,Math.min(1,gameTime/Math.max(1,runGoal)));")
rep("ctx.fillText(endless?'ENDLESS':","ctx.fillText(LAB.on?'TEST LAB':CAMP.on?CAMP.hud():endless?'ENDLESS':")
rep("STUDIO.draw(ctx);TEAM.draw(ctx);","STUDIO.draw(ctx);TEAM.draw(ctx);CAMP.draw(ctx);")
rep("dmgMul(){let m=1;","dmgMul(){let m=CAMP.mercy();")
# bosses sooner
rep("  nextElite=70;nextHorde=80;nextBoss=150;nextRush=210;","  nextElite=45;nextHorde=60;nextBoss=80;nextRush=170;")
rep("nextBoss+=gameTime>300?110:130;","nextBoss+=gameTime>300?85:95;")
# recruit drop
rep("JACK.drop(e.x-50,e.y,1);\n","JACK.drop(e.x-50,e.y,1);if(!CAMP.on)pickups.push({kind:'recruit',x:e.x,y:e.y-60,r:14});\n")
rep("      if(pk.kind==='jackpot'){\n","      if(pk.kind==='recruit'){\n        sweep(pickups,p=>!p.dead);\n        sfx('relic');HIRE.roll();HIRE.show();return;\n      }else if(pk.kind==='jackpot'){\n")
rep("ctx.fillText(pk.kind==='chicken'?'🍗'","ctx.fillText(pk.kind==='recruit'?'🤝':pk.kind==='chicken'?'🍗'")
# start screen + css
rep('  <div id="diffRow"></div>\n','  <button class="btn green" id="campBtn"></button>\n  <div id="diffRow"></div>\n')
rep("  #upBtn,#jackBtn{display:none}","""  #campBtn{width:min(360px,92vw);font-size:23px;padding:11px 10px 8px;margin:0}#campBtn small{display:block;font:800 13px 'Baloo 2',sans-serif;letter-spacing:0;opacity:.9}
  .gCard.lock .gIc{filter:grayscale(.9) brightness(.65)}.gCard.lock .gRr{color:#ffd23f!important}
  .hrRow{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px;margin:8px 0}.hrC{display:flex;flex-direction:column;align-items:stretch;gap:5px}.hrC .gCard{width:auto!important}.hrD{font-size:11.5px;line-height:1.25;font-weight:700;color:#c4d0e6;flex:1}.hrC .btn{font-size:15px;padding:10px 4px 7px;margin:0}.hrOk{font:400 15px 'Luckiest Guy',cursive;color:#4ade80;padding:9px 0}
  .cpDots{display:flex;gap:5px;justify-content:center;margin:6px 0}.cpDots i{width:16px;height:8px;border-radius:5px;background:#26324f}.cpDots .on{background:#4ade80}.cpDots .cur{background:#ffd23f}
  .cpNext{display:flex;gap:12px;align-items:center;text-align:left;background:#22304f;border-radius:14px;padding:7px;margin:8px 0}.cpNext img{width:92px;border-radius:9px}.cpNext b{display:block;font:400 19px 'Luckiest Guy',cursive;color:#fff}.cpNext small{font-size:12px;font-weight:800;color:#a8b6ce}
  .cpList{display:grid;grid-template-columns:1fr 1fr;gap:5px;margin:10px 0}.cpList div{background:#1b2644;border-radius:9px;padding:6px 8px;font-size:13px;font-weight:800;text-align:left;color:#a8b6ce}.cpList b{display:inline-block;width:22px;color:#ffd23f}.cpList .on{color:#4ade80}.cpList .cur{outline:2px solid #ffd23f;color:#fff}
  #labBar{position:fixed;left:8px;right:104px;bottom:calc(8px + env(safe-area-inset-bottom,0px));z-index:39;background:rgba(13,20,40,.95);border:2px solid #22d3ee;border-radius:14px;padding:8px 10px;color:#eef2f7}#labBar b{font:400 16px 'Luckiest Guy',cursive;color:#67e8f9}#labBar p{margin:2px 0 7px;font-size:13px;font-weight:700;line-height:1.25}#labBar div{display:flex;gap:5px}#labBar button,#labOv .lb{flex:1;border:0;border-radius:10px;padding:11px 4px;font:800 14px 'Baloo 2',sans-serif;background:#2f4470;color:#fff;touch-action:manipulation}#labBar .y,#labOv .y{background:#15803d}#labBar .n,#labOv .n{background:#b91c1c}#labBar.hidden{display:none}
  #labOv{position:fixed;inset:0;z-index:40;background:#0d1428;color:#eef2f7;overflow-y:auto;padding:14px 12px calc(30px + env(safe-area-inset-bottom,0px));box-sizing:border-box;-webkit-overflow-scrolling:touch;touch-action:pan-y}#labOv.hidden{display:none}#labOv h2{margin:0 0 4px;font:400 28px 'Luckiest Guy',cursive;color:#67e8f9}#labOv h3{margin:16px 0 6px;font:400 17px 'Luckiest Guy',cursive;color:#ffd23f}#labOv .top{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0}#labOv .top .lb{flex:1 1 40%}
  .labG{display:grid;grid-template-columns:repeat(auto-fill,minmax(108px,1fr));gap:6px}.labG button{border:2px solid #3d5387;border-radius:10px;background:#1a2542;color:#eef2f7;font:700 13px/1.15 'Baloo 2',sans-serif;padding:9px 5px;min-height:46px;touch-action:manipulation}.labG .ok{border-color:#22c55e;background:#12351f}.labG .bad{border-color:#ef4444;background:#431717}.labG .err{border-style:dashed}
  @media(orientation:landscape) and (max-height:520px){#labBar{right:auto;width:min(440px,50vw)}#campBtn{font-size:18px;padding:7px 10px 5px;width:min(300px,40vw)}#campBtn small{display:inline;margin-left:8px;font-size:12px}#start .castRow{display:none!important}.cpList{grid-template-columns:repeat(4,1fr)}.hrD{display:none}.cpNext img{width:60px}.cpNext b{display:inline;margin:0 8px}}
  #upBtn,#jackBtn{display:none}""")
rep("  dmg=REL.hurtIn(dmg)*DIFF.d.dm;\n","  dmg=REL.hurtIn(dmg)*DIFF.d.dm*CAMP.hit();\n")
rep('<div class="hidden" id="jackOv">','<div id="labBar" class="hidden"></div><div id="labOv" class="hidden"></div>\n<div class="hidden" id="jackOv">')
rep("list.appendChild(row);}\n}\nlet tutDone","list.appendChild(row);}\n  {const row=document.createElement('div');row.className='shopRow';row.innerHTML='<div><div class=\"sn\">'+(LAB.on?'You are in the Test Lab':'Test Lab')+'</div><div style=\"font-size:12.5px;line-height:1.4;color:#a8b6ce;font-weight:700\">Try every feature. Your real save is not touched.</div></div><button class=\"btn green\" style=\"margin-left:auto;font-size:15px;padding:11px 18px 8px\">'+(LAB.on?'EXIT':'OPEN')+'</button>';row.querySelector('button').onclick=()=>{location.href=location.pathname+(LAB.on?'':'?lab=1');};list.appendChild(row);}\n}\nlet tutDone")
# god mode after dodge / shield so those can be tested
rep("  if(TEAM.block())return;\n","  if(TEAM.block())return;\n  if(LAB.on){player._hurtT=0.24;return;}\n")
LAB=r"""
/*LAB-V1: guided test of every feature. Results are the only thing it saves.*/
const LAB={on:/[?&]lab=1/.test(location.search),quiet:false,i:-1,res:{},T:[],refill:null,tm:0,
  update(dt){if(!this.on||!this.refill)return;this.tm-=dt;if(this.tm>0)return;this.tm=0.6;if(enemies.length<14)this.pack(this.refill,14-enemies.length);},
  pack(t,n){for(let i=0;i<n;i++){const e=makeEnemy(t);const a=Math.random()*6.283,d=150+Math.random()*150;e.x=Math.max(40,Math.min(WORLD.w-40,player.x+Math.cos(a)*d));e.y=Math.max(40,Math.min(WORLD.h-40,player.y+Math.sin(a)*d));e.spawnT=0.2;e.hp=e.maxHp=Math.max(e.hp,90);e.speed*=0.6;enemies.push(e);}},
  fresh(o){o=o||{};for(const id of ['start','over','win','lvlup','chestOv','jackOv','labOv','teamOv','gearOv','settingsOv','pause','tut'])hideEl(id);CAMP.end();mapPick='jericho';_thOverride=o.map?THEME_BY_ID[o.map]:null;tutDone=true;const th=_thOverride;startGame();if(th){_thOverride=th;}
    this.quiet=!o.live;runGoal=1e9;nextElite=nextHorde=nextBoss=nextRush=1e9;gold=99999;JACK.t=1e9;player.weapons=[];TEAM.units=[];TEAM.tech={};enemies=[];pickups=[];field.drums=[];story.done=!o.map;story.points=[];STUDIO.b=null;gameTime=o.t===undefined?1:o.t;warnT=0;this.refill=o.foes===undefined?'grunt':o.foes;this.tm=0;player.x+=o.map?0:220;player.y+=o.map?0:200;if(this.refill)this.pack(this.refill,14);},
  put(k,x){pickups.push(Object.assign({kind:k,x:player.x+110,y:player.y,r:14},x||{}));},
  build(){const A=(g,n,e,f)=>this.T.push({g,n,e,f,id:g+'/'+n}),F=o=>this.fresh(o);
    for(const id in WEAPONS){const W=WEAPONS[id];A('Weapons',W.name,'Level 5. Looks right, sounds right, hits enemies.',()=>{F();player.weapons=[{id,lvl:5,evo:false,cd:0.2,orbA:0}];});
      A('Evolved weapons',W.evoName||W.name+' EVO','The evolved version should feel much stronger.',()=>{F();player.weapons=[{id,lvl:5,evo:true,cd:0.2,orbA:0}];});}
    for(const it in TEAM_ITEMS){const I=TEAM_ITEMS[it];A(I.k==='pet'?'Pets':I.k==='mate'?'Comrades':'Tech parts',I.name,I.desc+'.',()=>{F();const g={id:-1,it,r:3};HIRE.join(g);TEAM.shieldUp=true;if(it==='lamb'||it==='grace')player.hp=player.maxHp*0.3;if(it==='ultcore')player.ult=0.3;});}
    for(const ty of TORDER)A('Towers',TURRETS[ty].name,'Stand near it and tap \u2b06 (or hold) to upgrade. No limit.',()=>{F();selTurret=ty;placeTurret();if(ty==='medic')player.hp=player.maxHp*0.3;if(ty==='bank'){turrets[0].cd=1;}});
    A('Towers','Mortar strike','A big blast lands on the crowd.',()=>{F();mortarStrike();});
    for(const [t,n] of [['grunt','Grunt'],['fast','Runner'],['tank','Tank'],['spitter','Spitter'],['splitter','Splitter'],['elite','Elite'],['blimp','Airship']])A('Enemies',n,'Moves, attacks and dies properly.',()=>{F({foes:null});this.pack(t,t==='elite'||t==='blimp'?1:8);player.weapons=[{id:'kunai',lvl:4,evo:false,cd:0.2,orbA:0}];});
    for(const [k,n] of [[0,'Hornet Queen'],[1,'Titan Boa']])A('Bosses',n,'Arena, attacks, health bar. Drops a chest, a jackpot orb and recruits.',()=>{F({foes:null});bossSpawnN=k;spawnBoss();player.weapons=[{id:'kunai',lvl:5,evo:true,cd:0.2,orbA:0},{id:'shotgun',lvl:5,evo:true,cd:0.2,orbA:0}];});
    A('Bosses','Goliath','Collect the five stones, then the sling stuns him.',()=>{F({foes:null,map:'elah'});story.reset();player.weapons=[{id:'kunai',lvl:3,evo:false,cd:0.2,orbA:0}];});
    for(const k in WAVE.T)A('Waves',WAVE.T[k].n,'The wave arrives, and clearing it pays gold.',()=>{F({foes:null,t:120});difficulty=5;const S=WAVE.S;WAVE.S=[[k],[k],[k],[k]];WAVE.next();WAVE.S=S;player.weapons=[{id:'shotgun',lvl:5,evo:true,cd:0.2,orbA:0},{id:'lightning',lvl:5,evo:false,cd:0.2,orbA:0}];});
    for(const [k,n,e] of [['chest','Chest','Walk into it. Tap to open, once only.'],['magnet','Magnet','Every gem flies to you.'],['bomb','Bomb','Everything on screen gets hit.'],['chicken','Food','Heals 30.'],['coin','Coin','Gives gold.'],['recruit','Recruits','Three offers. Hire one and it fights right away.'],['jackpot','Jackpot orb','Collect or stack. The rainbow button opens your pot.']])A('Pickups',n,e,()=>{F();if(k==='chicken')player.hp=player.maxHp*0.4;if(k==='magnet')for(let i=0;i<25;i++)dropGem(player.x+(Math.random()-0.5)*600,player.y+(Math.random()-0.5)*600,2);if(k==='jackpot'){JACK.p=0;JACK.n=0;}this.put(k,{v:25,rar:3});});
    JACK.T.forEach((t,i)=>A('Jackpots',t.n,'The reveal climbs to '+t.n+' and pays out.',()=>{F();JACK.p=t.at;JACK.n=Math.max(1,i*2);JACK.show();}));
    A('Powers','ULT','Tap ULT. Your hero\'s big attack.',()=>{F();player.ult=1;});A('Powers','Dash','Tap \u26a1 to dash through enemies.',()=>{F();player.dashCd=0;});
    A('Powers','Ascended Form','Gold aura, faster and stronger for 10 seconds.',()=>{F();player.weapons=[{id:'kunai',lvl:4,evo:false,cd:0.2,orbA:0}];FORM.start('gold');});A('Powers','Zen Instinct','Silver aura, you dodge hits by yourself.',()=>{F();FORM.start('silver');});
    A('Powers','Level up','Three cards. Reroll works.',()=>{F();player.level=3;player.weapons=[{id:'kunai',lvl:1,evo:false,cd:0.2,orbA:0}];pendingLevelUps=1;showLevelUp();});A('Powers','Relic pick','Purple relic cards.',()=>{F();player.level=5;player.weapons=[{id:'kunai',lvl:2,evo:false,cd:0.2,orbA:0}];pendingLevelUps=1;showLevelUp();});
    A('Powers','Munesu\'s Studio','Walk into the door. Music plays, notes hit enemies.',()=>{F();STUDIO.b={x:player.x+150,y:player.y-60,w:150,h:118};});
    for(const t of THEMES)A('Maps',t.name,'Looks clean, you can move everywhere.',()=>F({map:t.id}));
    A('World','Nightfall','It gets dark but you can still see.',()=>{F();dusk=true;warn('NIGHT FALLS');});A('World','Storm','Rain, lightning and thunder.',()=>{F();dusk=true;storm=true;warn('STORM ROLLS IN');sfx('thunder');});A('World','Gold rush','Golden runners that drop gold.',()=>{F({foes:null,t:60});player.weapons=[{id:'kunai',lvl:5,evo:true,cd:0.2,orbA:0}];goldRushEvent();});
    DIFF.L.forEach((d,i)=>A('Difficulty',d.n,'A normal fight on this setting (you cannot die in the lab).',()=>{const k=DIFF.i;DIFF.i=i;F({live:1,foes:null,t:150});nextHorde=gameTime+3;nextElite=gameTime+10;DIFF.ui();player.weapons=[{id:'kunai',lvl:4,evo:false,cd:0.2,orbA:0},{id:'lightning',lvl:3,evo:false,cd:0.2,orbA:0}];}));
    A('Campaign','Chapter gate','Walk into the gate for the recruit camp, then march on.',()=>{F({foes:null});CAMP.begin();player.weapons=[{id:'kunai',lvl:5,evo:true,cd:0.2,orbA:0}];player.x+=220;CAMP.st=61;CAMP.step=4;CAMP.boss=1;gold=5000;});
    A('Campaign','Last chapter','Goliath plus two bosses. Beat them for the ending.',()=>{F({foes:null});CAMP.begin();CAMP.go(12);CAMP.st=55;CAMP.step=3;story.points=[];player.level=30;player.weapons=['kunai','shotgun','rpg','lightning','novabeam'].map(id=>({id,lvl:5,evo:true,cd:0.2,orbA:0}));player.metaAtk=4;});
    A('Screens','Death screen','Loot, Next Up goals, all buttons visible.',()=>{F();gameTime=300;player.kills=200;gameOver();});A('Screens','Win screen','Loot, next chapter, all buttons visible.',()=>{F();gameTime=600;player.kills=900;victory();});A('Screens','Team menu','Locked ones show a price. Hiring works.',()=>{F();state='ready';TEAM.open();});A('Screens','Gear menu','Equip and merge work.',()=>{F();state='ready';document.getElementById('gearBtn').click();});},
  save(){if(window.LAB_SET)LAB_SET('survivorLab',JSON.stringify(this.res));},
  run(i){this.i=(i+this.T.length)%this.T.length;const t=this.T[this.i];this.quiet=true;try{t.f();}catch(e){this.fail(t,e);}this.bar();},
  fail(t,e){const r=this.res[t.id]||(this.res[t.id]={});r.err=String(e&&e.message||e).slice(0,160);this.save();},
  mark(v){const t=this.T[this.i];if(!t)return;(this.res[t.id]||(this.res[t.id]={})).v=v;this.save();sfx(v?'merge':'deny');this.run(this.i+1);},
  bar(){const t=this.T[this.i],b=document.getElementById('labBar');if(!t){b.classList.add('hidden');return;}b.classList.remove('hidden');b.innerHTML='<b>'+(this.i+1)+'/'+this.T.length+' '+t.n+'</b><p>'+t.e+'</p><div><button class="y">\u2713 Works</button><button class="n">\u2717 Broken</button><button class="r">\u21bb</button><button class="m">\u2630</button></div>';
    const q=c=>b.querySelector(c);q('.y').onclick=()=>this.mark(1);q('.n').onclick=()=>this.mark(0);q('.r').onclick=()=>this.run(this.i);q('.m').onclick=()=>this.list();},
  report(){const bad=[],ok=this.T.filter(t=>(this.res[t.id]||{}).v===1).length;for(const t of this.T){const r=this.res[t.id];if(r&&(r.v===0||r.err))bad.push('- '+t.g+': '+t.n+(r.err?' (error: '+r.err+')':''));}
    const sn=Object.keys(this.res).filter(k=>k.startsWith('snd:')&&this.res[k].v===0).map(k=>k.slice(4));return 'Survivor Wave test: '+ok+' work, '+bad.length+' broken, '+this.T.length+' total\n'+(bad.length?'BROKEN:\n'+bad.join('\n')+'\n':'')+(sn.length?'BAD SOUNDS: '+sn.join(', ')+'\n':'');},
  list(){if(state==='play')state='lab';document.getElementById('labBar').classList.add('hidden');const o=document.getElementById('labOv');o.classList.remove('hidden');const n=this.T.filter(t=>this.res[t.id]&&this.res[t.id].v!==undefined).length;let h='<h2>TEST LAB</h2><div style="font-weight:700;color:#a8b6ce;font-size:14px">You cannot die and gold is endless. Your real save is safe. '+n+' of '+this.T.length+' tested.</div><div class="top"><button class="lb y" id="lbT">\u25b6 '+(n?'CONTINUE':'START')+' TOUR</button><button class="lb" id="lbR">\ud83d\udccb COPY REPORT</button><button class="lb" id="lbC">CLEAR MARKS</button><button class="lb n" id="lbX">EXIT LAB</button></div><textarea id="lbA" readonly style="display:none;width:100%;height:110px;box-sizing:border-box;border-radius:10px;font:13px monospace"></textarea>';
    let g='';this.T.forEach((t,i)=>{if(t.g!==g){h+=(g?'</div>':'')+'<h3>'+t.g+'</h3><div class="labG">';g=t.g;}const r=this.res[t.id]||{};h+='<button data-i="'+i+'" class="'+(r.v===1?'ok':r.v===0?'bad':'')+(r.err?' err':'')+'">'+t.n+'</button>';});
    h+='</div><h3>Soundboard</h3><div style="font-weight:700;color:#a8b6ce;font-size:13px;margin-bottom:6px">Tap to hear. Tap the same one again within a second to mark it bad.</div><div class="labG">'+Object.keys(SND_DEFS).filter(k=>k!=='buzz'&&k!=='whoosh').map(k=>'<button data-s="'+k+'" class="'+((this.res['snd:'+k]||{}).v===0?'bad':'')+'">\ud83d\udd0a '+k+'</button>').join('')+'</div>';o.innerHTML=h;
    const $=x=>document.getElementById(x);$('lbT').onclick=()=>{let k=this.T.findIndex(t=>!(this.res[t.id]&&this.res[t.id].v!==undefined));this.run(k<0?0:k);};$('lbX').onclick=()=>{location.href=location.pathname;};$('lbC').onclick=()=>{this.res={};this.save();this.list();};
    $('lbR').onclick=()=>{const a=$('lbA');a.style.display='block';a.value=this.report();a.focus();a.select();try{navigator.clipboard.writeText(a.value).then(()=>{$('lbR').textContent='\u2713 COPIED';},()=>{});}catch(e){}};
    for(const b of o.querySelectorAll('[data-i]'))b.onclick=()=>this.run(+b.dataset.i);let last='',at=0;
    for(const b of o.querySelectorAll('[data-s]'))b.onclick=()=>{const k=b.dataset.s,nw=performance.now();if(last===k&&nw-at<900){const id='snd:'+k,z=this.res[id]&&this.res[id].v===0;this.res[id]={v:z?1:0};b.classList.toggle('bad',!z);this.save();last='';return;}last=k;at=nw;sfx(k);};},
  init(){if(!this.on)return;try{this.res=JSON.parse(localStorage.getItem('survivorLab')||'{}')||{};}catch(e){}this.build();const gs=[...new Set(this.T.map(t=>t.g))];this.T=gs.flatMap(g=>this.T.filter(t=>t.g===g));window.addEventListener('error',e=>{const t=this.T[this.i];if(t)this.fail(t,e.message);});document.title='Survivor Wave Test Lab';this.list();}
};
"""
i=s.index("/*CAMP-V1*/"); s=s[:i]+LAB.lstrip('\n')+s[i:]
rep("document.getElementById('playBtn').onclick=startGame;","document.getElementById('playBtn').onclick=startGame;setTimeout(()=>LAB.init(),0);")
open(path,'w',encoding='utf-8').write(s); print('995: applied')
