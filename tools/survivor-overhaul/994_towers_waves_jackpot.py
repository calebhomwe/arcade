#!/usr/bin/env python3
"""994 - TOW: no tower cap, endless tiers, tap-to-upgrade on phones, BANK tower (invest); DIFF: 4 difficulties; WAVE: numbered themed
waves with a clear bonus; JACK: rainbow jackpot orbs (collect or stack, pot is kept between runs); landscape layout.
Usage: python3 994_towers_waves_jackpot.py index.html"""
import sys,re
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'TOWERS-V2' in s: raise SystemExit('994: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'994: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
# ================= towers =================
rep("  medic:{name:'MEDIC',cost:65,range:180,rate:2.2,kind:'aura'},\n};\nconst TORDER=['dart','sniper','bomb','frost','medic'];",
r"""  medic:{name:'MEDIC',cost:65,range:180,rate:2.2,kind:'aura'},
  bank:{name:'BANK',cost:100,range:110,rate:8,kind:'aura'},
};
const TORDER=['dart','sniper','bomb','frost','medic','bank'];
/*TOWERS-V2: no cap on towers or tiers; price is the limit*/
const TOW={ic:{dart:'\ud83c\udfaf',sniper:'\ud83d\udd2d',bomb:'\ud83d\udca3',frost:'\u2744\ufe0f',medic:'\ud83d\udc8a',bank:'\ud83c\udfe6'},
  cost(ty){const b=turrets.filter(t=>t.ty==='bank').length;return Math.round(TURRETS[ty].cost*(1+0.05*turrets.length)*(ty==='bank'?Math.pow(1.35,b):1)*(player.turrDisc||1));},
  up(t){return Math.round(40*t.tier*Math.pow(1.1,t.tier-1));},
  range(t){return TURRETS[t.ty].range*Math.min(2,1+0.12*(t.tier-1));},
  shots(t){return t.tier>=10?5:t.tier>=6?3:t.tier>=3?2:1;},
  fire(t){const k=t.tier-1,want=TURRETS[t.ty].rate*Math.pow(0.82,Math.min(k,7)),r=Math.max(0.2,want);
    return {rate:r,dmg:(12+difficulty*4)*(0.6+t.tier*0.45)*(r/want)*Math.pow(1.07,Math.max(0,k-7))};},
  near(){let b=null,d=140*140;for(const t of turrets){const q=(t.x-player.x)**2+(t.y-player.y)**2;if(q<d){d=q;b=t;}}return b;},
  col(t){return t.tier>=10?'#ffd23f':t.tier>=6?'#c084fc':t.tier>=3?'#4ade80':'#7da2ff';},
  pay(t){return 6+4*(t.tier-1);},
  cash(t){const v=Math.floor(t.stash||0);if(v<1)return 0;t.stash-=v;gold+=v;missionsProg('gold',v);return v;},
  cashAll(){let v=0;for(const t of turrets)if(t.ty==='bank')v+=this.cash(t);return v;},
  bank(t,dt){t.cd-=dt;if(t.cd<=0){t.cd=8;t.pulse=0;const p=this.pay(t);t.stash=Math.min(p*12,(t.stash||0)*1.06+p);}
    if((t.stash||0)>=1&&(t.tier>=5||(t.x-player.x)**2+(t.y-player.y)**2<110*110)){const v=this.cash(t);addFloater(t.x,t.y-34,'+'+v+' GOLD','#ffd23f',0.9,15);sfx('coin');}}
};""")
i=s.index("  if(turrets.length>=7){"); j=s.index("\n",i)+1; s=s[:i]+s[j:]
rep("  if(gold<def.cost){addFloater(player.x,player.y-30,'NEED '+def.cost+' GOLD'","  const tCost=TOW.cost(selTurret);\n  if(gold<tCost){addFloater(player.x,player.y-30,'NEED '+tCost+' GOLD'")
rep("  gold-=Math.round(def.cost*(player.turrDisc||1));\n","  gold-=tCost;\n")
rep("def.name+' '+def.cost+'g'","def.name+' '+TOW.cost(selTurret)+'g'")
rep("if(dx*dx+dy*dy<bd&&t.tier<3){bd=","if(dx*dx+dy*dy<bd){bd=")
rep("  const cost=40*best.tier;\n","  const cost=TOW.up(best);\n")
i=s.index("  addFloater(best.x,best.y-34,'TIER '"); rep("  whiteFlash=Math.max(whiteFlash,0.08);\n  sfx('levelup');\n}","  if(best.tier===3||best.tier===6||best.tier===10)addFloater(best.x,best.y-54,({dart:'MORE DARTS',sniper:'MORE BEAMS',bomb:'MORE BOMBS',frost:'COLDER',medic:'STRONGER',bank:'RICHER'})[best.ty]+'!',TOW.col(best),1.4,17);\n  sfx('merge');\n}")
rep("    const rng=def.range*(1+0.18*(t.tier-1));\n    t.pulse+=dt;\n","    const rng=TOW.range(t);\n    t.pulse+=dt;\n    if(t.ty==='bank'){TOW.bank(t,dt);continue;}\n")
rep("e.frostT=1.7;hit2++;}","e.frostT=Math.min(3,1.6+0.1*t.tier);hit2++;if(t.tier>=3)dealDamage(e,TOW.fire(t).dmg*0.4);}")
rep("player.hp=Math.min(player.maxHp,player.hp+2+t.tier*1.5);","player.hp=Math.min(player.maxHp,player.hp+3+t.tier*2);")
i=s.index("      t.cd=def.rate*Math.pow(0.82,t.tier-1);"); j=s.index("  /* crowd separation",i)
s=s[:i]+"""      const tf=TOW.fire(t),n=TOW.shots(t),dmg=tf.dmg;t.cd=tf.rate;
      for(let k=0;k<n;k++){
        const a=t.ang+(k-(n-1)/2)*(t.ty==='sniper'?0.07:0.13),c=Math.cos(a),q=Math.sin(a);
        if(t.ty==='dart')projectiles.push({kind:'tdart',x:t.x,y:t.y,vx:c*640,vy:q*640,life:0.6,dmg,pierce:1+Math.floor(t.tier/4),hit:[],r:4});
        else if(t.ty==='sniper')projectiles.push({kind:'laser',x:t.x,y:t.y,vx:c*1150,vy:q*1150,life:0.65,dmg:dmg*2.2,pierce:3+t.tier,hit:[],r:4});
        else{const o=n>1?70:0,tx=tg.x+(Math.random()-0.5)*o,ty=tg.y+(Math.random()-0.5)*o,b=Math.atan2(ty-t.y,tx-t.x);projectiles.push({kind:'shell',x:t.x,y:t.y,vx:Math.cos(b)*420,vy:Math.sin(b)*420,tx,ty,life:1.6,dmg:dmg*1.6,pierce:0,hit:[],r:6});}
      }
      if(t.ty==='sniper')sfx('rifle');
    }
  }
"""+s[j:]
# drawing
rep("    ctx.fillStyle='#2b3a63';\n    ctx.beginPath();ctx.arc(t.x,t.y,13,0,Math.PI*2);ctx.fill();\n    ctx.strokeStyle='#7da2ff';ctx.lineWidth=2;\n    ctx.beginPath();ctx.arc(t.x,t.y,13,0,Math.PI*2);ctx.stroke();\n",
"""    const tS=1+Math.min(0.55,(t.tier-1)*0.06),tR=13*tS,tC=TOW.col(t);
    {const g=ctx.createRadialGradient(t.x-4,t.y-6,2,t.x,t.y,tR+2);g.addColorStop(0,'#5a74b8');g.addColorStop(1,'#1f2b4d');ctx.fillStyle=g;}
    ctx.beginPath();ctx.arc(t.x,t.y,tR,0,Math.PI*2);ctx.fill();
    ctx.strokeStyle='#141b33';ctx.lineWidth=5;ctx.stroke();ctx.strokeStyle=tC;ctx.lineWidth=2.6;ctx.stroke();
""")
rep("    for(let i=0;i<t.tier;i++){\n      const aa=-2.4+i*0.7;","    for(let i=0;i<Math.min(t.tier,5);i++){\n      const aa=-2.97+i*0.7;")
rep("Math.cos(aa)*18,t.y+Math.sin(aa)*18,3,","Math.cos(aa)*(tR+6),t.y+Math.sin(aa)*(tR+6),3,")
rep("    ctx.rotate(t.ang||0);\n    if(t.ty==='dart'){","    if(t.ty!=='bank'&&t.ty!=='medic'&&t.ty!=='frost')ctx.rotate(t.ang||0);ctx.scale(tS,tS);\n    if(t.ty==='bank'){ctx.fillStyle='#ffe9a0';ctx.beginPath();ctx.moveTo(-9,-3);ctx.lineTo(0,-9);ctx.lineTo(9,-3);ctx.closePath();ctx.fill();ctx.fillStyle='#ffd23f';ctx.fillRect(-8,-2,3,7);ctx.fillRect(-1.5,-2,3,7);ctx.fillRect(5,-2,3,7);ctx.fillRect(-9,6,18,3);}\n    else if(t.ty==='dart'){")
i=s.index("    const near=t.tier<3&&"); j=s.index("  /* guardian drones */",i)
s=s[:i]+"""    if(t.tier>5||(t.ty==='bank'&&t.stash>=1)){ctx.font='900 12px "Baloo 2",sans-serif';ctx.textAlign='center';ctx.lineWidth=3.5;ctx.strokeStyle='#141b33';ctx.fillStyle=tC;
      const lb=t.ty==='bank'?'T'+t.tier+(t.stash>=1?' \\u00b7 '+Math.floor(t.stash)+'g':''):'T'+t.tier;ctx.strokeText(lb,t.x,t.y+tR+13);ctx.fillText(lb,t.x,t.y+tR+13);}
    if(t===tNear){
      const cst=TOW.up(t),ok=gold>=cst;
      ctx.strokeStyle=ok?'rgba(255,210,63,.55)':'rgba(255,255,255,.22)';ctx.lineWidth=2;ctx.setLineDash([7,7]);ctx.beginPath();ctx.arc(t.x,t.y,TOW.range(t),0,6.2832);ctx.stroke();ctx.setLineDash([]);
      ctx.font='900 12px "Baloo 2",sans-serif';ctx.textAlign='center';
      const lbl=(TOUCH_UI?'':'F: ')+'TIER '+(t.tier+1)+'  '+cst+'g',w2=ctx.measureText(lbl).width+16;
      ctx.fillStyle='rgba(8,12,26,0.85)';ctx.beginPath();ctx.roundRect?ctx.roundRect(t.x-w2/2,t.y-tR-30,w2,19,9):ctx.rect(t.x-w2/2,t.y-tR-30,w2,19);ctx.fill();
      ctx.fillStyle=ok?'#ffd23f':'#a8b6ce';ctx.fillText(lbl,t.x,t.y-tR-20);
    }
  }

"""+s[j:]
rep("  /* coin turrets */\n  for(const t of turrets){","  /* coin turrets */\n  const tNear=state==='play'?TOW.near():null;\n  for(const t of turrets){")
rep("  if(state==='play'&&turrets.length<7){\n    const afford3=gold>=td2.cost;","  if(state==='play'){\n    const afford3=gold>=TOW.cost(selTurret);")
rep("'T:PLACE '+td2.cost+'g G:TYPE'","'T:PLACE '+TOW.cost(selTurret)+'g G:TYPE'")
rep("tb.classList.toggle('off',gold<td2.cost||turrets.length>=7); if(tc&&tc.textContent!=String(td2.cost))tc.textContent=td2.cost;}","const tk=TOW.cost(selTurret);tb.classList.toggle('off',gold<tk);if(tc&&tc.textContent!=String(tk))tc.textContent=tk;if(tb.firstChild.nodeValue!==TOW.ic[selTurret])tb.firstChild.nodeValue=TOW.ic[selTurret];TOWUI();}")
rep('<button class="sideBtn" id="morBtn"','<button class="sideBtn" id="upBtn" aria-label="Upgrade nearby tower">⬆<small>0</small></button>\n<button class="sideBtn" id="jackBtn" aria-label="Jackpot">🌈<small>0</small></button>\n<button class="sideBtn" id="morBtn"')
rep("document.getElementById('morBtn').onclick=()=>{ if(state==='play') mortarStrike(); };","""document.getElementById('morBtn').onclick=()=>{ if(state==='play') mortarStrike(); };
function TOWUI(){const b=document.getElementById('upBtn'),t=state==='play'?TOW.near():null;b.style.display=t?'flex':'none';if(t){const c=TOW.up(t);b.classList.toggle('off',gold<c);const m=b.querySelector('small');if(m.textContent!==String(c))m.textContent=c;}JACK.btn();}
{let h=0;const b=document.getElementById('upBtn'),stop=()=>{clearInterval(h);h=0;};
 b.addEventListener('pointerdown',e=>{e.preventDefault();upgradeTurret();stop();h=setInterval(()=>{const t=TOW.near();if(state!=='play'||!t||gold<TOW.up(t))return stop();upgradeTurret();},280);});
 for(const v of ['pointerup','pointercancel','pointerleave'])b.addEventListener(v,stop);}""")
rep("function gameOver(){\n  state='over';\n","function gameOver(){\n  state='over';TOW.cashAll();\n")
rep("function victory(){\n","function victory(){\n  TOW.cashAll();\n")
# ================= difficulty + waves =================
J=r"""
/*DIFF-V1 + WAVE-V1*/
const DIFF={L:[{n:'CHILL',c:'#4ade80',hp:.75,dm:.65,sp:.93,ct:.8,g:.8,gap:80,luck:0},{n:'NORMAL',c:'#60a5fa',hp:1,dm:1,sp:1,ct:1,g:1,gap:70,luck:.03},{n:'HARD',c:'#fb923c',hp:1.45,dm:1.3,sp:1.07,ct:1.3,g:1.4,gap:58,luck:.08},{n:'INSANE',c:'#f43f5e',hp:2.1,dm:1.65,sp:1.14,ct:1.6,g:1.9,gap:48,luck:.15}],
  i:1,load(){try{const v=localStorage.getItem('survivorDiff');if(v!==null&&this.L[+v])this.i=+v;}catch(e){}},get d(){return this.L[this.i];},
  set(i){this.i=i;try{localStorage.setItem('survivorDiff',i);}catch(e){}this.ui();},
  foe(e){e.hp*=this.d.hp;e.maxHp*=this.d.hp;if(!e.isBoss)e.speed*=this.d.sp;return e;},
  start(){player.goldMul=(player.goldMul||1)*this.d.g;WAVE.reset();JACK.reset();},
  ui(){const el=document.getElementById('diffRow');if(!el)return;el.innerHTML=this.L.map((d,i)=>'<button data-i="'+i+'" class="'+(i===this.i?'on':'')+'" style="--dc:'+d.c+'">'+d.n+'<small>gold \u00d7'+d.g+'</small></button>').join('');
    for(const b of el.children)b.onclick=()=>{sfx('tick');this.set(+b.dataset.i);};}
};
const WAVE={n:0,live:0,chk:0,pay:0,
  T:{ring:{n:'SURROUNDED'},swarm:{n:'SWARM',t:'fast',b:20,k:2.4},split:{n:'SPLITTERS',t:'splitter',b:8,k:.9},barrage:{n:'SPITTERS',t:'spitter',b:6,k:.8},wall:{n:'BIG ONES',t:'tank',b:5,k:.6},elite:{n:'ELITE PACK',t:'grunt',b:12,k:1.5,el:1}},
  S:[['ring','swarm','split'],['ring','swarm','split','barrage','wall','elite'],['swarm','barrage','wall','elite','ring','split'],['swarm','elite','barrage','wall','split','ring']],
  reset(){this.n=0;this.live=0;this.chk=0;},
  spawn(k){const w=this.T[k],m=DIFF.d.ct*(player.chSpawn||1);if(k==='ring'){const a=enemies.length;horde();for(let i=a;i<enemies.length;i++){enemies[i].wv=this.n;}return;}
    const put=t=>{if(enemies.length>=340)return;const e=makeEnemy(t);if(player.chHP){e.hp*=player.chHP;e.maxHp*=player.chHP;}e.wv=this.n;enemies.push(e);};
    for(let i=0,n=Math.min(70,Math.round((w.b+w.k*difficulty)*m));i<n;i++)put(w.t);
    if(w.el)for(let i=0;i<=DIFF.i;i++)put('elite');},
  next(){this.n++;const s=DIFF.i,q=this.S[s],k=q[(this.n-1)%q.length];this.spawn(k);let nm=this.T[k].n;
    if(s===3||(s===2&&this.n%3===0)){const k2=q[(this.n+1)%q.length];this.spawn(k2);nm+=' + '+this.T[k2].n;}
    this.live=1;this.pay=Math.round((10+this.n*6)*DIFF.d.g);warn('WAVE '+this.n+': '+nm);sfx('warn');},
  update(dt){if(!this.live)return;this.chk-=dt;if(this.chk>0)return;this.chk=0.5;const left=enemies.reduce((a,e)=>a+(e.wv===this.n&&e.hp>0?1:0),0);
    if(left===0){this.live=0;gold+=this.pay;missionsProg('gold',this.pay);warn('WAVE '+this.n+' CLEARED  +'+this.pay+' GOLD');sfx('levelup');JACK.drop(player.x+130,player.y-60,0.25);}}
};
/*JACK-V1: rainbow orbs feed a pot that is never lost; cash it in whenever*/
const JACK={p:0,n:0,t:0,orb:null,at:0,busy:0,
  R:[{n:'COMMON',c:'#cbd5e1',p:1,w:50},{n:'GOOD',c:'#4ade80',p:2,w:27},{n:'BETTER',c:'#60a5fa',p:3,w:14},{n:'EXCELLENT',c:'#c084fc',p:5,w:6},{n:'EPIC',c:'#facc15',p:9,w:2.5},{n:'LEGEND',c:'#f87171',p:20,w:.5}],
  T:[{n:'BRONZE',at:1,c:'#e0a070',lv:0,it:-1},{n:'SILVER',at:3,c:'#dbe7f5',lv:1,it:-1},{n:'GOLD',at:7,c:'#ffd23f',lv:1,it:1},{n:'RAINBOW',at:15,c:'#7dd3fc',lv:2,it:2,asc:1},{n:'MEGA',at:30,c:'#f0abfc',lv:3,it:3,asc:1,nuke:1},{n:'GALAXY',at:60,c:'#fff',lv:4,it:4,asc:1,nuke:1}],
  load(){try{const o=JSON.parse(localStorage.getItem('survivorJackpot')||'null');if(o&&o.p>=0&&o.n>=0){this.p=+o.p;this.n=+o.n;}}catch(e){}},
  save(){try{localStorage.setItem('survivorJackpot',JSON.stringify({p:this.p,n:this.n}));}catch(e){}},
  reset(){this.t=40+Math.random()*25;this.orb=null;document.getElementById('jackOv').classList.add('hidden');},
  tier(p){let k=0;for(let i=0;i<this.T.length;i++)if(p>=this.T[i].at)k=i;return k;},
  goldFor(p,n){return Math.round(15*p*(1+0.1*Math.max(0,n-1)));},
  roll(){const l=DIFF.d.luck;let r=Math.random()*100*(1-l);for(let i=this.R.length-1;i>=0;i--){r-=this.R[i].w;if(r<0)return i;}return 0;},
  drop(x,y,ch){if(Math.random()>=ch||pickups.filter(p=>p.kind==='jackpot').length>=2)return false;pickups.push({kind:'jackpot',x:Math.max(40,Math.min(WORLD.w-40,x)),y:Math.max(40,Math.min(WORLD.h-40,y)),r:15,rar:this.roll()});warn('JACKPOT ORB!');sfx('relic');return true;},
  update(dt){this.t-=dt;if(this.t<=0){this.t=80+Math.random()*40;const a=Math.random()*6.283;this.drop(player.x+Math.cos(a)*260,player.y+Math.sin(a)*260,1);}},
  take(pk){this.orb=pk.rar||0;this.show();},
  list(p,n){const t=this.T[this.tier(p)],o=['\ud83e\ude99 '+this.goldFor(p,n)+' gold'];if(t.lv)o.push('\u2b06 '+t.lv+' level-up'+(t.lv>1?'s':''));if(t.it>=0)o.push('\ud83d\udc3e '+GEAR_RAR[t.it].n+' team item');if(t.asc)o.push('\u26a1 Ascended Form');if(t.nuke)o.push('\ud83d\udca5 Screen wipe');o.push('\u2764\ufe0f '+(t.nuke?'Full heal':'Heal'));return o;},
  body(h){document.getElementById('jackBox').innerHTML=h;},
  show(){state='jackpot';this.at=performance.now();const nw=this.orb!==null,r=nw?this.R[this.orb]:null,p=this.p+(r?r.p:0),n=this.n+(nw?1:0),k=this.tier(p),t=this.T[k],nx=this.T[k+1];
    if(nw){this.p=p;this.n=n;this.orb=null;this.save();}
    this.body((nw?'<div class="jkR" style="color:'+r.c+'">'+r.n+' ORB  +'+r.p+'</div>':'<div class="jkR">YOUR POT</div>')+'<div class="jkT" style="--jc:'+t.c+'">'+t.n+'</div><div class="jkS">'+n+' orb'+(n===1?'':'s')+' stacked \u00b7 '+p+' points</div><div class="jkBar"><i style="width:'+(nx?Math.round((p-t.at)/(nx.at-t.at)*100):100)+'%"></i></div><div class="jkS">'+(nx?(nx.at-p)+' more for '+nx.n:'Top tier! Gold keeps growing')+'</div><div class="jkL">'+this.list(p,n).map(x=>'<span>'+x+'</span>').join('')+'</div><div class="jkB"><button class="btn green" id="jkGet">COLLECT</button><button class="btn" id="jkStack">STACK IT</button></div><div class="jkS">Your pot is safe. It stays even if you die.</div>');
    document.getElementById('jackOv').classList.remove('hidden');
    const g=f=>()=>{if(performance.now()-this.at<350)return;f();};
    document.getElementById('jkGet').onclick=g(()=>this.cash());document.getElementById('jkStack').onclick=g(()=>{sfx('merge');if(nw)addFloater(player.x,player.y-44,'STACKED: '+t.n,t.c,1.2,17);this.close();});},
  close(){document.getElementById('jackOv').classList.add('hidden');player.iframes=Math.max(player.iframes,0.8);if(pendingLevelUps>0)showLevelUp();else state='play';},
  cash(){if(this.p<1)return;const p=this.p,n=this.n,k=this.tier(p),t=this.T[k];this.p=0;this.n=0;this.save();
    const gd=this.goldFor(p,n);gold+=gd;missionsProg('gold',gd);saveMeta();let it=null;
    if(t.it>=0){const ks=Object.keys(TEAM_ITEMS);it=TEAM.give(ks[Math.floor(Math.random()*ks.length)],t.it);TEAM.save();}
    for(let i=0;i<t.lv;i++){player.level++;player.xpNext=Math.floor(4+player.level*3+player.level*player.level*0.42);pendingLevelUps++;}
    player.hp=t.nuke?player.maxHp:Math.min(player.maxHp,player.hp+player.maxHp*0.35);
    let i=0;const step=()=>{const q=this.T[i];this.body('<div class="jkR">JACKPOT</div><div class="jkT pop" style="--jc:'+q.c+'">'+q.n+'</div>');sfx(i===k?(k>=3?'ascend':'relic'):'merge');buzz(i===k?90:20);
      if(i<k){i++;setTimeout(step,330);return;}
      const L=this.list(p,n);if(it&&TEAM_ITEMS[it.it])L[L.findIndex(x=>x.includes('team item'))]='\ud83d\udc3e '+GEAR_RAR[t.it].n+' '+TEAM_ITEMS[it.it].name;
      this.body('<div class="jkR">JACKPOT</div><div class="jkT pop" style="--jc:'+t.c+'">'+t.n+'!</div><div class="jkL">'+L.map((x,j)=>'<span class="in" style="animation-delay:'+j*0.09+'s">'+x+'</span>').join('')+'</div><div class="jkB"><button class="btn green" id="jkOk">LET\'S GO</button></div>');
      document.getElementById('jkOk').onclick=()=>{sfx('tick');this.close();whiteFlash=0.35;if(t.nuke)for(const e of enemies)if(e.hp>0)dealDamage(e,(500+difficulty*60)*(e.isBoss?0.5:1));if(t.asc&&!FORM.mode)FORM.start('gold');};};
    step();},
  btn(){const b=document.getElementById('jackBtn'),on=this.p>0&&state==='play';b.style.display=on?'flex':'none';if(on){const m=b.querySelector('small'),x=this.T[this.tier(this.p)].n;if(m.textContent!==x)m.textContent=x;}},
  draw(pk,bob){const q=performance.now()/1000,x=pk.x,y=pk.y+bob-4,c=this.R[pk.rar||0].c;ctx.save();ctx.globalCompositeOperation='lighter';
    const g=ctx.createLinearGradient(0,y-90,0,y+8);g.addColorStop(0,'rgba(255,255,255,0)');g.addColorStop(1,'hsla('+(q*90%360)+',95%,65%,.55)');ctx.fillStyle=g;ctx.fillRect(x-11,y-90,22,98);
    for(let i=0;i<7;i++){ctx.strokeStyle='hsla('+((i*51+q*120)%360)+',95%,62%,.5)';ctx.lineWidth=3;ctx.beginPath();ctx.arc(x,y,24+Math.sin(q*3)*2,q*1.6+i*0.9,q*1.6+i*0.9+0.75);ctx.stroke();}
    ctx.restore();const s=ctx.createLinearGradient(x-14,y-14,x+14,y+14);for(let i=0;i<=5;i++)s.addColorStop(i/5,'hsl('+((i*60+q*110)%360)+',92%,64%)');
    ctx.fillStyle=s;ctx.beginPath();ctx.arc(x,y,15,0,6.2832);ctx.fill();ctx.strokeStyle='#141b33';ctx.lineWidth=4.5;ctx.stroke();ctx.strokeStyle=c;ctx.lineWidth=2.4;ctx.stroke();
    ctx.fillStyle='rgba(255,255,255,.85)';ctx.beginPath();ctx.ellipse(x-5,y-6,4.5,2.8,-0.7,0,6.2832);ctx.fill();}
};
DIFF.load();JACK.load();
"""
i=s.index("{const _l=GEAR.loot"); k=s.index("\n",s.index("TEAM.render=function(){_r.call(this);",i)); s=s[:k+1]+J.lstrip('\n')+s[k+1:]
rep("RETAIN.start();\n","RETAIN.start();DIFF.start();\n")
rep("  return _me0;\n","  return _me0?DIFF.foe(_me0):_me0;\n")
rep("  dmg=REL.hurtIn(dmg);\n","  dmg=REL.hurtIn(dmg)*DIFF.d.dm;\n")
rep("const count=Math.min(8,Math.round((1+Math.floor(difficulty*0.8))*(player.chSpawn||1)));","const count=Math.min(Math.round(8*DIFF.d.ct),Math.max(1,Math.round((1+Math.floor(difficulty*0.8))*(player.chSpawn||1)*DIFF.d.ct)));")
i=s.index("    nextHorde+=70;\n"); j=s.index("  }\n",i); s=s[:i]+"    nextHorde+=DIFF.d.gap;\n    WAVE.next();\n"+s[j:]
rep("  DIR.update(dt);\n  spawnT-=dt;","  DIR.update(dt);WAVE.update(dt);if(!echoMode)JACK.update(dt);\n  spawnT-=dt;")
rep("/BOSS|HORDE|DANGER|RUSH/i","/BOSS|HORDE|DANGER|RUSH|^WAVE \\d+:/i")
rep("return Math.floor(player.kills*12+player.level*50+gameTime*8+eliteCount*200+bossCount*1000);","return Math.floor((player.kills*12+player.level*50+gameTime*8+eliteCount*200+bossCount*1000)*DIFF.d.g);")
rep("    pickups.push({kind:'chicken',x:e.x+40,y:e.y,r:11});\n","    pickups.push({kind:'chicken',x:e.x+40,y:e.y,r:11});JACK.drop(e.x-50,e.y,1);\n")
rep("    addFloater(e.x,e.y-30,'ELITE DOWN','#fba74a',1.2,20);\n","    addFloater(e.x,e.y-30,'ELITE DOWN','#fba74a',1.2,20);JACK.drop(e.x,e.y-40,0.15+DIFF.d.luck);\n")
rep("      if(pk.kind==='chicken'){\n        player.hp","      if(pk.kind==='jackpot'){\n        sweep(pickups,p=>!p.dead);\n        JACK.take(pk);return;\n      }else if(pk.kind==='chicken'){\n        player.hp")
rep("    if(pk.kind==='chest'){\n      ctx.fillStyle='#b45309';","    if(pk.kind==='jackpot'){JACK.draw(pk,bob);}\n    else if(pk.kind==='chest'){\n      ctx.fillStyle='#b45309';")
rep("    if(!win){const q=Math.min(0.99,gameTime/600);","    if(JACK.p>0)G.push({p:0.9,bar:Math.min(1,JACK.p/60),t:JACK.T[JACK.tier(JACK.p)].n+' jackpot saved for next run'});\n    if(!win){const q=Math.min(0.99,gameTime/600);")
rep('  <div class="castRow" id="castRow"></div>\n','  <div id="diffRow"></div>\n  <div class="castRow" id="castRow"></div>\n')
rep("const n=26+Math.floor(difficulty*4);","const n=Math.round((26+Math.floor(difficulty*4))*DIFF.d.ct);")
rep("const hp=(10+difficulty*5)*(player.chHP||1);","const hp=(10+difficulty*5)*(player.chHP||1)*DIFF.d.hp;")
rep('<div class="chestOv hidden" id="chestOv">','<div class="hidden" id="jackOv"><div class="jkRays" aria-hidden="true"></div><div id="jackBox"></div></div>\n<div class="chestOv hidden" id="chestOv">')
rep("document.getElementById('turBtn').onclick=()=>{ if(state==='play') placeTurret(); };","DIFF.ui();document.getElementById('jackBtn').onclick=()=>{if(state==='play'&&JACK.p>0){sfx('tick');JACK.show();}};\ndocument.getElementById('turBtn').onclick=()=>{ if(state==='play') placeTurret(); };")
rep("window.addEventListener('resize',resize);resize();","window.addEventListener('resize',resize);window.addEventListener('orientationchange',()=>{setTimeout(resize,120);setTimeout(resize,500);});resize(); /* iPhone reports the old size for a moment after turning */")
rep("  #teamGoldRow{","""  #upBtn,#jackBtn{display:none}
  #upBtn{bottom:314px;background:radial-gradient(circle at 32% 28%,#fff3b0,#d08700);color:#3b2500}#upBtn small{color:#3b2500}
  #jackBtn{right:auto;left:14px;top:136px;width:60px;height:60px;background:conic-gradient(#ff6b6b,#ffd23f,#4ade80,#38bdf8,#a78bfa,#f472b6,#ff6b6b)}#jackBtn small{font-size:9px;background:rgba(8,12,26,.82);padding:2px 5px;border-radius:7px;color:#fff}
  @media(pointer:fine){body #jackBtn{top:186px}}
  #over,#win{align-content:safe center!important}
  #diffRow{display:flex;gap:6px;justify-content:center;width:min(360px,92vw)}#diffRow button{flex:1;border:2px solid #3d5387;border-radius:12px;background:rgba(13,20,40,.85);color:#c4d0e6;font:400 14px 'Luckiest Guy',cursive;padding:9px 2px 6px;letter-spacing:.5px;touch-action:manipulation}
  #diffRow small{display:block;font:700 11px 'Baloo 2',sans-serif;opacity:.8;letter-spacing:0}#diffRow .on{border-color:var(--dc);color:var(--dc);background:#1a2542;box-shadow:0 0 14px -3px var(--dc)}
  #jackOv{position:absolute;inset:0;z-index:30;display:flex;align-items:center;justify-content:center;background:rgba(8,10,22,.82);overflow:hidden}#jackOv.hidden{display:none}
  .jkRays{position:absolute;width:180vmax;height:180vmax;background:conic-gradient(#ff6b6b33,#ffd23f33,#4ade8033,#38bdf833,#a78bfa33,#f472b633,#ff6b6b33);animation:jkSpin 14s linear infinite}@keyframes jkSpin{to{transform:rotate(360deg)}}
  #jackBox{position:relative;width:min(370px,90vw);max-height:94vh;overflow-y:auto;box-sizing:border-box;padding:20px 16px;text-align:center;border-radius:22px;border:3px solid transparent;background:linear-gradient(170deg,#1a2542,#0d1428) padding-box,linear-gradient(120deg,#ff6b6b,#ffd23f,#4ade80,#38bdf8,#a78bfa,#f472b6) border-box}
  .jkR{font:400 19px 'Luckiest Guy',cursive;letter-spacing:1px;color:#e8eef5}.jkT{font:400 46px/1.15 'Luckiest Guy',cursive;color:var(--jc);-webkit-text-stroke:2px #141b33;paint-order:stroke fill;text-shadow:0 4px 0 #141b33}
  .jkT.pop{animation:jkPop .28s cubic-bezier(.3,1.7,.5,1)}@keyframes jkPop{from{transform:scale(.4)}}.jkS{font-size:13.5px;font-weight:700;color:#a8b6ce;margin:4px 0}
  .jkBar{height:10px;border-radius:6px;background:#26324f;overflow:hidden;margin:6px 10px}.jkBar i{display:block;height:100%;background:linear-gradient(90deg,#ff6b6b,#ffd23f,#4ade80,#38bdf8,#a78bfa)}
  .jkL{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin:12px 0}.jkL span{background:#22304f;border-radius:10px;padding:6px 10px;font-size:14px;font-weight:800;color:#eef2f7}.jkL .in{animation:jkPop .3s backwards}
  .jkB{display:flex;gap:10px;justify-content:center}.jkB .btn{font-size:18px;padding:14px 18px 11px;margin:0;flex:1}
  /*LANDSCAPE phone*/
  @media(orientation:landscape) and (max-height:520px){
    .dashBtn{bottom:18px}.ultBtn{right:104px;bottom:18px}#turBtn{right:30px;bottom:98px}#turCycle{right:92px;bottom:120px}#morBtn{right:176px;bottom:22px}#upBtn{right:132px;bottom:92px}#jackBtn{left:108px;top:78px}
    #lvlup{padding:8px 12px;gap:6px;justify-content:center}#lvlup h2{font-size:28px;margin:0}#lvlup .hint{margin:0}#lvlup .lclist{display:flex;flex-direction:row;align-items:stretch;gap:10px;width:min(800px,96vw);max-width:none;margin:0}#lvlup .lclist>*{flex:1 1 0;min-width:0;width:auto;margin:0}#lvlup .reroll{margin:0}
    #teamDetail{min-height:0!important}#teamInv,#gearInv{max-height:none!important}#teamOv .shopBox,#gearOv .shopBox{max-width:640px!important}
    #start{padding-top:16px;gap:8px}#start h1{font-size:38px;margin:0}#start .sub,#start .keys{display:none}#start .castRow{zoom:.62;margin:0}#start #playBtn{padding-top:12px;padding-bottom:9px;bottom:8px}
    #over .nextUp,#win .nextUp{display:flex;flex-wrap:wrap;justify-content:center;gap:4px 10px;width:92vw}.nextUp .gLootT{flex:0 0 100%;text-align:center}.nextUp .nuRow{flex:1 1 0;margin:0;padding:6px 10px}#over>.btn,#win>.btn{padding-top:11px;padding-bottom:8px}#over>.nb{flex:0 0 auto}
    .jkT{font-size:34px}#jackBox{width:min(600px,92vw);padding:10px 16px}.jkL{margin:6px 0}.jkS{margin:2px 0}.jkB .btn{padding:11px 16px 8px}
    .shopBox{width:min(720px,94vw);max-height:94vh;padding:12px 16px}
    #over>.stat,#win>.stat,#over>#finBestRow+.stat,#win>#winStars,#win>#winStars+.stat{flex:0 0 auto;font-size:15px}#over,#win{padding-top:12px;gap:4px 16px}#over>h1,#win>h1{font-size:30px}
    #finLoot,#winLoot{display:flex!important;flex-wrap:wrap;gap:4px 18px;justify-content:center;align-items:flex-start}#over .nextUp,#win .nextUp{margin:0}
  }
  #teamGoldRow{""")
open(path,'w',encoding='utf-8').write(s); print('994: applied')
