#!/usr/bin/env python3
"""991_team.py - TEAM: pets, squadmates and tech parts on the gear rarity/merge system.
1 pet + 2 squadmates + 3 tech parts. Crates cost in-game gold; one drops after longer runs.
Saved in localStorage 'survivorTeam'. Usage: python3 991_team.py index.html"""
import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
if 'TEAM-V1' in s: raise SystemExit('991: already applied')
def rep(o,n):
    global s
    c=s.count(o)
    if c!=1: raise SystemExit(f'991: anchor {c}x: {o[:60]!r}')
    s=s.replace(o,n)
JS=r"""
/*TEAM-V1*/
const TEAM_KINDS={pet:{n:'PETS',max:1},mate:{n:'SQUAD',max:2},tech:{n:'TECH',max:3}};
const TEAM_ITEMS={
  pup:{k:'pet',name:'Biscuit',desc:'Loyal pup. Lunges at enemies and bites hard',leg:'Bites hit everything around the target'},
  cat:{k:'pet',name:'Mochi',desc:'Fetches gems for you and swipes at anything close',leg:'Fetches every gem on the map'},
  owl:{k:'pet',name:'Hoot',desc:'Zaps enemies with lightning from above',leg:'Lightning chains to 3 more enemies'},
  drake:{k:'pet',name:'Ember',desc:'Baby dragon. Breathes a cone of fire',leg:'Fire reaches much further'},
  turtle:{k:'pet',name:'Shelly',desc:'Spins around you in her shell, bashing enemies',leg:'Spins twice as fast'},
  lamb:{k:'pet',name:'Selah',desc:'Her song heals you and pushes enemies back',leg:'Heals twice as much'},
  rex:{k:'mate',name:'Rex',desc:'Rifleman. Quick three-round bursts',leg:'Fires 50% faster',col:'#3b82f6',hat:'#1d4ed8',gun:26},
  bruno:{k:'mate',name:'Bruno',desc:'Heavy. Wide shotgun blasts up close',leg:'Fires 50% faster',col:'#b45309',hat:'#78350f',gun:22,big:1},
  nova:{k:'mate',name:'Nova',desc:'Energy caster. Exploding orbs',leg:'Fires 50% faster',col:'#7c3aed',hat:'#a78bfa',gun:0},
  grace:{k:'mate',name:'Grace',desc:'Field medic. Shoots, and patches you up',leg:'Heals twice as much',col:'#f8fafc',hat:'#ef4444',gun:18},
  munesu:{k:'mate',name:'DJ Munesu',desc:'Piercing notes and bass drops',leg:'Bass drops are 50% bigger',col:'#db2777',hat:'#111827',gun:0},
  drone:{k:'tech',icon:'🛸',name:'Gun Drones',desc:'Two drones circle you and shoot',leg:'Four drones'},
  missile:{k:'tech',icon:'🚀',name:'Missile Pod',desc:'Fires homing missiles every few seconds',leg:'Double salvo'},
  shield:{k:'tech',icon:'🔰',name:'Shield Core',desc:'Blocks one hit, then recharges',leg:'A blocked hit blasts enemies away'},
  vacuum:{k:'tech',icon:'🌀',name:'Gem Vacuum',desc:'Pulls in every gem from time to time',leg:'Also heals 5% HP'},
  ultcore:{k:'tech',icon:'🔋',name:'ULT Core',desc:'Your ULT charges by itself',leg:'Charges twice as fast'},
  frost:{k:'tech',icon:'❄️',name:'Frost Ring',desc:'Slows enemies that get near you',leg:'Also damages them'}
};
const TEAM={inv:[],eq:{pet:[],mate:[],tech:[]},nid:1,tab:'pet',sel:0,got:null,units:[],shots:[],arcs:[],t:{},shieldUp:false,shieldT:0,COST:300,ic:{},
  load(){try{const d=JSON.parse(localStorage.getItem('survivorTeam')||'null');if(d&&Array.isArray(d.inv)){this.inv=d.inv.filter(g=>g&&TEAM_ITEMS[g.it]&&g.r>=0&&g.r<=5);this.nid=Math.max(d.nid||1,1+Math.max(0,...this.inv.map(g=>g.id)));
      for(const k in this.eq)this.eq[k]=((d.eq||{})[k]||[]).filter(id=>this.byId(id)).slice(0,TEAM_KINDS[k].max);}}catch(e){}
    if(!this.inv.length){for(const it of ['pup','rex','drone']){const g=this.give(it,0);this.eq[TEAM_ITEMS[it].k]=[g.id];}this.save();}},
  save(){try{localStorage.setItem('survivorTeam',JSON.stringify({inv:this.inv,eq:this.eq,nid:this.nid}));}catch(e){}},
  give(it,r){const g={id:this.nid++,it,r};this.inv.push(g);return g;},
  byId(id){return this.inv.find(g=>g.id===id);},
  mul(r){return 1+r*0.6;},
  isOn(g){return this.eq[TEAM_ITEMS[g.it].k].includes(g.id);},
  toggle(g){const k=TEAM_ITEMS[g.it].k,E=this.eq[k];if(E.includes(g.id))this.eq[k]=E.filter(i=>i!==g.id);
    else{let F=E.filter(i=>{const o=this.byId(i);return o&&o.it!==g.it;});if(F.length>=TEAM_KINDS[k].max)F=F.slice(1);F.push(g.id);this.eq[k]=F;}this.save();},
  same(g){return this.inv.filter(x=>x.it===g.it&&x.r===g.r);},
  canMerge(g){return g.r<5&&this.same(g).length>=3;},
  merge(g){if(!this.canMerge(g))return null;const S=this.same(g).sort((a,b)=>this.isOn(b)-this.isOn(a)),keep=S[0],drop=[S[1].id,S[2].id];
    this.inv=this.inv.filter(x=>!drop.includes(x.id));for(const k in this.eq)this.eq[k]=this.eq[k].filter(i=>!drop.includes(i));keep.r++;this.save();return keep;},
  mergeAll(){let n=0,g;while((g=this.inv.slice().sort((a,b)=>a.r-b.r).find(x=>this.canMerge(x)))){this.merge(g);n++;}return n;},
  pull(bonus){const ks=Object.keys(TEAM_ITEMS),u=Math.random()-(bonus||0);return this.give(ks[Math.floor(Math.random()*ks.length)],u<0.02?3:u<0.1?2:u<0.35?1:0);},
  crate(){if(gold<this.COST)return null;gold-=this.COST;const g=this.pull(0);saveMeta();this.save();return g;},
  /* ---------- in the run ---------- */
  reset(){this.units=[];this.shots=[];this.arcs=[];this.t={};this.shieldUp=true;this.shieldT=0;let i=0;
    for(const k of ['pet','mate'])for(const id of this.eq[k]){const g=this.byId(id);if(!g)continue;
      this.units.push({it:g.it,k,r:g.r,m:this.mul(g.r),leg:g.r>=5,x:player.x+(i?30:-30),y:player.y+34,a:0,cd:0.6+i*0.4,cd2:3,t:0,slot:i++,dir:1,mv:0});}
    this.tech={};for(const id of this.eq.tech){const g=this.byId(id);if(g)this.tech[g.it]={r:g.r,m:this.mul(g.r),leg:g.r>=5};}},
  tech:{},
  dmg(m){return (7+(player.level||1)*1.15)*m*(player.metaAtk||1);},
  shoot(x,y,a,o){if(this.shots.length>140)return;this.shots.push(Object.assign({x,y,vx:Math.cos(a)*(o.sp||560),vy:Math.sin(a)*(o.sp||560),t:0,life:0.8,r:6,pierce:0,hit:[],col:'#fde68a',sz:9},o));},
  hitAt(x,y,r,d,kb){if(typeof ANIME!=='undefined')ANIME.hitRing(x,y,r,d,kb||0);},
  heal(p){const h=player.maxHp*p;if(player.hp<player.maxHp){player.hp=Math.min(player.maxHp,player.hp+h);addFloater(player.x,player.y-34,'+'+Math.max(1,Math.round(h)),'#86efac',0.6,14);}},
  ring(x,y,r,col){if(typeof ANIME!=='undefined')ANIME.fx.push({k:'ring',x,y,t:0,dur:0.4,r:r*0.3,col});},
  block(){if(!this.tech.shield||!this.shieldUp)return false;this.shieldUp=false;this.shieldT=Math.max(8,22-this.tech.shield.r*2.5);player.iframes=Math.max(player.iframes||0,0.6);
    addFloater(player.x,player.y-34,'BLOCKED','#93c5fd',0.7,16);sfx('hit');this.ring(player.x,player.y,90,'#93c5fd');if(this.tech.shield.leg)this.hitAt(player.x,player.y,150,this.dmg(4),70);return true;},
  update(dt){
    if(state!=='play')return;
    const px=player.x,py=player.y,back=(player.moveDir||0)+Math.PI;
    for(const u of this.units){u.t+=dt;u.cd-=dt;u.cd2-=dt;const D=this.dmg(u.m);
      /* follow in a loose formation */
      if(!(u.lunge>0)&&u.it!=='turtle'){const off=(u.slot-(this.units.length-1)/2)*0.95,tx=px+Math.cos(back+off)*52,ty=py+Math.sin(back+off)*48,dx=tx-u.x,dy=ty-u.y,d=Math.hypot(dx,dy);
        if(d>620){u.x=tx;u.y=ty;}else if(d>7){const sp=Math.min(d*5,(player.speed||210)*1.5);u.x+=dx/d*sp*dt;u.y+=dy/d*sp*dt;u.mv=Math.min(1,sp/120);if(Math.abs(dx)>4)u.dir=dx>0?1:-1;}else u.mv*=0.8;}
      const e=(u.cd<=0||u.k==='mate')?nearestEnemy(u.x,u.y,u.it==='bruno'?210:u.it==='pup'?230:430):null;
      if(e&&u.k==='mate'){const w=Math.atan2(e.y-u.y,e.x-u.x);let q=((w-u.a+Math.PI*3)%(Math.PI*2))-Math.PI;u.a+=q*Math.min(1,dt*12);}
      else if(u.k==='mate'&&u.mv>0.3){let q=(((player.moveDir||0)-u.a+Math.PI*3)%(Math.PI*2))-Math.PI;u.a+=q*Math.min(1,dt*8);}
      const fast=u.leg?0.67:1;
      if(u.it==='pup'){
        if(u.lunge>0){u.lunge-=dt;const v=u.tg;if(v){const dx=v.x-u.x,dy=v.y-u.y,d=Math.hypot(dx,dy)||1;u.x+=dx/d*Math.min(d,620*dt);u.y+=dy/d*Math.min(d,620*dt);u.dir=dx>0?1:-1;
          if(d<v.r+16){if(u.leg)this.hitAt(u.x,u.y,70,D*2.2,20);else dealDamage(v,D*2.4,u.x,u.y);spawnParticles(v.x,v.y,'#fde68a',5,0.8);u.lunge=0;sfx('hit');}}}
        else if(e){u.tg=e;u.lunge=0.5;u.cd=1.1;}
      }else if(u.it==='cat'){if(u.cd<=0){u.cd=0.8;this.hitAt(u.x,u.y,48,D*0.9,12);}
        if(u.cd2<=0){u.cd2=6-u.r*0.5;const R=u.leg?99999:240+u.r*40;let n=0;for(const g of gems)if(!g.magnet&&Math.hypot(g.x-px,g.y-py)<R){g.magnet=true;n++;}if(n>2)this.ring(u.x,u.y,120,'#fdba74');}
      }else if(u.it==='owl'){if(e){u.cd=1.7;let v=e,x=u.x,y=u.y-26;const seen=[];for(let i=0;i<(u.leg?4:1)&&v;i++){this.arcs.push({x0:x,y0:y,x1:v.x,y1:v.y,t:0});dealDamage(v,D*3,x,y);seen.push(v);x=v.x;y=v.y;v=enemies.find(q=>q.hp>0&&!seen.includes(q)&&Math.hypot(q.x-x,q.y-y)<150);}sfx('tick');}
      }else if(u.it==='drake'){
        if(u.fire>0){u.fire-=dt;u.ft=(u.ft||0)-dt;const L=u.leg?190:120;if(u.ft<=0){u.ft=0.12;for(const q of enemies){if(q.hp<=0)continue;const dx=q.x-u.x,dy=q.y-u.y,d=Math.hypot(dx,dy);if(d<L+q.r&&Math.cos(Math.atan2(dy,dx)-u.fa)>0.8)dealDamage(q,D*0.5,u.x,u.y);}}}
        else if(e&&Math.hypot(e.x-u.x,e.y-u.y)<200){u.fa=Math.atan2(e.y-u.y,e.x-u.x);u.dir=Math.cos(u.fa)>0?1:-1;u.fire=0.9;u.cd=2.4;}
      }else if(u.it==='turtle'){u.a+=dt*(u.leg?7:3.6);u.x=px+Math.cos(u.a)*72;u.y=py+Math.sin(u.a)*66;if(u.cd<=0){u.cd=0.16;for(const q of enemies)if(q.hp>0&&Math.hypot(q.x-u.x,q.y-u.y)<q.r+18)dealDamage(q,D*0.9,px,py);}
      }else if(u.it==='lamb'){if(u.cd<=0){u.cd=6;this.heal((0.02+u.r*0.006)*(u.leg?2:1));this.hitAt(px,py,150,D*0.6,85);this.ring(px,py,150,'#fef9c3');addFloater(u.x,u.y-26,'\u266a','#fef08a',0.8,20);}
      }else if(e&&u.cd<=0){
        const gx=u.x+Math.cos(u.a)*20,gy=u.y+Math.sin(u.a)*20,a=Math.atan2(e.y-u.y,e.x-u.x);u.kick=0.1;
        if(u.it==='rex'){u.b=(u.b||0)+1;u.cd=(u.b%3?0.09:0.75)*fast;this.shoot(gx,gy,a+(Math.random()-0.5)*0.06,{dmg:D*0.75,col:'#93c5fd',sz:8,sp:760});if(u.b%3===1)sfx('tick');}
        else if(u.it==='bruno'){u.cd=1.25*fast;for(let i=0;i<7;i++)this.shoot(gx,gy,a+(i/6-0.5)*1.2,{dmg:D*0.7,col:'#fdba74',sz:7,life:0.32,sp:680});sfx('pop');}
        else if(u.it==='nova'){u.cd=1.35*fast;this.shoot(gx,gy,a,{dmg:D*1.8,col:'#c4b5fd',sz:17,sp:380,boom:70,life:1.1});}
        else if(u.it==='grace'){u.cd=0.55;this.shoot(gx,gy,a,{dmg:D*0.8,col:'#fca5a5',sz:8});}
        else if(u.it==='munesu'){u.cd=0.38;this.shoot(gx,gy,a+(Math.random()-0.5)*0.2,{dmg:D*0.7,col:'#f0abfc',sz:10,pierce:2,ch:Math.random()<0.5?'\u266a':'\u266b',sp:430});}
      }
      if(u.kick>0)u.kick-=dt;
      if(u.it==='grace'&&u.cd2<=0){u.cd2=6;this.heal((0.02+u.r*0.005)*(u.leg?2:1));}
      if(u.it==='munesu'&&u.cd2<=0&&nearestEnemy(u.x,u.y,150)){u.cd2=4.5;const R=u.leg?195:130;this.hitAt(u.x,u.y,R,D*2,50);this.ring(u.x,u.y,R,'#f0abfc');if(Math.random()<0.3)addFloater(u.x,u.y-34,'DROP IT!','#f0abfc',0.7,14);}
    }
    /* tech parts */
    const T=this.tech,tm=this.t;for(const k in T)tm[k]=(tm[k]===undefined?2:tm[k])-dt;
    if(T.drone){const n=T.drone.leg?4:2;tm.da=(tm.da||0)+dt*1.8;if(tm.drone<=0){tm.drone=0.62;for(let i=0;i<n;i++){const q=tm.da+i/n*6.283,x=px+Math.cos(q)*46,y=py+Math.sin(q)*40-14,e=nearestEnemy(x,y,380);if(e)this.shoot(x,y,Math.atan2(e.y-y,e.x-x),{dmg:this.dmg(T.drone.m)*0.6,col:'#67e8f9',sz:7,sp:700});}}}
    if(T.missile&&tm.missile<=0){const N=enemies.filter(e=>e.hp>0&&onScreen(e,60));if(N.length){tm.missile=4.5;const n=(3+Math.floor(T.missile.r/2))*(T.missile.leg?2:1);for(let i=0;i<n;i++)this.shoot(px,py-10,Math.random()*6.283,{dmg:this.dmg(T.missile.m)*1.5,col:'#fb923c',sz:11,sp:360,boom:58,life:2.2,tg:N[Math.floor(Math.random()*N.length)]});sfx('whoosh');}}
    if(T.shield&&!this.shieldUp){this.shieldT-=dt;if(this.shieldT<=0){this.shieldUp=true;this.ring(px,py,70,'#93c5fd');}}
    if(T.vacuum&&tm.vacuum<=0){tm.vacuum=18-T.vacuum.r*2;if(gems.length){for(const g of gems)g.magnet=true;this.ring(px,py,200,'#67e8f9');if(T.vacuum.leg)this.heal(0.05);}}
    if(T.ultcore)player.ult=Math.min(1,(player.ult||0)+dt*0.006*T.ultcore.m*(T.ultcore.leg?2:1));
    if(T.frost){const R=125+T.frost.r*8,sl=0.28+T.frost.r*0.04,hit=T.frost.leg&&tm.frost<=0;if(hit)tm.frost=0.5;for(const e of enemies){if(e.hp<=0||e.isBoss)continue;const dx=e.x-px,dy=e.y-py,d=Math.hypot(dx,dy);if(d<R&&d>1){const v=(e.speed||60)*sl*dt;e.x+=dx/d*v;e.y+=dy/d*v;if(hit)dealDamage(e,this.dmg(T.frost.m)*0.5);}}}
    /* shots */
    for(const p of this.shots){p.t+=dt;if(p.tg&&p.t>0.18){if(p.tg.hp<=0)p.tg=nearestEnemy(p.x,p.y,500);if(p.tg){const w=Math.atan2(p.tg.y-p.y,p.tg.x-p.x),c=Math.atan2(p.vy,p.vx),q=((w-c+Math.PI*3)%(Math.PI*2))-Math.PI,n=c+Math.max(-8*dt,Math.min(8*dt,q)),v=Math.hypot(p.vx,p.vy)+260*dt;p.vx=Math.cos(n)*v;p.vy=Math.sin(n)*v;}}
      p.x+=p.vx*dt;p.y+=p.vy*dt;
      for(const e of enemies){if(e.hp<=0||p.hit.includes(e))continue;const dx=e.x-p.x,dy=e.y-p.y,R=e.r+p.r;if(dx*dx+dy*dy<R*R){
        if(p.boom){this.hitAt(p.x,p.y,p.boom,p.dmg,18);if(typeof ANIME!=='undefined')ANIME.fx.push({k:'pop',x:p.x,y:p.y,t:0,dur:0.22,r:p.boom});p.t=99;}
        else{dealDamage(e,p.dmg,p.x-p.vx*0.02,p.y-p.vy*0.02);p.hit.push(e);if(p.hit.length>p.pierce)p.t=99;}break;}}}
    this.shots=this.shots.filter(p=>p.t<p.life);
    for(const a of this.arcs)a.t+=dt;this.arcs=this.arcs.filter(a=>a.t<0.16);
  },
  /* ---------- art: drawn once per call in local space, ~30 px tall ---------- */
  art(g,it,t,mv,o){o=o||{};const O='#1a1330',el=(x,y,rx,ry,f,r)=>{g.beginPath();g.ellipse(x,y,rx,ry,r||0,0,6.283);g.fillStyle=f;g.fill();g.stroke();},
      eye=(x,y,r)=>{g.fillStyle='#fff';g.beginPath();g.arc(x,y,r||2.6,0,6.283);g.fill();g.fillStyle='#15101f';g.beginPath();g.arc(x+0.7,y+0.2,(r||2.6)*0.6,0,6.283);g.fill();},
      tri=(a,f)=>{g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(a[2],a[3]);g.lineTo(a[4],a[5]);g.closePath();g.fillStyle=f;g.fill();g.stroke();},st=Math.sin(t*14)*3*mv;
    g.lineWidth=2;g.strokeStyle=O;g.lineJoin='round';g.lineCap='round';
    if(it==='pup'){el(-11,2,3,7,'#b45309',-0.9+Math.sin(t*12)*0.3);el(-6,10,2.8,4+st*0.4,'#d97706');el(5,10,2.8,4-st*0.4,'#d97706');el(-2,3,10,7.5,'#f59e0b');el(7,-5,8,7.5,'#fbbf24');el(2,-6,3,6.5,'#92400e',0.35);el(12.5,-3,4,3.2,'#fde68a');g.fillStyle=O;g.beginPath();g.arc(15,-4,1.7,0,6.283);g.fill();eye(8.5,-7);g.fillStyle='#ef4444';g.fillRect(1,1,9,2.6);}
    else if(it==='cat'){g.lineWidth=5;g.beginPath();g.moveTo(-9,4);g.quadraticCurveTo(-18,-2,-13,-11+Math.sin(t*5)*2);g.stroke();g.lineWidth=3;g.strokeStyle='#e5e7eb';g.stroke();g.lineWidth=2;g.strokeStyle=O;
      el(-5,10,2.6,4+st*0.4,'#d1d5db');el(4,10,2.6,4-st*0.4,'#d1d5db');el(-2,4,9.5,7,'#f3f4f6');tri([1,-9,2,-18,8,-12],'#fb923c');tri([8,-12,14,-18,14,-8],'#f3f4f6');el(7,-6,8,7,'#f9fafb');g.fillStyle='#fb923c';g.beginPath();g.arc(4,-9,3.4,0,6.283);g.fill();eye(6,-6,2.4);eye(11,-6,2.4);g.fillStyle='#f472b6';g.beginPath();g.arc(9,-2.6,1.3,0,6.283);g.fill();}
    else if(it==='owl'){const w=Math.sin(t*16)*7;el(-10,-8-w*0.3,9,4.5,'#4338ca',0.4+w*0.05);el(10,-8-w*0.3,9,4.5,'#4338ca',-0.4-w*0.05);el(0,-6,9,11,'#6366f1');el(0,-2,5.5,6.5,'#c7d2fe');tri([-8,-13,-7,-20,-2,-15],'#6366f1');tri([8,-13,7,-20,2,-15],'#6366f1');eye(-3.6,-10,3.7);eye(3.6,-10,3.7);tri([-1.8,-7,1.8,-7,0,-3.6],'#fbbf24');}
    else if(it==='drake'){const w=Math.sin(t*10)*5;tri([-3,-3,-17,-14-w,-12,2],'#f97316');g.lineWidth=2;tri([-9,5,-20,8,-10,10],'#dc2626');el(-4,10,3,4+st*0.4,'#b91c1c');el(5,10,3,4-st*0.4,'#b91c1c');el(-1,3,9.5,8,'#ef4444');el(1,5,5.5,5,'#fde68a');el(7,-6,8.5,7.5,'#ef4444');tri([1,-11,-1,-19,6,-13],'#fde68a');tri([7,-13,9,-20,12,-12],'#fde68a');el(13,-3.5,4.2,3.4,'#f87171');eye(8,-8,2.8);}
    else if(it==='turtle'){if(o.spin){g.rotate(t*12);el(0,0,13,13,'#15803d');el(0,0,8,8,'#22c55e');g.beginPath();for(let i=0;i<6;i++){g.moveTo(Math.cos(i*1.047)*8,Math.sin(i*1.047)*8);g.lineTo(Math.cos(i*1.047)*13,Math.sin(i*1.047)*13);}g.stroke();}
      else{el(-7,9,3.4,3.6,'#86efac');el(6,9,3.4,3.6,'#86efac');el(12,1,5.5,5,'#86efac');g.beginPath();g.arc(0,5,12,Math.PI,0);g.closePath();g.fillStyle='#16a34a';g.fill();g.stroke();el(-3,0,3.4,3,'#4ade80');el(4,0,3,2.6,'#4ade80');eye(13.6,-0.4,2.2);}}
    else if(it==='lamb'){el(-5,10,2.3,4+st*0.4,'#44403c');el(5,10,2.3,4-st*0.4,'#44403c');for(const [x,y,r] of [[-8,2,6],[-3,-3,6.5],[3,-2,6],[-5,6,6],[2,6,6]])el(x,y,r,r,'#fffdf5');g.fillStyle='#fffdf5';g.beginPath();g.arc(-2,2,8,0,6.283);g.fill();el(9,-3,5.5,6.2,'#57534e');el(4.6,-5.5,3.6,2,'#57534e',-0.5);el(8,-9,4.6,3.4,'#fffdf5');eye(10.4,-3.6,2.2);}
    else{const I=TEAM_ITEMS[it],b=I.big?1.18:1;g.scale(b,b);const k=o.kick>0?-3:0; /* squadmates: top-down like the hero, facing +x */
      el(-2+st,-7,5,3.6,'#1f2937');el(-2-st,7,5,3.6,'#1f2937');
      if(I.gun){g.fillStyle='#374151';g.beginPath();g.roundRect(6+k,-3,I.gun,6,2);g.fill();g.stroke();g.fillStyle='#9ca3af';g.fillRect(9+k,-1.5,I.gun*0.55,1.6);}
      el(0,0,8.5,13,I.col);el(9+k,-6,3.6,3.6,'#f2c49b');el(9+k,6,3.6,3.6,'#f2c49b');
      if(it==='munesu'){el(0,0,8.6,8.6,'#6b3f22');g.beginPath();g.arc(0,0,8.8,1.57,4.71);g.closePath();g.fillStyle='#111827';g.fill();g.stroke();el(0,-9,3.6,3.2,'#f0abfc');el(0,9,3.6,3.2,'#f0abfc');g.lineWidth=2.6;g.strokeStyle='#f0abfc';g.beginPath();g.moveTo(-3,-9);g.quadraticCurveTo(-7,0,-3,9);g.stroke();}
      else if(it==='nova'){el(-3,0,10,10,'#a78bfa');el(2,0,7,7,'#f2c49b');g.beginPath();g.arc(-1,0,8.4,1.2,5.08);g.closePath();g.fillStyle='#a78bfa';g.fill();g.stroke();el(14,0,4+Math.sin(t*8),4+Math.sin(t*8),'#ddd6fe');}
      else if(it==='grace'){el(0,0,8.6,8.6,'#7c4a2a');el(-1,0,8.4,8.6,'#f8fafc');g.fillStyle='#ef4444';g.fillRect(-3,-4.4,3.2,8.8);g.fillRect(-5.8,-1.6,8.8,3.2);}
      else{el(0,0,8.6,8.6,I.hat);g.fillStyle='rgba(255,255,255,.28)';g.beginPath();g.ellipse(-2,-3,4,2.4,-0.5,0,6.283);g.fill();g.beginPath();g.arc(1,0,9,-0.9,0.9);g.lineWidth=3.4;g.strokeStyle=O;g.stroke();}}
  },
  icon(it){const I=TEAM_ITEMS[it];if(I.icon)return I.icon;if(!this.ic[it]){const c=document.createElement('canvas');c.width=c.height=132;const g=c.getContext('2d');g.scale(3,3);g.translate(I.k==='mate'?19:22,I.k==='mate'?22:25);if(I.k==='mate')g.rotate(-0.5);this.art(g,it,0.3,0,{});this.ic[it]=c.toDataURL();}return '<img src="'+this.ic[it]+'" alt="" style="width:46px;height:46px;display:block">';},
  drawBack(ctx){const T=this.tech;if(!T.frost)return;const R=125+T.frost.r*8;ctx.save();ctx.globalAlpha=0.13;ctx.fillStyle='#7dd3fc';ctx.beginPath();ctx.arc(player.x,player.y,R,0,6.283);ctx.fill();ctx.globalAlpha=0.5;ctx.strokeStyle='#bae6fd';ctx.lineWidth=2;ctx.setLineDash([10,8]);ctx.lineDashOffset=-performance.now()/50;ctx.stroke();ctx.restore();},
  draw(ctx){
    if(!player)return;this.drawBack(ctx);const now=performance.now()/1000,L=typeof ANIME!=='undefined';
    for(const u of this.units){const fly=u.it==='owl'?-18+Math.sin(now*4)*3:0,hop=u.k==='pet'&&!fly?-Math.abs(Math.sin(now*11))*3.5*Math.min(1,u.mv):0;
      ctx.save();ctx.translate(u.x,u.y);ctx.fillStyle='rgba(0,0,0,.26)';ctx.beginPath();ctx.ellipse(0,u.k==='mate'?6:12,13,5.5,0,0,6.283);ctx.fill();
      if(u.r>=3){ctx.strokeStyle=GEAR_RAR[u.r].c;ctx.globalAlpha=0.7;ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(0,u.k==='mate'?6:12,17,7.5,0,0,6.283);ctx.stroke();ctx.globalAlpha=1;}
      ctx.translate(0,fly+hop);if(u.k==='mate'){ctx.translate(0,-4);ctx.rotate(u.a);}else if(u.it!=='turtle')ctx.scale(u.dir,1);
      this.art(ctx,u.it,now,Math.min(1,u.mv||0),{spin:u.it==='turtle',kick:u.kick});ctx.restore();
      if(u.fire>0&&L){ctx.save();ctx.globalCompositeOperation='lighter';const F=u.leg?190:120;for(let i=0;i<9;i++){const q=((now*2.6+i/9)%1),a=u.fa+Math.sin(i*2.4+now*9)*0.42*q,r=8+22*q;ctx.globalAlpha=0.8*(1-q);ctx.drawImage(ANIME.glowSpr(i%2?'#fb923c':'#facc15'),u.x+Math.cos(a)*F*q-r,u.y-6+Math.sin(a)*F*q-r,r*2,r*2);}ctx.restore();}}
    const T=this.tech;
    if(T.drone){const n=T.drone.leg?4:2;for(let i=0;i<n;i++){const q=(this.t.da||0)+i/n*6.283,x=player.x+Math.cos(q)*46,y=player.y+Math.sin(q)*40-14;ctx.fillStyle='#334155';ctx.strokeStyle='#0f172a';ctx.lineWidth=2;ctx.beginPath();ctx.ellipse(x,y,9,5.5,0,0,6.283);ctx.fill();ctx.stroke();ctx.fillStyle='#67e8f9';ctx.beginPath();ctx.arc(x,y-1,3,0,6.283);ctx.fill();}}
    if(T.shield&&this.shieldUp){ctx.save();ctx.globalAlpha=0.55+0.2*Math.sin(now*4);ctx.strokeStyle='#93c5fd';ctx.lineWidth=2.5;ctx.beginPath();ctx.arc(player.x,player.y-4,30,0,6.283);ctx.stroke();ctx.restore();}
    if(L){ctx.save();ctx.globalCompositeOperation='lighter';for(const p of this.shots){if(p.ch)continue;const g=ANIME.glowSpr(p.col),r=p.sz;ctx.globalAlpha=0.45;ctx.drawImage(g,p.x-p.vx*0.02-r*0.8,p.y-p.vy*0.02-r*0.8,r*1.6,r*1.6);ctx.globalAlpha=1;ctx.drawImage(g,p.x-r,p.y-r,r*2,r*2);}
      ctx.strokeStyle='#e0e7ff';ctx.lineWidth=2.5;for(const a of this.arcs){ctx.globalAlpha=1-a.t/0.16;ctx.beginPath();ctx.moveTo(a.x0,a.y0);for(let i=1;i<5;i++)ctx.lineTo(a.x0+(a.x1-a.x0)*i/5+(Math.random()-0.5)*18,a.y0+(a.y1-a.y0)*i/5+(Math.random()-0.5)*18);ctx.lineTo(a.x1,a.y1);ctx.stroke();}ctx.restore();}
    ctx.save();ctx.font='bold 22px system-ui,sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.lineWidth=3;ctx.strokeStyle='rgba(20,8,40,.75)';ctx.fillStyle='#f0abfc';for(const p of this.shots)if(p.ch){ctx.strokeText(p.ch,p.x,p.y);ctx.fillText(p.ch,p.x,p.y);}ctx.restore();
  },
  /* ---------- menu ---------- */
  card(g,cls){const I=TEAM_ITEMS[g.it],R=GEAR_RAR[g.r];return '<div class="gCard '+(cls||'')+'" style="--rc:'+R.c+'" data-id="'+g.id+'"><div class="gIc">'+this.icon(g.it)+'</div><div class="gNm">'+I.name+'</div><div class="gRr">'+R.n+'</div></div>';},
  render(){const $=id=>document.getElementById(id);
    $('teamTabs').innerHTML=Object.keys(TEAM_KINDS).map(k=>'<button data-k="'+k+'" class="'+(k===this.tab?'on':'')+'">'+TEAM_KINDS[k].n+' '+this.eq[k].length+'/'+TEAM_KINDS[k].max+(this.inv.some(g=>TEAM_ITEMS[g.it].k===k&&this.canMerge(g))?' <i></i>':'')+'</button>').join('');
    for(const b of $('teamTabs').children)b.onclick=()=>{this.tab=b.dataset.k;this.sel=0;sfx('tick');this.render();};
    const E=this.eq[this.tab],mx=TEAM_KINDS[this.tab].max;let h='';for(let i=0;i<mx;i++){const g=this.byId(E[i]);h+='<div class="gSlot">'+(g?this.card(g):'<div class="gEmpty">+</div>')+'</div>';}
    $('teamSlots').style.gridTemplateColumns='repeat('+mx+',minmax(0,118px))';$('teamSlots').innerHTML=h;
    const inv=this.inv.filter(g=>TEAM_ITEMS[g.it].k===this.tab).sort((a,b)=>b.r-a.r||a.it.localeCompare(b.it));
    $('teamInv').innerHTML=inv.map(g=>this.card(g,'sm'+(this.isOn(g)?' on':'')+(this.sel===g.id?' sel':'')+(this.canMerge(g)?' mg':''))).join('')||'<span class="gHint">Nothing here yet. Open a crate!</span>';
    for(const el of document.querySelectorAll('#teamInv .gCard,#teamSlots .gCard'))el.onclick=()=>{this.sel=+el.dataset.id;sfx('tick');this.render();};
    const g=this.byId(this.sel),d=$('teamDetail');
    if(g){const I=TEAM_ITEMS[g.it],R=GEAR_RAR[g.r],n=this.same(g).length;d.innerHTML='<b style="color:'+R.c+'">'+(this.got===g.id?'NEW! ':'')+R.n+' '+I.name+'</b><div>'+I.desc+'</div><div>Power \u00d7'+this.mul(g.r).toFixed(1)+'</div><div class="gLeg'+(g.r>=5?' on':'')+'">Legend: '+I.leg+'</div><div class="gBtns"><button class="btn" id="tEq">'+(this.isOn(g)?'REMOVE':'EQUIP')+'</button>'+(this.canMerge(g)?'<button class="btn green" id="tMg">MERGE \u2192 '+GEAR_RAR[g.r+1].n.toUpperCase()+'</button>':'<span class="gHint">'+(g.r>=5?'Max rarity':'Merge '+n+'/3')+'</span>')+'</div>';
      $('tEq').onclick=()=>{this.toggle(g);sfx('tap');this.render();};const m=$('tMg');if(m)m.onclick=()=>{const k=this.merge(g);sfx('levelup');this.sel=k?k.id:0;this.render();};}
    else d.innerHTML='<span class="gHint">Tap a card to see it. Merge 3 of the same to raise rarity.</span>';
    const c=$('teamCrate');c.textContent='\ud83c\udf81 CRATE '+this.COST;c.style.opacity=gold>=this.COST?1:0.5;$('teamGold').textContent=gold;},
  open(){this.got=null;this.sel=0;this.render();showEl('teamOv');sfx('tick');}
};
TEAM.load();
/* loot: a run of 2+ minutes also brings one team item back (two on a win) */
{const _l=GEAR.loot,_h=GEAR.lootHTML;TEAM.last=[];
 GEAR.loot=function(win){TEAM.last=[];if(win||gameTime>=120)for(let i=0;i<(win?2:1);i++)TEAM.last.push(TEAM.pull(win?0.05:0));TEAM.save();return _l.call(this,win);};
 GEAR.lootHTML=function(){return _h.call(this)+(TEAM.last.length?'<div class="gLoot"><div class="gLootT">TEAM FOUND</div><div class="gLootR">'+TEAM.last.map(g=>TEAM.card(g,'sm')).join('')+'</div></div>':'');};}
"""
rep("GEAR.load();\n","GEAR.load();\n"+JS)
rep("  if(FORM.onHurt())return;\n","  if(FORM.onHurt())return;\n  if(TEAM.block())return;\n")
rep("STUDIO.update(dt);REL.update(dt);","STUDIO.update(dt);TEAM.update(dt);REL.update(dt);")
rep("BOSSF.draw(ctx);STUDIO.draw(ctx);","BOSSF.draw(ctx);STUDIO.draw(ctx);TEAM.draw(ctx);")
rep("REL.reset();STUDIO.reset();","REL.reset();STUDIO.reset();TEAM.reset();")
B='<button class="btn" id="gearBtn" style="font-size:17px;padding:14px 30px 11px">🛡️ GEAR</button>'
rep(B,B+'\n    <button class="btn" id="teamBtn" style="font-size:17px;padding:14px 30px 11px">🐾 TEAM</button>')
rep('<div class="shopOv hidden" id="gearOv">','''<div class="shopOv hidden" id="teamOv">
  <style>
  #teamOv .shopBox{max-width:420px}
  #teamTabs{display:flex;gap:6px;margin:8px 0 10px}#teamTabs button{flex:1;padding:11px 2px 8px;border-radius:12px;border:2px solid #3d5387;background:#141d36;color:#a8b6ce;font:400 14px 'Luckiest Guy',cursive;letter-spacing:.5px}
  #teamTabs button.on{background:#ffd23f;color:#3a2906;border-color:#ffd23f}#teamTabs i{display:inline-block;width:8px;height:8px;border-radius:50%;background:#22c55e}
  #teamSlots{display:grid;gap:8px;justify-content:center;margin-bottom:8px}#teamSlots .gIc img{width:54px!important;height:54px!important}#teamSlots .gCard,#teamSlots .gEmpty{min-height:98px}
  #teamInv{display:flex;flex-wrap:wrap;gap:7px;justify-content:center;max-height:196px;overflow-y:auto;padding:5px;margin-bottom:8px}#teamInv .gCard{width:74px;min-height:84px}
  .gLoot .gCard.sm .gNm{font-size:9px}#teamDetail{min-height:112px;font-size:13px;color:#dbe4f3;font-weight:700;line-height:1.4;margin-bottom:8px}#teamDetail .btn{font-size:14px;padding:10px 20px 7px}
  #teamGoldRow{font-weight:800;color:#ffd23f;font-size:14px;margin-bottom:6px}
  </style>
  <div class="shopBox">
    <h2>TEAM</h2>
    <div id="teamTabs"></div>
    <div id="teamSlots"></div>
    <div id="teamDetail"></div>
    <div id="teamInv"></div>
    <div id="teamGoldRow"><i class="coin"></i> <span id="teamGold">0</span></div>
    <div class="gBtns"><button class="btn green" id="teamCrate" style="font-size:14px;padding:11px 12px 8px">CRATE</button><button class="btn green" id="teamMergeAll" style="font-size:14px;padding:11px 12px 8px">⚡ MERGE</button><button class="btn" id="teamBack" style="font-size:14px;padding:11px 14px 8px">BACK</button></div>
  </div>
</div>
<div class="shopOv hidden" id="gearOv">''')
rep("document.getElementById('gearBtn').onclick=","document.getElementById('teamBtn').onclick=()=>TEAM.open();\n"
 "document.getElementById('teamBack').onclick=()=>{hideEl('teamOv');sfx('tap');};\n"
 "document.getElementById('teamMergeAll').onclick=()=>{const n=TEAM.mergeAll();sfx(n?'levelup':'tap');TEAM.sel=0;TEAM.render();};\n"
 "document.getElementById('teamCrate').onclick=()=>{const g=TEAM.crate();if(!g){sfx('tap');return;}TEAM.tab=TEAM_ITEMS[g.it].k;TEAM.sel=TEAM.got=g.id;sfx('win');TEAM.render();};\n"
 "document.getElementById('gearBtn').onclick=")
open(path,'w',encoding='utf-8').write(s); print('991_team: applied')
