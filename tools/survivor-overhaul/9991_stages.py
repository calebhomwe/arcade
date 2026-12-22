#!/usr/bin/env python3
"""9991 - RUN-V1: a run is a handful of stages. Each stage: an objective, a wave, a boss that lasts, then you choose the road ahead.
The last boss ends the run. Levels come slower late on. Campaign chapters get an objective too. Usage: python3 9991_stages.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'RUN-V1' in s: raise SystemExit('9991: already applied')
def rep(o,n,c=1):
    global s
    k=s.count(o)
    if k!=c: raise SystemExit(f'9991: anchor {k}x (want {c}): {o[:80]!r}')
    s=s.replace(o,n)
i=s.index("/*EARN-V1*/")
s=s[:i]+r"""/*RUN-V1: a run is a few stages: objective, wave, boss, then you pick the road*/
const RUN={on:false,n:0,total:3,ph:'',t:0,ob:null,used:[],road:null,nxt:null,acc:0,dps:0,ac:0,gm:1,spT:0,done:0,
  NAME:{hold:'HOLD THE BEACON',nests:'DESTROY 3 NESTS',hunt:'TAKE DOWN THE BOUNTY',gather:'GATHER 14 SHARDS',cart:'PUSH THE CART',rush:'HOLD OUT',cage:'FREE THE PRISONER'},
  TIP:{hold:'Stand in the circle until it fills.',nests:'Break all three before the swarm grows.',hunt:'A marked elite. Follow the arrow.',gather:'Follow the trail and collect them all.',cart:'Stay beside it and it rolls.',rush:'Stay alive until the timer ends.',cage:'Stay next to the cage to open it.'},
  ICON:{hold:'\ud83d\udea9',nests:'\ud83e\udd5a',hunt:'\ud83d\udc51',gather:'\ud83d\udca0',cart:'\ud83d\uded2',rush:'\u23f1\ufe0f',cage:'\ud83d\udd13'},
  ROAD:{heal:{n:'Quiet Path',i:'\ud83c\udf3f',c:'#4ade80',d:'Heal 60%. Fewer enemies.',sm:1.3},gold:{n:'Gold Road',i:'\ud83e\ude99',c:'#ffd23f',d:'Double gold. More enemies.',sm:.8,g:2},xp:{n:'Training Ground',i:'\ud83d\udcd8',c:'#60a5fa',d:'Half again as much XP. More enemies.',sm:.85,xp:1.5},
    danger:{n:'Danger Pass',i:'\ud83d\udc80',c:'#f87171',d:'A tougher boss, but it drops a relic and 2 spins.',sm:.95,b:1.45,big:1},arms:{n:'Weapon Cache',i:'\u2694\ufe0f',c:'#fb923c',d:'A free upgrade right now.',sm:1},hire:{n:'Recruit Camp',i:'\ud83e\udd1d',c:'#c084fc',d:'Meet recruits you can hire with gold.',sm:1}},
  start(){this.on=!LAB.on&&!echoMode&&!CAMP.on&&!steamroll;this.ob=null;this.n=0;this.used=[];this.road=null;this.nxt=null;this.acc=0;this.dps=0;this.ac=0;this.gm=1;this.done=0;this.ph='';if(!this.on)return;
    const c=player.chapter||1;this.total=c<=1?4:c<=3?5:6;runGoal=1e9;nextElite=nextHorde=nextBoss=nextRush=1e9;extraBossDone=true;this.next();},
  pick(){if(this.n===1&&!TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='pet')||(this.n===2&&!TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='mate')))return 'cage';
    let L=['hold','nests','hunt','gather','cart','rush'].filter(k=>!this.used.includes(k));if(this.n===1)L=L.filter(k=>k!=='rush'&&k!=='hunt');if(!L.length){this.used=[];L=['hold','nests','hunt','gather','cart','rush'];}return L[Math.floor(Math.random()*L.length)];},
  next(){this.n++;this.ph='intro';this.t=0;const last=this.n===this.total&&!endless;this.k=this.nxt||this.pick();this.nxt=null;this.used.push(this.k);
    if(this.n>=Math.max(2,this.total-1))dusk=true;if(last&&this.total>4)storm=true;
    warn('STAGE '+this.n+(endless?'':' OF '+this.total)+(last?': THE FINAL BOSS WAITS':''));sfx('wave');},
  alive(){return enemies.some(e=>e.isBoss&&e.hp>0);},
  sm(){return !this.on?1:(this.ph==='boss'?3:this.ph==='intro'?1.2:this.ph==='clear'?99:1)*(this.road?this.road.sm:1);},
  wm(){return !this.on||endless?1:[.5,.5,.7,.8,.9,1,1.1][Math.min(6,this.n)];},
  xp(){return this.on&&this.road&&this.road.xp||1;},
  update(dt){this.ac+=dt;if(this.ac>=1){this.dps=this.dps*.7+(this.acc/this.ac)*.3;this.acc=0;this.ac=0;}
    if(this.ob)this.tickOb(dt);if(!this.on)return;this.t+=dt;
    if(this.ph==='intro'){if(this.t>(this.n===1?11:3.5)){this.ph='obj';this.t=0;this.begin(this.k);}}
    else if(this.ph==='obj'){if(!this.ob){this.ph='wave';this.t=0;WAVE.next();if(this.n>1)enemies.push(makeEnemy(this.n%2?'elite':'blimp'));}
      else if(this.t>80){warn('TIME IS UP');this.drop();}}
    else if(this.ph==='wave'){if((!WAVE.live&&this.t>13)||this.t>26){this.ph='boss';this.t=-2.4;this.sp=0;WAVE.live=0;warn(this.n===this.total&&!endless?'THE FINAL BOSS IS HERE':'BOSS INCOMING');sfx('warn');}}
    else if(this.ph==='boss'){if(this.t>=0&&!this.sp){this.sp=1;this.boss();}
      if(this.sp&&this.t>1.6&&!this.alive()){this.ph='clear';this.t=0;this.end();}}
    else if(this.ph==='clear'){if(this.t>2.4&&state==='play'){if(this.n>=this.total&&!endless){this.on=false;player.goldMul/=this.gm;this.gm=1;victory();return;}this.choose();}}},
  boss(){const last=this.n===this.total&&!endless,ttk=(13+Math.min(6,this.n)*2.6)*[.8,1,1.15,1.3][DIFF.i]*(this.road&&this.road.b||1);for(const e of enemies)if(e.hp>0&&!e.isElite){e.hp=0;spawnParticles(e.x,e.y,'#cbd5e1',3,.8);}sweep(enemies,e=>e.hp>0);const k=enemies.length;spawnBoss();if(last&&this.total>4)spawnBoss();
    const B=enemies.slice(k).filter(e=>e.isBoss);for(const e of B){const hp=Math.max(e.maxHp*(1+.35*(this.n-1)),this.dps*ttk*.34/B.length)*(last?1.2:1);e.hp=e.maxHp=hp;e.ttk=ttk;e.born=gameTime;e.cap=hp/(ttk*.7);e.bank=e.cap*2;if(last){e.r*=1.18;e.dmg*=1.15;}}},
  /* a boss cannot be deleted in a second: past its per-second limit, hits count for a fifth */
  soak(e,d){if(!e.cap)return d;const now=gameTime;e.bank=Math.min(e.cap*2.5,e.bank+Math.max(0,now-(e.bt===undefined?now:e.bt))*e.cap);e.bt=now;if(e.ttk){const o=(now-e.born)/e.ttk;if(o>.8){const m=1+Math.pow((o-.8)*3,1.6);d*=m;e.bank=Math.max(e.bank,e.cap*m);}}const full=Math.min(d,Math.max(0,e.bank));e.bank-=full;return full+(d-full)*.2;},
  end(){for(const e of enemies)if(e.hp>0)dealDamage(e,1e9);eprojs.length=0;for(const g of gems)g.magnet=true;const g=Math.round((40+30*this.n)*DIFF.d.g*(this.road&&this.road.g||1));gold+=g;missionsProg('gold',g);saveMeta();this.done=this.n;player.hp=Math.min(player.maxHp,player.hp+player.maxHp*.35);
    warn('STAGE '+this.n+' CLEAR  +'+g+' GOLD');sfx('bigwin');whiteFlash=Math.max(whiteFlash,.3);for(let i=0;i<40;i++)spawnConfetti();
    if(this.road&&this.road.big){pickups.push({kind:'chest',x:player.x+60,y:player.y,r:14});JACK.drop(player.x-60,player.y,1);JACK.drop(player.x-90,player.y-30,1);}},
  choose(){state='jackpot';JACK.at=performance.now();const K=Object.keys(this.ROAD).filter(k=>k!=='hire'||gold>=200),low=player.hp<player.maxHp*.6,S=K.map(k=>[Math.random()-(k==='heal'&&low?9:0),k]).sort((a,b)=>a[0]-b[0]).slice(0,3).map(x=>x[1]);
    this.n++;const O=S.map(()=>{const k=this.pick();this.used.push(k);return k;});this.used.length-=O.length;this.n--;
    const nb=this.n+1===this.total&&!endless;
    JACK.body('<div class="jkR">STAGE '+this.n+' CLEAR</div>'+this.dots()+'<div class="jkT" style="--jc:#ffd23f;font-size:30px">CHOOSE YOUR ROAD</div><div class="rdL">'+S.map((k,i)=>{const R=this.ROAD[k];return '<button class="rd" data-i="'+i+'" style="--rc:'+R.c+'"><i>'+R.i+'</i><span><b>'+R.n+'</b>'+R.d+'<small>'+this.ICON[O[i]]+' '+this.NAME[O[i]]+(nb?' \u00b7 then the FINAL BOSS':'')+'</small></span></button>';}).join('')+'</div>');
    for(const b of document.querySelectorAll('#jackBox .rd'))b.onclick=()=>{if(performance.now()-JACK.at<450)return;const i=+b.dataset.i,k=S[i],R=this.ROAD[k];sfx('dash');player.goldMul=player.goldMul/this.gm*(R.g||1);this.gm=R.g||1;this.road=R;this.nxt=O[i];if(k==='heal')player.hp=Math.min(player.maxHp,player.hp+player.maxHp*.6);if(k==='arms')pendingLevelUps++;this.next();
      if(k==='hire'){HIRE.roll();HIRE.show();}else JACK.close();};
    document.getElementById('jackOv').classList.remove('hidden');},
  dots(){let h='<div class="rdD">';for(let i=1;i<=(endless?this.n+1:this.total);i++)h+='<i class="'+(i<=this.done?'on':i===this.done+1?'cur':'')+(i===this.total&&!endless?' fin':'')+'"></i>';return h+'</div>';},
  prog(){if(this.ph==='obj')return this.ob?this.ob.p:1;if(this.ph==='wave')return Math.min(1,this.t/24);if(this.ph==='boss'){const b=enemies.filter(e=>e.isBoss&&e.hp>0);return b.length?b.reduce((a,e)=>a+e.hp/e.maxHp,0)/b.length:1;}return this.ph==='clear'?1:0;},
  /* ---- objectives (also used by the campaign and the test lab) ---- */
  spot(d){let x=0,y=0;for(let k=0;k<40;k++){const a=Math.random()*6.283;x=player.x+Math.cos(a)*d;y=player.y+Math.sin(a)*d;if(x>170&&y>170&&x<WORLD.w-170&&y<WORLD.h-170)return {x,y};}return {x:Math.max(170,Math.min(WORLD.w-170,x)),y:Math.max(170,Math.min(WORLD.h-170,y))};},
  begin(k){const o={k,p:0,t:0,st:1};
    if(k==='cage'){EARN.trap(TEAM.inv.some(g=>TEAM_ITEMS[g.it].k==='pet')?'rex':'pup');if(!EARN.cage){k=o.k='hold';}}
    if(k==='hold'){Object.assign(o,this.spot(430),{r:108});}
    else if(k==='nests'){o.E=[];for(let i=0;i<3;i++){let q=this.spot(330+i*150);for(let j=0;j<20&&o.E.some(e=>Math.hypot(e.x-q.x,e.y-q.y)<260);j++)q=this.spot(330+Math.random()*340);const e=makeEnemy('tank'),h=Math.max(70+difficulty*42,this.dps*3)*DIFF.d.hp;Object.assign(e,{x:q.x,y:q.y,hx:q.x,hy:q.y,nest:1,tr:null,hp:h,maxHp:h,speed:0,r:27,dmg:5+difficulty,xp:6,spawnT:.4,cap:0});enemies.push(e);o.E.push(e);}}
    else if(k==='hunt'){const e=makeEnemy('elite'),q=this.spot(520),h=Math.max(e.hp*1.6,this.dps*6);Object.assign(e,{x:q.x,y:q.y,hp:h,maxHp:h,cap:h/6,bank:h/4,bounty:1,speed:58});enemies.push(e);o.e=e;}
    else if(k==='gather'){o.S=[];let a=Math.random()*6.283,x=player.x,y=player.y;for(let i=0;i<14;i++){a+=(Math.random()-.5)*1.3;for(let j=0;j<24;j++){const nx=x+Math.cos(a)*105,ny=y+Math.sin(a)*105;if(nx>120&&ny>120&&nx<WORLD.w-120&&ny<WORLD.h-120)break;a+=.55;}x+=Math.cos(a)*105;y+=Math.sin(a)*105;o.S.push({x,y});}}
    else if(k==='cart'){const q=this.spot(230);let a=0;for(let j=0;j<40;j++){a=Math.random()*6.283;const ex=q.x+Math.cos(a)*720,ey=q.y+Math.sin(a)*720;if(ex>150&&ey>150&&ex<WORLD.w-150&&ey<WORLD.h-150)break;}Object.assign(o,{x:q.x,y:q.y,sx:q.x,sy:q.y,a,len:720,go:0});}
    this.ob=o;warn(this.NAME[k]);sfx('mission');},
  drop(){const o=this.ob;if(!o)return;if(o.k==='nests')for(const e of o.E)if(e.hp>0){e.hp=0;}if(o.k==='cage')EARN.cage=null;this.ob=null;},
  win(x,y){const o=this.ob,fast=o.t<(o.k==='cage'?15:28);this.ob=null;sfx('fuse');whiteFlash=Math.max(whiteFlash,.16);warn((o.k==='cage'?'FREED':'OBJECTIVE DONE')+(fast?'  \u00b7  FAST BONUS':''));x=x||player.x;y=y||player.y;spawnParticles(x,y,'#fde68a',22,1.5,{sprite:'star',size:16});
    if(o.k!=='cage')pickups.push({kind:'chest',x:Math.max(60,Math.min(WORLD.w-60,x+46)),y,r:14});if(fast)JACK.drop(x-50,y-10,1);if(CAMP.on)CAMP.weak=1;},
  near(L){let b=null,d=1e9;for(const q of L){const v=(q.x-player.x)**2+(q.y-player.y)**2;if(v<d){d=v;b=q;}}return b;},
  target(){const o=this.ob;if(!o)return null;return o.k==='nests'?this.near(o.E.filter(e=>e.hp>0)):o.k==='hunt'?(o.e.hp>0?o.e:null):o.k==='gather'?this.near(o.S):o.k==='rush'||o.k==='cage'?null:o;},
  tickOb(dt){const o=this.ob;o.t+=dt;const d=o.x===undefined?0:Math.hypot(player.x-o.x,player.y-o.y),call=(n,t)=>{for(let i=0;i<n&&enemies.length<220;i++)enemies.push(makeEnemy(t));};
    if(o.k==='hold'){o.in=d<o.r;o.p=Math.max(0,Math.min(1,o.p+(o.in?dt/18:-dt/40)));this.spT-=dt;if(o.in&&this.spT<=0){this.spT=1.5;call(1+Math.floor(difficulty/4),'fast');}if(o.in&&Math.floor(o.t*2)!==Math.floor((o.t-dt)*2))sfx('reel');if(o.p>=1)this.win(o.x,o.y);}
    else if(o.k==='nests'){let n=0;for(const e of o.E){if(e.hp<=0){n++;continue;}e.x=e.hx;e.y=e.hy;e.kb.x=e.kb.y=0;e.nt=(e.nt||1.2)-dt;if(e.nt<=0){e.nt=2.6;if(enemies.length<200)for(let i=0;i<2;i++){const b=makeEnemy('baby');b.x=e.x+(Math.random()-.5)*30;b.y=e.y+14;b.spawnT=.15;enemies.push(b);}}}o.p=n/3;if(n>=3)this.win();}
    else if(o.k==='hunt'){o.p=1-Math.max(0,o.e.hp)/o.e.maxHp;if(o.e.hp<=0)this.win(o.e.x,o.e.y);}
    else if(o.k==='gather'){for(let i=o.S.length-1;i>=0;i--){const q=o.S[i];if(Math.hypot(player.x-q.x,player.y-q.y)<36){o.S.splice(i,1);sfx('cash');spawnParticles(q.x,q.y,'#67e8f9',9,1);}}o.p=1-o.S.length/14;if(!o.S.length)this.win();}
    else if(o.k==='cart'){o.go=d<118?1:0;if(o.go){o.p=Math.min(1,o.p+dt*44/o.len);if(Math.floor(o.t*3)!==Math.floor((o.t-dt)*3))sfx('reel');}o.x=o.sx+Math.cos(o.a)*o.len*o.p;o.y=o.sy+Math.sin(o.a)*o.len*o.p;this.spT-=dt;if(this.spT<=0){this.spT=2.6;call(1+Math.floor(difficulty/5),'fast');}if(o.p>=1)this.win(o.x,o.y);}
    else if(o.k==='rush'){o.p=Math.min(1,o.t/22);this.spT-=dt;if(this.spT<=0){this.spT=6.5;horde();}if(o.p>=1)this.win();}
    else if(o.k==='cage'){o.p=EARN.cage?EARN.cage.p:1;if(!EARN.cage)this.win();}},
  draw(ctx){const o=this.ob;if(!o)return;const q=performance.now()/1000;ctx.save();ctx.lineJoin='round';
    if(o.k==='hold'){ctx.translate(o.x,o.y);ctx.fillStyle=o.in?'rgba(74,222,128,.16)':'rgba(253,230,138,.12)';ctx.beginPath();ctx.ellipse(0,0,o.r,o.r*.82,0,0,6.283);ctx.fill();ctx.lineWidth=5;ctx.strokeStyle='rgba(8,12,26,.45)';ctx.stroke();ctx.strokeStyle='#4ade80';ctx.lineWidth=6;ctx.beginPath();ctx.ellipse(0,0,o.r,o.r*.82,0,-1.571,-1.571+6.283*o.p);ctx.stroke();
      const g=ctx.createLinearGradient(0,-150,0,0);g.addColorStop(0,'rgba(253,230,138,0)');g.addColorStop(1,o.in?'rgba(134,239,172,.6)':'rgba(253,230,138,.4)');ctx.fillStyle=g;ctx.fillRect(-13,-150,26,150);
      ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.fillStyle='#94a3b8';ctx.beginPath();ctx.ellipse(0,4,24,11,0,0,6.283);ctx.fill();ctx.stroke();ctx.fillStyle='#cbd5e1';ctx.beginPath();ctx.ellipse(0,0,17,7.5,0,0,6.283);ctx.fill();ctx.stroke();ctx.lineWidth=7;ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,-62);ctx.stroke();ctx.strokeStyle='#e2e8f0';ctx.lineWidth=3.4;ctx.stroke();
      ctx.fillStyle=o.in?'#22c55e':'#f59e0b';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(2,-62);ctx.quadraticCurveTo(18,-68+Math.sin(q*6)*4,36,-58+Math.sin(q*6+1)*3);ctx.lineTo(36,-38+Math.sin(q*6+1)*3);ctx.quadraticCurveTo(18,-46+Math.sin(q*6)*4,2,-40);ctx.closePath();ctx.fill();ctx.stroke();}
    else if(o.k==='gather'){ctx.strokeStyle='rgba(103,232,249,.35)';ctx.lineWidth=3;ctx.setLineDash([3,14]);ctx.lineCap='round';ctx.beginPath();o.S.forEach((p,i)=>i?ctx.lineTo(p.x,p.y):ctx.moveTo(p.x,p.y));ctx.stroke();ctx.setLineDash([]);
      for(const p of o.S){const b=Math.sin(q*4+p.x)*4;ctx.save();ctx.translate(p.x,p.y);ctx.fillStyle='rgba(0,0,0,.28)';ctx.beginPath();ctx.ellipse(0,13,11,4.5,0,0,6.283);ctx.fill();ctx.translate(0,b-6);if(ANIME.glowSpr){ctx.globalAlpha=.6;ctx.drawImage(ANIME.glowSpr('#67e8f9'),-26,-26,52,52);ctx.globalAlpha=1;}ctx.fillStyle='#22d3ee';ctx.strokeStyle='#0c2a3a';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(0,-17);ctx.lineTo(11,-2);ctx.lineTo(0,15);ctx.lineTo(-11,-2);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#cffafe';ctx.beginPath();ctx.moveTo(0,-13);ctx.lineTo(3,-2);ctx.lineTo(-7,-2);ctx.closePath();ctx.fill();ctx.restore();}}
    else if(o.k==='cart'){const ex=o.sx+Math.cos(o.a)*o.len,ey=o.sy+Math.sin(o.a)*o.len;ctx.strokeStyle='rgba(60,36,18,.5)';ctx.lineWidth=5;for(const f of [-9,9]){const nx=-Math.sin(o.a)*f,ny=Math.cos(o.a)*f;ctx.beginPath();ctx.moveTo(o.sx+nx,o.sy+ny);ctx.lineTo(ex+nx,ey+ny);ctx.stroke();}ctx.lineWidth=4;ctx.strokeStyle='rgba(120,84,48,.55)';for(let i=0;i<=22;i++){const x=o.sx+(ex-o.sx)*i/22,y=o.sy+(ey-o.sy)*i/22;ctx.beginPath();ctx.moveTo(x-Math.sin(o.a)*15,y+Math.cos(o.a)*15);ctx.lineTo(x+Math.sin(o.a)*15,y-Math.cos(o.a)*15);ctx.stroke();}
      ctx.fillStyle='#ef4444';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.save();ctx.translate(ex,ey);ctx.beginPath();ctx.moveTo(0,0);ctx.lineTo(0,-46);ctx.stroke();ctx.beginPath();ctx.moveTo(0,-46);ctx.lineTo(26,-37);ctx.lineTo(0,-27);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();
      ctx.translate(o.x,o.y);ctx.strokeStyle=o.go?'rgba(74,222,128,.75)':'rgba(253,230,138,.55)';ctx.lineWidth=3;ctx.setLineDash([10,9]);ctx.lineDashOffset=-q*22;ctx.beginPath();ctx.ellipse(0,8,112,78,0,0,6.283);ctx.stroke();ctx.setLineDash([]);
      ctx.fillStyle='rgba(0,0,0,.3)';ctx.beginPath();ctx.ellipse(0,18,36,11,0,0,6.283);ctx.fill();const j=o.go?Math.sin(q*22)*1.2:0;ctx.translate(0,j);ctx.strokeStyle='#1a1330';ctx.lineWidth=3;
      ctx.fillStyle='#fbbf24';for(const [x,y,r] of [[-12,-20,9],[2,-25,10],[14,-19,8]]){ctx.beginPath();ctx.arc(x,y,r,0,6.283);ctx.fill();ctx.stroke();}ctx.fillStyle='#92561f';ctx.beginPath();ctx.moveTo(-32,-18);ctx.lineTo(32,-18);ctx.lineTo(26,8);ctx.lineTo(-26,8);ctx.closePath();ctx.fill();ctx.stroke();ctx.strokeStyle='#5b3413';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-29,-5);ctx.lineTo(29,-5);ctx.stroke();ctx.fillStyle='#cbd5e1';ctx.fillRect(-32,-20,64,4);
      for(const x of [-17,17]){ctx.save();ctx.translate(x,12);ctx.rotate(o.p*42);ctx.fillStyle='#334155';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.beginPath();ctx.arc(0,0,9.5,0,6.283);ctx.fill();ctx.stroke();ctx.strokeStyle='#94a3b8';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(-7,0);ctx.lineTo(7,0);ctx.moveTo(0,-7);ctx.lineTo(0,7);ctx.stroke();ctx.restore();}}
    else if(o.k==='hunt'&&o.e.hp>0){const e=o.e,y=e.y-e.r*1.75-10+Math.sin(q*4)*3;ctx.translate(e.x,y);ctx.fillStyle='#ffd23f';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(-15,8);ctx.lineTo(-17,-9);ctx.lineTo(-7,-1);ctx.lineTo(0,-13);ctx.lineTo(7,-1);ctx.lineTo(17,-9);ctx.lineTo(15,8);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle='#ef4444';ctx.beginPath();ctx.arc(0,3,2.6,0,6.283);ctx.fill();}
    ctx.restore();},
  nestArt(e){const q=performance.now()/1000,b=1+Math.sin(q*3+e.seed)*.04;ctx.save();ctx.translate(e.x,e.y);ctx.fillStyle='rgba(0,0,0,.32)';ctx.beginPath();ctx.ellipse(0,19,36,12,0,0,6.283);ctx.fill();ctx.scale(b*(e.flash>0?1.07:1),1/b);ctx.strokeStyle='#1a1330';ctx.lineWidth=3.4;ctx.lineJoin='round';
    ctx.fillStyle=e.flash>0?'#fff':'#5b2a6e';ctx.beginPath();ctx.moveTo(-34,18);ctx.quadraticCurveTo(-30,-10,-14,-13);ctx.quadraticCurveTo(0,-20,14,-13);ctx.quadraticCurveTo(30,-10,34,18);ctx.quadraticCurveTo(0,28,-34,18);ctx.fill();ctx.stroke();
    for(const [x,y,r,c] of [[-14,-4,11,'#c4b5fd'],[13,-5,12,'#a7f3d0'],[0,-15,12.5,'#fde68a'],[0,6,11,'#fbcfe8']]){ctx.fillStyle=e.flash>0?'#fff':c;ctx.beginPath();ctx.ellipse(x,y,r*.8,r,0,0,6.283);ctx.fill();ctx.stroke();ctx.fillStyle='rgba(255,255,255,.65)';ctx.beginPath();ctx.ellipse(x-r*.25,y-r*.35,r*.2,r*.3,.4,0,6.283);ctx.fill();}
    ctx.restore();const w=52,k=Math.max(0,e.hp/e.maxHp);ctx.fillStyle='rgba(8,12,26,.7)';ctx.fillRect(e.x-w/2-1,e.y-44,w+2,7);ctx.fillStyle='#f87171';ctx.fillRect(e.x-w/2,e.y-43,w*k,5);},
  /* pointer at the edge of the screen */
  arrow(ctx,x,y,icon){const sx=x-cam.x,sy=y-cam.y;if(sx>24&&sx<W-24&&sy>90&&sy<H-50)return;const a=Math.atan2(sy-H/2,sx-W/2),c=Math.cos(a),n=Math.sin(a),t=Math.min((W/2-38)/Math.max(1e-4,Math.abs(c)),(H/2-(H<520?70:n<0?200:150))/Math.max(1e-4,Math.abs(n))),p=1+Math.sin(performance.now()/170)*.1;
    ctx.save();ctx.translate(W/2+c*t,H/2+n*t);ctx.scale(p,p);ctx.fillStyle='#fde68a';ctx.strokeStyle='#1a1330';ctx.lineWidth=3;ctx.save();ctx.rotate(a);ctx.beginPath();ctx.moveTo(33,0);ctx.lineTo(18,-11);ctx.lineTo(18,11);ctx.closePath();ctx.fill();ctx.stroke();ctx.restore();ctx.beginPath();ctx.arc(0,0,20,0,6.283);ctx.fillStyle='#22304f';ctx.fill();ctx.stroke();ctx.font='19px system-ui';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='#fff';ctx.fillText(icon,0,1.5);ctx.restore();},
  hudArrow(ctx){if(state!=='play')return;const q=this.target();if(q)this.arrow(ctx,q.x,q.y,this.ICON[this.ob.k]);},
  label(){if(this.ph==='obj'&&this.ob)return this.ob.k==='rush'?'HOLD OUT  '+Math.ceil(22-this.ob.t)+'s':this.NAME[this.ob.k];return {intro:'GET READY',wave:'CLEAR THE WAVE',boss:this.sp?'DEFEAT THE BOSS':'BOSS INCOMING',clear:'STAGE CLEAR'}[this.ph]||'';},
  hud(ctx,cx,F1,F2){/* replaces the ten-minute countdown */const w=Math.min(176,W*.45),y=54,L=this.label(),n=endless?0:this.total;ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='rgba(8,12,26,.74)';ctx.strokeStyle=this.ph==='boss'?'rgba(248,113,113,.8)':'rgba(103,232,249,.45)';ctx.lineWidth=1.8;ctx.beginPath();ctx.roundRect(cx-w/2,y,w,40,11);ctx.fill();ctx.stroke();
    ctx.font='800 10.5px '+F2;ctx.fillStyle='#a8b6ce';if(endless)ctx.fillText('ENDLESS \u00b7 STAGE '+this.n,cx,y+9);else{ctx.textAlign='left';const tw=ctx.measureText('STAGE '+this.n).width,all=tw+8+n*11;let x=cx-all/2;ctx.fillText('STAGE '+this.n,x,y+9);x+=tw+13;for(let i=1;i<=n;i++){ctx.beginPath();ctx.arc(x,y+8.5,i===n?4.4:3.4,0,6.283);ctx.fillStyle=i<=this.done?'#4ade80':i===this.n?'#ffd23f':'#475569';ctx.fill();if(i===n){ctx.strokeStyle='#f87171';ctx.lineWidth=1.6;ctx.stroke();}x+=11;}ctx.textAlign='center';}
    ctx.font='13px '+F1;ctx.fillStyle='#fff';ctx.fillText(L,cx,y+23,w-14);const p=Math.max(0,Math.min(1,this.prog()));ctx.fillStyle='rgba(255,255,255,.16)';ctx.beginPath();ctx.roundRect(cx-w/2+9,y+31.5,w-18,4.5,2.2);ctx.fill();if(p>.02){ctx.fillStyle=this.ph==='boss'?'#f87171':this.ph==='obj'?'#4ade80':'#67e8f9';ctx.beginPath();ctx.roundRect(cx-w/2+9,y+31.5,(w-18)*p,4.5,2.2);ctx.fill();}ctx.restore();},
  campHud(ctx,cx,F1){if(!this.ob)return;const w=Math.min(176,W*.45),y=86;ctx.save();ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle='rgba(8,12,26,.74)';ctx.beginPath();ctx.roundRect(cx-w/2,y,w,24,9);ctx.fill();ctx.font='12px '+F1;ctx.fillStyle='#fff';ctx.fillText(this.ob.k==='rush'?'HOLD OUT  '+Math.ceil(22-this.ob.t)+'s':this.NAME[this.ob.k],cx,y+10,w-12);ctx.fillStyle='#4ade80';ctx.fillRect(cx-w/2+8,y+18,(w-16)*this.ob.p,3.5);ctx.restore();}
};
"""+s[i:]
# ---- cages come from the stage plan (campaign keeps its clock) ----
rep("  rescue(dt){const C=this.cage;\n    if(!C){if(this.done||TEAM.units.length>7)return;","""  trap(it){/* put a cage on the map */
      const p=RUN.spot(560),x=p.x,y=p.y;this.cage={x,y,it,p:0,t:0};
      for(let k=0;k<7;k++){const e=makeEnemy('grunt');e.x=x+Math.cos(k*0.898)*92;e.y=y+Math.sin(k*0.898)*92;e.spawnT=0.2;enemies.push(e);}
      sfx(it==='pup'?'bark':'buzz');},
  rescue(dt){const C=this.cage;
    if(!C){if(RUN.on||this.done||TEAM.units.length>7)return;""")
i=s.index("      let x=0,y=0;for(let k=0;k<30;k++){const a=Math.random()*6.283;x=player.x+Math.cos(a)*600;"); j=s.index("    C.t+=dt;const near=",i)
s=s[:i]+"      this.trap(it);warn(it==='pup'?'A PUP IS TRAPPED: FOLLOW THE ARROW':'A SOLDIER IS TRAPPED: FOLLOW THE ARROW');return;}\n"+s[j:]
# ---- hooks ----
rep("  runGoal=steamroll?150:600;","  runGoal=steamroll?150:600;RUN.pend=1;")
rep("  state='play';\n  Music.start();\n  hideEl('start');","  state='play';RUN.start();\n  Music.start();\n  hideEl('start');")
rep("difficulty=CAMP.on?1+gT/26:(1+gameTime/26)*(endless?1+(gameTime-runGoal)/240:1);","difficulty=CAMP.on?1+gT/26:RUN.on?(1+gameTime/26)*(endless?1+Math.max(0,RUN.n-RUN.total)*.22:1):(1+gameTime/26);RUN.update(dt);if(state!=='play')return;")
rep("if(!dusk&&!echoMode&&!CAMP.on&&gameTime>=300){","if(!dusk&&!echoMode&&!CAMP.on&&!RUN.on&&gameTime>=300){")
rep("if(!storm&&!echoMode&&!CAMP.on&&gameTime>=365){","if(!storm&&!echoMode&&!CAMP.on&&!RUN.on&&gameTime>=365){")
rep("spawnT=Math.max(0.18,1.05-gT*0.011)*DIR.spawnMul();","spawnT=Math.max(0.18,1.05-gT*0.011)*DIR.spawnMul()*RUN.sm();")
rep("if(!echoMode&&!LAB.quiet&&!CAMP.gate&&spawnT<=0","if(!echoMode&&!LAB.quiet&&!CAMP.gate&&RUN.ph!=='clear'&&spawnT<=0")
rep("  let d=dmg*(crit?player.critMul:1);\n  e.hp-=d;","  let d=dmg*(crit?player.critMul:1);\n  if(d<1e8){RUN.acc+=Math.min(d,e.hp);d=RUN.soak(e,d);}\n  e.hp-=d;")
rep("  if(e.kind==='goliath')return giantArt(ctx,e);","  if(e.nest)return RUN.nestArt(e);\n  if(e.kind==='goliath')return giantArt(ctx,e);")
rep("STUDIO.draw(ctx);EARN.draw(ctx);","STUDIO.draw(ctx);RUN.draw(ctx);EARN.draw(ctx);")
rep("  story.hud(ctx);EARN.hud(ctx);\n","  story.hud(ctx);EARN.hud(ctx);RUN.hudArrow(ctx);\n")
rep("  amt*=REL.xpMul()*STYLE.xp();","  amt*=REL.xpMul()*STYLE.xp()*RUN.xp();")
rep("const xpFor=l=>Math.floor(4+l*3.2+l*l*0.46);","/* quick at first, then each level is worth waiting for */\nconst xpFor=l=>Math.floor((4+l*3.2+l*l*0.46)*(1+Math.max(0,l-7)*0.085));")
rep("  const n=Math.round((26+Math.floor(difficulty*4))*DIFF.d.ct);","  const n=Math.round((26+Math.floor(difficulty*4))*DIFF.d.ct*RUN.wm());")
rep("m=DIFF.d.ct*(player.chSpawn||1);if(k==='ring')","m=DIFF.d.ct*(player.chSpawn||1)*RUN.wm();if(k==='ring')")
# ---- top of the screen ----
i=s.index("  ctx.fillText(LAB.on?'TEST LAB':CAMP.on?CAMP.hud():endless?'ENDLESS'"); a=s.rindex("\n  const missionPct=",0,i)+1; b=s.index("  /* combo */",i)
blk=s[a:b]; s=s[:a]+"  if(RUN.on)RUN.hud(ctx,progressX,F1,F2);else if(CAMP.on||LAB.on||runGoal<1e8){\n"+blk+"  if(CAMP.on||LAB.on)RUN.campHud(ctx,progressX,F1);\n  }\n"+s[b:]
rep("    ctx.translate(W/2,88);\n    ctx.rotate(Math.sin(performance.now()/110)*0.02);","    ctx.translate(W/2,RUN.on||RUN.ob?118:88);\n    ctx.rotate(Math.sin(performance.now()/110)*0.02);")
# ---- endless keeps going in stages; retry text; goals ----
rep("document.getElementById('endlessBtn').onclick=()=>{endless=true;hideEl('win');state='play';sfx('tick');};","document.getElementById('endlessBtn').onclick=()=>{endless=true;hideEl('win');state='play';sfx('tick');Music.start();if(!CAMP.on&&!steamroll){RUN.on=true;RUN.road=null;RUN.next();}};")
rep("else if(!win){const q=Math.min(0.99,gameTime/600);G.push({p:0.3+q*0.75,bar:q,t:'Chapter '+(player.chapter||1)+' cleared '+Math.round(q*100)+'%'+(q>0.75?': so close!':'')});}","else if(!win){const q=Math.min(0.99,(RUN.done+({obj:.2,wave:.5,boss:.75}[RUN.ph]||0))/RUN.total);G.push({p:0.3+q*0.75,bar:q,t:'Reached stage '+RUN.n+' of '+RUN.total+(q>0.6?': so close!':'')});}")
# ---- campaign: every chapter has something to do before its boss ----
rep("if(s===0&&this.st>=9){this.step=1;WAVE.next();}","if(s===0&&this.st>=7){this.step=1;const o=this.OB[this.ch-1];if(o)RUN.begin(o);else WAVE.next();}")
rep("  BM:[1.5,3,4,5.5,","  OB:['hold',null,'nests','cart','gather','hunt','hold','rush','nests','cart','hunt',null],weak:0,\n  BM:[1.5,3,4,5.5,")
rep("{e.hp*=this.BM[c-1];e.maxHp*=this.BM[c-1];}},\n  update(dt){if(!this.on)return;","{const m=this.BM[c-1]*(this.weak?.75:1);e.hp*=m;e.maxHp*=m;}if(this.weak)setTimeout(()=>addFloater(player.x,player.y-60,'BOSS WEAKENED 25%','#86efac',1.8,16),900);RUN.drop();},\n  update(dt){if(!this.on)return;")
rep("    this.st=0;this.step=0;this.gate=null;this.boss=0;","    RUN.on=false;RUN.ob=null;RUN.ph='';this.weak=0;this.st=0;this.step=0;this.gate=null;this.boss=0;")
# ---- lab ----
rep("    A('Towers','Mortar strike',","    for(const k of ['hold','nests','hunt','gather','cart','rush'])A('Objectives',RUN.NAME[k],RUN.TIP[k],()=>{F();player.weapons=[{id:'kunai',lvl:4,evo:false,cd:0.2,orbA:0}];RUN.begin(k);});\n    A('Objectives','Road choice','Three roads. Each says what comes next.',()=>{F();RUN.total=3;RUN.n=1;RUN.done=1;RUN.choose();RUN.next=()=>{};setTimeout(()=>{delete RUN.next;},0);});\n    A('Towers','Mortar strike',")
rep("player.weapons=[];TEAM.units=[];TEAM.tech={};enemies=[];","player.weapons=[];TEAM.units=[];TEAM.tech={};RUN.on=false;RUN.ob=null;RUN.ph='';EARN.cage=null;enemies=[];")
rep("  #upBtn,#jackBtn{display:none}","""  .rdL{display:flex;flex-direction:column;gap:9px;margin-top:8px}.rd{display:flex;gap:12px;align-items:center;text-align:left;border:2.5px solid var(--rc);border-radius:16px;background:linear-gradient(168deg,#2b3a63,#141d36);padding:12px;color:#c4d0e6;font:700 13.5px/1.3 'Baloo 2',sans-serif;touch-action:manipulation;min-height:78px}.rd:active{transform:scale(.97)}.rd i{font-style:normal;font-size:30px;flex:0 0 46px;height:46px;display:grid;place-items:center;border-radius:12px;background:rgba(8,12,26,.55)}.rd b{display:block;font:400 19px 'Luckiest Guy',cursive;color:var(--rc);letter-spacing:.5px}.rd small{display:block;margin-top:5px;color:#fff;font-size:12px;font-weight:800}
  .rdD{display:flex;gap:8px;justify-content:center;margin:8px 0 4px}.rdD i{width:13px;height:13px;border-radius:50%;background:#334155}.rdD .on{background:#4ade80}.rdD .cur{background:#ffd23f;box-shadow:0 0 0 4px rgba(255,210,63,.25)}.rdD .fin{outline:2.5px solid #f87171;outline-offset:1px}
  @media(orientation:landscape) and (max-height:520px){.rdL{flex-direction:row}.rd{flex:1;flex-direction:column;align-items:flex-start;gap:6px;padding:10px}.rd i{flex:0 0 38px;width:42px;height:38px}}
  #upBtn,#jackBtn{display:none}""")
rep("RUN.pend=1;","")
rep('Survive 10 minutes. Level up, evolve your weapons,','Finish each stage. Level up, evolve your weapons,')
rep('You have 10 minutes, an auto-firing arsenal','You have a few stages to clear, an auto-firing arsenal')
open(path,'w',encoding='utf-8').write(s); print('9991: applied')
